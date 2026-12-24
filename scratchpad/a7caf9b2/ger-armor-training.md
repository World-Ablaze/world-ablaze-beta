# Allemagne, recrutement des blindées le 1er juin 1941

**DERIVED** Le calcul de réserve pour les renforts suffit à interdire une commande allemande supplémentaire dans l'état reconstitué au 1er juin. Les deux divisions en formation datent d'avant mai. La cause exacte des suppressions de mai reste ouverte.

| Cadre | Source |
|---|---|
| **MEASURED** Campagne locale | `savegame.py meta`, `1941.6_Jun.hoi4`, 1941.6.1 à 2 h, BHU, session 1789, `a7caf9b2-0618-4252-a7c3-68dc9a0d0735`, version 1.20.2.1.0f3f (453e), seul mod déclaré `world-ablaze-beta`. |
| **MEASURED** Référence locale | Dépôt `1824585920` au début de la lecture. `python tools/wa.py engine --campaign-version 1.20.2.1` donne MATCH pour le projet local et SHA-256 `d4584fdaf6593ca08696715c8fb773a87bde28727c92b6b7f796c9b01aab16fe`. |
| **ASSUMED** Limites | La révision exacte de la campagne et les extensions activées ne sont pas établies. La version concorde, sans authentifier le binaire d'origine de la partie. |

## Comparaison des sauvegardes du premier jour du mois

| 1941 | **MEASURED** Déployées / objectif global | **MEASURED** Blindées actives / en formation | **DERIVED** Hommes disponibles |
|---|---:|---:|---:|
| Mars | 143 / 145 | 12 / 11 | 736 657 |
| Avril | 151 / 149 | 17 / 8 | 583 718 |
| Mai | 155 / 152 | 21 / 6 | 479 051 |
| Juin | 169 / 150 | 22 / 2 | 357 630 |
| Juillet | 168 / 169 | 24 / 0 | 360 612 |
| Août | 171 / 187 | 24 / 0 | 446 749 |
| Septembre | 172 / 202 | 24 / 3 | 563 196 |

