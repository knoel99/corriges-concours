# Bac général Terminale — Mathématiques (spécialité) — Métropole, 10 septembre 2025, jour 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bd095bcb11cddb0268bd1f7d84559a6cb965302e#diff-297a7354784bfd88cabfe35a14b58d82dc66002b2dd12e91c53756ab88e85abd) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont obligatoires et l’usage de la calculatrice est autorisé dans les conditions précisées en première page.

- **Exercice 1 (6 points).** Le premier modèle d’El Niño mobilise le schéma de Bernoulli et l’espérance. Le second relie un arbre pondéré à une suite dont on étudie la monotonie, la convergence et la limite. Les deux parties sont indépendantes.
- **Exercice 2 (5 points).** Cinq affirmations indépendantes portent sur le dénombrement, les tangentes, les primitives, les équations différentielles et la convexité. Chaque réponse demande une justification.
- **Exercice 3 (4 points).** On étudie un trinôme sous un logarithme pour maximiser l’aire d’un rectangle. Une boucle Python exploite ensuite une portion décroissante de la fonction aire.
- **Exercice 4 (5 points).** On construit des plans médiateurs et on vérifie leurs intersections pour trouver un point équidistant de quatre points.

Les premières questions de probabilités, le dénombrement de l’exercice 2 et les coordonnées des projetés de l’exercice 3 fournissent des points d’entrée rapides. Prévoyez une marge pour les preuves par récurrence et les calculs de plans. Lors de la relecture, vérifiez en particulier les justifications des cinq affirmations et l’interprétation des probabilités. Pour travailler avec ce corrigé, essayez une question, ouvrez une indication en cas de blocage, puis reprenez le calcul avant de lire la solution.

## Exercice 1 · Partie A — Premier modèle

**Rappel de cours.** Une loi binomiale modélise le nombre de succès de $n$ épreuves de Bernoulli indépendantes et de même probabilité de succès $p$. Le choix de $j$ positions parmi $n$ intervient dans la probabilité de compter exactement $j$ succès.

### Q1

> [!INDICATION]
> Identifiez une épreuve élémentaire et son succès. Vérifiez les hypothèses qui permettent de répéter l’épreuve selon un schéma de Bernoulli.

#### Solution

L’épreuve élémentaire consiste à observer une année. Elle a deux issues et le succès est l’événement « El Niño est dominant ». La probabilité du succès vaut $0{,}4$ à chaque épreuve. Les dix années sont indépendantes d’après le modèle. Comme $X$ dénombre les succès obtenus lors de ces dix épreuves,

$$
\boxed{X\sim\mathcal{B}(10\,;0{,}4)}
$$

### Q2

> [!INDICATION]
> **a.** Fixez deux années de succès. Combien d’échecs impose ce choix et combien de choix des années de succès existe-t-il ?

> [!INDICATION]
> **b.** Énumérez les valeurs entières compatibles avec « au plus deux années » et utilisez des événements disjoints.

#### Solution

**a.** Pour deux années de dominance fixées, on multiplie deux facteurs $0{,}4$ et huit facteurs $0{,}6$. Toutes les positions possibles des deux succès ont la même probabilité.

$$
P(X=2)=\binom{10}{2}(0{,}4)^2(0{,}6)^8
$$

$$
\boxed{P(X=2)=0{,}120932352}
$$

**b.** L’événement $\{X\leq 2\}$ réunit trois cas disjoints, selon que l’on observe zéro, une ou deux années de dominance. Les deux premières probabilités se calculent de la même façon.

$$
P(X=0)=(0{,}6)^{10}
$$

$$
P(X=1)=10\times 0{,}4\times(0{,}6)^9
$$

$$
P(X\leq 2)=P(X=0)+P(X=1)+P(X=2)
$$

$$
\boxed{P(X\leq 2)=0{,}1672897536}
$$

La probabilité d’observer au plus deux années de dominance sur dix est d’environ **16,7 %**.

### Q3

> [!INDICATION]
> Retrouvez la formule de l’espérance d’une loi binomiale à partir de ses deux paramètres, puis exprimez le résultat en nombre d’années.

#### Solution

Pour une variable binomiale de paramètres $n$ et $p$, l’espérance vaut $np$. Ici, le produit $10\times 0{,}4$ donne

$$
\boxed{E(X)=4}
$$

