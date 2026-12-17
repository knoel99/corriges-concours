# Bac général Terminale — Mathématiques (spécialité) (mars) — Polynésie sujet 1, jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63ebc8cd57d743d08f5e4ffb0e295254c8482ce9#diff-46ae3ca252bbe64bccb0b19702cb2b2c47efe0ae1358e5a8fbe0c9fa25a0fac8) |

## Présentation du sujet

L’épreuve de quatre heures comporte quatre exercices. La calculatrice est autorisée dans les conditions précisées par le sujet.

| Exercice | Thème | Points |
| --- | --- | ---: |
| 1 | Probabilités conditionnelles et loi binomiale | 4 |
| 2 | Perpendiculaire commune à deux droites de l’espace | 5 |
| 3 | Vrai ou faux sur l’exponentielle et une fonction Python | 5 |
| 4 | Suites, logarithme et recherche d’une racine | 6 |

Les repères Q1 à Q28 suivent l’ordre des questions et sous-questions. Le numéro d’origine figure sous chaque repère.

## Exercice 1 — Probabilités, partie A

### Q1

*Question 1 du sujet*

#### Solution

Parmi les utilisateurs de moins de 35 ans, la part de ceux qui roulent pour leurs loisirs uniquement vaut $0{,}68$. On a donc $P(T\mid J)=0{,}32$. La formule du produit donne $P(J\cap T)=P(J)P(T\mid J)$, soit le produit de $0{,}21$ par $0{,}32$.

$$
\boxed{P(J\cap T)=0{,}0672}
$$

### Q2

*Question 2 du sujet*

#### Solution

Les événements $J$ et $\overline J$ forment une partition. La formule des probabilités totales donne

$$
P(T)=P(J)P(T\mid J)+P(\overline J)P(T\mid\overline J)
$$

$$
P(T)=0{,}0672+0{,}79\times 0{,}20
$$

$$
\boxed{P(T)=0{,}2252}
$$

### Q3

*Question 3 du sujet*

#### Solution

Puisque $P(T)>0$, la probabilité cherchée vérifie $P(J\mid T)=\dfrac{P(J\cap T)}{P(T)}$.

$$
P(J\mid T)=\frac{0{,}0672}{0{,}2252}
$$

Ce quotient vaut environ $0{,}2984$. Au centième, on obtient

$$
\boxed{P(J\mid T)\approx 0{,}30}
$$

## Exercice 1 — Probabilités, partie B

### Q4

*Question 1 du sujet*

#### Solution

Chaque tirage est une épreuve de Bernoulli de succès « obtenir une personne de moins de 35 ans », de probabilité $0{,}30$. Les 120 tirages avec remise sont indépendants. Comme $X$ compte les succès, **$X$ suit la loi binomiale de paramètres $120$ et $0{,}30$.**

### Q5

*Question 2 du sujet*

#### Solution

L’événement cherché est $\{X\geq 50\}$. Son complémentaire est $\{X\leq 49\}$.

$$
P(X\geq 50)=1-\sum_{k=0}^{49}\binom{120}{k}(0{,}30)^k(0{,}70)^{120-k}
$$

La calculatrice donne environ $0{,}0043543$. Au millième, on obtient

$$
\boxed{P(X\geq 50)\approx 0{,}004}
$$

## Exercice 2 — Géométrie dans l’espace

### Q6

*Question 1.a du sujet*

#### Solution

Les coefficients de $k$ dans les expressions de $x$, $y$ et $z$ donnent un vecteur directeur de $d_2$.

$$
\boxed{\vec v=\begin{pmatrix}2\\1\\0\end{pmatrix}}
$$

### Q7

*Question 1.b du sujet*

#### Solution

La troisième coordonnée de $\vec u$ vaut $1$ et celle de $\vec v$ vaut $0$. Comme $\vec v$ est non nul, il ne peut être un multiple de $\vec u$. **Les droites $d_1$ et $d_2$ ne sont pas parallèles.**

### Q8

*Question 1.c du sujet*

#### Solution

Les points de $d_1$ s’écrivent $(2+t\,;\,3-t\,;\,t)$, où $t$ parcourt $\mathbb R$. Sur $d_2$, la cote est $5$. Le seul point de $d_1$ de cote $5$ est $(7\,;\,-2\,;\,5)$. Sur $d_2$, une ordonnée de $-2$ impose $k=-2$, ce qui donne une abscisse de $-7$. **Les droites $d_1$ et $d_2$ ne sont pas sécantes.**

### Q9

*Question 1.d du sujet*

#### Solution

Deux droites coplanaires sont parallèles ou sécantes. Les deux possibilités ont été exclues en Q7 et Q8. **Les droites $d_1$ et $d_2$ sont non coplanaires.**

### Q10

*Question 2.a du sujet*

#### Solution

Dans le repère orthonormé, on calcule les produits scalaires coordonnée par coordonnée.

$$
\vec w\cdot\vec u=(-1)\times 1+2\times(-1)+3\times 1
$$

$$
\vec w\cdot\vec v=(-1)\times 2+2\times 1+3\times 0
$$

