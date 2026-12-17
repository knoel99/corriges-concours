# Bac général Terminale — Mathématiques (spécialité) (mars) — La Réunion sujet 2, jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e5cad1ef233cb8f5102c7390ed29cbd5d866755#diff-5e19f2bc9ea10629ecaf8e4127ff453d337958e25db51bb505d5152c36fb651f) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices de cinq points. Ils portent sur les probabilités, les suites, la géométrie dans l’espace et l’analyse. Le dernier exercice est un QCM à réponse unique. La calculatrice en mode examen ou sans mémoire de type collège est autorisée.

## Exercice 1 — Partie A

### Q1

#### Solution

Soient $R$ l’achat d’un matelas à ressorts et $S$ la satisfaction du client. On a $x=P_{\overline{R}}(S)$. À chaque nœud de l’arbre, la somme des poids des branches qui en partent vaut 1.

- Du départ vers $R$ avec le poids $0{,}2$.
  - Puis vers $S$ avec le poids $0{,}9$.
  - Puis vers $\overline{S}$ avec le poids $0{,}1$.
- Du départ vers $\overline{R}$ avec le poids $0{,}8$.
  - Puis vers $S$ avec le poids $x$.
  - Puis vers $\overline{S}$ avec le poids $1-x$.

### Q2

#### Solution

Les événements $R$ et $\overline{R}$ forment une partition. La formule des probabilités totales donne

$$
P(S)=P(R)P_R(S)+P(\overline{R})P_{\overline{R}}(S).
$$

En remplaçant par les données de l’énoncé, on obtient

$$
0{,}82=0{,}2\times 0{,}9+0{,}8x.
$$

On en déduit $0{,}8x=0{,}64$, puis

$$
\boxed{x=0{,}8}.
$$

### Q3

#### Solution

Puisque $P(S)>0$, on calcule la probabilité conditionnelle

$$
P_S(R)=\frac{P(R)P_R(S)}{P(S)}.
$$

On obtient

$$
P_S(R)=\frac{0{,}2\times 0{,}9}{0{,}82}.
$$

La probabilité qu’un client satisfait ait acheté un matelas à ressorts est, au centième près,

$$
\boxed{P_S(R)\approx 0{,}22}.
$$

## Exercice 1 — Partie B

### Q1

#### Solution

**a.** Le nombre d’essais est 5 et la probabilité de satisfaction pour un client vaut $0{,}82$. Ainsi,

$$
\boxed{X\sim\mathcal{B}(5\,;\,0{,}82)}.
$$

**b.** Soit $p$ la probabilité qu’au plus trois clients soient satisfaits. L’événement contraire est que quatre ou cinq clients soient satisfaits. La loi binomiale donne

$$
p=1-\binom{5}{4}(0{,}82)^4(0{,}18)-(0{,}82)^5.
$$

Au millième près,

$$
\boxed{p\approx 0{,}222}.
$$

### Q2

#### Solution

**a.** Les choix étant assimilés à des tirages avec remise, les $n$ événements de satisfaction sont indépendants. Leur intersection a pour probabilité le produit de leurs probabilités, d’où

$$
\boxed{p_n=(0{,}82)^n}.
$$

**b.** Par croissance de la fonction logarithme, l’inégalité $p_n<0{,}01$ équivaut à

$$
n\ln(0{,}82)<\ln(0{,}01).
$$

Comme $\ln(0{,}82)<0$, elle équivaut à

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}82)}.
$$

Ce quotient vaut environ $23{,}206$. Pour un entier $n$, la condition est donc

$$
\boxed{n\ge 24}.
$$

**À partir de 24 clients tirés au hasard, la probabilité qu’ils soient tous satisfaits est strictement inférieure à $1\,\%$.**

## Exercice 2

### Q1

#### Solution

Avec $u_0=8$, la relation de récurrence donne

$$
u_1=\frac{6\times 8+2}{8+5}.
$$

Ainsi,

$$
\boxed{u_1=\frac{50}{13}}.
$$

### Q2

#### Solution

