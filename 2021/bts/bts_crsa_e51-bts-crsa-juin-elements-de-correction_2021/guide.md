# BTS CRSA — e51 bts crsa juin — elements de correction 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8518380c8e405158ce20f6bffc4710453e5c73e9#diff-3041ec3fc7fcc2dda35085003704794097e49ba6572fbbd7a3c51b7789ed6ea1) |

## Présentation du sujet

L’épreuve E51, *Conception détaillée d’une chaîne fonctionnelle*, dure 4 h et porte le coefficient 3. La calculatrice est autorisée. Une savonnerie doit ranger automatiquement ses produits dans des caisses en bois. Le même préhenseur saisit une rangée de sept savons A, une rangée de cinq savons B, un savon pour le contrôle qualité ou un couvercle entier.

| Partie | Questions | Travail à réaliser |
|---|---|---|
| Préhenseur à ventouses | Q1 à Q5 | Passer de la masse et de l’accélération à une force d’aspiration par ventouse. |
| Convoyeur de caisses | Q6 à Q8 | Déterminer une vitesse de réglage et vérifier la charge admissible. |
| Dépileur de boîtes échantillons | Q9 à Q14 | Calculer la poussée, choisir un vérin et dessiner la pièce qui sépare les boîtes. |
| Réseau pneumatique | Q15 à Q18 | Répartir les ventouses entre les éjecteurs et raccorder le vérin double effet. |

Les calculs de Q1, Q2, Q7 et Q15 sont courts. La difficulté tient surtout aux changements de données entre deux questions et à la lecture des documents techniques. Pour gérer les 4 h, on peut réserver 15 min à la découverte du dossier, 45 min à la partie 1, 30 min à la partie 2, 75 min à la partie 3, 60 min à la partie 4 et 15 min à la relecture. Garder les documents réponses 1 et 2 à portée de main pour Q14 et Q18.

## Partie 1 — Étude du préhenseur à ventouses

On détermine d’abord quel savon sollicite le plus une ventouse. Une fois le diamètre choisi, on vérifie que les sept ventouses peuvent soulever ensemble le couvercle.

**Rappel de cours.** La masse volumique relie la masse au volume. Sur un diagramme vitesse-temps, la pente donne l’accélération. Pour une prise par le dessus, l’aspiration maintient la pièce contre la ventouse et le frottement transmet l’effort latéral.

### Q1

> [!INDICATION]
> Les deux savons ont la même masse volumique moyenne. Comparer ce que porte une ventouse en tenant compte des trois dimensions de chaque savon.

> [!INDICATION]
> Écrire le volume d’un pavé droit. Pour convertir ce volume, appliquer le facteur de conversion des longueurs à chacune des trois dimensions.

#### Solution

Pour un savon de longueur $L$, de largeur $\ell$ et de hauteur $h$, la masse est le produit du volume par la masse volumique.

$$m=\rho L\ell h$$

La masse volumique moyenne vaut $960\ \mathrm{kg/m^3}$. Un millimètre cube vaut $10^{-9}\ \mathrm{m^3}$. On applique ce facteur aux volumes des deux savons.

$$m_A=960\times63{,}5\times50\times20\times10^{-9}\ \mathrm{kg}$$

$$\boxed{m_A=60{,}96\ \mathrm{g}}$$

$$m_B=960\times68\times29\times20\times10^{-9}\ \mathrm{kg}$$

$$\boxed{m_B\simeq37{,}86\ \mathrm{g}}$$

B est plus long, mais sa largeur réduite le rend beaucoup plus léger. À mouvement identique, la force nécessaire croît avec la masse portée. **On dimensionne la prise pour le savon A.**

> [!PIEGE]
> L’énoncé impose ensuite une masse de calcul de **70 g par savon**. Cette donnée s’applique même si l’on a trouvé une masse inférieure ici.

### Q2

> [!INDICATION]
> Repérer les deux extrémités de la première rampe sur le graphe. Relever sa durée et la variation de vitesse de l’outil.

#### Solution

La première portion est un segment de droite. La vitesse varie uniformément, donc l’accélération instantanée est constante et se calcule par la pente du segment.

$$a_1=\frac{V_{\max}-V_0}{t_{\text{fin}}-t_{\text{début}}}$$

Le robot part du repos. Le sujet prend pour Vmax la vitesse limite du robot : la ligne « Limite de vitesse » du document ressource 1 donne 50 mm/s. La rampe s’achève à 0,4 s.

$$a_1=\frac{50-0}{0{,}4-0}\ \mathrm{mm/s^2}$$

