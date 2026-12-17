# Bac général Terminale — Mathématiques (spécialité) (mars) — Polynésie sujet 1, jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63ebc8cd57d743d08f5e4ffb0e295254c8482ce9#diff-184477f1f135f39e0d7abcbef0d6b8b6cf694f86ad51952d5c1a6c0e42bfcc4c) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle comporte quatre exercices, à traiter avec des justifications. La calculatrice est autorisée dans les conditions précisées par le sujet.

| Exercice | Points | Notions à mobiliser |
| --- | ---: | --- |
| 1 | 4 | Arbre pondéré, probabilités totales et conditionnelles, loi binomiale |
| 2 | 5 | Représentation paramétrique, positions relatives, produit scalaire et intersection avec un plan |
| 3 | 5 | Convexité, exponentielle, croissance comparée, primitive et lecture d’une boucle Python |
| 4 | 6 | Récurrence, convergence, logarithme, théorème des valeurs intermédiaires et comparaison de termes |

Le vecteur directeur de l’exercice 2 et les premières affirmations de l’exercice 3 se traitent en peu de lignes. Réservez du temps à la fin de l’exercice 4, où il faut relier l’étude d’une fonction à celle d’une suite, et gardez quelques minutes pour relire les conditions et les arrondis. Les repères Q1 à Q28 suivent l’ordre du sujet. Chaque repère est accompagné du numéro d’origine.

## Exercice 1 — Probabilités, partie A

Dans un arbre pondéré, on multiplie les probabilités le long d’un chemin pour obtenir celle de l’intersection correspondante. Pour un événement accessible par plusieurs chemins disjoints, on additionne les probabilités de ces chemins. Ici, la première séparation de l’arbre se fait selon l’âge.

### Q1

*Question 1 du sujet*

> [!INDICATION]
> Identifiez le chemin qui impose à la fois la tranche d’âge et l’usage professionnel. Pour sa deuxième branche, utilisez le complémentaire de l’usage réservé aux loisirs au sein de la tranche d’âge.

#### Solution

On commence par la branche de probabilité $P(J)=0{,}21$. Parmi les moins de 35 ans, un usage professionnel est le complémentaire d’un usage réservé aux loisirs.

$$
P(T\mid J)=1-0{,}68
$$

La deuxième branche a donc pour probabilité $0{,}32$. Le produit le long du chemin donne

$$
P(J\cap T)=P(J)P(T\mid J)
$$

$$
\boxed{P(J\cap T)=0{,}0672}
$$

### Q2

*Question 2 du sujet*

> [!INDICATION]
> Répartissez les utilisateurs professionnels selon les deux tranches d’âge.

> [!INDICATION]
> Réutilisez le chemin calculé en Q1. Pour le second, trouvez d’abord la probabilité d’avoir 35 ans ou plus.

#### Solution

Les deux chemins menant à $T$ correspondent aux intersections $J\cap T$ et $\overline J\cap T$. Elles sont disjointes et leur réunion est $T$. Le premier chemin a pour probabilité $0{,}0672$. On a $P(\overline J)=0{,}79$ et le sondage donne $P(T\mid\overline J)=0{,}20$. Ainsi

$$
P(T)=0{,}0672+0{,}79\times 0{,}20
$$

$$
\boxed{P(T)=0{,}2252}
$$

> [!METHODE]
> Dans un arbre, vérifiez que les poids des branches qui partent du même nœud ont une somme égale à 1. Au premier niveau, le nœud représente toute la population. Aux niveaux suivants, les poids s’entendent sous les conditions déjà parcourues.

### Q3

*Question 3 du sujet*

> [!INDICATION]
> À quelle population se restreint-on désormais ? Utilisez sa probabilité comme dénominateur.

#### Solution

On se place parmi les cyclistes qui utilisent leur vélo dans leurs déplacements professionnels. La probabilité qu’un de ces cyclistes ait moins de 35 ans est donc

$$
P(J\mid T)=\frac{P(J\cap T)}{P(T)}
$$

Le dénominateur est strictement positif. En utilisant les réponses de Q1 et Q2, on obtient

$$
P(J\mid T)=\frac{0{,}0672}{0{,}2252}
$$

Ce quotient vaut environ $0{,}298401$. **La probabilité demandée est $0{,}30$ au centième.**

