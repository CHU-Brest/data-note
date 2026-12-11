"""Tests de l'outillage : on lance les commandes comme un contributeur, sur une copie de la fixture."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

DEPOT = Path(__file__).resolve().parent.parent
FIXTURE = DEPOT / "tests" / "fixtures" / "valide"


def lancer(script, *args):
    return subprocess.run(
        [sys.executable, str(DEPOT / "scripts" / script), *map(str, args)],
        capture_output=True, text=True,
    )


@pytest.fixture
def racine(tmp_path):
    cible = tmp_path / "docs"
    shutil.copytree(FIXTURE, cible)
    return cible


def remplacer(racine, fichier, avant, apres):
    chemin = racine / fichier
    texte = chemin.read_text(encoding="utf-8")
    assert avant in texte, f"{avant!r} absent de {fichier}"
    chemin.write_text(texte.replace(avant, apres, 1), encoding="utf-8")


def ecrire(racine, fichier, texte):
    chemin = racine / fichier
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def copier(racine, depuis, vers):
    ecrire(racine, vers, (racine / depuis).read_text(encoding="utf-8"))


CONCEPT = "concepts/concept-a.md"
VARIABLE = "variables/source-nationale/variable-a.md"
NATIONALE = "sources/source-nationale.md"
LOCALE = "sources/source-locale.md"
CIRCUIT = "circuits/circuit-a.md"
LIEN_SOURCE = "(../../sources/source-nationale.md)"

# (identifiant du cas, mutation, fichier attendu dans le message, règle attendue)
CAS = [
    # Règle 1 : frontmatter et schéma
    ("frontmatter-absent", lambda r: ecrire(r, "concepts/sans-fm.md", "# X\n"), "concepts/sans-fm.md", 1),
    ("frontmatter-illisible", lambda r: ecrire(r, "concepts/illisible.md", "---\ntype: [\n---\n# X\n"), "concepts/illisible.md", 1),
    ("champ-hors-schema", lambda r: remplacer(r, CONCEPT, "unite: individu\n", "unite: individu\ninconnu: 1\n"), CONCEPT, 1),
    ("null-hors-brouillon", lambda r: remplacer(r, CONCEPT, "definition: Un concept de test.", "definition: null"), CONCEPT, 1),
    ("liste-vide-hors-brouillon", lambda r: remplacer(r, CIRCUIT, "concepts: [concepts/concept-a]", "concepts: []"), CIRCUIT, 1),
    ("relu-sans-relecteur", lambda r: remplacer(r, CIRCUIT, "relecteur: relecteur-b", "relecteur: null"), CIRCUIT, 1),
    ("relu-sans-date", lambda r: remplacer(r, CIRCUIT, "date_relecture: 2026-12-11", "date_relecture: null"), CIRCUIT, 1),
    ("date-mal-formee", lambda r: remplacer(r, CIRCUIT, "date_relecture: 2026-12-11", 'date_relecture: "11/12/2026"'), CIRCUIT, 1),
    ("relecteur-en-brouillon", lambda r: remplacer(r, LOCALE, "relecteur: null", "relecteur: relecteur-b"), LOCALE, 1),
    ("local-sans-etablissement", lambda r: remplacer(r, LOCALE, "etablissement: chu-brest", "etablissement: null"), LOCALE, 1),
    ("national-avec-etablissement", lambda r: remplacer(r, NATIONALE, "etablissement: null", "etablissement: chu-brest"), NATIONALE, 1),
    ("reference-mauvais-type", lambda r: remplacer(r, VARIABLE, "concepts: [concepts/concept-a]", "concepts: [sources/source-nationale]"), VARIABLE, 1),
    # Règle 2 : emplacement
    ("nom-non-conforme", lambda r: copier(r, CONCEPT, "concepts/Mauvais_Nom.md"), "concepts/Mauvais_Nom.md", 2),
    ("nom-index-reserve", lambda r: copier(r, VARIABLE, "variables/source-nationale/index.md"), "variables/source-nationale/index.md", 2),
    ("mauvais-dossier", lambda r: copier(r, CONCEPT, "sources/concept-x.md"), "sources/concept-x.md", 2),
    ("variable-sans-sous-dossier", lambda r: copier(r, VARIABLE, "variables/variable-x.md"), "variables/variable-x.md", 2),
    ("dossier-inconnu", lambda r: copier(r, CONCEPT, "autre/concept-x.md"), "autre/concept-x.md", 2),
    ("sous-dossier-different-de-la-source", lambda r: copier(r, VARIABLE, "variables/source-locale/variable-b.md"), "variables/source-locale/variable-b.md", 2),
    # Règle 3 : corps
    ("h1-different-du-titre", lambda r: remplacer(r, CONCEPT, "# Concept A", "# Autre titre"), CONCEPT, 3),
    ("section-manquante", lambda r: remplacer(r, CONCEPT, "## Pièges\n", ""), CONCEPT, 3),
    ("sections-desordre", lambda r: remplacer(r, VARIABLE, "## Valeurs\n\n## Alimentation", "## Alimentation\n\n## Valeurs"), VARIABLE, 3),
    ("champ-inconnu-sans-alerte", lambda r: remplacer(r, LOCALE, "> [!WARNING]\n> À compléter : producteur, acces, frequence_maj, delai_disponibilite, disponibilite\n", ""), LOCALE, 3),
    ("alerte-dans-fiche-relue", lambda r: remplacer(r, CONCEPT, "# Concept A\n", "# Concept A\n\n> [!WARNING]\n> À compléter : rien\n"), CONCEPT, 3),
    # Règle 4 : références du frontmatter
    ("reference-inexistante", lambda r: remplacer(r, CONCEPT, "concepts_lies: []", "concepts_lies: [concepts/inexistant]"), CONCEPT, 4),
    # Règle 5 : liens du corps
    ("lien-casse", lambda r: remplacer(r, VARIABLE, LIEN_SOURCE, "(../../sources/absente.md)"), VARIABLE, 5),
    ("lien-avec-ancre", lambda r: remplacer(r, VARIABLE, LIEN_SOURCE, "(../../sources/source-nationale.md#tables)"), VARIABLE, 5),
    ("lien-hors-contenu", lambda r: remplacer(r, VARIABLE, LIEN_SOURCE, "(../../../README.md)"), VARIABLE, 5),
    ("lien-vers-index-genere", lambda r: (ecrire(r, "sources/index.md", "# Sources\n"), remplacer(r, VARIABLE, LIEN_SOURCE, "(../../sources/index.md)")), VARIABLE, 5),
    # Règle 6 : tableau « Sources disponibles »
    ("variable-absente-du-tableau", lambda r: remplacer(r, CONCEPT, "| [Variable A](../variables/source-nationale/variable-a.md) |", "| Variable A |"), VARIABLE, 6),
    ("variable-liee-sans-declarer", lambda r: ecrire(r, "concepts/concept-b.md", (r / CONCEPT).read_text(encoding="utf-8").replace("Concept A", "Concept B")), "concepts/concept-b.md", 6),
    # Règle 7 : cohérence
    ("portee-differente-de-la-source", lambda r: remplacer(r, VARIABLE, "portee: national\netablissement: null", "portee: local\netablissement: chu-brest"), VARIABLE, 7),
    ("relecteur-auteur-casse", lambda r: remplacer(r, CONCEPT, "relecteur: relecteur-b", "relecteur: Auteur-A"), CONCEPT, 7),
    # Règle 8 : syntaxe
    ("admonition-mkdocs", lambda r: remplacer(r, CONCEPT, "## Pièges\n", "## Pièges\n\n!!! note\n"), CONCEPT, 8),
    ("details-mkdocs", lambda r: remplacer(r, CONCEPT, "## Pièges\n", "## Pièges\n\n??? note\n"), CONCEPT, 8),
    ("onglets-mkdocs", lambda r: remplacer(r, CONCEPT, "## Pièges\n", '## Pièges\n\n=== "Onglet"\n'), CONCEPT, 8),
    ("bloc-de-code", lambda r: remplacer(r, CONCEPT, "## Pièges\n", "## Pièges\n\n```sql\nSELECT 1\n```\n"), CONCEPT, 8),
    # Règle 9 : citations
    ("note-sans-date", lambda r: remplacer(r, CONCEPT, "(consulté le 2026-12-11)", "(consulté hier)"), CONCEPT, 9),
    # Règle 10 : adresses e-mail
    ("email-dans-une-fiche", lambda r: remplacer(r, CONCEPT, "## Pièges\n", "## Pièges\n\nÉcrire à quelqu.un@exemple.fr\n"), CONCEPT, 10),
    ("email-dans-l-accueil", lambda r: remplacer(r, "index.md", "# Accueil\n", "# Accueil\n\nContact : quelqu.un@exemple.fr\n"), "index.md", 10),
]


def test_fixture_valide(racine):
    resultat = lancer("valider.py", "--racine", racine)
    assert resultat.returncode == 0, resultat.stdout
    assert "OK : 5 fiche(s)" in resultat.stdout


@pytest.mark.parametrize("mutation, fichier, regle", [c[1:] for c in CAS], ids=[c[0] for c in CAS])
def test_regle_cassee(racine, mutation, fichier, regle):
    mutation(racine)
    resultat = lancer("valider.py", "--racine", racine)
    assert resultat.returncode == 1
    attendu = [l for l in resultat.stdout.splitlines() if l.startswith(f"{fichier} : ") and f" : règle {regle} : " in l]
    assert attendu, resultat.stdout


@pytest.mark.parametrize("args", [
    ["concept", "nouveau-concept"],
    ["source", "nouvelle-source"],
    ["circuit", "nouveau-circuit"],
    ["variable", "nouvelle-variable", "--source", "source-nationale"],
    ["variable", "nouvelle-variable", "--source", "source-locale"],
], ids=["concept", "source", "circuit", "variable-nationale", "variable-locale"])
def test_nouvelle_fiche_passe_la_validation(racine, args):
    cree = lancer("nouvelle_fiche.py", *args, "--auteur", "auteur-a", "--racine", racine)
    assert cree.returncode == 0, cree.stderr
    resultat = lancer("valider.py", "--racine", racine)
    assert resultat.returncode == 0, resultat.stdout


@pytest.mark.parametrize("args", [
    ["concept", "Mauvais_Nom", "--auteur", "auteur-a"],
    ["concept", "index", "--auteur", "auteur-a"],
    ["concept", "nouveau", "--auteur", "@auteur"],
    ["variable", "nouvelle", "--auteur", "auteur-a", "--source", "inexistante"],
    ["variable", "nouvelle", "--auteur", "auteur-a"],
    ["concept", "concept-a", "--auteur", "auteur-a"],
], ids=["nom-non-conforme", "nom-index", "handle-invalide", "source-inexistante", "source-manquante", "ecrasement"])
def test_nouvelle_fiche_refuse(racine, args):
    resultat = lancer("nouvelle_fiche.py", *args, "--racine", racine)
    assert resultat.returncode != 0
    assert "Erreur" in resultat.stderr or "error" in resultat.stderr


def test_generer_index(racine):
    assert lancer("generer_index.py", "--racine", racine).returncode == 0
    attendus = {
        "concepts/index.md": ["(concept-a.md)"],
        "variables/index.md": ["(source-nationale/variable-a.md)"],
        "sources/index.md": ["(source-locale.md)", "(source-nationale.md)"],
        "circuits/index.md": ["(circuit-a.md)"],
        "domaines/deces.md": ["(../concepts/concept-a.md)"],
    }
    for fichier, liens in attendus.items():
        texte = (racine / fichier).read_text(encoding="utf-8")
        assert texte.count("](") == len(liens), texte
        for lien in liens:
            assert lien in texte

    avant = {p: p.read_text(encoding="utf-8") for p in racine.rglob("*.md")}
    assert lancer("generer_index.py", "--racine", racine).returncode == 0
    assert {p: p.read_text(encoding="utf-8") for p in racine.rglob("*.md")} == avant

    resultat = lancer("valider.py", "--racine", racine)
    assert resultat.returncode == 0, resultat.stdout
