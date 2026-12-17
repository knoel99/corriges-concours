# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 1, session 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1be9738ea17e5f3d6b83d7843d972f823c143c1c#diff-2ad1a3975707168bb3e6a4d7a6ec7bf00326f7380d4b1a791f958e07b45484ee) |

## Présentation du sujet

L’épreuve 26-MATJ1AN1 dure quatre heures. La calculatrice en mode examen actif ou sans mémoire est autorisée. Les quatre exercices portent sur les probabilités, une modélisation discrète et continue, la géométrie dans l’espace et l’étude d’une fonction logarithmique.

## Exercice 1 (6 points)

## Partie A

### Q1

#### Solution

Les trois abonnements forment une partition. La probabilité de la branche « Classique » vaut donc

$$
\begin{aligned}
P(C)&=1-0{,}25-0{,}15\\
    &=0{,}60.
\end{aligned}
$$

Pour la branche de $F$ vers $H$, on obtient

$$
\begin{aligned}
P_F(H) &= \frac{P(F\cap H)}{P(F)}\\
       &= \frac{0{,}12}{0{,}15}\\
       &= 0{,}80.
\end{aligned}
$$

Voici **l’arbre complété**, où « non H » désigne $\overline{H}$.

```text
Départ
├─ 0,25 → E
│  ├─ 0,45 → H
│  └─ 0,55 → non H
├─ 0,60 → C
│  ├─ 0,30 → H
│  └─ 0,70 → non H
└─ 0,15 → F
   ├─ 0,80 → H
   └─ 0,20 → non H
```

### Q2

#### Solution

La probabilité du chemin qui passe par $E$ puis $H$ est

$$
\begin{aligned}
P(E\cap H) &= P(E)P_E(H)\\
            &= 0{,}25\times0{,}45\\
            &= \boxed{0{,}1125}.
\end{aligned}
$$

### Q3

#### Solution

D’après la formule des probabilités totales appliquée à la partition formée par $E$, $C$ et $F$,

$$
\begin{aligned}
P(H) &= P(E)P_E(H)+P(C)P_C(H)+P(F\cap H)\\
     &= 0{,}1125+0{,}60\times0{,}30+0{,}12\\
     &= \boxed{0{,}4125}.
\end{aligned}
$$

### Q4

#### Solution

La probabilité demandée, sachant que l’option est activée, est

$$
\begin{aligned}
P_H(E) &= \frac{P(E\cap H)}{P(H)}\\
       &= \frac{0{,}1125}{0{,}4125}\\
       &= \frac{3}{11}.
\end{aligned}
$$

Elle vaut **$0{,}273$ au millième**.

## Partie B

### Q1

#### Solution

Il y a huit tirages indépendants. Le succès, qui consiste à choisir un abonné ayant activé l’option, a la probabilité $0{,}4125$ à chaque tirage. Ainsi,

$$
\boxed{X\sim\mathcal{B}(8\,;\,0{,}4125)}.
$$

### Q2

#### Solution

Aucun des huit abonnés n’a activé l’option si les huit tirages donnent un échec. Par indépendance,

$$
\begin{aligned}
P(X=0) &= (1-0{,}4125)^8\\
       &= 0{,}5875^8\\
       &\approx \boxed{0{,}014}.
\end{aligned}
$$

### Q3a

#### Solution

L’événement contraire de « au moins un abonné a activé l’option » est « aucun abonné n’a activé l’option ». Chaque tirage donne un échec avec la probabilité $0{,}5875$. Par indépendance, la probabilité de $n$ échecs est $0{,}5875^n$. Pour tout entier naturel non nul $n$,

$$
\boxed{q_n=1-0{,}5875^n}.
$$

### Q3b

#### Solution

La condition $q_n\ge 0{,}999$ équivaut à

$$
0{,}5875^n\le 0{,}001.
$$

Le logarithme est croissant, d’où

$$
n\ln(0{,}5875)\le\ln(0{,}001).
$$

Comme $\ln(0{,}5875)$ est négatif, on obtient

$$
n\ge\frac{\ln(0{,}001)}{\ln(0{,}5875)}.
$$

Le quotient vaut environ $12{,}98746$. Le plus petit entier qui convient est donc **$n=13$**.

## Partie C

### Q1

#### Solution

Chaque tarif de base peut être payé seul ou majoré de $2$ euros. Les six valeurs de $Y$ sont **5, 7, 10, 12, 16 et 18 euros**.

### Q2

#### Solution

Chaque tarif correspond à un chemin de l’arbre. Par exemple, le tarif de $5$ euros correspond à l’abonnement « Étudiant » sans l’option.