**Sur des périodes de dix ans régies par ce modèle, on compte en moyenne quatre années où El Niño est dominant.** L’espérance est une moyenne théorique des nombres d’années obtenus.

## Exercice 1 · Partie B — Second modèle

L’état d’une année détermine les probabilités de transition vers l’année suivante. **Rappel de cours.** Dans un arbre pondéré, on multiplie les poids le long d’un chemin. On additionne les probabilités des chemins disjoints qui réalisent le même événement.

### Q1

> [!INDICATION]
> Placez l’état de l’année $2023+n$ au premier niveau. Pour compléter les branches issues de chaque nœud, utilisez l’événement complémentaire.

#### Solution

Le premier niveau contient $E_n$ et $\overline{E_n}$. Les transitions du second niveau sont données par le modèle ou calculées par complément à $1$. On obtient l’arbre suivant, décrit par ses branches.

$$
\left\{
\begin{array}{rl}
\xrightarrow{p_n} E_n &
\left\{\begin{array}{l}
\xrightarrow{0{,}5} E_{n+1}\\
\xrightarrow{0{,}5} \overline{E_{n+1}}
\end{array}\right.\\[6pt]
\xrightarrow{1-p_n} \overline{E_n} &
\left\{\begin{array}{l}
\xrightarrow{0{,}3} E_{n+1}\\
\xrightarrow{0{,}7} \overline{E_{n+1}}
\end{array}\right.
\end{array}
\right.
$$

Chaque paire de branches issues d’un même nœud a une somme des poids égale à $1$.

### Q2

> [!INDICATION]
> En 2023, quel état est certain ? Suivez la branche qui en part et mène à la dominance en 2024.

#### Solution

L’événement $\overline{E_0}$ est certain, puisque $p_0=0$. En 2024, la dominance a donc la probabilité donnée par la transition $\overline{E_0}$ vers $E_1$. On obtient **$p_1=0{,}3$**.

### Q3

> [!INDICATION]
> Repérez toutes les branches terminales qui aboutissent à $E_{n+1}$.

> [!INDICATION]
> Écrivez la probabilité de chaque chemin à l’aide de son premier poids et de sa probabilité de transition. Additionnez les deux probabilités obtenues.

#### Solution

Les chemins passant par $E_n$ ou par $\overline{E_n}$ forment une partition des réalisations de $E_{n+1}$. Les probabilités correspondantes sont

$$
P(E_n\cap E_{n+1})=0{,}5p_n
$$

$$
P(\overline{E_n}\cap E_{n+1})=0{,}3(1-p_n)
$$

Lorsque l’état de départ a une probabilité nulle, le chemin correspondant a lui aussi une probabilité nulle. Cela couvre en particulier la branche de poids $p_0$. Par la formule des probabilités totales,

$$
p_{n+1}=0{,}5p_n+0{,}3(1-p_n)
$$

En regroupant les termes en $p_n$, il vient

$$
\boxed{p_{n+1}=0{,}2p_n+0{,}3}
$$

### Q4

> [!INDICATION]
> **a.** À partir de $p_0$, calculez plusieurs termes successifs. Observez le sens des écarts et la valeur autour de laquelle les termes semblent se stabiliser.

> [!INDICATION]
> **b.** Appliquez la relation de récurrence à une valeur de $p_n$ inférieure à la borne proposée. Le signe de $0{,}2$ indique le sens de l’inégalité obtenue.

> [!INDICATION]
> **c. et d.** Étudiez le signe de $p_{n+1}-p_n$ à l’aide de la borne, puis cherchez le théorème de convergence qui combine monotonie et majoration.

#### Solution

**a.** La relation de récurrence donne le tableau suivant.

$$
\begin{array}{c|cccccc}
n & 0 & 1 & 2 & 3 & 4 & 5\\
\hline
p_n & 0 & 0{,}3 & 0{,}36 & 0{,}372 & 0{,}3744 & 0{,}37488
\end{array}
$$

Les termes augmentent et semblent se rapprocher de $0{,}375$. On conjecture que **$(p_n)$ est strictement croissante et converge vers $0{,}375$**.

**b.** On démontre l’inégalité stricte, qui servira à justifier la croissance stricte. Pour l’initialisation, $p_0=0$ et donc $p_0<\frac38$. Pour l’hérédité, supposons que $p_n<\frac38$ à un rang $n$. La multiplication par $0{,}2$ conserve l’inégalité stricte, puis l’addition de $0{,}3$ donne

$$
p_{n+1}<0{,}2\times\frac38+0{,}3
$$

$$
0{,}2\times\frac38+0{,}3=\frac38
$$

La propriété est donc vraie au rang suivant. Par récurrence, $p_n<\frac38$ à tout rang, ce qui donne **$p_n\leq \frac38$**.

**c.** On soustrait $p_n$ de la relation de récurrence.

$$
p_{n+1}-p_n=0{,}3-0{,}8p_n
$$

On met $0{,}8$ en facteur pour faire apparaître la borne.

$$
p_{n+1}-p_n=0{,}8\left(\frac38-p_n\right)
$$

La parenthèse est strictement positive par b. **La suite $(p_n)$ est strictement croissante.**

**d.** Toute suite croissante et majorée converge. La croissance est établie en c et $\frac38$ majore tous les termes d’après b. **La suite $(p_n)$ converge.**

### Q5

> [!INDICATION]
> **a.** Écrivez $u_{n+1}$ en fonction de $p_n$ et cherchez à faire apparaître l’expression de $u_n$. Calculez ensuite le terme de rang zéro.

> [!INDICATION]
> **b.** Utilisez le terme général d’une suite géométrique de premier terme d’indice zéro, puis revenez à $p_n$.

> [!INDICATION]
> **c. et d.** Examinez la limite d’une puissance dont la base est comprise entre $0$ et $1$. Identifiez ensuite l’événement et l’année auxquels se rapporte $p_n$.

#### Solution

**a.** La définition de $u_{n+1}$ et la relation obtenue en Q3 donnent

$$
u_{n+1}=0{,}2p_n+0{,}3-\frac38
$$

Comme le terme constant vaut $-0{,}2\times\frac38$, on reconnaît

$$
u_{n+1}=0{,}2\left(p_n-\frac38\right)
$$

$$
\boxed{u_{n+1}=0{,}2u_n}
$$

La suite est **géométrique de raison $0{,}2$**. Puisque $p_0=0$, son premier terme est **$u_0=-\frac38$**.

**b.** Pour une suite géométrique de raison $q$ et de premier terme $u_0$, le terme de rang $n$ est $u_0q^n$. On obtient

$$
u_n=-\frac38(0{,}2)^n
$$

La définition de $u_n$ donne $p_n=u_n+\frac38$. Après factorisation,

$$
\boxed{p_n=\frac38\bigl(1-(0{,}2)^n\bigr)}
$$

**c.** Comme $0<0{,}2<1$, la puissance $(0{,}2)^n$ tend vers $0$. Par les opérations sur les limites,

$$
\boxed{\lim_{n\to+\infty}p_n=\frac38}
$$

**d.** Le rang $n$ désigne l’année $2023+n$. Pour une année de plus en plus éloignée de 2023, la probabilité de dominance prévue par le modèle se rapproche de **37,5 %**.

> [!METHODE]
> Dans une récurrence de la forme $v_{n+1}=av_n+b$ avec $a\ne 1$, cherchez une valeur $L$ telle que $aL+b=L$. En étudiant l’écart à $L$, on transforme la récurrence affine en récurrence géométrique.

## Exercice 2

Chaque affirmation se justifie séparément. Pour réfuter une identité annoncée sur tout un domaine, il suffit de trouver une valeur du domaine où les deux expressions diffèrent.

### Q1

> [!INDICATION]
> Décomposez le choix d’un groupe en deux choix de paires. Demandez-vous si l’ordre à l’intérieur d’une paire modifie le groupe.

#### Solution

Le choix des deux filles donne $\binom{14}{2}$ possibilités et, pour chacun de ces choix, le choix des deux garçons en donne $\binom{10}{2}$. Un groupe fournit en retour une seule paire de chaque catégorie. Le principe multiplicatif donne donc

$$
\binom{14}{2}\binom{10}{2}=91\times 45
$$

$$
\boxed{\binom{14}{2}\binom{10}{2}=4\,095}
$$

**L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Pour établir une équation de tangente, calculez l’ordonnée du point de contact et la dérivée au même point. Pensez à la dérivée d’une fonction composée.

#### Solution

La tangente au point d’abscisse $a$ a pour équation

$$
y=f(a)+f'(a)(x-a)
$$

La dérivée de $\sin(u(x))$ est $u'(x)\cos(u(x))$. Le facteur $2$ de la dérivée de $2x+\pi$ donne

$$
f'(x)=6\cos(2x+\pi)
$$

En $a=\frac\pi2$, l’argument vaut $2\pi$. Comme le sinus de cet angle vaut $0$ et son cosinus vaut $1$, on trouve $f(a)=0$ et $f'(a)=6$. En appliquant la formule de la tangente,

$$
y=6\left(x-\frac{\pi}{2}\right)
$$

$$
\boxed{y=6x-3\pi}
$$

**L’affirmation 2 est juste.**

### Q3

> [!INDICATION]
> Dérivez $F$ avec la règle du produit. Testez l’égalité attendue en un point où le logarithme se calcule facilement.

#### Solution

La dérivée de $uv$ est $u'v+uv'$. Pour $u(x)=2x+1$ et $v(x)=\ln(x)$, on obtient, pour tout $x>0$,

$$
F'(x)=2\ln(x)+\frac{2x+1}{x}
$$

Si $F$ était une primitive de $f$, l’égalité $F'(x)=f(x)$ serait vraie en particulier en $1$. Puisque $\ln(1)=0$, on trouve $F'(1)=3$, alors que $f(1)=2$. **L’affirmation 3 est fausse.**

### Q4

> [!INDICATION]
> Vérifiez la valeur initiale et substituez la fonction proposée dans l’équation différentielle.

> [!INDICATION]
> Une fois la dérivée calculée, regroupez les deux termes exponentiels du membre de gauche et comparez l’expression obtenue au second membre.

#### Solution

La valeur initiale est vérifiée, puisque $g(0)=65$. La dérivée de $g$ est

$$
g'(t)=2{,}7e^{0{,}06t}
$$

On calcule le membre de gauche de l’équation.

$$
g'(t)+0{,}06g(t)=5{,}4e^{0{,}06t}+1{,}2
$$

L’exponentielle étant strictement positive, le membre de gauche est strictement supérieur à $1{,}2$ pour tout $t$. La fonction proposée échoue donc au test de l’équation. **L’affirmation 4 est fausse.**

> [!METHODE]
> Pour retrouver la forme des solutions, écrivez $y'=1{,}2-0{,}06y$. Le coefficient de $y$ multiplie $t$ dans l’exposant. Les solutions de l’équation homogène associée sont donc de la forme $t\mapsto Ce^{-0{,}06t}$, avec $C\in\mathbb R$.

### Q5

> [!INDICATION]
> Pour établir la convexité, cherchez le signe de la dérivée seconde. Isolez $y'$ et exploitez l’hypothèse de positivité de $y$.

#### Solution

L’équation différentielle donne

$$
y'(x)=y(x)+3e^{0{,}4x}
$$

Le membre de droite est dérivable, donc $y'$ est dérivable. En dérivant l’égalité, on trouve

$$
y''(x)=y'(x)+1{,}2e^{0{,}4x}
$$

On remplace alors $y'$ par l’expression fournie par l’équation.

$$
y''(x)=y(x)+4{,}2e^{0{,}4x}
$$

L’hypothèse sur $y$ et la positivité de l’exponentielle donnent $y''(x)>0$ pour tout réel $x$. Une fonction deux fois dérivable dont la dérivée seconde est positive ou nulle est convexe. **L’affirmation 5 est juste sous l’hypothèse de l’énoncé.**

Il reste une difficulté dans l’énoncé. **Aucune solution de $(E_2)$ n’est positive sur tout $\mathbb R$.** Pour le vérifier, partons d’une solution quelconque et posons $v(x)=y(x)+5e^{0{,}4x}$. En dérivant et en utilisant $(E_2)$, on obtient

$$
\begin{aligned}
v'(x)&=y'(x)+2e^{0{,}4x}\\
     &=y(x)+5e^{0{,}4x}\\
     &=v(x).
\end{aligned}
$$

Les solutions de $v'=v$ sont les fonctions $x\mapsto Ce^x$, où $C$ est une constante réelle. En revenant à $y$ et en divisant par l’exponentielle strictement positive, on trouve

$$
\frac{y(x)}{e^{0{,}4x}}=Ce^{0{,}6x}-5
$$

Le quotient tend vers $-5$ quand $x$ tend vers $-\infty$. Toute solution prend donc des valeurs strictement négatives. L’implication démontrée est vraie, mais aucune fonction ne satisfait toutes ses hypothèses.

Sans l’hypothèse de positivité, la convexité n’est plus garantie. Pour $C=0$, la solution $y(x)=-5e^{0{,}4x}$ a pour dérivée seconde $-0{,}8e^{0{,}4x}<0$.

## Exercice 3 · Partie A

**Rappel de cours.** Le logarithme népérien est défini et strictement croissant sur $]0\,;+\infty[$. Son signe se lit en comparant son argument à $1$.

### Q1

> [!INDICATION]
> Cherchez les racines du trinôme, puis étudiez le signe des deux facteurs de part et d’autre de ces racines.

#### Solution

La factorisation du trinôme donne

$$
-x^2+7x+8=(8-x)(x+1)
$$

Entre $-1$ et $8$, les deux facteurs sont positifs. À gauche de $-1$, seul $x+1$ est négatif, et à droite de $8$, seul $8-x$ est négatif. Le produit s’annule aux deux bornes. L’inégalité large les inclut, donc **l’ensemble des solutions est $[-1\,;8]$**.

### Q2

> [!INDICATION]
> L’argument du logarithme diffère du trinôme de Q1 d’une constante. Quelle comparaison en déduisez-vous pour cet argument sur l’intervalle demandé ?

#### Solution

Tout $x$ de $]0\,;8]$ appartient à l’intervalle $[-1\,;8]$. En ajoutant $1$ à l’inégalité de Q1, on obtient

$$
-x^2+7x+9\geq 1
$$

L’argument est dans le domaine de définition du logarithme. Comme $\ln(1)=0$ et que le logarithme est croissant,

$$
\ln(-x^2+7x+9)\geq 0
$$

Le facteur $10/x$ est positif sur $]0\,;8]$. **On a donc $f(x)\geq 0$ sur tout l’intervalle.**

