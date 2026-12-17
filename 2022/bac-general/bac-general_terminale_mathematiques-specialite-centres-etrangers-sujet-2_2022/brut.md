# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers sujet 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9131f3b372115af38e85a6565e1fb616ab9a520#diff-ec96e95acd9c047f791670a0c332f939ce4a52880961043c2026268dacf5b75d) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois des quatre exercices, chacun sur 7 points. Le total est ramené sur 20. Les calculatrices avec mode examen actif ou sans mémoire sont autorisées.

Le corrigé couvre les quatre exercices. Le QCM traite de l’exponentielle, des primitives et de la convexité. Les trois autres exercices portent sur l’étude d’une fonction logarithmique et d’une suite, les distances et volumes dans l’espace, puis les probabilités et l’espérance d’un jeu.

## Exercice 1 — Fonction exponentielle

### Q1

#### Solution

La dérivation du produit $x\mathrm{e}^{-x}$ donne

$$
\boxed{f'(x)=(1-x)\mathrm{e}^{-x}}
$$

**Réponse c.**

### Q2

#### Solution

Sur le graphique de la page 2, $f''$ est positive sur $]-3\,;-1[$ et négative sur $]-1\,;1[$. Ainsi, $f'$ croît sur $[-3\,;-1]$ puis décroît sur $[-1\,;1]$.

**Réponse d. La fonction $f'$ admet un maximum en $-1$.**

### Q3

#### Solution

L’énoncé donne quatre expressions de $F$ sans préciser la relation attendue avec $f$. Pour la proposition c, on dérive le produit.

$$
F'(x)=-x\mathrm{e}^{-x^2}+x(x^2+1)\mathrm{e}^{-x^2}
$$

$$
F'(x)=x^3\mathrm{e}^{-x^2}
$$

**Pour une primitive, réponse c.** Si la question porte sur la dérivée, la règle du produit donne

$$
f'(x)=3x^2\mathrm{e}^{-x^2}-2x^4\mathrm{e}^{-x^2}
$$

$$
f'(x)=x^2(3-2x^2)\mathrm{e}^{-x^2}
$$

**Pour la dérivée, réponse d.**

### Q4

#### Solution

Pour $x>0$, on divise le numérateur et le dénominateur par $\mathrm{e}^x$.

$$
\frac{\mathrm{e}^x+1}{\mathrm{e}^x-1}=\frac{1+\mathrm{e}^{-x}}{1-\mathrm{e}^{-x}}
$$

Comme $\mathrm{e}^{-x}$ tend vers zéro, il vient

$$
\boxed{\lim_{x\to+\infty}\frac{\mathrm{e}^x+1}{\mathrm{e}^x-1}=1}
$$

**Réponse b.**

### Q5

#### Solution

Les primitives de $f$ sur $\mathbb{R}$ sont de la forme

$$
F(x)=\frac12\mathrm{e}^{2x+1}+C
$$

La condition $F(0)=1$ donne $C=1-\frac12\mathrm{e}$. On obtient donc

$$
\boxed{F(x)=\frac12\mathrm{e}^{2x+1}-\frac12\mathrm{e}+1}
$$

**Réponse c.**

### Q6

#### Solution

Sur le graphique de la page 3, $f$ est concave sur $]-1\,;0[$. La dérivée seconde y est donc négative ou nulle. Parmi les quatre courbes proposées, seule la courbe a est sous l’axe des abscisses sur cet intervalle. Elle présente aussi le signe positif correspondant à la convexité visible sur $]2\,;3[$.

**Réponse a.**

## Exercice 2 — Fonction logarithme et suite

### Q1

#### Solution

Lorsque $x$ tend vers $0$ par valeurs positives, $1/x$ tend vers $+\infty$. On écrit

$$
x\ln x=-\frac{\ln(1/x)}{1/x}
$$

Par croissance comparée, $\ln t/t$ tend vers $0$ lorsque $t$ tend vers $+\infty$. Ainsi,

$$
\boxed{\lim_{x\to 0^+}f(x)=1}
$$

À l’infini, $x$ et $\ln x$ tendent tous deux vers $+\infty$. On en déduit

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q2.a

#### Solution

Pour $x>0$, la règle du produit donne

$$
f'(x)=\ln x+x\frac1x
$$

$$
\boxed{f'(x)=1+\ln x}
$$

### Q2.b

#### Solution

Le logarithme est strictement croissant. La dérivée s’annule en $\mathrm{e}^{-1}$, est négative avant cette abscisse et positive après.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \mathrm{e}^{-1} & & +\infty \\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & 1 & \searrow & 1-\mathrm{e}^{-1} & \nearrow & +\infty
\end{array}
$$

Comme $\ln(\mathrm{e}^{-1})=-1$, **le minimum vaut $1-\mathrm{e}^{-1}$ et est atteint en $\mathrm{e}^{-1}$.**

### Q2.c

#### Solution

Le minimum $1-\mathrm{e}^{-1}$ est strictement positif. Pour $x$ dans $]0\,;1[$, on a aussi $\ln x<0$. Le produit $x\ln x$ est alors strictement négatif, ce qui donne $f(x)<1$. Ainsi,

$$
\boxed{f(x)\in]0\,;1[}
$$

### Q3.a

#### Solution

On a $f(1)=1$ et $f'(1)=1$. La tangente de coefficient directeur $1$ passant par $(1\,;1)$ a pour équation

$$
\boxed{y=x}
$$

### Q3.b

#### Solution

Pour tout $x>0$, on a

$$
f''(x)=\frac1x
$$

La dérivée seconde est strictement positive. **La fonction $f$ est strictement convexe sur $]0\,;+\infty[$.**

### Q3.c

#### Solution

La courbe d’une fonction convexe dérivable est au-dessus de ses tangentes. En utilisant la tangente d’équation $y=x$ au point d’abscisse $1$, on obtient pour tout $x>0$

$$
\boxed{f(x)\ge x}
$$

### Q4.a

#### Solution

Par hypothèse, $u_0$ appartient à $]0\,;1[$. Si $u_n$ appartient à cet intervalle pour un entier naturel $n$, la question 2.c assure que $f(u_n)$ y appartient aussi. Comme $u_{n+1}=f(u_n)$, la propriété est héréditaire.

**Par récurrence, $u_n$ appartient à $]0\,;1[$ pour tout entier naturel $n$.**

### Q4.b

#### Solution

Pour tout entier naturel $n$, $u_n$ est strictement positif. La question 3.c donne

$$
f(u_n)\ge u_n
$$

Comme $f(u_n)$ est le terme $u_{n+1}$, **la suite $(u_n)$ est croissante.**

### Q4.c

#### Solution

La suite est croissante d’après la question 4.b et majorée par $1$ d’après la question 4.a. Le théorème de convergence des suites monotones donne que **la suite $(u_n)$ converge.**

## Exercice 3 — Géométrie dans l’espace

### Q1

#### Solution

Les coordonnées des vecteurs sont

$$
\overrightarrow{AB}=\begin{pmatrix}3\\3\\3\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}3\\0\\-3\end{pmatrix}
$$

$$
\overrightarrow{AD}=\begin{pmatrix}-3\\6\\-3\end{pmatrix}
$$

Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires. Si $D$ appartenait au plan $(ABC)$, il existerait des réels $s$ et $t$ tels que

$$
\begin{pmatrix}-3\\6\\-3\end{pmatrix}=\begin{pmatrix}3s+3t\\3s\\3s-3t\end{pmatrix}
$$

La deuxième coordonnée donne $s=2$. La somme de la première et de la troisième donne $6s=-6$, d’où $s=-1$. Cette contradiction montre que **les quatre points ne sont pas coplanaires.**

### Q2.a

#### Solution

Dans le repère orthonormé, on calcule

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=9+0-9
$$

Le produit scalaire est nul. **Le triangle $ABC$ est rectangle en $A$.**

### Q2.b

#### Solution

Les coordonnées obtenues à la question 1 donnent

$$
\overrightarrow{AD}\cdot\overrightarrow{AB}=-9+18-9
$$

$$
\overrightarrow{AD}\cdot\overrightarrow{AC}=-9+0+9
$$

Ces deux produits sont nuls. Le vecteur $\overrightarrow{AD}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. **La droite $(AD)$ est donc perpendiculaire au plan $(ABC)$.**

### Q2.c

#### Solution

La base $ABC$ est rectangle en $A$ et la hauteur associée vaut $AD$. On a $AB=3\sqrt{3}$, $AC=3\sqrt{2}$ et $AD=3\sqrt{6}$.

$$
V=\frac{AB\times AC\times AD}{6}
$$

$$
V=\frac{(3\sqrt{3})(3\sqrt{2})(3\sqrt{6})}{6}
$$

**Le volume du tétraèdre est de $27$ unités de volume.**

### Q3.a

#### Solution

On calcule

$$
\overrightarrow{BH}=\begin{pmatrix}-1\\-1\\-4\end{pmatrix}
$$

$$
\overrightarrow{BC}=\begin{pmatrix}0\\-3\\-6\end{pmatrix}
$$

$$
\overrightarrow{BD}=\begin{pmatrix}-6\\3\\-6\end{pmatrix}
$$

La première coordonnée dans l’égalité demandée donne $\beta=\frac16$. La deuxième donne alors $\alpha=\frac12$. La troisième est bien vérifiée puisque $-6(\frac12+\frac16)=-4$. Il vient

$$
\boxed{\overrightarrow{BH}=\frac12\overrightarrow{BC}+\frac16\overrightarrow{BD}}
$$

### Q3.b

#### Solution

La question 3.a établit que $H$ appartient au plan $(BCD)$. On a

$$
\overrightarrow{AH}=\begin{pmatrix}2\\2\\-1\end{pmatrix}
$$

$$
\overrightarrow{AH}\cdot\overrightarrow{BC}=0-6+6
$$

$$
\overrightarrow{AH}\cdot\overrightarrow{BD}=-12+6+6
$$

Les deux produits scalaires sont nuls et les deux vecteurs du plan sont non colinéaires. La droite $(AH)$ est donc perpendiculaire au plan $(BCD)$.

**Le point $H$ est le projeté orthogonal de $A$ sur $(BCD)$.**

### Q3.c

#### Solution

La distance cherchée est la longueur $AH$.

$$
AH=\sqrt{2^2+2^2+(-1)^2}
$$

**La distance de $A$ au plan $(BCD)$ vaut $3$ unités de longueur.**

### Q4

#### Solution

En prenant $BCD$ comme base, la hauteur du même tétraèdre est $AH$. La formule du volume donne

$$
\mathcal{A}_{BCD}=\frac{3V}{AH}
$$

Avec $V=27$ et $AH=3$, **le triangle $BCD$ a une aire de $27$ unités d’aire.**

## Exercice 4 — Probabilités

### Q1.a

#### Solution

On note B un tirage blanc et N un tirage noir. La remise conserve les proportions d’un tirage à l’autre. L’arbre pondéré est le suivant.

```text
Départ
├─ B (3/5)
│  ├─ B (3/5) → BB
│  └─ N (2/5) → BN
└─ N (2/5)
   ├─ B (3/5) → NB
   └─ N (2/5) → NN
```

### Q1.b

#### Solution

Perdre 9 euros correspond à l’issue BB. On multiplie les probabilités des deux branches de ce chemin.

$$
\mathbb{P}(\mathrm{BB})=\frac35\times\frac35
$$

$$
\boxed{\mathbb{P}(\mathrm{BB})=\frac9{25}}
$$

### Q2.a

#### Solution

Pour chaque tirage, la probabilité d’un blanc est $3/(N+3)$ et celle d’un noir est $N/(N+3)$. Les tirages avec remise sont indépendants. Les deux issues BN et NB donnent chacune un gain de 5 euros, et leurs probabilités s’additionnent.

$$
\begin{array}{c|ccc}
x\ \text{(en euros)} & -9 & -1 & 5 \\
\hline
\mathbb{P}(X=x) & \dfrac{9}{(N+3)^2} & \dfrac{N^2}{(N+3)^2} & \dfrac{6N}{(N+3)^2}
\end{array}
$$

### Q2.b

#### Solution

On factorise le trinôme.

$$
-x^2+30x-81=-(x-3)(x-27)
$$

Le trinôme est strictement positif entre ses racines $3$ et $27$. **L’ensemble des solutions est $]3\,;27[$.**

### Q2.c

#### Solution

La loi de $X$ donne

$$
\mathbb{E}(X)=(-9)\frac{9}{(N+3)^2}+(-1)\frac{N^2}{(N+3)^2}+5\frac{6N}{(N+3)^2}
$$

$$
\mathbb{E}(X)=\frac{-N^2+30N-81}{(N+3)^2}
$$

Le jeu est favorable si cette espérance est strictement positive. Le dénominateur est positif, donc la question 2.b donne la condition $3<N<27$. **Il faut entre 4 et 26 jetons noirs, bornes comprises.**

### Q2.d

#### Solution

On étudie la fonction $g$ qui prolonge le gain moyen aux réels $x\ge 2$.

$$
g(x)=\frac{-x^2+30x-81}{(x+3)^2}
$$

En dérivant le quotient, on obtient

$$
g'(x)=\frac{(-2x+30)(x+3)-2(-x^2+30x-81)}{(x+3)^3}
$$

$$
g'(x)=\frac{36(7-x)}{(x+3)^3}
$$

La fonction croît jusqu’à $7$ puis décroît. Comme $7$ est admissible, **le joueur doit demander 7 jetons noirs**. Son gain moyen maximal vaut

$$
\boxed{g(7)=0{,}80\ \text{euro}}
$$

### Q3

#### Solution

Avec 7 jetons noirs, la probabilité qu’un joueur gagne 5 euros vaut

$$
p=\frac{6\times 7}{(7+3)^2}
$$

Elle est égale à $21/50$. Soit $A$ l’événement « au moins un des dix joueurs gagne 5 euros ». L’événement contraire est « aucun des dix joueurs ne gagne 5 euros ». L’indépendance des parties donne

$$
\mathbb{P}(\overline{A})=\left(\frac{29}{50}\right)^{10}
$$

$$
\boxed{\mathbb{P}(A)=1-\left(\frac{29}{50}\right)^{10}}
$$

La probabilité cherchée est d’environ **$99{,}57\,\%$**.

## Bilan

En analyse, les dérivées donnent variations et convexité, et la tangente fournit la comparaison qui règle le sens de variation de la suite. En géométrie, le même volume relie deux choix de base et de hauteur. En probabilités, la loi du gain se lit sur les chemins de l’arbre et permet d’étudier l’espérance, tandis que l’événement contraire donne la probabilité d’au moins un succès.
