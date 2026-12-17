# B/L · Mathématiques · 26 juin 2023 · Planche 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pour la première partie, transformer les évaluations en un petit système et relire chaque vecteur propre comme une fonction. Pour la seconde, marquer les trois zéros sur la courbe avant de tracer une horizontale. Le rapport précise que le passage à la limite de la récurrence devait être justifié.

## Exercice 1 · La dérivée seconde sur trois fonctions

L’espace $E$ est engendré par les trois fonctions $1$, $x\mapsto\sin x$ et $x\mapsto\sin^2x$. Pour $g(x)=a+b\sin x+c\sin^2x$, on travaille sur les coordonnées $(a,b,c)$.

### Question 1.1

> [!INDICATION]
> Choisir des arguments pour lesquels le sinus vaut successivement zéro, un et moins un.

#### Solution

Pour distinguer les trois coefficients, évaluons d’abord en $0$, ce qui isole $a$. En $\pi/2$ et en $-\pi/2$, on obtient respectivement $a+b+c$ et $a-b+c$. Si ces valeurs sont nulles avec $a=0$, leur différence impose $b=0$, et l’une des deux impose $c=0$. La famille génératrice est donc une base de $E$.

### Question 1.2

> [!INDICATION]
> Lire les colonnes sur les images des vecteurs canoniques, puis exploiter la forme triangulaire.

#### Solution

Les images de la base canonique sont $(0,0,0)$, $(0,-1,0)$ et $(2,0,-4)$, d’où une matrice triangulaire de diagonale $0,-1,-4$. Les deux premiers vecteurs canoniques sont propres pour $0$ et $-1$. Pour $-4$, l’égalité $2c=-4a$ impose $c=-2a$ et $-b=-4b$ impose $b=0$. On choisit $(1,0,-2)$. Les trois valeurs propres sont distinctes et les trois vecteurs propres constituent une base.

### Question 1.3

> [!INDICATION]
> Calculer la dérivée seconde du carré du sinus en l’écrivant comme une fonction de cosinus du double angle.

#### Solution

Les deux premières dérivées secondes sont $1''=0$ et $(\sin x)''=-\sin x$. La troisième fonction a pour dérivée $\sin(2x)$, puis pour dérivée seconde $2\cos(2x)=2-4\sin^2x$. Par linéarité de la dérivation, les coordonnées de $g''$ dans la même base sont $(2c,-b,-4c)$. La dérivation seconde préserve donc $E$.

### Question 1.4

> [!INDICATION]
> Comparer séparément les coefficients de la fonction constante, du sinus et de son carré.

#### Solution

Grâce à la question 3, $g''+2g=(2a+2c)+b\sin x-2c\sin^2x$. L’annulation identique et la question 1 donnent les trois équations. Le dernier coefficient impose $c=0$, le premier impose alors $a=0$, et le second donne $b=0$. La fonction nulle convient en retour.

### Question 1.5

> [!INDICATION]
> Identifier l’opérateur sur les fonctions dont la matrice a déjà été obtenue.

#### Solution

Associer à chaque fonction de $E$ ses trois coefficients donne un isomorphisme avec $\mathbb R^3$. Sous cet isomorphisme, appliquer deux dérivations revient à appliquer la matrice de la question 2. Sa base propre se lit comme une base de fonctions $1,\sin x,\cos(2x)$, de valeurs propres $0,-1,-4$. L’équation de la question 4 demande $g''=-2g$. L’absence de $-2$ dans cette liste explique l’unicité de la solution nulle.

## Exercice 2 · Un polynôme cubique et une récurrence

Fixons un réel $b$ entre $0$ et $1$ strictement. Le polynôme est $p(x)=x(x-b)(1-x)$. Dans ce second exercice, $\alpha$ et $\beta$ désignent ses deux points critiques.

### Question 2.1

> [!INDICATION]
> Utiliser les trois zéros déjà affichés dans la forme factorisée.

#### Solution

Les facteurs de $p$ donnent les trois racines distinctes $0,b,1$. Le polynôme est continu et dérivable. Le théorème de Rolle s’applique entre les deux premières racines et entre les deux dernières, d’où un point critique dans chacun des deux intervalles ouverts. Le coefficient dominant de $p$ vaut $-1$, donc $p'$ est de degré deux et ne peut en avoir davantage.

### Question 2.2

> [!INDICATION]
> Reporter les zéros, les positions des deux points critiques et les limites aux deux infinis.

#### Solution

À gauche, le terme dominant $-x^3$ conduit vers $+\infty$, et à droite vers $-\infty$. Le signe des trois facteurs place la courbe sous l’axe sur $(0,b)$ et au-dessus sur $(b,1)$. Les racines de la dérivée et son coefficient dominant négatif montrent qu’elle décroît, puis croît, puis décroît. Le dessin indique le minimum de la première vallée en $\alpha$ et le maximum en $\beta$.

![Pour b égal à 1/2, la courbe présente un minimum en α et un maximum en β, séparés par la racine b.](figures/polynome-cubique.svg)

### Question 2.3

> [!INDICATION]
> Couper la courbe en ses trois branches strictement monotones, puis distinguer le signe du niveau choisi.

#### Solution

Les branches extérieures ont respectivement pour images $[p(\alpha),+\infty[$ et $]-\infty,p(\beta)]$, et la branche centrale couvre $[p(\alpha),p(\beta)]$. Un niveau strictement compris entre les deux extrêmes est donc atteint une seule fois à l’intérieur de chaque branche. Pour préciser les positions, utiliser les passages au niveau zéro. Si $u<0$, les trois intersections se situent dans $(0,\alpha)$, $(\alpha,b)$ et $(1,+\infty)$. Si $u>0$, elles se situent dans $(-\infty,0)$, $(b,\beta)$ et $(\beta,1)$. Au niveau $u=0$, on retrouve exactement les trois zéros $0,b,1$.

### Question 2.4

> [!INDICATION]
> Factoriser le terme suivant par le terme courant et encadrer le facteur restant.

#### Solution

La négativité de $p(y)$ sur $(0,b)$ assure que l’on descend, mais il faut encore vérifier que l’on ne passe pas sous zéro. Écrire $y_{n+1}=y_n[1-(b-y_n)(1-y_n)]$. Si $y_n\in(0,b)$, le produit soustrait se trouve strictement entre zéro et un, donc le nouveau terme est strictement compris entre zéro et $y_n$. Comme $y_0$ est dans cet intervalle, la récurrence s’applique à tous les rangs.

### Question 2.5

> [!INDICATION]
> Une fois la convergence établie, utiliser la continuité puis exclure deux racines par la borne sur le terme initial.

#### Solution

La décroissance et la borne inférieure assurent l’existence d’une limite réelle $\ell$. On sait même $0\le\ell\le y_0<b$. Dès lors $y_{n+1}\to\ell$ et $p(y_n)\to p(\ell)$ par continuité du polynôme. L’égalité de récurrence impose $p(\ell)=0$. Des trois zéros de $p$, seul $0$ appartient à $[0,y_0]$, donc $y_n\to0$.

## Bilan

L’isomorphisme entre fonctions et triplets de coefficients rend la dérivation seconde accessible à l’algèbre linéaire. Pour la récurrence, l’invariance et la décroissance établissent l’existence de la limite avant que la continuité du polynôme permette de la calculer.
