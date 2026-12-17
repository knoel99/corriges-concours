# B/L · Mathématiques · 20 juin 2023 · Planche 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pour l’algèbre, garder séparés les espaces fixés et ceux où le signe est changé. La formule de conjugaison évite de calculer la matrice du premier opérateur. Pour la série, noter explicitement les bornes du bloc avant de décaler les indices.

## Exercice 1 · Deux symétries conjuguées

Dans $\mathbb R^3$, posons $p=(1,-1,0)$, $q=(0,1,-1)$, $P=\operatorname{Vect}(p,q)$ et $D=P^\perp$. La symétrie $f$ fixe $D$ et change le signe de tout vecteur de $P$. Sa matrice canonique est $M$.

### Question 1.1a

> [!INDICATION]
> Examiner les première et dernière coordonnées dans une relation linéaire entre les deux générateurs.

#### Solution

La combinaison $sp+tq$ a pour coordonnées $(s,-s+t,-t)$. Elle est nulle seulement si $s=t=0$. Les deux vecteurs sont indépendants et engendrent $P$ par définition, donc en forment une base de deux éléments.

### Question 1.1b

> [!INDICATION]
> Traduire par deux équations l’orthogonalité aux générateurs.

#### Solution

Il suffit d’être orthogonal à $p$ et $q$ pour être orthogonal à toutes leurs combinaisons. Les produits scalaires donnent $x-y=0$ et $y-z=0$. On a donc $D=\{(t,t,t)\mid t\in\mathbb R\}$, engendré librement par $d=(1,1,1)$.

### Question 1.2a

> [!INDICATION]
> Comparer $g(v)$ et $v$ en faisant apparaître une forme linéaire commune aux trois coordonnées de la différence.

#### Solution

En multipliant la matrice du sujet par $v=(x,y,z)$, on lit que $g(v)-v=-2(x-y-z)(1,-1,1)$. Avec $\ell(v)=x-y-z$ et $b=(1,-1,1)$, on a $\ell(b)=1$. Chaque $v$ s’écrit alors $(v-\ell(v)b)+\ell(v)b$. Le premier terme est dans $\ker\ell$, que $g$ fixe, tandis que $g(b)=-b$. Ces deux sous-espaces sont supplémentaires car $\ell(b)=1$. L’action décrite est exactement celle d’une symétrie.

### Question 1.2b

> [!INDICATION]
> Reconnaître la symétrie initiale après un changement de coordonnées réalisé par l’involution g.

#### Solution

La composition $h=g\circ f\circ g$ donne $h^2=g\circ f\circ g^2\circ f\circ g=\mathrm{Id}$. Pour en déduire qu’il s’agit d’une symétrie, décomposer $v$ en $v_+=(v+h(v))/2$ et $v_-=(v-h(v))/2$. Alors $h(v_+)=v_+$ et $h(v_-)=-v_-$. Les espaces correspondants ont une intersection nulle sur $\mathbb R$, et contiennent ainsi les deux composantes de tout $v$. Ce raisonnement utilise seulement l’involutivité de $f$ et $g$.

### Question 1.3a

> [!INDICATION]
> Identifier les espaces propres des valeurs $1$ et $-1$.

#### Solution

Les vecteurs laissés fixes satisfont $-2\ell(v)b=0$, donc $x-y-z=0$. Ils forment le plan $E$ de base $((1,1,0),(1,0,1))$. Si $g(v)=-v$, la même formule donne $v=\ell(v)b$. Réciproquement tout multiple de $b$ est envoyé sur son opposé. Ainsi $F=\operatorname{Vect}(1,-1,1)$.

### Question 1.3b

> [!INDICATION]
> Appliquer h aux images par g des deux espaces propres de f.

#### Solution

Pour $v\in D$, on a $f(v)=v$, donc $h(g(v))=g(f(v))=g(v)$. Pour $v\in P$, on a $f(v)=-v$, donc $h(g(v))=-g(v)$. Puisque $g$ est un isomorphisme et que $D\oplus P=\mathbb R^3$, leurs images restent supplémentaires. Il suffit de transformer les bases. On calcule $g(1,1,1)=(3,-1,3)$, $g(1,-1,0)=(-3,3,-4)$ et $g(0,1,-1)=(0,1,-1)$. Le premier vecteur engendre $E'$, et les deux derniers forment une base de $F'$.

## Exercice 2 · Blocs dyadiques et convergence

La suite $(u_n)_{n\ge1}$ est positive, décroissante et tend vers zéro. On regroupe ensuite les termes entre deux puissances de deux successives.

### Question 2.1

> [!INDICATION]
> Prendre deux puissances réciproques de n de part et d’autre du seuil usuel.

#### Solution

Un exemple de convergence est $u_n=1/n^2$. Un exemple de divergence est la suite harmonique $u_n=1/n$. Toutes deux décroissent vers zéro avec des termes positifs.

### Question 2.2

> [!INDICATION]
> Noter les deux bornes incluses du bloc et contrôler la jonction avec le suivant.

#### Solution

De $2^k$ à $2^{k+1}-1$ inclus, il y a $2^{k+1}-2^k=2^k$ entiers. Le premier bloc commence à $1$ et chaque nouveau bloc commence une unité après la fin du précédent. Le dernier, d’indice $N-1$, finit à $2^N-1$. On choisit donc $p=0$ et $q=N-1$.

![Les quatre premiers blocs de la série contiennent successivement 1, 2, 4 et 8 termes.](figures/blocs-dyadiques.svg)

### Question 2.3

> [!INDICATION]
> Encadrer tous les termes d’un bloc par son premier terme et le premier terme du bloc suivant.

#### Solution

Dans le bloc $k$, chacun des $2^k$ termes est au plus $u_{2^k}$ et au moins $u_{2^{k+1}}$ par décroissance. Multiplier ces deux bornes par $2^k$ et additionner sur les blocs. La borne supérieure devient $\sum_{k=0}^{N-1}2^ku_{2^k}$. Pour la borne inférieure, $2^ku_{2^{k+1}}=(1/2)2^{k+1}u_{2^{k+1}}$. Le changement d’indice conduit à $(1/2)\sum_{j=1}^N2^ju_{2^j}$.

### Question 2.4

> [!INDICATION]
> Calculer exactement le terme condensé $2^ku_{2^k}$ avant d’utiliser l’encadrement.

#### Solution

Le dénominateur $n(\ln(2n))^\beta$ est positif, croissant et tend vers l’infini, donc les hypothèses s’appliquent. Au rang $2^k$, l’identité $\ln(2^{k+1})=(k+1)\ln2$ donne $2^ku_{2^k}=1/[(k+1)^\beta(\ln2)^\beta]$. Les deux côtés de l’encadrement sont donc des sommes partielles, à facteur constant et décalage d’indice près, de la série de Riemann d’exposant $\beta$. Si $\beta>1$, le majorant reste borné. Chaque somme partielle ordinaire est plus petite qu’une somme atteignant un rang $2^N-1$ assez grand, d’où convergence par croissance. Si $\beta\le1$, le minorant diverge et entraîne avec lui ces sommes partielles. Cela prouve les deux sens.

## Bilan

Transporter les espaces propres par un isomorphisme suffit à déterminer la symétrie conjuguée. Dans la série positive, le groupement en blocs conserve la somme et fait apparaître une série de Riemann de terme explicite.
