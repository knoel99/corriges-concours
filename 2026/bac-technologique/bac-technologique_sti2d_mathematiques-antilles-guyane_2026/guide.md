# Bac technologique STI2D — Mathématiques — Antilles, Guyane 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fcae746c1f8becca992c27aa26631ede618cfb8e#diff-49eae33091af2096f6d9ed60b851446f906d472b873fe43a7525035eb731559e) |

## Présentation du sujet

L’épreuve commune dure trois heures. La physique-chimie compte pour 14 points et les mathématiques pour 6 points. Les calculs de dérivées et d’équations côtoient des tâches expérimentales de lecture, de conversion et de comparaison.

- **Exercice 1, 4 points.** Les premières questions utilisent la conductivité thermique pour caractériser un isolant. La suite fait le lien entre une exponentielle décroissante, sa tangente et le temps de refroidissement.
- **Exercice 2, 6 points.** Les demi-équations de la pile servent à calculer la charge disponible. Un diagramme de phases et un tableau permettent ensuite de comparer des conditions de stockage.
- **Exercice 3, 4 points.** Les quatre questions sont indépendantes. Elles portent sur une équation différentielle, la forme exponentielle d’un nombre complexe, les variations d’une fonction et deux calculs de logarithmes.
- **Exercice 4, 6 points.** L’exploitation d’un montage et d’un graphe donne le rendement d’une cellule. Une série de mesures de courant conduit ensuite à une comparaison à la valeur du constructeur.

Un premier passage permet d’avancer sur les calculs indépendants de l’exercice 3 et sur les questions directes de lecture ou de conversion. Garder du temps pour l’exercice 4, qui enchaîne plusieurs applications numériques. Les valeurs non arrondies restent utiles jusque dans le calcul de l’écart normalisé.

## Exercice 1 — Isolation écologique

Les quatre premières questions décrivent la conduction à travers la plaque. Dans les suivantes, $t$ désigne le temps écoulé depuis l’arrêt du chauffage de la face chaude.

**Rappel de cours.** Pour une fonction dérivable, la tangente au point d’abscisse $a$ a pour équation $y=g(a)+g'(a)(t-a)$. La fonction exponentielle est positive et croissante. Lorsque son argument tend vers $-\infty$, elle tend vers $0$.

### Q1

> [!INDICATION]
> Comparer les deux températures imposées et rappeler dans quel sens un transfert thermique spontané se produit.

#### Solution

**Le transfert thermique se fait de la face chaude à la face froide.** La température de la première face, $25\,^\circ\mathrm C$, est supérieure à celle de la seconde, $15\,^\circ\mathrm C$.

### Q2

> [!INDICATION]
> Se placer à l’intérieur de la plaque et identifier le mode de transfert compatible avec un matériau immobile.

#### Solution

Dans l’épaisseur de la plaque, le transfert thermique se fait **par conduction**. L’énergie se propage à travers le matériau sans déplacement d’ensemble de matière.

### Q3

> [!INDICATION]
> Convertir l’épaisseur en mètres, puis calculer la différence de température entre les deux faces avant d’utiliser la formule.

#### Solution

L’épaisseur vaut $e=0{,}145\,\mathrm m$ et l’écart de température vaut $\Delta\theta=10\,\mathrm K$.

$$
\lambda=\frac{e\phi}{S\Delta\theta}
$$

$$
\lambda=\frac{0{,}145\times 3{,}31}{1{,}2\times 10}\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}
$$

$$
\boxed{\lambda\approx 4{,}0\times 10^{-2}\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}}
$$

> [!METHODE]
> Un intervalle de température possède la même valeur numérique en degrés Celsius et en kelvins. Lors de la conversion, la même constante s’ajoute à chacune des températures et disparaît dans la différence.

### Q4

> [!INDICATION]
> Chercher dans le tableau les matériaux dont la conductivité est du même ordre de grandeur que celle obtenue à la Q3.

#### Solution

La conductivité de la laine de chanvre est proche de celle de la laine de verre, $0{,}035\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$, et très inférieure aux conductivités de l’acier inoxydable et du cuivre. **La laine de chanvre est un isolant thermique.**

### Q5

> [!INDICATION]
> Étudier séparément la limite de l’exposant $-0{,}0045t$ et la contribution du terme constant.

