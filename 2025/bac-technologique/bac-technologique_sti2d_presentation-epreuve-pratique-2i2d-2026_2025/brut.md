# Bac technologique STI2D — Présentation de l’épreuve pratique de 2I2D (juin 2025, session 2026) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/72e87294ab6512f86d6819df2d92798c1585ff32#diff-c2ead98f8afd259244a54c61347e670822d2bde0098dcc0bbcb59a17235823b7) |

## Présentation du sujet

Le **24 juin 2025**, l’Inspection générale de l’éducation, du sport et de la recherche présente l’épreuve pratique d’ingénierie, innovation et développement durable (2I2D) de la **session 2026**. En laboratoire, le candidat étudie un produit existant, propose une solution et justifie un choix technique à partir de simulations et d’essais.

Les 22 diapositives décrivent les modalités de l’épreuve. Les questions destinées au candidat figurent dans un fichier distinct, « Travail demandé », décrit à la diapositive 20 et absent du document. **Q1 à Q4 repèrent ici les quatre parties de la diapositive 14.** Aucun produit particulier ni relevé de mesure n’est fourni.

**Évolution de l’évaluation (diapositives 3 à 8).** L’ancien écrit de 4 h comprenait 2 h 30 de tronc commun et 1 h 30 d’enseignement spécifique. Le tronc commun conserve sa durée. La partie spécifique de l’écrit perd 30 minutes et une épreuve pratique de 2 h s’ajoute à l’écrit. Le Grand oral figure séparément dans les deux présentations.

| Évaluation présentée pour 2026 | Contenu | Coefficient indiqué |
|---|---|---|
| Innovation technologique (IT), contrôle continu en première | Identification des facteurs qui influencent le développement d’un produit (O2), communication, y compris en langue étrangère (O4), projet (O5), expérimentation et prototypage (O7), expression orale | 8 |
| 2I2D, écrit de 3 h 30 | Analyse, modélisation et synthèse (O1, O3, O6). Le tronc commun dure 2 h 30 et l’enseignement spécifique 1 h. | 9, à confirmer |
| 2I2D, pratique de 2 h | Conception, simulation et expérimentation dans l’enseignement spécifique suivi en terminale | 7, à confirmer |

**Organisation (diapositives 9 et 10).** L’épreuve suit le calendrier de la session et se tient si possible dans l’établissement de formation. L’examinateur est un professeur de l’enseignement spécifique évalué. Il évalue au plus trois candidats à la fois. Les élèves qu’il a eus en classe pendant l’année en cours doivent être confiés à un autre examinateur.

La découverte du produit ouvre l’épreuve. Les parties de conception, de simulation et d’expérimentation **peuvent apparaître dans un ordre variable et être de longueurs différentes**. Ces activités mobilisent les compétences travaillées en terminale lors des travaux pratiques et des projets. Dans les tableaux qui suivent, seule la ligne de l’enseignement spécifique du candidat le concerne.

## Découverte de la problématique technique et du produit support de l’épreuve

### Q1
#### Solution

La reconception porte sur un produit existant. Il peut s’agir d’un objet manufacturé, d’un système technique, d’un ouvrage ou d’une application informatique. L’étude peut se limiter à un sous-système ou à une maquette. Il faut préciser l’usage du produit, la limite rencontrée et le changement attendu. Les diapositives 15 et 16 envisagent l’autonomie énergétique, la mécanique et l’ergonomie, la connectivité et la commande, la durabilité et l’écoconception, ainsi que la sécurité.

On peut illustrer la différence entre **améliorer une performance** et **ajouter une fonctionnalité** à partir de deux exemples cités à la diapositive 16.

- Pour l’autonomie, la grandeur à comparer est la durée pendant laquelle le produit assure le même service dans les mêmes conditions d’usage.
- Pour l’ajout d’une détection, le critère est la réaction du système dans chaque situation prévue, notamment en présence ou en l’absence de ce qu’il doit détecter.

**Le besoin détermine ce qu’il faudra mesurer ou observer pour juger la modification.**

## Conception

### Q2
#### Solution

La compétence **CO5.8 — Concevoir** consiste à identifier le problème technique, puis à proposer, choisir, définir ou modifier une solution en tenant compte des contraintes du produit (diapositives 11 et 17).

| Enseignement spécifique | Décision de conception |
|---|---|
| Architecture et construction (AC) | Choisir une solution constructive et un procédé de mise en œuvre, puis organiser la réalisation de l’ouvrage. |
| Énergies et environnement (EE) | Définir ou modifier la structure, les constituants et les réglages de la chaîne d’énergie. Selon le besoin, définir ou modifier le système de gestion, le paramétrer et le programmer. |
| Innovation technologique et éco-conception (ITEC) | Au moyen d’un modeleur numérique, définir les formes et dimensions d’une pièce selon ses contraintes fonctionnelles, son matériau et son procédé de réalisation, ou définir les modifications d’un sous-ensemble mécanique selon ses contraintes fonctionnelles. |
| Systèmes d’information et numérique (SIN) | Choisir l’architecture matérielle et logicielle, écrire l’algorithme et programmer le traitement attendu. |

