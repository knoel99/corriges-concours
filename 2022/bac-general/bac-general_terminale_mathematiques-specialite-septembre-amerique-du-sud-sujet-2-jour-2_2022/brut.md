# Bac général Terminale — Mathématiques (spécialité) (septembre) — Amérique du Sud sujet 2, jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5e17e85f794619ed304080dbdf6d63ab02d9e555#diff-f8674ff93fd99311ab6cfffb5eadf3d1f643028d74fa176167be3273946c93f9) |

## Présentation du sujet

L’épreuve dure quatre heures et le sujet demande de choisir trois exercices parmi quatre. Chaque exercice vaut 7 points et le total est ramené sur 20. La calculatrice en mode examen ou sans mémoire est autorisée. Les quatre exercices sont corrigés ici.

L’exercice 1 traite des probabilités conditionnelles, de la loi binomiale et d’un coût moyen. L’exercice 2 étudie deux fonctions faisant intervenir le logarithme. L’exercice 3 modélise une population par une suite. L’exercice 4 porte sur les droites, les plans et le produit scalaire dans l’espace.

## Exercice 1 — Partie A

### Q1

#### Solution

La proportion de composants issus de la chaîne 3 vaut $1-0{,}5-0{,}3$, soit $0{,}2$. Sur chaque chaîne, la probabilité d’obtenir un composant sans défaut est le complément à 1 de la probabilité de défaut. On obtient l’arbre suivant, où « non D » désigne $\overline D$.

```text
Composant prélevé
├─ 0,5 : C₁
│  ├─ 0,01  : D
│  └─ 0,99  : non D
├─ 0,3 : C₂
│  ├─ 0,005 : D
│  └─ 0,995 : non D
└─ 0,2 : C₃
   ├─ 0,04  : D
   └─ 0,96  : non D
```

### Q2

#### Solution

On multiplie les poids sur le chemin allant de la racine à $D$ en passant par $C_3$.

$$
\begin{aligned}
P(C_3\cap D) &= P(C_3)P_{C_3}(D) \\
            &= 0{,}2\times 0{,}04
\end{aligned}
$$

$$
\boxed{P(C_3\cap D)=0{,}008}
$$

### Q3

#### Solution

Les événements $C_1$, $C_2$ et $C_3$ forment une partition. La formule des probabilités totales donne

$$
\begin{aligned}
P(D) &= \sum_{i=1}^3 P(C_i)P_{C_i}(D) \\
     &= 0{,}5\times 0{,}01+0{,}3\times 0{,}005+0{,}2\times 0{,}04 \\
     &= 0{,}005+0{,}0015+0{,}008.
\end{aligned}
$$

$$
\boxed{P(D)=0{,}0145}
$$

### Q4

#### Solution

Le composant prélevé étant défectueux, la probabilité demandée est $P_D(C_3)$.

$$
\begin{aligned}
P_D(C_3) &= \frac{P(C_3\cap D)}{P(D)} \\
         &= \frac{0{,}008}{0{,}0145}
\end{aligned}
$$

$$
\boxed{P_D(C_3)\approx 0{,}5517}
$$

## Exercice 1 — Partie B

### Q1.a

#### Solution

La variable $X$ suit la loi binomiale de paramètres $20$ et $p=0{,}0145$. La probabilité d’avoir exactement trois composants défectueux vaut

$$
\begin{aligned}
P(X=3) &= \binom{20}{3}p^3(1-p)^{17} \\
       &= 1140\times 0{,}0145^3\times 0{,}9855^{17}.
\end{aligned}
$$

$$
\boxed{P(X=3)\approx 0{,}0027}
$$

### Q1.b

#### Solution

Obtenir zéro composant défectueux a pour probabilité $(1-p)^{20}$.

$$
P(X=0)=0{,}9855^{20}
$$

$$
\boxed{P(X=0)\approx 0{,}7467}
$$

L’événement « au moins un composant défectueux » est le complémentaire de « aucun composant défectueux ».

