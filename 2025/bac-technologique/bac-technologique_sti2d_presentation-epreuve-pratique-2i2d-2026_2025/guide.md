# Bac technologique STI2D — Présentation de l’épreuve pratique de 2I2D (juin 2025, session 2026) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/72e87294ab6512f86d6819df2d92798c1585ff32#diff-825492df841111bb1973353a0f643ecc0272b310c7b3f37d4a99d34d4d0e850c) |

## Présentation du sujet

Le **24 juin 2025**, l’Inspection générale de l’éducation, du sport et de la recherche présente l’épreuve pratique d’ingénierie, innovation et développement durable (2I2D) de la **session 2026**. En deux heures au laboratoire, le candidat doit pouvoir expliquer ce qu’il souhaite modifier sur un produit, interpréter des résultats et justifier son choix technique.

Les 22 diapositives présentent le déroulement de l’épreuve. Elles renvoient les questions à un fichier « Travail demandé » qui ne figure pas dans le document. **Q1 à Q4 reprennent uniquement les numéros des quatre parties de la diapositive 14.** L’autonomie énergétique et la détection, citées à la diapositive 16, serviront d’exemples pour raisonner sans attribuer au produit des caractéristiques inconnues.

**Situer les deux heures de pratique (diapositives 3 à 8).** Le premier format présenté comporte un écrit de 4 h, avec 2 h 30 de tronc commun et 1 h 30 d’enseignement spécifique. Dans le nouveau format, le tronc commun garde sa durée. L’enseignement spécifique se répartit entre l’écrit et la pratique. Le Grand oral figure séparément dans les deux formats.

| Évaluation | Ce que décrit la présentation du 24 juin 2025 |
|---|---|
| Innovation technologique (IT) | Cette spécialité s’arrête en fin de première. Le contrôle continu, de coefficient 8, porte sur les facteurs du développement d’un produit (O2), la communication, y compris en langue étrangère (O4), le projet (O5), l’expérimentation et le prototypage (O7), ainsi que l’expression orale. |
| Écrit ponctuel de 2I2D | Les 2 h 30 de tronc commun et l’heure d’enseignement spécifique forment un écrit de **3 h 30**. Il évalue l’analyse, la modélisation et la synthèse (O1, O3, O6). Le coefficient 9 reste à confirmer dans ce document. |
| Pratique ponctuelle de 2I2D | Les **2 h** portent entièrement sur l’enseignement spécifique. Elles mobilisent les compétences travaillées en activités pratiques et en projet en terminale. Le coefficient 7 reste à confirmer dans ce document. |

L’épreuve suit le calendrier de la session et a lieu si possible dans l’établissement de formation. L’examinateur est un professeur de l’enseignement spécifique évalué. Il évalue au plus trois candidats simultanément. Les élèves qu’il a eus en classe pendant l’année en cours doivent être confiés à un autre examinateur (diapositive 9).

**La difficulté** est de distinguer ce que prévoit le modèle de ce que mesure l’essai, puis de décider si les résultats permettent de valider le choix technique (diapositive 10).

**Gérer le temps.** Commencer par repérer le service à rendre et le résultat qui permettra de conclure. La découverte précède les trois autres parties. Leur ordre et leur longueur dépendent de la problématique. Un essai peut ainsi servir à identifier le défaut à corriger. Lire d’abord le « Travail demandé » en entier, puis réserver du temps après chaque simulation ou manipulation pour interpréter le résultat. Un partage systématique en quatre demi-heures risquerait de laisser trop peu de temps à la partie la plus longue.

## Découverte de la problématique technique et du produit support de l’épreuve

### Q1
> [!INDICATION]
> Dans la description du produit, distinguer ce qui existe déjà de ce que l’utilisateur voudrait obtenir. Quelle partie du produit sera accessible au laboratoire ?

> [!INDICATION]
> Reprendre les exemples de la diapositive 16. Pour chacun, chercher ce qu’une autre personne pourrait relever pour vérifier que le besoin est satisfait.

#### Solution

La découverte situe la **reconception**. Il s’agit de faire évoluer un produit existant pour améliorer une performance, ajouter une fonction ou modifier une fonction. Le contexte peut concerner un objet manufacturé, un système technique, un ouvrage ou une application informatique. Au laboratoire, l’étude peut se limiter à un sous-système ou à une maquette (diapositives 14 à 16).

**Rappel de cours.** Une fonction exprime ce que le produit doit faire. Un critère précise comment apprécier le service rendu. Le niveau fixe la valeur ou le comportement attendu pour ce critère. Les conditions d’utilisation précisent quand la comparaison a un sens.

