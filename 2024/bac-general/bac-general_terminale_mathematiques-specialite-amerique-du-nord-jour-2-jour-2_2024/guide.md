# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/89aae1febbb3d0b8cce79f560c4adf3255a828c4#diff-6c880060c900551b4280c5d8af27fbc77c4e806d2d7cfbbcb1bad7d471522754) |

## Présentation du sujet

Les quatre exercices indépendants abordent les probabilités (5 points), la géométrie dans l’espace (5 points), l’étude d’une suite récurrente avec Python (6 points), puis le calcul d’aire et les tangentes pour une fonction logarithme (4 points).

En quatre heures, les coordonnées du pavé et les premiers calculs de l’exercice 4 donnent des points d’entrée rapides. Prévoir davantage de temps pour la récurrence et pour relire les arrondis, les bornes de l’intégrale et les conditions de projection orthogonale.

## Exercice 1 — Partie A

Dans un arbre pondéré, le poids d’une branche après un premier choix est une probabilité conditionnelle. Ainsi, $p_N(R)$ désigne la probabilité de $R$ parmi les véhicules qui vérifient $N$.

### Q1

> [!INDICATION]
> Séparer d’abord les véhicules neufs et ceux d’occasion. Pour chaque type de véhicule, repérer le pourcentage de véhicules hybrides rechargeables qui lui est propre.

#### Solution

On divise les pourcentages par $100$. Les poids issus d’un même nœud se complètent à $1$. « non N » et « non R » désignent $\overline{N}$ et $\overline{R}$.

```text
Véhicule
├── 0,2286 → N
│   ├── 0,0808 → R
│   └── 0,9192 → non R
└── 0,7714 → non N
    ├── 0,0127 → R
    └── 0,9873 → non R
```

### Q2

> [!INDICATION]
> Repérer le chemin où les deux propriétés du véhicule sont satisfaites, puis appliquer la règle du produit des poids.

#### Solution

Le chemin emprunte la branche $N$, puis la branche $R$. La définition d’une probabilité conditionnelle donne

$$
\begin{aligned}
p(N\cap R) &= p(N)\,p_N(R) \\
           &= 0{,}2286\times 0{,}0808 \\
           &= 0{,}01847088
\end{aligned}
$$

$$
\boxed{p(N\cap R)\approx 0{,}0185}
$$

### Q3

> [!INDICATION]
> Repérer tous les chemins qui aboutissent à un véhicule hybride rechargeable. Utiliser la formule des probabilités totales.

#### Solution

Dans l’événement $R$, le véhicule est soit neuf, soit d’occasion. Le chemin qui passe par $\overline{N}$ donne

$$
\begin{aligned}
p(\overline{N}\cap R) &= p(\overline{N})\,p_{\overline{N}}(R)\\
                      &= 0{,}7714\times 0{,}0127\\
                      &= 0{,}00979678
\end{aligned}
$$

On additionne les deux probabilités.

$$
\begin{aligned}
p(R) &= p(N\cap R)+p(\overline{N}\cap R)\\
     &= 0{,}01847088+0{,}00979678\\
     &= 0{,}02826766
\end{aligned}
$$

$$
\boxed{p(R)\approx 0{,}0283}
$$

### Q4

> [!INDICATION]
> Dans « neuf sachant qu’il est hybride rechargeable », identifier le groupe de véhicules sur lequel porte le calcul. Ce groupe donne le dénominateur de la probabilité conditionnelle.

#### Solution

On raisonne au sein des véhicules hybrides rechargeables. Le dénominateur est donc $p(R)$, qui est strictement positif.

$$
\begin{aligned}
p_R(N) &= \frac{p(N\cap R)}{p(R)}\\
       &= \frac{0{,}01847088}{0{,}02826766}
\end{aligned}
$$

$$
\boxed{p_R(N)\approx 0{,}6534}
$$

> [!PIEGE]
> L’arbre donne $p_N(R)$. Ici, le conditionnement porte sur $R$. Arrondir le quotient seulement après l’avoir calculé avec les valeurs exactes.

## Exercice 1 — Partie B

La loi binomiale modélise le nombre de succès lors d’épreuves de Bernoulli indépendantes et de même probabilité de succès.

### Q1

> [!INDICATION]
> Identifier le nombre d’épreuves et le succès compté par $X$. Repérer la valeur admise pour la probabilité de ce succès.

#### Solution

