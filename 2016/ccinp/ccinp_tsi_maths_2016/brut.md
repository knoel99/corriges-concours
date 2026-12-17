# CCINP TSI — Maths 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve du 3 mai 2016 dure quatre heures, avec calculatrice autorisée. Ses trois problèmes sont indépendants.

- **Problème I, Q1 à Q12.** Une étude de fonction permet de majorer l’erreur commise en approchant un point fixe par itération.
- **Problème II, Q13 à Q29.** Des intégrales impropres définissent un produit scalaire sur les polynômes. On construit une base orthogonale à partir d’un endomorphisme.
- **Problème III, Q30 à Q43.** Une matrice décrit l’évolution de deux ampoules. On en déduit l’espérance et la variance du nombre d’ampoules encore allumées.

Chaque solution reprend le repère de l’énoncé. Les sous-questions lettrées ont chacune un numéro Q.

## Problème I

On pose $f(x)=\sqrt{x^2-x+1}$. À partir de $u_0\in\left]0,1\right[$, on définit la suite par $u_{n+1}=f(u_n)$.

### Q1

#### Solution

**I.1. a)** Pour tout réel $x$, le développement du carré donne

$$
\begin{aligned}
\left(x-\frac12\right)^2+\frac34
&=x^2-x+\frac14+\frac34\\
&=\boxed{x^2-x+1}.
\end{aligned}
$$

### Q2

#### Solution

**I.1. b)** Le carré étant positif ou nul, le radicand est minoré par $3/4$. Ainsi **$f$ est définie sur $\mathbb R$** et à valeurs réelles.

Le terme $u_0$ est réel. Si $u_n$ est un réel bien défini, son image par $f$ l’est aussi. Par récurrence, **tous les termes de la suite sont bien définis**.

### Q3

#### Solution

**I.1. c)** Pour $x\in[0,1]$, la distance de $x$ à $1/2$ est au plus $1/2$. Le carré de cette distance appartient à $[0,1/4]$. La forme canonique de Q1 et la croissance de la racine carrée donnent

$$
\boxed{f(x)\in\left[\frac{\sqrt3}{2},1\right]}
$$

Cet intervalle est inclus dans $[0,1]$.

### Q4

#### Solution

**I.1. d)** Le terme initial appartient à $[0,1]$. Si $u_n$ appartient à cet intervalle, Q3 assure que $f(u_n)$ y appartient encore. Par récurrence, pour tout entier naturel $n$,

$$
\boxed{u_n\in[0,1]}
$$

### Q5

#### Solution

**I.2. a)** Posons $g(x)=x^2-x+1$. Ce polynôme est dérivable sur $\mathbb R$, de dérivée $g'(x)=2x-1$. Q2 garantit que les valeurs de ce polynôme sont strictement positives.

La racine carrée étant dérivable sur $]0,+\infty[$, la composée $f$ est dérivable sur $\mathbb R$ et

$$
\begin{aligned}
f'(x)&=\frac{g'(x)}{2\sqrt{g(x)}}\\
&=\boxed{\frac{2x-1}{2\sqrt{x^2-x+1}}}.
\end{aligned}
$$

Le dénominateur est strictement positif. Le signe de $2x-1$ donne le **tableau de variations** suivant.

$$
\begin{array}{c|ccccc}
x&0&&1/2&&1\\
\hline
f'(x)&-1/2&-&0&+&1/2\\
\hline
f(x)&1&\searrow&\sqrt3/2&\nearrow&1
\end{array}
$$

### Q6

#### Solution

**I.2. b)** Pour $x\in[0,1]$, on a

$$
f(x)^2-x^2=1-x.
$$

Le second membre est positif ou nul. Comme $f(x)$ et $x$ sont tous deux positifs ou nuls,

$$
\boxed{f(x)\ge x}
$$

L’égalité a lieu uniquement en $1$.

### Q7

#### Solution

