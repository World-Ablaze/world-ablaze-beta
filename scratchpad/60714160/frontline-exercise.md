# Fall Gelb · Exercices français avant la déclaration

**MEASURED** Le 17 avril 1940 à 04 h, six des douze divisions à Sedan ont une organisation nulle et un compteur d’entraînement à 24. Aucune des trente divisions en face du territoire allemand ne présente ces signes.

| Source | Périmètre |
|---|---|
| **MEASURED** Sauvegarde transmise | `GER_1940_04_17_04.hoi4`, partie `60714160-b9e0-476c-aced-43619546a783`, GER humain, normal, world-ablaze-beta, Operation Postern 1.20.2.1.0f3f (4fde). SHA-256 du fichier décompressé `4882cfa7c0719a2366436836c7ce847577f16730d80b339d2edd1abe243262a1`. |
| **MEASURED** Diplomatie de la sauvegarde | FRA et GER en guerre depuis le 28 octobre 1939 à 11 h. FRA garantit BEL et LUX. GER n’est en guerre ni avec BEL ni avec LUX. Aucun Français engagé dans les neuf combats terrestres à cet instant. |
| **MEASURED** Mod local `1824585920` | `common/decisions/GER.txt:847–963`, décision humaine `GER_gelb`. Les déclarations conditionnelles contre BEL, HOL et LUX figurent dans l’effet immédiat. Aucun ordre d’exercice dans cette décision. La date du 10 mai figure dans la pondération IA. |
| **ASSUMED** Limite | La révision du mod, les extensions et l’exécutable exact du testeur restent à confirmer. Aucune mesure après le clic. |

## Relevé avant le clic

| **MEASURED** Source dans la sauvegarde | Lecture |
|---|---|
| `theatres → orders_group → training=yes` | Distinguer le groupe d’armées et l’armée de chaque division. Un ordre au niveau supérieur ne suffit pas à compter les divisions qui s’exercent. |
| `experience_status → xp_by_template` | Rattacher `training=24` à l’identifiant de division. Ne pas interpréter le 24 comme une durée vérifiée. Croiser avec l’organisation individuelle. |
| `provinces`, `states` et carte des connexions du mod | Secteurs exclusifs. Compter 11502 côté allemand et Metz côté belge. Les deux bordent aussi le Luxembourg. |

| **MEASURED** Lieu | Présentes | Ordre du groupe | Ordre de l’armée | Compteur à 24 | Organisation nulle |
|---|---:|---:|---:|---:|---:|
| Front allemand, 549 | 6 | 1 | 0 | 0 | 0 |
| 678 | 5 | 0 | 0 | 0 | 0 |
| 3629 | 4 | 0 | 0 | 0 | 0 |
| 6529 | 4 | 0 | 0 | 0 | 0 |
| 9503 | 7 | 0 | 0 | 0 | 0 |
| 11502 | 4 | 0 | 0 | 0 | 0 |
| Intérieur, 1346 | 1 | 0 | 0 | 0 | 0 |
| Metz, 9559 | 7 | 6 | 4 | 0 | 0 |
| Dunkerque, 575 | 5 | 4 | 3 | 1 | 1 |
| 3447 | 4 | 4 | 3 | 1 | 1 |
| Sedan, 3560 | 12 | 10 | 9 | 6 | 6 |
| 5291 | 4 | 4 | 4 | 1 | 1 |
| 9472 | 6 | 4 | 3 | 1 | 2 |
| Lille, 11483 | 5 | 5 | 3 | 2 | 2 |
| 11606 | 8 | 6 | 5 | 0 | 1 |
| Ailleurs | 22 | 21 | 21 | 11 | 13 |
| Total FRA | 104 | 65 | 55 | 23 | 27 |

| Contrôle | Constat |
|---|---|
| **MEASURED** Dénombrement | 104 divisions déployées, 104 identifiants uniques affectés. Le compteur secondaire `wa_tlm_comp_div_total` indique 103. La cause du décalage n’est pas établie. |
| **DERIVED** Somme des lignes | 30 au contact de l’Allemagne + 51 côté belge + 1 à l’intérieur de l’état 28 + 22 ailleurs = 104. Côté belge, deux des quatorze divisions à zéro n’ont pas le compteur à 24. |
| **MEASURED** Cas témoin | En 549, la division 32478 du groupe 3 appartient à l’armée 14 sans ordre d’exercice. Organisation 61,10. Au contact allemand, les organisations vont de 26,32 à 61,10. À Metz, elles vont de 32,98 à 37,91. |

## Pourquoi le seuil de combat ne protège pas ce départ

