---
type: variable
titre: "Identifiant du séjour MCO"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/identifiant-sejour]
source: sources/pmsi-mco-snds
table: T_MCOaaB
nom: RSA_NUM
type_donnee: texte
portee: national
etablissement: null
disponibilite: {debut: 2006, fin: en_cours}
---
# Identifiant du séjour MCO

## Description

`RSA_NUM` est le « N° d'index du RSA » dans la table des séjours `T_MCOaaB`[^1] et le « N° séquentiel dans fichier PMSI » dans la table de chaînage `T_MCOaaC`[^2]. Seul, il n'identifie pas un séjour : un séjour MCO est identifié, pour une année de soins donnée, par le couple `ETA_NUM` (numéro FINESS de l'établissement) + `RSA_NUM`[^3].

Ce couple est la clé primaire de `T_MCOaaB`, qui compte une ligne par séjour[^1][^4]. C'est la clé de jointure de toutes les tables des séjours, sauf la table des établissements `T_MCOaaE`, jointe sur `ETA_NUM` seul[^5]. La table `T_MCOaaC` relie chaque séjour à l'identifiant pseudonymisé du patient, `NIR_ANO_17`[^4].

## Valeurs

| Variable | Type et longueur | Libellé dans le schéma |
|---|---|---|
| `RSA_NUM` | chaîne de 10 caractères | N° d'index du RSA[^1] |
| `ETA_NUM` | chaîne de 9 caractères | Numéro FINESS[^1] |

`ETA_NUM` est le FINESS juridique pour les établissements ex-DG, avec des exceptions, et le FINESS géographique pour les établissements ex-OQN[^3].

## Alimentation

Dans l'établissement, le séjour est identifié par le numéro administratif de séjour (NAS) et par le numéro de RSS. Le logiciel DRUIDES de l'ATIH transforme le RSS en résumé de sortie anonyme (RSA), qui ne contient ni le NAS ni le numéro de RSS, mais un numéro d'index servant au chaînage anonyme[^6]. À la réception des fichiers sur la plateforme e-PMSI, un second numéro anonyme et un nouveau numéro d'index sont créés, ce qui rompt le lien avec les données d'amont[^6]. Le PMSI est ensuite versé au SNDS par l'ATIH[^7].

Le détail de ces identifiants successifs est dans la fiche [Identifiant de séjour](../../concepts/identifiant-sejour.md), et le circuit de transmission dans la fiche [PMSI MCO (via le SNDS)](../../sources/pmsi-mco-snds.md).

## Qualité et pièges

> [!WARNING]
> **Ajouter l'année à la clé.** `ETA_NUM` + `RSA_NUM` n'identifie un séjour que pour une année donnée[^3]. Pour compter des séjours sur plusieurs années, la documentation du SNDS ajoute l'année de sortie à la clé[^8].

- **Pas de retour vers l'établissement.** Le RSA ne contient ni le NAS ni le numéro de RSS, et l'index est recréé à la réception sur e-PMSI[^6]. Aucun des documents consultés ne décrit de moyen de retrouver, à partir de `RSA_NUM`, le séjour correspondant dans les fichiers de l'établissement.
- **Tables infra-annuelles.** `RSA_NUM` est régénéré à chaque lot : un même séjour change d'identifiant d'un lot à l'autre[^9]. Joindre les tables d'un même lot.
- **Transmission en double jusqu'en 2017.** L'AP-HP, l'AP-HM et les HCL (ces derniers de 2010 à 2017) ont transmis leur activité MCO sous le FINESS juridique et sous le FINESS géographique ; seuls `ETA_NUM` et, par voie de conséquence, `RSA_NUM` diffèrent entre les deux transmissions[^10]. Écarter l'une des deux, selon l'analyse.
- **Prestations interétablissements.** L'établissement prestataire qui hospitalise le patient produit un RSS propre, aux modes d'entrée et de sortie codés `0`, alors que le séjour de l'établissement demandeur se poursuit[^6]. La documentation du SNDS exclut ces séjours, repérés par `SEJ_TYP` égal à `B` dans `T_MCOaaB`, des requêtes sur les séjours[^11].
- **Séances.** Un même RSA peut regrouper plusieurs séances identiques, même si le guide recommande fortement un RSS par séance[^6]. Pour ces séjours, la durée `SEJ_NBJ` est vide[^1].
- **Séjours contigus.** Depuis 2016, dans tous les établissements multi-sites, un transfert vers un autre établissement de la même entité juridique ouvre un nouveau séjour[^10] : un épisode hospitalier peut compter plusieurs couples `ETA_NUM` + `RSA_NUM`.
- **`SEJ_NUM` n'est pas la clé du séjour.** La table `T_MCOaaC` contient aussi une variable `SEJ_NUM`, de libellé « N° de séjour »[^2]. La documentation du SNDS la décrit, pour le champ SMR, comme un « numéro de séjour ou délai à la date d'entrée »[^12]. Son contenu en MCO n'est pas précisé dans les documents consultés ; la clé de jointure reste `ETA_NUM` + `RSA_NUM`[^5].

## Historique

- **2006** : `ETA_NUM` et `RSA_NUM` figurent dans le schéma de `T_MCOaaB` et de `T_MCOaaC` depuis 2006[^1][^2].
- **2010 à 2017** (HCL) et **jusqu'en 2017** (AP-HP, AP-HM) : transmission en double ; plus de transmission en double à partir de 2018[^10].
- **2016** : la règle selon laquelle un transfert vers un autre établissement de la même entité juridique ouvre un nouveau séjour devient générale pour tous les établissements multi-sites[^10].

[^1]: Schéma formel du SNDS, table T_MCOaaB, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaB.json> (consulté le 2026-12-11).
[^2]: Schéma formel du SNDS, table T_MCOaaC, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaC.json> (consulté le 2026-12-11).
[^3]: Schéma relationnel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/schema_relationnel_snds.html> (consulté le 2026-12-11).
[^4]: L'Essentiel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/essentiel_snds.html> (consulté le 2026-12-11).
[^5]: Requête type dans le PMSI-MCO, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/requete_type_pmsi_mco.html> (consulté le 2026-12-11).
[^6]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^7]: Les bases du SNDS, de l'alimentation à la restitution des données, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/introduction/02-bases-snds.html> (consulté le 2026-12-11).
[^8]: Réaliser une étude sur des données en vie réelle, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/etude_vie_reelle.html> (consulté le 2026-12-11).
[^9]: SNIIRAM/SNDS : PMSI, mise en ligne des données du PMSI infra-annuelles 2026, communiqué du 18 août 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/pmsi/10.SNIIRAM-SNDS-PMSI_infra_annuel_2026-Com18082026.pdf> (consulté le 2026-12-11).
[^10]: Activité en double dans les fichiers PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/activite_en_double.html> (consulté le 2026-12-11).
[^11]: Annexes, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/annexes.html> (consulté le 2026-12-11).
[^12]: Requête type dans le PMSI-SSR, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/pmsi_ssr.html> (consulté le 2026-12-11).
