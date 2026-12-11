---
type: concept
titre: "Statut vital"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
domaines: [deces]
unite: individu
definition: "Fait, pour une personne, d'être vivante ou décédée à une date donnée."
concepts_lies: [concepts/date-deces, concepts/lieu-deces, concepts/cause-initiale-deces, concepts/causes-associees-deces]
---
# Statut vital

## Définition

Le statut vital indique si une personne est vivante ou décédée à une date donnée. L'unité est l'individu. Le concept prend **une seule valeur** par personne et par date : vivant ou décédé. Pour une personne décédée, il se précise par la [date de décès](date-deces.md), le [lieu de décès](lieu-deces.md), la [cause initiale](cause-initiale-deces.md) et les [causes associées](causes-associees-deces.md).

Le répertoire de référence est le répertoire national d'identification des personnes physiques (RNIPP), tenu par l'INSEE. Il permet la certification de l'état civil d'une personne et de son statut vital[^1]. Image des registres d'état civil, il enregistre la date et le lieu du décès des personnes décédées[^2].

Aucune des sources du tableau n'est ce répertoire. Chacune observe une partie des décès, avec son propre délai. Une source établit qu'un décès est connu à une date ; elle n'établit jamais qu'une personne est vivante.

Le parcours de l'information, du constat du décès jusqu'à ces bases, est décrit dans le [circuit de l'information sur le décès](../circuits/deces.md).

## Sources disponibles

| Variable | Source | Portée | Granularité | Délai | Exhaustivité | Disponibilité |
|---|---|---|---|---|---|---|
| [Mode de sortie du séjour MCO](../variables/pmsi-mco-snds/mode-sortie.md) | PMSI MCO (via le SNDS) | national | séjour MCO, `SOR_MOD` dans `T_MCOaaB`[^3] : statut à la sortie du séjour, pas statut de la personne | base annuelle N autour de l'été N+1[^4] | décès survenus au cours d'un séjour MCO seulement (`SOR_MOD` = 9)[^5] ; codes 9 parfois erronés[^6] | 2006 – en cours[^7] |
| [Date de décès (fichier INSEE des personnes décédées)](../variables/insee-fichier-deces/date-deces.md) | Fichier des personnes décédées (INSEE) | national | une ligne par décès enregistré : la présence d'une ligne signale un décès[^8] | diffusion le mois suivant l'enregistrement par l'INSEE ; un décès peut être enregistré un ou plusieurs mois après sa survenue[^8] | non garantie par l'INSEE (omissions ou erreurs possibles) ; décès à l'étranger inclus ; manques possibles de 1970 à 1975[^8] | 1970 – en cours[^8] |
| [Enregistrement du décès dans la GAM](../variables/gam-chu-brest/deces.md) | GAM du CHU de Brest | local | séjour pour la sortie administrative « décès », patient pour le statut vital[^9] ; tables et colonnes à compléter | à compléter | sortie « décès » : décès survenus au CHU ; statut vital : mis à jour par un retour externe issu de l'INSEE[^9], canal et couverture à compléter | à compléter |
| [Statut vital du patient dans l'EDS](../variables/eds-chu-brest/statut-vital.md) | EDS du CHU de Brest | local | patient (table et colonne à compléter) | à compléter ; pour la partie INSEE, s'ajoute le délai du fichier, diffusé une fois par mois[^8] | union des décès hospitaliers de la GAM et des décès hors CHU appariés au fichier INSEE[^9] ; taux d'appariement à compléter | à compléter |
| Référentiel des bénéficiaires du SNDS (hors pilote) | SNDS, table `IR_BEN_R` | national | bénéficiaire (clé `BEN_NIR_PSA` + `BEN_RNG_GEM`), date de décès `BEN_DCD_DTE`[^10] | mise à jour quotidienne pour les consommants, mensuelle pour les non-consommants[^10] ; délai entre le décès et la mise à jour à compléter | selon le régime : exhaustif depuis juillet 2009 pour le régime général hors SLM, date de décès très mal renseignée pour le RSI et une partie des SLM ; non alimenté par le PMSI[^6] | à compléter |

## Pièges

> [!WARNING]
> **Aucun décès connu ne veut pas dire vivant.** Chaque source ne voit qu'une partie des décès : le PMSI ceux survenus en cours d'hospitalisation, la sortie « décès » de la GAM ceux du CHU, le fichier INSEE ceux qu'il a enregistrés, sans garantie d'exhaustivité. L'INSEE précise que les informations de ce fichier ne peuvent en aucun cas servir à certifier le statut vital des personnes[^8]. Dans une analyse de survie, fixer la date de point plusieurs mois avant la dernière mise à jour des sources, et traiter l'absence de décès comme une censure à la date des dernières nouvelles, non comme une survie établie.

- **PMSI : un statut à la sortie d'un séjour.** Le code `9` signifie que le patient est décédé dans l'unité médicale[^5]. Un décès à domicile, en établissement médico-social ou sur la voie publique n'y figure donc pas. Les décès au cours d'un séjour SSR, HAD ou psychiatrique se repèrent dans les autres champs du PMSI, eux aussi par `SOR_MOD` = 9[^6]. Un autre code dit seulement que le patient est sorti vivant de ce séjour.
- **Codes `9` erronés.** Des codes de sortie 9 peuvent être attribués par erreur[^6]. Un séjour du même patient postérieur à un séjour terminé par un décès est à examiner ; le numéro de chaînage ne distingue pas des jumeaux de même sexe ayant le même ouvrant droit[^5].
- **Enfants nés sans vie.** Ils donnent lieu à un RUM à partir de vingt-deux semaines révolues d'aménorrhée ou d'un poids d'au moins cinq cents grammes, avec le diagnostic principal P95[^5]. Le guide ne précise pas leur mode de sortie : les repérer par le diagnostic principal P95 et décider s'ils entrent dans le champ de l'étude.
- **Le PMSI n'alimente pas le référentiel des bénéficiaires.** Les séjours PMSI n'alimentent pas `IR_BEN_R`. Un patient décédé à l'hôpital, non affilié au régime général (ou dont la date n'est pas remontée par la base de données opérante) et sans soins de ville, n'a pas de date de décès dans le référentiel : c'est le cas d'une partie des décès néonataux et des patients ayant plusieurs pseudo-NIR[^6]. La documentation du SNDS conseille de recenser le décès dans toutes les tables possibles[^6].
- **Référentiel : le 1er janvier 1600 n'est pas un décès.** Pour les régimes qui ne transmettent pas la date de décès au SNDS, elle est forcée au 1er janvier 1600[^11]. C'est une valeur technique, pas une date de décès.
- **Causes médicales de décès : exhaustives mais tardives.** `KI_CCI_R` compte une ligne par décès survenu en France[^12]. Les décès de 2024 n'ont été mis à disposition du SNDS qu'en septembre 2026[^13], et 87,07 % d'entre eux seulement sont rattachés à un bénéficiaire du SNDS[^11]. Elles consolident un statut vital ancien, pas récent : voir [Date de décès (causes médicales de décès, SNDS)](../variables/cepidc-snds/date-deces.md).
- **Fichier INSEE.** Il est classé par date d'enregistrement du décès, et non par date de survenue : les décès des derniers mois sont incomplets[^8]. Il inclut les décès survenus à l'étranger[^8]. Il ne contient pas de NIR, seulement le nom, les prénoms, le sexe, la date et le lieu de naissance, la date et le lieu de décès et le numéro d'acte[^8] : un appariement ne peut reposer que sur ces traits d'identité. Les rediffuseurs doivent exclure les décès frappés d'opposition, obligation qui ne s'applique pas à l'INSEE[^8] : une rediffusion peut manquer des décès présents dans les fichiers de l'INSEE.

### Au CHU de Brest

> [!NOTE]
> Spécifique au CHU de Brest.

- **GAM : deux informations distinctes.** La sortie administrative « décès » ne couvre que les décès survenus au CHU. Le statut vital du patient est mis à jour par un retour externe issu de l'INSEE[^9], dont le canal et la fréquence restent à documenter.
- **EDS : une union de deux sources.** Le statut vital de l'EDS réunit les décès hospitaliers de la GAM et les décès hors établissement retrouvés par appariement au fichier INSEE[^9]. Un seul signal, juste ou erroné, suffit à classer un patient décédé ; un décès hors CHU non retrouvé par l'appariement, ou frappé d'une opposition à la rediffusion (l'EDS respecte ces oppositions lors de la réintégration du fichier INSEE[^12]), laisse le patient « non décédé ».

