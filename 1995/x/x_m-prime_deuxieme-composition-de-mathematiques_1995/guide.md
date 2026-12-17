# X M prime — Deuxième composition de mathématiques 1995 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème établit un critère de Lyapunov pour le système linéaire $X'=MX$. Pour une matrice réelle $M$, avoir toutes ses valeurs propres de partie réelle strictement négative équivaut à l'existence d'une forme quadratique définie positive dont la dérivée le long du système est une forme quadratique définie négative.

La partie I construit une base de l'espace des matrices symétriques complexes. La partie II détermine le spectre de l'opérateur qui intervient dans la dérivation des formes quadratiques. La partie III passe au système réel et démontre le critère dans les deux sens. Les outils principaux sont la lecture d'une matrice triangulaire, la compacité de la sphère unité et l'unicité pour un système différentiel linéaire.

Les Q1 à Q3 et la Q7 donnent des points d'entrée courts. Les Q4 à Q6 demandent surtout de tenir les indices et la convention sur la diagonale. Si ce calcul bloque, on peut traiter la Q7, la Q8a et la Q9 directement. Pour la Q8b, le résultat de la Q6 sert à résoudre une équation matricielle.

## Partie I

Une matrice symétrique complexe vérifie $B^{\mathsf T}=B$. La transposition échange les lignes et les colonnes. L'adjoint $B^*=\overline B^{\mathsf T}$ intervient dans le produit scalaire hermitien. Cette distinction explique le rôle des vecteurs conjugués dans la Q2.

### Q1

> [!INDICATION]
> Repérer les entrées qu'on peut choisir librement dans une matrice symétrique, puis compter celles de la diagonale et celles situées strictement au-dessus.

#### Solution

La symétrie impose $b_{ji}=b_{ij}$. Une matrice symétrique est donc entièrement déterminée par les coefficients $b_{ij}$ avec $i\le j$. Réciproquement, toute famille de tels coefficients définit une matrice symétrique en complétant la partie inférieure par transposition. L'application qui extrait ces coefficients est ainsi un isomorphisme vers un espace de coordonnées complexes. Les $N$ entrées diagonales et les $\binom N2$ entrées strictement au-dessus de la diagonale donnent

$$
\boxed{\dim_{\mathbb C} E=\frac{N(N+1)}2}
$$

### Q2

> [!INDICATION]
> Dans le produit d'une matrice de rang un par un vecteur, commencer par multiplier le facteur ligne par le vecteur colonne. Relier ce scalaire au produit hermitien.

> [!INDICATION]
> Pour tester la liberté, appliquer une combinaison nulle à chaque $\overline{v_k}$, puis lire ses coordonnées dans la base $(v_1,\ldots,v_N)$.

#### Solution

**a)** Pour $i\le j$, la définition est $B_{ij}=v_iv_j^{\mathsf T}+v_jv_i^{\mathsf T}$. L'orthonormalité signifie que $\overline{v_r}^{\mathsf T}v_k=\delta_{rk}$, où $\delta_{rk}$ vaut $1$ si $r=k$ et $0$ sinon. En conjuguant cette égalité, on obtient $v_r^{\mathsf T}\overline{v_k}=\delta_{rk}$. En multipliant la définition de $B_{ij}$ par $\overline{v_k}$, on trouve donc

$$
\boxed{B_{ij}\overline{v_k}=\delta_{jk}v_i+\delta_{ik}v_j}
$$

Si $k$ diffère des deux indices, le vecteur obtenu est nul. Lorsque $i=j=k$, les deux termes de la formule donnent chacun $v_i$.

**b)** Chaque $B_{ij}$ est symétrique, car ses deux termes sont transposés l'un de l'autre. Soit $C=\sum_{i\le j}c_{ij}B_{ij}$. Fixons $k\le\ell$. Si $k<\ell$, le seul terme pouvant donner une composante sur $v_\ell$ après application à $\overline{v_k}$ est celui d'indices $(k,\ell)$. Cette composante vaut $c_{k\ell}$. Si $k=\ell$, les deux termes de $B_{kk}$ contribuent et la composante vaut $2c_{kk}$.

