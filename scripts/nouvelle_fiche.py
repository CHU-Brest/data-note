"""Crée une fiche en brouillon à partir du modèle de son type.

Usage : python scripts/nouvelle_fiche.py <type> <nom> --auteur <handle-github> [--source <nom-de-la-source>]
"""

import argparse
import sys
from pathlib import Path

from commun import MODELES, MOTIF_HANDLE, MOTIF_NOM, NOM_RESERVE, RACINE_DEFAUT, TYPES, FicheIllisible, lire

DOSSIERS = {type_fiche: dossier for dossier, type_fiche in TYPES.items()}


def yaml_ou_null(valeur):
    return "null" if valeur is None else valeur


def creer(racine, type_fiche, nom, auteur, source=None):
    """Écrit la fiche et renvoie son chemin. Lève ValueError avec un message lisible."""
    if not MOTIF_NOM.match(nom) or nom == NOM_RESERVE:
        raise ValueError(f"nom « {nom} » invalide : minuscules ASCII et tirets, et « index » est réservé")
    if not MOTIF_HANDLE.match(auteur):
        raise ValueError(f"handle GitHub « {auteur} » invalide (lettres, chiffres, tirets, sans @)")

    valeurs = {"titre": nom, "auteur": auteur}
    if type_fiche == "variable":
        if not source:
            raise ValueError("--source est obligatoire pour une variable")
        fiche_source = racine / "sources" / f"{source}.md"
        if not fiche_source.is_file():
            raise ValueError(f"source inexistante : {fiche_source.relative_to(racine)}")
        try:
            fm_source, _ = lire(fiche_source)
        except FicheIllisible as erreur:
            raise ValueError(f"source illisible : {erreur}")
        valeurs |= {
            "source": source,
            "portee": yaml_ou_null(fm_source.get("portee")),
            "etablissement": yaml_ou_null(fm_source.get("etablissement")),
        }
        chemin = racine / "variables" / source / f"{nom}.md"
    else:
        chemin = racine / DOSSIERS[type_fiche] / f"{nom}.md"

    if chemin.exists():
        raise ValueError(f"la fiche existe déjà : {chemin.relative_to(racine)}")

    texte = (MODELES / f"{type_fiche}.md").read_text(encoding="utf-8")
    for cle, valeur in valeurs.items():
        texte = texte.replace("{{" + cle + "}}", str(valeur))
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")
    return chemin


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("type", choices=sorted(DOSSIERS))
    parser.add_argument("nom", help="identifiant de la fiche, ex. date-deces")
    parser.add_argument("--auteur", required=True, help="votre handle GitHub (ou celui de l'humain qui mandate l'agent)")
    parser.add_argument("--source", help="pour une variable : nom de fichier de sa source, ex. insee-fichier-deces")
    parser.add_argument("--racine", type=Path, default=RACINE_DEFAUT, help="dossier de contenu (défaut : docs)")
    args = parser.parse_args()
    try:
        chemin = creer(args.racine, args.type, args.nom, args.auteur, args.source)
    except ValueError as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1
    print(f"Créée : {chemin}")
    print("Remplacez le titre provisoire (frontmatter et H1), complétez la fiche, puis lancez scripts/valider.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