| Source locale | Résultat |
|---|---|
| **MEASURED** HOI4 1.20.2.1, SHA-256 `d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe` | Le projet local correspond au jeu installé. La fenêtre `ai-strategy`, onglet `Training`, expose la part des divisions engagées, la capitulation et les signaux de guerre imminente (`141b88d00.c:66–69`, `141b8cbd0.c:98–174,195–234`). |
| **MEASURED** `141124850.c:18–33`, `141af1830.c:22–98`, `141af12c0.c:75–79,147–206` | Le seuil national est franchi si la proportion de divisions au combat le dépasse strictement. D’autres conditions peuvent arrêter les exercices. Sans arrêt global, il reste des décisions par armée, avec des contrôles de ravitaillement, d’équipement et d’expérience. |
| **MEASURED** `common/defines/05_defines.lua:513,1442–1444` | WA fixe `TRAINING_ORG` à 0, les seuils d’équipement à 90 % et 85 %, et le seuil de combat à 5 %. |
| **DERIVED** À partir de 104 divisions et 0 engagée | Avec cet effectif, 5/104 reste sous 5 % et 6/104 dépasse 5 %. Même avec un seuil réglé à 0 %, 0/104 ne le dépasse pas. Cette comparaison ne prouve pas quelle branche a tourné dans la partie. |
| **DERIVED** Risque d’une modification globale | Le même seuil sert aussi à la sélection des critères de déploiement (`14139ecc0.c:49–66`). Changer le seuil concernerait toutes les IA. Changer l’organisation d’exercice toucherait aussi les joueurs. |
| **ASSUMED** Hypothèse à tester | Un signal de guerre imminente pourrait suspendre les exercices avant l’ouverture du front. Rien ici ne prouve que préparer une guerre contre un ennemi déjà combattu produise ce signal. Cibler la Belgique ou le Luxembourg comme ennemis introduirait un risque de redéploiement face à des pays garantis. |

## Rejouer la transition

| Étape | Mesure |
|---|---|
| Point de départ | Garder le fichier original intact. Recharger comme GER. Conserver une branche sans clic et une branche avec Fall Gelb, toutes deux au même horaire. Pour observer FRA sur une copie des relevés, utiliser `observe` en pause. |
| Après la décision | Sauvegarder au premier changement visible, puis à +24 h, +48 h, +72 h et au premier combat sur la frontière française. Comparer à heure égale. Relever province, contrôleur voisin, armée, groupe, ordre, compteur, organisation, retranchement et combat pour chaque identifiant. |
| **MEASURED** Identifiants initiaux à Sedan | 632, 657, 4400, 4408, 4514, 4516. Ailleurs sur le front belge, 4404 en 575, 4457 en 3447, 4402 en 5291, 4406 en 9472 et 4458, 4459 en 11483. |
| **MEASURED** Témoins à Metz | 638, 652, 655 et 25197 sous ordre d’armée sans compteur à 24. Groupe 1 (329) de la Maginot sans exercice. Groupe 3 (4034) face au Benelux avec ordre dans les armées 9, 11 et 15, absent dans la 14. |
| **DERIVED** Lecture discriminante | Un nouvel ordre sur les mêmes défenseurs du front allemand indique un démarrage sur place. L’arrivée d’identifiants déjà à zéro indique un transfert. Un ordre disparu avec une organisation encore basse indique une récupération incomplète. Ne pas attribuer automatiquement un zéro au seul exercice. |

## Séquence des 4 sauvegardes (Fall Gelb, 10–11 mai 1940)

**MEASURED** Les 4 sauvegardes (`before.hoi4`, `while_bug.hoi4`, `while_bug2.hoi4`, `after_bug.hoi4` dans `Documents/Paradox Interactive/Hearts of Iron IV/save games/`) prouvent un **démarrage sur place** sur la ligne Maginot provoqué par la **fusion des groupes d’armées** à la capitulation du Luxembourg.

| **MEASURED** Sauvegarde | Date | LUX | `FMG 335` (Maginot) | `FMG 5443` (front belge puis GER) | Maginot (17 divs identiques) | Front belge (org = 0) | Combats FRA |
|---|---|---|---|---|---:|---:|---:|
| `before.hoi4` | `1940.5.10.21` | debout | `TR=0`, armées `50, 1683` (`front=83` GER) | `TR=1 smax=0`, armées `5297, 5516, 5515, 5514, 5513` (`front=84` BEL) | 0 à org 0, 0 à dig-in 0 | 31 / 60 | 0 / 108 |
| `while_bug.hoi4` | `1940.5.11.05` | capitulé | **supprimé** (fusionné à 04 h) | `TR=1 smax=0`, absorbe `50, 1683, 5854` (`front=83` GER) ; `50/1683/5854` passent `TR=1 smax=0` | 0 à org 0, 1 à dig-in 0 (`14341` en mouvement) | 30 / 60 | 0 / 108 |
| `while_bug2.hoi4` | `1940.5.11.06` | capitulé | — | `TR=1 smax=0` toujours actif ; un tick horaire s’est écoulé | **13 / 17 à org 0,0 et dig-in 0,0** | 38 / 60 | 0 / 108 |
| `after_bug.hoi4` | `1940.5.11.14` | capitulé | — | `TR=0` rétabli sur `FMG 5443` et ses 7 armées | **13 / 17 toujours à org 0,0 et dig-in 0,0** | 33 / 50 | 0 / 108 |

