---
type: source
titre: "Fichier des personnes décédées (INSEE)"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
producteur: "INSEE, à partir des bulletins de décès transmis par les communes"
portee: national
etablissement: null
acces: "Open data : téléchargement libre sur insee.fr (CSV), Licence Ouverte 2.0 ; un rediffuseur doit exclure les décès frappés d'opposition"
frequence_maj: mensuelle
delai_disponibilite: "Diffusion le mois suivant l'enregistrement du décès par l'INSEE ; transmission par la mairie sous une semaine (délai légal), davantage pour un bulletin papier"
disponibilite: {debut: 1970, fin: en_cours}
---
# Fichier des personnes décédées (INSEE)

## Description

Les fichiers des personnes décédées sont établis par l'INSEE à partir des informations reçues des communes. Ils constituent un document administratif, publié en application des articles L311-9 et L312-1-1 du code des relations entre le public et l'administration[^1].

Les communes envoient leurs bulletins de décès à l'INSEE chaque semaine. L'INSEE les code et contrôle leur exhaustivité et leur cohérence. Ces bulletins servent à gérer le répertoire national d'identification des personnes physiques (RNIPP) et à produire les statistiques de l'état civil[^2]. Tenu par l'INSEE depuis 1946, le RNIPP est l'image des registres d'état civil : pour une personne décédée, il enregistre la date et le lieu du décès et le numéro de l'acte de décès[^3]. Il alimente chaque jour le répertoire national interrégimes des bénéficiaires de l'assurance maladie (RNIAM)[^2] et permet de certifier le statut vital d'une personne[^4]. Le fichier diffusé, lui, ne le permet pas (voir « Qualité et pièges »).

- **Couverture** : les décès enregistrés depuis 1970, y compris les décès survenus à l'étranger[^1].
- **Classement** : par date d'**enregistrement** du décès par l'INSEE, et non par date de survenue[^1].
- **Contenu** : pour chaque décès enregistré, le nom, les prénoms, le sexe, la date de naissance, le code et le libellé du lieu de naissance, la date du décès, le code du lieu de décès et le numéro de l'acte de décès[^1]. Le fichier ne contient donc ni le NIR, ni la commune de résidence, ni la cause du décès (pour les causes, voir [Causes médicales de décès du CépiDc (via le SNDS)](cepidc-snds.md)).

> [!NOTE]
> Spécifique au CHU de Brest.
>
> L'[EDS du CHU de Brest](eds-chu-brest.md) apparie ce fichier pour repérer les décès survenus hors de l'établissement. Le statut vital y est l'union des décès hospitaliers issus de la GAM et des décès retrouvés dans le fichier INSEE[^5].

## Tables

Une ligne par décès enregistré[^1]. Les fichiers sont au format CSV, encodés en UTF-8, avec le point-virgule comme séparateur[^1]. Ils sont mensuels pour l'année en cours, annuels pour les années précédentes et décennaux depuis 1970[^1]. Au 11 décembre 2026, l'INSEE propose les fichiers mensuels de janvier à novembre 2026, les fichiers annuels de 2019 à 2025[^1] et cinq fichiers décennaux, de 1970-1979 à 2010-2019[^6]. La page des fichiers décennaux annonce un séparateur virgule[^6], mais les cinq fichiers décennaux téléchargés pour cette fiche utilisent le point-virgule[^7][^8][^9][^10][^11].

| Variable | Contenu | Format |
|---|---|---|
| `nomprenom` | nom et prénoms, sous la forme `NOM*PRENOMS/`[^12] | texte, 80 caractères[^13] |
| `sexe` | `1` masculin, `2` féminin[^12] | 1 caractère[^13] |
| `datenaiss` | date de naissance `AAAAMMJJ`, `00` (ou `0000`) pour une partie inconnue[^12] | 8 caractères[^13] |
| `lieunaiss` | code du lieu de naissance, au code officiel géographique (COG)[^12] | 5 caractères[^13] |
| `commnaiss` | commune de naissance en clair[^13] | texte, 30 caractères[^13] |
| `paysnaiss` | DOM ou pays de naissance en clair[^12] | texte, 30 caractères[^13] |
| `datedeces` | [date de décès](../variables/insee-fichier-deces/date-deces.md) | 8 caractères[^13] |
| `lieudeces` | [code du lieu de décès](../variables/insee-fichier-deces/lieu-deces.md) | 5 caractères[^13] |
| `actedeces` | numéro de l'acte de décès[^13] | 9 caractères[^13] |

