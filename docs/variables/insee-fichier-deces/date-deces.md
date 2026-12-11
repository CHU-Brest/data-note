---
type: variable
titre: "Date de décès (fichier INSEE des personnes décédées)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/date-deces, concepts/statut-vital]
source: sources/insee-fichier-deces
table: "Fichiers des personnes décédées (CSV)"
nom: datedeces
type_donnee: date
portee: national
etablissement: null
disponibilite: {debut: 1970, fin: en_cours}
---
# Date de décès (fichier INSEE des personnes décédées)

## Description

`datedeces` est la date du décès dans les fichiers des personnes décédées diffusés par l'INSEE, qui comptent une ligne par décès enregistré[^1]. Le fichier de métadonnées la nomme `DATEDECES` (« Date de décès », numérique, 8 caractères)[^2]. La ligne d'en-tête des fichiers CSV l'écrit en minuscules[^3]. La source est décrite dans la fiche [Fichier des personnes décédées (INSEE)](../../sources/insee-fichier-deces.md).

La variable sert deux concepts. Elle date le décès, et la présence d'une ligne signale un décès enregistré par l'INSEE (statut vital). L'absence de ligne ne prouve pas qu'une personne est vivante (voir « Qualité et pièges »).

## Valeurs

Format `AAAAMMJJ`[^4] :

- `AAAA` : année du décès, `0000` si l'année est inconnue ;
- `MM` : mois, de `01` à `12`, `00` si le mois est inconnu ;
- `JJ` : jour, de `01` à `31`, `00` si le jour est inconnu[^4].

> [!TIP]
> Traiter les parties `00` avant toute conversion en type date : une valeur comme `20250600` n'est pas une date calendaire.

## Alimentation

1. Les communes envoient les bulletins de décès à l'INSEE chaque semaine[^5]. Le délai légal de transmission est d'une semaine, davantage quand le bulletin est sur papier[^1].
2. L'INSEE code les bulletins et contrôle leur exhaustivité et leur cohérence. Ces bulletins alimentent le répertoire national d'identification des personnes physiques (RNIPP)[^5].
3. Le décès est diffusé une seule fois, en l'état, dans le fichier du mois qui suit son enregistrement par l'INSEE[^1].

Le parcours complet de l'information est décrit dans la fiche [Circuit de l'information sur le décès](../../circuits/deces.md).

## Qualité et pièges

> [!WARNING]
> **Les fichiers sont classés par date d'enregistrement, pas par date de décès.** Le fichier d'un mois peut contenir des décès plus anciens, et un décès peut n'arriver à l'INSEE que le mois suivant ou plus tard[^1]. Pour retenir les décès d'une période, filtrer sur `datedeces` dans l'ensemble des fichiers, et non sur le mois ou l'année du fichier. Constat fait pour cette fiche : le fichier annuel 2025 compte 659 780 lignes, dont 645 582 décès survenus en 2025 et 12 804 survenus en 2024[^6].

> [!WARNING]
> **Pas de certification du statut vital.** L'INSEE ne garantit pas que les fichiers soient exempts d'omissions ou d'erreurs, et ces informations ne peuvent en aucun cas servir à certifier le statut vital d'une personne[^1]. Cette certification relève du RNIPP lui-même[^7].

- **Fin de suivi** : les décès des derniers mois sont incomplets, puisqu'ils peuvent être enregistrés les mois suivants[^1]. Laisser un délai entre la date de fin de suivi d'une cohorte et la date du dernier fichier utilisé.
- **Aucune correction après diffusion** : si l'INSEE corrige un décès dans le RNIPP après sa diffusion, la valeur diffusée n'est pas mise à jour[^1].
- **Dates partielles ou mal formées** : elles sont rares. Constat : 8 lignes en 2025 et 25 en 2019 ont une partie de la date inconnue[^6][^8]. Deux lignes du fichier 2019 ont en outre une date de 7 caractères seulement, qui ne suit pas le format `AAAAMMJJ`[^8].
- **Doublons** : des lignes sont des copies exactes d'une autre ligne du même fichier. Constat : peu nombreuses dans les fichiers récents (67 en 2025, 135 en 2019[^6][^8]), elles le sont bien davantage dans les années 1990 (41 422 dans le fichier 1997, 45 084 dans le fichier 1999[^12]). Dédupliquer avant de compter les décès ou d'apparier. L'année 2019 est en outre proposée deux fois, dans le fichier décennal 2010-2019[^14] et en fichier annuel[^1]. Les deux versions contiennent les mêmes décès mais diffèrent par le pays de naissance en clair des personnes nées dans un DOM[^8][^15] : une déduplication sur la ligne entière ne suffit donc pas, il faut n'en garder qu'une.
- **Années anciennes** : les fichiers de 1970 à 1975 peuvent comporter des manques[^1]. Constat : jusqu'en 1989, le nombre de lignes d'un fichier annuel reste nettement inférieur au nombre de décès de l'état civil (27 006 lignes pour 1970, 437 856 pour 1980 et 463 081 pour 1989[^10][^11], contre 542 277, 547 107 et 529 283 décès en France métropolitaine[^13]), et aucune ligne ne porte un lieu de naissance à l'étranger[^10][^11]. Dans une cohorte suivie avant 1990, l'absence de ligne ne permet pas de conclure à la survie.
- **Décès à l'étranger inclus**[^1] : pour se limiter aux décès survenus en France, filtrer sur le [lieu de décès](lieu-deces.md).
- **Appariement** : la date de décès n'identifie personne. Faute de NIR dans le fichier, l'appariement repose sur le nom, les prénoms, le sexe, la date et le lieu de naissance[^1].
- **Concordance avec le SNDS** : dans le SNDS, les dates de décès des causes médicales de décès (CépiDc) sont alignées sur celles de l'INSEE pour les décès survenus en France[^9].

## Historique

- **1970** : premiers décès présents dans les fichiers diffusés[^1].
- **1990** : rupture constatée dans les fichiers décennaux. Jusqu'en 1989, chaque fichier annuel ne contient que des décès survenus l'année du fichier ; à partir de 1990, il mêle des décès de plusieurs années[^10][^11][^12].

[^1]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^2]: Métadonnées des fichiers de décès (CSV), INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/metadonnees_deces.zip> (consulté le 2026-12-11).
[^3]: Fichier des décès au mois de novembre 2026, ligne d'en-tête, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2026_M11.zip> (consulté le 2026-12-11).
[^4]: Dessin d'enregistrement des fichiers de décès, règle R6, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/dessin_fichier_deces.pdf> (consulté le 2026-12-11).
[^5]: Recueil des données d'état civil, INSEE. <https://www.insee.fr/fr/information/1303477> (consulté le 2026-12-11).
[^6]: Fichier des décès, année 2025, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2025.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^7]: Gérer des grands répertoires, INSEE. <https://www.insee.fr/fr/information/1303544> (consulté le 2026-12-11).
[^8]: Fichier des décès, année 2019, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2019.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^9]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^10]: Fichier des décès, années 1970 à 1979, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-1970-1979-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^11]: Fichier des décès, années 1980 à 1989, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-1980-1989-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^12]: Fichier des décès, années 1990 à 1999, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-1990-1999-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^13]: Les décès en 2025 et en séries longues, figure 1a « Nombre de décès par an depuis 1957 », Insee Résultats, INSEE. <https://www.insee.fr/fr/statistiques/9071848?sommaire=9053772> (consulté le 2026-12-11).
[^14]: Fichiers décennaux des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4769950> (consulté le 2026-12-11).
[^15]: Fichier des décès, années 2010 à 2019, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-2010-2019-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
