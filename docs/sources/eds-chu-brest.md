---
type: source
titre: "EDS du CHU de Brest"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
producteur: null
portee: local
etablissement: chu-brest
acces: null
frequence_maj: null
delai_disponibilite: null
disponibilite: null
---
# EDS du CHU de Brest

> [!WARNING]
> À compléter : producteur, acces, frequence_maj, delai_disponibilite, disponibilite

## Description

> [!NOTE]
> Spécifique au CHU de Brest.

L'entrepôt de données de santé (EDS) du CHU de Brest reconstitue le statut vital de ses patients à partir de deux origines[^1] :

- les **décès hospitaliers**, issus de la [GAM du CHU de Brest](gam-chu-brest.md) par un flux interne ;
- les **décès hors établissement**, repérés par appariement au [Fichier des personnes décédées (INSEE)](insee-fichier-deces.md), diffusé en open data. Lors de cette réintégration, l'EDS respecte les oppositions à la rediffusion : les décès inscrits au fichier des oppositions ne sont pas repris[^3].

Le statut vital de l'EDS est l'union de ces deux sources[^1] : voir [Statut vital du patient dans l'EDS](../variables/eds-chu-brest/statut-vital.md). Le circuit complet est décrit dans la fiche [Circuit de l'information sur le décès](../circuits/deces.md).

## Tables

Non documentées : tables et colonnes portant le statut vital et la date de décès, avec leur granularité, à compléter par l'équipe de l'EDS.

## Accès

À compléter.

## Délais

Le délai de l'EDS dépend de ses deux flux :

- **GAM vers EDS** : fréquence de chargement à compléter.
- **Fichier INSEE vers EDS** : fréquence de l'appariement à compléter. Le délai propre au fichier s'y ajoute : l'INSEE le diffuse une fois par mois, et son contenu repose sur la date d'enregistrement du décès par l'INSEE, non sur la date de survenue ; un décès peut parvenir à l'INSEE dans le ou les mois suivants[^2].

## Historique

À compléter : date de mise en service de l'EDS, date de début de l'appariement au fichier INSEE et profondeur historique des fichiers appariés.

[^1]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^2]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^3]: basilefuchs, CHU de Brest, communication du 2026-12-11.