| Contrôle | Constat |
|---|---|
| **MEASURED** Identité des 17 divisions Maginot | Exactement les mêmes 17 IDs dans les 4 sauvegardes (`628, 631, 647, 663, 4306, 4307, 4308, 4309, 4310, 4372, 4377, 4418, 4574, 14341, 24650, 24687, 27319`). Aucun transfert de divisions déjà vidées : elles tombent sur place entre 05 h et 06 h. |
| **MEASURED** 13 vidées vs 4 épargnées | Les 13 tombées à `org=0,0` et `dig_in=0,0` (depuis `org=28,7–61,1` et `dig_in=10,4–37,5`) avaient toutes `experience <= 5421` (sous `TRAINING_MAX_LEVEL`). Les 4 épargnées (`631, 4574, 24650, 24687`) avaient toutes `experience >= 8344`. |
| **MEASURED** Diplomatie dans les 4 sauvegardes | `FRA` vs `GER` depuis `1939.9.20.23` ; `GER` vs `BEL` et `GER` vs `LUX` depuis `1940.5.10.17` (4 h avant `before.hoi4`). `FRA` n’a aucune stratégie `prepare_for_war` (type `43` / `0x2b`) active. |

## Mécanisme moteur exact (HOI4 1.20.2.1 local)

| Source locale (`E:\Tools\ghidra_work\frontline_12021`) | Mécanisme prouvé |
|---|---|
| **MEASURED** `1418e32b0.c:19–33` (`COrderSetTrainingCommand::Execute`) | Dès que toutes les armées d’un groupe d’armées (`FMG 5443` sur `front=84` `BEL`) sont en exercice, le moteur passe aussi le groupe d’armées lui-même à `training = 1`. |
| **MEASURED** `140c44150.c:32–36` (`CArmyGroup::AddArmy`) | Quand une armée est rattachée à un groupe d’armées qui a `training == 1`, le moteur écrit **immédiatement** `army->training = 1` et `army->stop_at_max = fmg->stop_at_max` (`smax = 0`), sans vérifier si l’armée fait face à un ennemi en guerre. |
| **MEASURED** `05_defines.lua:513` (`TRAINING_ORG = 0`) | Au tick horaire suivant (`06:00`), un seul tick d’exercice suffit à ramener l’organisation à `0,0` (vanilla `0,2` = perte de 80 %) et efface tout le retranchement (`37,5 -> 0,0`). |
| **MEASURED** `141124850.c:18–33`, `141111a20.c:137–151`, `141af1830.c:22–93` | L’arrêt global d’entraînement ne se déclenche que si `surrender_progress > 0`, `active_combat_ratio > STOP_TRAINING_ACTIVE_COMBAT_RATIO` (strict `>`), ou un signal de guerre imminente (`4 = BY_STRATEGY_WAR_PREP`, `9 = FOCUS_TARGETTING_IT`, `10 = ITS_FOCUS_TARGETTING_US`). |
| **MEASURED** `140d9e5b0.c:159–208`, `1402c2640.c` | `BY_STRATEGY_WAR_PREP` (`prepare_for_war > 0`) n’est évalué que pour les pays existants avec lesquels on n’est **pas encore en guerre** (`FUN_1407499d0 == 0`). Un `prepare_for_war` visant `GER` est donc **ignoré** dès que `FRA` est déjà en guerre contre `GER`. |
| **DERIVED** Conséquence pour la correction | Empêcher `FMG 5443` d’avoir `TR=1` avant Fall Gelb corrige **à la fois** les divisions vidées sur la frontière belge (31/60 à org 0 dans `before.hoi4`) et la contamination de la Maginot à la fusion des fronts. Le seul levier moddable capable d’arrêter l’exercice de `FMG 5443` en drôle de guerre (0 combat, 0 capitulation) est un signal `BY_STRATEGY_WAR_PREP` (`prepare_for_war > 0`) visant un pays existant non encore en guerre avec `ROOT`. |

