# Data Note — connaissance sur les données de santé du CHU de Brest

Recueil public de connaissance sur les données de santé du CHU de Brest, structurées dans un premier temps. L'unité de base est la **variable** : pour chacune, ce qu'elle signifie, d'où elle vient, comment elle est alimentée, avec quel délai et quels pièges. Chaque affirmation est sourcée, chaque fiche porte un statut de relecture.

Les fiches sont des fichiers Markdown lisibles partout : sur GitHub, dans Obsidian, sur le site, et par un agent LLM.

- **Site** : <https://chu-brest.github.io/data-note/>
- **Contenu** : [`docs/`](docs/)
- **Contribuer** : [CONTRIBUTING.md](CONTRIBUTING.md) (humains et agents) ; [AGENTS.md](AGENTS.md) pour les agents

## Organisation

| Type de fiche | Dossier | Exemple |
|---|---|---|
| concept | [`docs/concepts/`](docs/concepts/) | date de décès |
| variable | [`docs/variables/<source>/`](docs/variables/) | statut vital dans l'EDS |
| source | [`docs/sources/`](docs/sources/) | EDS du CHU de Brest |
| circuit | [`docs/circuits/`](docs/circuits/) | circuit de l'information sur le décès |

Chaque fiche commence par un frontmatter YAML validé par un schéma ([`schemas/`](schemas/)), suivi de sections fixes selon son type. Le premier domaine documenté est le **décès**.

Périmètre : chaque source est un système d'information du CHU de Brest. Les bases nationales (PMSI national, SNDS, fichier INSEE…) n'ont pas de fiche ; elles sont citées dans le texte, avec une note, quand elles expliquent une donnée du CHU.

Outillage (Python ≥ 3.11) :

```bash
pip install -r requirements.txt
python scripts/nouvelle_fiche.py concept mon-concept --auteur mon-handle   # créer une fiche
python scripts/valider.py                                                  # valider toutes les fiches
python scripts/generer_index.py && zensical serve                          # voir le site en local
```

La CI lance les tests, la validation et la construction du site sur chaque pull request, puis publie le site à chaque fusion sur `main`.

## Lire avec Obsidian

1. Clonez le repo, puis dans Obsidian : **Ouvrir un dossier comme coffre** → choisissez la **racine** du repo.
2. **Paramètres → Fichiers et liens** :
   - désactivez **Utiliser les [[Wikiliens]]** ;
   - **Format des nouveaux liens** : **Chemin relatif au fichier**.
3. C'est tout : le frontmatter s'affiche en propriétés, les alertes `> [!NOTE]` en callouts, les diagrammes Mermaid sont rendus nativement, et les liens relatifs alimentent les rétroliens et la vue graphe.

Conseils :

- Ajoutez `site/` et `tests/` aux **Fichiers exclus** (Paramètres → Fichiers et liens) pour ne pas polluer la recherche.
- Les réglages locaux (`.obsidian/`) ne sont pas versionnés.
- Pour créer une fiche, utilisez quand même `scripts/nouvelle_fiche.py`, puis `scripts/valider.py` avant de proposer vos modifications.
- Les liens écrits dans le frontmatter (source, concepts) restent du texte dans Obsidian et sur GitHub ; ils sont cliquables sur le site.

## Gouvernance

- Toute modification passe par une pull request relue par une personne autre que l'auteur.
- Il est recommandé de protéger la branche `main` (revue obligatoire, CI obligatoire) : c'est ce qui garantit les statuts `relu` et `valide`.
- Le site est déployé par GitHub Actions : dans les paramètres du repo, **Pages → Source : GitHub Actions**.

## Licences

| Quoi | Licence |
|---|---|
| Contenu (`docs/`), modèles de fiche (`modeles/`), documentation du repo (README, CONTRIBUTING, AGENTS) | [CC BY-SA 4.0](LICENSE-CONTENU) |
| Outillage : scripts, schémas, tests, gabarit et configuration du site, workflows | [GPLv3](LICENSE) |

Un contenu tiers reproduit dans une fiche garde sa licence d'origine, indiquée dans sa note de bas de page.