#### Solution

Lorsque $t\to+\infty$, l’exposant $-0{,}0045t$ tend vers $-\infty$. Ainsi le terme $10\mathrm e^{-0{,}0045t}$ tend vers $0$.

$$
\boxed{\lim_{t\to+\infty}g(t)=15}
$$

La température limite est **$15\,^\circ\mathrm C$**.

### Q6

> [!INDICATION]
> Utiliser la dérivée d’une exponentielle dont l’exposant est une fonction affine. Quels facteurs multiplient encore cette exponentielle après dérivation ?

#### Solution

La dérivée de $t\mapsto \mathrm e^{at}$ est $t\mapsto a\mathrm e^{at}$. La dérivée de la constante $15$ est nulle. Pour tout $t\ge 0$,

$$
g'(t)=10(-0{,}0045)\mathrm e^{-0{,}0045t}
$$

$$
\boxed{g'(t)=-0{,}045\mathrm e^{-0{,}0045t}}
$$

> [!METHODE]
> La formule de dérivation d’une composée est $(\mathrm e^u)'=u'\mathrm e^u$. Ici, le facteur extérieur $10$ est conservé. La dérivée obtenue est négative sur tout l’intervalle, ce qui traduit le refroidissement de la face chaude.

### Q7

> [!INDICATION]
> Identifier les deux droites dont on cherche l’intersection.

> [!INDICATION]
> Donner la même ordonnée aux deux droites, puis isoler leur abscisse commune dans l’équation obtenue.

#### Solution

À l’intersection des deux droites, leurs ordonnées sont égales.

$$
-0{,}045\tau+25=15
$$

$$
\tau=\frac{25-15}{0{,}045}\,\mathrm s
$$

On trouve $\tau\approx 222{,}22\,\mathrm s$. L’écart à $220\,\mathrm s$ est d’environ $2{,}22\,\mathrm s$. **La valeur $220\,\mathrm s$ approche donc $\tau$ à $10\,\mathrm s$ près.**

> [!PIEGE]
> La construction de $\tau$ utilise l’équation de la tangente. La courbe $C_g$, elle, reste au-dessus de la limite pour tout temps fini puisque le terme exponentiel est strictement positif.

### Q8

> [!INDICATION]
> Remplacer $t$ dans l’expression de $g$. À la calculatrice, saisir tout le produit dans l’exposant et arrondir la température au millième à la fin.

#### Solution

$$
g(1100)=10\mathrm e^{-0{,}0045\times 1100}+15
$$

$$
\boxed{g(1100)\approx 15{,}071}
$$

La valeur est exprimée en degrés Celsius.

### Q9

> [!INDICATION]
> Écrire l’écart entre $g(t)$ et sa limite. Que devient cet écart quand $t$ augmente ?

> [!INDICATION]
> Utiliser la relation de la Q7 entre $\tau$ et le coefficient $0{,}0045$, puis évaluer l’écart au temps $5\tau$.

#### Solution

D’après la Q7, $0{,}0045\tau=1$, donc cinq fois $\tau$ représentent environ $1\,111\,\mathrm s$. L’écart à la température limite vaut

$$
g(t)-15=10\mathrm e^{-0{,}0045t}
$$

Pour $t\ge 5\tau$, cet écart est positif et vérifie

$$
g(t)-15\le 10\mathrm e^{-5}
$$

**Oui, le modèle vérifie le critère.** À partir de $5\tau$, la température est à moins de $0{,}068\,^\circ\mathrm C$ de sa limite, et l’écart diminue au cours du temps.

L’écart restant à $5\tau$ représente environ $0{,}67\,\%$ de l’écart initial de $10\,^\circ\mathrm C$. Le majorant utilise la valeur de $\tau$ obtenue par l’équation de la tangente, soit un seuil légèrement au-delà des $1\,100\,\mathrm s$ de la Q8.

## Exercice 2 — La voiture à hydrogène

Le circuit extérieur de la pile et l’électrolyte assurent deux transports de charge différents. Les électrons circulent dans le premier et les ions dans le second.

**Rappel de cours.** Une oxydation libère des électrons et une réduction en consomme. Une demi-équation conserve les éléments chimiques et la charge électrique. Dans une équation-bilan, les électrons échangés se simplifient. Pour une quantité de matière, le rapport de la masse en grammes à la masse molaire en grammes par mole donne un résultat en moles.

### Q1

> [!INDICATION]
> Repérer le deuxième gaz consommé par la pile et identifier sa source autour du véhicule.

#### Solution

**Le dioxygène provient de l’air ambiant**, admis du côté de la cathode.

### Q2

> [!INDICATION]
> Placer les deux bornes de la pile sur la figure 1 en utilisant le texte introductif.

> [!INDICATION]
> Suivre sur le fil la convention du courant extérieur entre les bornes. Les électrons portent une charge négative.

#### Solution

Dans le circuit extérieur, le courant conventionnel va de la borne positive, la cathode, vers la borne négative, l’anode. Sur la figure 1, cela correspond au **sens 2**, de droite à gauche. Les électrons se déplacent en sens inverse, de l’anode vers la cathode, selon le **sens 1**.

### Q3

> [!INDICATION]
> Identifier l’espèce qui cède des électrons et celle qui les reçoit à partir du trajet établi dans le circuit extérieur.

#### Solution

Le dihydrogène $\mathrm{H_2}$ cède des électrons à l’anode. Il s’oxyde et joue le rôle de **réducteur**. Le dioxygène $\mathrm{O_2}$ capte des électrons à la cathode. Il se réduit et joue le rôle d’**oxydant**.

### Q4

> [!INDICATION]
> Placer le dioxygène parmi les réactifs et l’eau parmi les produits, puis équilibrer les atomes d’oxygène.

> [!INDICATION]
> Utiliser des ions $\mathrm{H^+}$ pour équilibrer l’hydrogène et ajouter les électrons de façon à équilibrer la charge.

#### Solution

La réduction du dioxygène en milieu acide consomme quatre ions hydrogène et quatre électrons par molécule de dioxygène.

$$
\boxed{\mathrm{O_2(g)}+4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

On équilibre d’abord les deux atomes d’oxygène avec deux molécules d’eau. Les quatre ions hydrogène apportent les quatre atomes d’hydrogène requis. Leurs charges positives sont compensées par quatre électrons.

### Q5

> [!INDICATION]
> Comparer le nombre d’électrons dans chaque demi-équation et choisir un facteur qui permette de les simplifier en additionnant les deux équations.

#### Solution

On multiplie par deux la demi-équation anodique donnée dans le sujet. Les quatre électrons et les quatre ions hydrogène produits à l’anode se simplifient avec ceux consommés à la cathode. L’équation-bilan est

$$
\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

> [!METHODE]
> En multipliant une demi-équation, appliquer le même facteur à tous ses coefficients. Après addition, simplifier chaque espèce présente des deux côtés de l’équation.

### Q6

> [!INDICATION]
> Examiner le produit de la réaction, puis penser aux étapes qui précèdent l’utilisation du dihydrogène dans le véhicule.

#### Solution

**La réaction dans la pile forme de l’eau.** Le qualificatif « zéro-émission » renvoie ici à l’absence de rejet direct de dioxyde de carbone lors du fonctionnement de la pile. Le bilan global dépend aussi de la production, du conditionnement et du transport du dihydrogène, qui peuvent entraîner des émissions de dioxyde de carbone.

### Q7

> [!INDICATION]
> Lire dans la demi-équation anodique les coefficients du dihydrogène et des électrons. La proportion entre molécules et électrons vaut aussi à l’échelle molaire.

#### Solution

La demi-équation à l’anode fait apparaître deux électrons produits pour une molécule de dihydrogène consommée. La même proportion vaut pour les quantités de matière.

$$
\boxed{n(\mathrm{e^-})=2n(\mathrm{H_2})}
$$

### Q8

> [!INDICATION]
> Calculer la masse molaire de la molécule et convertir la masse du réservoir dans l’unité qui lui correspond.

> [!INDICATION]
> Utiliser d’abord la proportion de la Q7, puis la charge transportée par une mole d’électrons.

#### Solution

La molécule de dihydrogène contient deux atomes d’hydrogène, donc sa masse molaire est $2{,}00\,\mathrm{g\cdot mol^{-1}}$.

$$
n(\mathrm{H_2})=\frac{m(\mathrm{H_2})}{M(\mathrm{H_2})}
$$

$$
n(\mathrm{H_2})=\frac{6\,330}{2{,}00}\,\mathrm{mol}
$$

La quantité de matière d’électrons qui circulent vaut alors $6\,330\,\mathrm{mol}$. Avec $F=9{,}65\times 10^4\,\mathrm{C\cdot mol^{-1}}$,

$$
Q=F\,n(\mathrm{e^-})
$$

$$
Q=9{,}65\times 10^4\times 6\,330\,\mathrm C
$$

$$
\boxed{Q\approx 6{,}11\times 10^8\,\mathrm C}
$$

> [!PIEGE]
> Les données donnent la masse molaire de l’atome $\mathrm H$. La quantité de dihydrogène se calcule avec celle de la molécule $\mathrm{H_2}$. Le rapport stœchiométrique de la Q7 s’applique ensuite aux quantités de matière.

### Q9

> [!INDICATION]
> Convertir l’énergie stockée en joules et isoler la charge dans la relation entre énergie, tension et charge.

#### Solution

On note $E$ l’énergie stockée par la batterie et $U$ la tension délivrée. La relation $E=UQ_{\mathrm{bat}}$ donne

$$
Q_{\mathrm{bat}}=\frac{E}{U}
$$

$$
Q_{\mathrm{bat}}=\frac{38{,}3\times 3{,}6\times 10^6}{800}\,\mathrm C
$$

$$
\boxed{Q_{\mathrm{bat}}\approx 1{,}72\times 10^5\,\mathrm C}
$$

$$
\frac{Q}{Q_{\mathrm{bat}}}\approx 3{,}54\times 10^3
$$

La charge maximale calculée pour le dihydrogène est environ **$3\,540$ fois celle de la batterie**.

> [!METHODE]
> Un volt correspond à un joule par coulomb. En divisant des joules par des volts, on obtient bien des coulombs. Pour exprimer le facteur demandé, diviser les deux valeurs dans la même unité.

### Q10

> [!INDICATION]
> Repérer les régions de très basse température et de faible pression. Situer ensuite la zone comprise entre les frontières de fusion et de vaporisation.

#### Solution

Sur le diagramme de la figure 2, la zone 1 est du côté des basses températures, la zone 2 du côté des basses pressions et la zone 3 se situe au-dessus de la courbe de vaporisation, du côté liquide de la frontière solide-liquide. On lit **zone 1 solide, zone 2 gazeuse, zone 3 liquide**.

### Q11

> [!INDICATION]
> Convertir la température en kelvins, puis examiner tout le segment des pressions de stockage à cette température sur la figure 2.

#### Solution

Avec la correspondance fournie, $-253\,^\circ\mathrm C$ correspond à $T=(273-253)\,\mathrm K$, soit $20\,\mathrm K$. À cette abscisse, le segment des pressions de $1$ à $10\,\mathrm{bar}$ est dans la zone 3 de la figure 2, près de la frontière liquide-gaz à son extrémité basse. **Le dihydrogène est stocké à l’état liquide.**

> [!METHODE]
> La température se lit sur l’axe horizontal. Le segment à température constante est donc vertical. L’axe de la pression est logarithmique, avec des graduations principales qui progressent par facteurs de dix.

### Q12

> [!INDICATION]
> Identifier le dessin à l’intérieur de chaque losange, puis associer chaque symbole à une propriété dangereuse.

#### Solution

Le pictogramme représentant une **flamme** indique un **produit inflammable**. Celui qui représente une **bouteille** indique un **gaz sous pression**.

### Q13

> [!INDICATION]
> Comparer la pression et le coût énergétique pour les deux réservoirs. Examiner aussi la quantité d’énergie stockée pour une même masse ou un même volume.

#### Solution

À température égale, le stockage de Plasma Kinetics à **$1\,\mathrm{bar}$** réduit les contraintes liées à la haute pression par rapport au réservoir à $700\,\mathrm{bar}$. Il exige cependant **plus d’énergie de stockage** par kilogramme, $8{,}7\,\mathrm{kWh/kg}$ contre $6{,}5\,\mathrm{kWh/kg}$. Les énergies massique et volumique stockées sont également plus faibles d’après le tableau.

> [!METHODE]
> Lire séparément l’énergie dépensée pour le stockage et l’énergie stockée par unité de masse. Ces deux lignes sont exprimées en kilowattheures par kilogramme et décrivent des grandeurs différentes.

## Exercice 3 — Mathématiques

Chaque question se résout à partir de ses propres données. Dans le plan complexe, les coordonnées du point donnent la partie réelle et la partie imaginaire de son affixe.

**Rappel de cours.** Une équation différentielle de la forme $y'=ay+b$, avec $a\ne 0$, admet une solution constante. On lui ajoute les solutions de l’équation homogène $u'=au$ pour obtenir toutes les solutions. Pour une étude de variations, on lit le signe de la dérivée sur les intervalles de son domaine.

### Q1

> [!INDICATION]
> Pour le 1, chercher une solution constante en annulant le second membre. Étudier ensuite l’écart entre une solution quelconque et cette constante.

> [!INDICATION]
> Pour le 2, traduire le point imposé par une valeur de la fonction en son abscisse, puis déterminer la constante libre.

#### Solution

**1.** La solution constante de l’équation est $45$, car $-2\times 45+90=0$. En posant $u(x)=y(x)-45$, l’équation devient $u'=-2u$.

Les solutions de cette équation sont les fonctions $u(x)=C\mathrm e^{-2x}$, avec $C$ réel. Les solutions de (E) sont donc les fonctions définies sur $\mathbb R$ par

$$
\boxed{y(x)=45+C\mathrm e^{-2x}}
$$

Le réel $C$ est quelconque.

**2.** La courbe passe par le point $(0\,;\,30)$ si $y(0)=30$. On obtient $45+C=30$, d’où $C=-15$. La solution recherchée est

$$
\boxed{y(x)=45-15\mathrm e^{-2x}}
$$

### Q2

> [!INDICATION]
> Lire le module à partir du cercle et repérer le demi-plan dans lequel se trouve A.

> [!INDICATION]
> Diviser l’abscisse par le module pour obtenir le cosinus de l’argument. Le signe de l’ordonnée permet de choisir entre les deux angles opposés.

#### Solution

$$
\boxed{z_A=2\mathrm e^{-i\pi/3}}
$$

> [!METHODE]
> Pour $z=r\mathrm e^{i\theta}$, la partie réelle vaut $r\cos\theta$ et la partie imaginaire vaut $r\sin\theta$. Les deux angles de cosinus $1/2$ dans $]-\pi\,;\,\pi]$ ont des sinus de signes opposés. A est sous l’axe réel. On retient donc l’angle de sinus négatif.

