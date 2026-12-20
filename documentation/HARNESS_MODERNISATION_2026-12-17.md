# Moderniser le harnais de World Ablaze

**Recommandation du 17 décembre 2026 · Commencer par rendre les preuves fiables, puis réduire les consignes.**<br>
**Faire de WORK une vue des décisions à prendre. Séparer l'activité de la validation.**<br>
**Interroger le moteur dès qu'une question précise le justifie, avec une preuve liée à la bonne version.**<br>
**Valider les règles pendant le développement habituel, sans essais dédiés de modèles.**

| Cadre | Portée |
|---|---|
| Objet | Audit initial et plan de migration. Les sections 7 et 8 décrivent la mise en œuvre. « Harnais » désigne ici les consignes des agents, les guides, les revues, le suivi, les contrôles Python, les tests du jeu et les preuves moteur. |
| Référence | **MEASURED** Branche `ai-rework`, révision `9da2fd139aba9552b24fc0803322035e826361f5`. Les décomptes Git et les lignes de WORK cités plus bas sont ceux de cette révision. Des modifications locales existent en parallèle. |
| Limite | **ASSUMED** Les modèles actuels savent résoudre davantage de cas avec moins d'instructions. L'historique ne mesure ni les tentatives invisibles, ni les erreurs évitées, ni la qualité par modèle. Le pilote de la section 6 évalue uniquement le fonctionnement en usage réel. |
| Lecture | **MEASURED** désigne une lecture directe. **DERIVED** désigne un calcul ou une conclusion issue des sources indiquées. **ASSUMED** désigne une hypothèse. Les décisions proposées sont des choix à évaluer. |

## 1. Ce qui a changé dans Git

| Date et révision | Constat |
|---|---|
| 27 avril · `4b5db435dc` | **MEASURED** Première version d'[AGENTS.md](../AGENTS.md), 126 lignes. Trois fichiers de test console `WA_TEST_*` existent déjà. |
| 8–20 août · `80675b9d57`, `d5b79acc5a`, `3b746b4751`, `529ad3d9e8` | **MEASURED** Six premiers guides, autotests des règles, contrôle du contexte en console et détection de la marque d'encodage en tête des scripts. Ces protections ont des histoires distinctes. |
| 23 août · `e958ef934c` | **MEASURED** La [refonte précédente](PROCESS_REDESIGN_PROPOSAL.md) réunissait trois suivis. Elle relevait 28 travaux de maintenance sur 35 entrées terminées. Le nouveau WORK compte 140 lignes, quatre sujets actifs et un tableau des sujets en pause. |
| 23 septembre · `3cf9225f7c` | **MEASURED** Le commit annonce 17 clôtures après la campagne `73c03fd3`. Après cette opération, WORK compte encore 5 904 lignes. |
| 4–17 décembre · à partir de `14268dd829` | **DERIVED** Sur les huit commits hors fusions qui touchent le [catalogue moteur](../.claude/skills/wa-engine-decompile/references/known-entry-points.md), six touchent aussi `common/` ou `events/`. Cette association ne mesure pas leur efficacité en jeu. |
| 17 décembre · `9da2fd139a` | **MEASURED** 53 829 octets dans AGENTS, 13 guides de travail, 2 924 lignes dans le [journal des leçons](../.claude/skills/wa-lessons-learned/references/lessons-log.md). Dans `common/`, 204 fichiers de stratégie `WA_AI_*`, 50 d'effets, 54 de conditions et 38 fichiers de tests console. WORK atteint 6 490 lignes et 621 630 octets. |

### Quand le suivi a décroché

| Période incluse | Révisions modifiant WORK | Au-dessus de 4 | Au moins un retard console | Titres de sujets dans la section PARKED |
|---|---:|---:|---:|---:|
| **DERIVED** 23 août – 23 septembre | 223 | 84 | 38 | 153 |
| **DERIVED** 24 septembre – 3 décembre | 15 | 15 | 15 | 15 |
| **DERIVED** 4 – 17 décembre | 14 | 14 | 14 | 14 |

