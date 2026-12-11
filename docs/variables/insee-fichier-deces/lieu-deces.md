---
type: variable
titre: "Lieu de décès (fichier INSEE des personnes décédées)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/lieu-deces]
source: sources/insee-fichier-deces
table: "Fichiers des personnes décédées (CSV)"
nom: lieudeces
type_donnee: code
portee: national
etablissement: null
disponibilite: {debut: 1970, fin: en_cours}
---
# Lieu de décès (fichier INSEE des personnes décédées)

## Description

`lieudeces` est le code du lieu de décès indiqué sur l'avis de décès. Il est codifié selon le code officiel géographique (COG) en vigueur au moment où l'INSEE prend en compte le décès[^1]. Les fichiers incluent les décès survenus à l'étranger[^2], et certaines lignes portent un code de pays étranger (voir « Valeurs »). Le fichier de métadonnées nomme la variable `LIEUDECES` (« Lieu de décès », caractère, 5 caractères)[^3]. La ligne d'en-tête des fichiers CSV l'écrit en minuscules[^4]. Les fichiers comptent une ligne par décès enregistré[^2]. La source est décrite dans la fiche [Fichier des personnes décédées (INSEE)](../../sources/insee-fichier-deces.md).

## Valeurs

- **Format** : code à 5 caractères[^3].
- **Décès en France** : code de commune du COG. La liste des codes géographiques du fichier de métadonnées contient à la fois le code de la commune de Paris (`75056`) et ceux de ses arrondissements municipaux, de `75101` (« Paris 1er Arrondissement ») à `75120`[^3].
- **Codes de pays** : au COG, un pays ou territoire étranger a un code formé de `99` suivi de trois chiffres, par exemple `99134` pour l'Espagne ou `99109` pour l'Allemagne[^5]. Un même code peut couvrir plusieurs territoires : `99132` désigne à la fois le Royaume-Uni, Guernesey, Jersey et l'île de Man[^5]. La liste des codes géographiques du fichier de métadonnées ne contient que des communes et des arrondissements municipaux, aucun code `99`[^3] : le libellé d'un pays se cherche dans la codification des pays du COG.
- **Pas de libellé** : le fichier diffuse le code du lieu de décès sans son libellé, alors que le lieu de naissance est diffusé avec son libellé[^2]. Le nom de la commune ou du pays s'obtient avec le COG.

## Alimentation

Le lieu est celui qui figure sur l'avis de décès. L'INSEE le code selon le COG en vigueur quand il prend en compte le décès[^1]. Les communes envoient les bulletins de décès à l'INSEE chaque semaine, puis l'INSEE les code et les contrôle[^6]. Le parcours complet de l'information est décrit dans la fiche [Circuit de l'information sur le décès](../../circuits/deces.md).

## Qualité et pièges

> [!WARNING]
> **Une commune ou un pays, pas un type de lieu ni une résidence.** Le fichier ne dit pas si le décès a eu lieu à domicile, dans un établissement de santé ou ailleurs, et il ne contient pas la commune de résidence[^2]. Le type de lieu de décès (domicile, établissement…) relève d'un autre concept. Une analyse par commune de décès compte les décès là où ils surviennent, pas là où vivaient les personnes.

- **Code historique** : le code est celui du COG en vigueur quand l'INSEE a pris en compte le décès[^1]. Une commune a pu fusionner ou changer de code depuis. Rapprocher le code du COG de l'année correspondante avant toute jointure avec un référentiel géographique récent.
- **Paris, Lyon, Marseille codés par arrondissement** : constat fait pour cette fiche sur le fichier annuel 2025. Les décès survenus dans ces trois villes y sont codés par arrondissement municipal : 17 052 lignes en `751xx`, 9 792 en `132xx` et 5 789 en `6938x`. Le code de la commune n'apparaît presque jamais : aucune ligne en `75056` ni en `13055`, une seule en `69123`[^7]. Regrouper les arrondissements avant une jointure au niveau de la commune.
- **Décès à l'étranger** : constat sur le même fichier, 7 480 lignes portent un code de pays commençant par `99`[^7]. Les exclure pour étudier les décès survenus en France.
- **Valeur vide** : malgré le format à 5 caractères, le lieu de décès peut manquer. Constat : une ligne sans lieu de décès dans le fichier annuel 2025 et une dans le fichier annuel 2019[^7][^8].
- **Aucune correction après diffusion** : une correction apportée au décès dans le RNIPP après sa diffusion n'apparaît pas dans les fichiers[^2].

## Historique

- **1970** : premiers décès présents dans les fichiers diffusés[^2].
- La documentation de l'INSEE consultée ne signale aucun changement de format de cette variable.

[^1]: Dessin d'enregistrement des fichiers de décès, règle R7, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/dessin_fichier_deces.pdf> (consulté le 2026-12-11).
[^2]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^3]: Métadonnées des fichiers de décès (CSV), INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/metadonnees_deces.zip> (consulté le 2026-12-11).
[^4]: Fichier des décès au mois de novembre 2026, ligne d'en-tête, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2026_M11.zip> (consulté le 2026-12-11).
[^5]: Codification des pays et territoires étrangers, INSEE. <https://www.insee.fr/fr/information/8658873> (consulté le 2026-12-11).
[^6]: Recueil des données d'état civil, INSEE. <https://www.insee.fr/fr/information/1303477> (consulté le 2026-12-11).
[^7]: Fichier des décès, année 2025, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2025.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^8]: Fichier des décès, année 2019, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2019.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
