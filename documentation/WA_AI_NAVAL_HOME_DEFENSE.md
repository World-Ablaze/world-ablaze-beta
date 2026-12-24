# Défense maritime du territoire national

**DERIVED — Une même logique peut choisir les mers à défendre pour toute IA côtière.** La carte de WA et les conditions du jeu permettent de produire des demandes régionales.

**ASSUMED — Le choix du port, le départ des renforts et leur arrivée avant la fin du combat restent à démontrer en jeu.** Ce sont les trois mesures qui décident de la suite.

| Décision | Portée |
|---|---|
| Sujet | `naval-home-defense` · Proposition technique du 21 décembre 2026 · référence locale `48fbc57507`, HOI4 1.20.2.1. Aucun changement de comportement livré. |
| Priorités | A. Concentrer localement la marine. B. Réduire certaines demandes extérieures. C. Donner à l'aviation la même information géographique. |
| Premier essai | Une mer sélectionnée, une demande de domination à 100, aucune réduction extérieure. Valider le déplacement réel avant de multiplier les stratégies. Comparer ensuite A, A+C et A+C+B. |
| Vérification hors jeu | [Sonde Python reproductible](naval_home_defense_probe.py). Les étiquettes **MEASURED**, **DERIVED** et **ASSUMED** distinguent lecture directe, déduction et hypothèse à vérifier. Toutes les valeurs proposées pour la défense sont expérimentales. |

## 1. Ce que l'on cherche à changer

| Preuve | Conséquence pour la conception |
|---|---|
| **MEASURED** Partie GER `60714160-b9e0-476c-aced-43619546a783`, sauvegardes des 17, 20, 23 et 28 juillet 1940. Le 17, la région 365 porte 95,04 % de domination allemande. Le signal britannique de perte de cette mer est daté du 1er juillet. | Tester une réaction avant la perte d'un territoire. La date d'un indicateur temporaire ne prouve pas seize jours de contrôle continu. |
| **MEASURED** Les 17 et 20, dans les ordres navals, 2511 cible 17217. Les 59 navires basés à Liverpool ont encore 7 puis 11 provinces à parcourir. Dernier combat enregistré le 2 juillet. Les 55 navires de La Valette restent affectés à 269. | Mesurer séparément la cible, la base, la route, la présence et l'entrée en combat. Le nombre national de navires ne mesure aucune de ces étapes. |
| **DERIVED** Les identifiants des 26 divisions allemandes se retrouvent à terre le 23. Le bilan global du 28 rattache 14 destroyers britanniques coulés aux deux combats observés. | Critère opérationnel pour ce scénario, empêcher le départ ou engager la couverture ou les transports avant la fin de la traversée. Mesurer aussi les pertes et les ports pris. Un succès terrestre seul ne valide pas A. |
| **ASSUMED** La révision exacte du mod du testeur et la décision du moteur entre deux sauvegardes restent inconnues. | Écarter toute conclusion causale fondée sur le seul choix de Liverpool. Le 17 convient à l'urgence. Pour la prévention, reprendre la partie avant le 1er juillet. |

## 2. Contrat de faisabilité

