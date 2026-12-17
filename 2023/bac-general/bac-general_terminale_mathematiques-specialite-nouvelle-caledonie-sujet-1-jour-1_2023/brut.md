# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie sujet 1, jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/de51323e499af7c520b561cc2803c27fa8b5c512#diff-ecab4fd2049be9ef2fbd30abe6c2033aac9b60a33c48eec2584b65f1de654cba) |

## Présentation du sujet

Épreuve écrite de quatre heures (sujet 23MATJ1NC1, cinq pages), calculatrice en mode examen autorisée. Les quatre exercices sont indépendants et notés chacun sur 5 points.

- **Exercice 1** (5 points) — Probabilités conditionnelles et loi binomiale (location de bateaux)
- **Exercice 2** (5 points) — Suite récurrente, raisonnement par récurrence, suite géométrique, Python
- **Exercice 3** (5 points) — QCM : primitive, droites et plans de l'espace, produit scalaire
- **Exercice 4** (5 points) — Fonction avec logarithme : limites, convexité, maximum

Les repères Q1 à Q35 suivent l'ordre des questions et sous-questions. Le numéro d'origine figure sous chaque repère.

## Exercice 1 — Probabilités, partie A

### Q1

*Partie A, question 1 du sujet*

#### Solution

L'énoncé donne $P(V)=0{,}6$ et $P_V(L)=0{,}2$. On en déduit $P(\overline{V})=0{,}4$ et $P_V(\overline{L})=0{,}8$. Les branches issues de $\overline{V}$ sont complétées grâce à la question 4. Dans l'arbre, « non V » et « non L » désignent $\overline{V}$ et $\overline{L}$.

```text
Client
├─ 0,6 → V
│  ├─ 0,2 → L
│  └─ 0,8 → non L
└─ 0,4 → non V
   ├─ 0,75 → L        (question 4)
   └─ 0,25 → non L    (question 4)
```

### Q2

*Partie A, question 2 du sujet*

#### Solution

L'événement cherché est $V\cap\overline{L}$. D'après la formule des probabilités composées :

$$
\begin{aligned}
P(V\cap\overline{L}) &= P(V)\times P_V(\overline{L}) \\
&= 0{,}6\times 0{,}8 \\
&= 0{,}48
\end{aligned}
$$

**La probabilité que le client choisisse un bateau à voile sans prendre l'option PILOTE est 0,48.**

### Q3

*Partie A, question 3 du sujet*

#### Solution

Un client qui ne choisit pas un bateau à voile choisit un bateau à moteur : l'événement cherché est $\overline{V}\cap L$. On calcule d'abord :

$$
\begin{aligned}
P(V\cap L) &= P(V)\times P_V(L) \\
&= 0{,}6\times 0{,}2 \\
&= 0{,}12
\end{aligned}
$$

Les événements $V$ et $\overline{V}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
P(L)=P(V\cap L)+P(\overline{V}\cap L)
$$

D'où, avec $P(L)=0{,}42$ :

$$
\begin{aligned}
P(\overline{V}\cap L) &= P(L)-P(V\cap L) \\
&= 0{,}42-0{,}12 \\
&= 0{,}30
\end{aligned}
$$

**La probabilité que le client choisisse un bateau à moteur et prenne l'option PILOTE est bien égale à 0,30.**

### Q4

*Partie A, question 4 du sujet*

#### Solution

Comme $P(\overline{V})=0{,}4$ est non nulle :

$$
\begin{aligned}
P_{\overline{V}}(L) &= \frac{P(\overline{V}\cap L)}{P(\overline{V})} \\
&= \frac{0{,}30}{0{,}4} \\
&= 0{,}75
\end{aligned}
$$

$$
\boxed{P_{\overline{V}}(L)=0{,}75}
$$

On en déduit $P_{\overline{V}}(\overline{L})=0{,}25$, ce qui complète l'arbre de la question 1.

### Q5

*Partie A, question 5 du sujet*

#### Solution

On cherche $P_L(V)$. Comme $P(L)=0{,}42$ est non nulle :