$$\boxed{a_1=125\ \mathrm{mm/s^2}}$$

L’accélération trouvée vaut 0,125 m/s². Pour les efforts de prise, le sujet demande de poursuivre avec **130 mm/s²**, soit **0,130 m/s²**.

> [!PIEGE]
> La fiche du robot place les 50 mm/s dans une colonne intitulée « Tolérance ». Cette valeur est pourtant la limite imposée par la fonction de sécurité du fournisseur : c’est la Vmax du sujet. La vitesse nominale de l’outil, indiquée ailleurs sur la fiche, est une autre donnée.

### Q3

> [!INDICATION]
> Suivre le trajet d’un seul savon. Distinguer l’orientation de la surface sur laquelle se pose la ventouse et la direction dans laquelle le robot accélère.

> [!INDICATION]
> Pour chaque mouvement, retrouver la ligne correspondante du document ressource 2. Une fois les efforts comparés, compter les ventouses réellement en appui sur le produit étudié.

#### Solution

Le robot soulève le savon, le déplace latéralement puis le dépose. La face de prise reste horizontale pendant les trois mouvements. Le cas 3, qui suppose une ventouse verticale, est écarté.

Pour écrire les forces en newtons, on convertit la masse de 70 g en 0,070 kg et l’accélération de 130 mm/s² en 0,130 m/s². L’accélération de la pesanteur $g$ vaut 9,81 m/s². Le sujet fixe le coefficient de frottement $\mu$ à 0,3 et le facteur de sécurité $S$ à 2.

**Cas 1 — Déplacement vertical.** Au démarrage de la montée ou au freinage de la descente, l’accélération dirigée vers le haut augmente l’effort à fournir pour retenir le savon.

$$F_{\mathrm{TH}1}=m(g+a)S$$

$$F_{\mathrm{TH}1}=0{,}070(9{,}81+0{,}130)\times2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{TH}1}=1{,}3916\ \mathrm{N}}$$

**Cas 2 — Déplacement horizontal.** La ventouse doit retenir le savon contre son poids et lui transmettre l’effort horizontal $ma$ par frottement. D’après la fiche, la contribution supplémentaire à la force normale est $ma/\mu$ avant majoration de sécurité.

$$F_{\mathrm{TH}2}=m\left(g+\frac{a}{\mu}\right)S$$

$$F_{\mathrm{TH}2}=0{,}070\left(9{,}81+\frac{0{,}130}{0{,}3}\right)\times2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{TH}2}\simeq1{,}434\ \mathrm{N}}$$

Le mouvement horizontal est le plus exigeant. Pour une pièce tenue par $n$ ventouses qui se partagent la charge, on demande à chacune la force

$$F_S=\frac{F_{\mathrm{TH}2}}{n}$$

Chaque savon reste indépendant de ses voisins. Il est tenu par une seule ventouse.

$$\boxed{F_S\simeq1{,}43\ \mathrm{N}\ \text{par ventouse}}$$

> [!METHODE]
> Isoler le produit dont on calcule l’effort de prise. Une rangée de sept savons implique sept prises indépendantes. Un couvercle posé sous le même outil constitue une seule pièce dont les points de prise peuvent partager le poids.

### Q4

> [!INDICATION]
> Dans le tableau FSGA, identifier la colonne qui correspond à la grandeur calculée en Q3. Comparer les deux diamètres qui encadrent le besoin.

#### Solution

Le document ressource 3 donne les efforts par ventouse. Deux lignes successives suffisent pour fixer le choix.

| Diamètre FSGA | Force d’aspiration | Comparaison avec 1,434 N |
|---|---|---|
| 14 mm | 1,20 N | Insuffisante |
| 16 mm | 2,30 N | Suffisante |

Le plus petit modèle satisfaisant l’effort demandé est la **ventouse FSGA de diamètre 16 mm**. Ce diamètre tient aussi dans la largeur de 29 mm du savon le plus étroit.

> [!PIEGE]
> À 14 mm, la fiche indique aussi 5,0 N dans la colonne « Force de rupture ». Utiliser cette colonne conduirait à surestimer la force d’aspiration disponible.

### Q5

> [!INDICATION]
> Reprendre le cas de charge le plus exigeant de Q3 en remplaçant la masse unitaire du savon par la masse du grand couvercle.

> [!INDICATION]
> Comparer deux forces portant sur le même objet. On peut soit additionner les forces disponibles, soit partager l’effort demandé entre les points de prise.

#### Solution

La fiche de masse donne 624,61 g pour le grand couvercle, soit $m_c=0{,}62461\ \mathrm{kg}$. On néglige le frottement entre le couvercle et la caisse. Les sept ventouses se posent sur sa surface lisse et étanche.

