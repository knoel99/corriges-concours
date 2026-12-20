# HEC Option générale — Mathématiques I 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0c678872da531838438185ac0ad273f0d6f9873b#diff-56d28f0be3b70ee7a6ae0e3e91333b6cb69481da109228237d5fd37230206f97) |

## Présentation du sujet

Pourquoi commencer un problème de tirages par une étude de polynômes ? Le monôme $X^j$ va représenter un état de l’urne : « il y a $j$ boules rouges ». L’image de ce monôme par $f$ contient les deux états accessibles après un tirage, avec leurs probabilités pour coefficients. C’est ce lien qui fait servir un même calcul d’algèbre à l’étude de toutes les lois de $X_n$.

- **Partie I, Q1 à Q11.** On passe de la base des monômes à une base propre. Le point délicat est de déterminer les multiplicités de deux racines sans connaître les coefficients du polynôme. Pour les limites matricielles, on n’aura pas besoin de calculer une matrice de passage entière.
- **Partie II, Q12 à Q19.** La formule des probabilités totales donne la récurrence de la loi. Les moments se lisent ensuite de deux manières : dans les dérivées d’un polynôme ou dans le produit d’une ligne par une colonne. La dernière question demande la loi asymptotique, pas seulement ses moments.

**Organisation du travail.** Les calculs se font sans calculatrice. Fixer dès I.1 le sens des lignes et des colonnes évite de reprendre tous les produits de la fin. Si la recherche des polynômes propres bloque, II.1 et II.2 restent accessibles avec la seule action de $f$ sur les monômes. Réserver du temps à la seconde dérivation de II.2(c) et à la lecture des parités en II.4.

## Partie I

On travaille dans l’espace $E$ des polynômes réels de degré au plus $N$, de dimension $N+1$. Les indices de base commencent à $0$, aussi bien pour les monômes que pour les polynômes propres.

**1. Étude de l’application $f$**

### Q1
> [!INDICATION]
> Traiter la constante à part. Pour les autres monômes, dériver d’abord, puis regrouper les termes de même degré.

#### Solution

**I.1(a).** On part de $f(U)=XU-(X^2-1)U'/N$. La dérivée de $1$ est nulle, donc $f(1)=X$. Si $1\le j\le N$, le calcul est
$$\begin{aligned}
f(X^j)&=X^{j+1}-\frac jN(X^2-1)X^{j-1}\\
&=X^{j+1}-\frac jN X^{j+1}+\frac jN X^{j-1}.
\end{aligned}$$
Par conséquent,
$$\boxed{f(X^j)=\frac{N-j}{N}X^{j+1}+\frac jN X^{j-1}}$$
À l’autre extrémité, $j=N$, il ne reste que $X^{N-1}$.

### Q2
> [!INDICATION]
> La linéarité et la stabilité de l’espace sont deux propriétés différentes. Pour la stabilité, quel monôme pourrait faire dépasser le degré autorisé ?

#### Solution

**I.1(b).** La dérivation est linéaire ; la multiplication par $X$ ou par $X^2-1$ l’est également. Leur combinaison dans la définition de $f$ est donc linéaire.

Pour la stabilité, il suffit de tester les éléments d’une base de $E$. Si $j<N$, les monômes qui apparaissent dans $f(X^j)$ ont un degré au plus $j+1$, donc au plus $N$. Pour $j=N$, c’est le coefficient du terme de degré $N+1$ qui s’annule d’après Q1. Ainsi $f$ prend ses valeurs dans l’espace de départ : **c’est un endomorphisme de $E$.**

### Q3
> [!INDICATION]
> Fixer un indice de colonne $j$. À quelles lignes faut-il placer les coefficients lus dans l’image du monôme correspondant ?

#### Solution

**I.1(c).** Dans la base $\mathcal B=(1,X,\ldots,X^N)$, le coefficient de $X^i$ dans $f(X^j)$ occupe la ligne $i$, colonne $j$. Il vaut $j/N$ à la ligne $j-1$ si celle-ci existe, et $(N-j)/N$ à la ligne $j+1$ si celle-ci existe. D’où la matrice tridiagonale
$$M=\frac1N
\begin{pmatrix}
0&1&0&\cdots&0\\
N&0&2&\ddots&\vdots\\
0&N-1&\ddots&\ddots&0\\
\vdots&\ddots&\ddots&0&N\\
0&\cdots&0&1&0
\end{pmatrix}.$$
La formule qui la définit pour tout $N\ge 1$ est
$$\boxed{M_{i,j}=\frac jN\mathbf 1_{\{i=j-1\}}+\frac{N-j}{N}\mathbf 1_{\{i=j+1\}}}$$

