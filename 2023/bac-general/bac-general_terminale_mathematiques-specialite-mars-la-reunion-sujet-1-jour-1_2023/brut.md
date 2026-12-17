# Bac général Terminale — Mathématiques (spécialité) (mars) — La Réunion sujet 1, jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c37806c408f28da408921c58e0c5ad6746f68724#diff-841c461a30ebaf44ca34eaff929788d547091a2c82813149c5a3b34d429a6cfe) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle autorise la calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège. Elle comporte quatre exercices indépendants de 5 points sur les probabilités, l’étude d’une fonction logarithmique, les suites et la géométrie dans l’espace.

## Exercice 1 — Partie A

### Q1

#### Solution

À chaque nœud, les probabilités des branches issues de ce nœud ont pour somme 1. On obtient l’arbre suivant.

```text
Départ
├── D₁ (0,4)
│   ├── A (0,3)
│   └── non A (0,7)
└── non D₁ (0,6)
    ├── D₂ (0,7)
    │   ├── A (0,2)
    │   └── non A (0,8)
    └── non D₂ (0,3)
```

### Q2

#### Solution

Les deux chemins qui aboutissent à $A$ sont disjoints. On additionne leurs probabilités.

$$
\begin{aligned}
P(A)&=P(D_1\cap A)+P(\overline{D_1}\cap D_2\cap A)\\
&=0{,}4\times 0{,}3+0{,}6\times 0{,}7\times 0{,}2
\end{aligned}
$$

$$
\boxed{P(A)=0{,}204}
$$

### Q3

#### Solution

On cherche la probabilité de $D_1$ sachant $A$.

$$
\begin{aligned}
P_A(D_1)&=\frac{P(D_1\cap A)}{P(A)}\\
&=\frac{0{,}4\times 0{,}3}{0{,}204}
\end{aligned}
$$

$$
\boxed{P_A(D_1)=\frac{10}{17}}
$$

Cela représente environ $58{,}8\,\%$ des acheteurs.

## Exercice 1 — Partie B

### Q1.a

#### Solution

**Les paramètres sont $n=30$ et $p=0{,}204$.**

### Q1.b

#### Solution

Il y a $\binom{30}{6}$ façons de choisir les six acheteurs parmi les trente personnes. On note $p_6$ la probabilité d’exactement six achats. La loi binomiale donne

$$
p_6=\binom{30}{6}\,0{,}204^6\,0{,}796^{24}.
$$

$$
\boxed{p_6\approx 0{,}179}
$$

### Q1.c

#### Solution

L’espérance d’une variable de loi binomiale de paramètres $n$ et $p$ vaut $np$.

$$
\begin{aligned}
\mathbb E(X)&=30\times 0{,}204\\
&=6{,}12
\end{aligned}
$$

Sur un grand nombre d’échantillons de 30 personnes, **le nombre moyen d’acheteurs par échantillon est proche de $6{,}12$**.

### Q2

#### Solution

Avec $n$ essais indépendants, la probabilité qu’il n’y ait aucun acheteur vaut $0{,}796^n$. La probabilité cherchée est donc $1-0{,}796^n$. Elle atteint au moins $0{,}99$ si et seulement si

$$
0{,}796^n\le 0{,}01.
$$

La croissance du logarithme donne $n\ln(0{,}796)\le \ln(0{,}01)$. Comme $\ln(0{,}796)<0$, on obtient

$$
n\ge \frac{\ln(0{,}01)}{\ln(0{,}796)}.
$$

Le quotient vaut environ $20{,}184$. **Le plus petit effectif est donc de 21 personnes.**

## Exercice 2

Sur $]0\,;+\infty[$, la fonction étudiée est définie par

$$
f(x)=3x+1-2x\ln(x).
$$

### Q1

#### Solution

Comme $x\ln(x)$ et $3x$ tendent vers $0$ quand $x$ tend vers $0$ par valeurs positives, on a

$$
\boxed{\lim_{x\to 0^+}f(x)=1}
$$

Pour la limite à l’infini, on écrit

$$
f(x)=x\left(3+\frac1x-2\ln(x)\right).
$$

Quand $x$ tend vers $+\infty$, le facteur entre parenthèses tend vers $-\infty$. Par produit,

$$
\boxed{\lim_{x\to +\infty}f(x)=-\infty}
$$

### Q2.a

#### Solution

Pour $x>0$, la dérivée de $x\ln(x)$ vaut $\ln(x)+1$ par la formule du produit. Ainsi

$$
f'(x)=3-2\bigl(\ln(x)+1\bigr).
$$

$$
\boxed{f'(x)=1-2\ln(x)}
$$

### Q2.b

#### Solution

Posons $m=\mathrm e^{1/2}$. Le logarithme est strictement croissant et $\ln(m)=\frac12$. La dérivée est donc strictement positive avant $m$ et strictement négative après. Elle s’annule en $m$.

$$
\begin{aligned}
f(m)&=3m+1-2m\times \frac12\\
&=2m+1
\end{aligned}
$$

$$
\begin{array}{c|ccccc}
x & 0^+ & & \mathrm e^{1/2} & & +\infty\\
\hline
f'(x) & & + & 0 & - & \\
\hline
f(x) & 1 & \nearrow & 2\mathrm e^{1/2}+1 & \searrow & -\infty
\end{array}
$$

**Le maximum de $f$ vaut $2\mathrm e^{1/2}+1$ et est atteint en $\mathrm e^{1/2}$.**

### Q3.a

#### Solution

Sur $]0\,;m]$, $f$ est croissante et sa limite à droite en $0$ vaut $1$. On a donc $f(x)\ge 1$ sur cet intervalle.

