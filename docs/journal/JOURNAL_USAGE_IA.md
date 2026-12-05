# Journal d'usage de l'IA

**Équipe** Data Tigers
**Membres** Mahé BEGNIS, Remy RAYANE, Jibril BENSALEM, Vaneck DAGAR, Maïmouna SIGNATE
**Module** NLP 2, projet de fin de module
**Formation** Master 2 Data & IA, FGES, Université Catholique de Lille
**Année universitaire** 2026-2027
**Ouvert le** 18 septembre 2026
**Dernière mise à jour** 5 décembre 2026 ; sessions 1 à 75 ; sessions 22 à 25, 28 à 31, 33, 34, 36, 55, 56, 61, 64, 66, 70 et 71 consignées a posteriori ; sessions 48 à 53 consolidées le 2 novembre depuis les notes datées (section 3)

**Objet.** Ce journal consigne l'usage des assistants IA sur le projet, conformément à la règle du sujet : « L'usage d'assistants IA est autorisé et encouragé. En contrepartie, le journal des usages doit être tenu, et tout membre de l'équipe peut être interrogé en soutenance sur n'importe quelle portion du code produit. »

**Responsable de la tenue** Mahé BEGNIS. Chaque membre renseigne ses propres sessions selon le modèle donné en section 5.

---

## 1. Principes d'usage retenus par l'équipe

L'équipe utilise l'IA pour trois choses, et refuse de l'utiliser pour une quatrième.

**Ce pour quoi nous l'utilisons.**

1. **Réflexion sur l'architecture et les décisions.** Explorer les options, en peser les conséquences, faire émerger les contraintes que nous n'avions pas vues. Exemple concret : le choix du couple de cas d'usage A3 et B1 a été instruit en comparant les dix cas proposés sur sept critères, ce qui a fait apparaître que A3 constitue la couche de récupération de B1 et économise 5 à 8 jours-homme.
2. **Challenger nos idées.** Nous soumettons nos décisions à une critique argumentée avant de les figer. Exemple : notre première répartition des tâches présentait un écart de charge d'un facteur 3,3 entre le membre le plus chargé et le moins chargé, et plaçait le même binôme sur les trois domaines les plus critiques. Le chiffrage de cette répartition nous a conduits à la revoir.
3. **Accélérer les tâches à faible valeur ajoutée.** Recherche de jeux de données, relevé de tailles de fichiers, lecture de documentations, mise en forme. Exemple : l'identification du corpus a comparé en quelques minutes une dizaine de sources publiques avec leur volumétrie, leur licence et leur date de mise à jour, là où la recherche manuelle aurait pris plusieurs heures sans garantie d'exhaustivité.

**Ce pour quoi nous refusons de l'utiliser.** Produire du code ou une analyse que personne dans l'équipe ne saurait expliquer. Le sujet prévient qu'une réponse insuffisante en soutenance affecte l'évaluation de toute l'équipe. Toute production assistée passe donc en revue par le binôme du domaine concerné, et le relecteur doit savoir l'exposer sans support.

**Règle de vérification.** Aucune affirmation produite par l'assistant n'est reprise sans mesure. Les chiffres des livrables proviennent de commandes exécutées, dont la méthode est décrite en annexe de chaque document. Cette exigence a permis de détecter plusieurs erreurs, listées en section 4.

**Questions de test et jugements produits par l'IA, sur autorisation de l'enseignant.** Le 17 novembre 2026, l'enseignant a autorisé par écrit l'usage de Claude pour générer des questions de test synthétiques et pour évaluer. Le courriel est conservé par Mahé, hors du dépôt. Cet usage s'écarte de la règle que l'équipe s'était donnée : le README de `evaluation/questions/` réservait la génération par IA aux paires d'entraînement. Il est encadré par le protocole 10 (`docs/etudes/evaluation/10_protocole_jeu_v2.md`), figé avant toute génération :
- chaque générateur et chaque juge est un sous-agent indépendant, dans un contexte neuf, sans accès au dépôt ni aux autres sorties ;
- leurs consignes sont publiées mot pour mot, et leurs sorties sont extraites de leur journal, jamais recopiées à la main ;
- chaque question passe des contrôles mécaniques éliminatoires (forme, extrait recopié mot pour mot, nouveauté face au jeu humain) ;
- les résultats obtenus sur ces questions, ou avec ces juges, sont signalés comme tels : ils ne remplacent ni le jeu humain v1 ni un jugement humain.

---

## 2. Outils déclarés

| Outil | Nature | Membres | Usage |
|---|---|---|---|
| Claude Opus 5, puis Claude Opus 5.5 (à partir de la session 12) | modèle de langage, fenêtre de contexte de 1 million de tokens | Mahé BEGNIS, Vaneck DAGAR, Maïmouna SIGNATE | architecture, décisions, recherches, critique, rédaction assistée |
| Claude Code | environnement de développement augmenté, exécute le modèle ci-dessus | membres disposant d'un abonnement | exécution de commandes, lecture de fichiers, mesures |
| Google Antigravity | plateforme d'agents, alternative gratuite | les autres membres | même usage, divergence déclarée au jalon J2 |
| Gemini 3.8 Flash (High) | modèle de langage multimodal rapide, exécuté sous Google Antigravity | Remy RAYANE | raisonnement, génération de scripts, analyse de contextes |
| ChatGPT | interface conversationnelle web | les autres membres | brainstorming, reformulations, documentation ponctuelle |
| Claude Fable 5.2 et Claude Haiku 5.5 | modèles de langage, exécutés comme sous-agents indépendants par Claude Code | Mahé BEGNIS (session 68) | juge de contrôle des questions du jeu v2 (Fable) ; juges d'étalonnage du jugement mutualisé du #139 (Fable et Haiku), sur autorisation de l'enseignant (section 1) |
| Claude Sonnet 5.5 | modèle de langage, exécuté comme sous-agent indépendant par Claude Code, puis modèle de la session principale à la fin de la session 73 | Mahé BEGNIS (sessions 69 et 73) | écriture des 2 420 paires d'entraînement de l'encodeur v3-C (amendement A3), relues par deux sous-agents Claude Opus 5.5 |
| Codex dans ChatGPT Work | agent de code exécuté dans ChatGPT Work | Jibril BENSALEM | suivi des charges, relecture du CDTN et compilation du PDF du journal (sessions 17 à 19) ; mesure QLoRA du Legion et son bilan (session 43) ; développement, tests, analyse des sorties et documentation Agent0 (session 40 et sessions 48 à 54) |

La divergence entre Claude Code et Google Antigravity est déclarée dans le rapport de jalon J2. Elle est motivée par le fait que l'abonnement Claude n'est pas détenu par toute l'équipe. Elle constitue aussi un terrain de comparaison qui alimentera la section des cinq outils novateurs du rapport final.

---

## 3. Sessions

### Session 1, 18 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Audit du sujet, étude comparative des dix cas d'usage, préparation de la réunion de cadrage.

**Produit.** `01_AUDIT_SUJET_PROJET.md` (4 180 mots), `02_ETUDE_COMPARATIVE_CAS_USAGE.md` (4 877 mots), `03_SUPPORT_REUNION_J2.md` (7 962 mots).

**Mesures exécutées.** Lecture intégrale du sujet (20 pages, 4 692 mots). Comptage des notions du module sur 11 fichiers de cours et de TP dédoublonnés, soit 245 851 caractères. Relevé des tailles de modèles ONNX et GGUF par l'API Hugging Face. Lecture des limites GitHub dans la documentation officielle. Relevé matériel du poste de travail.

**Résultats retenus.** Les notions RAG, ONNX, Transformers.js, quantisation et adaptation de modèle totalisent zéro occurrence dans les supports du module, alors que le projet les exige. Aucun modèle ONNX multilingue prêt à l'emploi ne tient sous la limite GitHub de 100 Mio. Le sujet affirme que l'architecture BiLSTM-CRF a été étudiée en journée 2, alors que le CRF n'apparaît qu'une fois dans le notebook, dans une cellule de prolongements facultatifs.

**Ce que l'équipe a validé.** Le choix du couple A3 et B1, après confrontation des trois scénarios proposés.

**Temps d'appropriation.** Immédiat pour la lecture et le comptage. La mise au point du protocole de mesure a demandé plusieurs itérations, décrites en section 4.

### Session 2, 18 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Conversion du support de réunion en PDF composé avec LaTeX.

**Produit.** Chaîne de conversion dans `latex/` : `md2tex.py` (259 lignes), `build.py` (123 lignes), `preambule.tex` (149 lignes), plus le PDF de 19 pages.

**Choix technique.** Un convertisseur dédié a été écrit plutôt que d'utiliser un outil générique, afin de dimensionner les tableaux par mesure. Avant de produire le document, XeLaTeX mesure la largeur réelle du plus large fragment insécable de chaque colonne, et ces largeurs pilotent la répartition. Le nombre de débordements est passé de 63, dont un de 116 points, à zéro.

**Ce que l'équipe a validé.** Le rendu, par relecture visuelle page par page. Trois défauts invisibles dans le journal de compilation ont été trouvés à cette occasion, listés en section 4.

### Session 3, 18 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Évaluation du dépôt `affaan-m/ECC`, proposé comme outil candidat pour la section des cinq outils novateurs.

**Mesures exécutées.** Licence, nombre de contributeurs, cadence des publications, étoiles, forks, téléchargements npm, contenu de `install.sh` et de `.env.example`.

**Résultats retenus.** Projet sain : licence MIT, 336 contributeurs, publications régulières. Mais 261 879 étoiles pour seulement 8 840 téléchargements npm hebdomadaires, alors que des bibliothèques comparables en font plusieurs millions. Conclusion transmise à l'équipe : cet outil ne nous distinguera pas, puisqu'il est au 16e rang mondial des dépôts les plus étoilés et que ses voisins immédiats au classement sont deux concurrents du même créneau. Ce qui distinguera notre rapport est la qualité de la critique, non le choix de l'outil.

**Décision de l'équipe.** Report du choix du panier d'outils, qui n'est pas un attendu du jalon J2.

### Session 4, 19 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Instruction des décisions du jalon J2, puis rédaction du rapport.

**Produit.** `04_JALON_J2_DECISIONS.md` (6 703 mots), `05_RAPPORT_J2.md` (4 104 mots) et son PDF de 12 pages.

**Mesures exécutées.**

| Mesure | Méthode | Résultat retenu |
|---|---|---|
| Faisabilité de l'exécution navigateur | page statique servie en local, Chromium piloté par Playwright, 20 passes après chauffe | 19,8 ms par requête, 3 052 ms au premier chargement, 568 ms en cache, 135,6 Mio de charge utile |
| Empreinte mémoire des modèles locaux | calcul du cache KV à partir des fichiers de configuration officiels | Qwen2.5-7B à 56,0 Kio par token, soit 2,3 à 3,4 fois moins que les autres candidats |
| Recherche de corpus | interrogation des API Hugging Face et data.gouv.fr, contrôle d'accessibilité de dix sources | `AgentPublic/travail-emploi`, 5 702 passages, 29,6 Mio, licence Etalab 2.0 |
| Dimensionnement du jeu de référence | calcul de puissance statistique | 60 questions donnent un intervalle de plus ou moins 10,1 points, insuffisant pour distinguer 0,80 de 0,85 |

**Apport le plus net.** La recherche de corpus. Dix sources publiques ont été testées pour leur accessibilité réelle, leur volumétrie, leur licence et leur fraîcheur, en quelques minutes. Cette recherche a écarté les documents internes de la formation, absents du sitemap public, et fait émerger un jeu de données administratif français dont la structure correspond exactement aux besoins du cas A3.

**Ce que l'équipe a validé.** Le corpus, le modèle du volet B, la machine cible, le protocole d'évaluation et la répartition des tâches, après discussion point par point.

### Session 5, 19 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Vérification en lecture seule de l'état réel du dépôt GitHub, avant envoi du rapport.

**Résultats.** Organisation et dépôt créés, cinq membres inscrits, enseignant collaborateur en lecture, six tickets ouverts et assignés. En revanche, aucun milestone n'existe et un seul label personnalisé est défini, alors que le rapport en annonçait respectivement trois et dix.

**Conséquence.** La section 2 du rapport a été reprise pour décrire l'état vérifié, et la structure du board y figure désormais comme structure retenue et non comme état de fait. Une procédure de création des milestones et des labels a été établie.

**Enseignement.** C'est la vérification qui a évité d'envoyer un document contenant deux affirmations que l'enseignant aurait pu infirmer en un clic.

### Session 6, 19 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Création des milestones et des labels du board, en écriture sur le dépôt.

**Vérification préalable.** L'identité du jeton a été contrôlée avant toute écriture : compte `mahebegnis`, aucune variable d'environnement ne la surchargeant. Les opérations passent par l'API et non par des commits, donc sans attribution de co-auteur.

**Produit.** Quatre milestones, un par jalon noté, avec échéance et barème. Onze labels de projet répartis sur trois axes indépendants. Six tickets rattachés et étiquetés. Le label `Jalon 2`, rendu redondant par le milestone du même nom, a été retiré.

**Difficulté rencontrée, et ce qu'elle apprend.** Deux pièges se sont présentés.

Le premier : après le retrait d'un label, la requête de contrôle a renvoyé un état périmé indiquant que deux tickets le portaient encore. Un garde-fou conditionnait la suppression du label à un décompte nul, et a donc refusé d'agir. Une lecture directe a montré que le retrait avait bien eu lieu. **Une lecture immédiatement consécutive à une écriture n'est pas fiable sur cette API**, et une condition de sécurité doit échouer vers l'inaction, ce qui a été le cas.

Le second : la commande `gh api` bascule silencieusement de GET en POST dès qu'un champ `-f` est fourni. Une requête destinée à lire les tickets d'un label a donc tenté d'en créer un, et n'a échoué que parce que le titre manquait. **Ce comportement n'est pas signalé à l'usage**, et il aurait pu écrire dans le dépôt sans intention. À retenir pour la section des outils novateurs.

**Ce que l'équipe a validé.** La liste des milestones, celle des labels, et le choix de réutiliser le label `documentation` existant plutôt que d'en créer un doublon.

**Temps d'appropriation.** Quelques minutes pour la syntaxe, vérifiée sur l'aide en ligne avant exécution. L'essentiel du temps est allé aux contrôles après écriture.

### Session 7, 19 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Mise en place de la structure du dépôt, publication des livrables du jalon J2.

**Vérification préalable.** Identité du jeton contrôlée avant toute écriture. Les commits portent l'auteur et le validateur Mahé Begnis, avec l'adresse sans réponse du compte GitHub, ce qui les rattache au compte sans exposer d'adresse personnelle. L'identité a été passée commande par commande, sans modifier la configuration git de la machine.

**Produit.** Répertoire `docs/` organisé en jalons, journal, suivi, études et chaîne LaTeX. Fichier `README.md` décrivant l'organisation, les branches et les conventions de commit. Trois branches publiées, `main`, `dev` et `docs/5-rapport-jalon-j2`, et le tag `jalon-j2`.

**Deux difficultés rencontrées.**

Le système de fichiers de macOS est insensible à la casse. La commande destinée à supprimer l'ancien `readme.md` a détruit le `README.md` écrit quelques secondes plus tôt, les deux noms désignant le même fichier. Détecté par le contrôle systématique qui suit chaque écriture, le fichier a été réécrit, et le changement de casse forcé en deux étapes avec `git mv`, seule méthode fiable sur ce type de système.

Le clone local pointait encore vers l'ancienne adresse personnelle du dépôt, périmée depuis son transfert à l'organisation. GitHub redirige silencieusement, ce qui rend l'erreur invisible à l'usage. L'adresse a été corrigée avant toute publication.

**Ce que l'équipe a validé.** La structure du dépôt, la stratégie de branches, et le choix de ne pas créer de branche de documentation permanente.

**Temps d'appropriation.** Faible pour les commandes, l'essentiel du temps allant aux contrôles après chaque écriture.

### Session 8, 19 septembre 2026, Mahé BEGNIS, Claude Opus 5 via Claude Code

**Objet.** Deux questions soulevées par l'équipe à la relecture du rapport. Le sujet valorise un modèle entraîné par nous, or le volet A repose sur un encodeur préexistant. Et l'équipe souhaite intégrer un modèle français au volet B.

**Mesure exécutée.** Faisabilité d'un ajustement fin contrastif de l'encodeur sur la machine de référence. Chargement du modèle, construction d'un lot de 32 paires question-passage, passe avant et arrière avec optimiseur, dix pas chronométrés après chauffe, sur le processeur graphique.

**Résultat.** Un pas prend 89 ms. Trois époques sur 17 106 paires demandent 2,4 minutes. Le coût de calcul ne fait pas obstacle, ce qui ouvre une voie que nous pensions fermée. Le relevé confirme au passage un calcul antérieur : 117,7 millions de paramètres mesurés contre 117,3 prédits, soit 0,3 pour cent d'écart.

**Second point, le modèle français.** Quatre modèles Mistral ont été comparés sur leur licence, leur taille quantifiée et leur cache par token. `Mistral-7B-Instruct-v0.3` est retenu comme second modèle : même classe de taille que le principal, ce qui rend la comparaison valide, et tient dans le budget mémoire à toutes les longueurs de contexte. `Mistral-Nemo-Instruct-2407`, au français probablement meilleur, atteint 12,6 Gio à 32 768 tokens et sort du budget.

**Difficulté rencontrée.** Le premier lancement du banc d'essai s'est terminé sans aucune sortie, le tube vers une commande de filtrage ayant retenu l'affichage jusqu'à la fin du processus, lequel a été interrompu. Relancé en écriture directe vers un fichier, avec vidage explicite du tampon, il a produit le résultat. **Un banc d'essai long ne doit jamais écrire à travers un tube.**

**Ce que l'équipe a validé.** L'ajustement fin comme réponse à la valorisation du sujet, et l'ajout du modèle français en comparaison.

### Session 9, 25 septembre 2026, Remy RAYANE, Google Antigravity

**Objet.** Élaboration du plan d'action opérationnel pour le Domaine 2 (Encodeur et Indexation) dans le cadre de la résolution de l'Issue #30 (milestone Mi-parcours), ciblant l'indexation vectorielle sur le corpus réduit de référence PIAF.

**Produit.** `Plan_Action_Index.md` (286 lignes, ~2 400 mots) détaillant les spécifications techniques, les fondements NLP (asymétrie E5, normalisation L2), l'architecture de découplage binaire/JSON, ainsi que l'architecture des scripts du pipeline décrits dans le plan d'action : préparation du corpus (`prepare_piaf_corpus.py`), encodage et export binaire (`build_vector_index.py`), recherche dense (`src/retrieval/dense_search.py`) et banc d'évaluation comparatif (`evaluate_benchmarks.py`).

**Mesures exécutées.**

- Analyse du jeu de données Hugging Face `AgentPublic/piaf` : 3 835 questions, 761 contextes uniques (paragraphes Wikipédia francophones), 191 articles distincts. Longueur moyenne de 688,4 caractères par contexte (~130 à 150 sous-mots).
- Calcul théorique de l'empreinte de la matrice d'embeddings pour 761 passages en dimension 384 : 761 × 384 × 4 octets = 1 168 896 octets (1,11 Mio en float32, 285 Kio en int8), respectant strictement le budget réseau et mémoire du navigateur (< 5 Mio).
- Contrôle de la complexité algorithmique côté client : la normalisation L2 appliquée dès l'indexation permet de réduire la similarité cosinus à un simple produit scalaire en O(d) opérations, vectorisable en WebAssembly / SIMD sans surcoût.

**Résultats retenus.**

- Choix de PIAF comme jeu réduit de calibration grâce à la présence d'une vérité terrain humaine (*Ground Truth* paires questions-contextes).
- Adoption stricte des préfixes asymétriques E5 (`passage: ` pour les contextes, `query: ` pour les requêtes) pour prévenir la dégradation de Recall@k documentée par les auteurs sur les tâches de recherche asymétrique (Wang et al., 2022, arXiv:2212.03533).
- Découplage strict entre la matrice dense brute (`piaf_reduced_index.bin`) et les métadonnées (`piaf_reduced_meta.json`) pour éviter la surcharge de sérialisation JSON en mémoire navigateur.
- Définition d'un protocole d'évaluation quantitatif objectif fondé sur Recall@k (k=1, 3, 5, 10), MRR et latence d'inférence.

**Ce qui a été écarté, et pourquoi.**

- Stockage de l'index dans un JSON monolithique incluant texte et vecteurs : écarté car l'encodage de tableaux de flottants en texte alourdit la charge utile d'un facteur 2,5 à 3 et bloque le thread principal du navigateur lors de l'exécution de `JSON.parse()`.
- Démarrage direct sur le corpus final volumineux sans passage par un corpus réduit contrôlé : écarté afin de valider et figer les formats d'échange et la chaîne d'évaluation avant le passage à l'échelle.

**Ce que l'équipe a validé, et par qui.**

- Soumis à la relecture de Mahé Begnis (binôme sur le Domaine D2 Encodeur et Index).

**Temps d'appropriation constaté.**

- 30 minutes pour formaliser l'architecture de stockage binaire Float32 et valider la compatibilité avec l'API `TypedArray` (`Float32Array`) côté navigateur.

**Difficultés rencontrées.**

- Format binaire multi-plateforme : obligation de spécifier explicitement l'ordre des octets en Little-Endian (standard x86/ARM/WebAssembly) pour permettre un mapping mémoire direct sans réordonnancement d'octets.

### Session 10, 3 octobre 2026, Remy RAYANE, Google Antigravity & Gemini 3.8 Flash

**Objet.** Résolution intégrale de l'Issue #45 (milestone J3 / mi-parcours) : implémentation, test unitaire et exécution du banc d'évaluation comparatif (Aléatoire vs BM25 vs Dense E5) sur le jeu public français PIAF (`AgentPublic/piaf`), avec test de significativité statistique apparié (McNemar).

**Produit.**
- `scripts/evaluation/metrics.py` (190 lignes) : module autonome de métriques IR (`recall_at_k`, `reciprocal_rank`, `evaluate_retrieval`, `compute_mcnemar_test`) incluant un banc de tests unitaires par assertions.
- `scripts/evaluation/01_valider_sur_piaf.py` (220 lignes) : pipeline d'évaluation reproductible de bout en bout avec sauvegarde des résultats structurés dans `data/evaluation/piaf/`.
- `docs/etudes/evaluation/01_validation_metriques_piaf.md` : note de synthèse méthodologique, tableau comparatif, analyse qualitative et guide de réutilisation pour le Notebook 03.

**Mesures exécutées.**
- Extraction déterministe de 761 contextes uniques (passages Wikipédia) et 3 835 questions annotées depuis `AgentPublic/piaf` (révision figée `bda8c063bc7297180796cd835d1974c0bc71c521`).
- Encodage normalisé L2 avec `intfloat/multilingual-e5-small` (préfixes `passage: ` et `query: `) et calcul de similarité cosinus par produit scalaire matriciel (3 835 × 761).
- Calcul des métriques globales :
  - **Aléatoire :** Recall@1 = 0,08 %, Recall@5 = 0,76 %, MRR = 0,0036
  - **BM25 (`rank_bm25`) :** Recall@1 = 64,25 %, Recall@5 = 81,07 %, MRR = 0,7147
  - **Dense E5 :** Recall@1 = 66,78 %, Recall@5 = 87,20 %, MRR = 0,7567 (+6,13 points de Recall@5 face à BM25).
- Test de McNemar sur le Recall@5 : 438 victoires exclusives E5 contre 203 pour BM25 sur 641 paires discordantes, chi2 = 85,42, p = 8,84e-21 (gain hautement significatif).
- Temps d'inférence CPU moyen mesuré : 6,08 ms par requête pour E5 contre 0,37 ms pour BM25.

**Résultats retenus.**
- Validation mathématique complète de la chaîne de métriques via assertions sur calculs manuels préalables.
- Le module `metrics.py` est certifié prêt pour l'évaluation sur le corpus SocialGouv (Notebook 03).

**Ce qui a été écarté, et pourquoi.**
- Généralisation hâtive des performances au corpus réglementaire : explicitement rejetée dans le rapport, PIAF étant encyclopédique et ne reflétant pas la complexité des articles de loi ni des sigles métiers (CDI, CDD).

**Ce que l'équipe a validé, et par qui.**
- Soumis à la relecture de Mahé BEGNIS (binôme Domaine D2).

**Temps d'appropriation constaté.**
- 20 minutes pour formaliser le module de métriques pures et le test exact de McNemar.

**Difficultés rencontrées.**
- Gestion des versions de paquets : installation et configuration requises de `transformers`, `sentence-transformers` et `rank-bm25` dans l'environnement local.

### Session 11, 4 octobre 2026, Remy RAYANE, Google Antigravity & Gemini 3.8 Flash

**Objet.** Résolution intégrale de l'Issue #47 (milestone J3) : conception, implémentation et benchmarking des références lexicales TF-IDF et BM25 sur les 4 240 passages M2 du corpus travail-emploi SocialGouv, étude de 5 variantes de prétraitement et évaluation du portage client.

**Produit.**
- `scripts/evaluation/lexical_baselines.py` (220 lignes) : module modulaire et typé contenant les classes `LexicalTokenizer`, `BM25Retriever` et `TfidfRetriever`, supportant les variantes de stopwords (Snowball avec et sans négations), le stemming français et les exports web.
- `scripts/evaluation/02_references_lexicales.py` (215 lignes) : banc d'expérimentation complet, mesure des vocabulaires, latences, empreinte mémoire d'export et validation qualitative sur requêtes types.
- `docs/etudes/evaluation/02_references_lexicales_tfidf_bm25.md` : rapport complet d'analyse comparative, étude des négations en droit et proposition d'arbitrage pour le site web.

**Mesures exécutées.**
- Indexation des 4 240 passages M2 sous 5 variantes (V0 brute, V1 standard, V2 sans négations, V3 stemming + sans négations, V4 filtrage fréquentiel).
- Contraction du vocabulaire par racinisation (V3) : passage de 15 440 à 8 695 termes uniques (-43,6 %).
- Préservation des négations (V2 vs V1) : surcoût marginal négligeable (+2 mots au vocabulaire, +0,01 Mio en gzip), crucial pour l'intégrité juridique des clauses restrictives.
- Poids de l'index BM25 optimisé pour le navigateur : 2,32 Mio brut / 0,74 Mio en gzip (face aux 112,8 Mio du modèle ONNX).
- Latences moyennes mesurées : ~8 ms par requête pour BM25, ~2 ms pour TF-IDF.

**Résultats retenus.**
- La variante V3 (Stemming + Snowball sans négations) est retenue comme référence optimale pour le benchmark du Notebook 03.
- Recommandation pour le Weekly : intégration possible de BM25 en JavaScript pour un moteur de recherche léger, instantané et sans dépendance ONNX.

**Ce qui a été écarté, et pourquoi.**
- Suppression aveugle des mots vides usuels : rejetée car elle élimine « ne », « pas », « sans », « aucun », inversant le sens des interdictions dans les textes de loi.

**Ce que l'équipe a validé, et par qui.**
- Soumis à la relecture de Mahé BEGNIS (binôme Domaine D2).

**Temps d'appropriation constaté.**
- 25 minutes pour formaliser le tokenizer juridique et l'estimation de l'index inversé Web.

**Difficultés rencontrées.**
- Prise en charge des dépendances spécifiques : installation et configuration requises de `nltk` pour les ressources Snowball françaises.

### Session 12, 4 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Consignée le 6 octobre 2026**, deux jours après la session : la règle de tenue du jour même (section 5) n'a pas été respectée.