**I.2. c)** Dans un repère orthonormé, tracer le carré unité de **10 cm de côté** et sa diagonale d’équation $y=x$. La courbe, symétrique par rapport à la droite $x=1/2$ car $f(1-x)=f(x)$, passe par les points suivants.

$$
\begin{array}{c|ccccc}
x&0&1/4&1/2&3/4&1\\
\hline
f(x)&1&\sqrt{13}/4&\sqrt3/2&\sqrt{13}/4&1
\end{array}
$$

La courbe descend jusqu’au point de tangence $S(1/2,\sqrt3/2)$ puis remonte jusqu’à $(1,1)$, son seul point commun avec la bissectrice. Tracer en $S$ la **tangente horizontale** d’équation $y=\sqrt3/2$.

Pour cette question uniquement, on pose $u_0=1/4$. Partir du point $(1/4,0)$. Monter verticalement jusqu’à $(u_0,u_1)$, puis aller horizontalement jusqu’à $(u_1,u_1)$. Répéter ces deux déplacements, de la bissectrice à la courbe puis de la courbe à la bissectrice.

Le détail ci-dessous agrandit verticalement la bande supérieure du carré. Les points dessinent la courbe, les tirets marquent la tangente et les traits obliques suivent la bissectrice.

```text
   y
1,00 ●                                                           ●
     │•                                                         ●
0,98 │ ••                                                     ●─┘
     │   •                                                   •│╱
0,96 │    •                                                 • │╱
     │     ••                                             •●──┘
0,94 │       •                                           • │ ╱
     │        ••                                       ••  │ ╱
0,92 │          ••                                   ••    │╱
     │            ••                               ••      │╱
0,90 │              ●──────────────────────────────────────┘
     │              │ •••                     •••         ╱
0,88 │              │    •••               •••            ╱
     │- - - - - - - │ - - - •••••••●••••••• - - - - - - -╱- - - -
0,86 │              │                                    ╱
     │              │                                   ╱
0,84 │              │                                  ╱
     0             0,25           0,50           0,75            1  x
```

**Les abscisses obtenues** se lisent en projetant sur l’axe horizontal les points atteints sur la diagonale. On a $u_1=\sqrt{13}/4$ puis $u_2=\sqrt{29-4\sqrt{13}}/4$. Les valeurs calculées et les distances à l’origine sont arrondies ci-dessous.

$$
\begin{array}{c|ccccc}
n&0&1&2&3&4\\
\hline
u_n&0{,}2500&0{,}9014&0{,}9545&0{,}9781&0{,}9892\\
10u_n\ \text{(cm)}&2{,}50&9{,}01&9{,}55&9{,}78&9{,}89
\end{array}
$$

### Q8

#### Solution

**I.2. d)** Sur $[0,1]$, le numérateur de la dérivée trouvée en Q5 a une valeur absolue au plus égale à $1$. D’après Q3, le dénominateur $2f(x)$ est au moins égal à $\sqrt3$. Ainsi

$$
\boxed{\lvert f'(x)\rvert\le\frac1{\sqrt3}}
$$

### Q9

#### Solution

**I.3. a)** En substituant $1$ à $x$ dans le radicand, on obtient $1-1+1=1$. Ainsi

$$
\boxed{f(1)=1}
$$

### Q10

#### Solution

**I.3. b)** Les réels $u_n$ et $1$ appartiennent à $[0,1]$ d’après Q4. Sur cet intervalle, $f$ est dérivable et sa dérivée vérifie la majoration de Q8.

Comme $f(1)=1$ et $f(u_n)=u_{n+1}$, l’inégalité des accroissements finis donne

$$
\boxed{\lvert 1-u_{n+1}\rvert\le\frac1{\sqrt3}\lvert 1-u_n\rvert}
$$

### Q11

#### Solution

**I.3. c)** Au rang zéro, la majoration cherchée est une égalité. À chaque passage au rang suivant, Q10 multiplie le majorant par $1/\sqrt3$. Par récurrence, pour tout entier naturel $n$,

