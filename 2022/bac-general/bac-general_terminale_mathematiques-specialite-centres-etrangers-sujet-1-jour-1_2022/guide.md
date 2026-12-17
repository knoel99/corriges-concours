# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/61933cf4ab46c2f63e6213aee9538258320193e4#diff-e3f030462a2cc24fe08f4cf05b9a23e9850046c819ac1c562327532064c429d2) |

## Présentation du sujet

L’épreuve dure quatre heures. Parmi les quatre exercices proposés, le candidat en traite trois. Chaque exercice est noté sur 7 points et le total est ramené à 20 points. L’usage d’une calculatrice en mode examen ou d’une calculatrice sans mémoire de type collège est autorisé.

- **Exercice 1.** Six questions indépendantes sur le logarithme, la dérivation et la convexité. Sur la copie, on indique le numéro et la lettre.
- **Exercice 2.** Le produit scalaire donne un angle. Deux projections orthogonales donnent les hauteurs nécessaires au calcul d’une aire et d’un volume.
- **Exercice 3.** L’étude d’une fonction exponentielle corrigée d’un terme linéaire fournit les variations d’une suite d’écarts à une tangente.
- **Exercice 4.** Un tableau de probabilités décrit deux défauts sur une paire de verres. Une loi binomiale modélise le nombre de paires touchées par un défaut dans un échantillon.

Une répartition possible est de prévoir dix minutes pour le choix, soixante-dix minutes par exercice choisi et vingt minutes pour la relecture. Les vecteurs, les tangentes et le tableau de probabilités offrent des questions directes. Pour les hauteurs et la monotonie de la suite, s’appuyer sur les résultats précédents.

Le corrigé couvre les quatre exercices. Les repères Q1 à Q33 suivent l’ordre du sujet et le numéro d’origine ouvre chaque solution. Chercher d’abord seul, puis réessayer après chaque indication avant de consulter la solution.

## Exercice 1 — Fonction logarithme

