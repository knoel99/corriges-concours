# Bac général Terminale — Mathématiques (spécialité) (mars) — Métropole, Antilles-Guyane sujet 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2f475b539cebff15dddfb0121a44c4f8c5112278#diff-e1ee1f7b4101d388405bdd9cdf0be01133770480f027448577e610bf6b19690f) |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatre exercices obligatoires de cinq points. Le QCM mobilise les probabilités conditionnelles et la loi binomiale. L'exercice 2 relie les variations d'une fonction à ses racines. L'exercice 3 compare le franchissement d'un seuil et les limites de deux suites. L'exercice 4 mène au volume d'un tétraèdre dans un cube.

Commencez par les calculs directs et gardez du temps pour rédiger l'unicité dans l'exercice 2, la récurrence dans l'exercice 3 et l'orthogonalité dans l'exercice 4. Si vous bloquez, lisez une indication et reprenez votre recherche avant de consulter la solution.

## Exercice 1 (5 points)

**Rappel de cours.** Une probabilité conditionnelle se calcule en divisant la probabilité de l'intersection par celle de l'événement qui sert de condition. Dans une loi binomiale, le paramètre $p$ est la probabilité de l'événement compté à chaque essai. Sur la copie, seuls les choix du QCM sont demandés.

### Q1

> [!INDICATION]
> Repérez l'événement placé après « sachant que ». C'est lui qui détermine parmi quelles machines on fait le calcul.

#### Solution

La condition $G$ impose de se restreindre aux machines sous garantie. On divise donc la part des machines à la fois défectueuses et garanties par la part des machines garanties.

$$
p_G(D)=\frac{p(G\cap D)}{p(G)}.
$$

Les pourcentages $0{,}2\,\%$ et $20\,\%$ donnent, en décimal,

$$
p_G(D)=\frac{0{,}002}{0{,}20}.
$$

**Réponse b.** $p_G(D)=0{,}01$.

### Q2

> [!INDICATION]
> Séparez les machines défectueuses en deux groupes selon qu'elles sont sous garantie ou hors garantie.

#### Solution

L'événement $\overline{G}\cap D$ désigne une machine défectueuse hors garantie. Les événements $G\cap D$ et $\overline{G}\cap D$ sont disjoints et leur réunion est $D$. Par addition de leurs probabilités,

$$
p(D)=p(G\cap D)+p(\overline{G}\cap D).
$$

En isolant $p(\overline{G}\cap D)$, on trouve

$$
p(\overline{G}\cap D)=0{,}082-0{,}002.
$$

**Réponse b.** $p(\overline{G}\cap D)=0{,}08$.

### Q3

> [!INDICATION]
> Partez maintenant de la population des machines défectueuses. Quel dénominateur correspond à cette population ?

#### Solution

Parmi les machines défectueuses, on cherche la proportion de celles qui sont garanties. Le dénominateur est donc $p(D)$.

$$
p_D(G)=\frac{p(D\cap G)}{p(D)}.
$$

$$
p_D(G)=\frac{0{,}002}{0{,}082}.
$$

Le quotient vaut environ $0{,}02439$. **Réponse b.** Au millième, on obtient $0{,}024$.

> [!METHODE]
> Pour faire la différence entre $p_G(D)$ et $p_D(G)$, reformulez chacune comme une proportion. Le groupe de référence est celui indiqué en indice.

### Q4

> [!INDICATION]
> Calculez la probabilité de l'événement contraire. Il ne comporte que trois valeurs possibles de $X$.

> [!INDICATION]
> Pour chacune de ces valeurs, utilisez la formule donnant la probabilité d'obtenir exactement $k$ succès dans une loi binomiale.

#### Solution

Avec $p=0{,}082$ et $q=1-p$, on a $q=0{,}918$. L'événement $X>2$ a pour contraire $X\le 2$.

Pour tout entier $k$ entre $0$ et $50$, la loi binomiale donne

$$
p(X=k)=\binom{50}{k}p^kq^{50-k}.
$$

