# BCE ECS — Mathématiques S (ESSEC-HEC) 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3fd26a334b76bd32a0637ad46458474f43afe729#diff-c9a63a07783d66a3d469d74b04b659cf070ac77f7f700434ea601988571bbb1c) |

## Présentation du sujet

Épreuve de mathématiques de l'option scientifique (conception HEC Paris – ESSEC BS), mardi 30 avril
2019, 4 heures, sans calculatrice ni document. Un seul problème d'algèbre linéaire et bilinéaire,
vingt questions en cinq parties, autour des matrices ${}^t\!AA$.

- **Partie I** (questions 1 à 3) : un exemple en dimension 2, un projecteur qui n'est pas orthogonal
  en général. Calculs courts, à ne pas laisser passer.
- **Partie II** (questions 4 à 8) : le produit scalaire $(A\mid B)=\operatorname{tr}({}^t\!AB)$, la
  réduction de $s_f$ et de $\tau_f$, puis une inégalité entre produit et somme des valeurs propres,
  obtenue par optimisation sous contrainte.
- **Partie III** (questions 9 et 10) : projecteurs et symétries ; l'égalité dans les inégalités
  obtenues caractérise le cas orthogonal.
- **Partie IV** (questions 11 à 15) : racine carrée d'un endomorphisme symétrique à valeurs propres
  strictement positives, puis décomposition polaire $A=\Omega S$.
- **Partie V** (questions 16 à 20) : distance de $A$ à $\mathcal{O}_n(\mathbb{R})$ pour la norme
  associée au produit scalaire de la question 4.

**Notions mobilisées.** Théorème spectral (endomorphismes et matrices symétriques), matrices
orthogonales et changement de base orthonormée, projecteurs et symétries, trace, inégalité de
Cauchy-Schwarz, théorème du rang, fonctions de plusieurs variables (maximum sur un fermé borné,
extremum sous contrainte linéaire).

**Difficulté et gestion du temps.** Le sujet est long mais très guidé : beaucoup de questions
reviennent à appliquer la question précédente à ${}^t\!A$, ou à une vérification matricielle de deux
lignes. Les questions 1 à 6, 8a à 8c, 10a, 10c, 16, 17 et 19a à 19d sont abordables et rapportent
vite. Les passages délicats sont 7c et 7d (dimensions des sous-espaces propres), 8d à 8f (existence
du maximum avant le calcul du point critique), 12 (argument de dimension) et 20c (unicité). Chaque
résultat intermédiaire est donné par l'énoncé : on peut l'admettre pour avancer.

Dans tout le corrigé, on identifie un vecteur $x$ de $\mathbb{R}^n$ et la colonne $X$ de ses
coordonnées dans la base canonique. Pour deux colonnes $X$ et $Y$, le réel ${}^t\!XY$ est le produit
scalaire $\langle x \mid y\rangle$, et ${}^t\!XX=\lVert x\rVert^2$.

## Partie I — Un premier exemple

Un exemple en dimension 2 qui annonce la suite : $f$ est un projecteur, mais ${}^t\!AA$ n'en est un
que dans un cas précis. Seuls le produit matriciel et la diagonalisation en dimension 2 sont utiles.

### Question 1

> [!INDICATION]
> Comparer les deux colonnes de $A$ pour le rang. Pour $A^2$, mettre le facteur $\frac{1}{1-a}$ de
> côté et calculer le carré de la matrice à coefficients simples.

> [!INDICATION]
> La relation obtenue entre $A^2$ et $A$ identifie la nature de $f$ ; ses valeurs propres et ses
> sous-espaces propres se lisent alors sur le noyau et l'image.

#### Solution

On pose $B=\begin{pmatrix}1&-1\\a&-a\end{pmatrix}$, de sorte que $A=\dfrac{1}{1-a}\,B$.

**Rang.** Les colonnes $C_1$ et $C_2$ de $A$ vérifient $C_2=-C_1$ et $C_1\neq 0$, donc
**$\operatorname{rg}(A)=1$**.

**Carré.** Un calcul direct donne

$$
B^2=\begin{pmatrix}1-a&-(1-a)\\a(1-a)&-a(1-a)\end{pmatrix}=(1-a)\,B
$$

d'où

$$
\begin{aligned}
A^2&=\frac{1}{(1-a)^2}\,B^2\\
&=\frac{1}{1-a}\,B\\
&=A
\end{aligned}
$$

**Nature de $f$.** Comme $f\circ f=f$, l'endomorphisme $f$ est un **projecteur**, de rang $1$. Un
projecteur est diagonalisable : $\mathbb{R}^2=\operatorname{Ker} f\oplus\operatorname{Im} f$ et
$\operatorname{Im} f=\operatorname{Ker}(f-\mathrm{Id})$. Ces deux sous-espaces sont ici de dimension
$1$, donc les valeurs propres de $f$ sont $0$ et $1$.

**Sous-espaces propres.** L'équation $AX=0$ équivaut à $x_1-x_2=0$, et
$\operatorname{Im} f$ est engendré par la première colonne de $A$ :

$$
\boxed{\begin{aligned}
E_0(f)&=\operatorname{Vect}\big((1,1)\big)\\
E_1(f)&=\operatorname{Vect}\big((1,a)\big)
\end{aligned}}
$$

> [!PIEGE]
> Un projecteur n'est pas forcément orthogonal : ici $(1,1)$ et $(1,a)$ ne sont orthogonaux que si
> $a=-1$. C'est l'enjeu de la question 3.

### Question 2

> [!INDICATION]
> Calculer ${}^t\!AA$ en gardant le facteur $\frac{1}{(1-a)^2}$ en tête. La diagonalisabilité se
> justifie sans calcul, par la forme de la matrice obtenue.

> [!INDICATION]
> En dimension 2, une fois le noyau connu, il suffit d'exhiber un vecteur propre pour une valeur
> propre non nulle : tester un vecteur orthogonal au noyau.

#### Solution

On calcule

$$
{}^t\!BB=\begin{pmatrix}1&a\\-1&-a\end{pmatrix}\begin{pmatrix}1&-1\\a&-a\end{pmatrix}
=(1+a^2)\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
$$

donc, en posant $c=\dfrac{1+a^2}{(1-a)^2}$ (réel strictement positif),

$$
\boxed{M={}^t\!AA=c\begin{pmatrix}1&-1\\-1&1\end{pmatrix}}
$$

La matrice $M$ est symétrique réelle, donc **diagonalisable**.

Comme $c\neq 0$, l'équation $MX=0$ équivaut à $x_1=x_2$. Ainsi
$\operatorname{Ker}(s_f)=\operatorname{Vect}\big((1,1)\big)$ : **$\operatorname{Ker}(s_f)=\operatorname{Ker} f$**.

De plus $M\begin{pmatrix}1\\-1\end{pmatrix}=2c\begin{pmatrix}1\\-1\end{pmatrix}$. En dimension $2$,
on a donc toutes les valeurs propres : $0$ et $2c$.

$$
\boxed{\begin{aligned}
\operatorname{Sp}(s_f)&=\left\{0,\ \frac{2(1+a^2)}{(1-a)^2}\right\}\\
E_0(s_f)&=\operatorname{Vect}\big((1,1)\big)\\
E_{2c}(s_f)&=\operatorname{Vect}\big((1,-1)\big)
\end{aligned}}
$$

> [!METHODE]
> Les sous-espaces propres d'une matrice symétrique réelle sont deux à deux orthogonaux : connaissant
> $E_0$, on cherche l'autre vecteur propre dans son orthogonal.

### Question 3

> [!INDICATION]
> Traduire « matrice d'un projecteur » par une égalité matricielle, et exploiter le fait que $M$ est
> proportionnelle à une matrice dont le carré est simple.

#### Solution

$M$ est la matrice d'un projecteur si, et seulement si, $M^2=M$. En notant
$J=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, on a $J^2=2J$, donc

$$
M^2=2c^2J=2c\,M
$$

Comme $M\neq 0$, la condition $M^2=M$ équivaut à $2c=1$, c'est-à-dire à $2(1+a^2)=(1-a)^2$, soit
$(a+1)^2=0$.

