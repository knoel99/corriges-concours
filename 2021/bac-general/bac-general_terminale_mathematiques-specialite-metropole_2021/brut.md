# Bac général Terminale — Mathématiques (spécialité) — Métropole 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cc2d73702ae630c3a4c6fe9f9e6bc4a9a1e8deee#diff-2ae14365c73113651fb5425c4c7af673b0ca7151d65960f4124c8cccb674131f) |

## Présentation du sujet

Le sujet du 7 juin 2021 est prévu pour quatre heures, avec calculatrice autorisée dans les conditions indiquées par l’énoncé. Les trois exercices communs portent sur l’étude de la fonction $x\mapsto \mathrm{e}^{2x}/x$ dans un QCM (4 points), les probabilités (5 points) et deux modèles de décongélation (6 points). Le candidat traite aussi un seul exercice au choix, A en géométrie de l’espace ou B sur les équations différentielles et l’étude d’une fonction (5 points). Les deux options sont corrigées ci-dessous.

## Exercice 1 — QCM

### Q1

#### Solution

La règle de dérivation d’un quotient donne, pour $x>0$,

$$f'(x)=\frac{2x\mathrm{e}^{2x}-\mathrm{e}^{2x}}{x^2}.$$

**Réponse c.**

$$\boxed{f'(x)=\frac{\mathrm{e}^{2x}(2x-1)}{x^2}}$$

### Q2

#### Solution

Sur $]0;+\infty[$, le signe de $f'(x)$ est celui de $2x-1$. Ainsi, $f$ est strictement décroissante jusqu’à $\frac12$, puis strictement croissante.

**Réponse c. La fonction $f$ admet un minimum en $\frac12$.**

### Q3

#### Solution

En posant $t=2x$, on obtient

$$f(x)=2\,\frac{\mathrm{e}^t}{t}.$$

Par croissance comparée, $\mathrm{e}^t/t$ tend vers $+\infty$ lorsque $t$ tend vers $+\infty$.

**Réponse a.**

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q4

#### Solution

Le trinôme au numérateur de $f''(x)$ s’écrit

$$2x^2-2x+1=2\left(x-\frac12\right)^2+\frac12.$$

Il est strictement positif. Les autres facteurs de $f''(x)$ sont positifs pour $x>0$.

**Réponse b. La fonction $f$ est convexe sur $]0;+\infty[$.**

## Exercice 2 — Partie I

### Q1

#### Solution

Chaque embranchement a des probabilités de somme 1. On obtient l’arbre pondéré suivant.

```text
Pièce choisie au hasard
├── Pièce défectueuse (0,05)
│   ├── Test positif (0,98)
│   └── Test négatif (0,02)
└── Pièce non défectueuse (0,95)
    ├── Test positif (0,03)
    └── Test négatif (0,97)
```

### Q2

#### Solution

**a.** Le produit des probabilités sur le chemin qui mène à $D\cap T$ donne

$$p(D\cap T)=p(D)\,p_D(T).$$

Le produit de $0{,}05$ par $0{,}98$ vaut $0{,}049$.

$$\boxed{p(D\cap T)=0{,}049}$$

**b.** Les événements $D$ et $\overline D$ forment une partition. D’après la formule des probabilités totales,

$$p(T)=p(D\cap T)+p(\overline D\cap T).$$

$$p(T)=0{,}049+0{,}95\times0{,}03.$$

$$\boxed{p(T)=0{,}0775}$$

### Q3

#### Solution

Par définition de la probabilité conditionnelle,

$$p_T(D)=\frac{p(D\cap T)}{p(T)}.$$

$$p_T(D)=\frac{0{,}049}{0{,}0775}.$$

$$\boxed{p_T(D)\approx 0{,}6323}$$

Cette valeur est inférieure à $0{,}95$. **Le test échoue au critère d’efficacité fixé.**

## Exercice 2 — Partie II

### Q1

#### Solution

Chaque tirage constitue une épreuve de Bernoulli dont le succès est d’obtenir une pièce défectueuse, avec une probabilité de $0{,}05$. Le tirage avec remise rend les 20 épreuves indépendantes et de même loi. Comme $X$ compte les succès,

$$\boxed{X\sim\mathcal{B}(20\,;0{,}05)}$$

### Q2

#### Solution

Soit $B$ l’événement « au moins une pièce défectueuse ». Son contraire correspond à $X=0$, soit un tirage de 20 pièces non défectueuses.

$$p(B)=1-p(\overline B).$$

Par indépendance des tirages,

$$p(B)=1-0{,}95^{20}.$$

Au centième près, on obtient

$$\boxed{p(B)\approx 0{,}64}$$

### Q3

#### Solution

L’espérance d’une loi binomiale s’obtient en multipliant le nombre d’épreuves par la probabilité d’un succès.

$$\mathrm{E}(X)=20\times0{,}05.$$

$$\boxed{\mathrm{E}(X)=1}$$

**Sur un grand nombre d’échantillons de 20 pièces, on s’attend à une pièce défectueuse en moyenne par échantillon.**

## Exercice 3 — I. Premier modèle

### Q1

#### Solution

À vitesse constante, la température $\theta(t)$ est une fonction affine du temps $t$, exprimé en minutes. Les températures aux instants 0 et 10 donnent

$$\theta(t)=-19+\frac{1{,}3-(-19)}{10}\,t.$$

$$\theta(25)=-19+2{,}03\times25.$$

$$\boxed{\theta(25)=31{,}75\,{}^\circ\mathrm{C}}$$

**Ce modèle est inadapté** à la situation. Il prévoit que les gâteaux, réchauffés par l’air ambiant, dépassent la température de la terrasse, qui est de $25\,{}^\circ\mathrm{C}$.

## Exercice 3 — II. Second modèle

### Q1

#### Solution

En isolant $T_{n+1}$ dans la relation donnée, on trouve

$$T_{n+1}=T_n-0{,}06(T_n-25).$$

Après développement, pour tout $n\in\mathbb N$,

$$\boxed{T_{n+1}=0{,}94T_n+1{,}5}$$

### Q2

#### Solution

On applique la relation de récurrence à $T_0$, puis à la valeur exacte de $T_1$.

$$T_1=0{,}94\times(-19)+1{,}5.$$

$$T_1=-16{,}36.$$

$$T_2=0{,}94\times(-16{,}36)+1{,}5.$$

$$T_2=-13{,}8784.$$

Au dixième de degré près,

$$\boxed{T_1\approx -16{,}4\,{}^\circ\mathrm{C}}$$

$$\boxed{T_2\approx -13{,}9\,{}^\circ\mathrm{C}}$$

### Q3

#### Solution

Montrons par récurrence que $T_n<25$ pour tout entier naturel $n$. L’inégalité est vérifiée au rang 0, puisque $T_0$ vaut $-19$.

Supposons $T_n<25$ à un rang $n$. Comme $0{,}94$ est positif, la relation de récurrence donne

$$T_{n+1}<0{,}94\times25+1{,}5.$$

Le membre de droite vaut 25. La propriété est donc héréditaire. Par récurrence, on obtient pour tout $n\in\mathbb N$ l’inégalité demandée.

$$\boxed{T_n\le 25}$$

Ce résultat était prévisible. En se réchauffant à température ambiante fixe, les gâteaux restent au plus à la température de l’air de la terrasse.

### Q4

#### Solution

Pour tout entier naturel $n$,

$$T_{n+1}-T_n=0{,}06(25-T_n).$$

Comme $T_n<25$ d’après la récurrence, l’écart est strictement positif. **La suite $(T_n)$ est strictement croissante.**

### Q5

#### Solution

La suite $(T_n)$ est croissante et majorée par 25. D’après le théorème de convergence des suites monotones, **elle converge**.

### Q6

#### Solution

**a.** En retranchant 25 dans la relation de récurrence, on obtient

$$U_{n+1}=0{,}94T_n+1{,}5-25.$$

$$U_{n+1}=0{,}94(T_n-25).$$

Ainsi, $U_{n+1}=0{,}94U_n$ pour tout entier naturel $n$. **La suite $(U_n)$ est géométrique de raison $0{,}94$.** Son premier terme est donné par $U_0=T_0-25$.

$$\boxed{U_0=-44}$$

**b.** Le terme général est

$$U_n=-44\times0{,}94^n.$$

En ajoutant 25, on obtient, pour tout entier naturel $n$,

$$\boxed{T_n=-44\times0{,}94^n+25}$$

**c.** Puisque $0{,}94$ appartient à $]0;1[$, la puissance $0{,}94^n$ tend vers 0.

$$\boxed{\lim_{n\to+\infty}T_n=25}$$

**Les gâteaux se rapprochent de la température ambiante de $25\,{}^\circ\mathrm{C}$.**

### Q7

#### Solution

**a.** Après 30 minutes, le modèle donne

$$T_{30}=25-44\times0{,}94^{30}.$$

$$T_{30}\approx 18{,}12\,{}^\circ\mathrm{C}.$$

À l’entier le plus proche, la température est de **$18\,{}^\circ\mathrm{C}$**.

**b.** La formule du terme général donne

$$T_{17}\approx 9{,}63\,{}^\circ\mathrm{C}.$$

$$T_{18}\approx 10{,}55\,{}^\circ\mathrm{C}.$$

La suite étant croissante, la première minute entière où la température atteint ou dépasse $10\,{}^\circ\mathrm{C}$ est la 18e. Si l’on suppose que la température augmente de façon continue entre les relevés, **le seuil se situe entre 17 et 18 minutes après la sortie du congélateur.**

**c.** Le programme complété est le suivant.

```python
def seuil():
    n = 0
    T = -19
    while T < 10:
        T = 0.94 * T + 1.5
        n = n + 1
    return n
```

À chaque test de la condition, $T$ contient $T_n$. La boucle parcourt les rangs dans l’ordre et s’arrête dès que $T_n\ge 10$. **La fonction renvoie 18.**

## Exercice A — Géométrie de l’espace

### Q1

#### Solution

La droite $d$ passe par $O$ et a pour vecteur directeur $\vec u$ de coordonnées $(1;1;0)$. Une représentation paramétrique de $d$, avec $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=t\\
y=t\\
z=0
\end{cases}}
$$