$$
\begin{aligned}
P_L(V) &= \frac{P(V\cap L)}{P(L)} \\
&= \frac{0{,}12}{0{,}42} \\
&= \frac{2}{7}
\end{aligned}
$$

$$
\boxed{P_L(V)\approx 0{,}29}
$$

**Sachant qu'un client a pris l'option PILOTE, la probabilité qu'il ait choisi un bateau à voile vaut environ 0,29.**

## Exercice 1 — Probabilités, partie B

### Q6

*Partie B, question 1 du sujet*

#### Solution

L'énoncé donne $P_{\overline{L}}(A)=0{,}12$ et $P_L(A)=0{,}005$. De plus, $P(L)=0{,}42$ et $P(\overline{L})=0{,}58$.

$$
\begin{aligned}
P(L\cap A) &= P(L)\times P_L(A) \\
&= 0{,}42\times 0{,}005 \\
&= 0{,}0021
\end{aligned}
$$

$$
\begin{aligned}
P(\overline{L}\cap A) &= P(\overline{L})\times P_{\overline{L}}(A) \\
&= 0{,}58\times 0{,}12 \\
&= 0{,}0696
\end{aligned}
$$

$$
\boxed{P(L\cap A)=0{,}0021}
$$

$$
\boxed{P(\overline{L}\cap A)=0{,}0696}
$$

### Q7

*Partie B, question 2 du sujet*

#### Solution

Les événements $L$ et $\overline{L}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
\begin{aligned}
P(A) &= P(L\cap A)+P(\overline{L}\cap A) \\
&= 0{,}0021+0{,}0696 \\
&= 0{,}0717
\end{aligned}
$$

Chaque location est assimilée au choix d'un client au hasard. Pour $i$ allant de 1 à 1000, soit $Y_i$ la variable aléatoire qui vaut 1 si le $i$-ième bateau loué subit une avarie et 0 sinon. Son espérance est $E(Y_i)=P(A)$. Le nombre d'avaries est $N=Y_1+Y_2+\cdots+Y_{1000}$.

Dans la moyenne pondérée qui définit $E(N)$, on peut regrouper les termes par bateau. Pour le $i$-ième bateau, seuls les cas d'avarie contribuent, pour un poids total de $P(A)$.

$$
\begin{aligned}
E(N) &= E(Y_1)+\cdots+E(Y_{1000}) \\
&= 1000\times P(A) \\
&= 1000\times 0{,}0717 \\
&= 71{,}7
\end{aligned}
$$

**L'entreprise peut s'attendre à environ 72 avaries pour 1000 bateaux loués.**

## Exercice 1 — Probabilités, partie C

### Q8

*Partie C, question 1 du sujet*

#### Solution

$$
\boxed{X\sim\mathcal{B}(40\,;\,0{,}42)}
$$

**Paramètres : $n=40$ et $p=0{,}42$.**

### Q9

*Partie C, question 2 du sujet*

#### Solution

L'événement contraire de $\{X\geq 15\}$ est $\{X\leq 14\}$, donc :

$$
P(X\geq 15)=1-P(X\leq 14)
$$

La calculatrice (fonction de répartition de la loi binomiale de paramètres 40 et 0,42) donne $P(X\leq 14)\approx 0{,}232\,06$. Ainsi :

$$
\boxed{P(X\geq 15)\approx 0{,}768}
$$

## Exercice 2 — Suite définie par récurrence

### Q10

*Question 1.a du sujet*

#### Solution

Avec $n=0$ dans la relation de récurrence :

$$
\begin{aligned}
u_1 &= 5u_0-4\times 0-3 \\
&= 15-0-3 \\
&= 12
\end{aligned}
$$

**On a bien $u_1=12$.**

### Q11

*Question 1.b du sujet*

#### Solution

Avec $n=1$ :

$$
\begin{aligned}
u_2 &= 5u_1-4\times 1-3 \\
&= 60-4-3 \\
&= 53
\end{aligned}
$$

$$
\boxed{u_2=53}
$$

### Q12

*Question 1.c du sujet*

#### Solution

La calculatrice donne les premiers termes :

