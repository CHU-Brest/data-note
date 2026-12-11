---
type: source
titre: "PMSI MCO (via le SNDS)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
producteur: "ATIH (base nationale PMSI MCO), restituée dans le SNDS par la Cnam"
portee: national
etablissement: null
acces: "Accès permanent réglementaire ou accès sur projet (Health Data Hub, CESREES, CNIL)"
frequence_maj: annuelle
delai_disponibilite: "Base annuelle de l'année N : autour de l'été N+1 ; lots infra-annuels provisoires en cours d'année (séjours terminés jusqu'en septembre 2026 en ligne le 7 décembre 2026)"
disponibilite: {debut: 2006, fin: en_cours}
---
# PMSI MCO (via le SNDS)

## Description

Le programme de médicalisation des systèmes d'information (PMSI) a été créé en 1983 et rendu obligatoire pour tous les établissements de santé en 1991. Il portait d'abord sur le seul champ MCO (médecine, chirurgie, obstétrique et odontologie[^2]), avant l'ajout des champs SSR, HAD et psychiatrie[^1].

Le recueil MCO couvre l'hospitalisation à temps complet et à temps partiel des établissements de santé publics et privés[^2]. Pour chaque séjour, l'établissement produit un résumé d'unité médicale (RUM) par unité médicale fréquentée ; la suite ordonnée de ces RUM forme le résumé de sortie standardisé (RSS)[^2]. Le RSS est transformé en résumé de sortie anonyme (RSA), enregistrement unique par séjour, par le logiciel DRUIDES de l'ATIH, sous le contrôle du médecin responsable de l'information médicale[^2].

Les fichiers sont télétransmis chaque mois, de façon cumulative, sur la plateforme e-PMSI, puis validés par l'établissement et par l'agence régionale de santé (ARS)[^2][^3]. Les fichiers validés alimentent une base nationale du PMSI MCO, constituée sous la responsabilité de l'État[^2]. Depuis 2001, un chaînage anonyme relie les séjours d'un même patient, grâce à un numéro calculé à partir du numéro d'assuré (ouvrant droit), de la date de naissance et du sexe[^2].

Cette fiche décrit le PMSI MCO tel que restitué dans le Système national des données de santé (SNDS). Le SNDS chaîne les données de l'Assurance maladie, du PMSI et des causes médicales de décès ; la Cnam et le Health Data Hub en sont responsables de traitement conjoints[^4]. Le PMSI y est alimenté par l'ATIH[^5]. Chaque patient y est repéré par un pseudonyme, obtenu en appliquant au NIR un procédé cryptographique irréversible (FOIN)[^4].

```mermaid
flowchart LR
  A["RUM<br/>un par unité médicale"] --> B["RSS<br/>séjour complet"]
  B --> C["RSA anonyme<br/>DRUIDES"]
  C --> D["e-PMSI<br/>validation établissement puis ARS"]
  D --> E["Base nationale PMSI MCO<br/>ATIH"]
  E --> F["SNDS<br/>tables T_MCOaa*"]
```

## Tables

Les tables sont nommées `T_MCOaaX`, où `aa` est l'année sur deux caractères et `X` identifie la table[^6]. La table d'une année contient les séjours **terminés** au cours de cette année : `T_MCO16B` ne contient que des séjours terminés en 2016[^1]. Les tables infra-annuelles portent en plus un numéro de lot, sur le modèle `T_MCO26_06C`[^7].

| Table | Contenu utile | Granularité |
|---|---|---|
| `T_MCOaaB` | description du séjour : diagnostics principal et relié, GHM, âge, sexe, résidence, modes d'entrée et de sortie, mois et année de sortie, durée[^6] | une ligne par séjour[^6] |
| `T_MCOaaC` | chaînage : identifiant pseudonymisé du patient `NIR_ANO_17`, dates exactes d'entrée et de sortie, codes retour du chaînage[^8][^9] | une ligne par patient et par séjour[^8] |
| `T_MCOaaUM` | unités médicales fréquentées (RUM) : type d'unité, diagnostics principal et relié de l'unité[^6] | une ou plusieurs lignes par séjour[^10] |
| `T_MCOaaD` | diagnostics associés significatifs[^6] | une ligne par diagnostic associé[^6] |
| `T_MCOaaA` | actes CCAM[^6] | une ligne par acte[^6] |
| `T_MCOaaE` | établissements[^6] | une ligne par `ETA_NUM`[^8] |

