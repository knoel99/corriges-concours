# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/473cd9facf869c492fbdce4962a0ebc654efe277#diff-ea2ba7c69a823e09b0cfda0d0b0bfdf719ac14f0acbcc1e1282de881d23413ff) |

## Présentation du sujet

Épreuve de Mathématiques B/L (ESSEC-HEC) du concours BCE, filière littéraire B/L (programme ENS B/L), session 2023. L’épreuve du 2 mai 2023 (code 284) comporte quatre exercices en sept pages. La durée est de quatre heures, sans calculatrice.

- **Exercice 1.** L’étude d’une fonction paire prépare le calcul d’une fonction de répartition. Le passage à la valeur absolue, puis au carré, permet de retrouver une loi usuelle.
- **Exercice 2.** On projette d’abord sur un plan de $\mathbb R^3$, puis sur une droite de $\mathbb R^n$. La dernière partie permet de reconnaître une projection orthogonale à partir d’une inégalité de normes.
- **Exercice 3.** Deux suites d’intégrales donnent la somme des inverses des carrés. Un calcul de reste relie ensuite une somme alternée à une intégrale logarithmique.
- **Exercice 4.** On étudie les covariances de sommes partielles de variables de Poisson indépendantes. Une factorisation matricielle permet de minorer une variance.

Les premières questions de chaque exercice reposent sur des calculs courts. Garder du temps pour les intégrations par parties de l’exercice 3 et les dernières inégalités de l’exercice 4. Si la récurrence de l’exercice 3 résiste, on peut commencer sa deuxième partie en utilisant la limite obtenue à la fin de la première.

## Exercice 1

On étudie la fonction définie pour tout réel $x$ par

$$
f(x)=\frac{|x|}{2}e^{-x^2/2}.
$$

### Question 1 (a)

> [!INDICATION]
> Utiliser l’expression avec la valeur absolue pour traiter tous les réels à la fois.

#### Solution

La valeur absolue est continue sur $\mathbb R$. La fonction $x\mapsto e^{-x^2/2}$ l’est aussi par composition d’un polynôme et de l’exponentielle. Par produit, **$f$ est continue sur $\mathbb R$**, y compris en $0$.

### Question 1 (b)

> [!INDICATION]
> Observer séparément l’effet du changement de signe sur les deux facteurs.

#### Solution

Pour tout réel $x$, on a $|-x|=|x|$ et $(-x)^2=x^2$. Ainsi $f(-x)=f(x)$, donc **$f$ est paire**.

### Question 1 (c)

> [!INDICATION]
> Former le taux d’accroissement en $0$, puis distinguer les deux signes de l’accroissement.

#### Solution

Comme $f(0)=0$, pour $h\ne 0$,

$$
\frac{f(h)-f(0)}{h}=\frac{|h|}{2h}e^{-h^2/2}.
$$

L’exponentielle tend vers $1$, tandis que $|h|/h$ vaut $-1$ à gauche et $1$ à droite. On trouve donc

$$
\boxed{\begin{aligned}
f'_{-}(0)&=-\frac12,\\
f'_{+}(0)&=\frac12.
\end{aligned}}
$$

Les deux limites sont distinctes, donc **$f$ n’est pas dérivable en $0$**.

> [!PIEGE]
> La dérivée en $0$ d’une fonction paire vaut zéro si elle existe. La parité seule ne garantit pas son existence.

### Question 2 (a)

> [!INDICATION]
> Sur la demi-droite positive, remplacer la valeur absolue par son argument et dériver le produit pour $x>0$.

> [!INDICATION]
> Pour la limite à l’infini, comparer la croissance de l’exponentielle à celle d’une puissance de son argument.

#### Solution

Pour $x>0$, la règle du produit donne

$$
f'(x)=\frac{1-x^2}{2}e^{-x^2/2}.
$$

Le signe est celui de $1-x^2$. En $0$, la limite à droite vaut $f(0)=0$ par continuité. En $+\infty$, $f(x)$ tend vers $0$ par croissances comparées. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 0 && 1 && +\infty \\ \hline
f'(x) & \text{non définie} & + & 0 & - & \\ \hline
f(x) & 0 & \nearrow & \dfrac{1}{2\sqrt e} & \searrow & 0
\end{array}
$$