Lorsque $C=0$, toutes ces composantes sont nulles et tous les coefficients $c_{ij}$ s'annulent. La famille est libre et son cardinal est la dimension trouvée à la Q1. **Les $B_{ij}$ forment donc une base de $E$.**

> [!METHODE]
> Choisir des vecteurs tests qui isolent les coefficients d'une combinaison linéaire. Ici, la base conjuguée $(\overline{v_k})$ donne des entrées adaptées aux facteurs lignes $v_i^{\mathsf T}$.

## Partie II

Dans une matrice d'endomorphisme, la colonne associée à un vecteur de base représente son image. Une matrice triangulaire inférieure apparaît donc lorsque chaque vecteur de base est envoyé dans l'espace engendré par lui et les vecteurs qui le suivent. Il faudra construire un ordre sur les couples d'indices pour appliquer ce principe à $\widehat M$.

### Q3

> [!INDICATION]
> Écrire la colonne $i$ de la matrice de $M^{\mathsf T}$ dans la base donnée. Comparer ensuite les polynômes caractéristiques de $M$ et de $M^{\mathsf T}$.

#### Solution

L'énoncé donne

$$
M^{\mathsf T}v_i=\sum_{j=i}^N \mu_{ij}v_j
$$

Le coefficient en position de ligne $j$ et de colonne $i$ est donc $\mu_{ij}$. Comme il est nul pour $j<i$, la matrice est triangulaire inférieure. Son polynôme caractéristique est

$$
\chi_{M^{\mathsf T}}(T)=\prod_{i=1}^N(T-\mu_{ii})
$$

Or $TI_N-M^{\mathsf T}=(TI_N-M)^{\mathsf T}$, et une matrice et sa transposée ont le même déterminant. **Les $\mu_{ii}$ énumèrent ainsi les valeurs propres de $M$, avec leurs multiplicités algébriques.** On pose $\lambda_i=\mu_{ii}$ pour la suite.

### Q4

> [!INDICATION]
> Calculer séparément les coordonnées issues de $M^{\mathsf T}B_{ij}$ et celles issues de $B_{ij}M$.

> [!INDICATION]
> Dans le second terme, transposer le produit $M^{\mathsf T}v_r$ pour exploiter les coefficients $\mu_{rj}$ donnés par le sujet.

#### Solution

On note $\widehat M(B)=M^{\mathsf T}B+BM$. D'après la Q2a,

$$
M^{\mathsf T}B_{ij}\overline{v_k}=\delta_{jk}M^{\mathsf T}v_i+\delta_{ik}M^{\mathsf T}v_j
$$

La composante de ce premier terme sur $v_\ell$ vaut donc $\delta_{jk}\mu_{i\ell}+\delta_{ik}\mu_{j\ell}$. Pour le second terme, la transposition renverse l'ordre des facteurs. En développant $M^{\mathsf T}v_r$ et en utilisant la relation d'orthonormalité de la Q2a, on obtient

$$
\begin{aligned}
v_r^{\mathsf T}M\overline{v_k} &= (M^{\mathsf T}v_r)^{\mathsf T}\overline{v_k} \\
&= \sum_{s=1}^N\mu_{rs}v_s^{\mathsf T}\overline{v_k} \\
&= \mu_{rk}
\end{aligned}
$$

On en déduit

$$
B_{ij}M\overline{v_k}=\mu_{jk}v_i+\mu_{ik}v_j
$$

La composante de ce second terme sur $v_\ell$ vaut $\delta_{i\ell}\mu_{jk}+\delta_{j\ell}\mu_{ik}$. La composante totale est donc

$$
\boxed{X_{ijk\ell}=\delta_{jk}\mu_{i\ell}+\delta_{ik}\mu_{j\ell}+\delta_{i\ell}\mu_{jk}+\delta_{j\ell}\mu_{ik}}
$$

