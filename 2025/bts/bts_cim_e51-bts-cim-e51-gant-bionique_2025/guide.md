# BTS CIM — E51 — Gant bionique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c66a58ae4ac7fc6854354293256b6bc01a73805#diff-fe2acbef51765acdd24897132ff7ba8374c21c0363dd3d953b71d8871890fbec) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et pré-industrialisation dure **quatre heures**, pour un coefficient de 2. Le dossier comprend 19 pages techniques, six pages de travail demandé et huit pages de documents-réponses. Le sujet autorise une calculatrice en mode examen ou une calculatrice sans mémoire. Les résultats sont demandés au millième.

Le gant BIOHAND assiste la prise d’un objet pour limiter l’effort de l’opérateur. La pression mesurée au doigt commande une unité de traction. Un motoréducteur entraîne une vis par poulies et courroie, puis l’écrou déplace le crochet qui entraîne la tirette du câble. Le sujet étudie la fabrication du carter de transmission et celle de ce crochet.

- **Partie 1, Q1.1 à Q4.4.** Comparer le frittage et l’injection pour une série annuelle, choisir un polymère à l’aide de deux graphes, interpréter une simulation de remplissage et préparer la conception du moule. Les choix d’orientation et d’éjection se lisent en retournant mentalement le carter.
- **Partie 2, Q5.1 à Q7.5.** Exploiter des tables de jeu et de cisaillement, choisir la disposition en bande et la presse, puis modifier la gamme de découpe et dimensionner les ressorts du dévêtisseur.

Le temps indicatif du sujet réserve **25 min à la lecture, 1 h 55 au carter et 1 h 40 au crochet**. Les comparaisons de coûts, la surface par pas, les efforts et les ressorts s’obtiennent par des calculs courts. Réserver du temps aux croquis des DR2 à DR8, en repérant au préalable les vues et les plans de coupe dans le dossier technique. Les croquis du corrigé sont textuels et leurs légendes indiquent les tracés à reporter.

## Partie 1 — Production du carter

### Activité 1 — Étude économique

Dans le modèle affine, la pente est un **coût variable par pièce** et l’ordonnée à l’origine est l’**investissement d’outillage**. Avant de diviser, identifier l’unité de production de chaque donnée du DT11, le carter, le lot d’impression ou le cycle d’injection. Les calculs gagnent à être conservés sous forme exacte jusqu’au seuil.

### Q1.1

> [!INDICATION]
> Ramener le coût d’un lot de frittage et celui d’un cycle d’injection à un carter.

> [!INDICATION]
> Le DT11 indique ce que contient une moulée. Repérer où interviennent la matière, le coût horaire et les deux empreintes.

#### Solution

| Terme du coût | Fabrication additive par frittage | Injection plastique |
|---|---|---|
| Coût unitaire $A$ | $10\times 8/120$, matière comprise, soit **0,667 €/carter** | $(30/200+0{,}05)/2$, soit **0,100 €/carter** |
| Coût d’outillage $B$ | Machine existante et aucun outillage spécifique chiffré, soit **0 €** | Carcasse et deux empreintes, $1\,200+2\times 500$, soit **2 200 €** |

Une moulée fournit deux carters. Le coût de la matière et le coût de la machine par cycle sont donc tous deux ramenés à une pièce.

> [!PIEGE]
> La cadence de la presse est exprimée en cycles par heure. Multiplier par le nombre d’empreintes donne la cadence en pièces par heure. Le prix matière du DT11 est attaché au cycle et se répartit de la même manière.

### Q1.2

> [!INDICATION]
> Dans le modèle demandé, repérer le poste qui subsiste à quantité nulle et celui qui croît avec chaque carter.

#### Solution

Pour $n$ carters, les coûts totaux en euros sont donnés par les deux expressions affines suivantes. Le coefficient du frittage est conservé sous sa forme exacte pour la suite.

$$\boxed{C_{t,\mathrm{frittage}}(n)=\frac{2}{3}n}$$

$$\boxed{C_{t,\mathrm{injection}}(n)=\frac{1}{10}n+2\,200}$$

> [!METHODE]
> Comparer les droites en deux temps. À l’origine, seul l’outillage compte. À mesure que la quantité augmente, l’écart de coût variable par pièce peut compenser l’investissement initial.

### Q1.3

> [!INDICATION]
> Le seuil est une abscisse d’intersection. Quelle égalité faut-il résoudre ?

> [!INDICATION]
> Une fois l’abscisse obtenue, chercher le premier nombre entier de pièces auquel la droite d’injection passe en dessous de l’autre.

#### Solution

L’égalité des coûts correspond à la quantité $n_*$ définie par

$$\frac{2}{3}n_*=\frac{1}{10}n_*+2\,200.$$

On en déduit

$$n_*=\frac{2\,200}{2/3-1/10}.$$

L’intersection se situe à **3 882,353 carters**. Comme le coût unitaire d’injection est inférieur, **l’injection devient moins chère à partir de 3 883 carters** dans le modèle demandé.

> [!PIEGE]
> Déterminer la quantité entière à partir de l’intersection calculée avec le coefficient exact de la Q1.2. Arrondir prématurément le prix unitaire du frittage déplace l’intersection de plusieurs pièces.

### Q1.4

> [!INDICATION]
> Comparer les deux coûts totaux pour la quantité annuelle. L’outillage figure dans le coût de la première série.

#### Solution

La série de 5 000 carters dépasse le seuil. Sur la première année, outillage compris, on obtient

$$C_{t,\mathrm{frittage}}(5\,000)\simeq 3\,333{,}333\ \mathrm{EUR}.$$

$$C_{t,\mathrm{injection}}(5\,000)=2\,700{,}000\ \mathrm{EUR}.$$

L’économie atteint **633,333 € dès la première série annuelle**. La cadence passe de $120/8$, soit 15 carters/h, à $2\times200$, soit 400 carters/h. **Le changement de procédé est économiquement pertinent** pour la production demandée.