### Q3

> [!INDICATION]
> Interprétez $f(x)$ comme l’ordonnée d’un point de la courbe. Repérez aussi où l’argument du logarithme atteint exactement $1$ sur le domaine.

#### Solution

Tous les points de la courbe ont une ordonnée positive ou nulle. Pour $0<x<8$, les deux facteurs de Q1 sont strictement positifs, donc $f(x)>0$. En $8$, le trinôme sous le logarithme vaut $1$, ce qui donne $f(8)=0$. **La courbe est au-dessus de l’axe des abscisses et atteint cet axe en $(8\,;0)$.**

## Exercice 3 · Partie B

L’aire se calcule dans le repère orthonormé à partir des longueurs des côtés portés par les axes. La simplification de son expression permet de ramener la recherche du maximum à l’étude d’un trinôme.

### Q1

> [!INDICATION]
> Le projeté sur l’axe des abscisses est à la verticale de $M$. Quelle coordonnée conserve-t-il ? Faites de même pour l’autre axe.

#### Solution

Le point $M$ a pour coordonnées $(x\,;f(x))$. Pour $x<8$, le segment $MN$ est vertical. Comme $N$ est sur l’axe des abscisses, on obtient **$N(x\,;0)$**.

Le segment $MP$ est horizontal et $P$ est sur l’axe des ordonnées, donc **$P(0\,;f(x))$**. En $x=8$, ces coordonnées conviennent encore puisque $M=N$ et $P=O$.

