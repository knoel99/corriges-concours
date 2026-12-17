# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord 2025, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/23a045c7ba5b28fb5d34a9c801bc8b6b32bfef79#diff-6238e0dbd2413523e6eda9a883adcc558e45c075d3f205a7093fd918aa16c8b5) |

## Présentation du sujet

L'épreuve 25-MATJ1AN1 dure quatre heures et comporte quatre exercices. La calculatrice est autorisée avec le mode examen actif ou sans mémoire de type collège.

- **Exercice 1 (6 points)** — Un arbre pondéré permet de calculer les probabilités d'une connexion. La partie B, indépendante, étudie le nombre de connexions instables avec la loi binomiale, puis la fréquence d'instabilité avec l'inégalité de Bienaymé-Tchebychev.
- **Exercice 2 (5 points)** — Le changement de suite transforme une formule fractionnaire en récurrence affine. Une minoration par récurrence permet d'établir la limite et de comprendre l'arrêt d'un programme Python.
- **Exercice 3 (4 points)** — Quatre affirmations à justifier mobilisent les positions de droites, les vecteurs normaux, le produit scalaire et le projeté orthogonal.
- **Exercice 4 (5 points)** — Les parties A et B relient dérivation, tangente, équation différentielle et convexité. La partie C est indépendante et mène de l'étude d'une fonction au calcul d'une aire.

L'arbre de probabilités, les premiers termes de la suite et l'équation du plan constituent des entrées directes. Le seuil binomial, l'hérédité de la minoration et la condition sur les points d'inflexion demandent plusieurs étapes. Une répartition possible des quatre heures est de consacrer 65 minutes au premier exercice, 50 au deuxième, 40 au troisième et 65 au quatrième, puis de garder 20 minutes pour relire les justifications et les arrondis.

## Exercice 1 (6 points)

## Partie A

Les branches partant de la racine décrivent le choix du serveur. La stabilité s'évalue ensuite conditionnellement à ce choix.

### Q1

> [!INDICATION]
> Commencer par compléter les branches qui partent de la racine en utilisant la répartition entre les trois serveurs.

> [!INDICATION]
> À partir d'un serveur fixé, les deux branches décrivent des événements contraires. Quelle est la somme de leurs probabilités ?

#### Solution

Les événements $A$, $B$ et $C$ forment une partition. La probabilité de la branche $C$ est donc

$$P(C)=1-0{,}25-0{,}15$$

À chaque serveur, les probabilités conditionnelles de stabilité et d'instabilité sont complémentaires. L'arbre pondéré est le suivant.

```text
Départ
├── A (0,25)
│   ├── Stable (0,90)
│   └── Instable (0,10)
├── B (0,15)
│   ├── Stable (0,80)
│   └── Instable (0,20)
└── C (0,60)
    ├── Stable (0,85)
    └── Instable (0,15)
```

> [!METHODE]
> Contrôler les poids des branches qui sortent d'un même nœud. Leur somme doit valoir 1 au départ et après chacun des trois choix de serveur.

### Q2

> [!INDICATION]
> Repérer le chemin qui passe d'abord par $B$ et aboutit ensuite à $S$. Utiliser la règle du produit sur ce chemin.

#### Solution

On multiplie les probabilités des branches du chemin qui mène à $B\cap S$.

$$P(B\cap S)=P(B)P_B(S)$$

$$P(B\cap S)=0{,}15\times0{,}80$$

$$\boxed{P(B\cap S)=0{,}12}$$

### Q3

> [!INDICATION]
> Associer $\overline S$ à l'instabilité, puis repérer les deux branches qui mènent à la situation décrite.

#### Solution

$$P(C\cap\overline S)=P(C)P_C(\overline S)$$

$$P(C\cap\overline S)=0{,}60\times0{,}15$$

$$\boxed{P(C\cap\overline S)=0{,}09}$$

**Une connexion prise au hasard a 9 % de chances de transiter par le serveur C et d'être instable.**

> [!PIEGE]
> La probabilité d'une connexion qui remplit les deux conditions se rapporte à toutes les connexions. Pour l'interpréter, mentionner à la fois le serveur C et l'instabilité.

### Q4

> [!INDICATION]
> Lister les chemins qui aboutissent à $S$. Ils s'excluent deux à deux, car une connexion passe par un seul serveur.