| Exemple du diaporama | Ce que l’on cherche à établir | Ce qu’il faut connaître pour conclure |
|---|---|---|
| Autonomie énergétique | Le produit rend-il le service plus longtemps ? | La durée de référence, le profil d’utilisation et le critère de fin de service. Une durée minimale peut aussi être imposée. |
| Détection | Le produit réagit-il comme prévu dans les situations à distinguer ? | Les situations d’entrée et la réponse attendue dans chacune d’elles. |

Le même raisonnement s’applique aux autres pistes citées. Pour l’ergonomie, on précise la gêne rencontrée, par exemple l’encombrement. Pour la connectivité ou la commande, on identifie les informations à échanger et la réponse à obtenir. La durabilité, l’écoconception et la sécurité sont également des motifs possibles de reconception.

**Le critère de réussite doit être vérifiable.** Dans l’exemple de l’autonomie, si le produit est moins sollicité lors du second essai, cette différence d’usage peut à elle seule expliquer l’augmentation de la durée de fonctionnement.

> [!METHODE]
> Formuler le besoin avec un verbe et un critère. « Assurer le même service plus longtemps » laisse ouvertes plusieurs solutions techniques. On pourra les comparer sur cette base.

## Conception

### Q2
> [!INDICATION]
> Repérer, dans la ligne de la diapositive 11 correspondant à l’enseignement suivi, sur quel élément le concepteur peut agir.

> [!INDICATION]
> Pour l’autonomie, écrire la relation entre énergie disponible, puissance moyenne et durée. Examiner l’effet d’une modification de chaque grandeur à service rendu identique.

#### Solution

La compétence **CO5.8 — Concevoir** se traduit par deux opérations (diapositive 17). On localise d’abord le problème technique sur le produit existant. On propose, choisit, définit ou modifie ensuite une solution en reliant la modification envisagée à l’effet recherché. Dans chaque tableau de compétences, lire la ligne de l’enseignement spécifique suivi.

| Enseignement spécifique | Comment justifier le choix |
|---|---|
| Architecture et construction (AC) | Relier la solution constructive aux attentes et aux contraintes de l’ouvrage. Définir le procédé de mise en œuvre et organiser la réalisation. |
| Énergies et environnement (EE) | Relier le choix des constituants, la structure et les réglages de la chaîne d’énergie à la performance visée. Préciser, le cas échéant, le fonctionnement, les paramètres et la programmation du système de gestion. |
| Innovation technologique et éco-conception (ITEC) | Définir à l’aide d’un modeleur numérique les formes et dimensions de la pièce en tenant compte de ses contraintes fonctionnelles, de son matériau et de son procédé de réalisation. Pour un sous-ensemble mécanique, justifier les modifications modélisées par les contraintes fonctionnelles. |
| Systèmes d’information et numérique (SIN) | Répartir les fonctions entre les constituants matériels et le logiciel. Décrire le traitement par un algorithme, puis le programmer pour obtenir la réponse voulue. |

**Rappel de cours sur l’autonomie.** Considérons un fonctionnement sans apport extérieur d’énergie. On note $E_{\mathrm{disp}}$ l’énergie utilisable jusqu’à la fin du service, en wattheures, et $P_{\mathrm{moy}}$ la puissance moyenne prélevée sur cette réserve, en watts. Pour une puissance moyenne strictement positive, la durée de fonctionnement en heures vaut

$$T = \frac{E_{\mathrm{disp}}}{P_{\mathrm{moy}}}$$

Cette relation explique les deux possibilités suggérées par la diapositive 16.

- À puissance moyenne inchangée, augmenter l’énergie utilisable accroît l’autonomie. Il faut encore vérifier que le stockage reste compatible avec les contraintes du produit, notamment son encombrement.
- À énergie utilisable inchangée, une gestion qui réduit la puissance moyenne accroît aussi l’autonomie. Il faut vérifier que le produit assure toujours le service demandé.

**Les deux pistes ont un effet prévisible sur l’autonomie.** Le choix dépend des contraintes de l’étude et des résultats disponibles. Le diaporama ne donne pas de quoi départager ces pistes pour un produit déterminé.

> [!PIEGE]
> Une capacité indiquée en ampères-heures est une quantité de charge. La formule de durée ci-dessus emploie une énergie en wattheures. Confondre ces unités conduirait à une durée erronée.

## Simulation

### Q3
> [!INDICATION]
> À partir du critère identifié en Q1, choisir la sortie du modèle à lire. Distinguer les paramètres que l’on veut modifier des conditions d’utilisation à conserver.

