---
type: source
titre: "GAM du CHU de Brest"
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
# GAM du CHU de Brest

> [!WARNING]
> À compléter : producteur, acces, frequence_maj, delai_disponibilite, disponibilite

## Description

> [!NOTE]
> Spécifique au CHU de Brest.

La gestion administrative des malades (GAM) du CHU de Brest porte, pour le décès, deux informations : la sortie administrative « décès » et le statut vital du patient, ce dernier étant mis à jour par un retour externe issu de l'INSEE[^1].

Dans le circuit du décès au CHU, la GAM est à la croisée de plusieurs flux[^1] :

- l'inscription du décès au registre des décès de l'établissement lui est signalée ;
- le DIM contrôle la cohérence du mode de sortie 9 (décès) des RUM et RSS avec la GAM ;
- l'INSEE lui renvoie une mise à jour du statut vital ;
- elle alimente l'[EDS du CHU de Brest](eds-chu-brest.md) pour les décès hospitaliers.

Le circuit complet est décrit dans la fiche [Circuit de l'information sur le décès](../circuits/deces.md).

Hors spécificité locale, le PMSI MCO s'appuie sur l'enregistrement administratif des séjours. Sauf pour les séjours particuliers listés par le guide méthodologique (dont le nouveau-né, l'enfant né sans vie et le sujet décédé admis en vue de prélèvements d'organes), une activité qui n'a pas fait l'objet de l'enregistrement administratif d'une admission dans une unité médicale d'hospitalisation de MCO ne donne pas lieu à un RUM[^2]. Le numéro administratif de séjour (NAS) est habituellement attribué par les services administratifs de l'établissement, et c'est lui qui relie le fichier VID-HOSP, produit par ces mêmes services, aux autres recueils du séjour[^2].

## Repérer un décès

Le décès enregistré dans la GAM est décrit dans la fiche [Enregistrement du décès dans la GAM](../variables/gam-chu-brest/deces.md). Au niveau national, un décès survenu au cours d'un séjour MCO se repère par le [mode de sortie du séjour MCO](../variables/pmsi-mco-snds/mode-sortie.md) du [PMSI MCO (via le SNDS)](pmsi-mco-snds.md), dont le code 9 signifie que le patient est décédé dans l'unité médicale[^2], et un décès survenu hors de l'hôpital par le [Fichier des personnes décédées (INSEE)](insee-fichier-deces.md), établi par l'INSEE à partir des informations reçues des communes et qui inclut les décès survenus à l'étranger[^3].

## Tables

Non documentées : tables et colonnes portant la sortie administrative « décès » et le statut vital, avec leur granularité, à compléter par l'équipe du CHU.

## Accès

À compléter.

## Délais

À compléter : délai entre le décès et sa saisie dans la GAM, et délai du retour externe de l'INSEE, dont le canal n'est pas documenté.

## Historique

À compléter.

[^1]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^2]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^3]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