Un séjour est identifié par le couple `ETA_NUM` (numéro FINESS) + `RSA_NUM` (numéro du RSA) : c'est la clé de jointure de toutes ces tables, sauf `T_MCOaaE`, jointe sur `ETA_NUM` seul[^6]. `ETA_NUM` est le FINESS juridique pour les établissements ex-DG (avec des exceptions) et le FINESS géographique pour les établissements ex-OQN[^9]. `T_MCOaaC` est la seule table qui porte l'identifiant du patient ; `NIR_ANO_17` y est égal à `BEN_NIR_PSA`, ce qui relie les séjours aux soins de ville du même bénéficiaire[^8][^9]. Les pièges de cet identifiant sont décrits dans la fiche [Identifiant du séjour MCO](../variables/pmsi-mco-snds/identifiant-sejour.md).

## Repérer un décès

Le PMSI MCO signale un décès par le mode de sortie du séjour ([Mode de sortie du séjour MCO](../variables/pmsi-mco-snds/mode-sortie.md)) et en donne la date par la date de sortie ([Date de sortie du séjour MCO](../variables/pmsi-mco-snds/date-sortie.md)).

> [!WARNING]
> Seuls les décès survenus au cours d'un séjour MCO sont captés : le recueil porte sur les patients pris en charge en hospitalisation, et le mode de sortie « décès » signifie que le patient est décédé dans l'unité médicale[^2]. Un décès sans hospitalisation (domicile, établissement médico-social, voie publique) n'y figure donc pas ; un décès au cours d'un séjour SMR (ex-SSR), HAD ou psychiatrique relève des autres champs du PMSI[^11]. Les séjours PMSI n'alimentent pas le référentiel des bénéficiaires du SNDS[^11].

## Accès

- **Accès permanent** : certains organismes chargés d'une mission de service public, listés par décret, ont un accès permanent sur un périmètre défini (niveau d'agrégation, historique)[^12]. Selon la documentation du SNDS, le décret n° 2021-848 du 29 juin 2021 a élargi ces accès permanents aux établissements publics de recherche, « comme l'INSERM, le CNRS ou les CHU »[^4].
- **Accès sur projet** : le responsable de traitement dépose une demande auprès du Health Data Hub ; le CESREES rend un avis, la CNIL autorise, puis, après signature d'une convention, les données sont mises à disposition dans un espace projet (délai indicatif : 2 mois)[^12]. Les méthodologies de référence permettent, dans certains cas, de se passer de l'autorisation de la CNIL et de l'avis du CESREES[^12].
- Sur le portail de la Cnam, les tables du PMSI sont dans la bibliothèque ORAVUE (SAS Enterprise Guide), selon les profils d'accès[^13].

## Délais