> [!PIEGE]
> Lisez $P(A\mid B)$ comme « probabilité de $A$ sachant $B$ ». L’événement placé après la barre fixe le groupe de référence et fournit le dénominateur de la formule.

## Exercice 1 — Probabilités, partie B

Dans cette partie, la probabilité $0{,}30$ est admise. Une loi binomiale modélise le nombre de succès au cours d’un nombre fixé d’épreuves de Bernoulli indépendantes et de même probabilité de succès.

### Q4

*Question 1 du sujet*

> [!INDICATION]
> Précisez ce qu’est un succès lors d’un tirage et expliquez ce que la remise permet de supposer pour les tirages successifs.

#### Solution

Un tirage parmi les cyclistes qui utilisent leur vélo pour des déplacements professionnels a deux issues pour le critère d’âge. Le succès « la personne a moins de 35 ans » a pour probabilité $0{,}30$. Le modèle avec remise garantit l’indépendance des 120 épreuves et la stabilité de cette probabilité. Comme $X$ est le nombre de succès, on a

$$
\boxed{X\sim\mathcal B(120\,;\,0{,}30)}
$$

### Q5

*Question 2 du sujet*

> [!INDICATION]
> Traduisez « au moins 50 » par une inégalité et identifiez le dernier entier qui appartient à l’événement contraire.

> [!INDICATION]
> Utilisez la probabilité binomiale cumulée pour cet événement contraire, puis prenez le complément à 1.

#### Solution

Le cas de 50 personnes est inclus dans l’événement cherché. Son complément est donc l’événement $X\leq 49$. Pour $k$ succès sur 120 tirages, il y a $\binom{120}{k}$ choix des positions des succès. Chaque choix a une probabilité $(0{,}30)^k(0{,}70)^{120-k}$.

$$
P(X\geq 50)=1-\sum_{k=0}^{49}\binom{120}{k}(0{,}30)^k(0{,}70)^{120-k}
$$

La probabilité cumulée jusqu’à $49$ vaut environ $0{,}99564568$. La différence vaut environ $0{,}00435432$, d’où, au millième

$$
\boxed{P(X\geq 50)\approx 0{,}004}
$$

> [!METHODE]
> Pour un seuil entier $m$, calculez $P(X\geq m)$ en retranchant de 1 la probabilité cumulée jusqu’à $m-1$. Gardez les décimales de la calculatrice jusqu’à la soustraction finale.

## Exercice 2 — Géométrie dans l’espace

Une droite est déterminée par un point et un vecteur directeur non nul. Dans l’espace, deux droites sont perpendiculaires si elles se coupent et si leurs vecteurs directeurs sont orthogonaux. Établissez ces deux propriétés pour chacun des couples de droites concernés.

### Q6

*Question 1.a du sujet*

> [!INDICATION]
> Comparez les coordonnées des points de paramètres $0$ et $1$, ou lisez directement les coefficients du paramètre $k$.

#### Solution

Quand $k$ augmente d’une unité, l’abscisse augmente de $2$, l’ordonnée augmente de $1$ et la cote reste constante. Ce déplacement sur $d_2$ donne

$$
\boxed{\vec v=\begin{pmatrix}2\\1\\0\end{pmatrix}}
$$

### Q7

*Question 1.b du sujet*

> [!INDICATION]
> Pour tester la colinéarité de $\vec u$ et $\vec v$, examinez d’abord leurs troisièmes coordonnées.

#### Solution

Si $\vec v=\lambda\vec u$ pour un réel $\lambda$, alors la troisième coordonnée impose $0=\lambda\times 1$, donc $\lambda=0$. Cela ferait de $\vec v$ le vecteur nul, alors que sa première coordonnée vaut $2$. Les deux vecteurs directeurs sont donc non colinéaires. **Les droites $d_1$ et $d_2$ ne sont pas parallèles.**

### Q8

*Question 1.c du sujet*

> [!INDICATION]
> Paramétrez $d_1$ à partir de $H$ et de $\vec u$. Utilisez d’abord la coordonnée qui est constante sur $d_2$.

> [!INDICATION]
> Une fois le seul candidat sur $d_1$ trouvé, testez son appartenance à $d_2$ à l’aide de ses deux premières coordonnées.

