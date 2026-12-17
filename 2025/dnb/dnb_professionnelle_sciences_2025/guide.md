# DNB Professionnelle — Sciences 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/84f12cf55512323ff70dfa1f0d7e0182368a5e13#diff-6962a8552f116c5f8ff9b2228d5af6f94447ba47c48a6b3faff9448b7d931295) |

## Présentation du sujet

Épreuve de **Sciences** du diplôme national du brevet, **série professionnelle**, session 2025 (code 25PROSCMEAG1) : durée **1 h 00**, notée sur **50 points**. Le candidat traite les **deux disciplines sur la même copie** : d'abord la **physique-chimie** (30 minutes, 25 points, **6 questions**, en deux parties indépendantes), puis la **technologie** (30 minutes, 25 points, **4 questions**). La page 8/8 (document réponse n°1 : tableau A et programme Scratch) est à rendre avec la copie. L'usage de la calculatrice (mode examen actif, ou « type collège ») est autorisé ; le dictionnaire est interdit. En physique-chimie, l'énoncé demande de laisser les traces de la recherche sur la copie, même si la réponse est inachevée. Elles comptent dans la notation.

**Thèmes, découpage et notions mobilisées** :

- **Physique-chimie — « La pollution plastique des océans » (Q1 à Q6)** : lecture d'une formule chimique et de la classification périodique (Q1) ; masse volumique et condition de flottabilité (Q2) ; tests d'identification de l'eau et du dioxyde de carbone, produits d'une combustion (Q3) ; protocole de mesure du pH (Q4) ; échelle de pH et caractère acide (Q5) ; pictogrammes de danger (Q6). **Les parties 1 et 2 sont indépendantes** : on peut commencer par celle que l'on préfère.
- **Technologie — « Station d'eau potable autonome » (Q1 à Q4)** : énergies renouvelables intermittentes et complémentarité éolien/solaire (Q1) ; lecture d'une courbe hauteur de pompage = f(débit) avec un seuil de débit optimal (Q2) ; chaîne fonctionnelle du système (composants → fonctions) (Q3) ; traduction d'un algorigramme en programme Scratch (Q4).

**Difficulté et gestion du temps** : 30 minutes par discipline, soit environ 5 minutes par question en physique-chimie et 7 min 30 s en technologie. Les **points rapides à ne pas manquer** : Q1, Q2, Q5 et Q6 de physique-chimie (connaissances directes) et Q3 de technologie (tableau à compléter sur le document réponse n°1). Les questions qui demandent une **rédaction soignée** sont Q3 et Q4 de physique-chimie (justifier les identifications et détailler un protocole) ainsi que Q1 et Q2 de technologie. Pour la Q4 de technologie, compléter directement les quatre cases du programme Scratch sur la page 8/8.

## Physique-Chimie (30 minutes — 25 points)

**Partie 1 — Le polychlorure de vinyle.** Le PVC est une matière plastique obtenue à partir du chlorure de vinyle $\mathrm{C_2H_3Cl}$. **Rappel de cours** : dans une formule chimique, l'indice placé en bas à droite d'un symbole indique le nombre d'atomes de cet élément dans la molécule (pas d'indice signifie 1 atome) ; le document 1 (classification périodique) donne le nom de chaque élément à partir de son symbole. **Rappel de cours** : la masse volumique $\rho$ d'un corps se compare à celle du liquide pour prévoir la flottabilité : le corps coule si $\rho_{\text{corps}} > \rho_{\text{liquide}}$, flotte si $\rho_{\text{corps}} < \rho_{\text{liquide}}$.

### Q1
> [!INDICATION]
> Lire la formule $\mathrm{C_2H_3Cl}$ symbole par symbole : quels éléments chimiques y figurent, et avec quels indices ?

> [!INDICATION]
> Utiliser le document 1 pour traduire chaque symbole (C, H, Cl) en nom d'élément, puis compter les atomes grâce aux indices.

#### Solution
La formule chimique de la molécule de chlorure de vinyle est $\mathrm{C_2H_3Cl}$. D'après le document 1 (extrait de la classification périodique), la molécule contient :