> [!METHODE]
> L’énoncé annonce une production récurrente. Dans le modèle, l’outillage est payé à l’origine. Chaque nouvelle pièce produite accroît ensuite l’écart en faveur du procédé dont le coût unitaire est le plus faible.

### Activité 2 — Choix d’un matériau

Le module de Young traduit la raideur élastique, la dureté Vickers mesure la résistance à l’enfoncement et la ténacité indique la résistance à la propagation d’une fissure. Chaque graphe filtre deux propriétés. La famille recherchée doit passer les deux filtres pour qu’un grade candidat puisse être examiné.

### Q2

> [!INDICATION]
> Sur le graphe prix-module, tracer les deux bornes du module et le plafond du prix. Sur le graphe dureté-ténacité, repérer les deux seuils de propriétés.

> [!INDICATION]
> Relever les familles qui ont une partie de leur domaine dans la fenêtre de chaque graphe, puis croiser les deux résultats.

#### Solution

**Proposition pour le DR1 — polypropylène (PP), dans un grade répondant aux quatre critères.**

| Graphe du DT8 | Sélection à reporter | Lecture pour le PP |
|---|---|---|
| 1, prix et module de Young | Entre 1 et 2 GPa, en dessous de 2 €/kg | Une partie du domaine PP se trouve à droite de 1 GPa et sous la limite de prix. |
| 2, dureté Vickers et ténacité | Au moins 10 HV, à droite de 2 MPa·m$^{1/2}$ | Le haut du domaine PP atteint 10 HV et au-delà, avec une ténacité supérieure à la limite. |

Le PE et le PS échouent notamment en ténacité. Le PET et le PVC du graphe ont un module supérieur à 2 GPa. Les deux graphes désignent le PP comme famille à retenir. **La conformité du grade choisi se vérifie sur ses quatre caractéristiques**, puisqu’une partie seulement du domaine PP passe le filtre de dureté.

> [!PIEGE]
> Chaque ellipse décrit une plage de propriétés. Une intersection suffit pour présélectionner une famille. La fiche d’un même grade doit ensuite réunir les quatre propriétés, puisque le point retenu sur un graphe ne désigne pas à lui seul un grade exact.

### Activité 3 — Étude de rhéologie

Une **ligne de soudure** se forme lorsque deux fronts de matière se rejoignent. Une **inclusion d’air** provient d’un volume d’air isolé dans l’empreinte et une **retassure** d’un retrait local, souvent au droit d’une masse épaisse. Associer chaque carte à son défaut permet de choisir une action sur le moule ou sur la pièce.

### Q3.1

> [!INDICATION]
> Chercher sur le DT10 la carte qui superpose les lignes de soudure et la température des fronts.

> [!INDICATION]
> Comparer les températures au voisinage de ces lignes à la plage de transformation, puis repérer les fixations concernées par le trajet d’une ligne.

#### Solution

Sur le DT10, des fronts se rejoignent vers l’extrémité opposée au seuil et en aval d’obstacles comme les perçages et le bossage. Les températures du front lues sur la carte sont comprises entre **236,950 et 239,375 °C**, dans la plage de transformation de **215 à 245 °C**. Les fronts sont encore assez chauds pour se ressouder selon ce critère. **La carte thermique ne met pas en évidence de faiblesse par jonction à froid.** La tenue locale des lignes voisines des fixations se vérifie sur les premiers carters.

> [!METHODE]
> Une soudure apparaît dès que des fronts se rejoignent après avoir contourné un obstacle. Pour apprécier sa sévérité, examiner la température de la jonction et l’usage de la zone. Un serrage de vis sollicite davantage la matière autour d’un trou que les zones courantes de protection.

### Q3.2

> [!INDICATION]
> Utiliser le seuil du DT9 pour s’orienter. Regrouper les points rouges du DT10 par zone du carter.

> [!INDICATION]
> Pour chaque zone, chercher un chemin continu entre la poche d’air et l’extérieur en utilisant les interfaces présentes sur le dessin.

#### Solution

- **Extrémité arrondie opposée au seuil.** Le point rouge du DT10 se situe au raccord du fond et de la paroi, à distance du plan de joint. Placer à cet endroit un insert éventé dans le noyau. Relier sa fine rainure à un dégagement débouchant à l’extérieur du moule.
- **Bossage central et extrémités de son renfort.** Éventer au voisinage des points rouges par une broche ou un éjecteur éventé, ou par un joint d’insert au droit des points d’accumulation. Un méplat ou une micro-rainure conduit l’air vers un dégagement débouchant. La portée côté empreinte retient la matière et limite la bavure.

```text
Poche d’air → entrée mince au point de piégeage → dégagement → extérieur
               joint de moule, broche ou insert selon la zone
```

> [!METHODE]
> Dessiner l’entrée d’évent au dernier point atteint par la matière. À cet endroit, le passage doit rester assez fin pour contenir la matière. Après cette portée, un dégagement plus grand limite la résistance à l’écoulement de l’air.

### Q3.3

> [!INDICATION]
> Mettre la tache de retassure en correspondance avec le détail E du DT7. Examiner l’épaisseur cumulée au raccord du renfort avec la paroi.

#### Solution

La zone rouge-orangé du DT10 coïncide avec le renfort du bossage. **Amincir ou évider ce renfort au raccord avec la paroi**, en conservant le fût autour de la fixation et une nervure de liaison. Le fond du carter garde une épaisseur aussi régulière que possible. Les raccords arrondis évitent une variation brutale d’épaisseur.

```text
Coupe de principe au raccord du renfort et du fond

    renfort massif                 nervure amincie
        █████                            ██
        █████                            ██
    ━━━━━━━━━━━ fond               ━━━━━━━━━━━ fond
```

La diminution de la masse locale réduit le retrait différentiel à l’origine de la retassure.

> [!METHODE]
> Dans une zone épaisse, la matière au cœur se refroidit plus tard. Son retrait peut attirer vers l’intérieur une peau déjà formée. Sur le croquis, distinguer le renfort dont on peut enlever du volume et le cylindre de matière nécessaire autour du passage de vis.

### Q3.4

