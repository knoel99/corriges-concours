# Bac technologique STI2D — Physique-chimie et mathématiques — Métropole La Réunion 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a45dd62a521731a61b05d9970068f3e7c16cb758#diff-ece047c8476b726e4a79da02197a887c7930f271e5f25ce2bcfd530cdc27159b) |

## Présentation du sujet

L’épreuve de spécialité de physique-chimie et mathématiques du 16 juin 2026 dure trois heures. Elle comporte quatre exercices sur le refroidissement d’une boisson, l’isolation et l’autonomie électrique d’une Tiny House, trois questions indépendantes de mathématiques et le fonctionnement d’une pile à combustible. Le barème attribue 14 points à la physique-chimie et 6 aux mathématiques.

## Exercice 1 — Refroidir une boisson

### Q1

#### Solution

Pendant les premières minutes, la courbe de l’acier $T_2$ est en dessous de celles du plastique et du granit. Vers $60\,\mathrm{s}$, la température est d’environ $16\,{}^\circ\mathrm{C}$ avec l’acier, contre environ $20\,{}^\circ\mathrm{C}$ avec le plastique et $21\,{}^\circ\mathrm{C}$ avec le granit. **On choisit les glaçons en acier inoxydable**, qui refroidissent rapidement la boisson sans lui ajouter d’eau.

### Q2

#### Solution

À $23{,}0\,{}^\circ\mathrm{C}$, la plage de la notice allant de $-30{,}0$ à $120{,}0\,{}^\circ\mathrm{C}$ s’applique. La précision indiquée est de $\pm 0{,}2\,{}^\circ\mathrm{C}$.

$$
u(T)=\frac{0{,}2}{\sqrt{3}}\,{}^\circ\mathrm{C}
$$

$$
\boxed{u(T)\approx 0{,}12\,{}^\circ\mathrm{C}}
$$

### Q3

#### Solution

En gardant le dixième de degré de la mesure, on arrondit aussi l’incertitude-type au dixième.

$$
\boxed{T_{\mathrm{initiale}}=(23{,}0\pm 0{,}1)\,{}^\circ\mathrm{C}}
$$

### Q4

#### Solution

Pour tout $t\geq 0$, la dérivée de $T_1$ est donnée par

$$
T_1'(t)=-0{,}069\,\mathrm{e}^{-0{,}006t}
$$

En substituant $T_1$ et sa dérivée dans le membre de gauche de $(E)$, on obtient

$$
T_1'(t)+0{,}006T_1(t)=-0{,}069\,\mathrm{e}^{-0{,}006t}+0{,}006(11{,}5\,\mathrm{e}^{-0{,}006t}+11{,}5)
$$

Les termes en exponentielle s’annulent et il reste $0{,}006\times 11{,}5$, soit $0{,}069$. Par ailleurs,

$$
T_1(0)=11{,}5+11{,}5
$$

Les solutions de $(E)$ sont de la forme

$$
y(t)=C\,\mathrm{e}^{-0{,}006t}+11{,}5
$$

où $C$ est réel. La valeur initiale de $23$ impose $C=11{,}5$.

**$T_1$ est l’unique solution de $(E)$ qui satisfait la condition initiale.**

### Q5

#### Solution

Comme $-0{,}006t$ tend vers $-\infty$ quand $t$ tend vers $+\infty$, l’exponentielle tend vers zéro. Ainsi,

$$
\boxed{\lim_{t\to+\infty}T_1(t)=11{,}5}
$$

### Q6

#### Solution

Trois heures correspondent à $10\,800\,\mathrm{s}$. Le modèle donne

$$
T_1(10\,800)=11{,}5\,\mathrm{e}^{-64{,}8}+11{,}5
$$

$$
\boxed{T_1(10\,800)\approx 11{,}5\,{}^\circ\mathrm{C}}
$$

À l’équilibre thermique, la boisson tend vers la température ambiante de $23{,}0\,{}^\circ\mathrm{C}$. Après trois heures, on peut s’attendre à une température proche de cette valeur si l’équilibre est pratiquement atteint. **Le modèle est inadapté à cette extrapolation**, puisque sa limite est de $11{,}5\,{}^\circ\mathrm{C}$.

### Q7

#### Solution

La masse du glaçon vaut $0{,}0340\,\mathrm{kg}$. Tant qu’il reste solide, l’énergie reçue s’écrit

$$
Q_1=m_{\text{glaçon}}c_{\mathrm{glace}}(T_s-T_i)
$$

$$
Q_1=0{,}0340\times 2{,}06\times [0{,}0-(-18{,}0)]\,\mathrm{kJ}
$$

$$
\boxed{Q_1\approx 1{,}26\,\mathrm{kJ}}
$$

### Q8

#### Solution

