---
type: variable
titre: "Causes de décès mentionnées sur le certificat (causes médicales de décès, SNDS)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/causes-associees-deces]
source: sources/cepidc-snds
table: KI_ECD_R
nom: ECD_CIM_COD
type_donnee: code
portee: national
etablissement: null
disponibilite: {debut: 2006, fin: en_cours}
---
# Causes de décès mentionnées sur le certificat (causes médicales de décès, SNDS)

## Description

La table `KI_ECD_R` contient l'ensemble des causes mentionnées dans la section « Cause du décès » du certificat. Chaque ligne correspond à une pathologie inscrite par le médecin, en principe un terme médical décrivant un diagnostic, avec son code CIM-10 attribué par le CépiDc[^1]. `ECD_CIM_COD` est ce code[^2].

La variable est **multivaluée** : la table compte une ligne par décès (`DCD_IDT_ENC`), numéro de ligne du certificat (`CER_LIG_NUM`) et rang de la cause dans la ligne (`ECD_CAU_RNG`), donc plusieurs lignes par décès[^2]. Tout décès de `KI_CCI_R` figure aussi dans `KI_ECD_R`, et inversement[^2].

## Valeurs

| Variable | Contenu | Format |
|---|---|---|
| `ECD_CIM_COD` | code CIM-10 de la cause ; libellés dans `IR_CCI_V`, `IR_CIM_V` ou `MS_CIM_V` | car(4) |
| `ECD_CAU_LIB` | libellé de la cause | car(400) |
| `CER_LIG_NUM` | numéro de ligne du certificat, de 1 à 6 | num(1) |
| `ECD_CAU_RNG` | rang de la cause dans la ligne, jusqu'à 40 | num(3) |

Source : documentation utilisateurs de la Cnam[^2]. La documentation commune CépiDc-SNDS donne aussi des valeurs de 1 à 40 pour `ECD_CAU_RNG` dans sa liste des variables, mais indique dans sa présentation de la table qu'aucune limite n'est définie pour le rang[^9]. Le format du code est celui de la cause initiale : voir [Cause initiale de décès](cause-initiale.md).

**Lignes du certificat** : les lignes 1 à 5 portent les maladies ou affections qui ont directement provoqué le décès ; la ligne 6 porte les états morbides qui ont contribué au décès. Les lignes 1 à 5 ne sont pas toutes remplies : un décès peut avoir les lignes 1 et 6, ou 1, 2 et 6, ou aucune ligne 6[^2]. Si plusieurs diagnostics figurent sur une même ligne, le rang les distingue[^1].

## Alimentation

- Le médecin rédige librement les causes du décès sur le volet médical, sans pré-remplissage[^3].
- Le CépiDc code en CIM-10 toutes les causes mentionnées : par le système expert Iris, qui met le texte standardisé en correspondance avec un dictionnaire de 157 000 expressions, par codage manuel assisté, ou par prédiction de réseaux de neurones profonds pour une partie des certificats[^3].
- `ECD_CAU_LIB` est le texte rédigé par le médecin pour le codage par IA, et le texte après traitement automatique ou manuel pour les autres codages[^2].
- Le circuit jusqu'au SNDS est décrit dans la fiche [Causes médicales de décès du CépiDc (via le SNDS)](../../sources/cepidc-snds.md).

## Qualité et pièges

> [!WARNING]
> **Ne pas joindre `KI_ECD_R` directement aux données de santé.** Un même décès y a plusieurs lignes : la jointure recopierait les soins autant de fois. La Cnam conseille de calculer d'abord les données de santé par `BEN_IDT_ANO`, puis de les rapprocher de `KI_ECD_R`[^2]. Pour compter des décès, compter les `DCD_IDT_ENC` distincts.

- **Ce ne sont pas seulement les causes associées** : la table contient toutes les causes écrites, y compris celles de la chaîne causale qui mène au décès[^2]. Aucune variable de `KI_ECD_R` ne signale la ligne de la cause initiale[^4], et la cause initiale de `KI_CCI_R` ne correspond pas toujours à l'une des causes de `KI_ECD_R` : elle résulte parfois d'une combinaison de causes[^2]. Isoler des « causes associées » demande donc une règle explicite (par exemple, exclure le code de la cause initiale, ou ne garder que la ligne 6), à documenter dans l'étude.
- **Codage par IA** : pour les certificats codés par IA (type de codage `CER_PRD_TYP` supérieur ou égal à 3, dans `KI_CCI_R`), `ECD_CAU_LIB` reprend le texte brut de la ligne, répété pour chaque rang repéré ; il y a toujours un code par rang[^2].
- **Libellé et code peuvent diverger** : une entité nosologique peut générer deux codes ; deux entités d'une même ligne qui reçoivent le même code n'apparaissent qu'une fois, avec le code de la première[^2].
- **Décès sans volet médical** : quand le CépiDc n'a pas reçu le volet médical, la cause est codée `R99` « Pas de certificat » (11 493 décès en 2024)[^5]. Ces décès figurent aussi dans `KI_ECD_R`[^2], mais sans cause rédigée par un médecin, puisque le volet médical manque : les exclure, ou les compter à part, avant de calculer une fréquence de mention.
- **Profils d'accès** : `ECD_CIM_COD` et `ECD_CAU_LIB` ne sont pas restituées sous les profils limités à la commune de résidence, qui n'autorisent pas l'accès aux données médicales[^6].
- **Appariement partiel** : seuls les décès appariés (`DCD_IDT_TOP` = 1, 87,07 % des décès de 2024) se relient aux soins ; les décès appariés ne sont pas représentatifs de l'ensemble[^2].
- **Délai** : les causes de décès de 2024 ont été mises à disposition du SNDS en septembre 2026[^7].

## Historique

- **2006** : première année de décès disponible dans le SNDS ; au 9 décembre 2026, les années 2006 à 2024 sont chargées[^8].
- **2018, 2019 et depuis 2021** : une partie des causes est codée par apprentissage profond[^2].
- **CIM-11** : la documentation commune CépiDc-SNDS prévoit que `ECD_CIM_COD` passe à 6 caractères avec la CIM-11[^9].

[^1]: KI_ECD_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_ecd_r/> (consulté le 2026-12-11).
[^2]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^3]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^4]: Schéma formel du SNDS, table KI_ECD_R, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/Causes%20de%20d%C3%A9c%C3%A8s/KI_ECD_R.json> (consulté le 2026-12-11).
[^5]: SNDS : Causes médicales de décès, mise à disposition des données de 2024, communiqué du 8 septembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/06.SNDS-Causes_de_d%C3%A9c%C3%A8s_2024-Com20260908.pdf> (consulté le 2026-12-11).
[^6]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
[^7]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^8]: DCIR, PMSI, causes de décès : tableau des chargements, situation au 9 décembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/actualites/actus_produits/DCIR_PMSI_CDD_TABLEAU_DES_CHARGEMENTS_2026_12_09.xlsx> (consulté le 2026-12-11).
[^9]: Documentation commune CépiDc-SNDS, liste des variables des tables des causes de décès, version 4, septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/04.Documentation_commune_CepiDc_SNDS_V4-Sept2026.xlsx> (consulté le 2026-12-11).