Les $500$ tirages avec remise sont indépendants. Pour chacun, le succès « le véhicule est neuf » a la probabilité $0{,}65$ admise par l’énoncé. Ainsi,

$$
\boxed{X\sim\mathcal B(500\,;0{,}65)}
$$

### Q2

> [!INDICATION]
> Dans la formule binomiale, déterminer le nombre de succès et le nombre d’échecs. Le coefficient binomial compte les choix des positions des succès.

#### Solution

Il y a $325$ succès et $175$ échecs. Par indépendance, chaque ordre a la probabilité $0{,}65^{325}0{,}35^{175}$. On compte les façons de placer les $325$ succès parmi $500$ tirages.

$$
p(X=325)=\binom{500}{325}0{,}65^{325}0{,}35^{175}
$$

**La probabilité que le tirage compte exactement $325$ véhicules neufs vaut environ $0{,}0374$.**

### Q3

> [!INDICATION]
> Énumérer les valeurs de $X$ comprises dans « au moins 325 ». Repérer en particulier si la borne est incluse.

> [!INDICATION]
> Pour utiliser une probabilité cumulée à la calculatrice, écrire l’événement contraire avec la dernière valeur entière située sous le seuil.

#### Solution

L’événement demandé contient les valeurs entières de $325$ à $500$. Son contraire contient les valeurs de $0$ à $324$. Ainsi,

$$
\begin{aligned}
p(X\ge 325)&=1-p(X\le 324)\\
           &=1-\sum_{k=0}^{324}\binom{500}{k}0{,}65^k0{,}35^{500-k}
\end{aligned}
$$

$$
\boxed{p(X\ge 325)\approx 0{,}5206}
$$

Dans ce modèle, un tirage de 500 véhicules hybrides rechargeables a donc environ **52,06 % de chances de contenir au moins 325 véhicules neufs**.

## Exercice 1 — Partie C

### Q1

> [!INDICATION]
> Pour un seul tirage, calculer la probabilité d’obtenir un véhicule d’occasion. Utiliser ensuite l’indépendance des tirages.

#### Solution

À chaque tirage, la probabilité de choisir un véhicule d’occasion est $1-0{,}65$. Par indépendance, la probabilité que les $n$ véhicules soient d’occasion est

$$
\boxed{p_n=0{,}35^n}
$$

### Q2

> [!INDICATION]
> Exprimer « au moins un véhicule est neuf » à partir de l’événement traité à Q1.

> [!INDICATION]
> Isoler la puissance, puis prendre le logarithme. Déterminer le signe du coefficient par lequel il faudra diviser.

#### Solution

« Au moins un véhicule est neuf » et « tous les véhicules sont d’occasion » sont des événements contraires. D’où

$$
q_n=1-0{,}35^n
$$

L’inégalité demandée équivaut à

$$
0{,}35^n\le 0{,}0001
$$

Les deux membres sont strictement positifs. La fonction $\ln$ est strictement croissante et transforme la puissance en produit. On obtient l’inégalité équivalente

$$
n\ln(0{,}35)\le \ln(0{,}0001)
$$

Comme $0{,}35$ est inférieur à $1$, son logarithme est négatif. Diviser par ce logarithme inverse le sens de l’inégalité.

$$
n\ge\frac{\ln(0{,}0001)}{\ln(0{,}35)}
$$

Le quotient est compris entre $8$ et $9$ (environ $8{,}7732$). **Le plus petit entier qui convient est donc $9$.**

> [!METHODE]
> Comparer au seuil avant d’arrondir les probabilités. Une valeur arrondie au seuil peut correspondre à une probabilité qui lui est inférieure.

## Exercice 2

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. Un vecteur non nul est normal à un plan s’il est orthogonal à deux vecteurs non colinéaires du plan.

### Q1

> [!INDICATION]
> Utiliser les trois arêtes issues de $A$ pour lire les déplacements dans les directions du repère. Pour le milieu d’un segment, faire la moyenne des coordonnées de ses extrémités.

#### Solution

**On obtient $F(3\,;0\,;1)$, $H(0\,;1\,;1)$ et $M(\frac32\,;1\,;0)$.**

> [!METHODE]
> L’arête $AB$ représente trois unités sur le premier axe, car $\overrightarrow{AB}=3\overrightarrow{AI}$. Pour lire $M$, on part de $D(0\,;1\,;0)$ et de $C(3\,;1\,;0)$. Seule la première coordonnée varie entre ces deux points.