En additionnant les termes correspondant à $0$, $1$ et $2$, on trouve

$$
p(X\le 2)=q^{50}+50pq^{49}+\binom{50}{2}p^2q^{48}.
$$

L'évaluation donne $p(X\le 2)\approx 0{,}211412$. On soustrait cette valeur à $1$. **Réponse b.** $p(X>2)\approx 0{,}789$ au millième.

### Q5

> [!INDICATION]
> Traduisez « toutes les machines fonctionnent correctement » par une valeur de la variable qui compte les machines défectueuses.

> [!INDICATION]
> Utilisez le logarithme pour faire apparaître $n$ en facteur. Examinez le signe du coefficient avant de diviser.

#### Solution

Le lot est entièrement fonctionnel lorsque $X=0$. Par la loi binomiale,

$$
p(X=0)=(1-0{,}082)^n.
$$

On résout donc $0{,}918^n>0{,}4$. Le logarithme est strictement croissant sur $]0\,;+\infty[$, donc cette inégalité équivaut à

$$
n\ln(0{,}918)>\ln(0{,}4).
$$

Le coefficient de $n$ est négatif, puisque $0{,}918$ est inférieur à $1$. En divisant par ce coefficient, on obtient

$$
n<\frac{\ln(0{,}4)}{\ln(0{,}918)}.
$$

Le quotient vaut environ $10{,}7096$. **Réponse c.** Le plus grand entier admissible est $10$.

## Exercice 2 (5 points)

**Rappel de cours.** Sur un intervalle, le signe de la dérivée donne le sens de variation de la fonction. Le théorème des valeurs intermédiaires permet ensuite d'établir l'existence d'une racine lorsque la fonction continue prend deux valeurs de signes opposés. La monotonie stricte permet de prouver l'unicité.

### Q1

> [!INDICATION]
> Étudiez séparément le terme polynomial et le terme logarithmique à l'approche de zéro. Prenez en compte le coefficient devant le logarithme.

#### Solution

À l'approche de zéro par valeurs positives, $x^2$ tend vers zéro et $\ln(x)$ tend vers $-\infty$. Le facteur négatif fait tendre $-8\ln(x)$ vers $+\infty$. Par somme,

$$
\boxed{\lim_{x\to0^+} f(x)=+\infty}.
$$

### Q2

> [!INDICATION]
> Utilisez la forme factorisée de l'énoncé. Commencez par étudier le facteur entre parenthèses.

> [!INDICATION]
> Faites apparaître le quotient classique $\ln(x)/x$ dans $\ln(x)/x^2$.

#### Solution

Par croissance comparée, $\ln(x)/x$ tend vers $0$ en $+\infty$. Or

$$
\frac{\ln(x)}{x^2}=\frac{\ln(x)}{x}\cdot\frac{1}{x}.
$$

Les deux facteurs tendent vers zéro, donc $1-8\ln(x)/x^2$ tend vers $1$. En multipliant par $x^2$, qui tend vers $+\infty$, on obtient

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}.
$$

### Q3

> [!INDICATION]
> Dérivez terme à terme. Placez ensuite les deux termes obtenus sur le même dénominateur.

#### Solution

