# Instructions pour les agents

Repo public de connaissance sur les données de santé du CHU de Brest. L'unité de base est la **variable**. Chaque source est un système d'information du CHU ; une base nationale (PMSI national, SNDS, fichier INSEE…) n'a pas de fiche et n'apparaît que citée dans le texte. Le parcours complet de contribution est dans [CONTRIBUTING.md](CONTRIBUTING.md) : suivez-le, c'est le même que pour les humains.

## Carte

| Chemin | Contenu |
|---|---|
| `docs/concepts/` | fiches concept (sens métier) |
| `docs/variables/<source>/` | fiches variable (réalisation d'un concept dans une source) |
| `docs/sources/` | fiches source (système d'information du CHU) |
| `docs/circuits/` | fiches circuit (diagramme Mermaid) |
| `docs/index.md` | page d'accueil du site (écrite à la main) |
| `schemas/` | JSON Schema de chaque type : source de vérité des champs |
| `modeles/` | modèles de fiche utilisés par `nouvelle_fiche.py` |
| `scripts/` | `nouvelle_fiche.py`, `valider.py`, `generer_index.py` |
| `tests/` | tests pytest de l'outillage, sur `tests/fixtures/valide/` |
| `overrides/`, `zensical.toml` | site Zensical (GitHub Pages) |

## Lire

- Variables d'un concept : les fiches de `docs/variables/` dont le champ `concepts` contient l'identifiant du concept (ex. `concepts/date-deces`), ou le tableau `## Sources disponibles` du concept.
- `null` ou `[]` = inconnu, à compléter (sauf `relecteur`/`date_relecture` avant relecture, et `concepts_lies: []` = aucun concept lié). Ne le traitez jamais comme une valeur.
- `disponibilite` : années civiles, bornes incluses, `fin: en_cours` = toujours alimentée.
- Le statut dit le niveau de confiance : `brouillon` < `relu` < `valide`.

## Commandes

```bash
pip install -r requirements.txt
python scripts/nouvelle_fiche.py <concept|variable|source|circuit> <nom> --auteur <handle> [--source <source>]
python scripts/valider.py
python scripts/generer_index.py   # index du site, jamais commités
pytest -q                         # si vous touchez à l'outillage
```

Lancez `python scripts/valider.py` avant chaque commit ; il doit afficher `OK`.

## Règles impératives

1. **Jamais d'affirmation sans source** : une note de bas de page avec URL et date de consultation, ou « Équipe X, CHU de Brest, communication du AAAA-MM-JJ » pour un savoir local transmis par un humain. Ne fabriquez jamais une URL ou une communication.
2. **Jamais de valeur devinée** : mettez `null` et l'alerte « À compléter ».
3. **Jamais de statut `relu` ou `valide`** : un agent ne relit pas. Ne remplissez jamais `relecteur`.
4. **Auteur** = le handle GitHub de l'humain qui vous mandate, jamais un bot.
5. **Markdown GitHub uniquement** : alertes `> [!NOTE]`/`> [!TIP]`/`> [!WARNING]`, liens relatifs sans ancre, pas de `!!!`, `???`, `===`, pas de `[[wikilink]]`.
6. **Aucun code d'extraction** (SQL, R, Python) dans une fiche ; seul le bloc `mermaid` est permis.
7. **Aucune donnée sensible** : ni donnée patient, ni identifiant, ni nom de serveur, ni chemin interne, ni adresse e-mail.
8. **Ne modifiez pas** les index générés ni les schémas sans demande explicite.
