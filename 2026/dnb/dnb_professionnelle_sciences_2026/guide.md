# DNB Professionnelle — Sciences 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e72b413e08da74d1501a668f433c59a868218524#diff-34167595cfd45f43ad8d273da87f6c28f36e5a6d4f20f3cd55d71aa6ace85769) |

## Présentation du sujet

Épreuve de **Sciences** du diplôme national du brevet, **série professionnelle**, session 2026 (code 26PROSCMEAG1) : durée **1 h 00**, notée sur **20 points**. Le candidat traite les **deux disciplines sur la même copie** : d'abord la **physique-chimie** (30 minutes, 10 points, **5 questions**), puis les **sciences de la vie et de la Terre (SVT)** (30 minutes, 10 points, **5 questions**, la question 2 étant en deux temps 2a et 2b). L'usage de la calculatrice (mode examen actif, ou « type collège ») est autorisé ; le dictionnaire est interdit. L'énoncé insiste : « Les essais et les démarches engagées, même non aboutis, sont pris en compte. » La question 3 de physique-chimie précise que la qualité de la rédaction sera évaluée.

**Thèmes, découpage et notions mobilisées** :

- **Physique-chimie — « Energy Observer : un véritable laboratoire flottant » (Q1 à Q5)** : énergies renouvelables (solaire, éolienne) (Q1) ; relation $E = P \times t$, unité kWh, conversion minutes/heures (Q2) ; comparaison d'une production variable (intervalle 50–150 kWh/jour) à un besoin fixe (Q3) ; tests d'identification des gaz et protocole expérimental (Q4) ; électrolyse de l'eau et critère d'une transformation chimique (Q5). **Les parties 1 et 2 sont indépendantes** : on peut commencer par celle que l'on préfère.
- **SVT — « La protection des amphibiens » (Q1 à Q5)** : cycle de vie du crapaud commun, habitats forêt/mares, métamorphose (branchies puis poumons) (Q1, Q2a, Q2b) ; lecture graphique d'une probabilité de mortalité en fonction du trafic routier (Q3, Q4) ; actions de l'Homme favorables ou défavorables (protection Natura 2000, barrages à bâches, route) (Q5).

**Difficulté et gestion du temps** : 30 minutes par discipline, soit environ 6 minutes par question en physique-chimie et 5 minutes par réponse en SVT en comptant séparément les questions 2a et 2b. Les **points rapides à ne pas manquer** : Q1 et Q2 de physique-chimie (connaissance directe et calcul direct), Q1, Q2a et Q2b de SVT (repérage dans les documents). Les questions qui demandent une **rédaction soignée** sont les Q3 (2,5 points, 2 à 3 lignes) et Q4 (2 points, protocole détaillé) de physique-chimie et la Q5 de SVT (3 points, 4 à 6 lignes) : chaque affirmation doit y être justifiée par un document ou une connaissance.

## Physique-Chimie (30 minutes — 10 points)

**Partie 1 — Propulsion du navire.** Cette partie relie les sources d'énergie du navire (Q1) à l'énergie électrique consommée par ses moteurs (Q2), puis à ce que les panneaux photovoltaïques peuvent fournir chaque jour (Q3). **Rappel de cours** : l'énergie électrique se compte en **kilowattheures (kWh)** : si la puissance $P$ est en kilowatts (kW) et la durée $t$ en heures (h), alors $E = P \times t$ s'exprime directement en kWh (1 kWh = énergie fournie par un appareil de 1 kW fonctionnant pendant 1 h).

### Q1
> [!INDICATION]
> Pour chaque élément ① et ② du document 1, se demander quelle ressource naturelle il capte : un rayonnement lumineux ou un mouvement de l'air ?

> [!INDICATION]
> Dans la liste proposée (le vent, les courants marins, la biomasse, le Soleil), éliminer les sources d'énergie qu'aucun des deux éléments n'utilise.

#### Solution
- ① **Panneaux photovoltaïques** : la source d'énergie renouvelable utilisée est **le Soleil** (les panneaux convertissent l'énergie lumineuse solaire en énergie électrique).
- ② **Voile rigide** : la source d'énergie renouvelable utilisée est **le vent** (la voile rigide capte l'énergie du vent pour propulser le navire).

> [!PIEGE]
> Une voile rigide et une voile souple utilisent la même source d'énergie. Les courants marins et la biomasse ne sont captés par aucun des deux éléments du document 1.

### Q2
> [!INDICATION]
> Appliquer la relation fournie $E = P \times t$ avec la puissance maximale des moteurs indiquée dans l'énoncé.