| Interprétation | Preuve |
|---|---|
| Correction après rejeu | **MEASURED** L'ancien motif omettait les dates annotées de `rail-corridors` et `recruit-loop` dans 46 versions. **DERIVED** Le pilote [work_view.py](../tools/work_view.py) retrouve 84 dépassements sur la première période, contre 50 avec le motif de la révision auditée. Les 29 versions suivantes restent toutes au-dessus du seuil. |
| Méthode | **DERIVED** 252 instantanés accessibles depuis la révision de référence, hors fusions. Relever les commits avec `git log --full-history --no-merges --format="%H %cs" 9da2fd139a -- WORK.md`, filtrer la date de validation Git à partir du 23 août, lire chaque version avec `git show HASH:WORK.md`. Appliquer le motif `HEADING` de [check_worklist.py](../tools/check_worklist.py), compter dans OPEN tous les titres hors PARKED et calculer les retards de plus de trois jours à la date du commit. Les périodes mesurent des révisions, ni des sessions ni des jours. Les branches intégrées sont incluses. |
| Constat clé | **DERIVED** Les 29 dernières révisions modifiant WORK après le 23 septembre dépassent toutes la limite et comportent un retard. La dérive précède l'arrivée de Ghidra dans le dépôt. Git ne permet pas de dire si quelqu'un a lancé ou ignoré le contrôle. |
| Usage récent | **DERIVED** Du 4 au 17 décembre, 14 des 34 commits hors fusions touchant un fichier `WA_AI_*.txt` de stratégie, effet, condition, action périodique ou événement touchent aussi WORK. 15 touchent un fichier console `WA_TEST_*`. L'unité de mesure est le commit. Une validation peut être enregistrée ailleurs ou plus tard. |

## 2. Le problème de WORK est dans le modèle de suivi

| Observation | Conséquence pour la conception |
|---|---|
| **MEASURED** [WORK](../WORK.md), section OPEN, contient 37 titres. Parmi eux, 25 portent PARKED, 3 OPEN, 7 SHIPPED-UNTESTED et 2 TESTED. La section PARKED contient 21 autres titres. | **DERIVED** Le [calcul actuel](../tools/check_worklist.py) compte 12 sujets pour une limite de 4. Neuf de ces douze ont un statut de validation. Les 3 OPEN ne suffisent pas à établir combien de personnes travaillent effectivement. |
| **MEASURED** `espionage-priorities` est daté du 27 septembre et classé PARKED. Les lignes 102–111 décrivent une reprise le 17 décembre et un test dû. Le commit `9da2fd139a` modifie le [code](../common/scripted_triggers/WA_AI_ESPIONAGE_triggers.txt) et son [test partagé](../common/scripted_effects/WA_TEST_intel_targets.txt). `ita-aoi-front` mentionne expressément une pause liée à la capacité. | **DERIVED** Un statut unique peut masquer une demande de test et sa date réelle. Rechercher aussi les obligations dans le texte des 46 sujets en pause. Les sept en retard constituent une liste partielle. |
| **MEASURED** Le contrôleur lit des lignes de tableau dans PARKED. Les 21 fiches actuelles de cette section sont des titres. Un essai temporaire a signalé un critère vide en tableau, puis accepté sans alerte le même oubli sous un titre et un ancien SHIPPED-UNTESTED dans cette section. | **DERIVED** Les cinq autotests actuels peuvent réussir tout en manquant le format réellement écrit. Ajouter des cas copiés de l'usage, puis modifiés pour provoquer une erreur. Les variantes de « Closed when » exigent une relecture avant de conclure à l'absence de critère. |
| **MEASURED** Les blocs `light-support-conversion`, `air-budget` et `modern-switch-amorce` occupent 922, 499 et 408 lignes. | **DERIVED** À eux trois, 28 % du fichier. Garder les expériences détaillées accessibles depuis une fiche courte. |

### Cible proposée