$$F_{\mathrm{disp}}=nF_{\mathrm{ventouse}}$$

$$F_{\mathrm{disp}}=7\times2{,}30\ \mathrm{N}$$

$$\boxed{F_{\mathrm{disp}}=16{,}1\ \mathrm{N}}$$

Le même profil de déplacement et le même coefficient de frottement qu’en Q3 rendent le cas 2 prépondérant. En conservant le facteur de sécurité, on obtient pour tout le couvercle

$$F_{\mathrm{requis}}=m_c\left(g+\frac{a}{\mu}\right)S$$

$$F_{\mathrm{requis}}=0{,}62461\left(9{,}81+\frac{0{,}130}{0{,}3}\right)\times2\ \mathrm{N}$$

$$\boxed{F_{\mathrm{requis}}\simeq12{,}80\ \mathrm{N}}$$

Il reste environ 3,30 N de marge sur le total. Si la charge est uniformément répartie, chaque ventouse fournit 1,83 N sur les 2,30 N disponibles. **Le préhenseur convient au couvercle le plus lourd.**

> [!METHODE]
> À l’arrêt, avec une pesanteur arrondie à 10 N/kg, 16,1 N correspondent au poids d’une masse de 1 610 g. Cette conversion sert à vérifier l’ordre de grandeur. Pour conclure sur le déplacement, il faut inclure l’accélération, le frottement et le facteur de sécurité.

## Partie 2 — Étude du convoyeur de caisses

Chaque zone du convoyeur à accumulation sans pression peut avancer et s’arrêter indépendamment. L’enjeu est de transférer une caisse pleine d’une zone à la suivante dans le temps imparti.

**Rappel de cours.** Pour un trajet sans changement de sens, la distance parcourue est l’aire sous la courbe de vitesse. La masse linéique est la masse rapportée à la longueur occupée par la caisse sur les rouleaux.

### Q6

> [!INDICATION]
> Sur un axe de temps, placer le début et la fin du transfert, puis les deux instants où le variateur passe d’une phase à la suivante. Dessiner le profil de vitesse.

> [!INDICATION]
> Décomposer l’aire en deux triangles et un rectangle. Quelle fraction de la vitesse de palier obtient-on en moyenne sur chaque rampe linéaire ?

#### Solution

Une zone mesure 540 mm. Le transfert dure $T=3\ \mathrm{s}$, rampes comprises. Les deux rampes durent chacune 0,5 s. Le temps passé à la vitesse maximale est donc

$$t_p=T-t_a-t_d$$

$$t_p=2\ \mathrm{s}$$

On trace les segments successifs du diagramme. La hauteur du trapèze est la vitesse $V_c$ à déterminer.

```text
vitesse
   Vc       ┌────────────────────────┐
           /                          \
          /                            \
    0    └──────────────────────────────┘── temps (s)
         0  0,5                     2,5 3
```

Sur chaque rampe, la vitesse moyenne vaut la moitié de la vitesse de palier. La somme des trois distances est donc

$$Z_L=\frac{t_aV_c}{2}+t_pV_c+\frac{t_dV_c}{2}$$

$$V_c=\frac{Z_L}{t_p+(t_a+t_d)/2}$$

$$V_c=\frac{540}{2+(0{,}5+0{,}5)/2}\ \mathrm{mm/s}$$

$$\boxed{V_c=216\ \mathrm{mm/s}}$$

La vitesse de réglage est de **0,216 m/s**. Les masses des caisses, 13,4 et 10,7 kg, sont inférieures à 35 kg. À 35 kg, le document ressource 4 donne une plage de 0,1 à 1,0 m/s. La valeur calculée appartient même à la plage de 0,1 à 0,8 m/s annoncée à 50 kg. **Le convoyeur convient en vitesse.**

> [!PIEGE]
> Diviser directement 540 mm par 3 s donne la vitesse moyenne de 180 mm/s. Pour vérifier le réglage du palier, retrouver 54 mm pendant l’accélération, 432 mm à vitesse constante et 54 mm pendant le freinage.

### Q7

> [!INDICATION]
> Identifier, dans les dimensions des caisses, la longueur sur laquelle les rouleaux portent effectivement la charge. L’exprimer dans l’unité du catalogue avant de faire le quotient.

#### Solution

La charge se répartit sur la longueur extérieure de la caisse dans la direction du convoyage. La longueur de zone de 540 mm inclut un espace vide qui ne porte aucune charge. La grandeur à comparer aux données du constructeur est

