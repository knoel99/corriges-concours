# Bac général Terminale — Mathématiques (spécialité) — Asie sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8c3642bfe91a7a449cc67bb27abf49bbef4a5bbf#diff-b550cba688ec773c17ef2bf93f52d38b800e2fb66c7e78febd333fd9905cdc5a) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois des quatre exercices. Chaque exercice est noté sur 7 points et le total est ramené sur 20. Le sujet autorise les calculatrices en mode examen actif et les calculatrices sans mémoire de type collège. L’annexe de la page 9 est à rendre avec la copie.

Le corrigé traite les quatre exercices dans l’ordre. Ils portent sur les probabilités, la modélisation d’une quantité par une suite puis par une fonction, la géométrie dans l’espace et l’étude d’une fonction logarithmique.

## Exercice 1 (7 points)

### Q1a

#### Solution

Sur la branche $B$, le joueur tire un seul jeton. Les jetons 1, 3 et 5 sont les trois jetons impairs parmi les cinq.

$$\boxed{P_B(G)=\frac{3}{5}}$$

### Q1b

#### Solution

Les cases sont équiprobables. Les quatre cases blanches donnent $P(B)=\frac13$ et les huit cases rouges donnent $P(R)=\frac23$. Sur la branche $B$, la probabilité de gain est $0{,}6$ d’après Q1a. Sur la branche $R$, le sujet donne la probabilité de gain $0{,}3$. Les probabilités de perte sont les compléments à 1.

```text
Départ
├── 1/3 → B
│   ├── 0,6 → G
│   └── 0,4 → non G
└── 2/3 → R
    ├── 0,3 → G
    └── 0,7 → non G
```

### Q2a

#### Solution

Comme $B$ et $R$ forment une partition, la formule des probabilités totales donne

$$P(G)=P(B)P_B(G)+P(R)P_R(G)$$

$$P(G)=\frac13\times0{,}6+\frac23\times0{,}3$$

$$\boxed{P(G)=0{,}4}$$

### Q2b

#### Solution

Le joueur a gagné, donc la probabilité cherchée est $P_G(B)$. Sur la branche blanche gagnante, $P(B\cap G)=P(B)P_B(G)$. Ainsi,

$$P_G(B)=\frac{\frac13\times0{,}6}{0{,}4}$$

$$\boxed{P_G(B)=\frac12}$$

### Q3

#### Solution

On a $P_B(G)=0{,}6$ alors que $P(G)=0{,}4$. Comme $P(B)>0$, l’indépendance imposerait l’égalité de ces deux probabilités. **Les événements $B$ et $G$ sont dépendants.**

### Q4a

#### Solution

Chaque partie est une épreuve de Bernoulli dont le succès est « gagner », de probabilité $0{,}4$. Le sac est reconstitué après chaque partie et les parties sont jouées indépendamment dans les mêmes conditions. La variable $X$ compte les succès sur dix épreuves.

$$\boxed{X\sim\mathcal{B}(10;0{,}4)}$$

### Q4b

#### Solution

D’après la loi binomiale,

$$P(X=3)=\binom{10}{3}(0{,}4)^3(0{,}6)^7$$

$$\boxed{P(X=3)\approx 0{,}215}$$

### Q4c

#### Solution

Comme $X$ est à valeurs entières, le complémentaire de $X\ge4$ est $X\le3$. On obtient

$$P(X\ge4)=1-\sum_{k=0}^{3}\binom{10}{k}(0{,}4)^k(0{,}6)^{10-k}$$

$$\boxed{P(X\ge4)\approx 0{,}618}$$

**La probabilité de gagner au moins quatre parties sur dix est d’environ 61,8 %.**

### Q5a

#### Solution

L’événement complémentaire de « gagner au moins une partie » est « perdre les $n$ parties ». Chaque perte a une probabilité de $0{,}6$ et les parties sont indépendantes, donc la probabilité de toutes les perdre vaut $0{,}6^n$.

$$\boxed{p_n=1-0{,}6^n}$$

### Q5b

#### Solution

La condition $p_n\ge0{,}99$ équivaut à $0{,}6^n\le0{,}01$. En prenant le logarithme, qui est strictement croissant, on obtient

$$n\ln(0{,}6)\le\ln(0{,}01)$$

Comme $\ln(0{,}6)<0$, la division inverse le sens de l’inégalité.

$$n\ge\frac{\ln(0{,}01)}{\ln(0{,}6)}$$

Le quotient vaut environ $9{,}015$. **Il faut donc jouer au moins 10 parties.**

## Exercice 2 (7 points)

## Partie A — Modèle discret de la quantité médicamenteuse

### Q1

#### Solution

Au bout d’une demi-heure, il reste 90 % du milligramme initial et le patient reçoit $0{,}25$ mg.

