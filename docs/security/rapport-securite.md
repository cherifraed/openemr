# Rapport de sécurité — MediTrack

**Projet :** MediTrack — Plateforme basée sur OpenEMR  
**Version évaluée :** OpenEMR 8.0.0 Patch 2  
**Nature du document :** Rapport d'évaluation de sécurité  
**Environnement :** Laboratoire DevSecOps  
**Date :** Décembre 2026

---

## 1. Introduction

### 1.1 Contexte du projet

MediTrack est un projet de sécurisation et d'amélioration d'une plateforme de gestion médicale basée sur OpenEMR, une application open source de gestion des dossiers médicaux électroniques.

Le projet s'inscrit dans une démarche DevSecOps visant à intégrer les contrôles de sécurité tout au long du cycle de développement, depuis l'analyse du code source jusqu'à la sécurisation de l'environnement d'exécution.

La nature des données manipulées par une plateforme médicale impose une attention particulière à la confidentialité, à l'intégrité et à la disponibilité des informations. Une mauvaise configuration, une faiblesse de contrôle d'accès ou une dépendance vulnérable pourrait affecter la sécurité de la plateforme.

### 1.2 Objectifs de l'évaluation

L'évaluation vise à :

- Identifier les risques de sécurité présents dans le code source et les dépendances.
- Examiner la gestion des secrets et des configurations sensibles.
- Évaluer la sécurité des conteneurs Docker et de leur communication réseau.
- Tester des mécanismes de segmentation et de contrôle d'accès dans Kubernetes.
- Examiner les mécanismes de détection d'événements de sécurité.
- Intégrer des contrôles automatisés dans une chaîne CI/CD.
- Proposer des mesures correctives et des recommandations adaptées.

L'objectif n'est pas de déclarer l'application totalement sécurisée, mais de mesurer les contrôles mis en place, d'identifier les risques résiduels et de documenter les limites de l'évaluation.

## 2. Périmètre de l'évaluation

### 2.1 Composants applicatifs

L'évaluation porte sur une version d'OpenEMR 8.0.0 utilisée comme base de MediTrack.

Les éléments examinés comprennent notamment :

- Le code source PHP.
- Les mécanismes d'authentification et de contrôle d'accès.
- Les fonctions liées aux exports et aux signatures du portail patient.
- Les dépendances PHP gérées par Composer.
- Les composants JavaScript et leurs dépendances.
- Les configurations nécessaires au déploiement.

### 2.2 Infrastructure et conteneurs

L'environnement Docker comprend principalement :

- Un conteneur applicatif OpenEMR.
- Un conteneur de base de données MariaDB.
- Un réseau frontal permettant l'accès à l'application.
- Un réseau interne réservé aux communications entre composants.

Les ports applicatifs sont exposés localement sur `127.0.0.1:8080` et `127.0.0.1:8443`.

L'évaluation examine notamment l'isolation réseau, les privilèges des conteneurs, les restrictions de ressources et les paramètres de sécurité du runtime.

### 2.3 Environnement Kubernetes

Des expérimentations complémentaires ont été réalisées dans des clusters de laboratoire distincts.

Elles portent sur :

- La segmentation réseau avec Calico.
- Les politiques Kubernetes de type Default Deny.
- Les communications autorisées entre OpenEMR et MariaDB.
- Les restrictions DNS.
- Les contrôles d'admission avec Kyverno.
- L'analyse de configuration avec Trivy.

Ces expérimentations ne doivent pas être interprétées comme la preuve d'un déploiement Kubernetes de production entièrement opérationnel.

### 2.4 Chaîne CI/CD

Le périmètre comprend également le workflow :

` .github/workflows/meditrack-security.yml `

Ce workflow prévoit plusieurs contrôles automatisés :

- Gitleaks pour la détection de secrets.
- Semgrep pour l'analyse statique.
- Trivy pour les vulnérabilités et configurations.
- Composer Audit pour les dépendances PHP.
- npm audit pour les dépendances JavaScript.
- Des contrôles de syntaxe et de configuration.

L'exécution complète et réussie de la dernière version du pipeline reste à confirmer.

## 3. Architecture technique

### 3.1 Architecture générale

MediTrack repose sur une architecture applicative conteneurisée.

Le conteneur OpenEMR assure le traitement des requêtes applicatives et communique avec MariaDB pour les opérations de persistance.

