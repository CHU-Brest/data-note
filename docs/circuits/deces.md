---
type: circuit
titre: "Circuit de l'information sur le décès"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
concepts: [concepts/statut-vital, concepts/date-deces, concepts/lieu-deces, concepts/cause-initiale-deces, concepts/causes-associees-deces]
---
# Circuit de l'information sur le décès

Ce circuit suit l'information produite par un décès survenu à l'hôpital, du constat jusqu'aux bases exploitables : PMSI, causes médicales de décès du CépiDc, RNIPP et fichier des personnes décédées de l'INSEE, SNDS et, au CHU de Brest, GAM et EDS. Il reprend un schéma établi au CHU de Brest[^canvas].

## Schéma

```mermaid
flowchart TB
  subgraph intra["Parcours intra-hospitalier"]
    constat["Décès constaté dans l'établissement"]
    dpi["DPI : saisie du décès"]
    dim["DIM : RUM et RSS, mode de sortie 9"]
    pmsi["PMSI national, ATIH"]
    morgue["Chambre mortuaire"]
    registre["Registre des décès"]
  end
  subgraph extra["Parcours extra-hospitalier"]
    cert["Certificat de décès, CertDc"]
    cepidc["CépiDc, Inserm"]
    mairie["Mairie du lieu de décès"]
    insee["INSEE : RNIPP"]
    amo["Assurance maladie : RNIAM"]
    spf["Santé publique France : SurSaUD"]
    fpd["Fichier des personnes décédées"]
    snds["SNDS"]
  end
  subgraph chu["CHU de Brest"]
    gam["GAM"]
    eds["EDS"]
  end
  constat --> dpi
  dpi -->|"saisie"| dim
  dim -->|"e-PMSI"| pmsi
  dim -.->|"contrôle de cohérence"| gam
  constat -->|"dépôt du corps"| morgue
  morgue -->|"inscription"| registre
  registre -->|"signal"| gam
  constat -->|"certification"| cert
  cert -->|"volet médical"| cepidc
  cert -->|"volet administratif"| mairie
  cepidc -->|"en continu"| spf
  cepidc -->|"base annuelle"| snds
  pmsi --> snds
  mairie -->|"bulletin 7 bis"| insee
  insee <-.->|"synchronisation"| cepidc
  insee -->|"quotidien"| amo
  insee -->|"quotidien"| spf
  insee -->|"mensuel"| fpd
  insee -.->|"retour externe"| gam
  gam -->|"décès hospitaliers"| eds
  fpd -->|"appariement"| eds
```

Les flèches en pointillé signalent un rapprochement entre deux sources (contrôle, synchronisation) ou un flux dont le canal reste à préciser.

## Étapes

### Parcours intra-hospitalier

1. **Décès constaté dans l'établissement.** Le décès fait l'objet d'un constat médical dans l'établissement. Trois flux en partent : la saisie dans le dossier patient informatisé, le dépôt du corps en chambre mortuaire et le certificat de décès[^canvas].
2. **DPI.** Le soignant renseigne le décès dans le dossier patient informatisé, avec la date, l'heure et le service[^canvas]. Les certificats électroniques peuvent être pré-alimentés à partir du dossier patient informatisé de l'établissement[^spf-certif].
3. **DIM : RUM et RSS.** En MCO, un décès donne toujours lieu à un RUM, quel que soit le temps écoulé entre l'entrée et le décès, sauf certains cas relevant de la gradation des soins[^atih-mco]. Le mode de sortie est codé 9 « Décès : le patient est décédé dans l'unité médicale », et la date de sortie enregistrée est celle du décès, même si des prélèvements d'organes ou de tissus ont lieu plus tard[^atih-mco]. Le DIM valide le RUM et le RSS et contrôle leur cohérence avec la GAM[^canvas].
4. **PMSI national (ATIH).** Les résumés sont rendus anonymes puis télétransmis sur la plateforme e-PMSI ; une fois validés, ils alimentent la base nationale du PMSI[^atih-mco]. Le code 9 « Décès » existe aussi dans les recueils SMR et psychiatrie, avec le même libellé[^atih-smr][^atih-psy], et en HAD, où il signifie que « la prise en charge cesse du fait du décès du patient »[^atih-had]. Le SNDS chaîne le PMSI aux données de l'Assurance maladie et aux causes médicales de décès[^snds-intro] : voir [PMSI MCO (via le SNDS)](../sources/pmsi-mco-snds.md) et [Date de décès](../concepts/date-deces.md).
5. **Chambre mortuaire.** Un établissement de santé, public ou privé, doit disposer d'au moins une chambre mortuaire dès qu'il enregistre un nombre moyen annuel de décès au moins égal à deux cents, apprécié sur les trois dernières années civiles (art. R. 2223-90 du CGCT)[^r2223-90]. La famille a accès au défunt, dans toute la mesure du possible, avant le dépôt du corps en chambre mortuaire, sans que ce dépôt soit différé de plus de dix heures (art. R. 2223-93 du CGCT)[^r2223-93].
6. **Registres des décès.** Le code de la santé publique prévoit deux registres distincts :
   - dans ses dispositions propres aux établissements publics de santé, les décès sont inscrits sur un registre spécial, transmis dans les vingt-quatre heures au bureau d'état civil de la mairie (art. R. 1112-71)[^r1112-71] ;
   - les établissements de santé tiennent un registre de suivi du corps des personnes décédées, du constat du décès jusqu'au départ du corps de l'établissement ; un arrêté fixe les informations qu'il contient et leur durée de conservation (art. R. 1112-76-1)[^r1112-76-1]. L'arrêté du 5 janvier 2007 impose de le conserver cinquante ans[^arrete-registre].

   L'inscription au registre signale le décès à la GAM[^canvas].