> [!PIEGE]
> La transposition employée pour transformer $v_r^{\mathsf T}M$ en $(M^{\mathsf T}v_r)^{\mathsf T}$ laisse chaque scalaire $\mu_{rs}$ inchangé. Le conjugué porte sur le vecteur $\overline{v_k}$, conformément à l'énoncé.

### Q5

> [!INDICATION]
> Pour **a)**, utiliser la base de la Q2 et retrouver un coefficient de la décomposition en appliquant la matrice à $\overline{v_k}$.

> [!INDICATION]
> Pour **b)**, développer les produits de rang un en regroupant les termes transposés. Regarder comment chaque terme peut changer un indice du couple $(i,j)$.

#### Solution

**a)** Pour $B_{ij}$ symétrique, la transposition de $M^{\mathsf T}B_{ij}$ donne $B_{ij}M$, et celle de $B_{ij}M$ donne $M^{\mathsf T}B_{ij}$. La somme appartient à $E$. La Q2b fournit donc des coefficients uniques tels que

$$
\widehat M(B_{ij})=\sum_{k\le\ell}\alpha_{ijk\ell}B_{k\ell}
$$

Pour $k<\ell$, la composante sur $v_\ell$ de $\widehat M(B_{ij})\overline{v_k}$ est $\alpha_{ijk\ell}$. Pour $k=\ell$, la composante sur $v_k$ est $2\alpha_{ijkk}$, puisque $B_{kk}\overline{v_k}=2v_k$. Les deux cas se réunissent dans

$$
\boxed{\alpha_{ijk\ell}=\frac{X_{ijk\ell}}{1+\delta_{k\ell}}}
$$

**b)** Pour faciliter le développement, on pose aussi $B_{rs}=B_{sr}$ lorsque $r>s$. Les deux termes contenant $M^{\mathsf T}v_i$ se regroupent en

$$
(M^{\mathsf T}v_i)v_j^{\mathsf T}+v_j(M^{\mathsf T}v_i)^{\mathsf T}=\sum_{r=i}^N\mu_{ir}B_{rj}
$$

Les deux termes contenant $M^{\mathsf T}v_j$ se traitent de la même façon, ce qui donne

$$
\widehat M(B_{ij})=\sum_{r=i}^N\mu_{ir}B_{rj}+\sum_{r=j}^N\mu_{jr}B_{ir}
$$

Dans la première somme, la somme des indices de $B_{rj}$ vaut $r+j$. Elle est strictement supérieure à $i+j$ si $r>i$. Le terme $r=i$ donne $\mu_{ii}B_{ij}$. Dans la seconde somme, la somme $i+r$ est strictement supérieure à $i+j$ si $r>j$. Le terme $r=j$ donne $\mu_{jj}B_{ij}$. Réordonner les deux indices d'un $B_{rs}$ préserve leur somme. Par unicité des coordonnées, **un coefficient non nul apparaît seulement si $k+\ell>i+j$ ou si $(k,\ell)=(i,j)$**. Sur la diagonale,

$$
\boxed{\alpha_{ijij}=\mu_{ii}+\mu_{jj}}
$$

> [!PIEGE]
> En prenant $i=j$, la Q4 donne $X_{iiii}=4\mu_{ii}$. La Q5a divise ce coefficient par $2$, et l'on retrouve $\alpha_{iiii}=2\mu_{ii}$. Les deux contributions de la Q5b sont présentes même pour un couple à indices égaux.

### Q6

> [!INDICATION]
> Prendre la somme des indices comme premier critère de classement. Ajouter un critère qui distingue deux couples de même somme.

> [!INDICATION]
> Une fois la base ordonnée, placer un coefficient $\alpha_{ijk\ell}$ en identifiant le vecteur de départ et le vecteur dont on lit la coordonnée.

#### Solution