La séparation des réseaux Docker limite l'exposition directe de la base de données :

- Le réseau frontal permet l'accès au service applicatif.
- Le réseau backend est configuré comme réseau interne.
- OpenEMR est connecté aux deux réseaux.
- MariaDB est uniquement connectée au réseau backend.

Cette organisation réduit la surface d'exposition de la base de données, sans remplacer les contrôles d'authentification et d'autorisation au niveau applicatif.

### 3.2 Sécurité des conteneurs

Les contrôles observés comprennent :

- Désactivation du mode privilégié.
- Activation de `no-new-privileges`.
- Limitation de la mémoire.
- Limitation du nombre de processus.
- Limitation des ressources CPU.

Cependant, les configurations observées ne définissent pas encore un système de fichiers racine en lecture seule et ne démontrent pas une suppression complète des capacités Linux.

Ces éléments restent des axes d'amélioration.

### 3.3 Architecture Kubernetes

Les expérimentations Kubernetes ont permis d'évaluer la segmentation des communications entre workloads.

Une politique Default Deny a été appliquée dans un environnement de test. Les communications nécessaires ont ensuite été autorisées explicitement :

- DNS vers CoreDNS en UDP/TCP 53.
- Communication OpenEMR vers MariaDB en TCP 3306.
- Communication entrante vers MariaDB limitée aux workloads OpenEMR autorisés.

Les tests ont confirmé la résolution DNS, la communication avec la base de données et le blocage de communications non autorisées dans le périmètre testé.

L'application OpenEMR n'a toutefois pas terminé son initialisation dans cet environnement, notamment en raison de l'absence du fichier `sites/default/sqlconf.php`.

### 3.4 Chaîne de sécurité

La chaîne CI/CD vise à intégrer les contrôles de sécurité au processus de livraison.

Elle sépare les vérifications en plusieurs jobs afin de couvrir le code source, les dépendances et les configurations d'infrastructure.

Cette approche permet de détecter plus tôt les problèmes potentiels. Elle nécessite néanmoins une validation des règles de blocage, des résultats des exécutions et du traitement des alertes avant d'être considérée comme pleinement opérationnelle.

## 4. Méthodologie d'audit

### 4.1 Approche générale

L'évaluation combine plusieurs approches complémentaires :

1. Analyse statique du code source.
2. Analyse des dépendances.
3. Détection de secrets.
4. Analyse de sécurité des conteneurs.
5. Tests de segmentation réseau.
6. Analyse dynamique passive de l'application.
7. Examen des mécanismes de détection et de journalisation.
8. Analyse des risques selon STRIDE et OWASP.

Les activités ont été réalisées dans un environnement de laboratoire et sur les composants du projet.

### 4.2 Outils utilisés

| Outil | Utilisation |
|---|---|
| Semgrep | Analyse statique du code source |
| Gitleaks | Détection de secrets dans les fichiers |
| Composer Audit | Identification des dépendances PHP vulnérables |
| npm audit | Analyse des dépendances JavaScript |
| Trivy | Analyse des images, fichiers et configurations |
| OWASP ZAP | Analyse dynamique passive |
| Docker | Conteneurisation et inspection runtime |
| Kubernetes / kind | Expérimentations d'orchestration |
| Calico | Application des politiques réseau |
| Kyverno | Validation des configurations Kubernetes |
| Python | Normalisation et détection d'événements |

### 4.3 Précautions d'interprétation

Les résultats des outils automatisés ne constituent pas tous des vulnérabilités confirmées.

Les résultats Semgrep et Gitleaks nécessitent une qualification manuelle. De même, une alerte Trivy identifie un écart ou une vulnérabilité potentielle qui doit être analysé dans son contexte.

Les tests dynamiques réalisés ne couvrent pas toutes les fonctionnalités authentifiées de l'application.

Les conclusions de ce rapport distinguent donc les constats vérifiés, les résultats nécessitant une investigation supplémentaire et les contrôles dont la validation reste incomplète.

## 5. Résultats de l'évaluation de sécurité

### 5.1 Analyse statique du code source — Semgrep

Semgrep a été utilisé pour identifier des constructions de code potentiellement risquées dans le projet.

Le rapport de référence contient 1 865 résultats répartis comme suit :

| Niveau | Nombre de résultats |
|---|---:|
| ERROR | 911 |
| MEDIUM | 5 |
| WARNING | 949 |
| **Total** | **1 865** |