Sans apport extérieur d’énergie et avec une puissance moyenne prélevée strictement positive, l’autonomie est le rapport de l’énergie utilisable à cette puissance. On peut donc augmenter l’énergie disponible à puissance moyenne constante ou réduire la puissance moyenne à énergie disponible constante, tout en maintenant le service. **Le choix dépend des contraintes du cahier des charges**, par exemple de l’encombrement admissible.

## Simulation

### Q3
#### Solution

Pour **CO6.5 — Interpréter les résultats d’une simulation et conclure sur la performance de la solution**, on identifie et règle les paramètres du modèle, on exécute la simulation, on interprète la sortie utile et on la compare au critère retenu (diapositives 12 et 18).

| Enseignement | Résultat à interpréter selon l’étude |
|---|---|
| AC | Usage ou comportement structurel, thermique ou acoustique de l’ouvrage, ou faisabilité d’un procédé de réalisation. |
| EE | Comportement énergétique du produit compte tenu des paramètres internes et externes, ou effet de la gestion de la chaîne de puissance. |
| ITEC | Loi d’entrée-sortie, comportement d’un assemblage sous charge ou compatibilité des formes et dimensions avec le procédé. |
| SIN | Réponse de la chaîne d’information aux entrées simulées, compte tenu des constituants matériels et des traitements logiciels. |

Pour une même utilisation, on note $T_0$ et $T_1$ les autonomies simulées avant et après modification. Le modèle prévoit un gain si

$$T_1 > T_0$$

Lorsque le cahier des charges impose une autonomie minimale $T_{\min}$, on vérifie aussi la condition suivante.

$$T_1 \geq T_{\min}$$

**Une amélioration peut donc rester insuffisante pour atteindre le minimum demandé.** Le diaporama ne fournit aucune de ces durées.

## Expérimentation

### Q4
#### Solution

Pour **CO7.6 — Expérimenter**, on identifie la performance ou la fonctionnalité visée, on applique le protocole, on effectue la mesure ou la vérification puis on conclut pour les conditions de l’essai (diapositives 13 et 19).

| Enseignement | Objet de la vérification expérimentale |
|---|---|
| AC | Étudier l’usage ou le comportement d’un ouvrage ou de l’un de ses éléments, directement sur l’ouvrage ou sur une maquette instrumentée. |
| EE | Caractériser un procédé de stockage, de production, de transformation ou de récupération d’énergie pour aider à concevoir la chaîne de puissance, ou mesurer les performances de cette chaîne et de sa gestion pour en optimiser le fonctionnement. |
| ITEC | Relier les paramètres de transformation de la matière à la pièce obtenue ou mesurer la performance d’un constituant ou d’un sous-ensemble. |
| SIN | Tester l’acquisition, le traitement, le stockage ou la restitution de l’information, ou vérifier le fonctionnement d’une architecture matérielle et logicielle. |

Pour l’autonomie, on compare les durées mesurées avant et après modification sous le même profil d’utilisation, avec des conditions initiales définies et le même critère de fin de service, pour établir s’il y a un gain. Si une durée minimale est exigée, on vérifie séparément que la durée mesurée après modification atteint au moins ce seuil. Pour la détection, on confronte la sortie observée à la sortie attendue dans chaque cas prévu. **La conclusion expérimentale porte sur les situations effectivement testées.**

## Le dossier et la banque nationale de sujets

Le dossier candidat comprend le **« Dossier ressources »**, adaptable localement pour la description du produit, les appareils, le protocole, le modèle et le logiciel de simulation, et le **« Travail demandé »**, dont les questions sont fixes. Le dossier des professeurs réunit la liste du matériel et son coût éventuel, les fichiers de simulation et d’impression 3D, les programmes, les relevés, les résultats de simulation et des propositions de conception.

La banque nationale publique annoncée compte environ trente sujets par enseignement spécifique, soit environ 120 la première année. L’établissement retient les situations compatibles avec ses équipements en accord avec l’IA-IPR STI. **Le jury attribue au candidat l’un des sujets retenus** (diapositives 9, 20 et 21).

## Bilan

La découverte fixe le critère de réussite. La conception justifie la modification proposée, la simulation en prévoit les effets et l’essai les vérifie sur le support. **La décision repose sur la comparaison des résultats avec l’exigence initiale.** En l’absence d’un cahier des charges particulier, de sorties de simulation et de relevés d’essai, la conformité d’un produit reste indéterminée.