> [!INDICATION]
> Attention aux unités : la relation donne des kWh si $P$ est en kW et $t$ en h. Commencer par convertir 45 minutes en heures.

#### Solution
La relation donnée est $E = P \times t$, avec $P = 84\ \text{kW}$ et $t = 0{,}75\ \text{h}$ (45 minutes).

$$E = P \times t$$

$$E = 84\ \text{kW} \times 0{,}75\ \text{h}$$

$$\boxed{E = 63\ \text{kWh}}$$

**L'énergie électrique nécessaire au fonctionnement des moteurs à puissance maximale pendant 45 minutes est de 63 kWh.**

> [!METHODE]
> Toujours commencer par l'expression littérale, poser les valeurs **avec les bonnes unités** (kW et h), puis calculer : on obtient directement des kWh, sans conversion supplémentaire.

> [!PIEGE]
> Ne pas oublier la conversion 45 min = 0,75 h : écrire $t = 45$ dans $E = P \times t$ n'aurait pas de sens ici, puisque la relation attend des heures pour donner des kWh.

### Q3
> [!INDICATION]
> Les besoins journaliers ont été calculés à la question 2 ; l'énoncé donne un **intervalle** de production journalière des panneaux photovoltaïques.

> [!INDICATION]
> Comparer la plus petite valeur de production possible à ces besoins journaliers : que se passe-t-il ce jour-là ? L'énoncé nomme d'ailleurs les causes de variation de la production.

#### Solution
La production varie de 50 à 150 kWh par jour selon la saison, la météo et la latitude.
À 50 kWh, **il manque 13 kWh** pour couvrir les **63 kWh** nécessaires aux moteurs.

> [!PIEGE]
> Ne pas comparer les besoins au maximum de production (150 kWh/jour) : c'est le **minimum** de production (50 kWh/jour) qui peut manquer par rapport aux 63 kWh nécessaires.

**Partie 2 — Le couplage solaire-dihydrogène.** Le navire produit du dihydrogène par électrolyse de l'eau de mer, pour alimenter ensuite une pile à combustible. **Rappel de cours** : pour identifier un gaz, on associe un détecteur à une observation caractéristique (document 2). Une **transformation chimique** est une transformation au cours de laquelle les **espèces chimiques** changent (réactifs consommés, produits formés) tandis que les **atomes** sont conservés.

### Q4
> [!INDICATION]
> Dans le document 2, quel détecteur réagit spécifiquement au dihydrogène, et quelle observation caractéristique est attendue ?

> [!INDICATION]
> Rédiger le protocole en trois temps : prélèvement de l'échantillon de gaz, approche du détecteur, observation. Préciser le matériel et la précaution de sécurité liée à un gaz inflammable.

#### Solution
D'après le document 2, le dihydrogène se reconnaît au test de **l'allumette enflammée**, qui provoque une **légère détonation**.

**Protocole expérimental** :

- **Matériel** — Un tube à essais contenant un très petit échantillon du gaz recueilli, une allumette et des lunettes de protection.
- **Étapes** — Au laboratoire, l'enseignant porte des lunettes de protection et éloigne le tube de l'électrolyseur. Il maintient l'ouverture du tube vers le bas, car le dihydrogène est moins dense que l'air. Il approche une allumette enflammée de l'orifice et écoute.
- **Observation et conclusion** — Si une **légère détonation** se fait entendre, le gaz recueilli contient du **dihydrogène** $\mathrm{H_2}$ (document 2).

Schéma du test :

```text
   tube à essais retourné
   ┌────────────┐
   │  gaz (H2 ?)│   tube maintenu ouvert vers le bas
   │            │   orifice du tube
         ▲
   allumette enflammée approchée de l'orifice
   → si légère détonation, présence de dihydrogène
```

> [!METHODE]
> Pour identifier un gaz, on applique son **test caractéristique** (document 2) : bûchette incandescente pour le dioxygène, eau de chaux pour le dioxyde de carbone, allumette enflammée pour le dihydrogène (légère détonation). Un protocole s'écrit toujours en précisant le matériel, les étapes et l'observation attendue.

> [!PIEGE]
> Ne pas confondre avec le test du dioxygène (la bûchette incandescente se **rallume**) : ici, c'est une **détonation** qui caractérise le dihydrogène. Ne jamais non plus approcher une flamme d'un grand volume de dihydrogène mélangé à l'air.

### Q5
> [!INDICATION]
> Relire l'équation du document 3 : les espèces de départ (réactifs) sont-elles les mêmes que les espèces d'arrivée (produits) ?