Plusieurs familles de règles ont été observées :

- Réflexion de données issues de requêtes dans des réponses.
- Liens HTTP non chiffrés.
- Attributs d'action modifiables.
- Utilisation de noms de fichiers contrôlés par des entrées.
- Constructions SQL potentiellement sensibles.

Ces résultats constituent une base d'investigation et ne correspondent pas automatiquement à 1 865 vulnérabilités confirmées.

Le workflow CI/CD prévoit une comparaison des résultats ERROR avec la révision de référence afin de bloquer l'introduction de nouveaux résultats de cette sévérité.

**Évaluation :** analyse statique réalisée, mais qualification et correction exhaustive des résultats encore nécessaires.

### 5.2 Détection de secrets — Gitleaks

Gitleaks a identifié 298 détections dans le périmètre analysé.

| Type de détection | Nombre |
|---|---:|
| JWT | 220 |
| Clés API génériques | 31 |
| En-têtes d'authentification curl | 22 |
| Clés privées | 21 |
| Jetons GitHub PAT | 4 |
| **Total** | **298** |

Une concentration importante de détections JWT se trouve dans le fichier :

`tests/Tests/data/single_patient_api_test_run.json`

D'autres détections concernent des fichiers de configuration de développement, des certificats de test et des fichiers contenant des exemples.

Les quatre détections de jetons GitHub PAT nécessitent une validation de leur authenticité. Si un jeton est réel et encore actif, sa révocation et son remplacement sont nécessaires.

Les clés privées présentes dans les répertoires de tests doivent également être distinguées des clés réellement utilisées en environnement opérationnel.

La présence d'une détection ne prouve donc pas à elle seule qu'un secret actif a été exposé.

**Évaluation :** détection effectuée ; classification et validation individuelle des résultats restent nécessaires.

### 5.3 Analyse des dépendances — Composer Audit

L'analyse initiale des dépendances PHP a identifié :

- 144 avis de sécurité.
- 28 packages concernés.
- 3 avis critiques.

Après des mises à jour ciblées, une analyse ultérieure a présenté les résultats suivants :

| Sévérité | Nombre d'avis |
|---|---:|
| Critique | 0 |
| Élevée | 29 |
| Moyenne | 43 |
| Faible | 19 |
| Non spécifiée | 3 |
| **Total** | **94** |

Plusieurs composants ont fait l'objet de mises à jour, notamment :

- `phpoffice/phpspreadsheet` vers 5.13.0.
- `symfony/psr-http-message-bridge` vers 6.4.53.
- `twig/twig` vers 3.32.0.

Ces mises à jour ont contribué à réduire le nombre d'avis identifiés, notamment les avis critiques.

Il reste toutefois 94 avis dans l'analyse ultérieure. L'absence d'avis critiques ne signifie pas que toutes les dépendances sont exemptes de risques.

**Évaluation :** amélioration mesurée de la situation des dépendances ; traitement des avis élevés et autres avis encore nécessaire.

### 5.4 Analyse des conteneurs — Docker et Trivy

L'environnement Docker a fait l'objet d'une inspection des paramètres de sécurité et des ressources.

Les contrôles observés comprennent :

- `Privileged=false` pour OpenEMR et MariaDB.
- `no-new-privileges:true`.
- Des limites de mémoire et de CPU.
- Des limites de processus.
- Une séparation entre réseau frontal et réseau backend.

Des écarts subsistent néanmoins :

- Le système de fichiers racine des deux conteneurs n'est pas configuré en lecture seule.
- Une suppression complète des capacités Linux n'est pas démontrée.
- La configuration d'exécution non privilégiée doit être approfondie.

Les configurations doivent être renforcées progressivement, avec des tests de compatibilité afin d'éviter de perturber le fonctionnement de l'application ou de MariaDB.

**Évaluation :** segmentation réseau et restrictions de ressources observées ; durcissement du runtime encore incomplet.

### 5.5 Sécurité Kubernetes

Les expérimentations Kubernetes ont évalué les contrôles réseau et les politiques d'admission.

#### Segmentation réseau

Avec Calico v3.33.1, des politiques ont été appliquées dans l'espace de noms de test `meditrack-realtest`.

Les tests ont confirmé :