$$\lambda=\frac{m_{\mathrm{caisse}}}{L_{\mathrm{caisse}}}$$

**Format A.** La caisse pleine de 13,4 kg repose sur une longueur de 500 mm, soit 0,500 m.

$$\lambda_A=\frac{13{,}4}{0{,}500}\ \mathrm{kg/m}$$

$$\boxed{\lambda_A=26{,}8\ \mathrm{kg/m}}$$

**Format B.** La caisse de 10,7 kg occupe seulement 390 mm, soit 0,390 m.

$$\lambda_B=\frac{10{,}7}{0{,}390}\ \mathrm{kg/m}$$

$$\boxed{\lambda_B\simeq27{,}4\ \mathrm{kg/m}}$$

La réduction de longueur entre A et B est proportionnellement plus forte que la réduction de masse. Cela explique que B charge davantage les rouleaux par mètre.

### Q8

> [!INDICATION]
> Repérer l’unité inscrite en regard de « Capacité de charge max. » dans le document ressource 4. Choisir le résultat de Q7 qui sollicite le plus le convoyeur.

#### Solution

La capacité annoncée est de 50 kg/m. Le cas défavorable est celui de la caisse B.

$$\lambda_B<\lambda_{\mathrm{adm}}$$

$$27{,}4\ \mathrm{kg/m}<50\ \mathrm{kg/m}$$

**Le convoyeur est apte à transporter les deux caisses pleines.** Pour vérifier le résultat d’une autre manière, on peut calculer la masse admissible sur la longueur de la caisse B.

$$m_{\mathrm{adm}}=\lambda_{\mathrm{adm}}L_B$$

$$m_{\mathrm{adm}}=50\times0{,}390\ \mathrm{kg}$$

$$m_{\mathrm{adm}}=19{,}5\ \mathrm{kg}$$

Cette valeur est bien supérieure à la masse réelle de 10,7 kg.

## Partie 3 — Étude du dépileur de boîtes échantillons

Le vérin (1) entraîne un tiroir (2) qui éjecte la boîte inférieure (3) du magasin (4). Il faut vaincre les frottements, parcourir une distance suffisante, puis libérer la boîte suivante au retour du tiroir.

**Rappel de cours.** À la limite du glissement, la valeur absolue de l’effort tangentiel atteint le produit du coefficient de frottement par l’intensité de l’effort normal. Le sens de cet effort tangentiel se détermine en examinant le mouvement relatif qui tend à se produire au contact.

### Q9

> [!INDICATION]
> Isoler la boîte du bas. À chaque contact, identifier la matière de l’autre solide et le sens dans lequel la boîte tend à se déplacer par rapport à lui.

> [!INDICATION]
> Les composantes normales sont signées dans les torseurs. Quelle grandeur positive faut-il introduire dans la loi de frottement ?

#### Solution

Sur le schéma de principe de la partie 3, le tiroir pousse la boîte vers les $x$ croissants. Le support en A reste fixe et le magasin retient les boîtes supérieures en B. La boîte du bas tend donc à glisser vers les $x$ croissants aux deux contacts. Les efforts de frottement qu’elle reçoit sont tous deux dirigés vers les $x$ décroissants.

Si $Y_i$ est la composante normale signée au contact $i$, la loi à la limite du glissement s’écrit ici

$$X_i=-f_i\lvert Y_i\rvert$$

| Contact | Solides en contact | Composante normale | Coefficient du document ressource 5 |
|---|---|---|---|
| A | Boîte en bois sur le bâti en acier | +20 N | 0,2 |
| B | Boîte en bois sous une boîte en bois | −20 N | 0,3 |

$$X_A=-0{,}2\times20\ \mathrm{N}$$

$$\boxed{X_A=-4\ \mathrm{N}}$$

$$X_B=-0{,}3\times20\ \mathrm{N}$$

$$\boxed{X_B=-6\ \mathrm{N}}$$

> [!PIEGE]
> Les normales se compensent suivant la verticale. Les frottements, eux, s’ajoutent dans la direction qui s’oppose à l’éjection.

### Q10

> [!INDICATION]
> Sur la boîte isolée, recenser les trois actions qui ont une composante suivant l’axe de poussée. Écrire l’équilibre juste avant le début du glissement.

#### Solution

Le tiroir exerce sur la boîte une force en C dont la composante horizontale est $F_{2\to3}$. À la limite du glissement, la boîte est encore en équilibre. La somme des composantes suivant $x$ est nulle.

$$F_{2\to3}+X_A+X_B=0$$