Lors de la fusion, l’énergie reçue est

$$
Q_2=m_{\text{glaçon}}L_f(\mathrm{glace})
$$

$$
Q_2=0{,}0340\times 333\,\mathrm{kJ}
$$

$$
\boxed{Q_2\approx 11{,}3\,\mathrm{kJ}}
$$

### Q9

#### Solution

Après la fusion, on utilise la capacité thermique massique de l’eau liquide.

$$
Q_3=m_{\text{glaçon}}c_{\mathrm{eau}}(T_f-T_s)
$$

$$
Q_3=0{,}0340\times 4{,}18\times(11{,}8-0{,}0)\,\mathrm{kJ}
$$

$$
\boxed{Q_3\approx 1{,}68\,\mathrm{kJ}}
$$

### Q10

#### Solution

La fusion absorbe environ $11{,}3\,\mathrm{kJ}$. Chaque étape de réchauffement absorbe moins de $2\,\mathrm{kJ}$. **La fusion est l’étape qui prélève le plus d’énergie à la boisson et contribue le plus à son refroidissement.**

## Exercice 2 — Étude d’une Tiny House

**A. Étude de l’isolation d’une Tiny House**

### Q1

#### Solution

- **Conduction.** L’énergie thermique se transmet de proche en proche par les interactions microscopiques dans la matière.
- **Convection.** Le déplacement d’un fluide transporte l’énergie thermique.
- **Rayonnement.** L’énergie se transmet par des ondes électromagnétiques, qui se propagent aussi dans le vide.

### Q2

#### Solution

La résistance thermique surfacique du matériau vaut

$$
\boxed{R=\frac{e}{\lambda}}
$$

L’épaisseur $e$ s’exprime en mètres et $\lambda$ en $\mathrm{W}\cdot\mathrm{m}^{-1}\cdot{}^\circ\mathrm{C}^{-1}$. L’unité de $R$ est le $\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}$.

Pour une surface $S$, la résistance thermique de la paroi entière vaut $R/S$ en degrés Celsius par watt. Les deux résistances ont la même valeur numérique pour $S=1{,}0\,\mathrm{m^2}$.

### Q3

#### Solution

On convertit les épaisseurs en mètres et on applique la relation de Q2 à chaque couche.

| Couche | Épaisseur en m | Quotient $e/\lambda$ | Résistance arrondie en $\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}$ |
| --- | ---: | ---: | ---: |
| Bardage extérieur | $0{,}019$ | $0{,}019/0{,}090$ | **$0{,}21$** |
| Lame d’air | $0{,}025$ | $0{,}025/0{,}024$ | **$1{,}0$** |
| Isolant | $0{,}100$ | $0{,}100/0{,}038$ | **$2{,}6$** |
| Bardage intérieur | $0{,}010$ | $0{,}010/0{,}14$ | **$0{,}071$** |

### Q4

#### Solution

Les couches sont traversées successivement par le flux thermique. Leurs résistances s’ajoutent.

$$
R_{\mathrm{paroi}}=R_{\mathrm{bardage\ ext}}+R_{\mathrm{air}}+R_{\mathrm{isolant}}+R_{\mathrm{bardage\ int}}
$$

À partir des valeurs arrondies de Q3, on trouve

$$
R_{\mathrm{paroi}}\approx (0{,}21+1{,}0+2{,}6+0{,}071)\,\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}
$$

$$
\boxed{R_{\mathrm{paroi}}\approx 3{,}9\,\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}}
$$

En gardant les quotients jusqu’à la somme, on obtient environ $3{,}956\,\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}$, soit $4{,}0$ au dixième. Pour la suite, on retient la valeur de $3{,}9$ donnée dans le sujet.

### Q5

#### Solution

Le flux surfacique va de l’intérieur chaud vers l’extérieur froid.

$$
\varphi=\frac{T_{\mathrm{chaud}}-T_{\mathrm{froid}}}{R_{\mathrm{paroi}}}
$$

$$
\varphi=\frac{20{,}0-0{,}0}{3{,}9}\,\mathrm{W}\cdot\mathrm{m}^{-2}
$$

$$
\boxed{\varphi\approx 5{,}1\,\mathrm{W}\cdot\mathrm{m}^{-2}}
$$

### Q6

#### Solution

La surface totale des quatre murs vaut

$$
S_{\mathrm{murs}}=2h(L+\ell)
$$

$$
S_{\mathrm{murs}}=72{,}8\,\mathrm{m^2}
$$

On multiplie le flux surfacique par cette surface.

$$
\Phi=\varphi S_{\mathrm{murs}}
$$

$$
\Phi=\frac{20{,}0}{3{,}9}\times 72{,}8\,\mathrm{W}
$$