## Exploration de la piste 1 (`prepare_for_war` vers `AIU`)

| Vérification | Constat |
|---|---|
| **MEASURED** Lecteurs de `prepare_for_war` (`0x2b`) dans `hoi4.exe` 1.20.2.1 | Un seul lecteur gameplay : `FUN_1402c2640` appelé uniquement par `FUN_140d9e5b0` (`UpdatePotentialEnemies`). Les deux autres occurrences sont la commande console (`140288930.c`) et la fenêtre debug (`141b8cbd0.c`). |
| **MEASURED** Ordre `prepare_for_war` vs `ignore` (`140d9e5b0.c:159–185`) | `FUN_1402c2640` (`prepare_for_war > 0`) s’exécute avant le contrôle d’exclusion (`0x2e`) et pousse directement la raison `4` (`BY_STRATEGY_WAR_PREP`). Combiner `prepare_for_war = 1` et `ignore = 1000` sur `AIU` déclenche donc l’arrêt global d’entraînement (`141124850.c`). |
| **MEASURED** Tag cible existant `AIU` (`00_countries.txt:333`, `1107-Chatham Islands.txt`, `WA_KDE_on_actions.txt:11–28`) | Pays utilitaire permanent, 1 province isolée (`14524`, `wasteland`, `manpower = 1`, 0 frontière terrestre, 0 port, 0 VP, 0 usine, 0 navire), `can_not_declare_war = yes`, `can_join_factions = no`, embargos mutuels. |
| **MEASURED** Consommateurs de `potential_enemies` (`+0xf8` / `+0x110`) | Fronts terrestres : 0 (île sans frontière). Diplomatie/wargoal (`1411a6330.c`, `1415a0890.c`) : bloqués par `ignore = 1000` et les règles de `AIU`. Scoreur de cibles (`141b0d960.c:120`) : score `0` (0 VP/bâtiment/port). Conseillers/déploiement (`1413bced0.c`, `14135c1a0.c`, `14111c130.c`) : testent seulement `size > 0`, déjà vrai en guerre. |
| **MEASURED** Héritage allié + garde d’invasion (`140db1840.c:236–265`, `1410f7300.c:130–142`, `map/definition.csv:14525`) | Les alliés de faction recopient `AIU` dans `allies_potential_enemies` (`+0x110`), et la province `14524` est côtière (`true`, région `88-Bering Sea`). Un bloc `invade = { id = "AIU" value = -1000 }` dans `WA_AI_MILITARY_DEFAULT_INVASION.txt` activé pour `is_ai = yes` (pas seulement `has_war = yes`) couvre belligérants et alliés en paix. |
| **MEASURED** `any_home_area_neighbor_country` (`1403ef040.c:41–54`) | Lit les fronts actifs du théâtre métropolitain (`FUN_140739520`), donc les **contrôleurs** réels des provinces frontalières (et non les propriétaires). Sans `has_capitulated = no`, `GER` sort bien de l’arrêt après la chute de la France (juil. 1940–mai 1941) tout en restant armé lors de la libération de 1944–45 (résout le `CONFLICT` de `wa-lessons-reviewer`). |
| **DERIVED** Architecture retenue (revues `wa-architecture-reviewer` + `wa-lessons-reviewer`) | Couche 2 `WA_AI_MILITARY_has_active_home_border_war` (`has_war = yes` + `any_home_area_neighbor_country = { has_war_with = ROOT }`) → Couche 3 `WA_AI_MILITARY_should_halt_training_on_border_war` → Couche 4 `WA_AI_MILITARY_DEFAULT_DIPLOMACY.txt` (`prepare_for_war = 1`, `ignore = 1000` sur `AIU`) + `WA_AI_MILITARY_DEFAULT_INVASION_block_ai_utility` (`invade = -1000` sur `AIU`, gate `is_ai = yes`). |
| **DERIVED** Limites assumées à valider | 1. L’arrêt étant global au pays (`141124850.c`), les armées d’arrière-garde de `FRA` (ex. `Army Group 2`) cessent aussi de s’entraîner pendant la drôle de guerre (les autres pays sans guerre frontalière métropolitaine — paix, `ENG`/`USA`/Commonwealth, `ITA` en Éthiopie 1936, `GER` juil. 1940–mai 1941 — continuent normalement). 2. **ASSUMED** Vérifier en partie qu’aucune mission navale/aérienne IA ne dévie vers `88-Bering Sea` (0 navire/0 port sur `AIU`). 3. Les corps expéditionnaires de puissances insulaires (`ENG` BEF en France) ne déclenchent pas `any_home_area_neighbor_country` (`before.hoi4` : `ENG` avait `0` FMG en exercice). |