$$
\boxed{M \text{ est la matrice d'un projecteur si, et seulement si, } a=-1}
$$

Dans ce cas $A=\dfrac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=M$ : $f$ est le projecteur orthogonal
sur $\operatorname{Vect}\big((1,-1)\big)$.

> [!METHODE]
> Autre lecture : une matrice diagonalisable est celle d'un projecteur si, et seulement si, ses
> valeurs propres sont dans $\{0,1\}$. Il faut et il suffit ici que la valeur propre non nulle de $M$
> soit égale à $1$.

## Partie II — Généralités

Cœur théorique du problème. On munit $M_n(\mathbb{R})$ d'un produit scalaire, on réduit $s_f$ grâce
au théorème spectral, on compare ${}^t\!AA$ et $A\,{}^t\!A$, puis on établit une inégalité entre le
produit et la somme des valeurs propres d'une matrice symétrique à valeurs propres positives.

### Question 4

> [!INDICATION]
> a) Écrire le coefficient diagonal d'indice $(j,j)$ du produit ${}^t\!AB$, puis sommer.

> [!INDICATION]
> b) La formule du a) rend la symétrie et le caractère défini positif immédiats. c) Reconnaître
> $\operatorname{tr}(A^2)$ comme le produit scalaire de deux matrices de même norme ; pour
> l'équivalence, développer $\lVert A-{}^t\!A\rVert_2^2$.

#### Solution

**a)** Le coefficient d'indice $(j,j)$ de ${}^t\!AB$ est $\sum_{i=1}^n a_{ij}b_{ij}$. En sommant sur $j$ :

$$
\boxed{\operatorname{tr}({}^t\!AB)=\sum_{i=1}^n\sum_{j=1}^n a_{ij}\,b_{ij}}
$$

**b)** Notons $(A\mid B)=\operatorname{tr}({}^t\!AB)$.

- *Symétrie.* La formule du a) est symétrique en $A$ et $B$ : $(A\mid B)=(B\mid A)$.
- *Bilinéarité.* Par linéarité de la trace et du produit matriciel, $B\mapsto(A\mid B)$ est linéaire ;
  par symétrie, l'application est bilinéaire.
- *Positivité.* $(A\mid A)=\sum_{i,j}a_{ij}^2\geqslant 0$.
- *Caractère défini.* Une somme de carrés de réels est nulle si, et seulement si, chaque terme est nul :
  $(A\mid A)=0$ entraîne $A=0$.

**L'application $(A,B)\mapsto\operatorname{tr}({}^t\!AB)$ est un produit scalaire sur $M_n(\mathbb{R})$.**

**c)** *Inégalité de Cauchy-Schwarz.* Pour toutes matrices $A$ et $B$ de $M_n(\mathbb{R})$ :

$$
\lvert (A\mid B)\rvert\leqslant\lVert A\rVert_2\,\lVert B\rVert_2
$$

avec égalité si, et seulement si, $A$ et $B$ sont colinéaires.

*Inégalité demandée.* Comme ${}^t({}^t\!A)=A$, on a $\operatorname{tr}(A^2)=({}^t\!A\mid A)$. De plus
${}^t\!A$ et $A$ ont les mêmes coefficients, donc $\lVert {}^t\!A\rVert_2=\lVert A\rVert_2$. Par
Cauchy-Schwarz :

$$
\begin{aligned}
\operatorname{tr}(A^2)&\leqslant\lVert {}^t\!A\rVert_2\,\lVert A\rVert_2\\
&=\lVert A\rVert_2^2\\
&=\operatorname{tr}({}^t\!AA)
\end{aligned}
$$

*Cas d'égalité.* On développe le carré de la norme de $A-{}^t\!A$ :

$$
\begin{aligned}
\lVert A-{}^t\!A\rVert_2^2&=\lVert A\rVert_2^2-2\,(A\mid{}^t\!A)+\lVert {}^t\!A\rVert_2^2\\
&=2\big(\operatorname{tr}({}^t\!AA)-\operatorname{tr}(A^2)\big)
\end{aligned}
$$

Donc $\operatorname{tr}(A^2)=\operatorname{tr}({}^t\!AA)$ équivaut à $\lVert A-{}^t\!A\rVert_2=0$,
c'est-à-dire à $A={}^t\!A$ :

$$
\boxed{\operatorname{tr}(A^2)=\operatorname{tr}({}^t\!AA)\iff A\in S_n(\mathbb{R})}
$$

> [!PIEGE]
> Cauchy-Schwarz majore la valeur absolue du produit scalaire. Pour l'équivalence, le seul cas
> d'égalité donne ${}^t\!A$ et $A$ colinéaires, ce qui ne conclut pas sans argument supplémentaire :
> le développement de $\lVert A-{}^t\!A\rVert_2^2$ est plus sûr.

### Question 5

> [!INDICATION]
> a) et b) sont des questions de cours : formule de changement de base, et nature de la matrice de
> passage entre deux bases orthonormées.

> [!INDICATION]
> c) Écrire la matrice de $f^{\ast}$ dans $B'$ avec la formule du a), remplacer $P^{-1}$ par
> ${}^t\!P$ et reconnaître une transposée.

#### Solution

**a)** Formule de changement de base : $\boxed{A'=P^{-1}AP}$.

**b)** Les colonnes de $P$ sont les coordonnées des vecteurs $e'_1,\dots,e'_n$ dans la base $B_0$,
qui est orthonormée pour le produit scalaire canonique. Le coefficient $(i,j)$ de ${}^t\!PP$ vaut donc
$\langle e'_i\mid e'_j\rangle$, soit $1$ si $i=j$ et $0$ sinon, puisque $B'$ est orthonormée. Ainsi
${}^t\!PP=I_n$ : $P$ est inversible et $P^{-1}={}^t\!P$. **$P$ est orthogonale** (matrice de passage
entre deux bases orthonormées).

**c)** La matrice de $f^{\ast}$ dans $B_0$ est ${}^t\!A$. Sa matrice dans $B'$ est donc

$$
\begin{aligned}
P^{-1}\,{}^t\!A\,P&={}^t\!P\,{}^t\!A\,{}^t({}^t\!P)\\
&={}^t\big({}^t\!P\,A\,P\big)\\
&={}^t\!A'
\end{aligned}
$$

**La matrice de $f^{\ast}$ dans la base orthonormée $B'$ est ${}^t\!A'$.**

> [!PIEGE]
> Le résultat est faux dans une base quelconque : c'est l'orthogonalité de $P$ qui permet de passer de
> $P^{-1}\,{}^t\!A\,P$ à la transposée de $A'$.

### Question 6

> [!INDICATION]
> a) Regrouper ${}^t\!X\,{}^t\!A$ en une transposée. b) Une inclusion est immédiate ; pour l'autre,
> utiliser a).

> [!INDICATION]
> c) et d) Regarder la matrice de $s_f$ dans la base canonique, puis multiplier l'égalité
> ${}^t\!AAX=\lambda X$ à gauche par ${}^t\!X$.

> [!INDICATION]
> e) Théorème spectral, puis compter les coefficients diagonaux non nuls grâce au rang. f) Les
> derniers vecteurs de $C$ sont dans le noyau de $f$ ; la relation demandée vient du produit par
> blocs et de la question 5c.

#### Solution

**a)** Pour $X\in M_{n,1}(\mathbb{R})$ :

$$
{}^t\!X({}^t\!AA)X={}^t(AX)(AX)=\lVert AX\rVert^2
$$

**b)** Si $AX=0$, alors ${}^t\!AAX=0$ : $\operatorname{Ker} f\subset\operatorname{Ker}(s_f)$.
Réciproquement, si ${}^t\!AAX=0$, alors $\lVert AX\rVert^2={}^t\!X({}^t\!AA)X=0$, donc $AX=0$. Ainsi
**$\operatorname{Ker} f=\operatorname{Ker}(s_f)$**, et le théorème du rang donne

$$
\operatorname{rg}(s_f)=n-\dim\operatorname{Ker}(s_f)=n-\dim\operatorname{Ker} f=\operatorname{rg} f
$$

