---
type: variable
titre: "Commune de décès (causes médicales de décès, SNDS)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/lieu-deces]
source: sources/cepidc-snds
table: KI_CCI_R
nom: DCD_COM_COD
type_donnee: code
portee: national
etablissement: null
disponibilite: {debut: 2006, fin: en_cours}
---
# Commune de décès (causes médicales de décès, SNDS)

## Description

`DCD_COM_COD` est la commune de décès dans la table `KI_CCI_R`, qui compte une ligne par décès ; elle se lit avec le département de décès `DCD_DPT_COD`[^1]. Pour trouver une commune, il faut toujours indiquer le code du département dans lequel elle se situe[^1] : seul le couple `DCD_DPT_COD` + `DCD_COM_COD` désigne une commune.

La base ne contient que les décès survenus en France, métropole et départements d'outre-mer[^1], et la table ne comporte aucune variable de pays de décès[^7].

## Valeurs

| Variable | Contenu | Format | Table de valeurs |
|---|---|---|---|
| `DCD_DPT_COD` | département de décès | car(3) | `IR_DPT_V` |
| `DCD_COM_COD` | commune de décès | car(3) | `IR_GEO_V` |

Sources : documentation utilisateurs de la Cnam[^1]. La table `IR_GEO_V` a pour clé le couple département (`GEO_DPT_COD`) + commune (`GEO_COM_COD`)[^2].

Le département est codé sur trois positions selon `IR_DPT_V` (`001`, `002`…), avec deux particularités[^1] :

- la Corse-du-Sud est codée `201` et la Haute-Corse `202`, au lieu de `02A` et `02B` ;
- tous les départements d'outre-mer sont codés `097`.

## Alimentation

- Le volet médical du certificat porte le nom et le code postal de la commune de décès ; dans le circuit papier, le bulletin de décès (B7) établi par la mairie contient aussi le lieu de décès[^1].
- La synchronisation du CépiDc avec les données de l'état civil de l'Insee vise notamment à corriger et enrichir les variables socio-démographiques. Elle combine une identification au répertoire national d'identification des personnes physiques et des appariements sur la date et les lieux de décès et de naissance, le sexe et le numéro d'acte[^3].
- Le circuit jusqu'au SNDS est décrit dans la fiche [Causes médicales de décès du CépiDc (via le SNDS)](../../sources/cepidc-snds.md).

## Qualité et pièges

> [!WARNING]
> **Ce n'est pas un code commune Insee à 5 caractères.** Le département suit la codification `IR_DPT_V` (`201`/`202` pour la Corse, `097` pour tous les départements d'outre-mer) et la commune tient sur 3 caractères[^1]. Le lieu de décès du fichier des personnes décédées de l'Insee est, lui, un code de 5 caractères (`LIEUDECES`), comme le code commune de ses métadonnées (par exemple `97411`, Saint-Denis)[^10]. Un rapprochement entre les deux demande une conversion, et le code `097` ne permet pas, à lui seul, de distinguer les départements d'outre-mer.

- **Pas de décès à l'étranger** : `KI_CCI_R` compte une ligne par décès survenu en France[^4]. Le [fichier des personnes décédées de l'Insee](../../sources/insee-fichier-deces.md), lui, inclut les décès survenus à l'étranger[^5].
- **Identifiant potentiel** : `DCD_COM_COD` n'est restituée que sous les profils qui autorisent le croisement des identifiants potentiels, ou sous les profils dédiés à la commune de décès. `DCD_DPT_COD` ne figure pas dans la liste des identifiants potentiels[^6].
- **Commune de décès et commune de résidence** : la table porte aussi la commune et le département de domicile (`BEN_RES_COM`, `BEN_RES_DPT`)[^7], codés de la même façon[^1]. C'est la résidence, et non le lieu de décès, qui sert à l'appariement indirect avec le référentiel des bénéficiaires[^1].
- **Type de lieu de décès** : une variable distincte, `DCD_LIE_COD` (« Lieu du décès », table `DS_LIE_V`), indique le type de lieu : `0` non précisé, `1` domicile, `2` établissement public de santé, `3` établissement privé de santé, `4` EHPAD ou maison de retraite, `5` voie publique, `6` autre lieu ou indéterminé, `7` établissement pénitentiaire (certificat de 2017 uniquement)[^8]. `LIE_LMV_COD` (« Codification du lieu de décès si mort violente ») est propre au certificat adulte[^4]. Le type de lieu de décès relève d'un concept distinct, hors du périmètre de cette fiche.

## Historique

- **2006** : première année de décès disponible dans le SNDS ; au 9 décembre 2026, les années 2006 à 2024 sont chargées[^9].

[^1]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^2]: Schéma formel du SNDS, table de valeurs IR_GEO_V, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/nomenclatures/ORAVAL/IR_GEO_V.json> (consulté le 2026-12-11).
[^3]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^4]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^5]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^6]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
[^7]: Schéma formel du SNDS, table KI_CCI_R, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/Causes%20de%20d%C3%A9c%C3%A8s/KI_CCI_R.json> (consulté le 2026-12-11).
[^8]: Schéma formel du SNDS, table de valeurs DS_LIE_V, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/nomenclatures/ORAVAL/DS_LIE_V.csv> (consulté le 2026-12-11).
[^9]: DCIR, PMSI, causes de décès : tableau des chargements, situation au 9 décembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/actualites/actus_produits/DCIR_PMSI_CDD_TABLEAU_DES_CHARGEMENTS_2026_12_09.xlsx> (consulté le 2026-12-11).
[^10]: Métadonnées des fichiers de décès (CSV), INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/metadonnees_deces.zip> (consulté le 2026-12-11).
