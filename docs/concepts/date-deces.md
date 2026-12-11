---
type: concept
titre: "Date de décès"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
domaines: [deces]
unite: individu
definition: "Jour, mois et année où survient le décès d'une personne."
concepts_lies: [concepts/statut-vital, concepts/lieu-deces]
---
# Date de décès

## Définition

La date de décès est le jour où survient le décès d'une personne. L'unité est l'individu. Le concept prend **une seule valeur** par personne décédée et n'a de sens que si le [statut vital](statut-vital.md) est « décédé ». Il va de pair avec le [lieu de décès](lieu-deces.md).

Les sources ne datent pas le décès de la même façon :

- le fichier INSEE des personnes décédées donne la date au format `AAAAMMJJ`, avec `00` pour un mois ou un jour inconnu et `0000` pour une année inconnue[^1] ;
- le PMSI MCO date le décès par la date de sortie du séjour dont le mode de sortie vaut 9[^2]. La date de sortie enregistrée dans le RUM est alors celle du décès, même si des prélèvements d'organes ou de tissus ont lieu plus tard[^3] ;
- dans le SNDS, les dates des causes médicales de décès sont alignées sur celles de l'INSEE pour les décès survenus en France[^2].

Le parcours de l'information, du constat du décès jusqu'à ces bases, est décrit dans le [circuit de l'information sur le décès](../circuits/deces.md).

## Sources disponibles

| Variable | Source | Portée | Granularité | Délai | Exhaustivité | Disponibilité |
|---|---|---|---|---|---|---|
| [Date de sortie du séjour MCO](../variables/pmsi-mco-snds/date-sortie.md) | PMSI MCO (via le SNDS) | national | séjour MCO ; date au jour `EXE_SOI_DTF` dans `T_MCOaaC`[^4], mois et année seulement dans `T_MCOaaB`[^5] | base annuelle N autour de l'été N+1[^6] | date de décès seulement pour les séjours MCO terminés par un décès (`SOR_MOD` = 9)[^2] | 2009 – en cours au jour ; mois et année seulement de 2006 à 2008[^7] |
| [Date de décès (fichier INSEE des personnes décédées)](../variables/insee-fichier-deces/date-deces.md) | Fichier des personnes décédées (INSEE) | national | une ligne par décès enregistré, date `AAAAMMJJ`, parties inconnues à `00`[^1] | diffusion le mois suivant l'enregistrement par l'INSEE ; un décès peut être enregistré un ou plusieurs mois après sa survenue[^8] | non garantie par l'INSEE (omissions ou erreurs possibles) ; décès à l'étranger inclus[^8] | 1970 – en cours[^8] |
| [Date de décès (causes médicales de décès, SNDS)](../variables/cepidc-snds/date-deces.md) | Causes médicales de décès du CépiDc (via le SNDS) | national | une ligne par décès dans `KI_CCI_R`, date complète `BEN_DCD_DTE`[^9] | 19 à 26 mois après la fin de l'année de décès pour les décès de 2021 à 2024 (décès de 2024 : septembre 2026)[^10] | décès survenus en France, métropole et DOM[^9], y compris ceux dont le volet médical n'a pas été reçu[^9][^11] ; pas les décès à l'étranger[^12] | 2006 – en cours[^9] |
| [Enregistrement du décès dans la GAM](../variables/gam-chu-brest/deces.md) | GAM du CHU de Brest | local | séjour pour la sortie administrative « décès », patient pour le statut vital[^13] ; tables et colonnes à compléter | à compléter | sortie « décès » : décès survenus au CHU[^13] ; date des décès hors CHU à compléter | à compléter |
| Référentiel des bénéficiaires du SNDS (hors pilote) | SNDS, table `IR_BEN_R` | national | bénéficiaire (clé `BEN_NIR_PSA` + `BEN_RNG_GEM`) ; `BEN_DCD_DTE` au jour, `BEN_DCD_AME` année et mois[^14] | mise à jour quotidienne pour les consommants, mensuelle pour les non-consommants[^14] ; délai entre le décès et la mise à jour à compléter | selon le régime ; non alimentée par le PMSI[^2] ; forcée au 1er janvier 1600 quand le régime ne la transmet pas[^9] | à compléter |

## Pièges

> [!WARNING]
> **Plusieurs dates pour un même décès.** La date de décès d'une même personne peut différer, ou manquer, d'une table à l'autre. La documentation du SNDS conseille de recenser la date dans toutes les tables possibles, puis de retenir la plus récente ou d'établir une priorité entre sources[^2]. Écrire la règle retenue dans le protocole de l'étude.

- **Fin de séjour et date de décès.** Pour un patient décédé au cours d'un séjour hospitalier, la Cnam et le CépiDc supposent que la date de fin de séjour s'écarte d'au plus un jour de la date de décès dans plus de 99 % des cas. Ils ont utilisé cette hypothèse, pour remplacer la date absente du référentiel, dans un appariement d'essai sur les décès de 2013 à 2015 ; l'appariement mis en œuvre dans le SNDS n'utilise ni le DCIR ni le PMSI[^9].
- **PMSI : la date au jour est dans `T_MCOaaC`.** La table des séjours `T_MCOaaB` ne contient que le mois et l'année de sortie[^5]. La date au jour, `EXE_SOI_DTF`, est dans la table `T_MCOaaC`[^4], et seulement depuis 2009[^7].
- **Décès hors hôpital.** Le PMSI et la sortie « décès » de la GAM ne datent que les décès survenus pendant un séjour[^3][^13]. Les autres décès sont datés par le fichier INSEE[^8], les causes médicales de décès ou, dans le SNDS, les tables de l'assurance maladie `IR_BEN_R` et `ER_PRS_F`[^2].
- **Fichier INSEE : date du fichier et date de décès.** Les fichiers sont classés par date d'enregistrement du décès par l'INSEE. Le fichier d'un mois peut contenir des décès plus anciens, et un décès peut n'arriver que le ou les mois suivants[^8]. Filtrer sur la date de décès dans l'ensemble des fichiers, et tenir les derniers mois pour incomplets.
- **Dates partielles.** Dans le fichier INSEE, un mois ou un jour inconnu vaut `00`, une année inconnue `0000`[^1]. Les traiter avant toute conversion en type date.
- **Décès à l'étranger.** Le fichier INSEE les inclut[^8] ; `KI_CCI_R` ne compte que les décès survenus en France[^12].
- **Causes médicales de décès : délai et accès.** Les décès de 2024 ont été mis à disposition du SNDS en septembre 2026[^10]. Selon le profil d'accès, la date précise du décès n'est pas restituée ; `BEN_DCD_AME` fournit l'année et le mois du décès quel que soit le profil[^9].
- **Référentiel : le 1er janvier 1600 n'est pas une date.** C'est la valeur forcée quand le régime ne transmet pas la date de décès au SNDS[^9]. La traiter comme une valeur manquante.
- **Même nom, plusieurs circuits.** `BEN_DCD_DTE` existe dans la table des prestations `ER_PRS_F`, dans le référentiel `IR_BEN_R`[^2] et dans `KI_CCI_R`[^9]. Leur alimentation diffère : flux de remboursement pour `ER_PRS_F`, `ER_PRS_F` et base de données opérante pour `IR_BEN_R`, alignement sur l'INSEE pour `KI_CCI_R`[^2]. Préciser la table d'origine de chaque date.

### Au CHU de Brest

> [!NOTE]
> Spécifique au CHU de Brest.

La GAM porte la sortie administrative « décès » et un statut vital mis à jour par un retour externe issu de l'INSEE[^13]. La date associée à chacune, et le fait que la date de sortie administrative suive ou non la règle du PMSI (date de sortie = date du décès), restent à documenter : voir [Enregistrement du décès dans la GAM](../variables/gam-chu-brest/deces.md).

[^1]: Dessin d'enregistrement des fichiers de décès, règle R6, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/dessin_fichier_deces.pdf> (consulté le 2026-12-11).
[^2]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^3]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^4]: T_MCOaaC, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/t_mcoaac/> (consulté le 2026-12-11).
[^5]: T_MCOaaB, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/t_mcoaab/> (consulté le 2026-12-11).
[^6]: Réaliser une étude sur des données en vie réelle, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/etude_vie_reelle.html> (consulté le 2026-12-11).
[^7]: Schéma formel du SNDS, table T_MCOaaC, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaC.json> (consulté le 2026-12-11).
[^8]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^9]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^10]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^11]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^12]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^13]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^14]: IR_BEN_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ir_ben_r/> (consulté le 2026-12-11).