**c)** La matrice de $s_f$ dans la base orthonormée $B_0$ est ${}^t\!AA$, et
${}^t({}^t\!AA)={}^t\!A\,{}^t({}^t\!A)={}^t\!AA$. Cette matrice est symétrique, donc
**$s_f$ est un endomorphisme symétrique**.

**d)** Soit $\lambda$ une valeur propre de $s_f$ et $X\neq 0$ tel que ${}^t\!AAX=\lambda X$. En
multipliant à gauche par ${}^t\!X$, le a) donne $\lVert AX\rVert^2=\lambda\lVert X\rVert^2$, donc

$$
\lambda=\frac{\lVert AX\rVert^2}{\lVert X\rVert^2}\geqslant 0
$$

**e)** L'endomorphisme $s_f$ est symétrique : il existe une base orthonormée de $\mathbb{R}^n$
formée de vecteurs propres de $s_f$. Dans cette base, la matrice de $s_f$ est diagonale, et son rang
est le nombre de ses coefficients diagonaux non nuls. Or $\operatorname{rg}(s_f)=r$ d'après b) : il y
a exactement $r$ coefficients diagonaux non nuls, strictement positifs d'après d). En rangeant en
tête les $r$ vecteurs propres correspondants, on obtient une base orthonormée
$C=(\varepsilon_1,\dots,\varepsilon_n)$ dans laquelle

$$
\operatorname{Mat}_C(s_f)=\begin{pmatrix}D&0_{r,n-r}\\0_{n-r,r}&0_{n-r,n-r}\end{pmatrix}
$$

où $D=\operatorname{diag}(\lambda_1,\dots,\lambda_r)$ avec $\lambda_i>0$ pour tout $i$.

**f)** Pour $j>r$, on a $s_f(\varepsilon_j)=0$, donc
$\varepsilon_j\in\operatorname{Ker}(s_f)=\operatorname{Ker} f$ et $f(\varepsilon_j)=0$ : les $n-r$
dernières colonnes de $\operatorname{Mat}_C(f)$ sont nulles, d'où la forme annoncée

$$
\operatorname{Mat}_C(f)=\begin{pmatrix}A_1&0_{r,n-r}\\A_3&0_{n-r,n-r}\end{pmatrix}
$$

La base $C$ étant orthonormée, la matrice de $f^{\ast}$ dans $C$ est la transposée de celle de $f$
(question 5c). Le produit par blocs donne la matrice de $s_f=f^{\ast}\circ f$ dans $C$ :

$$
\begin{pmatrix}{}^t\!A_1&{}^t\!A_3\\0&0\end{pmatrix}\begin{pmatrix}A_1&0\\A_3&0\end{pmatrix}
=\begin{pmatrix}{}^t\!A_1A_1+{}^t\!A_3A_3&0\\0&0\end{pmatrix}
$$

En identifiant avec la matrice du e) :

$$
\boxed{{}^t\!A_1A_1+{}^t\!A_3A_3=D}
$$

> [!METHODE]
> L'identité ${}^t\!X({}^t\!AA)X=\lVert AX\rVert^2$ est le réflexe central du problème : elle donne à
> la fois le noyau et le signe des valeurs propres de ${}^t\!AA$.

### Question 7

> [!INDICATION]
> Remarquer que $\tau_f$ joue pour $f^{\ast}$ le rôle que $s_f$ joue pour $f$ : tout résultat de la
> question 6 s'applique à ${}^t\!A$.

> [!INDICATION]
> b) Appliquer $f$ à l'égalité $f^{\ast}(f(x))=\lambda x$, vérifier que $f(x)\neq 0$, puis étudier
> la restriction de $f$ à $E_\lambda(s_f)$. c) Échanger les rôles de $f$ et $f^{\ast}$ pour obtenir
> l'inégalité inverse ; traiter à part la valeur propre $0$.

> [!INDICATION]
> d) Diagonaliser les deux matrices symétriques dans des bases orthonormées, avec la même matrice
> diagonale.

#### Solution

Remarque préalable : comme ${}^t({}^t\!A)=A$, on a $(f^{\ast})^{\ast}=f$. Les résultats de la
question 6 s'appliquent donc à $f^{\ast}$, avec $s_{f^{\ast}}=f\circ f^{\ast}=\tau_f$.

**a)** D'après 6b appliquée à $f$ puis à $f^{\ast}$, et puisqu'une matrice et sa transposée ont le
même rang :

$$
\operatorname{rg}(\tau_f)=\operatorname{rg}(f^{\ast})=\operatorname{rg}({}^t\!A)=\operatorname{rg}(A)=\operatorname{rg}(s_f)
$$

Le théorème du rang donne alors $\dim\operatorname{Ker}(s_f)=n-\operatorname{rg}(s_f)=\dim\operatorname{Ker}(\tau_f)$.

**b)** Soit $\lambda>0$ et $x\neq 0$ tels que $f^{\ast}(f(x))=\lambda x$. En appliquant $f$ :

$$
\tau_f\big(f(x)\big)=f\big(f^{\ast}(f(x))\big)=\lambda f(x)
$$

De plus $f(x)\neq 0$ : sinon $\lambda x=f^{\ast}(f(x))=0$, donc $x=0$ puisque $\lambda\neq 0$. Ainsi
**$\lambda$ est valeur propre de $\tau_f$ et $f(x)$ en est un vecteur propre associé.**

Ce calcul montre que $f$ envoie $E_\lambda(s_f)$ dans $E_\lambda(\tau_f)$, et que la restriction de
$f$ à $E_\lambda(s_f)$ est injective (si $x\in E_\lambda(s_f)$ et $f(x)=0$, alors $\lambda x=0$ et
$x=0$). Une application linéaire injective ne diminue pas la dimension :

$$
\boxed{\dim E_\lambda(s_f)\leqslant\dim E_\lambda(\tau_f)}
$$

**c)** $\tau_f=s_{f^{\ast}}$ est un endomorphisme symétrique (6c appliquée à $f^{\ast}$), donc
**diagonalisable dans une base orthonormée de vecteurs propres**, à valeurs propres positives ou
nulles (6d).

Soit $\lambda>0$. Si $\lambda$ est valeur propre de $s_f$, le b) montre que $\lambda$ est valeur
propre de $\tau_f$ et que $\dim E_\lambda(s_f)\leqslant\dim E_\lambda(\tau_f)$. En appliquant le b) à
$f^{\ast}$ (pour lequel $s_{f^{\ast}}=\tau_f$ et $\tau_{f^{\ast}}=s_f$), toute valeur propre
$\lambda>0$ de $\tau_f$ est valeur propre de $s_f$ et
$\dim E_\lambda(\tau_f)\leqslant\dim E_\lambda(s_f)$. Enfin, pour $\lambda=0$, les noyaux ont la même
dimension d'après a).

**Conclusion : $s_f$ et $\tau_f$ ont exactement les mêmes valeurs propres et, pour chacune,
$\dim E_\lambda(s_f)=\dim E_\lambda(\tau_f)$.**

**d)** D'après c), ${}^t\!AA$ et $A\,{}^t\!A$ ont une même liste étendue de valeurs propres
$(\lambda_1,\dots,\lambda_n)$ ; on note $\Delta=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$. Ces
deux matrices étant symétriques, il existe $P$ et $Q$ dans $\mathcal{O}_n(\mathbb{R})$ (matrices de
passage de $B_0$ à des bases orthonormées de vecteurs propres) telles que

$$
\begin{aligned}
{}^t\!AA&=P\,\Delta\,{}^t\!P\\
A\,{}^t\!A&=Q\,\Delta\,{}^t\!Q
\end{aligned}
$$

Alors $\Delta={}^t\!P({}^t\!AA)P$ et, en posant $\Omega=Q\,{}^t\!P$ :

$$
\boxed{A\,{}^t\!A=\Omega\,({}^t\!AA)\,{}^t\Omega}
$$

La matrice $\Omega$ est orthogonale : ${}^t\Omega\,\Omega=P\,{}^t\!Q\,Q\,{}^t\!P=I_n$.

> [!PIEGE]
> En 7b, l'hypothèse $\lambda\neq 0$ est indispensable pour avoir $f(x)\neq 0$. La valeur propre $0$
> se traite par les rangs (7a), pas par cet argument.

