# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane sujet 2, jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/41f3e4cd866acc2398981b23898167e1b430ad6b#diff-bc748e566cc2f17b01f3d3dc6a510c5ec5e3ec5a2ce3781d898440a6b8ac3bdf) |

## Présentation du sujet

Cette épreuve de quatre heures propose quatre exercices de sept points. Le candidat en choisit trois et le total est ramené sur vingt. Une calculatrice en mode examen actif ou une calculatrice sans mémoire de type collège est autorisée.

Les quatre exercices sont corrigés ci-dessous. Ils portent sur les probabilités, les suites et les fonctions en QCM, le logarithme et les suites, puis la géométrie dans l’espace. Les titres Q1 à Q39 suivent l’ordre du sujet et chaque question conserve son repère d’origine.

## Exercice 1 — Probabilités

### Q1

*Question 1 — Arbre de probabilités*

#### Solution

Les probabilités des deux branches issues d’un même nœud ont pour somme 1. L’arbre complété est le suivant.

```text
Départ
├── R (α)
│   ├── E (0,4)
│   └── non E (0,6)
└── non R (1 − α)
    ├── E (0,7)
    └── non E (0,3)
```

### Q2

*Question 2.a — Probabilité totale*

#### Solution

Les événements $R$ et $\overline R$ forment une partition. La formule des probabilités totales donne

$$
p(E)=p(R)p_R(E)+p(\overline R)p_{\overline R}(E)
$$

$$
p(E)=0{,}4\alpha+0{,}7(1-\alpha)
$$

$$
\boxed{p(E)=0{,}7-0{,}3\alpha}
$$

### Q3

*Question 2.b — Valeur de $\alpha$*

#### Solution

Comme $p(E)=0{,}58$, on résout l’équation $0{,}7-0{,}3\alpha=0{,}58$. On obtient $0{,}3\alpha=0{,}12$, d’où

$$
\boxed{\alpha=0{,}4}
$$

### Q4

*Question 3 — Probabilité conditionnelle*

#### Solution

Sachant que le vélo loué est électrique, la probabilité que ce soit un tout terrain vaut

$$
p_E(\overline R)=\frac{p(\overline R\cap E)}{p(E)}
$$

$$
p_E(\overline R)=\frac{0{,}6\times 0{,}7}{0{,}58}
$$

$$
\boxed{p_E(\overline R)\approx 0{,}72}
$$

### Q5

*Question 4 — Location d’un vélo tout terrain électrique*

#### Solution

Le chemin qui mène de $\overline R$ à $E$ donne

$$
p(\overline R\cap E)=p(\overline R)p_{\overline R}(E)
$$

$$
p(\overline R\cap E)=0{,}6\times 0{,}7
$$

$$
\boxed{p(\overline R\cap E)=0{,}42}
$$

### Q6

*Question 5.a — Loi du prix de location*

#### Solution

La version électrique coûte 15 euros de plus pour chaque type de vélo. Les probabilités s’obtiennent en multipliant les poids le long des chemins correspondants.

| Événement | $R\cap\overline E$ | $\overline R\cap\overline E$ | $R\cap E$ | $\overline R\cap E$ |
| --- | ---: | ---: | ---: | ---: |
| Prix $x$ en euros | 25 | 35 | 40 | 50 |
| $p(X=x)$ | $0{,}24$ | $0{,}18$ | $0{,}16$ | $0{,}42$ |

### Q7

*Question 5.b — Espérance du prix*

#### Solution

$$
\mathbb E(X)=\sum_x x\,p(X=x)
$$

$$
\mathbb E(X)=25\times 0{,}24+35\times 0{,}18+40\times 0{,}16+50\times 0{,}42
$$

$$
\boxed{\mathbb E(X)=39{,}70\ \text{euros}}
$$

Sur un grand nombre de locations choisies dans les mêmes conditions, le prix moyen d’une journée de location est proche de 39,70 euros.

### Q8

*Question 6.a — Loi de $Y$*

#### Solution

Chaque client correspond à une épreuve de Bernoulli dont le succès, louer un vélo électrique, a pour probabilité $0{,}58$. Le tirage avec remise rend les 30 épreuves indépendantes et $Y$ compte les succès. Ainsi,

$$
\boxed{Y\sim\mathcal B(30\,;0{,}58)}
$$

### Q9

*Question 6.b — Exactement 20 locations de vélos électriques*

#### Solution

$$
p(Y=20)=\binom{30}{20}(0{,}58)^{20}(0{,}42)^{10}
$$

$$
\boxed{p(Y=20)\approx 0{,}095}
$$

### Q10

*Question 6.c — Au moins 15 locations de vélos électriques*

#### Solution

Notons $A$ l’événement « au moins 15 locations de vélos électriques ». On additionne les probabilités des valeurs de 15 à 30.

