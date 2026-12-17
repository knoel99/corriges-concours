# Bac général Terminale — Mathématiques (spécialité) — Polynésie sujet 2, jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9f1427e83a48a7202d3aa521d0e0892e00191ef1#diff-7df57fdd7ff5ae2a6c6cbe310dedb68ddf3f3f70d1ae95f520f9e7df53cdbc4c) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois des quatre exercices, chacun sur sept points. Le corrigé traite les quatre exercices dans l’ordre du sujet. Il justifie les réponses au QCM, pour lequel le numéro de la question et la lettre choisie suffisent sur la copie.

## Exercice 1 — Fonctions, primitives, probabilités

### Q1

#### Solution

Pour tout $x>0$, la dérivation du produit $x\ln x$ donne

$$
f'(x)=\ln x+x\frac{1}{x}-1
$$

$$
f'(x)=\ln x
$$

**Réponse a.**

### Q2

#### Solution

Pour tout $x>0$, on a

$$
g(x)=x^2-x(x\ln x)
$$

Par croissance comparée, $x\ln x$ tend vers zéro quand $x$ tend vers zéro par valeurs positives. Les deux termes de la différence tendent donc vers zéro.

$$
\lim_{x\to 0^+}g(x)=0
$$

**Réponse c.**

### Q3

#### Solution

On factorise le polynôme.

$$
f(x)=x(x-1)(x+0{,}1)
$$

L’équation a trois solutions distinctes, $0$, $1$ et $-0{,}1$.

**Réponse d.**

### Q4

#### Solution

Soit $K(x)=\frac12 H(2x)$. La dérivation d’une composée donne

$$
K'(x)=\tfrac12\cdot 2 H'(2x)
$$

$$
K'(x)=h(2x)
$$

Ainsi $K$ est une primitive de $k$ sur $\mathbb R$.

**Réponse c.**

### Q5

#### Solution

La dérivation donne $f'(x)=(1+x)\mathrm e^x$. On obtient $f(1)=\mathrm e$ et $f'(1)=2\mathrm e$. L’équation de la tangente est donc

$$
y=2\mathrm e(x-1)+\mathrm e
$$

$$
y=2\mathrm e x-\mathrm e
$$

**Réponse b.**

### Q6

#### Solution

Les puissances entières de $0{,}2$ décroissent strictement à mesure que l’exposant augmente. On encadre le seuil avec deux puissances consécutives.

$$
(0{,}2)^4=0{,}0016
$$

$$
(0{,}2)^5=0{,}00032
$$

La première valeur est supérieure à $0{,}001$ et la seconde lui est inférieure. L’inéquation est donc vérifiée exactement pour $n\ge 5$.

**Réponse d.**

## Exercice 2, partie 1 — Probabilités conditionnelles

### Q1

#### Solution

On multiplie la probabilité de $C$ et la probabilité conditionnelle de $D$ sachant $C$.

$$
P(C\cap D)=P(C)P_C(D)
$$

$$
P(C\cap D)=0{,}20\times 0{,}10
$$

$$
\boxed{P(C\cap D)=0{,}020}
$$

### Q2

#### Solution

D’après la formule des probabilités totales appliquée à $C$ et $\overline C$, on a

$$
P(D)=P(C\cap D)+P(\overline C)P_{\overline C}(D)
$$

$$
P(D)=0{,}020+0{,}80\times 0{,}02
$$

$$
\boxed{P(D)=0{,}036}
$$

### Q3

#### Solution

Comme $P(D)>0$, la probabilité cherchée est

$$
P_D(C)=\frac{P(C\cap D)}{P(D)}
$$

$$
P_D(C)=\frac{0{,}020}{0{,}036}
$$

$$
\boxed{P_D(C)\approx 0{,}556}
$$

## Exercice 2, partie 2 — Loi binomiale

### Q1a

#### Solution

La commande de 35 casques est modélisée par 35 tirages indépendants avec remise. Pour chacun, le succès « le casque présente un défaut » a la même probabilité $p=0{,}036$. Comme $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(35\,;\,0{,}036)}
$$

### Q1b

#### Solution

La loi binomiale donne

$$
P(X=1)=\binom{35}{1}(0{,}036)(0{,}964)^{34}
$$

$$
\boxed{P(X=1)\approx 0{,}362}
$$

### Q1c

#### Solution

Les événements $X=0$ et $X=1$ sont disjoints. On additionne leurs probabilités.

$$
P(X\le 1)=(0{,}964)^{35}+35\times 0{,}036\times(0{,}964)^{34}
$$

$$
\boxed{P(X\le 1)\approx 0{,}639}
$$

### Q2

#### Solution

Pour un lot de $n$ casques, l’événement contraire d’« au moins un défaut » est « aucun défaut ». Par indépendance,

