# Bac général Terminale — Mathématiques (spécialité) — Asie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ec4cf592a702a300bf3b31e04b76dcf97867015f#diff-440d22cc3f1130cb659c3c68ad61e533533d65f2470c2d37c51a390bfe5bba76) |

## Présentation du sujet

L'épreuve dure quatre heures et comporte quatre exercices de cinq points à traiter. Les trois exercices communs portent sur les suites, la géométrie dans l'espace et les probabilités. Le dernier exercice est à choisir entre A, sur le logarithme et la convexité, et B, sur les équations différentielles et l'étude d'une fonction. Les deux options sont corrigées ci-dessous.

## Exercice 1 — Suites

### Q1

#### Solution

En 2021, l'influenceuse conserve 90 % des 1 000 abonnés de 2020, puis en gagne 250. On calcule $0{,}9\times 1\,000+250$.

$$
\boxed{u_1=1\,150}
$$

### Q2

#### Solution

En passant de l'année $2020+n$ à la suivante, il reste $0{,}9u_n$ abonnés après la perte de 10 %. On ajoute les 250 nouveaux abonnés. Pour tout entier naturel $n$,

$$
\boxed{u_{n+1}=0{,}9u_n+250}
$$

### Q3

#### Solution

La boucle part de $u_0$ et applique dix fois la relation de récurrence. Après la boucle, la fonction renvoie $u_{10}$, soit **le nombre d'abonnés prévu par le modèle en 2030**.

### Q4 (a)

#### Solution

On a $u_0=1\,000$, donc $u_0\leq 2\,500$. Soit $n$ un entier naturel tel que $u_n\leq 2\,500$. Puisque $0{,}9$ est positif,

$$
u_{n+1}\leq 0{,}9\times 2\,500+250
$$

Le membre de droite vaut $2\,500$. La propriété est donc héréditaire.

**Par récurrence, $u_n\leq 2\,500$ pour tout entier naturel $n$.**

### Q4 (b)

#### Solution

Pour tout entier naturel $n$,

$$
u_{n+1}-u_n=0{,}1(2\,500-u_n)
$$

La différence est positive ou nulle d'après Q4 (a), donc **la suite $(u_n)$ est croissante**.

### Q4 (c)

#### Solution

La suite $(u_n)$ est croissante et majorée par $2\,500$. D'après le théorème de convergence des suites monotones, **elle converge**.

### Q5 (a)

#### Solution

On a $v_0=1\,000-2\,500$, soit $-1\,500$. Comme $0{,}9\times 2\,500+250=2\,500$, en soustrayant cette égalité à la relation de récurrence de $(u_n)$, on obtient

$$
v_{n+1}=0{,}9v_n
$$

**La suite $(v_n)$ est géométrique de raison $0{,}9$ et de terme initial $-1\,500$.**

### Q5 (b)

#### Solution

Le terme général de la suite géométrique et la définition de $v_n$ donnent, pour tout entier naturel $n$,

$$
\boxed{v_n=-1\,500\times 0{,}9^n}
$$

$$
\boxed{u_n=-1\,500\times 0{,}9^n+2\,500}
$$

### Q5 (c)

#### Solution

La raison $0{,}9$ étant strictement comprise entre 0 et 1, $0{,}9^n$ tend vers 0. Par conséquent,

$$
\boxed{\lim_{n\to+\infty}u_n=2\,500}
$$

**À long terme, le nombre d'abonnés prévu par le modèle se rapproche de 2 500.**

### Q6

#### Solution

On calcule les termes successifs jusqu'au premier terme strictement supérieur à $2\,200$. La boucle s'arrête puisque $(u_n)$ converge vers $2\,500$.

```python
n = 0
u = 1000
while u <= 2200:
    u = 0.9 * u + 250
    n += 1
print(2020 + n)
```

On obtient $u_{15}\approx 2\,191{,}16$ et $u_{16}\approx 2\,222{,}05$. La suite étant croissante, le premier dépassement a lieu au rang 16, **en 2036**.

## Exercice 2 — Partie I

### Q1

#### Solution

On a $\overrightarrow{AB}=8\vec i$ et $\overrightarrow{AE}=8\vec k$. En multipliant chacun par $\frac34$, on obtient

$$
\boxed{P(6\,;\,0\,;\,0)}
$$