- Le fonctionnement de la résolution DNS autorisée.
- La communication OpenEMR vers MariaDB sur TCP 3306.
- Le fonctionnement du contrôle de santé de MariaDB.
- Le blocage de communications non autorisées dans les scénarios testés.
- L'état disponible des workloads et le rattachement des volumes persistants.

Les tests ne démontrent pas une couverture exhaustive de toutes les communications possibles, notamment de l'ensemble des flux sortants.

L'application n'a pas terminé son initialisation dans cet environnement en raison de l'absence du fichier `sites/default/sqlconf.php`.

#### Contrôle d'admission Kyverno

Kyverno v1.20.0 a été utilisé pour tester une politique de sécurité des pods.

Les résultats observés sont les suivants :

- Un pod non conforme a été rejeté.
- Un pod respectant les exigences a été accepté.
- La politique `meditrack-pod-security` était opérationnelle pendant les tests.

Cette expérimentation confirme le fonctionnement du contrôle d'admission dans le périmètre testé.

#### Résultats Trivy

L'analyse de configuration Kubernetes a identifié cinq résultats de sévérité HIGH :

| Règle | Nombre | Écart observé |
|---|---:|---|
| KSV-0014 | 3 | `readOnlyRootFilesystem` non activé |
| KSV-0118 | 2 | Paramètres de contexte de sécurité et exécution privilégiée à examiner |
| **Total** | **5** | |

Ces résultats restent des points de durcissement à traiter. Ils ne doivent pas être considérés comme corrigés tant qu'une modification et une nouvelle validation ne sont pas documentées.

**Évaluation :** contrôles réseau et admission testés avec succès dans des scénarios ciblés ; durcissement des workloads encore incomplet.

### 5.6 Tests dynamiques — OWASP ZAP

Une analyse passive de référence a été effectuée avec OWASP ZAP sur :

`https://127.0.0.1:8443`

Le scan a couvert 40 URL.

| Résultat | Nombre |
|---|---:|
| PASS | 50 |
| WARN | 18 |
| FAIL | 0 |

Les avertissements concernent notamment :

- Les en-têtes de sécurité.
- Les attributs des cookies.
- Les directives de cache.
- La politique CSP.
- Les indicateurs liés à la protection contre les requêtes CSRF.

Cette analyse était passive et non authentifiée. Elle ne couvre donc pas l'ensemble des fonctionnalités accessibles après connexion et ne démontre pas l'absence de vulnérabilités exploitables.

Les avertissements doivent être examinés selon leur pertinence et leur contexte applicatif.

**Évaluation :** analyse dynamique passive réalisée ; tests authentifiés et vérifications complémentaires restent nécessaires.

### 5.7 Contrôles CI/CD

Le workflow `meditrack-security.yml` prévoit l'intégration de plusieurs outils de sécurité.

Les contrôles sont répartis entre trois domaines :

| Job | Principaux contrôles |
|---|---|
| Security | Gitleaks, Semgrep, Trivy, validation Docker Compose et PHP |
| Dependencies | Composer Audit et npm audit |
| IaC | Analyse de configuration avec Trivy |

Le workflow prévoit également :

- Une comparaison des résultats Semgrep avec une révision de référence.
- Un contrôle des nouvelles détections Gitleaks.
- Des seuils de blocage configurés pour certains résultats.
- La conservation des rapports comme artefacts pendant 30 jours.

La configuration du workflow est documentée, mais l'exécution complète et réussie de sa dernière version n'est pas encore confirmée par les éléments examinés.

**Évaluation :** chaîne de contrôles définie ; exécution complète et réussite de la dernière version du workflow non vérifiées à la date de rédaction.

## 6. Vulnérabilités identifiées et mesures correctives

### 6.1 Synthèse des constats

Les constats sont regroupés selon leur nature et leur état de traitement.

| Référence | Constat | État |
|---|---|---|
| VULN-001 | Écart de durcissement : système de fichiers racine Kubernetes non configuré en lecture seule | Ouvert — compatibilité et correction non validées |
| VULN-002 | Écart de durcissement : exécution non privilégiée Kubernetes à renforcer | Ouvert — correction non validée |
| VULN-003 | Avis antérieur sur phpseclib ; mise à jour locale réalisée | Commit et nouvel audit en attente |
| VULN-004 | Détections Gitleaks non encore qualifiées individuellement | Ouvert — validation nécessaire |
| VULN-005 | Résultats Semgrep nécessitant un triage | Triage et vérification du contrôle CI en attente |
| VULN-006 | Contrôle d'autorisation de l'export XML | Correction source effectuée ; validation dynamique en attente |
| VULN-007 | Liaison de l'identité pour la signature du portail | Correction source effectuée ; validation dynamique en attente |

