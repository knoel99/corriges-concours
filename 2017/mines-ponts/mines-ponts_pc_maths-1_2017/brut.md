# Mines-Ponts PC — Maths 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, étudie une marche aléatoire dans un labyrinthe de cinq salles. Les 24 questions conduisent de la récurrence sur les lois de position à un résultat de convergence pour les moyennes de puissances d'une matrice stochastique, puis à l'unicité de la loi stationnaire.

Les traits du schéma manquent dans l'extraction. Le graphe compatible avec l'exemple de la salle 2 et la loi dont la stationnarité est à vérifier en Q4 est le suivant : la salle 1 communique avec chacune des quatre autres, et celles-ci sont reliées suivant le cycle $2$–$3$–$4$–$5$–$2$. La reconstitution est justifiée dans la revue.

## Partie I — Premiers pas

### Q1
#### Solution

Notons $x_j(k)=\mathbb P(S_k=j)$ et $b_{ij}$ la probabilité de transition de la salle $j$ vers la salle $i$. La formule des probabilités totales, appliquée suivant la position à l'instant $k$, donne
$$\mathbb P(S_{k+1}=1)=\sum_{j=1}^5 b_{1j}x_j(k).$$

On ne peut pas rester en salle 1. De chacune des quatre autres salles, un tube sur trois mène en salle 1. Ainsi,
$$\boxed{\mathbb P(S_{k+1}=1)=\frac{x_2(k)+x_3(k)+x_4(k)+x_5(k)}{3}}$$

### Q2
#### Solution

La colonne $j$ de $B$ donne la loi du prochain emplacement pour un départ de la salle $j$. Ses coefficients non nuls valent $1/4$ si $j=1$, et $1/3$ sinon. En les plaçant aux lignes des salles voisines, on obtient
$$
B=\frac1{12}
\begin{pmatrix}
0&4&4&4&4\\
3&0&4&0&4\\
3&4&0&4&0\\
3&0&4&0&4\\
3&4&0&4&0
\end{pmatrix}.
$$

La formule des probabilités totales appliquée à chaque salle d'arrivée s'écrit donc
$$\boxed{X_{k+1}=BX_k}$$

### Q3
#### Solution

Soit $U=\begin{pmatrix}1&1&1&1&1\end{pmatrix}^{\mathsf T}$. La coordonnée $j$ de $B^{\mathsf T}U$ est la somme des coefficients de la colonne $j$ de $B$, soit 1. Ainsi $B^{\mathsf T}U=U$. Comme $U$ est non nul, **1 est valeur propre de $B^{\mathsf T}$, de vecteur propre associé $U$.**

### Q4
#### Solution

Notons $\pi=\frac1{16}\begin{pmatrix}4&3&3&3&3\end{pmatrix}^{\mathsf T}$ la loi initiale donnée. Si $d_j$ est le nombre de salles voisines de $j$, on a $\pi_j=d_j/16$. En notant $j\sim i$ lorsque les salles communiquent,
$$(B\pi)_i=\sum_{j\sim i}\frac{\pi_j}{d_j}.$$

Chacun des $d_i$ termes vaut $1/16$, donc $(B\pi)_i=\pi_i$. Ainsi $B\pi=\pi$ et, par récurrence à partir de $X_0=\pi$,
$$\boxed{X_k=\pi\text{ pour tout }k\in\mathbb N}$$

### Q5
#### Solution

L'événement $\{S_0=2\}$ est de probabilité non nulle. D'après la règle de déplacement, $\mathbb P(S_1=1\mid S_0=2)=1/3$, alors que, d'après Q4, $\mathbb P(S_1=1)=1/4$. **Les variables $S_0$ et $S_1$ ne sont pas indépendantes.**

## Partie II — Convergence dans $M_n(\mathbb R)$

Posons $K=\ker(u-I_E)$ et $F=\operatorname{Im}(u-I_E)$.

### Q6
#### Solution

Pour $x\in K$, on a $u^\ell(x)=x$ pour tout $\ell\geq 0$. Il en résulte que $r_k(x)=x$ pour tout $k\geq 1$, donc
$$\boxed{\lim_{k\to\infty}r_k(x)=x}$$

### Q7
#### Solution

Pour $x\in F$, choisissons $y\in E$ tel que $x=u(y)-y$. La somme est télescopique :
$$
\begin{aligned}
r_k(x)
&=\frac1k\sum_{\ell=0}^{k-1}\bigl(u^{\ell+1}(y)-u^\ell(y)\bigr)\\
&=\frac{u^k(y)-y}{k}.
\end{aligned}
$$

L'hypothèse de norme donne par itération $\|u^k(y)\|\leq\|y\|$. Par inégalité triangulaire, $\|r_k(x)\|\leq 2\|y\|/k$. Ainsi,
$$\boxed{\lim_{k\to\infty}r_k(x)=0_E}$$

