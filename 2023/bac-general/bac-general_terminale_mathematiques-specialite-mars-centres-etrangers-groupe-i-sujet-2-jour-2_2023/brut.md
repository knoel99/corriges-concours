# Bac général Terminale — Mathématiques (spécialité) (mars) — Centres étrangers groupe I sujet 2, jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/367b8ed545243b50d05fed48ffcd64cda125c991#diff-ff04db1449ffacae39ef24c7e285c39c1356c11bc13825e45ecc7bb313a5ab56) |

## Présentation du sujet

L’épreuve dure 4 heures et autorise la calculatrice dans les conditions précisées par le sujet. Les quatre exercices portent sur un QCM de calcul et de lecture (5 points), une suite définie par itération d’une fonction logarithmique (6 points), une maquette étudiée en géométrie dans l’espace (6 points) et un jeu télévisé modélisé par les probabilités (3 points).

## Exercice 1 — QCM (5 points)

### Q1

#### Solution

Pour $F(x)=(x-1)\mathrm e^x$, la règle de dérivation d’un produit donne

$$
\begin{aligned}
F'(x)&=\mathrm e^x+(x-1)\mathrm e^x\\
&=x\mathrm e^x
\end{aligned}
$$

On retrouve $f(x)$ sur $\mathbb R$. **Réponse B.**

### Q2

#### Solution

Sur la courbe du sujet, en $x=4$ puis en $x=6$, l’ordonnée est positive et la pente est négative. Cela écarte A et B respectivement. Avant le maximum, la courbe présente une portion croissante et concave autour de $x=2$. Les signes de $f'$ et de $f''$ s’y opposent, ce qui écarte C.

À droite de $P$, la portion représentée est au-dessus de l’axe des abscisses et convexe. Il reste une seule proposition. **Réponse D.**

### Q3

#### Solution

La définition de $g$ donne

$$a=g(t)(b+\mathrm e^{-t})$$

Avec $g(0)=2$, on obtient

$$a=2(b+1)$$

Lorsque $t$ tend vers $+\infty$, les facteurs tendent respectivement vers $3$ et $b$. Le passage à la limite donne

$$a=3b$$

En identifiant les deux expressions de $a$, on trouve $b=2$, puis $a=6$. Pour ces valeurs, le dénominateur reste strictement positif et les données sont vérifiées. **Réponse D.**

### Q4

#### Solution

On note $A$ et $B$ les choix des urnes correspondantes et $V$ l’obtention d’une boule verte. La formule des probabilités totales donne

$$
\begin{aligned}
\mathbb P(V)&=\frac12\times\frac24+\frac12\times\frac34\\
&=\frac58
\end{aligned}
$$

Le chemin passant par $B$ puis par $V$ a pour probabilité

$$\mathbb P(B\cap V)=\frac12\times\frac34$$

On en déduit

$$
\begin{aligned}
\mathbb P(B\mid V)&=\frac{\mathbb P(B\cap V)}{\mathbb P(V)}\\
&=\frac{3/8}{5/8}\\
&=\frac35
\end{aligned}
$$

**Réponse C.**

### Q5

#### Solution

**Réponse b.** Le script correspondant est

```python
def somme_b():
    S = 0
    for k in range(100):
        S = S + 1 / (k + 1)
    return S
```

La boucle parcourt les entiers de $0$ à $99$. Elle ajoute donc à l’accumulateur, initialement nul, les termes de dénominateurs $1$ à $100$.

## Exercice 2 (6 points) — Partie A · Étude d’une fonction auxiliaire

### Q1

#### Solution

Quand $x$ tend par valeurs supérieures vers $-\frac32$, l’argument $2x+3$ reste positif et tend vers zéro. Son logarithme tend vers $-\infty$. Comme $-1-x$ tend vers $\frac12$, on obtient

$$\boxed{\lim_{x\to(-3/2)^+}g(x)=-\infty}$$

### Q2

#### Solution

