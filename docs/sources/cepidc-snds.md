---
type: source
titre: "Causes médicales de décès du CépiDc (via le SNDS)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
producteur: "CépiDc (Inserm), en collaboration avec l'Insee ; restitué dans le SNDS par la Cnam"
portee: national
etablissement: null
acces: "Accès permanent (portail SNDS, bibliothèque ORAVUE, selon le profil) ou accès sur projet (Health Data Hub, CESREES, CNIL)"
frequence_maj: annuelle
delai_disponibilite: "Base annuelle de l'année de décès N : 19 à 26 mois après la fin de l'année N selon les années récentes (décès 2024 : septembre 2026)"
disponibilite: {debut: 2006, fin: en_cours}
---
# Causes médicales de décès du CépiDc (via le SNDS)

## Description

Le Centre d'épidémiologie sur les causes médicales de décès (CépiDc), unité de service de l'Inserm, produit la base de données statistique des causes médicales de décès en France à partir des volets médicaux des certificats de décès, soit environ 670 000 décès par an[^1]. Ces données sont élaborées en collaboration avec l'Insee et portent sur les décès survenus sur le territoire français, métropole et départements d'outre-mer[^2]. Le CépiDc alimente le Système national des données de santé (SNDS) avec cette base[^1] : le SNDS y trouve, en plus de la date du décès, la cause initiale et l'ensemble des causes de décès[^3].

Cette fiche décrit la base telle que restituée dans le SNDS : deux tables, `KI_CCI_R` et `KI_ECD_R`, couvrant les années de décès 2006 à 2024[^2][^4].

### Circuit de l'information

- **Certificat de décès.** L'autorisation de fermeture du cercueil ne peut être délivrée qu'au vu d'un certificat (article L. 2223-42 du code général des collectivités territoriales, cité par le CépiDc)[^5]. Le certificat comporte un volet administratif nominatif (notamment nom, prénoms, adresse, date et heure du décès) et un volet médical non nominatif, qui porte les causes du décès ; les seules informations administratives du volet médical sont la date de naissance, la date de décès, le sexe, et le nom et le code postal des communes de décès et de domicile[^2].
- **Certificat papier.** Les mairies ont 8 jours après le décès pour envoyer le volet médical fermé à l'ARS avec le bulletin 7 ; l'ARS envoie au plus tard le 10 du mois suivant les certificats reçus, qu'un prestataire numérise pour le CépiDc. Ce circuit peut prendre jusqu'à 4 mois entre la certification et la réception au CépiDc[^5].
- **Certificat électronique (CertDc).** Seul le volet administratif va à la commune ; les données du volet médical sont transférées quasi instantanément de CertDc au CépiDc[^2]. Depuis juin 2022, la certification électronique est obligatoire dans les établissements hospitaliers et médico-sociaux ; en 2024, elle couvre 47 % de la mortalité nationale et 70 % de la mortalité hospitalière[^6]. Le CépiDc précise que cette obligation, en vigueur depuis le 1er juin 2022, comporte des exceptions[^5].
- **Insee.** La mairie envoie le bulletin nominatif 7 bis à l'Insee, qui recherche le NIR du défunt dans le RNIPP et l'enrichit de la date et de la commune de décès[^2].
- **CépiDc.** Il transmet à l'Insee les informations administratives dont il dispose, sans donnée médicale, code les causes médicales en CIM et détermine la cause initiale du décès ; l'Insee lui renvoie des informations administratives et socio-démographiques sur l'ensemble des décès déclarés, qui servent à dédoublonner, compléter et enrichir la base, y compris pour les décès dont le volet médical n'a pas été reçu (2 % des décès)[^2]. Cet alignement sur l'état civil se fait tous les mois en date de réception, puis chaque année en date d'événement[^7].
- **Cnam et SNDS.** Chaque décès est identifié par `DCD_IDT_ENC`, numéro de certificat pseudonymisé une première fois par le CépiDc, une seconde fois à l'arrivée à la Cnam ; les décès sont ensuite appariés indirectement au référentiel des bénéficiaires `IR_BEN_R`[^2].