$$
\boxed{\Phi\approx 3{,}7\times 10^2\,\mathrm{W}}
$$

### Q7

#### Solution

**Augmenter l’épaisseur de la couche isolante** accroît sa résistance thermique $e/\lambda$ et celle de la paroi entière. À écart de température donné, le flux thermique diminue.

## Exercice 2 — B. Autonomie électrique de la Tiny House

### Q8

#### Solution

~~~text
Rayonnement solaire → [Panneau photovoltaïque] → Énergie électrique
                                        ↘ Énergie thermique dissipée
~~~

### Q9

#### Solution

La puissance nécessaire lorsque tous les appareils fonctionnent simultanément est la somme de leurs puissances.

$$
P_{\mathrm{tot}}=(5\times 5+100+3\times 40+75+50+16)\,\mathrm{W}
$$

$$
\boxed{P_{\mathrm{tot}}=386\,\mathrm{W}}
$$

Pour un type d’appareil, l’énergie journalière vaut $NPt$, où $N$ est le nombre d’appareils de ce type. Avec $P$ en watts et $t$ en heures, $45$ minutes correspondent à $0{,}75\,\mathrm h$. Pour les six types d’appareils, dans l’ordre du tableau, on trouve

$$
E_{\mathrm{jour}}=(100+400+90+300+150+384)\,\mathrm{Wh}
$$

$$
\boxed{E_{\mathrm{jour}}=1{,}424\,\mathrm{kWh}}
$$

Le kit 1 fournit une puissance de $350\,\mathrm{W}$, inférieure à $386\,\mathrm{W}$. La batterie du kit 4 ne peut fournir que $1{,}14\,\mathrm{kWh}$, en dessous du besoin journalier. Les kits 2 et 3 satisfont les deux critères avec des puissances respectives de $420$ et $700\,\mathrm{W}$ et une capacité énergétique de $2{,}05\,\mathrm{kWh}$ chacun. **Le kit 2 convient et coûte le moins cher des deux, soit 1 037,99 €.**

## Exercice 3 — Mathématiques

### Q1.1

#### Solution

La zone hachurée est comprise entre la courbe de $f$ et l’axe des abscisses, de $x=0$ à $x=2$. Comme $f$ est positive sur cet intervalle, l’aire en unités d’aire s’écrit

$$
\boxed{\mathcal{A}=\int_0^2 f(x)\,\mathrm{d}x}
$$

### Q1.2

#### Solution

Comme $F$ est une primitive de $f$, on a

$$
\mathcal{A}=F(2)-F(0)
$$

$$
F(2)=-25\,\mathrm{e}^{-2}
$$

$$
F(0)=-9
$$

En unités d’aire, on obtient la valeur exacte puis l’arrondi au centième.

$$
\boxed{\mathcal{A}=9-25\,\mathrm{e}^{-2}}
$$

$$
\boxed{\mathcal{A}\approx 5{,}62}
$$

### Q2.1

#### Solution

Pour $x>0$, la dérivée de $\ln x$ est $1/x$. On dérive donc terme à terme.

$$
g'(x)=2+\frac{4}{x}
$$

$$
\boxed{g'(x)=\frac{2x+4}{x}}
$$

### Q2.2

#### Solution

Pour $x>0$, le numérateur $2x+4$ et le dénominateur $x$ sont strictement positifs. On a donc $g'(x)>0$ sur tout l’intervalle et **$g$ est strictement croissante sur $]0\,;\,+\infty[$**.

### Q3

#### Solution

Le module du nombre complexe vaut

$$
|z|=\sqrt{(-2\sqrt{3})^2+2^2}
$$

$$
|z|=4
$$

Pour un argument $\theta$ de $z$, la division des parties réelle et imaginaire par le module donne

$$
\cos\theta=-\frac{\sqrt{3}}{2}
$$

$$
\sin\theta=\frac{1}{2}
$$

Le point est dans le deuxième quadrant. On peut choisir $\theta=5\pi/6$. La forme exponentielle est donc

$$
\boxed{z=4\,\mathrm{e}^{\mathrm{i}5\pi/6}}
$$

## Exercice 4 — Rouler avec une pile à combustible

### Q1

#### Solution

**La flamme signale un gaz inflammable. Le pictogramme de la bouteille signale un gaz sous pression.**

### Q2

#### Solution

À l’anode, le dihydrogène cède des électrons. **$\mathrm{H_2}$ est le réducteur.** À la cathode, le dioxygène capte des électrons. **$\mathrm{O_2}$ est l’oxydant.**

### Q3

#### Solution

**La demi-équation de l’anode est une oxydation** car elle libère des électrons. **Celle de la cathode est une réduction** car elle consomme des électrons.

### Q4

#### Solution

On multiplie par deux la demi-équation de l’anode pour produire les quatre électrons consommés à la cathode.

$$
2\,\mathrm{H_2(g)}\longrightarrow 4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}
$$