### Q3

> [!INDICATION]
> Pour le 1, dériver sous forme de quotient, puis chercher un facteur commun au numérateur obtenu.

> [!INDICATION]
> Pour le 2, repérer quel facteur de la dérivée détermine son signe et placer sur la droite réelle la valeur où ce facteur s’annule.

#### Solution

**1.** Le numérateur $x+2$ a pour dérivée $1$. Le dénominateur $\mathrm e^x$ est strictement positif et sa dérivée est $\mathrm e^x$. La règle de dérivation d’un quotient donne, pour tout réel $x$,

$$
g'(x)=\frac{\mathrm e^x-(x+2)\mathrm e^x}{(\mathrm e^x)^2}
$$

$$
\boxed{g'(x)=\frac{-1-x}{\mathrm e^x}}
$$

**2.** Le signe de $g'(x)$ est celui de $-1-x$. Il est positif pour $x<-1$, nul pour $x=-1$ et négatif pour $x>-1$.

Ainsi **$g$ est strictement croissante sur $]-\infty\,;\,-1]$ et strictement décroissante sur $[-1\,;\,+\infty[$**. Son maximum est $g(-1)=\mathrm e$.

> [!METHODE]
> On peut aussi écrire $g(x)=(x+2)\mathrm e^{-x}$ puis appliquer la règle du produit.

### Q4

> [!INDICATION]
> Pour le 1, commencer par simplifier le quotient des deux exponentielles en tenant compte du signe de l’exposant au dénominateur.

> [!INDICATION]
> Pour le 2, vérifier que les deux fractions sont positives et utiliser la règle qui transforme une somme de logarithmes en un seul logarithme.

#### Solution

**1.** La règle du quotient de puissances de même base donne

$$
\frac{\mathrm e^4}{\mathrm e^{-2}}=\mathrm e^{4-(-2)}
$$

$$
A=\ln(\mathrm e^6)
$$

$$
\boxed{A=6}
$$

**2.** Les deux arguments sont strictement positifs. La propriété du logarithme d’un produit donne

$$
\ln\left(\frac94\right)+\ln\left(\frac83\right)=\ln\left(\frac94\times\frac83\right)
$$

$$
\frac94\times\frac83=6
$$

$$
\boxed{\ln\left(\frac94\right)+\ln\left(\frac83\right)=\ln(6)}
$$

> [!PIEGE]
> Dans un quotient de puissances de même base, l’exposant du dénominateur est soustrait avec son signe. Mettre cet exposant entre parenthèses avant de simplifier aide à conserver les signes.

## Exercice 4 — Étude expérimentale d’un panneau photovoltaïque

La résistance du rhéostat permet d’obtenir plusieurs couples de mesures $(U\,;\,I)$ pour un même éclairement, donc plusieurs points de la courbe de puissance.

**Rappel de cours.** L’éclairement énergétique en $\mathrm{W\cdot m^{-2}}$ est une puissance lumineuse par unité de surface. Un rendement compare la puissance utile à la puissance reçue. Dans la série de mesures du courant, l’écart-type expérimental décrit la dispersion des mesures et l’incertitude-type sur la moyenne sert à quantifier la précision de cette moyenne.

### Q1

> [!INDICATION]
> Repérer quel appareil est placé sur le trajet du courant et lequel relie les deux bornes de la cellule.

> [!INDICATION]
> Suivre le sens de la flèche $I$ pour savoir où le courant entre dans l’ampèremètre et où il en ressort.

#### Solution

**M1 est un ampèremètre**, monté en série. Le courant conventionnel entre à gauche suivant la flèche $I$ et ressort par la **borne COM à droite**. **M2 est un voltmètre**, branché en dérivation aux bornes de la cellule.

### Q2

> [!INDICATION]
> Penser à une grandeur géométrique que l’on peut modifier entre le projecteur et la cellule pour que celle-ci reçoive plus ou moins de lumière.

#### Solution

Emma a pu **faire varier la distance entre le projecteur et la cellule**. En rapprochant le projecteur, à orientation constante, elle augmente l’éclairement reçu. En l’éloignant, elle le diminue.

### Q3

> [!INDICATION]
> Chercher la relation qui combine les deux grandeurs mesurées pour donner une puissance. Vérifier l’unité obtenue.

#### Solution

Pour chaque réglage du rhéostat, Emma multiplie la tension mesurée en volts par l’intensité mesurée en ampères. La puissance obtenue est en watts.

$$
\boxed{P=UI}
$$

> [!METHODE]
> Si l’intensité est exprimée en milliampères et la tension en volts, le produit donne directement la puissance en milliwatts, unité de l’axe vertical de la figure 4.

### Q4

> [!INDICATION]
> Sélectionner la courbe qui porte le plus grand éclairement indiqué.

> [!INDICATION]
> Projeter le sommet de cette courbe sur l’axe de la puissance et lire la graduation voisine.

#### Solution

Sur la figure 4, l’éclairement le plus favorable est $E_e=930\,\mathrm{W\cdot m^{-2}}$. Le sommet de la courbe correspondante se situe vers $U=2{,}8\,\mathrm V$, avec une ordonnée légèrement inférieure à $600\,\mathrm{mW}$.

$$
\boxed{P_{\max}\approx 0{,}59\,\mathrm W}
$$

### Q5

> [!INDICATION]
> Identifier l’énergie qui arrive à la cellule, la forme utile qui en sort et la forme dissipée vers le milieu extérieur. Placer le convertisseur au centre.

#### Solution

La figure 5 se complète avec **l’énergie lumineuse** sur la flèche d’entrée et **la cellule photovoltaïque** dans le cercle. La flèche horizontale de sortie représente **l’énergie électrique utile** et la flèche oblique **l’énergie thermique dissipée vers l’environnement**.

$$
\begin{array}{rrl}
\xrightarrow{\text{Énergie lumineuse}} & \boxed{\text{Cellule photovoltaïque}} & \xrightarrow{\text{Énergie électrique utile}} \\
& \searrow & \scriptstyle\text{Énergie thermique dissipée}
\end{array}
$$

### Q6

> [!INDICATION]
> Exprimer chacune des dimensions du rectangle en mètres avant d’appliquer la formule de son aire.

#### Solution

On note $\ell$ la largeur et $L$ la longueur du rectangle. Elles valent respectivement $0{,}072\,\mathrm m$ et $0{,}100\,\mathrm m$.

$$
S=L\ell
$$

$$
S=0{,}100\times 0{,}072\,\mathrm{m^2}
$$

$$
\boxed{S=7{,}2\times 10^{-3}\,\mathrm{m^2}}
$$

> [!PIEGE]
> Le facteur de conversion d’une aire s’obtient en mettant au carré celui d’une longueur. Un millimètre carré vaut donc $10^{-6}\,\mathrm{m^2}$.

### Q7

> [!INDICATION]
> Partir de l’unité de l’éclairement énergétique. Par quelle grandeur faut-il le multiplier pour obtenir des watts ?

#### Solution

L’éclairement énergétique est la puissance lumineuse reçue par unité de surface. La puissance reçue par la cellule vaut donc

$$
P_{\mathrm r}=E_eS
$$

$$
P_{\mathrm r}=930\times 7{,}2\times 10^{-3}\,\mathrm W
$$

$$
\boxed{P_{\mathrm r}\approx 6{,}7\,\mathrm W}
$$

### Q8

> [!INDICATION]
> Repérer la puissance utile et la puissance reçue dans la chaîne énergétique. Exprimer les deux dans la même unité avant de former le rapport.

#### Solution

Le rendement est le rapport de la puissance électrique fournie à la puissance lumineuse reçue. À éclairement fixé, il est maximal au point de puissance électrique maximale.

$$
\eta_{\max}=\frac{P_{\max}}{P_{\mathrm r}}
$$

$$
\eta_{\max}\approx\frac{0{,}59}{6{,}696}
$$

$$
\boxed{\eta_{\max}\approx 9\,\%}
$$

### Q9

> [!INDICATION]
> Quelle est la tension aux bornes d’une cellule en court-circuit ?

> [!INDICATION]
> Modifier le circuit extérieur pour réaliser cette condition tout en gardant l’appareil qui mesure le courant dans la boucle.

#### Solution

On maintient l’éclairement à $930\,\mathrm{W\cdot m^{-2}}$ et on remplace le rhéostat par un fil, en laissant M1 en série dans la boucle. La tension aux bornes de la cellule est alors pratiquement nulle. **L’intensité lue sur M1 est le courant de court-circuit $I_{\mathrm{cc}}$.**

M2 peut rester en dérivation pour contrôler que la tension est proche de zéro.

### Q10

> [!INDICATION]
> Inclure la mesure d’Emma avec celles des six groupes et diviser la somme par l’effectif total.

#### Solution

La somme des sept intensités mesurées vaut $1\,704\,\mathrm{mA}$.

$$
I_{\mathrm{cc,moy}}=\frac{1}{n}\sum_{k=1}^{n}I_k
$$

$$
I_{\mathrm{cc,moy}}=\frac{1\,704}{7}\,\mathrm{mA}
$$

$$
\boxed{I_{\mathrm{cc,moy}}\approx 243{,}4\,\mathrm{mA}}
$$

### Q11

> [!INDICATION]
> Calculer les écarts des mesures à la moyenne avant de les élever au carré.

> [!INDICATION]
> Sur la calculatrice, choisir l’écart-type expérimental de la série, celui qui utilise le dénominateur $n-1$.

#### Solution

Pour les sept mesures, on calcule l’écart-type expérimental avec la moyenne non arrondie et le dénominateur $n-1$.

$$
\sigma_{n-1}=\sqrt{\frac{\sum_{k=1}^{n}(I_k-I_{\mathrm{cc,moy}})^2}{n-1}}
$$

$$
\boxed{\sigma_{n-1}\approx 12{,}29\,\mathrm{mA}}
$$

Avec la moyenne conservée sous la forme $1\,704/7$ en milliampères, on obtient une somme des carrés des écarts d’environ $905{,}71\,\mathrm{mA^2}$. Diviser par $6$ et prendre la racine carrée donne l’écart-type en milliampères.

### Q12

> [!INDICATION]
> Identifier l’effectif total sous la racine carrée et utiliser l’écart-type expérimental obtenu à la question précédente.

#### Solution

$$
u(I_{\mathrm{cc,moy}})=\frac{\sigma_{n-1}}{\sqrt n}
$$

$$
u(I_{\mathrm{cc,moy}})\approx\frac{12{,}286}{\sqrt 7}\,\mathrm{mA}
$$

$$
\boxed{u(I_{\mathrm{cc,moy}})\approx 4{,}64\,\mathrm{mA}}
$$

### Q13

> [!INDICATION]
> Calculer l’écart absolu entre la valeur de référence et la moyenne, puis l’exprimer en multiples d’une incertitude-type.

#### Solution

On prend pour valeur de référence $I_{\mathrm{ref}}=420\,\mathrm{mA}$. L’écart normalisé est

$$
z=\frac{\lvert I_{\mathrm{cc,moy}}-I_{\mathrm{ref}}\rvert}{u(I_{\mathrm{cc,moy}})}
$$

$$
z\approx\frac{\lvert 243{,}43-420\rvert}{4{,}64}
$$

$$
\boxed{z\approx 38}
$$

L’écart représente environ **38 incertitudes-types**.

> [!METHODE]
> L’écart normalisé est sans unité puisque le numérateur et le dénominateur sont tous deux exprimés en milliampères.

### Q14

> [!INDICATION]
> Comparer l’écart en nombre d’incertitudes-types avec le seuil usuel de compatibilité.

#### Solution

Avec le critère usuel de compatibilité $z\le 2$, **la moyenne expérimentale et la valeur annoncée sont incompatibles**. L’écart normalisé d’environ $38$ dépasse largement le seuil.

### Q15

> [!INDICATION]
> Observer où se trouvent les maxima et comment les deux intensités relatives évoluent en fonction de la longueur d’onde.

> [!INDICATION]
> Relier la répartition spectrale à la sensibilité d’une cellule photovoltaïque aux différentes longueurs d’onde.

#### Solution

Les figures 6 et 7 montrent que la répartition spectrale de la lumière du projecteur diffère de celle du Soleil. Par exemple, le maximum d’intensité relative est autour de $580\,\mathrm{nm}$ pour le projecteur et de $480\,\mathrm{nm}$ pour le Soleil. La cellule répond différemment selon la longueur d’onde. **À même éclairement énergétique total, la différence de spectre peut donc expliquer un courant de court-circuit inférieur sous le projecteur.**

> [!METHODE]
> Les figures sont graduées en intensité relative et renseignent sur la forme des spectres. Pour chiffrer l’effet sur le courant, il faudrait connaître les irradiances spectrales absolues et la réponse de la cellule à chaque longueur d’onde.

## Bilan

- Pour **le transfert thermique et le refroidissement**, convertir d’abord les grandeurs de la relation de conductivité. Dans un modèle exponentiel qui se rapproche d’une température limite, soustraire cette limite permet de suivre l’écart restant. L’intersection de la tangente initiale avec l’horizontale limite fournit ici l’échelle de temps du phénomène.
- Pour **une pile à combustible**, équilibrer d’abord les atomes puis la charge. Les coefficients des électrons donnent la proportion qui permet de passer de la masse du combustible à la charge totale. Dans un diagramme de phases, placer les deux coordonnées avant de lire le domaine.
- Pour **l’exercice de mathématiques**, revoir l’équation $y'=ay+b$ et la façon d’exploiter une condition de passage, la lecture du signe d’un argument, le signe d’une dérivée et les règles de produit et de quotient pour les logarithmes.
- Pour **une étude expérimentale de cellule photovoltaïque**, repérer le maximum d’une courbe, ramener les puissances à la même unité et utiliser l’écart-type expérimental pour calculer l’incertitude-type de la moyenne. La comparaison avec une référence se fait en nombre d’incertitudes-types. En cas d’écart, examiner les conditions expérimentales, ici le spectre de la source lumineuse.