- **2 atomes de carbone** (symbole C, numéro atomique 6, nom « Carbone ») ;
- **3 atomes d'hydrogène** (symbole H, numéro atomique 1, nom « Hydrogène ») ;
- **1 atome de chlore** (symbole Cl, numéro atomique 17, nom « Chlore »).

**La molécule de chlorure de vinyle contient 2 atomes de carbone, 3 atomes d'hydrogène et 1 atome de chlore.**

> [!PIEGE]
> Ne pas confondre symbole et nom : le document 1 donne les deux (ex. : numéro atomique 17, symbole Cl, nom « Chlore »). L'indice 3 de H compte **3 atomes d'hydrogène**, et l'absence d'indice après Cl signifie **1 atome**.

### Q2
> [!INDICATION]
> Le document 2 donne la condition de flottabilité et un tableau de masses volumiques : comparer celle du PVC à celle de l'eau de mer.

> [!INDICATION]
> Attention au sens de l'inégalité : « coule si la masse volumique est plus grande que celle de l'eau de mer » — quelle valeur du tableau faut-il comparer à 1 030 g/L ?

#### Solution
D'après le document 2, une matière plastique **coule** dans l'eau de mer si sa masse volumique est **plus grande** que celle de l'eau de mer, dont la masse volumique moyenne vaut $1\,030\ \text{g/L}$.

Or le document 2 donne pour le PVC :

$$\rho_{\text{PVC}} = 1\,350\ \text{g/L}$$

$$1\,350\ \text{g/L} > 1\,030\ \text{g/L}$$

**Le PVC coule dans l'eau de mer**, car sa masse volumique ($1\,350\ \text{g/L}$) est supérieure à celle de l'eau de mer ($1\,030\ \text{g/L}$).

> [!METHODE]
> Pour prévoir si un corps coule ou flotte dans un liquide, comparer leurs masses volumiques dans la **même unité** (ici g/L) et appliquer la condition du document.

> [!PIEGE]
> Ne pas conclure « flotte » : dans le tableau, le PP (900 g/L) et le PE (940 g/L) flottent, mais le PVC (1 350 g/L) est le seul à dépasser 1 030 g/L.

**Partie 2 — Combustion du PVC.** Au laboratoire, on brûle du PVC et on fait passer les gaz formés d'abord sur du **sulfate de cuivre anhydre**, puis dans de **l'eau de chaux**. **Rappel de cours** : les tests d'identification du document 4 — le sulfate de cuivre anhydre **blanc** devient **bleu** en présence d'**eau** ; l'eau de chaux se **trouble** en présence de **dioxyde de carbone** ; une allumette enflammée provoque une **détonation** au contact du dihydrogène ; une allumette incandescente se **ravive** au contact du dioxygène. **Rappel de cours** : le pH mesure le caractère acide ou basique d'une solution aqueuse : pH < 7 acide, pH = 7 neutre, pH > 7 basique.

### Q3
> [!INDICATION]
> Relier chaque observation de l'énoncé (sulfate de cuivre anhydre bleui, eau de chaux troublée) au test positif correspondant du document 4.

> [!INDICATION]
> Chaque observation met en évidence une espèce chimique : traduire le test positif en nom de l'espèce.

#### Solution
D'après le document 4, le sulfate de cuivre anhydre qui **devient bleu** est le test positif de la présence d'**eau** ($\mathrm{H_2O}$), et l'eau de chaux qui **se trouble** est le test positif de la présence de **dioxyde de carbone** ($\mathrm{CO_2}$).

Les deux observations faites lors de la combustion du PVC (document 3) mettent donc en évidence **deux produits de la combustion** :

- **l'eau** $\mathrm{H_2O}$ (le sulfate de cuivre anhydre devient bleu) ;
- **le dioxyde de carbone** $\mathrm{CO_2}$ (l'eau de chaux se trouble).

> [!PIEGE]
> Ne pas confondre les tests : l'eau de chaux trouble → dioxyde de carbone, et non dioxygène (le dioxygène se reconnaît à l'allumette incandescente qui se ravive).

### Q4
> [!INDICATION]
> Une mesure de pH se fait avec quel appareil de mesure, ou avec quel consommable gradué en couleurs ?