### Q2.a

> [!INDICATION]
> Former deux vecteurs du plan à partir du point $H$. Comparer leurs coordonnées pour justifier qu’ils donnent deux directions distinctes, puis calculer leurs produits scalaires avec $\vec n$.

#### Solution

On soustrait les coordonnées de $H$ à celles de $M$, puis à celles de $F$.

$$
\overrightarrow{HM}=\begin{pmatrix}\frac32\\0\\-1\end{pmatrix}
$$

$$
\overrightarrow{HF}=\begin{pmatrix}3\\-1\\0\end{pmatrix}
$$

Les deux vecteurs sont non nuls et seul $\overrightarrow{HM}$ a une troisième coordonnée non nulle. Ils sont donc non colinéaires. Les produits scalaires donnent

$$
\begin{aligned}
\vec n\cdot\overrightarrow{HM}
   &=2\times\frac32+6\times 0+3\times(-1)\\
   &=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{HF}
   &=2\times 3+6\times(-1)+3\times 0\\
   &=0
\end{aligned}
$$

Ainsi, **$\vec n$ est normal au plan $(HMF)$**.

### Q2.b

> [!INDICATION]
> Les coordonnées du vecteur normal donnent les coefficients de $x$, $y$ et $z$. Il reste un terme constant que l’on obtient à l’aide d’un point du plan.

#### Solution

Avec le vecteur normal de Q2.a, une équation cartésienne du plan est de la forme

$$
2x+6y+3z+d=0
$$

Comme $H(0\,;1\,;1)$ appartient au plan, ses coordonnées vérifient l’équation.

$$
2\times 0+6\times 1+3\times 1+d=0
$$

On trouve $d=-9$. Une équation de $(HMF)$ est donc

$$
\boxed{2x+6y+3z-9=0}
$$

### Q2.c

> [!INDICATION]
> Extraire un vecteur normal de l’équation de $\mathcal P$. Tester la proportionnalité entre les trois coordonnées des deux vecteurs normaux.

#### Solution

Les coefficients de $x$, $y$ et $z$ dans l’équation de $\mathcal P$ donnent le vecteur normal

$$
\vec m=\begin{pmatrix}5\\15\\-3\end{pmatrix}
$$

Si $\vec m$ était un multiple de $\vec n$, le rapport des abscisses imposerait le coefficient $\frac52$. Cela donnerait une troisième coordonnée de $\frac{15}{2}$. Celle de $\vec m$ vaut $-3$. Les vecteurs normaux sont non colinéaires, donc **les plans sont sécants**.

### Q3

> [!INDICATION]
> Choisir $D$ comme point de départ. Pour un point quelconque de la droite, exprimer le déplacement depuis $D$ comme un multiple de $\overrightarrow{DG}$.

#### Solution

Les coordonnées de $D$ et de $G$ sont $(0\,;1\,;0)$ et $(3\,;1\,;1)$. On en déduit

$$
\overrightarrow{DG}=\begin{pmatrix}3\\0\\1\end{pmatrix}
$$

Un point $S$ appartient à $(DG)$ si et seulement si $\overrightarrow{DS}=t\overrightarrow{DG}$ pour un réel $t$. L’égalité des coordonnées donne

$$
\boxed{\begin{cases}
x=3t\\
y=1\\
z=t
\end{cases}}
$$

Le paramètre $t$ parcourt $\mathbb R$.

### Q4

> [!INDICATION]
> Un point d’intersection doit vérifier à la fois la représentation de la droite et l’équation du plan. Remplacer les trois variables du plan par leurs expressions en fonction du paramètre.

#### Solution

On injecte les coordonnées $(3t\,;1\,;t)$ d’un point de la droite dans l’équation du plan.

$$
\begin{aligned}
2(3t)+6\times 1+3t-9&=0\\
9t&=3
\end{aligned}
$$

Cette équation a pour unique solution $t=\frac13$. En remplaçant dans les coordonnées du point de la droite, on trouve **$N(1\,;1\,;\frac13)$**.

### Q5

> [!INDICATION]
> Vérifier si $R$ appartient au plan en remplaçant les coordonnées dans son équation.

> [!INDICATION]
> Pour la condition d’orthogonalité, comparer la direction de $\overrightarrow{GR}$ à celle du vecteur normal du plan.

#### Solution

Le point $R$ vérifie l’équation du plan puisque