### Parcours extra-hospitalier

1. **Certificat de décès.** Le certificat conditionne l'autorisation de fermeture du cercueil (art. L. 2223-42 du CGCT) ; il est établi par un médecin[^cepidc-collecte]. Depuis l'article 56 de la loi n° 2025-199 du 28 février 2025, un infirmier diplômé d'État peut aussi, sous conditions, établir le certificat de décès d'une personne majeure, sauf décès sur la voie publique ou dans un lieu recevant du public, et sauf mort manifestement violente[^spf-certif]. La certification électronique par CertDc est obligatoire pour tout décès en établissement de santé ou médico-social depuis le 1er juin 2022 (décret n° 2022-284 du 28 février 2022), sauf exceptions[^cepidc-collecte][^cepidc-modeles]. Le certificat comporte deux volets[^spf-certif] :
   - le volet administratif, nominatif, destiné à la mairie et aux opérateurs funéraires[^cepidc-stat] ;
   - le volet médical, anonyme et confidentiel, qui contient les causes du processus morbide ayant conduit au décès, les causes associées (comorbidités) et le type de lieu du décès (hôpital, domicile, voie publique…)[^spf-certif]. Ses seules informations administratives sont la date de naissance, la date de décès, le sexe, et les communes de décès et de domicile[^cnam-v8].