**Rappel de cours.** Le logarithme népérien est défini et strictement croissant sur $]0\,;+\infty[$. Pour $a>0$, l’égalité $\ln a=b$ équivaut à $a=\mathrm e^b$.

Si $u$ est dérivable et strictement positive, la dérivée de $\ln u$ est $u'/u$.

### Q1

> [!INDICATION]
> Appliquer aux deux membres la fonction réciproque du logarithme.

> [!INDICATION]
> Une fois le carré de $x$ isolé, examiner le signe du nombre auquel il doit être égal.

#### Solution

**1. Réponse c.** Comme $1+x^2$ est strictement positif, on peut inverser le logarithme.

$$
\begin{aligned}
1+x^2&=\mathrm e^{2022}\\
x^2&=\mathrm e^{2022}-1
\end{aligned}
$$

Puisque $\mathrm e^0=1$ et que l’exponentielle est strictement croissante, $\mathrm e^{2022}-1$ est strictement positif. Les deux solutions sont **$-\sqrt{\mathrm e^{2022}-1}$ et $\sqrt{\mathrm e^{2022}-1}$**.

### Q2

> [!INDICATION]
> Pour étudier la convexité d’une fonction deux fois dérivable, calculer sa dérivée seconde.

> [!INDICATION]
> Mettre la dérivée seconde au même dénominateur. Examiner son signe de part et d’autre de ses éventuels zéros.

#### Solution

**2. Réponse c.** Le terme $x\ln x$ se dérive par la règle du produit. Pour $x>0$,

$$
g'(x)=\ln x+1-2x
$$

$$
\begin{aligned}
g''(x)&=\frac1x-2\\
&=\frac{1-2x}{x}
\end{aligned}
$$

Le signe est celui de $1-2x$, puisque $x>0$. La fonction est convexe avant $1/2$ et concave après, car la dérivée seconde passe du positif au négatif en $1/2$. La courbe a donc **un unique point d’inflexion**, d’abscisse $1/2$.

> [!METHODE]
> Pour justifier une inflexion par la dérivée seconde, établir le changement de signe au voisinage du point où elle s’annule.

### Q3

> [!INDICATION]
> Reconnaître dans le dénominateur une fonction $u$. Comparer le numérateur à la dérivée de $u$.

#### Solution

**3. Réponse a.** La fonction $u(x)=1-x^2$ est strictement positive sur $]-1\,;1[$. Comme $u'(x)=-2x$, le numérateur de $f$ est $-\frac12u'(x)$.

La dérivée de la fonction proposée en a redonne $f$ sur tout l’intervalle.

$$
\begin{aligned}
\left(-\frac12\ln(1-x^2)\right)'&=-\frac12\cdot\frac{-2x}{1-x^2}\\
&=\frac{x}{1-x^2}
\end{aligned}
$$

### Q4

> [!INDICATION]
> Écrire la condition d’existence du logarithme, puis chercher les racines du polynôme placé à l’intérieur.

#### Solution

**4. Réponse a.** On cherche les réels $x$ tels que $-x^2-x+6>0$. Le trinôme se factorise en

$$
-x^2-x+6=(x+3)(2-x)
$$

Entre les racines $-3$ et $2$, les deux facteurs sont positifs. À l’extérieur, ils sont de signes opposés. La positivité stricte exclut aussi les racines, donc le domaine est **$]-3\,;2[$**.

### Q5

> [!INDICATION]
> À l’abscisse du point de tangence, calculer à la fois l’ordonnée et le coefficient directeur.

> [!INDICATION]
> Pour dériver le logarithme, prendre en compte la dérivée de la fonction affine $x\mapsto 2x-1$.

#### Solution

**5. Réponse a.** À l’abscisse $1$, le logarithme vaut $\ln 1$, soit $0$.

$$
\begin{aligned}
f(1)&=1-4+3\ln 1\\
&=-3
\end{aligned}
$$

Pour $x>1/2$, la formule de la dérivée de $\ln u$ donne

$$
f'(x)=2x-4+\frac{6}{2x-1}
$$

En particulier, $f'(1)=4$. La tangente a pour équation

$$
\begin{aligned}
y&=f(1)+f'(1)(x-1)\\
&=-3+4(x-1)\\
&=4x-7
\end{aligned}
$$

> [!METHODE]
> Remplacer $x$ par l’abscisse de tangence dans l’équation obtenue permet de retrouver l’ordonnée du point de contact et de contrôler le terme constant.

### Q6

> [!INDICATION]
> Déterminer d’abord le domaine commun des deux logarithmes.

> [!INDICATION]
> Réécrire le membre de droite avec un seul logarithme. Comparer ensuite les arguments grâce à la stricte croissance de $\ln$.

#### Solution

**6. Réponse b.** La positivité simultanée de $x+3$ et $x+1$ se réduit à $x>-1$. Sur ce domaine,

$$
2\ln(x+1)=\ln\bigl((x+1)^2\bigr)
$$

Par stricte croissance de $\ln$, l’inéquation équivaut à

$$
x+3<(x+1)^2
$$

En ramenant tous les termes à droite, on obtient $x^2+x-2>0$. Après factorisation, c’est

$$
(x+2)(x-1)>0
$$

Le produit est strictement positif pour $x<-2$ ou $x>1$. En gardant les réels du domaine $]-1\,;+\infty[$, on obtient **$\mathcal S=]1\,;+\infty[$**.

> [!PIEGE]
> Garder le domaine initial jusqu’à la dernière ligne. Les inégalités portant sur les polynômes sont étudiées sur un ensemble plus large que celui où les logarithmes existent.

## Exercice 2 — Géométrie dans l’espace — 1. Calcul d’un angle

**Rappel de cours.** En repère orthonormé, le produit scalaire est la somme des produits des coordonnées correspondantes. Il vaut aussi le produit des normes multiplié par le cosinus de l’angle.

### Q7

> [!INDICATION]
> Calculer les coordonnées d’un vecteur en faisant arrivée moins départ. Pour tester la colinéarité, chercher si les trois coordonnées sont proportionnelles.

#### Solution

**1.a.** On retranche les coordonnées de $A$ à celles de $B$ et de $C$.

$$
\overrightarrow{AB}=\begin{pmatrix}-2\\2\\-2\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-3\\-1\\-1\end{pmatrix}
$$

Si $\overrightarrow{AC}=k\overrightarrow{AB}$, la première coordonnée impose $k=3/2$ et la deuxième impose $k=-1/2$. Cette incompatibilité donne la non-colinéarité des vecteurs. **Les points $A$, $B$ et $C$ sont non alignés.**

### Q8

> [!INDICATION]
> Appliquer la formule de la norme en repère orthonormé aux deux vecteurs de Q7.

#### Solution

**1.b.** La norme d’un vecteur de coordonnées $(a\,;b\,;c)$ vaut $\sqrt{a^2+b^2+c^2}$. En appliquant cette formule aux vecteurs de Q7,

$$
\begin{aligned}
AB&=\sqrt{(-2)^2+2^2+(-2)^2}\\
&=\sqrt{12}\\
&=\boxed{2\sqrt3}
\end{aligned}
$$

$$
\begin{aligned}
AC&=\sqrt{(-3)^2+(-1)^2+(-1)^2}\\
&=\boxed{\sqrt{11}}
\end{aligned}
$$

### Q9

> [!INDICATION]
> Repérer le sommet de l’angle $\widehat{BAC}$ et choisir deux vecteurs qui partent de ce sommet.

> [!INDICATION]
> Calculer leur produit scalaire avec les coordonnées. Utiliser ensuite l’expression du même produit scalaire en fonction de l’angle et des normes.

#### Solution

**1.c.** Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ forment l’angle demandé. Leur produit scalaire se calcule en coordonnées.

$$
\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC}&=(-2)(-3)+2(-1)+(-2)(-1)\\
&=6
\end{aligned}
$$