### Question 8

> [!INDICATION]
> a) à c) Écrire $W$ comme intersection de deux fermés et majorer chaque coordonnée ; le théorème à
> invoquer en b) concerne les fonctions continues sur un fermé borné.

> [!INDICATION]
> d) et e) Montrer d'abord que le maximum est strictement positif, donc atteint dans $U$. On peut
> alors utiliser la condition nécessaire d'extremum sous contrainte linéaire sur l'ouvert $U$ : le
> gradient est orthogonal aux directions admissibles.

> [!INDICATION]
> f) et g) Se ramener à un point de $W$ en divisant les valeurs propres par leur somme (somme nulle à
> part), puis appliquer f) à une matrice bien choisie dont on connaît les valeurs propres.

#### Solution

**a)** *Fermé.* L'ensemble $H=\{x\in\mathbb{R}^n\mid x_1+\dots+x_n=1\}$ est fermé (ensemble défini
par une égalité portant sur une fonction continue). $W=V\cap H$ est l'intersection de deux fermés :
c'est un fermé.

*Borné.* Si $x\in W$, alors $0\leqslant x_i\leqslant x_1+\dots+x_n=1$ pour tout $i$, donc
$x_i^2\leqslant x_i$ et

$$
\lVert x\rVert^2=\sum_{i=1}^n x_i^2\leqslant\sum_{i=1}^n x_i=1
$$

**$W$ est une partie fermée bornée de $\mathbb{R}^n$.**

**b)** La fonction $\varphi$ est polynomiale, donc continue sur $\mathbb{R}^n$, et $W$ est une
partie fermée bornée non vide (elle contient $(1,0,\dots,0)$). Une fonction continue sur une partie
fermée bornée y est bornée et atteint ses bornes : **$\varphi$ admet un maximum global $M$ sur $W$.**

**c)** Si $x\in V\setminus U$, les $x_i$ sont positifs ou nuls et l'un d'eux au moins est nul :
**$\varphi(x)=0$**.

**d)** Le point $\left(\frac1n,\dots,\frac1n\right)$ appartient à $W$, donc
$M\geqslant n^{-n}>0$. Soit $x^{\ast}\in W$ un point où $\varphi(x^{\ast})=M$. Comme $M>0$, le c)
montre que $x^{\ast}\notin V\setminus U$, donc $x^{\ast}\in U$. Par ailleurs les points de $U$
vérifiant la contrainte sont dans $W$, donc $\varphi$ y est majorée par $M$. **$M$ est donc le maximum
de $\varphi$ sur $U$ sous la contrainte $x_1+\dots+x_n=1$**, atteint en $x^{\ast}$.

**e)** $\varphi$ est de classe $C^1$ sur l'ouvert $U$ et la contrainte est linéaire. En un point
$x\in U$ où $\varphi$ atteint son maximum sous la contrainte, le gradient $\nabla\varphi(x)$ est
orthogonal à $\{h\in\mathbb{R}^n\mid h_1+\dots+h_n=0\}$, c'est-à-dire colinéaire à $(1,\dots,1)$ :
il existe $\alpha\in\mathbb{R}$ tel que, pour tout $i$,

$$
\frac{\partial\varphi}{\partial x_i}(x)=\prod_{j\neq i}x_j=\frac{\varphi(x)}{x_i}=\alpha
$$

Comme $\varphi(x)>0$, on a $\alpha>0$ et $x_i=\dfrac{\varphi(x)}{\alpha}$ pour tout $i$ : les $x_i$
sont tous égaux, et la contrainte impose $x_i=\dfrac1n$. Le maximum existe (d) et ne peut être
atteint qu'en ce point :

$$
\boxed{M=\frac{1}{n^n}\ \text{ atteint uniquement en } \left(\frac1n,\dots,\frac1n\right)}
$$

**f)** $S$ est symétrique, donc semblable à $\operatorname{diag}(\mu_1,\dots,\mu_n)$, et deux
matrices semblables ont la même trace : $T=\operatorname{tr} S=\mu_1+\dots+\mu_n\geqslant 0$.

- Si $T=0$, tous les $\mu_i$ (positifs ou nuls, de somme nulle) sont nuls : les deux membres valent $0$.
- Si $T>0$, le vecteur $\left(\frac{\mu_1}{T},\dots,\frac{\mu_n}{T}\right)$ appartient à $W$, donc
  son image par $\varphi$ est au plus $M=n^{-n}$ :

$$
\frac{1}{T^n}\prod_{i=1}^n\mu_i\leqslant\frac{1}{n^n}
$$

Dans les deux cas :

$$
\boxed{\prod_{i=1}^n\mu_i\leqslant\left(\frac{\operatorname{tr} S}{n}\right)^n}
$$

*Cas d'égalité.* Si $T=0$, il y a égalité et $S=0$. Si $T>0$, il y a égalité si, et seulement si,
$\varphi$ atteint son maximum sur $W$ au point considéré, c'est-à-dire (d'après c et e) si tous les
$\mu_i$ valent $\frac{T}{n}$. Une matrice diagonalisable ayant une seule valeur propre $\mu$ est
égale à $\mu I_n$. **Il y a égalité si, et seulement si, toutes les valeurs propres de $S$ sont
égales, c'est-à-dire $S=\mu I_n$ avec $\mu\geqslant 0$.**

**g)** Soit $x\geqslant 0$. Il existe $P$ orthogonale telle que
${}^t\!AA=P\operatorname{diag}(\lambda_1,\dots,\lambda_n)\,{}^t\!P$, donc

$$
xI_n+{}^t\!AA=P\operatorname{diag}(x+\lambda_1,\dots,x+\lambda_n)\,{}^t\!P
$$

La matrice $S=xI_n+{}^t\!AA$ est symétrique, de liste étendue de valeurs propres
$(x+\lambda_1,\dots,x+\lambda_n)$, toutes positives ou nulles car $x\geqslant 0$ et
$\lambda_i\geqslant 0$ (6d). Le f) s'applique, et
$\operatorname{tr}(xI_n+{}^t\!AA)=nx+\lambda_1+\dots+\lambda_n$ :

$$
\boxed{\Delta(x)\leqslant\left(\frac{\operatorname{tr}(xI_n+{}^t\!AA)}{n}\right)^n=\left(\frac{nx+\lambda_1+\dots+\lambda_n}{n}\right)^n}
$$

> [!METHODE]
> Schéma à retenir pour une optimisation sous contrainte : existence du maximum par un argument de
> fermé borné, localisation dans l'ouvert, puis condition nécessaire du premier ordre. Sans
> l'existence, un point critique unique ne prouve rien.

> [!PIEGE]
> Dans le cas d'égalité du f), ne pas oublier la matrice nulle, pour laquelle la division par la
> trace est impossible.

## Partie III — Étude de deux cas particuliers

On applique la partie II à deux familles classiques, les projecteurs et les symétries. Dans les deux
cas, une inégalité portant sur les valeurs propres de ${}^t\!AA$ devient une égalité exactement quand
l'endomorphisme est orthogonal.

### Question 9

> [!INDICATION]
> a) Écrire la matrice de $f$ dans une base adaptée à la décomposition
> $\operatorname{Im} f\oplus\operatorname{Ker} f$ et utiliser l'invariance de la trace par similitude.

> [!INDICATION]
> b) Traduire $f\circ f=f$ par blocs. Pour identifier $A_1$, appliquer a) au projecteur de
> $\mathbb{R}^r$ de matrice $A_1$ : que vaut son rang ?

> [!INDICATION]
> c) et d) Reprendre la relation de la question 6f et lire les coefficients diagonaux de
> ${}^t\!A_3A_3$ comme des sommes de carrés.

#### Solution

**a)** $f$ est un projecteur : $\mathbb{R}^n=\operatorname{Im} f\oplus\operatorname{Ker} f$, et
$f(x)=x$ pour tout $x\in\operatorname{Im} f$. Dans une base formée d'une base de
$\operatorname{Im} f$ ($r$ vecteurs) suivie d'une base de $\operatorname{Ker} f$, la matrice de $f$ est
$\begin{pmatrix}I_r&0\\0&0\end{pmatrix}$, de trace $r$. Toutes les matrices représentant $f$ sont
semblables, donc de même trace : **la trace de toute matrice représentant $f$ vaut $r$.** (L'argument
vaut pour un projecteur de rang quelconque.)