$$
\boxed{Q(0\,;\,0\,;\,6)}
$$

### Q2

#### Solution

Le vecteur $\overrightarrow{PQ}$ a pour coordonnées $(-6\,;\,0\,;\,6)$. Celles de $\overrightarrow{PR}$ sont $(2\,;\,2\,;\,8)$. Ces deux vecteurs sont non colinéaires car le premier est non nul et seul le second a une deuxième coordonnée non nulle.

On calcule les produits scalaires avec $\vec n$.

$$
\vec n\cdot\overrightarrow{PQ}=-6+6
$$

$$
\vec n\cdot\overrightarrow{PR}=2-10+8
$$

Ils sont tous deux nuls. **Le vecteur $\vec n$ est donc normal au plan $(PQR)$.**

### Q3

#### Solution

Comme $\vec n(1\,;\,-5\,;\,1)$ est normal au plan, une équation de $(PQR)$ est de la forme $x-5y+z+c=0$. Les coordonnées de $P$ donnent $6+c=0$, d'où

$$
\boxed{x-5y+z-6=0}
$$

## Exercice 2 — Partie II

### Q1

#### Solution

On a $\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$, donc $G(8\,;\,8\,;\,8)$. Le centre $\Omega$ est le milieu de la grande diagonale $[AG]$.

$$
\boxed{\Omega(4\,;\,4\,;\,4)}
$$

### Q2

#### Solution

La droite $d$ passe par $\Omega$ et a pour vecteur directeur le vecteur normal $\vec n$. Une représentation paramétrique de $d$, avec $t$ réel, est

$$
\boxed{\begin{cases}
x=4+t\\
y=4-5t\\
z=4+t
\end{cases}}
$$

### Q3

#### Solution

Le projeté orthogonal $L$ est l'intersection de $d$ et du plan $(PQR)$. En substituant la représentation paramétrique dans l'équation du plan, on obtient

$$
(4+t)-5(4-5t)+(4+t)-6=0
$$

$$
27t-18=0
$$

Le paramètre de $L$ est donc $t=\frac23$, ce qui donne

$$
\boxed{L\left(\frac{14}{3}\,;\,\frac{2}{3}\,;\,\frac{14}{3}\right)}
$$

### Q4

#### Solution

La distance cherchée est $\Omega L$. D'après la représentation paramétrique et Q3, $\overrightarrow{\Omega L}=\frac23\vec n$. Or la norme de $\vec n$ vaut $\sqrt{1+25+1}$, soit $3\sqrt3$. Ainsi,

$$
\boxed{\Omega L=2\sqrt3\ \text{cm}}
$$

## Exercice 3 — Probabilités

### Q1 (a)

#### Solution

Un tirage simultané est un choix de deux lettres parmi huit. Le nombre de tirages est donc

$$
\boxed{\binom{8}{2}=28}
$$

### Q1 (b)

#### Solution

Il y a deux choix pour la voyelle et six pour la consonne, soit douze tirages gagnants. Les 28 paires étant équiprobables, la probabilité de gagner s'obtient en divisant 12 par 28.

$$
\boxed{P(\text{gagner})=\frac37}
$$

### Q2 (a)

#### Solution

Le joueur débourse $k$ euros dans les deux cas. Il reçoit 10 euros s'il gagne et zéro euro sinon. La loi de $G$ est donc la suivante.

$$
\begin{array}{c|cc}
\text{Gain }g\text{ (en euros)} & 10-k & -k\\
\hline
P(G=g) & \frac37 & \frac47
\end{array}
$$

### Q2 (b)

#### Solution

D'après la loi de $G$, l'espérance du gain en euros vaut

$$
\mathbb E(G)=\frac37(10-k)+\frac47(-k)
$$

$$
\mathbb E(G)=\frac{30}{7}-k
$$

Le jeu est favorable si l'espérance est strictement positive, donc si $k<\frac{30}{7}$. Comme $k$ est un entier naturel non nul, **la mise maximale est de 4 euros**.

### Q3 (a)

#### Solution

Chaque partie est une épreuve de Bernoulli de probabilité de succès $\frac37$. La remise des lettres après chaque partie assure l'indépendance des dix épreuves. Puisque $X$ compte les succès,

$$
\boxed{X\sim\mathcal B\left(10\,;\,\frac37\right)}
$$