Sur $[0,+\infty[$, le **minimum** vaut $0$ et est atteint à l’origine. Le **maximum** vaut $1/(2\sqrt e)$ et est atteint en $1$.

### Question 2 (b)

> [!INDICATION]
> Placer le sommet de la branche droite et la demi-tangente à l’origine avant d’utiliser la parité.

#### Solution

Dans un repère orthonormé, la courbe est **symétrique par rapport à l’axe des ordonnées**. Ses deux sommets, de coordonnées $(-1,1/(2\sqrt e))$ et $(1,1/(2\sqrt e))$, ont une tangente horizontale. À l’origine, les demi-tangentes ont pour équations $y=-x/2$ à gauche et $y=x/2$ à droite. L’axe des abscisses est asymptote aux deux infinis.

```text
                                     ↑ f(x)
                                1/2 ─┤
                   _..───●───.._     │     _..───●───.._
________...───'''''             '─·._│_.·─'             '''''───...________
─┬───────────┬───────────┬───────────●───────────┬───────────┬───────────┬─→ x
-3          -2          -1           0           1           2           3
```

### Question 2 (c)

> [!INDICATION]
> Identifier la fonction intérieure dans l’exponentielle et calculer sa dérivée.

#### Solution

La dérivée de $x\mapsto -x^2/2$ est $x\mapsto -x$. En posant $g(x)=e^{-x^2/2}$, la règle de dérivation d’une composée donne sur $\mathbb R$

$$
\boxed{g'(x)=-xe^{-x^2/2}}.
$$

### Question 2 (d)

> [!INDICATION]
> Vérifier le signe et la régularité de $f$. Utiliser la parité pour ne calculer qu’une intégrale sur la demi-droite positive.

> [!INDICATION]
> Sur cette demi-droite, comparer $f$ à la dérivée obtenue en 2 (c).

#### Solution

La fonction $f$ est continue et positive ou nulle. Pour $a>0$, la question 2 (c) donne

$$
\begin{aligned}
\int_0^a f(t)\,dt
&=-\frac12\int_0^a g'(t)\,dt\\
&=\frac12\left(1-e^{-a^2/2}\right)
\xrightarrow[a\to+\infty]{}\frac12.
\end{aligned}
$$

Par parité, l’intégrale sur $]-\infty,0]$ converge aussi et vaut $1/2$. Ainsi $\int_{-\infty}^{+\infty} f(t)\,dt=1$ et **$f$ est une densité de probabilité sur $\mathbb R$**.

### Question 3 (a)

> [!INDICATION]
> L’existence de l’espérance est admise. Quelle est la parité de l’intégrande qui la définit ?

#### Solution

Soit $X$ de densité $f$. L’existence de son espérance étant admise, les intégrales de $t f(t)$ sur les deux demi-droites sont finies. Comme cette fonction est impaire, leurs valeurs sont opposées. Ainsi $\boxed{\mathbb E(X)=0}$.

### Question 3 (b)

> [!INDICATION]
> Pour $x\le 0$, intégrer la densité entre $-\infty$ et $x$. Pour $x>0$, partir de la probabilité déjà accumulée en $0$.

#### Solution

Pour $x\le 0$, on a $f(t)=g'(t)/2$ pour tout $t\le x$. Comme $g(t)$ tend vers zéro en $-\infty$, on obtient

$$
\begin{aligned}
F_X(x)&=\int_{-\infty}^{x}f(t)\,dt\\
&=\frac{g(x)}{2}.
\end{aligned}
$$

Pour $x>0$, on ajoute à $F_X(0)=1/2$ l’intégrale sur $[0,x]$ calculée en 2 (d). Finalement,

$$
\boxed{F_X(x)=
\begin{cases}
\dfrac12 e^{-x^2/2} & \text{si } x\le 0,\\[4pt]
1-\dfrac12 e^{-x^2/2} & \text{si } x>0.
\end{cases}}
$$

> [!METHODE]
> Vérifier que les deux expressions se raccordent en zéro et que les limites aux deux infinis valent respectivement $0$ et $1$.

### Question 3 (c)

> [!INDICATION]
> Comparer $3/4$ à $F_X(0)$ pour choisir la branche à inverser. Interpréter ensuite la probabilité obtenue.

#### Solution

Puisque $F_X$ est croissante et $F_X(0)=1/2$, toute solution est strictement positive. Sur cette demi-droite,

$$
\begin{aligned}
F_X(x)=\frac34
&\iff e^{-x^2/2}=\frac12\\
&\iff x^2=2\ln 2.
\end{aligned}
$$

La solution unique $\boxed{x=\sqrt{2\ln 2}}$ est le **troisième quartile de $X$**. On a donc $\mathbb P(X\le\sqrt{2\ln 2})=3/4$.

### Question 4 (a)

> [!INDICATION]
> Peut-on avoir $|X|\le x$ si $x<0$ ? Dans l’autre cas, traduire l’événement par un encadrement de $X$.

#### Solution

Posons $T=|X|$. Pour $x<0$, l’événement $\{T\le x\}$ est vide. Pour $x\ge 0$, comme $X$ possède une densité, $\mathbb P(X=-x)=0$. Ainsi

$$
\begin{aligned}
F_T(x)&=\mathbb P(-x\le X\le x)\\
&=F_X(x)-F_X(-x).
\end{aligned}
$$

Avec la question 3 (b), y compris $F_X(0)=1/2$, il vient

$$
\boxed{F_T(x)=\begin{cases}
0 & \text{si }x<0,\\
1-e^{-x^2/2} & \text{si }x\ge 0.
\end{cases}}
$$

### Question 4 (b)

> [!INDICATION]
> Dériver la fonction de répartition sur les deux demi-droites ouvertes et choisir une valeur de la densité au point de raccord.

#### Solution

La fonction $F_T$ est continue en $0$ et de classe $\mathcal C^1$ de part et d’autre. Sa dérivée tend vers $0$ à gauche et à droite de l’origine. On peut donc choisir la densité continue

$$
\boxed{f_T(x)=\begin{cases}
0 & \text{si }x\le 0,\\
xe^{-x^2/2} & \text{si }x>0.
\end{cases}}
$$

### Question 4 (c)

> [!INDICATION]
> Écrire l’intégrale qui définit l’espérance de $T$. Isoler un facteur dont la primitive est donnée par 2 (c).

> [!INDICATION]
> Intégrer par parties sur un segment, puis reconnaître la moitié d’une intégrale liée à la loi normale centrée réduite.

#### Solution

Comme $T\ge 0$, son espérance est finie si et seulement si l’intégrale de $t^2e^{-t^2/2}$ sur $[0,+\infty[$ converge.

Pour $a>0$, on intègre par parties sur $[0,a]$ en dérivant $t$. On utilise la primitive de $te^{-t^2/2}$ obtenue en 2 (c), ce qui donne

$$
\int_0^a t^2e^{-t^2/2}\,dt
=-ae^{-a^2/2}+\int_0^a e^{-t^2/2}\,dt.
$$

Le premier terme tend vers $0$ par croissances comparées. Par parité et normalisation de la densité de la loi normale centrée réduite, la seconde intégrale tend vers $\sqrt{2\pi}/2$. La limite est finie, donc **$T$ admet une espérance** et

$$
\boxed{\mathbb E(T)=\sqrt{\frac{\pi}{2}}}.
$$

> [!PIEGE]
> La valeur $\sqrt{2\pi}$ correspond à l’intégrale sur toute la droite. Ici, $T$ ne prend que des valeurs positives ou nulles.

### Question 4 (d)

> [!INDICATION]
> Utiliser le signe de $T$ pour exprimer la fonction de répartition de $T^2$ à l’aide de celle de $T$.

> [!INDICATION]
> Dans la fonction de répartition obtenue, repérer le coefficient de la variable dans l’exposant.

#### Solution

Pour $y<0$, on a $F_{T^2}(y)=0$. Pour $y\ge 0$, la positivité de $T$ et la question 4 (a) donnent

$$
\begin{aligned}
F_{T^2}(y)&=\mathbb P(T\le\sqrt y)\\
&=1-e^{-y/2}.
\end{aligned}
$$

On reconnaît **la loi exponentielle de paramètre $1/2$**. Son espérance existe et vaut l’inverse du paramètre, donc $\boxed{\mathbb E(T^2)=2}$.

### Question 4 (e)

> [!INDICATION]
> Comparer $X^2$ et $T^2$ avant d’appliquer la formule de la variance à chacune des deux variables.

#### Solution

Comme $X^2=T^2$, $X$ et $T$ admettent un moment d’ordre deux fini d’après 4 (d). Les deux variances existent et les espérances obtenues en 3 (a) et 4 (c) donnent

$$
\begin{aligned}
\mathbb V(X)&=\mathbb E(X^2)-\mathbb E(X)^2\\
&=\boxed{2},\\
\mathbb V(T)&=\mathbb E(T^2)-\mathbb E(T)^2\\
&=\boxed{2-\frac{\pi}{2}}.
\end{aligned}
$$

> [!METHODE]
> Le passage à la valeur absolue conserve le second moment. La différence des variances provient entièrement des carrés des espérances.

## Exercice 2

On munit $\mathbb R^n$ du produit scalaire canonique $\langle\cdot,\cdot\rangle$ et de la norme associée $\|\cdot\|$.

## Partie 1

Dans $\mathbb R^3$, on considère l’ensemble $F$ d’équation $x+2y+z=0$. On pose $u=(1,0,-1)$, $v=(-1,1,-1)$ et $w=(1,2,1)$.

On note $p_F$ la projection orthogonale sur $F$.

### Question 1

> [!INDICATION]
> Reconnaître le noyau d’une application linéaire et déterminer le rang de celle-ci.

#### Solution

L’application linéaire $\ell\colon(x,y,z)\mapsto x+2y+z$ de $\mathbb R^3$ dans $\mathbb R$ est surjective puisque $\ell(t,0,0)=t$ pour tout réel $t$.

Son noyau $F$ est donc un **sous-espace vectoriel de $\mathbb R^3$**. Par le théorème du rang,

$$
\boxed{\dim F=3-1=2}.
$$

### Question 2 (a)

> [!INDICATION]
> Vérifier d’abord l’appartenance au plan. Quelle propriété d’une famille orthogonale permet ensuite de conclure ?

#### Solution

On a $\ell(u)=1-1=0$ et $\ell(v)=-1+2-1=0$. De plus, $\langle u,v\rangle=-1+1=0$. Ces deux vecteurs orthogonaux et non nuls sont libres. Comme $\dim F=2$, **$(u,v)$ est une base orthogonale de $F$**.

### Question 2 (b)

> [!INDICATION]
> Écrire l’équation du plan à l’aide d’un produit scalaire.

#### Solution

Pour tout $X=(x,y,z)$, on a $\langle X,w\rangle=x+2y+z$. Ainsi $w$ appartient à $F^\perp$.

Comme $w\ne 0$ et $\dim F^\perp=3-2=1$, **$(w)$ est une base de $F^\perp$**.

### Question 2 (c)

> [!INDICATION]
> Quelle opération donne une norme égale à $1$ sans modifier les directions ?

#### Solution

Les trois vecteurs sont deux à deux orthogonaux. Leurs normes au carré valent respectivement $2$, $3$ et $6$. En prenant

$$
\boxed{(\alpha,\beta,\gamma)=
\left(\frac1{\sqrt2},\frac1{\sqrt3},\frac1{\sqrt6}\right)},
$$

on obtient une famille orthonormée de trois vecteurs de $\mathbb R^3$, donc une base orthonormée $\mathcal B=(\alpha u,\beta v,\gamma w)$.

### Question 2 (d)

> [!INDICATION]
> Dans une base orthonormée, quel produit scalaire donne la première coordonnée d’un vecteur ?

#### Solution

Les coordonnées de $e_1=(1,0,0)$ dans $\mathcal B$ sont ses produits scalaires avec les vecteurs de cette base, donc les premières composantes de ces vecteurs dans la base canonique. Ainsi

$$
\boxed{[e_1]_{\mathcal B}=
\begin{pmatrix}1/\sqrt2\\-1/\sqrt3\\1/\sqrt6\end{pmatrix}}.
$$

### Question 3 (a)

> [!INDICATION]
> Pour projeter sur le plan, retirer la composante suivant sa normale.

> [!INDICATION]
> Écrire $p_F(X)=X-tw$ et déterminer $t$ en utilisant l’appartenance de $p_F(X)$ à $F$.

#### Solution

La différence $X-p_F(X)$ est un multiple $tw$ de $w$. Comme $\langle p_F(X),w\rangle=0$, on a $t=\langle X,w\rangle/\|w\|^2$. Ainsi

$$
p_F(x,y,z)=(x,y,z)-\frac{x+2y+z}{6}(1,2,1).
$$

En regroupant les coefficients de $x,y,z$ dans chaque composante, on trouve dans la base canonique

$$
\boxed{A=\frac16
\begin{pmatrix}
5&-2&-1\\
-2&2&-2\\
-1&-2&5
\end{pmatrix}}.
$$

> [!PIEGE]
> Le vecteur $w$ n’est pas unitaire. C’est le carré de sa norme qui intervient au dénominateur lorsqu’on cherche le coefficient de $w$.

### Question 3 (b)

> [!INDICATION]
> Quels vecteurs de $\mathcal B$ appartiennent au plan ? Lequel est orthogonal au plan ?

#### Solution

La projection fixe les deux premiers vecteurs de $\mathcal B$ et annule le troisième. Sa matrice dans $\mathcal B$ est donc

$$
\boxed{\Delta=\begin{pmatrix}
1&0&0\\0&1&0\\0&0&0
\end{pmatrix}}.
$$

### Question 3 (c)

> [!INDICATION]
> Chercher les colonnes de $P$ en écrivant la relation demandée sous la forme $AP=P\Delta$.

#### Solution

En plaçant en colonnes les vecteurs de $\mathcal B$ écrits dans la base canonique, on obtient

$$
\boxed{P=\begin{pmatrix}
1/\sqrt2&-1/\sqrt3&1/\sqrt6\\
0&1/\sqrt3&2/\sqrt6\\
-1/\sqrt2&-1/\sqrt3&1/\sqrt6
\end{pmatrix}}.
$$

Ces colonnes forment une base, donc $P$ est inversible. D’après la question 3 (b), $AP=P\Delta$, d’où $\boxed{A=P\Delta P^{-1}}$.

> [!METHODE]
> Pour retrouver les coordonnées de $e_1$ de la question 2 (d), lire la première colonne de $P^{-1}$. Les colonnes de $P$ étant orthonormées, on a $P^TP=I_3$. Il suffit donc de transposer la première ligne de $P$.

### Question 3 (d)

> [!INDICATION]
> Chercher un vecteur non nul du noyau.

#### Solution

Comme $p_F(w)=0$ avec $w\ne 0$, **$A$ n’est pas inversible**.

### Question 3 (e)

> [!INDICATION]
> Lire les valeurs propres sur $\Delta$, puis identifier les vecteurs fixés et les vecteurs annulés.

#### Solution

La question 3 (c) montre que **$A$ est diagonalisable**. Ses seules valeurs propres sont les coefficients diagonaux de $\Delta$, soit $1$ et $0$.

Les vecteurs fixés par $p_F$ sont ceux de $F$ et les vecteurs annulés sont ceux de $F^\perp$. En identifiant les vecteurs à leurs colonnes dans la base canonique, on obtient

$$
\begin{aligned}
E_1(A)&=F=\operatorname{Vect}(u,v),\\
E_0(A)&=F^\perp=\operatorname{Vect}(w).
\end{aligned}
$$

Les bases correspondantes sont donc **$(u,v)$ et $(w)$**, d’après les questions 2 (a) et 2 (b).

### Question 4

> [!INDICATION]
> Décomposer $x$ en son projeté et le vecteur qui le relie à ce projeté.

> [!INDICATION]
> Pour prouver que le quotient a un maximum, chercher un vecteur non nul que la projection laisse fixe.

#### Solution

Le $n$ de l’énoncé vaut ici $3$, comme au début de la partie 1. Par orthogonalité de $p_F(x)$ et de $x-p_F(x)$, le théorème de Pythagore donne

$$
\|x\|^2=\|p_F(x)\|^2+\|x-p_F(x)\|^2.
$$

Ainsi $\|p_F(x)\|\leq\|x\|$ pour tout $x$. Le vecteur $u$ est non nul et vérifie $p_F(u)=u$. Le quotient est donc majoré par $1$ et atteint cette borne en $u$, d’où

$$
\boxed{\max_{x\in\mathbb R^3\setminus\{0\}}
\frac{\|p_F(x)\|}{\|x\|}=1}.
$$

## Partie 2

On revient à $n\geq 2$ quelconque. Soit $v$ un vecteur unitaire de $\mathbb R^n$. On pose $D=\operatorname{Vect}(v)$ et $\varphi(x)=\langle x,v\rangle v$.

### Question 1 (a)

> [!INDICATION]
> Dans le produit scalaire, quel argument dépend du vecteur auquel on applique $\varphi$ ?

#### Solution

Pour $x,y\in\mathbb R^n$ et $a,b\in\mathbb R$, la linéarité du produit scalaire en sa première variable donne

$$
\begin{aligned}
\varphi(ax+by)&=(a\langle x,v\rangle+b\langle y,v\rangle)v\\
&=a\varphi(x)+b\varphi(y).
\end{aligned}
$$

Ses valeurs appartenant à $\mathbb R^n$, **$\varphi$ est un endomorphisme de $\mathbb R^n$**.

### Question 1 (b)

> [!INDICATION]
> Observer la direction de chaque image, puis calculer $\varphi(v)$.

#### Solution

Toute image est colinéaire à $v$. Or $\varphi(v)=\|v\|^2v=v$, donc $\boxed{\operatorname{Im}(\varphi)=D}$. Par linéarité, $\varphi$ fixe chaque vecteur de son image. Ainsi $\varphi^2=\varphi$, ce qui prouve que **$\varphi$ est une projection**.

### Question 1 (c)

> [!INDICATION]
> Caractériser les vecteurs envoyés sur le vecteur nul par $\varphi$.

#### Solution

Puisque $v$ est non nul, l’égalité $\varphi(x)=0$ équivaut à $\langle x,v\rangle=0$. La projection $\varphi$ a donc pour noyau $D^\perp$, ce qui en fait **la projection orthogonale sur $D$**.

### Question 1 (d)

> [!INDICATION]
> Réunir une base de l’image et une base du noyau. Comment $\varphi$ agit-elle sur chacun de leurs vecteurs ?

#### Solution

Sur $D$, l’application $\varphi$ agit comme l’identité. Elle s’annule sur $D^\perp$. Ces deux espaces sont supplémentaires et de dimensions respectives $1$ et $n-1$, toutes deux strictement positives.

La réunion de leurs bases donne une base de vecteurs propres. Ainsi **$\varphi$ est diagonalisable**, de seules valeurs propres $1$ et $0$, avec

$$
\boxed{\begin{aligned}
E_1(\varphi)&=D,\\
E_0(\varphi)&=D^\perp.
\end{aligned}}
$$

### Question 1 (e)

> [!INDICATION]
> Comparer la valeur absolue du produit scalaire au produit des normes.

#### Solution

Comme $\|v\|=1$, l’inégalité de Cauchy-Schwarz donne

$$
\begin{aligned}
\|\varphi(x)\|&=|\langle x,v\rangle|\\
&\leq\|x\|\,\|v\|\\
&=\|x\|.
\end{aligned}
$$

### Question 1 (f)

> [!INDICATION]
> Tester le quotient en un vecteur unitaire de l’image.

#### Solution

Pour $x\ne 0$, la question 1 (e) majore le quotient par $1$. Comme $\varphi(v)=v$ et $v\ne 0$, cette borne est atteinte. Ainsi

$$
\boxed{\max_{x\in\mathbb R^n\setminus\{0\}}
\frac{\|\varphi(x)\|}{\|x\|}=1}.
$$

### Question 2 (a)

> [!INDICATION]
> Décomposer $x$ selon $D$ et $D^\perp$ et suivre séparément ses deux composantes.

#### Solution

L’application $s=2\varphi-\mathrm{Id}$ est linéaire. Écrivons $x=d+h$ avec $d\in D$ et $h\in D^\perp$. Comme $\varphi(x)=d$, on obtient

$$
\boxed{s(d+h)=d-h}.
$$

Ainsi $s$ est **la symétrie par rapport à $D$ parallèlement à $D^\perp$**. En particulier, $s^2=\mathrm{Id}$.

### Question 2 (b)

> [!INDICATION]
> Réutiliser la base de vecteurs propres de la question 1 (d).

#### Solution

D’après la question 2 (a), $s$ fixe les vecteurs de $D$ et change en leurs opposés ceux de $D^\perp$. Ces deux espaces non nuls étant supplémentaires, les seules valeurs propres sont **$1$ et $-1$**, avec

$$
\boxed{\begin{aligned}
E_1(s)&=D,\\
E_{-1}(s)&=D^\perp.
\end{aligned}}
$$

### Question 2 (c)

> [!INDICATION]
> Comparer les carrés des normes de $d+h$ et de $d-h$.

#### Solution

Pour $x=d+h$ décomposé comme en 2 (a), les vecteurs $d$ et $h$ sont orthogonaux. Le théorème de Pythagore donne

$$
\begin{aligned}
\|s(x)\|^2&=\|d-h\|^2\\
&=\|d\|^2+\|h\|^2\\
&=\|d+h\|^2\\
&=\|x\|^2.
\end{aligned}
$$

Les normes étant positives ou nulles, $\boxed{\|s(x)\|=\|x\|}$.

> [!PIEGE]
> La relation $s^2=\mathrm{Id}$ seule ne garantit pas la conservation des normes. C’est l’orthogonalité des deux composantes qui annule le terme croisé.

## Partie 3

Soit $H$ un sous-espace de $\mathbb R^n$ de dimension $r$ avec $1\leq r\leq n-1$. On note $p_H$ la projection orthogonale sur $H$.

### Question 1 (a)

> [!INDICATION]
> Reprendre l’identité de Pythagore de la partie 1, question 4, et identifier le terme qui doit s’annuler pour obtenir l’égalité.

#### Solution

Comme $p_H(x)\in H$ et $x-p_H(x)\in H^\perp$, on a

$$
\|x\|^2-\|p_H(x)\|^2=\|x-p_H(x)\|^2\geq 0.
$$

Ainsi $\boxed{\|p_H(x)\|\leq\|x\|}$. L’égalité équivaut à $x=p_H(x)$, donc à **$x\in H$**, y compris le vecteur nul.

### Question 1 (b)

> [!INDICATION]
> Quelle hypothèse sur $r$ permet d’utiliser le cas d’égalité avec un dénominateur non nul ?

#### Solution

Pour $x\ne 0$, le quotient est majoré par $1$. Puisque $r\geq 1$, il existe un vecteur non nul de $H$, en lequel la borne est atteinte d’après la question 1 (a). Par conséquent,

$$
\boxed{\max_{x\in\mathbb R^n\setminus\{0\}}
\frac{\|p_H(x)\|}{\|x\|}=1}.
$$

### Question 2 (a)

> [!INDICATION]
> Appliquer $p$ au second vecteur du produit scalaire en utilisant la définition d’une projection.

#### Solution

Soit $p$ une projection sur $H$ vérifiant $\|p(y)\|\leq\|y\|$ pour tout $y\in\mathbb R^n$.

Puisque $p^2=p$, on a $p(p(x)-x)=0$. Le vecteur $p(x)-x$ appartient donc à $\ker p$. Pour $x\in(\ker p)^\perp$, il vient

$$
\boxed{\langle x,p(x)-x\rangle=0}.
$$

### Question 2 (b)

> [!INDICATION]
> Pour $x\in(\ker p)^\perp$, décomposer $p(x)$ en utilisant les deux vecteurs de la question 2 (a).

> [!INDICATION]
> Comparer le carré de sa norme à la majoration donnée, puis comparer les dimensions de $(\ker p)^\perp$ et de $H$.

#### Solution

Soit $x\in(\ker p)^\perp$. La question 2 (a) permet d’appliquer le théorème de Pythagore à $p(x)=x+(p(x)-x)$. L’hypothèse donne alors

$$
\begin{aligned}
\|x\|^2+\|p(x)-x\|^2&=\|p(x)\|^2\\
&\leq\|x\|^2.
\end{aligned}
$$

Ainsi $p(x)=x$, donc $(\ker p)^\perp\subset H$. Or, par le théorème du rang,

$$
\begin{aligned}
\dim\bigl((\ker p)^\perp\bigr)&=n-\dim\ker p\\
&=\dim\operatorname{Im}p\\
&=r.
\end{aligned}
$$

L’inclusion est donc une égalité. On en déduit $\ker p=H^\perp$. Ainsi **$p$ est la projection orthogonale sur $H$**, soit $\boxed{p=p_H}$.

> [!PIEGE]
> Pour une projection quelconque, on sait que $x-p(x)$ appartient au noyau. Affirmer d’emblée que ce vecteur est orthogonal à $p(x)$ supposerait déjà la conclusion.

## Exercice 3

## Partie 1. Calcul de la somme d’une série

Pour déterminer $\zeta_2=\sum_{p=1}^{+\infty}1/p^2$, on compare deux intégrales définies pour tout $n\in\mathbb N$ par

$$
\begin{aligned}
W_n&=\int_0^{\pi/2}\cos^{2n}(t)\,dt,\\
J_n&=\int_0^{\pi/2}t^2\cos^{2n}(t)\,dt.
\end{aligned}
$$

### Question 1

> [!INDICATION]
> Reconnaître une série de Riemann et examiner son exposant.

#### Solution

La série de terme général $1/p^2$ **converge** car c’est une série de Riemann d’exposant $2>1$.

### Question 2 (a)

> [!INDICATION]
> Pour la seconde intégrale, exprimer le carré du cosinus à l’aide du cosinus de l’angle double.

#### Solution

Pour $n=0$, l’intégrande est constant égal à $1$, donc $\boxed{W_0=\pi/2}$. Comme $\cos^2(t)=(1+\cos(2t))/2$, on obtient

$$
\begin{aligned}
W_1&=\left[\frac t2+\frac{\sin(2t)}4\right]_0^{\pi/2}\\
&=\boxed{\frac{\pi}{4}}.
\end{aligned}
$$

### Question 2 (b)

> [!INDICATION]
> Vérifier que l’intégrande garde un signe constant et chercher un point où il ne s’annule pas.

#### Solution

La fonction $t\mapsto\cos^{2n}(t)$ est continue, positive ou nulle sur $[0,\pi/2]$ et vaut $1$ en $0$. Ainsi $\boxed{W_n>0}$.

### Question 2 (c)

> [!INDICATION]
> Regrouper les intégrales et mettre la plus petite puissance de $\cos(t)$ en facteur.

#### Solution

Par linéarité de l’intégrale et puisque $1-\cos^2(t)=\sin^2(t)$,

$$
\begin{aligned}
W_n-W_{n+1}
&=\int_0^{\pi/2}\cos^{2n}(t)(1-\cos^2(t))\,dt\\
&=\int_0^{\pi/2}\sin(t)\,\sin(t)\cos^{2n}(t)\,dt.
\end{aligned}
$$

### Question 2 (d)

> [!INDICATION]
> Intégrer par parties en dérivant le premier facteur $\sin(t)$.

> [!INDICATION]
> Pour intégrer les deux autres facteurs ensemble, dériver une puissance de $\cos(t)$.

#### Solution

Une primitive de $\sin(t)\cos^{2n}(t)$ est $-\cos^{2n+1}(t)/(2n+1)$. Les fonctions sont de classe $\mathcal C^1$ sur $[0,\pi/2]$. L’intégration par parties donne

$$
\begin{aligned}
W_n-W_{n+1}
&=\left[-\frac{\sin(t)\cos^{2n+1}(t)}{2n+1}\right]_0^{\pi/2}
+\frac{W_{n+1}}{2n+1}\\
&=\frac{W_{n+1}}{2n+1}.
\end{aligned}
$$

En regroupant les termes, on trouve

$$
\boxed{(2n+2)W_{n+1}=(2n+1)W_n}.
$$

### Question 3 (a)

> [!INDICATION]
> Reprendre la différence d’intégrales de la question 2 (c) avec le poids $t^2$.

> [!INDICATION]
> Conserver la primitive de la question 2 (d) et dériver cette fois le produit $t^2\sin(t)$.

#### Solution

En factorisant comme en 2 (c), on obtient

$$
J_n-J_{n+1}=\int_0^{\pi/2}t^2\sin(t)\,\sin(t)\cos^{2n}(t)\,dt.
$$

La dérivée de $t^2\sin(t)$ vaut $2t\sin(t)+t^2\cos(t)$. Avec la primitive de la question 2 (d), le terme de bord s’annule encore aux deux bornes. L’intégration par parties donne donc

$$
J_n-J_{n+1}
=\frac{J_{n+1}}{2n+1}
+\frac{2}{2n+1}\int_0^{\pi/2}t\sin(t)\cos^{2n+1}(t)\,dt.
$$

### Question 3 (b)

> [!INDICATION]
> Dans l’intégrale qui subsiste, une nouvelle intégration par parties permet de faire disparaître le facteur $t$.

#### Solution

En dérivant $t$ et en intégrant $\sin(t)\cos^{2n+1}(t)$, on obtient

$$
\begin{aligned}
\int_0^{\pi/2}t\sin(t)\cos^{2n+1}(t)\,dt
&=\left[-\frac{t\cos^{2n+2}(t)}{2n+2}\right]_0^{\pi/2}
+\frac{W_{n+1}}{2n+2}\\
&=\frac{W_{n+1}}{2n+2}.
\end{aligned}
$$

En reportant dans la relation de la question 3 (a) et en isolant les termes en $J$, il vient

$$
\boxed{\frac{2n+2}{2n+1}J_{n+1}-J_n
=-\frac{2W_{n+1}}{(2n+1)(2n+2)}}.
$$

### Question 3 (c)

> [!INDICATION]
> Diviser la relation précédente par $W_n$, puis utiliser la question 2 (d) pour modifier le dénominateur du premier terme.

#### Solution

Comme $W_n$ et $W_{n+1}$ sont strictement positifs, la question 2 (d) donne

$$
\frac{W_{n+1}}{W_n}=\frac{2n+1}{2n+2}.
$$

Après division de la relation de la question 3 (b) par $W_n$, le coefficient de $J_{n+1}$ devient $1/W_{n+1}$. Le même rapport simplifie le second membre et donne

$$
\boxed{\frac{J_{n+1}}{W_{n+1}}-\frac{J_n}{W_n}
=-\frac{2}{(2n+2)^2}}.
$$

### Question 3 (d)

> [!INDICATION]
> Choisir les indices extrêmes de la somme de façon à conserver les quotients de rangs $0$ et $n$.

#### Solution

Pour $n\ge 1$, on somme l’égalité de la question 3 (c) aux rangs $p-1$ pour $p$ allant de $1$ à $n$. À gauche, les termes intermédiaires s’annulent. À droite, $-2/(2p)^2=-1/(2p^2)$. On obtient

$$
\boxed{\frac{J_n}{W_n}-\frac{J_0}{W_0}
=-\frac12\sum_{p=1}^n\frac{1}{p^2}}.
$$

> [!METHODE]
> Pour exploiter un télescopage, il suffit ici de connaître le premier quotient et la limite du dernier. Le calcul explicite de chaque intégrale est superflu.

### Question 4 (a)

> [!INDICATION]
> Étudier séparément les variations des deux différences associées aux inégalités.

> [!INDICATION]
> Pour la différence qui s’annule aux deux bornes, utiliser la stricte décroissance du cosinus sur l’intervalle.

#### Solution

Sur $[0,\pi/2]$, la dérivée de $t\mapsto t-\sin(t)$ vaut $1-\cos(t)\ge 0$. Cette fonction est croissante et s’annule à l’origine, donc $\sin(t)\le t$.

Posons $g(t)=\sin(t)-2t/\pi$. Sa dérivée $g'(t)=\cos(t)-2/\pi$ est continue et strictement décroissante, strictement positive en $0$ et strictement négative en $\pi/2$. Elle s’annule donc une seule fois. Comme $g$ croît puis décroît et vaut zéro aux deux bornes, $g$ reste positive ou nulle. Finalement,

$$
\boxed{\frac{2t}{\pi}\le\sin(t)\le t}.
$$

### Question 4 (b)

> [!INDICATION]
> Choisir dans la question 4 (a) l’inégalité qui permet de majorer $t^2$.

> [!INDICATION]
> Reconnaître sous l’intégrale la différence de la question 2 (c), puis utiliser la relation de récurrence.

#### Solution

L’intégrande de $J_n$ est continu, positif ou nul et strictement positif sur $]0,\pi/2[$. De plus, $0\le t\le(\pi/2)\sin(t)$ sur l’intervalle d’intégration. On élève au carré, on multiplie par $\cos^{2n}(t)$ et on intègre. Par la question 2 (c),

$$
0<J_n\le\frac{\pi^2}{4}(W_n-W_{n+1}).
$$

Or la question 2 (d) donne $W_n-W_{n+1}=W_n/(2n+2)$. Il en résulte

$$
\boxed{0<J_n\le\frac{\pi^2W_n}{8(n+1)}}.
$$

### Question 5

> [!INDICATION]
> Encadrer le quotient de la question 3 (d) avant de passer à la limite. Calculer séparément $J_0$.

#### Solution

En divisant le dernier encadrement par $W_n>0$, on voit que $J_n/W_n$ tend vers $0$.

Or $J_0=[t^3/3]_0^{\pi/2}=\pi^3/24$ et $W_0=\pi/2$. À la limite, la question 3 (d) donne $-J_0/W_0=-\zeta_2/2$, d’où

$$
\boxed{\zeta_2=\frac{\pi^2}{6}}.
$$

### Question 6

> [!INDICATION]
> Comparer la somme alternée à la somme de même rang dont tous les termes sont positifs.

> [!INDICATION]
> Pour changer le signe d’un terme, il faut le retrancher deux fois. Repérer les indices concernés.

#### Solution

Posons $A_n=\sum_{p=1}^n 1/p^2$ et $A_0=0$. Parmi les $n$ premiers indices, il y a $\lfloor n/2\rfloor$ indices pairs. Seuls les termes correspondants changent de signe dans $u_n$. Ainsi

$$
\begin{aligned}
u_n&=\sum_{p=1}^n\frac{(-1)^{p-1}}{p^2}\\
&=A_n-2\sum_{k=1}^{\lfloor n/2\rfloor}\frac{1}{(2k)^2}\\
&=A_n-\frac12 A_{\lfloor n/2\rfloor}.
\end{aligned}
$$

Comme $\lfloor n/2\rfloor$ tend vers l’infini, les sommes $A_n$ et $A_{\lfloor n/2\rfloor}$ ont pour limite $\zeta_2$. Ainsi $(u_n)$ converge vers $\zeta_2/2$, soit, par la question 5,

$$
\boxed{S_2=\frac{\pi^2}{12}}.
$$

## Partie 2. Calcul d’une intégrale

On relie l’intégrale $I=\int_0^1\frac{\ln(1+x)}{x}\,dx$ aux sommes $u_n$ de la partie 1. On fixe $n\ge 1$.

### Question 1

> [!INDICATION]
> Identifier la raison et le nombre de termes de la somme géométrique.

#### Solution

Pour $x\in[0,1]$, la raison $-x$ est différente de $1$. La somme des $n$ premiers termes vaut

$$
\begin{aligned}
\sum_{p=1}^n(-1)^{p-1}x^{p-1}
&=\frac{1-(-x)^n}{1+x}\\
&=\frac{1}{1+x}-\frac{(-1)^nx^n}{1+x}.
\end{aligned}
$$

> [!PIEGE]
> À $x=1$, la formule de somme finie reste valable, bien que la série géométrique de raison $-1$ diverge.

### Question 2

> [!INDICATION]
> Intégrer l’identité précédente entre $0$ et $x$, avec $t$ comme variable d’intégration.

> [!INDICATION]
> Dans le reste, comparer $1/(1+t)$ à $1$.

#### Solution

En intégrant terme à terme la somme finie de la question 1, on obtient pour $x\in[0,1]$

$$
\ln(1+x)-\sum_{p=1}^n(-1)^{p-1}\frac{x^p}{p}
=(-1)^n\int_0^x\frac{t^n}{1+t}\,dt.
$$

Comme $0\le t^n/(1+t)\le t^n$, la valeur absolue du reste est majorée par $\int_0^x t^n\,dt$, d’où

$$
\boxed{\left|\ln(1+x)-\sum_{p=1}^n(-1)^{p-1}\frac{x^p}{p}\right|
\le\frac{x^{n+1}}{n+1}}.
$$

### Question 3 (a)

> [!INDICATION]
> Reconnaître un taux d’accroissement au voisinage de la seule borne problématique.

#### Solution

La fonction $x\mapsto\ln(1+x)/x$ est continue sur $]0,1]$. Sa limite en $0$ est la dérivée en $0$ de $x\mapsto\ln(1+x)$, soit $1$.

Elle se prolonge donc par continuité à $[0,1]$ et **l’intégrale converge**.

### Question 3 (b)

> [!INDICATION]
> Diviser l’inégalité de la question 2 par $x$ strictement positif avant d’intégrer.

> [!INDICATION]
> Conserver la puissance de $x$ dans le majorant pour obtenir toute la précision demandée.

#### Solution

Pour $0<x\le 1$, la question 2 donne

$$
\left|\frac{\ln(1+x)}{x}-\sum_{p=1}^n(-1)^{p-1}\frac{x^{p-1}}{p}\right|
\le\frac{x^n}{n+1}.
$$

Après prolongement en $0$, on intègre sur $[0,1]$ en utilisant l’inégalité triangulaire. Chaque monôme $x^{p-1}/p$ a pour intégrale $1/p^2$. Ainsi

$$
\begin{aligned}
\left|I-\sum_{p=1}^n\frac{(-1)^{p-1}}{p^2}\right|
&\le\frac{1}{n+1}\int_0^1x^n\,dx\\
&=\frac{1}{(n+1)^2}.
\end{aligned}
$$

### Question 3 (c)

> [!INDICATION]
> Identifier la somme de la question 3 (b) à une suite étudiée dans la partie 1.

#### Solution

La majoration $|I-u_n|\le 1/(n+1)^2$ montre que $u_n$ tend vers $I$. Par unicité de la limite et d’après la question 6 de la partie 1,

$$
\boxed{\int_0^1\frac{\ln(1+x)}{x}\,dx=\frac{\pi^2}{12}}.
$$

> [!METHODE]
> Intégrer une identité finie puis majorer l’intégrale du reste justifie le passage à la limite, y compris lorsque la série de départ diverge à une borne.

## Exercice 4

## Partie 1. Préliminaires

Pour des variables admettant un moment d’ordre deux, on utilise la définition

$$
\operatorname{Cov}(X,Y)=\mathbb E(XY)-\mathbb E(X)\mathbb E(Y).
$$

### Question 1

> [!INDICATION]
> Pour obtenir une somme égale à $k$, quelles valeurs peut prendre le premier terme ?

> [!INDICATION]
> Après avoir utilisé l’indépendance, mettre $k!$ au dénominateur commun pour reconnaître un développement du binôme.

#### Solution

Soient $X$ et $Y$ indépendantes de lois de Poisson de paramètres respectifs $\lambda$ et $\mu$ strictement positifs. Leur somme prend ses valeurs dans $\mathbb N$.

Fixons $k\in\mathbb N$. Les événements $\{X=j,Y=k-j\}$ pour $0\le j\le k$ sont deux à deux disjoints. Leur réunion est $\{X+Y=k\}$. Par indépendance, puis par la formule du binôme,

$$
\begin{aligned}
\mathbb P(X+Y=k)
&=\sum_{j=0}^k\mathbb P(X=j)\mathbb P(Y=k-j)\\
&=\frac{e^{-(\lambda+\mu)}}{k!}
  \sum_{j=0}^k\binom{k}{j}\lambda^j\mu^{k-j}\\
&=e^{-(\lambda+\mu)}\frac{(\lambda+\mu)^k}{k!}.
\end{aligned}
$$

Ainsi $\boxed{X+Y\sim\mathcal P(\lambda+\mu)}$.

### Question 2

> [!INDICATION]
> Développer les deux espérances qui font intervenir la combinaison linéaire. Pour la variance, utiliser la covariance d’une variable avec elle-même.

#### Solution

Soient $X,Y,Z$ trois variables admettant des moments d’ordre deux. Pour tous réels $a,b$, la linéarité de l’espérance donne

$$
\begin{aligned}
\operatorname{Cov}(Z,aX+bY)
&=a\mathbb E(ZX)+b\mathbb E(ZY)\\
&\quad-\mathbb E(Z)\bigl(a\mathbb E(X)+b\mathbb E(Y)\bigr)\\
&=\boxed{a\operatorname{Cov}(Z,X)+b\operatorname{Cov}(Z,Y)}.
\end{aligned}
$$

Par symétrie, la covariance est aussi linéaire en sa première variable. En développant dans les deux variables et en regroupant les deux termes croisés, on obtient

$$
\begin{aligned}
\mathbb V(aX+bY)
&=\operatorname{Cov}(aX+bY,aX+bY)\\
&=\boxed{a^2\mathbb V(X)+b^2\mathbb V(Y)+2ab\operatorname{Cov}(X,Y)}.
\end{aligned}
$$

## Partie 2. Matrices des covariances

Soit $n\ge 2$. Les variables $X_1,\ldots,X_n$ sont indépendantes et suivent la loi $\mathcal P(1)$.

On pose $Y_k=\sum_{i=1}^k X_i$ pour $1\le k\le n$. La matrice $M_n$ a pour coefficient d’indices $(i,j)$ la covariance de $Y_i$ et $Y_j$.

### Question 1

> [!INDICATION]
> Passer de $Y_k$ à $Y_{k+1}$ en vérifiant l’hypothèse d’indépendance de la première question de l’exercice.

#### Solution

On a $Y_1=X_1$. Pour $1\le k<n$, la somme $Y_k$ est indépendante de $X_{k+1}$ car elle ne dépend que des $k$ premières variables de la famille indépendante.

Si $Y_k$ suit la loi $\mathcal P(k)$, la question 1 de la partie 1 donne donc la loi $\mathcal P(k+1)$ pour $Y_k+X_{k+1}$. Par récurrence et d’après les moments de la loi de Poisson, pour $1\le k\le n$,

$$
\boxed{\begin{aligned}
Y_k&\sim\mathcal P(k)\\
\mathbb E(Y_k)&=k\\
\mathbb V(Y_k)&=k.
\end{aligned}}
$$

### Question 2 (a)

> [!INDICATION]
> Sur la diagonale, utiliser les variances. Pour les autres coefficients, écrire les deux sommes en fonction de $X_1$ et $X_2$.

#### Solution

Les variances de $Y_1$ et $Y_2$ valent respectivement $1$ et $2$. Par bilinéarité et indépendance de $X_1$ et $X_2$,

$$
\begin{aligned}
\operatorname{Cov}(Y_1,Y_2)
&=\mathbb V(X_1)+\operatorname{Cov}(X_1,X_2)\\
&=1.
\end{aligned}
$$

Par symétrie,

$$
\boxed{M_2=\begin{pmatrix}1&1\\1&2\end{pmatrix}}.
$$

> [!PIEGE]
> Les sommes $Y_1$ et $Y_2$ ont $X_1$ en commun. Leur covariance non nulle exclut leur indépendance.

### Question 2 (b)

> [!INDICATION]
> Dans le système de matrice $M_2$, soustraire la première équation à la seconde.

#### Solution

Pour tout $(a,b)\in\mathbb R^2$, on a

$$
\begin{cases}
x+y=a\\
x+2y=b
\end{cases}
\iff
\begin{cases}
x=2a-b\\
y=b-a.
\end{cases}
$$

La solution est unique pour tout second membre. La matrice $M_2$ est donc inversible et

$$
\boxed{M_2^{-1}=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}}.
$$

