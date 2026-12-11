"""Valide les fiches du dossier de contenu. Voir CONTRIBUTING.md pour les règles.

Usage : python scripts/valider.py [--racine docs]
"""

import argparse
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from commun import (
    MOTIF_NOM,
    NOM_RESERVE,
    RACINE_DEFAUT,
    SECTIONS,
    TYPES,
    FicheIllisible,
    fiches,
    identifiant,
    lire,
    schema,
)

LIEN = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CLOTURE = re.compile(r"^\s*(```|~~~)\s*([^\s`]*)")
NOTE = re.compile(r"^\[\^[^\]]+\]:")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
MARQUEURS_NON_GFM = ("!!!", "???", "===")
ALERTE = "> À compléter :"
# champs dont la valeur null ne signifie pas « inconnu »
NULL_NORMAL = {"relecteur", "date_relecture", "etablissement"}
# champs pour lesquels une liste vide est une valeur normale
VIDE_NORMAL = {"concepts_lies"}


class Rapport:
    def __init__(self, racine):
        self.racine = racine
        self.erreurs = []

    def erreur(self, chemin, champ, regle, explication):
        relatif = chemin.relative_to(self.racine).as_posix()
        message = f"{relatif} : {champ} : règle {regle} : {explication}"
        if message not in self.erreurs:
            self.erreurs.append(message)


def lignes_hors_code(corps):
    """Lignes du corps hors blocs de code clôturés, avec leur numéro (à partir de 1)."""
    dans_code = False
    for numero, ligne in enumerate(corps.splitlines(), 1):
        if CLOTURE.match(ligne):
            dans_code = not dans_code
            continue
        if not dans_code:
            yield numero, ligne


def section(corps, titre):
    """Texte de la section `## titre`, jusqu'au prochain `## `."""
    contenu, dedans = [], False
    for _, ligne in lignes_hors_code(corps):
        if ligne.startswith("## "):
            dedans = ligne[3:].strip() == titre
            continue
        if dedans:
            contenu.append(ligne)
    return "\n".join(contenu)


def liens(texte):
    """Cibles des liens Markdown relatifs (les URL absolues sont ignorées)."""
    for cible in LIEN.findall(texte):
        if not re.match(r"^[a-z]+:", cible):
            yield cible


def champs_inconnus(fm):
    inconnus = []
    for cle, valeur in fm.items():
        if cle in NULL_NORMAL:
            continue
        if valeur is None or (valeur == [] and cle not in VIDE_NORMAL):
            inconnus.append(cle)
        elif isinstance(valeur, dict) and None in valeur.values():
            inconnus.append(cle)
    return inconnus


def verifier_emplacement(chemin, rapport):
    """Règle 2. Renvoie le type attendu, ou None si l'emplacement est invalide."""
    parties = chemin.relative_to(rapport.racine).parts
    if chemin.stem == NOM_RESERVE:
        rapport.erreur(chemin, "nom", 2, "le nom « index » est réservé aux index générés")
        return None
    if not MOTIF_NOM.match(chemin.stem):
        rapport.erreur(chemin, "nom", 2, "nom de fichier non conforme (minuscules ASCII et tirets)")
        return None
    attendu = len(parties) == 3 if parties[0] == "variables" else len(parties) == 2
    if parties[0] not in TYPES or not attendu:
        rapport.erreur(
            chemin, "emplacement", 2,
            "une fiche doit être à <type>/<nom>.md ou variables/<source>/<nom>.md",
        )
        return None
    return TYPES[parties[0]]


def message_schema(e):
    """Traduit une erreur jsonschema en message lisible par un contributeur."""
    v, attendu, valeur = e.validator, e.validator_value, e.instance
    if v == "not" or (v == "type" and valeur is None):
        return "valeur requise : null (inconnu) n'est permis que dans une fiche en brouillon"
    if v == "type" and attendu == "null":
        return "doit valoir null (pas de relecteur en brouillon ; pas d'établissement si la portée n'est pas locale)"
    if v == "type":
        return f"type attendu : {attendu}, reçu : {valeur!r}"
    if v == "minItems":
        return "liste vide interdite (permise seulement en brouillon, et jamais pour auteurs)"
    if v == "required":
        return "champ(s) obligatoire(s) manquant(s) : " + ", ".join(c for c in attendu if c not in valeur)
    if v == "additionalProperties":
        prevus = set(e.schema.get("properties", {}))
        return "champ(s) non prévu(s) par le schéma : " + ", ".join(sorted(set(valeur) - prevus))
    if v == "enum":
        return f"valeur {valeur!r} non autorisée (choix : {', '.join(str(c) for c in attendu)})"
    if v == "pattern":
        return f"format invalide : {valeur!r}"
    if v == "const":
        return f"doit valoir {attendu!r}"
    if v in ("oneOf", "anyOf"):
        return f"valeur {valeur!r} non autorisée"
    if v == "uniqueItems":
        return "doublon dans la liste"
    if v == "minLength":
        return "texte vide"
    return e.message