#### Solution

Un point de $d_1$ a pour coordonnées $(2+t\,;\,3-t\,;\,t)$ avec $t\in\mathbb R$. Tout point de $d_2$ a pour cote $5$. Un point commun impose ainsi $t=5$, ce qui fixe sur $d_1$ le candidat $(7\,;\,-2\,;\,5)$.

Sur $d_2$, son ordonnée imposerait $k=-2$. L’abscisse correspondante serait

$$
2(-2)-3=-7
$$

Or le candidat a pour abscisse $7$. L’égalité des trois coordonnées est impossible. **Les droites $d_1$ et $d_2$ ne sont pas sécantes.**

### Q9

*Question 1.d du sujet*

> [!INDICATION]
> Rappelez les positions possibles de deux droites dans un même plan et appliquez les deux conclusions précédentes.

#### Solution

Si les deux droites appartenaient à un même plan, elles seraient parallèles ou sécantes. Leurs vecteurs directeurs ne sont pas colinéaires et elles n’ont aucun point commun. **Elles sont donc non coplanaires.**

### Q10

*Question 2.a du sujet*

> [!INDICATION]
> Calculez séparément les deux produits scalaires faisant intervenir $\vec w$.

#### Solution

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées correspondantes. Pour $\vec u$, cette somme vaut $-1-2+3$. Pour $\vec v$, elle vaut $-2+2+0$. On obtient

$$
\vec w\cdot\vec u=0
$$

$$
\vec w\cdot\vec v=0
$$

**Le vecteur $\vec w$ est orthogonal aux deux vecteurs directeurs.**

### Q11

*Question 2.b du sujet*

> [!INDICATION]
> Substituez les coordonnées d’un point quelconque de $d_2$ dans l’équation cartésienne de $P$, puis résolvez l’équation obtenue en $k$.

#### Solution

Pour appartenir à $P$, le point de $d_2$ de paramètre $k$ doit vérifier

$$
5(2k-3)+4k-5-22=0
$$

$$
14k-42=0
$$

Le coefficient de $k$ est non nul, donc l’équation admet l’unique solution $k=3$. La représentation de $d_2$ fournit alors le point $M(3\,;\,3\,;\,5)$.

$$
\boxed{P\cap d_2=\{M\}}
$$

### Q12

*Question 3.a du sujet*

> [!INDICATION]
> Donnez un paramètre à chaque droite. Un point commun doit avoir les mêmes coordonnées dans les deux représentations.

> [!INDICATION]
> Égalisez d’abord les abscisses et les ordonnées. Une fois les paramètres trouvés, vérifiez que les cotes concordent et utilisez le produit scalaire.

#### Solution

On reprend le paramètre $t$ de $d_1$ et on utilise le paramètre $r$ de $\Delta$. Les deux premières coordonnées imposent

$$
2+t=3-r
$$

$$
3-t=3+2r
$$

Cela donne $t=1-r$ et $t=-2r$. En égalant leurs membres de droite, on trouve $r=-1$, d’où $t=2$. La cote sur $\Delta$ vaut alors $3(-1)+5$, soit $2$, qui est bien la cote obtenue sur $d_1$. Les coordonnées communes sont $(4\,;\,1\,;\,2)$.

L’intersection est donc $L(4\,;\,1\,;\,2)$. De plus, $\vec w\cdot\vec u=0$ d’après la Q10. **Les droites $\Delta$ et $d_1$ sont perpendiculaires en $L$.**

> [!METHODE]
> Lorsque deux équations sur les coordonnées suffisent à fixer les paramètres, testez les valeurs obtenues dans la troisième. Cette dernière vérification établit l’existence du point commun.

### Q13

*Question 3.b du sujet*

> [!INDICATION]
> Pour chaque droite donnée, repérez le point d’intersection avec $\Delta$ et le produit scalaire pertinent.

#### Solution

La Q12 établit que $\Delta$ coupe $d_1$ en $L$ avec des directions orthogonales. Par construction, $M$ appartient à $\Delta$ et à $d_2$. De plus, $\vec w\cdot\vec v=0$ d’après la Q10, donc ces deux droites sont perpendiculaires en $M$.

