# DNB Professionnelle — Sciences 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/61259fa1e291640212e2beefb70d97c5c709961a#diff-89e2d0832fdbdde614df68275bf3a400ed735fb583834a10c7d1e7ef0e8b6a4c) |

## Présentation du sujet

Épreuve de **Sciences** du diplôme national du brevet, **série professionnelle**, session 2024 (code 24PROSCMEAG1) : durée **1 h 00**, notée sur **50 points**. Le candidat traite les **deux disciplines sur la même copie** : d'abord les **sciences de la vie et de la Terre (SVT)** — 30 minutes, 25 points, **5 questions** — puis la **technologie** — 30 minutes, 25 points, **4 questions**. Les pages 7/8 et 8/8 (documents réponse n°1 et n°2) sont à rendre avec la copie. L'usage de la calculatrice (mode examen actif, ou « type collège ») est autorisé ; le dictionnaire est interdit.

**Thèmes, découpage et notions mobilisées** :

- **SVT — « La toxoplasmose » (Q1 à Q5)** : maladie parasitaire causée par *Toxoplasma gondii* ; lecture d'un texte documentaire (Q1) ; lecture d'un tableau de sérologie avec valeurs de référence (Q2) ; transmission au fœtus pendant la grossesse et suivi médical (Q3) ; modes de contamination dans l'environnement et survie du parasite selon la température (Q4) ; justification de recommandations d'hygiène (Q5). Notions mobilisées : parasite, anticorps et réponse immunitaire, sérologie, grossesse et prévention.
- **Technologie — « Maison intelligente » (Q1 à Q4)** : la domotique (chauffage, volets, porte de garage, portail, éclairage) et le scénario « Je sors » (Q1) ; champs d'application de la domotique, tableau A (Q2) ; chaîne d'information et chaîne d'énergie du verrouillage automatique d'une porte, tableau B (Q3) ; traduction d'un algorigramme en programme, document réponse n°2 (Q4). Notions mobilisées : chaîne d'information (acquérir, traiter, communiquer), chaîne d'énergie (alimenter, distribuer, convertir, transmettre), algorithme (test si… alors… sinon).

**Difficulté et gestion du temps** : 30 minutes par discipline, soit en moyenne 6 minutes par question en SVT et 7 minutes 30 secondes en technologie. Les **points rapides à ne pas manquer** : SVT Q1 et Q2 (lecture directe de documents), technologie Q2 et Q3 (tableaux à compléter). Les questions qui demandent une **rédaction justifiée** sont SVT Q3, Q4 et Q5 et technologie Q1 : chaque affirmation doit y être reliée à un document ou à une connaissance du cours.

## Sciences de la vie et de la Terre (30 minutes — 25 points)

Cette partie porte sur le suivi de grossesse de madame Martin. Après avoir étudié les symptômes chez l'adulte (Q1), on cherche à savoir si madame Martin a déjà été contaminée (Q2), puis ce que ce résultat implique pour le fœtus et le suivi (Q3), enfin comment éviter la contamination (Q4–Q5). **Rappel de cours** : un parasite est un être vivant qui se développe aux dépens d'un autre organisme (l'hôte). **Rappel de cours** : après une contamination, l'organisme produit des **anticorps**, qui témoignent d'un contact avec le micro-organisme ; la sérologie mesure la quantité de ces anticorps dans le sang et se compare à des **valeurs de référence**.

### Q1
> [!INDICATION]
> La question demande une seule information du document 1 qui prouve le caractère bénin de la maladie chez l'adulte : chercher les pourcentages de cas avec et sans symptômes.

> [!INDICATION]
> Relire le début du document 1 : « ce n'est pas une maladie grave » est suivi de chiffres sur les symptômes.

#### Solution
D'après le document 1, la toxoplasmose « n'est pas une maladie grave » chez la personne contaminée : **dans 80 % des cas il n'y a aucun symptôme**, et dans 20 % des cas seulement de **légers symptômes** (fièvre modérée, mal de tête, fatigue). C'est cette information qui permet d'affirmer que la toxoplasmose n'est pas une maladie grave chez l'adulte. (On peut ajouter qu'après une première contamination, les personnes restent protégées toute leur vie.)

> [!METHODE]
> Pour « relever une information » dans un texte documentaire, on cite le passage exact (avec les chiffres) plutôt qu'on ne paraphrase.

> [!PIEGE]
> Ne pas confondre « pas grave chez l'adulte » et « sans danger » : le document 1 précise aussitôt le cas particulier de la grossesse, où la maladie peut avoir de très graves conséquences.