#### Solution

Les événements $A$, $B$ et $C$ formant une partition, la formule des probabilités totales donne

$$P(S)=P(A)P_A(S)+P(B)P_B(S)+P(C)P_C(S)$$

$$P(S)=0{,}25\times0{,}90+0{,}15\times0{,}80+0{,}60\times0{,}85$$

$$\boxed{P(S)=0{,}855}$$

> [!METHODE]
> La présence de plusieurs chemins vers une même issue invite à écrire l'événement comme une réunion disjointe. Ici, les trois intersections de $S$ avec les événements de la partition suffisent.

### Q5

> [!INDICATION]
> La connexion est supposée stable. Dans le quotient de probabilité conditionnelle, identifier l'événement qui représente ce nouveau cadre.

#### Solution

On conditionne par l'événement $S$, de probabilité non nulle.

$$P_S(B)=\frac{P(B\cap S)}{P(S)}$$

$$P_S(B)=\frac{0{,}12}{0{,}855}$$

$$\boxed{P_S(B)\approx 0{,}140}$$

> [!PIEGE]
> L'événement après « sachant que » détermine le dénominateur. Pour $P_S(B)$, la population de référence est l'ensemble des connexions stables.

## Partie B

Une loi binomiale compte les succès dans des répétitions indépendantes d'une même épreuve de Bernoulli. Ici, on passe du nombre de connexions instables à leur fréquence dans l'échantillon, puis on quantifie les écarts possibles au modèle de fonctionnement habituel.

### Q1a

> [!INDICATION]
> Identifier le nombre d'essais et l'issue comptée par $X$. Le paramètre de probabilité porte sur cette issue.

#### Solution

Chaque essai correspond à une connexion, avec pour succès l'événement « la connexion est instable », de probabilité $0{,}145$. Les 50 essais sont supposés indépendants par assimilation à des tirages avec remise.

$$\boxed{X\sim\mathcal B(50\,;\,0{,}145)}$$

### Q1b

> [!INDICATION]
> Traduire « au plus huit » en une inégalité sur $X$, puis identifier les termes à cumuler.

#### Solution

Les valeurs possibles de $X$ correspondant à « au plus huit » sont les entiers de 0 à 8 inclus.

$$P\bigl(X\in\{0,\ldots,8\}\bigr)=\sum_{k=0}^{8}\binom{50}{k}(0{,}145)^k(0{,}855)^{50-k}$$

Au millième, on obtient

$$\boxed{P(X\le 8)\approx 0{,}704}$$

À la calculatrice, la fonction de répartition de la loi binomiale évaluée en 8 calcule cette somme.

### Q2a

> [!INDICATION]
> Passer par l'événement contraire. Combien de connexions instables l'échantillon contient-il dans ce cas ?

#### Solution

L'événement contraire d'« au moins une connexion instable » est $\{X_n=0\}$. Par la formule binomiale, $P(X_n=0)=(0{,}855)^n$.

$$\boxed{p_n=1-(0{,}855)^n}$$

> [!METHODE]
> L'événement contraire d'« au moins un succès » correspond à une seule valeur du nombre de succès. On peut calculer sa probabilité par la loi binomiale ou par l'indépendance des essais.

### Q2b

> [!INDICATION]
> Remplacer $p_n$ par son expression et isoler la puissance de $0{,}855$.

> [!INDICATION]
> Appliquer le logarithme. Examiner le signe du coefficient de $n$ avant de diviser.

#### Solution

La condition $p_n\ge 0{,}99$ équivaut à

$$(0{,}855)^n\le 0{,}01$$

Par croissance du logarithme, elle devient

$$n\ln(0{,}855)\le \ln(0{,}01)$$

Comme $\ln(0{,}855)<0$, on obtient

$$n\ge \frac{\ln(0{,}01)}{\ln(0{,}855)}$$

Le quotient vaut environ $29{,}397$. Le plus petit entier convenable est donc **$n=30$**.

On peut contrôler le passage au rang entier avec les deux valeurs qui encadrent le seuil.

$$p_{29}\approx 0{,}98936$$

$$p_{30}\approx 0{,}99090$$

### Q3a

> [!INDICATION]
> Écrire $F_n$ comme un multiple de $X_n$, puis appliquer la propriété de linéarité et la formule d'espérance d'une binomiale.