> [!INDICATION]
> Pour conclure, examiner dans l’ordre le remplissage de l’empreinte, la température des fronts et la possibilité de corriger les défauts localisés.

#### Solution

Le DT9 montre un remplissage complet en environ **0,723 s**, avec une pression maximale de **23,44 MPa** en fin de remplissage. Le DT10 situe les températures du front dans la plage de transformation. **L’injection est retenue sous réserve d’éventer les deux zones de piégeage et de corriger la surépaisseur du renfort.** Une nouvelle simulation et les premiers essais devront confirmer l’évacuation de l’air, l’état des surfaces et la tenue aux fixations.

> [!METHODE]
> La validation de préconception porte d’abord sur la possibilité de remplir et de fabriquer la pièce. L’essai sur pièces produites sert ensuite à constater si les évents fonctionnent et si le profil modifié répond aux exigences d’aspect et de tenue.

### Activité 4 — Conception du moule d’injection

Dans un moule à deux plaques, l’orientation de la pièce fixe la répartition des formes entre le fixe et le mobile. Le réseau d’alimentation relie la carotte au seuil, qui est son dernier passage avant l’empreinte. La batterie d’éjection agit une fois le moule ouvert. Sur les coupes, suivre séparément la pièce, les éléments solidaires du noyau et les organes mobiles d’éjection.

### Q4.1

> [!INDICATION]
> Pour chaque silhouette, repérer de quel côté se trouve l’intérieur du carter. Imaginer le retrait du plastique sur l’organe qui forme cette surface.

> [!INDICATION]
> Utiliser les deux trous Ø2 pour reconnaître l’extrémité du carter où aboutit l’alimentation latérale du DT9.

#### Solution

Sur les deux vues du DR2, tracer le **plan de joint dans le plan de la face ouverte de la bride**, perpendiculaire à la direction d’ouverture. Le marquer par le trait mixte à losanges du DT9. Reporter le **seuil latéral sur le petit bord de la bride, entre les deux trous Ø2**, au point indiqué par la simulation DT9. On reconnaît ce bord au petit décrochement de la bride sur la coupe A-A du DT7. Placer le point noir au joint et orienter la flèche vers la pièce **en haut de la solution 1 (↓) et en bas de la solution 2 (↑)**.

```text
       DR2, solution 1                  DR2, solution 2
            ◇                                          ◇
            ↓                                          ┆
            ●█████████████                █████████████┆
                        ██                ██
   mobile    noyau      ██ fixe    mobile ██    noyau    fixe
   (bleu)               ██ (rouge) (bleu) ██             (rouge)
            ┆█████████████                █████████████●
            ┆                                          ↑
            ◇                                          ◇
       ◇ plan de joint     ● seuil     █ carter (bossage omis)
```

| Disposition | Tracé et couleurs à reporter sur le DR2 | Avantage | Inconvénient |
|---|---|---|---|
| 1 | Joint sur le bord gauche de la section. Colorier en bleu le noyau intérieur et le côté mobile à gauche, en rouge l’empreinte extérieure et le côté fixe à droite. | Le retrait serre le carter sur le noyau mobile. L’éjection est accessible et les traces se placent sur la bride ou à l’intérieur. | L’éjection doit décoller le carter sans déformer sa paroi mince. |
| 2 | Joint sur le bord droit de la section. Colorier en bleu l’empreinte extérieure côté mobile à gauche, en rouge le noyau intérieur et le côté fixe à droite. | L’extérieur de la pièce est accessible depuis le côté mobile. Le seuil latéral reste possible. | Le retrait tend à retenir la pièce sur le noyau fixe. Cette disposition demanderait un dispositif de transfert ou d’éjection côté fixe. |

**Solution 1 retenue.** À l’ouverture, le carter accompagne le noyau mobile et se trouve du côté de la batterie d’éjection du moule à deux plaques.

> [!METHODE]
> Sur la coupe, tracer d’abord la limite d’ouverture qui permet un démoulage par translation. Placer ensuite la zone d’arrivée de matière. Le relief de la pièce indique ce qui appartient à chaque demi-moule et permet de justifier son comportement à l’ouverture.

### Q4.2

> [!INDICATION]
> Chercher des plages planes et pleines sur lesquelles un effort peut être appliqué pour dégager le noyau.

> [!INDICATION]
> Comparer la répartition des appuis ponctuels et celle d’une plaque agissant sur la bride. Examiner ce que devient le bossage central dans chaque cas.

#### Solution

**DR3, éjecteurs cylindriques.** Une implantation possible comporte quatre éjecteurs Ø3 mm. Deux arrivent sur les coins pleins de la bride à l’extrémité opposée aux trous Ø2. Deux poussent sur le fond intérieur vers l’autre extrémité, symétriquement de part et d’autre de l’axe et en retrait des parois. La coupe C-C passe entre les éjecteurs. Les coupes locales ci-dessous passent par l’axe d’un éjecteur de chaque paire. En vue de face côté noyau, reporter les quatre zones d’appui.

```text
                   extrémité sans perçages de bride
                   ┌─────────────────────┐
                   │ ●                 ● │  appui sur la bride
                   │       bossage       │
                   │      ●       ●      │  appui dans le fond
                   │ ○                 ○ │  trous Ø2 existants
                   └─────────────────────┘
                      ● éjecteur Ø3

Coupes locales, batterie à gauche, carter en coupe (█)
                                  joint
                                    ↓
  ┃━━━━━━ éjecteur Ø3 ━━━━━━━━━━━━━→███  bride
  ┃                                 │
  ┃━━━━━━ éjecteur Ø3 ━━━━━━━━━━━━━━━━━━━━━━━━━━━→██  fond
                   guidage dans le noyau
```

**DR4, plaque dévêtisseuse.** Dessiner une plaque mobile ajourée au profil du noyau. Hachurer la face plane d’appui de la bride autour de l’ouverture, au droit de la matière et en laissant libres les passages des broches. En coupe C-C, montrer la plaque d’éjection périphérique avançant autour du noyau.

