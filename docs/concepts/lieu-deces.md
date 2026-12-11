---
type: concept
titre: "Lieu de décès"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
domaines: [deces]
unite: individu
definition: "Commune, ou pays pour un décès à l'étranger, où survient le décès, désigné par son code officiel géographique."
concepts_lies: [concepts/date-deces, concepts/statut-vital]
---
# Lieu de décès

## Définition

Le lieu de décès est la commune où survient le décès, ou le pays quand le décès survient à l'étranger. Il se désigne par un code du code officiel géographique (COG) de l'INSEE. Au COG, un pays ou territoire étranger porte un code formé de `99` suivi de trois chiffres[^1]. L'unité est l'individu. Le concept prend **une seule valeur** par personne décédée et va de pair avec la [date de décès](date-deces.md).

Le décès est déclaré à la mairie du lieu de décès dans les 24 heures, et c'est elle qui établit l'acte de décès[^2]. Dans le fichier INSEE des personnes décédées, le lieu de décès est celui indiqué sur l'avis de décès, codé selon le COG en vigueur au moment où l'INSEE prend en compte le décès[^3].

Le lieu de décès n'est ni la commune de résidence, ni le type de lieu (domicile, établissement de santé…) : ce sont d'autres concepts (voir « Pièges »).

Le parcours de l'information, de la mairie à l'INSEE et au CépiDc, est décrit dans le [circuit de l'information sur le décès](../circuits/deces.md).

## Sources disponibles

| Variable | Source | Portée | Granularité | Délai | Exhaustivité | Disponibilité |
|---|---|---|---|---|---|---|
| [Lieu de décès (fichier INSEE des personnes décédées)](../variables/insee-fichier-deces/lieu-deces.md) | Fichier des personnes décédées (INSEE) | national | une ligne par décès enregistré[^4] ; code COG de 5 caractères, commune ou pays[^5][^3] | diffusion le mois suivant l'enregistrement par l'INSEE[^4] | non garantie par l'INSEE ; décès à l'étranger inclus[^4] | 1970 – en cours[^4] |
| [Commune de décès (causes médicales de décès, SNDS)](../variables/cepidc-snds/lieu-deces.md) | Causes médicales de décès du CépiDc (via le SNDS) | national | une ligne par décès ; commune = `DCD_DPT_COD` + `DCD_COM_COD`, 3 + 3 caractères, codification SNDS[^6] | 19 à 26 mois après la fin de l'année de décès pour les décès de 2021 à 2024 (décès de 2024 : septembre 2026)[^7] | décès survenus en France, métropole et DOM, seulement[^6] : pas de pays de décès ; commune restituée selon le profil d'accès[^8] | 2006 – en cours[^6] |

## Pièges

> [!WARNING]
> **Le type de lieu de décès est un autre concept, hors pilote.** Savoir si le décès a eu lieu à domicile, dans un établissement de santé, en EHPAD ou sur la voie publique ne relève pas du lieu de décès et n'est pas traité dans ce pilote. Le bulletin que la mairie transmet à l'INSEE comporte le type de lieu de décès, à usage statistique[^2], mais le fichier des personnes décédées ne le diffuse pas[^4]. Dans le SNDS, `KI_CCI_R` le porte dans une variable distincte, `DCD_LIE_COD` (table de valeurs `DS_LIE_V`)[^12][^9].

- **Deux codifications incompatibles.** Le fichier INSEE utilise un code COG de 5 caractères[^5]. La base des causes de décès du SNDS code le département sur 3 caractères et la commune sur 3 caractères ; la Corse y est codée `201` et `202` au lieu de `02A` et `02B`, et tous les départements d'outre-mer `097`[^6]. Un rapprochement demande une table de conversion, et `097` ne distingue pas les départements d'outre-mer.
- **Codes historiques.** Le code INSEE est celui du COG en vigueur quand l'INSEE a pris en compte le décès[^3]. Une commune a pu fusionner ou changer de code depuis : rapprocher le code du COG de l'année correspondante avant toute jointure avec un référentiel géographique récent.
- **Paris, Lyon, Marseille codés par arrondissement.** Constat sur le fichier INSEE de 2025 : 17 052 lignes en `751xx`, 9 792 en `132xx` et 5 789 en `6938x`, aucune en `75056` ni en `13055`, une seule en `69123`[^10]. Regrouper les arrondissements avant une analyse par commune.
- **Décès à l'étranger.** Seul le fichier INSEE les contient[^4], avec un code de pays commençant par `99`[^1] : 7 480 lignes dans le fichier de 2025[^10]. `KI_CCI_R` ne compte que les décès survenus en France[^11].
- **Lieu de décès et lieu de résidence.** Le fichier INSEE ne contient pas la commune de résidence[^4]. `KI_CCI_R` porte, à côté de la commune de décès, la commune et le département de domicile (`BEN_RES_COM`, `BEN_RES_DPT`)[^12]. Une analyse par commune de décès compte les décès là où ils surviennent, et non là où vivaient les personnes : pour rapporter des décès à une population, il faut la commune de résidence.
- **Accès restreint dans le SNDS.** `DCD_COM_COD` est un identifiant potentiel, restitué seulement sous les profils qui autorisent le croisement des identifiants potentiels ou sous ceux dédiés à la commune de décès ; `DCD_DPT_COD` n'en est pas un[^8].
- **Délais très différents.** Le fichier INSEE est diffusé chaque mois[^4] ; les causes de décès de 2024 n'ont été mises à disposition du SNDS qu'en septembre 2026[^7].

[^1]: Codification des pays et territoires étrangers, INSEE. <https://www.insee.fr/fr/information/8658873> (consulté le 2026-12-11).
[^2]: De la déclaration des décès à la publication des statistiques, INSEE. <https://www.insee.fr/fr/statistiques/fichier/1303477/processus_deces.pdf> (consulté le 2026-12-11).
[^3]: Dessin d'enregistrement des fichiers de décès, règle R7, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/dessin_fichier_deces.pdf> (consulté le 2026-12-11).
[^4]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^5]: Métadonnées des fichiers de décès (CSV), INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/metadonnees_deces.zip> (consulté le 2026-12-11).
[^6]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^7]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^8]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
[^9]: Schéma formel du SNDS, table de valeurs DS_LIE_V, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/nomenclatures/ORAVAL/DS_LIE_V.csv> (consulté le 2026-12-11).
[^10]: Fichier des décès, année 2025, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2025.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour la fiche variable).
[^11]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^12]: Schéma formel du SNDS, table KI_CCI_R, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/Causes%20de%20d%C3%A9c%C3%A8s/KI_CCI_R.json> (consulté le 2026-12-11).