Les références détaillées, les éléments justificatifs et les limites de chaque constat sont disponibles dans `vulnerability-register.md`.

### 6.2 Corrections au niveau applicatif

Deux modifications importantes ont été documentées dans le code source.

**Contrôle d'accès à l'export XML**

Le fichier `custom/export_xml.php` a été modifié afin d'intégrer des contrôles d'autorisation utilisant les mécanismes ACL d'OpenEMR.

La modification ajoute notamment un contrôle sur l'accès aux données patient avant de permettre l'opération.

**Liaison de l'identité dans le portail de signature**

Le fichier `portal/sign/lib/show-signature.php` a été modifié afin de renforcer la vérification de l'identité associée à la demande.

La modification prend en compte l'identifiant patient lié à la session du portail et distingue les accès portail des accès utilisateurs authentifiés.

Ces changements sont documentés dans :

`docs/evidence/vulnerabilities/after/official-fixes.diff`

Il reste nécessaire de réaliser des tests fonctionnels et d'autorisation afin de vérifier les scénarios autorisés et refusés.

### 6.3 Gestion des secrets

Les identifiants nécessaires au déploiement local sont placés dans un fichier `.env` exclu du suivi Git et protégé par des permissions restrictives.

Cette mesure réduit le risque d'ajout accidentel des identifiants dans le dépôt.



## 7. Modélisation des menaces et conformité OWASP

### 7.1 Analyse STRIDE

Le modèle STRIDE a été utilisé pour examiner les menaces affectant les principaux composants de MediTrack.

| Catégorie | Risque étudié | Contrôles ou constats |
|---|---|---|
| Spoofing | Usurpation d'identité ou accès sous une identité incorrecte | Contrôles d'authentification et modification de liaison d'identité |
| Tampering | Modification non autorisée de données ou de fichiers | ACL, segmentation réseau et analyse statique |
| Repudiation | Difficulté à attribuer une action à un utilisateur | Collecte et normalisation d'événements |
| Information Disclosure | Exposition de données médicales ou de secrets | Séparation réseau, HTTPS et détection de secrets |
| Denial of Service | Indisponibilité applicative ou saturation de ressources | Limites de ressources et restrictions réseau |
| Elevation of Privilege | Obtention de privilèges excessifs | `no-new-privileges`, politiques d'admission et contrôles Kubernetes |

Cette analyse identifie les menaces et les contrôles existants. Elle ne constitue pas une preuve que chaque menace a été éliminée.

Les risques résiduels concernent notamment le durcissement des conteneurs, les résultats des analyses statiques, la qualification des secrets et la validation des contrôles applicatifs.

Le détail de l'analyse est disponible dans `stride-threat-model.md`.

### 7.2 Correspondance avec OWASP Top 10

L'évaluation a également été rapprochée des catégories OWASP Top 10:2021.

| Catégorie | Éléments examinés |
|---|---|
| A01 — Broken Access Control | Export XML et signature du portail |
| A02 — Cryptographic Failures | HTTPS, en-têtes et gestion des secrets |
| A03 — Injection | Résultats Semgrep liés aux entrées et requêtes |
| A04 — Insecure Design | Modèle STRIDE et segmentation réseau |
| A05 — Security Misconfiguration | Configuration Docker et Kubernetes |
| A06 — Vulnerable Components | Avis Composer et mises à jour |
| A07 — Identification and Authentication Failures | Authentification et liaison d'identité |
| A08 — Software and Data Integrity Failures | Contrôles CI/CD et intégrité des dépendances |
| A09 — Security Logging and Monitoring Failures | Collecte et normalisation des événements |
| A10 — Server-Side Request Forgery | Couverture spécifique insuffisante pour conclure |

Cette correspondance permet de structurer les constats selon un référentiel reconnu. Elle ne signifie pas que toutes les catégories ont fait l'objet de tests exhaustifs.

Le détail des correspondances est présenté dans `owasp-mapping.md`.

## 8. Détection et journalisation des événements

### 8.1 Collecte et normalisation

Un mécanisme expérimental de détection a été développé autour des journaux collectés depuis les conteneurs.