```text
Coupe C-C du DR4, bossage central omis
                                     carter (█)
                 ┌────────┐   ↓
              →  │ plaque │██████████████████
                 └────────┘                 ██
                          noyau             ██
                 ┌────────┐                 ██
              →  │ plaque │██████████████████
                 └────────┘
Les deux appuis appartiennent à la même plaque ajourée.
```

| Système | Avantages | Inconvénients |
|---|---|---|
| Cylindriques | Éléments standards simples. Points d’appui répartissables selon la géométrie. | Appuis ponctuels et marques circulaires. Risque de flexion locale du fond mince. Les broches occupent certains appuis utiles. |
| Plaque dévêtisseuse | Effort mieux réparti sur la bride. Pas de marques ponctuelles dans le fond. | Plaque profilée supplémentaire à guider et à usiner. Effort appliqué essentiellement à la périphérie du carter. |

**Entre ces deux propositions, la plaque dévêtisseuse est préférable pour la bride et la paroi mince d’environ 1,5 mm.** Le bossage central peut toutefois nécessiter son propre appui à l’éjection.

> [!PIEGE]
> À l’échelle 2:1 du DR3, l’emprise d’un éjecteur Ø3 représente un cercle de 6 mm sur le dessin à taille nominale d’impression. Vérifier le cercle entier autour de son centre et représenter des appuis répartis de part et d’autre de l’axe.

### Q4.3

> [!INDICATION]
> Tracer le joint et le circuit de matière. Identifier ensuite les éléments qui forment le trou étagé et ceux qui dégagent le bossage.

> [!INDICATION]
> Suivre les mouvements au moment de l’ouverture puis de l’éjection. Reporter les ajustements là où un élément coulisse réellement.

#### Solution

Sur le DR5, tracer pour **une seule empreinte** le joint vertical entre les deux plaques porte-empreinte. À gauche, le noyau mobile forme l’intérieur et sa poche façonne l’extérieur du bossage central. À droite, l’empreinte fixe forme l’extérieur du carter. Prolonger la carotte existante jusqu’au joint. Au joint, tracer la branche du canal vers le petit bord de la bride puis le seuil latéral réduit de la Q4.1.

```text
 MOBILE (bleu)                       JOINT       FIXE (rouge)
                                       │
 Arrache-carotte en Z (gris) ──────→ [pied] ◀──── carotte (orange)
                                       │ canal au joint
                                       ● seuil en haut de la bride (DR5)
 Batterie → tubulaire 1 (violet) ─────→│ appui annulaire du bossage
 Semelle → broche mobile Ø2,20 (gris) ─┼─▶◀─ broche fixe Ø3,50
                                       │
                          noyau mobile │ enveloppe extérieure fixe

Détail axial du trou étagé du DT7, moule fermé (█ carter)
                             joint   contact des broches
                               ↓     ↓
           noyau mobile        ██████████████████████████████
  ┌──── tubulaire 1 ──────────┐██████┌────────────────────────
  └───────────────────────────┘██████│
  ───────────────────────────────────┤
             broche Ø2,20            │      broche Ø3,50
  ───────────────────────────────────┤
  ┌───────────────────────────┐██████│
  └──── tubulaire 1 ──────────┘██████└────────────────────────
           noyau mobile        ██████████████████████████████
                               ├─────┼───────────────────────┤
                                1 mm          7,50 mm
  Ø4 H7/g6 entre noyau et tubulaire
  Ø2,20 H5/g6 entre tubulaire et broche mobile
```

- **Noyau et broches.** Centrer le noyau dans la plaque porte-empreinte mobile et l’immobiliser axialement par son talon épaulé et la contre-plaque. La broche Ø2,20, guidée par le tubulaire, est solidaire de la semelle mobile par sa tête retenue. Elle avance de 1 mm dans la pièce à partir de la face d’appui du tubulaire. À droite, centrer et épauler la broche Ø3,50 dans le fixe, avec reprise de l’effort sur son appui arrière. Les deux broches se touchent en fermeture pour mouler le trou étagé débouchant du DT7.
- **Tubulaire 1.** Capturer sa tête entre plaque et contre-plaque d’éjection. Au repos, son nez affleure l’appui annulaire du bossage. La batterie pousse le tubulaire vers la droite après ouverture. La tige centrale reste en place par rapport au noyau mobile et le tubulaire dégage le bossage autour de cette tige.
- **Jeux à porter sur le croquis.** Les ajustements proposés assurent le coulissement du tubulaire dans le noyau et sur la broche. Le DT13 impose le diamètre extérieur $D_1$ g6 et l’alésage $D$ H5. Dégager les passages hors des portées de guidage et laisser la course de la batterie libre le long de la broche. Les 52 mm libres du DR5 permettent une course d’éjection de 10 mm, par exemple, supérieure à la profondeur totale du carter de 8,50 mm. Représenter les appuis sans interstice au joint et au contact axial des deux broches en position fermée.
- **Arrache-carotte.** En face de la carotte, ajouter un arrache-carotte en Z côté mobile, porté par la batterie. Le décrochement conserve la carotte et le canal côté mobile pendant l’ouverture. Prévoir le dégagement de la moulée hors du Z après la poussée de la batterie.

> [!METHODE]
> Sur une coupe d’éjection, distinguer la face qui forme la pièce, la portée de guidage et la retenue de tête. Le fixe et le mobile s’écartent d’abord. Puis, dans le demi-moule mobile, la batterie avance par rapport au noyau. Cette lecture donne les jeux à prévoir derrière les portées et les zones au contact de la matière.

### Q4.4

> [!INDICATION]
> Compter d’abord les éléments sur une seule empreinte du DT11. Suivre ensuite chaque axe dans le DR5, du dos de la tête jusqu’à la pointe.

> [!INDICATION]
> Lire sur le DT13 quel diamètre désigne l’alésage du tubulaire, puis chercher une longueur disponible pour chaque diamètre.

#### Solution