$$
P(X\geq 1)=1-0{,}9855^{20}
$$

$$
\boxed{P(X\geq 1)\approx 0{,}2533}
$$

### Q2

#### Solution

La probabilité d’obtenir un lot de $n$ composants sans défaut est

$$
q_n=0{,}9855^n.
$$

La suite $(q_n)$ est strictement décroissante puisque ses termes sont strictement positifs et que sa raison est comprise strictement entre 0 et 1. On calcule

$$
q_{11}\approx 0{,}8516
$$

$$
q_{12}\approx 0{,}8392.
$$

Ainsi, $q_n$ reste au-dessus de $0{,}85$ jusqu’à $n=11$ inclus et passe au-dessous dès $n=12$. **Le directeur a raison. Onze composants est la taille maximale d’un lot qui respecte son exigence.**

## Exercice 1 — Partie C

### Q1

#### Solution

Soit $Y$ le coût en euros d’un composant prélevé au hasard. Les poids de la moyenne sont les proportions de production des trois chaînes.

$$
\mathbb E(Y)=15P(C_1)+12P(C_2)+9P(C_3)
$$

$$
\mathbb E(Y)=15\times 0{,}5+12\times 0{,}3+9\times 0{,}2
$$

**Le coût moyen de fabrication est de 12,90 € par composant.**

## Exercice 2 — Partie A · Étude d’une fonction auxiliaire g

### Q1

#### Solution

Comme $\ln(1)=0$ et $\ln(e)=1$, on obtient

$$
\boxed{g(1)=0}
$$

$$
\begin{aligned}
g(e) &= 2(e-1)-e \\
     &= e-2.
\end{aligned}
$$

En particulier, **$g(e)=e-2>0$**.

### Q2

#### Solution

Par croissance comparée, $x\ln(x)$ tend vers $0$ quand $x$ tend vers $0$ par valeurs positives. En outre, $2(x-1)$ tend vers $-2$. Par différence,

$$
\boxed{\lim_{x\to 0^+}g(x)=-2}
$$

### Q3

#### Solution

Pour $x>0$, la dérivation du produit $x\ln(x)$ donne

$$
g'(x)=2-\left(\ln(x)+x\frac{1}{x}\right).
$$

$$
\boxed{g'(x)=1-\ln(x)}
$$

Le logarithme est strictement croissant et vaut 1 en $e$. Ainsi, $g'$ est positive sur $]0;e[$, nulle en $e$ et négative sur $]e;+\infty[$. Avec la limite admise en $+\infty$, le tableau est le suivant.

$$
\begin{array}{c|ccccc}
x & 0^+ & & e & & +\infty \\
\hline
g'(x) & & + & 0 & - & \\
g(x) & -2 & \nearrow & e-2 & \searrow & -\infty
\end{array}
$$

### Q4

#### Solution

Sur $]0;e]$, la fonction $g$ est strictement croissante. Comme $g(1)=0$, le nombre 1 est l’unique solution sur cet intervalle.