$$
\begin{array}{c|rrrrrrr}
n & 0 & 1 & 2 & 3 & 4 & 5 & 6 \\
\hline
u_n & 3 & 12 & 53 & 254 & 1\,255 & 6\,256 & 31\,257
\end{array}
$$

**Conjecture : la suite $(u_n)$ est croissante et tend vers $+\infty$.**

### Q13

*Question 2.a du sujet*

#### Solution

Pour tout entier naturel $n$, on note $\mathcal{P}(n)$ la propriété : $u_n\geq n+1$.

**Initialisation.** On a $u_0=3$, et $3\geq 0+1$ : $\mathcal{P}(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ soit vraie, c'est-à-dire $u_n\geq n+1$. Montrons que $u_{n+1}\geq n+2$. En multipliant les deux membres par 5, qui est positif :

$$
5u_n\geq 5n+5
$$

En retranchant $4n+3$ aux deux membres :

$$
5u_n-4n-3\geq 5n+5-4n-3
$$

$$
u_{n+1}\geq n+2
$$

Donc $\mathcal{P}(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang 0 et héréditaire. D'après le principe de récurrence, pour tout entier naturel $n$ :

$$
\boxed{u_n\geq n+1}
$$

### Q14

*Question 2.b du sujet*

#### Solution

Pour tout entier naturel $n$, $u_n\geq n+1$, et $\lim\limits_{n\to+\infty}(n+1)=+\infty$. D'après le théorème de comparaison :

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

### Q15

*Question 3.a du sujet*

#### Solution

Pour tout entier naturel $n$ :

$$
\begin{aligned}
v_{n+1} &= u_{n+1}-(n+1)-1 \\
&= 5u_n-4n-3-n-2 \\
&= 5u_n-5n-5 \\
&= 5(u_n-n-1) \\
&= 5v_n
\end{aligned}
$$

De plus, $v_0=u_0-1$, soit $v_0=2$.

**La suite $(v_n)$ est géométrique de raison $q=5$ et de premier terme $v_0=2$.**

### Q16

*Question 3.b du sujet*

#### Solution

Pour tout entier naturel $n$, $v_n=v_0\times q^n$, d'où :

$$
\boxed{v_n=2\times 5^n}
$$

### Q17

*Question 3.c du sujet*

#### Solution

Pour tout entier naturel $n$, $v_n=u_n-n-1$, donc $u_n=v_n+n+1$. D'après la question 3.b :

$$
\boxed{u_n=2\times 5^n+n+1}
$$

### Q18

*Question 3.d du sujet*

#### Solution

Pour tout entier naturel $n$ :

$$
\begin{aligned}
u_{n+1}-u_n &= 2\times 5^{n+1}+(n+1)+1-\left(2\times 5^n+n+1\right) \\
&= 2\times 5^n\times(5-1)+1 \\
&= 8\times 5^n+1
\end{aligned}
$$

Comme $5^n>0$, on a $u_{n+1}-u_n>0$ pour tout entier naturel $n$.

**La suite $(u_n)$ est strictement croissante**, ce qui confirme la conjecture de la question 1.c.

### Q19

*Question 4.a du sujet*

#### Solution

La boucle doit tourner tant que le seuil n'est pas atteint. Le calcul de $u_{n+1}$ utilise la valeur de $n$ avant son incrémentation : la mise à jour de `u` précède donc celle de `n`.

```python
def suite():
    u=3
    n=0
    while u<10**7:
        u=5*u-4*n-3
        n=n+1
    return n
```

### Q20

*Question 4.b du sujet*

#### Solution

La fonction renvoie le premier rang $n$ tel que $u_n\geq 10^7$. D'après la question 3.c :

$$
\begin{aligned}
u_9 &= 2\times 5^9+9+1 \\
&= 2\times 1\,953\,125+10 \\
&= 3\,906\,260
\end{aligned}
$$

$$
\begin{aligned}
u_{10} &= 2\times 5^{10}+10+1 \\
&= 2\times 9\,765\,625+11 \\
&= 19\,531\,261
\end{aligned}
$$

La suite étant croissante, pour tout $n\leq 9$ on a $u_n\leq u_9$, donc $u_n<10^7$. En revanche, $u_{10}\geq 10^7$.

**La fonction renvoie 10.**

## Exercice 3 — Questionnaire à choix multiples

### Q21

*Question 1 du sujet*

#### Solution

**Réponse a.** Pour $F(x)=1+xe^x$, la formule de dérivation d'un produit donne :

$$
\begin{aligned}
F'(x) &= e^x+xe^x \\
&= (x+1)e^x
\end{aligned}
$$

Donc $F'=f$ sur $\mathbb{R}$. Les fonctions des propositions b, c et d ont pour dérivées respectives $(x+2)e^x$, $(x+3)e^x$ et $\left(\frac{x^2}{2}+2x+1\right)e^x$.

### Q22

*Question 2 du sujet*

#### Solution

**Réponse a : les droites sont sécantes.**

Un vecteur directeur de $(d_1)$ est $\vec{u_1}(1\,;1\,;-1)$. Un vecteur directeur de $(d_2)$ est $\vec{u_2}(-1\,;1\,;-1)$. Leurs premières coordonnées sont opposées alors que leurs deuxièmes sont égales : ils ne sont pas colinéaires. On cherche un point commun en résolvant le système :

$$
\begin{cases}
2+r=1-s \\
1+r=-1+s \\
-r=2-s
\end{cases}
$$

La somme des deux premières équations donne $3+2r=0$, d'où $r=-\frac{3}{2}$. La première équation donne alors $s=\frac{1}{2}$. La troisième est vérifiée, car $-r$ et $2-s$ valent tous deux $\frac{3}{2}$. Les droites se coupent donc au point de coordonnées $\left(\frac{1}{2}\,;-\frac{1}{2}\,;\frac{3}{2}\right)$.

### Q23

*Question 3 du sujet*

#### Solution

**Réponse b : la droite $(\Delta)$ est incluse dans le plan $(P)$.**

Un vecteur normal à $(P)$ est $\vec{n}(2\,;-1\,;1)$. Un vecteur directeur de $(\Delta)$ est $\vec{w}(1\,;1\,;-1)$.

$$
\begin{aligned}
\vec{n}\cdot\vec{w} &= 2\times 1+(-1)\times 1+1\times(-1) \\
&= 0
\end{aligned}
$$

Les vecteurs $\vec{w}$ et $\vec{n}$ sont orthogonaux. La droite $(\Delta)$ est donc parallèle au plan $(P)$. De plus, le point de paramètre $u=0$ de la droite a pour coordonnées $(2\,;4\,;1)$. Il vérifie l'équation de $(P)$ :

$$
2\times 2-4+1-1=0
$$

La droite, parallèle au plan et ayant un point dans ce plan, y est incluse. (Dans le sujet, la quatrième proposition, « orthogonale au plan (P) », porte par erreur la lettre c.)

### Q24

*Question 4 du sujet*

#### Solution

**Réponse c : les plans sont sécants et non perpendiculaires.**

Un vecteur normal à $(P_1)$ est $\vec{n_1}(1\,;-2\,;1)$. Un vecteur normal à $(P_2)$ est $\vec{n_2}(2\,;1\,;1)$. Ces vecteurs ont la même troisième coordonnée mais des premières coordonnées différentes : ils ne sont pas colinéaires, donc les plans sont sécants.

$$
\begin{aligned}
\vec{n_1}\cdot\vec{n_2} &= 1\times 2+(-2)\times 1+1\times 1 \\
&= 1
\end{aligned}
$$

Ce produit scalaire n'est pas nul : les plans ne sont pas perpendiculaires.

### Q25

*Question 5 du sujet*

#### Solution

**Réponse d : $\alpha\approx 71^\circ$.**

On a $\overrightarrow{EF}(1\,;2\,;2)$ et $\overrightarrow{EG}(-3\,;0\,;4)$.

$$
\begin{aligned}
\overrightarrow{EF}\cdot\overrightarrow{EG} &= 1\times(-3)+2\times 0+2\times 4 \\
&= 5
\end{aligned}
$$

$$
\begin{aligned}
EF &= \sqrt{1^2+2^2+2^2} \\
&= 3
\end{aligned}
$$

$$
\begin{aligned}
EG &= \sqrt{(-3)^2+0^2+4^2} \\
&= 5
\end{aligned}
$$

Or $\overrightarrow{EF}\cdot\overrightarrow{EG}=EF\times EG\times\cos\alpha$, donc :

$$
\begin{aligned}
\cos\alpha &= \frac{5}{3\times 5} \\
&= \frac{1}{3}
\end{aligned}
$$

La calculatrice donne $\alpha\approx 70{,}5^\circ$, soit environ 71° au degré près. Comme $0<\cos\alpha<1$, on a $0^\circ<\alpha<90^\circ$, ce qui exclut les propositions a, b et c.

## Exercice 4 — Étude d'une fonction

### Q26

*Question 1.a du sujet*

#### Solution

Pour tout réel $x>0$, $x^2\ln(x)=x\times x\ln(x)$. Par croissances comparées, $\lim\limits_{x\to 0}x\ln(x)=0$. Par produit :

$$
\lim_{x\to 0}x^2\ln(x)=0
$$

De plus, $5x^2$ et $2x$ tendent vers 0 quand $x$ tend vers 0. Par somme :

$$
\boxed{\lim_{x\to 0}f(x)=0}
$$

### Q27

*Question 1.b du sujet*

#### Solution

Pour tout réel $x>0$ :

$$
f(x)=x^2\left(5+\frac{2}{x}-2\ln(x)\right)
$$

Quand $x$ tend vers $+\infty$, le quotient $\frac{2}{x}$ tend vers 0. Le logarithme tend vers $+\infty$, donc la parenthèse tend vers $-\infty$. Comme $x^2$ tend vers $+\infty$, par produit :

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}
$$

### Q28

*Question 2 du sujet*

#### Solution

La fonction $f$ est dérivable sur $]0\,;+\infty[$ comme somme et produit de fonctions dérivables. D'après la formule de dérivation d'un produit :

$$
\begin{aligned}
\left(x^2\ln(x)\right)' &= 2x\ln(x)+x^2\times\frac{1}{x} \\
&= 2x\ln(x)+x
\end{aligned}
$$

Donc, pour tout réel $x>0$ :

$$
\begin{aligned}
f'(x) &= 10x+2-2\left(2x\ln(x)+x\right) \\
&= 10x+2-4x\ln(x)-2x \\
&= 8x+2-4x\ln(x)
\end{aligned}
$$

$$
\boxed{f'(x)=8x+2-4x\ln(x)}
$$

### Q29

*Question 3.a du sujet*

#### Solution

La dérivée de $x\mapsto x\ln(x)$ est $x\mapsto\ln(x)+1$. Donc, pour tout réel $x>0$ :

$$
\begin{aligned}
f''(x) &= 8-4\left(\ln(x)+1\right) \\
&= 4-4\ln(x) \\
&= 4\left(1-\ln(x)\right)
\end{aligned}
$$

**On a bien $f''(x)=4(1-\ln(x))$ pour tout réel $x>0$.**

### Q30

*Question 3.b du sujet*

#### Solution

La courbe $\mathcal{C}_f$ est au-dessus de ses tangentes sur un intervalle si et seulement si $f$ est convexe sur cet intervalle, ce qui équivaut à la positivité de $f''$ sur cet intervalle. La fonction $\ln$ étant strictement croissante, pour tout réel $x>0$ :

$$
\begin{aligned}
f''(x)\geq 0 &\iff 1-\ln(x)\geq 0 \\
&\iff \ln(x)\leq 1 \\
&\iff x\leq e
\end{aligned}
$$

Ainsi $f''$ est positive sur $]0\,;e]$ et strictement négative sur $]e\,;+\infty[$. La fonction $f$ est donc convexe sur $]0\,;e]$ et concave sur $[e\,;+\infty[$. Le point de $\mathcal{C}_f$ d'abscisse $e$ est un point d'inflexion.

**Le plus grand intervalle sur lequel $\mathcal{C}_f$ est au-dessus de ses tangentes est $]0\,;e]$.**