$$
\boxed{\lvert 1-u_n\rvert\le\left(\frac1{\sqrt3}\right)^n\lvert 1-u_0\rvert}
$$

### Q12

#### Solution

**I.3. d)** La raison $1/\sqrt3$ est comprise strictement entre $0$ et $1$. Le majorant de Q11 tend vers zéro, donc la distance de $u_n$ à $1$ tend vers zéro. Ainsi

$$
\boxed{\lim_{n\to+\infty}u_n=1}
$$

## Problème II — Étude d’une intégrale

Pour $n\in\mathbb N$, on étudie l’intégrale impropre

$$
I_n=\int_0^{+\infty}t^n e^{-t}\,\mathrm dt.
$$

### Q13

#### Solution

**II.1.** Pour tout $A>0$, on a

$$
\int_0^A e^{-t}\,\mathrm dt=1-e^{-A}.
$$

Le second membre tend vers $1$ lorsque $A$ tend vers $+\infty$. L’intégrale converge et

$$
\boxed{I_0=1}
$$

### Q14

#### Solution

**II.2. a)** Fixons $A>0$. Sur $[0,A]$, on dérive $t\mapsto t^{n+1}$ et on choisit $t\mapsto-e^{-t}$ comme primitive de $t\mapsto e^{-t}$.

Les deux fonctions sont de classe $\mathcal C^1$. L’intégration par parties donne

$$
\begin{aligned}
\int_0^A t^{n+1}e^{-t}\,\mathrm dt
&=\left[-t^{n+1}e^{-t}\right]_0^A+(n+1)\int_0^A t^n e^{-t}\,\mathrm dt\\
&=\boxed{-A^{n+1}e^{-A}+(n+1)\int_0^A t^n e^{-t}\,\mathrm dt}.
\end{aligned}
$$

Le terme à l’origine est nul puisque $n+1$ est strictement positif.

### Q15

#### Solution

**II.2. b)** À $n$ fixé, l’exponentielle l’emporte sur la puissance $A^{n+1}$ en $+\infty$. Par croissances comparées,

$$
\boxed{\lim_{A\to+\infty} A^{n+1}e^{-A}=0}
$$

### Q16

#### Solution

**II.2. c)** Par hypothèse, l’intégrale tronquée d’indice $n$ tend vers $I_n$. D’après Q15, le terme de bord de Q14 tend vers zéro. Le membre de gauche de Q14 admet donc une limite finie. Cela prouve **la convergence de $I_{n+1}$** et donne

$$
\boxed{I_{n+1}=(n+1)I_n}
$$

### Q17

#### Solution

**II.3.** La propriété « $I_n$ converge et vaut $n!$ » est vraie au rang zéro par Q13, puisque $0!=1$. Si elle est vraie au rang $n$, Q16 donne la convergence au rang suivant et la valeur $(n+1)n!$, soit $(n+1)!$.

Par récurrence, pour tout $n\in\mathbb N$,

$$
\boxed{\int_0^{+\infty}t^n e^{-t}\,\mathrm dt=n!}
$$

## Problème II — Étude d’un produit scalaire

On travaille dans $E=\mathbb R_3[X]$. Pour deux polynômes $P$ et $Q$ de cet espace, on pose

$$
\langle P,Q\rangle=\int_0^{+\infty}P(t)Q(t)e^{-t}\,\mathrm dt.
$$

### Q18

#### Solution

**II.4.** Le produit $PQ$ est de degré au plus six. Écrivons $PQ=c_0+c_1X+\cdots+c_6X^6$. Chaque monôme pondéré a une intégrale absolument convergente par Q17. Par combinaison linéaire finie, **l’intégrale converge absolument** et

$$
\langle P,Q\rangle=c_0\,0!+c_1\,1!+\cdots+c_6\,6!.
$$

### Q19

#### Solution

**II.5.** La forme est bilinéaire par distributivité et linéarité de l’intégrale, et symétrique par commutativité du produit. Elle est positive car l’intégrande de $\langle P,P\rangle$ est $P(t)^2e^{-t}$.

