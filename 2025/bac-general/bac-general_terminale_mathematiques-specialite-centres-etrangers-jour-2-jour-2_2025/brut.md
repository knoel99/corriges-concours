# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 (2025) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d92a4f7acda88319afe2a025472f852adf8129cb#diff-d4df8f24820b6c0f1c63a15e87ae401b6c2e3dced8ef10143399f0a0bc203d4b) |

## Présentation du sujet

L’épreuve dure quatre heures et la calculatrice est autorisée dans les conditions précisées en tête du sujet. Les quatre exercices portent sur la comparaison de deux suites (6 points), l’étude d’une fonction logistique (6 points), le dénombrement et les probabilités (4 points), puis les intersections de plans dans l’espace (4 points).

## Exercice 1 (6 points) — Partie A

### Q1

#### Solution

$$
u_1 = 6\times 0{,}93
$$

On obtient $u_1=5{,}58$ milliers d’individus. **Le milieu A compte 5 580 individus au 1er janvier 2026 selon le modèle.**

### Q2

#### Solution

La suite est géométrique de premier terme $u_0=6$ et de raison $0{,}93$. Pour tout entier naturel $n$,

$$
\boxed{u_n=6\times 0{,}93^n}
$$

### Q3

#### Solution

La raison $0{,}93$ est strictement comprise entre $0$ et $1$. Ses puissances tendent donc vers zéro.

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

**Selon ce modèle, la population du milieu A tend vers zéro à long terme.**

## Exercice 1 (6 points) — Partie B

### Q1

#### Solution

$$
\begin{aligned}
v_1&=-0{,}05\times 6^2+1{,}1\times 6\\
   &=4{,}8
\end{aligned}
$$

**Le milieu B compte 4 800 individus au 1er janvier 2026 selon le modèle.**

### Q2

#### Solution

La fonction $f$ est dérivable car c’est un polynôme, et

$$
f'(x)=0{,}1(11-x)
$$

Pour $x\in[0;11]$, on a $f'(x)\ge 0$. **La fonction $f$ est donc croissante sur $[0;11]$.**

### Q3

#### Solution

Pour tout entier naturel $n$, on note $P(n)$ la propriété $2\le v_{n+1}\le v_n\le 6$.

**Initialisation.** On a $v_0=6$ et $v_1=4{,}8$, d’où $2\le v_1\le v_0\le 6$.

**Hérédité.** Supposons $P(n)$ vraie à un rang $n$. Les termes $v_{n+1}$ et $v_n$ appartiennent à $[2;6]$.

Comme $f$ est croissante sur $[0;11]$, on a $f(2)\le f(v_{n+1})\le f(v_n)$. Avec $f(2)=2$ et la définition de la suite, il vient $2\le v_{n+2}\le v_{n+1}$.

La borne $v_{n+1}\le 6$ vient de $P(n)$, donc $P(n+1)$ est vraie.

**Conclusion. Par récurrence, $2\le v_{n+1}\le v_n\le 6$ pour tout entier naturel $n$.**

### Q4

#### Solution

D’après la question précédente, $(v_n)$ est décroissante et minorée par $2$. Le théorème de convergence des suites monotones assure qu’**elle converge vers une limite $\ell$ dans $[2;6]$**.

### Q5

#### Solution

**a.** La suite $(v_{n+1})$ tend vers $\ell$. Par continuité de $f$, la suite $(f(v_n))$ tend vers $f(\ell)$.

La relation $v_{n+1}=f(v_n)$ donne donc $f(\ell)=\ell$, soit

$$
-0{,}05\ell(\ell-2)=0
$$

Les solutions sont $0$ et $2$. Comme $\ell\ge 2$, on obtient $\boxed{\ell=2}$.

**b.** Selon le modèle, **la population du milieu B tend vers 2 000 individus à long terme**.

## Exercice 1 (6 points) — Partie C

### Q1

#### Solution

En milliers d’individus, le seuil est $3$. Avec l’expression de $u_n$, la condition $u_n<3$ équivaut à $0{,}93^n<1/2$. Le logarithme népérien, strictement croissant, donne

$$
n\ln(0{,}93)<\ln(1/2)
$$

Comme $\ln(0{,}93)<0$, l’inéquation équivaut à

$$
n>\frac{\ln(1/2)}{\ln(0{,}93)}
$$

Le quotient vaut environ $9{,}551$. Le premier entier solution est $10$. **La population du milieu A est strictement inférieure à 3 000 individus à partir du 1er janvier 2035.**

### Q2