Sur $[m\,;+\infty[$, $f$ est continue et strictement décroissante. Elle vérifie $f(m)>0$ et

$$
f(\mathrm e^2)=1-\mathrm e^2.
$$

Cette dernière valeur est négative. Le théorème des valeurs intermédiaires donne une solution dans $]m\,;\mathrm e^2[$ et la décroissance stricte en assure l’unicité. **Sur $]0\,;+\infty[$, l’équation admet donc une unique solution $\alpha$.**

### Q3.b

#### Solution

La fonction est positive sur $]0\,;m]$. Sur $[m\,;+\infty[$, sa décroissance stricte et son annulation en $\alpha$ donnent le signe de $f$ de part et d’autre de $\alpha$.

$$
\begin{array}{c|ccc}
x & ]0\,;\alpha[ & \alpha & ]\alpha\,;+\infty[\\
\hline
f(x) & + & 0 & -
\end{array}
$$

### Q4

#### Solution

Par définition d’une primitive, $F'=f$. La dérivée de $F$ est strictement positive sur $]m\,;\alpha[$ et strictement négative sur $]\alpha\,;+\infty[$.

**Non. $F$ est strictement croissante sur $[m\,;\alpha]$, puis strictement décroissante sur $[\alpha\,;+\infty[$.**

### Q5.a

#### Solution

Pour tout $x>0$, on a $f''(x)=-2/x$, de signe strictement négatif. **La fonction $f$ est strictement concave sur $]0\,;+\infty[$. Sa courbe est située au-dessous de chacune de ses tangentes.**

### Q5.b

#### Solution

La tangente en $1$ a pour équation $y=f(1)+f'(1)(x-1)$. Comme $f(1)=4$ et $f'(1)=1$, on obtient

$$
\boxed{T\colon y=x+3}
$$

### Q5.c

#### Solution

La courbe est au-dessous de $T$. Pour tout $x>0$,

$$
3x+1-2x\ln(x)\le x+3.
$$

En réorganisant les termes, on obtient $2x\ln(x)\ge 2x-2$. On divise par $2x$, strictement positif.

$$
\boxed{\ln(x)\ge 1-\frac1x}
$$

## Exercice 3 — Partie A

La suite vérifie $u_0=3$ et, pour tout $n\in\mathbb N$,

$$
u_{n+1}=\frac12 u_n+\frac12 n+1.
$$

### Q1

#### Solution

**Réponse a.** $u_2=\dfrac{11}{4}$.

### Q2

#### Solution

**Réponse b.** La suite $(v_n)$ est géométrique de raison $\dfrac12$.

### Q3

#### Solution

**Réponse d.** La ligne 4 est

```python
U = U / 2 + i / 2 + 1
```

## Exercice 3 — Partie B

### Q1

#### Solution

Au rang $0$, on a $u_0=3$, donc $u_0\in[0\,;3]$.

Supposons que, pour un entier $n\ge0$, on ait $u_n\in[n\,;n+3]$. La relation de récurrence donne

$$
u_{n+1}-(n+1)=\frac12(u_n-n).
$$

Comme $u_n-n\in[0\,;3]$, on a $u_{n+1}-(n+1)\in[0\,;\frac32]$. Cet intervalle est inclus dans $[0\,;3]$, d’où $u_{n+1}\in[n+1\,;n+4]$. La propriété est donc héréditaire.

Par récurrence, pour tout entier naturel $n$,

$$
\boxed{u_n\in[n\,;n+3]}
$$

### Q2

#### Solution

Pour tout $n$, on a $u_n\ge n$. Comme $n$ tend vers $+\infty$, le théorème de comparaison donne

$$
\boxed{\lim_{n\to+\infty}u_n=+\infty}
$$

### Q3

#### Solution

Pour $n\ge 1$, on divise l’encadrement de $u_n$ par $n$.

$$
\frac{u_n}{n}\in\left[1\,;1+\frac3n\right].
$$

Les deux bornes tendent vers $1$. Le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}\frac{u_n}{n}=1}
$$

## Exercice 4

### Q1

#### Solution

**Les coordonnées sont $F(1\,;1\,;1)$ et $C(0\,;1\,;0)$.**

### Q2

#### Solution

Les centres des faces sont les milieux de leurs diagonales. On utilise $[CF]$ pour $M$ et $[HF]$ pour $N$. Dans le repère donné, $H$ a pour coordonnées $(1\,;0\,;0)$.

$$
(x_M\,;y_M\,;z_M)=\left(\frac{0+1}{2}\,;\frac{1+1}{2}\,;\frac{0+1}{2}\right).
$$

$$
(x_N\,;y_N\,;z_N)=\left(\frac{1+1}{2}\,;\frac{0+1}{2}\,;\frac{0+1}{2}\right).
$$

**On obtient $M(\frac12\,;1\,;\frac12)$ et $N(1\,;\frac12\,;\frac12)$.**

### Q3.a

#### Solution

Comme $A(0\,;0\,;1)$ et $G(1\,;1\,;0)$, on a $\overrightarrow{AG}=(1\,;1\,;-1)$. Le plan $(HFC)$ est dirigé par $\overrightarrow{HF}=(0\,;1\,;1)$ et $\overrightarrow{HC}=(-1\,;1\,;0)$, qui sont non colinéaires.

$$
\begin{aligned}
\overrightarrow{AG}\cdot\overrightarrow{HF}&=0+1-1\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{AG}\cdot\overrightarrow{HC}&=-1+1+0\\
&=0
\end{aligned}
$$

**Le vecteur $\overrightarrow{AG}$ est donc normal au plan $(HFC)$.**

### Q3.b

#### Solution

Le vecteur normal a pour coordonnées $(1\,;1\,;-1)$, donc une équation du plan est de la forme $x+y-z+d=0$. Le point $H(1\,;0\,;0)$ appartient au plan, ce qui donne $d=-1$.

$$
\boxed{(HFC)\colon x+y-z=1}
$$

### Q4

#### Solution

La droite $(AG)$ passe par $A(0\,;0\,;1)$ et a pour vecteur directeur $\overrightarrow{AG}=(1\,;1\,;-1)$. **Une représentation paramétrique**, avec $s\in\mathbb R$, est

$$
\begin{cases}
x=s\\
y=s\\
z=1-s
\end{cases}
$$

### Q5

#### Solution

Le point $R(\frac23\,;\frac23\,;\frac13)$ est sur $(AG)$ pour $s=\frac23$. De plus,

$$
\begin{aligned}
x_R+y_R-z_R&=\frac{2+2-1}{3}\\
&=1
\end{aligned}
$$

Ainsi $R$ appartient au plan. La droite $(AG)$ passe par $G$ et est perpendiculaire à ce plan. **Le point $R$ est donc le projeté orthogonal de $G$ sur $(HFC)$.**

### Q6

#### Solution

Soit $K_t(1\,;1\,;t)$ un point quelconque de $(FG)$. On obtient

$$
\overrightarrow{K_tM}=\left(-\frac12\,;0\,;\frac12-t\right).
$$

$$
\overrightarrow{K_tN}=\left(0\,;-\frac12\,;\frac12-t\right).
$$

Ces deux vecteurs sont non nuls. Le triangle est rectangle en $K_t$ si et seulement si leur produit scalaire s’annule. Or

$$
\overrightarrow{K_tM}\cdot\overrightarrow{K_tN}=\left(\frac12-t\right)^2.
$$

Ce carré est nul exactement pour $t=\frac12$. **Il existe donc un unique point $K(1\,;1\,;\frac12)$.**

### Q7

#### Solution

Le triangle $KMN$ est rectangle en $K$. Les coordonnées de ses sommets donnent $KM=\frac12$ et $KN=\frac12$.

$$
\begin{aligned}
\mathcal A(KMN)&=\frac12\,KM\times KN\\
&=\frac18
\end{aligned}
$$

Le plan $(KMN)$ a pour équation $z=\frac12$. Le segment $[FK]$ est parallèle à l’axe de troisième coordonnée, donc la hauteur du tétraèdre issue de $F$ est $FK=\frac12$.

$$
\begin{aligned}
V_{FNKM}&=\frac13\,\mathcal A(KMN)\times FK\\
&=\frac1{48}
\end{aligned}
$$

Le cube d’arête $1$ a un volume de $1$. **Le tétraèdre représente donc $\frac1{48}$ du volume du cube.**

## Bilan

La monotonie permet de justifier le seuil de l’exercice 1 et l’unicité du zéro de l’exercice 2. L’encadrement de l’exercice 3 donne une limite par comparaison et une autre par le théorème des gendarmes. Dans l’exercice 4, l’orthogonalité détermine à la fois le projeté de $G$ et la base rectangle utilisée pour le calcul du volume.