On divise par le produit des longueurs.

$$
\begin{aligned}
\cos\widehat{BAC}&=\frac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{AB\cdot AC}\\
&=\frac6{2\sqrt3\sqrt{11}}\\
&=\boxed{\frac3{\sqrt{33}}}
\end{aligned}
$$

La touche cosinus inverse de la calculatrice, réglée en degrés, donne **$\widehat{BAC}\approx58{,}5^\circ$** au dixième de degré. Le produit scalaire positif confirme que l’angle est aigu.

## Exercice 2 — Géométrie dans l’espace — 2. Calcul d’une aire

Pour trouver la hauteur relative à $[AB]$, on projette $C$ sur $(AB)$ en intersectant cette droite avec un plan perpendiculaire.

### Q10

> [!INDICATION]
> Quel vecteur directeur de la droite donne une direction normale au plan $P$ ?

> [!INDICATION]
> Pour un point courant $M$ du plan, exprimer l’orthogonalité entre le vecteur normal et $\overrightarrow{CM}$.

#### Solution

**2.a.** La droite $(AB)$ est perpendiculaire à $P$. On choisit le vecteur normal $\vec n=-\frac12\overrightarrow{AB}$, de coordonnées $(1\,;-1\,;1)$.

Un point $M(x\,;y\,;z)$ est dans $P$ exactement quand $\overrightarrow{CM}\cdot\vec n=0$. En coordonnées,

$$
(x+1)-(y+1)+(z-2)=0
$$

En simplifiant, une équation du plan est **$x-y+z-2=0$**. Les coordonnées de $C$ vérifient cette équation.

### Q11

> [!INDICATION]
> Partir d’un point connu de $(AB)$, puis ajouter un multiple réel d’un vecteur directeur.

