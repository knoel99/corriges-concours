# BEL BL — Mathématiques (oral, tronc commun) — 18 juin, planche 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/af5291afdd365dae4102000cffdd21ada86ceb1a#diff-d2f35156e1736ee1b09e01138d5dd05aaa202fc2fae2e10734cede7a9b9fd9cc) |

## Présentation du sujet

La planche comporte deux exercices indépendants à présenter dans l’ordre de son choix, après 90 minutes de préparation. Le premier étudie la croissance et le comportement asymptotique d’une suite récurrente. Le second établit la diagonalisabilité d’un endomorphisme à partir d’une équation polynomiale.

## Exercice 1

### Q1

**(1) Cas où $u_1=1$**

#### Solution

On a $u_1=1$. Si $u_n=n$ pour un entier $n\ge 1$, alors la relation de récurrence donne

$$u_{n+1}=n+\frac{n}{n}.$$

Ainsi $u_{n+1}=n+1$. Par récurrence, pour tout entier $n\ge 1$,

$$\boxed{u_n=n}.$$

### Q2

**(2) Croissance et divergence de $(u_n)$**

#### Solution

Comme $u_1\ge 1$, la suite est bien définie et tous ses termes sont au moins égaux à $1$ par récurrence. En effet, si $u_n\ge 1$, l’accroissement $n/u_n$ est strictement positif. **La suite est donc strictement croissante.**

Pour tout $n\ge 1$,

$$u_{n+1}-2\sqrt n=\frac{(u_n-\sqrt n)^2}{u_n}.$$

Le membre de droite est positif ou nul, donc $u_{n+1}\ge 2\sqrt n$. Cette minoration donne

$$\boxed{\lim_{n\to\infty}u_n=+\infty}.$$

### Q3

**(3a) Récurrence vérifiée par $(v_n)$**

#### Solution

On suppose désormais $u_1>1$. En retranchant $n+1$ à $u_{n+1}$, on obtient

$$v_{n+1}=v_n+\frac{n-u_n}{u_n}.$$

Comme $n-u_n=-v_n$, pour tout $n\ge 1$,

$$\boxed{v_{n+1}=v_n f(u_n)},$$

où $f$ est définie sur $]0,+\infty[$ par

$$\boxed{f(t)=1-\frac1t}.$$

### Q4

**(3b) Convergence de $(v_n)$**

#### Solution

D’après (2), $u_n\ge u_1$ pour tout $n\ge 1$. Puisque $u_1>1$, le facteur $f(u_n)$ appartient à $]0,1[$. Le terme initial $v_1=u_1-1$ est strictement positif. La relation obtenue en (3a) montre donc par récurrence que $v_n>0$ pour tout $n\ge 1$ et donne

$$v_{n+1}<v_n.$$

**La suite $(v_n)$ est décroissante et minorée par zéro, donc elle converge.**

### Q5

**(3c) Limite de $u_n/n$**

#### Solution

La définition de $v_n$ donne

$$\frac{u_n}{n}=1+\frac{v_n}{n}.$$

Comme $(v_n)$ converge, elle est bornée. Le quotient $v_n/n$ tend donc vers zéro, d’où

$$\boxed{\lim_{n\to\infty}\frac{u_n}{n}=1}.$$

## Exercice 2

### Q6

**(1) Factorisation**

#### Solution

En développant la composition, on obtient

$$(f-a\,\mathrm{Id})\circ(f-b\,\mathrm{Id})=f\circ f-(a+b)f+ab\,\mathrm{Id}.$$

Les réels $3$ et $5$ ont pour somme $8$ et pour produit $15$. Un choix de réels distincts qui convient est

$$\boxed{(a,b)=(3,5)}.$$

### Q7

**(2) Diagonalisabilité sous l’hypothèse de somme directe**

#### Solution

Pour la suite, soient $a$ et $b$ deux réels distincts vérifiant la factorisation de (1). Notons $E_a=\ker(f-a\,\mathrm{Id})$ et $E_b=\ker(f-b\,\mathrm{Id})$. Sous l’hypothèse $\mathbb R^n=E_a\oplus E_b$, la réunion d’une base de $E_a$ et d’une base de $E_b$ est une base de $\mathbb R^n$.

Un vecteur de la première base est multiplié par $a$ sous l’action de $f$, et un vecteur de la seconde par $b$. La matrice de $f$ dans cette base est donc diagonale. **Ainsi, $f$ est diagonalisable.**

### Q8

**(3a) Intersection des noyaux**

#### Solution

Si $x$ appartient à $E_a\cap E_b$, alors $f(x)=ax$ et $f(x)=bx$. En soustrayant, on obtient

$$(a-b)x=0.$$

Comme $a$ et $b$ sont distincts, $x=0$. Le vecteur nul appartient aux deux noyaux, donc

$$\boxed{E_a\cap E_b=\{0\}}.$$

### Q9

**(3b) Décomposition en somme directe**

#### Solution

Posons $A=f-a\,\mathrm{Id}$ et $B=f-b\,\mathrm{Id}$. La factorisation de (1) et l’hypothèse sur $f$ donnent

$$A\circ B=0.$$

Les deux endomorphismes commutent, puisque $B-A=(a-b)\,\mathrm{Id}$. Il s’ensuit que $B(x)$ appartient à $E_a$ et que $A(x)$ appartient à $E_b$ pour tout $x\in\mathbb R^n$. La différence des facteurs donne

$$x=\frac{B(x)}{a-b}+\frac{A(x)}{b-a}.$$

Les deux termes appartiennent respectivement à $E_a$ et à $E_b$. Ainsi $\mathbb R^n=E_a+E_b$. L’intersection est réduite à zéro d’après (3a), donc

$$\boxed{\mathbb R^n=\ker(f-a\,\mathrm{Id})\oplus\ker(f-b\,\mathrm{Id})}.$$

La question (2) s’applique et donne la diagonalisabilité de $f$.

## Bilan

Dans le premier exercice, la croissance de $(u_n)$ découle de la récurrence, la divergence d’une minoration par $2\sqrt{n}$ au rang $n+1$, et la limite de $u_n/n$ de la convergence de l’écart $u_n-n$. Dans le second, la factorisation fournit une décomposition en deux noyaux qui permet de construire une base de vecteurs propres.