```mermaid
flowchart LR
  cert["Certificat de décès"] -->|"volet médical papier"| ars["Mairie puis ARS, prestataire de saisie"]
  cert -->|"volet médical CertDc"| cepidc["CépiDc, Inserm : codage CIM-10, cause initiale"]
  ars --> cepidc
  cert -->|"volet administratif"| mairie["Mairie de la commune de décès"]
  mairie -->|"bulletin 7 bis"| insee["Insee : RNIPP"]
  insee <-->|"synchronisation"| cepidc
  cepidc -->|"base annuelle consolidée"| cnam["Cnam : seconde pseudonymisation"]
  cnam -->|"appariement indirect à IR_BEN_R"| snds["SNDS : KI_CCI_R, KI_ECD_R"]
```

## Tables

| Table | Contenu utile | Granularité |
|---|---|---|
| `KI_CCI_R` | circonstances et cause initiale du décès : date, département et commune de décès, département et commune de résidence, sexe, année et mois de naissance, lieu du décès, informations du certificat adulte ou néonatal, variables techniques (support, version et type de certificat, méthode de codage, score de confiance)[^8][^2] | une ligne par décès (`DCD_IDT_ENC`)[^2] |
| `KI_ECD_R` | ensemble des causes mentionnées dans la section « Cause du décès » du certificat, codées en CIM-10[^9] | une ligne par décès, numéro de ligne du certificat et rang de la cause (`DCD_IDT_ENC` + `CER_LIG_NUM` + `ECD_CAU_RNG`)[^2] |