Selon le DT11, une empreinte reçoit **deux éjecteurs Ø3, un tubulaire central et deux tubulaires aux trous de bride**. Le diamètre $D$ du DT13 est l’alésage de la douille. Les diamètres de broche sont donc 2,20 mm au centre et 2 mm aux deux autres trous. Pour ces alésages, le catalogue donne un diamètre extérieur $D_1$ de 4 mm.

La tête d’un éjecteur est logée du côté arrière de la plaque d’éjection, contre la contre-plaque d’éjection. Pour une face d’appui au joint, la longueur totale minimale se calcule ainsi à partir du DR5.

$$L_{\text{éjecteur}}=(20+52+50+40)\ \mathrm{mm}.$$

La longueur minimale des cylindriques Ø3 et des tubulaires est de **162 mm**. Les longueurs des broches sont calculées avec un dos de tête en appui sur la face intérieure de la semelle mobile, côté tasseaux. La longueur de base jusqu’au joint vaut

$$L_0=(105+50+40)\ \mathrm{mm}.$$

Ajouter 1 mm pour la partie Ø2,20 du trou étagé central et 1,50 mm d’épaisseur de bride pour les broches Ø2. Les pointes arrivent ainsi à l’obturation côté fixe.

| Nom | Diamètre nominal | Quantité pour le moule à deux empreintes | Longueur minimale | Référence DT12 ou DT13 proposée |
|---|---|---:|---:|---|
| Éjecteur cylindrique | Ø3 mm | 4 | 162 mm | `644-3-200` |
| Tubulaire 1 | Ø2,20 intérieur, Ø4 extérieur | 2 | 162 mm | `626-2,2-175` |
| Broche du tubulaire 1 | Ø2,20 mm | 2 | 196 mm | `641-2,2-250` |
| Tubulaire 2 | Ø2 intérieur, Ø4 extérieur | 4 | 162 mm | `626-2-175` |
| Broche du tubulaire 2 | Ø2 mm | 4 | 196,50 mm | `641-2-200` |

**Choisir une longueur disponible au moins égale à la longueur minimale, puis ajuster les nez à l’empreinte et les pointes aux appuis.** À Ø2,20, la longueur de 200 mm est absente de la gamme 641 du DT12. Sur le DT7, l’axe de chaque trou de bride se trouve à $(19-15)/2=2$ mm du bord latéral. Le rayon extérieur du tubulaire 2 vaut aussi 2 mm. Son appui est donc tangent au bord aux cotes nominales, sans marge pour un décentrage.

> [!METHODE]
> Distinguer la longueur totale à acheter de celle après ajustage. Pour les deux douilles retenues, le catalogue donne une portée intérieure calibrée X de 35 mm. Une mise à longueur de 175 à 162 mm laisse, en principe, 22 mm de cette portée si la coupe se fait au nez. Reprendre le montage retenu pour vérifier l’engagement et la position de repos.

## Partie 2 — Production du crochet d’entraînement

### Activité 5 — Détermination des jeux

Le jeu entre deux diamètres concentriques se répartit par moitié sur chaque côté. Les abaques du dossier l’expriment en pourcentage de l’épaisseur. En poinçonnage, la zone lisse du **trou** est formée par le poinçon. Lors d’un découpage du contour d’une **pièce** conservée, c’est l’ouverture de la matrice qui sert de référence dimensionnelle.

### Q5.1

> [!INDICATION]
> Identifier la colonne d’aspect donnant la plus faible bavure avant d’examiner les valeurs de jeu.

> [!INDICATION]
> Au DT15, croiser la colonne ainsi trouvée avec la matière du dessin du crochet. Convertir le pourcentage en millimètres.

#### Solution

Le crochet est en **S235, acier doux, d’épaisseur 1 mm** d’après le DT16. Le **cas 3** du DT14 minimise la hauteur de bavure, comprise entre 3 et 6 % de l’épaisseur. Dans la ligne « acier doux » du DT15, ce cas donne un jeu **diamétral** compris entre 8 et 10 % de l’épaisseur.

$$J_{d,\min}=0{,}080\ \mathrm{mm}.$$

$$J_{d,\max}=0{,}100\ \mathrm{mm}.$$

$$\boxed{IT_J=0{,}020\ \mathrm{mm}}$$

Le jeu radial correspondant, à tracer sur un seul côté, est compris entre **0,040 et 0,050 mm**.

> [!METHODE]
> L’intervalle de tolérance est la différence entre les jeux extrêmes. Pour passer de l’intervalle diamétral à l’intervalle radial, diviser les deux bornes et leur écart par deux.

### Q5.2

> [!INDICATION]
> Le résultat recherché est un trou dans la bande. Repérer l’arête qui forme sa zone lisse et celle autour de laquelle la chute se détache.

#### Solution

Pour obtenir le trou du poste 2, le **poinçon est de diamètre nominal 2,200 mm**. La matrice est plus grande du jeu diamétral.

$$D_{\mathrm{matrice}}=D_{\text{poinçon}}+J_d.$$

Pour un poinçon au diamètre nominal, l’ouverture de matrice est comprise entre **2,280 et 2,300 mm**, soit **Ø2,290 ± 0,010 mm**. En fabrication, vérifier les deux diamètres conjoints pour tenir le jeu. Par exemple, si l’on alloue ±0,005 mm au poinçon et ±0,005 mm à la matrice autour de leurs valeurs nominales, le jeu reste dans l’intervalle demandé.

> [!PIEGE]
> Les deux jeux extrêmes de l’assemblage combinent la plus petite matrice avec le plus grand poinçon, puis la plus grande matrice avec le plus petit poinçon. Cette vérification explique la répartition proposée des tolérances de fabrication.

### Q5.3

> [!INDICATION]
> Identifier sur le DT17 les deux faces entre lesquelles se trouve la tôle, puis la ligne à partir de laquelle commence la pénétration en matrice.

#### Solution

Outil fermé, la tôle est serrée contre la face de matrice. Placer l’extrémité du poinçon à **1 mm sous cette face**, c’est-à-dire après traversée du millimètre de tôle. Coter le jeu radial entre le poinçon et la portée droite de matrice.