### Q8
#### Solution

Pour $x\in K\cap F$, la suite $(r_k(x))$ a pour limite $x$ d'après Q6 et $0_E$ d'après Q7. L'unicité de la limite impose $x=0_E$. De plus, le théorème du rang appliqué à $u-I_E$ donne $\dim K+\dim F=\dim E$. Ainsi,
$$\boxed{E=\ker(u-I_E)\oplus\operatorname{Im}(u-I_E)}$$

### Q9
#### Solution

Écrivons de manière unique $x=a+b$, avec $a\in K$ et $b\in F$. Par linéarité, $r_k(x)=a+r_k(b)$, d'où $r_k(x)\to a$. Ainsi $p(x)=a$ : **$p$ est le projecteur sur $\ker(u-I_E)$ parallèlement à $\operatorname{Im}(u-I_E)$.**

### Q10
#### Solution

Appliquons Q9 à $u:X\mapsto AX$ sur $\mathbb R^n$, et notons $P$ la matrice du projecteur obtenu dans la base canonique. Pour tout vecteur $e_j$ de cette base,
$$R_ke_j\longrightarrow Pe_j.$$

Toutes les colonnes de $R_k$ convergent vers les colonnes correspondantes de $P$. Cela donne la convergence dans $M_n(\mathbb R)$, de dimension finie. Comme $p$ est un projecteur,
$$\boxed{\lim_{k\to\infty}R_k=P}$$
$$\boxed{P^2=P}$$

## Partie III — Matrices stochastiques

Ici, $U$ désigne la colonne de taille $n$ dont toutes les coordonnées valent 1. On note $\mathcal E$ l'ensemble des matrices stochastiques par lignes.

### Q11
#### Solution

La $i$-ième coordonnée de $AU$ est $\sum_{j=1}^n a_{ij}$. Ainsi, **les sommes des lignes valent toutes 1 si et seulement si $AU=U$.**

### Q12
#### Solution

Soient $A,C\in\mathcal E$. Les coefficients de $AC$ sont des sommes de produits de réels positifs ou nuls. De plus, $CU=U$ et $AU=U$ entraînent $(AC)U=U$. Ainsi $AC\in\mathcal E$ : **$\mathcal E$ est stable par produit.**

### Q13
#### Solution

Les conditions $a_{ij}\geq 0$ et $\sum_j a_{ij}=1$ définissent des fermés de $M_n(\mathbb R)$ par continuité des applications coordonnées et des sommes de coordonnées. Leur intersection $\mathcal E$ est donc fermée.

Si $A,C\in\mathcal E$ et $t\in[0,1]$, les coefficients de $tA+(1-t)C$ sont positifs ou nuls, et chaque somme de ligne vaut $t+(1-t)$, soit 1. **L'ensemble $\mathcal E$ est fermé et convexe.**

### Q14
#### Solution

Pour toute ligne $i$,
$$
\begin{aligned}
|(AX)_i|
&\leq\sum_{j=1}^n a_{ij}|x_j|\\
&\leq\|X\|_\infty\sum_{j=1}^n a_{ij}\\
&=\|X\|_\infty.
\end{aligned}
$$

En prenant le maximum sur $i$, on obtient
$$\boxed{\|AX\|_\infty\leq\|X\|_\infty}$$

### Q15
#### Solution

Posons $C=A^p$. Cette matrice est stochastique par Q12, et tous ses coefficients sont strictement positifs par hypothèse. Soit $X$ tel que $CX=X$. Choisissons $s$ tel que $x_s=\max_j x_j$. La somme de la ligne $s$ vaut 1 et $(CX)_s=x_s$, donc
$$\sum_{j=1}^n c_{sj}(x_s-x_j)=0.$$

Les termes sont positifs ou nuls, donc tous nuls. Comme chaque $c_{sj}$ est strictement positif, $x_j=x_s$ pour tout $j$. Réciproquement, $CU=U$. Par suite,
$$\boxed{\ker(A^p-I_n)=\operatorname{Vect}(U)}$$
et ce noyau est **de dimension 1**.

### Q16
#### Solution

Si $AX=X$, l'itération donne $A^pX=X$. Ainsi $\ker(A-I_n)$ est inclus dans la droite trouvée en Q15. Comme il contient $U$, on conclut que
$$\boxed{\ker(A-I_n)=\operatorname{Vect}(U)}$$

### Q17
#### Solution

$A^0=I_n$ est stochastique, et toutes les puissances positives de $A$ le sont par Q12. Leur moyenne $R_k$ est une combinaison convexe de matrices stochastiques. D'après Q13, **$R_k$ est stochastique pour tout $k\geq 1$.**

