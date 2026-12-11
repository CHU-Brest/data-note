"""Lecture des fiches : partagé par nouvelle_fiche, valider et generer_index."""

import datetime
import json
import re
from pathlib import Path

DEPOT = Path(__file__).resolve().parent.parent
RACINE_DEFAUT = DEPOT / "docs"
SCHEMAS = DEPOT / "schemas"
MODELES = DEPOT / "modeles"

# dossier de premier niveau -> valeur du champ `type`
TYPES = {
    "concepts": "concept",
    "variables": "variable",
    "sources": "source",
    "circuits": "circuit",
}

SECTIONS = {
    "concept": ["Définition", "Sources disponibles", "Pièges"],
    "variable": ["Description", "Valeurs", "Alimentation", "Qualité et pièges", "Historique"],
    "source": ["Description", "Tables", "Accès", "Délais", "Historique"],
    "circuit": ["Schéma", "Étapes", "Points d'attention"],
}

MOTIF_NOM = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MOTIF_HANDLE = re.compile(r"^[A-Za-z0-9-]+$")
NOM_RESERVE = "index"


class FicheIllisible(Exception):
    pass


def lire(chemin):
    """Renvoie (frontmatter, corps). Lève FicheIllisible si le frontmatter manque ou est invalide."""
    texte = chemin.read_text(encoding="utf-8")
    if not texte.startswith("---\n"):
        raise FicheIllisible("frontmatter absent (la fiche doit commencer par ---)")
    fin = texte.find("\n---\n", 4)
    if fin == -1:
        raise FicheIllisible("frontmatter non fermé (--- manquant)")
    import yaml

    try:
        donnees = yaml.safe_load(texte[4:fin])
    except yaml.YAMLError as erreur:
        raise FicheIllisible(f"YAML illisible : {erreur}".replace("\n", " "))
    if not isinstance(donnees, dict):
        raise FicheIllisible("le frontmatter n'est pas un dictionnaire YAML")
    return dates_en_texte(donnees), texte[fin + 5 :]


def dates_en_texte(valeur):
    """PyYAML lit 2026-12-11 comme une date : on la remet en texte ISO avant le schéma."""
    if isinstance(valeur, (datetime.date, datetime.datetime)):
        return valeur.isoformat()
    if isinstance(valeur, dict):
        return {cle: dates_en_texte(v) for cle, v in valeur.items()}
    if isinstance(valeur, list):
        return [dates_en_texte(v) for v in valeur]
    return valeur


def schema(type_fiche):
    return json.loads((SCHEMAS / f"{type_fiche}.json").read_text(encoding="utf-8"))


def libelles_domaines():
    """identifiant de domaine -> libellé affiché, lus dans le schéma concept."""
    choix = schema("concept")["properties"]["domaines"]["items"]["oneOf"]
    return {c["const"]: c["title"] for c in choix}


def est_genere(relatif):
    """Index produits par generer_index (non versionnés)."""
    parties = relatif.parts
    if len(parties) == 2 and parties[0] in TYPES and parties[1] == "index.md":
        return True
    return len(parties) == 2 and parties[0] == "domaines"


def est_accueil(relatif):
    return relatif.parts == ("index.md",)


def fiches(racine):
    """Chemins de tous les .md du contenu qui ne sont ni l'accueil ni un index généré."""
    return sorted(
        p
        for p in racine.rglob("*.md")
        if not est_accueil(p.relative_to(racine)) and not est_genere(p.relative_to(racine))
    )


def identifiant(chemin, racine):
    return chemin.relative_to(racine).with_suffix("").as_posix()