Sur $[e;+\infty[$, la fonction est continue et strictement décroissante. Elle part de $g(e)>0$ et tend vers $-\infty$. On peut donc choisir un réel $b>e$ tel que $g(b)<0$.

Le théorème des valeurs intermédiaires sur $[e;b]$ donne un zéro $\alpha$. La stricte décroissance assure son unicité sur $[e;+\infty[$.

La calculatrice donne

$$
g(4{,}92)\approx 0{,}000922
$$

$$
g(4{,}93)\approx -0{,}005021.
$$

**Les deux solutions sont $1$ et $\alpha$**, avec l’encadrement d’amplitude $0{,}01$ suivant.

$$
\boxed{\alpha\in\left]4{,}92\,;4{,}93\right[}
$$

### Q5

#### Solution

La fonction $g$ croît jusqu’à $e$. Sur cette branche, elle est négative avant son zéro 1 et positive après. En décroissant à partir de $e$, elle reste positive jusqu’à $\alpha$, puis devient négative.

$$
\begin{array}{c|ccccc}
x & ]0;1[ & 1 & ]1;\alpha[ & \alpha & ]\alpha;+\infty[ \\
\hline
\text{Signe de } g(x) & - & 0 & + & 0 & -
\end{array}
$$

## Exercice 2 — Partie B · Étude de la fonction f

### Q1

#### Solution

On factorise les deux premiers termes.

$$
f(x)=x(3-\ln(x))-2\ln(x).
$$

En $+\infty$, le facteur $3-\ln(x)$ tend vers $-\infty$. Le produit avec $x$ tend donc vers $-\infty$, de même que $-2\ln(x)$. Ainsi,

$$
\boxed{\lim_{x\to+\infty} f(x)=-\infty}
$$

### Q2.a

#### Solution

Pour tout $x>0$, on dérive puis on met au même dénominateur.

$$
\begin{aligned}
f'(x) &= 3-(\ln(x)+1)-\frac{2}{x} \\
      &= \frac{2x-x\ln(x)-2}{x} \\
      &= \frac{2(x-1)-x\ln(x)}{x}.
\end{aligned}
$$

$$
\boxed{f'(x)=\frac{g(x)}{x}}
$$

### Q2.b

#### Solution

Le dénominateur $x$ est strictement positif. La dérivée $f'$ a donc le signe de $g$ étudié dans la partie A. On utilise la limite admise en $0^+$ et celle calculée en $+\infty$.

On a $f(1)=3$. L’égalité $g(\alpha)=0$ donne $\alpha\ln(\alpha)=2(\alpha-1)$. En remplaçant dans $f$, on obtient $f(\alpha)=\alpha+2-2\ln(\alpha)$.

$$
\begin{array}{c|ccccccc}
x & 0^+ & & 1 & & \alpha & & +\infty \\
\hline
f'(x) & & - & 0 & + & 0 & - & \\
f(x) & +\infty & \searrow & 3 & \nearrow & f(\alpha) & \searrow & -\infty
\end{array}
$$

### Q3

#### Solution

Puisque $x^2$ est strictement positif, $f''(x)$ a le signe de $2-x$.

La fonction est **convexe sur $]0;2]$ et concave sur $[2;+\infty[$**. La dérivée seconde change de signe en 2, où la courbe possède donc un point d’inflexion. Comme $f(2)=6-4\ln(2)$, ses coordonnées sont

$$
\boxed{\left(2\,;6-4\ln(2)\right)}
$$

## Exercice 3 — Suites

### Q1

#### Solution

En début d’année $2020+n$, la population compte $u_n$ individus selon le modèle. La baisse annuelle de 10 % multiplie l’effectif par $0{,}9$. La réintroduction de 100 individus a lieu ensuite, d’où

$$
\boxed{u_{n+1}=0{,}9u_n+100}
$$

### Q2

#### Solution

À partir de $u_0=2\,000$, on obtient

$$
\begin{aligned}
u_1 &= 0{,}9\times 2\,000+100 \\
    &= \boxed{1\,900}.
\end{aligned}
$$

$$
\begin{aligned}
u_2 &= 0{,}9\times 1\,900+100 \\
    &= \boxed{1\,810}.
\end{aligned}
$$

### Q3

#### Solution

Posons $\mathcal P(n)$ la propriété $1\,000<u_{n+1}\leq u_n$.

**Initialisation.** Les valeurs $u_1=1\,900$ et $u_0=2\,000$ vérifient $\mathcal P(0)$.

**Hérédité.** Supposons la propriété vraie au rang $n$. Multiplier par $0{,}9$, puis ajouter 100, conserve l’ordre. Cette transformation fixe 1 000, puisque $0{,}9\times 1\,000+100=1\,000$.

En l’appliquant aux trois membres de l’encadrement, on obtient $1\,000<u_{n+2}\leq u_{n+1}$. C’est la propriété $\mathcal P(n+1)$.

**Par récurrence, pour tout entier naturel $n$, on a** $1\,000<u_{n+1}\leq u_n$.

### Q4

#### Solution

La question 3 donne $u_{n+1}\leq u_n$ et $u_{n+1}>1\,000$ pour tout $n$. Comme $u_0=2\,000$, la suite est décroissante et minorée par $1\,000$ dès son premier terme. **Elle converge d’après le théorème de convergence des suites monotones.**

### Q5.a

#### Solution

Pour tout entier naturel $n$,

$$
\begin{aligned}
v_{n+1} &= u_{n+1}-1\,000 \\
        &= 0{,}9u_n+100-1\,000 \\
        &= 0{,}9(u_n-1\,000) \\
        &= 0{,}9v_n.
\end{aligned}
$$

**La suite $(v_n)$ est géométrique de raison $0{,}9$** et son premier terme vaut $1\,000$.

### Q5.b

#### Solution

Le terme général de la suite géométrique est $v_n=1\,000\times 0{,}9^n$. Comme $u_n=v_n+1\,000$, on obtient

$$
\boxed{u_n=1\,000(1+0{,}9^n)}
$$

### Q5.c

#### Solution

Comme $0{,}9$ est strictement compris entre 0 et 1, $0{,}9^n$ tend vers 0.

$$
\boxed{\lim_{n\to+\infty}u_n=1\,000}
$$

**Selon le modèle, l’effectif de la population se rapproche de 1 000 individus à long terme**, en restant au-dessus de cet effectif.

### Q6.a

#### Solution

D’après la formule explicite de $u_n$, la condition $u_n\leq 1\,020$ équivaut à

$$
0{,}9^n\leq \frac{1\,020-1\,000}{1\,000}.
$$

Le quotient vaut $0{,}02$. Le logarithme étant strictement croissant, il vient $n\ln(0{,}9)\leq\ln(0{,}02)$. Or $\ln(0{,}9)<0$, donc la condition équivaut à

$$
n\geq \frac{\ln(0{,}02)}{\ln(0{,}9)}.
$$

Le quotient vaut environ $37{,}1299$. **Le plus petit entier qui convient est 38**, ce qui correspond au début de l’année 2058.

### Q6.b

#### Solution

Pour obtenir un effectif strictement inférieur à $S$, la boucle continue tant que l’effectif courant est supérieur ou égal à $S$. Le coefficient $0{,}9$ est représenté par la fraction exacte $9/10$.

```python
from fractions import Fraction

def population(S):
    n = 0
    u = 2000
    while u >= S:
        u = Fraction(9, 10) * u + 100
        n = n + 1
    return n
```

Au début de chaque test, `u` contient $u_n$. La boucle s’arrête au premier rang tel que $u_n<S$. Un tel rang existe car $u_n$ tend vers $1\,000$ et $S>1\,000$.

Pour la convention $u_n\leq S$ employée en Q6.a, le test de boucle devient `while u > S:`.

## Exercice 4 — Géométrie dans l’espace

### Q1.a

#### Solution

On calcule les coordonnées des deux vecteurs.

$$
\overrightarrow{AB}=\begin{pmatrix}6\\-4\\-2\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}2\\-4\\-6\end{pmatrix}
$$

Les deuxièmes coordonnées, égales et non nulles, imposeraient un coefficient de proportionnalité égal à 1. Les premières coordonnées diffèrent. Les vecteurs sont donc non colinéaires et **les points $A$, $B$ et $C$ ne sont pas alignés**.

### Q1.b

#### Solution

Le repère étant orthonormé, les produits scalaires avec $\vec n$ se calculent ainsi.

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB} &= 6-8+2 \\
                               &= 0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC} &= 2-8+6 \\
                               &= 0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan. **Il est donc normal au plan $(ABC)$.**

### Q1.c

#### Solution

Le vecteur normal donne une équation de la forme $x+2y-z+d=0$. Le point $A$ appartient au plan, donc $0+2\times 8-6+d=0$. On en déduit $d=-10$.

$$
\boxed{(ABC)\colon x+2y-z-10=0}
$$

### Q2.a

#### Solution

Le vecteur directeur $\overrightarrow{DE}$ a pour coordonnées $(6;6;-6)$. On peut prendre le vecteur de coordonnées $(1;1;-1)$ comme directeur et partir de $D(0;0;6)$. On obtient la représentation paramétrique suivante, avec $t\in\mathbb R$.

$$
\boxed{
\begin{cases}
x=t \\
y=t \\
z=6-t
\end{cases}
}
$$

### Q2.b

#### Solution

En prenant la moyenne des coordonnées de $B$ et de $C$, on obtient $I(4;4;2)$. Le paramètre $t=4$ de la représentation précédente donne ces trois coordonnées. **Donc $I$ appartient à $(DE)$.**

### Q3.a

#### Solution

Dans le repère orthonormé, on obtient

$$
\begin{aligned}
AB^2 &= 6^2+(-4)^2+(-2)^2 \\
     &= 56
\end{aligned}
$$

$$
\begin{aligned}
AC^2 &= 2^2+(-4)^2+(-6)^2 \\
     &= 56
\end{aligned}
$$

$$
\begin{aligned}
BC^2 &= (-4)^2+0^2+(-4)^2 \\
     &= 32.
\end{aligned}
$$

Les deux côtés de même longueur sont $[AB]$ et $[AC]$. **Le triangle $ABC$ est isocèle en $A$.**

### Q3.b

#### Solution

Le triangle est isocèle en $A$ et $I$ est le milieu de la base $[BC]$. La médiane $[AI]$ fournit donc la hauteur. Le théorème de Pythagore dans le triangle $AIB$, rectangle en $I$, donne

$$
\begin{aligned}
AI^2 &= AB^2-\frac{BC^2}{4} \\
     &= 56-\frac{32}{4} \\
     &= 48.
\end{aligned}
$$

La base mesure $BC=4\sqrt 2$ et la hauteur $AI=4\sqrt 3$.

$$
\begin{aligned}
\mathcal A(ABC) &= \frac{BC\times AI}{2} \\
                &= \frac{4\sqrt 2\times 4\sqrt 3}{2}.
\end{aligned}
$$

**L’aire du triangle vaut $8\sqrt 6$ unités d’aire.**

### Q3.c

#### Solution

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC} &= 6\times 2+(-4)\times(-4)+(-2)\times(-6) \\
&= \boxed{40}.
\end{aligned}
$$

### Q3.d

#### Solution

Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ forment l’angle en $A$. En utilisant leur produit scalaire et leurs normes, on obtient

$$
\begin{aligned}
\cos(\widehat{CAB}) &= \frac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{AB\times AC} \\
                    &= \frac{40}{56} \\
                    &= \frac{5}{7}.
\end{aligned}
$$

Le calcul de l’arccosinus en degrés donne

$$
\boxed{\widehat{CAB}\approx 44{,}4^\circ}
$$

### Q4

#### Solution

Les coordonnées de $H$ vérifient l’équation du plan, puisque

$$
\frac{5}{3}+2\times\frac{10}{3}-\left(-\frac{5}{3}\right)=10.
$$

Ainsi $H\in(ABC)$. De plus, $\overrightarrow{OH}=\frac{5}{3}\vec n$. La droite $(OH)$ est donc perpendiculaire au plan. **Le point $H$ est le projeté orthogonal de $O$ sur $(ABC)$.**

La distance de $O$ au plan est la longueur $OH$.

$$
OH=\frac{5}{3}\sqrt{1^2+2^2+(-1)^2}
$$

**La distance vaut $\dfrac{5\sqrt 6}{3}$ unités de longueur.**

## Bilan

La probabilité de défaut vaut $0{,}0145$ et 11 est la taille maximale des lots respectant le seuil demandé. Le signe de $g$ détermine les deux changements de variation de $f$. L’effectif modélisé tend vers 1 000 individus et passe sous 1 020 après 38 ans. En géométrie, le triangle est isocèle en $A$ et le point $H$ donne la distance de l’origine au plan.