#### Solution

L'espérance de $X_n$ vaut $n\times 0{,}145$. Par linéarité de l'espérance,

$$E(F_n)=\frac{E(X_n)}{n}$$

$$\boxed{E(F_n)=0{,}145}$$

On retrouve une propriété générale du modèle. L'effectif moyen est proportionnel à la taille de l'échantillon et la fréquence moyenne est égale à la probabilité de succès d'un essai.

### Q3b

> [!INDICATION]
> Repérer l'espérance de $F_n$ au centre de l'écart demandé. Appliquer l'inégalité de cours au seuil fixé dans l'énoncé.

#### Solution

L'inégalité de Bienaymé-Tchebychev appliquée à $F_n$ avec le seuil $0{,}1$ donne

$$P\bigl(\lvert F_n-0{,}145\rvert\ge 0{,}1\bigr)\le \frac{V(F_n)}{(0{,}1)^2}$$

$$\frac{V(F_n)}{(0{,}1)^2}=\frac{12{,}3975}{n}$$

Comme $12{,}3975\le 12{,}5$ et $n>0$, on a bien

$$\boxed{P\bigl(\lvert F_n-0{,}145\rvert\ge 0{,}1\bigr)\le\frac{12{,}5}{n}}$$

> [!PIEGE]
> Le dénominateur de l'inégalité contient le carré du seuil. L'écart de fréquence $0{,}1$ représente dix points de pourcentage.

### Q3c

> [!INDICATION]
> Comparer l'écart observé au seuil utilisé dans l'inégalité, puis lire la borne pour la taille d'échantillon indiquée.

#### Solution

La fréquence observée s'écarte de la valeur attendue de

$$\lvert 0{,}3-0{,}145\rvert=0{,}155$$

Cet écart dépasse $0{,}1$. En fonctionnement habituel, la probabilité d'observer un écart d'au moins $0{,}1$ sur 1 000 connexions est au plus $12{,}5/1\,000$, soit $1{,}25\,\%$. **Le soupçon est donc raisonnable au vu de la rareté de cette observation sous le modèle habituel.**

## Exercice 2 (5 points)

La suite auxiliaire simplifie les calculs en donnant une relation affine entre deux termes successifs. Pour exploiter cette relation par récurrence, on vérifie la propriété au premier rang demandé, puis on démontre qu'elle se transmet du rang $n$ au rang $n+1$.

### Q1

> [!INDICATION]
> Remplacer le terme courant par la valeur initiale dans la relation de récurrence.

#### Solution

On substitue $u_0=2$ dans la relation de récurrence.

$$u_1=\frac{2\times 2+1}{2+2}$$

$$\boxed{u_1=\frac54}$$

### Q2a

> [!INDICATION]
> Pour chaque rang, utiliser au numérateur le terme $u_n$ du même rang, puis calculer le dénominateur $u_n-1$.

#### Solution

On applique la définition de $a_n$ aux deux premiers termes de $(u_n)$.

$$a_0=\frac{2}{2-1}$$

$$\boxed{a_0=2}$$

$$a_1=\frac{5/4}{5/4-1}$$

$$\boxed{a_1=5}$$

### Q2b

> [!INDICATION]
> Partir de la définition de $a_{n+1}$ et remplacer $u_{n+1}$ par sa fraction en fonction de $u_n$.

> [!INDICATION]
> Réduire le dénominateur de la grande fraction au même dénominateur que le numérateur. Après simplification, chercher à faire réapparaître $\frac{u_n}{u_n-1}$.

#### Solution

Pour tout entier naturel $n$, on remplace $u_{n+1}$ par son expression.

$$a_{n+1}=\frac{(2u_n+1)/(u_n+2)}{(2u_n+1)/(u_n+2)-1}$$

En multipliant le numérateur et le dénominateur de la grande fraction par $u_n+2$, on obtient

$$a_{n+1}=\frac{2u_n+1}{u_n-1}$$

Le numérateur vaut $3u_n-(u_n-1)$. Ainsi,

$$a_{n+1}=3\frac{u_n}{u_n-1}-1$$

$$\boxed{a_{n+1}=3a_n-1}$$

> [!METHODE]
> La relation affine apparaît en décomposant le numérateur en un multiple de $u_n$ et un multiple du dénominateur.

### Q2c

