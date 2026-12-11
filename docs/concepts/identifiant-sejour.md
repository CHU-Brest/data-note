---
type: concept
titre: "Identifiant de séjour"
statut: brouillon
auteurs: [basilefuchs]
relecteur: null
date_relecture: null
domaines: null
unite: sejour
definition: "Identifiant qui désigne un séjour d'un patient dans un établissement de santé et relie entre elles les informations de ce séjour."
concepts_lies: []
---
# Identifiant de séjour

> [!WARNING]
> À compléter : domaines

## Définition

L'identifiant de séjour désigne un séjour d'un patient dans un établissement de santé et relie entre elles les informations qui le décrivent : unités médicales fréquentées, diagnostics, actes, facturation. L'unité est le séjour. Le concept prend **une seule valeur par séjour à chaque étape du circuit**, mais un même séjour reçoit plusieurs identifiants successifs, qui ne se remplacent pas les uns les autres.

Dans le PMSI MCO, ces identifiants sont les suivants :

| Étape | Identifiant | Rôle |
|---|---|---|
| Services administratifs de l'établissement (habituellement) | numéro administratif de séjour (NAS)[^1] | relie le séjour aux fichiers VID-HOSP et FICHCOMP[^1], et au numéro anonyme du patient par le fichier ANO-HOSP[^1] |
| Information médicale, sous le contrôle du médecin responsable | numéro de RSS ; il peut être le NAS[^1] | relie entre eux les RUM d'un même séjour, et le RSS au RSF[^1] |
| Anonymisation par DRUIDES | numéro d'index du RSA[^1] | relie le RSA au numéro anonyme du patient, par le fichier de chaînage[^1] |
| Base nationale, restituée dans le SNDS | `ETA_NUM` + `RSA_NUM`[^2] | clé de jointure des tables des séjours, pour une année donnée[^2] |

Le NAS est usuellement appelé « numéro de séjour », « numéro d'admission », « numéro d'hospitalisation » ou « numéro d'entrée ». Il est propre au séjour et ne doit pas être confondu avec l'identifiant permanent du patient[^1].

Quand le NAS et le numéro de RSS diffèrent, le médecin responsable de l'information médicale conserve leur correspondance, dans le fichier HOSP-PMSI[^1]. Le RSA ne contient ni le NAS ni le numéro de RSS. À la réception des fichiers sur la plateforme e-PMSI, un second numéro anonyme et un nouveau numéro d'index sont créés, ce qui rompt le lien entre le numéro anonyme final et les données d'amont[^1].

L'identifiant de séjour est aussi ce qui rattache le séjour à son patient : dans l'établissement, ANO-HOSP associe le NAS au numéro anonyme du patient[^1] ; dans le SNDS, la table `T_MCOaaC` associe chaque séjour à l'identifiant pseudonymisé `NIR_ANO_17`[^3].

Les autres champs du PMSI ont leur propre identifiant de séjour dans le SNDS : `RHA_NUM` en SMR (ex-SSR), `RHAD_NUM` en HAD et `RIP_NUM` en psychiatrie, chacun associé au numéro FINESS[^4].

## Sources disponibles

| Variable | Source | Granularité | Délai | Exhaustivité | Disponibilité |
|---|---|---|---|---|---|
| Identifiant de séjour de la GAM | GAM du CHU de Brest | à compléter | à compléter | à compléter | à compléter |
| Numéro administratif de séjour (NAS) et numéro de RSS[^1] | PMSI MCO du CHU de Brest | à compléter | à compléter | à compléter | à compléter |

## Pièges

> [!WARNING]
> **Un séjour n'est pas un épisode hospitalier.** Le séjour PMSI est borné à un champ d'activité : quand un patient passe du MCO à un autre champ (SMR, psychiatrie…), un NAS différent est créé pour chaque champ[^1]. Il est aussi borné à un site : depuis 2016, dans tous les établissements multi-sites, un transfert vers un autre établissement de la même entité juridique ouvre un nouveau séjour[^10]. La documentation du SNDS recommande de tenir compte de ces successions de séjours contigus pour individualiser des épisodes hospitaliers[^10]. Écrire la règle de regroupement retenue dans le protocole de l'étude.