$$u_1=0{,}9\times1+0{,}25$$

$$\boxed{u_1=1{,}15\ \mathrm{mg}}$$

### Q2

#### Solution

Sur la période suivante, l’élimination laisse $0{,}9u_n$ mg, auxquels s’ajoute la dose de $0{,}25$ mg. Pour tout entier naturel $n$,

$$\boxed{u_{n+1}=0{,}9u_n+0{,}25}$$

### Q3a

#### Solution

Au rang $0$, on a $u_0=1$ et $u_1=1{,}15$. Donc $u_0\le u_1<5$.

Supposons $u_n\le u_{n+1}<5$ pour un entier naturel $n$. La fonction $x\mapsto0{,}9x+0{,}25$ est strictement croissante. En l’appliquant aux deux termes de la première inégalité, on obtient

$$u_{n+1}\le u_{n+2}$$

En l’appliquant à $u_{n+1}<5$, on obtient

$$u_{n+2}<0{,}9\times5+0{,}25$$

Le membre de droite vaut $4{,}75$, qui est strictement inférieur à 5. La propriété est héréditaire. **Par récurrence, $u_n\le u_{n+1}<5$ pour tout $n\in\mathbb N$.**

### Q3b

#### Solution

La suite $(u_n)$ est croissante et majorée par 5 d’après Q3a et la valeur initiale. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q4a

#### Solution

À chaque passage dans la boucle, on calcule le terme suivant et on compte une période de plus. La boucle continue tant que la quantité est strictement inférieure à $1{,}8$ mg.

```python
def efficace():
    u = 1
    n = 0
    while u < 1.8:
        u = 0.9 * u + 0.25
        n = n + 1
    return n
```

### Q4b

#### Solution

Les itérations donnent $u_7\approx1{,}783$ mg et $u_8\approx1{,}854$ mg. La suite est croissante, donc le seuil est atteint pour la première fois au rang 8. **Le script renvoie 8. Le médicament devient efficace au bout de 8 demi-heures, soit 4 heures, dans ce modèle.**

### Q5a

#### Solution

Pour tout $n\in\mathbb N$, la relation de récurrence donne

$$v_{n+1}=2{,}5-(0{,}9u_n+0{,}25)$$

$$v_{n+1}=0{,}9(2{,}5-u_n)$$

$$\boxed{v_{n+1}=0{,}9v_n}$$

**La suite $(v_n)$ est géométrique de raison $0{,}9$ et de premier terme $v_0=2{,}5-1$, soit $1{,}5$.**

### Q5b

#### Solution

Le terme général de la suite géométrique vaut

$$v_n=1{,}5\times0{,}9^n$$

Comme $u_n=2{,}5-v_n$, on obtient, pour tout $n\in\mathbb N$,

$$\boxed{u_n=2{,}5-1{,}5\times0{,}9^n}$$

### Q5c

#### Solution

Pour tout $n\in\mathbb N$, le terme $1{,}5\times0{,}9^n$ est strictement positif. La quantité $u_n$ reste donc inférieure à $2{,}5$ mg. **Selon le modèle discret, la quantité reste sous le seuil de toxicité de 3 mg.**

## Partie B — Modèle continu de la quantité médicamenteuse

### Q1

#### Solution

La durée de 3 h 45 min représente $3{,}75$ h. On calcule

$$f(3{,}75)=2{,}5-1{,}5\mathrm e^{-0{,}75}$$

$$f(3{,}75)\approx1{,}791\ \mathrm{mg}$$

**Au bout de 3 h 45 min, la quantité reste sous le seuil d’efficacité de $1{,}8$ mg.**

### Q2

#### Solution

Pour $t\ge0$, la condition $f(t)\ge1{,}8$ se réécrit

$$1{,}5\mathrm e^{-0{,}2t}\le0{,}7$$

$$\mathrm e^{-0{,}2t}\le\frac{7}{15}$$

Par croissance du logarithme, la dernière condition équivaut à

$$-0{,}2t\le\ln\left(\frac{7}{15}\right)$$

En divisant par $-0{,}2$, on obtient

$$t\ge5\ln\left(\frac{15}{7}\right)$$

**Le premier instant d’efficacité est $5\ln\left(\frac{15}{7}\right)$ heures, soit environ 3 h 49 min.**

### Q3

#### Solution

Le seuil est atteint après 4 h dans le modèle discret et après $5\ln\left(\frac{15}{7}\right)$ heures dans le modèle continu. L’écart en minutes est

$$60\left(4-5\ln\left(\frac{15}{7}\right)\right)\approx11{,}36$$

**Le modèle continu situe le début de l’efficacité environ 11 minutes plus tôt.**

## Exercice 3 (7 points)

### Q1

#### Solution