**b)** L'égalité $f\circ f=f$ s'écrit, par produit par blocs dans la base $C$ :

$$
\begin{pmatrix}A_1^2&0\\A_3A_1&0\end{pmatrix}=\begin{pmatrix}A_1&0\\A_3&0\end{pmatrix}
$$

donc **$A_1^2=A_1$**. D'après a), $\operatorname{tr}\big(\operatorname{Mat}_C(f)\big)=r$, et cette
trace vaut $\operatorname{tr}(A_1)$ : **$\operatorname{tr}(A_1)=r$**.

La matrice $A_1\in M_r(\mathbb{R})$ est celle d'un projecteur de $\mathbb{R}^r$, dont le rang est
égal à la trace d'après a) : $\operatorname{rg}(A_1)=r$. Donc $A_1$ est inversible, et en multipliant
$A_1^2=A_1$ par $A_1^{-1}$ :

$$
\boxed{A_1=I_r}
$$

**c)** D'après 6f et 9b, $D=I_r+{}^t\!A_3A_3$. Le coefficient diagonal d'indice $i$ de
${}^t\!A_3A_3$ est la somme des carrés des coefficients de la $i$-ième colonne de $A_3$. Les valeurs
propres non nulles de ${}^t\!AA$ sont les coefficients diagonaux $\lambda_1,\dots,\lambda_r$ de $D$ :

$$
\lambda_i=1+\sum_{k=1}^{n-r}\big[(A_3)_{k,i}\big]^2\geqslant 1
$$

La trace étant la même dans toute base, $\operatorname{tr}({}^t\!AA)=\operatorname{tr}(D)$, donc

$$
\boxed{\operatorname{tr}({}^t\!AA)=\lambda_1+\dots+\lambda_r\geqslant r}
$$

**d)** D'après le calcul précédent, $\operatorname{tr}({}^t\!AA)=r$ équivaut à la nullité de tous
les coefficients de $A_3$, c'est-à-dire à

$$
\operatorname{Mat}_C(f)=\begin{pmatrix}I_r&0\\0&0\end{pmatrix}
$$

- Si c'est le cas, $\operatorname{Im} f=\operatorname{Vect}(\varepsilon_1,\dots,\varepsilon_r)$ et
  $\operatorname{Ker} f=\operatorname{Vect}(\varepsilon_{r+1},\dots,\varepsilon_n)$ sont orthogonaux
  ($C$ est orthonormée) : $f$ est un projecteur orthogonal.
- Réciproquement, si $f$ est un projecteur orthogonal, sa matrice $A$ dans la base orthonormée $B_0$
  est symétrique, donc ${}^t\!AA=A^2=A$ et $\operatorname{tr}({}^t\!AA)=\operatorname{tr}(A)=r$.

**Tous les projecteurs orthogonaux vérifient $\operatorname{tr}({}^t\!AA)=r$, et ce sont les seuls
projecteurs pour lesquels cette égalité a lieu.**

> [!METHODE]
> Pour un projecteur, rang et trace coïncident. Avec $A_1^2=A_1$, cela force $A_1$ à être inversible,
> donc égale à l'identité.

### Question 10

> [!INDICATION]
> a) et b) $A$ et ${}^t\!A$ sont leurs propres inverses. Réécrire ${}^t\!AAX=\lambda X$ à l'aide de
> l'inverse de ${}^t\!AA$, puis utiliser la question 7c.

> [!INDICATION]
> d) D'après b), la liste des inverses des valeurs propres est un réarrangement de la liste
> elle-même. Calculer alors le carré du produit en appariant $1+\lambda_i$ et $1+\frac{1}{\lambda_i}$.

> [!INDICATION]
> e) Remonter les cas d'égalité, puis relier ${}^t\!AA=I_n$ et $A^2=I_n$. Pour l'orthogonalité de
> $E_1(f)$ et $E_{-1}(f)$, utiliser que $f$ est alors un endomorphisme symétrique.

#### Solution

Ici $A^2=I_n$.

**a)** $A$ est inversible, d'inverse $A$ ; de même ${}^t\!A\,{}^t\!A={}^t(A^2)=I_n$, donc ${}^t\!A$
est inversible, d'inverse ${}^t\!A$. Le produit ${}^t\!AA$ est donc inversible et

$$
\boxed{({}^t\!AA)^{-1}=A^{-1}\,({}^t\!A)^{-1}=A\,{}^t\!A}
$$

**b)** Soit $\lambda$ une valeur propre de ${}^t\!AA$ ; $\lambda\neq 0$ car ${}^t\!AA$ est
inversible. Pour toute colonne $X$ :

$$
\begin{aligned}
{}^t\!AA\,X=\lambda X&\iff X=\lambda\,A\,{}^t\!A\,X\\
&\iff A\,{}^t\!A\,X=\frac1\lambda X
\end{aligned}
$$

donc $E_\lambda({}^t\!AA)=E_{1/\lambda}(A\,{}^t\!A)$. Ce sous-espace n'est pas réduit à $\{0\}$ :
$\frac1\lambda$ est valeur propre de $A\,{}^t\!A$, donc de ${}^t\!AA$ d'après 7c, avec des
sous-espaces propres de même dimension. Finalement :

$$
\boxed{\dim E_\lambda({}^t\!AA)=\dim E_{1/\lambda}(A\,{}^t\!A)=\dim E_{1/\lambda}({}^t\!AA)}
$$

**c)** Pour $x>0$ :

$$
x+\frac1x-2=\frac{(x-1)^2}{x}\geqslant 0
$$

et cette quantité est nulle si, et seulement si, $x=1$. Donc $x+\frac1x\geqslant 2$, avec égalité
si, et seulement si, $x=1$.

**d)** Les $\lambda_i$ sont strictement positifs (6d et inversibilité). D'après b), l'application
$\lambda\mapsto\frac1\lambda$ échange les valeurs propres de ${}^t\!AA$ en respectant les dimensions
des sous-espaces propres : la liste $\left(\frac{1}{\lambda_1},\dots,\frac{1}{\lambda_n}\right)$ est
un réarrangement de $(\lambda_1,\dots,\lambda_n)$. Par conséquent

$$
\prod_{i=1}^n(1+\lambda_i)=\prod_{i=1}^n\left(1+\frac{1}{\lambda_i}\right)
$$

puis, avec c) :

$$
\begin{aligned}
\left(\prod_{i=1}^n(1+\lambda_i)\right)^2&=\prod_{i=1}^n(1+\lambda_i)\left(1+\frac{1}{\lambda_i}\right)\\
&=\prod_{i=1}^n\left(2+\lambda_i+\frac{1}{\lambda_i}\right)\\
&\geqslant 4^n
\end{aligned}
$$

Le produit étant positif :

$$
\boxed{\prod_{i=1}^n(1+\lambda_i)\geqslant 2^n}
$$

**e)** Dans le calcul précédent, chaque facteur $2+\lambda_i+\frac{1}{\lambda_i}$ est supérieur ou
égal à $4$. Il y a égalité si, et seulement si, chacun vaut $4$, c'est-à-dire $\lambda_i=1$ pour
tout $i$ (c). La matrice ${}^t\!AA$, diagonalisable, a alors $1$ pour seule valeur propre :
${}^t\!AA=I_n$. Comme $A^{-1}=A$, cela équivaut à ${}^t\!A=A$.

**L'égalité a lieu si, et seulement si, ${}^t\!AA=I_n$, c'est-à-dire si la matrice $A$ de la
symétrie est orthogonale (ou, ce qui revient au même ici, symétrique).**

*Lien avec les symétries orthogonales.* $f$ étant une symétrie,
$\mathbb{R}^n=E_1(f)\oplus E_{-1}(f)$.

