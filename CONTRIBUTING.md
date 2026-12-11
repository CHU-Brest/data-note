# Contribuer

Ce guide est le **parcours unique** pour ajouter ou corriger une information, que vous soyez une personne ou un agent. [AGENTS.md](AGENTS.md) le résume pour les agents.

Vous ne pratiquez pas git ? Ouvrez une issue : [proposer une information](https://github.com/CHU-Brest/data-note/issues/new?template=proposer-information.yml) ou [signaler une erreur](https://github.com/CHU-Brest/data-note/issues/new?template=signaler-erreur.yml). Quelqu'un (ou un agent) la transformera en fiche.

## 1. Préparer son poste (une fois)

```bash
pip install -r requirements.txt
```

Le repo est public : configurez git pour utiliser votre adresse e-mail **noreply** GitHub (`Settings → Emails → Keep my email addresses private`), sinon votre adresse apparaîtra dans l'historique.

## 2. Comprendre les quatre types de fiche

| Type | Dossier | Rôle |
|---|---|---|
| concept | `docs/concepts/` | le sens métier, une information par unité d'analyse (ex. date de décès) |
| variable | `docs/variables/<source>/` | la réalisation d'un concept dans une source (ex. statut vital dans l'EDS) |
| source | `docs/sources/` | un système d'information du CHU de Brest (ex. GAM, EDS) |
| circuit | `docs/circuits/` | le parcours de l'information, en diagramme Mermaid |

L'identifiant d'une fiche est son chemin sans extension : `variables/eds-chu-brest/statut-vital`. C'est sous cette forme qu'on la référence dans un frontmatter.

Périmètre : chaque source est un système d'information du CHU de Brest. Les bases nationales (PMSI national, SNDS, fichier INSEE…) n'ont pas de fiche ; elles sont citées dans le texte, avec une note, quand elles expliquent une donnée du CHU.

Le lien entre un concept et ses variables est écrit **une seule fois**, dans le champ `concepts` de la variable. En retour, le concept liste chaque variable dans son tableau `## Sources disponibles`. Le lien entre un concept et un circuit est écrit dans le champ `concepts` du circuit.

## 3. Créer la fiche

```bash
python scripts/nouvelle_fiche.py concept statut-vital --auteur votre-handle
python scripts/nouvelle_fiche.py source eds-chu-brest --auteur votre-handle
python scripts/nouvelle_fiche.py variable statut-vital --source eds-chu-brest --auteur votre-handle
python scripts/nouvelle_fiche.py circuit deces --auteur votre-handle
```

- Le nom : minuscules sans accent, mots séparés par des tirets. `index` est réservé.
- `--auteur` : votre handle GitHub, sans `@`. Un agent indique le handle de l'humain qui l'a mandaté.
- Pour une variable, la source doit déjà exister.

La fiche est créée en `brouillon`, avec un titre provisoire (le nom), des champs à `null` et des consignes en commentaire.

## 4. Remplir la fiche

**Frontmatter**

- Remplacez le titre provisoire, dans le champ `titre` **et** dans la première ligne `# …`, qui doivent rester identiques.
- Une valeur inconnue s'écrit `null` (ou `[]` pour une liste). Ne devinez jamais. C'est permis seulement en `brouillon`, et la fiche garde alors l'alerte :

  ```text
  > [!WARNING]
  > À compléter : table, nom
  ```

  Retirez l'alerte quand plus rien n'est inconnu.
