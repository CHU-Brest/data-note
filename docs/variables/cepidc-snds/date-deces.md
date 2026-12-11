---
type: variable
titre: "Date de décès (causes médicales de décès, SNDS)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/date-deces]
source: sources/cepidc-snds
table: KI_CCI_R
nom: BEN_DCD_DTE
type_donnee: date
portee: national
etablissement: null
disponibilite: {debut: 2006, fin: en_cours}
---
# Date de décès (causes médicales de décès, SNDS)

## Description

`BEN_DCD_DTE` est la date complète du décès (année, mois et jour) dans la table `KI_CCI_R`, qui compte une ligne par décès[^1]. La même variable figure sur chaque ligne de la table des causes `KI_ECD_R`[^2].

La base couvre les décès survenus en France, métropole et départements d'outre-mer[^1]. Dans `KI_CCI_R`, les dates de décès sont alignées sur celles de l'Insee pour tous les décès survenus en France[^3]. Les décès dont le CépiDc n'a pas reçu le volet médical y figurent aussi, ajoutés à partir des données de l'Insee avec une cause inconnue[^1][^5] : la date de décès est donc disponible pour des décès sans cause connue.

## Valeurs

| Variable | Contenu | Format |
|---|---|---|
| `BEN_DCD_DTE` | date complète du décès | date |
| `BEN_DCD_AME` | année et mois du décès | car(6), AAAAMM |
| `FLX_PER_ANN` | année du décès | car(4) |
| `DCD_FIA_COD` | fiabilité de la date de décès | num(1), table `DS_FIA_V` |

Sources : documentation utilisateurs de la Cnam[^1] et schéma formel du SNDS[^2]. La table `DS_FIA_V` prend deux valeurs : `1` « date réelle », `2` « hypothèse »[^4].

## Alimentation

- La date de décès est portée par le volet médical du certificat, dont les seules informations administratives sont la date de naissance, la date de décès, le sexe et les communes de décès et de domicile ; le volet administratif, nominatif, porte la date et l'heure du décès[^1].
- Sur les certificats papier, le CépiDc contrôle la cohérence des données structurées (par exemple, date de décès postérieure ou égale à la date de naissance) et les compare au bulletin 7 ; les certificats électroniques sont contrôlés au moment de la saisie[^5].
- La synchronisation avec les données de l'état civil de l'Insee complète les décès dont le volet médical manque, supprime les doublons et corrige les variables socio-démographiques ; elle se fait chaque mois en date de réception, puis chaque année en date d'événement[^5].
- Le circuit jusqu'au SNDS est décrit dans la fiche [Causes médicales de décès du CépiDc (via le SNDS)](../../sources/cepidc-snds.md).

## Qualité et pièges

> [!WARNING]
> **La date exacte est un identifiant potentiel.** `BEN_DCD_DTE` n'est restituée que sous les profils qui autorisent le croisement des identifiants potentiels, ou sous les profils dédiés à la date de décès[^6]. Sous les autres profils, seule `BEN_DCD_AME` (année et mois) est disponible, quel que soit le profil[^1].

- **Délai d'environ deux ans** : les décès de 2024 ont été mis à disposition du SNDS en septembre 2026, 21 mois après la fin de l'année[^7]. Cette variable ne convient pas pour connaître un statut vital récent.
- **Décès en France uniquement** : `KI_CCI_R` compte une ligne par décès survenu en France, métropole et départements d'outre-mer[^9][^1]. Un décès survenu à l'étranger n'y figure pas, alors que le [fichier des personnes décédées de l'Insee](../../sources/insee-fichier-deces.md) inclut les décès survenus à l'étranger[^8].
- **Même nom, autres sources** : `BEN_DCD_DTE` existe aussi dans `IR_BEN_R` et `ER_PRS_F`, alimentées par d'autres circuits[^3]. Dans `IR_BEN_R`, la date de décès est forcée au 1er janvier 1600 pour les régimes qui ne la transmettent pas[^1].
- **Rattachement à un patient seulement si le décès est apparié** (`DCD_IDT_TOP` = 1) : 87,07 % des décès de 2024, moins pour les années anciennes (34,27 % en 2006). L'appariement indirect utilise le jour, le mois et l'année de décès, et ne s'applique qu'aux bénéficiaires dont la date de décès est renseignée dans le référentiel. Les décès appariés ne sont pas représentatifs de l'ensemble[^1].
- **Divergences entre sources** : pour dater un décès dans le SNDS, la documentation conseille de recenser la date dans toutes les tables possibles, puis de retenir la plus récente ou d'appliquer une priorité entre sources[^3]. Pour un patient décédé au cours d'un séjour hospitalier, la documentation de la Cnam et du CépiDc indique qu'on peut supposer que la date de fin de séjour s'écarte d'au plus un jour de la date de décès dans plus de 99 % des cas ; elle renvoie à des résultats qu'elle ne détaille pas[^1].
- **Date « hypothèse »** : `DCD_FIA_COD` = 2 signale une date de décès renseignée comme « hypothèse », et non comme « date réelle »[^4]. La documentation de la Cnam et la documentation commune CépiDc-SNDS rangent cette variable parmi celles du certificat adulte[^1][^11].
- **Pas d'heure de décès** : la table ne contient aucune variable d'heure[^2], bien que l'heure figure sur le volet administratif[^1].
- **Année de décès** : `KI_CCI_R` regroupe toutes les années de décès dont le codage est finalisé ; `FLX_PER_ANN` sélectionne l'année de décès[^9].

## Historique

- **2006** : première année de décès disponible dans le SNDS ; au 9 décembre 2026, les années 2006 à 2024 sont chargées[^10].
- Les dates de mise à disposition de chaque année sont dans la fiche [Causes médicales de décès du CépiDc (via le SNDS)](../../sources/cepidc-snds.md).

[^1]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^2]: Schéma formel du SNDS, tables KI_CCI_R et KI_ECD_R, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/Causes%20de%20d%C3%A9c%C3%A8s/KI_CCI_R.json> et <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/Causes%20de%20d%C3%A9c%C3%A8s/KI_ECD_R.json> (consulté le 2026-12-11).
[^3]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^4]: Schéma formel du SNDS, table de valeurs DS_FIA_V, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/nomenclatures/ORAVAL/DS_FIA_V.csv> (consulté le 2026-12-11).
[^5]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^6]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
[^7]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^8]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^9]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^10]: DCIR, PMSI, causes de décès : tableau des chargements, situation au 9 décembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/actualites/actus_produits/DCIR_PMSI_CDD_TABLEAU_DES_CHARGEMENTS_2026_12_09.xlsx> (consulté le 2026-12-11).
[^11]: Documentation commune CépiDc-SNDS, liste des variables des tables des causes de décès, version 4, septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/04.Documentation_commune_CepiDc_SNDS_V4-Sept2026.xlsx> (consulté le 2026-12-11).