```text
                         poinçon Ø2,200
                      │                │
                ┬ ┌───┤                ├───┐
Bande           │ │///│                │///│
1 mm            │ │///│                │///│
                │ │///│                │///│
Face matrice    ┼ ━━━┓│                │┏━━━
                │    ┃│                │┃
Pénétration     │    ┃│                │┃  ← jeu radial 0,045
1 mm            │    ┃│                │┃
                ┴    ┃└────────────────┘┃
                     ┃                  ┃
                    ╱                    ╲  dégagement
                     ←─ Ø2,290 nominal ─→
              Jeux latéraux grossis pour la lecture.
```

Les deux espaces latéraux en partie droite de matrice représentent chacun **0,045 mm au nominal**, dans la plage 0,040 à 0,050 mm.

> [!METHODE]
> Sur le croquis fermé, dessiner successivement la tôle, le passage dans la portée droite et le dégagement de la chute. La partie active de la matrice doit rendre visible le petit retrait de chaque côté du poinçon.

### Activité 6 — Choix de la presse de découpe

Chaque avancée d’un pas consomme une tranche de bande. La section qui résiste à la découpe est, elle, la surface latérale cisaillée sur le périmètre des arêtes actives. Ces deux surfaces ont la même unité et servent à des calculs différents. La résistance au cisaillement en MPa s’emploie directement en N/mm².

### Q6.1

> [!INDICATION]
> Lire les dimensions d’un motif de bande entier. Pour la disposition de biais, suivre les directions du rectangle incliné sur le DT17.

#### Solution

Dans chaque disposition du DT17, un crochet correspond à un pas $p$ d’une bande de largeur $b$.

$$S_{\mathrm{bande}}=b\,p.$$

| Disposition | Largeur $b$ (mm) | Pas $p$ (mm) | Surface consommée par crochet (mm²) |
|---|---:|---:|---:|
| Horizontale | 16,37 | 31,50 | 515,655 |
| Verticale | 32,96 | 12,14 | **400,134** |
| De biais | 18,22 | 26,57 | 484,105 |

**Retenir la disposition verticale**, qui consomme le moins de matière par pièce.

> [!PIEGE]
> Un pas suit le sens d’avance entre deux positions homologues et la largeur se mesure perpendiculairement. Le DT17 fournit les cotes de comparaison. Le pas indiqué au DT18 appartient à la mise en bande définitive.

### Q6.2

> [!INDICATION]
> Calculer la différence entre la surface prise dans la bande et la surface de crochet. Quelle surface a été achetée pour produire le crochet ?

#### Solution

Avec la surface utile arrondie imposée de 228,5 mm² par crochet, le taux de perte est

$$P=100\frac{S_{\mathrm{bande}}-S_{\mathrm{utile}}}{S_{\mathrm{bande}}}.$$

L’application aux grandeurs du DT17 donne

$$P=100\frac{32{,}96\times12{,}14-228{,}5}{32{,}96\times12{,}14}.$$

**La perte est de 42,894 %, inférieure à la limite de 50 %.**

> [!METHODE]
> La perte et le rendement matière sont complémentaires à 100 %. Le contrôle peut donc se faire en vérifiant que la part utile est au moins égale à la moitié de la bande consommée.

### Q6.3

> [!INDICATION]
> Dérouler mentalement la surface cisaillée le long du périmètre fourni. Quelle est sa hauteur ?

> [!INDICATION]
> Indiquer ce que valent un MPa en N/mm² et les deux pourcentages sous forme de coefficients multiplicateurs.

#### Solution

L’effort de découpage est le produit de la section cisaillée par la résistance au cisaillement.

$$F_d=P_c\,e\,R_c.$$

Le périmètre $P_c$ est en mm et l’épaisseur $e$ en mm. Pour le S235, le tableau DT15 indique $R_c=400\ \mathrm{MPa}$, soit 400 N/mm². Avec 102,80 mm de périmètre et 1 mm d’épaisseur, on trouve **41 120 N** pour $F_d$.

$$F_{\text{éj}}=0{,}0130F_d.$$

$$F_{\text{dév}}=0{,}07F_d.$$

Les efforts d’éjection et de dévêtissage valent respectivement **534,560 N** et **2 878,400 N**.

> [!PIEGE]
> S235 identifie la nuance. Pour l’effort, il faut la résistance à la rupture au cisaillement de la ligne « acier doux » du DT15. Les deux pourcentages s’appliquent à la même force de référence, la force de découpage.

### Q6.4

> [!INDICATION]
> Reprendre les trois contributions calculées à la Q6.3. Les additionner dans une unité commune.

#### Solution

Le dimensionnement demandé additionne les trois efforts.

$$F_{\mathrm{total}}=F_d+F_{\text{éj}}+F_{\text{dév}}.$$

On obtient **44 532,960 N**, soit **44,533 kN** au millième.

> [!METHODE]
> Le périmètre donné est déjà le total de poinçonnage et de découpage. Le calcul du sujet additionne les efforts de référence pour dimensionner la presse. Convertir le résultat en kN à la fin pour exploiter le tableau du DT16.

### Q6.5

> [!INDICATION]
> Trier les capacités du DT16 et tester la première qui couvre l’effort de la question précédente.

#### Solution

**Choisir la presse 2 de 60 kN.** La presse 1 est limitée à 30 kN, ce qui est inférieur au besoin de 44,533 kN. La presse 2 est la première capacité suffisante et laisse une marge de **15,467 kN** sur l’effort calculé.

> [!METHODE]
> Justifier un choix de capacité avec deux comparaisons, le modèle immédiatement inférieur au besoin et le plus petit modèle qui le couvre. L’écart à la capacité nominale se lit en kN.

### Activité 7 — Définition de l’outil de découpe

Un **outil à suivre** exécute des opérations différentes à chaque coup de presse sur plusieurs positions de la bande. Les trous de pilotage repositionnent la bande avant la prise de matière. Le dévêtisseur retient la tôle au retrait des poinçons. Les ressorts qui l’actionnent en parallèle subissent la même compression et leurs forces s’additionnent.

### Q7.1