**La droite $\Delta$ est une perpendiculaire commune à $d_1$ et à $d_2$.** En regroupant les coordonnées de sa représentation paramétrique, on a, pour $r\in\mathbb R$

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}3\\3\\5\end{pmatrix}+r\begin{pmatrix}-1\\2\\3\end{pmatrix}}
$$

> [!METHODE]
> Le plan $P$ contient $d_1$. Il contient aussi $\Delta$, puisque $M$ appartient à $P$ et que $\vec w$ est un vecteur directeur de $P$. Trouver $M$ par l’intersection de $d_2$ avec ce plan permet ainsi de placer la droite cherchée dans le même plan que $d_1$.

## Exercice 3 — Fonction exponentielle, algorithmique

Pour chaque affirmation, associez le verdict à un calcul ou à une propriété de cours. Pour les questions d’analyse, vérifiez en particulier le signe des dérivées et les facteurs qui dominent lorsque $x$ devient grand.

### Q14

*Question 1 du sujet*

> [!INDICATION]
> Quel signe doit avoir la dérivée seconde d’une fonction deux fois dérivable pour établir sa convexité ?

#### Solution

**Vrai.** La fonction est deux fois dérivable sur $\mathbb R$. En dérivant $\mathrm e^x-x$, on obtient

$$
f'(x)=\mathrm e^x-1
$$

$$
f''(x)=\mathrm e^x
$$

L’exponentielle est strictement positive sur $\mathbb R$. La dérivée $f'$ est donc croissante sur $\mathbb R$, ce qui établit que $f$ y est convexe.

### Q15

*Question 2 du sujet*

> [!INDICATION]
> Séparez les deux équations données par la règle du produit nul. Examinez quelles valeurs l’exponentielle peut prendre.

#### Solution

**Vrai.** Le produit s’annule lorsque l’un de ses facteurs s’annule. L’équation $\mathrm e^x+2=0$ est impossible car $\mathrm e^x>0$ pour tout réel $x$. Le premier facteur donne

$$
\mathrm e^x=3
$$

Comme $\mathrm e^{\ln 3}=3$, le réel $\ln 3$ est solution. La stricte croissance de l’exponentielle assure l’unicité.

$$
\boxed{x=\ln 3}
$$

### Q16

*Question 3 du sujet*

> [!INDICATION]
> Identifiez le terme dominant au numérateur et celui au dénominateur lorsque $x$ tend vers $+\infty$.

> [!INDICATION]
> Mettez respectivement $\mathrm e^{2x}$ et $\mathrm e^x$ en facteur et utilisez la croissance comparée pour étudier $x/\mathrm e^x$.

#### Solution

**Faux.** Après factorisation du numérateur et du dénominateur, le quotient s’écrit, pour $x$ assez grand,

$$
\frac{\mathrm e^{2x}-1}{\mathrm e^x-x}=\mathrm e^x\frac{1-\mathrm e^{-2x}}{1-x\mathrm e^{-x}}
$$

La quantité $\mathrm e^{-2x}$ tend vers $0$. La croissance comparée donne aussi

$$
\lim_{x\to+\infty}x\mathrm e^{-x}=0
$$

Ainsi le numérateur et le dénominateur de la fraction qui multiplie $\mathrm e^x$ tendent vers $1$. Cette fraction est définie pour $x$ assez grand et tend vers $1$. Le facteur $\mathrm e^x$ tend vers $+\infty$, d’où

$$
\boxed{\lim_{x\to+\infty}\frac{\mathrm e^{2x}-1}{\mathrm e^x-x}=+\infty}
$$

### Q17

*Question 4 du sujet*

> [!INDICATION]
> Dérivez le produit qui figure dans $F$ et vérifiez séparément la valeur de $F$ en zéro.

#### Solution

**Vrai.** On utilise la règle du produit et la dérivée de $x\mapsto\mathrm e^{3x}$, qui est $x\mapsto 3\mathrm e^{3x}$. La constante $4$ a une dérivée nulle. Ainsi

$$
F'(x)=2\mathrm e^{3x}+(2x+1)3\mathrm e^{3x}
$$

$$
F'(x)=(6x+5)\mathrm e^{3x}
$$