- Si $A$ est symétrique, $f$ est un endomorphisme symétrique. Pour $x\in E_1(f)$ et $y\in E_{-1}(f)$,
  on a $\langle x\mid y\rangle=\langle f(x)\mid y\rangle=\langle x\mid f(y)\rangle=-\langle x\mid y\rangle$,
  donc $\langle x\mid y\rangle=0$ : $E_1(f)$ et $E_{-1}(f)$ sont orthogonaux.
- Réciproquement, si $E_1(f)$ et $E_{-1}(f)$ sont orthogonaux, on réunit une base orthonormée de
  chacun en une base orthonormée $B'$ de $\mathbb{R}^n$. La matrice $A'$ de $f$ dans $B'$ est
  diagonale à coefficients $\pm 1$. Avec $P$ orthogonale telle que $A=PA'\,{}^t\!P$, on obtient
  ${}^t\!AA=P\,A'^2\,{}^t\!P=I_n$.

**L'égalité correspond exactement au cas où $f$ est une symétrie orthogonale.**

> [!METHODE]
> Autre preuve de d) : l'appariement donne $\prod\lambda_i=1$, et $1+\lambda_i\geqslant 2\sqrt{\lambda_i}$
> pour tout $i$.

## Partie IV — Décomposition polaire

Construction de la racine carrée de ${}^t\!AA$ lorsque $A$ est inversible : existence puis unicité,
d'abord pour les endomorphismes, ensuite pour les matrices. La décomposition polaire en découle en
quelques lignes.

### Question 11

> [!INDICATION]
> Théorème spectral pour $s_f$, puis inversibilité de $A$ et question 6b pour exclure la valeur
> propre $0$.

> [!INDICATION]
> Un endomorphisme est déterminé par l'image d'une base ; lire la symétrie de $v$ sur sa matrice dans
> la base orthonormée $C$.

#### Solution

L'endomorphisme $s_f$ est symétrique (6c) : il existe une base orthonormée
$C=(\varepsilon_1,\dots,\varepsilon_n)$ de vecteurs propres de $s_f$, associés à des valeurs propres
$\lambda_1,\dots,\lambda_n$ positives ou nulles (6d). Comme $A$ est inversible,
$\operatorname{Ker}(s_f)=\operatorname{Ker} f=\{0\}$ (6b) : $0$ n'est pas valeur propre et
**$\lambda_i>0$ pour tout $i$.**

Un endomorphisme est défini de façon unique par les images des vecteurs d'une base : les relations
$v(\varepsilon_i)=\sqrt{\lambda_i}\,\varepsilon_i$ définissent un endomorphisme $v$ de $\mathbb{R}^n$.

- Sa matrice dans la base orthonormée $C$ est
  $\operatorname{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})$, qui est symétrique : $v$ est
  symétrique. Ses valeurs propres $\sqrt{\lambda_i}$ sont positives : $v\in S^+(\mathbb{R}^n)$.
- Pour tout $i$, $v^2(\varepsilon_i)=\lambda_i\varepsilon_i=s_f(\varepsilon_i)$ : $v^2$ et $s_f$
  coïncident sur une base, donc **$v^2=s_f$**.

### Question 12

> [!INDICATION]
> L'inclusion s'obtient en appliquant $w$ deux fois à un vecteur propre.

> [!INDICATION]
> Pour l'égalité, comparer des dimensions : $w$ est diagonalisable, et des valeurs propres positives
> distinctes ont des carrés distincts. La somme des dimensions de sous-espaces propres de $s_f$
> associés à des valeurs propres distinctes ne dépasse pas $n$.

#### Solution

*Inclusion.* Soit $\mu$ une valeur propre de $w$ et $x\in E_\mu(w)$. Alors
$s_f(x)=w(w(x))=\mu^2x$, donc **$E_\mu(w)\subset E_{\mu^2}(s_f)$**. En particulier $\mu^2$ est valeur
propre de $s_f$.

*Égalité.* $w$ est symétrique, donc diagonalisable : la somme des $\dim E_\mu(w)$, pour
$\mu\in\operatorname{Sp}(w)$, vaut $n$. Les valeurs propres de $w$ sont positives ou nulles, donc
deux valeurs propres distinctes de $w$ ont des carrés distincts. Les $E_{\mu^2}(s_f)$ sont ainsi des
sous-espaces propres de $s_f$ associés à des valeurs propres distinctes, et la somme de leurs
dimensions est au plus $n$ :

$$
n=\sum_{\mu\in\operatorname{Sp}(w)}\dim E_\mu(w)\leqslant\sum_{\mu\in\operatorname{Sp}(w)}\dim E_{\mu^2}(s_f)\leqslant n
$$

Toutes ces inégalités sont des égalités. Avec l'inclusion, on obtient pour toute valeur propre $\mu$
de $w$ :

$$
\boxed{E_\mu(w)=E_{\mu^2}(s_f)}
$$

*Spectre.* La somme des dimensions des $E_{\mu^2}(s_f)$ valant $n$, $s_f$ n'a pas d'autre valeur
propre que les $\mu^2$ : $\operatorname{Sp}(s_f)=\{\mu^2\mid\mu\in\operatorname{Sp}(w)\}$. Comme
$\mu\geqslant 0$, on a $\mu=\sqrt{\mu^2}$, d'où

$$
\boxed{\operatorname{Sp}(w)=\left\{\sqrt{\lambda}\mid\lambda\in\operatorname{Sp}(s_f)\right\}}
$$

> [!PIEGE]
> L'hypothèse $w\in S^+(\mathbb{R}^n)$ sert deux fois : $w$ est diagonalisable, et $\mu\mapsto\mu^2$
> est injective sur les réels positifs. Sans la positivité, $\mu$ et $-\mu$ donneraient le même carré
> et l'égalité des sous-espaces tomberait.

### Question 13

> [!INDICATION]
> L'existence est acquise. Pour l'unicité, la question 12 décrit l'action de $w$ sur chaque
> sous-espace propre de $s_f$ ; conclure avec la décomposition de $\mathbb{R}^n$ en somme directe de
> ces sous-espaces.

#### Solution

*Existence.* L'endomorphisme $v$ de la question 11 convient.

*Unicité.* Soit $w\in S^+(\mathbb{R}^n)$ tel que $w^2=s_f$. D'après la question 12, pour toute valeur
propre $\lambda$ de $s_f$, on a $E_\lambda(s_f)=E_{\sqrt{\lambda}}(w)$ : $w(x)=\sqrt{\lambda}\,x$ pour
tout $x\in E_\lambda(s_f)$. Comme $s_f$ est diagonalisable, $\mathbb{R}^n$ est la somme directe des
$E_\lambda(s_f)$, et $w$ est entièrement déterminé. **Il existe donc un unique $v\in S^+(\mathbb{R}^n)$
tel que $v^2=s_f$.**