**a.** Le dénominateur $x+5$ est strictement positif sur $[0\,;\,+\infty[$. La fonction $f$ y est dérivable et

$$
f'(x)=\frac{28}{(x+5)^2}.
$$

Sa dérivée est strictement positive, donc **$f$ est strictement croissante sur $[0\,;\,+\infty[$**. Or $f(2)=2$. Pour tout $x>2$, on a donc **$f(x)>2$**.

**b.** Initialement, $u_0=8$ est strictement supérieur à 2. Soit $n\in\mathbb N$ tel que $u_n>2$. La question précédente donne $f(u_n)>2$. Comme $u_{n+1}=f(u_n)$, on obtient $u_{n+1}>2$.

Par récurrence, **$u_n>2$ pour tout entier naturel $n$.**

### Q3

#### Solution

**a.** Le facteur $2-u_n$ est strictement négatif à tout rang. Les termes $u_n+1$ et $u_n+5$ sont strictement positifs. L’expression de $u_{n+1}-u_n$ donnée dans l’énoncé est donc strictement négative. **La suite $(u_n)$ est strictement décroissante.**

**b.** D’après la Q2b, la suite est minorée par 2. Puisqu’elle est décroissante et minorée, **$(u_n)$ converge** vers un réel $\ell$ supérieur ou égal à 2.

### Q4

#### Solution

**a.** En remplaçant $u_0$ par 8, on obtient

$$
v_0=\frac{8-2}{8+1}.
$$

D’où

$$
\boxed{v_0=\frac{2}{3}}.
$$

**b.** En remplaçant $u_{n+1}$ par son expression, on obtient

$$
u_{n+1}-2=\frac{4(u_n-2)}{u_n+5}
$$

et

$$
u_{n+1}+1=\frac{7(u_n+1)}{u_n+5}.
$$

En divisant la première expression par la seconde, on trouve

$$
\boxed{v_{n+1}=\frac{4}{7}v_n}.
$$

**La suite $(v_n)$ est donc géométrique de raison $\frac{4}{7}$.**

**c.** Pour tout $n$, on a

$$
v_n=\frac{2}{3}\left(\frac{4}{7}\right)^n.
$$

La raison $\frac{4}{7}$ est comprise strictement entre 0 et 1, donc **$(v_n)$ converge vers 0**.

Comme $(u_n)$ converge vers $\ell$ et que $\ell+1>0$, la définition de $v_n$ donne par passage à la limite

$$
\frac{\ell-2}{\ell+1}=0.
$$

On en déduit $\ell=2$, soit

$$
\boxed{\lim_{n\to+\infty}u_n=2}.
$$

### Q5

#### Solution

La commande `seuil(2.001)` **renvoie 14**. C’est le premier rang $n$ pour lequel $u_n$ est inférieur ou égal à $2{,}001$.

## Exercice 3

### Q1

#### Solution

La droite $(d)$ passe par $A(1\,;\,1\,;\,0)$. Son vecteur directeur $\vec u$ a pour coordonnées $(0\,;\,2\,;\,-1)$. **Une représentation paramétrique** de $(d)$, avec $t\in\mathbb R$, est

$$
\begin{cases}
x=1\\
y=1+2t\\
z=-t
\end{cases}.
$$

### Q2

#### Solution

On remplace $x$, $y$ et $z$ par leurs expressions dans l’équation du plan $\mathcal P$. Il vient

$$
1+4(1+2t)-2t+1=0.
$$

Cette équation se simplifie en $6t=-6$. Elle admet l’unique solution $t=-1$. Les coordonnées correspondantes sont celles du **point d’intersection $B(1\,;\,-1\,;\,1)$**.

### Q3

#### Solution

**a.** Le vecteur $\overrightarrow{AB}$ a pour coordonnées $(0\,;\,-2\,;\,1)$. Celles de $\overrightarrow{AC}$ sont $(0\,;\,-2\,;\,-1)$. Un éventuel coefficient de colinéarité vaudrait 1 d’après leur deuxième coordonnée, ce que contredit leur troisième coordonnée. Les deux vecteurs sont donc non colinéaires et **les trois points définissent un plan**.

**b.** Le vecteur $\vec n$ de coordonnées $(1\,;\,0\,;\,0)$ est non nul. Il est orthogonal aux deux vecteurs précédents puisque leurs premières coordonnées sont nulles. **$\vec n$ est donc normal au plan $(ABC)$.**

**c.** Avec le vecteur normal $\vec n$, une équation de $(ABC)$ est de la forme $x+d=0$. Comme $A$ appartient à ce plan, sa première coordonnée donne $d=-1$. Une équation cartésienne de $(ABC)$ est donc

$$
\boxed{x-1=0}.
$$

### Q4

#### Solution

**a.** Les coordonnées de $\overrightarrow{AB}$ donnent

$$
AB^2=0^2+(-2)^2+1^2.
$$

Celles de $\overrightarrow{AC}$ donnent

$$
AC^2=0^2+(-2)^2+(-1)^2.
$$

Ces carrés valent tous deux 5, donc **$ABC$ est isocèle en $A$**.

**b.** Le milieu de $[BC]$ est $H(1\,;\,-1\,;\,0)$. Le point $A$ et le point $H$ diffèrent de 2 unités suivant la deuxième coordonnée, d’où **$AH=2$**. De même, $BC=2$ d’après la différence des troisièmes coordonnées.

Comme le triangle est isocèle en $A$, la médiane $[AH]$ est aussi une hauteur. L’aire de $ABC$ vaut

$$
\mathcal A_{ABC}=\frac{BC\times AH}{2}.
$$

On obtient **2 unités d’aire**.

### Q5

#### Solution

**a.** Le point $D$ a pour première coordonnée 0 et se trouve donc en dehors du plan $(ABC)$. On a $\overrightarrow{BD}=-\vec n$.

La droite $(BD)$ est donc perpendiculaire à $(ABC)$ et passe par $D$. **Elle porte la hauteur issue de $D$, de pied $B$.**

**b.** On a $BD=1$. En prenant $ABC$ pour base, on obtient

$$
V=\frac{1}{3}\mathcal A_{ABC}\times BD.
$$

Ainsi, le volume de la pyramide vaut **$\frac{2}{3}$ d’unité de volume**.

## Exercice 4

### Q1

#### Solution

La dérivée est $f'(x)=2(x+1)\mathrm e^x$. Ainsi $f$ est strictement décroissante jusqu’à $-1$, puis strictement croissante.

Les valeurs $f(-2)\approx -0{,}54134$ et $f(0)=0$ sont supérieures à $-\frac{73}{100}$. Le minimum $f(-1)\approx -0{,}73576$ lui est inférieur. Par continuité et stricte monotonie, il y a une solution de chaque côté de $-1$.

**Réponse c.** L’équation a deux solutions.

### Q2

#### Solution

On écrit $g(x)=(x+1)\mathrm e^{-x}$. Lorsque $x$ tend vers $-\infty$, le premier facteur tend vers $-\infty$ et le second vers $+\infty$.

**Réponse a.** La limite est $-\infty$.

### Q3

#### Solution

La dérivée seconde vaut

$$
h''(x)=16(x-3)\mathrm e^{2x}.
$$

Elle change de signe en 3.

**Réponse b.** La courbe de $h$ possède un point d’inflexion d’abscisse 3.

### Q4

#### Solution

On a $k'(\mathrm e)=\frac{3-\mathrm e}{\mathrm e}$ et $k(\mathrm e)=3-\mathrm e$. Dans la formule $y=k(\mathrm e)+k'(\mathrm e)(x-\mathrm e)$, le terme constant s’annule.

**Réponse b.** La tangente a pour équation

$$
\boxed{y=\frac{3-\mathrm e}{\mathrm e}x}.
$$

### Q5

#### Solution

Avec $t=\ln(x)$, l’équation se factorise en $(t+3)(t+7)=0$. Les racines sont $-3$ et $-7$.

Par bijectivité du logarithme sur $]0\,;\,+\infty[$, elles correspondent à $x=\mathrm e^{-3}$ et $x=\mathrm e^{-7}$.

**Réponse c.** L’équation a deux solutions.

## Bilan

Les probabilités se calculent à partir des branches de l’arbre ou de la loi binomiale. La minoration de $(u_n)$ permet d’établir sa convergence, puis la suite géométrique $(v_n)$ donne sa limite. En géométrie, le vecteur normal sert à obtenir l’équation de la base et à repérer la hauteur de la pyramide.