On ajoute les deux demi-équations. Les électrons et les ions hydrogène figurent en mêmes quantités des deux côtés et se simplifient.

$$
\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

### Q5

#### Solution

La colonne C contient les puissances instantanées de la pile. La formule `=MOYENNE(C2:C1884)` donne **la moyenne arithmétique des puissances mesurées, soit $24{,}04\,\mathrm{W}$**.

### Q6

#### Solution

L’énergie cumulée de la pile se lit en colonne F. La cellule F1884 correspond au dernier instant du test, $17\,687\,\mathrm{ms}$.

$$
\boxed{E_{\mathrm{pile}}=425{,}71\,\mathrm{J}}
$$

### Q7

#### Solution

On rapporte l’énergie fournie à la durée totale du test.

$$
P_{\mathrm{moy}}=\frac{E_{\mathrm{pile}}}{\Delta t}
$$

$$
P_{\mathrm{moy}}=\frac{425{,}71}{17{,}687}\,\mathrm{W}
$$

$$
\boxed{P_{\mathrm{moy}}\approx 24{,}07\,\mathrm{W}}
$$

Cette valeur est très proche des $24{,}04\,\mathrm{W}$ affichés dans la cellule C1886.

### Q8

#### Solution

L’intensité étant supposée constante, on a

$$
Q=I\Delta t
$$

$$
Q\approx 2{,}70\times 17{,}7\,\mathrm{C}
$$

$$
\boxed{Q\approx 47{,}8\,\mathrm{C}}
$$

### Q9

#### Solution

D’après la relation faisant intervenir la constante de Faraday,

$$
n(\mathrm{e^-})=\frac{Q}{F}
$$

$$
n(\mathrm{e^-})\approx \frac{47{,}8}{96\,485}\,\mathrm{mol}
$$

$$
\boxed{n(\mathrm{e^-})\approx 4{,}95\times 10^{-4}\,\mathrm{mol}}
$$

### Q10

#### Solution

La demi-équation à l’anode montre qu’une mole de dihydrogène consommée libère deux moles d’électrons. Ainsi,

$$
n(\mathrm{H_2})=\frac{n(\mathrm{e^-})}{2}
$$

$$
\boxed{n(\mathrm{H_2})\approx 2{,}5\times 10^{-4}\,\mathrm{mol}}
$$

### Q11

#### Solution

La masse molaire du dihydrogène est le double de celle de l’hydrogène atomique, soit $2{,}0\,\mathrm{g}\cdot\mathrm{mol}^{-1}$.

$$
m_{\text{consommée}}=n(\mathrm{H_2})M(\mathrm{H_2})
$$

$$
m_{\text{consommée}}\approx 2{,}5\times 10^{-4}\times 2{,}0\,\mathrm{g}
$$

$$
\boxed{m_{\text{consommée}}\approx 0{,}00050\,\mathrm{g}}
$$

Cette diminution est vingt fois plus petite que le pas d’affichage de $0{,}01\,\mathrm{g}$. **Elle est compatible avec le même affichage de $93{,}20\,\mathrm{g}$ avant et après le test.**

### Q12

#### Solution

La longueur d’onde se déduit de la célérité et de la fréquence.

$$
\lambda=\frac{c}{f}
$$

$$
\lambda\approx \frac{3{,}00\times 10^8}{2{,}60\times 10^9}\,\mathrm{m}
$$

$$
\boxed{\lambda\approx 0{,}115\,\mathrm{m}}
$$

### Q13

#### Solution

La règle sur la photo donne une longueur d’antenne d’environ $6\,\mathrm{cm}$. La demi-longueur d’onde vaut

$$
\frac{\lambda}{2}\approx 5{,}8\,\mathrm{cm}
$$

Cette valeur est compatible avec la lecture de la règle. **La télécommande utilise une antenne demi-onde.**

## Bilan

L’exercice 1 distingue le refroidissement observé de l’évolution à long terme du modèle. Dans l’exercice 2, la paroi est caractérisée par une résistance surfacique d’environ $3{,}9\,\mathrm{m^2}\cdot{}^\circ\mathrm{C}\cdot\mathrm{W}^{-1}$ selon l’arrondi du sujet et le kit 2 satisfait les deux critères. L’exercice 3 donne une aire d’environ $5{,}62$ unités d’aire, une fonction $g$ strictement croissante et un complexe de module $4$ et d’argument $5\pi/6$. Dans l’exercice 4, le bilan de la pile mène à une consommation d’environ $0{,}50\,\mathrm{mg}$ de dihydrogène et la comparaison des longueurs à une antenne demi-onde.