#### Solution

**2.b.** L’appartenance de $M$ à $(AB)$ équivaut à $\overrightarrow{AM}=t\overrightarrow{AB}$ pour un paramètre réel. En coordonnées, pour $t\in\mathbb R$, cela donne

$$
\begin{cases}
x=2-2t\\
y=2t\\
z=3-2t
\end{cases}
$$

Le paramètre nul donne $A$. La valeur $t=1$ donne $B$.

### Q12

> [!INDICATION]
> Injecter les trois coordonnées paramétrées dans l’équation cartésienne du plan.

> [!INDICATION]
> La valeur du paramètre obtenue sert ensuite à recalculer les trois coordonnées du projeté.

#### Solution

**2.c.** Un point de $(AB)$ est de la forme $M(2-2t\,;2t\,;3-2t)$. Il appartient à $P$ si

$$
(2-2t)-2t+(3-2t)-2=0
$$

On obtient $3-6t=0$, donc $t=1/2$ et **$E(1\,;1\,;2)$**.

Comme $(CE)$ est dans $P$, elle est perpendiculaire à $(AB)$. Le point $E$ est donc bien le projeté de $C$.

### Q13

> [!INDICATION]
> Dans la formule de l’aire du triangle, choisir $[AB]$ pour base et utiliser la distance de $C$ à la droite qui porte cette base.

#### Solution

**2.d.** La hauteur issue de $C$ mesure $CE$. On calcule la norme de $\overrightarrow{CE}$, de coordonnées $(2\,;2\,;0)$.

$$
\begin{aligned}
CE&=\sqrt{2^2+2^2+0^2}\\
&=2\sqrt2
\end{aligned}
$$

On en déduit l’aire.

$$
\begin{aligned}
\mathcal A_{ABC}&=\frac{AB\cdot CE}{2}\\
&=\frac{(2\sqrt3)(2\sqrt2)}2\\
&=\boxed{2\sqrt6\ \text{unités d’aire}}
\end{aligned}
$$

## Exercice 2 — Géométrie dans l’espace — 3. Calcul d’un volume

Pour trouver la hauteur issue de $D$, il faut identifier le pied dans le plan $(ABC)$ et une direction orthogonale à ce plan.

### Q14

> [!INDICATION]
> Pour établir l’appartenance de $F$ au plan, chercher à exprimer $\overrightarrow{AF}$ comme combinaison de deux vecteurs qui dirigent $(ABC)$.

> [!INDICATION]
> Les composantes selon $z$ et $x$ suffisent pour trouver les deux coefficients. Vérifier ensuite la composante selon $y$.

#### Solution

**3.a.** Les coordonnées de $\overrightarrow{AF}$ sont $(-1\,;-1\,;0)$. Cherchons des réels $s$ et $t$ tels que

$$
\overrightarrow{AF}=s\overrightarrow{AB}+t\overrightarrow{AC}
$$

La troisième coordonnée impose $t=-2s$. Dans la première, on obtient alors $4s=-1$. On retient $s=-1/4$ et $t=1/2$. Ces valeurs donnent bien $-1$ pour la deuxième coordonnée $2s-t$. Ainsi,

$$
\overrightarrow{AF}=-\frac14\overrightarrow{AB}+\frac12\overrightarrow{AC}
$$

Les deux vecteurs de droite dirigent $(ABC)$. On a donc $F\in(ABC)$ et **les quatre points sont coplanaires**.

### Q15

> [!INDICATION]
> Tester l’orthogonalité du vecteur directeur de $(FD)$ avec deux directions non colinéaires du plan.

#### Solution

**3.b.** On calcule le vecteur non nul $\overrightarrow{FD}$ de coordonnées $(2\,;-2\,;-4)$. Avec les vecteurs de Q7,