### Q2

> [!INDICATION]
> Exprimez les deux longueurs adjacentes au sommet $O$. Utilisez le signe de $f$ établi dans la partie A et simplifiez le produit.

#### Solution

La longueur $ON$ vaut $x$, car $x>0$. La longueur $OP$ vaut $f(x)$, car $f(x)\geq 0$. Comme le repère est orthonormé, l’aire en unités d’aire vérifie

$$
A(x)=x f(x)
$$

En remplaçant $f(x)$ par sa définition, le facteur $x$ simplifie le dénominateur.

$$
\boxed{A(x)=10\ln(-x^2+7x+9)}
$$

Au point d’abscisse $8$, la hauteur est nulle. Cette formule donne alors une aire nulle.

### Q3

> [!INDICATION]
> Utilisez la croissance du logarithme pour repérer l’expression dont il suffit de trouver le maximum.

> [!INDICATION]
> Mettez le trinôme sous forme canonique, puis calculez l’ordonnée de $M$ à l’abscisse qui annule le carré.

#### Solution

Comme le logarithme est strictement croissant, l’aire $A(x)$ et le trinôme $-x^2+7x+9$ atteignent leur maximum aux mêmes abscisses. On reconnaît le carré centré en $\frac72$.

$$
x^2-7x=\left(x-\frac72\right)^2-\frac{49}{4}
$$

