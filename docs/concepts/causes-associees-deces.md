---
type: concept
titre: "Causes associées de décès"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
domaines: [deces]
unite: individu
definition: "Causes du décès, autres que la cause initiale, que le médecin mentionne sur le certificat de décès."
concepts_lies: [concepts/cause-initiale-deces, concepts/statut-vital]
---
# Causes associées de décès

## Définition

Les causes associées sont les causes du décès, autres que la [cause initiale](cause-initiale-deces.md), que le médecin mentionne sur le certificat de décès. L'unité est l'individu. Le concept est une **liste de valeurs** : aucun, un ou plusieurs codes de la CIM-10 par décès.

Le volet médical comporte deux parties. La partie 1 décrit l'enchaînement des événements morbides, de la cause immédiate jusqu'à la cause initiale. La partie 2 porte les comorbidités, facteurs ou états physiologiques qui ont contribué au décès sans être directement impliqués dans cet enchaînement[^1]. Le CépiDc code en CIM-10 toutes les causes mentionnées[^2]. Dans le SNDS, la table `KI_ECD_R` restitue la cause initiale et toutes les autres causes, s'il en existe[^3].

Les sources consultées ne donnent pas de définition opérationnelle unique des « causes associées » :

- le CépiDc décrit la base individuelle mise à disposition du SNDS comme contenant les « causes initiales et causes associées », sans préciser lesquelles sont associées[^4] ;
- dans le communiqué qui accompagne leurs publications sur les décès de 2024, Santé publique France, la Drees et l'Inserm écrivent que les causes associées « correspondent à des comorbidités, qui sont des facteurs de risques ou d'aggravation de la cause initiale » ; 32 % des certificats en contiennent au moins une, avec une moyenne de 2,2 par certificat[^5].

Une étude doit donc écrire la règle qui définit ses causes associées (voir « Pièges »).

Le parcours du certificat jusqu'au CépiDc et au SNDS est décrit dans le [circuit de l'information sur le décès](../circuits/deces.md).

## Sources disponibles

| Variable | Source | Portée | Granularité | Délai | Exhaustivité | Disponibilité |
|---|---|---|---|---|---|---|
| [Causes de décès mentionnées sur le certificat (causes médicales de décès, SNDS)](../variables/cepidc-snds/causes-mentionnees.md) | Causes médicales de décès du CépiDc (via le SNDS) | national | plusieurs lignes par décès dans `KI_ECD_R`, une par triplet `DCD_IDT_ENC` + `CER_LIG_NUM` + `ECD_CAU_RNG`[^3] | 19 à 26 mois après la fin de l'année de décès pour les décès de 2021 à 2024 (décès de 2024 : septembre 2026)[^4] | décès survenus en France, métropole et DOM[^3] ; aucune cause connue quand le CépiDc n'a pas reçu le volet médical (`R99` « Pas de certificat », 11 493 décès en 2024)[^6] ; aucune variable ne signale la cause initiale[^7] | 2006 – en cours[^3] |

## Pièges

> [!WARNING]
> **`KI_ECD_R` n'est pas une liste de causes associées.** La table contient toutes les causes écrites, cause initiale comprise[^3]. Aucune de ses variables ne signale la ligne de la cause initiale[^7], et la cause initiale de `KI_CCI_R` ne correspond pas toujours à l'une des causes de `KI_ECD_R` : elle résulte parfois d'une combinaison de causes[^3]. Choisir une règle et l'écrire dans le protocole : par exemple, toutes les causes dont le code diffère de la cause initiale, ou seulement la ligne 6 du certificat. Les lignes 1 à 5 portent les maladies ou affections qui ont directement provoqué le décès, la ligne 6 les états morbides qui y ont contribué[^3].

- **Chiffres publiés non comparables.** La part de 32 % de certificats avec au moins une cause associée en 2024 est celle publiée par Santé publique France, la Drees et l'Inserm, pour qui les causes associées sont des comorbidités[^5]. Leur communiqué ne détaille pas la règle de sélection : un chiffre calculé sur `KI_ECD_R` avec une autre règle peut ne pas lui être comparable.
- **Ne pas joindre directement aux données de santé.** Un décès a plusieurs lignes dans `KI_ECD_R` : la jointure recopierait les soins autant de fois. La Cnam conseille de calculer d'abord les données de santé par bénéficiaire (`BEN_IDT_ANO`), puis de les rapprocher de `KI_ECD_R`[^3]. Pour une fréquence de mention, compter des décès distincts (`DCD_IDT_ENC`), pas des lignes.
- **Codage par intelligence artificielle.** Pour les certificats codés par IA, le libellé reprend le texte brut de la ligne, répété pour chaque rang repéré ; il y a toujours un code par rang[^3].
- **Décès sans volet médical.** Quand le CépiDc n'a pas reçu le volet médical, la cause est codée `R99` « Pas de certificat » : 11 493 décès en 2024[^6]. Le CépiDc ne connaît aucune cause pour ces décès : les exclure du dénominateur d'une fréquence de mention, ou les compter à part.
- **Appariement partiel.** Seuls 87,07 % des décès de 2024 sont rattachés à un bénéficiaire du SNDS, et les décès appariés ne sont pas représentatifs de l'ensemble[^3].
- **Accès.** `ECD_CIM_COD` n'est pas restituée sous les profils limités à la commune de résidence, qui n'autorisent pas l'accès aux données médicales[^8].
- **Délai.** Les causes de décès de 2024 ont été mises à disposition du SNDS en septembre 2026[^4].

[^1]: Les statistiques sur les causes médicales de décès de A à Z, mise à jour du 11 août 2022, CépiDc (Inserm). <https://www.cepidc.inserm.fr/sites/default/files/2022-08/Les%20statistiques%20sur%20les%20causes%20m%C3%A9dicales%20de%20d%C3%A9c%C3%A8s%20de%20A%20%C3%A0%20Z%20.pdf> (consulté le 2026-12-11).
[^2]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^3]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^4]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^5]: Grandes causes de décès en France : tendances et causes associées en 2024, communiqué de presse du 23 juin 2026, Santé publique France, Drees et Inserm. <https://www.santepubliquefrance.fr/presse/grandes-causes-de-deces-en-france-tendances-et-causes-associees-en-2024> (consulté le 2026-12-11).
[^6]: SNDS : Causes médicales de décès, mise à disposition des données de 2024, communiqué du 8 septembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/06.SNDS-Causes_de_d%C3%A9c%C3%A8s_2024-Com20260908.pdf> (consulté le 2026-12-11).
[^7]: Schéma formel du SNDS, table KI_ECD_R, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/Causes%20de%20d%C3%A9c%C3%A8s/KI_ECD_R.json> (consulté le 2026-12-11).
[^8]: Causes médicales de décès : liste des profils d'accès et des identifiants potentiels, 14 novembre 2023, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/formations/profils_d_acces/Causes_M%C3%A9dicales_de_d%C3%A9c%C3%A8s_liste_profils_et_identifiants_potentiels-14novembre2023.pdf> (consulté le 2026-12-11).