### Q2
> [!INDICATION]
> Dans le tableau du document 2, repérer le résultat de madame Martin et les deux valeurs de référence. Vérifier que les valeurs sont exprimées dans la même unité.

> [!INDICATION]
> De quel côté du seuil de 0,50 UI/mL se situe le résultat de madame Martin ? Lire l'en-tête de la colonne correspondante.

#### Solution
Le document 2 indique que les anticorps sont produits par l'organisme **après une contamination** et donne les valeurs de référence : une personne n'ayant jamais été contaminée a un dosage **inférieur à 0,50 UI/mL** ; une personne ayant été contaminée a un dosage **supérieur à 0,50 UI/mL**.

Or le résultat de madame Martin vaut **0,17 UI/mL** :

$$0{,}17\ \text{UI/mL} < 0{,}50\ \text{UI/mL}$$

Le dosage est inférieur au seuil de 0,50 UI/mL. D'après le document 2, il correspond à celui d'une personne qui n'a jamais été contaminée. **Madame Martin n'a donc jamais eu la toxoplasmose.**

> [!METHODE]
> Pour lire une sérologie, toujours comparer le dosage du patient à la valeur de référence de la bonne colonne (ici « jamais contaminée »), en vérifiant l'unité (UI/mL).

> [!PIEGE]
> Vérifier le sens de l'inégalité : « supérieur à 0,50 UI/mL » correspond à une personne déjà contaminée ; madame Martin est en dessous.

### Q3
> [!INDICATION]
> Deux documents à croiser : le document 1 pour les risques sur le fœtus (première contamination pendant la grossesse), le document 2 pour la conséquence sur le suivi (que faire quand la personne n'a jamais été contaminée ?).

> [!INDICATION]
> Q2 a montré que madame Martin n'a jamais été contaminée : elle n'est donc pas protégée. Quelles conséquences le document 1 attache-t-il à une première contamination pendant la grossesse ?

#### Solution
D'après le document 2, madame Martin n'a jamais été contaminée : elle n'est donc pas protégée. Si une **première contamination a lieu au cours de la grossesse**, le parasite peut contaminer le fœtus (document 1). **Risques pour le fœtus** : accouchement prématuré, anomalies du développement du cerveau et des yeux du fœtus — des conséquences qui peuvent être très graves.

**Conséquence pour le suivi de grossesse** (document 2) : si une personne n'a jamais été contaminée, la prise de sang est à refaire **tous les mois jusqu'à l'accouchement**. Le suivi de madame Martin comporte donc une sérologie de la toxoplasmose **chaque mois jusqu'à la naissance**, afin de détecter le plus tôt possible une éventuelle contamination pendant la grossesse.

> [!METHODE]
> Une question en deux temps (« risques… et conséquences… ») exige deux réponses séparées : d'un côté le danger médical (document 1), de l'autre la conduite à tenir (document 2).

### Q4
> [!INDICATION]
> Pour justifier que madame Martin peut rencontrer le parasite, mobiliser tous les exemples du document 3 : où vit le parasite, sur quoi se trouve-t-il, quels animaux le portent.

> [!INDICATION]
> Pour la température : le document 3 comporte un graphique « durée de survie du parasite selon la température ». Comment lit-on sur un graphique la température correspondant au maximum de survie ?

#### Solution
**Madame Martin peut rencontrer le parasite dans son environnement.** D'après le document 3, *Toxoplasma gondii* vit dans le sol (le sable, la terre) : il peut donc se retrouver à la surface de l'herbe, des légumes et des fruits poussant dans le sol ou près du sol. Des animaux herbivores comme le bœuf ou l'agneau peuvent être contaminés en se nourrissant, et le parasite passe alors de leur système digestif à leur sang et leurs muscles. Le chat peut être parasité parce qu'il a consommé un rongeur ou de l'herbe contaminés, et ses excréments peuvent alors contenir le parasite. Madame Martin peut donc rencontrer le parasite dans son environnement quotidien : la terre du jardin ou du bac à sable, les légumes et fruits non lavés poussant près du sol, la viande d'animaux herbivores, la litière du chat.

**Durée de survie maximale.** Sur le diagramme du document 3, la barre la plus haute atteint **300 jours**. Elle correspond à une température de **20 °C**.

> [!METHODE]
> Repérer la barre la plus haute, puis lire la durée sur l'axe vertical et la température au pied de cette barre, sur l'axe horizontal.

> [!PIEGE]
> Ne pas confondre « survie la plus longue » et « température la plus haute ». La hauteur des barres indique une durée en jours.

### Q5
> [!INDICATION]
> Pour chaque recommandation, repérer dans le document 3 la partie de l'aliment ou de l'environnement qui peut contenir le parasite.

> [!INDICATION]
> Comment le parasite pourrait-il entrer dans l'organisme ? Expliquer comment chaque geste limite ce risque.

#### Solution
- **Recommandation 1 — « Épluchez les fruits, lavez les légumes »** : d'après le document 3, le parasite présent dans le sol peut se retrouver à la surface des fruits et légumes poussant dans le sol ou près du sol ; l'eau élimine facilement le parasite à la surface des végétaux, et l'épluchage élimine la partie contaminée. Laver et éplucher évitent donc d'ingérer le parasite.
- **Recommandation 3 — « Faites bien cuire la viande »** : d'après le document 3, les animaux herbivores comme le bœuf ou l'agneau peuvent être contaminés et le parasite, capable de résister à la digestion, passe dans leur sang et leurs muscles : la viande peut donc contenir le parasite. À 70 °C, le graphique du document 3 indique une survie de 0 jour. Une cuisson à cœur détruit le parasite présent dans la viande et évite de l'ingérer vivant.
- **Recommandation 5 — « Demandez à quelqu'un d'autre de changer la litière du chat »** : d'après le document 3, le chat peut être parasité parce qu'il a lui-même consommé un rongeur ou de l'herbe contaminés. Ses excréments peuvent alors contenir le parasite et contaminer la litière. En changeant la litière, madame Martin risquerait de porter à sa bouche des mains souillées et d'avaler le parasite. Confier cette tâche à une autre personne évite ce risque.

> [!METHODE]
> Pour justifier une recommandation d'hygiène, enchaîner trois maillons : la source du parasite (document), le mode de transmission à l'homme, et l'action qui coupe cette transmission.

> [!PIEGE]
> Ne pas justifier la cuisson de la viande par « la viande crue est toujours dangereuse » sans lien avec le parasite : c'est le passage du parasite dans les muscles des herbivores (document 3) qui fonde la recommandation.

#### Compléments de cours — SVT (parasitisme, sérologie, grossesse et prévention)

**La toxoplasmose.** Maladie provoquée par le protozoaire *Toxoplasma gondii*. Chez l'adulte en bonne santé, elle est généralement bénigne (80 % de formes sans symptôme et 20 % de formes avec des symptômes légers d'après le document 1). Après une première contamination, l'organisme reste protégé. Le danger existe quand la **première contamination survient pendant la grossesse** : le parasite peut alors traverser le placenta et atteindre le fœtus (accouchement prématuré, lésions du cerveau et des yeux).