### Q31

*Question 3.c du sujet*

#### Solution

D'après la question 3.b, $f''$ est strictement positive sur $]0\,;e[$ et strictement négative sur $]e\,;+\infty[$. Donc $f'$ est strictement croissante sur $]0\,;e]$ et strictement décroissante sur $[e\,;+\infty[$. On calcule :

$$
\begin{aligned}
f'(e) &= 8e+2-4e\ln(e) \\
&= 8e+2-4e \\
&= 4e+2
\end{aligned}
$$

avec $4e+2\approx 12{,}87$. Les limites aux bornes sont celles admises par l'énoncé (la valeur 0 est exclue).

$$
\begin{array}{c|ccccc}
x & 0^+ &  & e &  & +\infty \\
\hline
\text{signe de }f''(x) &  & + & 0 & - & \\
\hline
\text{variations de }f' & 2 & \nearrow & 4e+2 & \searrow & -\infty
\end{array}
$$

### Q32

*Question 4.a du sujet*

#### Solution

**Sur $]0\,;e]$.** La fonction $f'$ y est strictement croissante et tend vers 2 en 0. Donc, pour tout réel $x$ de cet intervalle, $f'(x)>2$. L'équation $f'(x)=0$ n'a pas de solution dans $]0\,;e]$.

**Sur $[e\,;+\infty[$.** La fonction $f'$ est continue, car dérivable, et strictement décroissante. De plus, $f'(e)=4e+2$ est strictement positif et $\lim\limits_{x\to+\infty}f'(x)=-\infty$. Comme 0 appartient à l'intervalle $]-\infty\,;4e+2]$, le corollaire du théorème des valeurs intermédiaires s'applique. L'équation $f'(x)=0$ admet donc une unique solution $\alpha$ dans $[e\,;+\infty[$.