2. **CépiDc (Inserm).** En certification électronique, le volet médical est transmis dès la validation du certificat et disponible dans les minutes qui suivent au CépiDc et à Santé publique France[^spf-sursaud]. Sur papier, la mairie envoie le volet médical fermé à l'ARS avec le bulletin 7 dans les 8 jours suivant le décès ; l'ARS transmet les certificats au plus tard le 10 du mois suivant, puis un prestataire les numérise pour le CépiDc : ce circuit peut prendre jusqu'à 4 mois[^cepidc-collecte]. Le CépiDc envoie à l'INSEE les informations administratives dont il dispose, sans aucune donnée médicale, pour que l'INSEE les apparie aux bulletins de décès et au RNIPP[^cnam-v8]. Il code toutes les causes mentionnées en CIM-10 et détermine la cause initiale du décès[^cepidc-traitements]. Il aligne sa base sur les décès de l'état civil tenus par l'INSEE : les décès sans volet médical reçu sont ajoutés avec une cause inconnue, les doublons supprimés ; cet alignement se fait tous les mois en date de réception, puis chaque année en date d'événement[^cepidc-traitements]. Voir [Cause initiale de décès](../concepts/cause-initiale-deces.md) et [Causes associées de décès](../concepts/causes-associees-deces.md).
3. **SNDS.** Les causes médicales de décès sont intégrées au SNDS dans deux tables : KI_CCI_R (circonstances et cause initiale, une ligne par décès survenu en France, pour chaque année dont le codage est finalisé) et KI_ECD_R (ensemble des causes, plusieurs lignes possibles par décès)[^snds-kicci][^cnam-v8]. Elles sont rattachées au référentiel des bénéficiaires IR_BEN_R par un appariement indirect, sur l'année, le mois et le jour de décès, le sexe, l'année et le mois de naissance, le département et la commune de résidence[^cnam-v8]. La variable DCD_IDT_TOP indique si le décès est apparié[^snds-kicci]. Voir [Causes médicales de décès du CépiDc (via le SNDS)](../sources/cepidc-snds.md).
4. **Mairie du lieu de décès.** Le décès doit être déclaré à la mairie du lieu de décès dans les 24 heures, par le service hospitalier, l'opérateur funéraire ou un proche ; la mairie dresse l'acte de décès[^insee-processus]. Quand le certificat est rédigé dans CertDc, elle reçoit le volet administratif par voie électronique si elle est raccordée au Hub d'échange de l'État (HubEE), sinon sur papier, imprimé depuis CertDc[^spf-certif]. Au 1er avril 2025, 15 % des communes de France étaient raccordées ; les décès survenus dans ces communes représentaient environ les trois quarts des décès de 2024 (73 % dans le tableau du bulletin, 74 % dans son texte)[^spf-certif]. Les opérateurs funéraires habilités téléchargent le volet administratif sur le Portail des opérations funéraires (POF) quand le certificat a été rédigé dans CertDc et qu'un mandat familial leur est confié[^spf-certif].
5. **INSEE : RNIPP.** La mairie transmet à l'INSEE le bulletin 7 bis (avis de décès), qui entraîne l'apposition de la mention de décès au RNIPP, au plus tard 8 jours après la rédaction de l'acte[^insee-modalites]. Selon un document INSEE non daté (postérieur à 2020), 92 % des décès lui sont transmis par voie dématérialisée ; les bulletins sont traités chaque nuit et plus de 97,5 % des bulletins de décès sont traités dans les 20 jours suivant le décès[^insee-processus]. Le décès entraîne la radiation du répertoire électoral unique et la mise à jour des droits sociaux[^insee-plaquette].
6. **Assurance maladie : RNIAM.** Le RNIPP alimente chaque jour le RNIAM, qui sert à l'affiliation à un régime de sécurité sociale et à la mise à jour des pensions de retraite[^insee-recueil].
7. **Santé publique France : SurSaUD.** Santé publique France surveille la mortalité à partir des données d'état civil transmises par l'INSEE et des certificats électroniques, deux des quatre sources du dispositif SurSaUD[^spf-sursaud]. L'INSEE lui transmet chaque jour les décès envoyés par les communes, mais seulement pour celles dont les envois à l'INSEE sont dématérialisés[^insee-modalites]. Pour chaque décès, l'INSEE transmet la date de naissance, le sexe, la date et la commune de décès ; 90 % des décès observés un jour donné dans les communes du réseau sont reçus dans la semaine qui suit[^spf-sursaud]. L'analyse en routine s'appuie sur un échantillon de 5 000 communes qui transmettent leurs données depuis 2011, soit 85 % de la mortalité nationale ; la mortalité en zone rurale ou semi-rurale y est moins couverte[^spf-sursaud].
8. **Fichier des personnes décédées.** L'INSEE publie, à partir des informations reçues des communes, des fichiers CSV mensuels pour l'année en cours, annuels pour les années précédentes et décennaux depuis 1970[^insee-fpd]. Chaque décès y figure avec le nom, les prénoms, le sexe, la date de naissance, le code et le libellé du lieu de naissance, la date du décès, le code du lieu de décès et le numéro d'acte ; les décès survenus à l'étranger sont inclus[^insee-fpd]. Voir [Fichier des personnes décédées (INSEE)](../sources/insee-fichier-deces.md) et [Lieu de décès](../concepts/lieu-deces.md).

### CHU de Brest

> [!NOTE]
> Spécifique au CHU de Brest.

1. **GAM** (gestion administrative des malades). Elle porte la sortie administrative « décès » et le statut vital du patient, mis à jour par un retour externe issu de l'INSEE[^canvas]. Voir [GAM du CHU de Brest](../sources/gam-chu-brest.md).
2. **EDS** (entrepôt de données de santé). Il combine les décès hospitaliers issus de la GAM et l'appariement au fichier INSEE des personnes décédées pour les décès hors établissement ; le statut vital est l'union des deux sources[^canvas]. Voir [EDS du CHU de Brest](../sources/eds-chu-brest.md) et [Statut vital](../concepts/statut-vital.md).

## Points d'attention