Les deux sommes valent $0$. **Le vecteur $\vec w$ est orthogonal à $\vec u$ et à $\vec v$.**

### Q11

*Question 2.b du sujet*

#### Solution

Un point de $d_2$ est dans $P$ si et seulement si son paramètre $k$ vérifie

$$
5(2k-3)+4k-5-22=0
$$

Cette équation se réduit à $14k=42$, d’où l’unique valeur $k=3$. Elle donne **le seul point d’intersection $M(3\,;\,3\,;\,5)$.**

### Q12

*Question 3.a du sujet*

#### Solution

On cherche les paramètres $t$ sur $d_1$ et $r$ sur $\Delta$ d’un point commun. L’égalité des abscisses donne $t=1-r$ et celle des ordonnées donne $t=-2r$. On en déduit $r=-1$, puis $t=2$. Pour ces valeurs, la cote vaut $2$ sur $d_1$ et $3(-1)+5=2$ sur $\Delta$.

Leurs vecteurs directeurs sont orthogonaux d’après la Q10. **Les droites $\Delta$ et $d_1$ sont perpendiculaires en $L(4\,;\,1\,;\,2)$.**

### Q13

*Question 3.b du sujet*

#### Solution

La droite $\Delta$ coupe $d_2$ en $M$ et son vecteur directeur $\vec w$ est orthogonal à $\vec v$. Elle est donc perpendiculaire à $d_2$ en $M$. D’après la Q12, elle est aussi perpendiculaire à $d_1$ en $L$.

**La droite $\Delta$ répond au problème posé.** Une représentation paramétrique, pour $r\in\mathbb R$, est

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}3\\3\\5\end{pmatrix}+r\begin{pmatrix}-1\\2\\3\end{pmatrix}}
$$

## Exercice 3 — Fonction exponentielle, algorithmique

### Q14

*Question 1 du sujet*

#### Solution

**Vrai.** Pour tout réel $x$, on a $f'(x)=\mathrm e^x-1$ et $f''(x)=\mathrm e^x$. Ainsi $f''$ est positive sur $\mathbb R$, ce qui établit la convexité de $f$ sur $\mathbb R$.

### Q15

*Question 2 du sujet*

#### Solution

**Vrai.** Pour tout réel $x$, le facteur $\mathrm e^x+2$ est strictement positif. Le produit est nul exactement lorsque $\mathrm e^x=3$. En composant avec le logarithme népérien, on obtient l’unique solution.

$$
\boxed{x=\ln 3}
$$

### Q16

*Question 3 du sujet*

#### Solution

**Faux.** Pour $x$ assez grand, on peut écrire

$$
\frac{\mathrm e^{2x}-1}{\mathrm e^x-x}=\mathrm e^x\frac{1-\mathrm e^{-2x}}{1-x\mathrm e^{-x}}
$$

Quand $x$ tend vers $+\infty$, on a $\mathrm e^{-2x}\to 0$ et, par croissance comparée, $x\mathrm e^{-x}\to 0$. La fraction de droite tend donc vers $1$. Comme $\mathrm e^x$ tend vers $+\infty$, on obtient

$$
\boxed{\lim_{x\to+\infty}\frac{\mathrm e^{2x}-1}{\mathrm e^x-x}=+\infty}
$$

### Q17

*Question 4 du sujet*

#### Solution

**Vrai.** En dérivant le produit, on obtient

$$
F'(x)=2\mathrm e^{3x}+3(2x+1)\mathrm e^{3x}
$$

$$
F'(x)=(6x+5)\mathrm e^{3x}
$$

Ainsi $F$ est une primitive de $f$ et $F(0)=1+4$. Toutes les primitives de $f$ sur $\mathbb R$ diffèrent d’une constante. La valeur $F(0)=5$ détermine donc $F$ de manière unique.

### Q18

*Question 5 du sujet*

#### Solution

**Faux.** La boucle additionne les dix nombres de la liste.

$$
S=1+9+9+5+0+3+6+12+0+5
$$

Cette somme vaut $50$. La dernière ligne renvoie $50/10$, soit **`5.0` en Python**.

## Exercice 4 — Suites, fonctions

### Q19

*Question 1.a du sujet*

#### Solution

**Initialisation.** Pour $n=0$, l’expression $2\times (0{,}9)^0-3$ vaut $-1$, qui est bien $u_0$.

**Hérédité.** Supposons que $u_n=2\times (0{,}9)^n-3$ à un rang $n\in\mathbb N$. La relation de récurrence donne

$$
u_{n+1}=0{,}9\bigl(2\times (0{,}9)^n-3\bigr)-0{,}3
$$

$$
u_{n+1}=2\times (0{,}9)^{n+1}-3
$$

Par récurrence, on obtient pour tout $n\in\mathbb N$

$$
\boxed{u_n=2\times (0{,}9)^n-3}
$$

### Q20

*Question 1.b du sujet*

#### Solution

Comme $0<0{,}9<1$, on a $0<(0{,}9)^n\leq 1$ pour tout entier naturel $n$. En multipliant par $2$ et en soustrayant $3$, on obtient **$-3<u_n\leq -1$ pour tout $n\in\mathbb N$.**