> [!INDICATION]
> Pour interpréter une durée simulée, retrouver l’événement de départ et celui de fin. Chercher ensuite à quelle référence il faut comparer la durée obtenue.

#### Solution

La compétence **CO6.5** demande d’**interpréter les résultats d’une simulation et de conclure sur la performance de la solution**. Les quatre opérations de la diapositive 18 donnent une démarche utilisable même si la simulation précède la conception.

1. **Identifier et régler les paramètres.** Relever les valeurs, les unités, les conditions initiales et les entrées du modèle. Pour comparer deux solutions, conserver le même scénario d’usage.
2. **Mettre en œuvre la simulation.** Exécuter le modèle dans la configuration demandée et repérer la sortie qui décrit le service étudié.
3. **Interpréter le résultat.** Lire une grandeur avec son unité, une évolution ou une succession d’états. Expliquer ce que cette sortie signifie pour le produit.
4. **Conclure sur la performance.** Comparer le résultat à la référence ou à l’exigence, en précisant les conditions simulées.

La diapositive 12 précise le type de résultat exploitable selon l’enseignement.

| Enseignement | Lecture du modèle |
|---|---|
| AC | Interpréter une simulation d’usage ou de comportement structurel, thermique ou acoustique, ou vérifier qu’un procédé permet la réalisation envisagée. |
| EE | Interpréter le comportement énergétique du produit en tenant compte des paramètres internes et externes, ou examiner la gestion de la chaîne de puissance. |
| ITEC | Relier l’entrée à la sortie d’un mécanisme, observer le comportement sous charge d’un assemblage ou vérifier par simulation du procédé les formes et dimensions d’une pièce. |
| SIN | Suivre les données dans les constituants matériels et les traitements logiciels de la chaîne d’information pour expliquer la réponse obtenue. |

**Rappel de cours sur la lecture d’une courbe.** En ITEC, si la loi d’entrée-sortie est représentée avec l’entrée en abscisse, partir de la valeur d’entrée imposée, rejoindre la courbe à la verticale et lire la sortie en ordonnée avec son unité. On la compare à la sortie exigée pour cette même entrée.

Pour l’autonomie, si la courbe représente l’évolution du produit au cours du temps, repérer les deux événements qui délimitent le service. La durée est la différence entre leurs abscisses temporelles.

$$T = t_{\text{fin}} - t_{\text{début}}$$

Notons $T_0$ l’autonomie simulée du produit initial et $T_1$ celle de la solution modifiée, dans les mêmes conditions. Pour établir une amélioration, on vérifie

$$T_1 > T_0$$

Si une durée minimale $T_{\min}$ est imposée, on examine séparément la condition de conformité en simulation.

$$T_1 \geq T_{\min}$$

Une durée égale au minimum suffit à satisfaire la seconde condition. Elle peut pourtant être identique à la durée initiale. Inversement, le produit peut gagner en autonomie et rester en dessous du minimum. **Le choix de la référence détermine ce que le résultat permet d’affirmer.**

> [!METHODE]
> Si la simulation s’arrête alors que le service est encore assuré, la durée déjà écoulée donne une borne inférieure de l’autonomie. Elle peut suffire à vérifier un minimum déjà atteint. Pour connaître l’autonomie exacte du modèle, il faudrait observer la fin du service.

## Expérimentation

### Q4
> [!INDICATION]
> Reprendre le critère de la première partie. Déterminer ce qu’il faut imposer au support, ce qu’il faut relever et ce qui doit rester identique entre deux essais.

> [!INDICATION]
> Dans l’exemple de la détection, imaginer qu’une sortie reste toujours dans le même état. Chercher quels essais permettraient de repérer cette anomalie.

#### Solution

Pour **CO7.6 — Expérimenter**, le raisonnement relie une observation sur le support physique à la performance ou à la fonctionnalité étudiée. La diapositive 19 distingue quatre opérations.

1. **Identifier la performance ou la fonctionnalité.** Pour l’autonomie, préciser quand le service commence et à quel moment il cesse d’être assuré. Pour une détection, identifier les situations que le système doit reconnaître.
2. **Mettre en œuvre le protocole.** Reprendre les conditions initiales, le matériel et les réglages du « Dossier ressources ». Pour comparer deux autonomies, reproduire le même profil d’utilisation.
3. **Mesurer ou vérifier.** Consigner la durée et son unité, ou relever la réponse du système pour chaque entrée testée. Conserver la configuration à laquelle correspond chaque observation.
4. **Conclure.** Comparer les durées mesurées avant et après modification pour établir s’il y a un gain. Si une durée minimale est exigée, vérifier séparément que la durée mesurée après modification atteint au moins ce seuil. Pour une fonction, comparer chaque résultat à la réponse attendue pour le cas testé.