$$
\begin{aligned}
P(Y=5) &= P(E)P_E(\overline{H})\\
       &= 0{,}25\times0{,}55\\
       &= 0{,}1375.
\end{aligned}
$$

On obtient ainsi **la loi de $Y$**.

$$
\begin{array}{c|cccccc}
y\ \text{(en euros)} & 5 & 7 & 10 & 12 & 16 & 18\\
\hline
P(Y=y) & 0{,}1375 & 0{,}1125 & 0{,}42 & 0{,}18 & 0{,}03 & 0{,}12
\end{array}
$$

### Q3

#### Solution

On pondère chaque montant par sa probabilité.

$$
\begin{aligned}
\mathbb{E}(Y) &= 5\times0{,}1375+7\times0{,}1125+10\times0{,}42\\
              &+12\times0{,}18+16\times0{,}03+18\times0{,}12\\
              &= 10{,}475.
\end{aligned}
$$

**Le montant mensuel moyen par abonné est de $10{,}475$ euros.**

### Q4

#### Solution

Avec les valeurs et les probabilités de la loi de $Y$, la calculatrice donne $\mathbb{E}(Y^2)=123{,}43$. On en déduit

$$
\begin{aligned}
\operatorname{Var}(Y) &= \mathbb{E}(Y^2)-\bigl(\mathbb{E}(Y)\bigr)^2\\
                      &= 123{,}43-10{,}475^2\\
                      &\approx \boxed{13{,}70\ \mathrm{EUR}^2}.
\end{aligned}
$$

### Q5a

#### Solution

La variance est le carré de l’écart-type.

$$
\begin{aligned}
\operatorname{Var}(Z) &= \sigma(Z)^2\\
                      &= 2^2\\
                      &= \boxed{4\ \mathrm{EUR}^2}.
\end{aligned}
$$

### Q5b

#### Solution

La condition « $Z$ est strictement compris entre 6 et 12 » s’écrit $|Z-9|<3$. L’inégalité de Bienaymé-Tchebychev appliquée avec un écart de $3$ euros donne

$$
P(|Z-9|\ge 3)\le\frac{\operatorname{Var}(Z)}{3^2}.
$$

On obtient ainsi $P(|Z-9|\ge 3)\le 4/9$. En passant à l’événement contraire,

$$
P(Z\in]6\,;\,12[)\ge \frac{5}{9}.
$$

Comme $5/9>1/2$, **l’affirmation est justifiée**.

## Exercice 2 (4 points)

## Partie A — Étude d’un modèle discret

### Q1

#### Solution

Le 1er janvier 2026 correspond au rang $1$.

$$
\begin{aligned}
u_1 &= 4-\frac{4}{u_0}\\
    &= 4-\frac{4}{4}\\
    &= 3.
\end{aligned}
$$

Le modèle donne **$3\,000$ perches-soleil** à cette date.

### Q2a

#### Solution

Pour tout $x$ strictement positif,

$$
h'(x)=\frac{4}{x^2}.
$$

