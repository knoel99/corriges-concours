# B/L · Mathématiques · 15 juin 2023 · Planche 1 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Une variable de loi exponentielle

Les trois questions sont indépendantes. La variable $X$ suit la loi exponentielle de taux 2, de densité $2e^{-2x}$ pour $x\ge0$ et nulle ailleurs.

### Question 1.1

Pour un taux $\lambda>0$, les deux moments demandés sont $1/\lambda$ et $1/\lambda^2$. Ici $\mathbb E(X)=1/2$ et $\operatorname{Var}(X)=1/4$.

### Question 1.2

L’inégalité est $(X-1)(X-3)\ge0$. Puisque $X\ge0$ presque sûrement, les deux intervalles à retenir sont $[0,1]$ et $[3,+\infty[$. La loi exponentielle étant continue,
$$
\mathbb P(4X\le X^2+3)=1-e^{-2}+e^{-6}.
$$

### Question 1.3

Posons $I=\int_0^\infty e^{-2x}\sin x\,dx$ et $J=\int_0^\infty e^{-2x}\cos x\,dx$. Ces intégrales convergent absolument par comparaison à $e^{-2x}$. Une intégration par parties donne $I=J/2$. Une seconde, appliquée à $J$ en intégrant de nouveau l’exponentielle, donne $J=1/2-I/2$. Les termes de bord à l’infini s’annulent. Ainsi $I=1/4-I/4$, soit $I=1/5$. La densité comporte le facteur 2, donc $\mathbb E(\sin X)=2I=2/5$.

## Exercice 2 · Puissances de matrices à deux coefficients

Pour $n\ge1$, $E$ désigne l’ensemble des matrices réelles de taille $n+1$ dont les coefficients diagonaux valent tous $a$ et les autres tous $b$. À partir de 2.3a, chaque ligne de $M$ a une somme égale à 1 et ses coefficients sont positifs ou nuls.

### Question 2.1

Notons $I$ l’identité de taille $n+1$, $J$ la matrice dont tous les coefficients valent 1, et $K=J-I$. Toute matrice du sujet s’écrit $aI+bK$, donc $E=\operatorname{Vect}(I,K)$. Si $\alpha I+\beta K=0$, la lecture d’un coefficient diagonal donne $\alpha=0$, puis celle d’un coefficient hors diagonale donne $\beta=0$ car $n+1\ge2$. C’est un sous-espace de dimension 2, de base $(I,K)$.

### Question 2.2

Au rang zéro, $M^0=I$ donc $a_0=1$, $b_0=0$. Si $M^k$ a la forme voulue, le produit $M^kM$ donne
$$
a_{k+1}=a_ka_1+nb_kb_1,\qquad
b_{k+1}=a_kb_1+b_ka_1+(n-1)b_kb_1.
$$
Dans une case diagonale, un seul produit utilise les deux coefficients diagonaux. Hors diagonale, deux indices distincts fournissent les deux termes mixtes. Les formules ne dépendent que du type de case. La récurrence prouve $M^k\in E$ pour tout $k\ge0$.

### Question 2.3a

En soustrayant, il reste $a_{k+1}-b_{k+1}=a_k(a_1-b_1)-b_k(a_1-b_1)=(a_k-b_k)(a_1-b_1)$. Avec $a_0-b_0=1$, cela donne $a_k-b_k=(a_1-b_1)^k$ pour tout $k\ge1$.

### Question 2.3b

Écrivons $a_1=1-nb_1$, avec $0\le b_1\le1/n$. Alors $d=a_1-b_1=1-(n+1)b_1\in[-1/n,1]$. Si $|d|<1$, $a_k-b_k=d^k\to0$. Les deux exceptions sont $d=1$, soit $(a_1,b_1)=(1,0)$, et $d=-1$, possible seulement si $n=1$ et $(a_1,b_1)=(0,1)$. Dans le premier cas l’écart reste égal à 1, dans le second il alterne entre $1$ et $-1$.

### Question 2.4a

Pour le vecteur colonne $\mathbf1$ de coordonnées toutes égales à 1, $M\mathbf1=(a_1+nb_1)\mathbf1=\mathbf1$. Ainsi $M^k\mathbf1=\mathbf1$, y compris au rang zéro. Or $M^k\mathbf1=(a_k+nb_k)\mathbf1$. Donc $a_k+nb_k=1$ à tout rang.

### Question 2.4b

Des égalités $a_k+nb_k=1$ et $a_k-b_k=d^k$ on tire, pour $k\ge1$,
$$
 b_k=\frac{1-d^k}{n+1},\qquad a_k=\frac{1+nd^k}{n+1}.
$$
Pour $|d|<1$, les deux coefficients tendent vers $1/(n+1)$ et $M^k\to J/(n+1)$. Pour $d=1$, $M^k=I$ pour tout $k$. Pour $d=-1$, $n=1$ et $M$ échange les deux coordonnées. Les puissances paires valent $I$ et les impaires valent $M$, donc il n’y a pas de limite.

![Écart entre coefficients diagonaux et hors diagonale au rang k. Les points représentent les puissances de quatre raisons possibles.](figures/ecarts-des-coefficients.svg)