def verifier_frontmatter(chemin, fm, type_attendu, rapport):
    """Règles 1 et 2 (type, sous-dossier). Renvoie False si la fiche n'est pas du type de son dossier."""
    if fm.get("type") != type_attendu:
        rapport.erreur(chemin, "type", 2, f"une fiche de ce dossier doit avoir type: {type_attendu}")
        return False
    for e in sorted(Draft202012Validator(schema(type_attendu)).iter_errors(fm), key=str):
        champ = ".".join(str(p) for p in e.absolute_path) or "frontmatter"
        rapport.erreur(chemin, champ, 1, message_schema(e))
    if type_attendu == "variable":
        dossier = chemin.parent.name
        if fm.get("source") != f"sources/{dossier}":
            rapport.erreur(chemin, "source", 2, f"une variable du dossier {dossier}/ doit avoir source: sources/{dossier}")
    return True


def verifier_corps(chemin, fm, corps, rapport):
    """Règles 3, 8 et 9."""
    type_fiche = fm["type"]
    lignes = [l for _, l in lignes_hors_code(corps)]
    premiere = next((l for l in corps.splitlines() if l.strip()), "")
    if premiere != f"# {fm.get('titre')}":
        rapport.erreur(chemin, "titre", 3, "la première ligne du corps doit être « # <titre> », identique au champ titre")

    presentes = [l[3:].strip() for l in lignes if l.startswith("## ")]
    obligatoires = SECTIONS[type_fiche]
    for titre in obligatoires:
        if titre not in presentes:
            rapport.erreur(chemin, f"## {titre}", 3, "section obligatoire manquante")
    ordre = [t for t in presentes if t in obligatoires]
    if ordre != [t for t in obligatoires if t in ordre]:
        rapport.erreur(chemin, "sections", 3, f"sections obligatoires dans le désordre ou en double (attendu : {', '.join(obligatoires)})")

    inconnus = champs_inconnus(fm)
    alerte = any(l.startswith(ALERTE) for l in lignes)
    if inconnus and not alerte:
        rapport.erreur(chemin, ", ".join(inconnus), 3, f"champ inconnu : ajouter l'alerte « > [!WARNING] » puis « {ALERTE} … »")
    if fm.get("statut") in ("relu", "valide") and alerte:
        rapport.erreur(chemin, "statut", 3, "une fiche relue ne doit plus contenir d'alerte « À compléter »")

    ouvert = False
    for numero, ligne in enumerate(corps.splitlines(), 1):
        cloture = CLOTURE.match(ligne)
        if not cloture:
            continue
        if not ouvert and cloture.group(2) != "mermaid":
            rapport.erreur(chemin, f"ligne {numero}", 8, "seuls les blocs de code mermaid sont autorisés (pas de code d'extraction)")
        ouvert = not ouvert
    for numero, ligne in lignes_hors_code(corps):
        if ligne.lstrip().startswith(MARQUEURS_NON_GFM):
            rapport.erreur(chemin, f"ligne {numero}", 8, "syntaxe non GFM (!!!, ???, ===) : utiliser une alerte GitHub")
        if NOTE.match(ligne) and not DATE.search(ligne):
            rapport.erreur(chemin, f"ligne {numero}", 9, "une note de bas de page doit contenir une date AAAA-MM-JJ")