#### Solution

En itérant la relation de récurrence à la calculatrice, on obtient $v_5\approx 3{,}145$ et $v_6\approx 2{,}965$. La suite étant décroissante, $6$ est le premier rang où $v_n<3$ et l’inégalité reste vraie ensuite. **Le seuil est franchi le 1er janvier 2031.**

### Q3

#### Solution

Comme $u_n$ tend vers zéro, il existe un rang $N$ à partir duquel $u_n<2$. Or $v_n\ge 2$ à chaque rang.

**Ainsi $v_n>u_n$ pour tout $n\ge N$.**

### Q4

#### Solution

**a.** La boucle avance d’une année tant que $v\le u$.

```python
n = 0
u = 6
v = 6
while v <= u:
    u = 0.93 * u
    v = -0.05 * v**2 + 1.1 * v
    n = n + 1
print(2025 + n)
```

**b.** Les dernières comparaisons avant et après la sortie de boucle donnent les valeurs suivantes, en milliers d’individus, arrondies au millième.

$$
\begin{array}{c|cc}
n & u_n & v_n\\ \hline
12 & 2{,}512 & 2{,}406\\
13 & 2{,}336 & 2{,}358
\end{array}
$$

Le programme s’arrête au rang $13$ et **affiche 2038**.

Dès le rang $6$, on a $v_n<3$, donc la récurrence donne $v_{n+1}>0{,}95v_n$. Si $v_n>u_n$, alors $0{,}95v_n>0{,}93u_n$ et $u_{n+1}=0{,}93u_n$. Le milieu B reste donc devant à partir du premier dépassement.

## Exercice 2 (6 points) — Partie A

### Q1

#### Solution

À l’abscisse $10$, la courbe $\mathcal C_f$ passe légèrement sous la ligne d’ordonnée $0{,}9$. On lit donc

$$
\boxed{f(10)\approx 0{,}88}
$$

### Q2

#### Solution

La limite vaut $1$ en $+\infty$. **La droite d’équation $y=1$ est donc une asymptote horizontale à $\mathcal C_f$ en $+\infty$**.

### Q3

#### Solution

Comme $A(0;0{,}5)$ est le point de tangence, on a $f(0)=0{,}5$. La formule de $f$ donne

$$
\frac{1}{a+1}=\frac12
$$

Ainsi $\boxed{a=1}$.

### Q4

#### Solution

Le coefficient directeur de $(AB)$ vaut

$$
\begin{aligned}
m&=\frac{1-0{,}5}{10-0}\\
 &=\boxed{0{,}05}
\end{aligned}
$$

### Q5

#### Solution

**a.** Avec $a=1$, on écrit $f=1/g$ où $g(x)=1+\mathrm e^{-bx}$. Comme $g'(x)=-b\mathrm e^{-bx}$ et $(1/g)'=-g'/g^2$, on obtient