> [!INDICATION]
> Prévoir une ébauche et une finition pour les deux trous précis. Choisir une place où la pièce possède encore de la matière autour du profil.

> [!INDICATION]
> Reporter le squelette du DT18 et donner à chacune des deux opérations de précision des repères de pilotage déjà formés.

#### Solution

**Former les deux Ø1 H8 en deux opérations**, par prépoinçonnage sous-coté puis rasage des trous avec des poinçons de finition. Placer la finition avant le détourage pour que la tôle reste bien tenue. La surépaisseur de reprise est à régler avec le procédé retenu. Vérifier le résultat sur les trous finis avec un calibre adapté à l’intervalle de 1,000 à 1,014 mm.

| Poste sur le DR6 | Poinçons à noircir sur la silhouette | Pilotes et squelette |
|---|---|---|
| 1 | Deux Ø3 sur les rives, hors de la pièce. | Les deux trous reçoivent les pilotes aux postes suivants. |
| 2 | Un Ø2,20, deux Ø1,50 et les deux avant-trous sous-cotés, centrés sur les Ø1 H8. | Deux pilotes Ø3 en vert. Bande encore pleine autour du profil. |
| 3 | Deux poinçons de rasage des avant-trous. | Deux pilotes Ø3 en vert. Les autres trous déjà ouverts restent blancs. |
| 4 | Découpe du contour gauche selon le DT18. | Conserver les rives et les attaches de la pièce. |
| 5 | Découpe du contour droit selon le DT18. | Les deux contours sont dégagés. Le crochet reste relié aux rives par ses attaches d’extrémité. |
| 6 | Aucun poinçon. | Reporter les deux pilotes Ø3 en vert et conserver le squelette. |
| 7 | Coupure des attaches supérieure et inférieure. | Séparation du crochet dans la disposition verticale. |
| 8 à 10 | Postes libres. | Laisser les silhouettes correspondantes sans outil. |

Sur le DR6, prolonger les deux rives dans le sens d’avance. Dessiner les évidements successifs jusqu’aux attaches, les deux bandes de matière qui joignent les extrémités du crochet à ces rives. Les évidements déjà réalisés suivent la bande au poste suivant.

```text
Avance →   Pas de 12 mm (DT18)
   1        2        3        4        5        6        7
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━█━━━━━━
      ●        P        P        ○        ○        P    █   ○
                           ██       ┌─ ██    ┌─ ─┐    ┌─ ─┐
           ●        ◎      █ ○      │ ○ ███  │ ○ └─┐  │ ○ └─┐
           ●        ○      █ ○      │ ○  ██  │ ○   │  │ ○   │
                           ██       └┐   ██  └┐    ╲  └┐    ╲
                           ██        │    █   │     │  │     │
           ●        ○      █ ○      ┌┘○   █  ┌┘○    │ ┌┘○    │
                           ██       └┐    █  └┐     ╲ └┐     ╲
                           ██        │    █   │     │  │     │
           ●        ○      █ ○      ┌┘○ ███  ┌┘○ ┌──┘ ┌┘○ ┌──┘
           ●        ◎      █ ○      │ ○ ██   │ ○ ┌┘   │ ○ ┌┘
                           ██       └─ ██    └─ ─┘    └─ ─┘
      ●        P        P        ○        ○        P    █   ○
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━█━━━━━━
À noircir    ● poinçonnage, ◎ rasage, █ détourage ou séparation
En vert      P pilote Ø3       En blanc   ○ trou déjà percé
```

> [!METHODE]
> Le pilotage assure la répétabilité de position entre l’ébauche et la finition. Le rasage enlève ensuite une mince couronne sur le bord des avant-trous. Contrôler le diamètre et la position des deux trous sur la bande d’essai avant de retenir l’ébauche et le guidage des petits poinçons.

### Q7.2

> [!INDICATION]
> Dans les vues du DR7, isoler le poinçon. Chercher ce qui reprend l’effort sur sa tête quand il descend vers la tôle.

> [!INDICATION]
> Chercher un appui de sens opposé capable de l’entraîner à la remontée tout en permettant l’assemblage du poinçon dans son logement.

#### Solution

**Montage par talon épaulé captif.** Le logement profilé du porte-poinçons ajuste la position et l’orientation du corps. En partie haute, un logement épaulé débouchant côté plaque de choc reçoit le talon élargi. Le talon peut être rapporté et goupillé sur la tête du corps. L’épaulement du porte-poinçons le retient lors de la remontée de l’outil. La plaque de choc ferme le logement et reprend l’effort de découpe sur la face arrière du poinçon.

```text
                 plaque de choc
           ━━━━━━━━━━━━━━━━━━━━━━━━━
 Porte-    █████┌───────────┐███████   talon captif
 poinçons  █████└───┐   ┌───┘███████   appuis de retenue
           █████████│   │███████████   logement profilé
                    │   │              corps du poinçon
```

Sur le DR7, représenter l’épaulement et l’appui arrière dans les coupes. En vue suivant l’axe du poinçon, reporter le contour du logement et, en traits cachés quand elle est masquée, la projection du talon. Le libellé indique « côté gauche ». Le croquis suit le **contour droit** représenté sur le DT18 et la perspective du DR7. Sur ce profil, le talon déborde du corps à gauche et à droite en coupe A-A, en haut et en bas en coupe B-B. Le même maintien convient au poinçon gauche en adaptant le logement à son profil.

> [!METHODE]
> Pour justifier un maintien, suivre le chemin des efforts. À la descente, la plaque de choc transmet la compression par la face arrière du poinçon. À la remontée, la tôle peut freiner le poinçon et les appuis du talon le reprennent. Le logement profilé assure la position transversale.

### Q7.3

> [!INDICATION]
> Observer la section du corps et la direction des génératrices sur le DT18. Chercher un procédé capable de suivre cette section dans un matériau conducteur.

#### Solution