### Q18
#### Solution

Q14 permet d'appliquer Q9 et Q10 : $R_k$ converge vers le projecteur $P$ sur $\ker(A-I_n)$ parallèlement à $\operatorname{Im}(A-I_n)$. Son image est $\operatorname{Vect}(U)$ d'après Q16, donc son rang vaut 1. Enfin, $\mathcal E$ est fermé et contient tous les $R_k$. **La limite $P$ est donc stochastique et de rang 1.**

### Q19
#### Solution

Chaque colonne $Pe_j$ appartient à $\operatorname{Vect}(U)$ : écrivons $Pe_j=\lambda_j U$. Pour la ligne $L=\begin{pmatrix}\lambda_1&\cdots&\lambda_n\end{pmatrix}$, l'identification des colonnes donne
$$\boxed{P=UL}$$

Toute ligne de $P$ est alors égale à $L$. La stochasticité de $P$ montre que **$L$ est une ligne stochastique**.

### Q20
#### Solution

Puisque $\ker P=\operatorname{Im}(A-I_n)$, on a $P(A-I_n)=0$, soit
$$\boxed{PA=P}$$

Les lignes de $PA$ valent $LA$ et celles de $P$ valent $L$, donc $LA=L$.

Soit $M$ une ligne stochastique vérifiant $MA=M$. Alors $MA^\ell=M$ pour tout $\ell\geq 0$ et, en moyennant, $MR_k=M$. À la limite, $MP=M$. Or $MP=(MU)L$ et $MU=1$ par normalisation. Ainsi $M=L$ : **$L$ est l'unique ligne stochastique invariante par multiplication à droite par $A$.**

### Q21
#### Solution

On a $LA^p=L$. Choisissons $i_0$ tel que $\lambda_{i_0}>0$, ce qui est possible puisque $L$ est stochastique. Pour tout $j$,
$$
\begin{aligned}
\lambda_j
&=\sum_{i=1}^n\lambda_i(A^p)_{ij}\\
&\geq\lambda_{i_0}(A^p)_{i_0j}\\
&>0.
\end{aligned}
$$

**Tous les coefficients de $L$ sont strictement positifs.**

### Q22
#### Solution

Notons $F=\operatorname{Im}(A-I_n)$. Par Q8 et Q16, $\mathbb R^n=\operatorname{Vect}(U)\oplus F$. Ces deux sous-espaces sont stables par $A$ : pour $F$, cela résulte de $A(A-I_n)=(A-I_n)A$.

La restriction de $A$ à la première droite est l'identité. Sa restriction $D$ à $F$ n'admet pas 1 pour valeur propre, car un vecteur fixe de $D$ appartiendrait à $F\cap\ker(A-I_n)$, qui est nul. Dans une base adaptée à la somme directe, le polynôme caractéristique se factorise donc sous la forme
$$\chi_A(t)=(t-1)\chi_D(t).$$

Comme $\chi_D(1)\neq 0$, **1 est une valeur propre de multiplicité algébrique 1 de $A$.**

## Partie IV — Application au labyrinthe

### Q23
#### Solution

La matrice $A=B^{\mathsf T}$ est stochastique et $A^2$ est strictement positive coefficient par coefficient d'après l'énoncé. L'égalité $B\pi=\pi$ de Q4 donne $\pi^{\mathsf T}A=\pi^{\mathsf T}$. Par unicité en Q20, $L=\pi^{\mathsf T}$. Ainsi, **la limite cherchée est $P=U\pi^{\mathsf T}$**, soit
$$
P=\frac1{16}
\begin{pmatrix}
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3
\end{pmatrix}.
$$

### Q24
#### Solution

Soit $Y$ une loi initiale écrite en colonne. Pour que les lois soient toutes égales, il faut que la loi au premier pas soit encore $Y$, soit $BY=Y$. Cette condition est aussi suffisante, par la récurrence de Q2. Elle équivaut à $Y^{\mathsf T}A=Y^{\mathsf T}$. D'après Q20, l'unique ligne stochastique ayant cette propriété est $\pi^{\mathsf T}$. L'unique loi cherchée est donc
$$\boxed{Y=\frac1{16}\begin{pmatrix}4&3&3&3&3\end{pmatrix}^{\mathsf T}}$$

## Bilan

La moyenne des puissances conserve les vecteurs fixes et tend vers zéro sur l'image de $A-I_n$. Pour une matrice stochastique dont une puissance est strictement positive, le projecteur limite a pour image la droite des colonnes constantes ; ses lignes donnent l'unique loi stationnaire. Dans le labyrinthe, cette loi est proportionnelle au nombre de sorties de chaque salle et ne rend pas indépendantes deux positions successives.