*Matrice.* Soit $(\varepsilon'_1,\dots,\varepsilon'_n)$ une base orthonormée de vecteurs propres de
$s_f$, avec $s_f(\varepsilon'_i)=\lambda'_i\varepsilon'_i$. Alors
$\varepsilon'_i\in E_{\lambda'_i}(s_f)=E_{\sqrt{\lambda'_i}}(v)$, donc
$v(\varepsilon'_i)=\sqrt{\lambda'_i}\,\varepsilon'_i$ : **la matrice de $v$ dans cette base est
$\operatorname{diag}\big(\sqrt{\lambda'_1},\dots,\sqrt{\lambda'_n}\big)$, diagonale.**

### Question 14

> [!INDICATION]
> Traduire matriciellement la question 13 dans la base canonique, qui est orthonormée : endomorphisme
> symétrique et matrice symétrique se correspondent.

#### Solution

L'application qui à un endomorphisme associe sa matrice dans $B_0$ est une bijection de l'ensemble
des endomorphismes de $\mathbb{R}^n$ sur $M_n(\mathbb{R})$, compatible avec la composition. La base
$B_0$ étant orthonormée, un endomorphisme est symétrique si, et seulement si, sa matrice dans $B_0$
l'est, et tous deux ont les mêmes valeurs propres.

Ainsi une matrice $S$ vérifie $S\in S_n^+(\mathbb{R})$ et $S^2={}^t\!AA$ si, et seulement si,
l'endomorphisme $w$ canoniquement associé vérifie $w\in S^+(\mathbb{R}^n)$ et $w^2=s_f$, c'est-à-dire
$w=v$ (question 13). **Il existe donc une unique matrice $\sqrt{{}^t\!AA}\in S_n^+(\mathbb{R})$ de
carré ${}^t\!AA$ : la matrice de $v$ dans $B_0$.**

### Question 15

> [!INDICATION]
> Calculer ${}^t\Omega\,\Omega$ pour $\Omega=AS^{-1}$, avec la symétrie de $S^{-1}$ et $S^2={}^t\!AA$.

> [!INDICATION]
> Pour l'unicité, calculer ${}^t\!AA$ à partir d'une décomposition $A=\Omega'S'$ quelconque et
> invoquer la question 14.

#### Solution

Notons $S=\sqrt{{}^t\!AA}$. Ses valeurs propres $\sqrt{\lambda_i}$ sont strictement positives, donc
$S$ est inversible ; $S^{-1}$ est symétrique comme $S$. Posons $\Omega=AS^{-1}$ :

$$
\begin{aligned}
{}^t\Omega\,\Omega&=S^{-1}\,{}^t\!AA\,S^{-1}\\
&=S^{-1}S^2S^{-1}\\
&=I_n
\end{aligned}
$$

**$\Omega=A\big(\sqrt{{}^t\!AA}\big)^{-1}$ est orthogonale.**

*Existence.* $A=\Omega S$ avec $\Omega\in\mathcal{O}_n(\mathbb{R})$ et $S\in S_n^+(\mathbb{R})$.

*Unicité.* Si $A=\Omega'S'$ avec $\Omega'\in\mathcal{O}_n(\mathbb{R})$ et $S'\in S_n^+(\mathbb{R})$, alors

$$
{}^t\!AA={}^t\!S'\,{}^t\Omega'\,\Omega'\,S'=S'^2
$$

donc $S'=\sqrt{{}^t\!AA}=S$ par unicité (question 14), puis $\Omega'=AS^{-1}=\Omega$.

**Il existe un unique couple $(\Omega,S)\in\mathcal{O}_n(\mathbb{R})\times S_n^+(\mathbb{R})$ tel que
$A=\Omega S$.**

> [!METHODE]
> Analyse-synthèse : le calcul de ${}^t\!AA$ désigne le seul candidat possible, $S=\sqrt{{}^t\!AA}$ ;
> l'existence consiste à vérifier qu'il convient.

## Partie V — Application à la distance d'une matrice inversible à l'ensemble $\mathcal{O}_n(\mathbb{R})$

On calcule la distance de $A$ à $\mathcal{O}_n(\mathbb{R})$. L'invariance de la norme par
multiplication par une matrice orthogonale ramène le problème à une matrice diagonale, pour laquelle
le minimum est atteint en $I_n$.

### Question 16

> [!INDICATION]
> Propriété de la borne inférieure dans $\mathbb{R}$ : quelles sont les deux hypothèses à vérifier
> sur l'ensemble des distances ?

#### Solution

L'ensemble $\{\lVert M-V\rVert_2\mid V\in\mathcal{O}_n(\mathbb{R})\}$ est une partie de $\mathbb{R}$
non vide (car $I_n\in\mathcal{O}_n(\mathbb{R})$) et minorée par $0$. Elle admet donc une borne
inférieure : **$d(M)$ est bien définie.**

### Question 17

> [!INDICATION]
> Écrire les carrés des normes comme des traces et utiliser ${}^t\!RR=R\,{}^t\!R=I_n$, ainsi que
> $\operatorname{tr}(XY)=\operatorname{tr}(YX)$.

> [!INDICATION]
> Pour les bijections, exhiber la réciproque. Pour les distances, factoriser $R$ dans $RM-V$ et
> changer d'indice dans la borne inférieure.

#### Solution

*Normes.* Comme ${}^t\!RR=R\,{}^t\!R=I_n$ et $\operatorname{tr}(XY)=\operatorname{tr}(YX)$ :

$$
\begin{aligned}
\lVert RN\rVert_2^2&=\operatorname{tr}({}^t\!N\,{}^t\!RR\,N)\\
&=\operatorname{tr}({}^t\!NN)\\
&=\lVert N\rVert_2^2\\
\lVert NR\rVert_2^2&=\operatorname{tr}({}^t\!R\,{}^t\!NN\,R)\\
&=\operatorname{tr}({}^t\!NN\,R\,{}^t\!R)\\
&=\lVert N\rVert_2^2
\end{aligned}
$$

$$
\boxed{\lVert RN\rVert_2=\lVert NR\rVert_2=\lVert N\rVert_2}
$$

*Bijections.* Le produit de deux matrices orthogonales et l'inverse d'une matrice orthogonale sont
orthogonaux (si ${}^t\!UU=I_n$ et ${}^t\!VV=I_n$, alors ${}^t(UV)UV=I_n$, et $U^{-1}={}^t\!U$ vérifie
${}^t({}^t\!U)\,{}^t\!U=I_n$). Donc $V\mapsto VR^{-1}$ envoie $\mathcal{O}_n(\mathbb{R})$ dans
lui-même, de même que $V\mapsto VR$, et ces deux applications sont réciproques l'une de l'autre :
**$V\mapsto VR^{-1}$ est une bijection de $\mathcal{O}_n(\mathbb{R})$ sur lui-même.** De même
$V\mapsto R^{-1}V$ est une bijection, de réciproque $V\mapsto RV$.

*Distances.* Pour $V\in\mathcal{O}_n(\mathbb{R})$, d'après les égalités de normes :

$$
\lVert RM-V\rVert_2=\lVert R(M-R^{-1}V)\rVert_2=\lVert M-R^{-1}V\rVert_2
$$

Quand $V$ décrit $\mathcal{O}_n(\mathbb{R})$, $R^{-1}V$ décrit $\mathcal{O}_n(\mathbb{R})$ tout
entier. Les ensembles $\{\lVert RM-V\rVert_2\}$ et $\{\lVert M-V'\rVert_2\}$ sont donc égaux et ont la
même borne inférieure : $d(RM)=d(M)$. De même
$\lVert MR-V\rVert_2=\lVert (M-VR^{-1})R\rVert_2=\lVert M-VR^{-1}\rVert_2$ donne $d(MR)=d(M)$.

$$
\boxed{d(M)=d(RM)=d(MR)}
$$

> [!PIEGE]
> $\lVert NR\rVert_2=\lVert N\rVert_2$ demande $R\,{}^t\!R=I_n$ et $\operatorname{tr}(XY)=\operatorname{tr}(YX)$ :
> la trace n'est pas invariante par une permutation quelconque de trois facteurs.

### Question 18

> [!INDICATION]
> Enchaîner la question 17 avec les matrices orthogonales $\Omega$, $P$ et ${}^t\!P$.

#### Solution

On applique trois fois la question 17, avec les matrices orthogonales $\Omega$, $P$ et ${}^t\!P$ :

$$
\begin{aligned}
d(A)&=d(\Omega S)\\
&=d(S)\\
&=d(PD\,{}^t\!P)\\
&=d(D\,{}^t\!P)\\
&=d(D)
\end{aligned}
$$

$$
\boxed{d(A)=d(D)}
$$

### Question 19

> [!INDICATION]
> a) Regarder la transposée de $W$. b) Un réel est égal à son transposé ; pour la norme, utiliser
> ${}^t\!VV=I_n$, puis Cauchy-Schwarz dans $\mathbb{R}^n$.

> [!INDICATION]
> c) et d) Appliquer l'inégalité $\langle x-w(x)\mid x\rangle\geqslant 0$ à un vecteur propre, puis
> aux vecteurs de la base canonique.

> [!INDICATION]
> e) Relier la trace de $I_n-W$ à ses valeurs propres, toutes positives ou nulles.

#### Solution

**a)** ${}^t\!W=\frac12({}^t\!V+V)=W$ : $W$ est symétrique réelle, donc **diagonalisable**.

**b)** Soit $X$ la colonne de $x$. Le réel ${}^t\!X\,{}^t\!VX$ est égal à son transposé
${}^t\!XVX$, donc