$$
-x^2+7x+9=\frac{85}{4}-\left(x-\frac72\right)^2
$$

Le carré est toujours positif ou nul. Il s’annule uniquement pour $x=\frac72$, valeur qui appartient au domaine. L’aire maximale vaut $10\ln\left(\frac{85}{4}\right)$. L’ordonnée du point $M$ est la valeur de $f$ à cette abscisse.

$$
f\left(\frac72\right)=\frac{20}{7}\ln\left(\frac{85}{4}\right)
$$

**La position cherchée est $M\left(\frac72\,;\frac{20}{7}\ln\left(\frac{85}{4}\right)\right)$.**

## Exercice 3 · Partie C

**Rappel de cours.** Une boucle `while` évalue sa condition avant chaque itération, y compris avant la première. À sa sortie, la valeur de la variable correspond au premier terme de la recherche qui rend cette condition fausse.

### Q1

> [!INDICATION]
> Traduisez la condition qui impose d’essayer le dixième suivant. Une fois cette condition devenue fausse, identifiez la variable qui contient l’abscisse cherchée.

#### Solution

L’objectif est d’atteindre pour la première fois une valeur telle que $A(x)\leq k$. Tant que $A(x)>k$, il faut avancer de $0{,}1$. Le programme complété aux lignes 8 et 10 est le suivant.