On a donc $F'=f$ sur $\mathbb R$. En zéro, $\mathrm e^0=1$ et le produit vaut $1$. En ajoutant la constante $4$, on obtient $F(0)=5$. Deux primitives d’une même fonction sur un intervalle diffèrent d’une constante. La valeur en zéro fixe cette constante et assure l’unicité de $F$.

### Q18

*Question 5 du sujet*

> [!INDICATION]
> Suivez ce que contient `S` à la sortie de la boucle, puis relisez la ligne `return`.

#### Solution

**Faux.** Au début, `S` vaut zéro. Pour chaque indice `i` de `0` à `9`, l’instruction `S = S + L[i]` ajoute l’élément correspondant. Les sommes successives sont $1$, $10$, $19$, $24$, $24$, $27$, $33$, $45$, $45$ et $50$.

La liste a dix éléments en comptant les répétitions et les zéros. La division `/` renvoie la moyenne, $50/10$, sous la forme **`5.0`**.

> [!METHODE]
> Pour lire une fonction avec une boucle, décrivez d’abord la quantité que calcule l’accumulateur. La valeur effectivement renvoyée se lit dans l’expression de `return`.

## Exercice 4 — Suites, fonctions

L’expression explicite de $u_n$ sert d’abord à étudier la suite, puis à simplifier l’argument du logarithme. La dernière étape consiste à situer la racine de $g$ entre deux termes consécutifs de $(u_n)$.

### Q19

*Question 1.a du sujet*

> [!INDICATION]
> Vérifiez la formule au rang initial. Pour l’hérédité, remplacez $u_n$ par la formule supposée dans l’expression de $u_{n+1}$.

> [!INDICATION]
> Regroupez les deux termes constants après la substitution. Le terme contenant la puissance gagne un facteur $0{,}9$.

#### Solution

**Initialisation.** Au rang $0$, l’expression à vérifier vaut $2\times 1-3$, soit $-1$. C’est la valeur de $u_0$.

**Hérédité.** Fixons un entier naturel $n$ et supposons que la formule soit vraie à ce rang. En la substituant dans la relation de récurrence, on obtient

$$
u_{n+1}=0{,}9\bigl(2\times (0{,}9)^n-3\bigr)-0{,}3
$$

$$
u_{n+1}=2\times (0{,}9)^{n+1}-2{,}7-0{,}3
$$

Les constantes totalisent $-3$. On retrouve la formule au rang $n+1$. Le principe de récurrence donne, pour tout $n\in\mathbb N$

$$
\boxed{u_n=2\times (0{,}9)^n-3}
$$

> [!METHODE]
> Pour retrouver la forme explicite d’une suite définie par $u_{n+1}=au_n+b$ avec $a\ne 1$, cherchez la constante $\ell$ qui vérifie $\ell=a\ell+b$. La suite de terme $u_n-\ell$ est alors géométrique de raison $a$. Ici, cette démarche explique l’apparition de la constante $-3$ dans la formule à démontrer par récurrence.

### Q20

*Question 1.b du sujet*

> [!INDICATION]
> Encadrez la puissance $(0{,}9)^n$ en incluant le cas $n=0$, puis appliquez-lui les opérations de la formule explicite.

#### Solution

On part de $(0{,}9)^0=1$. À chaque multiplication par $0{,}9$, le résultat reste strictement positif et diminue. On a donc $0<(0{,}9)^n\leq 1$ pour tout entier naturel $n$. La multiplication par $2$, puis la soustraction de $3$, conservent l’ordre. **Pour tout $n\in\mathbb N$, on obtient $-3<u_n\leq -1$.** La borne supérieure est atteinte au rang $0$.

### Q21

*Question 1.c du sujet*

> [!INDICATION]
> Factorisez $u_{n+1}-u_n$ en faisant apparaître la puissance commune aux deux termes.

#### Solution

Avec l’expression explicite, les deux occurrences de la constante $-3$ se compensent dans la différence.

$$
u_{n+1}-u_n=2(0{,}9)^n(0{,}9-1)
$$

Le facteur $2(0{,}9)^n$ est strictement positif alors que $0{,}9-1$ est strictement négatif. On a donc $u_{n+1}<u_n$ pour tout entier naturel $n$. **La suite $(u_n)$ est strictement décroissante.**

### Q22

*Question 1.d du sujet*