$$
\boxed{f'(x)=\frac{b\mathrm e^{-bx}}{(1+\mathrm e^{-bx})^2}}
$$

**b.** La pente de la tangente en $A$ est $f'(0)$. D’après les questions précédentes,

$$
\frac b4=0{,}05
$$

Il vient $\boxed{b=0{,}2}$.

## Exercice 2 (6 points) — Partie B

### Q1

#### Solution

En $+\infty$, l’exposant $-0{,}2x$ tend vers $-\infty$. Ainsi $\mathrm e^{-0{,}2x}$ tend vers zéro et le dénominateur de $f(x)$ tend vers $1$.

$$
\boxed{\lim_{x\to+\infty}f(x)=1}
$$

### Q2

#### Solution

Avec $b=0{,}2$, on a, pour tout $x\ge 0$,

$$
f'(x)=\frac{0{,}2\mathrm e^{-0{,}2x}}{(1+\mathrm e^{-0{,}2x})^2}
$$

Cette dérivée est strictement positive. **La fonction est donc strictement croissante sur $[0;+\infty[$.** Elle part de $f(0)=0{,}5$ et tend vers $1$.

### Q3

#### Solution

On a $f(0)=0{,}5<0{,}97$. En $+\infty$, la fonction tend vers $1$. Il existe donc un réel $R>0$ tel que $f(R)>0{,}97$.

La fonction est continue sur $[0;R]$. Le théorème des valeurs intermédiaires donne donc un réel $\alpha$ dans $]0;R[$ tel que $f(\alpha)=0{,}97$. La stricte croissance sur $[0;+\infty[$ assure que **ce réel positif est unique**.

### Q4

#### Solution

À la calculatrice, $f(17)\approx 0{,}9677$ et $f(18)\approx 0{,}9734$. La valeur $0{,}97$ est comprise strictement entre ces images. Par stricte croissance de $f$,

$$
\boxed{\alpha\in]17;18[}
$$

## Exercice 2 (6 points) — Partie C

### Q1

#### Solution

En multipliant le numérateur et le dénominateur de $f(x)$ par $\mathrm e^{0{,}2x}$, on obtient, pour tout $x\ge 0$,

$$
\boxed{f(x)=\frac{\mathrm e^{0{,}2x}}{1+\mathrm e^{0{,}2x}}}
$$

### Q2

#### Solution

Posons $g(x)=1+\mathrm e^{0{,}2x}$. Cette fonction est strictement positive et $g'(x)=0{,}2\mathrm e^{0{,}2x}$. Ainsi $f=5g'/g$. Une primitive de $f$ est donc

$$
\boxed{F(x)=5\ln(1+\mathrm e^{0{,}2x})}
$$

### Q3

#### Solution

On évalue la primitive $F$ entre $0$ et $40$.

$$
\begin{aligned}
I&=\frac{F(40)-F(0)}{40}\\
 &=\frac{\ln(1+\mathrm e^8)-\ln 2}{8}\\
 &=\boxed{\frac18\ln\!\left(\frac{1+\mathrm e^8}{2}\right)}
\end{aligned}
$$

Au millième, **$I\approx 0{,}913$**.

## Exercice 3 (4 points) — Partie A

### Q1

#### Solution

Les quatre positions sont ordonnées et chacune offre $64$ choix. Il y a donc

$$
64^4=\boxed{16\,777\,216}
$$

séquences possibles.

### Q2

#### Solution

On a $64$ choix pour le premier caractère. Comme les caractères déjà utilisés sont exclus, on a ensuite $63$, $62$ et $61$ choix. Le nombre de séquences est

$$
64\times 63\times 62\times 61=\boxed{15\,249\,024}
$$

### Q3

#### Solution

**a.** En excluant le A majuscule, il reste $63$ choix par position.

$$
63^4=\boxed{15\,752\,961}
$$

**b.** L’ensemble demandé est le complémentaire de celui de la question a. Le nombre de séquences vaut

$$
64^4-63^4=\boxed{1\,024\,255}
$$

**c.** On choisit la position de l’unique A majuscule de $4$ façons et on remplit les trois autres positions avec les $63$ caractères autorisés. Il y a

$$
4\times 63^3=\boxed{1\,000\,188}
$$

séquences.

**d.** On choisit les deux positions des A majuscules parmi les quatre, puis on remplit les deux positions restantes. Il y a

$$
\binom{4}{2}\times 63^2=\boxed{23\,814}
$$

séquences.

## Exercice 3 (4 points) — Partie B

### Q1

#### Solution

On compte les transmissions incorrectes sur $250$ essais indépendants. À chaque essai, la probabilité d’une transmission incorrecte est $0{,}01$. Donc **$X$ suit la loi binomiale de paramètres $250$ et $0{,}01$**.

### Q2

#### Solution

Tous les caractères sont bien transmis lorsque $X=0$. La probabilité $p_0$ correspondante est

$$
\boxed{p_0=0{,}99^{250}}
$$

À $10^{-3}$ près, **$p_0\approx 0{,}081$**.

### Q3

#### Solution

On cherche la probabilité $p$ d’avoir au moins $17$ caractères mal transmis. En passant par l’événement complémentaire, on obtient

$$
p=1-\sum_{k=0}^{16}\binom{250}{k}(0{,}01)^k(0{,}99)^{250-k}
$$

$$
p\approx 1{,}04\times 10^{-9}
$$

**L’affirmation est justifiée dans ce modèle. La probabilité est de l’ordre d’une chance sur un milliard.**

## Exercice 3 (4 points) — Partie C

### Q1

#### Solution

Pour chaque $i$ de $1$ à $4$, les formules de la loi binomiale donnent

$$
\begin{aligned}
\mathbb E(X_i)&=250\times 0{,}01\\
             &=2{,}5
\end{aligned}
$$

$$
\begin{aligned}
\operatorname{Var}(X_i)&=250\times 0{,}01\times 0{,}99\\
                      &=2{,}475
\end{aligned}
$$

Par linéarité de l’espérance,

$$
\begin{aligned}
\mathbb E(S)&=4\times 2{,}5\\
            &=\boxed{10}
\end{aligned}
$$

Les $X_i$ étant indépendantes, leurs variances s’additionnent.

$$
\begin{aligned}
\operatorname{Var}(S)&=4\times 2{,}475\\
                    &=\boxed{9{,}9}
\end{aligned}
$$

## Exercice 4 (4 points)

### Q1

#### Solution

**a.** Les vecteurs issus de $A$ sont

$$
\overrightarrow{AB}=\begin{pmatrix}-3\\1\\-1\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-1\\3\\-1\end{pmatrix}
$$

Si $\overrightarrow{AC}$ était proportionnel à $\overrightarrow{AB}$, la troisième coordonnée imposerait un coefficient égal à $1$, ce qui est incompatible avec les premières coordonnées. **Les points $A$, $B$ et $C$ sont non alignés.**

**b.** Avec le vecteur $\vec n$ donné,

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AB}&=3+1-4\\
                             &=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{AC}&=1+3-4\\
                             &=0
\end{aligned}
$$

Comme $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan, **il est normal à $(ABC)$**.

**c.** Une équation du plan est de la forme $-x+y+4z+c=0$. En y substituant les coordonnées de $A$, on trouve $-1+12+c=0$, donc $c=-11$.

$$
\boxed{(ABC)\colon -x+y+4z-11=0}
$$

### Q2

#### Solution

**a.** Les plans $\mathcal P$ et $\mathcal P'$ ont pour vecteurs normaux respectifs

$$
\vec n_1=\begin{pmatrix}3\\-3\\2\end{pmatrix}
$$

$$
\vec n_2=\begin{pmatrix}1\\-1\\-1\end{pmatrix}
$$

Pour passer de $\vec n_2$ à $\vec n_1$ par multiplication, les premières coordonnées imposeraient le facteur $3$. Les troisièmes imposeraient le facteur $-2$. Les vecteurs normaux sont donc non colinéaires et **les plans sont sécants suivant une droite $(d)$**.

**b.** Le produit scalaire des vecteurs normaux vaut

$$
\begin{aligned}
\vec n_1\cdot\vec n_2&=3+3-2\\
                    &=4
\end{aligned}
$$

Le produit scalaire est non nul, donc **les plans ne sont pas perpendiculaires**.

### Q3

#### Solution

Pour $\vec u$ de coordonnées $(1;1;0)$, on a

$$
\begin{aligned}
\vec n_1\cdot\vec u&=3-3\\
                  &=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n_2\cdot\vec u&=1-1\\
                  &=0
\end{aligned}
$$

Le vecteur $\vec u$ est non nul. Une droite de vecteur directeur $\vec u$ passant par un point commun aux deux plans est incluse dans chacun d’eux. C’est donc leur droite d’intersection. **Le vecteur $\vec u$ dirige $(d)$.**

### Q4

#### Solution

En substituant les coordonnées de $M$ dans les membres de gauche des équations de $\mathcal P$ et $\mathcal P'$, on obtient respectivement

$$
6-3+6-9=0
$$

$$
2-1-3+2=0
$$

Ainsi $M$ appartient à leur intersection $(d)$. Avec le vecteur directeur $\vec u$, on obtient la représentation paramétrique suivante, pour $t\in\mathbb R$.

$$
\boxed{\begin{cases}
x=2+t\\
y=1+t\\
z=3
\end{cases}}
$$

### Q5

#### Solution

Pour tout point de $(d)$, on a

$$
-(2+t)+(1+t)+4\times 3-11=0
$$

Chaque point de $(d)$ vérifie donc l’équation de $(ABC)$. Les trois vecteurs normaux sont deux à deux non colinéaires. **Les plans sont deux à deux sécants suivant $(d)$, qui est leur intersection commune.**

## Bilan

- Dans le milieu A, la population tend vers zéro. Dans le milieu B, elle tend vers 2 000 individus. Le milieu B franchit le seuil de 3 000 individus en 2031, le milieu A en 2035. Le premier dépassement de A par B survient en 2038.
- La tangente permet d’identifier les paramètres de $f$. La stricte croissance assure l’unicité de l’antécédent de $0{,}97$ et la primitive donne une valeur moyenne d’environ $0{,}913$ sur $[0;40]$.
- Le complémentaire simplifie le dénombrement des séquences contenant au moins un A et le calcul binomial de la probabilité de plus de seize erreurs. La somme des quatre nombres d’erreurs a pour espérance $10$ et pour variance $9{,}9$.
- Les produits scalaires et la représentation paramétrique établissent l’existence d’une même droite d’intersection pour les trois plans.