Les noms de colonnes sont en minuscules dans les fichiers CSV[^14] et en majuscules dans le fichier de métadonnées (`DATEDECES`, `LIEUDECES`…)[^13].

## Accès

- **Téléchargement libre** sur insee.fr[^1].
- **Licence** : sauf mention contraire, les informations publiques diffusées sur insee.fr sont sous Licence Ouverte 2.0 (Etalab). La réutilisation est libre, y compris commerciale, à condition de mentionner « Source : Insee » et, lorsqu'elle est connue, la date de dernière mise à jour, et de ne pas altérer le sens des données[^15].
- **Données personnelles** : selon l'INSEE, ces informations ne sont pas des données à caractère personnel et ne relèvent pas du secret de la vie privée[^1].

> [!WARNING]
> **Exclure les décès frappés d'opposition incombe aux rediffuseurs, pas à l'INSEE.** Les héritiers ou ayants droit peuvent s'opposer à la rediffusion de ces données, au titre de l'article 85 de la loi Informatique et libertés. Les rediffuseurs doivent alors exclure des données qu'ils publient les décès, identifiés par leur date, leur lieu et leur numéro d'acte, qui figurent dans le fichier des oppositions à la rediffusion centralisées par l'INSEE ; la page de l'INSEE renvoie pour ce fichier vers data.gouv.fr. Cet article ne s'applique pas à l'INSEE, soumis à une obligation légale de diffusion[^1].

## Délais

- **De la mairie à l'INSEE** : le délai légal de transmission des bulletins de décès est d'une semaine. S'y ajoutent l'envoi postal et la saisie quand le bulletin est sur papier, et parfois un jour férié, un pont ou des circonstances exceptionnelles[^1].
- **De l'enregistrement à la diffusion** : chaque décès est diffusé une seule fois, en l'état, le mois qui suit son enregistrement par l'INSEE[^1]. Exemple : au 11 décembre 2026, le dernier fichier mensuel en ligne est celui de novembre 2026, et la page indique une mise à jour le 9 décembre 2026[^1].
- **Conséquence** : le fichier d'un mois ne correspond pas aux décès survenus ce mois-là. Un décès peut parvenir à l'INSEE le mois suivant ou plus tard, et le fichier du mois peut contenir des décès plus anciens[^1].

Pour suivre la mortalité selon la date de survenue (épidémie, canicule), l'INSEE oriente vers ses données de décès quotidiens, actualisées à chaque diffusion[^1].

## Qualité et pièges

> [!WARNING]
> **Ce fichier ne certifie pas le statut vital.** L'INSEE ne garantit pas que les fichiers soient exempts d'omissions ou d'erreurs, et ces informations ne peuvent en aucun cas servir à certifier le statut vital d'une personne[^1]. L'absence d'une personne dans le fichier ne prouve pas qu'elle est vivante.

- **Aucune correction après diffusion** : une correction apportée au RNIPP après la diffusion d'un décès n'apparaît pas dans les fichiers[^1].
- **Années anciennes** : les fichiers de 1970 à 1975 datent du début de l'informatisation et peuvent comporter des manques[^1].
- **Usage statistique** : l'INSEE juge ces fichiers difficilement exploitables à des fins statistiques (diffusion mensuelle sans correction, décès survenus à l'étranger inclus)[^1].
- **Appariement** : faute de NIR, l'appariement avec une autre source repose sur les traits d'identité : nom, prénoms, sexe, date et lieu de naissance[^1]. Le nom suit la forme `NOM*PRENOMS/`[^12]. Une partie inconnue de la date de naissance vaut `00` ou `0000`[^12]. Le lieu de naissance est codé selon le COG en vigueur quand l'INSEE prend en compte le décès[^12] : pour une commune qui a fusionné ou changé de code, il peut différer du code enregistré dans l'autre source.
- **Ne pas cumuler fichier décennal et fichier annuel 2019** : l'année 2019 est proposée à la fois dans le fichier décennal 2010-2019[^6] et en fichier annuel[^1].

Constats faits pour cette fiche le 2026-12-11, par décompte des lignes des fichiers téléchargés. L'INSEE ne les documente pas et n'en donne pas la cause :