### Question 3 (a)

> [!INDICATION]
> Dans $Y_j$, isoler les termes qui apparaissent déjà dans $Y_i$ et examiner l’indépendance du reste avec $Y_i$.

#### Solution

Pour $1\le i<j\le n$, posons $D=X_{i+1}+\cdots+X_j$. Les sommes $Y_i$ et $D$ portent sur deux groupes disjoints de variables de la famille indépendante, donc elles sont indépendantes. Comme $Y_j=Y_i+D$, il vient

$$
\begin{aligned}
\operatorname{Cov}(Y_i,Y_j)
&=\mathbb V(Y_i)+\operatorname{Cov}(Y_i,D)\\
&=\boxed{i}.
\end{aligned}
$$

### Question 3 (b)

> [!INDICATION]
> Compléter le triangle inférieur par symétrie et vérifier que la même formule convient sur la diagonale.

#### Solution

Si $i>j$, la symétrie et la question 3 (a) donnent $\operatorname{Cov}(Y_i,Y_j)=j$. Si $i=j$, le coefficient vaut $\mathbb V(Y_i)=i$. Pour $1\le i,j\le n$, les trois cas se résument à

$$
\boxed{(M_n)_{ij}=\min(i,j)}.
$$

### Question 4

> [!INDICATION]
> Écrire le produit de $T_n$ par une colonne quelconque. Comment passer d’une somme commençant à l’indice $i$ à la suivante ?