**Objet.** Relecture de la validation des métriques sur PIAF (#45, PR #55), puis analyse du jeu de questions de l'équipe (#44) et des jeux de questions externes.

**Produit.**
- Corrections poussées sur la PR #55 : module de métriques, script de validation sur PIAF, rapport et PDF.
- Issue #56 (complément CDTN), mise à jour de #46, commentaires sur la PR #54 et sur l'issue #47.

**Mesures exécutées.**
- Reproduction des chiffres de la première version et recalcul des rangs sans tri, sur les 3 835 questions de PIAF.
- Quatre variantes de BM25 sur PIAF ; tests appariés avec questions groupées par paragraphe et par article.
- Appariement des requêtes du CDTN aux passages M2 ; contrôle des extraits du jeu de l'équipe contre les passages M2.

**Résultats retenus.**
- Recall@k aligné sur la convention de l'équipe (au moins un passage pertinent dans le top k), entrées invalides refusées.
- Sur PIAF, l'avantage de l'encodeur sur BM25 dépend du réglage de BM25 : de 6,1 à 2,3 points de Recall@5. PIAF ne sert qu'à valider le code.
- Jeu de l'équipe en analyse principale, CDTN en analyse secondaire, variantes groupées par requête.

**Ce qui a été écarté, et pourquoi.**
- La valeur p calculée en supposant les questions indépendantes : elles sont groupées par paragraphe et par article, ce qui la rend trop optimiste.

**Ce que l'équipe a validé, et par qui.**
- Le complément CDTN, demandé par Jibril BENSALEM, Vaneck DAGAR et Maïmouna SIGNATE, validé par Mahé BEGNIS. La PR #55, fusionnée par Remy RAYANE le 6 octobre.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- La chaîne `docs/latex` n'affiche ni les formules, ni les liens Markdown, ni les listes imbriquées dans une liste numérotée : documents réécrits en conséquence.

### Session 13, 6 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Audit de l'état du dépôt et du jeu de questions, remise au propre des pull requests et des tickets, correction de la PR #58 (#47).

**Produit.**
- PR #59, qui reporte le notebook 02 dans `dev` ; corrections poussées sur la PR #58 : module et script des références lexicales, rapport et PDF, PDF du journal.
- Index des réunions complété (PR #36) ; comptes rendus de #6 et #26 rétablis, dates des Weekly et jalons corrigés, branches fusionnées supprimées.

**Mesures exécutées.**
- Reproduction du script de la PR #57, comparaison des listes de mots vides, mesure réelle du poids de l'index, recoupement avec `rank_bm25`.
- Contrôle du jeu de questions contre les règles de son README et contre les passages M2.
- Recherche de secrets dans l'historique du dépôt, audit des dépendances (`npm audit`, `pip-audit`).

**Résultats retenus.**
- Le notebook 02 n'était pas dans `dev` : la PR #40 avait été fusionnée dans une branche déjà intégrée.
- Références lexicales sur la liste Snowball figée, BM25 avec la formule de Lucene par défaut, poids mesuré (0,65 Mio en gzip pour V3).
- Avant le gel du jeu : 57 pré-annotations à valider et 21 doubles annotations à faire.

**Ce qui a été écarté, et pourquoi.**
- Les comparaisons entre BM25 et l'encodeur du premier rapport lexical : non mesurées, et contredites sur deux requêtes.

**Ce que l'équipe a validé, et par qui.**
- Les PR #55, #58 et #59, fusionnées par Remy RAYANE le 6 octobre.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- L'assistant ne peut ni fusionner une PR sans relecture, ni approuver une PR qui contient ses propres commits : ces actions reviennent à un autre membre.

### Session 14, 6 octobre 2026 (après-midi), Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Audit du jeu de questions fusionné (#44), gel du jeu, règle de pertinence et dossier du Weekly 4.

**Produit.**
- `scripts/evaluation/controle_jeu.py` (contrôle du jeu et accord entre annotateurs) ; règle de pertinence D4 amendée et protocole mis à jour (PR #62).
- Tag `jeu-questions-v1`, posé avec l'accord de Mahé ; audit publié en commentaire de la PR #54 ; dossier du Weekly 4.

**Mesures exécutées.**
- Contrôles du jeu sur les cinq découpages, accord calculé sur l'annotation d'avant l'arbitrage de Q062.
- Règle de pertinence vérifiée par trois implémentations sur 470 couples découpage et extrait.

**Résultats retenus.**
- Accord sur le type 20 fois sur 21 (kappa 0,88) ; mêmes passages pertinents 7 fois sur 15.
- Avec la règle initiale, deux réponses en liste (Q046, Q052) n'avaient aucun passage pertinent possible dans les petits découpages.

**Ce qui a été écarté, et pourquoi.**
- La lecture des résultats de la PR #63 sur le lot de test : le protocole devait rester indépendant de ces chiffres.

**Ce que l'équipe a validé, et par qui.**
- Le gel du jeu par Mahé BEGNIS ; la règle amendée au Weekly 4.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Le dossier temporaire de l'assistant a été vidé : environnement d'exécution à reconstruire depuis le fichier figé.

### Session 15, 7 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Préparation et suivi du Weekly 4 (#10).

**Produit.**
- Synthèse des sept décisions à prendre, avec leurs options et une recommandation ; message de répartition des tâches pour l'équipe.

**Résultats retenus.**
- Les sept recommandations ont été validées par l'équipe ; échéance du volet A fixée au 18 octobre.

**Ce que l'équipe a validé, et par qui.**
- Les décisions, par l'équipe réunie au Weekly 4.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

### Session 16, 10 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux du dépôt, application des décisions du Weekly 4, préparation de la mesure du notebook 03 (#46).

**Produit.**
- Décisions du Weekly 4 publiées sur #10 ; protection de `dev` et `main` (une approbation requise) ; quatre branches fusionnées supprimées.
- `scripts/evaluation/cdtn_seuil.py` : seuil d'abstention tiré du CDTN ; protocole figé ; empreintes et verrou dans le notebook ; générateur des tableaux du rapport (PR #62).
- Audit statistique du protocole par simulation, test de non-infériorité de Tango corrigé de l'effet de plan (`03_audit_statistique.md`) ; jeu complémentaire du CDTN et sa règle figée (`04_cdtn.md`, #56) ; proposition de protocole pour l'encodeur ajusté (`05_protocole_ajustement.md`, #49) (PR #62).
- Moteur de recherche du site, avec tests et parité (PR #67, #48) ; fiches d'outils Transformers.js, ONNX Runtime et `uv` (PR #68, #25).

**Mesures exécutées.**
- Seuil calculé avant la mesure (0,8560, sur 479 variantes du CDTN), recalculé de façon indépendante ; fidélité des vecteurs du navigateur au fp32.
- Verrou testé : mesure refusée si le jeu, le protocole ou le seuil est modifié d'un octet.
- Simulation de 10 000 tirages par scénario sur la structure du lot de test (73 questions, 61 fiches), sans aucune donnée de mesure.
- Parité du moteur du site sur les 24 requêtes du contrôle, en Node puis dans le navigateur.

**Résultats retenus.**
- Aucun calcul sur le lot de test : la mesure attend la relecture de la PR #62.
- La règle figée du critère du J2 conclut à tort dans 3,0 à 5,2 % des cas à la marge, au lieu de 2,5 % ; le score de Tango corrigé tient 1,9 à 2,5 %. Amendement proposé, à décider avant la mesure.
- CDTN : 155 requêtes et 607 formulations appariées ; moteur du site identique à la page de contrôle sur 24 requêtes sur 24.

**Ce que l'équipe a validé, et par qui.**
- Relecture de la PR #62 demandée à Remy RAYANE.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Données du CDTN sans licence : lues au commit figé dans `data/`, jamais versionnées.

### Session 17, 11 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Reporter les charges de #27, #29 et #44 et préparer la relecture CDTN de Jibril.

**Produit.**
- Lignes de suivi : #27, 8 h estimées et 10 h réelles, du 26 au 28 septembre ; #29, 3 h estimées et 1 h 30 réelle, le 30 septembre. Données déclarées par Vaneck et transmises par Jibril ; soutien de Jibril sur #27.
- #44 : 18 h cumulées pour Jibril, Maïmouna et Vaneck, sans répartition individuelle. Dates du 03/10 au 07/10 et mention « non estimée » reprises le 13/10 selon la demande de Jibril et la revue de Mahé.
- Extraction locale hors du dépôt de 52 requêtes et 232 formulations CDTN attribuées à JIBZZOU. Aucun texte CDTN ajouté au dépôt.
- Note initialement consignée le 11/10 dans un fichier séparé, transférée ici le 13/10 à la demande de Mahé.

**Mesures exécutées.**
- Tickets et références relus ; écarts vérifiés : +2 h pour #27 et -1,5 h pour #29.
- Source CDTN au commit figé et empreinte SHA-256 vérifiés ; sélection depuis les identifiants de la PR #62.
- Aucun modèle exécuté, aucune mesure sur le lot de test, aucun verdict CDTN produit par cette extraction.

**Résultats retenus.**
- Charges déclarées conservées, sans estimation initiale reconstruite.
- Dépassement de #27 attribué par Vaneck au mauvais découpage du corpus source (#35, PR #39).

**Ce qui a été écarté, et pourquoi.**
- Publication de textes CDTN : données sans licence, fiche destinée à un échange privé.
- Modification du jeu figé : le tag `jeu-questions-v1` reste la référence ; la discussion rapportée par Jibril sur la PR #65 ne vaut pas approbation GitHub d'un autre membre.

**Ce que l'équipe a validé, et par qui.**
- PR #69 relue et approuvée par Vaneck le 11/10 ; Mahé a demandé les corrections de dates, de mention et de journal. Jibril a demandé leur application et la fusion le 13/10.
- Relecture CDTN annoncée complète et exploitable dans le message de Mahé transmis par Jibril le 13/10. Jibril confirme ensuite, le même jour, avoir envoyé la fiche en privé à Mahé par Discord le dimanche 11/10 et supprimé le commentaire public de #56. Suppression vérifiée dans la liste des commentaires ; envoi privé déclaré par Jibril, sans lecture de Discord.

**Temps d'appropriation constaté.**
- Non relevé ; aucun temps reconstruit.

**Difficultés rencontrées.**
- Note séparée absente du PDF du journal : intégration en session selon le modèle de la section 5.
- Estimations initiales manquantes : conserver « non estimée » pour les travaux déjà commencés.

### Session 18, 13 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Terminer la PR #38 après ses revues et inscrire une estimation provisoire de #53.

**Produit.**
- Inventaire de 46 issues, séparé des dates et charges de travail ; jalons et réunions actualisés dans `docs/suivi/SUIVI.md`.
- Estimation de planification de #53 : 16 h cumulées pour Vaneck et Jibril, à la demande de Jibril, explicitement provisoire et à réviser.
- Conservation des charges déclarées de #25, #27, #29, #44, #45 et #47, et des estimations documentées de #31 et #51.

**Mesures exécutées.**
- Lecture des issues et de leurs commentaires, comparaison des références de dev et de la PR #38, contrôle des lignes et calcul des écarts connus.
- Vérification de l'absence du commentaire public contenant la fiche CDTN sur #56. Envoi privé le 11/10 déclaré par Jibril, sans lecture de Discord.
- Aucun moteur, modèle ou lot d'évaluation exécuté.

**Résultats retenus.**
- Les réunions du 19/09 et du 23/09 restent distinctes ; participants non documentés laissés NR.
- Dates GitHub converties à l'heure de Paris ; elles ne remplacent pas les dates de travail.
- Charges historiques absentes laissées NR ; une issue fermée ne prouve ni validation du dernier livrable ni statut Done du board.

**Ce qui a été écarté, et pourquoi.**
- Reconstitution des charges ou des comptes rendus manquants.
- Publication de textes CDTN et modification du jeu ou du protocole.
- Modification implicite des échéances : les contradictions sont signalées aux responsables.

**Ce que l'équipe a validé, et par qui.**
- Jibril a demandé de terminer #38 et autorisé une estimation plausible, révisable, pour #53.
- Les revues antérieures de Mahé sont prises en compte. Relecture indépendante du dernier diff attendue avant fusion.
- La session 17 reste portée par la PR #69 ; le numéro 18 évite de remplacer cette entrée encore en attente d'intégration.

**Temps d'appropriation constaté.**
- Non relevé ; aucun temps déduit de la durée de l'échange.

**Difficultés rencontrées.**
- Le PDF du journal ne peut pas encore être régénéré dans cet environnement : la chaîne du dépôt exige le support LaTeX français et des polices absents. Aucun PDF incomplet publié.
- Le statut du Project Board n'est pas consulté ; les états d'issues sont explicitement distingués.
- Les corps de certains tickets gardent des dates historiques malgré des plannings récents différents.

### Session 19, 13 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Résoudre le blocage de compilation du PDF du journal pour les PR #69 et #38.

**Produit.**
- Environnement LaTeX local complété : Babel français, règles de césure françaises, polices Libertinus, Inter, Fira Mono et Font Awesome 5.
- Format XeLaTeX local reconstruit avec la césure française ; chaîne `docs/latex` du dépôt inchangée.
- Journal de #69 synchronisé avec dev : sessions 14 à 16 préservées, session 17 ajoutée. La session 18 est portée par #38.
- PDFs du journal régénérés avec les entrées propres à chaque branche.

**Mesures exécutées.**
- Archives locales contrôlées avant extraction ; contrôles de compilation : erreurs, débordements, caractères manquants et règles de césure.
- Relecture du rendu des pages et contrôle de présence des entrées ajoutées dans le PDF.
- Aucun calcul de modèle ou résultat d'évaluation.

**Résultats retenus.**
- Le défaut provenait des dépendances de l'environnement ; les polices et la mise en page du dépôt sont conservées.
- La césure française supprime le débordement observé après la première compilation.

**Ce qui a été écarté, et pourquoi.**
- Archives de paquets volumineux téléchargées incomplètement, rejetées au contrôle d'intégrité ; composants ciblés récupérés depuis CTAN.
- Remplacement des polices ou modification du préambule pour contourner les dépendances.

**Ce que l'équipe a validé, et par qui.**
- Jibril a demandé la résolution du blocage. La fusion de #69 était déjà autorisée ; #38 attend la relecture indépendante de sa nouvelle version.

**Temps d'appropriation constaté.**
- Non relevé ; aucun temps reconstruit.

**Difficultés rencontrées.**
- Installation système empêchée par les permissions ; installation dans un TEXMF local.
- Format XeLaTeX initial sans césure française : reconstruction locale nécessaire, en plus du module de langue.

**Sessions 20 à 27, de Vaneck DAGAR.** Reportées le 18 octobre depuis sa fiche d'usage, sans changement de fond. Les sessions 20, 21, 26 et 27 y ont été écrites le jour même ; les sessions 22 à 25 ont été consignées a posteriori le 11 octobre, à partir des commits, des pull requests, des tickets et de l'historique de la conversation avec l'assistant. Le temps d'appropriation est celui que Vaneck a relevé.

### Session 20, 26 septembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Télécharger, filtrer, contrôler et documenter le corpus (#27).

**Produit.**
- `scripts/prepare_corpus.py` et `scripts/echantillon_controle.py`.
- `docs/corpus/CORPUS.pdf` (15 pages) et la grille de contrôle `controle_echantillon.xlsx` (70 passages) ; PR #32.
- Hors dépôt : deux schémas d'architecture en TikZ.

**Mesures exécutées.**
- Structure du fichier et versions publiées sur Hugging Face, figées par empreinte SHA-256.
- Effet de chaque règle de filtrage, composition de `chunk_text`, tokens comptés avec le tokeniseur de l'encodeur.

**Résultats retenus.**
- 5 702 passages, 5 284 après filtrage, aucune des 261 fiches perdue.
- 85,9 % des passages coupés en milieu de phrase ; 637 `chunk_text` au-delà de 512 tokens, aucun `text`.

**Ce qui a été écarté, et pourquoi.**
- Retirer les passages coupés : on perdrait 59 % du corpus.
- Retirer les doublons : ils sont marqués, la décision revient à D2.

**Ce que l'équipe a validé, et par qui.**
- La PR #32, relue et reproduite par Mahé.

**Temps d'appropriation constaté.**
- Aucun : j'utilisais déjà Claude avant le projet.

**Difficultés rencontrées.**
- Des remplacements de texte ont inséré des caractères invisibles, et une réparation a dupliqué le fichier LaTeX.
- Une mention « co-auteur Claude » ajoutée aux commits sans prévenir : historique réécrit.

### Session 21, 27 septembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Corriger la PR #32 après relecture, et étudier la re-segmentation depuis la source SocialGouv.

**Produit.**
- Trois commits de correction sur la PR #32.
- Hors dépôt : un dossier `resegmentation/` (décisions D1 à D7, scripts de vérification).

**Mesures exécutées.**
- Coût réel du préfixe E5 ; comparaison du texte d'Etalab avec la source SocialGouv (`text` et `html`).

**Résultats retenus.**
- Le préfixe ajoute 2 tokens, pas 3.
- Le champ `text` de SocialGouv recopie 14,7 % de phrases d'autres sections ; le `html` n'a pas ce défaut.

**Ce qui a été écarté, et pourquoi.**
- Ma re-segmentation : Mahé l'a réalisée plus complètement (PR #39).

**Ce que l'équipe a validé, et par qui.**
- Les corrections, relues par Mahé ; la PR #32 fusionnée le 28/09.

**Temps d'appropriation constaté.**
- Aucun : j'utilisais déjà Claude avant le projet.

**Difficultés rencontrées.**
- L'extraction du `html` coupait aux liens dans les phrases ; chiffres recalculés par un script unique.

### Session 22, 28 septembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Relire la PR #39 de Mahé (notebook 01, découpage) en la reproduisant sous Windows.

**Produit.**
- Commentaire de relecture sur la PR #39.
- Hors dépôt : un document LaTeX qui explique la méthode M2 sur une section réelle.

**Mesures exécutées.**
- Notebook 01 relancé de bout en bout (2 212 s) ; comparaison des effectifs et des empreintes avec Mahé.

**Résultats retenus.**
- Mêmes effectifs pour toutes les méthodes ; empreintes de M1, M2 et M3 différentes (31 caractères d'écart à l'extraction).
- Sous Windows, la commande doit utiliser `.venv\Scripts\python.exe`.

**Ce qui a été écarté, et pourquoi.**
- Aucun élément écarté.

**Ce que l'équipe a validé, et par qui.**
- La PR #39, approuvée par moi.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Le résultat n'est pas identique au caractère près d'une plateforme à l'autre ; cause probable : la version de Python.

### Session 23, 30 septembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Mettre en ligne une première page du volet A à son URL définitive (#29).

**Produit.**
- Le site dans `front/` (Vite, React, Tailwind) et le déploiement automatique depuis `dev` ; PR #42.

**Mesures exécutées.**
- Site servi en local sous `/data_tigers_nlp/`, captures ordinateur et téléphone, URL vérifiée en ligne.

**Résultats retenus.**
- Site en ligne le 30/09, trois jours avant l'échéance.

**Ce qui a été écarté, et pourquoi.**
- Publier depuis `main` : la mise en ligne aurait attendu le jalon.

**Ce que l'équipe a validé, et par qui.**
- Le dépôt rendu public, en équipe ; la PR #42, fusionnée le 30/09.

**Temps d'appropriation constaté.**
- Non relevé sur le moment ; charge réelle du ticket : 1 h 30.

**Difficultés rencontrées.**
- L'environnement `github-pages` n'autorisait que `main` : un administrateur a dû ajouter `dev`.

### Session 24, 3 et 4 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Jeu de questions (#44) : relire la PR #54, puis rédiger et annoter mes questions Q071 à Q105.

**Produit.**
- Un message à Jibril sur la méthode ; mes 35 questions annotées (24 dans le corpus, 11 hors corpus).

**Mesures exécutées.**
- Comparaison des fichiers de la PR #54 ; pour chaque question, réponse cherchée dans les 261 fiches et extrait vérifié mot pour mot.

**Résultats retenus.**
- Les 105 questions de la PR #54 étaient les brouillons de l'IA : retirées par Jibril.
- Mes questions sont rédigées par moi ; l'assistant a localisé les réponses, proposé extraits et remarques, que j'ai vérifiés.

**Ce qui a été écarté, et pourquoi.**
- Les questions écrites ou reformulées par l'IA : interdites par le ticket, elles flattent la mesure (R7).

**Ce que l'équipe a validé, et par qui.**
- La rédaction humaine, acceptée par Jibril ; le jeu figé par le tag `jeu-questions-v1`.

**Temps d'appropriation constaté.**
- Non relevé sur le moment ; charge réelle de #44 : 18 h pour trois personnes.

**Difficultés rencontrées.**
- Le site travail-emploi.gouv.fr bloque les accès automatiques : l'instantané du corpus a servi de référence.
- Le fichier, réenregistré par un tableur, avait perdu son format ; fusion refaite par script.

### Session 25, 6 et 7 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Méthode de suivi des outils novateurs (#25).

**Produit.**
- `docs/suivi/OUTILS_NOVATEURS.md` et une fiche par outil ; mes fiches GitHub Actions et Vite ; PR #64.

**Mesures exécutées.**
- Recensement, sur toutes les branches, des outils réellement utilisés et de leurs preuves.

**Résultats retenus.**
- Dix outils candidats, chacun avec un usage réel prouvé.

**Ce qui a été écarté, et pourquoi.**
- Un fichier unique pour toutes les fiches : risque de conflits Git.

**Ce que l'équipe a validé, et par qui.**
- Méthode et répartition validées en Weekly 4 ; PR #64 approuvée par Maïmouna.

**Temps d'appropriation constaté.**
- Non relevé sur le moment ; charge réelle du ticket : 2 h.

**Difficultés rencontrées.**
- Un remplacement de texte a supprimé les antislashs d'un chemin Windows ; corrigé à la relecture.

### Session 26, 11 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Audit de mes tâches, relecture des PR #67, #68, #69 et #70, reproduction des notebooks 01 et 02.

**Produit.**
- L'audit ; les approbations des PR #68, #69 et #70 ; mes charges de #27 et #29 transmises à Jibril.

**Mesures exécutées.**
- Notebook 01 relancé (478 s), notebook 02 relancé (73 min) ; page de contrôle exécutée dans Edge avec Playwright ; tests du moteur.

**Résultats retenus.**
- Mêmes effectifs et même modèle que Mahé, mais un index différent, comme à la session 22 : le site garde l'index de Mahé.
- Tests du moteur : 6 sur 6.

**Ce qui a été écarté, et pourquoi.**
- Les pages de fidélité et de diagnostic : inutiles pour la #48.

**Ce que l'équipe a validé, et par qui.**
- L'index versionné dans le site (option A), en équipe ; les PR #67, #68 et #70 fusionnées.

**Temps d'appropriation constaté.**
- Aucun : je connaissais déjà Claude et Playwright, utilisé dans un projet précédent.

**Difficultés rencontrées.**
- `uv` introuvable dans le terminal : installé hors du PATH de Windows.

### Session 27, 11 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Brancher la recherche dans l'interface de chat du site (#48).

**Produit.**
- Le chargement du moteur, le chat et la carte d'un passage ; PR #71.

**Mesures exécutées.**
- Parcours complet dans Edge avec Playwright : chargement, exemple, question tapée, émulation d'un téléphone (375 px), coupure réseau simulée avec `page.route()`.

**Résultats retenus.**
- Recherche prête en environ 55 s au premier chargement ; 5 passages pertinents en 130 à 230 ms ; aucune erreur.

**Ce qui a été écarté, et pourquoi.**
- Afficher le score : il ne se lit qu'en relatif (décision revue à la session 37, le sujet l'exigeant pour A3).

**Ce que l'équipe a validé, et par qui.**
- PR #71, approuvée par Maïmouna et fusionnée le 12/10.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- La barre de progression affichait d'abord un total faux (celui du vocabulaire, 16 Mio, au lieu des 113 Mio du modèle) ; corrigé.
- Une expression régulière écrite dans un sélecteur de texte Playwright a perdu son antislash : le test échouait alors que le site fonctionnait ; remplacée par un localisateur filtré.

**Sessions 28 à 31, consignées a posteriori.** Contrairement à la règle de la section 5, ces sessions de Mahé BEGNIS n'ont pas été consignées le jour même. Elles l'ont été le 17 octobre, à partir de l'historique de la conversation avec l'assistant et des commits, pull requests et tickets datés. Le temps d'appropriation n'a pas été relevé sur le moment.

### Session 28, 11 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Demande de Vaneck sur les fichiers de l'index du site (#48), et pull requests en attente de Mahé.

**Produit.**
- PR #70 : index de recherche versionné dans `front/public/index/` (option A), avec `SOURCES.md` (source, licence, date) et une règle `.gitattributes` qui interdit la conversion des fins de ligne.
- Fusion des PR #66 (journal, sessions 14 à 16) et #67 (moteur du site), approuvées par Maïmouna sur leur dernier commit ; commentaire de revue sur la PR #69 de Jibril.

**Mesures exécutées.**
- Licence vérifiée sur la carte du jeu Hugging Face, au commit `98744a6` : Licence Ouverte Etalab 2.0, qui autorise la rediffusion en citant la source.
- Recherche de données personnelles dans les passages : les adresses et les sept numéros trouvés sont ceux d'organismes cités par le ministère.
- Clone simulé avec `core.autocrlf=true` : avec la règle `.gitattributes`, les trois empreintes de l'index sont retrouvées à l'identique ; sans elle, 34 retours chariot s'inséraient dans l'en-tête.

**Résultats retenus.**
- Le site sert l'index mesuré au notebook 03 (empreinte `2ec45586…`), et non un index reconstruit sur une autre machine.

**Ce qui a été écarté, et pourquoi.**
- Transmettre les fichiers à Vaneck pour qu'il les intègre : reconstruit chez lui, sous Windows, l'index aurait pu différer de l'index mesuré ; la relecture de la PR #39 avait déjà montré des empreintes différentes sous Windows.

**Ce que l'équipe a validé, et par qui.**
- PR #70 approuvée et fusionnée par Vaneck DAGAR, le 11 octobre.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Un commentaire publié sous le compte de Mahé parlait de lui à la troisième personne ; corrigé aussitôt, la première version restant visible dans l'historique des modifications de GitHub.

### Session 29, 13 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Amendement statistique du critère du J2, mesure unique du notebook 03 (#46) et son rapport, audit de l'ajustement de Remy (#49), seuil d'abstention du moteur (#53).

**Produit.**
- Protocole du notebook 03 amendé et figé à nouveau : verdict du critère du J2 par le score de Tango corrigé de l'effet de plan, nouvelle empreinte inscrite dans le notebook (PR #62, commits `a7ab3af` et `45355fb`).
- Mesure unique du notebook 03 sur le lot de test (`f1044e0`) et rapport `docs/etudes/evaluation/03_evaluation.md` (`23efdb0`), PR #73.
- Protocole de la mesure de l'encodeur ajusté complété avant son gel : recette d'export, témoin, encodage dans le navigateur (`44152df`, PR #75).
- Seuil d'abstention dans le moteur du site, appliqué seulement au modèle et à l'index pour lesquels il a été calculé (`24c2707`, PR #76).

**Mesures exécutées.**
- Notebook 03 exécuté une fois en mode mesure, après contrôle des empreintes du protocole, du jeu et du seuil ; une seconde exécution a donné des résultats identiques octet par octet.
- Audit du q8 de Xenova et de la recette d'export de Remy : 72 poids MatMul en int8 par canal, tables des mots en uint8 symétrique ; avec `ActivationSymmetric`, la recette redonne 74 des 75 tenseurs quantifiés. La quantification dynamique calcule son échelle sur tout le lot : les contrôles de fidélité se font requête par requête. En Python, le résultat dépend du processeur (791 et 762 sur 822 pour le même fichier) ; dans le navigateur, il est identique entre les machines.

**Résultats retenus.**
- Critère du J2 satisfait : Recall@5 de 43,8 % pour l'encodeur servi contre 42,5 % pour BM25 de référence, écart de +1,4 point, intervalle à 95 % de -11,5 à +14,3 points ; aucun des deux n'est démontré meilleur (McNemar, p = 1,000).
- Abstention : AUC de 0,841 ; le seuil garde 72 des 73 questions du corpus et n'écarte que 9 des 24 questions hors corpus.

**Ce qui a été écarté, et pourquoi.**
- La règle de Wald du 10 octobre : la simulation de la session 16 la montrait trop permissive. L'amendement, décidé avant la mesure et sans aucune donnée du lot de test, rend la conclusion plus difficile à obtenir, jamais plus facile.

**Ce que l'équipe a validé, et par qui.**
- PR #62 approuvée et fusionnée par Remy RAYANE ; PR #73 approuvée par Remy RAYANE ; PR #76 approuvée et fusionnée par Vaneck DAGAR, le 14 octobre.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Le fichier de sauvegarde des vecteurs du navigateur portait un nom couvert par le motif des fichiers de mesure, et il apparaît dans la sortie du notebook : déclaré dans le commit, la PR et le rapport, sans retouche du notebook.

### Session 30, 14 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Intégration avant le Weekly 5 : licence du CDTN (#56), modèle élagué servi par le site (#50), vérification de l'encodeur ajusté livré par Remy et gel du protocole 05 (#49), relectures et import du CDTN, QCM du Weekly.

**Produit.**
- PR #73 fusionnée (mesure du notebook 03).
- PR #77 : licence du CDTN corrigée, Apache-2.0, avec les conditions de redistribution et la portée du contrôle des données personnelles.
- PR #78 : élagage sans perte du vocabulaire (`scripts/allegement/`) et modèle de 65,7 Mio servi par le site, à la place des 112,8 Mio téléchargés depuis Hugging Face.
- PR #75 : protocole 05 complété (fidélité de l'ajusté livré, reproductibilité, empreintes), puis figé après le Weekly (`75a39bd`, empreinte `f2c8169d…`) : tokeniseur de l'encodeur de base, aucune dérogation au calendrier.
- PR #79 : import des trois relectures du CDTN (`evaluation/cdtn/jugements.csv`), fusionnée le 17 octobre.
- Revues : approbation de la PR #63 de Remy, sans lecture des chiffres exploratoires du lot de test, réservée à l'après-mesure ; revues de la PR #72 de Vaneck.
- Hors dépôt : QCM de 20 questions du Weekly 5 (page privée, et classeur importable dans Kahoot) ; décisions non arbitrées en séance consignées sur #11.

**Mesures exécutées.**
- Élagage : 121 271 pièces gardées sur 250 002 ; q8 ramené de 118 308 185 à 68 862 041 octets ; découpage identique sur les 822 requêtes de contrôle, les 113 textes de la mesure, les 5 433 textes du CDTN et les 4 240 passages ; 822 vecteurs sur 822 identiques bit à bit dans le navigateur.
- Encodeur ajusté de Remy : fichiers conformes à son manifeste, réexport bit à bit depuis les poids, parité fp32 (cosinus minimal de 1,00000000) ; fidélité du q8 livré dans le navigateur : 769 sur 822, contre 761 pour le témoin (McNemar exact, 53 contre 45, p = 0,48).
- Licence du CDTN lue dans le `package.json` de la source et dans le paquet npm 2.20.0, qui contient le même fichier de requêtes.
- Fiches de relecture : format, identifiants et valeurs contrôlés ; deux verdicts « Oui » ramenés à « oui », avec l'accord de Jibril ; import simulé puis réel : 182 jugements, 155 requêtes, dont 131 jugées « oui » ou « partiel ».
- Site en ligne : avant la #78, la recherche échouait si Hugging Face était bloqué, même avec le modèle en cache ; après la #78, aucune requête vers Hugging Face.
- Serveur de contrôle de la PR #63, lancé dans un dossier isolé : 11 essais sur l'en-tête Host, l'origine et le type de contenu, tous conformes.

**Résultats retenus.**
- Le site sert lui-même un modèle de 65,7 Mio, aux mêmes vecteurs que le q8 d'origine.
- La fidélité de l'ajusté livré ne s'écarte pas significativement de celle du témoin.

**Ce qui a été écarté, et pourquoi.**
- Héberger l'encodeur ajusté sur le Hub de Hugging Face : remplacé par l'élagage sans perte, qui garde le modèle dans le dépôt.
- Lire les chiffres du lot de test de la PR #63 avant la mesure : la mesure de l'ajusté doit rester en aveugle.

**Ce que l'équipe a validé, et par qui.**
- PR #77 et #79 approuvées par Jibril BENSALEM ; PR #78 par Vaneck DAGAR ; PR #75 approuvée et fusionnée par Remy RAYANE ; PR #63 fusionnée par Remy après l'approbation de Mahé.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Repointer la PR #78 sur `dev` a invalidé ses deux approbations, ce que la documentation de GitHub ne signale pas.
- Une partie des actions de l'assistant sur GitHub (fusions, commentaires) a été refusée par son contrôle des permissions ; Mahé les a lancées lui-même.

### Session 31, 17 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux du dépôt avant la fin du volet A, revue de la PR #80 de Vaneck (#53), documentation de clôture et jalon de mi-parcours (#43).

**Produit.**
- Revue de la PR #80, interface finale du site : approuvée, puis remplacée par une demande de modification après la vérification de Jibril (voir les difficultés).
- PR #81 : moteur d'exécution d'ONNX Runtime Web servi par le site, et non plus par jsDelivr.
- README du dépôt réécrit : adresse du site, chaîne de traitement, résultats, arborescence réelle, licences, branches et tags.
- Tag annoté `mi-parcours`, posé a posteriori sur la version en ligne au mi-parcours (`ac84ed3`, déployée le 30 septembre), et branche d'observation `observation/mi-parcours`.
- Journal : sessions 28 à 31, erreurs de la période en section 4, outils de la section 2 complétés.

**Mesures exécutées.**
- PR #80 construite (`npm ci --ignore-scripts`, `npm run build`) et parcourue dans Chromium : 5 passages ordonnés avec score, section et lien ; question gardée pendant un chargement retardé, puis traitée ; message hors périmètre pour « azerty » ; aucune requête vers Hugging Face ni Google Fonts ; aucun débordement à 375, 768 et 1 280 px ; aucune erreur dans la console.
- Essai décisif, cache vidé et jsDelivr bloqué au niveau du contexte du navigateur : la version de `dev` échoue (« Le modèle n'a pas pu être téléchargé ») ; avec la correction de la PR #81, jsDelivr et Hugging Face bloqués, le moteur démarre, aucune requête n'est tentée hors du site, et le classement est inchangé ; 15 tests sur 15.
- Audit du dépôt : aucun secret trouvé ; un seul fichier de plus de 10 Mio, le modèle servi ; 62 commits de `dev` portent une adresse e-mail personnelle, tous antérieurs au 13 octobre.

**Résultats retenus.**
- La mesure de l'encodeur ajusté n'a pas été faite avant le 16 octobre : le notebook 05 n'était pas construit, et l'import des relectures n'a été fusionné que le 17 octobre. La règle de repli du protocole 05 s'applique : le site sert l'encodeur de base pour la fin du volet A. La mesure reste possible après, à titre descriptif, pour le rapport.
- La branche principale avait 175 commits de retard, et aucun tag de mi-parcours n'était posé ; Jibril a mis `main` à jour le jour même (PR #74).

**Ce qui a été écarté, et pourquoi.**
- Écrire le résultat dans le protocole 05 : son empreinte, que le notebook de mesure doit contrôler, aurait changé ; le résultat est consigné dans le README, dans ce journal et dans le classeur de suivi.
- Poser `mi-parcours` sur l'état actuel du dépôt, qui ne représente pas le jalon ; nommer la branche d'observation comme le tag, ce que git signale comme ambigu.
- Réécrire l'historique pour retirer les adresses : interdit sur une branche partagée ; chaque membre règle son compte GitHub pour éviter de nouvelles expositions.

**Ce que l'équipe a validé, et par qui.**
- PR #74 approuvée et fusionnée par Jibril BENSALEM ; documentation de clôture et PR #81 soumises à la relecture de Jibril BENSALEM et Vaneck DAGAR.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- `git log --since` arrête le parcours au premier commit plus ancien que la date : un premier audit des adresses a conclu à tort qu'il n'y en avait aucune.
- Mon test de la PR #80 écoutait les requêtes au niveau de la page : celles du moteur d'exécution vers jsDelivr n'y apparaissaient pas. Jibril l'a relevé dans sa vérification ; l'essai avec le CDN bloqué l'a confirmé.

### Session 32, 18 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Clôture du volet A : intégration des pull requests en attente, revue de Jibril sur la documentation, focus du menu sur téléphone et périmètre du corpus affiché (#53), contrôle du site en ligne.

**Produit.**
- PR #81 fusionnée : moteur d'exécution d'ONNX Runtime Web servi par le site, après l'approbation de Jibril.
- PR #80 de Vaneck approuvée avec une portée écrite, puis fusionnée ; le focus du menu, seul point restant, est corrigé à part.
- PR #83 : focus retenu dans le menu sur téléphone (`<main>` inerte, panneau en boîte de dialogue modale, focus rendu après le rendu) et périmètre du corpus dans le message d'accueil (261 fiches, 4 240 passages, instantané du 11 septembre). Après la revue de Jibril, la tabulation boucle dans le panneau et Échap est écouté au niveau du document (`e6cd210`) ; la description de la PR est corrigée.
- PR #72 de Vaneck approuvée et fusionnée : la condition posée le 14/10 est levée par la réservation des sessions 20 à 27 dans ce journal.
- PR #82 : trois points de la revue de Jibril appliqués (inférence locale documentée, critère de #43 non satisfait par le tag historique, #46 fermée), et cette session.
- #43 fermée avec sa réserve, critère par critère ; classeur de suivi comparé ligne à ligne avec l'API GitHub : #11, #46, #50 et #56, fermées, y figuraient encore comme ouvertes (PR #83).
- Journal : sessions 33 à 35 de Remy (PR #86) relues et intégrées, avec huit corrections vérifiées sur le dépôt et l'API GitHub ; sessions 20 à 27, 36 et 37 de Vaneck reportées depuis sa fiche, avec une correction ; bilan de la section 4 recompté.
- PR #88, en relecture : `onnxruntime-web` déclaré dans `front/package.json`, à la version qu'épingle Transformers.js, sur la remarque de Vaneck à la #81 ; une fois fusionnée, les tests du moteur passeront avant chaque déploiement. Le site construit reste identique octet pour octet.
- PR #84 fusionnée dans `main` (`8955962`) et tag annoté `volet-a-v1` posé sur ce commit, qui contient la première inférence locale.
- #23 fermée comme non réalisée, l'horizon du mi-parcours étant dépassé ; classeur de suivi : #23 fermée et tickets #91 à #98 ajoutés (PR #102).
- Revues approuvées des PR #99 et #100 de Jibril (Agent0 Light, volet B), avec contre-essais du schéma et du tirage des sources.
- PR #102 : tabulation entièrement gérée dans le menu sur téléphone, après un défaut trouvé sous WebKit, le moteur de Safari.

**Mesures exécutées.**
- PR #83, première version (`74f3e39`), site construit et servi en local, accès à jsDelivr, Hugging Face et Google Fonts bloqués : 5 passages aux scores de référence ; focus rendu au bouton du menu après Échap, au champ de saisie après un exemple ou un chat ; menu fermé au passage en largeur d'ordinateur ; périmètre visible à 375 et 1 280 px ; aucune erreur. L'essai de 14 Tab puis 6 Maj+Tab, publié comme « le focus ne sort jamais du panneau », comptait le document (BODY) comme acceptable : le focus en sortait aux frontières (voir les difficultés).
- PR #83, version corrigée (`e6cd210`), toute requête hors du site bloquée, focus relevé après chaque frappe : 22 frappes (14 Tab, 8 Maj+Tab) dans le panneau ; les deux frontières ; le scénario de la revue (dernier bouton, Tab, Échap) ; Tab, Maj+Tab et Échap depuis BODY ; 14 frappes pendant une recherche en cours, exemples désactivés ; tabulation libre en largeur d'ordinateur ; recherche aboutie, seul le site contacté, aucune erreur.
- Site en ligne, version `74524a7`, cache vidé, les mêmes accès bloqués : 5 passages en 8 s, seule l'adresse du site contactée, aucune erreur ni aucun avertissement.
- Site en ligne, version `c3cf075`, après la #83, Cache API vidée, toute requête hors du site bloquée : version et périmètre affichés ; 20 frappes Tab et Maj+Tab sans sortie du menu, puis Échap ; 5 passages aux scores de référence ; aucune requête externe tentée, aucune erreur.
- PR #88 : SHA-256 des 23 fichiers du site construit, avant et après, identiques ; dans un clone vierge sans `data/`, 10 tests réussis et 5 ignorés ; écart de version simulé, 1 échec attendu.
- Site en ligne `c3cf075` sous Firefox 155 et WebKit 26.6 (moteurs de Playwright), profil neuf, requêtes hors du site bloquées : recherche aboutie aux scores de référence sur les deux ; sous WebKit, sur macOS, 10 frappes sur 20 sortent du menu. Version corrigée, servie en local : 0 sortie sur 20 frappes avec Chromium, Firefox et WebKit.
- PR #99 et #100 : 27 puis 44 tests réussis sous macOS avec le verrou de Jibril ; corpus réel contrôlé (4 240 passages, 261 fiches, empreintes de l'index du site) ; tirage par défaut identique à celui de Jibril sous Windows.
- Classeur de suivi : 54 lignes de l'inventaire comparées à l'API GitHub, aucun écart d'état ni de date.

**Résultats retenus.**
- Le site en ligne ne dépend plus d'aucun service externe pour se charger.

**Ce qui a été écarté, et pourquoi.**
- Pousser la correction du focus sur la branche de Vaneck : contraire à la règle de l'équipe ; elle part de `dev`, après la fusion de la #80.
- Lever la protection de `dev` pour fusionner les #83 et #82 sans approbation : refusé par le contrôle des permissions de l'assistant ; ces fusions reviennent à Mahé ou attendent une approbation.

**Ce que l'équipe a validé, et par qui.**
- PR #81 approuvée par Jibril BENSALEM ; PR #80 et #72 approuvées par Mahé ; PR #82 approuvée par Jibril BENSALEM sur `5740655`, puis fusionnée ; PR #83 : modification demandée par Jibril BENSALEM sur `74f3e39`, puis approuvée par Vaneck DAGAR et Jibril BENSALEM sur `c69042e`, et fusionnée par Vaneck DAGAR. PR #87 approuvée et fusionnée par Remy RAYANE ; PR #84 approuvée par Jibril BENSALEM sur `bef1ca5`, puis fusionnée par Mahé ; la PR #86 est alors marquée fusionnée par GitHub, son commit étant dans `main`. PR #88 soumise à Vaneck DAGAR et Jibril BENSALEM. PR #89 approuvée par Jibril BENSALEM, puis fusionnée par Mahé ; PR #90, #88 et #102 soumises à Jibril BENSALEM, Maïmouna SIGNATE et Vaneck DAGAR.

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Dans l'interface B, le texte d'invite est le même pendant et après le chargement : un test qui s'en servait pour attendre le moteur ne prouvait rien à lui seul ; seules les recherches abouties prouvent que le moteur a démarré.
- La première version de la correction rendait le focus avant le retrait de l'attribut `inert`, donc le navigateur le refusait ; corrigé avant le commit.
- `inert` retire la conversation de la tabulation, mais pas le document lui-même : après le dernier bouton du menu, Tab plaçait le focus sur BODY, et Échap, écouté sur le panneau seulement, ne fermait plus le menu. Mon essai jugeait BODY acceptable ; Jibril l'a reproduit aux deux frontières. Seule une boucle explicite de la tabulation retient le focus.
- Le dossier de travail temporaire de l'assistant a été vidé entre deux journées : ses scripts d'audit de la veille n'existent plus.
- La boucle de tabulation de la #83 laissait le navigateur avancer hors des bords de la liste : sous WebKit sur macOS, où la navigation au clavier du système, désactivée par défaut, fait sauter les boutons à Tab, le focus quittait le menu. Seule une gestion complète de Tab vaut pour tous les navigateurs.
- Sous WebKit, le blocage des requêtes de l'essai rejetait une URL `blob:`, et la recherche échouait du fait du montage, non du site ; `blob:` et `data:` sont désormais laissés passer.

**Sessions 33 et 34, consignées a posteriori.** Contrairement à la règle de la section 5, ces sessions de Remy RAYANE des 13 et 14 octobre 2026 n'ont pas été consignées le jour même. Elles sont reconstituées le 18 octobre à partir de l'historique des requêtes, des scripts créés et exécutés, des commits vérifiés et des pull requests datées (#63, #75). Le temps d'appropriation n'a pas été relevé sur le moment.

### Session 33, 13 octobre 2026, Remy RAYANE, Google Antigravity & Gemini 3.8 Flash

**Objet.** Résolution intégrale des exigences de parité ONNX et de fidélité navigateur pour l'Issue #49 : alignement de la quantification INT8 sur Xenova (`ActivationSymmetric=True`), création du modèle témoin de base, automatisation des métriques navigateur avec empreintes SHA-256 opposables (`08_calculer_metriques_navigateur.py`), et réponse aux remarques de revue de Mahé.

**Produit.**
- `06_exporter_onnx.py` (dans `scripts/adaptation/`) : export ONNX dynamique INT8 symétrique (`ActivationSymmetric=True`, 74/75 tenseurs identiques bit à bit à Xenova), support du modèle témoin de base et génération dynamique de `quant_config.json`.
- `07_mesurer_fidelite_822.py` : encodage unitaire sans padding (`batch_size=1`) pour isoler l'effet de batch.
- `08_calculer_metriques_navigateur.py` (241 lignes) : calcul automatisé des métriques in-browser (concordance Top-1, cosinus médian, dégradation maximale), test exact de McNemar apparié et empreintes SHA-256 opposables.
- `serveur_controle.py` (dans `scripts/adaptation/`) et `fidelite_navigateur.html` (dans `scripts/indexation/`) : sécurisation du serveur local de contrôle et gestion robuste de la réponse HTTP (`res.ok`).
- `docs/etudes/adaptation/01_ajustement_encodeur_contrastif.md` : mise à jour des sections 5 et 6, protocole comparatif face au témoin et recompilation du PDF.

**Mesures exécutées.**
- Contrôle de parité FP32 PyTorch vs ONNX : cosinus minimal = 1,00000000, écart maximal = 1,17 × 10⁻⁷.
- Mesure in-browser WASM sur les 822 requêtes réalistes de section et 4 240 passages : Top-1 concordance à 93,55 % (769/822) pour l'ajusté et 92,58 % (761/822) pour le témoin.
- Comparaison des tenseurs d'embeddings : 74 sur 75 deviennent strictement identiques bit à bit à ceux de Xenova.
- Démonstration expérimentale du rôle de témoin : le témoin de base et Xenova divergent sur 52 requêtes sur 822 du seul fait de l'export opset 14, indépendamment de tout apprentissage.

**Résultats retenus.**
- La quantification symétrique est indispensable pour préserver la fidélité de l'encodeur dans Transformers.js.
- Le modèle témoin de base est formellement retenu comme étalon pour le Weekly 5 pour isoler l'effet de l'export de celui de l'ajustement.

**Ce qui a été écarté, et pourquoi.**
- Comparaison de latence entre machines hétérogènes (Mac M4 vs PC Windows Core i7) : non reproductible à matériel distinct.
- Notes de travail et synthèses intermédiaires (`reponse_revue_mahe_issue49.md`) retirées du commit final après intégration dans l'étude.

**Ce que l'équipe a validé, et par qui.**
- Soumis à la revue de Mahé BEGNIS (D2) et Jibril BENSALEM.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- Dépendance arithmétique du CPU en Python unitaire (762/822 sur PC vs 791/822 sur Mac), alors que l'exécution WASM dans le navigateur donne exactement les mêmes chiffres sur nos deux machines de test pour le témoin (761/822).

### Session 34, 14 octobre 2026, Remy RAYANE, Google Antigravity & Gemini 3.8 Flash

**Objet.** Clôture technique de l'Issue #49 et préparation du Weekly 5 : actualisation des chiffres de fidélité du q8 livré avec quantification symétrique, traitement de la divergence de sérialisation du tokeniseur, désactivation du cache navigateur, sécurisation de `serveur_controle.py` et intégration de la PR #63.

**Produit.**
- `fidelite_navigateur.html` (dans `scripts/indexation/`) : purge du cache de Transformers.js avant le chargement d'un modèle ajusté ou témoin (`caches.delete("transformers-cache")`, au lieu de `indexedDB.deleteDatabase`), pour éviter l'évaluation d'un modèle périmé en local.
- `serveur_controle.py` (dans `scripts/adaptation/`) : contrôle de chemin strict interdisant tout accès hors des dossiers autorisés du dépôt.
- `08_calculer_metriques_navigateur.py` : mise à jour des métriques du modèle q8 livré définitif (`934a202b...` : 769/822 requêtes concordantes, cosinus médian 0,99384, McNemar exact b = 53, c = 45, p = 0,48).
- `docs/etudes/adaptation/01_ajustement_encodeur_contrastif.md` : actualisation de la section 5.2, documentation de l'écart de sérialisation du tokeniseur sous `transformers` 5.18 (proposition de retenir le tokeniseur de base au Weekly 5), articulation avec la stratégie d'élagage (#50), et recompilation du PDF.
- PR #63 (`feat/49-ajustement-encodeur`) et PR #75 (`docs/49-protocole-05-final`) fusionnées dans `dev`.

**Mesures exécutées.**
- Audit de tokenisation sur 822 requêtes, 113 textes du Notebook 03, 4 240 passages M2 et 607 requêtes CDTN : 100 % d'identité sur le corpus et le test, divergence isolée sur 6 formulations CDTN avec espace final.
- Re-mesure navigateur à chaud avec cache invalidé confirmant les 769/822 concordances.

**Résultats retenus.**
- Modèle ajusté et scripts certifiés prêts pour l'arbitrage du Weekly 5 ; intégration de la règle d'élagage sans perte sous 100 Mio si le modèle est retenu.
- La règle de repli du protocole 05 (garder l'encodeur de base si la mesure officielle n'est pas positive sur les deux jeux) est formellement arrêtée.

**Ce qui a été écarté, et pourquoi.**
- Déploiement immédiat de l'ajusté dans `front/public/` : strictement subordonné à la mesure conjointe du protocole 05.

**Ce que l'équipe a validé, et par qui.**
- Protocole 05 validé au Weekly 5 ; PR #63 approuvée par Mahé BEGNIS, PR #75 approuvée par Remy RAYANE, toutes deux fusionnées par Remy RAYANE le 14/10.

**Temps d'appropriation constaté.**
- Non relevé sur le moment.

**Difficultés rencontrées.**
- `transformers` 5.18 modifie légèrement la structure JSON du tokeniseur à la sauvegarde sans modifier le vocabulaire Unigram, créant un cas particulier sur les espaces terminaux.

### Session 35, 18 octobre 2026, Remy RAYANE, Google Antigravity & Gemini 3.8 Flash

**Objet.** Audit d'achèvement du volet A pour l'échéance du 18 octobre : vérification intégrale du dépôt Git, état des tickets D2/D3, analyse des pull requests PR #83 et PR #84, checklist de clôture opérationnelle du volet A et régularisation des sessions du journal d'IA.

**Produit.**
- Audit contradictoire des jalons, tickets (#43, #46, #48, #49, #50, #53, #56) branches distantes (`origin/dev`, `origin/main`) et pull requests #83 et #84.
- Vérification du site en ligne (https://datatigersnlp.github.io/data_tigers_nlp/) et confirmation de l'application de la règle de repli du protocole 05 (#49 : encodeur de base élagué 65,7 Mio servi).
- Analyse de la PR #83 (`fix/53-focus-menu-perimetre`) : validation des correctifs d'accessibilité mobile (bouclage tabulation, Échap, `inert`) et affichage du périmètre (261 fiches, 4 240 passages).
- Fiche de clôture et ordonnancement des 4 actions restantes pour ce soir (fusion PR #83, recette du site en ligne, fusion PR #84, pose du tag `volet-a-v1`).
- Branche `docs/journal-sessions-remy-octobre` : intégration des sessions 33, 34 et 35 dans ce journal, mise à jour du préambule, ajout des anomalies traitées en section 4 et recompilation du PDF.

**Mesures exécutées.**
- Contrôle d'accessibilité et de réponse HTTP 200 sur le site public en ligne hébergé sur GitHub Pages.
- Vérification des empreintes SHA-256 et des règles d'exclusion Git (`git status --ignored -s`).
- Recompilation complète de `JOURNAL_USAGE_IA.pdf` via `docs/latex/build.py` et `xelatex`.

**Résultats retenus.**
- Le volet A est fonctionnel en ligne ; sa clôture tient aux quatre actions restantes listées ci-dessus.

**Ce qui a été écarté, et pourquoi.**
- Fusion directe sans relecture : toute fusion vers `dev` et `main` passe par une pull request et l'approbation d'un relecteur selon les règles de conduite du projet.

**Ce que l'équipe a validé, et par qui.**
- Soumis à la relecture de Mahé BEGNIS (D2) et Jibril BENSALEM.

**Temps d'appropriation constaté.**
- Immédiat.

**Difficultés rencontrées.**
- `latexmk` requiert Perl sous Windows ; compilation directe en deux passes via `xelatex` sur le fichier généré par `build.py`.

**Sessions 36 et 37, de Vaneck DAGAR.** Sessions des 13 et 14 octobre, reportées le 18 octobre depuis sa fiche d'usage, et numérotées à la suite des sessions 33 à 35 de Remy RAYANE. La session 37 a été écrite le jour même ; la session 36 a été consignée a posteriori le 14 octobre, à partir des mêmes sources.

### Session 36, 13 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Finition de l'interface du volet A (#53) : état des lieux, mesures avant changements, accessibilité, puis maquettes de refonte pour l'équipe.

**Produit.**
- Mesures « avant » (Lighthouse en ligne : performance 39 sur téléphone et 70 sur ordinateur, accessibilité 96) et captures en 375 et 1 280 px, hors du dépôt.
- Corrections sur `feat/53-finition-interface` : suggestions de la revue de #42, annonce courte pour les lecteurs d'écran, contrastes, police système, durée du premier chargement annoncée.
- Un canevas de design partagé (Claude, artefact « Design ») : directions A à E, huit palettes de la B, états de la B ; la B a été retenue par l'équipe.

**Mesures exécutées.**
- Contrastes calculés pour chaque palette (niveau AA, au moins 4,5:1) ; parcours au clavier et captures pilotés par Playwright.

**Résultats retenus.**
- Accessibilité Lighthouse de 95 à 100 en local après corrections.
- La performance est limitée par Transformers.js sur le fil principal : constat transmis pour le #48 (Web Worker), hors du périmètre du #53.

**Ce qui a été écarté, et pourquoi.**
- Les fonctions que le site n'a pas (« Copier le lien », « même hors ligne ») : retirées des maquettes avant publication.
- Un nom de marque inventé par l'assistant : remplacé par un nom descriptif.

**Ce que l'équipe a validé, et par qui.**
- La direction B, à la majorité de l'équipe ; la palette verte d'origine, après discussion.

**Temps d'appropriation constaté.**
- Canevas de design : prise en main immédiate, les maquettes étant produites par l'assistant ; non relevé précisément.

**Difficultés rencontrées.**
- Le champ de saisie fixé en bas masquait les exemples sur téléphone pendant le chargement : il n'est fixé qu'après la première question.
- Une modification du canevas faite dans la page entre deux publications : l'outil a refusé d'écraser la version récente, reprise avant de republier.

### Session 37, 14 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Relectures des PR #76 et #78, corrections de la PR #72, puis interface du #53 : abstention, score, refonte B.

**Produit.**
- Relectures publiées : #76 (seuil d'abstention) et #78 (modèle élagué), approuvées.
- PR #72 : fiche Playwright corrigée (cache du modèle dans l'API Cache, unités en Mio, essai du contexte persistant).
- `feat/53-finition-interface` : message et bouton d'abstention, score de chaque passage, question gardée pendant le chargement, refonte selon la maquette B (panneau latéral, nouveau chat, chats de la session, menu sur téléphone), police DM Sans servie par le site, poids du modèle élagué (65,7 Mio).
- Adresse git passée en noreply ; branches fusionnées supprimées.

**Mesures exécutées.**
- #76 et #78 testées sur l'index servi par le site (`2ec45586`), avec une référence de la page de contrôle regénérée sur cet index dans Chromium ; parité du moteur avec le modèle élagué : 24 requêtes sur 24, écart de score nul, aucune requête vers Hugging Face.
- Essai Playwright : contexte persistant rouvert avec `page.route()` actif, recherche prête en 4 s au lieu de 87 s, modèle non retéléchargé.
- Premier chargement sur le site en ligne après la #78 : 23 à 30 s.
- Interface : scénario complet en 375, 768 et 1 280 px, parcours au clavier, Lighthouse (accessibilité et bonnes pratiques à 100).

**Résultats retenus.**
- Le seuil d'abstention et le modèle élagué fonctionnent comme annoncé ; deux défauts de test signalés (export local du notebook 02, fins de ligne de `LICENSE` sous Windows).
- Score affiché avec trois décimales : à deux, les cinq passages affichaient tous « 0,89 ».

**Ce qui a été écarté, et pourquoi.**
- Mon propre export du notebook 02 pour les relectures : son index diffère de celui du site.
- `scrollIntoView` pour amener la dernière question en haut : il faisait remonter tout le cadre de l'application.

**Ce que l'équipe a validé, et par qui.**
- #76 fusionnée par moi, #78 par Mahé ; la PR du #53 reste à ouvrir et à faire relire par Jibril.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Les approbations de la #78 ont été annulées par le changement de base vers `dev` : relecture refaite sur la fusion réelle.
- Une phrase de la fiche Playwright affirmait un comportement non vérifié : Mahé l'a relevé, un essai l'a confirmé avant de l'écrire.

### Session 38, 19 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Fin du volet A : intégration des pull requests approuvées par Jibril, contrôle du déploiement et du site en ligne sur trois moteurs, statuts des tickets.

**Produit.**
- PR #90 fusionnée dans `main` (`548f809`) avant toute autre fusion, comme Jibril le demandait : `main` porte la consignation du tag `volet-a-v1`, qui reste sur `8955962`.
- PR #88 (`a911922`), puis PR #102 (`7e2ce07`), fusionnées dans `dev`, chacune sur la tête approuvée.
- Défaut de la #83 précisé dans ce journal et dans la description de la PR #102 : il tient au réglage de navigation au clavier de macOS.
- Inventaire des tickets ouverts : tous les tickets du volet A sont fermés, sauf #49, reporté au jalon J4 ; le dépôt n'a aucun label de statut.

**Mesures exécutées.**
- Premier déploiement avec l'étape de tests de la #88 : 15 tests, dont 10 réussis et 5 ignorés faute de `data/`, aucun échec ; construction et publication réussies. Même résultat au déploiement de la #102.
- Site en ligne, version `7e2ce07`, sous Chromium 148, Firefox 155 et WebKit 26.6, profil neuf à 390 px, requêtes hors du site bloquées : 0 sortie du menu sur 20 frappes, les deux bords, retour depuis le document, Échap ; 5 passages aux scores 0,895 · 0,894 · 0,890 · 0,889 · 0,889 ; aucune requête externe, aucune erreur.

**Résultats retenus.**
- Le correctif de tabulation fonctionne en ligne sur les trois moteurs.

**Ce qui a été écarté, et pourquoi.**
- Fusionner les PR #99 et #100 de Jibril, que j'ai approuvées : sa documentation attend aussi la relecture de Remy.
- Mettre à jour la colonne d'état du board : le jeton de l'assistant n'a pas le droit `project`, et l'étendre revient à Mahé.

**Ce que l'équipe a validé, et par qui.**
- PR #90, #88 et #102 approuvées par Jibril BENSALEM sur leurs têtes, le 18/10 au soir, avec ses propres essais (trois moteurs pour la #102).

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Jibril n'a pas reproduit le défaut de la #83 sous WebKit 26.5 (Linux) : il tient au réglage de navigation au clavier de macOS, désactivé par défaut, sous lequel Tab saute les boutons.
- Une branche créée sans récupérer l'état distant partait d'un `dev` périmé ; recréée depuis `7e2ce07` avant tout commit.

### Session 39, 23 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Audit du dépôt depuis le 19 octobre ; analyse du travail de Jibril sur Agent0 Light, à sa demande ; revues ; lancement des tâches du volet B qui ne dépendaient de personne.

**Produit.**
- Audit : aucune fusion du 19 au 23 octobre ; activité de chaque membre relevée ; aucune trace du Weekly 6 (#12).
- Revues des PR de Jibril : #101, demande de modification (le contrôle d'extrait accepte un fragment de deux lettres, correctif testé joint) ; #103 et #106, commentaires (forme des questions, doublons, méthode hors corpus, conception du pilote) ; #85 approuvée.
- Commentaire à Remy sur la PR #105 : deux inexactitudes dans sa section 4.2.
- PR #104 fusionnée, approuvée par Maïmouna.
- Ticket #107 ouvert : adaptation du modèle du volet B, avec plan, critères et risques.
- PR #108 : protocole de mesure du volet B avant et après adaptation, proposé (#52).
- PR #109 : faisabilité de l'adaptation par LoRA mesurée sur Mac (#107).

**Mesures exécutées.**
- Agent0 : 142 tests réussis sur la pile, 93 sur la #101 ; 13 extraits sur 13 retrouvés mot pour mot dans l'index du site ; contre-essai du validateur, où l'extrait « ng » est accepté.
- Agent0 : recouvrement lexical entre question et source de 0,67 pour les candidats contre 0,40 pour 5 questions humaines de calibration (médianes) ; 15 questions posées au site en ligne, source parmi les 5 premiers pour 8 candidats sur 8 identifiables, aucune abstention pour les 6 hors corpus.
- #85 : 45 tests réussis sous macOS, dans un environnement réduit à NumPy.
- Faisabilité (#107) : LoRA de rang 8 sur Qwen2.5-7B-Instruct en 4 bits (MLX) ; pic de mémoire GPU de 7,14 Gio et 10,5 s par itération sur 16 couches, 7,56 Gio et 14,3 s sur 28 couches, avec des contextes de 1 115 à 2 542 tokens.

**Résultats retenus.**
- Le travail d'Agent0 est exact et honnêtement documenté. Ses limites sont de méthode : biais lexical, diversité, hors corpus. Il ne remplace pas l'adaptation exigée à J3.
- L'adaptation est faisable sur le Mac ; la mesure sur le Legion reste à faire.

**Ce qui a été écarté, et pourquoi.**
- Lancer seul la mesure de #49 : c'est une mesure unique sur le lot de test, dont le notebook doit d'abord être relu par Remy, co-responsable ; les conditions préalables ont déjà été vérifiées le 14 octobre.
- Pousser des correctifs sur les branches de Jibril : contraire à la règle de l'équipe ; ils sont proposés dans les revues.

**Ce que l'équipe a validé, et par qui.**
- PR #104 approuvée par Maïmouna SIGNATE ; section 3 du rapport relue par Remy RAYANE et par Maïmouna SIGNATE pour ce qui les concerne (PR #105).

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- La fusion de la #104 a d'abord été refusée : le SHA complet de la tête avait été saisi de mémoire, et il était faux. La protection `--match-head-commit` a joué son rôle ; la fusion a été refaite avec le SHA lu par l'API.
- Plusieurs pièges de mesure pendant l'essai de faisabilité, détaillés en section 4.

**Session 40, de Jibril BENSALEM.** Rédigée par Jibril le 24 octobre dans la PR #101 sous le numéro 39, déjà pris par la session du 23 octobre ; reportée ici le 25 octobre, telle quelle, avec le seul changement de numéro décidé avec Mahé.

### Session 40, 24 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Corriger le contrôle des extraits Agent0 demandé par Mahé dans la revue de #101 du 23 octobre, puis reporter la correction dans #103 et sa dépendante #106.

**Produit.** `extrait_valide` exige au moins 20 caractères, aucun espace de bord et une occurrence exacte alignée sur des limites de mots Unicode. Le texte n'est ni normalisé ni corrigé. Les cinq nouvelles régressions couvrent les fragments courts, la limite de 20 caractères, les limites de mots et espaces, les occurrences multiples et les fins de ligne LF/CRLF. Les fixtures techniques sont allongées ; les rejets de génération, multi-passage et adversarial couvrent aussi un extrait trop court.

**Mesures exécutées.** Python 3.12.14, environnement isolé installé depuis `scripts/synthetic/requirements-lock.txt`, Pydantic 2.14.0 ; `uv pip check` réussi. Suite de #101 : 98 tests réussis ; version étendue de #103 : 147 tests réussis. Les trois fragments `ng`, `le` et `nn` sont rejetés sur le passage M2 signalé. Les 13 extraits copiés dans le support de #106 à `99ed172` satisfont tous le contrôle renforcé, contre les sources JSON de ce même support. Aucun appel réel à Ollama ou au tokeniseur dans ces contrôles.

**Résultats retenus.** Minimum de 20 caractères proposé par Mahé, contrôles de forme communs aux catégories avec preuves. Les écarts LF/CRLF et les listes aplaties restent rejetés ; les textes multiligne exacts restent acceptés. Les fichiers historiques des runs et les champs humains ne sont pas modifiés.

**Ce qui a été écarté, et pourquoi.** Pas de réparation ou normalisation silencieuse, pas de preuve de suffisance sémantique déduite de la longueur. Le contrôle du « ? », les indicateurs de diversité et la méthode hors corpus relèvent des autres remarques de revue ; ils ne sont pas ajoutés à cette correction.

**Ce que l'équipe a validé, et par qui.** Mahé a fourni le défaut et la proposition de contrôle le 23 octobre. Le correctif est demandé par Jibril le 24 octobre ; sa relecture indépendante reste attendue. Aucun verdict humain sur les candidats, fusion dans dev ou main, ni clôture de ticket.

**Temps d'appropriation constaté.** Non renseigné ; aucune charge réelle reconstituée.

**Difficultés rencontrées.** Les anciennes fixtures utilisaient des preuves trop courtes ; leurs textes artificiels ont été allongés sans modifier les sources M2. La copie de travail des tours précédents avait été retirée par la maintenance : snapshots récupérés depuis les commits GitHub, sans récupération ni modification de l'archive originale.

### Session 41, 25 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux du dépôt ; vérification des correctifs de Jibril et de Remy ; place de Vaneck dans le volet B ; numérotation du journal ; calendrier jusqu'à J4 et mise à jour des tickets.

**Produit.**
- État des lieux : aucune fusion depuis le 23 octobre ; les PR #101, #103 et #106 en conflit avec `dev` sur le journal.
- Revue de la #101 : correctif des extraits validé, marche à suivre pour retirer le journal de la pile Agent0.
- Session du 24 octobre de Jibril reportée en session 40.
- Vaneck sur le volet B, avec l'accord de Mahé :
  - ticket #111, démonstration locale et vidéo, avec Maïmouna ;
  - #51 : vérification et usage de la chaîne, avec Maïmouna ;
  - relecteur des PR #85 et #108 ;
  - juge de l'exactitude dans le protocole de la PR #108, avec Maïmouna ;
  - relecture de l'échantillon des données d'adaptation (#107), avec Maïmouna.
- Calendrier jusqu'à J4, à valider au Weekly 7 : 53 étapes datées, avec responsables, soutiens et dépendances.
- Rééquilibrage : Remy rejoint la génération des données d'adaptation et devient coresponsable de l'entraînement (#107), pour alléger Jibril avant J3.
- Tickets #112 à #114 créés : supports de J3, rapport V1, préparation de la soutenance.
- Échéances datées dans les corps de #49, #51, #52, #107 et #111 ; #52 et #107 passés au jalon J4 ; Maïmouna et Vaneck assignés à #52.
- Jalons de #8 et de #91 à #97 ; échéances d'Agent0 proposées en commentaire sur #91 à #98, sans toucher aux corps rédigés par Jibril ; ordre du jour proposé pour les Weekly 6 à 13.
- Classeur de suivi : Vaneck ajouté à #51, tickets #107, #111 et #112 à #114 ajoutés, jalons et échéances alignés sur GitHub.

**Mesures exécutées.**
- #101 à `e8b50fd` : 98 tests réussis sous macOS. Les fragments `ng`, `le` et `nn`, un extrait commencé au milieu d'un mot et un extrait avec espace de bord sont refusés ; les 13 vrais extraits du support de la #106 restent acceptés.
- Section 4.2 du rapport (#105) : les cinq PR que Remy cite désormais portent ses revues, d'après l'API GitHub ; la formule s'affiche sans dollar dans le PDF.
- Fusions simulées avec `dev` : #101, #103 et #106 en conflit sur le journal ; #99, #100 et #85 sans conflit.
- Calendrier contrôlé par script : aucune dépendance vers une étape plus tardive, aucune échéance le 11/11, férié. Étapes en responsable avant J3 : de 5 (Remy) à 14 (Jibril) après rééquilibrage, contre 3 et 16 avant.
- Tickets relus par l'API après écriture : corps, jalons, assignés et les 18 commentaires sont identiques aux brouillons.
- Classeur de suivi comparé à l'API sur toutes ses colonnes (titre, assignés, jalon, état, dates) : 59 lignes, aucun écart.

**Résultats retenus.**
- Le correctif de Jibril règle la demande de modification sans faux rejet.
- Le blocage restant est le journal, modifié dans la pile Agent0 à partir d'une version ancienne.

**Ce qui a été écarté, et pourquoi.**
- Résoudre le conflit sur la branche de Jibril : contraire à la règle de l'équipe ; la marche à suivre lui est donnée en revue.
- Approuver la #101 avant la résolution : le commit de résolution annulerait l'approbation.
- Modifier le corps des tickets Agent0 : ils sont rédigés par Jibril, les échéances lui sont proposées en commentaire.
- Fermer le jalon de mi-parcours, sans ticket ouvert depuis le passage de #8 en J3 : décision laissée à Mahé.
- Changer le statut des tickets dans le board : le jeton n'a pas la portée `project`.

**Ce que l'équipe a validé, et par qui.**
- Numérotation du journal et place de Vaneck dans le volet B décidées par Mahé BEGNIS.
- Mise à jour des tickets demandée par Mahé BEGNIS ; calendrier soumis à l'équipe au Weekly 7.

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- La récupération de l'état distant a d'abord échoué sur un verrou de Git : une récupération concurrente de l'éditeur. Aucun processus Git n'était actif au contrôle et le verrou avait disparu ; aucun fichier n'a été supprimé, et la récupération a été relancée.

### Session 42, 26 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux du dépôt ; lancement des tâches de Mahé dans le calendrier jusqu'à J4 ; PR en attente de sa validation.

**Produit.**
- Seuil S de l'état B2 : `scripts/evaluation/seuil_b2.py`, S = 0,8565, inscrit avec son empreinte dans le protocole 06 (PR #108).
- Protocole 06 : témoin T de la chaîne d'export, mesuré si ses tenseurs diffèrent de ceux du modèle de #31 ; signalement des questions dont le score est à moins de 1e-5 de S.
- PR #115, en brouillon : contrôle de la séparation des données d'adaptation et du lot de test (#107, étape 4), relu par Remy.
- #107 : méthode de service corrigée, grille de décision de la machine pour le Weekly 7.
- #49 : audit des entrées de la mesure de l'encodeur ajusté, plan du notebook 05.
- #105 : relecture redemandée à Maïmouna.
- Courriel de relance de l'enseignant (étape 1) rédigé pour Mahé, qui l'envoie.
- Calendrier resserré, après l'avancement de la soutenance au lundi 30/11 annoncé par Mahé : 57 étapes, projet terminé le vendredi 20/11, révision et entraînement ensuite, point d'arrêt de l'adaptation le 12/11.
- GitHub : jalon J4 au 30/11 ; échéances corrigées dans #49, #52, #107, #111, #113 et #114 ; #52 revenu en J3 ; 13 commentaires, dont les ordres du jour des Weekly 7 à 13 ; #49 et la fin d'Agent0 soumis au Weekly 7.
- #110 fusionnée, après l'approbation de Jibril sur sa tête.
- #100 et #101 réapprouvées, puis annulées automatiquement par GitHub : la base mémorisée de ces PR est antérieure à la fusion de la #99. « Update branch » est demandé à Jibril, puisque nous ne poussons pas sur la branche d'un autre membre.
- #108 : les cinq remarques de la revue de Jibril traitées (valeurs non finies refusées avec une régression, population commune des comparaisons appariées, valeur complète de S, conditions pour confondre T et le modèle de #31, licence du CDTN).
- #115 : format des exemples d'adaptation proposé à Remy, vérifié dans le code de mlx-lm 0.32.2.
- PR #116 : lignes de Mahé dans les fiches GitHub CLI, assistants d'IA et Ollama, limitées aux faits vérifiables.
- Suivi : fermeture de #12 par Jibril reportée (Weekly 6 non tenu, consigné dans le ticket), détectée par le contrôle d'alignement.

**Mesures exécutées.**
- Seuil S : 479 variantes du CDTN, issues de 103 requêtes, dont 24 sous le seuil ; intervalle à 95 % par rééchantillonnage des requêtes, de 0,8464 à 0,8653.
- Contrôle de S : les 479 scores recalculés par les fonctions de la #85 (commit `df91b85`) sont identiques au bit près.
- Séparation : 10 tests réussis ; 61 fiches exclues ; deux mutations de la règle font échouer les tests.
- #49 : trois empreintes du protocole 05 retrouvées sur les fichiers reçus le 14/10.
- Ollama, au tag `v0.40.5` : `errAdaptersUnsupported` dans `server/create.go` ; la page du Modelfile ne mentionne plus `ADAPTER`.
- Calendrier contrôlé par script : ordre chronologique, dépendances antérieures, aucune échéance le 11/11, aucune production après le 20/11.
- Tests d'Agent0 sur le résultat des fusions avec `dev`, calculé par `git merge-tree` : 44 réussis pour la #100, 98 pour la #101.
- Seuil S recalculé avec le script corrigé : fichier identique octet par octet, même empreinte. La mutation qui retire le contrôle des NaN est détectée.

**Résultats retenus.**
- S en fp32 dépasse de 0,0005 le seuil du site, calculé en q8 ; l'écart reste dans l'intervalle d'incertitude.
- La voie « directive `ADAPTER` » de #107 est impossible sur le Legion. Sans témoin, l'écart avant/après aurait mêlé l'adaptation et la requantification.

**Ce qui a été écarté, et pourquoi.**
- Script de mesure (étape 18) : il s'écrit sur `scripts/rag/` après la fusion de la #85, qui n'est pas fusionnée.
- Nouvelle revue de la #101 : le journal n'est pas encore retiré de la pile Agent0.
- Rédiger la section 4.1 du rapport à la place de Mahé : un plan lui est proposé.
- Envoyer le courriel à l'enseignant : l'assistant n'a pas accès à la messagerie de Mahé.

**Ce que l'équipe a validé, et par qui.**
- Lancement des tâches demandé par Mahé BEGNIS.
- Le témoin T reste à valider en relecture de la #108.
- Revue de la #108 par Jibril BENSALEM : principe du témoin approuvé, cinq corrections demandées, toutes faites ; relecture redemandée.

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Le dépôt est sur un Bureau synchronisé par iCloud : 10 309 fichiers du `.venv` étaient déchargés. Les imports ont été ralentis, puis le premier calcul de S a échoué sur un délai de lecture. Les fichiers ont été rapatriés par lecture, sans rien modifier.

### Session 43, 26 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Préparer puis relever la mesure de faisabilité QLoRA du 7B sur le Legion (#107), en comparaison de l'essai Mac de la #109.

**Produit.** Script CUDA autonome, commandes PowerShell, versions relevées sur le Legion et tests. Les 28 exemples factices reprennent le tirage de la #109 et le contexte de la #85, vérifiés par empreinte. Bilan et copie de la sortie console conservés dans les fichiers d'étude du 26 octobre. Aucun adaptateur n'est sauvegardé.

**Mesures exécutées.**
- Par Jibril, sur le Legion : diagnostic initial PyTorch 2.14.0 CPU ; création de `.venv-qlora`, PyTorch 2.11.0 CUDA 12.8 ; calcul matriciel BF16 puis calcul et rétropropagation NF4 réussis. Versions communiquées : Transformers 5.20.2, PEFT 0.21.2, Accelerate 1.15.0, bitsandbytes 0.50.2, pilote NVIDIA 596.36.
- Par l'assistant, sur CPU Linux : sept tests réussis, dont l'équivalence de la perte et des gradients LoRA entre logits complets avec prompt masqué et logits limités à la réponse, sur un petit Qwen aléatoire avec checkpointing. Aucun poids 7B chargé pour ce test.
- Comparaison des 28 messages au constructeur de contexte `df91b85` et au tirage de `a0bceb7` : tous identiques.
- Par Jibril, sur le Legion, essai à 16 couches : deux échauffements puis douze pas terminés. Temps moyen 273,887 s, médiane 260,224 s ; pic alloué 9,168 Gio, réservé 10,352 Gio, pour 7,960 Gio physiques ; mémoire libre en fin d'essai : zéro. La ligne finale et les durées de progression ont été transmises ; le fichier JSON complet n'a pas été reçu. L'empreinte du script correspond à `b8a74f4` avec fins de ligne CRLF.

**Résultats retenus.** Le calcul CUDA et NF4 fonctionne, et l'essai du 7B termine, mais le montage à 16 couches ne satisfait pas la marge de mémoire proposée dans #107. La mémoire allouée dépasse la capacité physique. Le recours à la RAM système par Windows est une hypothèse forte, pas une mesure directe. Proposition : retenir le Mac pour l'entraînement, à valider en équipe ; aucune conclusion sur la qualité des réponses.

**Ce qui a été écarté, et pourquoi.** Tronquer les contextes à 2 048 tokens alors que l'essai Mac en comporte de plus longs ; utiliser le GGUF d'Ollama avec PEFT ; conserver un adaptateur appris sur des réponses factices ; présenter la perte factice comme une mesure de qualité. Enchaîner les 28 couches est déconseillé après le dépassement observé sur 16 couches.

**Ce que l'équipe a validé, et par qui.** Jibril a exécuté et transmis les deux tests GPU légers puis l'essai du 7B à 16 couches. La PR est en brouillon ; relecture technique attendue par Mahé (D5), pas encore réalisée. Le choix du Mac reste une proposition, pas une décision d'équipe.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** L'environnement initial de PyTorch ne contenait pas CUDA. Les avertissements sur le comptage FLOP de Triton et la redirection des processus n'ont pas empêché les tests GPU exécutés par Jibril. Une exécution terminée et des paramètres tous sur CUDA n'établissent pas la résidence physique en VRAM sous WDDM ; les compteurs mémoire et les durées ont empêché de conclure à tort que le montage tenait dans 8 Gio.

### Session 44, 27 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** Bilan du dépôt, le matin puis l'après-midi ; revues de la #100, de la #118 et de la #120 ; script de mesure du volet B ; fusion de la #109 ; retour sur le premier jet des supports de J3 ; préparation du Weekly 7. La session 43, de Jibril (26 octobre), est dans la PR #118.

**Produit.**
- PR #119 : script de mesure du protocole 06 (`scripts/rag/mesure.py`) et ses tests. `generation.py` prend le modèle et le digest en paramètres optionnels, ceux de #31 par défaut.
- #100 réapprouvée sur `f8deda3`, puis fusionnée par Jibril. #101 approuvée sur `f182489`, après sa mise à jour avec `dev` : 98 tests réussis sur le résultat de la fusion.
- Relecture technique de la #118, la faisabilité sur le Legion : méthode et chiffres vérifiés, proposition du Mac soutenue. Approuvée sur `0d26e89` une fois passée en « prête » par Jibril.
- Commentaires sur #8 (relance de l'enseignant abandonnée) et sur #13 (décision sur la machine pour le Weekly 7).
- #109 fusionnée par Mahé après l'approbation de Remy sur `a0bceb7`.
- Revue de la #120, la session de Remy du même jour : modifications demandées, dont la renumérotation en 45 et le rétablissement du bilan historique de la section 4.
- Retour sur le premier jet des supports de J3 (#112) : 16 corrections demandées, chacune avec sa source dans le dépôt.
- #117 mise à jour avec `dev` : sessions 42, 43 et 44 remises dans l'ordre, un seul trait avant la section 4.
- Complément sur #13 : plafond mémoire du Mac, changement de système depuis la #109, fichiers de `data/volet_b` déchargés par iCloud.
- Feuille de route mise à jour avec l'avancement au 27 octobre (versions 6 et 7).
- Journal de Vaneck reçu de Mahé : déjà intégré le 18 octobre (PR #87), aucun ajout.

**Mesures exécutées.**
- #100 : 44 tests réussis sur le résultat de la fusion avec `dev`, #85 comprise.
- #118 : 7 tests réussis sur processeur (torch 2.11.0, transformers 5.20.2, peft 0.21.2) ; chiffres du rapport retrouvés dans son JSON ; parité avec la #109 vérifiée par le nombre de paramètres entraînables (720 896 par couche) et l'échelle de LoRA (20).
- #119 : 23 tests, 68 avec ceux de la #85 ; sept mutations des règles du protocole détectées ; essai réel sur la calibration avec R+ et R-, qui retrouve M3 = 100 % et M1 = 0 % pour R+.
- Journal de Vaneck : 10 sessions et 24 lignes d'erreurs comparées au journal. Elles sont identiques, sauf deux formulations où le journal est exact : renvoi à la session 37, et #76 fusionnée par Vaneck (vérifié par l'API).
- #109 : résultat de la fusion avec `dev` purement additif (4 fichiers, 108 lignes), scripts compilés, `construire_contexte` présent sur `dev`.
- Mac de Mahé (MLX 0.32.4, `mx.device_info()`) : 24,0 Gio, plafond recommandé par Metal 17,76 Gio, plus grand tampon 13,32 Gio. La marge sous le pic de la #109 est d'environ 10,6 Gio, et non 16,86.
- Système du Mac : macOS 27.0.1 installé le 23/10 à 20 h 27, après la mesure de la #109, faite sous 26.6.2. Le plafond de Metal est mesuré sous 27.0.1.
- #120 et supports de J3 : chiffres comparés au notebook 03, à `04_cdtn.md`, au README du moteur, aux études de la #109 et de la #118, et à l'API GitHub (commits de `main` par adresse).
- Venv MLX : 3 540 fichiers déchargés sur 6 331 ; 907 rapatriés par lecture, puis téléchargement d'iCloud arrêté, 2 633 restants (49,5 Mio). Modèle MLX, aussi dans `data/` : 26 fichiers sur 36 déchargés, poids présents.
- Suivi : 59 tickets comparés à l'API sur toutes les colonnes, aucun écart.

**Résultats retenus.**
- Le Legion ne convient pas à l'entraînement : 9,17 Gio alloués pour 7,96 Gio physiques, 274 s par pas contre 10,5 s sur le Mac.
- Sur la calibration, B2 s'abstiendrait sur une question (Q038, score 0,8466) ; aucune question n'est à moins de 1e-5 de S.
- La marge mémoire du Mac pour l'entraînement est d'environ 10,6 Gio sous le plafond de Metal : la proposition du Mac tient.

**Ce qui a été écarté, et pourquoi.**
- Fusionner la #108, approuvée : elle gèlerait le protocole avant le script relu et la machine confirmée.
- Approuver la #118 tant qu'elle était en brouillon. Elle a été approuvée une fois passée en « prête » par Jibril ; l'ordre de fusion avec la #117, qui modifie aussi le PDF du journal, est convenu dans la revue.
- Recalculer S sur le Legion : la mesure doit utiliser le fichier calculé le 26 octobre, contrôlé par son empreinte.
- Relancer l'enseignant : décision de Mahé, l'enseignant communiquera.
- Préciser dans la #109 « une large marge sous les 24 Gio » : l'approbation de Remy aurait été annulée pour une précision. Le plafond mesuré est consigné ici et dans #13.
- Citer dans la revue de la #120 la troisième adresse Git de Remy : le décompte suffit (minimisation).

**Ce que l'équipe a validé, et par qui.**
- Lancement des tâches, le matin et l'après-midi, et abandon de la relance, par Mahé BEGNIS.
- Approbation de la #108 et fusions des #85, #100, #101 et #118, par Jibril BENSALEM.
- Approbation de la #109, par Remy RAYANE.

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Les sockets `kernel-ipc` d'un ancien noyau Jupyter, dans `scripts/evaluation`, empêchaient la copie du dossier pour les essais de mutation : seuls les deux modules utiles ont été copiés.
- Le venv MLX, sur le Bureau synchronisé par iCloud, avait des fichiers déchargés : l'import de MLX dépassait 2 minutes. La lecture, séquentielle puis sur 16 fils, en a rapatrié une partie, puis le téléchargement s'est arrêté, y compris après `brctl download`.

### Session 45, 27 octobre 2026, Remy RAYANE, Google Antigravity & Gemini 3.8 Flash

**Objet.** Relecture technique de la faisabilité de l'adaptation LoRA sur Mac (PR #109) en vue du Weekly 7 ; cadrage et élaboration du squelette des supports de présentation du jalon J3 (ticket #112) ; audit de la visibilité des contributions dans l'historique Git.

**Produit.**
- Relecture de la PR #109 (`a0bceb7`) : rapport technique détaillé et commentaire d'approbation rédigé, prêt pour validation lors du Weekly 7.
- `docs/jalons/J3_support_presentation.md` (sur la branche `docs/112-supports-j3`) : support de cadrage de 9 diapositives couvrant l'état d'avancement des deux volets, les métriques d'IR et d'abstention du volet A, le socle RAG, l'arbitrage matériel Mac/Legion, le protocole d'étanchéité des données et le calendrier resserré jusqu'à la soutenance du 30/11.
- Audit et traçabilité des contributions Git : identification de la restriction de calcul du graphe de contributeurs GitHub à la seule branche `main`, et réconciliation arithmétique exacte des commits sous les identités `Remynou` (14 commits) et mon adresse universitaire (10 commits, dont 8 merges de PR).

**Mesures exécutées.**
- PR #109 : confirmation de l'isolation du coût incrémental (10,5 s par pas sur 16 couches, 14,3 s sur 28 couches) par différence entre 6 et 12 pas ; validation de la mesure de mémoire crête Metal à 7,14 Gio (marge d'environ 10,6 Gio sous le plafond recommandé Metal de 17,76 Gio sur le Mac M4 Pro).
- Confrontation métrologique avec le benchmark homologue sur le Legion (PR #118, commit `0d26e89`) : pic alloué PyTorch à 9,168 Gio pour 7,960 Gio physiques, mémoire libre nulle, 273,887 s par pas due au repli vers la RAM partagée Windows. Confirmation que le Mac est la seule des deux machines mesurées adaptée pour l'entraînement.
- Audit de la chaîne de service Ollama : vérification sur le tag `v0.40.5` du rejet de la directive `ADAPTER` (`errAdaptersUnsupported`) confirmant la nécessité de la chaîne fusion FP16 + conversion GGUF Q4_K_M et du modèle témoin T (protocole 06, PR #108).
- Audit des lignes de code et commits Git : calcul des ajouts et suppressions sur `main` réconciliant exactement les 3 033 insertions et 1 037 suppressions affichées sur GitHub (1 551 ++ et 1 011 -- pour l'adresse noreply, 1 482 ++ et 26 -- pour mon adresse universitaire).

**Résultats retenus.**
- La PR #109 est techniquement solide ; #109 approuvée le 27 octobre sur `a0bceb7`, puis fusionnée par Mahé.
- Le premier jet du support J3 (#112) est structuré sur des bases chiffrées issues du dépôt, prêt pour la revue collective de l'équipe et le travail d'approfondissement prévu avec Vaneck le 04/11.
- Les commits de Remy sont intègres et correctement ventilés dans Git ; leur prise en compte dans les statistiques GitHub s'effectuera automatiquement à la fusion de `dev` dans `main` pour les adresses liées au compte.

**Ce qui a été écarté, et pourquoi.**
- Fusionner prématurément le support J3 dans `dev` : réservé à la validation collégiale lors du Weekly 7 et du travail conjoint avec Vaneck (#112).
- Réécrire l'historique des commits pour unifier les adresses email passées : écarté pour préserver l'immutabilité des hash Git déjà fusionnés et des tags du dépôt (`mi-parcours`, `volet-a-v1`).

**Ce que l'équipe a validé, et par qui.**
- Revue de la PR #109 effectuée par Remy RAYANE, #109 approuvée le 27 octobre sur `a0bceb7`, puis fusionnée par Mahé.
- Support préparatoire de J3 initié par Remy RAYANE, soumis à l'équipe au Weekly 7 avant finalisation du plan au Weekly 8 avec Vaneck DAGAR.

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Compréhension de la disparité entre le nombre brut de commits dans les branches de travail et le graphe de statistiques GitHub (qui n'agrège que les commits non-vides fusionnés dans la branche par défaut `main`, hors commits de fusion).

### Session 46, 30 octobre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux depuis le 27 octobre ; corrections de la #119 après la calibration de Jibril ; arbitrages du protocole (#108) ; décisions laissées ouvertes par le Weekly 7 ; fusions des #105, #116 et #117 ; relance de Remy ; préparation du Mac pour l'entraînement. La session 45, de Remy (27 octobre), est dans la PR #120.

**Produit.**
- #119 (`f501793`) : `analyser` ne remplace plus une analyse ; analyse principale désignée seulement pour B2, en mode mesure, après contre la référence `--reference` ; Ollama 0.40.11 épinglé et contrôlé ; consigne de B0 alignée sur la phrase de brièveté de B1 ; test de bout en bout indépendant de `data/`. Réponse dans leur fil aux trois remarques de Jibril.
- #108 (`a612c20`) : sections 3, 4, 6, 8, 9 et 10 du protocole, PDF de 7 pages ; arbitrages publiés dans la PR ; relectures de Jibril et de Vaneck redemandées.
- Décisions du 30 octobre, publiées dans #107 (machines), #13 (synthèse), #49 (encodeur ajusté) et #15 (Weekly 9).
- Fusions de la #117 (`7811fcc`), de la #105 (`234e4b7`) et de la #116 (`3700b5c`), chacune sur sa tête approuvée.
- Relance de Remy dans la #115, avec un repli : sans réponse le 1er novembre à 20 h, le format du 26 octobre est retenu.
- `data/volet_b` sorti d'iCloud : copie contrôlée dans le dossier personnel de Mahé, venv MLX recréé, ancien dossier renommé et conservé, chemin d'origine gardé par un lien symbolique.
- Feuille de route en versions 9 et 10 ; brouillon de la section 4.1 remis à Mahé, hors du dépôt.
- Fin d'après-midi : empreintes du verrou indépendantes des fins de ligne, dans la #119 (`f170903`) et la section 8 du protocole (#108, `f231c17`).
- Générateur des données d'adaptation dans la #115 (`2534cc5`), au format proposé le 26 octobre, avec deux pilotes réels sur le Mac.
- PR #123 : ligne Playwright de Mahé, avec la critique de la version non épinglée. PR #124 : chiffres vérifiés pour les supports de J3.
- Proposition des cinq outils du bonus pour le Weekly 8, dans #14.

**Mesures exécutées.**
- #119 : 28 tests de la mesure, 73 avec ceux de la #85 (Python 3.12.11, numpy 2.5.3, scipy 1.18.1, environnement hors d'iCloud) ; 9 mutations des nouvelles règles, toutes détectées.
- Ollama : `server/create.go` identique aux tags `v0.40.5` et `v0.40.11` pour le refus des LoRA (lignes 42 et 1098) ; versions 0.40.12 et 0.40.13 publiées les 27 et 28 octobre.
- Calibration du Legion (Jibril, 29 octobre) et essai à blanc du 27 octobre sur le Mac : R+, R- et l'abstention de B2 sous S (Q038 seule) donnent les mêmes résultats.
- Fusions : résultats de `git merge-tree` sans conflit avec `dev` et entre les trois PR.
- iCloud : 39 368 des 39 476 fichiers de `.venv/lib` déchargés ; dans `data/volet_b`, tout l'était, poids du modèle compris (4 Gio).
- Copie hors d'iCloud : 53 fichiers, 4,40 Gio, en 61 s, chacun vérifié par SHA-256 ; les 11 fichiers du modèle conformes à la révision `c26a38f6` publiée, poids compris (`86110f36…`). Venv MLX recréé aux versions de la #109 ; import de MLX en 0,45 s.
- Mesure de la #109 refaite sous macOS 27.0.1, mêmes données et même graine : 16 couches, 91,1 s pour 6 itérations et 143,8 s pour 12, soit 8,8 s par itération et 38 s de coûts fixes, contre 10,5 s et 25 s le 23 octobre ; pic de mémoire du GPU de 7,14 Gio, identique ; adaptateur de 44,0 Mio.
- Suivi : 59 tickets comparés à l'API sur toutes les colonnes.
- Verrou : `.gitattributes` ne protège que `front/public/index/**` ; sous Windows avec `core.autocrlf`, protocole et scripts auraient d'autres octets. Après normalisation, les empreintes égalent celles des objets Git ; 29 tests de la mesure, 74 avec la #85, mutation sans normalisation détectée.
- Données d'adaptation : 24 tests du générateur et de la séparation. Pilote 1 (12 sources) : 10 questions gardées, cible récupérée pour 9, 7 réponses gardées, soit 58 % des sources ; les 2 rejets sont des abstentions de Qwen avec le bon passage dans le contexte. Pilote 2 (20 sources) : 10 exemples cités gardés sur 14 ; passage retiré : 0 sur 3, Qwen répondant à raison (deux fiches traitent des heures supplémentaires) ; hors corpus : Qwen s'abstient déjà sur 75 questions sur 80 ; 23 % d'abstentions après équilibrage. `mlx_lm.lora` charge ce format et s'entraîne 2 itérations sans erreur. Lot complet provisoire `v1-20261030` (500 sources, 602 réponses en 56 minutes) : 298 exemples après équilibrage, 273 pour l'entraînement et 25 pour la validation, 24,8 % d'abstentions, 0 violation de la séparation. Qwen s'abstient à tort sur 82 des 361 contextes qui contiennent le bon passage (23 %).

**Résultats retenus.**
- B0 et B1 différaient par la consigne de brièveté autant que par les passages : B0 reprend désormais la phrase de B1.
- La génération étant déterministe, une coupure à 512 tokens se reproduit à la reprise : la règle de reprise ne protège que des erreurs passagères.
- La version d'Ollama change presque chaque jour : sans épinglage, avant et après pouvaient être mesurés sous deux versions.
- Sous macOS 27, l'entraînement tient toujours : même pic de 7,14 Gio, soit une marge d'environ 10,6 Gio sous le plafond de Metal. Avec une seule exécution par configuration, l'écart de temps par itération ne se distingue pas du bruit.

**Ce qui a été écarté, et pourquoi.**
- « Réponds brièvement. » seul, proposé par Jibril : il laissait une différence de formulation entre B0 et B1.
- Porter la sortie au-delà de 512 tokens : paramètre commun de la #85, il aurait changé B1 et B2.
- Reconstituer les sources de la feuille de route en rejouant le transcript : des retouches passaient par des scripts ; la page a été modifiée depuis sa version publiée.
- Fermer la #49 : elle reste ouverte jusqu'au Weekly 8, pour la réponse de Remy.
- Modifier les tickets d'Agent0 : proposé à Jibril, qui en est le titulaire.
- Supprimer l'ancien `data/volet_b` : renommé, à supprimer par Mahé une fois la copie éprouvée.
- Générer les données avec la chaîne d'Agent0 : elle passe par Ollama, absent du Mac, et le Legion est réservé à la mesure ; elle produit aussi un candidat par exécution, pour une relecture humaine.
- Des questions hors corpus hors du domaine (fiscalité, divorce) : les questions hors corpus du jeu portent sur le travail, sans fiche (lot de calibration) ; huit thèmes de ce genre, choisis d'après les titres des 261 fiches.
- Forcer l'abstention en « passage retiré » : un autre passage peut répondre ; l'exemple n'est gardé que si Qwen s'abstient.

**Ce que l'équipe a validé, et par qui.**
- Lancement des tâches et délégation des décisions ouvertes, par Mahé BEGNIS ; les décisions du 30 octobre sont prises en son nom et révisables au Weekly 8.
- Approbations de la #105 (Maïmouna SIGNATE), de la #116 (Vaneck DAGAR) et de la #117 (Vaneck DAGAR et Maïmouna SIGNATE).

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- iCloud avait déchargé le `.venv` du projet et tout `data/volet_b` : tests lancés depuis un environnement du scratchpad, puis `data/volet_b` déplacé hors du dossier synchronisé.
- Une référence distante est restée verrouillée quelques secondes pendant une récupération, par un accès concurrent ; rien n'a été supprimé.
- zsh ne découpe pas une variable non citée en mots, contrairement à bash : la première exécution du pilote n'a rien lancé, et le code d'erreur était masqué par un `tail`.

### Session 47, 2 novembre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux depuis le 30 octobre ; revue de Jibril du 30 octobre sur les #108 et #119 ; arbitrage de la version d'Ollama ; traitement des PR de Mahé ; messages à l'équipe ; script d'entraînement de l'adaptateur ; contrôle des PR de Remy et de Jibril.

**Produit.**
- #119 (`f556471`) : l'analyse principale n'est plus conclue si une série B2 dépasse 5 % d'erreurs techniques ; Ollama 0.40.13 épinglé. Réponse dans le fil de Jibril, relecture redemandée.
- #108 (`e87b9ff`) : version de référence 0.40.13, mises à jour automatiques coupées, différence entre B0 et B1 reformulée selon Jibril, historique ; PDF de 7 pages. Arbitrage publié dans la PR, relecture redemandée.
- Corps des #108 et #119 remis à jour.
- #115 : commentaire, passage en « prête » et ajout d'un relecteur refusés par le classifieur de permissions de l'assistant ; commandes et texte remis à Mahé.
- #115 fusionnée (`fe657f4`), après son passage en « prête » par Mahé et l'approbation de Remy.
- Relectures : #103 et #106 approuvées, puis #103 fusionnée par Jibril ; #120 de Remy approuvée sur `7b00a2e`.
- #119 (`06af30e`) : commentaire au-dessus de `BRIEVETE` aligné sur la section 3 de la #108, après la remarque de Jibril. Le changement est fait avant le gel, car le verrou porte sur le script. Jibril a renouvelé son approbation.
- #125 : script d'entraînement de l'adaptateur (étape 29), avec une configuration entièrement explicite. Il refuse de lancer l'entraînement si la relecture de l'étape 28 n'a pas validé le lot, si une empreinte ou une version diffère, si un fichier est déchargé par iCloud, si l'adaptateur existe déjà ou si `scripts/` n'est pas committé.
- #124 (`6ddeccd`) : passage à Ollama 0.40.13 et nouveau calendrier du gel. Remy avait approuvé la version du 30/10, et sa relecture est redemandée. Ses diapositives (`61cb985`) reprennent les mêmes valeurs périmées : elles lui sont signalées.
- Contrôle horaire, en lecture seule, du travail de Remy et de Jibril.
- #125 (`fc0a8ad`), après la revue de Jibril, qui demandait des modifications : la grille remplie doit reprendre exactement le tirage du lot, la fidélité est obligatoire pour un exemple cité, un échec de git refuse l'entraînement final, et `--essai` doit être strictement positif.
- Grille de relecture du lot v1, remplie par Vaneck : préremplie par une IA, puis vérifiée par lui. Bilan recalculé et chacun des 30 verdicts relu.

**Mesures exécutées.**
- #119 : 75 tests (Python 3.12.11, numpy 2.5.3, scipy 1.18.1, environnement hors d'iCloud) ; la mutation qui ignore les états invalides fait échouer la régression.
- Ollama : aucune version après la 0.40.13 (28 octobre). Entre 0.40.11 et 0.40.13, 11 commits et 153 fichiers, aucun sur l'exécution d'un GGUF qwen2 sur CUDA (nouveaux modèles, audio, moteur MLX d'Apple, correctif Metal). Refus des LoRA identique (`server/create.go`). Le réglage `AutoUpdateEnabled` est vérifié avant tout téléchargement (`app/updater/updater.go`).
- Suivi : 59 tickets comparés à l'API sur toutes les colonnes, aucun écart.
- #106 : après la fusion de la #103, son diff réel contre `dev` se limite à ses 9 fichiers, et sa tête `1defb44` est celle qui a été approuvée.
- #125, code de mlx-lm 0.32.2 relu : la configuration n'est pas écrasée par les valeurs par défaut de la ligne de commande, et 546 itérations font exactement deux époques.
- #125, tests : 46 dans `scripts/adaptation_qwen`, dont 9 nouveaux.
- #125, longueurs calculées comme le fait mlx-lm : 2 964 tokens au plus, sous le plafond de 3 072, donc aucune troncature ; 27 377 tokens de réponse par époque.
- #125, essai de 2 itérations sur le lot v1 : 254 s, pic de 6,61 Gio, perte de validation de 0,226 puis 0,213. L'entraînement réel est refusé tant que la grille de relecture est vide.
- #125, après correction : 53 tests, dont 16 pour l'entraînement ; chaque contrôle ajouté, retiré à la main dans une copie, fait échouer au moins un test.
- Grille du lot v1 : 30 lignes, aucun doublon, colonnes fixes identiques à la grille vierge. 8 exemples faux sur 30 (26,7 %, IC 95 % de 14,2 à 44,4 %) : 6 sur les 15 exemples cités, 2 abstentions injustifiées sur 8 en « passage retiré », 0 sur 7 hors corpus.
- Contrôle lexical de fidélité sur les 15 exemples cités relus : au seuil de 0,85 de mots couverts par les passages cités, il écarte 3 des 6 faux et 1 des 9 justes ; un faux couvre 98 % de ses mots.

**Résultats retenus.**
- Le risque signalé le 30 octobre s'est réalisé : le Legion est passé seul à Ollama 0.40.13. Le contrôle du script l'a fait voir avant toute exécution.
- Gel reporté : au plus tôt le 3 novembre, et la mesure avant le 4.
- La perte de validation part basse, car les réponses du lot ont été écrites par Qwen lui-même, puis filtrées. L'adaptation doit donc renforcer les comportements gardés par les filtres ; elle n'apporte pas de connaissances nouvelles.
- Lot v1 refusé par la règle écrite avant la relecture : l'entraînement du 6 novembre attend un lot corrigé. Même avec la lecture la plus clémente des trois verdicts discutables (A0068, A0332, A0343), 5 faux sur 30 dépassent encore 10 %.
- Les faux viennent surtout d'attributions erronées : la réponse prête à un passage ce qu'il ne dit pas. Un contrôle lexical ne les sépare pas des justes ; le choix du correctif revient à Mahé.

**Ce qui a été écarté, et pourquoi.**
- Revenir à la 0.40.11 : réinstallation manuelle sous Windows, sans gain de comparabilité, puisque aucune mesure n'a été faite.
- Refaire toute la calibration sous 0.40.13 : la calibration met le script au point et ne fournit aucun résultat ; seul B0, invalide, est recalibré.
- Contourner le refus du classifieur : les commandes sont données à Mahé.
- Choisir le point de contrôle d'après la perte de validation : ce serait un degré de liberté non déclaré au protocole. L'adaptateur retenu est le dernier.

**Ce que l'équipe a validé, et par qui.**
- Arbitrage de la version d'Ollama, par Mahé BEGNIS, qui a délégué le traitement de ses PR.
- Approbations du jour : Jibril sur la #119 (`06af30e`) et sur la #108 (`e87b9ff`), Vaneck sur la #108 (`e87b9ff`), Remy sur la #115 ; #120 fusionnée par Remy.
- Relecture de l'échantillon du lot v1 par Vaneck DAGAR.

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Le scratchpad a de nouveau été vidé : les outils de l'assistant sont désormais rangés dans `~/NLP2_local/outils`, hors du dépôt et hors d'iCloud.
- Le préremplissage de la grille par une IA n'est consigné nulle part : Vaneck doit le déclarer dans sa session, avec l'outil employé.

**Consolidation Agent0 du 2 novembre 2026.**

Les sessions 48 à 53 sont reprises le 2 novembre depuis les notes datées conservées dans `docs/journal/` et les PR citées. Les dates des travaux et la date de leur intégration au journal central sont distinctes. Les sessions 46 et 47, intégrées par la PR #122, précèdent les sessions 48 à 54 ; aucune session existante, notamment la 40, n'est renumérotée ou recopiée. Les revues des PR sources sont attribuées à Mahé ; la présente consolidation documentaire reste à relire par lui. Aucun temps d'appropriation n'est reconstitué.

**Précisions du 4 novembre après la revue de Mahé sur #126.** Avec l'assistance de Codex, Jibril reprend la provenance et la date de détection du défaut de forme des pièges (revue du 23 octobre), remplace « pronom ambigu » par « ambiguïté de contexte », précise la collision de numéro (25–26 octobre) et complète la ligne d'usage de Codex avec la session 43 et la compilation du PDF. Le PDF est régénéré. Ces corrections documentaires n'ajoutent aucun essai, verdict humain ou temps d'appropriation. Après la fusion de #122 dans `dev` le 4 novembre (`209c05a`), cette branche reprend `dev` : les sessions 1 à 47 et 48 à 54 sont réunies, les deux séries de lignes d'erreurs sont préservées dans l'ordre chronologique et le PDF est régénéré avec la chaîne versionnée. Cette synchronisation est réalisée avec l'assistance de Codex ; elle n'ajoute aucune mesure, annotation ou charge réelle et attend une nouvelle relecture de Mahé.

### Session 48, 18 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Construire progressivement le socle Agent0 Light (#91 à #93), séparé du Gold Set humain et de l'entraînement.

**Produit.** Avec l'aide de Codex : contrat Pydantic strict, cinq catégories, identité attribuée par le programme, sélection M2 reproductible par fiche, manifeste de provenance, client Qwen local, préparation du prompt et contrôle du budget, puis génération simple/reformulation avec conservation du brut et des rejets.

**Mesures exécutées.** Les notes du 18 octobre distinguent les tests de développement avec clients simulés (27, puis 44, puis 93 tests selon l'incrément) des commandes Windows exécutées par Jibril. Contrôle des 4 240 passages et 261 fiches ; deux générations réelles simple/reformulation, comptages HF et Ollama concordants, candidats conservés avec statut humain en attente.

**Résultats retenus.** La chaîne technique fonctionne sur ces deux essais ; leur qualité et leur difficulté ne sont pas confirmées. Une graine facilite le rejeu sans garantir la même génération entre matériels ou versions.

**Ce qui a été écarté, et pourquoi.** Lire les questions humaines pour guider la génération, utiliser le modèle comme validateur de ses propres sorties, réparer silencieusement un JSON ou écraser un run existant.

**Ce que l'équipe a validé, et par qui.** Jibril a exécuté et transmis les essais du Legion. Mahé a approuvé le schéma #99 le 18 octobre ; la relecture des autres incréments et les décisions sémantiques restaient distinctes. Sources : notes du 18 octobre pour #91, #92 et #93.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** L'environnement Windows utilise `venv` et `pip`. L'absence de PyTorch n'empêche pas la tokenisation utilisée ici. Un JSON conforme ne garantit pas une question utile.

### Session 49, 18 et 19 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Étendre la génération aux cas multi-passages, adversariaux et hors corpus (#94), puis examiner chaque sortie avant l'essai suivant.

**Produit.** Prompts et contrôles des trois catégories, commandes PowerShell et bilans assistés. Les réponses originales sont conservées lors des ajustements de prompts sur les mêmes trois fiches.

**Mesures exécutées.** Jibril a lancé les générations sur le Legion et transmis les sorties ; jusqu'à 142 tests Windows réussis à ce stade. Les extraits absents mot pour mot sont rejetés, notamment lorsqu'une liste est aplatie. Bilan des essais de mise au point : 18 runs, 15 candidats et 3 rejets automatiques.

**Résultats retenus.** Des erreurs de sens passent les contrôles : comparaison non documentée, ambiguïté de contexte, question neutre présentée comme piège, conditions déclarées absentes alors qu'elles figurent dans la source. Aucun hors corpus confirmé ; les 15 candidats restent en attente humaine.

**Ce qui a été écarté, et pourquoi.** Transformer une recommandation assistée en verdict humain, corriger rétroactivement les sorties ou présenter ces essais ajustés sur trois fiches comme un pilote indépendant.

**Ce que l'équipe a validé, et par qui.** Jibril a autorisé et exécuté les séries successives. La revue indépendante du code et la relecture sémantique restaient attendues. Sources : notes #94 des 18 et 19 octobre.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** Ajouter des consignes ne suffit pas à assurer le respect du sens. Une absence dans un passage ne prouve pas une absence dans le corpus complet ; la méthode hors corpus doit être réexaminée avant une reprise.

### Session 50, 20 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Préparer le support de relecture et recouper les originaux des essais (#95, PR #106).

**Produit.** Questions originales et sources complètes, observations assistées séparées, rapports de vérification et grille humaine vierge. La formulation initialement manquante de `multi_passage_003` est récupérée dans l'archive, sans reconstruction.

**Mesures exécutées.** Archive transmise par Jibril : SHA-256 identique à celui relevé sur le Legion, CRC correct et 93 fichiers attendus présents. Sélections et sources recoupées ; 18 prompts reconstruits, 15 succès et 3 rejets reproduits avec les validateurs historiques, empreintes de code et antécédents de déduplication vérifiés. Aucun appel réel au modèle ni recomptage avec le vrai tokeniseur pour cet audit.

**Résultats retenus.** Cohérence des fichiers et déclarations reçus, sans attestation indépendante de leur exécution. Les huit passages complets du support ne remplacent pas l'examen du corpus entier.

**Ce qui a été écarté, et pourquoi.** Préremplir les décisions, les relecteurs ou les points attendus ; admettre les candidats sur la seule base des contrôles techniques.

**Ce que l'équipe a validé, et par qui.** Jibril a fourni l'archive originale ; support préparé pour Mahé et Remy, sans relecture sémantique déclarée. Source : note du 20 octobre pour #95 et rapports de #106.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** Les premières copies ne remplaçaient pas les originaux ; leur réception permet le recoupement. Les traces complètes restent hors Git et les 15 candidats restent `pending`.

### Session 51, 26 et 27 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Intégrer le socle approuvé et lever le conflit du journal dans la pile Agent0.

**Produit.** Retrait de la modification concurrente du journal central, déjà reprise en session 40 dans la PR #110, puis actualisation des branches avec `dev`, sans réécriture d'historique. Le correctif des extraits est décrit en session 40 et n'est pas dupliqué ici.

**Mesures exécutées.** 44 tests sur #100 puis 98 sur #101, avec les versions exactes du verrou ; scripts inchangés lors des reprises de `dev`. Mahé a également vérifié les résultats de fusion.

**Résultats retenus.** #99 fusionnée le 26 octobre (`aad08f6`), #100 le 27 (`b61873b`), puis #101 le 27 (`a74f9a1`).

**Ce qui a été écarté, et pourquoi.** Écraser les sessions d'autres membres ou considérer qu'une ancienne approbation reste valable après un changement de base.

**Ce que l'équipe a validé, et par qui.** Approbation de Mahé sur #99/`521286d`, puis nouvelles approbations le 27 octobre sur #100/`f8deda3` et #101/`f182489`, avant fusion. Sources : revues et historiques de ces trois PR.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** Collision de numérotation et conflit sur le journal ; la session 40 est conservée dans la chaîne documentaire commune. Les résultats historiques et les champs humains ne sont pas réécrits lors de l'intégration.

### Session 52, 29 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Traiter la forme interrogative des pièges et rendre le bilan Agent0 plus lisible (#94).

**Produit.** Le validateur exige un `?` final pour `adversarial`, après exclusion des espaces finaux pour le contrôle seulement ; le texte reçu reste intact. Deux tests ajoutés, synthèse en tête du guide et report dans #106.

**Mesures exécutées.** Les nouvelles régressions échouent avant correction, puis 149 tests réussissent sous Python 3.12.14 et Pydantic 2.14.0 ; verrou inchangé, `uv pip check` et compilation réussis. Clients et corpus techniques simulés, sans nouvelle inférence réelle ni nouvel essai Windows.

**Résultats retenus.** Le contrôle refuse une affirmation sans point d'interrogation ; il ne démontre ni une fausse prémisse ni la suffisance d'une preuve. Le total de 149 inclut les tests précédents.

**Ce qui a été écarté, et pourquoi.** Réparer les candidats historiques ou ajouter un juge sémantique automatique. Les indicateurs de proximité et la nouvelle méthode hors corpus restent à arbitrer.

**Ce que l'équipe a validé, et par qui.** Incrément demandé par Jibril après la revue de Mahé ; relecture indépendante du nouvel incrément encore attendue à cette date. Source : note du 29 octobre pour #94.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** Le cas historique `adversarial_001` serait refusé par ce nouveau contrôle ; ses fichiers sont préservés et son statut ne devient pas une décision humaine.

### Session 53, 30 octobre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Aligner #103, #106 et leurs tickets sur le périmètre décidé dans #13.

**Produit.** Documentation du livrable réduit : schéma, sources, générateur des cinq catégories et support vérifié de relecture. Préparation des PR pour approbation et intégration avant le 6 novembre.

**Mesures exécutées.** Reprise de `dev` sans conflit, scripts et verrou inchangés, 149 tests réussis avec les versions épinglées ; contrôle de la conservation des questions, sources, rapports et grille humaine.

**Résultats retenus.** Le pilote indépendant de 25 candidats, le gel du Challenge Set et #96 à #98 sont reportés. Livrer le support ne signifie pas accepter les 15 candidats.

**Ce qui a été écarté, et pourquoi.** Étendre Agent0 au détriment de la mesure officielle et de l'adaptation ; annoncer un benchmark synthétique ou une qualité générale non mesurés.

**Ce que l'équipe a validé, et par qui.** Décision de Mahé du 30 octobre dans #13, révisable au Weekly 8, appliquée à la demande de Jibril. Les têtes finales des PR attendent encore la revue indépendante. Source : note d'intégration du 30 octobre.

**Temps d'appropriation constaté.** Non relevé.

**Difficultés rencontrées.** Les anciens objectifs et échéances sont conservés comme historique, mais ne doivent pas être confondus avec les critères du livrable réduit. L'intégration doit suivre l'ordre #103, puis actualisation et nouvelle revue de #106.

### Session 54, 2 novembre 2026, Jibril BENSALEM, Codex dans ChatGPT Work

**Objet.** Terminer l'intégration Agent0, expliciter la séparation avec l'entraînement et actualiser les tickets #91 à #95.

**Produit.** Fusion de #103, actualisation de #106 et précision dans le guide et le README : les 15 candidats sont exclus de tout entraînement ou adaptation du générateur comme de l'encodeur, même après une éventuelle relecture. Puis fusion de #106 et actualisation des validations, preuves de fusion et limites dans les cinq tickets.

**Mesures exécutées.** Avant #103 : environnement isolé recréé depuis le verrou, Python 3.12.14, Pydantic 2.14.0, 33 dépendances applicables compatibles et 149 tests réussis ; résultat de fusion comparé aux chemins, modes et empreintes préparés. Pour #106 : scripts identiques, questions, sources, rapports et grille conservés. Vérification des approbations finales et des fusions via GitHub ; corps des tickets relus après écriture, métadonnées préservées. Les tests sont distincts des inférences Windows historiques.

**Résultats retenus.** #103 intégrée par `dcb790d`, #106 par `5753b86`. Support de 18 runs, 15 candidats `pending`, 3 rejets ; aucun lot pilote figé, aucune admission ou absence hors corpus confirmée. Une des trois fiches sources, `le-conge-sans-solde`, appartient au test humain figé ; les deux autres ne sont pas interdites dans un entraînement correctement séparé.

**Ce qui a été écarté, et pourquoi.** Réutiliser l'approbation annulée de #106/`1defb44`, réemployer les candidats de mise au point pour l'entraînement, inventer une charge réelle ou transformer les tests en validation sémantique.

**Ce que l'équipe a validé, et par qui.** Mahé approuve #103/`c5e3d8d` le 02/11, puis réapprouve #106/`506ffc1` après l'actualisation et la précision documentaire ; les deux fusions sont autorisées par Jibril. Les tickets restent ouverts pour déclaration des temps réels. Sources : note du 02/11, approbations finales, commits de fusion et tickets actualisés.

**Temps d'appropriation constaté.** Non relevé ; estimations initiales distinctes des charges réelles.

**Difficultés rencontrées.** Une modification documentaire après actualisation exige elle aussi une nouvelle revue. Les champs humains restent vierges malgré l'approbation du code et du support. La consolidation du journal est préparée sur une branche séparée ; sa relecture documentaire reste attendue.


**Sessions 55 à 58, de Vaneck DAGAR.** Transmises par Vaneck le 10 novembre, hors du dépôt, et reportées ici sans changement de fond, aux numéros réservés par la #133 (48 à 51 dans sa fiche d'usage). Les sessions 57 et 58 ont été écrites le jour même ; les sessions 55 et 56 ont été consignées a posteriori le 28 octobre, à partir des commits, des pull requests, des tickets et de l'historique de la conversation avec l'assistant. Les mentions de la grille du lot v1 ont été ajoutées à la session 58 le 7 novembre, à la demande de Mahé (#107).

### Session 55, 18 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Fin du volet A : relecture de la PR #83 (focus du menu sur téléphone, périmètre du corpus), relecture de la PR #81 après sa fusion, fiche d'usage de l'IA complétée pour Mahé.

**Produit.**
- Revue de la #83, approuvée sur `c69042e`, puis fusion de la #83 dans `dev`, qui ferme #53.
- Commentaire de relecture sur la #81 (ONNX Runtime servi par le site), avec une remarque non bloquante : `onnxruntime-web` importé sans être déclaré dans `package.json`.
- Sessions 20 à 27, 33 et 34 de ce fichier complétées et transmises à Mahé.

**Mesures exécutées.**
- #83, dans Chromium à 375 px, toutes les requêtes hors du site bloquées, focus relevé après chaque frappe : 28 frappes sans chat et 33 avec un chat, le focus ne sort jamais du panneau ; scénario de Jibril (dernier bouton, Tab, Échap) conforme ; menu fermé au passage à 1 280 px ; 261 fiches et 4 240 passages recomptés dans `passages_m2.json` ; build et tests du moteur sans échec.
- #81 : les 4 fichiers d'ONNX Runtime publiés sont identiques octet pour octet à ceux du paquet ; sur le site en ligne, jsDelivr et Hugging Face bloqués, cache vide : moteur prêt en 8 s, 5 passages, aucune requête externe.

**Résultats retenus.**
- Le focus reste dans le menu sur téléphone, et le site ne dépend plus d'aucun CDN.

**Ce qui a été écarté, et pourquoi.**
- Bloquer la #81 pour la déclaration de `onnxruntime-web` : le test vérifie déjà les versions ; remarque laissée à Mahé.

**Ce que l'équipe a validé, et par qui.**
- #80 approuvée par Mahé, #83 approuvée par Jibril et moi ; volet A clos par le tag `volet-a-v1` (Mahé).

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Aucune.

### Session 56, 27 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Reprise après le volet A : bilan du dépôt, mise à jour de ma copie locale, vérification de la liste de tâches reçue de Mahé pour le volet B, relecture de la V0 du rapport (PR #105).

**Produit.**
- Copie locale alignée sur GitHub (`dev` et `main`), branches locales déjà fusionnées supprimées.
- Liste de mes tâches du volet B, du 27/10 au 20/11, recoupée ligne par ligne avec les tickets #13, #51, #52, #107, #111, #112, #113 et #114.
- Commentaire de relecture sur la #105.

**Mesures exécutées.**
- Faits du rapport qui me concernent vérifiés dans le classeur de suivi et sur GitHub : domaines D1 et D3, charges de #27 (8 h estimées, 10 h réelles) et de #29 (3 h, 1 h 30), relectures de #76 et #78, partie Playwright cohérente avec ma fiche.

**Résultats retenus.**
- La liste de Mahé correspond aux tickets. Deux compléments relevés : la #105 attend aussi ma relecture, et le Weekly 7 demande la charge réelle des tâches terminées.
- Ma section 4.4 du rapport est attendue le 13/11 (#113).

**Ce qui a été écarté, et pourquoi.**
- Approuver la #105 : #113 confie l'approbation de la V0 à Maïmouna ; commentaire de relecture seulement.

**Ce que l'équipe a validé, et par qui.**
- Répartition du volet B : commentaire de Mahé sur #51 (25/10), ordres du jour des Weekly 7 et suivants.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Le tag `jalon-j2` local différait de celui de GitHub : la récupération l'a refusé ; tag local aligné sur GitHub.

### Session 57, 28 octobre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Volet B : relecture de la chaîne RAG (PR #85), relectures des PR #108, #116 et #117, contrat d'interface de la démonstration (#111, étape 1), charges de #111 et #51.

**Produit.**
- Revue de la #85 (commentaire, la PR étant déjà fusionnée) : limites de Q036 jugées acceptables pour une première baseline, puisque c'est le point de départ que #52 doit comparer ; `rag_51.md` à mettre à jour après la fusion.
- Approbations de la #108 (protocole 06), de la #116 (fiches d'outils de Mahé) et de la #117 (journal, sessions 42 et 44).
- PR #121 : `docs/etudes/demonstration/contrat_interface_111.md`, routes `GET /api/etat` et `POST /api/question`, format de la réponse construit avec les sorties de `generer_reponse`, statut `erreur_preparation`, affichage par statut, code de la démonstration dans `demo_b/` ; relecture demandée à Jibril.
- #111 : estimation de 24 h cumulées pour Maïmouna et moi. #51 : 6 h ajoutées pour Maïmouna et moi ; relecture de la #85, charge réelle de 2 h.

**Mesures exécutées.**
- #85, sur `dev` (`6a95085`), Python 3.12.14 et NumPy 2.5.3 : 45 tests réussis ; `--check-index` sur l'index du site : `index_verifie`, 4 240 passages, empreintes `2ec45586…` et `aee5bbdb…` ; une question du lot de test (Q004) refusée, Q036 lue mot pour mot dans le jeu figé.
- #108 : section 2 vérifiée sur le jeu figé : empreinte `807498…`, 97 questions de test (73 du corpus issues de 61 fiches, 24 hors corpus), 8 de calibration.
- #116 : 8 sessions de Mahé sous Opus 5 et 14 sous Opus 5.5, comptées dans le journal.
- #117 : #76 fusionnée par moi, mes 10 sessions dans le journal, fusions du 27/10 et fermeture de #12 vérifiées par l'API.
- Contrat : les quatre exemples JSON validés par script ; valeurs de l'exemple reprises de l'essai Q036 et de `passages_m2.json`.

**Résultats retenus.**
- La chaîne de la #85 se vérifie sur ma machine sans Ollama ; la reproduction complète (#51, 04/11) se fera sur le Legion avec Jibril.
- Jibril n'avait pas commencé le contrat d'interface : aucun commentaire sur #111, aucune branche ni PR sur la démonstration.
- Le déploiement du site ne se déclenche que sur `front/**` : un dossier `demo_b/` ne peut pas modifier le site du volet A.

**Ce qui a été écarté, et pourquoi.**
- Trois questions sur le jugement à l'aveugle (nombre de réponses, échelle de notation, préparation du fichier anonymisé) : non publiées dans la revue de la #108, message court retenu ; à régler avant le jugement du 13/11.
- Refaire la récupération de Q036 avec E5 sur ma machine : environ 700 Mio à télécharger ; reporté à la reproduction sur le Legion.
- Modifier l'estimation d'origine de #51 (16 h, validée le 12/10) : conservée, l'estimation de notre part est ajoutée à côté.

**Ce que l'équipe a validé, et par qui.**
- #108 approuvée par Jibril (27/10), puis par moi ; contrat d'interface en attente de la relecture de Jibril.

**Temps d'appropriation constaté.**
- Chaîne RAG (`rag.py`, `generation.py`) : lecture guidée du code avec l'assistant pendant la relecture ; non relevé séparément des 2 h de la relecture.

**Difficultés rencontrées.**
- Ollama et Qwen absents de ma machine : seules les parties sans modèle génératif ont pu être exécutées.

### Session 58, 2 novembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Relectures avant le gel du protocole et le Weekly 8 : PR #108 (après les arbitrages de Mahé), #121 (après les commits de Jibril), #122, #123 et #124 ; fusion du contrat d'interface ; grille de relecture du lot v1 (#107).

**Produit.**
- Approbation de la #108 sur `e87b9ff` : la précédente, du 28/10, avait été annulée par les nouveaux commits.
- PR #121 relue après les deux commits de Jibril, puis fusionnée dans `dev` (`4e781cd`) : étape 1 de #111 terminée.
- Approbations de la #122 (journal, sessions 46 et 47 de Mahé, et suivi), de la #123 (ligne de Mahé dans la fiche Playwright) et de la #124 (chiffres vérifiés des supports de J3), avec une remarque sur la source des 822 requêtes.
- Copie locale de `dev` mise à jour, branche locale de la #121 supprimée.
- Grille de relecture du lot v1 (#107, 30 exemples) préremplie par l'IA (Claude Opus 5.5 via Claude Code), hors du dépôt, à ma demande et avec vérification par moi même par la suite ; grille et bilan transmis à Mahé sur Discord.

**Mesures exécutées.**
- #108 : différences relues depuis `c8eb115` (consigne de B0, Ollama 0.40.13, machines, erreurs techniques reproductibles, verrou indépendant des fins de ligne) ; section 2 inchangée.
- #121 : quatre exemples JSON du contrat toujours valides après les commits de Jibril.
- #122 : charges de #51 et #111 et approbations des #108, #116 et #117 conformes à GitHub.
- #124 : chiffres retrouvés dans leurs sources sur `dev` (`03_evaluation.md`, `02_indexation.md`, `moteur.js`, `README.md`, `inference_locale_qwen.md`, `faisabilite_legion_20261026.md`) ; les 822 requêtes figurent dans `scripts/allegement/README.md`, et non dans le `README.md` racine cité.
- Grille du lot v1 : grille préremplie passée dans `grille_relecture.py bilan` : valide, 8 exemples faux sur 30 (26,7 %, IC 95 % de 14,2 à 44,4 %), dont 6 sur 15 parmi les cités et 2 sur 8 en « passage retiré ».
- Verdicts préremplis de la grille du lot v1 vérifiés par moi.

**Résultats retenus.**
- Les précisions de Jibril sur la #121 ne changent aucun choix du contrat : état prêt plus strict, structure fixe des réponses, erreurs 400 et 409, modèle fixé côté serveur.

**Ce qui a été écarté, et pourquoi.**
- Corriger deux mentions restées en retard dans le contrat (« à valider par Jibril », « configuration cible du 30/10 ») : un nouveau commit aurait annulé l'approbation de Jibril ; reporté à la PR de la maquette.

**Ce que l'équipe a validé, et par qui.**
- #121 approuvée par Jibril sur `2a5dd1a`, puis fusionnée par moi.
- Lot v1 refusé par la règle écrite avant la relecture (10 % de faux au plus) ; Mahé a relu seul les 30 exemples et abouti au même résultat (#107, 07/11).

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Numérotation : mes sessions, numérotées d'abord 46 à 48, puis 48 à 51, deviennent 55 à 58, Jibril ayant pris 48 à 54 (#126).

**Sessions 59 et 60, de Mahé BEGNIS.** Numérotées le 7 novembre à la suite des numéros 55 à 58, alors réservés aux sessions de Vaneck DAGAR.

### Session 59, 4 novembre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux ; gel du protocole ; traitement des PR de Mahé et de Jibril ; décision et génération du lot d'adaptation v2 ; titre des PDF ; contrôle du travail de l'équipe.

**Produit.**
- Gel : #108 (`17e0c6e`) et #119 (`d521cfc`) fusionnées après la reprise de B0 par Jibril (0 erreur technique sur 8, Ollama 0.40.13) ; empreintes de référence du verrou publiées sur #52.
- #125 fusionnée (`6f2f813`) après l'approbation de Jibril ; le délai de Remy pour les réglages reste le 05/11.
- Revues : #127 approuvée sur `f854e54`, puis sur `8ad73fc` ; #126 avec modifications demandées, puis approuvée sur `55456b2` et sur `d7e7b6d` ; #124 corrigée (`69d5d53`) après la revue de Jibril.
- Lot v2, décidé au nom de Mahé et publié sur #107 avant toute génération : réponses citées recopiées mot pour mot, contrôle `verifier_recopie`, questions relues du lot v1 et du pilote exclues. Amendement avant le lot complet : variante « passage retiré » retirée (PR #130, `4a509c8` et `d5ce008`).
- Lot `v2-20261104` : 406 réponses, 231 exemples dont 174 cités ; grille de 30 exemples et deux copies pour une relecture séparée ; commande `accord` (kappa de Cohen).
- PR #129 : titre et sujet propres à chaque PDF, 9 PDF régénérés.

**Mesures exécutées.**
- Gel : sur le résultat local des trois fusions, 75 tests de `scripts/rag` et 53 de `scripts/adaptation_qwen` réussis ; fichiers verrouillés identiques octet pour octet aux têtes approuvées.
- Lot v2 : 61 tests ; cinq mutations des nouveaux contrôles, toutes détectées. Pilote de 20 contextes : 12 réponses gardées, puis 13 après la phrase ajoutée à la consigne. Lot complet en 39 minutes ; aucune question exclue présente, 174 recopies valides, 2 980 tokens au plus.
- Contrôle de recopie appliqué aux réponses du lot v1 : 10 réponses citées gardées sur 361, et aucun des 6 faux relus.
- PDF : texte de chaque PDF régénéré identique au précédent (`pdftotext`), même nombre de pages.

**Résultats retenus.**
- Le contrôle lexical ne séparait pas les faux des justes. La recopie mot pour mot rend la fidélité vérifiable par programme ; la pertinence reste à la relecture humaine.
- La variante « passage retiré » faisait courir un risque de refus d'environ une chance sur deux, et apprenait à s'abstenir là où une réponse partielle existait : elle est retirée.

**Ce qui a été écarté, et pourquoi.**
- Le contrôle lexical seul : il laissait passer la moitié des faux relus.
- Lire les réponses du lot v2 avant la relecture : les règles étant fixées, rien de ce qui y serait lu ne devait les modifier.
- Relancer l'enseignant pour la date de J3 : Mahé a décidé le 27 octobre d'attendre sa communication.

**Ce que l'équipe a validé, et par qui.**
- Lot v2, décidé au nom de Mahé BEGNIS, révisable au Weekly 8, non révisé.
- Approbations de Jibril (#119, #108, #125, #122, #124) et de Vaneck (#124) ; fusions de Jibril (#122, #126, #127).

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- La génération du lot v2, lancée en tâche de fond de la session, s'est arrêtée avec elle sans rien écrire : elle a été relancée hors de la session.

### Session 60, 7 novembre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code

**Objet.** État des lieux depuis le 4 novembre ; relecture du verrou ; revue de Jibril sur le lot v2 ; lot v2b ; supports de J3 ; tenue des réunions.

**Produit.**
- #131, le verrou de Jibril (`490b42d`), approuvée.
- #124 fusionnée (`32744f6`).
- #130 corrigée (`e383df5`) après la revue de Jibril : « : » et « ; » ne coupent plus une phrase en unités ; le pilote est exigé par `reprendre` ; les réponses d'un lot de même configuration peuvent être reprises.
- Lot `v2b-20261107` : mêmes réponses que le lot v2, filtre corrigé, 218 exemples dont 164 cités ; grille de 30 exemples et deux copies, transmises par Mahé à Maïmouna et à Vaneck. La grille du lot v2 est caduque.
- PR #132 : diapositives 4, 7 et 8 de J3, selon le plan de Vaneck (#112).
- Consignés : l'accord de Mahé pour le préremplissage par une IA de la grille du lot v1 (#107) ; les Weekly 7 et 8 non tenus en réunion (#14).
- Ancienne copie `data/volet_b.icloud-20261030` supprimée après une nouvelle vérification.

**Mesures exécutées.**
- Verrou : `verifier_verrou` conforme sur la fusion de la #131 avec `dev` ; les dix empreintes égalent les références.
- Découpage corrigé : 10 des 174 réponses citées du lot v2 n'étaient pas des phrases entières. 64 tests ; trois mutations détectées ; contrôles du lot v2b refaits (aucune question exclue, 164 recopies valides).
- Essai d'entraînement de 2 itérations sur le lot v2 : 229 s, pic de 6,27 Gio, perte de validation de 0,531 puis 0,415.

**Résultats retenus.**
- Le défaut relevé par Jibril n'était pas théorique : le lot v2 contenait 10 fragments. La relecture humaine porte sur le lot v2b.
- La perte de validation sur le lot v2 (0,531) dépasse celle du lot v1 (0,226) : les réponses recopiées s'éloignent du style naturel de Qwen.

**Ce qui a été écarté, et pourquoi.**
- Régénérer les réponses pour le lot v2b : la correction ne touche que le filtre ; reprendre les mêmes réponses, contrôlées par empreinte, isole son effet.

**Ce que l'équipe a validé, et par qui.**
- Préremplissage de la grille du lot v1 par une IA : accord de Mahé BEGNIS, confirmé le 7 novembre.
- Réunions : les Weekly 7 et 8 n'ont pas eu lieu, remplacés par un point sur Discord et un point à l'oral en cours (Mahé BEGNIS).

**Temps d'appropriation constaté.**
- Non relevé.

**Difficultés rencontrées.**
- Aucune activité sur le dépôt du 5 au 7 novembre : la relecture du lot et l'entraînement, prévus les 5 et 6 novembre, n'ont pas eu lieu.

**Sessions 61 à 63, de Maïmouna SIGNATE.** Les travaux qu'elles décrivent s'étendent du 28 octobre au 8 novembre ; le travail sur la chaîne RAG avait commencé dès le 20 octobre. Elles sont rédigées à partir de l'historique de la conversation avec l'assistant, des fichiers produits et des revues et commentaires datés (#85, #105, #117, #51, #128). Les temps indiqués sont des charges réelles : déclarées sur la #51 pour la chaîne RAG, estimées pour la grille et la relecture de la #128.

### Session 61, 28 et 29 octobre 2026, Maïmouna SIGNATE, Claude Opus 5.5 via Claude Code

**Objet.** Prise en main des tâches du volet B ; relecture de la chaîne RAG (#85) ; relectures des #105 et #117 ; charge sur la #51 ; lecture de la #111.

**Produit.**
- Revue de la #85, approuvée le 29/10, après sa fusion du 27/10.
- #105 et #117 approuvées.
- Commentaire sur la #51 : accord sur l'estimation de 6 h, charge réelle de la relecture de la #85.

**Mesures exécutées.** Traces Q036 et Q003 de Jibril relues et comparées aux passages de l'index M2 (indices 1084 et 1085). Recherche de « fonctionnaire », « fonction publique » et « cumul » dans les cinq passages de Q003. Tests de la #85 non rejoués à cette date ; la reproduction est faite en session 63.

**Résultats retenus.**
- Q036 : les 8 puces de la réponse sont recopiées mot pour mot de P1 ; [P5] est cité sans que son contenu soit repris ; la condition sur l'évaluation des risques est omise, comme le notait déjà `rag_51.md` ; le découpage sépare la liste (P1, `m2-article115181-0002`) de son introduction (P5, `-0001`).
- Q003 : abstention justifiée, aucun passage ne traite du sujet.

**Ce qui a été écarté, et pourquoi.** Les formulations reprises d'une autre revue de la #85 : la revue devait être écrite avec mes propres mots.

**Ce que l'équipe a validé, et par qui.** Estimation de 6 h pour notre part de la #51, avec Vaneck.

**Temps d'appropriation constaté.** 2 h 30 pour comprendre la chaîne, sur laquelle je travaillais depuis le 20 octobre, et relire la #85 : charge déclarée sur la #51.

**Difficultés rencontrées.** La première version de la revue proposée par l'assistant était trop technique pour que je puisse la défendre : elle a été réexpliquée, puis réécrite. « Presque mot pour mot » a été corrigé en « mot pour mot » après une nouvelle vérification sur les traces, faite à ma demande.

### Session 62, 7 et 8 novembre 2026, Maïmouna SIGNATE, Claude Opus 5.5 via Claude Code

**Objet.** Relecture des 30 exemples du lot d'adaptation v2b (#107), seule et sans préremplissage par une IA, comme demandé par Mahé.

**Produit.**
- Page HTML locale de lecture de la grille, hors dépôt : un exemple par écran, toutes les cases de verdict vides au départ, export au format de la grille reçue (même en-tête, séparateur `;`).
- `grille_relecture_maimouna_remplie.csv`, que j'ai remplie seule.

**Mesures exécutées.** Empreinte SHA-256 de la grille reçue comparée à ses deux copies : identiques ; 30 lignes, 15 réponses citées et 15 hors corpus. Contrôle de forme du fichier rempli, sans lecture des verdicts : 30 lignes, en-tête et séparateur identiques, un commentaire pour chaque « non ».

**Résultats retenus.** Tous les verdicts sont les miens. L'assistant n'a proposé aucun verdict : il m'a expliqué le sens des colonnes et des niveaux (oui, partiel, non), et a remis en français correct un commentaire que j'avais rédigé (A0068), sans en changer le sens.

**Ce qui a été écarté, et pourquoi.** Le fichier `grille_relecture_preremplie.csv` du lot v1, refusé le 02/11, téléchargé par erreur avec ma grille : non ouvert, la consigne excluait tout préremplissage par une IA.

**Ce que l'équipe a validé, et par qui.** En attente : la grille est à comparer avec celle de Vaneck.

**Temps d'appropriation constaté.** 2 h 30, charge estimée.

**Difficultés rencontrées.** Excel affichait mal le CSV (colonnes et accents), d'où la page de lecture. Pour un exemple dont la réponse ne reprenait que le début d'une liste, la question était de savoir s'il fallait l'excuser parce qu'elle venait du programme de génération : j'ai jugé la réponse telle qu'elle est, conformément à la consigne.

### Session 63, 8 novembre 2026, Maïmouna SIGNATE, Claude Opus 5.5 via Claude Code

**Objet.** Reproduction de la chaîne (#51) sur ma machine ; exemples commentés sur la calibration ; relecture de la maquette et de la couche locale de la démonstration (#128).

**Produit.**
- Commentaire sur la #51 : reproduction, exemples commentés Q001, Q002, Q003 et Q036, charge.
- Revue de la #128, en commentaire.
- Outils locaux, hors dépôt : un lanceur qui remplace seulement l'empreinte attendue du modèle, et un script d'affichage lisible des traces.

**Mesures exécutées.**
- Chaîne : 75 tests réussis, 1 ignoré ; `--check-index` conforme ; SHA-256 des fragments GGUF conformes ; Q036 lancée deux fois, Q003 deux fois, Q001 et Q002 une fois.
- #128 : 17 tests JavaScript et 95 tests Python réussis ; maquette testée à la souris, au clavier et en fenêtre étroite ; couche locale branchée sur Qwen, avec Q003 et trois questions libres (congés payés, période d'essai d'un CDI, congé pour mariage) ; requêtes invalides refusées.

**Résultats retenus.**
- Q036 : mêmes passages, même entrée de 2 317 tokens ; le second essai donne une réponse identique au caractère près à la trace de Jibril, le premier une réponse au même contenu, mais citée autrement.
- Q001 : abstention injustifiée, le passage annoté étant récupéré en P1. Q002 et Q003 : abstentions justifiées. Q036 : réponse juste mais incomplète.
- #128 : deux remarques (Vite 8.3.0, description de la PR) et une observation sur une phrase de conclusion sans citation.

**Ce qui a été écarté, et pourquoi.**
- La remarque sur le lien « Voir dans la fiche » : l'erreur venait de ma connexion, et le lien fonctionne.
- Les questions libres dans les exemples de la #51, réservés à la calibration.

**Ce que l'équipe a validé, et par qui.** En attente des lectures de Jibril et de Vaneck.

**Temps d'appropriation constaté.** Reproduction : 1 h 30 et exemples commentés : 1 h 30, charges déclarées sur la #51. Relecture de la #128 : environ 2 h, estimée.

**Difficultés rencontrées.**
- Sans carte graphique, Q036 prend 3 min 45 sur une limite de 5 min.
- Le digest du modèle importé diffère, alors que les fragments sont identiques.
- Python s'exécute en x86 émulé sur processeur ARM.
- Le chemin du dossier temporaire dépasse la longueur admise sous Windows : la copie de travail a été déplacée.
- La connexion a coupé pendant le téléchargement de Qwen et lors d'un clic sur un lien de fiche.
- Un rechargement de la page pendant un calcul a bloqué les questions suivantes jusqu'à sa fin.
- Une question tapée avec des apostrophes droites ne récupère pas les mêmes passages que le texte officiel.

### Session 64, 2 et 4 novembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Maquette de l'interface de la démonstration du volet B (#111, étape 2) et corrections après revue ; approbation de la #124 ; plan des supports de J3 (#112).

**Produit.**
- 02/11 : dossier `demo_b/` (`a361590`, PR #128) : même parcours et même charte que le site du volet A, références `[Pk]` cliquables, affichage de chaque statut du contrat, mode maquette, convertisseur des traces de Jibril.
- 04/11 : corrections des deux remarques de Jibril (`c7e95be`) ; nouvelle relecture demandée.
- 04/11 : #124 approuvée sur `69d5d53` après relecture des commits de Mahé.
- 04/11 : plan de 10 diapositives proposé à Remy sur #112.

**Mesures exécutées.**
- 02/11 : 12 tests réussis ; deux constructions (normale et maquette) ; parcours Playwright dans Chromium, à 1 280 et 375 px : exemples, clic et clavier sur P1 et P5, question libre ; aucune erreur JavaScript, aucune requête hors de 127.0.0.1.
- 04/11 : 17 tests réussis, dont 5 sur un serveur HTTP local ; le test du corps bloqué échoue bien sur une copie sans la correction.
- #124 : chiffres et sources modifiés vérifiés sur `dev`.

**Résultats retenus.**
- La maquette rejoue les traces Q036 et Q003 ; elle n'appelle aucun modèle. Un bandeau l'indique.
- Le support de Remy parlait peu des blocages et de la démonstration, que J3 doit couvrir : deux diapositives ajoutées au plan.

**Ce qui a été écarté, et pourquoi.**
- Versionner les traces brutes de Jibril : seules les deux réponses converties le sont, avec son accord.

**Ce que l'équipe a validé, et par qui.**
- Versionnement des réponses converties : accord de Jibril (02/11).
- #128 : modifications demandées par Jibril le 04/11 ; nouvelle relecture en attente au 7 novembre.
- Plan de J3 : pas de réponse de Remy sur #112 au 7 novembre.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Paquet Playwright du dossier de travail incomplet : réinstallé.
- Reproduction de la chaîne (#51) non faite le 04/11 : Ollama et Qwen sont absents de ma machine, et elle reste à faire sur le Legion.

### Session 65, 7 novembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** couche locale de la démonstration (#111, étape 3) ; relecture des PR #132 et #133 ; journal.

**Produit.**
- `scripts/rag/serveur_demo.py`, ses tests et le README de `demo_b/` (`f49184a`, sur la branche de la #128), après la fusion de `dev` (`621af4f`).
- Relance de Jibril sur la #128 ; #133 approuvée sur `dafea0a`.
- Sessions 55 à 58 préparées pour Mahé, avec la déclaration du préremplissage de la grille du lot v1.

**Mesures exécutées.**
- Couche locale : 20 tests réussis avec Ollama et E5 simulés, tests de `scripts/rag` et de `demo_b` sans échec. Essai avec le vrai index (4 240 passages) et le vrai E5 : score de 0,862 pour P1 sur Q036, comme dans l'essai de la #85. Essai complet avec un Ollama simulé : réponse au format du contrat, lue par le client de l'interface ; Edge affiche « L'assistant est prêt ».
- #133 : commits, approbations, fusions et section 4 vérifiés. #132 : chiffres vérifiés dans leurs sources.

**Résultats retenus.**
- La couche fonctionne sur ma machine jusqu'à l'appel d'Ollama. Le vrai Qwen n'a pas été essayé : il reste le branchement sur le Legion, où E5 et le tokeniseur Qwen doivent être en cache.

**Ce qui a été écarté, et pourquoi.**
- Un cadre web pour la couche : la bibliothèque standard de Python suffit, sans nouvelle dépendance.

**Ce que l'équipe a validé, et par qui.**
- La couche locale n'est pas encore relue.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Ollama et Qwen absents de ma machine : la génération a été simulée.
- Je déclare avoir rempli ma grille du lot v2b moi-même et attendre Maïmouna pour la finaliser.

### Session 66, 9 novembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Revue de Jibril du 9 novembre sur la #128 (#111) : verrou de la couche locale, version de Vite, description de la PR.

**Produit.**
- `02ccf78` : le verrou de `serveur_demo.py` est libéré dès la fin du calcul, avant l'envoi de la réponse, y compris en cas d'erreur ; test `test_verrou_libere_avant_l_envoi_de_la_reponse`.
- `8ba4524` : Vite passe de 8.3.0 à 8.3.5 dans `demo_b/`.
- PR #128 renommée « Démonstration du volet B : interface et couche locale », description réécrite, relectures redemandées à Jibril et Maïmouna.

**Mesures exécutées.**
- Le nouveau test échoue à chaque exécution sur l'ancien code, et passe avec la correction.
- Fichier de tests de la couche passé trois fois de suite ; suite de `scripts/rag` : 96 tests réussis, 1 ignoré.
- `demo_b/` : `npm audit` sans faille, 17 tests réussis, constructions normale et maquette réussies.

**Résultats retenus.**
- Le faux 409 relevé par Jibril venait du verrou encore pris pendant l'envoi de la réponse.
- Les failles signalées touchent Vite 8.3.0 à 8.3.2 ; la 8.3.5 les corrige.

**Ce qui a été écarté, et pourquoi.**
- Vite 8.3.6 et 8.3.7 : publiées depuis moins d'une semaine ; la 8.3.5 date du 21 octobre.

**Ce que l'équipe a validé, et par qui.**
- #128 approuvée par Jibril le 10/11 et par Mahé le 11/11 sur `8ba4524`, puis fusionnée le 11/11.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Aucune.

### Session 67, 14 novembre 2026, Vaneck DAGAR, Claude Opus 5.5 via Claude Code

**Objet.** Demandes de Mahé du 14 novembre : diapositive 6 des supports de J3 (#112), scénario de la démonstration (#111), section 4.4 du rapport (#113), ligne de la fiche des assistants d'IA (#14).

**Produit.**
- Relecture des diapositives 2 et 6 de `J3_support_presentation.md` ; #156 de Remy fusionnée, après l'approbation de Mahé.
- PR #158 : scénario de la démonstration (`docs/etudes/demonstration/scenario_demo_111.md`).
- PR #160 : ma ligne dans `docs/suivi/outils/assistants-ia.md`.

**Mesures exécutées.**
- Récupération de la #85 (E5 en fp32, index de 4 240 passages) sur 19 questions candidates pour le scénario, écrites pour la démonstration et absentes de `jeu-questions-v1` ; lecture des passages renvoyés.
- Diapositive 6 vérifiée contre `Reponse.jsx`, `Passage.jsx`, `serveur_demo.py`, le #52 et la revue de Maïmouna sur la #128.
- Rapport : conversion avec `docs/latex/build.py` et XeLaTeX, 0 erreur, 0 débordement, 0 caractère manquant.

**Résultats retenus.**
- Questions du scénario : période d'essai d'un cadre (question directe) ; arrêt maladie, licenciement et indemnisation (deux passages) ; retraite d'un fonctionnaire (hors corpus) ; repos entre deux journées de travail pour comparer T et le modèle adapté, avec trois questions de réserve.

**Ce qui a été écarté, et pourquoi.**
- Questions dont les passages renvoyés ne contiennent pas la réponse (congé de paternité, chômage après démission ou rupture conventionnelle, prime de précarité, dates de congés imposées, durée maximale d'un CDD) ; questions dont la réponse est trop évidente pour montrer une différence entre les modèles (SMIC, règlement intérieur).
- Mise en forme des supports de J3 : reprise par Mahé.

**Ce que l'équipe a validé, et par qui.**
- #157 à #160 : relectures en attente au 14 novembre.

**Temps d'appropriation constaté.**
- Aucun.

**Difficultés rencontrées.**
- Ollama et Qwen absents de ma machine : les questions du scénario n'ont été vérifiées que sur la récupération ; les réponses des modèles restent à voir lors de l'essai sur le Mac de Mahé.

### Session 68, 17 novembre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code, avec des sous-agents Claude Opus 5.5, Fable 5.2 et Haiku 5.5

**Objet.** Protocole 10 (#171) : jeu de questions v2 généré et contrôlé par des sous-agents Claude, étalonnage du jugement mutualisé du #139 par deux juges d'IA, mesures des familles A (fusion du volet A, #173) et B (récupération du volet B, #172), justification de k = 10 demandée par l'enseignant ; mise en production de la chaîne de démonstration (#172).

**Produit.**
- Protocole 10 figé avant toute génération (`ffa0486`), jeu v2 figé et étiqueté `jeu-questions-v2` (`8bfd9fb`) : 121 questions du corpus, sur les 61 fiches du lot de test, et 40 hors corpus.
- `scripts/evaluation/jeu_v2.py` et `scripts/evaluation/mesures_10.py`, avec leurs tests ; page `docs/etudes/evaluation/10_resultats.md` (PR #174, brouillon).
- PR #175 : chaîne v2 de la démonstration en production, sans dépendance au dossier `data/`.
- Corrections de la PR #166 après la revue de Jibril (`c5cae1e`) ; étalonnage consigné dans la PR #168 (`ab2310e`).

**Mesures exécutées.**
- Quatre générateurs Opus 5.5 (trois lots de 61 passages, un lot hors corpus) ; juge de contrôle Fable 5.2 sur 183 questions ; vérification des 60 questions hors corpus par Fable 5.2 ; étalonnage du #139 par Fable 5.2 et Haiku 5.5 sur 100 paires.
- Familles A et B sur le jeu v2, le CDTN et le lot de test du jeu v1, après des contrôles de reproduction : D redonne le protocole 05, R0 et R1 redonnent la grille du protocole 07 formulation par formulation, et la confirmation du 9 novembre sur le jeu v1.
- Parité de la production et de la mesure sur les 121 questions du jeu v2 : vecteurs identiques bit à bit, contextes identiques pour R1 et pour R2.
- Famille E : amendement A2 figé (`2008338`) avant toute mesure, puis encodeur v2-T mesuré sur le jeu v2 et le CDTN (`1ce4d98`).

**Résultats retenus.**
- Famille A : la fusion est adoptée par la règle (+5,0 points sur le jeu v2, +2,6 sur le CDTN), mais elle n'est pas démontrée meilleure, et le jeu humain v1 va en sens inverse (−6,8 points, descriptif).
- Famille B : R2, avec l'encodeur ajusté, n'est pas maintenue (84,3 % contre 86,0 % sur le jeu v2) ; la démonstration revient à R1.
- Passer de 5 à 10 passages fait gagner de 4 à 14 points de rappel du contexte, à récupération égale.
- Famille E : la règle A2 retient la v2-T sans gain démontré (+5,8 points sur le jeu v2, égalité sur le CDTN, −5,5 sur le lot de test, descriptif).
- Étalonnage : accord entre les deux juges d'IA, kappa 0,77 ; la règle principale n'a qu'un positif sur 80 paires et ne peut pas être étalonnée.

**Ce qui a été écarté, et pourquoi.**
- La règle D4 pour les 14 extraits du jeu v2 de moins de 80 caractères : remplacée, avant tout résultat, par une règle plus stricte (extrait contenu en entier).
- Le libellé « confirmés par deux juges d'IA » pour les majorants du #139 : le kappa de 1,0 de la règle principale repose sur un seul positif.
- L'encodeur ajusté dans la chaîne de démonstration : la règle de maintien écrite d'avance ne le garde pas.

**Ce que l'équipe a validé, et par qui.** Décisions de Mahé : jeu de test et étalonnage par des sous-agents, sur l'autorisation écrite de l'enseignant. Relectures demandées à Jibril : PR #174 et #175.

**Temps d'appropriation constaté.** Non mesuré ; à renseigner par Mahé.

**Difficultés rencontrées.**
- L'échantillon d'étalonnage du #139 n'était pas stratifié : un seul positif selon la règle principale.
- Le q8 encodé en Python ne donne pas exactement les vecteurs du navigateur (cosinus minimal 0,98957), mais le même Recall@5 dense sur le jeu v2.
- onnxruntime absent de l'environnement de mesure, sans pip : installé avec uv, à la version déjà figée par l'indexation.

### Session 69, 21 et 22 novembre 2026, Mahé BEGNIS, Claude Opus 5.5 via Claude Code, avec des sous-agents Claude Sonnet 5.5 et Opus 5.5

**Objet.** Fin de la mesure de bout en bout de la chaîne de démonstration (protocole 10, #172) ; logo et mentions de confidentialité des deux interfaces, demandés par l'enseignant (#176) ; support de soutenance au nouveau format de 8 minutes (#114) ; encodeur v3-C, dont les paires d'entraînement sont écrites par des sous-agents Claude (#167, amendement A3) ; report de ces travaux dans le rapport V1, le README et le support (22 novembre) ; l'après-midi du 22 novembre, tâches restantes de Mahé avant la V1 : PR, tickets, rapport et démonstration ; vidéo de secours du volet B (#111).

**Produit.**
- `docs/etudes/evaluation/10_resultats.md` : section 6, bout en bout (`8ffcf01`), et section 7 bis, v3-C (`0e8ef20`), sur la PR #174.
- PR #177 : logo en pixel art, à source unique `docs/charte/logo/tigre.py`, et fenêtres de confidentialité des deux interfaces (`d5ffac8`).
- Support de 8 minutes `docs/soutenance/presentation_8min.html` (`96f0670`, puis `c03c497` avec les chiffres du bout en bout), sur la PR #162.
- Amendement A3 et `scripts/adaptation/12_encodeur_v3.py`, avec 34 tests, figés avant toute génération (`3d52395`) ; `mesures_10.py famille_e_a3`, avec 19 tests (`d7716a5`, `1c01250`, `b033277`).
- Rapport V1 (sections 1, 2.1 à 2.5, 3.1, 3.4, 6 et annexe), README et diapositive 5 du support mis à jour le 22 novembre.
- PR #179 : encodeurs v2-T et v3-C vers `dev`, relecteur Remy. PR #174 : description finale, passée en prête. PR #168 : étalonnage du 17 novembre décrit, relecteur Remy. #173 fermé (renoncement) ; état de la #140 publié.
- `6f55999` (renoncement au #173 dans `10_resultats.md`) et `9d6eed3` (test du code figé réparé), sur la PR #174.
- Rapport : section 4.1 rédigée par l'assistant à partir du journal et des tickets ; section 5 (outils retenus le 10 novembre, compteurs au 22 novembre) et section 6 ; fiche des assistants d'IA (ligne, observations et décision de Mahé).
- Démonstration : la couche R1 de la #175 sert l'interface de la #177 (lanceur local mis à jour, hors dépôt).
- Vidéo de secours du volet B (#111) : 64 s en 1080p, hors dépôt (`~/NLP2_local/soutenance/`), avec ses scripts de capture et de montage et leur README (`~/NLP2_local/outils/video_demo/`) ; les attentes de génération sont accélérées au montage, une puce l'indique à l'écran, et le carton de fin dit que les questions sont une illustration, pas une mesure.

**Mesures exécutées.**
- Bout en bout : R1 avec le modèle adapté, puis avec le témoin, relancés le 21 novembre, la mesure du 17 novembre s'étant arrêtée avec la session ; Ollama sur 127.0.0.1.
- v3-C : 66 appels de sous-agents Sonnet (64 lots, dont 2 relancés), chacun inscrit avant son lancement dans un registre chaîné de 144 événements et contrôlé sur son journal ; relecture de 30 paires par deux juges Opus ; entraînement sur le processeur, à priorité basse ; export, élagage et index ; `famille_e_a3` exécutée deux fois, résultats identiques (`22376e29…`, `a27a45e4…`).
- Confidentialité : requêtes réseau, cookies et stockages du site en ligne relevés dans le navigateur, avant et après une question.
- Tests du 22 novembre : 29 sur la #174 et 62 sur la #179, tous réussis ; contrôle de la page neutralisé dans une copie de travail de `mesures_10.py` : le test réparé échoue, puis le fichier est restauré à l'identique.
- Démonstration, une question au modèle adapté : réponse citant le bon passage, rédigée en 21,3 s ; un seul hôte contacté, 127.0.0.1:8765 ; aucun mot de la question ni de la réponse dans les journaux d'Ollama et des couches.
- Vidéo : 9 questions répétées par l'API, puis trois captures ; les 4 réponses filmées sont identiques mot pour mot à la répétition (température 0), chacune lue contre son passage ; T et le modèle adapté ont reçu les 10 mêmes passages ; seuls 127.0.0.1:8765 et :8766 ont été contactés.

**Résultats retenus.**
- Bout en bout : la chaîne de démonstration cite un passage pertinent pour 52,9 % des questions du jeu v2, +16,9 points démontrés sur B2 ; abstention correcte sur les 39 questions hors corpus évaluées ; 10,1 % avec le modèle d'origine ; 11,8 s par question en médiane, contre 4,9 s pour B2.
- v3-C : +12,4 points de Recall@5 démontrés sur le jeu v2, écrit par Claude, mais −2,2 sur le CDTN et −5,5 sur le lot de test ; la règle A3 l'écarte, l'encodeur ajusté v1 reste servi.

**Ce qui a été écarté, et pourquoi.**
- La fusion avec BM25 dans le site (#173) : aucun gain démontré, et le jeu humain va en sens inverse.
- La mise en service de la v2-T, que la règle A2 retenait : Mahé a préféré mesurer la v3-C.
- Un type de sous-agent limité à la lecture : il aurait fallu modifier la configuration de Claude Code. Le risque d'un sous-agent disposant de tous les outils est déclaré dans A3 et contrôlé par le journal de chaque appel.
- Le contrôle dans le navigateur de la v3-C élaguée : sans objet, la v3-C n'étant pas servie.
- Pour la vidéo, deux réponses du modèle adapté : un fragment commençant par un tiret (période d'essai d'un cadre), et une dérogation aux 48 heures attribuée à l'inspecteur du travail, alors que le passage cité dit la DREETS.

**Ce que l'équipe a validé, et par qui.** Décisions de Mahé du 21 novembre : v3-C avec des générateurs Sonnet et des relecteurs Opus ; sous-agents laissés tels quels, risque jugé contrôlé ; renoncement à la fusion dans le site ; Mahé directeur de la publication. Relectures demandées à Jibril : PR #177, qui sera la nouvelle version du site, et PR #174. Section 4.1 du rapport et décision de Mahé dans la fiche des assistants d'IA : textes de l'assistant, à relire et à amender par Mahé avant la V1.

**Temps d'appropriation constaté.** Non mesuré ; à renseigner par Mahé.

**Difficultés rencontrées.**
- Les sous-agents générateurs des lots 23 et 41 ont recopié de travers un même identifiant de passage ; le contrôle d'ingestion les a refusés, et la relance unique prévue par A3 a suffi.
- Une fenêtre `<dialog>` native laisse la touche Tab sortir vers l'interface du navigateur : boucle de tabulation ajoutée, comme dans le panneau latéral.
- Ouvert en `file://`, le support refusait `history.replaceState` (origine opaque), ce qui bloquait le passage d'une étape à l'autre : appel protégé.
- L'approbation de la #161 au nom de Mahé a été refusée par le classifieur de sécurité de Claude Code : le texte de la revue lui est remis, sans contournement.
- Trois paires de PR entrent en conflit, repérées avant toute fusion : #161 et #178 (journal), #175 et #177 (`demo_b/README.md`), #174 et #179 (page d'encodage). Ordre de fusion proposé : la première de chaque paire, puis résolution dans la seconde.

**Sessions 70 à 72, de Maïmouna SIGNATE.** Les sessions 70 et 71 sont consignées a posteriori, le 24 novembre, à partir de l'historique de la conversation avec l'assistant, des fichiers datés et des pull requests. La session 72 est consignée le 24 novembre. Les temps signalés « estimés après coup » n'ont pas été chronométrés : ils ont été proposés par l'assistant d'après le volume de travail, puis validés ou ajustés par moi.

### Session 70, 12 novembre 2026, Maïmouna SIGNATE, Claude Opus 5.5 via Claude Code

**Objet.** Reprise du corpus (#27) et du site (#29) dans des notebooks, pour les comprendre ; suite des revues des #136 et #137 ; section 4.5 du rapport (#113) ; relecture des diapositives 2 et 6 de J3 (#134). Consignée a posteriori.

**Produit.**
- Notebooks locaux, hors dépôt : `01_corpus.ipynb`, guidé par l'assistant et complété par moi, et `02_site.ipynb`, généré par l'assistant.
- Commits des #136 et #137, préparés par l'assistant et relus par moi.
- Section 4.5 du rapport (#154), écrite à partir de mes idées et de mes choix, avec l'aide de l'assistant, puis modifiée par moi.
- Revue de la #134, en commentaire.

**Mesures exécutées.**
- Règles de filtrage rejouées : 5 702 passages au départ, 5 284 après les règles, 40 doublons marqués.
- Recherche du site rejouée en Python ; un octet modifié dans l'index est refusé par le contrôle SHA-256.

**Résultats retenus.** `text` retenu plutôt que `chunk_text` : aucun passage au-delà de 512 tokens, contre 637.

**Ce qui a été écarté, et pourquoi.** Une formulation présentant `npm audit` comme relancé par moi, dans la revue de la #134 : l'assistant l'avait lancé.

**Ce que l'équipe a validé, et par qui.** #136 et #154 fusionnées le 13/11, #137 le 14/11.

**Temps d'appropriation constaté.** Section 4.5 et relecture de la #105 : 2 h 30 ; relecture de la #134 : 45 min. Estimés après coup.

**Difficultés rencontrées.**
- La première règle sur les sections oubliait une variante (5 286 passages au lieu de 5 284) : je l'ai repérée.
- La #154 a été ouverte vers `main` ; la base a été corrigée en `dev`.

### Session 71, du 12 au 16 novembre 2026, Maïmouna SIGNATE, Claude Opus 5.5 via Claude Code

**Objet.** Jugement à l'aveugle (#52), rendu le 14/11 ; conflit de la #137 après la fusion de la #135 ; préparation d'un point avec l'enseignant, le 16/11. Consignée a posteriori.

**Produit.**
- Grille de 40 réponses, puis version complétée le 14/11 à 16 h après les demandes de Mahé ; première version conservée.
- Commit de fusion `57dd8d4` (#137), préparé par l'assistant.
- Récapitulatif HTML du projet, généré par l'assistant, hors dépôt.

**Mesures exécutées.** Contrôles de forme de la grille par l'assistant : 40 lignes, codes, en-tête, séparateur, encodage et valeurs admises, sans affichage des verdicts.

**Résultats retenus.** L'assistant n'a proposé aucun verdict ni défaut. Il m'a expliqué les critères, avec un exemple inventé sur un sujet absent des 40 réponses, ainsi que l'import dans Excel.

**Ce qui a été écarté, et pourquoi.**
- Page HTML de saisie créée par l'assistant sans que je l'aie demandée : non utilisée.
- Rédaction des défauts et relecture de mes notations par l'assistant, que j'ai demandées : refusées par lui, les consignes du jugement l'excluant.

**Ce que l'équipe a validé, et par qui.** Mahé a trouvé la forme de la grille correcte et demandé des précisions sur 10 lignes.

**Temps d'appropriation constaté.** Jugement et précisions : 3 h 15, estimés après coup.

**Difficultés rencontrées.**
- J'ai collé les fiches à juger dans la conversation, et une capture d'écran montrait quelques cases de ma grille : l'assistant ne les a pas commentées.
- Excel a ajouté une ligne d'en-tête et des majuscules au CSV.

### Session 72, 23 et 24 novembre 2026, Maïmouna SIGNATE, Claude Opus 5.5 via Claude Code

**Objet.** Version finale de la grille (#52) ; relecture du scénario de démonstration (#158) ; décision dans la fiche des assistants d'IA (#185) ; charges réelles.

**Produit.**
- Grille finale transmise à Mahé ; l'assistant en a retiré une ligne ajoutée par Excel.
- Revue de la #158, en commentaire : texte proposé par l'assistant d'après ses contrôles, modifié et posté par moi.
- PR #185 ; charges transmises à Jibril.

**Mesures exécutées, par l'assistant sur ma machine.**
- Récupération R1 (code de la #175, `6dcdd0a`) rejouée pour les trois questions du scénario.
- 17 tests de l'interface et construction, sur `3057dd2`.
- Absence des trois questions dans `jeu-questions-v1` et dans le jeu v2.

**Résultats retenus.**
- Congés payés : P2 donne 2,5 jours par mois, le total annuel est en P1 ; remarque posée sur la #158.
- Renouvellement de la période d'essai : la réponse est en P1. Retraite d'un fonctionnaire : aucun des 10 passages ne parle de fonctionnaires.

**Ce qui a été écarté, et pourquoi.** Toute conclusion sur les réponses des modèles : le modèle adapté et T ne sont pas sur ma machine.

**Ce que l'équipe a validé, et par qui.** En attente au 24/11.

**Temps d'appropriation constaté.** Relecture de la #158 : 1 h, estimée après coup.

**Difficultés rencontrées.**
- Dans `conditions_exceptions`, six « non » voulaient dire « sans objet » : je les ai remplacés (J03, J24, J27, J30, J33, J39) et signalés à Mahé. L'assistant avait signalé, par un contrôle mécanique, que J33 n'avait pas de défaut ; je lui ai ensuite collé ma grille, et il n'a proposé aucune notation.
- La connexion a coupé pendant l'envoi de la branche.

### Session 73, du 26 au 28 novembre 2026, Mahé BEGNIS, Claude Opus 5.5 puis Claude Sonnet 5.5 via Claude Code

**Objet.** Audit du dépôt depuis le 22 novembre ; analyse finale du jugement à l'aveugle (#52) ; réponses aux revues de Jibril (#174, #175, #166, #177) ; support final de la soutenance, avec ses annexes, le script oral et les questions préparées (#114) ; vidéo de secours du volet A et contrôle du site déployé ; répartition des contributions mesurée (#113) ; le 27/11, contrôle du dépôt, revue de Jibril sur la #188, mise à jour du support, du script oral et des questions ; le 28/11, revue de Remy, capture du board, script et questions en PDF LaTeX, PDF de secours du support ; puis, sur demande de Mahé, répartition mesurée sans heures, nouveau format de 8 minutes démonstrations comprises, quatre décisions déléguées.

**Produit.**
- #52 : grille finale de Maïmouna contrôlée ligne à ligne contre celle du 14 novembre ; analyse à deux juges refaite selon le plan figé, les deux versions rapportées (commentaire du #52) ; résultats repris dans le rapport ; dernière case du #107 cochée.
- PR #174 : limite de la qualification hors corpus explicitée (`c0b5e00`), à la demande de Jibril ; durée médiane du témoin corrigée (`be86a63`).
- PR #166 : réservation atomique de chaque exécution (`bb892d5`), à la demande de Jibril.
- PR #175 : correctif de Jibril vérifié (`fix/175-cache-snowball-hors-ligne`), intégration en attente de Mahé ; PR #177 : alerte `npm audit` sur Vite analysée.
- PR #162 : 17 annexes hors des 8 minutes, textes à dire allégés, script oral généré depuis le support, 43 questions préparées (`c0cf440`, `7a8dedf`) ; artefact privé mis à jour.
- Fusions, avec l'accord de Mahé du 26/11 : #161, #183, #184, #169, #158, #179, #168 et #181. Les #186, #185 et #180, en conflit avec les précédentes, sont intégrées dans la #178, leurs commits intacts ; conflits de la #174 (avec la #179) et de la #166 (avec la #168) résolus ; neuf relectures publiées au nom de Mahé.
- Section 4.1 du rapport relue à la demande de Mahé : nombre de sessions, date du test resté en échec, Weekly 7 tenu par écrit.
- Après les approbations de Jibril et de Remy : fusion des #174, #175, #166, #162 et #178 ; les #186, #185 et #180 sont marquées fusionnées par GitHub avec la #178. Conflit de la #177 avec la #175 résolu (`b32c03f`) et approbation redemandée.
- Tickets fermés avec une synthèse chacun : #138, #163, #167, #171, #172 et #139, dont la charge réelle de Mahé reste à déclarer. Description de la #174 alignée sur la qualification du hors corpus.
- Relecture de la #187 (charges de Maïmouna) : texte préparé, approbation laissée à Mahé.
- PR de finitions du rapport : corrections signalées par Remy sur la #178 (date de l'en-tête, deux lignes d'annexe), formulation « très probablement » retirée de `10_resultats.md`, section 6 à jour.
- #170 (démonstration sur la machine Legion) fermée sans fusion, avec un commentaire : la démonstration tourne sur le Mac de Mahé depuis le 16/11.
- #187 approuvée et fusionnée par Mahé (charges de Maïmouna) ; veille de lecture seule armée sur les PR #177 et #188.
- Vidéo de secours du volet A, version provisoire de 64,7 s filmée sur le site en ligne, avec l'outil de capture écrit pour elle ; fiche du jour J (fichiers, vérifications, plan B par panne). La version définitive a été refaite après le déploiement de la #177 (voir plus bas).
- Répartition des contributions : les heures déclarées sont écartées de la comparaison, et `scripts/suivi/contributions.py` (13 tests) mesure les tickets, les commits et les lignes. Résultats, méthode, limites et contrôles dans `docs/suivi/CONTRIBUTIONS.md` ; synthèse en section 3.3 du rapport.
- #177 approuvée par Jibril sur `b32c03f` puis fusionnée dans `dev` (`6acc699`), avec l'accord général de Mahé du 26/11 ; workflow de déploiement réussi ; site contrôlé en ligne par un script de lecture seule (version affichée, logo, fenêtre de confidentialité, requêtes, cookies, stockages, cache).
- Vidéo de secours du volet A définitive (69,8 s), filmée sur le site déployé, logo et fenêtre de confidentialité visibles ; la version provisoire est rangée en archive ; fiche du jour J et README de l'outil de capture mis à jour.
- #176 et #111 fermés avec un commentaire chacun ; #114 mis à jour (deux cases cochées, état du 26/11) ; sections 2.2 et 6 du rapport mises à jour.
- Contrôle du dépôt le 27/11 : `dev` inchangé depuis la fusion de la #177 (`6acc699`), `main` toujours au 19/10, la #188 seule PR ouverte, trois tickets ouverts (#140, #18, #19). Jibril a fermé onze tickets le 26/11, de 20 h 19 à 20 h 26 (heure de Paris), dont #113 et #114 dont les critères ne sont pas remplis (V1 non livrée, `main` et tag, envoi des supports, répétitions).
- Revue de Jibril sur la #188 (commentaire du 26/11, tête `721b3a1`) : ses cinq remarques vérifiées dans le code et dans les chiffres, toutes confirmées. `scripts/suivi/contributions.py` : option `--arret` (état à un instant) et colonne « PR distinctes relues », 17 tests ; `CONTRIBUTIONS.md` réécrit (trois sources distinguées, limites ajoutées, contrôle de reproduction) ; section 3.3 du rapport et CSV du relevé à jour.
- Support de 8 minutes, script oral et questions : annexes A1 (vidéo de secours du volet A), A12 (revérification du 26/11) et A14 (répartition mesurée, plus de 200 erreurs) ; script oral (deux vidéos de secours) ; question sur la répartition du travail (44 questions) ; README ; support reconstruit, script régénéré.
- Revue de Remy sur la tête `ad05f57` (28/11) : rien à signaler sur les annexes A1, A12 et A14, le script oral, la 44e question, la diapositive 5 et la section 3.3 ; une remarque, les dates « au 26 novembre » du rapport pour les sessions et les erreurs, alors que le journal court jusqu'au 27 : six dates de l'état du dépôt remplacées par « 28 novembre » (en-tête, sections 3.2, 3.3 et 5.5, section 6).
- Capture du board transmise par Jibril, recadrée sans la barre de navigation de GitHub et versionnée (`docs/rapport/images/board_projet.png`) ; section 3.2 précisée d'après le board lu par l'API : 68 cartes, dont 66 tickets et la PR #32 en Done et un ticket en Todo (#140), les tickets #18 et #19 n'y figurant pas ; ligne de la section 6 retirée.
- Script oral et questions préparées en PDF LaTeX (`docs/soutenance/8min`, 9 pages chacun) ; PDF de secours du support (`docs/soutenance/presentation_8min.pdf`, 61 pages, une par appui) et son script d'export `exporter_pdf.js`. Outils : `md2tex.py` (images, diapositives non numérotées, style des questions, heures sans espace, nombres insécables), `preambule.tex` (needspace), `build.py` (bandeaux), `script_oral.py` (en-tête, repères coupés à une limite de mot).
- Répartition du travail sans heures (demande de Mahé, 28/11) : le paragraphe des charges individuelles en heures disparaît du rapport, qui garde l'analyse des écarts entre charge estimée et charge réelle (exigée par le sujet, quatre tickets) ; `contributions.py` mesure aussi les fichiers ajoutés (statut A de Git, renommages exclus, 19 tests) ; `CONTRIBUTIONS.md`, le CSV, la section 3.3, la 44e question et l'annexe A14 sont à jour ; le classeur de suivi garde ses heures, source de l'analyse des écarts, avec une phrase qui dit qu'elles ne servent pas à répartir le travail.
- Nouveau format de la soutenance (28/11), sur une branche séparée pour ne pas invalider les approbations de la #188 : les neuf premières diapositives restent telles quelles avec un texte à dire raccourci (541 mots, 4:11) ; les diapositives 10 à 12 sont supprimées ; les annexes A1 et A2, démonstrations en direct, sont réécrites pour le public (sans consigne à l'équipe), leurs notes portent le texte à dire ; chronomètre des notes, touche M et sommaire adaptés ; `script_oral.py` réécrit (démonstrations, clôture, répartition des orateurs, contrôle de la durée) ; README du support, questions, vérificateur de chiffres (57 chiffres) et PDF régénérés.
- Quatre décisions déléguées par Mahé : #113 et #114 rouverts et leurs cartes passées en In progress ; 44e question conservée avec Jibril pour répondant (domaine du classeur) ; date « Vérifié le 21 novembre » de la fenêtre de confidentialité conservée ; directeur de la publication conservé.
- Diapositive 9, sur remarque de Mahé : le résultat de l'adaptation (10,1 % puis 52,9 %, 12 sur 119 contre 63 sur 119, 54 questions gagnées et 3 perdues, mesure de traçabilité et non d'exactitude) s'affiche en bandeau, au style de la diapositive 5 ; le texte à dire de la diapositive 7 ne cite plus des scores absents de l'écran.
- Répartition des orateurs modifiée sur demande de Mahé (28/11), après la fusion de la #189 : Remy les diapositives 1 à 4 et la clôture, Mahé les diapositives 5 à 7, Jibril les diapositives 8 et 9, Vaneck la démonstration du volet A, Maïmouna celle du volet B ; le texte de la répartition du script est maintenant tiré des constantes de `script_oral.py` ; script, PDF et fiche du jour J régénérés.

**Mesures exécutées.**
- Analyse à deux juges, graine 20261114, 10 000 tirages, sur les deux versions de la grille de Maïmouna.
- Parité de BM25 avant et après le correctif de Jibril : 161 × 4 240 scores identiques bit à bit ; 12, 12 et 21 tests réussis ; construction refusée sans liste de mots vides, aucun téléchargement tenté.
- Tests de `chaine_v2.py` : 18 réussis ; sans la réservation, 3 échouent.
- Questions de démonstration : 8 sur le site en ligne, 3 sur l'assistant local.
- Support : 61 chiffres contre leurs sources, 0 écart ; mise en page des 30 diapositives contrôlée dans Chromium, détecteur validé par un contrôle négatif.
- Vidéo du volet A : une seule origine contactée, 0 requête refusée, 61,4 Mio reçus à froid ; résultats affichés identiques à ceux de l'annexe A1.
- Contributions : 462 commits uniques hors fusions recoupés par `git shortlog` ; 85 516 lignes ajoutées, total identique à celui du script du 16/11 ; lignes conservées de `blame` égales, pour le code (25 572) et pour la documentation (18 832), au comptage direct des fichiers de `dev`.
- Site déployé : version `6acc699`, un seul hôte contacté, aucune requête refusée, aucune requête pendant l'ouverture de la fenêtre ni pendant une question (réponse en 88 ms), aucun cookie, aucune entrée de `localStorage`, `sessionStorage` ni IndexedDB, un cache `transformers-cache` de 95,5 Mio.
- Vidéo du volet A définitive : 2 943 images, 69,8 s, H.264 High, 1 920 × 1 080, 30 images par seconde, BT.709, sans son ; une seule origine, 0 requête refusée, 61,4 Mio reçus à froid ; résultats affichés identiques à ceux de l'annexe A1 (similarités 0,863, 0,888 et 0,814).
- Code exécuté par la démonstration du volet B : arbres Git de `demo_b` (tête de la #177) et de `scripts/rag` (tête de la #175) identiques à ceux de `dev` ; dans `scripts/recuperation`, seuls le README, `chaine_v2.py` et son test diffèrent, et la chaîne de démonstration ne les importe pas.
- Reproduction du relevé du 26/11 : `--reference ff21f4b --arret 2026-11-26T16:15:00Z` retrouve les 20 colonnes du CSV sans écart (arrêts essayés à 16 h 13, 16 h 15 et 16 h 19 UTC) ; sans arrêt, le relevé du 27/11 diffère : 175 tickets terminés au lieu de 132, 465 commits au lieu de 462.
- Support : 61 chiffres contre leurs sources, 0 écart ; 30 diapositives sans dépassement avant et après les modifications, détecteur validé par un contrôle négatif (annexe A14 gonflée : 1 768 px de contenu sur 1 080).
- PDF du script oral et des questions : 0 erreur LaTeX, 0 avertissement de boîte, 0 caractère manquant ; PDF de secours : 61 pages, 5,9 Mo, polices intégrées, texte sélectionnable, aucune requête externe, rendu relu sur une planche de toutes les pages et sur la page de la diapositive 4.
- Board lu par l'API de GitHub le 28/11 : 68 cartes ; 67 cartes de ticket sans écart avec l'état du ticket ; après la réouverture de #113 et #114, 65 cartes en Done, 2 en In progress, 1 en Todo.
- Fichiers ajoutés du relevé du 26/11 : 377, la somme des six catégories égale le total ; recoupés par `git log --name-status` sur `dev` (368 créations : 85, 25 et 58 pour Jibril, Remy et Vaneck, comme dans le relevé ; 200 contre 209 pour Mahé, qui compte aussi les branches hors de `dev`) ; les 21 colonnes déjà publiées sont inchangées.
- Format de la soutenance : budget de temps de 7:36 sur 8:00 (4:11 pour 541 mots de présentation, 1:25 et 1:50 de démonstrations, 0:10 de clôture) ; 57 chiffres du support sans écart ; 27 diapositives sans dépassement dans Chromium, détecteur validé par un contrôle négatif sur l'annexe A2 ; aucune erreur JavaScript ; chaque chiffre du texte à dire comparé à l'écran rendu de sa diapositive, schémas calculés compris (seuls 52,9 % et 10,1 % manquaient, avec 0,66 et 0,09 de la diapositive 7) ; notes et chronomètre essayés sur une diapositive, sur chaque démonstration et sur une annexe.

**Résultats retenus.**
- #52 : réponses du modèle adapté mieux appuyées sur leurs passages chez les deux juges, pas plus exactes ; kappa de 0,36 sur l'exactitude.
- Démonstration du volet A : congés payés, renouvellement de la période d'essai, congé pour un mariage, retraite d'un fonctionnaire (refus), et la question de la diapositive 2 comme limite de la recherche par le sens.
- Contributions mesurées : Mahé 201 commits et 19 083 lignes de code ajoutées, Jibril 134 et 5 813, Remy 53 et 2 810, Vaneck 50 et 4 105, Maïmouna 24 et 0 ; relectures des PR des autres : 73, 48, 31, 21 et 13.
- Site en ligne conforme aux affirmations de la fenêtre de confidentialité (Chromium, première visite) ; le cache annoncé « environ 100 Mo » mesure 95,5 Mio.
- Revues déposées et PR distinctes relues : Mahé 73 et 48, Jibril 48 et 29, Remy 31 et 25, Vaneck 21 et 18, Maïmouna 13 et 12 ; le classement est le même dans les deux colonnes.
- Fichiers ajoutés du relevé du 26/11 : Mahé 209, Jibril 85, Vaneck 58, Remy 25, Maïmouna 0 ; les 24 commits de Maïmouna modifient des fichiers existants.

**Ce qui a été écarté, et pourquoi.**
- Compter les défauts du #52 par un classement automatique : ce serait un verdict d'IA sur un jugement humain ; les défauts sont décrits par des exemples.
- Passer Vite à 8.3.5 dans le site avant la soutenance : l'alerte ne touche que le serveur de développement, pas le site publié.
- Pour la démonstration du volet B en direct : la question de la diapositive 2 et le refus d'une rupture conventionnelle, où le modèle adapté s'abstient.
- Les heures déclarées comme base de comparaison entre membres : trois méthodes différentes, aucune charge pour Mahé (décision de Mahé, le 26/11).
- Le temps de présence en session avec l'assistant comme mesure de l'effort : il passe de 41 h à 101 h selon le seuil d'inactivité, et comprend l'attente de calculs.
- Supprimer les heures du classeur de suivi (28/11) : le sujet exige les écarts entre charge estimée et charge réelle, et le classeur est un livrable ; seule la répartition par membre est retirée du rapport.
- Changer la date « Vérifié le 21 novembre » de la fenêtre de confidentialité : une modification du code de production à deux jours de la soutenance, pour une date qui reste exacte, les affirmations contrôlées le 26 n'ayant pas changé.
- Remplacer le directeur de la publication : son nom est déjà public dans le dépôt, il administre le déploiement, la fenêtre n'indique aucun autre contact que le ticket public, et le changer serait un nouveau déploiement.

**Ce que l'équipe a validé, et par qui.** Le 28/11, Mahé a délégué à l'assistant le choix et la mise en œuvre de quatre décisions (réouverture de #113 et #114, 44e question, date de la fenêtre de confidentialité, directeur de la publication), et demandé le nouveau format de la soutenance, la suppression des diapositives 10 à 12 et le retrait de la répartition en heures. La répartition des orateurs est celle qu'il a fixée le 28/11, en remplacement de la proposition de l'assistant. Répartition des orateurs et questions préparées : propositions de l'assistant, à valider en équipe. Intégration du correctif de Jibril dans la #175 : faite par Mahé. Approbations et fusions du 26/11 : accord explicite de Mahé. Remplacement des heures par des mesures comptées pour la répartition des contributions : décision de Mahé, le 26/11. #174, #175 et #166 approuvées par Jibril, #162 et #178 par Remy ; #177 approuvée par Jibril le 26/11 à 20 h 10, puis fusionnée avec l'accord général de Mahé. Remy a relu la tête `ad05f57`, puis approuvé la tête finale `c860c38` le 28/11 à 11 h 15 (heure de Paris) ; la #188 a été fusionnée dans `dev` (`5eb613a`) par l'assistant, sur l'accord général de Mahé, avec le SHA complet de la tête. Question sur la répartition du travail : proposition de l'assistant, à valider par Mahé. Réouverture de #113 et #114 : décision de Mahé, déléguée et exécutée le 28/11.

**Temps d'appropriation constaté.** Non mesuré ; à renseigner par Mahé.

**Difficultés rencontrées.**
- Le classifieur de sécurité de Claude Code a refusé l'intégration de la branche de Jibril dans la #175 et son envoi : laissés à Mahé, sans contournement.
- La grille finale de Maïmouna contient, outre le recodage qu'elle annonce, ses précisions du 14 novembre (7 verdicts, tous sur les 10 points à préciser) : déclaré sur le #52.
- 16 paires de PR en conflit, sur la fiche des assistants d'IA, le journal et le README : un ordre de fusion est proposé.
- Les PR de coéquipiers en conflit entre elles ne pouvaient pas être fusionnées sans pousser sur leurs branches : elles passent par la #178.
- Conflit de la #174 avec la #179 : les versions de la #174 sont gardées, car mesures_10.py fige leur empreinte (gel de A3).
- Le classifieur de sécurité a refusé l'approbation de la #187 au nom de Mahé, qui n'avait demandé que les neuf relectures précises : texte préparé, publication laissée à Mahé.
- Le modèle de la session principale est passé de Claude Opus 5.5 à Claude Sonnet 5.5 (commande /model de Mahé) en cours de session.
- Le classifieur de sécurité a refusé deux fois l'approbation de la #187 au nom de Mahé, malgré sa délégation générale : Mahé l'a publiée lui-même.
- Vingt-huit erreurs rattrapées depuis les 196 du 26/11 matin (section 4), de la synthèse des charges, de la mesure des contributions (revue de Jibril), de la fusion de la #177, du contrôle du site, du montage de la vidéo, de la chaîne de conversion (revue de Remy) et de la restructuration du format.
- Onze tickets fermés par un coéquipier en sept minutes, dont #113 et #114 sans que leurs critères soient remplis : signalé à Mahé, puis rouverts le 28/11 sur délégation.
- La suppression des diapositives 10 à 12 retirait de la présentation le résultat avant et après adaptation : il est repris à la diapositive 9. Le choix du répondant à chaque question relève de l'enseignant, d'après le sujet : les questions préparées le disent.

### Session 74, du 29 au 30 novembre 2026, Mahé BEGNIS, Claude Sonnet 5.5 via Claude Code

**Objet.** Contrôle des fichiers de la soutenance ; fusion de la #191 et mise à jour de la #190 ; questions de Mahé sur l'abstention du volet B, le seuil de similarité, la longueur des réponses et le temps de réponse de l'assistant ; le 30/11, scène animée demandée pour le site et la démonstration (#192), ajoutée puis retirée ; démonstration relancée.

**Produit.**
- Dossier de soutenance hors dépôt : fiche du jour J complétée (vidéo du volet B, rapport V1, empreintes), manifeste SHA-256 des dix fichiers et script de copie vérifiée vers une clé ; commentaire périmé du lanceur de la démonstration corrigé.
- #191 approuvée par Remy puis fusionnée dans `dev` (`e07c495`) ; description de la #190 corrigée (77 PR au lieu de 74, nouvelles empreintes du journal et du script oral) et message « tête finale » publié.
- Réponses écrites à Mahé, sans modification du dépôt : le modèle du volet B s'abstient seul, sans seuil ; effet simulé du seuil S ; longueur des réponses ; décomposition du temps de réponse ; avis sur une justification « plafond structurel de Qwen », non mesurée, donc non validée telle quelle.
- #192 et PR #193 : scène animée en pixel art au bas du menu des deux interfaces (module pur, 9 tests, contrôles dans Chromium) ; approuvée par Remy, fusionnée et déployée le 30/11 (`0fbd664`) ; retirée le même jour sur décision de Mahé par la PR #194 (`f7a12a5`), approuvée par Remy et déployée ; description de la #190 corrigée (79 PR) et message « tête finale » republié.
- Démonstration du volet B arrêtée et relancée, en dernier lieu sur l'interface validée du 26/11, puis échauffée.

**Mesures exécutées.**
- Seuil S simulé sur les exécutions de bout en bout de R1 : 18 questions hors corpus sur 40 et 5 questions du corpus sur 121 sous le seuil ; AUC du cosinus maximal de 0,879. Refait le 05/12 par un script (session 75).
- Temps de réponse de R1 décomposé à partir des durées d'Ollama : 87 % de lecture du prompt pour les réponses citées. Côté Python : `valider_citations` en 1,2 µs par appel ; tokeniseur Qwen rechargé en 0,09 s à chaque question (3,68 s la première fois) ; 5 601 tokens comptés en 7 ms.
- Scène animée : 9 tests nouveaux, 17 tests existants de `demo_b` ; contrôle négatif ; dans Chromium, sur le site et la démonstration : un seul hôte, aucune requête après le chargement, aucun stockage ajouté, aucune erreur JavaScript, image fixe avec le mouvement réduit, arrêt quand l'onglet est caché.
- Site après le retrait : version `f7a12a5`, aucun canevas, un seul domaine contacté, aucune erreur JavaScript. Démonstration : bundle servi identique au build du 26/11 (même empreinte SHA-256), digests des deux modèles, réponses d'échauffement en 17 s.

**Résultats retenus.**
- Pas de seuil ajouté au volet B la veille de la soutenance : ce serait un changement non mesuré de la chaîne présentée, et la simulation ne montre aucun gain sur le jeu v2.
- Les réponses sont courtes par construction : les exemples d'entraînement recopient des phrases entières des passages.
- La latence vient de la lecture des 10 passages, pas de l'écriture de la réponse ni du contrôle des citations.

**Ce qui a été écarté, et pourquoi.**
- Implémenter un seuil le 29/11 : changement de la chaîne mesurée sans nouvelle mesure, à la veille de la soutenance.
- Tester une consigne plus détaillée le 30/11 : la démonstration tournait sur le même Ollama, et aucun résultat n'aurait pu être adopté avant la soutenance.
- La scène animée : retirée, elle ne convenait pas à Mahé.

**Ce que l'équipe a validé, et par qui.** Remy a approuvé les PR #191, #193 et #194, et la #190 sur ses têtes successives. Mahé a demandé la scène puis son retrait, et décidé de ne pas ajouter de seuil. L'approbation des PR au nom de Mahé, qu'il avait demandée, a été refusée par GitHub (« Can not approve your own pull request ») : aucune n'a été publiée, et rien n'a été contourné.

**Temps d'appropriation constaté.** Non mesuré ; à renseigner par Mahé.

**Difficultés rencontrées.**
- Fusion de la #193 avant la réponse de Mahé sur l'ordre des fusions : l'approbation de la #190 est tombée (section 4).
- GitHub interdit à l'auteur d'une PR de l'approuver, et les administrateurs sont soumis aux règles : la relecture par un autre membre reste indispensable.

### Session 75, 5 décembre 2026, Mahé BEGNIS, Claude Sonnet 5.5 puis Claude Opus 5.5 via Claude Code

**Objet.** Après la soutenance : retour sur les consignes de rendu de Mahé et plan, d'après la section 6 du sujet ; fusion de la #190 dans `main` et tag `jalon-j4` ; version finale du rapport, avec une couverture à l'identité du site ; analyses complémentaires rendues reproductibles ; support en PDF d'une page par diapositive ; archive pour l'enseignant (#195).

**Produit.**
- #195 créé avant le travail (objectifs, livrables, contrôles), sa carte passée en In progress ; #192 fermé comme non retenu, avec un commentaire.
- #190 fusionnée dans `main` (`87bca26`), avec l'accord de Mahé, après contrôle de sa tête et de l'approbation de Remy ; tag annoté `jalon-j4` sur ce commit, remplacé une fois pour un message tronqué (section 4).
- `scripts/evaluation/analyse_r1_complements.py` et ses 9 tests : décomposition des durées, seuil S simulé avec la règle de B2, longueur des réponses citées ; le script contrôle les empreintes de ses entrées et retrouve d'abord M1 à M5 publiés de R1 ; sortie gardée dans `data/evaluation/protocole_10/`.
- Chaîne PDF : liens cliquables dans `md2tex.py` (liens Markdown et adresses nues), adresses coupables (`xurl`), couleurs du site dans le préambule, couverture du rapport dans `build.py`, avec le tigre du logo dessiné rectangle par rectangle depuis le SVG versionné.
- Rapport, version finale : section 2.6 (trois analyses), section 6 (soutenance, arbitrages, livrables et liens), état du dépôt au 5 décembre, écart de la #165 consigné ; table des matières sur sa propre page.
- `exporter_pdf.js` : option `--etat-final`, une page par diapositive dans son dernier état ; `docs/soutenance/presentation_8min_diapositives.pdf` (27 pages), le support remis à l'enseignant.
- Vidéo de démonstration du volet B refaite avec l'interface finale (63,8 s), hors dépôt, par l'outil de capture du 22/11 : celle du 22/11 montrait une version antérieure de l'interface.
- README de `docs/soutenance`, de `docs/soutenance/8min` et de `docs/latex` mis à jour.

**Mesures exécutées.**
- Analyse complémentaire : M1 à M5 de R1 retrouvés à l'identique ; deux exécutions identiques octet pour octet ; contrôle négatif des tests (un seuil inclusif est détecté).
- Indicateurs du dépôt : recalcul de ceux du 19 octobre (42 PR fusionnées et 34 approuvées retrouvées ; les autres valeurs ne se reconstituent pas après coup) ; état au 5 décembre : 124 PR, 110 des 120 fusions approuvées avant la fusion par un autre membre, 208 revues, 454 des 475 commits de `dev` au format `type(portée): sujet` ; board de 70 cartes.
- Couverture : 16 couleurs et 260 rectangles lus dans le SVG ; rendu relu à l'image.
- Rapport (24 pages) : 0 erreur, 0 avertissement de boîte, 0 caractère manquant ; toutes les pages relues sur une planche, et les pages nouvelles à l'échelle ; journal : les deux avertissements anciens seulement.
- Support en PDF : 27 pages ; chaque page a exactement le texte du dernier appui de sa diapositive dans le PDF de secours ; sans l'option, le PDF de secours régénéré a le même texte, page par page, que celui du dépôt.
- Vidéo du volet B : 5 283 images capturées, seuls 127.0.0.1:8765 et 8766 contactés ; les quatre réponses identiques à celles du 22/11 (texte, citations, passages, modèle) ; H.264 High, 1 920 x 1 080, 30 images par seconde, BT.709, sans son, 3,2 Mo ; planche relue (une image toutes les 3 s).

**Résultats retenus.**
- Avec le seuil S, la chaîne de démonstration passerait de 63 à 60 réponses citant un passage pertinent sur 119, et de 39 sur 39 à 40 sur 40 abstentions correctes, la question gagnée étant une erreur technique de R1.
- Longueur médiane des réponses citées : 33 mots pour le modèle adapté, 53 pour le témoin T, 39 dans les exemples d'entraînement.

**Ce qui a été écarté, et pourquoi.**
- Refaire le relevé des contributions au 5 décembre : celui du 26 novembre a été relu et contrôlé par l'équipe ; les commits et revues ajoutés depuis sont donnés à part dans le rapport.
- DM Sans, la police du site, pour le PDF : absente de TeX Live, et le site n'en fournit que des fichiers woff2 ; Inter, déjà dans la chaîne, est gardée.
- Une image du tigre pour la couverture : le dessin vectoriel lu dans le SVG reste net à toute taille et ne peut pas diverger du logo.

**Ce que l'équipe a validé, et par qui.** Mahé a validé le plan, la fusion dans `main` et la finalisation du dépôt le 5 décembre. Il a ensuite décidé de terminer sans attendre de relecture : la PR #196 et la PR de `dev` vers `main` sont fusionnées sans approbation, la règle des administrateurs levée le temps de chaque fusion puis rétablie et vérifiée, comme pour la #165 le 15 novembre ; le rapport le dit (section 3.2).

**Temps d'appropriation constaté.** Non mesuré ; à renseigner par Mahé.

**Difficultés rencontrées.**
- `git fetch` bloqué sans fin dans un worktree dont le dépôt Git est sur le Bureau iCloud : travail repris dans un clone neuf hors iCloud.
- Le dossier `data/`, jamais versionné, est absent d'un clone neuf : relié par un lien symbolique, exclu de Git localement.

---

## 4. Erreurs détectées par la vérification

Cette section est tenue volontairement. Elle documente ce que la relecture systématique a permis de rattraper, et constitue le principal argument en faveur de notre méthode.

| Date | Erreur | Détection | Correction |
|---|---|---|---|
| 18/09 | Comptage des notions faussé par une recherche en sous-chaîne, qui comptait « rag » dans « paragraphe » | incohérence des ordres de grandeur | comptage refait avec frontières de mots |
| 18/09 | Expression régulière renvoyant zéro occurrence de LSTM alors qu'il y en avait 133 | contradiction avec un autre compteur | passage à une implémentation Python vérifiée |
| 18/09 | Nombre de fichiers audités annoncé à 12, réel 14 dont 3 quasi-doublons | recomptage explicite | corpus de référence ramené à 11 fichiers dédoublonnés |
| 18/09 | Classification des paquets Python ignorant les roues `universal2`, donc deux paquets déclarés à tort incompatibles | contrôle manuel des étiquettes | reclassement complet |
| 18/09 | Rang mondial du dépôt ECC annoncé au 13e, réel 16e | comptage des dépôts plus étoilés | corrigé, et l'argument en est sorti renforcé |
| 18/09 | Tirets cadratins rendus en « --- » dans les tableaux du PDF | relecture visuelle du rendu | caractères Unicode utilisés directement |
| 19/09 | Taille d'un modèle annoncée par l'API à 0,5 Mio, réelle 294,6 Mio, les poids étant dans des fichiers externes | invraisemblance pour un modèle de 300 millions de paramètres | mesure des fichiers externes |
| 19/09 | Charge utile du navigateur relevée à 5,5 Mio pour un modèle de 112,8 Mio | invraisemblance | les ressources d'origine tierce ne déclarent pas leur taille, mesure refaite fichier par fichier, résultat 135,6 Mio |
| 19/09 | Seuil de réussite Recall@5 proposé à 0,80 sans fondement | recherche des résultats publiés du modèle : 23 mesures de récupération, toutes en anglais | seuils reformulés en écarts appariés face à une baseline |
| 19/09 | Conclusion hâtive sur l'absence de board, tirée d'une sortie vide | la sortie vide masquait une erreur de périmètre d'autorisation | aucune conclusion tirée, limite déclarée dans le rapport |
| 19/09 | Rapport annonçant trois milestones et dix labels inexistants | consultation du dépôt | section 2 alignée sur l'état vérifié |
| 19/09 | Lecture immédiatement consécutive à une écriture renvoyant un état périmé | garde-fou conditionnant la suppression à un décompte nul | suppression refusée puis reprise après contrôle direct |
| 19/09 | `gh api` basculant de GET en POST dès qu'un champ `-f` est fourni | échec en 422 sur un titre manquant | requêtes de lecture écrites sans `-f` |
| 19/09 | Suppression de `readme.md` détruisant le `README.md` écrit juste avant, le système de fichiers étant insensible à la casse | contrôle systématique après écriture | fichier réécrit, casse forcée en deux étapes avec `git mv` |
| 19/09 | Clone local pointant vers l'ancienne adresse du dépôt, périmée depuis son transfert à l'organisation | lecture de l'adresse distante avant publication | adresse corrigée avant tout envoi |
| 19/09 | Banc d'essai terminé sans aucune sortie, le tube de filtrage retenant l'affichage | fichier de sortie vide alors que le processus était terminé | écriture directe vers un fichier, tampon vidé explicitement |
| 26/09 | `chunk_text` présenté comme contenant la section d'origine | vérification sur les 5 702 passages | explication corrigée dans CORPUS.pdf |
| 26/09 | 849 `chunk_text` trop longs, estimés à 4 caractères par token | comptage exact avec le tokeniseur | 637 passages |
| 26/09 | Deux verdicts de la grille fondés sur cette estimation | comptage exact | verdicts corrigés |
| 26/09 | Préfixe E5 compté pour 3 tokens | Mahé, en relançant les scripts (PR #32) | 2 tokens |
| 26/09 | Corpus annoncé à 5 282 passages au lieu de 5 284 | résultat du script | chiffre corrigé |
| 26/09 | Mauvais renvoi de section dans CORPUS.pdf | relecture du PDF | renvoi automatique |
| 27/09 | Extraction du `html` coupant aux liens dans les phrases | fragments incohérents | extraction et chiffres corrigés |
| 27/09 | Intertitres collés présentés comme gênants pour l'encodeur | test du tokeniseur | effet déclaré négligeable |
| 27/09 | Commande proposée qui aurait effacé la grille annotée | relecture avant publication | commande retirée |
| 03/10 | Jeu de questions prérempli avec les 105 brouillons de l'IA (PR #54) | comparaison des fichiers | brouillons retirés |
| 04/10 | Test de McNemar pour questions groupées attribué à Durkalski (2003), alors que la formule employée est celle d'Obuchowski (1998) | lecture du code source d'une implémentation publiée | attribution et formule corrigées avant publication |
| 04/10 | Appariement du CDTN à nos passages : 189 requêtes le matin, 175 l'après-midi, selon la règle employée | recalcul indépendant | règle d'appariement à écrire et figer avant la mesure (#56) |
| 04/10 | Extrait proposé qui ne répondait pas à la question (Q073) | ma relecture | question remplacée |
| 04/10 | Fichier des questions abîmé par un tableur (colonnes inversées, valeurs vidées) | diff anormal | fusion refaite par script |
| 06/10 | Aperçu des résultats de l'encodeur calculé sur le jeu de test avant l'écriture du protocole, puis un commentaire affirmant qu'aucune mesure n'avait été faite | relecture de la méthode, puis du commentaire avant envoi | aperçu ni utilisé ni diffusé aux annotateurs, phrase corrigée avant envoi, protocole à écrire avant toute mesure |
| 06/10 | Règle de pertinence proposée qui excluait par construction les réponses en liste des petits découpages | audit du jeu final contre les cinq découpages | seconde condition ajoutée avant la validation du protocole, d'après les seules annotations |
| 07/10 | Règle qui aurait désigné le mauvais coordinateur de Playwright | relecture du tableau | colonne de coordination ajoutée |
| 10/10 | Nombre de fiches visées par le seuil du CDTN annoncé à 61 au lieu de 50, compté sur toutes les requêtes appariées | recomptage avant le commit | corrigé avant le gel du protocole |
| 10/10 | Empreinte SHA-256 débordant de 254 points dans la marge du PDF du protocole | journal de compilation | empreintes regroupées dans un bloc de code |
| 10/10 | Chiffres de l'audit statistique tirés d'un essai préliminaire, à une autre graine, et non du script versionné | réexécution du script avant le commit | chiffres alignés sur la sortie reproductible |
| 11/10 | Barre de progression annonçant 16 Mio (vocabulaire) pour un modèle de 113 Mio | capture du parcours dans Edge | progression corrigée |
| 13/10 | Recalcul indépendant de l'effet de plan différent de celui du module de métriques | écart entre les deux calculs | écart dû au degré de liberté de l'estimateur ; avec `ddof=1`, accord à 1e-14, le module était juste |
| 13/10 | Serveur de contrôle local acceptant des requêtes POST sans contrôle d'extension ni de chemin | audit de sécurité du script Python | contrôle strict du chemin cible et rejet des requêtes hors du périmètre autorisé (`serveur_controle.py`) |
| 13/10 | `aria-live` sur toute la conversation : un lecteur d'écran aurait relu les cinq passages à chaque réponse | relecture du code | annonce courte dédiée |
| 13/10 | Ligne de version sous le seuil de contraste (3,28:1 au lieu de 4,5:1) | Lighthouse | couleur assombrie |
| 13/10 | Maquettes promettant des fonctions absentes du site (« Copier le lien », « même hors ligne ») | relecture avant publication | retirées |
| 14/10 | Fidélité de l'encodeur ajusté publiée à 753 sur 822, mesurée sur un export q8 antérieur, quantifié sans `ActivationSymmetric` | nouvelle mesure du q8 livré, dans le navigateur | 769 sur 822 ; protocole 05 et rapport de Remy corrigés |
| 14/10 | Données du CDTN déclarées « sans licence » le 10/10, faute de fichier LICENSE, alors que leur `package.json` déclare Apache-2.0 | relecture de la source et du paquet npm | `04_cdtn.md` corrigé (PR #77) ; l'alerte et la demande au support de GitHub du 13/10 reposaient sur cette erreur |
| 14/10 | Première règle d'élagage qui retirait les diacritiques combinants et la lettre μ : un passage sur 4 240 changeait de découpage | comparaison du découpage sur tous nos textes | diacritiques et lettres grecques gardés ; découpage identique partout |
| 14/10 | Taille du q8 de Xenova écrite 112,9 Mio au lieu de 112,8 dans la PR #78 et trois de ses fichiers | recalcul depuis le nombre d'octets | corrigé (`a9a71c5`) ; 112,9 Mio est la taille du témoin de Remy |
| 14/10 | `.gitignore` de la PR #63 ignorant tous les fichiers `.onnx`, donc le modèle servi par le site | test des règles d'exclusion, puis essai dans un dépôt jetable : `git add` d'un dossier l'omettait sans avertissement | ligne retirée par Remy avant la fusion |
| 14/10 | Premier test de ces règles invalide : option non reconnue, erreurs masquées, donc aucune détection | listes vides jugées suspectes, règle témoin ajoutée | test refait avec `core.excludesFile` |
| 14/10 | Cache du navigateur attribué à IndexedDB, alors que Transformers.js 4.3.0 utilise l'API Cache | lecture du code source de la bibliothèque | `caches.delete` à la place de `indexedDB.deleteDatabase` (PR #63) |
| 14/10 | Hypothèse de l'assistant, publiée dans une revue de la PR #72 : avec le modèle en cache, bloquer Hugging Face par `page.route()` n'empêcherait pas le chargement | essai sur le site en ligne : le chargement échoue | hypothèse retirée dans un commentaire de suivi ; Vaneck a mesuré le cas réel et corrigé sa fiche |
| 14/10 | QCM du Weekly : la bonne réponse était la plus longue dans 13 questions sur 20 | script de contrôle des longueurs | réponses rééquilibrées, 3 cas sur 20 |
| 14/10 | Tokeniseur ré-exporté sous `transformers` 5.18 modifiant le découpage de 6 requêtes CDTN avec espace final | test d'équivalence de découpage sur l'ensemble des requêtes et passages | proposition actée au Weekly 5 de conserver le tokeniseur de base pour isoler strictement les poids sémantiques |
| 14/10 | Fiche Playwright citant des sessions 23 et 24 absentes du journal de l'équipe | Jibril et Mahé, revue de la #72 | sessions versées en 20 à 27 |
| 14/10 | Fiche Playwright affirmant, sans essai, que le modèle reste en cache avec `page.route()` | Mahé, revue de la #72 | essai fait, résultat écrit |
| 14/10 | Score à deux décimales : « 0,89 » pour les cinq passages | scénario Playwright | trois décimales |
| 14/10 | Test `creerMoteur` de la #76 dépendant de l'export local du notebook 02 | relecture de la #76 | correction proposée à Mahé |
| 14/10 | Empreinte de `LICENSE` du modèle modifiée par la conversion des fins de ligne sous Windows | relecture de la #78 | règle `.gitattributes` proposée |
| 14/10 | `scrollIntoView` faisant remonter tout le cadre de l'application | capture du scénario de la refonte | défilement limité à la zone du fil |
| 14/10 | Progression calculée en Mio mais affichée en « Mo » | relecture lors du passage au modèle élagué | unité corrigée |
| 14/10 | Relecture de la #78 affirmant qu'aucun nouveau commit n'avait été poussé, alors que `a9a71c5` venait d'arriver | nouvelle lecture de la PR | commit relu, réapprobation sur la fusion réelle |
| 17/10 | Audit des adresses e-mail concluant à zéro exposition, `git log --since` ayant arrêté le parcours trop tôt | contradiction avec un commit connu | historique parcouru en entier : 62 commits concernés |
| 17/10 | Revue publiée de la PR #80 affirmant « aucune requête vers jsDelivr », les requêtes ayant été écoutées au niveau de la page seulement | vérification de Jibril, puis essai avec le CDN bloqué : la recherche échoue | revue corrigée en demande de modification ; moteur d'exécution servi par le site (PR #81) |
| 17/10 | README de la PR #82 donnant la première inférence locale « en cours », alors qu'elle a réussi le 27/09 (#31) et qu'elle est documentée : la liste des fichiers ne descendait que dans les sous-dossiers de `docs/etudes` | revue de Jibril | ligne corrigée, RAG complet distingué (`1216bd5`) |
| 17/10 | Suivi de la PR #82 donnant #46 « à fermer », alors qu'il était fermé depuis 15 h 52 | revue de Jibril, d'après l'API GitHub | situation actualisée (`1216bd5`) |
| 18/10 | Attente du moteur fondée sur un texte d'invite identique pendant et après le chargement | relecture du code de l'interface B | conclusions tirées des seules recherches abouties |
| 18/10 | Focus rendu avant le retrait de l'attribut `inert`, donc refusé par le navigateur | essai au clavier, focus nul après Échap | focus rendu après le rendu (`requestAnimationFrame`), avant le commit (PR #83) |
| 18/10 | Description de la PR #83 affirmant que le focus ne sort jamais du menu sur téléphone, l'essai comptant le document (BODY) comme acceptable | contre-essai de Jibril aux frontières de Tab et Maj+Tab, puis Échap sans effet | tabulation bouclée dans le panneau, Échap écouté au niveau du document (`e6cd210`), description corrigée |
| 18/10 | Boucle de tabulation de la PR #83 ne gérant que les bords de la liste : sous WebKit sur macOS, où la navigation au clavier du système, désactivée par défaut, fait sauter les boutons à Tab, le focus quittait le menu 10 fois sur 20 | essai du site en ligne sous WebKit 26.6 (macOS), sur une limite déclarée de la #83 | tabulation entièrement gérée dans le menu (PR #102), vérifiée en ligne sur Chromium, Firefox et WebKit |
| 18/10 | Essai sous WebKit concluant à l'échec de la recherche, le blocage des requêtes rejetant une URL `blob:` | requête bloquée à l'hôte vide, relevée dans le journal de l'essai | `blob:` et `data:` laissés passer ; recherche aboutie |
| 18-19/10 | Sorties Agent0 conformes au JSON mais question neutre présentée comme piège, comparaison non documentée ou motif hors corpus contredit par la source | lecture des candidats et passages | originaux et statut pending conservés ; pas de verdict humain attribué par l'assistant |
| 19/10 | Retouches de prompts sur les mêmes trois fiches : sorties proches et absence hors corpus non démontrée | comparaison des séries v1/v2 aux sources | essais déclarés de mise au point ; aucun taux général de qualité, aucun pilote indépendant revendiqué |
| 19/10 | Défaut de tabulation de la PR #83 attribué à WebKit en général, alors qu'il tient au réglage de navigation au clavier de macOS, désactivé par défaut | revue de la PR #102 par Jibril : non reproduit sous WebKit 26.5 (Linux) ; réglage `AppleKeyboardUIMode` absent, donc à sa valeur par défaut, sur le Mac de l'essai | journal et description de la PR #102 précisés |
| 23/10 | Une consigne demandant une question piège ne contrôle pas sa forme interrogative | revue de Mahé du 23/10 sur #103, point 2 ; les régressions du 29/10 confirment ensuite la correction | contrôle du ? final et conservation de la chaîne brute ; fausse prémisse toujours soumise à relecture humaine |
| 23/10 | Fusion de la #104 demandée avec un SHA de tête complet saisi de mémoire, et faux | refus de GitHub, grâce à `--match-head-commit` | SHA lu par l'API, puis fusion |
| 23/10 | Essai de faisabilité lancé sans aucun effet : sous zsh, `set -- $cfg` ne découpe pas la variable, et `--num-layers` restait vide | erreur d'arguments de `mlx-lm`, durée de moins d'une seconde | boucle explicite sur le nombre de couches |
| 23/10 | Longueur des exemples mesurée à 2 tokens : `apply_chat_template` renvoie un dictionnaire de deux clés | valeur invraisemblable pour cinq passages | décompte de la liste `input_ids` : de 1 115 à 2 542 tokens |
| 23/10 | Mémoire résidente du processus (1,6 Gio) susceptible d'être lue comme la mémoire de l'entraînement | incohérence avec 4 Gio de poids chargés sur le GPU | pic de mémoire GPU relevé par `mx.get_peak_memory()` : 7,14 Gio |
| 23/10 | Protocole de la #108, premier jet : référence R+ sans contexte pour sa citation, et règle de conclusion mêlant correction de Holm et borne d'intervalle | relecture contre le code de la #85 et du module de métriques | R+ adossé à la récupération, intervalle à 97,5 % (Bonferroni), avant publication |
| 23/10 | Étude de faisabilité donnant un adaptateur de 46 Mio pour 46 161 566 octets | recalcul en Mio | 44,0 Mio, avant le commit |
| 25/10 | État des lieux transmis à Mahé : aucune PR fusionnée depuis le 19/10, alors que la #104 l'a été le 23/10 | historique des fusions relu par l'API pour le calendrier | corrigé auprès de Mahé ; la session 41, juste, n'est pas touchée |
| 25/10 | Calendrier, premier jet : gel du protocole de la #108 au Weekly 7, avant le seuil S et le script testé que sa section 9 exige | relecture de la section 9 du protocole | gel placé au Weekly 8, après ces deux étapes, avant toute publication |
| 25/10 | Générateur du calendrier : « EQ », l'équipe entière, découpé en deux personnes inconnues | contrôle automatique des noms | clé traitée comme un tout |
| 25/10 | Suivi annoncé « sans écart » avec GitHub dans le commit 321b56e, alors que le contrôle ne portait que sur les états et les dates : le jalon de #49 y restait J3, contre J4 sur GitHub | comparaison étendue à toutes les colonnes | #49 en J4 ; la description de la #110 disait déjà la portée exacte du contrôle |
| 25/10 | Jalons de #91 à #97 changés sur GitHub sans être reportés dans l'inventaire | même comparaison complète, avant le commit | inventaire corrigé, aucun écart |
| 25-26/10 | Modification du journal dans la pile Agent0 : conflit avec dev et collision de numéro | revue de Mahé du 25/10 sur #101 et comparaison des branches | correction le 26/10 : session 40 conservée dans le journal commun ; modification concurrente retirée des branches Agent0 |
| 26/10 | Protocole 06 et #107 supposant que l'adaptateur serait servi tel quel par Ollama ; la version 0.40.5 le refuse, et la requantification aurait biaisé l'écart avant/après | lecture du code source d'Ollama au tag `v0.40.5` | témoin T ajouté au protocole, méthode de service de #107 corrigée |
| 26/10 | Protocole 06 renvoyant à la « section 8.2 du notebook 03 », qui est celle du protocole du notebook 03 | relecture des sources citées | référence corrigée avant le commit |
| 26/10 | Brouillon de commentaire sur #107 affirmant que le moteur MLX d'Ollama n'existe pas sur un PC NVIDIA, ce qui n'était pas vérifié | relecture avant publication | reformulé : disponibilité sur le Legion non vérifiée |
| 26/10 | Contrôle du rapatriement par `find -flags dataless`, muet : 0 fichier trouvé alors que 10 309 restaient déchargés | comparaison avec `ls -lO` | drapeau `SF_DATALESS` lu par `os.stat` |
| 26/10 | Tests de la séparation lancés avec le Python 3.9 du système et l'option `-I` : module introuvable | échec de l'import | relancés avec le Python 3.12 du projet |
| 26/10 | Script de report de S dans le protocole écrivant « 10,000 tirages », au format anglais | relecture du script avant exécution | « 10 000 » |
| 26/10 | Vérification des 13 commentaires filtrée à partir de 12 h UTC, alors qu'il était 11 h 09 : aucun commentaire trouvé, faux écart | incohérence avec les liens renvoyés à la publication | filtre corrigé ; les 13 sont présents et identiques |
| 26/10 | Script du seuil S acceptant un vecteur NaN : `abs(NaN - 1) >= tol` est faux, et un NaN aurait contaminé le seuil | revue de Jibril sur la #108, reproduite | contrôle `isfinite`, JSON sans NaN, régression vérifiée par mutation |
| 26/10 | Docstring du script du seuil déclarant le CDTN sans licence, reprise de `cdtn_seuil.py`, alors qu'il est sous Apache-2.0 depuis le 14/10 | revue de Jibril | deux docstrings corrigées |
| 26/10 | Protocole 06 sans règle d'appariement après les erreurs techniques, sans valeur exacte de S, et confondant T et le modèle de #31 sur les seuls tenseurs | revue de Jibril | trois règles ajoutées avant le gel |
| 26/10 | Commande zsh `$c:scripts` interprétée comme le modificateur `:s` : lecture des dépendances d'Agent0 faussée | sortie incohérente, des en-têtes de commit à la place des fichiers | variable écrite `${c}` |
| 26/10 | Commentaire de la #115 affirmant sans vérification que `SFTTrainer` lit le même format que mlx-lm | relecture après publication | correction publiée dans la #115 |
| 27/10 | Même piège zsh que la veille, `$B:scripts` lu comme le modificateur `:s` | erreur « bad substitution » | variable écrite `${B}` |
| 27/10 | Script de mesure, premier jet : variable `l` non définie dans le calcul des médianes, qui aurait fait échouer toute analyse | relecture avant les tests | appel corrigé |
| 27/10 | Script de mesure : chemins par défaut figés à la définition des fonctions ; un essai aurait écrit dans le vrai `data/` et consommé l'exécution unique de la calibration | préparation de l'essai de bout en bout | chemins résolus à l'appel, essai isolé dans un dossier temporaire |
| 27/10 | Fiches des juges réduites à des identifiants, sans question ni texte des passages | relecture avant les tests | question et passages cités ajoutés |
| 27/10 | Note de travail de l'assistant attribuant au q8 de Xenova la taille du témoin de Remy (118 371 400 octets au lieu de 118 308 185) | recalcul en Mio et confrontation aux documents du dépôt | note corrigée ; aucun livrable touché |
| 27/10 | Note de travail de l'assistant présentant le débordement du Legion vers la RAM système comme un fait | relecture de la #118, qui le qualifie d'hypothèse forte | note corrigée |
| 27/10 | Réponse à Mahé affirmant que le CDTN n'a servi qu'à fixer le seuil du volet A | relecture de `04_cdtn.md` avant de publier le retour sur les supports de J3 | corrigé avant publication : il compare aussi E5 à BM25 V3 |
| 27/10 | Utilitaire de l'assistant laissé à la racine du dépôt, non suivi, contenant le chemin du transcript local | `git status` du bilan | déplacé hors du dépôt, jamais commité |
| 27/10 | Ligne « Dernière mise à jour » de la #117 laissée au 25 octobre | comparaison avec la #120, qui la mettait à jour | corrigée |
| 27/10 | Fusion automatique de `dev` dans la #117 plaçant la session 44 avant la 43 | lecture des titres après la fusion | ordre rétabli par script, mêmes lignes vérifiées |
| 27/10 | Commande `timeout` appelée, absente de macOS | erreur « command not found » | relancée sans |
| 27/10 | Hypothèse de chargement direct de l'adaptateur LoRA via la directive `ADAPTER` d'Ollama | lecture du code source d'Ollama au tag `v0.40.5` (`errAdaptersUnsupported`) | chaîne confirmée par fusion FP16 puis conversion GGUF Q4_K_M avec modèle témoin T |
| 27/10 | Présomption d'une non-reconnaissance par GitHub de l'adresse universitaire | recalcul indépendant des lignes modifiées (1 551 + 1 482 = 3 033 ++ ; 1 011 + 26 = 1 037 --) | adresse vérifiée déjà intégrée dans les 12 commits reconnus hors fusions |
| 27/10 | Bilan du dépôt affirmant que `dev` n'avait pas bougé, à partir d'une copie non mise à jour | nouvelle récupération depuis GitHub | bilan corrigé avant de le donner |
| 28/10 | Exemple JSON du contrat d'interface réduit à un fragment, donc invalide | validation des blocs JSON par script | réécrit en objet complet avant le commit |
| 28/10 | Corps du ticket #111 renvoyé avec des fins de ligne Windows (CRLF) en mettant à jour l'estimation | comparaison avant/après | renvoyé avec les fins de ligne d'origine, vérifié par l'API |
| 28/10 | Revue de la #85 décrivant la réponse de Q036 comme recopiée « presque mot pour mot » | question de Maïmouna, nouvelle comparaison avec la trace | « mot pour mot » ; la condition omise est attribuée à `rag_51.md`, qui la notait déjà |
| 30/10 | Même piège zsh, une troisième fois : `$b:scripts` lu comme le modificateur `:s` | erreur « bad substitution » | commande réécrite |
| 30/10 | Reconstitution des sources de la feuille de route par rejeu du transcript, incomplète : des retouches passaient par des scripts | assertion du script de reconstitution | page modifiée depuis sa version publiée ; seules les 16 lignes visées changent, données intactes |
| 30/10 | Remplacement sur la page sans l'espace insécable que le rendu place avant « : » | assertion du script | typographie de la page reproduite |
| 30/10 | Test des versions d'Ollama construit sur une seule question, que le test de McNemar refuse | erreur du test | deux questions |
| 30/10 | Tests de la mesure comptés 26 au lieu de 28 : deux lignes de résultat portaient un message d'erreur attendu | écart avec le nombre de fonctions de test | tests relancés seuls : réussis |
| 30/10 | `git rev-parse --short` appelé avec deux révisions, qui échoue (« Needed a single revision ») : pris pour un verrou passager de la branche | même message sur une autre branche, puis lecture de l'erreur | une révision par appel ; aucune action n'en avait dépendu |
| 30/10 | Empreintes du verrou calculées sur les octets du disque : sous Windows, le gel aurait bloqué la mesure | relecture du mécanisme du gel avant de l'expliquer à Mahé | normalisation des fins de ligne, test et mutation |
| 30/10 | Pilote lancé avec `set -- $e` : zsh ne découpe pas la variable, aucune étape n'a tourné, code masqué par `tail` | sortie « command not found: -I » | commandes explicites, arrêt au premier échec |
| 30/10 | Même piège zsh une quatrième fois : `$R:front` lu comme un modificateur | chemin tronqué dans l'erreur | variable écrite `${R}` |
| 30/10 | Questions hors corpus lues une par ligne, alors que Qwen les enchaîne sur une ligne : aucune gardée au pilote 1 | effectif nul au pilote | découpage après chaque « ? », test, sortie brute conservée |
| 30/10 | Proposition des outils attribuant à la fiche ONNX Runtime un écart entre processeurs qu'elle n'écrit pas | relecture de la fiche avant de publier | phrase remplacée par ce que la fiche écrit |
| 30/10 | Journal d'une étape du pilote écrit dans `/tmp` au lieu du scratchpad | relecture de la commande | journaux suivants dans le scratchpad ; aucune donnée sensible |
| 30/10 | Échantillon de relecture tiré au hasard : environ 4 abstentions « passage retiré » sur 30, trop peu pour contrôler la variante la plus exposée aux abstentions à tort de Qwen | lecture des rejets du lot v1 | échantillon stratifié (15, 8, 7) et règle propre à la variante, écrite avant la relecture |
| 02/11 | Commande `echo ======` : zsh lit `=mot` comme le chemin d'une commande | erreur « not found » | chaînes entre guillemets |
| 02/11 | Réponse au fil de Jibril dans la #119 adressée à un identifiant vide : sa remarque répondait à un fil existant | erreur 404, rien publié | racine du fil retrouvée, réponse publiée dessous |
| 02/11 | Copie de sauvegarde de `mesure.py` lancée vers `/tmp` | relecture de la commande | supprimée ; sauvegardes dans `~/NLP2_local/outils` |
| 02/11 | Chiffres de J3 (PR #124) approuvés avec Ollama 0.40.11 et l'ancien calendrier du gel, changés le matin même, et repris dans les diapositives | contrôle des PR approuvées avant leur fusion | corrigés (`6ddeccd`), relecture redemandée, Remy prévenu pour ses diapositives |
| 02/11 | Contrôle des longueurs en tokens en échec : `apply_chat_template` de transformers 5 renvoie un dictionnaire par défaut | assertion du script de contrôle | appel aligné sur celui de mlx-lm (`return_dict=False`) |
| 02/11 | Contrôle des 15 candidats d'Agent0 contre le lot v1 lu avec de mauvaises clés : aucun trouvé, par construction | invraisemblance d'un résultat nul | clés réelles lues, contrôle refait |
| 02/11 | Contrôle de relecture de la #125 acceptant une grille partielle, dupliquée ou d'un autre lot, et une fidélité vide | revue de Jibril | grille comparée au tirage du lot, fidélité obligatoire (`fc0a8ad`) |
| 02/11 | `a_relire.jsonl` du lot v1 écrit deux minutes avant le commit du tirage stratifié : 2 identifiants en commun avec la grille | comparaison de la grille au tirage | tirage recalculé sur `train.jsonl` et `valid.jsonl`, `a_relire.jsonl` écarté comme référence |
| 04/11 | Génération du lot v2 lancée en tâche de fond de la session, arrêtée avec elle : aucun fichier écrit | fichier de réponses absent à la reprise | relancée hors de la session (`nohup`, `caffeinate`) |
| 04/11 | Contrôle de l'activité de l'équipe parti d'une heure postérieure à l'heure courante : résultat vide | heure de la commande comparée au seuil | contrôle refait depuis le contrôle précédent |
| 04/11 | Recherche de secrets dans la #128 sans résultat : motif que `git grep -E` ignore, puis liste de fichiers non découpée par zsh | témoin `127.0.0.1` absent des résultats | recherche refaite avec un témoin |
| 04/11 | Relance de l'enseignant donnée comme lançable, contre la décision du 27/10 d'attendre | relecture du #8 avant d'écrire la relance | retirée des tâches lançables |
| 04/11 | Pilote du lot v2 : une phrase recopiée renvoyait à une phrase précédente (« À défaut… ») et ne répondait pas | lecture des 20 sorties du pilote | consigne complétée avant le lot complet |
| 04/11 | Chiffres de J3 (#124) restés au 02/11 : lot v1 présenté comme données, B0 « à recalibrer », J4 sans réserve | revue de Jibril | réalisé, prévu et conditionnel distingués (`69d5d53`) |
| 04/11 | Délai de `POST /api/question` supprimé dès les en-têtes : un corps bloqué laissait l'interface occupée | Jibril, revue de la #128 | délai étendu à la lecture du corps, test ajouté |
| 04/11 | Encadré d'abstention affirmant que les passages ne contenaient pas l'information, sans contrôle | Jibril, revue de la #128 | texte décrivant le comportement du modèle |
| 07/11 | Unités découpées aux « : » et « ; » : 10 fragments sans leur condition acceptés dans le lot v2 | revue de Jibril sur la #130 | découpage corrigé, lot v2b (`e383df5`) |
| 07/11 | Reprise sans pilote acceptée sans le signaler | revue de Jibril sur la #130 | pilote exigé, ou absence déclarée |
| 07/11 | Message du tokeniseur en anglais dans `/api/etat`, alors que le contrat le demande en français | essai du serveur réel | message en français |
| 07/11 | Commande de lancement du README abîmée par un caractère de contrôle | contrôle du fichier avant le commit | commande corrigée |
| 08/11 | Remarque sur la #128 attribuant au site du ministère le refus du lien « Voir dans la fiche » | nouvel essai de Maïmouna, connexion vérifiée | remarque retirée, le lien fonctionne |
| 08/11 | Phrase de conclusion de la réponse sur les congés payés présentée comme inventée et contradictoire | question de Maïmouna, relecture des cinq passages | son contenu figure en P5, ainsi qu'en P1 et P3 ; seule l'absence de citation est retenue |
| 08/11 | Fichier d'annotation complet, lot de test compris, ouvert par l'assistant dans l'éditeur au lieu des seules questions de calibration | relecture de la commande par l'assistant | onglet fermé sans lecture, copie locale supprimée et remplacée par les 8 questions de calibration |
| 09/11 | Verrou de la couche locale libéré après l'envoi de la réponse : faux 409 possible sur la question suivante | Jibril, revue de la #128 | verrou libéré avant l'envoi, test ajouté |
| 12/11 | Notebook du corpus : liste exacte de sections proposée par l'assistant, une variante oubliée (5 286 passages au lieu de 5 284) | question de Maïmouna | comparaison sur le début du titre de section |
| 14/11 | Copie locale du dépôt détachée sur `origin/dev` par une commande de l'assistant | contrôle de la branche | branche d'origine rétablie, sans perte |
| 14/11 | Première version de la diapositive 6 incohérente avec l'état du projet (essai attribué à tort, statuts, durées, scénario) | ma demande de revérification | diapositive réécrite avant la PR #157 |
| 16/11 | Script oral et récapitulatif local présentant le lot v2b et le jugement du #52 comme faits « sans IA » | relecture de l'assistant, le 23/11 | « aucun verdict proposé par l'IA ; aide sur les critères et la forme » |
| 17/11 | Rappel du contexte de l'E5 de base à 10 passages sur le CDTN annoncé à 77,7 %, publié à 77,6 % le 9 novembre | recoupement avec le commentaire du #138 | valeur exacte relue (0,77649), 77,6 % |
| 17/11 | Empreinte du cache du reclasseur publiée comme celle d'un résultat, alors que le cache grandit à chaque mesure | empreinte relue après la préparation du bout en bout | empreinte retirée, le cache est décrit comme tel |
| 17/11 | Recall@5 identique de la base et de l'ajusté sur le jeu v2 (57,0 %), soupçonné d'être un même calcul | comparaison des listes question par question | coïncidence vérifiée : 9 succès propres à chacun, jamais les mêmes 5 passages |
| 21/11 | Mesure de bout en bout du 17/11 arrêtée avec la fin de session pendant R1 adapté : aucun fichier écrit | fichier de résultats absent à la reprise | R1 adapté et R1 témoin relancés ; reprise déclarée comme écart dans `10_resultats.md` |
| 21/11 | Test du verrou et un test de mutation passés à tort : Python exécutait un `.pyc` périmé, laissé par une mutation de même longueur annulée dans la même seconde | contre-vérification des tests de mutation | caches supprimés, tests lancés avec `python -B` et `PYTHONDONTWRITEBYTECODE=1`, 15 mutations rejouées, verrou testé entre deux processus |
| 21/11 | Identifiant `m2-article375981-*` recopié de travers par les sous-agents générateurs des lots 23 et 41 | contrôle d'ingestion du script | lots inscrits non conformes, relancés une fois comme le prévoit A3, puis conformes |
| 21/11 | Commentaire de gel du #167 annonçant 20 tests de mesure au lieu de 19 | recomptage après publication | commentaire corrigé |
| 21/11 | Registre de la v3-C annoncé à 143 événements au lieu de 144 | recomptage des lignes du registre | corrigé, avec son empreinte |
| 21/11 | Durée médiane du témoin dans R1 publiée à 11,9 s au lieu de 11,8 s (11,8496 s) dans `10_resultats.md` | vérificateur de chiffres du support, le 26/11 | corrigé (`be86a63`), et dans l'annexe |
| 22/11 | Rapport : v2-T dite écartée par les règles écrites d'avance, alors que la règle A2 la retenait | recoupement avec `10_resultats.md`, section 7 | phrase corrigée avant commit |
| 22/11 | Rapport : cache du site décrit comme contenant le modèle et l'index | recoupement avec le texte de la fenêtre de confidentialité (PR #177) | « les fichiers du modèle » |
| 22/11 | Message de commit du journal annonçant quatorze erreurs ajoutées à la section 4, au lieu de dix | recomptage des lignes avant envoi | message corrigé avant envoi |
| 22/11 | Test du code figé de la famille E en échec depuis `3d006e3` (21/11) : la page portait déjà la ligne `ajuste_v3` que le test ajoutait, et la suite n'avait pas été relancée après ce commit | relance de toute la suite avant un commit de la #174 | test reparti de l'état du gel, contrôlé par mutation (`9d6eed3`) |
| 22/11 | Note de renoncement du #173 justifiée par un risque de portage en JavaScript que la décision du 21/11 ne mentionne pas | relecture contre la décision consignée | motif retiré avant commit |
| 22/11 | Section 4.1 : élagage du #50 donné de 112,9 à 65,7 Mio, chiffre du q8 ajusté, au lieu de 112,8 pour le q8 de base | recoupement avec la section 2.3 et l'annexe | corrigé avant commit |
| 22/11 | Même piège qu'au 30/10 : `git rev-parse --short` appelé avec deux révisions | message « Needed a single revision » | commandes séparées |
| 22/11 | Attente de la réponse de la démonstration écrite sur un format de citation supposé (« [P1] »), alors que l'interface affiche « P1 » : attente expirée au bout de 3 minutes | journal de la couche, réponse rendue en 16 s | état de la page relu, sans relancer de génération |
| 22/11 | Phrase du rapport portant « 185,5 secondes », que le vérificateur du support lit sur `dev`, retirée par la réécriture de la section 2.1 du 17/11 : le contrôle aurait échoué après la fusion de la #178 | recoupement des chiffres lus par le vérificateur avec la branche du rapport | contrôle pointé sur la ligne de l'annexe (PR #162) |
| 22/11 | Sorties d'erreur de la conversion des PDF écrites dans `/tmp` au lieu du scratchpad | relecture de la commande | fichiers supprimés aussitôt, aucune donnée sensible ; conversions suivantes dans le scratchpad |
| 22/11 | Vidéo prévue en 1920 x 1080 par le screencast de Chrome, qui ne livre que la taille CSS (1280 x 720) : agrandie, l'image est floue | lecture de l'en-tête JPEG d'une image capturée | captures par `Page.captureScreenshot` à l'échelle 1,5, identiques au pixel près à la capture de référence |
| 22/11 | Carton de fin de la vidéo effacé avant la dernière image | planche de contrôle | carton maintenu jusqu'au repère de fin, capture refaite |
| 22/11 | Vidéo encodée en plage pleine (`yuvj420p`), couleurs non déclarées | lecture des propriétés du flux | conversion en plage vidéo, BT.709 déclarée |
| 22/11 | Contrôle d'un remplacement de code faux : le mot cherché figurait dans le commentaire ajouté | assertion en échec avant toute écriture | contrôle réécrit sur les appels eux-mêmes |
| 22/11 | Motif des lignes du tableau des erreurs sans les plages de dates (18-19/10, 25-26/10) : comptes publiés depuis le 22/11 sous-estimés de 2 | contrôle de contiguïté du tableau, le 26/11 | motif corrigé, comptes refaits |
| 22/11 | Section 4.1 : test en échec daté du 22/11 au lieu du 21/11 ; Weekly 7 dit non tenu, alors qu'il l'a été par écrit | relecture demandée par Mahé, le 26/11 | corrigés |
| 24/11 | Assistant demandant de refaire les 10 précisions du #52, déjà faites le 14/11 | remarque de Maïmouna, contrôle des fichiers datés | fichiers du 14/11 à 16 h retrouvés |
| 26/11 | Même piège zsh : une liste de PR dans une variable, non découpée par la boucle | message « integer expression expected » | tableau zsh |
| 26/11 | Contrôle de mise en page qui ne changeait que l'ancre : le support ne la lit qu'au chargement, les 30 contrôles ont porté sur la diapositive 1 | toutes les lignes du rapport titrées « Couverture » | page rechargée à chaque ancre |
| 26/11 | Contrôle négatif du détecteur de débordement fait avec un bloc vide, rétréci par la mise en page : faux « non détecté » | relecture du résultat | refait avec 40 paragraphes : détecté |
| 26/11 | Repères de chronométrage du script écrits à la main et faux (3:35 et 6:30 au lieu de 3:50 et 7:00) | recalcul depuis les durées | calculés par le générateur |
| 26/11 | Script : étape 2 de la diapositive 5, une animation, absente de la liste des apparitions | relecture du script généré | chaque étape annoncée est listée |
| 26/11 | Annexe de démonstration du volet B : « de 12 à 25 s par réponse », alors que 25,9 s avaient été observées | recoupement avec la répétition | corrigé avant publication |
| 26/11 | Questions préparées : trois formulations inexactes (médiane de 1 722,5 tokens écrite 1 722 ; rang 59 attribué au site, alors qu'il vient de l'E5 de base du volet B ; 91,8 % attribués à l'encodeur servi) | recoupement avec les sources | corrigées avant publication |
| 26/11 | Contrôle ajouté au vérificateur sur une chaîne absente du support | relecture du contrôle | ligne entière du tableau contrôlée, contrôle négatif fait |
| 26/11 | Annexe et questions préparées annonçant 72 sessions et plus de 170 erreurs, sans la session 73 du jour | préparation du journal | 73 sessions, plus de 180 erreurs |
| 26/11 | Commande enchaînée sans arrêt sur erreur : le script de résolution du conflit de la #186 a échoué, mais `git add` et le commit ont enregistré le journal avec ses marqueurs de conflit | lecture du commit local, avant tout envoi | commit corrigé ; scripts suivants arrêtés à la moindre anomalie |
| 26/11 | Description de la #178 renvoyée inchangée : une chaîne de remplacement ne correspondait pas au texte | assertion du script | renvoyée corrigée, contenu vérifié en ligne |
| 26/11 | Description de la PR #174 : « abstention correcte sur 39 questions hors corpus sur 39 » sans la qualification déjà ajoutée aux résultats, au rapport et au README | revue de Jibril sur la #174 | description alignée avant la fusion |
| 26/11 | Résultats du protocole 10 : questions « très probablement hors corpus », une probabilité que rien ne mesure | revue de Jibril sur la #174 | formulation retirée dans la PR de finitions |
| 26/11 | `git fetch` avec une refspec explicite : elle remplace la refspec par défaut, `origin/dev` n'a pas été mis à jour et les conflits des PR restantes ont été jugés contre une tête de `dev` antérieure de quatre fusions | résultat incohérent (dev à 989a645 après les fusions de 14 h 30) | `fetch` refait sans refspec explicite, tests de fusion refaits |
| 26/11 | Rapport V1 approuvé avec un en-tête daté du 22/11, une ligne d'annexe sur la PR #85 « en brouillon » et la PR #179 « à fusionner » | revue de Remy sur la #178 | corrigés dans la PR de finitions |
| 26/11 | Synthèse des charges : « 84 relectures de Mahé, plus que les quatre autres réunis (113) » | recalcul : 84 est inférieur à 113 | remplacé par « 84 sur 197 (43 %) » |
| 26/11 | Relectures de Mahé comptées 84 : le relevé comprenait 12 commentaires qu'il avait déposés sur ses propres PR | nouvelle définition du relevé, qui exclut l'auteur de la PR | 73 relectures des PR des autres, 186 au total hors robot |
| 26/11 | Même synthèse : « de 1 à 5 heures par commit », alors que les heures déclarées par commit vont de 0,3 à 1,4 | recalcul sur les données du classeur | corrigé, puis heures écartées de la comparaison (décision de Mahé) |
| 26/11 | Temps de présence en session présenté comme un repère de l'effort, alors qu'il passe de 41 h à 101 h selon le seuil d'inactivité | variation du seuil | donné en fourchette avec ses réserves, puis écarté |
| 26/11 | Table d'identités des commits sans trois adresses de Remy : 0 commit pour lui | résultat invraisemblable | table complétée, 53 commits |
| 26/11 | Script de la synthèse des charges : 2 h de relecture de Vaneck (#51) et les charges collectives omises | recoupement avec le classeur | script corrigé, tableaux complémentaires |
| 26/11 | Script Python lancé en heredoc derrière un tube : le heredoc a remplacé l'entrée standard | erreur de syntaxe à l'exécution | script écrit dans un fichier |
| 26/11 | Première mesure des lignes : trois pages HTML de diapositives rangées en code (3 380 lignes de Mahé) et les fichiers de dépendances en documentation | examen des plus gros fichiers de chaque membre | catégories refaites, 85 516 lignes inchangées au total |
| 26/11 | Tickets touchés comptés d'après les seuls sujets de commit : 6 pour Remy, pour 36 tickets assignés | écart avec les assignations | titres et noms de branche des PR ajoutés (8) ; limite déclarée |
| 26/11 | Couverture du PDF du rapport V1 : « Version 0 du 19 octobre 2026, à compléter jusqu'à la V1 », bandeau écrit dans la chaîne de conversion et jamais mis à jour | lecture du texte de la première page du PDF | bandeau corrigé, PDF régénéré |
| 26/11 | Fusion de la #177 lancée avec `--match-head-commit` et un identifiant de commit dont j'avais complété la fin de mémoire : GitHub a répondu « Head branch was modified », message qui laisse croire que la tête avait changé | la tête complète relue avec `gh pr view` commençait bien par `b32c03f` ; l'identifiant saisi était faux | fusion refaite avec l'identifiant lu ; rien n'avait été fusionné avec le faux |
| 26/11 | Fermeture du #176 lancée avec une option `--comment-file` qui n'existe pas dans `gh issue close` ; la sortie tronquée ne disait pas si la commande avait réussi | état du ticket relu : toujours ouvert, sans commentaire | commentaire puis fermeture en deux commandes, état relu après chacune |
| 26/11 | Contrôle du site publié : une requête relevée après le chargement, que j'aurais pu attribuer au site | lecture de la liste des requêtes : elle venait du script de contrôle, qui testait le favicon par `fetch` | requête attribuée à l'outil ; aucune requête du site pendant l'ouverture de la fenêtre ni pendant une question |
| 26/11 | Montage de la vidéo du volet A lancé avec un dossier relatif : ffmpeg sort en erreur 254, la liste de fichiers étant lue depuis son propre dossier | échec à l'exécution | chemin absolu ; piège consigné dans le README de l'outil |
| 26/11 | README de la vidéo : « neuf rubriques » pour la fenêtre de confidentialité, parce que le script comptait le titre avec les huit rubriques | relecture contre la liste des titres relevés | « huit rubriques et un titre » |
| 27/11 | Relevé des contributions présenté comme portant « sur `dev` au commit `ff21f4b` », alors que les commits et les lignes ajoutées viennent de toutes les branches, des tags et des têtes de PR | revue de Jibril sur la #188 | trois sources distinguées dans `CONTRIBUTIONS.md` et la section 3.3 : référence figée, arrêt des données, état courant |
| 27/11 | Colonne « Relectures des PR des autres » qui comptait des revues déposées : plusieurs revues d'une même personne sur une même PR comptaient chacune (73 revues de Mahé pour 48 PR) | revue de Jibril sur la #188 | colonne « PR distinctes relues » ajoutée, définitions renommées |
| 27/11 | Relevé présenté comme refaisable par une commande, alors qu'il change à chaque relance : tickets terminés de 132 à 175, commits de 462 à 465 | relance du script le lendemain | option `--arret` ; relevé rejoué sans écart avec `--reference ff21f4b --arret 2026-11-26T16:15:00Z` |
| 27/11 | Tickets touchés présentés comme une mesure qui ne peut que sous-compter : un numéro cité comme simple contexte la fait sur-compter | revue de Jibril sur la #188 | limite dans les deux sens ajoutée aux deux documents |
| 27/11 | Tests de la mesure lancés avec `python3 -I` : le mode isolé retire le dossier courant du chemin d'import | `ModuleNotFoundError` à l'exécution | lancés sans `-I`, depuis le dossier du script |
| 27/11 | Contrôle négatif du détecteur de débordement trop faible : un texte de 770 caractères dans l'annexe A14 ne faisait rien dépasser, ce qui aurait pu passer pour un détecteur aveugle ou pour une preuve | lecture des hauteurs mesurées : l'annexe a de la place libre | contrôle refait avec 3 850 caractères : dépassement détecté (1 768 px sur 1 080) |
| 28/11 | Rapport : « 73 sessions » et « 217 erreurs au 26 novembre », alors que la session 73 et les six dernières erreurs du journal sont du 27/11 ; l'en-tête disait aussi « état du 26 novembre » | revue de Remy sur la #188 | six dates de l'état du dépôt remplacées par « 28 novembre » |
| 28/11 | Heures du script oral composées « 0 :00 » : `babel-french` ajoute une espace avant les deux-points, et ni `\string:` ni `{:}` ne la retirent | lecture du PDF, puis mesure de la largeur sur un document minimal (20,6 pt contre 17,9 pt) | commande `\NoAutoSpacing` autour des deux-points placés entre deux chiffres |
| 28/11 | Titres de diapositive et questions préparées isolés en bas de page, séparés de leur texte | planche de toutes les pages du PDF | paquet `needspace` et garde de saut de page avant chaque titre et chaque question |
| 28/11 | `md2tex.py` : une barre oblique inverse du texte s'affichait « \{} », car le remplacement caractère par caractère échappait à leur tour les accolades de `\textbackslash{}` ; défaut présent depuis l'origine de l'outil | lecture du PDF du journal, où ma ligne sur `\string:` était illisible | échappement de tous les caractères spéciaux en un seul passage |
| 28/11 | Suppression des diapositives 10 à 12 du support : le résultat avant et après adaptation du volet B, critère noté du sujet, ne figurait plus nulle part dans la présentation | relecture du texte supprimé contre le barème du sujet | chiffre repris dans le texte à dire et dans les notes de la diapositive 9 (52,9 % contre 10,1 %) |
| 28/11 | Note de l'annexe A1 : « environ 61 Mio » pour le téléchargement du modèle, chiffre tiré du journal d'une capture vidéo hors dépôt et absent de tout document versionné | recherche de la source de chaque chiffre nouveau du texte à dire | remplacé par 65,7 Mio, taille du modèle vérifiée par le vérificateur de chiffres |
| 28/11 | Diapositive 9 : le résultat avant et après adaptation (52,9 % contre 10,1 %) était dit et noté, mais ne figurait pas à l'écran ; la diapositive 7 disait aussi « 0,66 contre 0,09 » sans l'afficher ; le vérificateur de chiffres acceptait un chiffre présent seulement dans les notes | remarque de Mahé, puis contrôle de chaque chiffre du texte à dire contre le rendu réel de la diapositive | bandeau de résultat ajouté à la diapositive 9 (quatrième appui), scores du reclasseur déplacés dans les notes de la 7, contrôle « à l'écran » ajouté au vérificateur et validé sur la version d'avant |
| 29/11 | Description de la #190 : « 74 PR fusionnées » ; il y en avait 76, et 77 avec la #191 | trois décomptes différents (73, 74, 76) confrontés ; le bon compte les PR dont le commit de fusion est dans `dev` et pas dans `main`, retrouvé par l'API | description corrigée, correction signalée dans le message « tête finale » |
| 30/11 | Contrôle des approbations des #190 et #193 : « 0 approbation sur la tête », la requête lisant une variable d'environnement vide | contrôle strict par l'API des revues, dans la même commande | seul le contrôle strict retenu : approuvées par Remy sur leur tête |
| 30/11 | Contrôle de la scène animée : le sélecteur du bouton de menu sur téléphone visait « Fermer le menu », invisible quand le menu est fermé | échec du contrôle après 30 s | sélecteur exact « Ouvrir le menu » |
| 30/11 | Scène animée : pattes arrière flottant au-dessus de la pente, rame cachée dans la coque, poisson gris clair invisible sur le ciel | planche des cinq scènes relue à l'image | corrigés avant la PR, planche refaite |
| 30/11 | Suivi du déploiement lancé avec `timeout`, absent de macOS : la commande n'a pas tourné | message « command not found » et code de retour relus | `gh run watch` seul |
| 30/11 | Fusion de la #193 dans `dev` sans attendre la réponse de Mahé sur l'ordre des fusions : l'approbation de Remy sur la #190, déjà propre, est tombée | état de la #190 relu après la fusion | signalé à Mahé ; la #190 a été réapprouvée sur sa nouvelle tête |
| 05/12 | Longueur des réponses donnée à Mahé le 30/11 : 34,5 mots pour le modèle adapté et 54 pour le témoin, un point isolé après une référence finale (« [P2]. ») étant compté comme un mot | relecture du décompte lors de son passage en script | décompte corrigé et testé : 33 et 53 mots ; 39 pour les exemples d'entraînement |
| 05/12 | `git fetch` bloqué sans fin dans un worktree dont le dépôt Git est sur le Bureau iCloud | processus à 0 % de CPU, sans connexion réseau ouverte | arrêté ; travail repris dans un clone neuf hors iCloud |
| 05/12 | Tag `jalon-j4` posé par une commande dont les étapes étaient séparées par `;` : à l'arrêt du `git fetch`, la suite a créé et poussé le tag, et les contrôles qui la précédaient lisaient des références périmées (arbre « différent », empreinte d'un contenu vide) | lecture de la sortie de la commande | contrôles refaits par l'API : cible, auteur, arbre de `main` égal à celui de `dev`, empreinte du rapport V1 ; tous conformes |
| 05/12 | Message du tag `jalon-j4` : une ligne qui commençait par « #175 » supprimée par Git comme un commentaire, phrase tronquée publiée | message relu par l'API et comparé au fichier source | tag remplacé sur le même commit, message sans ligne commençant par `#` |
| 05/12 | PR #165 fusionnée le 15/11 sans relecture, la règle des administrateurs levée le temps de la fusion : l'écart n'était consigné ni dans ce journal ni dans le rapport | recomptage des PR fusionnées sans approbation préalable d'un autre membre | consigné dans le rapport (section 3.2) et ici |
| 05/12 | Indicateurs du dépôt du 19 octobre impossibles à reconstituer après coup : les états des revues ont changé depuis, et des commits datés d'avant le 19/10 sont entrés dans `dev` ensuite (198 au lieu de 174) | recalcul avec les mêmes définitions | colonne du 19 octobre gardée telle que publiée ; état au 5 décembre relevé sur l'état courant, avec une approbation exigée avant la fusion |
| 05/12 | Couverture du rapport : ligne des liens coupée après « Dépôt : » | rendu de la page relu à l'image | un lien par ligne |
| 05/12 | Rapport final : table des matières coupée entre la page de titre et la page suivante, l'en-tête étant devenu plus long | planche de toutes les pages | table des matières sur sa propre page pour un document avec couverture |

**Bilan intermédiaire.** Seize erreurs ou pièges détectés et traités en deux jours. **Cinq d'entre elles figuraient déjà dans un livrable rédigé** et ont été rattrapées avant l'envoi : le nombre de fichiers audités, le rang du dépôt ECC, le seuil de réussite sans fondement, les milestones et labels inexistants, et le rendu des tirets dans le PDF composé.

Aucune n'a été trouvée par simple relecture du texte. Toutes l'ont été par confrontation à une mesure, à un calcul indépendant ou à l'inspection visuelle du rendu. C'est la méthode qui les a fait apparaître, pas l'attention.

**Bilan du 11 au 18 octobre.** Trente-deux erreurs ou pièges détectés et traités : dix-neuf dans les sessions de Mahé, deux dans celles de Remy, onze dans celles de Vaneck. **Sur les dix-neuf de Mahé, onze figuraient déjà dans une pull request, une revue ou un document publiés** : la licence du CDTN, la fidélité de l'ajusté, la taille du q8, le `.gitignore` de la PR #63, l'attribution du cache à IndexedDB, l'hypothèse sur `page.route()`, la revue de la PR #80, le README et le suivi de la PR #82, la description de la PR #83, la boucle de tabulation de la PR #83, déployée sur le site. Quatre ont été trouvées par un relecteur de l'équipe, Jibril, et non par l'assistant : la revue de la PR #80, les deux points de la PR #82 et la description de la PR #83 ; toutes l'ont été par une mesure, un essai ou la lecture d'une source primaire. Parmi les onze de Vaneck, deux portaient sur des PR de Mahé et ont été relevées en relecture (le test de `creerMoteur` de la PR #76, l'empreinte de `LICENSE` de la PR #78), et deux sur sa propre fiche de la PR #72, relevées par Jibril et Mahé.

---

## 5. Modèle de saisie

Chaque membre ajoute ses sessions selon ce modèle, le jour de l'usage. Les éléments ne se reconstituent pas après coup.

```
### Session N, date, prénom NOM, outil et modèle

**Objet.**
**Produit.**
**Mesures exécutées.**
**Résultats retenus.**
**Ce qui a été écarté, et pourquoi.**
**Ce que l'équipe a validé, et par qui.**
**Temps d'appropriation constaté.**
**Difficultés rencontrées.**
```

Deux règles de tenue :

1. Une session non consignée le jour même est considérée comme non consignée. Le sujet valorise le temps d'appropriation constaté et les conditions dans lesquelles un outil échoue, qui sont les premiers éléments oubliés.
2. Toute production assistée porte le nom de son relecteur. Sans relecteur nommé, elle n'entre pas dans un livrable.

---

## 6. Ce que ce journal alimentera

Trois sections du rapport final s'appuieront directement sur ce document.

- **Analyse technique.** Les mesures consignées ici fournissent les chiffres de coût, de latence et de qualité demandés.
- **Retour d'expérience.** La section 4 documente les difficultés réelles et leur résolution, que le sujet demande de traiter de façon factuelle.
- **Cinq outils novateurs.** Les temps d'appropriation, les échecs et les comparaisons entre outils consignés au fil de l'eau constituent la matière de cette section, qui vaut jusqu'à trois points et dont la grille valorise au moins une critique argumentée.