- **Rupture en 1990** : dans les fichiers décennaux 1970-1979 et 1980-1989, chaque fichier annuel ne contient que des décès survenus l'année du fichier. Aucun lieu de naissance n'y est codé à l'étranger (code commençant par `99`)[^7][^8]. Le nombre de lignes y est nettement inférieur au nombre de décès de l'état civil : 27 006 lignes pour 1970 et 437 856 pour 1980[^7][^8], contre 542 277 et 547 107 décès en France métropolitaine[^16]. À partir du fichier 1990, chaque fichier annuel mêle des décès survenus plusieurs années différentes, et environ 12 % des lignes portent un lieu de naissance à l'étranger[^9][^10][^11].
- **Effectifs annuels irréguliers** : le fichier 1998 compte 461 460 lignes et le fichier 1999 en compte 697 192[^9]. Comme le classement suit la date d'enregistrement[^1], le nombre de lignes d'un fichier annuel ne mesure pas la mortalité de l'année.
- **Doublons** : le fichier annuel 2019 et la partie 2019 du fichier décennal contiennent les mêmes décès (625 372 lignes chacun). Ils ne sont pas identiques pour autant : pour les 14 156 personnes nées dans un DOM, le pays de naissance en clair (`paysnaiss`) vaut par exemple « LA REUNION » dans le fichier annuel et reste vide dans le fichier décennal[^11][^17]. Des lignes sont des copies exactes d'une autre ligne du même fichier : 41 422 dans le fichier 1997 et 45 084 dans le fichier 1999[^9], puis 1 002 en 2010, 135 en 2019 et 67 en 2025[^11][^17][^18]. Six lignes identiques figurent à la fois dans les fichiers 2018 et 2019[^11].
- **Pays de naissance des personnes nées dans un DOM** : `paysnaiss` est renseigné pour elles dans les fichiers 1999, 2005 et annuel 2019, mais vide dans les fichiers 2018 et 2019 du fichier décennal 2010-2019 et dans le fichier annuel 2025[^9][^10][^11][^17][^18]. Pour repérer une naissance dans un DOM, se fier au code du lieu de naissance (`lieunaiss`) plutôt qu'au libellé.

## Historique

- **1946** : l'INSEE commence à tenir le RNIPP[^3].
- **1970** : premiers décès présents dans les fichiers diffusés ; les fichiers de 1970 à 1975 correspondent au début de l'informatisation[^1].
- **1990** : rupture constatée dans les fichiers décennaux (voir « Qualité et pièges »)[^7][^9].
- **1er janvier 2023** : les bulletins d'état civil, dont les bulletins de décès, sont modifiés ; seuls les nouveaux modèles doivent être utilisés depuis cette date[^2].
- La date de première mise en ligne des fichiers en open data reste à vérifier.

[^1]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^2]: Recueil des données d'état civil, INSEE. <https://www.insee.fr/fr/information/1303477> (consulté le 2026-12-11).
[^3]: Répertoire national d'identification des personnes physiques (définition), INSEE. <https://www.insee.fr/fr/metadonnees/definition/c1602> (consulté le 2026-12-11).
[^4]: Gérer des grands répertoires, INSEE. <https://www.insee.fr/fr/information/1303544> (consulté le 2026-12-11).
[^5]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^6]: Fichiers décennaux des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4769950> (consulté le 2026-12-11).
[^7]: Fichier des décès, années 1970 à 1979, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-1970-1979-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^8]: Fichier des décès, années 1980 à 1989, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-1980-1989-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^9]: Fichier des décès, années 1990 à 1999, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-1990-1999-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^10]: Fichier des décès, années 2000 à 2009, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-2000-2009-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^11]: Fichier des décès, années 2010 à 2019, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4769950/deces-2010-2019-csv.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^12]: Dessin d'enregistrement des fichiers de décès, règles R1 à R7, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/dessin_fichier_deces.pdf> (consulté le 2026-12-11). Licence : Licence Ouverte 2.0.
[^13]: Métadonnées des fichiers de décès (CSV), INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/metadonnees_deces.zip> (consulté le 2026-12-11). Licence : Licence Ouverte 2.0.
[^14]: Fichier des décès au mois de novembre 2026, ligne d'en-tête, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2026_M11.zip> (consulté le 2026-12-11).
[^15]: Mentions légales et crédits, INSEE. <https://www.insee.fr/fr/information/2008466> (consulté le 2026-12-11).
[^16]: Les décès en 2025 et en séries longues, figure 1a « Nombre de décès par an depuis 1957 », Insee Résultats, INSEE. <https://www.insee.fr/fr/statistiques/9071848?sommaire=9053772> (consulté le 2026-12-11).
[^17]: Fichier des décès, année 2019, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2019.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
[^18]: Fichier des décès, année 2025, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/Deces_2025.zip> (consulté le 2026-12-11 ; décompte des lignes réalisé pour cette fiche).