Cette dérivée est strictement positive, donc **$h$ est strictement croissante sur $]0\,;\,+\infty[$**.

### Q2b

#### Solution

Au rang $0$, les trois inégalités sont vérifiées puisque $u_1=3$ et $u_0=4$.

Supposons-les vraies à un rang $n$. En appliquant $h$, croissante, aux deux premières inégalités, il vient

$$
\begin{aligned}
h(2)&\le h(u_{n+1})\\
h(u_{n+1})&\le h(u_n).
\end{aligned}
$$

Or $h(2)=2$ et $h(u_k)=u_{k+1}$ pour tout entier $k$. La majoration $u_{n+1}\le4$ découle aussi de l’hypothèse. Les inégalités sont donc vraies au rang $n+1$.

Ainsi, pour tout entier naturel $n$,

$$
\boxed{
\begin{aligned}
2&\le u_{n+1}\\
u_{n+1}&\le u_n\\
u_n&\le4.
\end{aligned}
}
$$

### Q2c

#### Solution

La suite $(u_n)$ est décroissante et minorée par $2$. D’après le théorème de convergence des suites monotones, **elle converge vers une limite $\ell$ telle que $\ell\ge 2$**.

### Q2d

#### Solution

La limite appartient à $[2\,;\,4]$, intervalle sur lequel $h$ est continue. En passant à la limite dans la relation $u_{n+1}=h(u_n)$, on obtient

$$
\ell=4-\frac{4}{\ell}.
$$

En multipliant par $\ell$, puis en regroupant les termes, on obtient

$$
\begin{aligned}
\ell^2-4\ell+4&=0\\
(\ell-2)^2&=0.
\end{aligned}
$$

Ainsi, **$\ell=2$**.

### Q2e

#### Solution

**Le modèle prévoit que la population tend vers $2\,000$ individus.** L’espèce est donc encore présente à long terme.

### Q3a

#### Solution

Le script complété est le suivant.

```python
def population(s):
    u = 4
    n = 0
    while u >= s:
        u = 4 - 4 / u
        n = n + 1
    return n
```

En calcul exact, `u` vaut $u_n$ à chaque test. La boucle avance tant que $u_n\ge s$. Elle s’arrête par convergence de la suite vers $2$, strictement inférieur à $s$. Le rang renvoyé est **le premier pour lequel $u_n<s$**.

### Q3b

#### Solution

En itérant la relation de récurrence avec des fractions, on obtient

$$
\begin{aligned}
u_9&=\frac{11}{5}\\
u_{10}&=\frac{24}{11}.
\end{aligned}
$$

Le terme $u_9$ vaut exactement $2{,}2$. En Python aussi, le test `u >= s` reste vrai à ce rang et devient faux au suivant. Comme la suite est décroissante et que $u_{10}<2{,}2$, **`population(2.2)` renvoie $10$**. Le seuil est franchi pour la première fois **au 1er janvier 2035**, avec strictement moins de $2\,200$ perches-soleil.

## Partie B — Étude d’un modèle continu

### Q1

#### Solution

Poser $g=y-2$ transforme l’équation $y'+y=2$ en $g'=-g$. Les solutions de cette dernière équation sont les fonctions $t\mapsto c\mathrm e^{-t}$, avec $c$ réel. Ainsi, pour **tout $c\in\mathbb R$**, on obtient une solution, et toutes sont de la forme

$$
\boxed{y(t)=2+c\mathrm e^{-t}}.
$$

### Q2

#### Solution

La condition initiale s’écrit $2+c=4$, donc $c=2$. Pour tout $t\ge0$,

$$
\boxed{p(t)=2\mathrm e^{-t}+2}.
$$

### Q3

#### Solution

Lorsque $t$ tend vers $+\infty$, le terme exponentiel $\mathrm e^{-t}$ tend vers zéro. Par conséquent,

$$
\lim_{t\to+\infty}p(t)=2.
$$

**Le modèle continu prévoit une population limite de $2\,000$ individus.** L’espèce est donc encore présente à long terme.

## Exercice 3 (5 points)

## Partie A (exercice 3)

### Q1

#### Solution

Le point $I$ a pour coordonnées $(1\,;\,0\,;\,0)$ et est le milieu de $[CD]$. Avec $C(1\,;\,1\,;\,0)$, la formule du milieu donne **$D(1\,;\,-1\,;\,0)$**.

Comme $ABCD$ est un carré, $\overrightarrow{DA}=\overrightarrow{CB}$. Avec $B(-1\,;\,1\,;\,0)$, on en déduit **$A(-1\,;\,-1\,;\,0)$**.

### Q2

#### Solution

On calcule les coordonnées des vecteurs à partir de $S$, $B$ et $C$.

$$
\begin{aligned}
\overrightarrow{SC}&=\begin{pmatrix}1\\1\\-2\end{pmatrix}\\
\overrightarrow{SB}&=\begin{pmatrix}-1\\1\\-2\end{pmatrix}.
\end{aligned}
$$

Le repère étant orthonormé,

$$
\begin{aligned}
\overrightarrow{SC}\cdot\overrightarrow{SB}
    &=1\times(-1)+1\times1+(-2)\times(-2)\\
    &=\boxed{4}.
\end{aligned}
$$

### Q3

#### Solution

Les deux vecteurs $\overrightarrow{SB}$ et $\overrightarrow{SC}$ ont pour norme $\sqrt{6}$. La formule du produit scalaire donne

$$
\begin{aligned}
\cos(\widehat{BSC})&=\frac{\overrightarrow{SC}\cdot\overrightarrow{SB}}{SC\times SB}\\
                   &=\frac{4}{\sqrt{6}\times\sqrt{6}}\\
                   &=\frac{2}{3}.
\end{aligned}
$$

Au dixième de degré, **$\widehat{BSC}\approx 48{,}2^\circ$**.

## Partie B (exercice 3)

### Q1a

#### Solution

On considère les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{BS}$ du plan $(SBC)$. Ils ont pour coordonnées respectives $(2\,;\,0\,;\,0)$ et $(1\,;\,-1\,;\,2)$. Ils sont non colinéaires.

Avec le vecteur $\vec n$ de coordonnées $(0\,;\,2\,;\,1)$, on calcule

$$
\begin{aligned}
\vec n\cdot\overrightarrow{BC}&=0\\
\vec n\cdot\overrightarrow{BS}&=2\times(-1)+1\times2\\
                              &=0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal à deux vecteurs non colinéaires du plan. Il est donc **normal au plan $(SBC)$**.

### Q1b

#### Solution

Une équation du plan est de la forme $2y+z+d=0$. Comme le point $S(0\,;\,0\,;\,2)$ appartient au plan, $2+d=0$. D’où

$$
\boxed{2y+z-2=0}.
$$

### Q2a

#### Solution

Le projeté $H$ appartient à la perpendiculaire au plan $(SBC)$ menée par $O$. La droite $(OH)$ passe donc par l’origine et est dirigée par $\vec n$. Une représentation paramétrique, pour $t\in\mathbb R$, est

$$
\boxed{
\begin{cases}
x=0\\
y=2t\\
z=t.
\end{cases}
}
$$

### Q2b

#### Solution

Pour déterminer $H$, on remplace les coordonnées du point courant de $(OH)$ dans l’équation de $(SBC)$.

$$
2(2t)+t-2=0.
$$

On obtient $t=2/5$, d’où **$H(0\,;\,4/5\,;\,2/5)$**.

### Q2c

#### Solution

Par définition de la distance d’un point à un plan, la distance de $O$ à $(SBC)$ vaut $OH$.

$$
\begin{aligned}
OH&=\sqrt{\left(\frac45\right)^2+\left(\frac25\right)^2}\\
  &=\boxed{\frac{2\sqrt{5}}{5}\ \mathrm{cm}}.
\end{aligned}
$$

## Partie C (exercice 3)

### Q1a

#### Solution

Le carré $ABCD$ a pour côté $2$ cm. Le segment $[OS]$ est perpendiculaire au plan de la base, qui est le plan $(OIJ)$ du repère. La hauteur de la pyramide est donc $OS$.

$$
\begin{aligned}
V_{SABCD}&=\frac13\mathcal{A}(ABCD)\times OS\\
         &=\frac13\times 2^2\times2\\
         &=\boxed{\frac83\ \mathrm{cm}^3}.
\end{aligned}
$$

### Q1b

#### Solution

Les quatre triangles formés par le centre $O$ et les côtés du carré ont la même aire. Les pyramides qui ont ces triangles pour bases et $S$ pour sommet ont toutes la hauteur $OS$. D’où

$$
\begin{aligned}
V_{OCBS}&=\frac14 V_{SABCD}\\
        &=\frac14\times\frac83\\
        &=\boxed{\frac23\ \mathrm{cm}^3}.
\end{aligned}
$$

### Q2

#### Solution

Le point $J(0\,;\,1\,;\,0)$ appartient à $[BC]$. Le vecteur $\overrightarrow{JS}$ a une composante nulle selon $\overrightarrow{OI}$, direction de $(BC)$.

Ainsi, $[SJ]$ est la hauteur issue de $S$ dans $SBC$. Le théorème de Pythagore dans $SOJ$, rectangle en $O$, donne

$$
\begin{aligned}
SJ&=\sqrt{OS^2+OJ^2}\\
  &=\sqrt{5}.
\end{aligned}
$$

L’aire cherchée est donc

$$
\begin{aligned}
\mathcal{A}(SBC)&=\frac12 BC\times SJ\\
              &=\frac12\times 2\times\sqrt5\\
              &=\boxed{\sqrt{5}\ \mathrm{cm}^2}.
\end{aligned}
$$

### Q3

#### Solution

On prend $SBC$ comme base de la pyramide $OCBS$. Sa hauteur est la distance $d$ de $O$ au plan $(SBC)$. La formule du volume donne

$$
V_{OCBS}=\frac13\mathcal{A}(SBC)\times d.
$$

On en déduit

$$
\begin{aligned}
d&=\frac{3V_{OCBS}}{\mathcal{A}(SBC)}\\
 &=\frac{2}{\sqrt{5}}\\
 &=\boxed{\frac{2\sqrt{5}}{5}\ \mathrm{cm}}.
\end{aligned}
$$

## Exercice 4 (5 points)

### Q1

#### Solution

Sur la courbe du sujet, les pentes semblent augmenter jusqu’à l’abscisse $1$, puis diminuer. On conjecture que **$f$ est convexe sur $[-1\,;\,1]$ et concave sur $[1\,;\,+\infty[$**. Le tracé sort du cadre à gauche au voisinage de $-1$, ce qui limite la lecture de ce côté.

L’ajout de $3x$ augmente toutes les pentes de $3$ sans changer leur sens de variation. La fonction $x\mapsto f(x)+3x$ étant paire, on conjecture par symétrie que **$f$ est aussi concave sur $]-\infty\,;\,-1]$**.

### Q2

#### Solution

Pour tout réel $x$, on a $x^2+1\ge1$ donc $\ln(x^2+1)\ge0$. Ainsi,

$$
f(x)\ge-3x.
$$

Lorsque $x\to-\infty$, le minorant $-3x$ tend vers $+\infty$. Le théorème de comparaison donne

$$
\boxed{\lim_{x\to-\infty}f(x)=+\infty}.
$$

### Q3a

#### Solution

Pour $x>0$, on factorise $x^2+1$ par $x^2$ et on applique la propriété du logarithme d’un produit.

$$
\begin{aligned}
\ln(x^2+1)&=\ln(x^2)+\ln\left(1+\frac1{x^2}\right)\\
          &=2\ln x+\ln\left(1+\frac1{x^2}\right).
\end{aligned}
$$

En multipliant par $5$ et en regroupant $10\ln x$ avec $-3x$, on trouve

$$
\boxed{f(x)=x\left(10\frac{\ln x}{x}-3\right)+5\ln\left(1+\frac1{x^2}\right)}.
$$

### Q3b

#### Solution

Lorsque $x\to+\infty$, le quotient $\frac{\ln x}{x}$ tend vers $0$ par croissance comparée. La parenthèse qui multiplie $x$ tend donc vers $-3$, et leur produit tend vers $-\infty$.

Le terme $5\ln(1+1/x^2)$ tend vers $0$ par continuité du logarithme en $1$. Par somme,

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}.
$$