$$
p(A)=\sum_{k=15}^{30}\binom{30}{k}(0{,}58)^k(0{,}42)^{30-k}
$$

$$
\boxed{p(Y\geq 15)\approx 0{,}858}
$$

## Exercice 2 — Suites, fonctions

Le QCM demande le numéro de chaque question et la lettre choisie. Les justifications ci-dessous ne sont pas exigées à l’examen.

### Q11

*Question 1 — Nature d’une suite*

#### Solution

$$
b_{n+1}=0{,}5a_n+1-2
$$

$$
b_{n+1}=0{,}5(a_n-2)
$$

Ainsi, $b_{n+1}=0{,}5b_n$. **Réponse b.** La suite $(b_n)$ est géométrique de raison $0{,}5$.

### Q12

*Question 2 — Termes de deux suites*

#### Solution

Les relations de récurrence donnent $u_1=5$ et $v_1=3$. Au rang suivant, $u_2=5+3\times 3$ et $v_2=5+3$.

$$
\frac{u_2}{v_2}=\frac{14}{8}
$$

$$
\boxed{\frac{u_2}{v_2}=1{,}75}
$$

**Réponse c.**

### Q13

*Question 3 — Valeurs renvoyées par le programme*

#### Solution

Les variables `u` et `v` sont initialisées à $u_0$ et $v_0$. À chaque tour, `c` garde la valeur précédente de `u`, ce qui permet de calculer les deux termes du rang suivant. La boucle `range(1, 11)` effectue dix tours, puis `return` renvoie le dernier couple.

**Réponse d.** Le programme renvoie $u_{10}$ et $v_{10}$.

### Q14

*Question 4 — Convexité*

#### Solution

Sur le graphique, $f'$ est croissante sur $[-4\,;0]$. Donc **$f$ est convexe sur $[-4\,;0]$**. **Réponse b.**

### Q15

*Question 5 — Dérivée seconde au point d’abscisse 1*

#### Solution

La tangente à la courbe de $f'$ en $B(1\,;0)$ passe par $C(0\,;5)$. Son coefficient directeur vaut $f''(1)$.

$$
f''(1)=\frac{0-5}{1-0}
$$

$$
\boxed{f''(1)=-5}
$$

**Réponse d.**

### Q16

*Question 6 — Primitive vérifiant une condition initiale*

#### Solution

Pour $G(x)=(x^2-2x+3)\mathrm e^x$, la dérivation du produit donne

$$
G'(x)=(2x-2+x^2-2x+3)\mathrm e^x
$$

$$
G'(x)=(x^2+1)\mathrm e^x
$$

Ainsi, $G$ est une primitive de $f$. Comme $G(0)=3$, la condition $F(0)=1$ impose de retrancher 2 à $G$.

$$
\boxed{F(x)=(x^2-2x+3)\mathrm e^x-2}
$$

**Réponse b.**

## Exercice 3 — Fonction logarithme, suites · Partie A

### Q17

*Question 1 — Limite en zéro*

#### Solution

Par croissance comparée, $x\ln x$ tend vers 0 quand $x$ tend vers $0$ par valeurs positives. Comme $x$ tend aussi vers 0,

$$
\boxed{\lim_{x\to 0^+} f(x)=0}
$$

### Q18

*Question 2 — Limite en $+\infty$*

#### Solution

$$
f(x)=x(1-\ln x)
$$

Quand $x$ tend vers $+\infty$, le facteur $1-\ln x$ devient arbitrairement négatif. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}
$$

### Q19

*Question 3.a — Dérivée de $f$*

#### Solution

Pour tout $x>0$, la dérivée du produit $x\ln x$ donne

$$
f'(x)=1-\left(\ln x+x\times\frac{1}{x}\right)
$$

