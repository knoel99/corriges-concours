# Bac technologique STI2D — Mathématiques — Antilles, Guyane 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fcae746c1f8becca992c27aa26631ede618cfb8e#diff-6661ea74e04f7e80b5b2b6d56df6a9d57b7bc4e8ee391dd276f94eda7877d215) |

## Présentation du sujet

L’épreuve commune de spécialité de physique-chimie et mathématiques dure trois heures. Elle comprend quatre exercices. L’exercice 1 (4 points) traite de l’isolation par la laine de chanvre et d’un modèle de refroidissement. L’exercice 2 (6 points) porte sur la pile à combustible et le stockage du dihydrogène. L’exercice 3 (4 points) réunit quatre questions indépendantes sur les équations différentielles, les nombres complexes, la dérivation et le logarithme. L’exercice 4 (6 points) étudie la puissance, le rendement et le courant de court-circuit d’une cellule photovoltaïque.

## Exercice 1 — Isolation écologique

### Q1
#### Solution

**Le transfert thermique se fait de la face chaude à la face froide.** La température de la première face, $25\,^\circ\mathrm C$, est supérieure à celle de la seconde, $15\,^\circ\mathrm C$.

### Q2
#### Solution

Dans l’épaisseur de la plaque, le transfert thermique se fait **par conduction**. L’énergie se propage à travers le matériau sans déplacement d’ensemble de matière.

### Q3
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

### Q4
#### Solution

La conductivité de la laine de chanvre est proche de celle de la laine de verre, $0{,}035\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$, et très inférieure aux conductivités de l’acier inoxydable et du cuivre. **La laine de chanvre est un isolant thermique.**

### Q5
#### Solution

Lorsque $t\to+\infty$, l’exposant $-0{,}0045t$ tend vers $-\infty$. Ainsi le terme $10\mathrm e^{-0{,}0045t}$ tend vers $0$.

$$
\boxed{\lim_{t\to+\infty}g(t)=15}
$$

La température limite est **$15\,^\circ\mathrm C$**.

### Q6
#### Solution

La dérivée de $t\mapsto \mathrm e^{at}$ est $t\mapsto a\mathrm e^{at}$. La dérivée de la constante $15$ est nulle. Pour tout $t\ge 0$,

$$
g'(t)=10(-0{,}0045)\mathrm e^{-0{,}0045t}
$$