- **Établissements** : pour les établissements publics ou assimilés, le recueil mensuel cumulé est transmis à l'ATIH le mois M, validé par l'établissement à M+1 et par l'ARS à M+1,5[^3]. Les établissements ont jusqu'à fin janvier N+1 pour transmettre l'activité complète de l'année N[^14].
- **Base annuelle** : les tables de l'année N sont scellées par l'ATIH en avril N+1 et mises à disposition dans le SNDS autour de l'été N+1[^14]. Exemple : le PMSI annuel 2025 est restitué dans le SNDS depuis le 7 juillet 2026[^13].
- **Base infra-annuelle** : copie de la base nationale à la date de chargement, non exhaustive et non définitive ; en MCO, seuls les séjours terminés sont transmis ; chaque lot annule et remplace le précédent[^15]. Exemples pour 2026 : les lots 1 et 2 (séjours jusqu'en avril et mai 2026) sont annoncés par un communiqué du 18 août 2026[^15] ; le lot 6, qui contient les séjours jusqu'en septembre 2026, est en ligne depuis le 7 décembre 2026[^7]. L'ATIH ne recommande pas l'usage de ces données, faute d'exhaustivité et de contrôle[^14].

> [!WARNING]
> Dans la base infra-annuelle, `RSA_NUM` est régénéré à chaque lot : un même séjour change d'identifiant d'un lot à l'autre. La Cnam conseille de travailler sur le dernier lot chargé[^15].

## Historique

- **1983** : création du PMSI ; **1991** : obligation pour tous les établissements de santé[^1].
- **2001** : mise en œuvre du chaînage anonyme des séjours[^2].
- **Jusqu'en 2017 inclus** : l'AP-HP, l'AP-HM et les HCL (pour les HCL, de 2010 à 2017) ont transmis leur activité MCO en double, sous le FINESS juridique et sous le FINESS géographique ; il n'y a plus de transmission en double à partir de 2018[^10].
- **2006** : première année de données PMSI complètes sur le portail de la Cnam au 9 décembre 2026, qui propose les années 2006 à 2025[^16]. Certaines fiches de la documentation du SNDS indiquent des tables disponibles depuis 2005[^6].
- **2009** : apparition des dates exactes d'entrée et de sortie (`EXE_SOI_DTD`, `EXE_SOI_DTF`) dans `T_MCOaaC`[^17].
- **2016** : création du SNDS par la loi de modernisation du système de santé du 26 janvier 2016, qui généralise le SNIIRAM, déjà enrichi du PMSI[^4]. La même année, la règle selon laquelle un transfert vers un autre site de la même entité juridique ouvre un nouveau séjour devient générale pour tous les établissements multi-sites[^10].
- **Conservation** : les données du SNDS sont conservées 20 ans, puis archivées 10 ans[^4]. Vérifier la profondeur historique disponible au moment de l'étude.

[^1]: Concepts de fonctionnement des PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/concepts_pmsi.html> (consulté le 2026-12-11).
[^2]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^3]: Informations médicales, données de séjours MCO, établissements publics ou assimilés, ATIH. <https://www.atih.sante.fr/recueils/informations-medicales-donnees-de-sejours-mco-etablissements-publics-ou-assimiles> (consulté le 2026-12-11).
[^4]: Qu'est-ce que le SNDS ?, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/01-snds.html> (consulté le 2026-12-11).
[^5]: Les bases du SNDS, de l'alimentation à la restitution des données, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/02-bases-snds.html> (consulté le 2026-12-11).
[^6]: Requête type dans le PMSI-MCO, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/requete_type_pmsi_mco.html> (consulté le 2026-12-11).
[^7]: Actus produits, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/cnam/actualites/actus_produits/> (consulté le 2026-12-11).
[^8]: L'Essentiel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/essentiel_snds.html> (consulté le 2026-12-11).
[^9]: Schéma relationnel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/schema_relationnel_snds.html> (consulté le 2026-12-11).
[^10]: Activité en double dans les fichiers PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/activite_en_double.html> (consulté le 2026-12-11).
[^11]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^12]: Comment accéder au SNDS ?, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/03-acces-snds.html> (consulté le 2026-12-11).
[^13]: SNIIRAM/SNDS : PMSI, mise en ligne des données du PMSI annuel 2025 et nouveautés 2025, communiqué du 7 juillet 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/pmsi/05.SNIIRAM-SNDS-PMSI_annuel_2025-Com07072026.pdf> (consulté le 2026-12-11).
[^14]: Réaliser une étude sur des données en vie réelle, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/etude_vie_reelle.html> (consulté le 2026-12-11).
[^15]: SNIIRAM/SNDS : PMSI, mise en ligne des données du PMSI infra-annuelles 2026, communiqué du 18 août 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/pmsi/10.SNIIRAM-SNDS-PMSI_infra_annuel_2026-Com18082026.pdf> (consulté le 2026-12-11).
[^16]: DCIR, PMSI, causes de décès : tableau des chargements, situation au 9 décembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/actualites/actus_produits/DCIR_PMSI_CDD_TABLEAU_DES_CHARGEMENTS_2026_12_09.xlsx> (consulté le 2026-12-11).
[^17]: Schéma formel du SNDS, table T_MCOaaC, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaC.json> (consulté le 2026-12-11).