La nature de l’essai dépend de l’enseignement spécifique (diapositive 13).

| Enseignement | Ce que l’essai permet de vérifier |
|---|---|
| AC | Sur un ouvrage ou une maquette physique instrumentée, observer l’usage ou le comportement de l’ouvrage ou de l’un de ses éléments pour apprécier un choix constructif. |
| EE | Caractériser le stockage, la production, la transformation ou la récupération d’énergie pour aider à concevoir la chaîne de puissance, ou mesurer les performances d’une chaîne de puissance associée à sa gestion afin d’en optimiser le fonctionnement. |
| ITEC | Relier les paramètres de transformation de la matière aux caractéristiques de la pièce obtenue ou mesurer les performances d’un constituant ou d’un sous-ensemble. |
| SIN | Tester les moyens d’acquisition, de traitement, de stockage et de restitution de l’information, ou vérifier la réponse de l’architecture matérielle et logicielle. |

En AC, une mesure sur maquette décrit d’abord le comportement de la maquette. Pour en déduire une valeur à l’échelle de l’ouvrage, il faut connaître la correspondance entre la grandeur mesurée et celle que l’on cherche sur l’ouvrage réel.

**Rappel de cours sur un essai fonctionnel.** Si la détection citée à la diapositive 16 porte sur la présence d’un élément, les deux situations suivantes sont complémentaires. Le signal qui traduit chaque réponse dépend du matériel.

| Situation testée | Comportement attendu pour cette fonction | Défaut que l’essai peut révéler |
|---|---|---|
| Présence de l’élément à détecter | Le système signale la présence. | Une présence passe inaperçue. |
| Absence de l’élément à détecter | Le système indique l’absence. | Une présence est signalée à tort. |

Une sortie bloquée sur « présence » réussirait le premier essai et échouerait au second. **La vérification doit couvrir les situations que la fonction est censée distinguer.** La présentation ne contient aucune observation permettant de déclarer ces essais réussis ou échoués.

> [!PIEGE]
> L’accord entre simulation et mesure renseigne sur la capacité du modèle à reproduire l’essai. Deux valeurs très proches peuvent toutes deux rester en dessous d’une performance minimale exigée.

## Le dossier et la banque nationale de sujets

**Repérer le bon document (diapositive 20).** Les deux premiers fichiers du tableau composent le dossier candidat. Ils séparent les questions à traiter des moyens disponibles localement pour y répondre.

| Document | Usage |
|---|---|
| « Travail demandé » | Repérer les actions et les conclusions demandées. Les questions sont fixes. |
| « Dossier ressources » | Retrouver la description du produit, le protocole et les appareils de mesure, le modèle et le logiciel de simulation. Ces éléments sont adaptables localement. |
| Dossier des professeurs | Retrouver la liste du matériel et son coût éventuel, les fichiers de simulation et d’impression 3D, les programmes, les relevés expérimentaux, les résultats de simulation et les propositions de conception. |

**Attribution du sujet (diapositives 9 et 21).** La banque nationale est publique. La présentation annonce une trentaine de sujets pour chacun des quatre enseignements spécifiques, soit environ 120 la première année. En accord avec l’IA-IPR STI, l’établissement choisit des situations compatibles avec les produits disponibles. Le jury attribue ensuite un sujet à chaque candidat parmi les situations retenues.

## Bilan

Pour justifier une décision, commencer par nommer **l’exigence et les conditions d’utilisation**. Préciser la modification étudiée et son effet attendu. Donner ensuite le résultat utile, son origine et sa comparaison avec l’exigence.

Trois vérifications permettent de relire une conclusion.

- **La référence est-elle la bonne ?** Une comparaison avec l’existant établit un progrès éventuel. Une comparaison avec le seuil fixe la conformité sur le critère étudié.
- **Le résultat est-il bien identifié ?** Une prévision dépend du modèle et de ses paramètres. Une mesure dépend du support et du protocole.
- **La portée de la conclusion est-elle justifiée ?** Une fonction vérifiée dans une seule situation peut échouer dans une autre.

Dans cette présentation, on peut établir les critères de décision pour les exemples d’autonomie et de détection. Il manque le dossier d’une situation particulière et ses résultats pour valider une solution réelle.
