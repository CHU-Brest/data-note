---
type: variable
titre: "Statut vital du patient dans l'EDS"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/statut-vital]
source: sources/eds-chu-brest
table: null
nom: null
type_donnee: null
portee: local
etablissement: chu-brest
disponibilite: null
---
# Statut vital du patient dans l'EDS

> [!WARNING]
> À compléter : table, nom, type_donnee, disponibilite

## Description

> [!NOTE]
> Spécifique au CHU de Brest.

Statut vital des patients de l'[EDS du CHU de Brest](../../sources/eds-chu-brest.md), calculé comme l'union de deux sources[^1] :

- les décès hospitaliers enregistrés dans la GAM : voir [Enregistrement du décès dans la GAM](../gam-chu-brest/deces.md) ;
- les décès hors établissement retrouvés par appariement au [Fichier des personnes décédées (INSEE)](../../sources/insee-fichier-deces.md).

Un patient est donc classé décédé dès qu'une des deux sources signale son décès. La table, la colonne et l'existence d'une date de décès ou d'une origine du décès associées restent à documenter.

## Valeurs

À compléter : modalités du statut vital, présence d'une date de décès, d'une indication de la source (GAM ou INSEE) et d'une date de dernière mise à jour.

## Alimentation

### Au CHU de Brest

> [!NOTE]
> Spécifique au CHU de Brest.

1. **Décès hospitaliers** : flux interne depuis la GAM[^1].
2. **Décès hors établissement** : appariement au fichier INSEE des personnes décédées[^1]. La méthode (variables utilisées, appariement exact ou approché, traitement des homonymes), la fréquence et la version du fichier utilisée (fichiers de l'INSEE ou rediffusion) restent à documenter. Lors de cette réintégration du fichier open data, l'EDS respecte les oppositions à la rediffusion : les décès inscrits au fichier des oppositions ne sont pas repris[^5].
3. **Union** des deux sources[^1]. La règle retenue quand les deux sources donnent des dates de décès différentes reste à documenter.

### Ce que permet le fichier INSEE

Le fichier ne contient pas le NIR. Pour chaque décès enregistré, il donne le nom, les prénoms, le sexe, la date de naissance, le code et le libellé du lieu de naissance, la date du décès, le code du lieu de décès et le numéro de l'acte de décès[^2]. Ses métadonnées ne décrivent aucune autre variable[^4]. L'appariement repose donc sur ces traits d'identité. Le fichier inclut les décès survenus à l'étranger[^2].

## Qualité et pièges

> [!WARNING]
> **Un patient non décédé dans l'EDS n'est pas un patient vivant.** L'INSEE ne peut garantir que ses fichiers sont exempts d'omissions ou d'erreurs, et précise que ces informations ne peuvent « en aucun cas être utilisées dans un but de certification du statut vital des personnes »[^2]. À cette limite s'ajoutent les décès non retrouvés par l'appariement. L'absence de décès signifie seulement qu'aucune des deux sources n'en a signalé.

- **Derniers mois incomplets.** Le fichier INSEE est diffusé une fois par mois, et son contenu repose sur la date d'enregistrement du décès par l'INSEE, non sur la date de survenue. L'écart tient au délai légal d'une semaine pour la transmission des bulletins de décès des mairies vers l'INSEE, allongé par l'envoi postal et la saisie quand la transmission est sur papier : un décès peut n'arriver à l'INSEE qu'un ou plusieurs mois plus tard, et le fichier d'un mois peut contenir des décès plus anciens[^2]. Les décès hors établissement des mois récents sont donc sous-estimés ; pour une analyse de survie, fixer la date de point bien avant la dernière mise à jour.
- **Pas de correction après diffusion.** Chaque décès est diffusé une seule fois, le mois suivant son enregistrement ; les corrections apportées ensuite par l'INSEE au RNIPP n'apparaissent pas dans les fichiers[^2]. Un décès diffusé avec une erreur d'identité le reste.
- **Traits d'identité à normaliser.** Le nom et les prénoms sont au format `NOM*PRENOMS/`, avec pour seuls séparateurs le blanc, l'apostrophe ou le trait d'union[^3]. Le jour, le mois ou l'année de naissance inconnus valent `00` ou `0000`, de même pour la date de décès[^3]. Le code du lieu de naissance suit le code officiel géographique en vigueur au moment où l'INSEE prend en compte le décès[^3] : il peut différer du code de la commune de naissance enregistré à l'hôpital, par exemple après une fusion de communes.
- **Oppositions.** Les héritiers ou ayants droit peuvent s'opposer à la rediffusion des données d'un défunt : les rediffuseurs doivent exclure les décès figurant dans le fichier des oppositions centralisé par l'INSEE, obligation qui ne s'applique pas à l'INSEE[^2]. L'EDS respecte ces oppositions lorsqu'il réintègre le fichier[^5] : un patient décédé hors du CHU dont le décès fait l'objet d'une opposition reste donc « non décédé » dans l'EDS. C'est une cause de sous-estimation de la mortalité hors établissement, qui s'ajoute aux décès non retrouvés par l'appariement.
- **L'union additionne les faux positifs.** Un décès saisi à tort dans la GAM ou un appariement erroné au fichier INSEE suffit à classer un patient décédé. Rechercher dans le fichier INSEE les décès hospitaliers connus de la GAM est un moyen d'estimer la qualité de l'appariement.
- **Champ.** Le statut vital ne concerne que les patients présents dans l'EDS ; il ne mesure pas la mortalité d'une population.

## Historique

À compléter.

[^1]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^2]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^3]: Dessin d'enregistrement des fichiers de décès, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/dessin_fichier_deces.pdf> (consulté le 2026-12-11).
[^4]: Métadonnées des fichiers de décès, INSEE. <https://www.insee.fr/fr/statistiques/fichier/4190491/metadonnees_deces.zip> (consulté le 2026-12-11).
[^5]: basilefuchs, CHU de Brest, communication du 2026-12-11.