| Question | Règle de travail |
|---|---|
| Quand créer une fiche ? | Conserver l'admission sur demande du propriétaire ou symptôme mesuré. Créer une fiche si une décision reste à prendre, une reprise est prévue ou une preuve est due. Un changement terminé et vérifié dans la session peut rester dans Git avec son résultat. Garder un identifiant stable par comportement et un objectif par session. |
| Où écrire ? | Une fiche Markdown par comportement dans un dossier proposé `work/`. En tête, quelques champs simples, puis le critère exact, la commande de vérification et les liens utiles. Garder un seul endroit éditable pour chaque état. Produire la vue courte à la demande. Laisser dans WORK un point d'entrée stable et la commande pour obtenir cette vue. Éviter de régénérer un fichier partagé à chaque commit. |
| Que voit le propriétaire ? | Trois listes calculées depuis les mêmes fiches. **À faire maintenant** avec responsable et prochaine action. **À tester** groupé par version, pays et commande console, même pour les sujets suspendus. **À observer en campagne** groupé par campagne compatible et date de jeu. Un essai peut renseigner plusieurs sujets, chacun conserve un verdict distinct. |
| Que limite-t-on ? | Conserver au départ quatre travaux effectivement en cours. L'attente d'un essai ne consomme aucune place. Un retard de trois jours remonte dans la liste du propriétaire et bloque la clôture du sujet concerné. Une erreur de script continue de bloquer la livraison concernée. |
| Que conserve-t-on ? | Activité indépendante des preuves. Pour chaque preuve exigée, garder le type, la révision visée, la date de demande, le résultat, sa source et ce qui reste à faire. Distinguer « dû », « valide », « échec », « inexploitable » et « sans objet justifié ». Une nouvelle modification pertinente rend la preuve précédente historique. Une dispense explicite reste une dispense. |
| Quand fermer ? | Critère satisfait avec les preuves exigées et décision explicite. Une pause, un ancien succès, un abandon ou le passage du temps ne valent pas réussite. Archiver le détail avec un lien stable vers la révision. Rouvrir sur régression mesurée. |

| Exemple de vue proposée | Activité | Console | Campagne | Prochaine action |
|---|---|---|---|---|
| **DERIVED** `espionage-priorities`, WORK 102–111 et commit du 17 décembre | À confirmer | Due sur la révision retenue | Due | Regrouper l'essai `wa_it.1` avec `intel-adversary-targeting`. Comparer les cibles et les priorités séparément. |
| **DERIVED** `scripted-landing-support`, WORK 45–72 | Attente | Réussite consignée sur 1.20.2.0 | Campagne neuve due | Vérifier les débarquements en Sicile et en Normandie, puis le retrait des demandes de soutien. La reprise d'une sauvegarde ne couvre pas ce critère. |

## 3. Faire de la décompilation une source de preuve utilisable

| Constat | Portée |
|---|---|
| **MEASURED** Le [guide de diagnostic](../.claude/skills/wa-diagnosis/SKILL.md) exige une ligne de script modifiable et classe la décision interne en ASSUMED. Le [guide moteur](../.claude/skills/wa-engine-reference/SKILL.md) renvoie déjà à la [décompilation](../.claude/skills/wa-engine-decompile/SKILL.md), qui permet de mesurer une branche de code. | **DERIVED** Un diagnostic strictement moteur peut être complet sans correction dans le mod. Le modèle actuel pousse à chercher une ligne à modifier même quand la question porte sur une décision du jeu. |
| **MEASURED** Le 17 décembre, `launcher-settings.json` indique 1.20.2.1, empreinte SHA-256 de l'exécutable `d4584fda…1aab16fe`. Les certificats d'analyse locaux indiquent 1.20.1.0 et 1.20.2.0. AGENTS cite 1.20.1.0. | **DERIVED** État actuel attendu selon [ghidra.sh](../.claude/skills/wa-engine-decompile/scripts/ghidra.sh) : `NO-PROJECT`. Les anciens résultats restent historiques. Aucun lancement du jeu, de Ghidra ou d'une nouvelle analyse pour cet audit. |
| **MEASURED** `619fd5c951` consigne sur 1.20.2.0 le choix entre deux modes de création de divisions et règle [DIVISION_TEMPLATE_DIRECT_MATCH](../common/defines/05_defines.lua) sur faux. Le fichier installé `00_defines.lua`, ligne 2537, donne vrai par défaut sur 1.20.2.1. | **DERIVED** Les fichiers actuels permettent de comparer deux réglages. Pour affirmer quelle branche lit l'ordre des bataillons sur 1.20.2.1, revalider la [carte de décembre](../.claude/skills/wa-engine-decompile/references/known-entry-points.md) sur cette version. |
| **MEASURED** `526bd73113` associe l'analyse de la demande d'avions sur 1.20.1.0 à deux coefficients de −50 dans [les stratégies aériennes](../common/ai_strategy/WA_AI_PRODUCTION_DEFAULT_air.txt). `ef480bbfd8` relie réserves soviétiques, catalogue moteur, générateur et test console. | **DERIVED** Conserver le lien entre question, mécanisme, réglage choisi et vérification. La présence d'un coefficient dans un fichier ne démontre aucun effet en campagne. |