> [!INDICATION]
> Repérer le rang de départ de la propriété et écrire la borne visée au rang suivant.

> [!INDICATION]
> Utiliser l'hypothèse pour minorer $a_{n+1}$ dans la relation affine. Comparer cette première borne à celle qui est demandée au rang suivant.

#### Solution

**Initialisation.** Au rang 1, $a_1=5$ et $3\times1-1=2$. L'inégalité est vérifiée.

**Hérédité.** Supposons $a_n\ge 3n-1$ pour un entier $n\ge 1$. La relation de récurrence donne

$$a_{n+1}\ge 3(3n-1)-1$$

La différence entre ce minorant et la borne voulue au rang suivant vaut

$$3(3n-1)-1-\bigl(3(n+1)-1\bigr)=6(n-1)$$

Elle est positive ou nulle pour $n\ge 1$. On en déduit $a_{n+1}\ge 3(n+1)-1$.

**Conclusion.** Par récurrence, **$a_n\ge 3n-1$ pour tout entier $n\ge 1$**.

> [!PIEGE]
> Dans l'hérédité, le minorant fourni directement par la récurrence peut avoir une forme différente de la cible. Calculer leur différence permet de justifier le passage à la borne voulue.

### Q2d

> [!INDICATION]
> Déterminer le comportement du minorant de $a_n$ et appliquer un théorème de comparaison.

#### Solution

Comme $3n-1$ tend vers $+\infty$ et minore $a_n$ pour $n\ge 1$, on obtient par comparaison

$$\boxed{\lim_{n\to+\infty}a_n=+\infty}$$

Dire que le minorant tend vers $+\infty$, c'est dire qu'il dépasse finalement tout seuil réel. À partir du même rang, $a_n$ dépasse ce seuil à son tour.

### Q3a

> [!INDICATION]
> Éliminer le dénominateur dans la définition de $a_n$, puis mettre $u_n$ en facteur. Vérifier le coefficient qui reste avant de diviser.

#### Solution

En multipliant la définition de $a_n$ par $u_n-1$ puis en regroupant les termes en $u_n$, on trouve

$$(a_n-1)u_n=a_n$$

Le coefficient $a_n-1$ est non nul, car $a_0=2$ et $a_n\ge 2$ aux rangs suivants d'après la Q2c. Pour tout $n\in\mathbb N$,

$$\boxed{u_n=\frac{a_n}{a_n-1}}$$

### Q3b

> [!INDICATION]
> Faire apparaître le dénominateur dans le numérateur de la fraction. On obtient une somme dont les termes ont des limites immédiates.

#### Solution

La relation précédente se récrit

$$u_n=1+\frac{1}{a_n-1}$$

Comme $a_n-1$ tend vers $+\infty$, son inverse tend vers $0$. Ainsi,

$$\boxed{\lim_{n\to+\infty}u_n=1}$$

Cette écriture donne aussi le côté par lequel la suite approche sa limite. Le dénominateur $a_n-1$ est strictement positif à tout rang, donc $u_n$ reste au-dessus de 1.

### Q4a

> [!INDICATION]
> Relier le compteur et la valeur stockée avant le premier test puis après un tour de boucle.

> [!INDICATION]
> Traduire le premier échec du test « tant que » en une inégalité sur le terme courant.

#### Solution

En arithmétique exacte, après $n$ tours de boucle, la variable « u » contient $u_n$. La convergence de la suite vers 1 assure l'arrêt pour une tolérance $p>0$.

**La fonction renvoie le plus petit rang $n$ tel que $u_n-1\le p$, puis le terme $u_n$ correspondant.**

Pour $p\le 0$, la boucle se poursuit indéfiniment, car $a_n>1$ et $u_n-1=1/(a_n-1)$ à tout rang.

En Python, les arrondis peuvent empêcher l'arrêt de la boucle pour une tolérance positive très petite.

> [!METHODE]
> Identifier la quantité contrôlée à chaque test. Ici, $u_n>1$, donc $u_n-1$ est la distance à la limite. La fonction peut s'arrêter dès le test initial si la tolérance choisie est au moins égale à cette distance initiale.

### Q4b

> [!INDICATION]
> Suivre les itérations avec la tolérance donnée en conservant les valeurs non arrondies pour le test.

#### Solution

$$\boxed{n=6}$$