### Q2

#### Solution

**a.** Les coordonnées de $\overrightarrow{AM}$ sont $(t-1;t-3;-2)$. Le repère étant orthonormé,

$$AM^2=(t-1)^2+(t-3)^2+(-2)^2.$$

Après développement,

$$\boxed{AM^2=2t^2-8t+14}$$

**b.** La forme canonique donne

$$AM^2=2(t-2)^2+6.$$

Le carré est minimal uniquement pour $t=2$. La distance $AM$ est donc minimale au **point $M_0(2;2;0)$**.

### Q3

#### Solution

Le vecteur $\overrightarrow{AM_0}$ a pour coordonnées $(1;-1;-2)$. La somme des produits de ses coordonnées par celles de $\vec u$ vaut $1-1+0$.

$$\overrightarrow{AM_0}\cdot\vec u=0.$$

**Les droites $(AM_0)$ et $d$ sont orthogonales.**

### Q4

#### Solution

D’après la question précédente, $d$ est orthogonale à $(AM_0)$.

Le vecteur $\overrightarrow{AA'}$ de coordonnées $(0;0;-2)$ a un produit scalaire nul avec $\vec u$. La droite $d$ est donc aussi orthogonale à $(AA')$.

Les droites $(AM_0)$ et $(AA')$ sont sécantes, donc $d$ est orthogonale au plan qu’elles déterminent. Elle le coupe en $M_0$.

Comme $O$ appartient à $d$, le point $M_0$ est le projeté orthogonal de $O$ sur ce plan.

Pour tout point $P$ du plan distinct de $M_0$, le théorème de Pythagore dans le triangle $OM_0P$ donne

$$OP^2=OM_0^2+M_0P^2.$$

Comme $M_0P^2>0$, on a $OP>OM_0$. **Le point $M_0$ est donc le point du plan le plus proche de $O$.**

### Q5

#### Solution

Prenons pour base le triangle $AA'M_0$. Il est rectangle en $A'$. En effet, $(AA')$ est orthogonale au plan d’équation $z=0$, qui contient $(A'M_0)$.

Les côtés de l’angle droit mesurent 2 et $\sqrt{2}$ unités de longueur, d’après leurs coordonnées.

$$\mathcal B=\frac{AA'\times A'M_0}{2}.$$

$$\mathcal B=\sqrt{2}.$$

La hauteur correspondante est $OM_0$, qui vaut $2\sqrt{2}$, d’après la projection obtenue à la question 4 et les coordonnées de $M_0$.

$$V=\frac13\,\mathcal B\times OM_0.$$

$$V=\frac13\times\sqrt{2}\times 2\sqrt{2}.$$

$$\boxed{V=\frac43\ \text{unités de volume}}$$

## Exercice B — Équations différentielles

### Q1

#### Solution

La règle de dérivation d’un produit donne, pour tout réel $x$,

$$u'(x)=2x\mathrm{e}^x+x^2\mathrm{e}^x.$$

$$u'(x)=u(x)+2x\mathrm{e}^x.$$

**La fonction $u$ est une solution particulière de $(E)$ sur $\mathbb R$.**

### Q2

#### Solution

**a.** Supposons que $f$ soit solution de $(E)$. La dérivée de $g=f-u$ satisfait

$$g'(x)=\bigl(f(x)+2x\mathrm{e}^x\bigr)-\bigl(u(x)+2x\mathrm{e}^x\bigr).$$

Les termes en $2x\mathrm{e}^x$ s’annulent. Il reste $f(x)-u(x)$, soit $g(x)$. **La fonction $g$ est solution de $y'=y$.**

**b.** Les solutions de $y'=y$ sur $\mathbb R$ sont les multiples réels de la fonction exponentielle.

Par la réciproque admise, les solutions de $(E)$ sont exactement les fonctions obtenues en ajoutant $u$ à ces multiples. Pour $C$ réel,

$$\boxed{f(x)=(x^2+C)\mathrm{e}^x}$$

### Q3

#### Solution

**a.** On factorise la dérivée obtenue à la question 1.

$$u'(x)=x(x+2)\mathrm{e}^x.$$

L’exponentielle étant strictement positive, $u'(x)$ a le signe du produit $x(x+2)$.

**La dérivée est strictement positive sur $]-\infty;-2[$ et $]0;+\infty[$, et strictement négative sur $]-2;0[$. Elle s’annule en $-2$ et en $0$.**

**b.** On obtient le tableau de variations suivant.

$$
\begin{array}{c|ccccccc}
x & -\infty & & -2 & & 0 & & +\infty \\
\hline
u'(x) & & + & 0 & - & 0 & + & \\
\hline
u(x) & & \nearrow & 4\mathrm{e}^{-2} & \searrow & 0 & \nearrow &
\end{array}
$$

**c.** En dérivant la forme factorisée de $u'$,

$$u''(x)=(x^2+4x+2)\mathrm{e}^x.$$

$$x^2+4x+2=(x+2)^2-2.$$

Comme $\mathrm{e}^x>0$, la condition $u''(x)\le 0$ revient à $(x+2)^2\le 2$. **Le plus grand intervalle où $u$ est concave est**

$$\boxed{[-2-\sqrt{2}\,;-2+\sqrt{2}]}$$

À l’extérieur de cet intervalle, $u''$ est strictement positive.

## Bilan

Les calculs de probabilité mobilisent deux usages du complément. Dans l’arbre, il permet de compléter chaque embranchement. Dans la loi binomiale, il ramène le calcul de la probabilité d’au moins un succès à celle de zéro succès. L’écart à la température ambiante transforme la récurrence affine en suite géométrique. En géométrie, la projection fournit une hauteur de la pyramide, et dans l’équation différentielle, la soustraction d’une solution connue ramène à l’équation homogène.