$$
\boxed{f'(x)=-\ln x}
$$

### Q20

*Question 3.b — Variations de $f$*

#### Solution

Le logarithme s’annule en 1. Comme il est strictement croissant, $f'$ est positive sur $]0\,;1[$ et négative sur $]1\,;+\infty[$. On a $f(1)=1$. Ainsi, **$f$ est strictement croissante jusqu’à 1, puis strictement décroissante**.

| $x$ | $0$ (exclu) | | $1$ | | $+\infty$ |
| --- | ---: | :---: | :---: | :---: | ---: |
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ (limite) | $\nearrow$ | $1$ | $\searrow$ | $-\infty$ |

### Q21

*Question 4 — Équation $f(x)=x$*

#### Solution

Sur $]0\,;+\infty[$, l’équation $f(x)=x$ équivaut à $x\ln x=0$. Comme $x>0$, cela équivaut à $\ln x=0$. **L’unique solution est $x=1$.**

## Exercice 3 — Partie B

### Q22

*Question 1 — Encadrement par récurrence*

#### Solution

Soit $P_n$ la propriété $0{,}5\leq u_n\leq u_{n+1}\leq 1$.

**Initialisation.** On a $u_0=0{,}5$. Puisque $\ln(0{,}5)<0$, la relation de récurrence donne $u_1\geq u_0$.

La croissance de $f$ sur $[0{,}5\,;1]$ donne $f(0{,}5)\leq f(1)$. On en déduit $u_1\leq 1$. Ainsi $P_0$ est vraie.

**Hérédité.** Supposons $P_n$ vraie pour un entier naturel $n$. La fonction $f$ est croissante sur $[0{,}5\,;1]$. On a donc $f(u_n)\leq f(u_{n+1})$ et $f(u_{n+1})\leq f(1)$.

On obtient $u_{n+1}\leq u_{n+2}$ et $u_{n+2}\leq 1$. Comme $u_{n+1}\geq 0{,}5$, $P_{n+1}$ est vraie.

Par récurrence, **$0{,}5\leq u_n\leq u_{n+1}\leq 1$ pour tout entier naturel $n$.**

### Q23

*Question 2.a — Convergence*

#### Solution

L’encadrement précédent montre que $(u_n)$ est croissante et majorée par 1. **La suite converge** d’après le théorème de convergence des suites monotones.

### Q24

*Question 2.b — Valeur de la limite*

#### Solution

La limite $l$ appartient à $[0{,}5\,;1]$. Comme $f$ est continue sur cet intervalle, le passage à la limite dans $u_{n+1}=f(u_n)$ donne $l=f(l)$. D’après la partie A, l’unique solution positive est 1.

$$
\boxed{l=1}
$$

## Exercice 3 — Partie C

### Q25

*Question 1 — Maximum de $f_k$*

#### Solution

Pour $x>0$, on a

$$
f_k'(x)=k-1-\ln x
$$

La dérivée s’annule lorsque $\ln x=k-1$, soit pour $x=\mathrm e^{k-1}$. Par stricte croissance de $\ln$, elle est positive avant cette valeur et négative après. Ainsi **$f_k$ admet un maximum $y_k$** atteint en

$$
\boxed{x_k=\mathrm e^{k-1}}
$$

### Q26

*Question 2 — Valeur du maximum*

#### Solution

On évalue $y_k=f_k(x_k)$ en utilisant $\ln x_k=k-1$.

$$
y_k=kx_k-x_k(k-1)
$$

$$
\boxed{y_k=x_k}
$$

## Exercice 4 — Géométrie dans l’espace

### Q27

*Question 1.a — Vecteur directeur de $\mathcal D'$*

#### Solution

Les coefficients du paramètre $t$ dans les trois coordonnées donnent le vecteur directeur

$$
\boxed{\vec u'=\begin{pmatrix}0\\1\\1\end{pmatrix}}
$$

### Q28

*Question 1.b — Comparaison des directions*

#### Solution

La troisième coordonnée de $\vec u$ est nulle et celle de $\vec u'$ vaut 1. Ces deux vecteurs non nuls sont donc non colinéaires. **Les droites $\mathcal D$ et $\mathcal D'$ sont non parallèles.**

### Q29

*Question 1.c — Représentation paramétrique de $\mathcal D$*

#### Solution

La droite passe par $A(2\,;4\,;0)$ et a pour vecteur directeur $\vec u$ de coordonnées $(1\,;2\,;0)$. Pour un paramètre $s$ réel, une représentation de $\mathcal D$ est donnée par

$$
\begin{cases}
x=2+s\\
y=4+2s\\
z=0
\end{cases}
$$

### Q30

*Question 2 — Direction de la perpendiculaire commune*

#### Solution

Pour $\vec v$ de coordonnées $(2\,;-1\,;1)$, le calcul des produits scalaires donne

$$
\vec v\cdot\vec u=2-2
$$

$$
\vec v\cdot\vec u'=-1+1
$$

Les deux produits sont nuls. Comme $\vec u$ et $\vec u'$ sont non colinéaires, ils définissent les directions d’un plan dont $\vec v$ est un vecteur normal. La direction de $\Delta$ est elle aussi normale à ce plan. **Le vecteur $\vec v$ est donc un vecteur directeur de $\Delta$.**

### Q31

*Question 3.a — Vecteur normal au plan $\mathcal P$*

#### Solution

Pour $\vec n$ de coordonnées $(2\,;-1\,;-5)$,

$$
\vec n\cdot\vec u=2-2
$$

$$
\vec n\cdot\vec v=4+1-5
$$

Ces produits sont nuls. Les deux vecteurs $\vec u$ et $\vec v$ dirigent $\mathcal P$ et sont non colinéaires. **Le vecteur $\vec n$, non nul et orthogonal à ces deux directions, est normal au plan.**

### Q32

*Question 3.b — Équation de $\mathcal P$*

#### Solution

D’après le vecteur normal, une équation de $\mathcal P$ est de la forme $2x-y-5z+c=0$. Le point $A$ appartient au plan, donc $2\times 2-4+c=0$. On obtient $c=0$.

$$
\boxed{2x-y-5z=0}
$$

### Q33

*Question 3.c — Intersection de $\mathcal D'$ et de $\mathcal P$*

#### Solution

Le point $M'$ appartient à $\Delta$, qui est contenue dans $\mathcal P$. Il appartient également à $\mathcal D'$. En substituant les coordonnées d’un point de cette droite dans l’équation du plan, on obtient

$$
2\times 3-(3+t)-5(3+t)=0
$$

$$
-12-6t=0
$$

Il y a une unique solution $t=-2$. Elle donne l’unique point d’intersection de $\mathcal D'$ et $\mathcal P$, soit **$M'(3\,;1\,;1)$.**

### Q34

*Question 4.a — Représentation paramétrique de $\Delta$*

#### Solution

La droite $\Delta$ passe par $M'(3\,;1\,;1)$. Elle est dirigée par $\vec v$, de coordonnées $(2\,;-1\,;1)$. Pour un paramètre $\lambda$ réel, une représentation de $\Delta$ est donnée par

$$
\begin{cases}
x=3+2\lambda\\
y=1-\lambda\\
z=1+\lambda
\end{cases}
$$

### Q35

*Question 4.b — Coordonnées de $M$*

#### Solution

Tout point de $\mathcal D$ a une troisième coordonnée nulle. Imposer cette coordonnée sur $\Delta$ donne $1+\lambda=0$, donc $\lambda=-1$.

Le point obtenu, **$M(1\,;2\,;0)$**, correspond également au paramètre $s=-1$ dans la représentation de $\mathcal D$.

### Q36

*Question 4.c — Distance entre les deux droites*

#### Solution

Dans le repère orthonormé, le vecteur $\overrightarrow{MM'}$ a pour coordonnées $(2\,;-1\,;1)$. Sa norme vaut

$$
MM'=\sqrt{2^2+(-1)^2+1^2}
$$

$$
\boxed{MM'=\sqrt{6}}
$$

### Q37

*Question 5.a — Position de $d$ par rapport au plan $\mathcal P$*

#### Solution

Un vecteur directeur $\vec w$ de $d$ a pour coordonnées $(5\,;5\,;1)$. On a

$$
\vec n\cdot\vec w=2\times 5-5-5
$$

Le produit est nul, donc la direction de $d$ est parallèle au plan. Le point $(0\,;2\,;1)$ de $d$ donne $2\times 0-2-5=-7$ dans le membre gauche de l’équation du plan. **La droite $d$ est strictement parallèle à $\mathcal P$.**

### Q38

*Question 5.b — Volume du tétraèdre*

#### Solution

Les droites $\mathcal D$ et $\Delta$ se coupent perpendiculairement en $M$. Le triangle de base $AMM'$ est donc rectangle en $M$.

Le vecteur $\overrightarrow{MA}$ a pour coordonnées $(1\,;2\,;0)$, donc $AM=\sqrt{5}$. Avec $MM'=\sqrt{6}$, l’aire de la base est

$$
\mathcal B=\frac{AM\times MM'}{2}
$$

$$
\mathcal B=\frac{\sqrt{30}}{2}
$$

Le plan de cette base est $\mathcal P$. La hauteur issue de $N$ est donc $\ell$, d’où

$$
\boxed{V=\frac{\sqrt{30}}{6}\,\ell}
$$

### Q39

*Question 5.c — Égalité des volumes*

#### Solution

La translation de vecteur $\overrightarrow{N_1N_2}$ laisse $\mathcal P$ invariant, car ce vecteur est orthogonal à $\vec n$. Elle conserve les distances, donc les deux sommets sont à la même distance du plan.

Comme les tétraèdres ont la même base $AMM'$ et la même hauteur, **leurs volumes sont égaux.**

## Bilan

- **Exercice 1.** Le prix journalier moyen est de 39,70 euros. Pour trente clients, les probabilités d’obtenir exactement vingt locations électriques ou d’en obtenir au moins quinze valent respectivement $0{,}095$ et $0{,}858$ au millième.
- **Exercice 2.** Les réponses au QCM, dans l’ordre, sont **b, c, d, b, d, b**.
- **Exercice 3.** La suite converge vers 1. Pour tout réel $k$, le point où $f_k$ atteint son maximum a pour abscisse et ordonnée $\mathrm e^{k-1}$.
- **Exercice 4.** La distance entre les droites est $\sqrt{6}$. Le volume du tétraèdre vaut $\ell\sqrt{30}/6$ et reste constant quand $N$ parcourt $d$.