### Un diagnostic guidé par la question

| Question | Source à consulter | Condition de sortie |
|---|---|---|
| Qu'a-t-on observé ? | Sauvegarde, journal ou fenêtre de diagnostic du jeu. Identifier la campagne, la machine, la révision du mod, les extensions et la version du jeu. | Mesure reproductible, pays et date. Si la question est purement théorique, le dire et ne revendiquer aucun incident. |
| Qu'a demandé WA ? | Partir du déclenchement, suivre les conditions, les fichiers remplacés et les sorties générées. Contrôler les documents de l'installation correspondante. | Ligne de décision ou preuve que la demande a été correctement émise. |
| Quel mécanisme peut départager les hypothèses ? | Formuler deux explications et une observation qui les distingue. Consulter immédiatement la fiche moteur si elle correspond à la version. Si nécessaire, rechercher dans le projet local valide en lecture seule. | Branche, appelant et condition identifiés. Une chaîne trouvée dans le binaire fournit une piste. Une adresse seule ne suffit pas. |
| Ce mécanisme explique-t-il cet incident ? | Vérifier la condition dans la partie et faire l'expérience qui départage les hypothèses. Pour un effet variable, reprendre deux témoins inchangés et au moins deux dates par variante, selon la [leçon du 21 septembre](../.claude/skills/wa-lessons-learned/references/lessons-log.md). | Verdict **mod**, **moteur**, **interaction** ou **indéterminé**. Exiger pour « bug moteur » le chemin lu, la condition satisfaite, l'observation en jeu par le propriétaire et le résultat de l'expérience. Si la dispersion couvre l'effet, conserver **ASSUMED** pour la causalité. |

| Modification proposée | Critère d'acceptation |
|---|---|
| Remplacer les six cases obligatoires par une réponse courte et un dossier de preuve à la demande. Garder la ligne de script obligatoire pour une cause attribuée au mod. | Une question sur le mécanisme peut être résolue par lecture statique. Une attribution à une partie reste ouverte si l'exécution n'est pas établie. Les hypothèses concurrentes et la mesure manquante restent visibles. |
| Ajouter un état moteur en lecture seule autour de [hoi4_env.py](../.claude/skills/wa-engine-decompile/scripts/hoi4_env.py). Vérifier version, empreinte complète, projet présent et documents pertinents. Distinguer machine locale et version de la campagne distante. | Tests avec installation absente, projet absent, même version mais empreinte différente, document périmé et projet compatible. Une incompatibilité bloque la citation actuelle concernée. Les vérifications indépendantes continuent. |
| Réutiliser le catalogue existant. Indexer par question et point de repère stable, puis par version et empreinte. Conserver adresse locale, appelant, résultat paraphrasé, niveau de preuve, contre-exemple et test en jeu. | Après mise à jour, les fiches touchées sont à revalider par leur point de repère. Reprendre en priorité celles dont dépend une décision en cours. Garder l'historique par version. |
| Préserver le consentement explicite de la session pour installation et nouvelle analyse, la lecture seule d'un projet valide et la séparation des fichiers locaux. | Aucun code décompilé dans Git, une sortie partagée ou un rapport. Ne publier que les références et descriptions autorisées. **MEASURED** pour une instruction lue sur le bon binaire, **DERIVED** pour l'interprétation d'un champ non nommé, **ASSUMED** pour une exécution sans observation. |

## 4. Alléger ce que lit l'agent et renforcer ce qui est vérifié