**Découper le profil prismatique du corps par électroérosion à fil** dans un brut conducteur en acier à outils. Préparer deux faces planes et parallèles. Orienter le fil perpendiculairement aux faces et déplacer son axe dans un plan parallèle à celles-ci suivant le profil du DR8. Le fil suit le profil complexe sur la hauteur et les passes de finition permettent de régler la cote. Les portées de tête et le montage du talon relèvent d’une reprise locale.

> [!METHODE]
> L’électroérosion à fil permet de préparer des profils prismatiques complexes et de travailler un acier à outils traité. Pour ce poinçon, la constance de la section permet un tracé plan perpendiculaire au fil.

### Q7.4

> [!INDICATION]
> Repérer sur la section la partie active et une arête droite sur laquelle il est possible de raccorder un mouvement d’entrée et de sortie.

> [!INDICATION]
> Tracer le parcours à partir d’une zone de déchet, en tenant compte de la largeur du trait d’électroérosion.

#### Solution

Placer le **départ dans la chute**, en face du grand dos rectiligne du poinçon, et amorcer le fil depuis un bord accessible du brut ou un trou d’enfilage dans la chute. Faire un raccord d’approche sur le dos, parcourir le contour fermé, puis dégager le fil vers la chute. Le centre du fil suit un tracé décalé vers la chute, de la somme du rayon du fil et du jeu d’électroérosion.

```text
                   départ ●   ↗ sortie
                           ↘ ↗
       ╭────────────────────P────────→─────────────╮
       ↑          A                                ↓
       │          │  ·  ·  ·                       │
       │          │           ·  ·  ·              │
       │   ╭──╮   │                    ·  ·  B     │
       │   │  ╰───╯                          │     │
       │ ╭─╯  creux      ← sens du fil       ╰───╮ │
       ╰─╯                                       ╰─╯
                AB est le segment incliné à 8,53°.
```

Depuis P, suivre le dos vers la droite, contourner le pied droit, remonter jusqu’en B puis suivre la pente de B vers A. Redescendre vers l’arrondi et les décrochements de gauche, contourner le pied gauche et revenir à P par le dos. **Le raccord d’entrée et de sortie se fait sur le dos, à distance des arêtes de découpe.** Maintenir le poinçon à la fin du parcours pour éviter que son déplacement coince le fil.

> [!PIEGE]
> Le profil à obtenir est la frontière de la pièce. C’est le centre du fil qu’il faut décaler vers le déchet. Le raccord d’amorçage et les repères de trajectoire doivent rester hors des arêtes qui découperont la bande.

### Q7.5

> [!INDICATION]
> Calculer le déplacement demandé au DR8 et ajouter la compression déjà imposée au montage.

> [!INDICATION]
> Partager l’effort fixé par la question entre les quatre ressorts de même compression. Vérifier dans le DT19 la longueur, la raideur et la compression de la référence choisie.

#### Solution

Avec $e=1\ \mathrm{mm}$ et une précompression de 4,5 mm, la démarche du DR8 donne

$$C_t=2e+2\ \mathrm{mm}.$$

$$C_t=4{,}000\ \mathrm{mm}.$$

$$\Delta L=L_{pc}+C_t.$$

$$\Delta L=8{,}500\ \mathrm{mm}.$$

$$L=5\Delta L.$$

$$\boxed{L=42{,}500\ \mathrm{mm}}$$

Avec l’effort de dévêtissage de **2 050 N** imposé pour cette question, les quatre ressorts se partagent l’effort en fin de course.

$$K=\frac{F_{\text{dév}}}{4\Delta L}.$$

$$\boxed{K\simeq 60{,}294\ \mathrm{N/mm}}$$

Au DT19, retenir le **ressort jaune 358-16-44-60,9** en quatre exemplaires. Les trois séries proposées ont le même **diamètre extérieur de 16 mm**. La longueur libre du ressort jaune de 44 mm dépasse les 42,500 mm calculés et sa raideur de 60,9 N/mm dépasse la raideur requise. Avec le ressort de 44 mm, régler la longueur montée à $44-4{,}5=39{,}500$ mm pour conserver la précompression imposée. La compression de 8,500 mm reste dans la plage du catalogue pour cette référence, sous la flèche de 11 mm de la colonne B. Les quatre ressorts développent **2 070,600 N** en fin de course.

> [!PIEGE]
> Repartir de l’effort imposé au DR8. La course de travail décrit le déplacement après la mise en précontrainte. Le catalogue se lit avec la compression totale par rapport à la longueur libre. Ici, 8,5 mm représentent environ 19,318 % de 44 mm, entre les flèches des colonnes A et B du ressort choisi.

## Bilan

- **Comparer des procédés.** Ramener chaque coût au carter, placer l’investissement au point de départ et conserver les valeurs exactes jusqu’à l’intersection. Le seuil obtenu est de **3 883 pièces**. Les cartes d’écoulement et les graphes matériaux ajoutent des conditions de faisabilité à cette décision économique.
- **Préparer un moule.** Commencer par le plan de joint et le sens de démoulage. Suivre ensuite l’alimentation, les surfaces d’éjection et les portées de guidage. Le carter conduit à un noyau mobile, à des évents aux deux zones de piégeage et à une éjection mixte, avec un appui annulaire autour du bossage.
- **Dimensionner une découpe.** Identifier le type de jeu demandé, raisonner sur la section cisaillée et vérifier la capacité de la presse dans la même unité. Le **jeu diamétral de 0,080 à 0,100 mm** et la **presse de 60 kN** répondent aux données du crochet. Le rendement matière dépend du produit largeur par pas, qui donne ici une perte de **42,894 %** pour la disposition verticale.
- **Organiser un outil à suivre.** Garder les repères de pilotage jusqu’à la séparation, prévoir une finition pour les trous serrés et contrôler les appuis du poinçon dans les deux sens d’effort. Pour les quatre ressorts **358-16-44-60,9**, le calcul et le catalogue se rejoignent par la compression totale en position de travail.

Les exercices transposables sont le calcul d’un seuil à coût fixe, le tracé d’une coupe de moule à deux plaques, le calcul des jeux aux cotes extrêmes et le choix d’un ressort à partir de sa fiche catalogue.