Si $\langle P,P\rangle=0$, cette fonction continue et positive ou nulle est identiquement nulle sur $[0,+\infty[$. En effet, toute valeur strictement positive entraînerait une intégrale strictement positive sur un petit intervalle. Comme l’exponentielle ne s’annule pas, $P$ admet une infinité de racines et est donc le polynôme nul.

La forme est ainsi définie positive. **C’est un produit scalaire sur $E$.**

## Problème II — Construction d’une base orthogonale

On considère l’application donnée par $\Phi(P)=XP''+(1-X)P'$ et la base canonique $\mathcal B_c=(1,X,X^2,X^3)$.

### Q20

#### Solution

**II.6.** La dérivation et la multiplication par un polynôme fixé sont linéaires. L’application $\Phi$ est une somme de composées de ces opérations, donc elle est linéaire.

Si $P$ est de degré au plus trois, $XP''$ est de degré au plus deux et $(1-X)P'$ de degré au plus trois, les termes nuls étant admis.

Ainsi **$\Phi$ est un endomorphisme de $E$**.

### Q21

#### Solution

**II.7.** L’image de la constante $1$ est nulle. Pour $k\in\{1,2,3\}$,

$$
\begin{aligned}
\Phi(X^k)&=k(k-1)X^{k-1}+k(1-X)X^{k-1}\\
&=k^2X^{k-1}-kX^k.
\end{aligned}
$$

En degrés un, deux et trois, les images des monômes sont respectivement $1-X$, $4X-2X^2$ et $9X^2-3X^3$. En plaçant leurs coordonnées en colonnes après la première colonne nulle, on obtient

$$
\boxed{\operatorname{Mat}_{\mathcal B_c}(\Phi)=
\begin{pmatrix}
0&1&0&0\\
0&-1&4&0\\
0&0&-2&9\\
0&0&0&-3
\end{pmatrix}}
$$

### Q22

#### Solution

**II.8.** La matrice est triangulaire supérieure. Ses valeurs propres sont les coefficients diagonaux, donc

$$
\boxed{\operatorname{Sp}(\Phi)=\{0,-1,-2,-3\}}
$$

Ces quatre valeurs propres réelles sont distinctes et $E$ est de dimension quatre. **L’endomorphisme $\Phi$ est diagonalisable.**

### Q23

#### Solution

**II.9.** Pour un polynôme unitaire de degré $m$, le coefficient de $X^m$ dans son image vaut $-m$ d’après Q21, y compris pour une constante.

Si $\Phi(P_k)=-kP_k$, il faut donc que $P_k$ soit de degré $k$.

Pour $k=0$, la constante unitaire convient, d’où

$$
\boxed{P_0=1}
$$

Pour $k=1$, écrivons $P_1=X+a$. Son image $1-X$ doit être égale à $-X-a$, d’où $a=-1$.

$$
\boxed{P_1=X-1}
$$

Pour $k=2$, écrivons $P_2=X^2+aX+b$. On obtient

$$
\Phi(P_2)=-2X^2+(4-a)X+a.
$$

L’identification avec $-2P_2$ donne

$$
\begin{aligned}
4-a&=-2a,\\
a&=-2b.
\end{aligned}
$$

Il vient $a=-4$ puis $b=2$, donc

$$
\boxed{P_2=X^2-4X+2}
$$

Pour la suite, un vecteur propre associé à $-3$ existe par Q22. Son degré est trois et on peut le rendre unitaire en le divisant par son coefficient dominant. On le note $P_3$.

### Q24

#### Solution

**II.10. a)** La fonction définie par $f(t)=tP'(t)e^{-t}$ est de classe $\mathcal C^1$ sur $[0,+\infty[$, car c’est le produit d’un polynôme par une exponentielle. En dérivant,

$$
\begin{aligned}
f'(t)&=\bigl(P'(t)+tP''(t)-tP'(t)\bigr)e^{-t}\\
&=\boxed{\Phi(P)(t)e^{-t}}.
\end{aligned}
$$

### Q25

#### Solution

**II.10. b)** Puisque $\Phi(P)$ et $Q$ appartiennent à $E$, leur produit scalaire est bien défini par Q18. Q24 permet d’écrire