> [!INDICATION]
> Rédiger le protocole en trois temps comme à l'habitude : matériel, étapes détaillées, lecture du résultat. Ne pas oublier l'étalonnage si l'on choisit le pH-mètre.

#### Solution
**Protocole expérimental de mesure du pH** après barbotage du gaz de combustion dans l'eau déminéralisée

Mettre des lunettes de protection et des gants adaptés. Placer la solution à tester dans un bécher propre et choisir l'une des deux méthodes.

- **Avec un pH-mètre**, prévoir de l'eau distillée et deux solutions de pH connu pour l'étalonnage (pH 7 et pH 4 par exemple).
  1. Étalonner le pH-mètre avec les solutions de pH 7 puis de pH 4 en rinçant la sonde à l'eau distillée entre les deux.
  2. Rincer à nouveau la sonde à l'eau distillée et l'égoutter sans la frotter.
  3. Plonger la sonde dans la solution aqueuse en agitant doucement.
  4. Attendre que la valeur affichée se stabilise, puis la lire.
- **Avec du papier pH**, prévoir le nuancier et une tige de verre propre.
  1. Déposer une goutte de la solution sur un morceau de papier pH à l'aide d'une tige de verre propre.
  2. Comparer la couleur obtenue avec le nuancier fourni.
  3. En déduire une valeur approchée du pH.

```text
   bécher contenant la solution aqueuse
   ┌─────────────────────┐
   │  ~~~~~~~~~~~~~~~~~  │   sonde du pH-mètre
   │  ~~~~~~~~~~~~~~~~~  │   plongée dans la solution, agitation douce
   └─────────────────────┘   lecture après stabilisation de l'affichage
```

> [!METHODE]
> Une seule technique suffit. Préciser le **matériel**, les **étapes** et la façon de **lire le résultat**. Un schéma légendé peut compléter le texte.

> [!PIEGE]
> Ne pas oublier l'**étalonnage** du pH-mètre avec les solutions de pH connu avant la mesure, ni le rinçage de la sonde à l'eau distillée entre deux mesures.

### Q5
> [!INDICATION]
> Où se situe la valeur pH = 2 par rapport au pH de neutralité 7 ?

> [!INDICATION]
> Relire la définition du caractère acide d'une solution aqueuse.

#### Solution
Le pH mesuré vaut 2. Or une solution aqueuse est **acide** lorsque son pH est **strictement inférieur à 7** (et basique lorsqu'il est supérieur à 7).

$$2 < 7$$

**La solution obtenue est acide**, car son pH (2) est inférieur à 7.

> [!METHODE]
> Retenir les trois zones de l'échelle de pH : pH < 7 acide, pH = 7 neutre, pH > 7 basique. Plus le pH est petit (inférieur à 7), plus la solution est acide.

### Q6
> [!INDICATION]
> Un pH de 2 décrit une solution très acide : quel danger cela représente-t-il pour la peau et les matériaux ?

> [!INDICATION]
> Relier ce danger à l'un des trois pictogrammes proposés (corrosif, inflammable, dangereux pour l'environnement) en observant ce que chacun représente.

#### Solution
Une solution de pH égal à 2 est **très acide**. Elle peut provoquer des brûlures de la peau et des lésions des yeux.

**Le pictogramme a) « Corrosif »** peut donc figurer sur le flacon de cette solution. Le pH seul ne permet pas de conclure que la solution est inflammable (b) ou dangereuse pour l'environnement (c).

> [!PIEGE]
> Une brûlure chimique peut se produire sans flamme. Le pictogramme « Inflammable » signale un risque de départ de feu.

## Technologie (30 minutes — 25 points)

Le système étudié fournit de l'eau potable de façon autonome après un ouragan : pompage au point d'eau (1), filtration (4), stockage dans un réservoir (5), le tout installé dans un conteneur (6), et alimenté en énergie par des panneaux solaires photovoltaïques (3) et deux éoliennes (2) qui rechargent des batteries. **Rappel de cours** : les productions solaire et éolienne sont intermittentes (le Soleil ne brille pas la nuit, le vent ne souffle pas toujours) ; associer deux sources complémentaires réduit les périodes sans production. **Rappel de cours** : dans un graphique, pour lire une ordonnée connaissant l'abscisse, on place la valeur sur l'axe horizontal, on rejoint la courbe verticalement, puis on lit la valeur sur l'axe vertical.