| Aujourd'hui | Décision proposée |
|---|---|
| **MEASURED** [CLAUDE.md](../CLAUDE.md) renvoie déjà à AGENTS. Le [guide d'orientation](../.claude/skills/wa-orientation/SKILL.md) reprend des listes et annonce neuf documents. Git recense 74 fichiers sous `documentation/`, archives comprises. | Garder une seule entrée commune, cible de 8 à 12 ko. Y conserver le périmètre, la langue, les preuves, les fichiers générés, les risques irréversibles, l'admission des sujets et le routage. Déplacer les détails par système. Retirer les nombres et versions que l'outil peut lire. |
| **MEASURED** La [télémétrie](WA_TLM_TELEMETRY_SYSTEM.md) §7 et le [revueur d'architecture](../.claude/agents/wa-architecture-reviewer.md) demandent encore des numéros par correctif. Le [guide de campagne](../.claude/skills/wa-campaign-checklist/SKILL.md) recherche les vérifications dans OPEN. | Relier toute nouvelle mesure à un comportement, une fréquence, un lecteur, un second signal et une condition de retrait. Préserver les anciennes clés de sauvegarde et l'interdiction de lire les mesures pour piloter le jeu. Sélectionner les vérifications dues selon la campagne et la version. |
| **MEASURED** [check_skill_refs.py](../tools/check_skill_refs.py) vérifie des chemins dans deux fichiers racine, les guides et les deux profils de revue. La leçon du 10 décembre sur la dernière région navale n'a pas d'entrée dédiée dans [l'index](../.claude/skills/wa-lessons-learned/references/lessons-index.md). | Étendre le contrôle aux index déplacés et vérifier les liens dans les deux sens. Conserver la recherche textuelle. Promouvoir une leçon reproductible en test si possible, avec lien vers son origine. |
| **MEASURED** Les [règles actuelles](../AGENTS.md) imposent deux revues simultanées et un seuil de 40 lignes dans certains cas. | Garder les deux revues durant le pilote. Ensuite, réserver leur obligation aux décisions partagées ou risquées. Conserver la possibilité de les demander ailleurs. Garder les avis de conflit bloquants. Remplacer le seuil en lignes uniquement si les essais retrouvent les mêmes risques. |

### Choisir les contrôles selon les effets du changement

| Portée | Travail attendu dans le modèle proposé |
|---|---|
| Lecture ou documentation | Répondre directement. Vérifier les références changées. Aucune ouverture automatique de sujet, aucun test du jeu sans question observable. |
| Modification locale isolée | Rechercher les lecteurs et appelants. Contrôler la syntaxe, les noms et le générateur concerné. Définir un cas positif et un témoin. Une incertitude sur la portée fait passer au niveau suivant. |
| Règle partagée, cadence, pays concerné, données générées, constantes ou réglage moteur | Vérifier les dépendances indirectes. Dérouler un cas historique et un cas divergent. Revues architecture et leçons, test console indépendant si pertinent, mesure de campagne si le résultat se manifeste dans le temps. Conserver les protections sur les classifications de pays, les fichiers remplacés et les politiques de construction. |
| Analyse ciblée d'une sauvegarde | Vérifier son identité et répondre au symptôme. Réutiliser les mesures compatibles existantes. Réserver la notation complète des cinq fondamentaux à une évaluation de campagne, avec résultat par version. Une donnée inaccessible reste « non vérifiée ». |

## 5. Rendre les signaux de validation exploitables

| Contrôle exécuté | Résultat et action proposée |
|---|---|
| [Suivi](../tools/check_worklist.py) | **MEASURED** 9 erreurs dont 7 retards, 1 dépassement et 1 en-tête absent dans [WA_TEST_cas_variants](../common/scripted_effects/WA_TEST_cas_variants.txt). Séparer le contrôle des scripts du rappel des preuves dues. Conserver la détection d'encodage. |
| [Constantes](../tools/check_constants.py) et [architecture](../tools/check_ai_layers.py) | **MEASURED** 3 écarts dans un même groupe de production et 8 erreurs d'architecture, dont 3 baisses du nombre d'écarts. Comparer les violations par règle, symbole et valeur sur une base Git connue. Un total inchangé peut masquer une nouvelle violation. |
| [Modèles de division](../tools/check_templates.py) et [noms de matériel](../tools/check_ai_equipment_names.py) | **MEASURED** Quatre erreurs de suffixe des quartiers généraux déjà indiquées dans AGENTS. Zéro erreur de nom sur 3 169 modèles de matériel. Conserver ces contrôles spécialisés. |
| [Documentation moteur](../tools/check_engine_docs.py) | **MEASURED** Sept alertes sur quatre chemins, dont trois écarts avec l'installation. Présenter le statut par document. Une copie incohérente ne peut pas justifier une conclusion actuelle. |
| [Références](../tools/check_skill_refs.py) | **MEASURED** Zéro référence morte dans l'espace local. Huit signalements sur une arborescence temporaire reconstruite avec les noms versionnés et les vrais guides. Ils visent le descripteur local et deux sorties de campagne [ignorées par Git](../.gitignore). Distinguer chemin versionné obligatoire, prérequis local et sortie à générer. |
| Reproductibilité | **MEASURED** Les six premiers contrôles donnent les mêmes totaux localement et sur un export Git temporaire des dossiers concernés à `9da2fd139a`. Les autotests du suivi, de l'architecture et des références passent. Ces résultats portent sur les outils et ne valident aucune partie. |

| Faille vérifiée | Correction et test de non-régression proposés |
|---|---|
| **MEASURED** Un faux fichier de test avec les quatre mots attendus dans un commentaire et un effet vide passe le contrôle actuel. [WA_TEST_templates](../common/scripted_effects/WA_TEST_templates.txt) regroupe plusieurs points d'entrée et des fonctions auxiliaires. | Vérifier les véritables entrées de mesure et l'ordre du contrôle de contexte. Les commentaires et les fonctions auxiliaires seules ne satisfont pas le contrat. Conserver la marche indépendante du calcul testé, le témoin faux et l'événement dédié. |
| **MEASURED** [read_harness_log.py](../tools/read_harness_log.py) propose trois interpréteurs. Sans interpréteur, une lecture réussie peut rendre le code zéro avec un contexte invalide. La [leçon du 8 septembre](../.claude/skills/wa-lessons-learned/references/lessons-log.md) décrit deux essais invalides entre deux démarrages propres sur 1.19.2. | Séparer « journal lu », « contexte valide » et « critère réussi ». Rejeter preuve ancienne, pays erroné, contexte absent ou contradictoire. Vérifier le vecteur attendu, pas la simple présence du mot STOP qui figure aussi dans les consignes. Après rechargement à chaud, demander un démarrage propre. L'exécution du test reste au propriétaire. |
| **MEASURED** Pour `scripted-landing-support`, WORK 45–72 consigne un premier essai au contexte valide avec demande absente, puis un second essai concluant. Le [générateur](../tools/gen/gen_ai_landing_support.py) écrit maintenant une valeur explicite. | Ajouter un test du résultat généré pour ce cas. Conserver la preuve en jeu. Importer seulement la synthèse datée et le lien vers la preuve brute locale. Une commande partagée peut produire des verdicts différents selon le critère. |

## 6. Déploiement réversible

| Ordre | Lot et livrable | Condition pour passer au suivant |
|---|---|---|
| 1 · Référence | Figer les cas témoins, ajouter les essais négatifs et un état moteur en lecture seule. Conserver les règles existantes. | Reproduire les totaux de la section 5 à version identique. Un mauvais binaire, un faux en-tête et une preuve périmée ne peuvent produire de réussite. |
| 2 · Suivi | Lire l'ancien WORK sans l'écrire. Extraire les titres des deux sections, relever les obligations dans les textes, isoler les ambiguïtés. Essayer les vues sur espionnage, débarquements et défense des dépôts soviétiques. | À la révision de référence, retrouver 58 titres et les 11 lignes de clôture séparément. Rendre visibles les sept retards et les obligations cachées. Aucun reclassement automatique. Refaire le relevé sur les évolutions survenues depuis l'audit avant bascule. |
| 3 · Contrôles | Réunir la sélection des contrôles dans une commande Python. Partir des modifications locales, indexées et nouvelles, puis ajouter les lecteurs et produits des générateurs. Si une dépendance reste inconnue, lancer le contrôle complet. | Comparer sélection et exécution complète sur les mêmes changements. Toute nouvelle erreur manquée suspend l'allègement. Inclure un échange de deux violations à total constant. Ne jamais relever automatiquement les seuils. |
| 4 · Consignes | Alléger AGENTS, synchroniser diagnostic, tests, campagne et revues. Relever les difficultés de lecture et les erreurs pendant les sessions ordinaires. | Aucune régression critique attribuable aux nouvelles consignes. Les preuves attendues sont retrouvées sans lecture intégrale de WORK ou du journal des leçons. |
| 5 · Bascule | Remplacer le suivi manuel une seule fois après comparaison. Archiver la version source avec sa révision. Faire fonctionner la vue sur deux sessions simultanées et une vraie campagne compatible. | Aucune perte de preuve ou écriture concurrente sur un tableau partagé. En cas d'écart, garder l'ancien flux et réintégrer uniquement les nouvelles décisions documentées. Ne jamais restaurer tout le dépôt. |

### Validation pendant le travail habituel

**Décision du 17 décembre 2026. Abandonner la comparaison dédiée de modèles.**
Le pilote observe uniquement les sessions de développement et les campagnes déjà prévues.
La performance relative des modèles reste inconnue.

| Étape | Critère de revue |
|---|---|
| Référence locale | Conserver le suivi et la liste de campagne avec les modifications locales. Une nouvelle initialisation ne peut pas écraser cette référence. |
| 5 à 10 sessions réelles | Relever les erreurs imputables au harnais au fil des travaux. Exclure les discussions, les tests fictifs et la maintenance du pilote. |
| Deux sessions simultanées | Comparer les versions de départ et les résultats sur deux sujets distincts. Vérifier que les deux contributions et leurs obligations de test subsistent. Deux horaires qui se croisent sont un indice. |
| Prochaine campagne compatible | Vérifier la révision, la version du jeu et les extensions. Examiner les cinq contrôles fondamentaux, les sujets concernés et les essais console en attente. Un résultat absent reste inconnu. |
| Bascule | Examiner les alertes, y compris les clôtures légitimes. Exiger zéro perte de preuve et zéro régression critique avant décision explicite. En cas de défaut, garder le suivi actuel et ajouter un test de reproduction. |

## 7. Vérifications initiales avant le lancement en conditions réelles

| Vérification | Résultat |
|---|---|
| [Commandes disponibles](../tools/README.md) | **MEASURED** Les vues de suivi, de compatibilité moteur et de sélection des contrôles sont disponibles dans [wa.py](../tools/wa.py). Le suivi se lit dans le fichier de travail ou à une révision Git donnée. Les états écrits gardent leur sens original. |
| Reprise de l'historique | **MEASURED** Le lecteur a parcouru les 252 versions de la section 1 sans erreur de format après correction des dates annotées. Sur la révision auditée, il retrouve les 58 titres, les 11 clôtures et les 7 retards. Les dossiers espionnage, débarquements et dépôts soviétiques ont été relus avec la vue détaillée. Le texte libre fournit des pistes à relire. Aucune validation automatique. |
| Consignes | **MEASURED** La racine contient 11 671 octets après déplacement de la référence. La partie qui commence par « Repository Structure », y compris les règles d'édition et la matrice, est identique à celle de la révision initiale. La double revue et le test en jeu par le propriétaire restent requis. |
| Tests | **MEASURED** 108 tests réussis dans le dossier des tests Python, dont 15 [cas du pilote](../tools/tests/test_harness.py). Le contrôle des références et les autotests du suivi et de l'architecture passent. |
| Contrôle complet | **MEASURED** Sur 21 commandes, six renvoient un échec. Suivi combiné 9 erreurs, documents moteur 7, constantes 3, architecture 8, modèles de division 4. Le [générateur de suivi des bonus](../tools/gen/gen_research_bonus_tracking.py) signale aussi un fichier à régénérer, [air_techs.txt](../common/technologies/air_techs.txt). Aucune correction de jeu dans ce pilote. |

## 8. Démarrage du suivi en conditions réelles

| Élément | État au lancement |
|---|---|
| Point de départ | **MEASURED** La commande `python tools/wa.py pilot --init` a enregistré la révision `c91ee5290a` et les versions locales de WORK et de la liste de campagne. La campagne `44bfcf29` figure déjà dans la référence. |
| Limite de travail | **MEASURED** Le contrôle compte désormais les trois sujets dont le titre porte OPEN. Les sept demandes de test en retard restent des erreurs. Le contrôle de l'en-tête du test CAS reste en échec. Aucun sujet reclassé. |
| Observations | **MEASURED** Au lancement, aucune session terminée et aucune nouvelle campagne. [Le guide des commandes](../tools/README.md) décrit le suivi local et les vérifications manuelles. Les résultats restent hors Git. |