$$
\boxed{g'(t)=-0{,}045\mathrm e^{-0{,}0045t}}
$$

### Q7
#### Solution

À l’intersection des deux droites, leurs ordonnées sont égales.

$$
-0{,}045\tau+25=15
$$

$$
\tau=\frac{25-15}{0{,}045}\,\mathrm s
$$

On trouve $\tau\approx 222{,}22\,\mathrm s$. L’écart à $220\,\mathrm s$ est d’environ $2{,}22\,\mathrm s$. **La valeur $220\,\mathrm s$ approche donc $\tau$ à $10\,\mathrm s$ près.**

### Q8
#### Solution

$$
g(1100)=10\mathrm e^{-0{,}0045\times 1100}+15
$$

$$
\boxed{g(1100)\approx 15{,}071}
$$

La valeur est exprimée en degrés Celsius.

### Q9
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

## Exercice 2 — La voiture à hydrogène

### Q1
#### Solution

**Le dioxygène provient de l’air ambiant**, admis du côté de la cathode.

### Q2
#### Solution

Dans le circuit extérieur, le courant conventionnel va de la borne positive, la cathode, vers la borne négative, l’anode. Sur la figure 1, cela correspond au **sens 2**, de droite à gauche. Les électrons se déplacent en sens inverse, de l’anode vers la cathode, selon le **sens 1**.

### Q3
#### Solution

Le dihydrogène $\mathrm{H_2}$ cède des électrons à l’anode. Il s’oxyde et joue le rôle de **réducteur**. Le dioxygène $\mathrm{O_2}$ capte des électrons à la cathode. Il se réduit et joue le rôle d’**oxydant**.

### Q4
#### Solution

La réduction du dioxygène en milieu acide consomme quatre ions hydrogène et quatre électrons par molécule de dioxygène.

$$
\boxed{\mathrm{O_2(g)}+4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

### Q5
#### Solution

On multiplie par deux la demi-équation anodique donnée dans le sujet. Les quatre électrons et les quatre ions hydrogène produits à l’anode se simplifient avec ceux consommés à la cathode. L’équation-bilan est

$$
\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

### Q6
#### Solution

**La réaction dans la pile forme de l’eau.** Le qualificatif « zéro-émission » renvoie ici à l’absence de rejet direct de dioxyde de carbone lors du fonctionnement de la pile. Le bilan global dépend aussi de la production, du conditionnement et du transport du dihydrogène, qui peuvent entraîner des émissions de dioxyde de carbone.

### Q7
#### Solution

La demi-équation à l’anode fait apparaître deux électrons produits pour une molécule de dihydrogène consommée. La même proportion vaut pour les quantités de matière.

$$
\boxed{n(\mathrm{e^-})=2n(\mathrm{H_2})}
$$

### Q8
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

### Q9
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

### Q10
#### Solution

Sur le diagramme de la figure 2, la zone 1 est du côté des basses températures, la zone 2 du côté des basses pressions et la zone 3 se situe au-dessus de la courbe de vaporisation, du côté liquide de la frontière solide-liquide. On lit **zone 1 solide, zone 2 gazeuse, zone 3 liquide**.

### Q11
#### Solution

Avec la correspondance fournie, $-253\,^\circ\mathrm C$ correspond à $T=(273-253)\,\mathrm K$, soit $20\,\mathrm K$. À cette abscisse, le segment des pressions de $1$ à $10\,\mathrm{bar}$ est dans la zone 3 de la figure 2, près de la frontière liquide-gaz à son extrémité basse. **Le dihydrogène est stocké à l’état liquide.**

### Q12
#### Solution

Le pictogramme représentant une **flamme** indique un **produit inflammable**. Celui qui représente une **bouteille** indique un **gaz sous pression**.

### Q13
#### Solution

À température égale, le stockage de Plasma Kinetics à **$1\,\mathrm{bar}$** réduit les contraintes liées à la haute pression par rapport au réservoir à $700\,\mathrm{bar}$. Il exige cependant **plus d’énergie de stockage** par kilogramme, $8{,}7\,\mathrm{kWh/kg}$ contre $6{,}5\,\mathrm{kWh/kg}$. Les énergies massique et volumique stockées sont également plus faibles d’après le tableau.

## Exercice 3 — Mathématiques

### Q1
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
#### Solution

$$
\boxed{z_A=2\mathrm e^{-i\pi/3}}
$$

### Q3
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

### Q4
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

## Exercice 4 — Étude expérimentale d’un panneau photovoltaïque

### Q1
#### Solution

**M1 est un ampèremètre**, monté en série. Le courant conventionnel entre à gauche suivant la flèche $I$ et ressort par la **borne COM à droite**. **M2 est un voltmètre**, branché en dérivation aux bornes de la cellule.

### Q2
#### Solution

Emma a pu **faire varier la distance entre le projecteur et la cellule**. En rapprochant le projecteur, à orientation constante, elle augmente l’éclairement reçu. En l’éloignant, elle le diminue.

### Q3
#### Solution

Pour chaque réglage du rhéostat, Emma multiplie la tension mesurée en volts par l’intensité mesurée en ampères. La puissance obtenue est en watts.

$$
\boxed{P=UI}
$$

### Q4
#### Solution

Sur la figure 4, l’éclairement le plus favorable est $E_e=930\,\mathrm{W\cdot m^{-2}}$. Le sommet de la courbe correspondante se situe vers $U=2{,}8\,\mathrm V$, avec une ordonnée légèrement inférieure à $600\,\mathrm{mW}$.

$$
\boxed{P_{\max}\approx 0{,}59\,\mathrm W}
$$

### Q5
#### Solution

La figure 5 se complète avec **l’énergie lumineuse** sur la flèche d’entrée et **la cellule photovoltaïque** dans le cercle. La flèche horizontale de sortie représente **l’énergie électrique utile** et la flèche oblique **l’énergie thermique dissipée vers l’environnement**.

$$
\begin{array}{rrl}
\xrightarrow{\text{Énergie lumineuse}} & \boxed{\text{Cellule photovoltaïque}} & \xrightarrow{\text{Énergie électrique utile}} \\
& \searrow & \scriptstyle\text{Énergie thermique dissipée}
\end{array}
$$

### Q6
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

### Q7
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
#### Solution

On maintient l’éclairement à $930\,\mathrm{W\cdot m^{-2}}$ et on remplace le rhéostat par un fil, en laissant M1 en série dans la boucle. La tension aux bornes de la cellule est alors pratiquement nulle. **L’intensité lue sur M1 est le courant de court-circuit $I_{\mathrm{cc}}$.**

### Q10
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
#### Solution

Pour les sept mesures, on calcule l’écart-type expérimental avec la moyenne non arrondie et le dénominateur $n-1$.

$$
\sigma_{n-1}=\sqrt{\frac{\sum_{k=1}^{n}(I_k-I_{\mathrm{cc,moy}})^2}{n-1}}
$$

$$
\boxed{\sigma_{n-1}\approx 12{,}29\,\mathrm{mA}}
$$

### Q12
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

### Q14
#### Solution

Avec le critère usuel de compatibilité $z\le 2$, **la moyenne expérimentale et la valeur annoncée sont incompatibles**. L’écart normalisé d’environ $38$ dépasse largement le seuil.

### Q15
#### Solution

Les figures 6 et 7 montrent que la répartition spectrale de la lumière du projecteur diffère de celle du Soleil. Par exemple, le maximum d’intensité relative est autour de $580\,\mathrm{nm}$ pour le projecteur et de $480\,\mathrm{nm}$ pour le Soleil. La cellule répond différemment selon la longueur d’onde. **À même éclairement énergétique total, la différence de spectre peut donc expliquer un courant de court-circuit inférieur sous le projecteur.**

## Bilan

Le refroidissement de la plaque tend vers $15\,^\circ\mathrm C$ et le critère des cinq constantes de temps est vérifié. Le bilan de la pile à combustible s’obtient en équilibrant les échanges d’électrons des deux électrodes. Les questions de mathématiques mobilisent la solution générale d’une équation différentielle du premier ordre, la lecture d’un argument, le signe d’une dérivée et les règles du logarithme. Pour la cellule photovoltaïque, le rendement maximal est d’environ $9\,\%$ dans les conditions étudiées. L’écart de courant correspond à environ 38 incertitudes-types et la différence de spectre constitue une explication possible.