### Q4a

#### Solution

Comme $x^2+1>0$ pour tout réel $x$, la dérivation de la composée avec le logarithme donne

$$
\begin{aligned}
f'(x)&=5\frac{2x}{x^2+1}-3\\
     &=\boxed{\frac{-3x^2+10x-3}{x^2+1}}.
\end{aligned}
$$

### Q4b

#### Solution

Le dénominateur de $f'$ est strictement positif. Son numérateur se factorise selon

$$
-3x^2+10x-3=-(3x-1)(x-3).
$$

Le signe du produit et les limites déjà calculées donnent le tableau suivant.

$$
\begin{array}{c|ccccccc}
x & -\infty & & \frac13 & & 3 & & +\infty\\
\hline
f'(x) & & - & 0 & + & 0 & - & \\
\hline
f(x) & +\infty & \searrow & 5\ln(10/9)-1 & \nearrow & 5\ln(10)-9 & \searrow & -\infty
\end{array}
$$

Ainsi, **la fonction décroît sur $]-\infty\,;\,\frac13]$, croît sur $[\frac13\,;\,3]$ et décroît sur $[3\,;\,+\infty[$**.

### Q5a

#### Solution

Le dénominateur de $f''$ est strictement positif et son numérateur vaut $10(1-x^2)$. La dérivée seconde est positive entre $-1$ et $1$, négative à l’extérieur et nulle aux deux bornes.

**La fonction est convexe sur $[-1\,;\,1]$ et concave sur $]-\infty\,;\,-1]$ ainsi que sur $[1\,;\,+\infty[$.** Ce résultat confirme la conjecture de Q1 et complète la lecture à gauche du cadre.

### Q5b

#### Solution

L’équation de la tangente en $A$ est $y=f'(1)(x-1)+f(1)$. Or $f'(1)=2$ et $f(1)=5\ln(2)-3$. Donc

$$
\begin{aligned}
y&=2(x-1)+5\ln(2)-3\\
 &=\boxed{2x+5\ln(2)-5}.
\end{aligned}
$$

### Q5c

#### Solution

Sur $[1\,;\,+\infty[$, la courbe de $f$, concave, est située sous sa tangente en $A$. Pour tout $x\ge1$,

$$
5\ln(x^2+1)-3x\le 2x+5\ln(2)-5.
$$

En ajoutant $3x$ aux deux membres puis en divisant par $5$, on obtient

$$
\boxed{\ln(x^2+1)\le x+\ln(2)-1}.
$$

## Bilan

Le seuil de $99{,}9\,\%$ est atteint à partir de $13$ abonnés. Les deux modèles de population tendent vers $2\,000$ perches-soleil. Le projeté orthogonal et le calcul de volume donnent la même distance, $\frac{2\sqrt5}{5}$ cm. La concavité à droite de $1$ donne la majoration logarithmique par la tangente.