> [!PIEGE]
> C’est la somme de chaque **colonne** qui vaut $1$. Pour contrôler le sens de la matrice, regarder la colonne $0$ : puisque $f(1)=X$, son unique $1$ doit être à la ligne $1$.

**2. Recherche d’une base de polynômes propres pour $f$**

### Q4
> [!INDICATION]
> Sans chercher les racines de $B$, comparer dans $f(B)$ et dans $\lambda B$ le coefficient situé juste au-dessus du degré de $B$.

#### Solution

**I.2(a).** Écrivons $d=\deg B$ et notons $c$ son coefficient dominant. Il est non nul par définition d’un vecteur propre. Aucun des monômes de degré strictement inférieur à $d$ ne peut fournir de terme en $X^{d+1}$ après application de $f$. La contribution du monôme dominant est donc seule à considérer. Par Q1, elle donne le coefficient $c(N-d)/N$ en degré $d+1$.

Or $\lambda B$ n’a pas de terme en $X^{d+1}$, même lorsque $\lambda=0$. Il faut donc que $N-d=0$, d’où $\boxed{\deg B=N}$.

### Q5
> [!INDICATION]
> Réécrire l’équation propre en isolant le terme contenant $B'$. Évaluer aux deux points où le coefficient de $B'$ s’annule.

> [!INDICATION]
> Une fois une racine $t$ identifiée, écrire $B=(X-t)^m C$ avec $C(t)\ne 0$. Simplifier l’équation polynomiale par la puissance commune avant d’évaluer à nouveau en $t$.

#### Solution

**I.2(b).** En multipliant l’équation propre par $N$, on obtient
$$(X^2-1)B'=N(X-\lambda)B.$$
En $1$ et en $-1$, le membre de gauche est nul. Il en résulte
$$\begin{aligned}
(1-\lambda)B(1)&=0,\\
(1+\lambda)B(-1)&=0.
\end{aligned}$$
Ainsi, si $\lambda=1$, c’est l’évaluation en $-1$ qui impose une racine. Si $\lambda=-1$, c’est l’évaluation en $1$.