$$
2\times 3+6\times\frac14+3\times\frac12-9=0
$$

Il faut encore établir si la droite $(GR)$ est perpendiculaire au plan. On a

$$
\overrightarrow{GR}=\begin{pmatrix}0\\-\frac34\\-\frac12\end{pmatrix}
$$

Comme la première coordonnée de $\vec n$ vaut $2$, seul son multiple nul a une première coordonnée nulle. Le vecteur $\overrightarrow{GR}$ est non nul et a une première coordonnée nulle. Il est donc non colinéaire à $\vec n$ et **le projeté orthogonal de $G$ sur $(HMF)$ est distinct de $R$**.

> [!METHODE]
> Un projeté orthogonal sur un plan doit appartenir au plan. Si le point de départ appartient déjà au plan, il est son propre projeté. Sinon, le vecteur qui le joint à son projeté doit être normal au plan.

## Exercice 3

La croissance de $g$ sert à transmettre les inégalités au rang suivant. Le logarithme permet ensuite de calculer les termes à partir de leurs écarts à $1$.

### Q1

> [!INDICATION]
> Dériver le polynôme et factoriser sa dérivée pour lire son signe sur l’intervalle.

#### Solution

Sur $[0\,;1]$, on calcule

$$
\begin{aligned}
g'(x)&=2-2x\\
     &=2(1-x)
\end{aligned}
$$