- **Plusieurs identifiants, non interchangeables.** NAS, numéro de RSS, index du RSA et `RSA_NUM` désignent le même séjour à des étapes différentes. Le RSA ne contient ni le NAS ni le numéro de RSS, et l'index est recréé à la réception sur e-PMSI[^1] : aucun des documents consultés ne décrit de moyen de retrouver, à partir de `RSA_NUM`, le NAS d'un séjour de l'établissement.
- **NAS et identifiant patient.** Le NAS est propre au séjour ; il ne doit pas être confondu avec l'identifiant permanent du patient[^1].
- **Réadmission le même jour.** Un patient sorti puis réadmis le même jour calendaire fait un seul séjour, avec un NAS unique et un RSS unique ; deux RSS ne sont permis que si la réadmission est due à un événement indépendant du premier séjour[^1]. Une permission de quarante-huit heures au plus ne clôt pas le RUM[^1].
- **Séances.** Un RSS peut regrouper plusieurs séances identiques (« RSS-séances »), même si le guide recommande fortement un RSS par séance[^1]. Un identifiant peut alors couvrir plusieurs venues. Pour la chimiothérapie, chaque RSS reçoit un NAS différent[^1].
- **Nouveau-né resté auprès de sa mère sans NAS propre.** Le NAS de la mère est enregistré dans son RSS et dans celui du nouveau-né, et seule la mère a une ligne VID-HOSP[^1]. Un même NAS peut donc porter deux RSS.
- **Prestation interétablissements.** Le séjour dans l'établissement demandeur n'est pas clos, il est suspendu ; l'établissement prestataire, s'il hospitalise le patient, produit un RSS dont les modes d'entrée et de sortie sont codés `0`[^1]. La documentation du SNDS exclut ces prestations des requêtes sur les séjours[^11].
- **Unicité limitée.** Dans le SNDS, `RSA_NUM` n'identifie un séjour qu'avec `ETA_NUM` et pour une année donnée[^2]. Dans les tables infra-annuelles, `RSA_NUM` est régénéré à chaque lot[^12]. Jusqu'en 2017, l'AP-HP, l'AP-HM et les HCL ont transmis leur activité MCO en double, sous deux numéros FINESS et donc avec deux `RSA_NUM` pour un même séjour[^10].

### Au CHU de Brest

À compléter : identifiant de séjour de la [GAM du CHU de Brest](../sources/gam-chu-brest.md) et son lien avec le NAS et le numéro de RSS du PMSI ; identifiant de séjour de l'[EDS du CHU de Brest](../sources/eds-chu-brest.md).

[^1]: Guide méthodologique de production des informations relatives à l'activité médicale et à sa facturation en médecine, chirurgie, obstétrique et odontologie, 2026 (version publiée au BO), ATIH. <https://www.atih.sante.fr/sites/default/files/content/documents/Guide%20m%C3%A9thodo%20MCO_2026_BO_170426.pdf> (consulté le 2026-12-11).
[^2]: Schéma relationnel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/schema_relationnel_snds.html> (consulté le 2026-12-11).
[^3]: L'Essentiel du SNDS, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/essentiel_snds.html> (consulté le 2026-12-11).
[^4]: Concepts de fonctionnement des PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/concepts_pmsi.html> (consulté le 2026-12-11).
[^10]: Activité en double dans les fichiers PMSI, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/fiches/activite_en_double.html> (consulté le 2026-12-11).
[^11]: Annexes, Documentation collaborative du SNDS (Health Data Hub). <https://documentation-snds.health-data-hub.fr/snds/formation_snds/comprendre_snds/initiation/annexes.html> (consulté le 2026-12-11).
[^12]: SNIIRAM/SNDS : PMSI, mise en ligne des données du PMSI infra-annuelles 2026, communiqué du 18 août 2026, Cnam. <https://gitlab.com/healthdatahub/applications-du-hdh/documentation-snds/-/raw/master/snds/files/CNAM_NEW/pmsi/10.SNIIRAM-SNDS-PMSI_infra_annuel_2026-Com18082026.pdf> (consulté le 2026-12-11).