Chaque arête a pour longueur 3 unités. Sur l’annexe, les coordonnées se reportent ainsi.

- **$P$ est sur $[AE]$, au tiers de l’arête en partant de $A$.** Son abscisse et son ordonnée sont nulles, sa cote vaut 1.
- **$Q$ est sur $[EH]$, aux deux tiers de l’arête en partant de $E$.** Sa cote vaut 3, son abscisse est nulle et son ordonnée vaut 2.
- **$R$ est sur $[EF]$, au tiers de l’arête en partant de $E$.** Sa cote vaut 3, son ordonnée est nulle et son abscisse vaut 1.

### Q2

#### Solution

Dans le repère orthonormé, on calcule les carrés des longueurs issues de $R$.

$$RP^2=(0-1)^2+(0-0)^2+(1-3)^2$$

$$RQ^2=(0-1)^2+(2-0)^2+(3-3)^2$$

Ces deux carrés valent 5. **Le triangle $PQR$ est isocèle en $R$.**

### Q3

#### Solution

Les coordonnées des deux vecteurs issus de $P$ sont

$$\overrightarrow{PQ}=\begin{pmatrix}0\\2\\2\end{pmatrix}$$

$$\overrightarrow{PR}=\begin{pmatrix}1\\0\\2\end{pmatrix}$$

Le vecteur $\overrightarrow{PQ}$ est non nul et sa première coordonnée vaut 0, alors que celle de $\overrightarrow{PR}$ vaut 1. Ils sont donc non colinéaires. **Les trois points sont non alignés et définissent le plan $(PQR)$.**

### Q4a

#### Solution

Dans le repère orthonormé, les produits scalaires s’obtiennent en additionnant les produits des coordonnées de même rang.

$$\vec u\cdot\overrightarrow{PQ}=2\times0+1\times2-1\times2$$

$$\vec u\cdot\overrightarrow{PR}=2\times1+1\times0-1\times2$$

Les deux produits sont nuls. Comme $\vec u$ est non nul et orthogonal à deux vecteurs non colinéaires du plan, **$\vec u$ est normal à $(PQR)$.**

### Q4b

#### Solution

Le vecteur normal $\vec u$ donne une équation de la forme $2x+y-z+c=0$. En remplaçant les coordonnées par celles de $P$, on obtient $-1+c=0$, d’où $c=1$.

$$\boxed{2x+y-z+1=0}$$

### Q4c

#### Solution

La droite $(d)$ passe par $E(0;0;3)$ et a pour vecteur directeur le vecteur normal $\vec u$. Avec un paramètre réel $t$, une représentation est

$$\boxed{\begin{cases}
x=2t\\
y=t\\
z=3-t
\end{cases}}$$

### Q4d

#### Solution

La valeur $t=\frac13$ dans la représentation précédente donne les coordonnées de $L$. Le point $L$ appartient aussi au plan, car

$$2\times\frac23+\frac13-\frac83+1=0$$

**Puisque $(d)$ est la perpendiculaire au plan menée par $E$, son point d’intersection $L$ avec le plan est le projeté orthogonal de $E$ sur $(PQR)$.**

### Q4e

#### Solution

La distance cherchée vaut $EL$ puisque $L$ est le projeté orthogonal de $E$.

$$EL=\sqrt{\left(\frac23\right)^2+\left(\frac13\right)^2+\left(\frac83-3\right)^2}$$

$$\boxed{EL=\frac{\sqrt6}{3}\ \text{unité de longueur}}$$

### Q5

#### Solution

Le triangle $EQR$ est rectangle en $E$. Ses côtés $[EQ]$ et $[ER]$ sont parallèles aux axes des ordonnées et des abscisses et mesurent respectivement 2 et 1. Son aire est donc

$$\mathcal A(EQR)=\frac{2\times1}{2}$$

Le plan $(EQR)$ a pour équation $z=3$ et $[PE]$ lui est perpendiculaire. La hauteur issue de $P$ vaut $EP=3-1$, soit 2. Ainsi,

$$V=\frac13\times\mathcal A(EQR)\times EP$$

$$\boxed{V=\frac23\ \text{unité de volume}}$$

### Q6

#### Solution

Avec $PQR$ pour base, la hauteur du même tétraèdre vaut $EL$. On isole l’aire dans la formule du volume.

$$\mathcal A(PQR)=\frac{3V}{EL}$$

$$\mathcal A(PQR)=\frac{3\times\frac23}{\frac{\sqrt6}{3}}$$

$$\boxed{\mathcal A(PQR)=\sqrt6\ \text{unités d’aire}}$$

## Exercice 4 (7 points)

## Partie A

### Q1

#### Solution

$A(1;3)$ est le point de la courbe d’abscisse 1. La dérivée en 1 est le coefficient directeur de la tangente $(AB)$.

