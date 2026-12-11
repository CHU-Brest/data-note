---
type: concept
titre: "Cause initiale de décès"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
domaines: [deces]
unite: individu
definition: "Maladie ou traumatisme qui a déclenché l'évolution morbide conduisant directement au décès, ou circonstances de l'accident ou de la violence qui ont entraîné le traumatisme mortel."
concepts_lies: [concepts/causes-associees-deces, concepts/statut-vital]
---
# Cause initiale de décès

## Définition

L'OMS définit la cause initiale du décès comme « a) la maladie ou le traumatisme qui a déclenché l'évolution morbide conduisant directement au décès, ou b) les circonstances de l'accident ou de la violence qui ont entraîné le traumatisme mortel »[^1]. L'unité est l'individu. Le concept prend **une seule valeur** par décès, un code de la CIM-10[^1].

La cause initiale n'est pas recopiée du certificat, elle est déterminée par le CépiDc à partir des éléments fournis par le médecin[^1]. Dans la partie 1 du volet médical, le médecin décrit l'enchaînement des événements morbides, de la cause immédiate jusqu'à la cause initiale. La partie 2 porte les comorbidités et autres états qui ont contribué au décès sans faire partie de cet enchaînement[^2]. Le CépiDc code en CIM-10 toutes les causes mentionnées, puis applique les règles du volume 2 de la CIM : elles déterminent la cause initiale, en corrigeant au besoin des erreurs ou des incohérences de la chaîne causale déclarée[^3]. Les systèmes experts de codage sont utilisés en France depuis 2000, avec la CIM-10[^3]. Les autres causes écrites relèvent des [causes associées](causes-associees-deces.md).

Le parcours du certificat jusqu'au CépiDc et au SNDS est décrit dans le [circuit de l'information sur le décès](../circuits/deces.md).

## Sources disponibles

| Variable | Source | Portée | Granularité | Délai | Exhaustivité | Disponibilité |
|---|---|---|---|---|---|---|
| [Cause initiale de décès (causes médicales de décès, SNDS)](../variables/cepidc-snds/cause-initiale.md) | Causes médicales de décès du CépiDc (via le SNDS) | national | une ligne par décès dans `KI_CCI_R`, code CIM-10 `DCD_CIM_COD` de 4 caractères au plus[^1] | 19 à 26 mois après la fin de l'année de décès pour les décès de 2021 à 2024 (décès de 2024 : septembre 2026)[^4] | décès survenus en France, métropole et DOM[^1] ; cause `R99` « Pas de certificat » quand le volet médical n'a pas été reçu (11 493 décès en 2024)[^5] | 2006 – en cours[^1] |

## Pièges

> [!WARNING]
> **`R99` signale une cause inconnue, pour deux raisons.** Ce code est attribué quand le CépiDc n'a pas reçu le volet médical, ou quand les informations du médecin ne permettent pas d'identifier une cause initiale[^1]. Les décès sans volet médical sont ajoutés à la base, avec une cause inconnue, lors de l'alignement sur l'état civil de l'INSEE[^3] : 11 493 décès de 2024 sont ainsi codés `R99` « Pas de certificat »[^5]. Les garder au dénominateur, ou les exclure explicitement, avant de calculer une part de décès par cause. La fiche [Cause initiale de décès (causes médicales de décès, SNDS)](../variables/cepidc-snds/cause-initiale.md) explique comment distinguer les deux situations.

- **Causes imprécises.** En 2024, 4,8 % des décès ont une cause inconnue et 16,5 % une cause initiale insuffisamment précise, par exemple un arrêt respiratoire, la sénilité, une insuffisance cardiaque ou une septicémie sans point de départ précisé[^6].
- **Pas le diagnostic principal du dernier séjour.** Dans le PMSI MCO, le diagnostic principal est le problème de santé qui a motivé l'admission dans l'unité médicale, déterminé à la sortie ; un problème de santé inexistant à l'admission et apparu au cours du séjour ne peut jamais être le diagnostic principal[^7]. Le diagnostic principal d'un séjour terminé par un décès n'est donc pas, par définition, la cause du décès : il en diffère, par exemple, quand une complication apparue pendant le séjour a provoqué le décès.
- **Pas forcément la dernière ligne écrite par le médecin.** Les règles de la CIM peuvent corriger la chaîne causale déclarée[^3]. La cause initiale de `KI_CCI_R` ne correspond pas toujours à l'une des causes de `KI_ECD_R` ; elle résulte parfois d'une combinaison de causes[^1].
- **Méthode de codage variable selon les années.** Le CépiDc code une partie des causes par apprentissage profond pour les décès de 2018, de 2019 et depuis 2021[^1]. Pour les décès de 2024, 63,8 % des cas ont été codés automatiquement par le système expert Iris/MUSE, 20,8 % par apprentissage profond et 15,4 % manuellement[^5]. Une série chronologique doit tenir compte de ces changements de méthode, décrits dans la fiche variable.
- **Champ des publications.** `KI_CCI_R` compte les décès survenus en France[^8]. Les analyses nationales de la Drees, de l'Inserm et de Santé publique France sur 2024 portent sur les personnes résidant en France et décédées sur le territoire (641 046 décès)[^6]. Un décompte sur `KI_CCI_R` ne reproduit donc pas exactement les chiffres publiés.
- **Appariement partiel.** Seuls 87,07 % des décès de 2024 sont rattachés à un bénéficiaire du SNDS, et 34,27 % de ceux de 2006 ; les décès appariés ne sont pas représentatifs de l'ensemble. Pour des statistiques de causes en population générale, utiliser tous les décès, appariés ou non[^1].
- **Délai.** Les causes de décès de 2021 à 2024 sont arrivées dans le SNDS 19 à 26 mois après la fin de l'année de décès[^4]. Pour la veille sanitaire, le CépiDc les fournit en continu à Santé publique France[^9] ; le SNDS, lui, ne reçoit que des données annuelles consolidées par l'Inserm et l'INSEE[^1].
- **Accès.** `DCD_CIM_COD` n'est pas restituée sous les profils limités à la commune de résidence, qui n'autorisent pas l'accès aux données médicales[^10].

[^1]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^2]: Les statistiques sur les causes médicales de décès de A à Z, mise à jour du 11 août 2022, CépiDc (Inserm). <https://www.cepidc.inserm.fr/sites/default/files/2022-08/Les%20statistiques%20sur%20les%20causes%20m%C3%A9dicales%20de%20d%C3%A9c%C3%A8s%20de%20A%20%C3%A0%20Z%20.pdf> (consulté le 2026-12-11).
[^3]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^4]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^5]: SNDS : Causes médicales de décès, mise à disposition des données de 2024, communiqué du 8 septembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/06.SNDS-Causes_de_d%C3%A9c%C3%A8s_2024-Com20260908.pdf> (consulté le 2026-12-11).
[^6]: Grandes causes de décès en France : tendances et causes associées en 2024, communiqué de presse du 23 juin 2026, Santé publique France, Drees et Inserm. <https://www.santepubliquefrance.fr/presse/grandes-causes-de-deces-en-france-tendances-et-causes-associees-en-2024> (consulté le 2026-12-11).
[^7]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^8]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^9]: La statistique sur les causes médicales de décès, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/la-statistique-sur-les-causes-medicales-de-deces> (consulté le 2026-12-11).
[^10]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