#### Solution

La matrice $T_n$ a des $1$ sur la diagonale et au-dessus, et des $0$ au-dessous.

Pour deux colonnes $U=(u_i)$ et $B=(b_i)$ de taille $n$, l’équation $T_nU=B$ s’écrit, pour chaque indice de $1$ à $n$,

$$
b_i=\sum_{j=i}^n u_j.
$$

Par différences successives, ce système équivaut à

$$
\begin{cases}
u_i=b_i-b_{i+1} & (1\le i<n),\\
u_n=b_n.
\end{cases}
$$

En effet, la sommation de ces différences restitue chaque $b_i$ par télescopage. Pour tout $B$, la solution est unique. Ainsi $T_n$ est inversible et son inverse $R_n=T_n^{-1}$ est donné par

$$
\boxed{(R_n)_{ij}=
\begin{cases}
1 & \text{si }j=i,\\
-1 & \text{si }j=i+1,\\
0 & \text{sinon}.
\end{cases}}
$$

> [!METHODE]
> Pour inverser une matrice de sommes partielles, repérer d’abord l’extrémité où la somme se réduit à un seul terme. Elle détermine le sens des soustractions.

### Question 5 (a)

> [!INDICATION]
> Compter les positions où les colonnes $i$ et $j$ de $T_n$ ont toutes deux un coefficient égal à $1$.