$$F_{2\to3}=-(X_A+X_B)$$

$$F_{2\to3}=-(-4-6)\ \mathrm{N}$$

$$\boxed{F_{2\to3}=10\ \mathrm{N}}$$

Le signe positif confirme que le tiroir pousse bien la boîte dans le sens prévu. Pour dimensionner le vérin, l’énoncé fixe ensuite l’effort à 20 N, sécurité comprise.

### Q11

> [!INDICATION]
> Déterminer quelle face du piston reçoit l’air comprimé lors de l’éjection. Exprimer sa surface en fonction du diamètre recherché.

> [!INDICATION]
> Pour obtenir directement le diamètre en millimètres, convertir la pression en newtons par millimètre carré.

#### Solution

En sortie de tige, l’air pousse sur le piston côté fond. On utilise toute la surface du disque. Dans le modèle sans pertes, la force vaut le produit de la pression relative par la surface utile.

$$F=p\frac{\pi D^2}{4}$$

La pression de 6 bar vaut $6\times10^5\ \mathrm{Pa}$. Comme un mètre carré contient un million de millimètres carrés, on obtient $p=0{,}60\ \mathrm{N/mm^2}$. À la limite du besoin, on isole le diamètre positif.

$$D_{\min}=\sqrt{\frac{4F}{\pi p}}$$

$$D_{\min}=\sqrt{\frac{4\times20}{\pi\times0{,}60}}\ \mathrm{mm}$$

$$\boxed{D_{\min}\simeq6{,}515\ \mathrm{mm}}$$

Le seuil théorique est donc voisin de **6,5 mm**. Un piston de 6 mm ne suffit pas. La gamme à paliers lisses propose ensuite 10 mm, mais il reste à vérifier les courses disponibles.

> [!METHODE]
> Pour choisir un composant dans une série de diamètres, conserver la valeur calculée avant arrondi. Une valeur affichée au dixième peut être légèrement inférieure au seuil exigé.

### Q12

> [!INDICATION]
> Sur le document ressource 5, repérer la surface d’appui en position rentrée puis la face arrière de la boîte dépilée. Distinguer la distance à parcourir de la place disponible au-dessus du socle.

#### Solution

Sur la vue de côté, le tiroir doit accompagner la boîte jusqu’à ce qu’elle dégage le bas du magasin. On mesure le déplacement nécessaire dans le sens de la course. Sur la même vue, on relève la hauteur disponible à partir du plan du socle pour placer le vérin.

À l’échelle 1/8, chaque millimètre mesuré sur le plan représente huit millimètres sur la machine.

$$L_{\text{réelle}}=8L_{\text{dessin}}$$

Le dessin ne porte aucune cote numérique : les deux limites se lisent à l’échelle, à quelques millimètres près. On retient :

$$\boxed{C_{\min}=120\ \mathrm{mm}}$$

$$\boxed{H_{\max}=55\ \mathrm{mm}}$$

Sur une impression à l’échelle, ces deux limites correspondent respectivement à 15 mm et à environ 6,9 mm. La course est une valeur à atteindre et la hauteur une limite à ne pas dépasser.

> [!PIEGE]
> Le document réponses 1 destiné à Q14 est à l’échelle 1/5. Avant toute mesure sur papier, vérifier l’échelle de la vue utilisée et le format d’impression.

### Q13

> [!INDICATION]
> Dans le document ressource 6, choisir d’abord la famille de guidage. Barrer toutes les lignes dont la plus grande course reste inférieure au besoin de Q12.

> [!INDICATION]
> Sur la première ligne encore possible, relever la course normalisée la plus courte qui convient. Vérifier l’encombrement et décoder séparément les trois options demandées.

#### Solution

Le vérin est à double effet avec guidage à paliers lisses. On compare les courses du document ressource 6 au minimum requis de 120 mm.

| Alésage | Courses proposées | Choix |
|---|---|---|
| 6 ou 10 mm | Jusqu’à 20 mm | Course insuffisante |
| 12, 16, 20 ou 25 mm | Jusqu’à 100 mm | Course insuffisante |
| 32 mm | Au-delà de 100 mm, on trouve 125, 160 et 200 mm | 125 mm suffit |

À 32 mm, le diamètre dépasse le minimum mécanique de 6,515 mm. La course offre 5 mm de plus que le minimum. La hauteur de 47 mm, valeur de référence du modèle de 32 mm, ne figure pas dans les planches fournies (les ressources 7 et 8 ne couvrent que les diamètres de 6 à 16 mm) : elle laisse 8 mm sur les 55 mm disponibles.

