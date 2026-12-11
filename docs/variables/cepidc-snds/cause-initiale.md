---
type: variable
titre: "Cause initiale de décès (causes médicales de décès, SNDS)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/cause-initiale-deces]
source: sources/cepidc-snds
table: KI_CCI_R
nom: DCD_CIM_COD
type_donnee: code
portee: national
etablissement: null
disponibilite: {debut: 2006, fin: en_cours}
---
# Cause initiale de décès (causes médicales de décès, SNDS)

## Description

`DCD_CIM_COD` est la cause initiale du décès, codée en CIM-10, dans la table `KI_CCI_R`, qui compte une ligne par décès[^1]. L'OMS définit la cause initiale comme « a) la maladie ou le traumatisme qui a déclenché l'évolution morbide conduisant directement au décès, ou b) les circonstances de l'accident ou de la violence qui ont entraîné le traumatisme mortel »[^1].

C'est le CépiDc, et non le médecin certificateur, qui détermine la cause initiale, à partir des éléments du certificat[^1]. Les causes mentionnées sur le certificat sont dans la table `KI_ECD_R` : voir [Causes de décès mentionnées sur le certificat](causes-mentionnees.md).

## Valeurs

- **Format** : chaîne de 4 caractères au plus (car(4))[^1]. Dans la table de valeurs `IR_CIM_V`, les codes s'écrivent sans point (par exemple `I21` et `I219`)[^2].
- **Libellés** : les trois premiers caractères donnent la catégorie, à rapprocher de `CAT_CIM_COD` dans `IR_CCI_V` ; le code complet se rapproche de `CIM_COD` dans `IR_CIM_V`, ou de la table `MS_CIM_V` des diagnostics du PMSI[^1].
- **`R99`** : pathologie inconnue, notamment quand le CépiDc n'a pas reçu le volet médical ou que les informations du médecin ne permettent pas d'identifier une cause initiale[^1]. La documentation de la Cnam indique que `R99` ne figure ni dans `IR_CIM_V` ni dans `MS_CIM_V`[^1] ; la table `IR_CIM_V` publiée dans le schéma formel du SNDS le contient pourtant, avec le libellé « Autres causes de mortalité mal définies et non précisées »[^2]. Dans les deux cas, le libellé ne dit pas si le volet médical a été reçu.

Variables associées dans `KI_CCI_R` :

| Variable | Contenu | Valeurs |
|---|---|---|
| `DCD_CIM_VER` | version de la CIM utilisée | `1` CIM 9, `2` CIM 10, `3` CIM 11[^3] |
| `CER_PRD_TYP` | type de codage | `1` codage Iris automatique, `2` codage manuel, `3` à `6` codage par IA selon le modèle (2018, 2019, 2021), `7` codage IA + Iris, `8` codage IA (depuis 2022)[^4][^1] |
| `PRD_SCR_COF` | score de confiance de la prédiction par IA | de 0,000 à 1,000, pour les types de codage 3 à 8[^4] |
| `DCD_CAU_COD` | recherche de la cause de décès | `1` non, `2` oui, résultats disponibles, `3` oui, résultats non disponibles, `4` recherche médicale, `5` recherche médico-légale (`4` et `5` : certificat de 2017)[^3] |
| `DCD_MAI_INJ` | traumatisme principal, en cas de cause externe | code sur 4 caractères, sans table de valeurs, depuis les décès de 2023[^5] |

## Alimentation

- Le médecin rédige librement les causes du décès sur le volet médical, sans pré-remplissage, selon une recommandation de l'OMS[^6].
- Le CépiDc code en CIM-10 toutes les causes mentionnées, puis applique les règles du volume 2 de la CIM pour déterminer la cause initiale ; ces règles peuvent corriger des erreurs ou incohérences de la chaîne causale déclarée. Le système expert Iris réalise ces deux étapes ; la seconde, avec son moteur MUSE, tient aussi compte des circonstances du décès, de l'âge et du sexe. Des codeurs nosologistes codent les cas complexes et des réseaux de neurones profonds prédisent une partie des certificats[^6].
- Pour les décès de 2024, 63,8 % des cas ont été codés automatiquement par Iris/MUSE, 20,8 % par apprentissage profond et 15,4 % manuellement[^4].
- Un volet médical complémentaire (depuis 2018, électronique uniquement) remplace le premier volet s'il est plus complet ; si les deux se contredisent, seul le complémentaire est retenu[^1].
- Le circuit jusqu'au SNDS est décrit dans la fiche [Causes médicales de décès du CépiDc (via le SNDS)](../../sources/cepidc-snds.md).

## Qualité et pièges