### Q3 (b)

#### Solution

Pour $j$ entier de 0 à 10, notons $p_j$ la probabilité d'avoir exactement $j$ joueurs gagnants. La formule de la loi binomiale donne

$$
p_4=\binom{10}{4}\left(\frac37\right)^4\left(\frac47\right)^6
$$

$$
\boxed{p_4\approx 0{,}247}
$$

### Q3 (c)

#### Solution

L'événement contraire d'« au moins cinq gagnants » est « au plus quatre gagnants ». Notons $F(n)$ la probabilité d'avoir au plus $n$ gagnants. En additionnant les probabilités binomiales de $p_0$ à $p_4$, on obtient

$$
F(4)\approx 0{,}560092
$$

Par complément,

$$
\boxed{1-F(4)\approx 0{,}440}
$$

**Il y a environ 44 % de chances qu'au moins cinq des dix joueurs gagnent.**

### Q3 (d)

#### Solution

Avec la loi binomiale cumulée, on obtient

$$
F(5)\approx 0{,}782078
$$

$$
F(6)\approx 0{,}920820
$$

Ces probabilités sont respectivement inférieure et supérieure à $0{,}9$. Comme $F$ est croissante au sens large, **le plus petit entier demandé est 6**.

## Exercice A — Partie I · Lectures graphiques

### Q1

#### Solution

Le coefficient directeur de la tangente à la courbe de $f$ en 0 est $f'(0)$. On lit l'ordonnée de la courbe de $f'$ à l'abscisse 0.

$$
\boxed{f'(0)\approx 0{,}4}
$$

### Q2 (a)

#### Solution

À la précision du graphique, **la dérivée décroît sur $[-7\,;\,-2]$, croît sur $[-2\,;\,1]$, puis décroît sur $[1\,;\,7]$**. Le calcul de la partie II, Q5, prolonge les deux intervalles de décroissance jusqu'à $-\infty$ et $+\infty$ respectivement.

### Q2 (b)

#### Solution

La dérivée est croissante sur $[-2\,;\,1]$. **La fonction $f$ est convexe sur cet intervalle.**

## Exercice A — Partie II · Étude de fonction

### Q1

#### Solution

Posons $h(x)=x^2+x+\frac52$. La forme canonique donne

$$
h(x)=\left(x+\frac12\right)^2+\frac94
$$

L'argument du logarithme est donc positif sur $\mathbb R$ et tend vers $+\infty$ aux deux extrémités. Par composition,

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}
$$

$$
\boxed{\lim_{x\to-\infty} f(x)=+\infty}
$$

### Q2

#### Solution

