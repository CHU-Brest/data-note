"""Génère les pages d'index du site (non versionnées) à partir des frontmatters.

Usage : python scripts/generer_index.py [--racine docs]
"""

import argparse
import sys
from pathlib import Path

from commun import RACINE_DEFAUT, FicheIllisible, fiches, identifiant, libelles_domaines, lire

TITRES = {"concepts": "Concepts", "variables": "Variables", "sources": "Sources", "circuits": "Circuits"}


def lien(chemin, depuis):
    return chemin.relative_to(depuis).as_posix()


def ligne(fm, cible):
    return f"| [{fm.get('titre')}]({cible}) | {fm.get('statut') or ''} |"


def page(titre, entetes, lignes):
    tableau = ["| " + " | ".join(entetes) + " |", "|" + "---|" * len(entetes)] + lignes
    corps = "\n".join(tableau) if lignes else "_Aucune fiche pour l'instant._"
    return f"# {titre}\n\n<!-- Page générée par scripts/generer_index.py : ne pas modifier. -->\n\n{corps}\n"


def generer(racine):
    lues = []
    for chemin in fiches(racine):
        try:
            fm, _ = lire(chemin)
        except FicheIllisible:
            continue
        lues.append((identifiant(chemin, racine), chemin, fm))
    lues.sort(key=lambda x: x[0])

    ecrits = []
    for dossier, titre in TITRES.items():
        lignes = [
            ligne(fm, lien(chemin, racine / dossier))
            for ident, chemin, fm in lues
            if ident.split("/")[0] == dossier
        ]
        cible = racine / dossier / "index.md"
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(page(titre, ["Fiche", "Statut"], lignes), encoding="utf-8")
        ecrits.append(cible)

    dossier_domaines = racine / "domaines"
    for ancien in dossier_domaines.glob("*.md"):
        ancien.unlink()
    for domaine, libelle in libelles_domaines().items():
        lignes = [
            ligne(fm, "../" + lien(chemin, racine))
            for ident, chemin, fm in lues
            if ident.startswith("concepts/") and domaine in (fm.get("domaines") or [])
        ]
        if lignes:
            dossier_domaines.mkdir(exist_ok=True)
            cible = dossier_domaines / f"{domaine}.md"
            cible.write_text(page(f"Domaine : {libelle}", ["Concept", "Statut"], lignes), encoding="utf-8")
            ecrits.append(cible)
    return ecrits


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--racine", type=Path, default=RACINE_DEFAUT, help="dossier de contenu (défaut : docs)")
    args = parser.parse_args()
    for chemin in generer(args.racine):
        print(f"Écrit : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