> [!INDICATION]
> Appliquez le résultat de cours sur la limite de $q^n$ lorsque $|q|<1$.

#### Solution

La raison $0{,}9$ appartient à $]0\,;\,1[$. Une suite géométrique de cette raison tend vers $0$. Par produit avec $2$, puis par différence avec $3$, on obtient

$$
\boxed{\lim_{n\to+\infty}u_n=-3}
$$

À chaque rang, le terme reste strictement supérieur à cette limite, comme l’établit la Q20.

### Q23

*Question 2.a du sujet*

> [!INDICATION]
> Étudiez l’argument du logarithme lorsque $x$ s’approche de $-3$ par la droite, puis évaluez-le en $-1$.

> [!INDICATION]
> Utilisez $(\ln h)'=h'/h$ pour $h$ dérivable et strictement positive. Écrivez la dérivée sur un seul dénominateur pour lire son signe.

#### Solution

L’argument du logarithme est $(x+3)/2$. Il est strictement positif sur $]-3\,;\,-1]$ et tend vers $0$ par valeurs positives en $-3^+$. Le logarithme tend ainsi vers $-\infty$. Comme $-x$ tend vers $3$, il vient

$$
\lim_{x\to-3^+}g(x)=-\infty
$$

En $-1$, l’argument vaut $1$, de logarithme nul, et le terme $-x$ vaut $1$. Ainsi $g(-1)=1$. La formule de dérivation donne

$$
g'(x)=\frac{1}{x+3}-1
$$

$$
g'(x)=-\frac{x+2}{x+3}
$$

Le dénominateur $x+3$ est strictement positif sur le domaine. C’est donc le signe de $-(x+2)$ qui détermine les variations.

| Position de $x$ | $]-3\,;\,-2[$ | $-2$ | $]-2\,;\,-1[$ |
| --- | :---: | :---: | :---: |
| Signe de $g'(x)$ | $+$ | $0$ | $-$ |

**La fonction croît strictement de la limite $-\infty$ jusqu’à $g(-2)$, puis décroît strictement jusqu’à $1$.** Le maximum $g(-2)$ vaut $2-\ln 2$.

### Q24

*Question 2.b du sujet*

> [!INDICATION]
> Examinez séparément les deux intervalles de monotonie. Sur le second, utilisez la valeur au bord droit pour déterminer le signe de $g$.

> [!INDICATION]
> Dans une table de valeurs, cherchez deux décimaux distants d’un millième dont les images sont de signes opposés. Quel théorème permet alors de conclure ?

#### Solution

Sur $[-2\,;\,-1]$, la décroissance donne $g(x)\geq g(-1)$. Comme $g(-1)=1$, il n’y a aucune racine sur cet intervalle. Sur $]-3\,;\,-2]$, la stricte croissance assure qu’il y a au plus une racine. La calculatrice donne sur cet intervalle

$$
g(-2{,}889)\approx -0{,}002372
$$

$$
g(-2{,}888)\approx 0{,}005596
$$

Le logarithme a un argument positif sur le segment compris entre ces deux nombres, donc $g$ y est continue. Le théorème des valeurs intermédiaires garantit l’existence d’un zéro entre eux. Il s’agit de l’unique solution $\alpha$ sur le domaine de $g$.

$$
\boxed{\alpha\in ]-2{,}889\,;\,-2{,}888[}
$$

La différence des deux bornes vaut $0{,}001$, qui est l’amplitude demandée.

> [!METHODE]
> Dans une recherche de racine, justifiez l’existence par la continuité et les signes aux bornes. Pour l’unicité, exploitez la stricte monotonie sur l’intervalle qui contient la racine et examinez le reste du domaine.

### Q25

*Question 3.a du sujet*

> [!INDICATION]
> Substituez la formule de $u_n$ dans l’argument du logarithme. Après simplification, utilisez la règle du logarithme d’une puissance.

#### Solution

Dans $0{,}5u_n+1{,}5$, les constantes $0{,}5\times(-3)$ et $1{,}5$ s’annulent. Il reste

$$
0{,}5u_n+1{,}5=(0{,}9)^n
$$

La puissance est positive. La propriété $\ln(a^n)=n\ln a$ pour $a>0$ donne

