---
type: variable
titre: "Mode de sortie du séjour MCO"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/statut-vital]
source: sources/pmsi-mco-snds
table: T_MCOaaB
nom: SOR_MOD
type_donnee: code
portee: national
etablissement: null
disponibilite: {debut: 2006, fin: en_cours}
---
# Mode de sortie du séjour MCO

## Description

`SOR_MOD` est le mode de sortie du champ PMSI MCO, dans la table des séjours `T_MCOaaB`[^1]. Cette table compte une ligne par séjour, identifié par `ETA_NUM` + `RSA_NUM`[^2]. La valeur `9` identifie les séjours terminés par un décès[^3]. Pour un séjour passé dans plusieurs unités médicales, le mode de sortie du RSA est celui de la dernière unité fréquentée[^4].

La variable renseigne donc le statut vital **à la sortie d'un séjour MCO**, et non le statut vital d'une personne à une date donnée.

## Valeurs

Chaîne de caractères, nomenclature `MS_SOR_V`[^5]. Signification des codes selon le guide méthodologique MCO de l'ATIH[^4] :

| Code | Signification |
|---|---|
| `0` | transfert provisoire, pour ou après réalisation d'un acte (prestation inter-établissements) |
| `6` | mutation vers une autre unité médicale de la même entité géographique |
| `7` | transfert définitif vers une autre entité géographique |
| `8` | retour au domicile ou à son substitut |
| `9` | décès : le patient est décédé dans l'unité médicale |

La nomenclature `MS_SOR_V` du SNDS contient aussi les valeurs `-1` (valeur inconnue) et `-2` (sans objet)[^13], reprises dans une fiche de la documentation du SNDS[^6]. Elles ne figurent pas dans le guide méthodologique de l'ATIH[^4].

## Alimentation

Le mode de sortie est renseigné dans chaque RUM par l'établissement ; le RSA, produit par le logiciel DRUIDES sous le contrôle du médecin responsable de l'information médicale, reprend celui du dernier RUM[^4]. Un décès donne toujours lieu à la production d'un RUM : une admission est toujours prononcée, quel que soit le temps écoulé entre l'entrée du patient et son décès[^4]. Le guide précise que cette consigne ne s'applique pas systématiquement aux décès relevant de l'instruction « gradation des soins » : une prise en charge écourtée qui n'a donné lieu qu'à une simple installation du patient dans les locaux, sans mobilisation d'aucun moyen médical, ne doit pas donner lieu à facturation d'un GHS[^4].

Le circuit de transmission jusqu'au SNDS est décrit dans la fiche [PMSI MCO (via le SNDS)](../../sources/pmsi-mco-snds.md).

## Qualité et pièges

> [!WARNING]
> **Seuls les décès survenus pendant un séjour MCO sont captés.** Le recueil porte sur les patients pris en charge en hospitalisation, et le code `9` signifie que le patient est décédé dans l'unité médicale[^4]. Les décès sans hospitalisation (domicile, établissement médico-social, voie publique) sont donc absents ; les décès au cours d'un séjour SMR (ex-SSR), HAD ou psychiatrique relèvent des autres champs du PMSI[^7]. Un code `0`, `6`, `7` ou `8` signifie seulement que le patient est sorti vivant de ce séjour : il ne prouve pas qu'il est vivant ensuite. Les valeurs `-1` et `-2` ne renseignent pas le statut vital.