Les scripts Python permettent notamment :

- D'identifier certains événements Apache.
- De détecter des refus d'accès liés à la désactivation du listing de répertoires.
- De normaliser certains événements.
- De produire des exemples d'événements structurés.
- De générer des métriques à partir des tests réalisés.

### 8.2 Résultat du test contrôlé

Un scénario contrôlé a généré un refus HTTP 403 associé à un événement Apache `AH01276` de type `autoindex:error`.

Le mécanisme de détection a identifié l'événement correspondant à `APACHE-DIRECTORY-LISTING-DENIED`.

Ce résultat démontre le fonctionnement du mécanisme sur l'événement testé.

### 8.3 Limites

Le mécanisme analyse des journaux collectés lorsqu'il est exécuté. Il ne constitue pas une plateforme SIEM continue et ne fournit pas, à lui seul, une surveillance permanente ou une réponse automatisée aux incidents.

Les identifiants de corrélation sont générés lors de la normalisation. Ils ne représentent pas nécessairement une corrélation native de bout en bout produite par l'application.

Les éléments techniques sont disponibles dans `docs/evidence/runtime/` et `docs/security/runtime-detection/README.md`.

## 9. Limites de l'évaluation

Plusieurs limites doivent être prises en compte lors de l'interprétation des résultats.

### 9.1 Couverture applicative

L'analyse ZAP était passive et non authentifiée. Les fonctionnalités nécessitant une session utilisateur n'ont donc pas été couvertes de manière exhaustive.

Les modifications des contrôles d'accès dans les fichiers PHP doivent encore faire l'objet de tests dynamiques spécifiques.

### 9.2 Qualification des résultats automatisés

Les détections Semgrep et Gitleaks ne sont pas toutes qualifiées individuellement.

Les résultats doivent être analysés pour distinguer les faux positifs, les exemples de test, les constructions héritées et les véritables problèmes de sécurité.

### 9.3 Durcissement des conteneurs

Les configurations Docker et Kubernetes présentent encore des écarts de durcissement.

L'activation de paramètres tels que le système de fichiers en lecture seule ou l'exécution non privilégiée doit être accompagnée de tests de compatibilité et de validation.

### 9.4 Validation Kubernetes

Les tests de segmentation et d'admission ont été réalisés dans des environnements de laboratoire isolés.

L'initialisation complète d'OpenEMR n'a pas été obtenue dans l'environnement Kubernetes testé. 

### 9.5 Chaîne CI/CD

La configuration du workflow a été examinée, mais le succès d'une exécution complète de sa dernière version n'est pas établi par les éléments disponibles.

### 9.6 Portée de la surveillance

Les scripts de détection sont expérimentaux et reposent sur des journaux collectés. Ils ne remplacent pas une solution de supervision centralisée.

### 9.7 Portée globale

Cette évaluation constitue une analyse technique réalisée dans un environnement de laboratoire. Elle ne représente ni un audit réglementaire, ni une certification, ni une validation exhaustive de sécurité pour une mise en production médicale.

## 10. Conclusion

L'évaluation de sécurité de MediTrack a permis de mettre en place et d'examiner plusieurs contrôles couvrant le code source, les dépendances, les conteneurs, le réseau, Kubernetes et la chaîne CI/CD.

Les travaux ont notamment permis :

- D'identifier et de documenter les résultats d'analyse statique.
- De réduire le nombre d'avis de dépendances critiques entre les évaluations initiale et ultérieure.
- De renforcer la séparation réseau Docker.
- De tester des politiques réseau Kubernetes et des contrôles d'admission Kyverno.
- De documenter des modifications de contrôle d'accès au niveau applicatif.
- De réaliser une analyse dynamique passive avec OWASP ZAP.
- De développer un mécanisme expérimental de détection et de normalisation d'événements.

Plusieurs risques restent néanmoins à traiter. Les résultats Gitleaks et Semgrep nécessitent une qualification, les configurations Kubernetes présentent encore des écarts de durcissement et les corrections applicatives doivent être validées par des tests dynamiques.

En conclusion, les travaux réalisés constituent une amélioration documentée de la posture de sécurité de MediTrack dans le cadre du laboratoire DevSecOps. 

La poursuite des corrections, la validation des contrôles automatisés et l'exécution de tests fonctionnels de sécurité sont nécessaires avant toute conclusion de sécurité plus forte.