**a)** Soit $\mathcal I$ l'ensemble des couples $(i,j)$ avec $1\le i\le j\le N$. On compare d'abord $i+j$ et $k+\ell$. En cas d'égalité, on compare $i$ et $k$. Cela revient à prendre l'ordre lexicographique sur les clés $(i+j,i)$. Comme le premier indice et la somme déterminent le second, deux couples distincts ont des clés distinctes. L'ordre est total.

Si $(i,j)>(k,\ell)$ dans cet ordre, alors $k+\ell\le i+j$ et $(k,\ell)\ne(i,j)$. La Q5b donne **$\alpha_{ijk\ell}=0$**.

**b)** Dans la colonne de $B_{ij}$, le coefficient de la ligne $B_{k\ell}$ peut être non nul seulement si $(k,\ell)\ge(i,j)$. La matrice est donc triangulaire inférieure. Par la Q5b, le coefficient de sa diagonale associé à $(i,j)$ vaut $\mu_{ii}+\mu_{jj}$. Le déterminant de $TI-\widehat M$ dans cette base est le produit de ses coefficients diagonaux, soit

$$
\boxed{\chi_{\widehat M}(T)=\prod_{(i,j)\in\mathcal I}(T-\lambda_i-\lambda_j)}
$$

**Les valeurs propres de $\widehat M$ sont les sommes $\lambda_i+\lambda_j$ pour $i\le j$.** Si plusieurs couples donnent la même valeur, chacun contribue à la multiplicité algébrique.

> [!METHODE]
> Un indice numérique qui ne diminue jamais dans les images des vecteurs de base suggère un ordre de triangularisation. Ici, l'image de $B_{ij}$ ne contient aucun autre $B_{k\ell}$ de même somme d'indices. On peut donc départager ces ex æquo par n'importe quel ordre.

## Partie III

On travaille avec $M$ réelle et avec $E_0$, l'espace réel des matrices symétriques réelles. Pour $B\in E_0$, la forme quadratique $Q_B(x)=x^{\mathsf T}Bx$ est continue et homogène de degré deux. La positivité définie signifie qu'elle est strictement positive en tout vecteur non nul. Sur la sphère unité, la compacité transforme cette condition ponctuelle en une borne inférieure strictement positive.

### Q7

> [!INDICATION]
> Dériver $X(t)^{\mathsf T}BX(t)$ en faisant jouer la règle du produit sur les deux facteurs qui dépendent du temps.

#### Solution

Écrivons $X(t)=X(M,a,t)$. Par définition, $X'=MX$ et $X(0)=a$. Quand on transpose la dérivée $X'$, on obtient $X^{\mathsf T}M^{\mathsf T}$. En dérivant les deux facteurs variables,

$$
\begin{aligned}
\frac{d}{dt}Q_B(X(t)) &= X'(t)^{\mathsf T}BX(t)+X(t)^{\mathsf T}BX'(t) \\
&= X(t)^{\mathsf T}(M^{\mathsf T}B+BM)X(t)
\end{aligned}
$$

La matrice entre les deux facteurs $X(t)$ est symétrique et vaut $\widehat M(B)$. D'où

$$
\boxed{\frac{d}{dt}Q_B(X(t))=Q_{\widehat M(B)}(X(t))}
$$

### Q8

> [!INDICATION]
> Pour **a)**, suivre la valeur de $Q_B$ le long d'une solution issue d'un vecteur non nul. Comparer sa valeur initiale à sa limite et examiner le signe de sa dérivée au temps initial.

> [!INDICATION]
> Pour **b)**, utiliser la Q6 pour résoudre l'équation dans $E$. Vérifier ensuite que la conjugaison fournit une solution de la même équation.

#### Solution