| Besoin | Preuve et limite | Décision |
|---|---|---|
| Relier terre et mer | **MEASURED** [Générateur maritime](../tools/gen/gen_naval_sea_control.py#L136), 180 régions avec terrain naval, 150 avec rivage, 822 couples et 554 États côtiers. **DERIVED** 202 de ces États touchent plusieurs mers. | Générer les relations à partir de la carte. Garder les identifiants littéraux dans les stratégies. |
| Reconnaître la menace | **MEASURED** Jeu installé, `documentation/triggers_documentation.md`, rubriques `has_enemy_naval_control`, `has_naval_control`, `has_naval_invasion_against_state`. La dernière condition interroge le pays qui lance l'opération et accepte un État et `activated`. | Interroger le défenseur pour la mer et chacun de ses ennemis pour l'ordre activé. Ignorer la préparation secrète. L'ordre nomme une cible terrestre, sans exposer la route. |
| Mesurer la capacité | **MEASURED** Jeu installé, `dynamic_variables_documentation.md`, rubrique `num_ships_with_type`. [WA compte déjà ces catégories](../common/scripted_effects/WA_AI_NAVAL_posture_effects.txt#L94). Le jeu fournit aussi `ships_in_area` et `ships_in_state_ports`. | Employer le nombre national d'escorteurs comme indice de capacité. Tester séparément la signification de `area`, les navires comptés et le transit avant d'en faire une mesure de force locale. |
| Obtenir une présence | **MEASURED** Jeu installé, `common/ai_strategy/_documentation.md`, rubrique `naval_dominance`, région ou zone IA et valeur de 0 à 100. [Les priorités WA](../common/ai_navy/goals/goals_generic.txt#L19) vont de 10 à 50 pour la domination et de 5 à 16 pour la défense côtière. | Une valeur de 100 est une demande. Aucun ordre direct à un amiral, aucune garantie de transfert de Malte ou de choix de Rosyth. Écarter les anciens leviers de base et de seuil de mission. |
| Couvrir la flotte | **MEASURED** [Spécification militaire, §3](WA_AI_MILITARY_SYSTEM.md#L66) et [réglages aériens](../common/defines/05_defines.lua#L1308). La priorité classe les demandes existantes. Révision configurée tous les deux jours, 15 régions considérées. | Compter les avions effectivement en mission, distinguer chasse et attaque navale. Ni réservation d'escadrilles ni promesse de portée. |
| Réaffecter la flotte entre océans | **DERIVED** L'inventaire de `naval_owners()` ne trouve que six mers avec une demande explicite hors soutien aux débarquements. Aucun de ces réglages ne désigne la flotte à déplacer. | B réduit des priorités identifiées. Retirer de la première version la promesse d'un rappel par bassin, d'un pourcentage de navires ou d'une protection garantie de l'autre océan. |

## 3. Architecture commune

| Couche | Responsable proposé | Entrée et sortie |
|---|---|---|
| Déclaration | [Constantes navales](../common/script_constants/wa_ai_naval.txt), groupe `home_defense` | Seuils, temporisation et poids. Le générateur lit les valeurs et écrit des nombres dans les stratégies. Enregistrer les valeurs reproduites dans [le registre](../tools/constants_registry.json). Aucune liste de pays. |
| Observation | `WA_AI_NAVAL_HOME_is_*` et `WA_AI_NAVAL_HOME_has_*` dans les déclencheurs navals | Faits actuels en pays ou État. La carte lie une mer à ses États. Propriété, territoire national, contrôle, guerre et capacités sont lus en partie. |
| Décision | `WA_AI_NAVAL_HOME_should_*` et `WA_AI_NAVAL_HOME_can_*` | Éligibilité, niveau, demande réalisable, priorité face aux autres missions. Les décisions lisent les observations et les constantes. |
| Consommation | `WA_AI_NAVAL_HOME_update` appelé par [le passage quotidien](../common/on_actions/WA_AI_misc_on_actions.txt#L12), stratégies `WA_AI_NAVAL_DEFAULT_home_defense_generated` | Le pays calcule et publie ses régions choisies. Les stratégies navales et aériennes maritimes lisent les décisions. Chaque bloc porte `abort_when_not_enabled = yes`. |
| Vérification | `WA_TEST_explain_naval_home_defense` et tests du générateur | Journaliser les entrées, la sélection et les motifs de refus. Aucun compteur de « sorties » déduit d'un ordre. Aucune nouvelle écriture de télémétrie dans le premier essai. |

**MEASURED** — Le [balayage existant](../common/scripted_effects/WA_AI_NAVAL_posture_effects.txt#L54) vise les grandes puissances en guerre une fois par mois. Le [générateur](../tools/gen/gen_naval_sea_control.py#L151) compte comme côte perdue tout rivage contrôlé. Les indicateurs durent 40 jours.

**DERIVED** — Conserver ce calcul pour ses lecteurs actuels. Une alerte nationale quotidienne doit distinguer une conquête lointaine d'une côte possédée et nationale, et rester utilisable par un petit pays.

### 3.1 Géographie, calculée hors du jeu

| Étape | Contrat |
|---|---|
| Source | Réutiliser `build()` de [gen_naval_sea_control.py](../tools/gen/gen_naval_sea_control.py#L136). Inverser les 822 couples en listes d'approches par État. Aucun identifiant de pays ou de mer écrit à la main dans les règles. |
| Contrôle indépendant | **DERIVED** [Le calcul des plages](../tools/gen/gen_ai_landing_support.py#L95) retrouve les 822 couples et en ajoute 19. Les sept régions supplémentaires 316–319 et 323–325 n'ont pas de `naval_terrain`. Conserver cette différence dans le rapport. Pas de demande de domination sur ces sept régions sans validation dans le jeu. |
| Cas japonais | **MEASURED** Le Kantō 282 touche 90 dans la carte navale et 90 plus 318 dans celle des plages. Ne pas détourner une demande vers la baie de Tokyo sur la seule foi de la géométrie. |
| Frontières | Comparer les deux cartes après chaque changement. Signaler toute plage sans mer exploitable et toute nouvelle différence. Conserver les liens multiples. Un port dans un État à deux façades ne localise pas le port sur l'une d'elles. |

### 3.2 Entrées de la décision, en partie

| Objet | Règle proposée |
|---|---|
| Défenseur D | IA en guerre, existante et non capitulée. Accepter toute taille de pays et toute faction. Si D sort du périmètre, vider l'état publié. Une IA sans flotte peut encore demander une couverture aérienne. |
| T1, côte vitale | État possédé et national pour D, contenant la capitale ou concentrant au moins dix usines civiles ou dix militaires. Les tests de bâtiments sont en portée État. Seuil à calibrer. |
| T2, côte nationale | Tout autre État possédé et national. Inclure les îles sans liaison terrestre à la capitale. Distinguer une côte encore tenue d'une côte récemment perdue. |
| T3, base éloignée | État possédé, contrôlé et non national avec base navale de niveau au moins 5. Peut recevoir une demande locale, sans déclencher le retrait des engagements extérieurs. **MEASURED** [Hawaï au départ](../history/states/629-Hawaii.txt#L7) appartient aux USA, avec territoire national HAW et port de niveau 10. |
| Hors périmètre | Simple occupation étrangère, autre colonie, État intérieur. Pas d'alerte nationale. Une côte nationale entièrement occupée depuis longtemps ne doit pas entretenir une urgence indéfinie. |
| Portée des conditions | D reste le pays racine de l'évaluation quotidienne. Pour chaque État S, lire `is_owned_by`, `is_core_of`, `is_controlled_by` par rapport à D. Interroger les ennemis depuis D avec `any_enemy_country`. Dans ce bloc, l'acteur est l'ennemi et S est un identifiant littéral généré. Tester le pays racine et le pays courant dans la console. |

### 3.3 Niveaux et localisation

Appliquer la première condition satisfaite, dans cet ordre. Tous les niveaux ci-dessous sont des hypothèses de conception.

| Niveau | Condition par couple État S et mer R |
|---|---|
| 4 · débarquement | Un ennemi a un ordre activé vers S ou le contrôle côtier vient de basculer au profit d'un ennemi après une alerte maritime. Pour une seule façade, retenir R. Pour plusieurs, retenir les mers contrôlées par l'ennemi. Seulement si cet ensemble est vide, retenir celles où une présence hostile est confirmée. |
| 3 · mer perdue | D constate directement `has_enemy_naval_control = R` au contact d'une côte éligible. Aucun port ennemi voisin requis. |
| 2 · contestation | Une présence hostile en mer a été validée et aucun camp ne contrôle R. Si le test de présence reste ambigu, désactiver ce niveau. L'absence de contrôle ami seule ne vaut pas présence hostile. |
| 1 · exposition | Un ennemi contrôle un État côtier avec port sur le pourtour de R. Indice géographique faible, sans inférence sur la portée ni sur le lieu exact du port. Ne réduit jamais une demande extérieure. |
| 0 · veille | Aucune des conditions précédentes. |

| Cas limite | Décision |
|---|---|
| Route inconnue | Une invasion visant un État à plusieurs façades sans indice marin donne une alerte terrestre certaine et une route inconnue. Conserver les scores maritimes de base, journaliser l'ambiguïté. Ne pas attribuer automatiquement le niveau 4 à toutes les mers. |
| Apparition scriptée ou attaque terrestre | Une bascule de contrôle observée seule ne prouve pas un débarquement. Mémoriser par État le contrôle précédent et la menace marine contemporaine. Un changement de contrôleur sans ordre ni menace maritime reste hors niveau 4. Une apparition entre deux passages peut échapper à la détection. |
| Démarrage et reconquête | Au premier passage, initialiser les contrôles sans inventer de bascule. Reconstruire les côtes possédées après transfert. Après perte complète, conserver seulement la réaction temporaire déjà acquise. Un nouvel ordre contre un État entièrement perdu ne renouvelle pas l'urgence. |

## 4. Sélection et durée

**ASSUMED** — Les plafonds suivants limitent les demandes de WA. Le moteur conserve la répartition des navires.

| Moyens de surface | Régions navales demandées |
|---|---:|
| Aucun escorteur disponible au décompte national | 0 |
| 1 à 24 escorteurs | 1 |
| 25 à 74 | 2 |
| 75 à 149 | 3 |
| 150 et plus | 4 |

Utiliser la catégorie nationale `screen` (bâtiments légers d'escorte) comme approximation. Vérifier son contenu pour les frégates de WA. Le compte inclut potentiellement des navires lointains ou en réparation. Pour l'air, sélectionner indépendamment les deux premières mers éligibles si chasse ou aviation d'attaque navale déployée. Respecter la désactivation de l'IA aérienne. Ne pas exiger les bombardiers stratégiques du [soutien offensif](../common/scripted_triggers/WA_AI_LANDING_support.txt#L28).

### Algorithme à traduire en effets générés

```text
pour chaque défenseur D
    remettre les variables de travail à zéro
    pour chaque État côtier éligible S
        évaluer l'invasion une fois pour S
        pour chaque approche R de S
            calculer le couple (menace, importance de S)
            garder le meilleur couple entier pour R
    appliquer le maintien temporaire limité aux urgences
    pour chaque domaine, filtrer les demandes interdites ou impossibles
    classer par menace, importance, sélection précédente, puis identifiant croissant
    retenir les K premières régions distinctes de chaque domaine
    arbitrer les demandes concurrentes et publier les décisions
    effacer les anciens choix et les variables temporaires
```

| Mise en œuvre | Détail |
|---|---|
| Classement | Garder ensemble le niveau et l'importance du même État. Une invasion de T2 et une exposition de T1 sur la même mer ne forment pas une invasion de T1. Pour éviter un tri dynamique, générer quatre positions temporaires ordonnées, avec décalage lors d'une insertion. Parcourir chaque mer une fois après agrégation. |
| Coût | Premier prototype sans cache. Au plus 554 tests d'éligibilité des États par pays examiné, 822 couples géographiques distincts avant répétition des conditions internes. Éviter la boucle sur les ennemis pour les États non éligibles. Mesurer le temps réel en partie avant généralisation. Si trop coûteux, préparer un index des côtes et l'invalider au changement de contrôle ou de propriété. |
| Données persistantes | Pays D, choix par domaine, identifiants de mers, niveau antérieur, États précédemment tenus et indicateur d'urgence par couple S–R. Les conditions générées comparent les positions aux identifiants littéraux. Réinitialiser les indicateurs temporisés avec `value = 1` et `days = 7`. À la perte de propriété, retirer uniquement les couples concernés. Purger tout à la paix, à la capitulation ou au passage humain. Placer ce nettoyage en dehors de la condition IA, sur les pays portant le marqueur d'activité du système. |
| Sortie | Renouveler seulement avec une preuve actuelle de niveau 3 ou 4. Après disparition, maintenir au niveau 3 pendant le reliquat. La seule présence d'un port ennemi ne prolonge pas le maintien. Au rechargement, conserver la date d'expiration sans accorder sept jours supplémentaires. |

| Chronologie proposée | Décision WA | Action du jeu |
|---|---|---|
| Jour 0, dernier constat de niveau 4 | Demande maximale, indicateur renouvelé. | **ASSUMED** Délai de création et de réaffectation navale inconnu. |
| Jour 1, plus d'ordre ni de contrôle ennemi | Maintien à 3, aucune prolongation. | **MEASURED** Le réglage aérien est de deux jours. **ASSUMED** Phase de révision et transfert des avions inconnus. |
| Premier passage après expiration, vers le jour 7 | Recalcul depuis les conditions actuelles. Un simple port adverse ramène à 1. | **ASSUMED** Mesurer la désactivation effective et le retour des forces. Vérifier l'ordre entre expiration et passage quotidien. |

## 5. Arbitrage des trois priorités

### A. Une seule demande navale par pays et par mer

| Menace | T1 | T2 | T3 |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 60 | 40 | 0 |
| 2 | 80 | 70 | 40 |
| 3 | 100 | 90 | 60 |
| 4 | 100 | 100 | 80 |

**MEASURED** — [Le générateur du soutien offensif](../tools/gen/gen_ai_landing_support.py#L287) récupère les conditions des autres demandes de domination, sans comparer leur valeur. [Il exclut ensuite le soutien](../tools/gen/gen_ai_landing_support.py#L471) dès qu'une autre demande peut s'activer. L'injection en mémoire d'une condition supplémentaire en 365 reproduit l'exclusion.

**DERIVED** — Ajouter directement le tableau affaiblirait une opération à 100 lorsqu'une défense à 40 est active. Corriger l'arbitrage dans les sources des générateurs avant de livrer des valeurs intermédiaires.

| Ordre | Contrat sans dépendance circulaire |
|---|---|
| 1 | Calculer séparément les demandes brutes éligibles de débarquement, de défense et de corridor. Pour le débarquement, inclure la réservation, la capacité et les interdictions de sécurité. Exclure la vérification des autres demandes de cette étape. |
| 2 | Respecter les interdictions de sécurité telles que `med_is_lost`. Conserver les évitements non classés et les signaler. Le premier essai laisse intact le [refus de combattre en infériorité](../tools/gen/gen_naval_sea_control.py#L194). Une petite flotte sans information vérifiée sur l'adversaire ne reçoit aucune levée automatique. |
| 3 | Choisir le maximum des trois valeurs autorisées. À égalité, débarquement, puis défense, puis corridor. Chaque décision finale lit uniquement des faits et les valeurs brutes. Émettre un seul bloc actif par valeur et région. Échouer à la génération si un nouveau producteur n'est pas classé. |
| 4 | Conserver les compensations d'évitement liées au bénéficiaire du débarquement, indépendamment du gagnant. [Le mécanisme actuel](../tools/gen/gen_ai_landing_support.py#L493) utilise la demande brute. Interdire toute deuxième compensation pour une même règle. Tester notamment 29, 68, 249 et 365. |

### B. Réduire les demandes extérieures sans affaiblir une défense locale

| Règle | Application proposée |
|---|---|
| Déclenchement | Une côte T1 ou T2 en urgence, une mer sélectionnée et une capacité navale éligible chez D. Une base T3, une simple exposition et une alerte exclusivement aérienne ne retirent aucune demande. |
| Décision commune | Chaque demande maritime extérieure déclare sa fonction, sa mer et son importance. Vérifier d'abord si elle protège aussi une côte nationale du bénéficiaire. Si oui, ne pas la réduire. Politique identique pour tous les pays. |
| Premier essai | Réduire uniquement une demande extérieure explicitement classée secondaire, de 100 à 50 en urgence et à zéro en invasion. Ne toucher ni à l'accès maritime, ni aux escortes, ni aux opérations déjà lancées. Évaluer séparément l'assouplissement de l'attraction négative d'évitement. |
| Inventaire | **MEASURED** [Gibraltar](../common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt#L337) demande 70 en 249 et 68, [Alexandrie](../common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt#L609) demande 100 en 69 et 327, [les détroits](../common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt#L634) demandent 100 en 269 et 29. Séparer les régions d'un même bloc pour ne pas supprimer l'autre demande. |
| Limite | **DERIVED** En l'absence de demande extérieure identifiée, B ne retire rien. Les USA, le Japon et l'Italie bénéficient toujours de A et C. B ne commande pas les objectifs autonomes du moteur. Si deux côtes américaines sont menacées, elles concourent directement pour les places. Vérifier en partie si la flotte change d'océan malgré cette politique. |

### C. Priorité aérienne sur les mers sélectionnées

| Cas | Application proposée |
|---|---|
| Niveaux 0 à 4 | Respectivement 0, +25 000, +75 000, +150 000 et +250 000. Stratégies navales du domaine aérien maritime. Aucun changement global des réglages. |
| Concurrence | Ne retenir que le plus fort des deux bonus nouveaux de soutien offensif et de défense sur une même région. Préserver les règles de protection du territoire. Vérifier les pénalités existantes, notamment [−500 000 en Manche après invasion](../common/ai_strategy/WA_AI_NAVAL_FACTION_ALLIES.txt#L124). Une telle pénalité peut neutraliser la demande. La réexaminer séparément avant d'étendre l'essai à la Manche. |
| Résultat nul | Comparer besoin moteur, avions déployés, bases à portée, missions en cours et pertes. Si la priorité existe sans départ, rechercher le facteur limitant avant d'augmenter le bonus. Aucun bonus ne doit constituer une mesure de sorties. |

## 6. Vérification et décision de livraison

| Test reproductible depuis la racine | Résultat de conception |
|---|---|
| `python documentation/naval_home_defense_probe.py` | **MEASURED** Six liaisons de référence vérifiées sur les deux cartes. Le générateur réel produit la condition d'exclusion attendue en 365 lors de l'injection en mémoire. **DERIVED** Trois exemples de localisation, cinq transitions d'alerte, huit sélections et six arbitrages passent en Python. Les conditions de guerre, d'alerte et de capacité de ces exemples sont synthétiques. |
| `python tools/gen/gen_naval_sea_control.py --dry-run` puis `--check` | **MEASURED** Trois sorties existantes en phase avec la carte. |
| `python tools/gen/gen_ai_landing_support.py --check` | **MEASURED** 78 définitions actives, 90 groupes, aucun fichier divergent. |
| Portée | **ASSUMED** Traduction en script du jeu, coût quotidien, durée des indicateurs, priorités réellement actives et comportement des navires à valider. Les tests Python ne simulent ni les batailles ni le moteur de décision. |

| Essai à exécuter avant livraison | Observation qui invaliderait la conception |
|---|---|
| Royaume-Uni, Yorkshire 130 et mer 365 | La bonne région est choisie, mais 2511 repart toujours de Liverpool et manque les deux contacts. Suspendre l'extension et étudier le choix de base. |
| Japon, Kantō 282 et mer 90 | Une alerte transocéanique est ignorée faute de port ennemi voisin, ou une demande est envoyée uniquement en 318. |
| USA, Californie 378 et New York 834 | Deux menaces et deux places ne produisent pas 89 et 54. Refaire le test avec Hawaï seule, qui ne doit pas provoquer un retrait national. |
| Italie, Sicile 1032 | Les trois mers passent simultanément au niveau 4 avec pour seule preuve l'ordre visant l'État. Rejouer après changement de propriétaire et de faction, puis avec la région 29 déjà demandée par un débarquement. |
| Petit pays et pays sans flotte | Le premier reste exclu parce qu'il n'est pas majeur, ou le second reçoit des ordres navals et perd la possibilité d'une défense aérienne. |
| Paix, reprise de sauvegarde, perte de contrôle, port adverse toujours présent | L'urgence reste active sans menace, se réinitialise à chaque chargement ou prend une perte terrestre pour une nouvelle invasion. |
| Mesure de coût | Comparer plusieurs mois à vitesse identique sur la même machine, avec et sans le passage quotidien. Examiner séparément le coût des conditions d'invasion, des choix de régions et des stratégies générées. |

| Passage à l'implémentation | Critère |
|---|---|
| Générateurs | Extraire les demandes brutes avant les conditions finales. Générer la défense depuis la carte et les constantes, régénérer le soutien offensif, puis vérifier les deux sorties et l'absence de cycle. Ne jamais modifier les fichiers générés à la main. |
| Revue | Les deux relectures de conception signalent l'arbitrage offensif, la sortie d'urgence, les pays non majeurs et la mesure des missions. Répéter les revues sur le diff réel avec les vérifications des couches, constantes et scripts. |
| Console | Fournir le test `WA_TEST_*` avec le premier changement de comportement. Afficher pays, état, mer, motif, menace brute et maintenue, capacités, demandes concurrentes, gagnant et refus. Comparer à `imgui show ai_navy` si accessible, puis aux sauvegardes. Rester en attente de test tant que le propriétaire n'a pas transmis le résultat. |
| Campagne | Deux témoins inchangés, deux dates au minimum par variante, mêmes ordres et même version. Journal toutes les six heures autour d'un contact. Comparer domination, patrouilles, bases, entrée en combat, avions en mission, convois, pertes, ports et effets ailleurs. Si l'écart est dans la dispersion des témoins, laisser l'effet causal en **ASSUMED**. |