$$
\begin{aligned}
\langle\Phi(P),Q\rangle
&=\int_0^{+\infty}\Phi(P)(t)Q(t)e^{-t}\,\mathrm dt\\
&=\boxed{\int_0^{+\infty} f'(t)Q(t)\,\mathrm dt}.
\end{aligned}
$$

### Q26

#### Solution

**II.10. c)** Pour $A>0$, une intégration par parties entre fonctions de classe $\mathcal C^1$ donne

$$
\int_0^A f'(t)Q(t)\,\mathrm dt=\left[f(t)Q(t)\right]_0^A-\int_0^A tP'(t)Q'(t)e^{-t}\,\mathrm dt.
$$

À l’origine, $f(0)=0$. En $+\infty$, le produit $AP'(A)Q(A)e^{-A}$ tend vers zéro par croissances comparées.

Enfin, $XP'Q'$ est de degré au plus cinq, donc l’intégrale de droite converge lorsque $A$ tend vers $+\infty$ par Q17 et linéarité. Avec Q25,

$$
\boxed{\langle\Phi(P),Q\rangle=-\int_0^{+\infty} tP'(t)Q'(t)e^{-t}\,\mathrm dt}
$$

### Q27

#### Solution

**II.10. d)** Le membre de droite de Q26 est invariant par échange de $P$ et $Q$. Il vaut donc aussi $\langle\Phi(Q),P\rangle$. Par symétrie du produit scalaire,

$$
\boxed{\langle\Phi(P),Q\rangle=\langle P,\Phi(Q)\rangle}
$$

### Q28

#### Solution

**II.11.** Pour deux indices distincts $i$ et $j$ de $\{0,1,2,3\}$, Q27 appliquée aux vecteurs propres donne par bilinéarité

$$
-i\langle P_i,P_j\rangle=-j\langle P_i,P_j\rangle.
$$

Il en résulte

$$
(i-j)\langle P_i,P_j\rangle=0.
$$

Comme $i-j$ est non nul, **$P_i$ et $P_j$ sont orthogonaux**.

### Q29

#### Solution

**II.12.** Les quatre vecteurs propres sont non nuls et deux à deux orthogonaux. Considérons une combinaison linéaire nulle de ces vecteurs et notons $\lambda_j$ le coefficient de $P_j$. En prenant le produit scalaire avec $P_j$, on obtient $\lambda_j\langle P_j,P_j\rangle=0$. Le produit scalaire étant défini positif, chaque coefficient est nul.

Cette famille libre a quatre éléments dans un espace de dimension quatre. **La famille $(P_0,P_1,P_2,P_3)$ est une base orthogonale de $\mathbb R_3[X]$.**

## Problème III — Mise en place du problème

Deux ampoules indépendantes sont allumées à l’instant initial. D’un instant au suivant, chacune des ampoules encore allumées le reste avec probabilité $1/2$. Une ampoule grillée le demeure.

On note $X_n$ le nombre d’ampoules allumées et $p_{n,j}=\mathbb P(X_n=j)$. Le vecteur colonne $U_n$ rassemble ces probabilités dans l’ordre $0,1,2$.

### Q30

#### Solution

**III.1.** Les deux ampoules sont initialement allumées. La loi de $X_0$ est donc concentrée en $2$. Son vecteur de probabilités est

$$
\boxed{U_0=\begin{pmatrix}0\\0\\1\end{pmatrix}}
$$

La variable étant constante, son espérance est sa valeur et son écart à la moyenne est nul. Ainsi

$$
\begin{aligned}
\boxed{\mathbb E(X_0)=2}\\
\boxed{V(X_0)=0}
\end{aligned}
$$

### Q31

#### Solution