### Q1
> [!INDICATION]
> Quelles sont les conditions de production de chaque source : les panneaux solaires ont besoin de quoi ? les éoliennes ont besoin de quoi ?

> [!INDICATION]
> Ces conditions se réalisent-elles aux mêmes moments de la journée ou de l'année ? Que se passe-t-il quand une seule source est installée ?

#### Solution
Les éoliennes et les panneaux solaires photovoltaïques sont deux sources d'énergie **intermittentes et complémentaires** :

- les **panneaux solaires** produisent surtout **le jour, par temps ensoleillé** ;
- les **éoliennes** produisent quand la **vitesse du vent** le permet, ce qui peut arriver **la nuit ou par temps couvert**, quand les panneaux ne produisent pas (ou peu).

Les associer permet donc de **lisser la production d'électricité** au cours de la journée et de limiter les périodes sans recharge des batteries. Quand les deux sources ne produisent rien, les batteries peuvent alimenter la pompe grâce à l'énergie stockée. Le réservoir permet à la population de se servir en eau **24 h/24**.

> [!METHODE]
> Pour justifier l'association de deux sources d'énergie, comparer leurs **conditions de fonctionnement** (météo, moment de la journée) et repérer quand l'une peut produire de l'électricité alors que l'autre en produit peu ou pas.

> [!PIEGE]
> Ne pas répondre seulement « pour produire plus » : l'intérêt est la **complémentarité temporelle** (jour/nuit, beau temps/vent), qui réduit les périodes sans recharge des batteries. Une nuit sans vent, aucune des deux sources ne produit d'électricité.

### Q2
> [!INDICATION]
> La condition « fonctionnement optimal » est un seuil sur le débit (4 m³/h). Sur la courbe hauteur = f(débit), où ce seuil intervient-il ?

> [!INDICATION]
> Repérer l'ordonnée du point d'abscisse 4 m³/h. Quand on se déplace vers la droite pour dépasser ce débit, comment varie la hauteur ?

#### Solution
Pour un fonctionnement **optimal**, le débit de la pompe doit être **supérieur à 4 m³/h** (énoncé). La courbe de la figure 2, hauteur de pompage en fonction du débit, est **décroissante** : plus le débit augmente, plus la hauteur de pompage possible diminue.

Sur la figure 2, on part de **4 m³/h** sur l'axe horizontal, on monte jusqu'à la droite puis on lit **30 m** sur l'axe vertical.

La **hauteur limite est donc de 30 m**. À cette hauteur, le débit maximal vaut seulement 4 m³/h. Pour dépasser ce débit, il faut une **hauteur de pompage strictement inférieure à 30 m**.

> [!METHODE]
> Pour lire un seuil sur une courbe, repérer sa valeur sur l'axe des abscisses, rejoindre la courbe puis lire l'ordonnée. Vérifier si la consigne autorise l'égalité au seuil.

> [!PIEGE]
> À débit nul, on lit environ 53 m. La graduation 60 m marque le haut de l'axe. Pour la question posée, il faut partir du débit de 4 m³/h.

### Q3
> [!INDICATION]
> Reprendre le texte de présentation et la légende de la figure 1 : chaque composant (1 à 6) est décrit avec le rôle qu'il joue dans la chaîne.

> [!INDICATION]
> Une même fonction peut être assurée par **deux composants**. Repérer cette fonction puis chercher les deux composants dans la légende.

#### Solution
D'après la figure 1 et le texte de présentation, le tableau A se complète ainsi :

| Fonctions | Composants associés |
|---|---|
| Amener l'eau au système | **Pompe d'aspiration de l'eau** (composant 1) |
| Débarrasser l'eau de ses impuretés | **Système de filtration** (composant 4) |
| Alimenter le système en énergie | **Panneaux solaires photovoltaïques** (3) et **éoliennes** (2) |
| Stocker l'eau potable | **Réservoir** (composant 5) |
| Contenir et transporter le système | **Conteneur** (composant 6) |

> [!METHODE]
> Pour associer composants et fonctions, s'appuyer sur la **chaîne fonctionnelle** décrite dans le texte (pompage → filtration → stockage, énergie solaire/éolienne, conteneur pour le transport).