- **Le fichier INSEE ne certifie pas le statut vital.** L'INSEE ne garantit pas que ses fichiers sont exempts d'omissions ou d'erreurs ; ils ne peuvent « en aucun cas être utilisés dans un but de certification du statut vital des personnes ». Les fichiers de 1970 à 1975 peuvent comporter des manques[^insee-fpd].
- **Date d'enregistrement, pas date de décès.** Le contenu des fichiers repose sur la date d'enregistrement du décès par l'INSEE, et non sur la date de survenue. L'écart avec la date de décès tient au délai légal d'une semaine pour la transmission des bulletins, au délai postal et de saisie des bulletins papier, et aux jours fériés : le fichier d'un mois peut contenir des décès plus anciens, et un décès peut n'apparaître qu'un ou plusieurs mois plus tard[^insee-fpd].
- **Aucune correction après diffusion.** Chaque décès est diffusé une seule fois, le mois suivant son enregistrement ; les corrections apportées ensuite au RNIPP n'y apparaissent pas[^insee-fpd].
- **Oppositions à la rediffusion.** Les héritiers ou ayants droit peuvent s'opposer à la rediffusion des données d'un défunt (article 85 de la loi Informatique et libertés). Les rediffuseurs doivent exclure les décès figurant dans le fichier des oppositions centralisé par l'INSEE, identifiés par leur date, leur lieu et leur numéro d'acte ; cette obligation ne s'applique pas à l'INSEE, soumis à une obligation légale de diffusion[^insee-fpd]. Le filtrage des oppositions incombe donc au rediffuseur, pas à l'INSEE. Au CHU de Brest, l'EDS respecte ces oppositions lorsqu'il réintègre le fichier : les décès inscrits au fichier des oppositions ne sont pas repris[^chu-oppositions].
- **Appariement sur traits d'identité.** Le fichier ne contient pas de NIR : les seules informations diffusées sont le nom, les prénoms, le sexe, la date et le lieu de naissance, la date et le lieu de décès et le numéro d'acte[^insee-fpd]. Tout appariement à une autre source repose donc sur ces traits d'identité.
- **CertDc n'est pas exhaustif, même à l'hôpital.** En 2024, 47 % de la mortalité nationale est certifiée par voie électronique, 70 % pour la mortalité hospitalière[^spf-sursaud] ; le bulletin régional de juin 2025 donne 48 à 49 % pour la France[^spf-certif]. Un décès hospitalier peut donc encore suivre le circuit papier et ses délais.
- **Délai des causes de décès dans le SNDS.** Les décès de 2023 ont été mis à disposition le 31 juillet 2025, ceux de 2024 le 8 septembre 2026[^cnam-v8].
- **Appariement SNDS partiel.** En 2024, 87,1 % des décès sont appariés au référentiel des bénéficiaires[^cnam-2024]. Toutes les causes de décès restent disponibles, appariées ou non ; les seuls décès appariés ne sont pas représentatifs de l'ensemble[^cnam-v8]. Pour 11 493 décès de 2024, le CépiDc n'a pas reçu de volet médical : la cause est codée R99 « Pas de certificat »[^cnam-2024].
- **Date de décès du référentiel SNDS.** Certains régimes n'alimentent pas la date de décès dans IR_BEN_R ; elle y est alors forcée au 1er janvier 1600[^cnam-v8].
- **PMSI : décès hospitaliers seulement.** En MCO, le mode de sortie 9 signifie que le patient est décédé dans l'unité médicale[^atih-mco] : le PMSI ne repère que les décès survenus en cours d'hospitalisation. La Cnam estime que, pour un patient décédé en cours de séjour, la date de fin de séjour s'écarte d'au plus un jour de la date de décès dans plus de 99 % des cas[^cnam-v8].

> [!WARNING]
> À vérifier :
>
> - le canal par lequel la GAM reçoit le « retour externe » de l'INSEE (flèche en pointillé du schéma) ;
> - l'existence d'une version agrégée du fichier des personnes décédées sur data.gouv.fr, ses formats et sa prise en compte des oppositions ;
> - la date de mise en ligne du fichier des personnes décédées en open data.