$$
P(X\ge 1)=1-(0{,}964)^n
$$

La condition $P(X\ge 1)>0{,}99$ équivaut à $(0{,}964)^n<0{,}01$. En prenant le logarithme, on obtient

$$
n\ln(0{,}964)<\ln(0{,}01)
$$

Puisque $\ln(0{,}964)<0$, l’inéquation devient

$$
n>\frac{\ln(0{,}01)}{\ln(0{,}964)}
$$

Le quotient vaut environ $125{,}605$. **Le nombre minimal de casques à commander est 126.**

## Exercice 3 — Suites, fonctions

### Q1

#### Solution

Le début de l’année 2022 correspond au rang $1$.

$$
u_1=0{,}008\times 40\times (200-40)
$$

$$
u_1=51{,}2
$$

**Le modèle estime la population à environ 51 oiseaux au début de l’année 2022.**

### Q2

#### Solution

On calcule

$$
f(x)-x=x(0{,}6-0{,}008x)
$$

Cette expression s’annule si $x=0$ ou si $x=\frac{0{,}6}{0{,}008}$. Les deux solutions appartiennent à $[0\,;\,100]$.

$$
\boxed{\mathcal S=\{0\,;\,75\}}
$$

### Q3a

#### Solution

La fonction $f$ est dérivable et

$$
f'(x)=0{,}008(200-2x)
$$

La dérivée est strictement positive pour $0\le x<100$ et nulle pour $x=100$. **La fonction $f$ est strictement croissante sur $[0\,;\,100]$.**

$$
\begin{array}{c|ccc}
x & 0 & & 100\\ \hline
f(x) & 0 & \nearrow & 80
\end{array}
$$

### Q3b

#### Solution

Les termes $u_0=40$ et $u_1=51{,}2$ appartiennent à $[0\,;\,100]$. On a bien $u_0\le u_1$.

Dans l’hypothèse de récurrence, les termes $u_n$ et $u_{n+1}$ appartiennent à $[0\,;\,100]$. Ils vérifient $u_n\le u_{n+1}$. Comme $f$ est croissante sur cet intervalle,

$$
f(u_n)\le f(u_{n+1})
$$

$$
f(u_{n+1})\le f(100)
$$

La relation de récurrence donne $u_{n+1}\le u_{n+2}$ et $u_{n+2}\le 80$. L’hypothèse donne aussi $0\le u_{n+1}$. La propriété est donc héréditaire.

Par récurrence, pour tout entier naturel $n$, on a

$$
\boxed{\begin{aligned}
0&\le u_n\\
u_n&\le u_{n+1}\\
u_{n+1}&\le 100
\end{aligned}}
$$

### Q3c

#### Solution

La question précédente montre que la suite $(u_n)$ est croissante et majorée par $100$. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q3d

#### Solution

La suite est croissante à partir de $u_0=40$ et majorée par $100$. Sa limite $\ell$ appartient donc à $[40\,;\,100]$. La continuité de $f$ permet de passer à la limite dans la relation $u_{n+1}=f(u_n)$.

$$
\ell=f(\ell)
$$

D’après la question 2, la seule solution dans $[40\,;\,100]$ est $75$.

$$
\boxed{\ell=75}
$$

**Selon le modèle, la population se rapproche de 75 oiseaux au fil des années.**

### Q4

#### Solution

La suite est croissante et converge vers $75$. Chacun de ses termes est donc inférieur ou égal à $75$. Après $n$ passages dans la boucle, la variable `u` contient $u_n$. La condition `u < p` reste vraie pour $p=100$.

**La boucle se poursuit indéfiniment et la fonction ne renvoie aucune valeur.**

## Exercice 4, partie 1 — Première méthode

### Q1

#### Solution

Les coordonnées demandées sont **$A(0\,;\,0\,;\,0)$, $B(1\,;\,0\,;\,0)$ et $G(1\,;\,1\,;\,1)$**.

### Q2

#### Solution

Le vecteur $\overrightarrow{AI}$ a pour coordonnées $(\tfrac12\,;\,0\,;\,1)$. Celles de $\overrightarrow{AG}$ sont $(1\,;\,1\,;\,1)$. Ces vecteurs sont non colinéaires puisque seul le premier a une deuxième coordonnée nulle. Le vecteur $\overrightarrow{BK}$ a pour coordonnées $(-1\,;\,\tfrac12\,;\,\tfrac12)$ et vérifie

$$
\begin{aligned}
\overrightarrow{BK}\cdot\overrightarrow{AI}&=-\tfrac12+0+\tfrac12\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{BK}\cdot\overrightarrow{AG}&=-1+\tfrac12+\tfrac12\\
&=0
\end{aligned}
$$