```python
from math import *

def A(x):
    return 10*log(-1 * x**2 + 7*x + 9)

def pluspetitevaleur(k):
    x = 3.5
    while A(x) > k:
        x = x + 0.1
    return x
```

Sur la grille exacte des dixièmes de $3{,}5$ à $8$, la recherche aboutit puisque $A(8)=0$ et que $k$ est strictement positif. Le seuil est testé dès l’abscisse initiale.

En Python, l’addition répétée de `0.1` peut décaler le test. Par exemple, après 45 pas, `x` vaut environ `7.999999999999986`. L’aire calculée dépasse encore $10^{-14}$. Pour ce seuil, la boucle effectue un pas de trop et sort de l’intervalle. Pour tester et renvoyer le dixième prévu, on peut écrire `while A(round(x, 1)) > k:` à la ligne 8 et `return round(x, 1)` à la ligne 10.

### Q2

> [!INDICATION]
> Déduisez les variations de $A$ à droite de son maximum. Cherchez deux dixièmes consécutifs qui encadrent le franchissement du seuil.

#### Solution

Sur $[3{,}5\,;8]$, la quantité $x-\frac72$ est positive ou nulle et croît strictement. Son carré croît donc strictement sur cet intervalle, si bien que le trinôme de la partie B décroît strictement. Le logarithme conserve ce sens de variation.

$$
A(4{,}5)=10\ln(20{,}25)
$$

$$
A(4{,}5)\approx 30{,}0815
$$

$$
A(4{,}6)=10\ln(20{,}04)
$$

$$
A(4{,}6)\approx 29{,}9773
$$

À $4{,}5$ et aux dixièmes précédents, l’aire dépasse $30$. À $4{,}6$, elle vérifie le seuil. **`pluspetitevaleur(30)` renvoie donc $4{,}6$ au dixième.** En Python, les additions successives de `0.1` peuvent afficher `4.599999999999998`, qui s’arrondit à cette valeur.

### Q3

> [!INDICATION]
> Comparez le seuil au maximum de l’aire. Vérifiez ensuite si la condition de la boucle est satisfaite par l’abscisse initiale.

#### Solution

Le maximum est atteint à l’abscisse initiale $3{,}5$. On a

$$
A(3{,}5)=10\ln\left(\frac{85}{4}\right)
$$

$$
A(3{,}5)\approx 30{,}5636
$$