Calculons la multiplicité de façon à traiter les deux cas. Soit $t$ l’une de ces racines, avec $t\in\{-1,1\}$. Si $B=(X-t)^m C$, où $m\ge 1$ et $C(t)\ne 0$, alors
$$B'=(X-t)^{m-1}\bigl(mC+(X-t)C'\bigr).$$
Comme $X^2-1=(X-t)(X+t)$, l’équation propre se simplifie par $(X-t)^m$ :
$$(X+t)\bigl(mC+(X-t)C'\bigr)=N(X-\lambda)C.$$
Cette fois, l’évaluation en $t$ donne une information sur $m$, car $C(t)\ne 0$ :
$$2tm=N(t-\lambda).$$

- Pour $\lambda=1$ et $t=-1$, il vient $-2m=-2N$. La multiplicité $k$ de $-1$ est $N$. Le facteur $A$ de l’énoncé est donc constant, puisque le degré de $B$ est déjà atteint.
- Pour $\lambda=-1$ et $t=1$, on trouve $2m=2N$. La multiplicité de $1$ est également $N$.

**Les formes obtenues sont $c(X+1)^N$ pour la valeur propre $1$ et $c(X-1)^N$ pour la valeur propre $-1$, avec $c\ne 0$.**

> [!METHODE]
> L’évaluation directe détecte la racine ; l’évaluation après extraction de sa puissance détecte sa multiplicité. Sans la simplification intermédiaire, la seconde évaluation ne donnerait que $0=0$.

### Q6
> [!INDICATION]
> Reprendre les deux évaluations, cette fois sans annulation des facteurs contenant $\lambda$. Appliquer ensuite la relation de multiplicité à chacune des racines.

> [!INDICATION]
> Additionner les deux relations de multiplicité et comparer avec le degré de $B$. Que peut-il rester dans le facteur $A$ ?

#### Solution

**I.2(c).** Lorsque $\lambda$ diffère de $-1$ et de $1$, les relations de Q5 imposent à la fois $B(1)=0$ et $B(-1)=0$. Notons $h$ l’ordre de la racine $1$ et $k$ celui de la racine $-1$. La relation $2tm=N(t-\lambda)$ donne
$$\begin{aligned}
2h&=N(1-\lambda),\\
2k&=N(1+\lambda).
\end{aligned}$$
L’addition élimine $\lambda$ et donne $h+k=N$. Le produit $(X-1)^h(X+1)^k$ divise $B$ et est de même degré que lui ; le quotient est donc une constante non nulle. La seconde relation donne la valeur propre. Finalement,
$$\boxed{B(X)=c(X-1)^{N-k}(X+1)^k}$$
$$\boxed{\lambda=\frac{2k}{N}-1}$$
Ici, $h$ et $k$ sont tous deux strictement positifs, donc $1\le k\le N-1$. Pour $N=1$, il n’y a pas de cas intermédiaire.

### Q7
> [!INDICATION]
> Les questions précédentes donnent des candidats. Vérifier la réciproque en dérivant le produit proposé, sans développer ses deux puissances.

> [!INDICATION]
> Comparer le nombre de valeurs propres distinctes ainsi obtenues à la dimension de $E$.

#### Solution

**I.2(d).** Réunissons les cas particuliers et le cas intermédiaire en posant $B_k=(X-1)^{N-k}(X+1)^k$ pour $0\le k\le N$. Lorsqu’on dérive le premier facteur et qu’on multiplie par $X^2-1$, on récupère $(N-k)(X+1)B_k$. Le second facteur fournit de même $k(X-1)B_k$. Par conséquent,
$$(X^2-1)B_k'=(NX+N-2k)B_k.$$
En revenant à la définition de $f$, on trouve
$$f(B_k)=\left(\frac{2k}{N}-1\right)B_k.$$
La vérification est valable aussi pour les exposants extrêmes : la dérivée du facteur constant donne alors une contribution nulle.

Les $B_k$ sont non nuls et leurs valeurs propres, notées $\lambda_k$, sont deux à deux distinctes, car elles augmentent de $2/N$ lorsque $k$ augmente de $1$. Des vecteurs propres associés à des valeurs propres distinctes forment une famille libre. On a ici $N+1$ vecteurs dans un espace de dimension $N+1$ : **il existe une base propre, donc $f$ est diagonalisable.**

### Q8
> [!INDICATION]
> Décrire les coordonnées de $f(B_k)$ dans la famille qui vient d’être construite. Respecter l’ordre de cette famille.

#### Solution

**I.2(e).** L’argument de liberté et de dimension de Q7 prouve que $\mathcal B'=(B_0,\ldots,B_N)$ est une base. Dans la décomposition de $f(B_k)$ sur cette base, le coefficient de $B_k$ est $\lambda_k$ et tous les autres sont nuls. D’où
$$\boxed{M'=\operatorname{diag}(\lambda_0,\ldots,\lambda_N)}$$
avec $\lambda_k=2k/N-1$. La première entrée diagonale est $-1$, correspondant à $(X-1)^N$, et la dernière est $1$, correspondant à $(X+1)^N$. La valeur propre $-1$ produit l’alternance entre temps pairs et temps impairs ; l’ordre choisi ne sert qu’à placer les coefficients dans la matrice.

**3. Calcul des limites des suites $(M^{2n})$ et $(M^{2n+1})$**

### Q9
> [!INDICATION]
> Pour les $p_{i,j}$ demandés, il n’y a que deux polynômes à développer. Pour les $q_{i,j}$, éviter de résoudre un système à $N+1$ inconnues.

> [!INDICATION]
> Chercher une évaluation qui annule tous les termes de la décomposition de $X^j$ sauf le premier, puis une qui les annule tous sauf le dernier.

#### Solution

**I.3(a).** Les $p_{i,j}$ sont les coefficients ordinaires de $B_j$. En développant $(X-1)^N$ et $(X+1)^N$, on trouve
$$\begin{aligned}
p_{i,0}&=(-1)^{N-i}\binom Ni,\\
p_{i,N}&=\binom Ni.
\end{aligned}$$
Le signe de $p_{i,0}$ provient des $N-i$ facteurs dans lesquels on a choisi $-1$ au lieu de $X$.

Pour les coordonnées inverses, partons de
$$X^j=\sum_{i=0}^N q_{i,j}(X-1)^{N-i}(X+1)^i.$$
En $-1$, tout terme d’indice $i>0$ disparaît, et le terme d’indice $0$ contient $(-2)^N$. On lit donc $(-1)^j=q_{0,j}(-2)^N$. En $1$, seul le terme d’indice $N$ subsiste, et l’on lit $1=q_{N,j}2^N$. Ainsi,
$$\boxed{(q_{0,j},q_{N,j})=2^{-N}\bigl((-1)^{N+j},1\bigr)}$$

> [!METHODE]
> Une évaluation bien choisie peut extraire une coordonnée dans une base de polynômes. Il suffit qu’elle annule tous les vecteurs de la base sauf celui dont on cherche le coefficient.

### Q10
> [!INDICATION]
> Pour lever toute ambiguïté sur le sens d’une matrice de passage, écrire quelle colonne de coordonnées elle multiplie et quelle colonne elle produit.

#### Solution

**I.3(b).** La colonne $j$ de $P$ exprime le nouveau vecteur $B_j$ dans l’ancienne base $\mathcal B$. On a donc $P=(p_{i,j})$. Inversement, la colonne $j$ de $Q$ exprime le monôme $X^j$ dans la nouvelle base : $Q=(q_{i,j})$. Pour tout $U\in E$,
$$\begin{aligned}
[U]_{\mathcal B}&=P[U]_{\mathcal B'},\\
[U]_{\mathcal B'}&=Q[U]_{\mathcal B}.
\end{aligned}$$
Les deux opérations sont inverses, donc $Q=P^{-1}$. Dans les résultats de Q9, l’indice fixé pour $p_{i,0}$ et $p_{i,N}$ est le second : on connaît **la première et la dernière colonne de $P$**. Pour $q_{0,j}$ et $q_{N,j}$, l’indice fixé est le premier : on connaît **la première et la dernière ligne de $Q$**.

### Q11
> [!INDICATION]
> Effectuer le changement de base avant de prendre les puissances. Dans la base propre, il suffit d’étudier des puissances de nombres réels.

> [!INDICATION]
> Séparer les valeurs propres de module strictement inférieur à $1$ de celles de module $1$. Pour ces dernières, garder la trace de la parité de l’exposant.

#### Solution

**I.3(c).** Pour appliquer $f$ à des coordonnées canoniques, $Q$ les transporte dans la base propre, $M'$ agit dans cette base, puis $P$ ramène le résultat dans la base canonique. Par conséquent,
$$\boxed{M=PM'Q}$$
Comme $QP$ est la matrice identité, toutes les paires intermédiaires $QP$ disparaissent dans un produit de $m$ facteurs :
$$M^m=P(M')^mQ.$$
La diagonale de $(M')^m$ est constituée des $\lambda_k^m$. Pour $0<k<N$, ces nombres tendent vers $0$. À l’indice $N$, on a toujours $1$. À l’indice $0$, on a $1$ pour $m=2n$ et $-1$ pour $m=2n+1$.

Notons $L_\varepsilon$ la limite pour $m=2n+\varepsilon$, où $\varepsilon$ vaut $0$ ou $1$. D’après la règle de passage à la limite admise, seuls deux termes subsistent dans le coefficient du produit :
$$(L_\varepsilon)_{i,j}=(-1)^\varepsilon p_{i,0}q_{0,j}+p_{i,N}q_{N,j}.$$
Le premier produit de coordonnées, sans le facteur $(-1)^\varepsilon$, vaut $2^{-N}\binom Ni(-1)^{i+j}$ : en effet, $N-i+N+j$ et $i+j$ ont même parité. Le second produit vaut $2^{-N}\binom Ni$. Ainsi,
$$\boxed{(L_0)_{i,j}=2^{-N}\binom Ni\bigl(1+(-1)^{i+j}\bigr)}$$
$$\boxed{(L_1)_{i,j}=2^{-N}\binom Ni\bigl(1-(-1)^{i+j}\bigr)}$$
Dans $L_0$, les indices de ligne et de colonne de même parité donnent les coefficients non nuls. C’est l’inverse dans $L_1$.

> [!PIEGE]
> Une valeur propre de module $1$ ne disparaît pas dans les grandes puissances. Ici, négliger $-1$ ferait prédire une seule matrice limite au lieu de deux.

## Partie II

À présent $N>3$ et $X_0=r$. Un tirage change la couleur d’une boule : le nombre de rouges monte ou descend d’une unité, mais le nombre total de boules reste $N$. On va décrire la même loi par ses masses $p(n,k)$, par un polynôme $F_n$ et par une colonne $U_n$.

**1. Relation de récurrence pour $p(n,k)$**

### Q12
> [!INDICATION]
> Fixer l’état d’arrivée $k$ et remonter d’un tirage. Dans chacun des états de départ possibles, compter les boules de la couleur qu’il faut tirer.

#### Solution

**II.1.** À l’instant $n-1$, il n’y a que deux possibilités conduisant à $k$ rouges après le tirage suivant :

- S’il y avait $k-1$ rouges, il faut tirer une blanche. Il y en avait $N-(k-1)$.
- S’il y avait $k+1$ rouges, il faut tirer une rouge. Il y en avait $k+1$.

Pour chaque état possible, on multiplie sa probabilité à l’instant $n-1$ par la proportion de la couleur voulue. Les deux possibilités étant disjointes, la formule des probabilités totales donne, après multiplication par $N$,
$$\boxed{Np(n,k)=(N-k+1)p(n-1,k-1)+(k+1)p(n-1,k+1)}$$
C’est la relation (1). Aux bords, on omet les états inexistants, ce qui revient à poser $p(n,-1)=0$ et $p(n,k)=0$ pour $k>N$. Par exemple, pour arriver en $0$, il faut venir de $1$ et tirer l’unique rouge : on a bien $Np(n,0)=p(n-1,1)$. Pour $k=N+1$, la relation reste vraie parce que le coefficient du terme venant de $N$ est nul ; pour $k>N+1$, toutes les masses en jeu sont nulles.

**2. Calcul de l’espérance et de la variance à l’aide de polynômes**

### Q13
> [!INDICATION]
> Multiplier la récurrence par $X^k$ et sommer. Réindexer chaque somme par le nombre $j$ de rouges **avant** le tirage, pour reconnaître un calcul de la partie I.

#### Solution

**II.2(a).** Le polynôme $F_n$ a pour coefficient de degré $k$ la masse $p(n,k)$. En sommant (1) après pondération par $X^k/N$, on obtient
$$F_n(X)=\sum_{j=0}^{N-1}\frac{N-j}{N}p(n-1,j)X^{j+1}
+\sum_{j=1}^{N}\frac jN p(n-1,j)X^{j-1}.$$
La première somme décrit les tirages de boules blanches, la seconde ceux de boules rouges. En regroupant les contributions d’un même $j$, le polynôme qui multiplie $p(n-1,j)$ est précisément $f(X^j)$, y compris pour $j=0$ et $j=N$. Ainsi,
$$\begin{aligned}
F_n&=\sum_{j=0}^N p(n-1,j)f(X^j)\\
&=f\left(\sum_{j=0}^N p(n-1,j)X^j\right).
\end{aligned}$$
On a donc **la relation (2)** :
$$\boxed{F_n=f(F_{n-1})}$$
L’état initial étant certain, $F_0=X^r$. À toute date, $F_n(1)=1$ car la somme des masses d’une loi vaut $1$.

### Q14
> [!INDICATION]
> Pour faire apparaître le poids $k$ devant $p(n,k)$, quelle opération effectuer sur le monôme $X^k$ avant de choisir la valeur de $X$ ?

> [!INDICATION]
> Dériver la relation polynomiale avant d’évaluer. Pour résoudre la récurrence affine obtenue, chercher son point fixe.

#### Solution

**II.2(b).** La dérivée de $X^k$ prise en $1$ vaut $k$. Cela donne la lecture de l’espérance :
$$\begin{aligned}
F_n'(1)&=\sum_{k=0}^N k\,p(n,k)\\
&=\mathbb E(X_n).
\end{aligned}$$
Notons cette quantité $m_n$. Pour utiliser (2), on dérive ses deux membres comme polynômes. En notant $\alpha=1-2/N$, la règle du produit donne
$$F_n'=F_{n-1}+\alpha X F_{n-1}'-\frac{X^2-1}{N}F_{n-1}''.$$
En $1$, le premier terme vaut $1$ et le dernier est nul. Il reste
$$m_n=1+\alpha m_{n-1}.$$
Le point fixe de l’application $u\mapsto 1+\alpha u$ vaut $N/2$. En le retranchant, on fait apparaître une suite géométrique :
$$m_n-\frac N2=\alpha\left(m_{n-1}-\frac N2\right).$$
Avec l’initialisation $m_0=r$, on en déduit
$$\boxed{\mathbb E(X_n)=\frac N2+\left(r-\frac N2\right)\left(1-\frac2N\right)^n}$$
Pour $N>3$, $0<\alpha<1$ : **l’espérance tend vers $N/2$**, indépendamment de la composition initiale.

> [!PIEGE]
> Si l’on remplace $X$ par $1$ dans (2) avant de dériver, on ne retrouve que la conservation de la masse totale. C’est la dérivée de l’identité polynomiale qui contient l’information sur l’espérance.

### Q15
> [!INDICATION]
> Examiner le coefficient qui apparaît après deux dérivations de $X^k$. Il faut tenir compte de sa différence avec $k^2$.

> [!INDICATION]
> Écrire $a_n$ à l’aide de $F_n''(1)$ et de $m_n$, puis combiner les deux récurrences. Pour passer ensuite à la variance, compléter le carré en $m_n$.

#### Solution

**II.2(c).** La seconde dérivée en $1$ de $X^k$ vaut $k(k-1)$. En posant $s_n=F_n''(1)$, on obtient le deuxième moment factoriel :
$$\begin{aligned}
s_n&=\sum_{k=0}^N k(k-1)p(n,k)\\
&=\mathbb E(X_n^2)-m_n.
\end{aligned}$$
Il s’ensuit que la quantité choisie par l’énoncé s’écrit $a_n=s_n-(N-1)m_n$.

Dérivons encore l’identité sur $F_n'$ de Q14. Le coefficient de $X F_{n-1}''$ devient $\beta=1-4/N$, car il faut aussi dériver $X^2-1$ dans le dernier terme. On trouve
$$F_n''=(1+\alpha)F_{n-1}'+\beta X F_{n-1}''-\frac{X^2-1}{N}F_{n-1}'''.$$
En $1$, cela donne $s_n=(1+\alpha)m_{n-1}+\beta s_{n-1}$. Remplaçons alors $s_{n-1}$ par $a_{n-1}+(N-1)m_{n-1}$ :
$$\begin{aligned}
a_n&=(1+\alpha)m_{n-1}+\beta s_{n-1}-(N-1)(1+\alpha m_{n-1})\\
&=\beta a_{n-1}+\bigl(1+\alpha-(N-1)(\alpha-\beta)\bigr)m_{n-1}-(N-1).
\end{aligned}$$
Le coefficient entre parenthèses est nul puisque $\alpha-\beta=2/N$ et $1+\alpha=2(N-1)/N$. On a donc une récurrence portant sur $a_n$ seul :
$$\boxed{a_n=\beta a_{n-1}-(N-1)}$$

Son point fixe est $-N(N-1)/4$. Notons $d=r-N/2$. L’initialisation $a_0=r^2-Nr$ donne $a_0+N(N-1)/4=d^2-N/4$. En soustrayant le point fixe, puis en itérant, on trouve pour $n\ge 1$
$$a_n=-\frac{N(N-1)}4+\left(d^2-\frac N4\right)\beta^n.$$
Il reste à retrancher le carré de l’espérance, et non l’espérance :
$$\begin{aligned}
V(X_n)&=a_n+Nm_n-m_n^2\\
&=a_n+\frac{N^2}{4}-\left(m_n-\frac N2\right)^2.
\end{aligned}$$
Par Q14, le carré final est $d^2\alpha^{2n}$. D’où
$$\boxed{V(X_n)=\frac N4+\left(d^2-\frac N4\right)\left(1-\frac4N\right)^n-d^2\left(1-\frac2N\right)^{2n}}$$
Initialement $V(X_0)=0$. Comme $|\beta|<1$ et $|\alpha|<1$, **la limite de la variance est $N/4$.**

> [!METHODE]
> Un contrôle de symétrie est possible : échanger les noms des couleurs remplace $r$ par $N-r$ et le nombre de rouges par son complément à $N$. La variance ne doit pas changer. C’est bien le cas puisque $d$ n’apparaît qu’au carré.

**3. Calcul de l’espérance et de la variance à l’aide de matrices**

### Q16
> [!INDICATION]
> Vérifier l’égalité sur une composante d’indice $k$. Dans le produit ligne par colonne, seuls les coefficients voisins de la diagonale peuvent intervenir.

#### Solution

**II.3(a).** $U_n$ est la colonne de coefficients de $F_n$ dans la base canonique. Calculons directement le produit demandé à partir de (1). Sur la ligne $k$ de $M$, la colonne $k-1$ fournit le coefficient $(N-k+1)/N$ et la colonne $k+1$ le coefficient $(k+1)/N$, lorsque ces colonnes existent. Il vient
$$\begin{aligned}
(MU_{n-1})_k&=\frac{N-k+1}{N}p(n-1,k-1)+\frac{k+1}{N}p(n-1,k+1)\\
&=p(n,k).
\end{aligned}$$
Ainsi $\boxed{U_n=MU_{n-1}}$. L’état initial est représenté par $e_r$, la colonne qui a un $1$ à l’indice $r$ et des zéros ailleurs. En itérant, on obtient $U_n=M^ne_r$. Cette dernière écriture permettra de choisir la bonne colonne dans la question asymptotique.

### Q17
> [!INDICATION]
> Pour calculer $K_1M$, fixer maintenant une **colonne** de $M$. Pondérer chaque état d’arrivée par son nombre de rouges.

#### Solution

**II.3(b).** Une ligne $H$ de coefficients $H_j$ permet de calculer une moyenne : $HU_n$ est la somme des $H_j$ pondérés par les probabilités $p(n,j)$. En particulier, la ligne constante $J$ donne $JU_n=1$, et la ligne $K_1$ de coefficient $j$ donne
$$\boxed{K_1U_n=\mathbb E(X_n)}$$

Calculons la ligne $K_1M$. Dans la colonne d’indice $j$, les deux états d’arrivée sont $j-1$ et $j+1$, de poids respectifs $j/N$ et $(N-j)/N$. On a donc
$$\begin{aligned}
(K_1M)_j&=(j-1)\frac jN+(j+1)\frac{N-j}{N}\\
&=1+\left(1-\frac2N\right)j.
\end{aligned}$$
Le terme constant correspond à la ligne $J$, celui en $j$ à la ligne $K_1$ :
$$\boxed{K_1M=J+\alpha K_1}$$
En multipliant à droite par $U_{n-1}$ et en appliquant Q16, le membre de gauche devient $m_n$ et celui de droite $1+\alpha m_{n-1}$. C’est exactement la récurrence de Q14, avec la même valeur initiale.

### Q18
> [!INDICATION]
> Calculer d’abord $K_2M$ sur la colonne $j$ en pondérant les carrés des états d’arrivée. Effectuer ensuite la soustraction demandée à l’aide du produit déjà calculé.

#### Solution

**II.3(c).** On calcule cette fois la moyenne des carrés des deux états d’arrivée depuis $j$ :
$$\begin{aligned}
(K_2M)_j&=(j-1)^2\frac jN+(j+1)^2\frac{N-j}{N}\\
&=j^2+1+2j\frac{N-2j}{N}\\
&=\beta j^2+2j+1.
\end{aligned}$$
Il en résulte $K_2M=\beta K_2+2K_1+J$. Retranchons $N$ fois l’identité de Q17. Le coefficient de $K_1$ devient $2-N\alpha$, soit $-N\beta$, tandis que celui de $J$ devient $1-N$. Ainsi,
$$\boxed{(K_2-NK_1)M=\beta(K_2-NK_1)-(N-1)J}$$
Or $K_2U_n$ donne le moment $\mathbb E(X_n^2)$, donc $(K_2-NK_1)U_n=a_n$. Multiplier l’identité par $U_{n-1}$ donne
$$\boxed{a_n=\beta a_{n-1}-(N-1)}$$
Les récurrences et les conditions initiales de $m_n$ et de $a_n$ étant les mêmes qu’en II.2, on retrouve la même variance.

> [!METHODE]
> La colonne $U_n$ fait évoluer toute la loi. Pour suivre seulement la moyenne d’une fonction des états, il est souvent plus court de multiplier d’abord la **ligne des valeurs de la fonction** par $M$. Ici, les lignes de coefficients $1$, $j$ et $j^2$ suffisent pour les deux premiers moments.

**4. Étude de la distribution asymptotique de $(X_n)$**

### Q19
> [!INDICATION]
> Utiliser le vecteur initial pour sélectionner une colonne des deux matrices limites. Distinguer l’indice de ligne, qui est l’état observé, et l’indice de colonne, qui est l’état initial.

> [!INDICATION]
> Contrôler les signes du résultat par le déroulement d’un tirage : comment la parité du nombre de rouges change-t-elle à chaque étape ?

#### Solution

**II.4.** L’égalité $U_m=M^me_r$ signifie que $p(m,k)$ est le coefficient de ligne $k$, colonne $r$ de $M^m$. La lecture de Q11 donne donc, pour $0\le k\le N$ et $\varepsilon\in\{0,1\}$,
$$\boxed{\lim_{n\to\infty}p(2n+\varepsilon,k)=\frac{\binom Nk}{2^N}\bigl(1+(-1)^{k+r+\varepsilon}\bigr)}$$
Le facteur entre parenthèses vaut $2$ ou $0$. Explicitement :

- **Si $r$ est pair**, la limite aux temps pairs est $2^{1-N}\binom Nk$ pour $k$ pair et $0$ pour $k$ impair. Aux temps impairs, elle est $2^{1-N}\binom Nk$ pour $k$ impair et $0$ pour $k$ pair.
- **Si $r$ est impair**, la limite aux temps pairs est $2^{1-N}\binom Nk$ pour $k$ impair et $0$ pour $k$ pair. Aux temps impairs, elle est $2^{1-N}\binom Nk$ pour $k$ pair et $0$ pour $k$ impair.

Pour $k>N$, les probabilités et leurs limites sont nulles. Les zéros de parité, eux, ne sont pas seulement asymptotiques : comme chaque tirage ajoute ou retire une unité, $X_m$ est toujours de même parité que $r+m$.

**Vérification de la normalisation.** Les développements de $(1+1)^N$ et de $(1-1)^N$ montrent que la somme des coefficients binomiaux sur chaque parité est $2^{N-1}$. Sur la parité autorisée, les masses trouvées ont donc pour somme $1$. Chacune des lois limites est la loi binomiale de paramètres $N$ et $1/2$ conditionnée à la parité correspondante.

**Complément : pourquoi deux lois limites distinctes ont-elles mêmes moments ?** En regroupant les limites des coefficients, le polynôme générateur limite aux dates $2n+\varepsilon$ s’écrit
$$G_\varepsilon(X)=2^{-N}\bigl((1+X)^N+(-1)^{r+\varepsilon}(1-X)^N\bigr).$$
La différence entre les deux polynômes limites est un multiple de $(1-X)^N$. Comme $N>3$, ses deux premières dérivées s’annulent en $1$. Les deux lois peuvent donc être distinctes tout en ayant la même espérance et la même variance.

## Bilan

- **Déterminer une base propre.** Le coefficient dominant fixe le degré ; les évaluations en $1$ et $-1$, suivies d’une factorisation locale, fixent les multiplicités. Il reste à vérifier les candidats avant de conclure par la dimension.
- **Calculer une limite matricielle.** Dans une base propre, examiner séparément les puissances de chaque valeur propre. Seules les coordonnées des vecteurs associés aux termes qui subsistent sont nécessaires au retour dans la base initiale.
- **Choisir le calcul adapté à la grandeur cherchée.** Pour un moment, dériver $F_n$ en $1$ ou faire agir une ligne sur $U_n$ évite de calculer toute la loi. Pour une probabilité d’état, c’est au contraire un coefficient de $M^ne_r$ qu’il faut lire.
- **Distinguer moments et loi.** La convergence vers $N/2$ de l’espérance et vers $N/4$ de la variance ne supprime pas l’alternance des parités. Ici, un seul tirage suffit à comprendre pourquoi il faut étudier deux sous-suites.