On complète la désignation du vérin DFM avec **P** pour les plaques d’amortissement élastiques aux deux extrémités, **A** pour les capteurs de proximité et **GF** pour le guidage à paliers lisses.

**Le choix est DFM-32-125-P-A-GF.** C’est la course disponible qui détermine ici le diamètre du modèle retenu.

### Q14

> [!INDICATION]
> Représenter d’abord deux instants sur le document réponses 1. Au premier, la boîte du bas est encore sous la pile. Au second, elle en est entièrement sortie. Quel solide porte alors la boîte suivante ?

> [!INDICATION]
> Prévoir une surface de poussée et une surface de soutien. Examiner ce qui se produit au retour du vérin si une fixation dépasse de la surface sur laquelle reposent les boîtes.

#### Solution

Sur le document réponses 1, la boîte dépilée est représentée à gauche du magasin. On dessine donc la sortie du tiroir vers la gauche. Le tiroir est solidaire du plateau mobile. Une **tôle pliée de 2 mm** forme une face avant verticale et, derrière elle, une tablette horizontale qui coiffe le vérin. Deux retours latéraux rigidifient la tablette.

```text
Vue de côté, tiroir sorti, sans échelle

                      │       pile       │
                      │ [boîte suivante] │
    sortie ←          ┌────────────────────  tablette
       [boîte dépilée]│  plateau mobile
                      │  du vérin
───────────────────────────────────────────  socle
                face de poussée

Vue de face du tiroir, sans échelle

          ┌───────────────────────────┐
          │        o         o        │
          │                           │  49 mm
          │        o         o        │
          └───────────────────────────┘
          ←──────── 138 mm ──────────→
```

Les quatre points figurent les **quatre vis M6 à tête bombée à six pans creux** qui fixent la face avant sur le plateau du vérin. Le dessous du pli reste à 3 mm du socle. Le dessus du tiroir se situe donc à 52 mm au-dessus de celui-ci. Les arêtes en contact avec le bois sont ébavurées et le dessus est lisse, sans saillie.

| Dimension à reporter | Valeur réelle | Longueur sur le dessin au 1/5 |
|---|---|---|
| Largeur transversale | 138 mm | 27,6 mm |
| Longueur dans le sens de la course | 125 mm | 25 mm |
| Hauteur de la face | 49 mm | 9,8 mm |
| Garde sous la face | 3 mm | 0,6 mm |

**Vérification du cycle.** À la sortie, la face large pousse uniquement la boîte inférieure. La tablette prend progressivement sa place sous la pile et soutient les boîtes restantes sur une grande surface pour limiter la pression sur le bois. Au retour, le magasin retient les boîtes latéralement pendant que la tablette se dégage. La boîte suivante descend alors sur le socle, devant le tiroir rentré.

> [!METHODE]
> Sur une vue à échelle réduite, tracer les longueurs réduites et inscrire les cotes réelles. En vue de dessus, faire apparaître la longueur de la tablette derrière la face de poussée. En vue de côté, vérifier la garde au sol et le passage sous le magasin.

## Partie 4 — Étude du réseau pneumatique

Le réseau d’air comprimé alimente les éjecteurs qui créent le vide et le distributeur qui met le tiroir en mouvement. Trois prises doivent être possibles avec le même outil, de la prise d’un échantillon à celle d’une rangée complète.

**Rappel de cours.** Un éjecteur utilise un courant d’air comprimé pour aspirer l’air par son orifice de vide. Les débits d’aspiration des ventouses branchées en parallèle s’additionnent. D’après l’énoncé, une seule ventouse laissée à l’air libre empêche d’établir la dépression nécessaire dans tout son groupe.

### Q15

> [!INDICATION]
> Dans le document ressource 9, deux débits différents sont exprimés en litres par minute. Repérer celui qui caractérise le service rendu aux ventouses.

> [!INDICATION]
> Écrire la condition pour que la demande totale du groupe reste dans la capacité de l’éjecteur. Tester l’entier immédiatement supérieur à la valeur retenue.

#### Solution

Chaque ventouse nécessite $q_v=8{,}3\ \mathrm{L/min}$. Si l’éjecteur a une capacité d’aspiration $Q_e$, le nombre $n$ doit satisfaire

$$nq_v\leq Q_e$$

Le plus grand entier qui convient est la partie entière du quotient.

$$n_{\max}=\left\lfloor\frac{Q_e}{q_v}\right\rfloor$$

**SCPS-07.** Sa capacité d’aspiration est de 16 L/min.

$$\frac{16}{8{,}3}\simeq1{,}93$$