- Les tables regroupent toutes les années : `KI_CCI_R` comporte, pour chaque année de décès (`FLX_PER_ANN`) dont le codage par le CépiDc est finalisé, une ligne par décès survenu en France[^8]. Les tables du PMSI annuel, elles, portent le millésime dans leur nom (`T_MCOAAx`, `AA` étant l'année)[^2].
- Tout identifiant `DCD_IDT_ENC` de l'une des deux tables se retrouve dans l'autre[^2].
- Les tables de valeurs sont dans la bibliothèque ORAVAL ; celles propres aux causes de décès commencent par `DS`[^2].
- Variables documentées : [Date de décès](../variables/cepidc-snds/date-deces.md), [Commune de décès](../variables/cepidc-snds/lieu-deces.md), [Cause initiale de décès](../variables/cepidc-snds/cause-initiale.md), [Causes de décès mentionnées sur le certificat](../variables/cepidc-snds/causes-mentionnees.md).

### Appariement aux données de santé

L'Insee n'envoie pas encore au SNDS le NIR pseudonymisé des personnes décédées[^10]. La documentation du SNDS présente l'appariement indirect comme une solution transitoire, en attendant un appariement direct[^20]. Pour relier les causes de décès aux données de santé, un **appariement indirect** avec le référentiel des bénéficiaires `IR_BEN_R` (et le référentiel archivé `IR_BEN_R_ARC`), mis au point par le CépiDc et adapté au SNDS avec la Cnam, fait correspondre un seul `BEN_IDT_ANO` à un seul `DCD_IDT_ENC`[^2].

- **Critères** : année, mois et jour de décès, sexe, année et mois de naissance, département de résidence et, dans certains cas, commune de résidence. Un appariement sur tous les critères est suivi d'appariements partiels (tous les critères sauf un), l'année de décès devant toujours coïncider. L'algorithme s'applique aux bénéficiaires dont la date de décès est renseignée dans `IR_BEN_R` ou `IR_BEN_R_ARC`, sans recours au PMSI ni au DCIR[^2].
- **Résultat** : pour un décès apparié, `DCD_IDT_TOP` vaut 1 et `BEN_IDT_ANO`, `BEN_IDT_TOP` et, s'il existe, `BEN_NIR_ANO` sont renseignés ; ils sont vides sinon[^2].
- **Taux d'appariement** : 34,27 % des décès de 2006, 62,74 % en 2010, 82,94 % en 2015, 87,34 % en 2018, 87,07 % en 2024[^2].
- **Chaînage** : `BEN_IDT_ANO` permet de retrouver dans `IR_BEN_R` ou `IR_BEN_R_ARC` les couples `BEN_NIR_PSA` + `BEN_RNG_GEM` du bénéficiaire, qui donnent accès au DCIR et au référentiel médicalisé `IR_IMB_R` ; `BEN_NIR_PSA` s'appelle `NIR_ANO_17` dans le PMSI[^2].

> [!WARNING]
> Toutes les causes de décès sont présentes, appariées ou non. Les seuls décès appariés **ne sont pas représentatifs** de l'ensemble des décès : pour des statistiques en population générale, utiliser tous les décès[^2].

## Accès

- **Portail SNDS (accès permanent)** : les deux tables sont dans la bibliothèque ORAVUE, accessible par SAS Enterprise Guide[^2], pour les utilisateurs qui accèdent aux données individuelles bénéficiaires exhaustives (DCIR, PMSI, causes de décès)[^11]. Les profils sont les mêmes que pour le DCIR et le PMSI ; selon le profil, certains identifiants potentiels ne sont pas restitués : date de décès, commune de décès, commune de résidence, mois de naissance[^12]. Par exemple, le profil 108 (notamment ANSP, HAS, CHU, CLCC, Inserm) autorise le croisement des identifiants potentiels, sur la France entière, avec un historique de 19 ans plus l'année en cours[^12]. Cette liste de profils a été mise à jour le 14 novembre 2023 en application du décret SNDS du 29 juin 2021[^12].
- **Accès sur projet** : demande auprès du Health Data Hub, avis du CESREES, autorisation de la CNIL, puis mise à disposition dans un espace projet après signature d'une convention ; les méthodologies de référence permettent, dans certains cas, de se passer de l'autorisation de la CNIL et de l'avis du CESREES[^13].
- **Hors SNDS** : le CépiDc diffuse des statistiques agrégées et un outil de requêtage en open data ; l'accès restreint aux données personnelles se fait dans un environnement conforme au SNDS[^14]. Le CépiDc propose des formulaires de demande ; des données réidentifiantes nécessitent une autorisation de la CNIL[^15].

## Délais

- Pour l'instant, les informations de décès intégrées au SNDS sont des **données annuelles consolidées** par l'Inserm et l'Insee : le statut de traitement `TRT_STA_COD` est toujours « final »[^2]. Seule l'année 2017 a d'abord été chargée en données provisoires[^2]. À l'inverse, le CépiDc met à disposition de Santé publique France, en temps réel, les données brutes reçues, à des fins de veille sanitaire[^1].
- La documentation du SNDS indique un délai de deux ans par rapport à l'année en cours, nécessaire à la consolidation et au chargement[^3]. Selon le CépiDc, les causes de décès de 2021 ont été mises à disposition du SNDS en février 2024 (26 mois après la fin de l'année), celles de 2022 en novembre 2024 (23 mois), de 2023 en juillet 2025 (19 mois) et de 2024 en septembre 2026 (21 mois) ; les données 2025 sont annoncées pour l'été 2027[^16].
- En amont, le circuit papier peut prendre jusqu'à 4 mois entre la certification et la réception au CépiDc[^5].

## Historique