La dérivée de $x\mapsto x^2$ est $x\mapsto2x$. Sur $]0\,;+\infty[$, la dérivée de $\ln$ est $x\mapsto1/x$. On en déduit

$$
f'(x)=2x-\frac{8}{x}.
$$

La mise au même dénominateur donne $(2x^2-8)/x$. En mettant $2$ en facteur au numérateur, on obtient

$$
\boxed{f'(x)=\frac{2(x^2-4)}{x}}.
$$

### Q4

> [!INDICATION]
> Sur le domaine, quel est le signe du dénominateur de $f'(x)$ ? Factorisez le numérateur pour trouver le point où le signe change.

#### Solution

Pour $x>0$, le facteur $2/x$ est strictement positif. De plus,

$$
x^2-4=(x-2)(x+2).
$$

Le facteur $x+2$ est strictement positif. La dérivée a donc le signe de $x-2$. La fonction décroît strictement jusqu'à $2$, puis croît strictement. On reporte les deux limites et la valeur en $2$.

| $x$ | $0^+$ | $]0\,;2[$ | $2$ | $]2\,;+\infty[$ | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f'(x)$ | | $-$ | $0$ | $+$ | |
| Variations de $f$ | $+\infty$ | $\searrow$ | $4-8\ln(2)$ | $\nearrow$ | $+\infty$ |

**Le minimum vaut $4-8\ln(2)$ et il est atteint en $x=2$.**

### Q5

> [!INDICATION]
> Cherchez une valeur simple à gauche du minimum où le signe de $f$ se calcule immédiatement. Comparez ce signe à celui du minimum.

> [!INDICATION]
> Comparez $\ln(x)$ et $(x-1)/2$ sur $[1\,;2]$ à l'aide de la dérivée de leur différence.

#### Solution

On a $f(1)=1$ et $f(2)=4-8\ln(2)$. Pour connaître le signe de cette dernière valeur, posons $h(x)=\ln(x)-(x-1)/2$ sur $[1\,;2]$. On trouve

$$
h'(x)=\frac{1}{x}-\frac12.
$$

Cette dérivée est strictement positive sur $]1\,;2[$. Comme $h(1)=0$, on a $h(2)>0$. Cela donne $\ln(2)>1/2$ et par conséquent $f(2)<0$.

La fonction $f$, dérivable sur son domaine, est continue sur $[1\,;2]$ et prend deux valeurs de signes opposés. Le théorème des valeurs intermédiaires donne une racine $\alpha$ dans $]1\,;2[$. Par stricte décroissance, **$\alpha$ est l'unique solution sur $]0\,;2]$**.

### Q6

> [!INDICATION]
> Sur la branche décroissante, comparez les images des points situés de part et d'autre de $\alpha$ à $f(\alpha)$. Faites de même sur la branche croissante avec $\beta$.

#### Solution

On a $\alpha<2<\beta$, car le minimum en $2$ est négatif. Sur $]0\,;2]$, la fonction décroît strictement. Ses valeurs dépassent donc $f(\alpha)=0$ avant $\alpha$ et sont strictement inférieures à zéro sur $]\alpha\,;2]$.