**III.2.** Notons $a_{ij}$ la probabilité de passer de $j$ ampoules allumées à $i$ en un pas. Lorsque $p_{n,j}>0$, il s’agit de $\mathbb P_{(X_n=j)}(X_{n+1}=i)$.

Sachant que les deux ampoules sont allumées, leur maintien simultané a pour probabilité le produit des deux probabilités de maintien, par indépendance. Pour qu’une seule reste allumée, on a deux cas disjoints équiprobables selon l’ampoule qui grille. Par conséquent,

$$
\begin{aligned}
a_{22}&=\left(\frac12\right)^2\\
&=\boxed{\frac14},\\
a_{12}&=2\times\frac12\times\frac12\\
&=\boxed{\frac12}.
\end{aligned}
$$

### Q32

#### Solution

**III.3.** Les **sept autres probabilités de transition** sont données ci-dessous. L’arrivée $i$ se lit en ligne et le départ $j$ en colonne. Les tirets renvoient à Q31.

$$
\begin{array}{c|ccc}
i\backslash j&0&1&2\\
\hline
0&1&1/2&1/4\\
1&0&1/2&\text{—}\\
2&0&0&\text{—}
\end{array}
$$

Ces valeurs sont des probabilités conditionnelles pour tout $n\ge1$. Au rang zéro, les états de départ $0$ et $1$ sont impossibles. Les valeurs correspondantes décrivent la règle de transition, le conditionnement sur ces événements de probabilité nulle étant indéfini.

### Q33

#### Solution

**III.4.** On applique la formule des probabilités totales selon la valeur de $X_n$. Les états de probabilité nulle apportent une contribution nulle. Pour une ampoule à l’arrivée, on trouve

$$
\boxed{p_{n+1,1}=0\,p_{n,0}+\frac12p_{n,1}+\frac12p_{n,2}}
$$

De même, pour les deux autres états,

$$
\begin{aligned}
p_{n+1,0}&=p_{n,0}+\frac12p_{n,1}+\frac14p_{n,2},\\
p_{n+1,2}&=\frac14p_{n,2}.
\end{aligned}
$$

En rangeant les coefficients de chaque état de départ en colonne, on obtient

$$
A=\begin{pmatrix}
1&1/2&1/4\\
0&1/2&1/2\\
0&0&1/4
\end{pmatrix}
$$

et, pour tout $n\in\mathbb N$,

$$
\boxed{U_{n+1}=AU_n}
$$

## Problème III — Espérance et variance des $X_n$

On utilise les deux matrices lignes de l’énoncé

$$
\begin{aligned}
L_1&=\begin{pmatrix}0&1&2\end{pmatrix},\\
L_2&=\begin{pmatrix}0&1&4\end{pmatrix}.
\end{aligned}
$$

### Q34

#### Solution

**III.5. a) — Calcul de l’espérance.** En pondérant chaque valeur par sa probabilité, on obtient

$$
\begin{aligned}
\mathbb E(X_n)&=0\,p_{n,0}+p_{n,1}+2p_{n,2}\\
&=\boxed{L_1U_n}.
\end{aligned}
$$

### Q35

#### Solution

**III.5. b)** Le produit $L_1A$ est la somme de la deuxième ligne de $A$ et du double de la troisième. Ainsi

$$
\begin{aligned}
L_1A&=\begin{pmatrix}0&1/2&1\end{pmatrix}\\
&=\frac12 L_1.
\end{aligned}
$$

D’après Q33 et Q34,

$$
\begin{aligned}
\mathbb E(X_{n+1})&=(L_1A)U_n\\
&=\boxed{\frac12\mathbb E(X_n)}.
\end{aligned}
$$

### Q36

#### Solution

**III.5. c)** L’espérance suit une progression géométrique de premier terme $2$ au rang zéro et de raison $1/2$. Ainsi

$$
\boxed{\mathbb E(X_n)=2^{1-n}}
$$

### Q37

#### Solution