- **1968** : les données sur les causes de décès sont collectées de manière officielle et régulière depuis cette date[^14].
- **1979 à 1999** : codage en CIM-9 ; la CIM-10 est utilisée depuis 2000, avec des systèmes experts de codage automatique (Styx, puis Iris à partir de 2012)[^17][^7].
- **2016** : la loi de modernisation du système de santé crée le SNDS, qui lie le SNIIRAM (enrichi du PMSI) au CépiDc[^18].
- **Chargements dans le SNDS**, par année de décès : 2013 à 2015 en novembre 2017 ; 2006 à 2012 et 2016 en septembre 2020 ; 2017 en mai 2021 (provisoires) puis février 2022 (définitives) ; 2020 en février 2023 ; 2018 et 2019 en décembre 2023 ; 2021 en février 2024 ; 2022 en novembre 2024 ; 2023 le 31 juillet 2025 ; 2024 le 8 septembre 2026[^2].
- **2018** : le modèle de certificat de 2017 entre en vigueur le 1er janvier 2018 (le 2 janvier en électronique) ; le support papier peut encore contenir l'ancien modèle de 1997. Un volet médical complémentaire, électronique uniquement, existe depuis 2018[^2].
- **2018, 2019 et depuis 2021** : une partie des causes est codée par des algorithmes d'apprentissage profond, en complément du codage manuel et automatique ; les années 2018 et 2019 ont été codées ainsi pour être rattrapées[^2].
- **1er juin 2022** : la certification électronique devient obligatoire, sauf exceptions[^5], dans les établissements hospitaliers et médico-sociaux[^6].
- **Décès de 2023** : nouvelles variables `DCD_MAI_INJ` (traumatisme principal) et `DCD_VER_COD` (version du codage) ; l'état matrimonial devient la situation conjugale et l'activité professionnelle change de modalités[^19].
- **1er janvier 2025** : le certificat néonatal est remplacé par un certificat de décès infantile (moins d'un an) ; quelques certificats infantiles figurent déjà parmi les décès de 2024 (`TYP_CER_COD` = 3)[^11].

[^1]: Missions, CépiDc (Inserm). <https://www.cepidc.inserm.fr/le-cepidc/missions> (consulté le 2026-12-11).
[^2]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^3]: Les bases du SNDS, de l'alimentation à la restitution des données, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/02-bases-snds.html> (consulté le 2026-12-11).
[^4]: DCIR, PMSI, causes de décès : tableau des chargements, situation au 9 décembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/actualites/actus_produits/DCIR_PMSI_CDD_TABLEAU_DES_CHARGEMENTS_2026_12_09.xlsx> (consulté le 2026-12-11).
[^5]: Comment sont collectées les données ?, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/comment-sont-collectees-les-donnees> (consulté le 2026-12-11).
[^6]: Mortalité, Surveillance syndromique SurSaUD, Santé publique France. <https://www.santepubliquefrance.fr/surveillance-syndromique-sursaud-R/mortalite> (consulté le 2026-12-11).
[^7]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^8]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^9]: KI_ECD_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_ecd_r/> (consulté le 2026-12-11).
[^10]: Documentation commune CépiDc-SNDS, liste des variables des tables des causes de décès, version 4, septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/04.Documentation_commune_CepiDc_SNDS_V4-Sept2026.xlsx> (consulté le 2026-12-11).
[^11]: SNDS : Causes médicales de décès, mise à disposition des données de 2024, communiqué du 8 septembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/06.SNDS-Causes_de_d%C3%A9c%C3%A8s_2024-Com20260908.pdf> (consulté le 2026-12-11).
[^12]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
[^13]: Comment accéder au SNDS ?, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/03-acces-snds.html> (consulté le 2026-12-11).
[^14]: Interroger les données de mortalité, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/interroger-les-donnees-de-mortalite> (consulté le 2026-12-11).
[^15]: Je suis un chercheur et/ou j'ai un projet d'étude sur les causes de décès, CépiDc (Inserm). <https://www.cepidc.inserm.fr/je-suis-un-chercheur-etou-jai-un-projet-detude-sur-les-causes-de-deces> (consulté le 2026-12-11).
[^16]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^17]: Classification internationale des maladies (CIM), CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/classification-internationale-des-maladies-cim> (consulté le 2026-12-11).
[^18]: Qu'est-ce que le SNDS ?, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/01-snds.html> (consulté le 2026-12-11).
[^19]: SNDS : Causes médicales de décès, mise à disposition des données de 2023, communiqué du 12 août 2025, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/02.Causes_de_deces_2023-com12082025.pdf> (consulté le 2026-12-11).
[^20]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