**Conclusion.** L'équation $f'(x)=0$ admet une unique solution $\alpha$ sur $]0\,;+\infty[$. Elle vérifie $\alpha>e$.

**Encadrement.** Par balayage à la calculatrice :

$$
\begin{array}{r|r|c}
x & f'(x)\,\text{(valeur approchée)} & \text{signe} \\
\hline
7 & 3{,}51 & + \\
8 & -0{,}54 & - \\
7{,}8 & 0{,}311 & + \\
7{,}9 & -0{,}113 & - \\
7{,}87 & 0{,}0149 & + \\
7{,}88 & -0{,}0276 & -
\end{array}
$$

Comme $f'$ est strictement décroissante sur $[e\,;+\infty[$ et que $f'(\alpha)=0$, on obtient :

$$
\boxed{7{,}87<\alpha<7{,}88}
$$

### Q33

*Question 4.b du sujet*

#### Solution

D'après la question 4.a, $f'(x)>0$ sur $]0\,;e]$. Sur $[e\,;+\infty[$, la fonction $f'$ est strictement décroissante et s'annule en $\alpha$. Donc $f'(x)>0$ pour $e\leq x<\alpha$. De même, $f'(x)<0$ pour $x>\alpha$.

**Ainsi, $f'$ est strictement positive sur $]0\,;\alpha[$ et strictement négative sur $]\alpha\,;+\infty[$.** Elle s'annule en $\alpha$.

Avec les limites de la question 1 :

$$
\begin{array}{c|ccccc}
x & 0^+ &  & \alpha &  & +\infty \\
\hline
\text{signe de }f'(x) &  & + & 0 & - & \\
\hline
\text{variations de }f & 0 & \nearrow & f(\alpha) & \searrow & -\infty
\end{array}
$$

La fonction $f$ est strictement croissante sur $]0\,;\alpha]$. Elle est strictement décroissante sur $[\alpha\,;+\infty[$ et admet donc un maximum en $\alpha$.

### Q34

*Question 5.a du sujet*

#### Solution

L'égalité $f'(\alpha)=0$ s'écrit $8\alpha+2-4\alpha\ln(\alpha)=0$, soit $4\alpha\ln(\alpha)=8\alpha+2$. Comme $\alpha>0$, on peut diviser par $4\alpha$ :

$$
\begin{aligned}
\ln(\alpha) &= \frac{8\alpha+2}{4\alpha} \\
&= \frac{4\alpha+1}{2\alpha}
\end{aligned}
$$

On en déduit :

$$
\begin{aligned}
f(\alpha) &= 5\alpha^2+2\alpha-2\alpha^2\ln(\alpha) \\
&= 5\alpha^2+2\alpha-2\alpha^2\times\frac{4\alpha+1}{2\alpha} \\
&= 5\alpha^2+2\alpha-\alpha(4\alpha+1) \\
&= 5\alpha^2+2\alpha-4\alpha^2-\alpha \\
&= \alpha^2+\alpha
\end{aligned}
$$

$$
\boxed{f(\alpha)=\alpha^2+\alpha}
$$

### Q35

*Question 5.b du sujet*

#### Solution

D'après les questions 4.b et 5.a, le maximum de $f$ sur $]0\,;+\infty[$ est $f(\alpha)=\alpha^2+\alpha$. La fonction $g:x\mapsto x^2+x$ est strictement croissante sur $]0\,;+\infty[$, car sa dérivée $2x+1$ y est strictement positive.

L'encadrement $7{,}87<\alpha<7{,}88$ donne seulement $69{,}80<f(\alpha)<69{,}98$, d'amplitude supérieure à $10^{-1}$. On affine l'encadrement de $\alpha$ à la calculatrice :

$$
\begin{array}{r|r|c}
x & f'(x)\,\text{(valeur approchée)} & \text{signe} \\
\hline
7{,}873 & 2{,}2\times 10^{-3} & + \\
7{,}874 & -2{,}1\times 10^{-3} & -
\end{array}
$$

Comme $f'$ est strictement décroissante sur $[e\,;+\infty[$ et s'annule en $\alpha$ :

$$
7{,}873<\alpha<7{,}874
$$

Par stricte croissance de $g$ sur $]0\,;+\infty[$ :

$$
g(7{,}873)<f(\alpha)<g(7{,}874)
$$

Or $g(7{,}873)=69{,}857\,129$ et $g(7{,}874)=69{,}873\,876$. D'où :

$$
69{,}857<f(\alpha)<69{,}874
$$

$$
\boxed{69{,}8<f(\alpha)<69{,}9}
$$

**Le maximum de $f$ est compris entre 69,8 et 69,9 : c'est un encadrement d'amplitude $10^{-1}$.**

## Bilan

- **Q2** — $P(V\cap\overline{L})=0{,}48$
- **Q3** — $P(\overline{V}\cap L)=0{,}30$
- **Q4** — $P_{\overline{V}}(L)=0{,}75$
- **Q5** — $P_L(V)\approx 0{,}29$
- **Q6** — $P(L\cap A)=0{,}0021$ et $P(\overline{L}\cap A)=0{,}0696$
- **Q7** — $P(A)=0{,}0717$, soit environ 72 avaries sur 1000 locations
- **Q8** — $X\sim\mathcal{B}(40\,;\,0{,}42)$
- **Q9** — $P(X\geq 15)\approx 0{,}768$
- **Q10 à Q14** — $u_2=53$, suite minorée par $n+1$, de limite $+\infty$
- **Q15 à Q18** — $v_n=2\times 5^n$, $u_n=2\times 5^n+n+1$, suite strictement croissante
- **Q19 et Q20** — condition `u<10**7`, la fonction renvoie 10
- **Q21 à Q25** — a, a, b, c, d
- **Q26 et Q27** — limite 0 en 0, limite $-\infty$ en $+\infty$
- **Q28 et Q29** — $f'(x)=8x+2-4x\ln(x)$ et $f''(x)=4(1-\ln(x))$
- **Q30 et Q31** — convexité sur $]0\,;e]$, maximum de $f'$ égal à $4e+2$
- **Q32 et Q33** — $7{,}87<\alpha<7{,}88$, maximum de $f$ atteint en $\alpha$
- **Q34 et Q35** — $f(\alpha)=\alpha^2+\alpha$ et $69{,}8<f(\alpha)<69{,}9$