> [!INDICATION]
> Compter les atomes de chaque élément de chaque côté de l'équation : que remarquez-vous ? Conclure avec la définition d'une transformation chimique.

#### Solution
L'équation de la réaction donnée dans le document 3 est :

$$\mathrm{2\,H_2O \rightarrow 2\,H_2 + O_2}$$

Au cours de l'électrolyse, le **réactif** (l'eau $\mathrm{H_2O}$) est consommé et de **nouvelles espèces chimiques** apparaissent : le dihydrogène $\mathrm{H_2}$ et le dioxygène $\mathrm{O_2}$, qui ont des propriétés différentes de l'eau (le dihydrogène détonne légèrement à la flamme, le dioxygène rallume une bûchette incandescente — document 2). Les **espèces chimiques ne sont pas conservées**, alors que les **atomes le sont** (4 atomes H et 2 atomes O de chaque côté de l'équation) : c'est le critère d'une **transformation chimique** (et non d'un simple changement d'état). L'électrolyseur consomme de l'**énergie électrique** pour réaliser cette transformation.

> [!PIEGE]
> Ce n'est pas un changement d'état (l'eau ne devient pas de la vapeur) : les molécules d'eau sont détruites et de nouvelles molécules sont formées. C'est la nature des espèces qui change, pas seulement leur état.

## Sciences de la vie et de la Terre (30 minutes — 10 points)

Cette partie s'appuie sur quatre documents : la zone Natura 2000 des Landes de la Poterie et la route qui sépare la forêt des mares (document 1), le cycle de vie du crapaud commun (document 2), le graphique de mortalité en fonction du trafic routier (document 3) et les barrages à bâches installés le long des routes (document 4). **Lecture graphique** : quand on connaît l'abscisse (valeur sur l'axe horizontal), on lit la valeur correspondante sur la courbe, puis on projette sur l'axe vertical.

### Q1
> [!INDICATION]
> Sur la carte du document 1, repérer les deux zones entourées de pointillés et lire leurs légendes.

> [!INDICATION]
> Parmi les quatre affirmations A, B, C, D, une seule associe correctement le milieu de vie adulte et le milieu de reproduction.

#### Solution
**Réponse B** : les amphibiens vivent en forêt et se reproduisent dans des mares.

La carte du document 1 indique que la forêt est la zone de vie des adultes et que les mares sont leur zone de reproduction.

### Q2a
> [!INDICATION]
> Chercher dans le document 2 tout ce qui ne peut se faire, ou ne peut exister, que dans l'eau.

> [!INDICATION]
> Deux idées distinctes sont attendues : l'une concerne la reproduction, l'autre concerne la respiration du stade larvaire (les têtards).

#### Solution
Chez le crapaud commun, le milieu aquatique est indispensable à deux étapes du cycle de vie (document 2).

1. **La reproduction exige un milieu aquatique** : l'accouplement et la ponte des œufs se font dans les mares. Sans eau, l'espèce ne pourrait donc pas se reproduire.
2. **Le stade larvaire est exclusivement aquatique** : les têtards respirent dans l'eau grâce à leurs branchies ; hors de l'eau, ils ne peuvent pas respirer et meurent.

> [!METHODE]
> Pour expliquer pourquoi un milieu est indispensable à une espèce, repérer à quelles étapes de sa vie elle en dépend et préciser ce qui lui manquerait si ce milieu disparaissait.

### Q2b
> [!INDICATION]
> Repérer dans le document 2 les deux moments où les crapauds changent de milieu de vie, et préciser le sens du déplacement (forêt vers mare, ou mare vers forêt).

#### Solution
Les crapauds se déplacent d'un milieu de vie à l'autre à **deux périodes de l'année** :

- **vers le mois de février**, au début de la période de reproduction : les adultes quittent la forêt pour rejoindre les mares ;
- **au printemps**, les adultes regagnent la forêt et les jeunes crapauds la rejoignent après leur métamorphose.

> [!PIEGE]
> Distinguer le départ des adultes vers les mares (vers février) et le trajet des adultes et des jeunes vers la forêt (au printemps).

### Q3
> [!INDICATION]
> Sur le graphique du document 3, repérer le palier à 100 % de probabilité de mortalité, puis projeter sur l'axe des abscisses.

> [!INDICATION]
> L'axe des abscisses est gradué en véhicules par jour : lire la valeur à partir de laquelle la courbe atteint 100 %.

#### Solution
Sur le graphique du document 3, le premier point du palier à 100 % a pour abscisse 5 000 véhicules par jour.

Les crapauds ont donc 100 % de risque d'être écrasés en traversant la route **à partir de 5 000 véhicules par jour**.

> [!METHODE]
> Lecture graphique d'un seuil : repérer le palier (ordonnée maximale) de la courbe, puis lire l'abscisse à partir de laquelle ce palier est atteint.

### Q4
> [!INDICATION]
> Le document 1 donne le trafic de la route des Landes de la Poterie : placer cette valeur sur l'axe des abscisses du document 3 et lire l'ordonnée de la courbe.

> [!INDICATION]
> Entre quelles graduations de l'axe horizontal se trouve cette valeur ? Repérer le point correspondant et lire sa hauteur à l'aide des graduations de l'axe vertical.

#### Solution
La route des Landes de la Poterie a un trafic de **500 véhicules par jour** (document 1). Sur le graphique du document 3, 500 se situe à mi-chemin entre 0 et 1 000 sur l'axe horizontal. Le point correspondant se trouve aux trois quarts de l'intervalle entre 0 et 20 % sur l'axe vertical.

$$\boxed{P(\text{être écrasé}) \approx 15\ \%}$$

Un crapaud qui traverse cette route pendant sa migration a donc **environ 15 % de risque d'être écrasé**.

> [!METHODE]
> Lecture graphique avec une abscisse connue (donnée d'un autre document) : on place la valeur sur l'axe horizontal, on rejoint la courbe, puis on lit l'ordonnée sur l'axe vertical.

### Q5
> [!INDICATION]
> Relire les quatre documents. Quelles actions humaines protègent les amphibiens ? Lesquelles leur nuisent ?

> [!INDICATION]
> On attend **deux actions de chaque sorte**, en 4 à 6 lignes. Pour chacune, préciser son effet sur la vie ou la reproduction des amphibiens.

#### Solution
**Interdire l'abattage des arbres** préserve l'habitat des adultes (doc. 1).
Les bénévoles **font traverser sans danger** les amphibiens recueillis dans les seaux (doc. 4).
En revanche, la **circulation routière** expose les crapauds à l'écrasement (doc. 3).
**Assécher les mares** détruit les sites de ponte et l'habitat des têtards (doc. 2).

> [!METHODE]
> Dans une question « actions favorables / défavorables », classer d'abord les informations des documents selon leur effet sur la survie des amphibiens, puis compléter éventuellement par une connaissance de cours ; chaque action citée doit être reliée à un document ou à une notion.

## Bilan

**Méthodes à retenir** :

- **Physique-chimie** : relier chaque équipement à sa source d'énergie renouvelable (Q1) ; poser $E = P \times t$ avec $P$ en kW et $t$ en h pour obtenir des kWh, après avoir converti les minutes en heures (Q2) ; comparer un besoin fixe à une production donnée sous forme d'intervalle, en testant la borne inférieure (Q3) ; identifier un gaz par son test caractéristique et rédiger un protocole (matériel, étapes, observation, précaution) (Q4) ; reconnaître une transformation chimique au fait que les espèces changent tandis que les atomes sont conservés (Q5).
- **SVT** : s'appuyer sur le cycle de vie d'une espèce pour distinguer ses milieux de vie et leurs rôles (Q1, Q2a, Q2b) ; lire l'abscisse du début d'un palier à partir d'une probabilité donnée (Q3) et l'ordonnée d'un point à partir du trafic connu (Q4) ; dans une question d'actions humaines, classer les informations des documents selon leur effet sur la survie de l'espèce (Q5).

**Prérequis à revoir** : énergies renouvelables (solaire, éolienne) et unité d'énergie (kWh) ; tests d'identification de $\mathrm{O_2}$, $\mathrm{CO_2}$, $\mathrm{H_2}$ ; définition de la transformation chimique (réactifs, produits, conservation des atomes) ; cycle de vie des amphibiens (métamorphose, branchies puis poumons) ; lecture de graphiques et de cartes ; statut de protection Natura 2000.

**Questions classiques transposables à d'autres sujets** : calcul d'énergie électrique à partir d'une puissance et d'une durée (Q2) ; comparaison production/consommation avec des valeurs encadrées (Q3) ; protocole de test d'identification d'un gaz (Q4) ; justification qu'une réaction est une transformation chimique (Q5) ; lecture graphique d'un seuil ou d'une ordonnée (Q3, Q4 de SVT) ; milieux de vie et déplacements saisonniers d'une espèce (Q1, Q2a, Q2b de SVT).