**a)** On utilise le fait admis dans cette question. Lorsque toutes les valeurs propres de $M$ ont une partie réelle strictement négative, $X(M,a,t)$ tend vers $0$ quand $t$ tend vers $+\infty$. Supposons $\widehat M(B)$ définie négative et fixons un vecteur $a\ne0$. Posons $f(t)=Q_B(X(M,a,t))$. Par la Q7, $f'(t)\le0$ pour tout $t\ge0$. Par continuité de $Q_B$, la limite de $f$ vaut $Q_B(0)=0$. Une fonction décroissante est supérieure ou égale à sa limite, donc $f(t)\ge0$.

Au temps initial, $f'(0)=Q_{\widehat M(B)}(a)<0$. Il existe donc $s>0$ tel que $f(s)<f(0)$. Puisque $f(s)\ge0$, on a $Q_B(a)=f(0)>0$. Le choix de $a\ne0$ était arbitraire, donc **$B$ est définie positive**.

**b)** Chaque valeur propre de $\widehat M$ est, d'après la Q6, une somme de deux valeurs propres de $M$. Sa partie réelle est donc strictement négative. Ainsi $0$ est absent du spectre de $\widehat M$, ce qui entraîne son inversibilité sur $E$. Il existe une unique matrice $B\in E$ telle que

$$
\widehat M(B)=-I_N
$$

Comme $M$ est réelle, on a $\widehat M(\overline B)=\overline{\widehat M(B)}$. Le second membre $-I_N$ est réel. La matrice $\overline B$ est encore symétrique et vérifie la même équation dans $E$. L'unicité impose $\overline B=B$, donc $B$ est réelle et appartient à $E_0$. Comme $Q_{-I_N}(x)=-\|x\|^2$, la partie **a)** assure que **$B$ est définie positive**.

> [!METHODE]
> Pour montrer qu'une solution complexe d'une équation à coefficients réels est réelle, conjuguer l'équation puis invoquer l'unicité. Ici, le calcul spectral fournit précisément cette unicité.

### Q9

> [!INDICATION]
> Pour **a)**, les deux formes ont le même degré d'homogénéité. À quel ensemble compact peut-on ramener la recherche d'une constante valable pour tous les vecteurs ?

> [!INDICATION]
> Pour **b)**, utiliser la Q7, puis appliquer un facteur intégrant à l'inégalité différentielle. Revenir à la norme de $X$ par une borne inférieure sur $Q_B$.

> [!INDICATION]
> Pour **c)**, partir d'une solution complexe associée à un vecteur propre. Exprimer ses parties réelle et imaginaire comme des trajectoires du système réel.

#### Solution

**a)** On suppose $B$ définie positive et $\widehat M(B)$ définie négative. Sur la sphère unité $S=\{x\in\mathbb R^N:\|x\|=1\}$, posons

$$
R(x)=\frac{-Q_{\widehat M(B)}(x)}{Q_B(x)}
$$

Le dénominateur et le numérateur y sont strictement positifs, de sorte que $R$ est continue et strictement positive sur $S$. La sphère est non vide puisque $N\ge1$, et compacte en dimension finie. La fonction $R$ y atteint un minimum $k>0$. Pour $x\ne0$, appliquer la borne à $x/\|x\|$ et multiplier par $\|x\|^2$ redonne l'inégalité pour $x$, par homogénéité. En $0$, les deux formes s'annulent. Finalement, pour tout $x\in\mathbb R^N$,

$$
\boxed{kQ_B(x)\le -Q_{\widehat M(B)}(x)}
$$

**b)** Fixons $a\in\mathbb R^N$ et reprenons $f(t)=Q_B(X(M,a,t))$. Les résultats de la Q7 et de **a)** donnent

$$
f'(t)\le -kf(t)
$$