#### Solution

Notons $t_{ki}$ le coefficient de $T_n$ à la ligne $k$ et à la colonne $i$.

Le produit $t_{ki}t_{kj}$ vaut $1$ pour $k\le\min(i,j)$ et $0$ sinon. Ainsi

$$
\begin{aligned}
(T_n^T T_n)_{ij}
&=\sum_{k=1}^n t_{ki}t_{kj}\\
&=\min(i,j).
\end{aligned}
$$

D’après la question 3 (b), $\boxed{M_n=T_n^T T_n}$.

> [!PIEGE]
> Le produit $T_nT_n^T$ utilise les lignes. Son premier coefficient diagonal vaut $n$, alors que celui de $M_n$ vaut $1$.

### Question 5 (b)

> [!INDICATION]
> Dans quel ordre faut-il inverser les facteurs d’un produit ? Appliquer aussi la règle d’inversion d’une transposée.

#### Solution

Comme $T_n$ est inversible, sa transposée l’est aussi, d’inverse $R_n^T$. Leur produit $M_n$ est donc inversible, avec

$$
\begin{aligned}
M_n^{-1}
&=T_n^{-1}(T_n^T)^{-1}\\
&=\boxed{R_nR_n^T}.
\end{aligned}
$$

### Question 6

> [!INDICATION]
> Appliquer la formule de variance admise à la fin de la partie 1. Quelle matrice contient les coefficients de la double somme ? La multiplier à gauche par la ligne $Z_n^T$ et à droite par la colonne $Z_n$.