$$
v_n=n\ln(0{,}9)
$$

Chaque passage d’un rang au suivant ajoute donc $\ln(0{,}9)$. **La suite $(v_n)$ est arithmétique de raison $\ln(0{,}9)$ et de premier terme $0$.**

### Q26

*Question 3.b du sujet*

> [!INDICATION]
> Calculez la différence des deux termes au rang $n$, en laissant le logarithme sous la forme de la définition de $v_n$.

#### Solution

D’après la Q20, $u_n$ appartient à $]-3\,;\,-1]$, ce qui permet d’évaluer $g$ en $u_n$. Le terme logarithmique de $g(u_n)$ est précisément $v_n$. On obtient

$$
g(u_n)=v_n-u_n
$$

**La différence s’annule si et seulement si $v_n=u_n$.** C’est l’équivalence demandée.

### Q27

*Question 3.c du sujet*

> [!INDICATION]
> À l’aide d’une table de valeurs de la suite, cherchez deux termes consécutifs qui passent de part et d’autre de l’encadrement de $\alpha$.

> [!INDICATION]
> Une fois ces deux rangs repérés, comparez les termes aux deux bornes de l’encadrement. Utilisez ensuite la décroissance de la suite pour couvrir tous les autres rangs.

#### Solution

Le calcul de $u_n$ aux rangs voisins de la racine se fait avec la formule de Q19. Pour obtenir des comparaisons avec des décimaux finis, on peut l’écrire avec des entiers.

$$
u_n=\frac{2\times 9^n-3\times 10^n}{10^n}
$$

Aux rangs $27$ et $28$, les puissances donnent

$$
u_{27}\in ]-2{,}884\,;\,-2{,}883[
$$

$$
u_{28}\in ]-2{,}896\,;\,-2{,}895[
$$

Le premier terme est supérieur à la borne haute $-2{,}888$ de l’encadrement de $\alpha$. Le second est inférieur à la borne basse $-2{,}889$. On en déduit

$$
\alpha\in ]u_{28}\,;\,u_{27}[
$$

Par décroissance, les termes jusqu’au rang $27$ sont au moins égaux à $u_{27}$. À partir du rang $28$, les termes sont au plus égaux à $u_{28}$. **Aucun terme de la suite $(u_n)$ n’est égal à $\alpha$.**

> [!METHODE]
> Quand une suite monotone franchit une valeur entre deux rangs consécutifs, des comparaisons strictes aux deux rangs suffisent pour exclure une égalité à tout rang. Des encadrements de la valeur et des deux termes permettent de certifier ces comparaisons.

### Q28

*Question 3.d du sujet*

> [!INDICATION]
> Transformez l’égalité supposée grâce à la Q26. Utilisez ensuite l’unicité de la racine et la comparaison établie en Q27.

#### Solution

Supposons que $v_k=u_k$ pour un entier naturel $k$. D’après la Q26, $u_k$ serait un zéro de $g$. La Q24 établit que le seul zéro sur le domaine de $g$ est $\alpha$, donc il faudrait que $u_k=\alpha$. Cette égalité est impossible d’après la Q27. **Pour tout entier naturel $k$, on a $v_k\ne u_k$.**

## Bilan

- Pour une probabilité conditionnelle, identifiez le groupe de référence avant de choisir le dénominateur. Pour une probabilité binomiale cumulée, écrivez l’événement en tenant compte du seuil entier.
- En géométrie dans l’espace, contrôlez l’intersection et l’orthogonalité des directions pour justifier la perpendicularité. Les représentations paramétriques donnent les coordonnées à comparer et l’équation cartésienne du plan permet de trouver le point $M$.
- Face à une forme de quotient indéterminée, factorisez par les termes dominants. Pour une fonction Python, distinguez l’état de l’accumulateur à la fin de la boucle et l’expression renvoyée.
- L’exercice 4 combine une récurrence, la recherche d’une racine par le théorème des valeurs intermédiaires et l’encadrement de cette racine par deux termes d’une suite monotone. La stricte croissance de $g$ sur $]-3\,;\,-2]$ et sa stricte positivité sur $[-2\,;\,-1]$ garantissent l’unicité de la racine. Le passage entre deux rangs consécutifs exclut qu’un terme l’atteigne.