$$
\begin{aligned}
\overrightarrow{FD}\cdot\overrightarrow{AB}&=-4-4+8\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\overrightarrow{FD}\cdot\overrightarrow{AC}&=-6+2+4\\
&=0
\end{aligned}
$$

Par linéarité, $\overrightarrow{FD}$ est orthogonal à toute combinaison de $\overrightarrow{AB}$ et $\overrightarrow{AC}$, qui dirigent le plan. Donc **$(FD)$ est orthogonale à $(ABC)$**.

### Q16

> [!INDICATION]
> Identifier le pied de la hauteur issue de $D$ avec les deux résultats précédents. Reprendre l’aire du triangle calculée en Q13.

#### Solution

**3.c.** Le point $F$ appartient à $(ABC)$. Comme $(FD)$ est orthogonale au plan, $F$ est le projeté de $D$. La hauteur a donc pour longueur $DF$.

$$
\begin{aligned}
DF&=\sqrt{2^2+(-2)^2+(-4)^2}\\
&=2\sqrt6
\end{aligned}
$$

En multipliant par l’aire de la base et en divisant par trois, on trouve

$$
\begin{aligned}
V_{ABCD}&=\frac13\mathcal A_{ABC}\,DF\\
&=\frac13(2\sqrt6)(2\sqrt6)\\
&=\boxed{8\ \text{unités de volume}}
\end{aligned}
$$

> [!METHODE]
> La hauteur se mesure jusqu’au plan de la base. La formule du volume s’applique aussi lorsque le projeté du sommet est à l’extérieur du triangle de base.

## Exercice 3 — Fonction exponentielle et suite — Partie A

L’étude de $h$ sert à comparer ses valeurs en des abscisses positives. **Rappel de cours.** On déduit les variations du signe de la dérivée. Le tableau indique aussi les limites aux bornes et les valeurs aux changements de sens.

### Q17

> [!INDICATION]
> Étudier séparément les limites des deux termes en $-\infty$. En $+\infty$, reconnaître la forme indéterminée.

> [!INDICATION]
> Pour traiter la différence en $+\infty$, mettre en facteur l’exponentielle et utiliser la croissance comparée.

#### Solution

**A.1.** Quand $x$ tend vers $-\infty$, l’exponentielle tend vers zéro. Le terme $-x$ tend vers $+\infty$. Par somme de ces limites,

$$
\boxed{\lim_{x\to-\infty}h(x)=+\infty}
$$

En $+\infty$, les deux termes qu’on soustrait tendent vers $+\infty$. On lève l’indétermination en factorisant.

$$
h(x)=\mathrm e^x\left(1-\frac{x}{\mathrm e^x}\right)
$$

Par croissance comparée, $x/\mathrm e^x$ tend vers $0$. Le second facteur tend donc vers $1$ et le premier vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}h(x)=+\infty}
$$

### Q18

> [!INDICATION]
> Dériver $h$. Pour étudier le signe de la dérivée, comparer $\mathrm e^x$ à $\mathrm e^0$.

#### Solution

**A.2.** En dérivant les deux termes de $h$, on obtient

$$
h'(x)=\mathrm e^x-1
$$

Par stricte croissance de l’exponentielle, $\mathrm e^x<1$ pour $x<0$. Pour $x>0$, on a $\mathrm e^x>1$. La dérivée s’annule en $0$ et la valeur au minimum est $h(0)=1$. On regroupe ces données et les limites de Q17.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Signe de $h'(x)$ | | $-$ | $0$ | $+$ | |
| Variations de $h$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

### Q19

> [!INDICATION]
> Dans quelle partie du tableau de variation se trouvent les deux réels $a$ et $b$ ?

#### Solution