- **Codes erronés** : des codes de sortie `9` peuvent être attribués par erreur[^7]. Un séjour du même `NIR_ANO_17` postérieur à un séjour terminé par un décès est donc à examiner : code erroné, ou numéro de chaînage partagé par des jumeaux de même sexe ayant le même ouvrant droit[^4].
- **Pas de report dans le référentiel des bénéficiaires** : les séjours PMSI n'alimentent pas `IR_BEN_R`. Un patient décédé à l'hôpital, non affilié au régime général (ou dont la date n'est pas remontée par la base de données opérante des caisses) et sans soins de ville, n'a pas de date de décès dans le référentiel ; c'est le cas d'une partie des décès néonataux et des patients ayant plusieurs pseudo-NIR[^7]. Pour dater un décès, la documentation du SNDS conseille de recenser l'information dans toutes les tables possibles, puis de choisir entre elles (date la plus récente ou priorité entre sources)[^7].
- **Rattacher le décès à une personne** : l'identifiant `NIR_ANO_17` est dans `T_MCOaaC`, à joindre sur `ETA_NUM` + `RSA_NUM` ; pour chaîner les séjours d'un patient, tous les codes retour de cette table doivent valoir 0[^8]. Les filtres de nettoyage de la documentation du SNDS excluent aussi, comme clés de chaînage incorrectes, des valeurs de `NIR_ANO_17` formées de `x` ou de `X`[^10]. Le numéro de chaînage ne distingue pas des jumeaux de même sexe ayant le même ouvrant droit, et il change si la personne change de numéro d'assuré[^4] ; la documentation du SNDS conseille le rang de naissance `RNG_NAI` pour départager après coup des jumeaux de même sexe[^8].
- **Doublons jusqu'en 2017** : l'AP-HP, l'AP-HM et les HCL ont transmis leur activité MCO en double (FINESS juridique et FINESS géographique) jusqu'en 2017 inclus ; sans filtre, leurs séjours, décès compris, sont comptés deux fois[^9].
- **Séjours contigus** : un transfert vers un autre site de la même entité juridique ouvre un nouveau séjour, règle générale pour les établissements multi-sites depuis 2016[^9]. Le décès n'est porté que par le séjour au cours duquel il survient : raisonner au niveau du patient, pas du séjour.
- **Filtres usuels** : les séjours en erreur (GHM commençant par `90`) et les prestations inter-établissements (`ENT_MOD` ou `SOR_MOD` égal à `0`) sont habituellement exclus[^10].
- **Année de la table** : la table d'une année ne contient que les séjours terminés cette année-là[^11] ; un décès de l'année N se trouve donc dans les tables de l'année N.
- **Données infra-annuelles** : non exhaustives et non définitives ; un séjour terminé en début d'année peut n'apparaître que dans un lot ultérieur[^12].

## Historique

- **2006** : `SOR_MOD` figure dans `T_MCOaaB` dès la première année décrite par le schéma formel du SNDS[^5].

[^1]: T_MCOaaB, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/t_mcoaab/> (consulté le 2026-12-11).
[^2]: Requête type dans le PMSI-MCO, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/requete_type_pmsi_mco.html> (consulté le 2026-12-11).
[^3]: Valorisation de l'activité MCO dans le PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/valorisation_mco.html> (consulté le 2026-12-11).
[^4]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^5]: Schéma formel du SNDS, table T_MCOaaB, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaB.json> (consulté le 2026-12-11).
[^6]: Reste à charge après AMO en établissements de santé publics, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/rac_hopital_public.html> (consulté le 2026-12-11).
[^7]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^8]: Schéma relationnel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/schema_relationnel_snds.html> (consulté le 2026-12-11).
[^9]: Activité en double dans les fichiers PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/activite_en_double.html> (consulté le 2026-12-11).
[^10]: L'Essentiel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/essentiel_snds.html> (consulté le 2026-12-11).
[^11]: Concepts de fonctionnement des PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/concepts_pmsi.html> (consulté le 2026-12-11).
[^12]: SNIIRAM/SNDS : PMSI, mise en ligne des données du PMSI infra-annuelles 2026, communiqué du 18 août 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/pmsi/10.SNIIRAM-SNDS-PMSI_infra_annuel_2026-Com18082026.pdf> (consulté le 2026-12-11).
[^13]: Schéma formel du SNDS, nomenclature MS_SOR_V, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/nomenclatures/ORAVAL/MS_SOR_V.csv> (consulté le 2026-12-11).