Deux ventouses demanderaient déjà 16,6 L/min. **Le maximum est une ventouse.**

**SCPS-10.** Sa capacité d’aspiration est de 36 L/min.

$$\frac{36}{8{,}3}\simeq4{,}34$$

Quatre ventouses demandent 33,2 L/min. Une cinquième porterait ce débit à 41,5 L/min. **Le maximum est quatre ventouses.**

> [!PIEGE]
> Les valeurs de 22 et 46 L/min figurent à la ligne de consommation d’air comprimé. Elles renseignent sur ce que le réseau fournit à l’éjecteur. Pour cette question, lire la ligne « Capacité d’aspiration ».

### Q16

> [!INDICATION]
> Commencer par la plus petite prise demandée et repérer les ventouses qui seraient à l’air libre pendant cette prise. Étendre ensuite le raisonnement aux deux rangées.

> [!INDICATION]
> Pour démontrer un minimum, expliquer d’abord pourquoi un nombre plus petit d’éjecteurs échouerait. Proposer ensuite une répartition et la tester dans chacun des modes.

#### Solution

**Nombre minimal.** Pour lever un savon isolé, sa ventouse doit pouvoir faire le vide seule. Si une autre ventouse était branchée sur le même circuit, elle resterait à l’air libre pendant le prélèvement. On consacre donc un éjecteur à la ventouse 1.

Il reste six ventouses à alimenter lors de la prise des sept savons A. Le plus puissant des éjecteurs disponibles en dessert quatre au maximum. Un deuxième éjecteur seul ne pourrait pas couvrir les six restantes. Il faut donc au moins trois éjecteurs au total.

**Répartition réalisable.** On associe les quatre ventouses qui complètent la rangée B, puis les deux supplémentaires propres à la rangée A. Les numéros correspondent au document réponses 2.

| Groupe | Ventouses | Débit requis | Modèle choisi | Capacité |
|---|---|---|---|---|
| E1 | 1 | 8,3 L/min | SCPS-07 | 16 L/min |
| E2 | 2, 3, 4 et 5 | 33,2 L/min | SCPS-10 | 36 L/min |
| E3 | 6 et 7 | 16,6 L/min | SCPS-10 | 36 L/min |

Pour E3, il manquerait 0,6 L/min avec le SCPS-07. Le SCPS-10 est donc nécessaire même pour deux ventouses. Les références articles du document ressource 9 sont **10.02.02.04111** pour le SCPS-07 et **10.02.02.04113** pour le SCPS-10.

| Produit saisi | E1 | E2 | E3 | Total en prise |
|---|---|---|---|---|
| Échantillon A ou B | Actif | Inactif | Inactif | 1 |
| Rangée B | Actif | Actif | Inactif | 5 |
| Rangée A ou couvercle | Actif | Actif | Actif | 7 |

Chaque groupe actif est entièrement en contact. Le minimum est atteint avec **un SCPS-07 et deux SCPS-10**, soit **trois éjecteurs**.

### Q17

> [!INDICATION]
> Chercher dans le document ressource 10 la bonne fonction du distributeur. Pour départager les tailles possibles, retenir la plus petite qui satisfait le débit demandé.

> [!INDICATION]
> Compléter la référence à l’aide du document ressource 11. Décoder séparément le type de rappel, la tension de bobine et la forme du connecteur.

#### Solution

Un vérin double effet possède deux chambres qu’il faut alimenter et mettre à l’échappement alternativement. Le 5/2 demandé dispose d’une alimentation, de deux sorties de travail et de deux échappements. Il a deux positions, dont une seule stable sous l’effet du ressort.

Dans la ligne 5/2 monostable du document ressource 10, le modèle de 18 mm fournit 700 L/min. Il dépasse le minimum de 30 L/min et existe en 24 V continu. La version de 26 mm n’est donc pas nécessaire.

| Élément de désignation | Critère vérifié dans le document ressource 11 |
|---|---|
| VSVA-B | Distributeur normalisé pour embase |
| M52 | Monostable, cinq orifices et deux positions |
| M | Rappel par ressort mécanique |
| A2 | Taille ISO 02, largeur de 18 mm |
| 1 | Bobine 24 V continu |
| C1 | Connecteur de forme C selon DIN EN 175301-803 |

**La référence retenue est VSVA-B-M52-M-A2-1C1.** Pour que le vérin soit rentré en position stable, la sortie alimentée dans la case du ressort doit être raccordée côté tige.

### Q18

> [!INDICATION]
> Sur le document réponses 2, distinguer les liaisons d’air comprimé, les liaisons de vide et les échappements. Placer d’abord les dérivations de la conduite générale.

