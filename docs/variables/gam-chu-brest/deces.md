---
type: variable
titre: "Enregistrement du décès dans la GAM"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/statut-vital, concepts/date-deces]
source: sources/gam-chu-brest
table: null
nom: null
type_donnee: null
portee: local
etablissement: chu-brest
disponibilite: null
---
# Enregistrement du décès dans la GAM

> [!WARNING]
> À compléter : table, nom, type_donnee, disponibilite

## Description

> [!NOTE]
> Spécifique au CHU de Brest.

La [GAM du CHU de Brest](../../sources/gam-chu-brest.md) enregistre le décès d'un patient sous deux formes distinctes[^1] :

- la **sortie administrative « décès »**, qui clôt le séjour au cours duquel le patient décède au CHU ;
- le **statut vital du patient**, mis à jour par un retour externe issu de l'INSEE, qui peut donc refléter aussi un décès survenu hors du CHU.

Les tables, les colonnes et la date associée à chacune de ces deux informations restent à documenter.

## Valeurs

À compléter : code de la sortie administrative « décès », modalités du statut vital, présence et format d'une date de décès distincte de la date de sortie.

## Alimentation

### Au CHU de Brest

> [!NOTE]
> Spécifique au CHU de Brest.

1. **Décès au CHU.** Le soignant renseigne le décès dans le dossier patient informatisé, avec la date, l'heure et le service ; le décès est inscrit au registre des décès de l'établissement, et cette inscription signale le décès à la GAM[^1].
2. **Contrôle par le DIM.** Le DIM valide les RUM et RSS, où le décès est codé en mode de sortie 9, et contrôle leur cohérence avec la GAM[^1].
3. **Décès hors du CHU.** Le statut vital est mis à jour par un retour externe issu de l'INSEE[^1]. Le canal, la fréquence et la méthode de rapprochement de ce retour restent à documenter.
4. **Vers l'EDS.** La GAM transmet les décès hospitaliers à l'[EDS du CHU de Brest](../../sources/eds-chu-brest.md), qui les combine avec l'appariement au fichier INSEE pour produire son [statut vital](../eds-chu-brest/statut-vital.md)[^1].

### Cadre national

- **Registre des décès.** Dans les établissements publics de santé, les décès sont inscrits sur un registre spécial, transmis dans les vingt-quatre heures au bureau d'état civil de la mairie (art. R. 1112-71 du code de la santé publique)[^4]. La déclaration d'enfant sans vie est aussi enregistrée sur ce registre des décès de l'établissement (art. R. 1112-72)[^5].
- **Registre de suivi des corps.** C'est un registre distinct, prévu à l'article R. 1112-76-1 du même code : il mentionne les informations permettant le suivi du corps des personnes décédées et des enfants pouvant être déclarés sans vie à l'état civil[^2]. L'arrêté du 5 janvier 2007 en fixe le contenu minimal et la conservation[^2]. Ce contenu comprend la date de l'inscription sur le registre des décès des articles R. 1112-71 et R. 1112-72, et le registre est conservé cinquante ans[^2].
- **PMSI MCO.** Le décès donne toujours lieu à la production d'un RUM : une admission est toujours prononcée, quel que soit le temps écoulé entre l'entrée du patient et son décès[^3]. Le mode de sortie est alors codé 9 « Décès » (« Le patient est décédé dans l'unité médicale »), et la date de sortie enregistrée dans le RUM est celle du décès, y compris si des prélèvements d'organes ou de tissus ont lieu à une date ultérieure[^3]. La règle a une exception, décrite dans la section « Qualité et pièges ». Voir [Mode de sortie du séjour MCO](../pmsi-mco-snds/mode-sortie.md).

## Qualité et pièges

> [!WARNING]
> **Sortie « décès » et statut vital ne mesurent pas la même chose.** La sortie administrative « décès » ne couvre que les décès survenus au cours d'un séjour au CHU ; le statut vital peut aussi refléter un décès survenu ailleurs, par le retour de l'INSEE[^1]. Compter les décès par la sortie administrative sous-estime la mortalité des patients du CHU ; utiliser le statut vital sans connaître le canal et la fréquence du retour INSEE ne permet pas de savoir quelle part des décès hors CHU est captée.

- **Patient non décédé ne veut pas dire vivant.** Tant que le canal du retour INSEE n'est pas documenté, un statut vital « vivant » ou non renseigné signifie seulement qu'aucun décès n'a été enregistré dans la GAM.
- **Rapprochement avec le PMSI.** La règle « un décès donne toujours un RUM » connaît une exception : dans le cadre de l'instruction « gradation des soins », une prise en charge écourtée par le décès qui n'a donné lieu qu'à une simple installation du patient, sans mobilisation d'aucun moyen médical, ne doit pas donner lieu à la facturation d'un GHS, et la consigne de production d'un RUM ne s'applique alors pas systématiquement[^3]. Un décès enregistré dans la GAM peut donc ne pas avoir de RUM en mode de sortie 9.
- **Patient entré décédé pour prélèvement d'organes.** Transféré par le SMUR, il a un mode d'entrée propre dans le PMSI, codé `O` (lettre O). Son séjour donne lieu à un RUM, dont le diagnostic principal relève de la catégorie Z52 « Donneurs d'organes et de tissus »[^3]. La façon dont la GAM enregistre ce cas est à vérifier avant tout rapprochement des décès GAM et PMSI.
- **Enfants nés sans vie.** Dans le PMSI, l'enfant né sans vie donne lieu à un RUM à partir de vingt-deux semaines révolues d'aménorrhée ou d'un poids d'au moins cinq cents grammes, avec le mode d'entrée N « Naissance »[^3]. Sa déclaration est enregistrée sur le registre des décès de l'établissement[^5], dont l'inscription signale le décès à la GAM[^1]. Un décompte des décès de la GAM peut donc inclure des enfants nés sans vie : c'est à vérifier.
- **Date.** Dans le PMSI, la date de sortie est la date du décès même si des prélèvements ont lieu plus tard[^3]. Que la date de sortie administrative de la GAM suive la même règle reste à vérifier.

## Historique

À compléter.

[^1]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^2]: Arrêté du 5 janvier 2007 relatif au registre prévu à l'article R. 1112-76-1 du code de la santé publique et portant modification de l'arrêté du 7 mai 2001 relatif aux prescriptions techniques applicables aux chambres mortuaires des établissements de santé, Légifrance. <https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000427777> (consulté le 2026-12-11).
[^3]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^4]: Article R1112-71 du code de la santé publique, Légifrance. <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006908256> (consulté le 2026-12-11).
[^5]: Article R1112-72 du code de la santé publique, Légifrance. <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006908258> (consulté le 2026-12-11).