Sur $]-\frac32\,;\,+\infty[$, on a

$$
\begin{aligned}
g'(x)&=\frac{2}{2x+3}-1\\
&=\frac{-2x-1}{2x+3}
\end{aligned}
$$

Le dénominateur est strictement positif. Le numérateur s’annule en $-\frac12$, est positif à gauche et négatif à droite. Ainsi, $g$ est **strictement croissante sur $]-\frac32\,;\,-\frac12]$ et strictement décroissante sur $[-\frac12\,;\,+\infty[$**. Sa valeur maximale est $\ln 2-\frac12$.

### Q3

#### Solution

**a.** La fonction $g$ est continue sur $[-\frac12\,;\,+\infty[$ comme somme de fonctions continues. Sa valeur en $-\frac12$ est $\ln 2-\frac12$, strictement positive (environ $0{,}1931$).

Sa limite admise en $+\infty$ est $-\infty$. On peut donc choisir un réel $b>-\frac12$ tel que $g(b)<0$. Le théorème des valeurs intermédiaires appliqué sur $[-\frac12\,;\,b]$ donne au moins un zéro dans $]-\frac12\,;\,b[$. La stricte décroissance sur toute la branche implique l’unicité.

**L’équation $g(x)=0$ admet une unique solution $\alpha$ dans $]-\frac12\,;\,+\infty[$.**

**b.** À la calculatrice, on obtient

$$
\begin{aligned}
g(0{,}25)&=\ln(3{,}5)-1{,}25\\
&\approx 0{,}00276
\end{aligned}
$$

$$
\begin{aligned}
g(0{,}26)&=\ln(3{,}52)-1{,}26\\
&\approx -0{,}00154
\end{aligned}
$$

Ces valeurs sont de signes opposés et les deux abscisses diffèrent de $0{,}01$. Par continuité et unicité du zéro, on obtient l’encadrement demandé.

$$\boxed{\alpha\in]0{,}25\,;\,0{,}26[}$$

## Exercice 2 (suite) — Partie B · Étude de la suite $(u_n)$

### Q1

#### Solution

À la borne inférieure, on a $f(-1)=\ln(1)-1$, soit $-1$. À la borne supérieure, $g(\alpha)=0$ donne $f(\alpha)=\alpha$.

Soit $x\in[-1\,;\,\alpha]$. La croissance de $f$ place $f(x)$ entre les images des deux bornes. Il en résulte

$$\boxed{f(x)\in[-1\,;\,\alpha]}$$

### Q2

#### Solution

**a. Initialisation.** La question A.3.b donne $\alpha>0$, donc $u_0=0$ appartient à $[-1\,;\,\alpha]$. La question B.1 y place aussi $u_1$.

On calcule $u_1=\ln 3-1$, soit environ $0{,}0986$. On a donc $u_0\le u_1$.

**Hérédité.** On suppose la propriété vraie à un rang $n$. En appliquant la fonction croissante $f$ à l’inégalité $u_n\le u_{n+1}$, on obtient

$$u_{n+1}\le u_{n+2}$$

Comme $u_{n+1}\in[-1\,;\,\alpha]$, la question B.1 donne $u_{n+2}\in[-1\,;\,\alpha]$. La propriété est ainsi transmise au rang $n+1$.

**Conclusion.** Pour tout entier naturel $n$,

$$
\boxed{
\begin{aligned}
-1 &\le u_n\\
u_n &\le u_{n+1}\\
u_{n+1} &\le \alpha
\end{aligned}
}
$$

**b.** La suite $(u_n)$ est croissante et majorée par $\alpha$. Le théorème de convergence des suites monotones donne qu’**elle converge vers une limite réelle**.

## Exercice 3 (6 points)

### Q1

#### Solution

**a.** Le sommet $H$ est à deux unités au-dessus de $D(0\,;\,2\,;\,0)$. Le garage a une arête d’une unité puisque $L$ est le milieu de $[BF]$.

Sur la figure, on part de $L(2\,;\,0\,;\,1)$. On avance d’une unité suivant $\vec i$ pour atteindre $M$, puis d’une unité suivant $\vec j$ pour atteindre $N$. On lit donc

$$\boxed{H(0\,;\,2\,;\,2)}$$

$$\boxed{M(3\,;\,0\,;\,1)}$$

$$\boxed{N(3\,;\,1\,;\,1)}$$

**b.** Le vecteur $\overrightarrow{HM}$ a pour coordonnées $(3\,;\,-2\,;\,-1)$. En partant de $H$, on obtient, avec $t\in\mathbb R$,

$$
\boxed{
\begin{cases}
x=3t\\
y=2-2t\\
z=2-t
\end{cases}
}
$$

### Q2

#### Solution

Les points $B(2\,;\,0\,;\,0)$, $C(2\,;\,2\,;\,0)$ et $F(2\,;\,0\,;\,2)$ sont non alignés. Ils appartiennent au plan d’équation $x=2$, qui est donc le plan $(BCF)$.

Dans le paramétrage de $(HM)$, la condition d’appartenance au plan devient $3t=2$. Il y a une unique valeur de $t$, à savoir $\frac23$. La substitution dans les trois coordonnées donne

$$\boxed{P\left(2\,;\,\frac23\,;\,\frac43\right)}$$

### Q3

#### Solution

**a.** À partir des points $P$, $M$ et $N$, on obtient

$$
\overrightarrow{PM}=\begin{pmatrix}1\\-\frac23\\-\frac13\end{pmatrix}
$$

$$
\overrightarrow{PN}=\begin{pmatrix}1\\\frac13\\-\frac13\end{pmatrix}
$$

Le repère est orthonormé. Le produit scalaire vaut donc

$$
\begin{aligned}
\overrightarrow{PM}\cdot\overrightarrow{PN}&=1-\frac29+\frac19\\
&=\boxed{\frac89}
\end{aligned}
$$

**b.** La norme de $\overrightarrow{PM}$ donne

$$
\begin{aligned}
PM&=\sqrt{1+\frac49+\frac19}\\
&=\boxed{\frac{\sqrt{14}}{3}}
\end{aligned}
$$

**c.** Avec $PN=\frac{\sqrt{11}}3$, la relation entre le produit scalaire et l’angle donne

$$
\begin{aligned}
\cos(\widehat{MPN})&=\frac{\overrightarrow{PM}\cdot\overrightarrow{PN}}{PM\times PN}\\
&=\frac{8}{\sqrt{154}}
\end{aligned}
$$

D’où, en degrés,

$$\widehat{MPN}\approx 49{,}86^\circ$$

L’angle est inférieur à $55^\circ$. **Le toit respecte la contrainte et peut être construit.**

### Q4

#### Solution

On a $E(0\,;\,0\,;\,2)$. La droite $(EN)$ est donc formée des points de coordonnées $(3s\,;\,s\,;\,2-s)$, avec $s\in\mathbb R$.

Pour un point commun avec $(HM)$, l’égalité des abscisses donne $s=t$. L’égalité des ordonnées impose alors

$$2-2t=t$$

Les deux paramètres valent donc $\frac23$. Pour cette valeur, les cotes $2-t$ et $2-s$ sont égales. Il y a ainsi un unique point commun.

**Les droites $(HM)$ et $(EN)$ sont sécantes en $P\left(2\,;\,\frac23\,;\,\frac43\right)$.**

## Exercice 4 (3 points)

### Q1

#### Solution

On note $X$ le nombre de candidats qualifiés et $D$ la durée en minutes de la deuxième phase. Dans le modèle où les quatre qualifications sont indépendantes, $X$ suit la loi binomiale $\mathcal B(4\,;\,0{,}6)$.

Pour $k$ allant de 0 à 4, on note $p_k$ la probabilité d’obtenir exactement $k$ qualifiés. La loi binomiale donne

$$p_k=\binom{4}{k}(0{,}6)^k(0{,}4)^{4-k}$$

La deuxième phase a lieu à partir de deux qualifiés. Sa probabilité vaut donc

$$
\begin{aligned}
1-p_0-p_1&=1-(0{,}4)^4-4\times 0{,}6\times(0{,}4)^3\\
&=\boxed{0{,}8208}
\end{aligned}
$$

Elle a lieu dans $82{,}08\,\%$ des cas, ce qui satisfait la première condition.

D’après le tableau des durées, l’espérance est

$$
\begin{aligned}
\mathbb E(D)&=5p_2+9p_3+11p_4\\
&=5\times 0{,}3456+9\times 0{,}3456+11\times 0{,}1296\\
&=\boxed{6{,}264\ \text{min}}
\end{aligned}
$$

Cette durée dépasse six minutes. **Dans le modèle indépendant, le jeu est refusé.**

Pour les qualifications, l’énoncé fixe les probabilités individuelles. On peut tirer d’abord le nombre de qualifiés parmi $1$, $2$ et $4$. Ces valeurs ont pour probabilités respectives $0{,}2$, $0{,}5$ et $0{,}3$. On choisit ensuite uniformément un groupe de cette taille parmi les quatre candidats. La probabilité individuelle de qualification est

$$0{,}2\times\frac14+0{,}5\times\frac24+0{,}3\times\frac44=0{,}6$$

La deuxième phase a alors lieu avec une probabilité de $0{,}5+0{,}3$, soit $0{,}8$, et sa durée moyenne est

$$5\times 0{,}5+11\times 0{,}3=5{,}8\ \text{min}$$

Les deux conditions sont satisfaites dans ce scénario. **Avec les seules probabilités individuelles, la décision reste indéterminée.**

## Bilan

Le zéro $\alpha$ de $g$ fournit à la fois un point fixe de $f$ et un majorant pour la suite. Une même représentation de $(HM)$ sert au calcul de l’intersection avec la façade puis avec $(EN)$. La décision sur le jeu combine une probabilité et une espérance qui dépendent de la loi du nombre de qualifiés.