#### Solution

Soit $Z_n=(z_1,\ldots,z_n)^T$ une colonne réelle. Les $Y_i$ admettent des moments d’ordre deux d’après la question 1. La formule admise et la question 5 (a) donnent

$$
\begin{aligned}
\mathbb V\left(\sum_{i=1}^n z_iY_i\right)
&=\sum_{i=1}^n\sum_{j=1}^n z_i\operatorname{Cov}(Y_i,Y_j)z_j\\
&=Z_n^T M_n Z_n\\
&=Z_n^T T_n^T T_n Z_n\\
&=\boxed{(T_nZ_n)^T(T_nZ_n)}.
\end{aligned}
$$

### Question 7 (a)

> [!INDICATION]
> Multiplier l’égalité définissant $W_n$ à gauche par l’inverse de $T_n$.

#### Solution

On pose $W_n=T_nZ_n$, de coordonnées $w_1,\ldots,w_n$. Puisque $R_nT_n=I_n$, on a $\boxed{Z_n=R_nW_n}$.

### Question 7 (b)

> [!INDICATION]
> Écrire les coordonnées de $R_nW_n$ avant de calculer le carré de sa norme euclidienne.

#### Solution

D’après la question 4, pour $1\le i<n$, la composante d’indice $i$ de $R_nW_n$ vaut $w_i-w_{i+1}$. La dernière vaut $w_n$. La somme des carrés de ces coordonnées vaut donc