**La droite $(BK)$ est orthogonale au plan $(AIG)$.**

### Q3

#### Solution

Le vecteur de coordonnées $(2\,;\,-1\,;\,-1)$ est égal à $-2\overrightarrow{BK}$. Il est normal au plan $(AIG)$, qui admet donc une équation de la forme $2x-y-z+d=0$. Le point $A$, origine du repère, appartient au plan. On en déduit $d=0$.

$$
\boxed{2x-y-z=0}
$$

### Q4

#### Solution

La droite passe par $B(1\,;\,0\,;\,0)$ et admet $2\overrightarrow{BK}$, de coordonnées $(-2\,;\,1\,;\,1)$, pour vecteur directeur. **On obtient la représentation paramétrique suivante pour $t\in\mathbb R$.**

$$
\begin{cases}
x=1-2t\\
y=t\\
z=t
\end{cases}
$$

### Q5

#### Solution

Le projeté orthogonal $L$ est l’intersection du plan $(AIG)$ et de la droite $(BK)$. En reportant les coordonnées paramétriques dans l’équation du plan, on obtient

$$
2(1-2t)-t-t=0
$$

$$
t=\frac13
$$

On en déduit **$L(\tfrac13\,;\,\tfrac13\,;\,\tfrac13)$**.

### Q6

#### Solution

Dans le repère orthonormé, la distance cherchée est la longueur $BL$.

$$
BL=\sqrt{\left(\tfrac13-1\right)^2+\left(\tfrac13\right)^2+\left(\tfrac13\right)^2}
$$

$$
\boxed{BL=\frac{\sqrt6}{3}}
$$

## Exercice 4, partie 2 — Deuxième méthode

### Q1a

#### Solution

Le point $I$, situé sur $[EF]$, est hors de $(AB)$. Le plan $(AIB)$ est donc celui de la face $ABFE$ et contient $F$.

La droite $(GF)$ est parallèle à $(AD)$. Or $(AD)$ est orthogonale aux droites sécantes $(AB)$ et $(AE)$ de cette face. Il en résulte l’orthogonalité de $(GF)$ au plan.

**Le segment $[GF]$ est la hauteur issue de $G$ relative à la base $AIB$.**

### Q1b

#### Solution

Soit $M$ le milieu de $[AB]$. La translation de vecteur $\overrightarrow{AE}$ envoie $[AB]$ sur $[EF]$.

L’image de $M$ est donc $I$. Il en résulte que $IM=1$ et que $(IM)$ est perpendiculaire à $(AB)$.

$$
\mathcal A(AIB)=\tfrac12 AB\cdot IM
$$

$$
\mathcal A(AIB)=\tfrac12
$$

Comme $GF=1$, le volume du tétraèdre vaut

$$
V_{ABIG}=\tfrac13\mathcal A(AIB)\cdot GF
$$

$$
\boxed{V_{ABIG}=\tfrac16\ \text{unité de volume}}
$$

### Q2

#### Solution

Le triangle $AIG$ est isocèle en $I$. La médiane issue de $I$ est donc aussi une hauteur.

Comme $O$ est le milieu de $[AG]$, on a $AO=\frac{\sqrt3}{2}$. Dans le triangle $AIO$ rectangle en $O$, le théorème de Pythagore donne

$$
IO^2=AI^2-AO^2
$$

$$
IO^2=\tfrac54-\tfrac34
$$

$$
IO=\frac{\sqrt2}{2}
$$

Par conséquent,

$$
\mathcal A(AIG)=\tfrac12 AG\cdot IO
$$

$$
\boxed{\mathcal A(AIG)=\frac{\sqrt6}{4}\ \text{unité d’aire}}
$$

### Q3

#### Solution

En prenant $AIG$ pour base du tétraèdre, la hauteur $d$ est la distance de $B$ au plan de base. Le volume s’écrit alors

$$
V_{ABIG}=\tfrac13\mathcal A(AIG)\cdot d
$$

$$
d=\frac{3V_{ABIG}}{\mathcal A(AIG)}
$$

$$
d=\frac{3\times \tfrac16}{\tfrac{\sqrt6}{4}}
$$

$$
\boxed{d=\frac{\sqrt6}{3}}
$$

## Bilan

- **Exercice 1.** Les réponses au QCM sont **a, c, d, c, b, d**.
- **Exercice 2.** La probabilité d’un défaut est $0{,}036$. Il faut **126 casques** pour dépasser le seuil demandé.
- **Exercice 3.** La suite converge vers **75** et la boucle de `seuil(100)` est infinie.
- **Exercice 4.** Le projeté orthogonal et le calcul de volume donnent la même distance, **$\frac{\sqrt6}{3}$**.