def verifier_liens(chemin, corps, racine, cibles_valides, rapport):
    """Règle 5."""
    texte = "\n".join(l for _, l in lignes_hors_code(corps))
    for cible in liens(texte):
        if "#" in cible:
            rapport.erreur(chemin, cible, 5, "pas d'ancre dans un lien interne : lier la fiche entière")
            continue
        resolu = (chemin.parent / cible).resolve()
        if not resolu.is_relative_to(racine.resolve()):
            rapport.erreur(chemin, cible, 5, "lien hors du dossier de contenu : utiliser une URL GitHub absolue")
        elif resolu not in cibles_valides:
            rapport.erreur(chemin, cible, 5, "la cible doit être une fiche existante (.md) ou la page d'accueil")


def valider(racine):
    rapport = Rapport(racine)
    lues = {}  # identifiant -> (chemin, frontmatter, corps)

    for chemin in fiches(racine):
        type_attendu = verifier_emplacement(chemin, rapport)
        if type_attendu is None:
            continue
        try:
            fm, corps = lire(chemin)
        except FicheIllisible as erreur:
            rapport.erreur(chemin, "frontmatter", 1, str(erreur))
            continue
        if verifier_frontmatter(chemin, fm, type_attendu, rapport):
            lues[identifiant(chemin, racine)] = (chemin, fm, corps)

    cibles_valides = {c.resolve() for c, _, _ in lues.values()} | {(racine / "index.md").resolve()}
    for ident, (chemin, fm, corps) in lues.items():
        verifier_corps(chemin, fm, corps, rapport)
        verifier_liens(chemin, corps, racine, cibles_valides, rapport)

        # Règle 4 : références du frontmatter
        references = [fm.get("source")]
        for cle in ("concepts", "concepts_lies"):
            if isinstance(fm.get(cle), list):
                references += fm[cle]
        for ref in references:
            if isinstance(ref, str) and not (racine / f"{ref}.md").is_file():
                rapport.erreur(chemin, ref, 4, "référence vers une fiche inexistante")

        # Règle 7 : relecteur indépendant, portée identique à la source
        relecteur = fm.get("relecteur")
        auteurs = fm.get("auteurs") if isinstance(fm.get("auteurs"), list) else []
        if isinstance(relecteur, str) and relecteur.lower() in {str(a).lower() for a in auteurs}:
            rapport.erreur(chemin, "relecteur", 7, "le relecteur ne peut pas être un des auteurs")
        if fm["type"] == "variable" and isinstance(fm.get("source"), str) and fm["source"] in lues:
            source = lues[fm["source"]][1]
            for cle in ("portee", "etablissement"):
                if fm.get(cle) != source.get(cle):
                    rapport.erreur(chemin, cle, 7, f"doit être égal à celui de {fm['source']} ({source.get(cle)})")

    # Règle 6 : tableau « Sources disponibles », dans les deux sens
    for ident, (chemin, fm, corps) in lues.items():
        if fm["type"] != "concept":
            continue
        tableau = section(corps, "Sources disponibles")
        liees = {
            identifiant((chemin.parent / c).resolve(), racine.resolve())
            for c in liens(tableau)
            if "#" not in c and (chemin.parent / c).resolve() in cibles_valides
        }
        for var_id, (var_chemin, var_fm, _) in lues.items():
            if var_fm["type"] != "variable":
                continue
            declare = isinstance(var_fm.get("concepts"), list) and ident in var_fm["concepts"]
            if declare and var_id not in liees:
                rapport.erreur(var_chemin, "concepts", 6, f"absente du tableau « Sources disponibles » de {ident}")
            if var_id in liees and not declare:
                rapport.erreur(chemin, "## Sources disponibles", 6, f"{var_id} est dans le tableau mais ne déclare pas {ident}")

    # Règle 10 : aucune adresse e-mail, dans tout le contenu
    for chemin in sorted(racine.rglob("*.md")):
        for numero, ligne in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
            if EMAIL.search(ligne):
                rapport.erreur(chemin, f"ligne {numero}", 10, "adresse e-mail interdite dans un repo public")

    return rapport, len(lues)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--racine", type=Path, default=RACINE_DEFAUT, help="dossier de contenu (défaut : docs)")
    args = parser.parse_args()
    rapport, nombre = valider(args.racine)
    for message in rapport.erreurs:
        print(message)
    if rapport.erreurs:
        print(f"\n{len(rapport.erreurs)} erreur(s).", file=sys.stderr)
        return 1
    print(f"OK : {nombre} fiche(s) valide(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