Ainsi, $A(3{,}5)$ est déjà inférieure à $35$. Le test de la boucle est faux dès la première évaluation et le programme passe directement au retour. **`pluspetitevaleur(35)` renvoie $3{,}5$ sans itération.** Puisque toutes les aires sont inférieures à $35$, la plus petite abscisse admissible est bien la borne gauche.

## Exercice 4

Les plans médiateurs servent à imposer des égalités de distances. **Rappel de cours.** Un plan passant par $I(x_I\,;y_I\,;z_I)$ et de vecteur normal $(a\,;b\,;c)$ a pour équation

$$
a(x-x_I)+b(y-y_I)+c(z-z_I)=0
$$

### Q1

> [!INDICATION]
> **a.** Formez deux vecteurs de même origine à partir de $A$, $B$ et $C$ et testez leur colinéarité.

> [!INDICATION]
> **b.** Une fois le plan $(ABC)$ déterminé, testez les coordonnées de $D$ dans l’équation fournie.

#### Solution

**a.** Les coordonnées d’un vecteur se calculent en soustrayant les coordonnées de son origine de celles de son extrémité.

$$
\overrightarrow{AB}=\begin{pmatrix}-5\\2\\-5\end{pmatrix}
$$

$$
\overrightarrow{AC}=\begin{pmatrix}-4\\5\\2\end{pmatrix}
$$

Pour tout multiple de $\overrightarrow{AB}$, la première et la troisième coordonnées sont égales. Les coordonnées correspondantes de $\overrightarrow{AC}$ diffèrent. Les deux vecteurs sont donc non colinéaires et **$A$, $B$ et $C$ ne sont pas alignés**.

**b.** Trois points non alignés déterminent un unique plan. Si les quatre points étaient coplanaires, le plan commun serait donc $(ABC)$. Pour $D$, le membre de gauche de l’équation vaut

$$
29(-3)+30(-4)-17\times 6=-309
$$

La valeur attendue est $35$. Le point $D$ est hors du plan $(ABC)$, donc **les quatre points ne sont pas coplanaires**.

### Q2

> [!INDICATION]
> **a.** Appliquez la formule du milieu à chacune des trois coordonnées.

> [!INDICATION]
> **b.** Traduisez l’orthogonalité du plan à $(AB)$ avec un vecteur normal. Utilisez le milieu pour fixer le terme constant de l’équation.

#### Solution

**a.** On fait la moyenne des abscisses, des ordonnées et des cotes. Pour le milieu $I$, on trouve

$$
x_I=\frac{4+(-1)}{2}
$$

$$
y_I=\frac{-1+1}{2}
$$

$$
z_I=\frac{3+(-2)}{2}
$$

Le milieu est donc **$I\left(\frac32\,;0\,;\frac12\right)$**.

**b.** Le plan médiateur passe par $I$ et tout vecteur directeur non nul de $(AB)$ peut lui servir de normale. On choisit $\overrightarrow{BA}$, de coordonnées $(5\,;-2\,;5)$. Pour un point $M(x\,;y\,;z)$, on impose $\overrightarrow{BA}\cdot\overrightarrow{IM}=0$, soit

$$
5\left(x-\frac32\right)-2y+5\left(z-\frac12\right)=0
$$

En regroupant les termes constants, on obtient

$$
\boxed{5x-2y+5z=10}
$$

### Q3

> [!INDICATION]
> **a.** Exprimez chaque carré de distance dans le repère orthonormé. Dans la différence, repérez quels termes s’annulent.

> [!INDICATION]
> **b.** Lisez un vecteur normal dans chaque équation cartésienne et testez la proportionnalité des coordonnées.

#### Solution

**a.** Calculons les deux carrés pour un point $M(x\,;y\,;z)$ quelconque.

$$
MC^2=x^2+(y-4)^2+(z-5)^2
$$

$$
MD^2=(x+3)^2+(y+4)^2+(z-6)^2
$$

Comme les distances sont positives ou nulles, l’égalité des carrés équivaut à celle des distances. Les termes de degré deux s’annulent lorsque l’on fait la différence.

$$
MC^2-MD^2=-6x-16y+2z-20
$$

L’ensemble des points équidistants de $C$ et de $D$ s’obtient en annulant cette expression. En divisant par $2$ et en isolant le terme constant, on trouve

$$
\boxed{-3x-8y+z=10}
$$

**b.** Les coefficients de $x$, $y$ et $z$ donnent les vecteurs normaux.