[^1]: Gérer des grands répertoires, INSEE. <https://www.insee.fr/fr/information/1303544> (consulté le 2026-12-11).
[^2]: Répertoire national d'identification des personnes physiques (définition), INSEE. <https://www.insee.fr/fr/metadonnees/definition/c1602> (consulté le 2026-12-11).
[^3]: T_MCOaaB, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/t_mcoaab/> (consulté le 2026-12-11).
[^4]: Réaliser une étude sur des données en vie réelle, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/etude_vie_reelle.html> (consulté le 2026-12-11).
[^5]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^6]: Dates de décès : recueil et fiabilité, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/dates_de_deces.html> (consulté le 2026-12-11).
[^7]: Schéma formel du SNDS, table T_MCOaaB, Health Data Hub. <https://gitlab.com/healthdatahub/applications-du-hdh/schema-snds/-/blob/master/schemas/PMSI%20MCO/T_MCOaaB.json> (consulté le 2026-12-11).
[^8]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^9]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^10]: IR_BEN_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ir_ben_r/> (consulté le 2026-12-11).
[^11]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc (Inserm). <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^12]: KI_CCI_R, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^13]: Calendrier de publication, CépiDc (Inserm). <https://www.cepidc.inserm.fr/donnees-et-publications/calendrier-de-publication> (consulté le 2026-12-11).
[^12]: basilefuchs, CHU de Brest, communication du 2026-12-11.