> [!WARNING]
> **`R99` mélange deux situations.** Quand `CER_PRD_TYP` est vide, le CépiDc n'a pas reçu le volet médical et la cause est codée `R99` « Pas de certificat » : 13 980 décès en 2022, 12 850 en 2023, 11 493 en 2024[^7][^5][^4]. Mais `R99` est aussi attribué quand les informations du médecin ne permettent pas d'identifier une cause initiale[^1]. Ne pas exclure ou interpréter les `R99` sans regarder `CER_PRD_TYP`. Cette distinction n'est possible qu'à partir des décès de 2018, hors 2020, car `CER_PRD_TYP` n'est pas renseigné pour les autres années[^1].

- **Méthode de codage variable selon l'année** : une partie des causes est prédite par IA pour 2018, 2019 et depuis 2021 ; `CER_PRD_TYP` est renseigné à partir de 2018, sauf pour 2020[^1]. `CER_PRD_TYP` et `PRD_SCR_COF` permettent d'isoler les causes prédites par IA et leur niveau de confiance[^4].
- **Pas forcément l'une des causes écrites** : la cause initiale de `KI_CCI_R` ne correspond pas systématiquement à l'une des causes de `KI_ECD_R` ; elle résulte parfois d'une combinaison de causes[^1].
- **Pas une simple lecture du certificat** : la cause initiale résulte de l'application des règles de la CIM à la chaîne causale déclarée, et non d'une simple lecture du certificat[^6].
- **Certificat néonatal mal choisi** : sur papier, un médecin peut remplir un certificat néonatal pour un adulte, ou l'inverse ; vérifier l'âge du défunt en plus de `TYP_CER_COD`[^1].
- **Profils d'accès** : `DCD_CIM_COD` n'est pas restituée sous les profils limités à la commune de résidence, qui n'autorisent pas l'accès aux données médicales[^8].
- **Appariement partiel** : seuls les décès appariés (`DCD_IDT_TOP` = 1, 87,07 % des décès de 2024) se relient aux soins ; pour des statistiques de causes en population générale, utiliser tous les décès, appariés ou non[^1].
- **Traumatisme principal** : `DCD_MAI_INJ` peut être renseignée même si la cause initiale retenue n'est pas une cause externe[^5].
- **Délai** : les causes de décès de 2024 ont été mises à disposition du SNDS en septembre 2026[^9].

## Historique

- **1979 à 1999** : les décès sont codés en CIM-9 ; la CIM-10 est utilisée depuis 2000, avec des systèmes experts de codage (Styx, puis Iris à partir de 2012)[^10][^6]. Toutes les années disponibles dans le SNDS (depuis 2006) sont donc postérieures au passage à la CIM-10.
- **2018** : entrée en vigueur du modèle de certificat de 2017 et apparition du volet médical complémentaire[^1].
- **2018, 2019 et depuis 2021** : codage d'une partie des causes par apprentissage profond ; les années 2018 et 2019 ont été codées ainsi pour être rattrapées[^1].
- **Décès de 2022** : abandon du modèle d'IA K4 ; `CER_PRD_TYP` ne prend plus que les valeurs `1`, `2`, `7` et `8`[^7].
- **Décès de 2023** : nouvelles variables `DCD_MAI_INJ` et `DCD_VER_COD` (version de l'outil ou du modèle de codage)[^5].

[^1]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^2]: Schéma formel du SNDS, table de valeurs IR_CIM_V, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/nomenclatures/ORAVAL/IR_CIM_V.csv> (consulté le 2026-12-11).
[^3]: Documentation commune CépiDc-SNDS, liste des variables des tables des causes de décès, version 4, septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/04.Documentation_commune_CepiDc_SNDS_V4-Sept2026.xlsx> (consulté le 2026-12-11).
[^4]: SNDS : Causes médicales de décès, mise à disposition des données de 2024, communiqué du 8 septembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/06.SNDS-Causes_de_d%C3%A9c%C3%A8s_2024-Com20260908.pdf> (consulté le 2026-12-11).
[^5]: SNDS : Causes médicales de décès, mise à disposition des données de 2023, communiqué du 12 août 2025, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/02.Causes_de_deces_2023-com12082025.pdf> (consulté le 2026-12-11).
[^6]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^7]: SNDS : Causes médicales de décès, mise à disposition des données de 2022, communiqué du 20 novembre 2024, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/01.Causes_de_deces_2022-com20112024.pdf> (consulté le 2026-12-11).
[^8]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
[^9]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^10]: Classification internationale des maladies (CIM), CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/classification-internationale-des-maladies-cim> (consulté le 2026-12-11).