| Contrôle | Constat |
|---|---|
| **MEASURED** Fichiers `1941.3_Mar.hoi4` à `1941.9_Sep.hoi4` | Lecteurs de `wa-savegame-analysis`, GER, sections `units`, `deployment`, `division_templates`, `ai/num_wanted_divisions`, `variables`, `manpower`, relations et États. Les divisions en formation sont comptées individuellement. Les objectifs de l'interface ne couvrent pas toutes les divisions actives. |
| **MEASURED** Commande de WA | Part blindée moyenne à 20 de mars à août. [Réglage 1941](../../common/script_constants/wa_ai_production.txt#L43), [application](../../common/scripted_effects/WA_AI_PRODUCTION_armor_budget.txt#L160), [mise à jour](../../common/on_actions/WA_AI_misc_on_actions.txt#L335). La capture montre 30 blindées, 105 infanteries et 15 divisions de montagne souhaitées. |
| **DERIVED** Objectif | 20 % de 150 = 30. Les cibles font 150. Les trois rôles actifs de la capture font 149, contre 169 au total. Il serait incorrect de traiter les 169 comme la somme des seuls rôles affichés. L'absence de commandes en août malgré 171 < 187 écarte le seul dépassement de l'objectif global comme explication de toute la période. |
| **MEASURED** Identifiants | Les 21 blindées de mai restent présentes en juin. Une nouvelle apparaît. Les lignes 3782 et 3796 passent de 64,08 et 52,33 % à 88,35 et 76,61 %. Les lignes 3762, 3818, 3846 et 3859 disparaissent. En juillet deux nouvelles blindées sont déployées et la file est vide. |
| **DERIVED** Bilan | 21 + 6 = 27 en mai, 22 + 2 = 24 en juin, 24 + 0 = 24 en juillet. Trois sorties nettes sans gain correspondant de blindées entre mai et juin. Une limite permanente de deux est réfutée par mars. |
| **MEASURED** Matériel | Modèle 2661, deux formations à 16 700 hommes et 247 chars moyens + 36 moyens d'appui chacune. Stock libre `production/equipments` de 1 066,25 moyens dont 936 allemands et de 201 moyens d'appui. Matériel étranger autorisé. |
| **DERIVED** Capacité matérielle | Comparaison des 13 familles avec les besoins de `common/units`, compagnies régimentaires incluses. 4 divisions pour les moyens, 5 pour l'appui, au moins 8 pour chacune des autres familles. Même avec 4 moyens conservés pour compléter les unités au front, 988 couvrent 4 divisions. En juillet 2 105,25 moyens et 243 d'appui permettent 6 divisions, autres familles vérifiées. La disponibilité par famille ne préjuge pas de la priorité donnée aux variantes. |
| **MEASURED** Mai | 8 nouvelles infanteries à 17 700 et 4 parachutistes à 16 300, identifiants 5347 à 5358. Tête de pont enregistrée le 20 mai, variable de l'opération 40 remise à zéro. Deux nouveaux QG, un QG disparu et une blindée supplémentaire. |
| **DERIVED** Crète | 8 + 4 + 2 − 1 + 1 = 14 divisions de plus. Le groupe de 12 correspond au [débarquement en Crète](../../events/WA_AI_invasions.txt#L666) et représente 206 800 hommes. Le [script de création](../../common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt#L2765) [prélève les effectifs](../../common/scripted_effects/WA_AI_DIVISION_CREATOR_effects.txt#L2639). La baisse nette du disponible n'est que de 121 421 sur le mois. Le déficit de réserve était déjà visible en mai, avec 479 051 disponibles pour 2 591 568 déployés. |

## Contrôle du mécanisme, binaire local 1.20.2.1

| Point | Lecture locale, adresses et lignes |
|---|---|
| **MEASURED** Entrée | Affichage du total `141b7e9f0.c:101-104`, rôles `:290-355`. Recrutement national `14139e690.c:77-80` → `141397080.c:689` → `1413aba30.c:259-284,345-361`. |
| **MEASURED** Paramètres | Installation `common/defines/00_defines.lua:3114-3118`, 0,20 des effectifs déployés et 0,40 du disponible en guerre. WA [reprend la seconde valeur](../../common/defines/05_defines.lua#L1469). Lecteurs `1407c0400.c:47` et `1407e67c0.c:47`. |
| **MEASURED** Calcul | `14139a1d0.c:21-54` soustrait la plus grande des deux réserves. `1413aba30.c:273-284,349-361` exige un solde supérieur au coût moyen calculé sur les modèles retenus pour ajouter une ligne. Un déficit supérieur à deux fois ce coût réduit la limite de la file. Commandes d'ajout et de création dans `14139e480.c:38,74`, `141c37f80.c:20`, `141c38460.c:22`. Retrait conditionnel dans `1413a8d30.c:59-108` et `141c387d0.c:20`. |
| **DERIVED** Reconstitution | GER en guerre notamment contre ENG et FRA. Test de guerre `140749980.c:7`, `140da97c0.c:13-25`. Disponible d'après les [États contrôlés](../../tools/campaign_report/extract.py#L43) et `140d62e70.c:15-39`. Aucun complément national visible. Effectifs nationaux d'après `140d60f80.c:16-24`, `140d606b0.c:18-85`, `140cc9c90.c:13-30` et les 169 divisions allemandes. Les compteurs internes ne sont pas lus directement en mémoire. |
| **DERIVED** Juin | 40 % × 357 630 = 143 052. 20 % × 2 823 300 = 564 660. Reste 357 630 − 564 660 = −207 030 avant toute commande. Même en retirant les 11 QG, la réserve vaut 551 460 et le solde reste négatif. Les 51 600 hommes en formation sont déjà engagés. |
| **ASSUMED** Attribution de la baisse | Le retrait pour déficit d'hommes explique la trajectoire, mais le jeu ne journalise pas dans ces sauvegardes le motif de chaque retrait. Les conditions de dotation et de ravitaillement dans `141397080.c:599-636` offrent une autre voie de retrait. La reprise de septembre ne date pas le franchissement du seuil puisque les recrues ont déjà été prélevées. |
| **ASSUMED** Test discriminant non exécuté | Rejouer depuis juin en observation, deux témoins inchangés et deux essais avec uniquement la réserve de 20 % ramenée à 10 % avant redémarrage, sans changer l'objectif ni le matériel. Relever les identifiants, stocks et effectifs à J+7 et J+14. Un solde reconstitué de +75 300 et aucune différence de recrutement conduiraient à examiner les autres conditions. Pour attribuer les disparitions, effectuer la même comparaison dès mai autour du 20. Aucun réglage de jeu modifié ici. |