Sur $[2\,;+\infty[$, elle croît strictement. Ses valeurs sont inférieures à $f(\beta)=0$ sur $[2\,;\beta[$ et dépassent zéro après $\beta$.

| $x$ | $]0\,;\alpha[$ | $\alpha$ | $]\alpha\,;\beta[$ | $\beta$ | $]\beta\,;+\infty[$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f(x)$ | $+$ | $0$ | $-$ | $0$ | $+$ |

### Q7

> [!INDICATION]
> Ajouter une constante à $f$ déplace sa courbe verticalement. Repérez quel point de la courbe de $g_k$ doit être sur l'axe des abscisses ou au-dessus.

#### Solution

Comme $g_k(x)=f(x)+k$, le minimum est toujours atteint au même point $x=2$. Sa valeur est

$$
g_k(2)=4-8\ln(2)+k.
$$

Toutes les valeurs de $g_k$ sont positives ou nulles exactement lorsque son minimum l'est. Il faut et il suffit que

$$
k\ge 8\ln(2)-4.
$$

La plus petite valeur est **$8\ln(2)-4$**. Pour cette valeur de $k$, le minimum de $g_k$ est nul.

## Exercice 3 (5 points)

## Partie A — Première modélisation

**Rappel de cours.** Pour démontrer une formule par récurrence, vérifiez le rang initial, puis utilisez la relation entre deux termes pour passer d'un rang au suivant. Ici, le rang $1$ correspond au premier mois et les termes sont exprimés en centaines de questions.

### Q1

> [!INDICATION]
> Appliquez la relation de récurrence une première fois à $u_1$, puis une deuxième fois au terme obtenu. Convertissez les résultats en nombres de questions.

#### Solution

Au deuxième mois, on conserve $90\,\%$ des $300$ questions et on ajoute $130$ nouvelles questions. En centaines,

$$
\begin{aligned}
u_2&=0{,}9\times3+1{,}3\\
&=4.
\end{aligned}
$$

On applique la même règle au stock du deuxième mois.

$$
\begin{aligned}
u_3&=0{,}9\times4+1{,}3\\
&=4{,}9.
\end{aligned}
$$

Selon le modèle, la FAQ contient **400 questions le deuxième mois** et **490 questions le troisième mois**.

### Q2

> [!INDICATION]
> Vérifiez la formule au premier mois. Pour l'hérédité, remplacez $u_n$ par l'expression annoncée dans la relation de récurrence.

> [!INDICATION]
> Regroupez les termes constants. Multipliez ensuite la puissance de $0{,}9$ par le facteur devant $u_n$.

#### Solution

Au rang $1$, on calcule

$$
13-\frac{100}{9}\times0{,}9=3.
$$

La formule donne bien le terme initial $u_1$. Supposons-la vraie pour un entier $n\ge1$. La relation de récurrence donne

$$
\begin{aligned}
u_{n+1}&=0{,}9\left(13-\frac{100}{9}\times0{,}9^n\right)+1{,}3\\
&=0{,}9\times13+1{,}3-\frac{100}{9}\times0{,}9^{n+1}\\
&=13-\frac{100}{9}\times0{,}9^{n+1}.
\end{aligned}
$$

On a retrouvé la formule au rang $n+1$. Par récurrence, pour tout entier $n\ge1$,

$$
\boxed{u_n=13-\frac{100}{9}\times0{,}9^n}.
$$

> [!METHODE]
> Pour retrouver une formule de ce type à partir de la récurrence, cherchez la valeur fixe $L$ qui vérifie $L=0{,}9L+1{,}3$. En étudiant l'écart $u_n-L$, vous obtenez une suite géométrique de raison $0{,}9$.

### Q3

> [!INDICATION]
> Soustrayez les expressions de $u_{n+1}$ et de $u_n$. Factorisez la puissance commune.

#### Solution

Les termes constants s'éliminent. Pour tout $n\ge1$,

$$
\begin{aligned}
u_{n+1}-u_n&=\frac{100}{9}\times0{,}9^n-\frac{100}{9}\times0{,}9^{n+1}\\
&=\frac{100}{9}\times0{,}9^n(1-0{,}9).
\end{aligned}
$$

Le produit est strictement positif à chaque rang. **La suite $(u_n)$ est strictement croissante.**

### Q4

> [!INDICATION]
> Au moment de chaque test de la boucle, reliez la valeur de la variable `u` au rang stocké dans `n`. Repérez la condition de sortie.

> [!INDICATION]
> Pour vérifier le rang trouvé, calculez le terme à ce rang et celui au rang précédent. Utilisez le sens de variation de la suite.

#### Solution

Au départ, `n` vaut $1$ et `u` contient $u_1$. À chaque passage dans la boucle, le rang augmente d'une unité et `u` prend la valeur du terme suivant. Au moment du test, `u` contient donc le terme correspondant au rang `n`.

Le test `u <= p` reste vrai tant que $u_n\le p$. La boucle se termine au premier rang tel que $u_n>p$. Pour $p=8{,}5$, les deux termes qui encadrent le seuil sont

$$
u_8=8{,}217031.
$$

$$
u_9=8{,}6953279.
$$

Puisque la suite est croissante, tous les mois jusqu'au huitième donnent une valeur inférieure à $8{,}5$. **La saisie `seuil(8.5)` renvoie $9$.** La FAQ dépasse $850$ questions pour la première fois au neuvième mois.

> [!PIEGE]
> Si un terme vaut exactement le seuil, le test de la boucle est encore vrai. Le rang renvoyé correspond à un dépassement strict.

## Partie B — Une autre modélisation

Pour isoler $n$ dans l'exposant, on utilise le logarithme népérien, strictement croissant sur les réels strictement positifs.

### Q1

> [!INDICATION]
> Calculez $n-1$ pour le premier et le deuxième mois. Faites l'arrondi seulement lorsque vous avez évalué la formule entière.

#### Solution

Pour le premier mois, l'exposant vaut zéro et $\mathrm{e}^0=1$. On trouve $9-6$, soit **$v_1=3{,}00$** au centième. Pour le deuxième mois,

$$
v_2=9-6\mathrm{e}^{-0{,}19}.
$$

La valeur approchée $4{,}038245$ donne **$v_2\approx4{,}04$** au centième. Les valeurs sont en centaines de questions.

### Q2

> [!INDICATION]
> Isolez l'exponentielle dans $v_n>8{,}5$. Prenez ensuite le logarithme des deux membres.

> [!INDICATION]
> Suivez le sens de l'inégalité lors de la division par le coefficient de $n-1$. Cherchez le premier entier conforme à la borne obtenue.

#### Solution

La condition $v_n>8{,}5$ s'écrit

$$
9-6\mathrm{e}^{-0{,}19(n-1)}>8{,}5.
$$

En déplaçant le terme exponentiel à droite, puis en divisant par $6$, on obtient la condition équivalente

$$
\mathrm{e}^{-0{,}19(n-1)}<\frac{1}{12}.
$$

Le logarithme préserve l'ordre et $\ln(1/12)=-\ln(12)$. On en déduit

$$
-0{,}19(n-1)<-\ln(12).
$$

La division par $-0{,}19$ renverse l'inégalité.

$$
n-1>\frac{\ln(12)}{0{,}19}.
$$

Comme la borne vaut environ $13{,}078$, le premier entier possible pour $n-1$ est $14$. **La plus petite valeur est $n=15$.**

On peut vérifier l'encadrement du seuil avec $v_{14}\approx8{,}4925$ et $v_{15}\approx8{,}5803$.

## Partie C — Comparaison des deux modèles

On utilise les rangs de franchissement pour dater la modification du site, puis les limites pour comparer les niveaux à long terme.

### Q1

> [!INDICATION]
> Exprimez $850$ questions dans l'unité des suites. Comparez les rangs déjà obtenus dans les deux modèles.

#### Solution

Le seuil de $850$ questions vaut $8{,}5$ centaines. Le premier modèle le dépasse au mois $9$ et le second au mois $15$. **La première modélisation conduit à modifier le site le plus tôt, au neuvième mois.**

### Q2

> [!INDICATION]
> Dans chaque modèle, déterminez le terme qui disparaît quand le rang devient très grand. Comparez les valeurs restantes après conversion en nombres de questions.

#### Solution

Dans le premier modèle, la raison $0{,}9$ appartient à $]0\,;1[$, donc $0{,}9^n$ tend vers zéro. La formule explicite donne

$$
\lim_{n\to+\infty}u_n=13.
$$

Dans le second modèle, l'exposant $-0{,}19(n-1)$ tend vers $-\infty$. L'exponentielle tend donc vers zéro, ce qui donne

$$
\lim_{n\to+\infty}v_n=9.
$$

En nombres de questions, les limites sont $1\,300$ pour le premier modèle et $900$ pour le second. **Le premier modèle prévoit le plus grand nombre de questions à long terme.**

## Exercice 4 (5 points)

**Rappel de cours.** Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées correspondantes. Un vecteur non nul orthogonal à deux vecteurs non colinéaires d'un plan est normal à ce plan.

### Q1

> [!INDICATION]
> Pour chaque sommet, comptez les déplacements unitaires depuis l'origine suivant les directions $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$.

#### Solution

Le déplacement de $A$ à $E$ est le troisième vecteur du repère. Dans la face $ABCD$,

$$
\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}.
$$

On arrive ensuite en $G$ en ajoutant le déplacement $\overrightarrow{CG}$, égal à $\overrightarrow{AE}$.

$$
\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}.
$$

On lit les coefficients des trois vecteurs de base. Les coordonnées sont **$E(0\,;0\,;1)$**, **$C(1\,;1\,;0)$** et **$G(1\,;1\,;1)$**.

### Q2

> [!INDICATION]
> Choisissez le point $E$ comme point de départ et calculez les coordonnées du vecteur qui mène de $E$ à $C$.

#### Solution

On soustrait les coordonnées de $E$ à celles de $C$. Le vecteur obtenu est $\overrightarrow{EC}(1\,;1\,;-1)$. Un point $M(x\,;y\,;z)$ appartient à la droite si, pour un paramètre réel $t$,

$$
\overrightarrow{EM}=t\overrightarrow{EC}.
$$

En ajoutant à chaque coordonnée de $E$ le déplacement correspondant, on obtient pour $t\in\mathbb R$

$$
\boxed{\begin{cases}
x=t\\
y=t\\
z=1-t
\end{cases}}.
$$

### Q3

> [!INDICATION]
> Choisissez deux vecteurs non colinéaires portés par le plan. Calculez leurs produits scalaires avec un vecteur directeur de $(EC)$.

#### Solution

On a $B(1\,;0\,;0)$ et $D(0\,;1\,;0)$. Les vecteurs $\overrightarrow{BD}(-1\,;1\,;0)$ et $\overrightarrow{BG}(0\,;1\,;1)$ sont non colinéaires puisque seul le second a une troisième coordonnée non nulle. Dans le repère orthonormé,

$$
\overrightarrow{EC}\cdot\overrightarrow{BD}=1\times(-1)+1\times1+(-1)\times0.
$$

$$
\overrightarrow{EC}\cdot\overrightarrow{BG}=1\times0+1\times1+(-1)\times1.
$$

Les deux produits scalaires sont nuls. Le vecteur $\overrightarrow{EC}$ est donc normal au plan. **La droite $(EC)$ est orthogonale au plan $(GBD)$.**

### Q4a

> [!INDICATION]
> Reprenez le vecteur normal trouvé à la question précédente. Utilisez un point connu du plan pour déterminer le terme constant.

#### Solution

Si un plan admet pour vecteur normal un vecteur de coordonnées $(a\,;b\,;c)$, il possède une équation $ax+by+cz+d=0$. Ici, $\overrightarrow{EC}(1\,;1\,;-1)$ est un vecteur normal. L'équation est donc de la forme

$$
x+y-z+d=0.
$$

En remplaçant par les coordonnées de $B$, on trouve $1+d=0$, donc $d=-1$. Il vient

$$
\boxed{x+y-z-1=0}.
$$

### Q4b

> [!INDICATION]
> Exprimez les trois coordonnées de $I$ à l'aide du paramètre de la droite. Imposez ensuite l'appartenance de ce point au plan.

#### Solution

Comme $I\in(EC)$, il a des coordonnées de la forme $(t\,;t\,;1-t)$. Il appartient également à $(GBD)$, d'où

$$
t+t-(1-t)-1=0.
$$

Après réduction, on obtient

$$
3t-2=0.
$$

L'unique paramètre possible est $t=2/3$. En particulier, la troisième coordonnée est $1-2/3$, soit $1/3$. Ainsi, **$I\left(\frac23\,;\frac23\,;\frac13\right)$**.

### Q4c

> [!INDICATION]
> Quelle propriété de $(EC)$ permet d'identifier $I$ comme le point du plan le plus proche de $E$ ? Utilisez ensuite le paramètre de $I$ pour calculer la longueur $EI$.

#### Solution

La droite passant par $E$ et orthogonale au plan $(GBD)$ rencontre ce plan en $I$. C'est le projeté orthogonal de $E$.

Si $M$ est un autre point du plan, le triangle $EIM$ est rectangle en $I$. Pythagore donne $EM>EI$. La distance au plan vaut donc $EI$.

La valeur $t=2/3$ dans la représentation paramétrique donne

$$
\overrightarrow{EI}=\frac23\,\overrightarrow{EC}.
$$

Dans le repère orthonormé, la norme de $\overrightarrow{EC}$ vaut $\sqrt{1^2+1^2+(-1)^2}$, soit $\sqrt{3}$. En multipliant par $2/3$, on trouve

$$
\boxed{EI=\frac{2\sqrt{3}}{3}}.
$$

### Q5a

> [!INDICATION]
> Pour chacun des trois côtés du triangle, repérez la face carrée du cube à laquelle il appartient.

#### Solution

$[BD]$ est une diagonale de la face $ABCD$. Les segments $[BG]$ et $[DG]$ sont des diagonales des faces $BCGF$ et $DCGH$ respectivement.

Une diagonale est l'hypoténuse d'un triangle rectangle formé avec deux côtés du carré. Par Pythagore, chaque diagonale mesure $\sqrt{1^2+1^2}$, soit $\sqrt2$. **Le triangle $BDG$ est équilatéral.**

### Q5b

> [!INDICATION]
> Prenez $[BD]$ pour base. Dans le triangle équilatéral, quel rôle joue le segment joignant $G$ au milieu $J$ de $[BD]$ ?

> [!INDICATION]
> Appliquez Pythagore dans le triangle $BGJ$ pour calculer la hauteur.

#### Solution

Comme $GB=GD$, le point $G$ appartient à la médiatrice de $[BD]$ dans le plan du triangle. Cette droite passe par $J$ et est perpendiculaire à $(BD)$.

Dans le triangle $BGJ$ rectangle en $J$, on a

$$
GJ^2=GB^2-BJ^2.
$$

Avec $GB=\sqrt2$ et $BJ=\sqrt2/2$, on obtient

$$
GJ^2=2-\frac12.
$$

Comme $GJ$ est une longueur, on prend la racine positive, d'où $GJ=\sqrt6/2$. L'aire du triangle est

$$
\mathcal A_{BDG}=\frac{BD\cdot GJ}{2}.
$$

En reportant les deux longueurs dans cette expression, on obtient

$$
\boxed{\mathcal A_{BDG}=\frac{\sqrt3}{2}}.
$$

### Q6

> [!INDICATION]
> Choisissez la face dont l'aire est déjà calculée. La hauteur correspondante est la distance perpendiculaire du sommet opposé au plan de cette face.

#### Solution

La base est le triangle $BDG$ et le sommet opposé est $E$. La hauteur associée est donc $EI$, calculée à la question 4c. La formule du volume donne

$$
V=\frac13\,\mathcal A_{BDG}\,EI.
$$

$$
V=\frac13\times\frac{\sqrt3}{2}\times\frac{2\sqrt3}{3}.
$$

Le produit de l'aire par la hauteur vaut $1$. Ainsi,

$$
\boxed{V=\frac13}.
$$

## Bilan

- **Probabilités.** Repérez l'événement qui sert de condition et justifiez le dénominateur. Pour calculer la probabilité d'obtenir strictement plus de deux succès, retranchez de $1$ la probabilité d'en obtenir zéro, un ou deux.
- **Fonctions.** Utilisez le tableau de variations pour articuler trois raisonnements différents. Si une fonction est continue sur un intervalle et y prend deux valeurs de signes opposés, elle s'annule entre les deux abscisses correspondantes. La monotonie stricte assure l'unicité de cette racine et les variations permettent de retrouver le signe de la fonction de part et d'autre.
- **Suites.** Contrôlez le rang initial et l'unité. Un seuil strict se vérifie en examinant deux termes consécutifs, dès lors que le sens de variation est établi. Les limites indiquent les niveaux des deux modèles à long terme.
- **Géométrie.** Identifiez un vecteur normal, puis déterminez l'intersection de la perpendiculaire avec le plan. La distance ainsi obtenue sert de hauteur dans le calcul du volume.