## Exercice 3 (4 points)

Une droite paramétrée donne un point et une direction. Un plan donné par une équation cartésienne livre un vecteur normal par les coefficients de $x$, $y$ et $z$. Pour chaque affirmation, il faut choisir les vecteurs qui traduisent la propriété géométrique, puis conclure par « vrai » ou « faux ».

### Q1

> [!INDICATION]
> Comparer les directions des deux droites.

> [!INDICATION]
> Pour tester une intersection, imposer les deux coordonnées caractéristiques de l'axe des ordonnées dans la représentation paramétrique.

#### Solution

Les vecteurs directeurs $(-2\,;\,0\,;\,-6)$ et $(0\,;\,1\,;\,0)$ des deux droites sont non colinéaires.

Pour qu'un point de $(d)$ appartienne à l'axe des ordonnées, il faut $x=0$ et $z=0$. La première condition impose $t=3/2$. Pour ce paramètre,

$$z=2-6\times\frac32$$

On trouve $z=-7$. Les droites sont donc disjointes et non parallèles. Deux droites coplanaires non parallèles étant sécantes, **l'affirmation 1 est vraie**.

> [!METHODE]
> Dans l'espace, après avoir établi que deux droites sont disjointes, le test des directions permet de conclure sur leur coplanarité.

### Q2

> [!INDICATION]
> Lire un vecteur directeur de $(d)$ dans sa représentation paramétrique. Utiliser l'orthogonalité pour déterminer le vecteur normal du plan, puis exploiter les coordonnées de $A$.

#### Solution

Le vecteur $(1\,;\,0\,;\,3)$ est colinéaire à un vecteur directeur de $(d)$. Il est donc normal au plan cherché, dont une équation a la forme $x+3z+k=0$. Le passage par $A$ impose

$$3+3(-2)+k=0$$

On obtient $k=3$. L'équation est bien $x+3z+3=0$. **L'affirmation 2 est vraie.**

### Q3

> [!INDICATION]
> Déterminer le paramètre du point $C$ à partir de son abscisse, puis lire ses deux autres coordonnées.

> [!INDICATION]
> Choisir deux vecteurs dont l'origine est le sommet $A$ de l'angle. Le produit scalaire et leurs normes donnent le cosinus.

#### Solution

Sur $(d)$, l'abscisse 2 correspond à $t=1/2$. D'où $C(2\,;\,-1\,;\,-1)$.

$$\overrightarrow{AB}=(2\,;\,-1\,;\,1)$$

$$\overrightarrow{AC}=(-1\,;\,2\,;\,1)$$

Dans ce repère orthonormé, le produit scalaire est la somme des produits des coordonnées correspondantes.

$$\overrightarrow{AB}\cdot\overrightarrow{AC}=2\cdot(-1)+(-1)\cdot2+1\cdot1$$

Il vaut $-3$. Chacun des deux vecteurs a une somme de carrés des coordonnées égale à 6, donc leurs normes valent $\sqrt6$. On a alors

$$\cos\bigl(\widehat{BAC}\bigr)=\frac{-3}{\sqrt6\,\sqrt6}$$

Ainsi, le cosinus vaut $-1/2$. L'angle géométrique appartient à $[0\,;\,\pi]$, donc

$$\boxed{\widehat{BAC}=\frac{2\pi}{3}}$$

**L'affirmation 3 est fausse.**

> [!PIEGE]
> On peut utiliser $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ou leurs deux opposés. Remplacer un seul des vecteurs par son opposé inverse le signe du cosinus et donne l'angle supplémentaire.

### Q4

> [!INDICATION]
> Le projeté est à l'intersection du plan et de la droite passant par $B$ suivant une direction normale au plan.

> [!INDICATION]
> Paramétrer cette droite, puis déterminer son paramètre au point $H$ avec l'équation du plan.

#### Solution

Un vecteur normal à $\mathcal P$ est $(1\,;\,0\,;\,3)$. Le segment $[BH]$ suit cette direction. Pour un certain réel $t$, les coordonnées du projeté sont $(5+t\,;\,-4\,;\,-1+3t)$.

En les substituant dans l'équation du plan, on trouve

$$(5+t)+3(-1+3t)-7=0$$

Cette équation donne $t=1/2$. La distance vaut donc

$$BH=\lvert t\rvert\sqrt{1^2+0^2+3^2}$$