$$
\boxed{(R_nW_n)^T(R_nW_n)=\sum_{i=1}^{n-1}(w_i-w_{i+1})^2+w_n^2}.
$$

### Question 8 (a)

> [!INDICATION]
> Retrancher le membre de gauche de celui de droite et chercher une identité remarquable.

#### Solution

Pour tous réels $a,b$,

$$
2a^2+2b^2-(a-b)^2=(a+b)^2\ge 0.
$$

On en déduit $\boxed{(a-b)^2\le 2a^2+2b^2}$.

### Question 8 (b)

> [!INDICATION]
> Appliquer la question 8 (a) à chaque différence de la question 7 (b). Compter séparément les contributions des deux extrémités.

#### Solution

On applique 8 (a) aux différences de 7 (b) et on conserve le dernier carré. On obtient

$$
\begin{aligned}
(R_nW_n)^T(R_nW_n)
&\le\sum_{i=1}^{n-1}(2w_i^2+2w_{i+1}^2)+w_n^2\\
&=2w_1^2+4\sum_{i=2}^{n-1}w_i^2+3w_n^2\\
&\le 4\sum_{i=1}^n w_i^2.
\end{aligned}
$$

La somme d’indices $2$ à $n-1$ est vide pour $n=2$. Ainsi

$$
\boxed{(R_nW_n)^T(R_nW_n)\le 4W_n^TW_n}.
$$