$$\boxed{f(1)=3}$$

$$f'(1)=\frac{5-3}{3-1}$$

$$\boxed{f'(1)=1}$$

### Q2a

#### Solution

La fonction $x\mapsto ax^2+1$ est strictement positive et sa dérivée vaut $2ax$. En dérivant le logarithme composé et la constante $b$, on obtient, pour tout réel $x$,

$$\boxed{f'(x)=\frac{2ax}{ax^2+1}}$$

### Q2b

#### Solution

Avec $f'(1)=1$, on obtient

$$\frac{2a}{a+1}=1$$

Donc $2a=a+1$, d’où $a=1$. En remplaçant $a$ dans l’égalité $f(1)=3$, on trouve

$$\ln(2)+b=3$$

**Les valeurs cherchées sont $a=1$ et $b=3-\ln(2)$.**

## Partie B

### Q1

#### Solution

Le domaine $\mathbb R$ est symétrique par rapport à 0. Pour tout $x\in\mathbb R$, on a $(-x)^2=x^2$. En substituant dans l’expression de $f$, on obtient $f(-x)=f(x)$. **La fonction $f$ est paire.**

### Q2

#### Solution

Lorsque $x$ tend vers $+\infty$ ou vers $-\infty$, le terme $x^2+1$ tend vers $+\infty$.

Le logarithme tend vers $+\infty$ en $+\infty$ et l’ajout de la constante $3-\ln(2)$ conserve cette limite.

$$\boxed{\lim_{x\to-\infty}f(x)=+\infty}$$

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q3

#### Solution

Pour tout réel $x$,

$$\boxed{f'(x)=\frac{2x}{x^2+1}}$$

Le dénominateur est strictement positif. Ainsi $f'(x)$ a le signe de $x$ et s’annule en 0. La fonction est strictement décroissante sur $]-\infty;0]$ et strictement croissante sur $[0;+\infty[$. Son minimum est atteint en 0 et vaut $f(0)=3-\ln(2)$.

$$
\begin{array}{c|ccccc}
x & -\infty & & 0 & & +\infty \\ \hline
f'(x) & & - & 0 & + & \\ \hline
f(x) & +\infty & \searrow & 3-\ln(2) & \nearrow & +\infty
\end{array}
$$

### Q4

#### Solution

La fonction est continue et strictement monotone sur chacun des deux intervalles de variation. Elle tend vers $+\infty$ à leurs extrémités infinies. Par le théorème des valeurs intermédiaires, pour $k>3-\ln(2)$, l’équation a exactement une solution strictement négative et une strictement positive. Au niveau du minimum, elle a pour unique solution 0. Sous le minimum, l’ensemble des solutions est vide.

$$\boxed{k>3-\ln(2)}$$

### Q5

#### Solution

L’équation $f(x)=3+\ln(2)$ équivaut à

$$\ln(x^2+1)=2\ln(2)$$

Le membre de droite vaut $\ln(4)$. Par injectivité du logarithme, on obtient $x^2+1=4$, soit $x^2=3$. Les solutions sont donc

$$\boxed{\mathcal S=\{-\sqrt3;\sqrt3\}}$$

## Partie C

### Q1

#### Solution

Sur le graphique de la page 7, les changements de courbure se situent vers les abscisses **$-1$ et $1$**. On les repère aux passages d’un arc tourné vers le bas à un arc tourné vers le haut, puis inversement. Le changement de signe de $1-x^2$ dans l’expression de $f''$ donnée en Q2 confirme ces deux abscisses.

### Q2

#### Solution

On dérive le quotient $f'(x)=\frac{2x}{x^2+1}$. Pour tout réel $x$,

$$f''(x)=\frac{2(x^2+1)-(2x)(2x)}{(x^2+1)^2}$$

$$\boxed{f''(x)=\frac{2(1-x^2)}{(x^2+1)^2}}$$

### Q3

#### Solution

Le dénominateur de $f''(x)$ est strictement positif. Le numérateur $2(1-x^2)$ est positif ou nul exactement pour $x\in[-1;1]$. Il est strictement négatif à l’extérieur. La fonction $f$ est donc convexe sur $[-1;1]$ et tout prolongement de cet intervalle contiendrait un sous-intervalle où $f''<0$.

$$\boxed{[-1;1]}$$

## Bilan

La formule des probabilités totales donne la probabilité de gain d’une partie, puis la loi binomiale décrit les gains sur plusieurs parties. Le modèle discret franchit son seuil d’efficacité à la huitième demi-heure. Le modèle continu le franchit environ 11 minutes plus tôt. Le choix de deux bases du même tétraèdre donne l’aire de $PQR$. Le signe des dérivées première et seconde donne respectivement les variations et la convexité de la fonction logarithmique étudiée.