La dérivée de $\ln h$ est $\frac{h'}{h}$ puisque $h$ est dérivable et strictement positive. Pour tout réel $x$,

$$
\boxed{f'(x)=\frac{2x+1}{x^2+x+\frac52}}
$$

### Q3

#### Solution

Le dénominateur de $f'$ est positif. Le numérateur s'annule en $-\frac12$, est négatif à gauche et positif à droite de cette abscisse. Le minimum de $f$ est donc $f(-\frac12)=\ln(\frac94)$.

$$
\begin{array}{c|ccccc}
x & -\infty & & -\frac12 & & +\infty\\
\hline
f'(x) & & - & 0 & + & \\
\hline
f(x) & +\infty & \searrow & \ln(\frac94) & \nearrow & +\infty
\end{array}
$$

### Q4 (a)

#### Solution

Sur $\left[-\frac12\,;\,+\infty\right[$, $f$ est continue et strictement croissante. Sa valeur initiale $\ln(\frac94)$ est environ $0{,}811$, donc inférieure à 2, et sa limite est $+\infty$. Le théorème des valeurs intermédiaires donne l'existence d'une solution, et la stricte croissance assure son unicité. **Il existe une unique solution $\alpha$ sur l'intervalle demandé.**

### Q4 (b)

#### Solution

L'égalité $f(\alpha)=2$ donne $h(\alpha)=e^2$ après passage à l'exponentielle. Comme $\alpha+\frac12$ est positif ou nul, la forme canonique de $h$ donne

$$
\alpha=-\frac12+\sqrt{e^2-\frac94}
$$

$$
\boxed{\alpha\approx 1{,}8}
$$

### Q5

#### Solution

Le numérateur de $f''$ se factorise sous la forme $-2(x+2)(x-1)$. Son dénominateur est strictement positif. La dérivée seconde est donc négative sur $]-\infty\,;\,-2[$, positive sur $]-2\,;\,1[$ et négative sur $]1\,;\,+\infty[$.

La convexité change aux deux abscisses où $f''$ change de signe. **La courbe de $f$ a exactement deux points d'inflexion, d'abscisses $-2$ et $1$.**

## Exercice B — Partie I

### Q1 (a)

#### Solution

Une solution constante $c$ a une dérivée nulle. Elle vérifie donc $-0{,}4c+0{,}4=0$, ce qui donne **la solution constante $y(t)=1$**.

### Q1 (b)

#### Solution

En posant $z=y-1$, l'équation de $y$ équivaut à $z'=-0{,}4z$. Les solutions de cette dernière sont les fonctions $z(t)=Ce^{-0{,}4t}$, avec $C$ réel. Les solutions sur $[0\,;\,+\infty[$ sont donc

$$
\boxed{y(t)=1+Ce^{-0{,}4t}}
$$

où $C$ parcourt $\mathbb R$.

### Q2

#### Solution

Pour satisfaire $g(0)=10$, il faut $1+C=10$, soit $C=9$. Ainsi,

$$
\boxed{g(t)=1+9e^{-0{,}4t}}
$$

## Exercice B — Partie II

### Q1

#### Solution

Lorsque $t$ tend vers $+\infty$, $e^{-0{,}4t}$ tend vers 0. Le dénominateur de $p$ tend donc vers 1.

$$
\boxed{\lim_{t\to+\infty}p(t)=1}
$$

### Q2

#### Solution

Posons $d(t)=1+9e^{-0{,}4t}$. Cette fonction est strictement positive et $d'(t)=-3{,}6e^{-0{,}4t}$. La dérivée de $1/d$ est $-d'/d^2$. Pour tout $t\geq 0$,

$$
\boxed{p'(t)=\frac{3{,}6e^{-0{,}4t}}{(1+9e^{-0{,}4t})^2}}
$$

### Q3 (a)

#### Solution

La dérivée de $p$ est strictement positive, donc $p$ est strictement croissante. La fonction est continue, part de $p(0)=\frac{1}{10}$ et tend vers 1.

Comme $\frac12$ se situe strictement entre ces deux valeurs, le théorème des valeurs intermédiaires et la stricte croissance donnent **une unique solution $\alpha$ sur $[0\,;\,+\infty[$**.

### Q3 (b)

#### Solution

L'égalité $p(\alpha)=\frac12$ équivaut à $9e^{-0{,}4\alpha}=1$. On applique le logarithme pour isoler $\alpha$.

$$
\alpha=\frac{\ln 9}{0{,}4}
$$

$$
\boxed{\alpha\approx 5{,}5}
$$

## Exercice B — Partie III

### Q1

#### Solution

Pour tout $t$ de $[0\,;\,+\infty[$,

$$
1-p(t)=\frac{9e^{-0{,}4t}}{1+9e^{-0{,}4t}}
$$

$$
0{,}4p(t)(1-p(t))=\frac{3{,}6e^{-0{,}4t}}{(1+9e^{-0{,}4t})^2}
$$

Le membre de droite est $p'(t)$ d'après la partie II, Q2. De plus, $p(0)=\frac{1}{10}$. **La fonction $p$ vérifie l'équation différentielle et la condition initiale.**

### Q2

#### Solution

Dans le modèle, **la proportion d'écoles ayant accès à Internet tend vers 100 %** à long terme. **La moitié des écoles est équipée environ cinq ans et demi après la date de référence de 2020**, ce qui correspond au milieu de 2025 si l'on compte depuis le début de 2020. Enfin, $p(0)=\frac{1}{10}$ traduit le fait qu'**en 2020, 10 % des écoles ont accès à Internet**.

## Bilan

Le sujet mobilise la convergence d'une suite affine, le projeté orthogonal sur un plan et les probabilités d'une loi binomiale. Pour interpréter les seuils, on convertit un rang en année dans l'exercice 1 et une abscisse en durée dans l'option B. L'option A relie variations et convexité aux signes des dérivées successives. L'option B passe d'une équation différentielle affine à l'étude de l'inverse de sa solution.