$$\boxed{BH=\frac{\sqrt{10}}{2}}$$

**L'affirmation 4 est vraie.**

La projection conserve la coordonnée selon l'axe des ordonnées, car le vecteur normal a une composante nulle suivant cet axe.

## Exercice 4 (5 points)

## Partie A

La dérivée $g'(a)$ mesure la pente de la tangente à la courbe de $g$ en $a$. Le signe de la dérivée sur un intervalle se traduit par le sens de variation de la fonction sur cet intervalle.

### Q1

> [!INDICATION]
> Repérer sur le graphique une portion où une courbe descend. Quel signe doit alors avoir la dérivée de la fonction représentée ?

> [!INDICATION]
> Au voisinage de l'origine, rapprocher le sens de variation d'une courbe et l'ordonnée de l'autre en 0.

#### Solution

Au voisinage de l'abscisse 0, la courbe $\mathcal C_2$ est décroissante. Si elle représentait $g$, on lirait sur $\mathcal C_1$ la valeur $g'(0)=1$. Une pente positive est incompatible avec cette décroissance.

**La courbe de $g$ est $\mathcal C_1$. Celle de $g'$ est $\mathcal C_2$.**

Entre $-2$ et $1$, $\mathcal C_2$ est au-dessus de l'axe des abscisses et $\mathcal C_1$ est croissante. De part et d'autre, $\mathcal C_2$ est en dessous de l'axe et $\mathcal C_1$ est décroissante sur les portions visibles.

### Q2

> [!INDICATION]
> Lire séparément $g(0)$ et $g'(0)$, puis les utiliser comme ordonnée du point de tangence et coefficient directeur.

#### Solution

Les ordonnées à l'origine donnent $g(0)=1$ et $g'(0)=2$. La tangente en 0 a pour équation

$$y=g'(0)(x-0)+g(0)$$

$$\boxed{y=2x+1}$$

> [!METHODE]
> À l'abscisse $a$, on écrit la tangente sous la forme $y=g'(a)(x-a)+g(a)$. En substituant $x=a$, on retrouve l'ordonnée du point de tangence.

## Partie B

Pour une constante réelle $a$, les solutions de $y'=ay$ sont les fonctions $x\mapsto\lambda\mathrm{e}^{ax}$, avec $\lambda$ réel.

Pour une équation de la forme $y'=ay+b(x)$, l'écart $h$ entre une solution et une solution particulière vérifie $h'=ah$.

### Q1

> [!INDICATION]
> Dériver le produit qui définit $f_0$, puis regrouper les termes quand on lui ajoute $f_0'$.

#### Solution

La dérivée de $f_0$ s'obtient par la règle du produit.

$$f_0'(x)=(2x+3)\mathrm{e}^{-x}-(x^2+3x)\mathrm{e}^{-x}$$

En ajoutant $f_0(x)$, on obtient

$$f_0(x)+f_0'(x)=(2x+3)\mathrm{e}^{-x}$$

**La fonction $f_0$ est une solution particulière de $(E)$.**

La dérivation de $\mathrm{e}^{-x}$ fait apparaître le terme $-f_0(x)$ dans $f_0'(x)$. L'addition laisse le terme provenant de la dérivée du polynôme.

### Q2

> [!INDICATION]
> Isoler la dérivée pour identifier le coefficient constant dans l'équation différentielle du cours.

#### Solution

L'équation $(E_0)$ s'écrit $y'=-y$. Les solutions sont donc les fonctions suivantes, où $\lambda$ parcourt $\mathbb R$.

$$\boxed{y(x)=\lambda\mathrm{e}^{-x}}$$

Pour retrouver cette famille, on dérive le produit $\mathrm{e}^x y(x)$.

$$\bigl(\mathrm{e}^x y(x)\bigr)'=\mathrm{e}^x\bigl(y(x)+y'(x)\bigr)$$

Pour une solution de $(E_0)$, cette dérivée est nulle partout, donc le produit est constant sur $\mathbb R$. Réciproquement, les fonctions de la famille vérifient bien l'équation par dérivation.

### Q3

> [!INDICATION]
> Former l'écart entre une fonction $y$ et la solution particulière $f_0$, puis écrire la relation entre cet écart et sa dérivée.

#### Solution