**III.6. a) — Calcul du moment d’ordre 2.** Notons $m_n=\mathbb E(X_n^2)$. La formule de transfert appliquée à la fonction carré donne

$$
\begin{aligned}
m_n&=0^2p_{n,0}+1^2p_{n,1}+2^2p_{n,2}\\
&=\boxed{L_2U_n}.
\end{aligned}
$$

### Q38

#### Solution

**III.6. b)** En additionnant la deuxième ligne de $A$ et quatre fois la troisième, on obtient

$$
L_2A=\begin{pmatrix}0&1/2&3/2\end{pmatrix}.
$$

Pour que cette ligne soit égale à $\alpha L_1+\beta L_2$, il faut et il suffit que

$$
\begin{aligned}
\alpha+\beta&=\frac12,\\
2\alpha+4\beta&=\frac32.
\end{aligned}
$$

En soustrayant à la seconde équation le double de la première, on trouve $\beta=1/4$, puis $\alpha=1/4$. Donc

$$
\boxed{L_2A=\frac14L_1+\frac14L_2}
$$

### Q39

#### Solution

**III.6. c)** En utilisant successivement Q33, Q38 et Q36,

$$
\begin{aligned}
m_{n+1}&=(L_2A)U_n\\
&=\frac14\mathbb E(X_n)+\frac14m_n\\
&=\frac14m_n+\frac{2^{1-n}}4.
\end{aligned}
$$

Par conséquent,

$$
\boxed{\mathbb E(X_{n+1}^2)=\frac14\mathbb E(X_n^2)+\left(\frac12\right)^{n+1}}
$$

### Q40

#### Solution

**III.6. d)** La suite introduite ici est $u_n=1/2^{n-1}$, soit $u_n=2^{1-n}$. On vérifie que

$$
\begin{aligned}
\frac14u_n+\left(\frac12\right)^{n+1}
&=2^{-n-1}+2^{-n-1}\\
&=2^{-n}\\
&=u_{n+1}.
\end{aligned}
$$

Ainsi **$(u_n)$ satisfait la même relation de récurrence que $(m_n)$**.

### Q41

#### Solution

**III.6. e)** Posons $v_n=m_n-u_n$. En soustrayant les relations de Q39 et Q40, les termes en $2^{-n-1}$ se compensent. Il vient

$$
v_{n+1}=\frac14(m_n-u_n).
$$

La suite **$(v_n)$ est géométrique de raison $1/4$**.

### Q42

#### Solution

**III.6. f)** Comme $X_0$ vaut toujours $2$, on a $m_0=4$. De plus $u_0=2$, donc $v_0=2$.

D’après Q41, $v_n=2\cdot4^{-n}$. En ajoutant $u_n$, on obtient

$$
\boxed{\mathbb E(X_n^2)=2^{1-n}+2\cdot4^{-n}}
$$

### Q43

#### Solution

**III.7.** La formule de la variance, Q36 et Q42 donnent

$$
\begin{aligned}
V(X_n)&=\mathbb E(X_n^2)-\bigl(\mathbb E(X_n)\bigr)^2\\
&=2^{1-n}+2\cdot4^{-n}-4\cdot4^{-n}\\
&=2^{1-n}-2\cdot4^{-n}.
\end{aligned}
$$

Pour tout entier naturel $n$,

$$
\boxed{V(X_n)=2^{1-n}\left(1-2^{-n}\right)}
$$

## Bilan

- **Problème I.** La suite converge vers $1$ avec une erreur majorée par $3^{-n/2}\lvert 1-u_0\rvert$.
- **Problème II.** Les intégrales $I_n$ valent $n!$. L’intégration par parties permet de faire passer $\Phi$ d’un argument du produit scalaire à l’autre. On en déduit l’orthogonalité des quatre polynômes propres.
- **Problème III.** Le nombre moyen d’ampoules allumées est $2^{1-n}$. Sa variance vaut $2^{1-n}(1-2^{-n})$. Les deux quantités tendent vers zéro.