$$
\langle w(x)\mid x\rangle={}^t\!XWX=\frac12\big({}^t\!XVX+{}^t\!X\,{}^t\!VX\big)={}^t\!XVX=\langle v(x)\mid x\rangle
$$

De plus $\lVert v(x)\rVert^2={}^t\!X\,{}^t\!VVX={}^t\!XX=\lVert x\rVert^2$ : **$\lVert v(x)\rVert=\lVert x\rVert$.**

Par l'inégalité de Cauchy-Schwarz :

$$
\lvert\langle w(x)\mid x\rangle\rvert=\lvert\langle v(x)\mid x\rangle\rvert\leqslant\lVert v(x)\rVert\,\lVert x\rVert=\lVert x\rVert^2
$$

et par conséquent

$$
\langle x-w(x)\mid x\rangle=\lVert x\rVert^2-\langle w(x)\mid x\rangle\geqslant 0
$$

**c)** Soit $\alpha$ une valeur propre de $I_n-W$ et $x\neq 0$ un vecteur propre associé :
$x-w(x)=\alpha x$. Alors $\langle x-w(x)\mid x\rangle=\alpha\lVert x\rVert^2\geqslant 0$ d'après b),
donc **$\alpha\geqslant 0$.**

**d)** On applique b) à $x=e_i$ : $\langle w(e_i)\mid e_i\rangle=w_{ii}$ et $\lVert e_i\rVert=1$,
donc **$1-w_{ii}\geqslant 0$.**

**e)** Si $W=I_n$, alors $w_{ii}=1$ pour tout $i$. Réciproquement, supposons $w_{ii}=1$ pour tout
$i$. Alors $\operatorname{tr}(I_n-W)=0$. Or $I_n-W$ est symétrique, donc diagonalisable, et sa trace
est la somme de ses valeurs propres (comptées dans une liste étendue), toutes positives ou nulles
d'après c). Elles sont donc toutes nulles, et une matrice diagonalisable dont la seule valeur propre
est $0$ est nulle : **$W=I_n$.**

> [!METHODE]
> Une matrice symétrique à valeurs propres positives ou nulles et de trace nulle est nulle : toutes
> ses valeurs propres sont nulles et elle est diagonalisable.

### Question 20

> [!INDICATION]
> a) Développer les deux carrés de normes avec le produit scalaire ; que vaut $\lVert V\rVert_2$ pour
> une matrice orthogonale ? Pour la seconde égalité, comparer les coefficients diagonaux de $V$ et de
> $W$.

> [!INDICATION]
> b) Écrire $(I_n-W\mid D)$ avec la formule de la question 4a et utiliser 19d.

> [!INDICATION]
> c) La question b) montre que la borne inférieure est atteinte. Pour l'unicité, exploiter le cas
> d'égalité d'une somme de termes positifs, la question 19e, puis calculer $\lVert V-I_n\rVert_2^2$.

#### Solution

On note $d_1,\dots,d_n>0$ les coefficients diagonaux de $D$.

**a)** Comme $V$ et $I_n$ sont orthogonales,
$\lVert V\rVert_2^2=\operatorname{tr}({}^t\!VV)=n=\lVert I_n\rVert_2^2$. En développant :

$$
\begin{aligned}
\lVert D-V\rVert_2^2-\lVert D-I_n\rVert_2^2&=\big(\lVert D\rVert_2^2-2(V\mid D)+n\big)-\big(\lVert D\rVert_2^2-2(I_n\mid D)+n\big)\\
&=2\,(I_n-V\mid D)
\end{aligned}
$$

D'après 4a, $(V\mid D)=\sum_{i=1}^n v_{ii}d_i$ puisque $D$ est diagonale ; de même
$(W\mid D)=\sum_{i=1}^n w_{ii}d_i$. Or $w_{ii}=\frac12(v_{ii}+v_{ii})=v_{ii}$, donc
$(V\mid D)=(W\mid D)$ :

$$
\boxed{\lVert D-V\rVert_2^2-\lVert D-I_n\rVert_2^2=2\,(I_n-V\mid D)=2\,(I_n-W\mid D)}
$$

**b)** D'après a) et 4a :

$$
\lVert D-V\rVert_2^2-\lVert D-I_n\rVert_2^2=2\sum_{i=1}^n(1-w_{ii})\,d_i\geqslant 0
$$

car $1-w_{ii}\geqslant 0$ (19d) et $d_i>0$.

**c)** *Valeur de $d(A)$.* D'après b), $\lVert D-V\rVert_2\geqslant\lVert D-I_n\rVert_2$ pour tout
$V\in\mathcal{O}_n(\mathbb{R})$, et $I_n\in\mathcal{O}_n(\mathbb{R})$ : la borne inférieure est
atteinte en $I_n$, donc $d(D)=\lVert D-I_n\rVert_2$. Avec la question 18, $d(A)=\lVert D-I_n\rVert_2$.
Enfin $S-I_n=P(D-I_n)\,{}^t\!P$ avec $S=\sqrt{{}^t\!AA}$ (question 15), donc
$\lVert S-I_n\rVert_2=\lVert D-I_n\rVert_2$ d'après la question 17 :

$$
\boxed{d(A)=\lVert D-I_n\rVert_2=\left\lVert\sqrt{{}^t\!AA}-I_n\right\rVert_2}
$$

*Unicité.* Soit $V\in\mathcal{O}_n(\mathbb{R})$ tel que $\lVert D-V\rVert_2=d(A)$. Alors
$\sum_{i=1}^n(1-w_{ii})d_i=0$ : cette somme de termes positifs ou nuls est nulle, donc chaque terme
est nul, et $w_{ii}=1$ pour tout $i$ puisque $d_i>0$. D'après 19e, $W=I_n$. Par suite
$\operatorname{tr}(V)=\operatorname{tr}(W)=n$ et

$$
\begin{aligned}
\lVert V-I_n\rVert_2^2&=\lVert V\rVert_2^2-2\operatorname{tr}(V)+\lVert I_n\rVert_2^2\\
&=n-2n+n\\
&=0
\end{aligned}
$$

donc $V=I_n$. **$I_n$ est l'unique élément $V$ de $\mathcal{O}_n(\mathbb{R})$ tel que
$d(A)=\lVert D-V\rVert_2$.**

> [!METHODE]
> Conséquence : la matrice orthogonale la plus proche de $A$ est le facteur $\Omega$ de sa
> décomposition polaire, car $\lVert A-\Omega\rVert_2=\lVert\Omega(S-I_n)\rVert_2=d(A)$. Avec
> $\lambda_1,\dots,\lambda_n$ les valeurs propres de ${}^t\!AA$, on a aussi
> $d(A)^2=\sum_{i=1}^n\big(\sqrt{\lambda_i}-1\big)^2$.

## Bilan

- **Méthodes à retenir** : l'identité ${}^t\!X({}^t\!AA)X=\lVert AX\rVert^2$ (noyau, rang et signe
  des valeurs propres de ${}^t\!AA$) ; le passage de $A$ à ${}^t\!A$ pour échanger $s_f$ et $\tau_f$ ;
  les arguments de dimension pour comparer des sous-espaces propres (7c, 12) ; le schéma existence,
  localisation, point critique pour un extremum sous contrainte (8) ; l'analyse-synthèse pour les
  questions d'existence et d'unicité (13, 15, 20c).
- **Prérequis à revoir** : théorème spectral et bases orthonormées de vecteurs propres, matrices
  orthogonales, projecteurs et symétries, propriétés de la trace, inégalité de Cauchy-Schwarz,
  fonctions continues sur un fermé borné, extremum sous contrainte linéaire.
- **Résultats classiques transposables** : $\operatorname{Ker}({}^t\!AA)=\operatorname{Ker}(A)$ ;
  ${}^t\!AA$ et $A\,{}^t\!A$ ont les mêmes valeurs propres ; inégalité entre moyenne géométrique et
  moyenne arithmétique (question 8) ; racine carrée d'une matrice symétrique à valeurs propres
  positives ; décomposition polaire $A=\Omega S$ ; distance à $\mathcal{O}_n(\mathbb{R})$, égale à
  $\left\lVert\sqrt{{}^t\!AA}-I_n\right\rVert_2$ et atteinte en $\Omega$.