### Question 9

> [!INDICATION]
> Identifier dans l’inégalité précédente le carré de la norme de $Z_n$ puis la variance calculée à la question 6.

#### Solution

Par les questions 7 (a), 8 (b) et 6,

$$
\begin{aligned}
\sum_{i=1}^n z_i^2
&=(R_nW_n)^T(R_nW_n)\\
&\le 4W_n^TW_n\\
&=4\mathbb V\left(\sum_{i=1}^n z_iY_i\right).
\end{aligned}
$$

En divisant par $4$, on obtient pour tous les coefficients réels $z_1,\ldots,z_n$,

$$
\boxed{\begin{aligned}
\mathbb V\left(\sum_{i=1}^n z_iY_i\right)
&\ge \frac14 Z_n^T Z_n\\
&=\frac14\sum_{i=1}^n z_i^2.
\end{aligned}}
$$

## Bilan

- **Densités.** Avant de dériver une fonction de répartition, décrire l’événement étudié. Pour une valeur absolue, la probabilité se lit sur un intervalle symétrique.
- **Projections.** Pour majorer un quotient de normes, décomposer le vecteur et appliquer Pythagore. Pour établir un maximum, exhiber aussi un vecteur non nul qui réalise l’égalité.
- **Séries et intégrales.** Une récurrence multiplicative peut servir à faire apparaître une différence de quotients. Pour intégrer une somme, travailler d’abord à rang fini et contrôler l’erreur avant le passage à la limite.
- **Covariances.** Repérer les termes communs à deux sommes partielles. Le cas de deux variables permet de vérifier l’ordre des facteurs dans le produit matriciel avant de passer au cas général.