### Q21

*Question 1.c du sujet*

#### Solution

En soustrayant deux termes consécutifs dans la formule de Q19, on obtient

$$
u_{n+1}-u_n=-0{,}2\times (0{,}9)^n
$$

La puissance $(0{,}9)^n$ est strictement positive à tout rang. **La suite $(u_n)$ est strictement décroissante.**

### Q22

*Question 1.d du sujet*

#### Solution

Comme $|0{,}9|<1$, la suite géométrique de terme général $(0{,}9)^n$ tend vers $0$. Il en résulte que $(u_n)$ converge et que

$$
\boxed{\lim_{n\to+\infty}u_n=-3}
$$

### Q23

*Question 2.a du sujet*

#### Solution

Sur $]-3\,;\,-1]$, l’argument $(x+3)/2$ du logarithme est strictement positif. Lorsque $x$ tend vers $-3$ par valeurs supérieures, cet argument tend vers $0$ et le terme $-x$ tend vers $3$. Ainsi

$$
\lim_{x\to-3^+}g(x)=-\infty
$$

En $-1$, l’argument du logarithme vaut $1$. On en déduit $g(-1)=1$. Pour la dérivée, on obtient

$$
g'(x)=\frac{1}{x+3}-1
$$

$$
g'(x)=-\frac{x+2}{x+3}
$$

Le dénominateur est strictement positif. La dérivée est positive avant $-2$, nulle en $-2$ et négative après $-2$. **La fonction $g$ croît strictement sur $]-3\,;\,-2]$ et décroît strictement sur $[-2\,;\,-1]$.** Son maximum vaut $g(-2)=2-\ln 2$.

### Q24

*Question 2.b du sujet*

#### Solution

Sur $[-2\,;\,-1]$, $g$ est décroissante et son minimum est $g(-1)=1$. Sur $]-3\,;\,-2]$, elle est strictement croissante, donc elle s’annule au plus une fois. La calculatrice donne

$$
g(-2{,}889)\approx -0{,}002372
$$

$$
g(-2{,}888)\approx 0{,}005596
$$

Comme $g$ est continue entre ces deux bornes, le théorème des valeurs intermédiaires donne l’existence de l’unique racine $\alpha$. Son encadrement d’amplitude $10^{-3}$ est

$$
\boxed{\alpha\in ]-2{,}889\,;\,-2{,}888[}
$$

### Q25

*Question 3.a du sujet*

#### Solution

D’après la Q19, on a pour tout entier naturel $n$

$$
0{,}5u_n+1{,}5=(0{,}9)^n
$$

Cette quantité est strictement positive et le logarithme donne $v_n=n\ln(0{,}9)$. Ainsi $v_{n+1}-v_n=\ln(0{,}9)$ à tout rang. **La suite $(v_n)$ est arithmétique de raison $\ln(0{,}9)$ et de premier terme $v_0=0$.**

### Q26

*Question 3.b du sujet*

#### Solution

La Q20 garantit que $u_n$ appartient au domaine de $g$. Par les définitions de $g$ et de $v_n$, on a

$$
g(u_n)=v_n-u_n
$$

Le membre de droite s’annule exactement lorsque $v_n$ est égal à $u_n$. **On a donc $u_n=v_n$ si et seulement si $g(u_n)=0$.**

### Q27

*Question 3.c du sujet*

#### Solution

La formule de Q19 donne les encadrements suivants par calcul des puissances.

$$
u_{27}\in ]-2{,}884\,;\,-2{,}883[
$$

$$
u_{28}\in ]-2{,}896\,;\,-2{,}895[
$$

L’encadrement de $\alpha$ en Q24 place donc $\alpha$ strictement entre $u_{28}$ et $u_{27}$. Comme la suite décroît, tout terme de rang au plus $27$ est supérieur à $\alpha$, et tout terme de rang au moins $28$ lui est inférieur. **Il n’existe aucun rang $k$ tel que $u_k=\alpha$.**

### Q28

*Question 3.d du sujet*

#### Solution

Si $v_k=u_k$, la Q26 donne $g(u_k)=0$. Par unicité de la racine, il faudrait que $u_k=\alpha$, ce que la Q27 exclut. **Il n’existe aucun rang $k$ tel que $v_k=u_k$.**

## Bilan

Les résultats des quatre exercices sont les suivants.

- La probabilité exacte d’un usage professionnel est $0{,}2252$. Le conditionnement sur cet usage donne $0{,}30$ au centième. La probabilité binomiale demandée vaut $0{,}004$ au millième.
- La perpendiculaire commune passe par $L(4\,;\,1\,;\,2)$ sur $d_1$ et $M(3\,;\,3\,;\,5)$ sur $d_2$.
- Les cinq affirmations sont, dans l’ordre, vraie, vraie, fausse, vraie et fausse.
- La suite $(u_n)$ converge vers $-3$. L’unique racine de $g$ est située strictement entre $u_{28}$ et $u_{27}$, ce qui exclut toute égalité entre $u_n$ et $v_n$.