> [!INDICATION]
> Lire en premier la case du distributeur située contre le ressort. Pour chacun des deux sens de déplacement, identifier la chambre qui se vide et suivre l’air jusqu’au silencieux.

#### Solution

**Alimentation commune.** Dans l’unité de traitement FRL, on raccorde le manomètre en dérivation après le régulateur et avant le lubrificateur. La sortie du distributeur général YVG alimente les quatre branches en parallèle.

```text
Air comprimé → isolement → filtre → régulateur ─┬─ lubrificateur → YVG
                                                └─ manomètre

Sortie de YVG
  ├── orifice 1 du distributeur 5/2 du vérin 1A
  ├── orifice 1 de E1
  ├── orifice 1 de E2
  └── orifice 1 de E3
```

**Préhension.** Sur chaque symbole d’éjecteur, 1 est l’entrée d’air comprimé, 3 l’échappement muni de son silencieux et V l’orifice de vide. On raccorde les ventouses en parallèle à l’intérieur de chaque groupe. Les trois circuits de vide restent séparés pour rendre possibles les trois prises.

```text
E1 (V) ───── ventouse 1

E2 (V) ─┬─── ventouse 2
        ├─── ventouse 3
        ├─── ventouse 4
        └─── ventouse 5

E3 (V) ─┬─── ventouse 6
        └─── ventouse 7
```

**Commande du dépileur.** On dessine un 5/2 monostable, avec l’électroaimant repéré 1YV12 à gauche et le ressort à droite. Pour la numérotation des orifices, on reprend le symbole du document ressource 12. Les repères 1Q2 et 1Q4 identifient les régleurs de débit. On lit les deux cases du schéma ci-dessous comme les deux positions possibles d’un même tiroir de distribution.

```text
      côté fond      Vérin 1A       côté tige
          │                             │
        [1Q2]                         [1Q4]
          │                             │
          4                             2
          ┌──────────────┬──────────────┐
 bobine   │ 1 → 4        │ 1 → 2        │  ressort
          │ 2 → 3        │ 4 → 5        │
          │ 5 fermé      │ 3 fermé      │
          └──────────────┴──────────────┘
              5          1          3
              │          ↑          │
              │         YVG         │
              └──────────┬──────────┘
                    silencieux
```

L’orifice 4 communique avec la chambre côté fond par 1Q2 et l’orifice 2 avec la chambre côté tige par 1Q4. Les échappements 5 et 3 rejoignent le silencieux commun. Dans chaque régleur, un clapet en parallèle avec l’étrangleur réglable laisse passer l’air librement du distributeur vers le vérin. En sens inverse, le clapet se ferme et impose le passage par l’étrangleur.

| État, alimentation générale ouverte | Chambre qui se remplit | Chambre qui se vide | Effet obtenu |
|---|---|---|---|
| Bobine au repos, ressort actif | Côté tige par 2 | Côté fond par 1Q2 puis 4 et 5 | Rentrée de la tige |
| Bobine excitée | Côté fond par 4 | Côté tige par 1Q4 puis 2 et 3 | Sortie de la tige |

**Le vérin est rentré au repos. La vitesse de sortie se règle par 1Q4 et celle de rentrée par 1Q2.**

> [!METHODE]
> Pour contrôler le sens d’un régleur, suivre l’air chassé par le piston pendant le mouvement à ralentir. Cet air doit passer par la restriction réglable. Lors du mouvement inverse, le clapet doit permettre le remplissage libre de la même chambre.

## Bilan

- **Préhension.** Compter les ventouses qui portent une même pièce avant de répartir l’effort. Une seule ventouse de 16 mm porte un savon. Les sept réunies disposent de 16,1 N pour les 12,8 N exigés par le couvercle en mouvement.
- **Convoyage.** La pente et l’aire d’une courbe de vitesse donnent respectivement une accélération et une distance. Le palier de 216 mm/s assure le transfert en 3 s. Pour la charge par mètre, c’est la caisse B qui impose 27,4 kg/m.
- **Dépilage.** Séparer la poussée de 10 N au seuil de glissement de l’effort de calcul de 20 N. Après le calcul d’alésage, vérifier les couples diamètre-course du catalogue et l’espace disponible. On aboutit au vérin de 32 mm et de course 125 mm.
- **Pneumatique.** Pour choisir les éjecteurs, vérifier à la fois le débit de chaque groupe et le contact de toutes ses ventouses. Pour contrôler le 5/2, suivre l’admission et l’échappement dans chaque position, en commençant du côté du ressort.