**A.3.** Les deux abscisses appartiennent à $[0\,;+\infty[$, sur lequel $h$ est croissante. Comme $a\le b$, on a $h(a)\le h(b)$. En soustrayant $h(b)$ aux deux membres, on trouve

$$
\boxed{h(a)-h(b)\le 0}
$$

L’inégalité est stricte si $a<b$, puisque $h$ est strictement croissante sur cet intervalle.

## Exercice 3 — Fonction exponentielle et suite — Partie B

La suite mesure l’écart à la tangente pour des abscisses qui se rapprochent de $0$. Pour étudier ses variations, on utilise la fonction $h$ de la partie A.

### Q20

> [!INDICATION]
> Utiliser la formule de la tangente en évaluant l’exponentielle et sa dérivée en $0$.

#### Solution

**B.1.** Le point de contact est $(0\,;1)$ puisque $f(0)=1$. La pente est $f'(0)=1$. La formule de la tangente donne

$$
\begin{aligned}
y&=f(0)+f'(0)(x-0)\\
&=\boxed{x+1}
\end{aligned}
$$

### Q21

> [!INDICATION]
> Suivre d’abord la limite de l’argument de l’exponentielle, puis utiliser la continuité de la fonction en ce point.

#### Solution

**B.2.** Lorsque $n$ tend vers $+\infty$, on a $1/n\to0$. Par continuité de l’exponentielle,

$$
\lim_{n\to+\infty}\exp(1/n)=1
$$

En tenant compte des termes $-1/n$ et $-1$, on obtient

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

### Q22

> [!INDICATION]
> Comparer $u_n$ avec $h$ évaluée en $1/n$. Faire ensuite la même comparaison au rang suivant.

#### Solution

**B.3.a.** La relation $u_n=h(1/n)-1$ vaut pour tout $n\ge1$. En soustrayant les expressions aux deux rangs successifs, on élimine la constante.

$$
\begin{aligned}
u_{n+1}-u_n&=\left(h\!\left(\frac1{n+1}\right)-1\right)-\left(h\!\left(\frac1n\right)-1\right)\\
&=\boxed{h\!\left(\frac1{n+1}\right)-h\!\left(\frac1n\right)}
\end{aligned}
$$

### Q23

> [!INDICATION]
> Comparer les deux abscisses $1/(n+1)$ et $1/n$, puis utiliser les variations de $h$ sur l’intervalle où elles se trouvent.

#### Solution

**B.3.b.** Les nombres $n$ et $n+1$ sont strictement positifs. Prendre leurs inverses renverse leur ordre, donc

$$
\frac1{n+1}<\frac1n
$$

Sur $[0\,;+\infty[$, $h$ est strictement croissante. Elle conserve l’inégalité stricte entre les deux abscisses, donc la différence de Q22 est négative. Ainsi **$(u_n)$ est strictement décroissante**.

> [!METHODE]
> Pour une suite de la forme $h(v_n)$ à une constante près, comparer le sens de variation de $(v_n)$ avec celui de $h$ sur l’intervalle des termes.

### Q24

> [!INDICATION]
> Écrire les ordonnées respectives de la courbe et de sa tangente en $1/n$ pour relier l’écart à la suite.

> [!INDICATION]
> Repérer dans le tableau deux rangs consécutifs qui encadrent le franchissement du seuil. La décroissance permet alors de conclure sur le premier rang.

#### Solution

**B.4.** À l’abscisse $1/n$, on soustrait l’ordonnée de $T$ à celle de la courbe.

$$
\exp(1/n)-(1+1/n)=u_n
$$

Comme $1/n>0$, la stricte croissance de $h$ sur les réels positifs donne $h(1/n)>h(0)$. Or $h(0)=1$, donc $u_n=h(1/n)-1$ est positif et représente bien l’écart vertical.

Le tableau donne $u_7\approx0{,}010707852$, au-dessus de $0{,}01$, puis $u_8\approx0{,}008148453$, en dessous. La précision de $10^{-9}$ suffit à trancher. Par décroissance, les termes jusqu’au rang $7$ dépassent tous le seuil. **La plus petite valeur cherchée est $n=8$.**

## Exercice 4 — Probabilités — Partie A

**Rappel de cours.** Dans un tableau à double entrée, une case intérieure correspond à l’intersection de l’événement de sa ligne et de celui de sa colonne. Les totaux donnent les probabilités marginales. Les événements barrés désignent les événements contraires.

### Q25

> [!INDICATION]
> Inscrire les deux probabilités marginales données et placer la probabilité qu’aucun défaut ne soit présent.

> [!INDICATION]
> Compléter les marges par passage à l’événement contraire. Déduire les autres cases par soustraction dans les lignes ou les colonnes.

#### Solution

**A.1.** La case $\bar A\cap\bar B$ vaut $0{,}75$.

On calcule les marges par complément à $1$. Celle de $\bar A$ vaut $0{,}90$. Celle de $\bar B$ vaut $0{,}80$.

Dans la ligne $\bar B$, on calcule

$$
\begin{aligned}
P(A\cap\bar B)&=0{,}80-0{,}75\\
&=0{,}05
\end{aligned}
$$

Dans la colonne $\bar A$, on obtient

$$
\begin{aligned}
P(\bar A\cap B)&=0{,}90-0{,}75\\
&=0{,}15
\end{aligned}
$$

Dans la colonne $A$, le total de $0{,}10$ donne $P(A\cap B)=0{,}05$. Le tableau complété est

| | $A$ | $\bar A$ | Total |
| --- | ---: | ---: | ---: |
| $B$ | $0{,}05$ | $0{,}15$ | $0{,}20$ |
| $\bar B$ | $0{,}05$ | $0{,}75$ | $0{,}80$ |
| Total | $0{,}10$ | $0{,}90$ | $1$ |

### Q26

> [!INDICATION]
> Identifier l’événement contraire de « au moins un défaut » et repérer sa probabilité dans les données.

#### Solution

**A.2.a.** Le contraire de $A\cup B$, « au moins un défaut », est $\bar A\cap\bar B$, « aucun défaut ». En passant au complémentaire,

$$
\begin{aligned}
P(A\cup B)&=1-P(\bar A\cap\bar B)\\
&=1-0{,}75\\
&=\boxed{0{,}25}
\end{aligned}
$$

### Q27

> [!INDICATION]
> Traduire « les deux défauts » en un événement faisant intervenir $A$ et $B$. Déterminer quelle case du tableau lui correspond.

#### Solution

**A.2.b.** Pour $A\cap B$, on lit la case de la colonne $A$ et de la ligne $B$. On obtient **$P(A\cap B)=0{,}05$**.

La formule de la réunion permet de vérifier cette lecture.

$$
\begin{aligned}
P(A\cap B)&=P(A)+P(B)-P(A\cup B)\\
&=0{,}10+0{,}20-0{,}25\\
&=0{,}05
\end{aligned}
$$

### Q28

> [!INDICATION]
> Comparer la probabilité de l’intersection au produit des deux probabilités marginales.

#### Solution

**A.2.c.** Deux événements sont indépendants si et seulement si la probabilité de leur intersection est égale au produit de leurs probabilités. Ici,

$$
\begin{aligned}
P(A)P(B)&=0{,}10\times0{,}20\\
&=0{,}02
\end{aligned}
$$

Or la probabilité de l’intersection vaut $0{,}05$. Les valeurs diffèrent, donc **$A$ et $B$ sont dépendants**.

### Q29

> [!INDICATION]
> Distinguer les deux manières d’avoir exactement un défaut. Vérifier que les deux cas sont incompatibles.

#### Solution

**A.3.** Le défaut concerne seulement le premier traitement dans $A\cap\bar B$ et seulement le second dans $\bar A\cap B$. Ces événements sont disjoints, donc leurs probabilités s’additionnent.

$$
\begin{aligned}
P\bigl((A\cap\bar B)\cup(\bar A\cap B)\bigr)&=0{,}05+0{,}15\\
&=\boxed{0{,}20}
\end{aligned}
$$

> [!METHODE]
> On peut aussi partir de la probabilité d’au moins un défaut et en retrancher celle de deux défauts.

### Q30

> [!INDICATION]
> Repérer ce qui est supposé réalisé. La probabilité de cet événement constitue le dénominateur de la probabilité conditionnelle.

#### Solution

**A.4.** On se place parmi les paires présentant le défaut pour $T_1$, donc on conditionne par $A$. Comme $P(A)>0$,

$$
\begin{aligned}
P_A(B)&=\frac{P(A\cap B)}{P(A)}\\
&=\frac{0{,}05}{0{,}10}\\
&=\boxed{0{,}50}
\end{aligned}
$$

Cela signifie que parmi les paires avec le défaut pour $T_1$, la moitié présentent aussi celui pour $T_2$.

## Exercice 4 — Probabilités — Partie B

**Rappel de cours.** La loi binomiale compte les succès lors de $n$ épreuves de Bernoulli indépendantes de même probabilité de succès $p$.

### Q31

> [!INDICATION]
> Définir le succès pour une paire. Identifier dans l’énoncé l’hypothèse qui autorise l’indépendance des épreuves.

#### Solution

**B.1.** Le succès est la présence du défaut pour $T_1$, de probabilité $0{,}1$. L’assimilation à un tirage avec remise donne 50 épreuves de Bernoulli indépendantes, de même probabilité de succès. Leur nombre de succès $X$ suit donc **la loi binomiale $\mathcal B(50\,;0{,}1)$**.

> [!PIEGE]
> L’indépendance utilisée ici concerne les prélèvements successifs. Chaque épreuve porte sur le seul défaut pour $T_1$.

### Q32

> [!INDICATION]
> Utiliser la formule de la loi binomiale pour une valeur précise. Identifier le nombre de succès et celui d’échecs.

> [!INDICATION]
> Le coefficient binomial compte les placements possibles des succès parmi les 50 essais.

#### Solution

**B.2.** Une succession donnée de 10 succès et 40 échecs a pour probabilité $(0{,}1)^{10}(0{,}9)^{40}$ par indépendance. Les $\binom{50}{10}$ ordres possibles sont des issues incompatibles. La probabilité demandée est donc

$$
p_{10}=\binom{50}{10}(0{,}1)^{10}(0{,}9)^{40}
$$

La calculatrice donne environ $0{,}015183334$. L’arrondi à $10^{-3}$ est **$0{,}015$**.

### Q33

> [!INDICATION]
> Utiliser l’espérance de la loi binomiale pour calculer le nombre moyen de succès.

#### Solution

**B.3.** L’espérance d’une loi binomiale de paramètres $n$ et $p$ est le produit $np$. Ici,

$$
\begin{aligned}
\mathbb E(X)&=50\times0{,}1\\
&=5
\end{aligned}
$$

Sur des échantillons de 50 paires, **le nombre moyen de paires présentant le défaut pour $T_1$ est de 5**.

## Bilan

- **Logarithmes.** Déterminer le domaine avant de transformer une équation ou une inéquation. Pour une tangente, utiliser la valeur et la dérivée. Pour une inflexion, étudier le signe de la dérivée seconde.
- **Géométrie.** Après les normes et le produit scalaire, revoir les critères de projection mis en œuvre en Q10 à Q16. Le pied doit appartenir au support et la direction de projection lui être orthogonale.
- **Suites.** Comparer les abscisses puis leurs images en Q23. La monotonie réduit la recherche du seuil en Q24 à la comparaison de deux termes successifs.
- **Probabilités.** Associer « au moins un » à une réunion, « les deux » à une intersection et « sachant » à une probabilité conditionnelle. Pour justifier la loi binomiale, vérifier l’indépendance et la probabilité commune de succès.