> [!PIEGE]
> Ne pas oublier que la fonction « Alimenter le système en énergie » comporte **deux** composants (panneaux solaires **et** éoliennes), comme le précise l'énoncé.

### Q4
> [!INDICATION]
> Relire l'algorigramme de la figure 4 : quelles sont les deux questions testées, dans quel ordre, et quelles actions sont déclenchées ?

> [!INDICATION]
> Un programme qui surveille en permanence des capteurs utilise une boucle infinie : traduire chaque losange de l'algorigramme en un bloc « si … alors ».

#### Solution
D'après la figure 4, la pompe démarre quand le niveau bas est détecté et s'arrête quand le niveau haut est atteint. Dans les quatre cases du document réponse n°1, on inscrit de haut en bas **Bas**, **Démarrer la pompe**, **Haut** puis **Arrêter la pompe**.

```text
quand le drapeau vert est cliqué
répéter indéfiniment
    si (Niveau Réservoir = Bas) alors
        Démarrer la pompe
    fin
    si (Niveau Réservoir = Haut) alors
        Arrêter la pompe
    fin
fin
```

Entre les deux niveaux, aucun des deux tests n'est vrai. La pompe **conserve son état**. Elle continue donc à fonctionner pendant le remplissage et reste arrêtée pendant que le niveau redescend.

> [!METHODE]
> Traduction algorigramme → Scratch : « Début » → « quand le drapeau vert est cliqué » ; les tests en boucle → « répéter indéfiniment » + « si … alors » ; les actions → les blocs correspondants. L'ordre des deux tests suit l'algorigramme (Niveau Bas d'abord, Niveau Haut ensuite).

> [!PIEGE]
> Ne pas oublier la **boucle** : sans « répéter indéfiniment », le programme ne testerait les capteurs qu'une seule fois. Ne pas inverser les actions (démarrer sur niveau bas, arrêter sur niveau haut).

## Bilan

**Méthodes à retenir** :

- **Physique-chimie** : lire une formule chimique indice par indice et traduire les symboles avec la classification périodique (Q1) ; comparer des masses volumiques dans la même unité pour prévoir coule/flotte (Q2) ; associer chaque observation expérimentale au test positif du document 4 pour nommer les produits formés (Q3) ; rédiger un protocole de mesure de pH (matériel, étapes, résultat) avec pH-mètre étalonné ou papier pH (Q4) ; situer pH = 2 sur l'échelle de pH pour conclure « acide » (Q5) ; relier le danger d'une solution très acide au pictogramme « Corrosif » (Q6).
- **Technologie** : justifier l'association de deux sources d'énergie par la complémentarité de leurs conditions de fonctionnement (Q1) ; lire la hauteur limite de 30 m à 4 m³/h et rester sous cette hauteur pour dépasser le débit demandé (Q2) ; compléter un tableau composants/fonctions à partir de la chaîne fonctionnelle décrite (Q3) ; traduire un algorigramme en blocs Scratch (boucle infinie + tests « si … alors ») (Q4).

**Pré-requis à revoir** : lecture des formules chimiques et classification périodique ; masse volumique et flottabilité ; tests d'identification de l'eau, du dioxyde de carbone, du dihydrogène et du dioxygène ; mesure du pH et échelle de pH ; pictogrammes de danger (corrosif, inflammable, environnement) ; énergies renouvelables et intermittence ; lecture de graphiques ; algorigrammes et blocs Scratch (boucle, test conditionnel).

**Questions classiques transposables à d'autres sujets** : composition d'une molécule à partir de sa formule (Q1) ; coule/flotte selon les masses volumiques (Q2) ; identification de produits de combustion par leurs tests caractéristiques (Q3) ; protocole de mesure du pH (Q4) ; caractère acide ou basique d'une solution (Q5) ; choix d'un pictogramme de danger (Q6) ; complémentarité de sources d'énergie renouvelables (Q1 technologie) ; lecture d'une courbe avec seuil (Q2 technologie) ; tableau composants/fonctions d'un système technique (Q3 technologie) ; traduction algorigramme → Scratch (Q4 technologie).