La dérivée de $t\mapsto e^{kt}f(t)$ est $e^{kt}(f'(t)+kf(t))$, qui est négative ou nulle. En comparant la valeur au temps $t\ge0$ à la valeur en $0$, on trouve

$$
f(t)\le e^{-kt}Q_B(a)
$$

Sur la sphère unité, $Q_B$ atteint un minimum $m>0$. L'homogénéité donne $m\|x\|^2\le Q_B(x)$ sur tout $\mathbb R^N$. En appliquant cette borne à la trajectoire, on obtient

$$
\|X(M,a,t)\|^2\le \frac{Q_B(a)}{m}e^{-kt}
$$

Le membre de droite tend vers $0$. **Toute solution issue d'un vecteur réel tend donc vers $0$ lorsque $t\to+\infty$.**

**c)** Soit $z\in\mathbb C^N$ un vecteur propre non nul de valeur propre $\lambda$. La fonction $Z(t)=e^{\lambda t}z$ vérifie le système complexe,

$$
Z'(t)=MZ(t)
$$

Écrivons $z=u+iv$ avec $u,v$ réels. Comme les coefficients de $M$ sont réels, prendre la partie réelle ou imaginaire commute avec l'action de $M$. Les fonctions $\operatorname{Re}Z$ et $\operatorname{Im}Z$ résolvent ainsi le système réel, de conditions initiales respectives $u$ et $v$. Par unicité, ce sont les trajectoires $X(M,u,\cdot)$ et $X(M,v,\cdot)$. D'après **b)**, elles tendent toutes deux vers $0$, donc $Z(t)$ tend vers $0$ dans $\mathbb C^N$. Or

$$
\|Z(t)\|=e^{(\operatorname{Re}\lambda)t}\|z\|
$$

Puisque $\|z\|>0$, l'exponentielle tend vers $0$ seulement si $\operatorname{Re}\lambda<0$. **Toutes les valeurs propres de $M$ sont donc de partie réelle strictement négative.**

> [!METHODE]
> Pour passer d'une dissipation quadratique à une décroissance exponentielle de la norme, établir d'abord une inégalité différentielle pour l'énergie. Le minimum de l'énergie sur la sphère permet ensuite de contrôler la norme de l'état.

### Q10

> [!INDICATION]
> Essayer $B=I_2$ et une matrice triangulaire dont les deux entrées diagonales sont strictement négatives. Faire varier le coefficient au-dessus de la diagonale et tester la forme associée à $M^{\mathsf T}+M$ sur un vecteur aux deux coordonnées égales.

#### Solution

Pour rendre le choix explicite, considérons

$$
M_c=\begin{pmatrix}-1&c\\0&-1\end{pmatrix}
$$

La diagonale donne la valeur propre $-1$ de multiplicité algébrique $2$, quelle que soit la valeur réelle de $c$. Fixons $B=I_2$, définie positive. La matrice associée est

$$
\widehat{M_c}(B)=\begin{pmatrix}-2&c\\c&-2\end{pmatrix}
$$

En prenant $u=(1,1)^{\mathsf T}$, le produit quadratique donne

$$
Q_{\widehat{M_c}(B)}(u)=2c-4
$$

Pour **$M=M_3$ et $B=I_2$**, cette valeur vaut $2$. Ainsi la forme associée à $\widehat M(B)$ prend une valeur strictement positive, et $\widehat M(B)$ n'est pas définie négative.

## Bilan

- Construire une base de matrices en exploitant leur action sur des vecteurs tests. La Q2 adapte ces tests au produit hermitien et explique le facteur qui apparaît sur la diagonale en Q5.
- Pour triangulariser un opérateur, chercher un ordre dans lequel les termes des images progressent. Ici, la somme des indices fournit cet ordre et la diagonale fournit les valeurs propres de $\widehat M$.
- Relier l'algèbre à la dynamique en dérivant une forme quadratique le long de la trajectoire. Dans un sens, résoudre $\widehat M(B)=-I_N$ et établir la positivité de $B$. Dans l'autre, obtenir une décroissance exponentielle puis examiner les trajectoires issues des vecteurs propres complexes.

Pour retravailler le sujet, refaire la Q5 pour $i=j$, démontrer les deux bornes sur la sphère en Q9 et retrouver le contre-exemple de la Q10 en faisant varier un seul coefficient.