Pour une fonction dérivable $y$, posons $h=y-f_0$. On a

$$h+h'=(y+y')-(f_0+f_0')$$

Ainsi, résoudre $(E)$ pour $y$ revient à résoudre l'équation homogène pour $h$.

On obtient donc les fonctions suivantes, où le paramètre $\lambda$ parcourt $\mathbb R$.

$$\boxed{y_\lambda(x)=(x^2+3x+\lambda)\mathrm{e}^{-x}}$$

### Q4

> [!INDICATION]
> Utiliser l'ordonnée à l'origine de la courbe de $g$ pour fixer le paramètre de la famille.

#### Solution

L'expression générale donne $y_\lambda(0)=\lambda$. La courbe de $g$ passe par $(0\,;\,1)$, donc $\lambda=1$.

$$\boxed{g(x)=(x^2+3x+1)\mathrm{e}^{-x}}$$

On peut contrôler l'expression en calculant la dérivée de la fonction obtenue.

$$g'(x)=-(x+2)(x-1)\mathrm{e}^{-x}$$

La dérivée s'annule bien aux abscisses $-2$ et $1$, et vaut $2$ en $0$, comme le donne la courbe $\mathcal C_2$.

### Q5

> [!INDICATION]
> Identifier la dérivée dont le signe renseigne sur la convexité, puis la calculer pour la famille trouvée.

> [!INDICATION]
> L'exponentielle garde un signe constant. Examiner dans quels cas le trinôme qui la multiplie change de signe.

#### Solution

Pour la solution $y_\lambda$, les dérivées successives sont

$$y_\lambda'(x)=(-x^2-x+3-\lambda)\mathrm{e}^{-x}$$

$$y_\lambda''(x)=(x^2-x+\lambda-4)\mathrm{e}^{-x}$$

L'exponentielle étant strictement positive, les changements de signe de $y_\lambda''$ sont ceux du trinôme $x^2-x+\lambda-4$. Son discriminant est

$$\Delta=17-4\lambda$$

Si $\Delta>0$, le trinôme change de signe en chacune de ses deux racines simples, ce qui donne deux points d'inflexion. Si $\Delta=0$, il conserve son signe de part et d'autre de sa racine double. Si $\Delta<0$, il est strictement positif partout. La condition cherchée est donc

$$\boxed{\lambda<\frac{17}{4}}$$

**Ce sont exactement les solutions $y_\lambda$ dont le paramètre vérifie cette inégalité.**

> [!PIEGE]
> Tester le signe de la dérivée seconde de chaque côté d'un zéro. Au voisinage d'une racine double, le trinôme conserve le même signe et la convexité se maintient.

## Partie C

On combine les règles de dérivation avec la croissance comparée et le signe d'un trinôme. Le signe de $f$ sur la portion étudiée permet ensuite d'interpréter son intégrale comme une aire.

### Q1

> [!INDICATION]
> Faire apparaître le terme de plus haut degré du polynôme devant une expression qui admet une limite finie.

> [!INDICATION]
> Pour utiliser la limite de $t/\mathrm{e}^t$, chercher à écrire le quotient qui reste comme un carré, à un facteur constant près.

#### Solution

Pour $x>0$, on peut écrire

$$f(x)=\frac{x^2}{\mathrm{e}^x}\left(1+\frac{3}{x}+\frac{2}{x^2}\right)$$

Le facteur entre parenthèses tend vers 1. Par croissance comparée, $t/\mathrm{e}^t$ tend vers 0 quand $t$ tend vers $+\infty$. On l'applique avec $t=x/2$ dans l'expression suivante.

$$\frac{x^2}{\mathrm{e}^x}=4\left(\frac{x/2}{\mathrm{e}^{x/2}}\right)^2$$

Le premier facteur tend donc vers 0 et l'on conclut par produit.

$$\boxed{\lim_{x\to+\infty}f(x)=0}$$

> [!METHODE]
> Pour traiter une puissance au numérateur avec la croissance comparée de $\mathrm{e}^t$ et $t$, adapter l'argument de l'exponentielle avant d'élever le quotient à la puissance voulue.

### Q2a

> [!INDICATION]
> Appliquer la dérivation d'un produit et factoriser par l'exponentielle avant de regrouper les termes.

#### Solution

La règle du produit donne

$$f'(x)=(2x+3)\mathrm{e}^{-x}-(x^2+3x+2)\mathrm{e}^{-x}$$

$$\boxed{f'(x)=(-x^2-x+1)\mathrm{e}^{-x}}$$

### Q2b

> [!INDICATION]
> Isoler le facteur dont le signe varie. Utiliser ses racines et le signe de son coefficient dominant pour déterminer le signe sur chaque intervalle.

#### Solution

Comme $\mathrm{e}^{-x}>0$, le signe de $f'(x)$ est celui de $-x^2-x+1$. Son discriminant vaut 5 et ses racines sont

$$r_-=\frac{-1-\sqrt5}{2}$$

$$r_+=\frac{-1+\sqrt5}{2}$$

Le coefficient dominant est négatif. La dérivée $f'$ s'annule donc aux deux racines, est strictement positive entre elles et strictement négative à l'extérieur. Ainsi, la fonction $f$ est

- **strictement décroissante** sur $]-\infty\,;\,r_-]$, de $+\infty$ à $f(r_-)$,
- **strictement croissante** sur $[r_-\,;\,r_+]$, de $f(r_-)$ à $f(r_+)$,
- **strictement décroissante** sur $[r_+\,;\,+\infty[$, de $f(r_+)$ vers $0$.

Les ordonnées aux extremums peuvent se calculer sans développer les carrés. Pour une racine $r$ du trinôme, on a $r^2=1-r$. En substituant dans $f(r)$, on obtient

$$f(r_-)=(2-\sqrt5)\mathrm{e}^{-r_-}$$

$$f(r_+)=(2+\sqrt5)\mathrm{e}^{-r_+}$$

### Q3

> [!INDICATION]
> Factoriser le polynôme qui multiplie l'exponentielle et examiner le signe des facteurs pour $x\ge 0$.

#### Solution

On factorise le polynôme.

$$f(x)=(x+1)(x+2)\mathrm{e}^{-x}$$

Pour $x\ge 0$, les trois facteurs sont strictement positifs. **Ainsi, $f$ est strictement positive sur $[0\,;\,+\infty[$.**

### Q4

> [!INDICATION]
> S'appuyer sur le signe trouvé dans la question précédente pour exprimer l'aire par une intégrale.

> [!INDICATION]
> Calculer l'intégrale en évaluant la primitive fournie aux deux bornes, dans le bon ordre.

#### Solution

La fonction $f$ est positive sur $[0\,;\,\alpha]$. L'aire en unités d'aire est donc

$$\mathcal A(\alpha)=\int_0^\alpha f(x)\,\mathrm{d}x$$

La primitive donnée permet d'écrire

$$\mathcal A(\alpha)=F(\alpha)-F(0)$$

Comme $F(0)=-7$, on obtient

$$\boxed{\mathcal A(\alpha)=7-(\alpha^2+5\alpha+7)\mathrm{e}^{-\alpha}}$$

> [!METHODE]
> L'expression d'une aire se vérifie aux bornes confondues. Ici, la formule donne bien $\mathcal A(0)=0$. Lorsque $\alpha$ augmente, le domaine s'agrandit et l'aire est croissante.

## Bilan

- **Arbre et conditionnement** — Multiplier le long d'un chemin, puis ajouter les probabilités de chemins disjoints. Dans un quotient de conditionnement, identifier l'événement qui sert de référence.
- **Échantillonnage** — Traduire « au plus » par une probabilité cumulée et « au moins un » par un passage au complément. Pour appliquer Bienaymé-Tchebychev, centrer sur l'espérance et mettre le seuil d'écart au carré.
- **Suites et algorithmes** — Après un changement de suite, un minorant qui tend vers $+\infty$ permet de conclure par comparaison. Pour un algorithme de seuil, relier les variables au terme courant et vérifier la condition de sortie au premier rang convenable.
- **Géométrie dans l'espace** — Tester séparément l'intersection et les directions de deux droites. Une projection orthogonale sur un plan se ramène à l'intersection de ce plan et d'une droite de direction normale.
- **Analyse** — Une solution particulière et les solutions de l'équation homogène décrivent toute la famille. Pour trouver les points d'inflexion, repérer les changements de signe de la dérivée seconde. Pour une aire comprise entre une courbe au-dessus de l'axe et cet axe, évaluer une primitive aux deux bornes.