$$
\vec n_1=\begin{pmatrix}5\\-2\\5\end{pmatrix}
$$

$$
\vec n_2=\begin{pmatrix}-3\\-8\\1\end{pmatrix}
$$

La première et la troisième coordonnées d’un multiple de $\vec n_1$ coïncident. Celles de $\vec n_2$ diffèrent. Les vecteurs normaux sont donc non colinéaires, ce qui entraîne que **$P_1$ et $P_2$ sont sécants suivant une droite**.

### Q4

> [!INDICATION]
> Substituez les coordonnées du point courant de $\Delta$ dans les deux équations de plans. Exploitez ensuite la nature de l’intersection établie en Q3.

#### Solution

Pour tout paramètre réel $t$, le membre de gauche de l’équation de $P_1$ donne

$$
5(-2-1{,}9t)-2t+5(4+2{,}3t)=10
$$

Les coefficients de $t$ s’annulent. De même, celui de l’équation de $P_2$ donne

$$
-3(-2-1{,}9t)-8t+(4+2{,}3t)=10
$$

Tout point de $\Delta$ appartient aux deux plans. Or leur intersection est une droite d’après Q3. Une droite incluse dans une autre lui est égale. **La droite $\Delta$ est donc l’intersection de $P_1$ et $P_2$.**

### Q5

> [!INDICATION]
> Faites la même substitution pour le plan $P_3$. Cette fois, étudiez combien de valeurs de $t$ satisfont l’équation obtenue.

#### Solution

Pour un point de $\Delta$ de paramètre $t$, le membre de gauche de l’équation de $P_3$ vaut

$$
8(-2-1{,}9t)-10t-4(4+2{,}3t)=-32-34{,}4t
$$

Pour appartenir à $P_3$, ce point doit vérifier

$$
-32-34{,}4t=-15
$$

Le coefficient de $t$ est non nul, donc l’équation admet une unique solution.

$$
t=-\frac{85}{172}
$$

Ce paramètre fournit un unique point de $\Delta$, puisque $y=t$. **La droite $\Delta$ et le plan $P_3$ sont sécants.**

### Q6

> [!INDICATION]
> Pour le point d’intersection, écrivez une égalité de distances par plan médiateur. Reliez ces égalités par transitivité et utilisez l’unicité admise.

#### Solution

Appelons $K$ le point d’intersection. La droite $\Delta$ est incluse dans $P_1$ et $P_2$. L’appartenance à $P_1$ donne $KA=KB$. L’appartenance à $P_2$ donne $KC=KD$. L’appartenance à $P_3$ donne enfin $KA=KC$, qui relie les deux paires d’égalités. Les quatre distances sont donc égales. L’énoncé admet l’unicité du point équidistant pour ces quatre points non coplanaires, ce qui donne **$K=H$**.

En reportant le paramètre obtenu en Q5 dans les expressions des coordonnées, on trouve

$$
x_H=-2+\frac{19}{10}\times\frac{85}{172}
$$

$$
y_H=-\frac{85}{172}
$$

$$
z_H=4-\frac{23}{10}\times\frac{85}{172}
$$

Ainsi, **$H\left(-\frac{365}{344}\,;-\frac{85}{172}\,;\frac{985}{344}\right)$**.

## Bilan

- **Probabilités.** Dans l’exercice 1, repérez les hypothèses d’une loi binomiale, puis entraînez-vous à extraire une relation de récurrence d’un arbre pondéré. Pour les suites affines, reprenez la différence de deux termes successifs et le passage à une suite géométrique autour d’une valeur fixe.
- **Calcul et justification.** Les affirmations 2 à 5 de l’exercice 2 font revoir la dérivation d’une composée et d’un produit, la vérification d’une équation différentielle et le critère de convexité par le signe de la dérivée seconde.
- **Optimisation et seuil.** Reprenez la recherche du maximum de l’exercice 3 à partir de la forme canonique, puis traduisez l’inégalité d’arrêt en condition de poursuite. Deux dixièmes consécutifs et la décroissance suffisent à justifier la première abscisse retenue.
- **Géométrie.** Dans l’exercice 4, reliez une propriété géométrique à une équation de plan. Pour vérifier une intersection, substituez des coordonnées paramétrées dans les équations puis justifiez la nature de l’ensemble obtenu.