**Lecture d'une sérologie.** Les anticorps sont des protéines produites par l'organisme après le contact avec un micro-organisme. Pour interpréter le dosage des anticorps contre le parasite, on utilise les **valeurs de référence** du document 2 : ici, moins de 0,50 UI/mL = jamais contaminé ; plus de 0,50 UI/mL = déjà contaminé. **Conséquence pratique** : une femme enceinte non immunisée fait refaire sa sérologie tous les mois jusqu'à l'accouchement pour dépister une contamination récente.

**Le cycle du parasite dans l'environnement.** *Toxoplasma gondii* vit dans le sol et peut se déposer à la surface des végétaux poussant près du sol (l'eau de lavage les en débarrasse). Les herbivores s'infectent en broutant ; le parasite passe dans leur sang et leurs muscles. Le **chat** est l'hôte définitif. Il peut s'infecter en mangeant un rongeur ou de l'herbe contaminés et rejeter le parasite dans ses selles. L'homme peut avaler le parasite en consommant des végétaux mal lavés ou de la viande insuffisamment cuite, ou en portant à sa bouche des mains souillées par la litière d'un chat infecté — d'où les recommandations d'hygiène (lavage/épluchage, cuisson à cœur, gants et masque pour la litière, ou délégation à un tiers pour la femme enceinte).

## Technologie (30 minutes — 25 points)

Cette partie étudie la domotique appliquée à la maison : un scénario « Je sors » commandé depuis un smartphone (Q1), les champs d'application de la domotique (Q2), la chaîne d'information et la chaîne d'énergie du verrouillage automatique de la porte (Q3), et le programme qui traduit l'algorigramme (Q4). **Rappel de cours** : la **chaîne d'information** d'un objet technique acquiert (capteurs), traite (processeur) et communique (émetteur/récepteur) des informations ; la **chaîne d'énergie** alimente (source d'énergie), distribue, convertit (actionneurs comme un moteur) et transmet l'énergie. **Rappel de cours** : un algorithme se représente par un algorigramme ; un losange est un test (question oui/non) qui ouvre deux branches : « alors » et « sinon ».

