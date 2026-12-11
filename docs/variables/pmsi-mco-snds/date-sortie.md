---
type: variable
titre: "Date de sortie du séjour MCO"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/date-deces]
source: sources/pmsi-mco-snds
table: T_MCOaaC
nom: EXE_SOI_DTF
type_donnee: date
portee: national
etablissement: null
disponibilite: {debut: 2009, fin: en_cours}
---
# Date de sortie du séjour MCO

## Description

`EXE_SOI_DTF` est la date de sortie du séjour, dans la table de chaînage `T_MCOaaC`[^1]. Cette table compte une ligne par patient et par séjour et porte l'identifiant pseudonymisé du patient `NIR_ANO_17`[^2] ; elle se joint à la table des séjours `T_MCOaaB` sur `ETA_NUM` + `RSA_NUM`[^3].

Quand le séjour se termine par un décès (`SOR_MOD` égal à `9` dans `T_MCOaaB`, voir [Mode de sortie du séjour MCO](mode-sortie.md)), la date de sortie enregistrée dans le RUM est celle du décès, y compris si des prélèvements d'organes ou de tissus, ou une autopsie médicale, ont lieu à une date ultérieure[^4]. La documentation du SNDS date ainsi les décès du PMSI MCO par la date de sortie des séjours dont le mode de sortie vaut `9`[^5].

> [!WARNING]
> **La date au jour près n'est pas dans la table des séjours.** `T_MCOaaB` ne contient que le mois (`SOR_MOI`) et l'année (`SOR_ANN`) de sortie et la durée du séjour (`SEJ_NBJ`)[^6]. Pour dater un décès au jour près, il faut joindre `T_MCOaaC`.

## Valeurs

`EXE_SOI_DTF` est de type date[^1]. `T_MCOaaC` contient d'autres variables relatives à la sortie[^7] :

| Variable | Libellé dans le schéma | Années présentes |
|---|---|---|
| `EXE_SOI_DTF` | date de sortie (type date) | depuis 2009 |
| `SOR_DAT` | date de sortie (chaîne de caractères) | depuis 2009 |
| `EXE_SOI_AMF` | date de sortie au format année + mois | depuis 2009 |
| `SOR_ANN`, `SOR_MOI` | année de sortie, mois de sortie | 2006 à 2018 |

La fiche « Dates de décès » de la documentation du SNDS désigne `SOR_DAT` pour dater un décès dans le PMSI MCO[^5] ; la requête type de Santé publique France sélectionne `EXE_SOI_DTF` comme date de sortie[^3].

## Alimentation

La date de sortie (jour, mois, année) est saisie dans chaque RUM ; la date de sortie du dernier RUM est la date de sortie du champ MCO[^4]. Dans le SNDS, elle est restituée dans la table de chaînage `T_MCOaaC`, avec la date d'entrée `EXE_SOI_DTD`[^8]. Le circuit de transmission est décrit dans la fiche [PMSI MCO (via le SNDS)](../../sources/pmsi-mco-snds.md).

## Qualité et pièges

> [!WARNING]
> **Une date de décès seulement pour les décès survenus pendant un séjour MCO.** `EXE_SOI_DTF` ne date un décès que si le séjour se termine par le mode de sortie `9`, c'est-à-dire si le patient est décédé dans l'unité médicale ; le recueil ne porte que sur les patients pris en charge en hospitalisation[^4]. Les décès sans hospitalisation (domicile, établissement médico-social, voie publique) n'ont donc pas de date dans cette source ; ceux survenus au cours d'un séjour SMR (ex-SSR), HAD ou psychiatrique relèvent des autres champs du PMSI[^5].

- **Ne pas dater un décès avec `T_MCOaaB` seule** : mois et année de sortie seulement[^6].
- **Deux variables « date de sortie »** : `EXE_SOI_DTF` (type date) et `SOR_DAT` (chaîne de caractères) portent le même libellé[^7]. La documentation consultée ne précise pas si elles peuvent différer : vérifier leur concordance avant usage.
- **Avant 2009** : le schéma de `T_MCOaaC` ne comporte pas de date de sortie au jour près, seulement l'année et le mois[^7].
- **Année de la table** : la table d'une année ne contient que les séjours terminés cette année-là[^9], et le changement d'année civile ne clôt pas un séjour[^4]. Un décès de l'année N se trouve donc dans les tables de l'année N, même si le séjour a commencé en N-1.
- **Prélèvements d'organes après le décès** : la date de sortie reste celle du décès ; les forfaits des prélèvements réalisés les jours suivants sont enregistrés dans le recueil FICHCOMP du séjour achevé le jour du décès[^4].
- **Chaînage** : pour une analyse au niveau du patient, tous les codes retour de `T_MCOaaC` doivent valoir 0[^8], dont `DAT_RET`, contrôle de la date de référence (date d'entrée)[^1]. Les filtres de nettoyage de la documentation du SNDS excluent aussi, comme clés de chaînage incorrectes, des valeurs de `NIR_ANO_17` formées de `x` ou de `X`[^2].
- **Codes de sortie erronés et divergences** : des codes de sortie `9` peuvent être attribués par erreur, et les séjours PMSI n'alimentent pas le référentiel des bénéficiaires ; la date de décès d'une même personne peut donc différer, ou manquer, selon les tables. La documentation du SNDS conseille de recenser toutes les dates, puis de retenir la plus récente ou d'appliquer une priorité entre sources[^5].
- **Données infra-annuelles** : non définitives, et `RSA_NUM` est régénéré à chaque lot[^10] ; joindre `T_MCOaaC` et `T_MCOaaB` d'un même lot.

## Historique

- **2006** : `T_MCOaaC` contient l'année et le mois de sortie (`SOR_ANN`, `SOR_MOI`), présents jusqu'en 2018[^7].
- **2009** : apparition de `EXE_SOI_DTF`, `SOR_DAT` et `EXE_SOI_AMF` dans `T_MCOaaC`[^7].

[^1]: T_MCOaaC, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/t_mcoaac/> (consulté le 2026-12-11).
[^2]: L'Essentiel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/essentiel_snds.html> (consulté le 2026-12-11).
[^3]: Requête type dans le PMSI-MCO, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/requete_type_pmsi_mco.html> (consulté le 2026-12-11).
[^4]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^5]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^6]: T_MCOaaB, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/t_mcoaab/> (consulté le 2026-12-11).
[^7]: Schéma formel du SNDS, table T_MCOaaC, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaC.json> (consulté le 2026-12-11).
[^8]: Schéma relationnel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/schema_relationnel_snds.html> (consulté le 2026-12-11).
[^9]: Concepts de fonctionnement des PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/concepts_pmsi.html> (consulté le 2026-12-11).
[^10]: SNIIRAM/SNDS : PMSI, mise en ligne des données du PMSI infra-annuelles 2026, communiqué du 18 août 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/pmsi/10.SNIIRAM-SNDS-PMSI_infra_annuel_2026-Com18082026.pdf> (consulté le 2026-12-11).