- `null` a un sens normal dans un seul cas : `relecteur` et `date_relecture` avant relecture. De même, `concepts_lies: []` signifie qu'aucun concept n'est lié.
- `disponibilite` : années civiles entières, bornes incluses ; `fin: en_cours` si la source est toujours alimentée.
- Le détail des champs autorisés est dans [`schemas/`](https://github.com/CHU-Brest/data-note/tree/main/schemas).

**Corps**

- Gardez les sections obligatoires du modèle, dans l'ordre, avec leur libellé exact. Vous pouvez ajouter d'autres sections `##`.
- Dans le tableau `## Sources disponibles` d'un concept, chaque variable a une ligne avec un lien relatif vers sa fiche. Une source pas encore documentée peut figurer sans lien. Une cellule inconnue vaut « à compléter ».
- Dans un concept ou un circuit qui décrit aussi le contexte national, ce qui est propre au CHU va sous un titre « Au CHU de Brest » ; dans un diagramme de circuit, dans un sous-graphe Mermaid nommé « CHU de Brest ».

**Format** : Markdown GitHub uniquement.

- Alertes : `> [!NOTE]`, `> [!TIP]`, `> [!WARNING]` seulement. Jamais `!!!`, `???` ou `===` (syntaxe MkDocs, illisible sur GitHub et dans Obsidian).
- Liens vers une autre fiche : lien Markdown relatif vers le fichier, **sans ancre** (`[Date de décès](../concepts/date-deces.md)`). Pas de `[[wikilink]]`. Pour un fichier hors de `docs/`, une URL GitHub complète.
- Seuls les blocs de code `mermaid` sont permis. **Aucun code d'extraction** (SQL, R, Python) : ce repo décrit la connaissance, pas les requêtes.

**Citer ses sources** : toute affirmation vérifiable porte une note de bas de page.

```text
Le fichier est publié chaque mois[^1].

[^1]: Fichiers des personnes décédées, INSEE. <https://www.insee.fr/...> (consulté le 2026-12-11).
```

- Savoir local non publié : `[^2]: Équipe EDS, CHU de Brest, communication du 2026-12-11.`
- Si vous reproduisez un contenu tiers (un tableau, par exemple), ajoutez sa licence dans la note : `Licence : Licence Ouverte 2.0.` Pas de longs passages recopiés.

**Confidentialité** : jamais de donnée patient, d'identifiant, de nom de serveur, de chemin interne ni d'adresse e-mail. Les noms de tables et de colonnes des systèmes du CHU sont publiables.

## 5. Valider

```bash
python scripts/valider.py
```

Chaque erreur nomme le fichier, le champ ou la section, et la règle :

```text
concepts/date-deces.md : definition : règle 1 : valeur requise : null (inconnu) n'est permis que dans une fiche en brouillon
```

| Règle | Ce qui est vérifié |
|---|---|
| 1 | frontmatter conforme au schéma du type |
| 2 | emplacement et nom du fichier ; sous-dossier d'une variable = sa source |
| 3 | titre en H1, sections obligatoires dans l'ordre, alerte « À compléter » |
| 4 | références du frontmatter existantes |
| 5 | liens du corps vers des fiches existantes, sans ancre |
| 6 | tableau « Sources disponibles » cohérent avec les variables |
| 7 | relecteur différent des auteurs |
| 8 | pas de syntaxe MkDocs, pas de bloc de code autre que mermaid |
| 9 | chaque note de bas de page contient une date |
| 10 | aucune adresse e-mail |

Pour voir le site en local :

```bash
python scripts/generer_index.py && zensical serve
```

Les pages d'index sont générées : ne les modifiez pas et ne les commitez pas.

## 6. Proposer (pull request)

Créez une branche, commitez, ouvrez une PR. La CI relance les tests, la validation et la construction du site.

## 7. Faire relire

| Statut | Signification |
|---|---|
| `brouillon` | non relu ; valeurs `null` permises |
| `relu` | une personne autre que les auteurs a vérifié la forme et que chaque citation soutient l'affirmation |
| `valide` | un professionnel du domaine, autre que les auteurs, a vérifié le fond contre les sources primaires |

- C'est **le relecteur** qui renseigne `statut`, `relecteur` (son handle) et `date_relecture`, par une suggestion ou un commit dans la PR, puis approuve.
- Un agent ne relit pas et ne passe jamais une fiche en `relu` ou `valide`.
- Modifier le **fond** d'une fiche `relu` ou `valide` la repasse en `brouillon` (et remet `relecteur` et `date_relecture` à `null`), sauf si son relecteur met à jour ces deux champs dans la même PR.
- Ajouter ou mettre à jour une ligne du tableau `## Sources disponibles` ne modifie pas le fond d'un concept.

## Licence

En contribuant, vous acceptez que vos fiches soient publiées sous [CC BY-SA 4.0](https://github.com/CHU-Brest/data-note/blob/main/LICENSE-CONTENU) et vos contributions à l'outillage sous [GPLv3](https://github.com/CHU-Brest/data-note/blob/main/LICENSE).