### Q1
> [!INDICATION]
> Relire la liste des quatre actions du scénario « Je sors » dans le texte, puis classer l'avantage de chacune selon les trois attendus : confort, sécurité, économies d'énergie.

> [!INDICATION]
> Pour les économies d'énergie, penser à ce que font les lumières allumées et les volets ouverts (échanges thermiques avec l'extérieur).

#### Solution
Le scénario « Je sors » (figure 1) déclenche en une seule action, depuis le smartphone ou la tablette : le **verrouillage de la porte d'entrée**, l'**extinction des lumières**, la **fermeture des volets** et l'**activation de l'alarme**.

- **Confort** : une seule commande remplace quatre gestes ; la maison est « prête » quand on part, sans risquer d'oublier une lumière allumée ou une porte non verrouillée.
- **Sécurité** : la porte est verrouillée, l'alarme activée et les volets fermés, ce qui protège la maison contre les intrusions pendant l'absence. De plus, les capteurs de présence mettent le scénario en attente si quelqu'un est encore dans la maison (message « Présence maison »).
- **Économies d'énergie** : les lumières éteintes évitent toute consommation inutile ; les volets fermés limitent les échanges thermiques avec l'extérieur (moins de pertes de chaleur en hiver, moins d'apports de chaleur en été), d'où des économies de chauffage et de climatisation.

> [!METHODE]
> Pour une question « avantages » en trois registres, traiter chaque registre séparément et rattacher chaque action du scénario au registre qu'elle sert.

### Q2
> [!INDICATION]
> Relever les quatre noms placés sous les pictogrammes de la figure 2. À quel équipement ou à quel besoin chacun correspond-il ?

> [!INDICATION]
> Une fonction peut avoir plusieurs champs d'application. Pour chaque ligne, identifier l'équipement commandé, puis l'avantage que procure l'action.

#### Solution
Le tableau A du document réponse n°1 associe chaque fonction à un ou plusieurs des quatre champs de la figure 2.

| Fonctions | Champs d'application |
|---|---|
| Verrouiller la porte d'entrée | Ouvrants, sécurité (et confort) |
| Éteindre les lumières | Énergie |
| Fermer les volets | Ouvrants, sécurité et confort |
| Activer l'alarme | Sécurité |

La porte et les volets sont des **ouvrants**. Le verrouillage de la porte et la fermeture des volets renforcent la sécurité. L'automatisation de ces gestes améliore aussi le confort. L'ampoule de la figure 2 associe l'éclairage au champ **Énergie**. L'alarme protège la maison contre les intrusions.

> [!PIEGE]
> Ne pas associer « éteindre les lumières » à la sécurité : c'est d'abord une économie d'énergie (une lumière oubliée consomme pour rien).

### Q3
> [!INDICATION]
> Repérer les composants de la figure 3. Quelles sont les fonctions possibles de chacun (acquérir, communiquer, alimenter, distribuer, convertir) ?

> [!INDICATION]
> La figure 3 regroupe deux composants sous une même flèche. Distinguer celui qui reçoit un signal de celui qui distribue l'énergie électrique.

#### Solution
D'après la figure 3, le tableau B du document réponse n°1 se complète ainsi :

| Composants | Chaîne d'information | Chaîne d'énergie |
|---|---|---|
| Batterie | | X |
| Récepteur Wifi | X | |
| Commande du moteur | | X |
| Émetteur Wifi | X | |
| Moteur | | X |
| Capteur de position | X | |

Le **capteur de position** indique si la porte est ouverte ou fermée. L'**émetteur wifi** de la centrale d'alarme envoie l'ordre de verrouillage au **récepteur wifi** de la serrure. Ces trois composants appartiennent à la **chaîne d'information**.

Dans la **chaîne d'énergie**, la **batterie** fournit l'énergie électrique. La **commande du moteur** distribue cette énergie au moteur selon l'ordre reçu. Le **moteur** la convertit en mouvement pour actionner la serrure.

> [!METHODE]
> Pour classer un composant, se demander s'il manipule un signal (information) ou s'il fournit, distribue ou convertit de l'énergie. Ici, la commande du moteur agit sur son alimentation électrique.

> [!PIEGE]
> La batterie n'est pas dans la chaîne d'information même si elle alimente aussi l'électronique : dans ce tableau, son rôle est l'alimentation en énergie du moteur.

### Q4
> [!INDICATION]
> Suivre les deux branches de la figure 4. Laquelle porte le message « Présence maison » et laquelle exécute les quatre actions ?

> [!INDICATION]
> Sur le document réponse n°2, la comparaison avec 1 est déjà écrite. Quel nom placer dans la case vide à gauche du signe égal ?

#### Solution
L'algorigramme de la figure 4 teste d'abord la présence dans la maison : si une présence est détectée (**OUI**), le message « Présence maison » s'affiche et le scénario est mis en attente ; si la maison est vide (**NON**), le scénario s'applique normalement : verrouiller la porte, éteindre les lumières, fermer les volets, activer l'alarme. Le programme du document réponse n°2 traduit donc cette structure :

```text
quand je reçois [Action Je sors]
si Présence détectée = 1 alors
    afficher le message « Présence maison »
sinon
    verrouiller la porte
    éteindre les lumières
    fermer les volets
    activer l'alarme
```

> [!METHODE]
> Pour traduire un algorigramme en programme : le losange devient un « si … alors … sinon » ; chaque branche reçoit les actions dans l'ordre où elles s'enchaînent.

> [!PIEGE]
> Ne pas inverser les branches : c'est quand une présence est détectée (OUI) que le message s'affiche et le scénario attend ; c'est quand la maison est vide (NON) que les quatre actions s'exécutent. Le texte qui accompagne la figure 4 le confirme.

#### Compléments de cours — Technologie (domotique, chaînes fonctionnelles, algorithme)

**La domotique.** Ensemble des techniques permettant de contrôler de façon centralisée les équipements d'une maison : chauffage, volets roulants, porte de garage, portail, éclairage, alarme. Un **scénario** est une suite d'actions déclenchées par une seule commande (ici l'application « Je sors »). La figure 2 distingue quatre **champs d'application**. Les **ouvrants** désignent les équipements qui s'ouvrent et se ferment, comme la porte ou les volets. Les trois autres champs sont le **confort**, la **sécurité** et l'**énergie**.

**Chaîne d'information et chaîne d'énergie.** Dans le verrouillage automatique de la porte, la chaîne d'information permet d'**acquérir** la position de la porte (capteur) et de **communiquer** l'ordre de verrouillage (émetteur et récepteur wifi). Dans la chaîne d'énergie, la batterie sert à **alimenter** le système, la commande du moteur à **distribuer** l'énergie électrique et le moteur à la **convertir** en mouvement.

**Algorigramme et programme.** Un algorigramme représente un algorithme : début/fin, actions (rectangles), test (losange) avec deux branches OUI/NON. Dans le programme du document réponse n°2, le losange se traduit par un bloc « si … alors … sinon … ». Ici : si une présence est détectée, on affiche « Présence maison » et le scénario attend ; sinon on verrouille la porte, on éteint les lumières, on ferme les volets et on active l'alarme.

## Bilan

**Méthodes à retenir** :

- **SVT** : lire un tableau de sérologie en comparant le dosage à la bonne valeur de référence (Q2 : 0,17 UI/mL < 0,50 UI/mL → jamais contaminée) ; croiser deux documents pour distinguer les risques médicaux (document 1) des conséquences pratiques sur le suivi (document 2 : sérologie mensuelle) (Q3) ; justifier une recommandation d'hygiène par la chaîne « source du parasite → mode de transmission → action qui coupe la transmission » (Q5) ; repérer la barre la plus haute du diagramme et lire la température correspondante (Q4).
- **Technologie** : un scénario domotique se juge selon trois registres — confort (une seule commande), sécurité (verrouillage, alarme, volets, détection de présence), économies d'énergie (lumières éteintes, isolation par les volets) (Q1) ; classer un composant en chaîne d'information (capteur, émetteur/récepteur) ou chaîne d'énergie (batterie, commande du moteur, moteur) selon qu'il manipule un signal ou de la puissance (Q3) ; traduire un algorigramme en test « si … alors … sinon » en respectant le sens des branches OUI/NON (Q4).

**Pré-requis à revoir** : parasite et anticorps, sérologie et valeurs de référence, grossesse et prévention ; domotique et champs d'application, chaîne d'information / chaîne d'énergie d'un objet technique, algorigramme (test, branches).

**Questions classiques transposables** : SVT Q2 (lecture de tableau à valeurs de référence), SVT Q5 (justification de recommandations d'hygiène), technologie Q3 (classement chaîne d'information / chaîne d'énergie), technologie Q4 (algorigramme → programme).