[^canvas]: Schéma « Circuit de l'information décès à l'hôpital », CHU de Brest, communication du 2026-12-11.
[^spf-certif]: Certification électronique des décès, édition région Normandie, 18 juin 2025, Santé publique France. <https://www.santepubliquefrance.fr/sites/default/files/rdd/document/bullreg_certif_deces_normandie_20260618.pdf> (consulté le 2026-12-11).
[^atih-mco]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, version provisoire, décembre 2025, ATIH. <https://www.atih.sante.fr/sites/default/files/public/content/5112/guide_methodo_mco_2026_version_provisoire.pdf> (consulté le 2026-12-11).
[^atih-smr]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en soins médicaux et de réadaptation, version provisoire 2026, ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/guide_methodologique_smr_2026_version_provisoire_121225.pdf> (consulté le 2026-12-11).
[^atih-psy]: Guide méthodologique de production du recueil d'informations médicalisé en psychiatrie, version provisoire, janvier 2026, ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/guide_methodo_psy_2026_version_provisoire_010126.pdf> (consulté le 2026-12-11).
[^atih-had]: Guide méthodologique de production des recueils d'informations standardisés de l'hospitalisation à domicile, version provisoire, décembre 2025, ATIH. <https://www.atih.sante.fr/sites/default/files/public/content/5121/guide-methodologique-had-2026_versionprovisoire_111225_0.pdf> (consulté le 2026-12-11).
[^snds-intro]: Qu'est-ce que le SNDS ?, Documentation du SNDS, Health Data Hub. <https://documentation-snds.health-data-hub.fr/snds/introduction/01-snds> (consulté le 2026-12-11).
[^r2223-90]: Article R2223-90 du code général des collectivités territoriales, Légifrance. <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023512988> (consulté le 2026-12-11).
[^r2223-93]: Article R2223-93 du code général des collectivités territoriales, Légifrance. <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023513014> (consulté le 2026-12-11).
[^r1112-71]: Article R1112-71 du code de la santé publique, Légifrance. <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006908256> (consulté le 2026-12-11).
[^r1112-76-1]: Article R1112-76-1 du code de la santé publique, Légifrance. <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006908267> (consulté le 2026-12-11).
[^arrete-registre]: Arrêté du 5 janvier 2007 relatif au registre prévu à l'article R. 1112-76-1 du code de la santé publique et portant modification de l'arrêté du 7 mai 2001 relatif aux prescriptions techniques applicables aux chambres mortuaires des établissements de santé, Légifrance. <https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000427777> (consulté le 2026-12-11).
[^cepidc-collecte]: Comment sont collectées les données ?, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/comment-sont-collectees-les-donnees> (consulté le 2026-12-11).
[^cepidc-modeles]: Nouveaux modèles de certificats de décès au 1er janvier 2025, CépiDc (Inserm). <https://www.cepidc.inserm.fr/actualites-et-evenements/nouveaux-modeles-de-certificats-de-deces-au-1er-janvier-2025> (consulté le 2026-12-11).
[^cepidc-stat]: La statistique sur les causes médicales de décès, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/la-statistique-sur-les-causes-medicales-de-deces> (consulté le 2026-12-11).
[^cepidc-traitements]: Traitements, CépiDc (Inserm). <https://www.cepidc.inserm.fr/production-des-causes-de-deces/traitements> (consulté le 2026-12-11).
[^cnam-v8]: Documentation à l'attention des utilisateurs concernant l'intégration des causes médicales de décès dans le Système national des données de santé, version 8, communication du 8 septembre 2026, Cnam et CépiDc. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/05.Documentation_utilisateurs_causes_de_d%C3%A9c%C3%A8s_dans_SNDS_V8_20260908.pdf> (consulté le 2026-12-11).
[^cnam-2024]: SNDS : Causes médicales de décès – Mise à disposition des données de 2024, communiqué du 8 septembre 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/autres_composantes_snds/causes_medicales_de_deces/06.SNDS-Causes_de_d%C3%A9c%C3%A8s_2024-Com20260908.pdf> (consulté le 2026-12-11).
[^snds-kicci]: KI_CCI_R, Documentation du SNDS, Health Data Hub. <https://documentation-snds.health-data-hub.fr/tables/ki_cci_r/> (consulté le 2026-12-11).
[^insee-processus]: De la déclaration des décès à la publication des statistiques, INSEE. <https://www.insee.fr/fr/statistiques/fichier/1303477/processus_deces.pdf> (consulté le 2026-12-11).
[^insee-modalites]: Modalités de transmission des informations d'état civil à l'Insee par les communes, INSEE. <https://www.insee.fr/fr/statistiques/fichier/1303477/ModalitesEchangesCommunesInsee_2023.pdf> (consulté le 2026-12-11).
[^insee-plaquette]: Les envois d'informations d'état civil à l'Insee : lesquels ? Dans quels délais ? Pourquoi ?, version du 24 septembre 2024, INSEE. <https://www.insee.fr/fr/statistiques/fichier/1303477/Plaquette-transmis-bulletin-etatcivil.pdf> (consulté le 2026-12-11).
[^insee-recueil]: Recueil des données d'état civil, INSEE. <https://www.insee.fr/fr/information/1303477> (consulté le 2026-12-11).
[^spf-sursaud]: Mortalité, Surveillance syndromique SurSaUD, Santé publique France. <https://www.santepubliquefrance.fr/surveillance-syndromique-sursaud-R/mortalite> (consulté le 2026-12-11).
[^insee-fpd]: Fichiers des personnes décédées depuis 1970, INSEE. <https://www.insee.fr/fr/information/4190491> (consulté le 2026-12-11).
[^chu-oppositions]: basilefuchs, CHU de Brest, communication du 2026-12-11.