La dérivée s’annule en $1$ et est strictement positive sur $]0\,;1[$. Ce signe sur l’intérieur de l’intervalle montre que **$g$ est strictement croissante sur $[0\,;1]$**. L’évaluation aux bornes donne

$$
\begin{aligned}
g(0)&=0\\
g(1)&=1
\end{aligned}
$$

### Q2

> [!INDICATION]
> Appliquer $g$ à la valeur initiale, puis appliquer $g$ au terme que l’on vient de calculer.

#### Solution

$$
\begin{aligned}
u_1&=g\left(\frac12\right)\\
   &=2\times\frac12-\frac14
\end{aligned}
$$

$$
\boxed{u_1=\frac34}
$$

$$
\begin{aligned}
u_2&=g\left(\frac34\right)\\
   &=\frac32-\frac{9}{16}
\end{aligned}
$$

$$
\boxed{u_2=\frac{15}{16}}
$$

### Q3

> [!INDICATION]
> Au rang initial, comparer $u_0$ et $u_1$ entre eux et aux deux bornes. Écrire l’ensemble de ces inégalités dans l’hypothèse de récurrence.

> [!INDICATION]
> Appliquer la fonction croissante $g$ aux termes comparés, y compris aux bornes. Reconnaître les deux nouveaux termes grâce à la définition de la suite.

#### Solution

Au rang $0$, $u_0=\frac12$ et $u_1=\frac34$ appartiennent à $]0\,;1[$ et $u_0<u_1$. La propriété demandée est donc vraie à ce rang.

Supposons la propriété vraie au rang $n$. La stricte croissance de $g$ conserve l’ordre de $0$, $u_n$, $u_{n+1}$ et $1$. Avec $g(0)=0$ et $g(1)=1$, on obtient

$$
\begin{aligned}
0&<g(u_n)\\
g(u_n)&<g(u_{n+1})\\
g(u_{n+1})&<1
\end{aligned}
$$

En remplaçant $g(u_n)$ par $u_{n+1}$ et $g(u_{n+1})$ par $u_{n+2}$, on obtient la propriété au rang $n+1$. Par récurrence, **elle est vraie pour tout entier naturel $n$**.

### Q4

> [!INDICATION]
> Dans les inégalités de Q3, repérer le sens de variation de la suite et un majorant. Appliquer le théorème de convergence monotone.

#### Solution

Les inégalités $u_n<u_{n+1}$ et $u_n<1$ donnent une suite croissante et majorée par $1$. Par le théorème de convergence des suites monotones, **$(u_n)$ converge**.

### Q5

> [!INDICATION]
> Passer à la limite dans la relation de récurrence en utilisant la continuité de $g$.

> [!INDICATION]
> Résoudre l’équation obtenue et vérifier quelles solutions sont compatibles avec les bornes de la suite.

#### Solution

La suite croît à partir de $\frac12$ et est majorée par $1$, donc $\ell\in[\frac12\,;1]$. Par continuité de $g$, la suite des images $g(u_n)$ tend vers $g(\ell)$. Elle est aussi égale à la suite décalée $(u_{n+1})$, qui tend vers $\ell$. D’où

$$
\ell=g(\ell)
$$

En remplaçant $g$ par son expression et en factorisant, on obtient

$$
\ell(1-\ell)=0
$$

L’équation a pour solutions $0$ et $1$. Seul $1$ appartient à $[\frac12\,;1]$.

$$
\boxed{\ell=1}
$$

> [!METHODE]
> L’équation du point fixe s’obtient après avoir établi la convergence et vérifié la continuité. L’encadrement aide ensuite à choisir parmi les solutions.

### Q6

> [!INDICATION]
> Développer $1-u_{n+1}$ à l’aide de la relation de récurrence et repérer une identité remarquable.

> [!INDICATION]
> Appliquer le logarithme à l’expression factorisée. Contrôler son domaine de définition à l’aide de Q3.

#### Solution

Q3 assure que $1-u_n>0$ à tout rang. La relation de récurrence donne

$$
\begin{aligned}
1-u_{n+1} &= 1-2u_n+u_n^2\\
          &= (1-u_n)^2
\end{aligned}
$$

Comme $\ln(b^2)=2\ln(b)$ pour $b>0$, on obtient

$$
\begin{aligned}
v_{n+1} &= \ln\bigl((1-u_n)^2\bigr)\\
        &= 2v_n
\end{aligned}
$$

Le premier terme se déduit de $u_0=\frac12$.

$$
\begin{aligned}
v_0&=\ln\left(1-\frac12\right)\\
   &=-\ln 2
\end{aligned}
$$

**La suite $(v_n)$ est géométrique de raison $2$ et de premier terme $-\ln 2$.**

### Q7

> [!INDICATION]
> Utiliser la formule du terme général d’une suite géométrique indexée à partir de zéro.

#### Solution

Le terme général s’écrit $v_n=v_0\,2^n$, puisque l’on multiplie $n$ fois par $2$ à partir de $v_0$. Avec Q6, on obtient

$$
\boxed{v_n=-2^n\ln(2)}
$$

### Q8

> [!INDICATION]
> Utiliser la fonction réciproque de $\ln$ pour isoler $1-u_n$. Étudier ensuite la limite de son exposant.

#### Solution

On applique l’exponentielle à la relation qui définit $v_n$.

$$
\begin{aligned}
1-u_n&=\exp(v_n)\\
     &=\exp\bigl(-2^n\ln(2)\bigr)\\
     &=2^{-2^n}
\end{aligned}
$$

$$
\boxed{u_n=1-2^{-2^n}}
$$

Puisque $2^n\to+\infty$ et $\ln(2)>0$, on a $v_n\to-\infty$. L’exponentielle tend vers $0$ en $-\infty$, donc $1-u_n\to 0$. On retrouve **$\lim_{n\to+\infty}u_n=1$**.

### Q9

> [!INDICATION]
> Conserver le lien entre la variable de rang et celle qui contient le terme de la suite. Chaque passage dans la boucle doit effectuer exactement une application de $g$.

#### Solution

À chaque test de la boucle, « u » contient $u_n$. Un tour avance « n » d’un rang et remplace « u » par son image par $g$.

```python
def seuil():
    n = 0
    u = 0.5
    while u < 0.95:
        n = n + 1
        u = 2 * u - u**2
    return n
```

Les valeurs exactes permettent de contrôler l’arrêt.

$$
\begin{aligned}
u_2&=\frac{15}{16}\\
u_3&=\frac{255}{256}
\end{aligned}
$$

Comme la suite est croissante et que $u_2<0{,}95$, les termes jusqu’au rang $2$ restent sous le seuil. Le terme $u_3$ le dépasse. **Le script renvoie $3$.**

> [!PIEGE]
> La condition fournie arrête la boucle dès qu’un terme atteint ou dépasse $0{,}95$. La comparaison exacte de $u_3$ au seuil établit ici le dépassement strict demandé.

## Exercice 4

Le signe du logarithme permet de calculer l’aire sous la courbe. La dérivée donne la pente de la tangente.

### Q1

> [!INDICATION]
> Écrire l’équation satisfaite par l’abscisse d’un point de la courbe dont l’ordonnée est nulle. Utiliser une valeur connue du logarithme.

#### Solution

Sur l’axe des abscisses, l’ordonnée est nulle. Comme $a>0$, il faut résoudre $\ln(x)=0$. Le logarithme, strictement croissant, s’annule en $1$. **L’unique abscisse d’intersection est donc $1$.**

### Q2

> [!INDICATION]
> Dériver l’expression proposée en appliquant la règle du produit au terme $x\ln(x)$.

#### Solution

On applique la règle du produit aux facteurs dérivables $x$ et $\ln(x)$.

$$
\begin{aligned}
\bigl(x\ln(x)\bigr)'&=1\times\ln(x)+x\times\frac1x\\
                    &=\ln(x)+1
\end{aligned}
$$

La dérivée du terme $-x$ compense le $+1$. On obtient

$$
\begin{aligned}
F'(x)&=a\bigl(\ln(x)+1-1\bigr)\\
     &=a\ln(x)
\end{aligned}
$$

**Cette égalité vérifie que $F$ est une primitive de $f$ sur $]0\,;+\infty[$.**

### Q3

> [!INDICATION]
> Identifier les bornes du domaine en abscisse, puis vérifier le signe de $f$ entre ces bornes.

> [!INDICATION]
> Utiliser la primitive vérifiée à Q2. Évaluer séparément sa valeur à la borne gauche.

#### Solution

La courbe, l’axe des abscisses et la verticale d’abscisse $x_0$ délimitent le domaine grisé. La courbe coupe l’axe en $1$ et $f$ est positive ou nulle sur $[1\,;x_0]$, puisque $a>0$ et $\ln(x)\ge 0$ sur cet intervalle. Son intégrale donne donc l’aire.

$$
\begin{aligned}
\mathcal A &= \int_1^{x_0} f(x)\,\mathrm{d}x\\
           &= F(x_0)-F(1)
\end{aligned}
$$

Comme $\ln(1)=0$, la valeur $F(1)$ vaut $-a$. On obtient, en unités d’aire,

$$
\boxed{\mathcal A=a\bigl(x_0\ln(x_0)-x_0+1\bigr)}
$$

### Q4

> [!INDICATION]
> Calculer la pente de la tangente en $M$. Quelle valeur de $x$ permet d’obtenir son intersection avec l’axe des ordonnées ?

> [!INDICATION]
> Le projeté de $M$ sur l’axe des ordonnées est à la même hauteur que $M$. Comparer les ordonnées de $A$ et de $B$.

#### Solution

La tangente en $M(x_0\,;f(x_0))$ a pour coefficient directeur $f'(x_0)$, d’où son équation

$$
y=f(x_0)+f'(x_0)(x-x_0)
$$

Ici, $f(x_0)=a\ln(x_0)$ et $f'(x_0)=\frac{a}{x_0}$. On prend $x=0$ dans l’équation pour obtenir l’ordonnée de $A$.

$$
\begin{aligned}
y_A&=a\ln(x_0)+\frac{a}{x_0}(0-x_0)\\
   &=a\ln(x_0)-a
\end{aligned}
$$

Le projeté orthogonal $B$ sur l’axe des ordonnées s’obtient par un déplacement horizontal et conserve l’ordonnée de $M$.

$$
y_B=a\ln(x_0)
$$

Puisque les deux points sont sur l’axe des ordonnées, on calcule leur distance par la valeur absolue de l’écart vertical.

$$
\begin{aligned}
AB&=|y_B-y_A|\\
  &=|a|
\end{aligned}
$$

Comme $a>0$, **la longueur $AB$ est égale à $a$, indépendamment de $x_0$.**

> [!METHODE]
> Le passage de $M$ à $A$ le long de la tangente correspond à une variation horizontale de $-x_0$. La variation verticale vaut $-x_0 f'(x_0)$. Ici, le produit de l’abscisse par la pente vaut toujours $a$.

## Bilan

- **Probabilités.** Multiplier les poids le long d’un chemin et additionner les probabilités des chemins disjoints. Revoir les compléments, utiles pour les probabilités cumulées et les recherches de seuil.
- **Géométrie.** Une équation de plan se déduit d’un vecteur normal et d’un point. Pour couper ce plan par une droite, y injecter les coordonnées paramétrées. Pour une projection orthogonale, combiner appartenance et perpendicularité.
- **Suites.** La croissance de la fonction d’itération transmet les inégalités de la récurrence. Le logarithme transforme ici une mise au carré en multiplication par $2$.
- **Analyse.** Vérifier le signe avant d’intégrer pour calculer une aire. Dans une équation de tangente, imposer l’abscisse du point recherché.
