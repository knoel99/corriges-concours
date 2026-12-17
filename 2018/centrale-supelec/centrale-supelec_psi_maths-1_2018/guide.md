# Centrale-Supélec PSI — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Une matrice de Toeplitz est constante sur chaque diagonale parallèle à la diagonale principale. Quelles informations spectrales peut-on tirer de cette structure ? Inversement, quand peut-on la faire apparaître par changement de base ? Ces deux questions organisent l’épreuve « Autour des matrices de Toeplitz » : 4 heures, calculatrices autorisées, 44 questions.

- **Partie I, Q1–Q13.** Après la dimension deux, on passe d’un système tridiagonal à une récurrence d’ordre deux. Ce sont les équations de la première et de la dernière ligne qui sélectionnent les valeurs propres.
- **Partie II, Q14–Q20.** On étudie un décalage circulaire, puis tous ses polynômes. Une seule base propre sert à toute la partie.
- **Partie III, Q21–Q44.** Une base formée par les itérés d’un seul vecteur donne la matrice compagnon et simplifie le calcul du commutant. La fin, plus technique, utilise les sous-espaces de matrices portées par une diagonale, la trace et l’orthogonalité.

**Organisation possible.** Compter 55 minutes pour I, 35 minutes pour II, 60 minutes pour III.A et 75 minutes pour III.B–C, ce qui laisse 15 minutes de relecture. Les trois parties étant indépendantes, il est utile de passer à II si la paramétrisation de Q11 bloque. Q1–Q6, Q14–Q18 et Q27–Q32 se traitent avec peu de calculs. Dans les douze dernières questions, noter systématiquement l’ordre de la diagonale sur laquelle porte chaque terme.

## Partie I — Généralités et quelques exemples

L’indice utile est la différence « colonne moins ligne ». Pour la matrice tridiagonale, cela place $b$ au-dessus de la diagonale principale : il multipliera donc la coordonnée **suivante** dans chaque équation de ligne.

### I.A – Généralités

### Q1
> [!INDICATION]
> Chercher les matrices obtenues en ne laissant varier qu’un seul des paramètres $t_k$. Comment relire ce paramètre sur la matrice construite ?

#### Solution

Pour $1-n\le k\le n-1$, notons $D_k$ la matrice qui vaut $1$ aux positions $(i,j)$ telles que $j-i=k$, et $0$ ailleurs. En donnant à toute la diagonale d’ordre $k$ la valeur $t_k$, on construit
$$T(t_{1-n},\ldots,t_{n-1})=\sum_{k=1-n}^{n-1}t_kD_k.$$
C’est une description par un espace engendré : elle prouve la propriété de sous-espace vectoriel et le caractère générateur de la famille.

Pour la liberté, supposons la somme nulle. Sur la diagonale d’ordre $k$, qui contient au moins une case, son coefficient vaut exactement $t_k$. Ce scalaire doit donc être nul, quel que soit $k$. **La famille $(D_k)_{1-n\le k\le n-1}$ est une base.** Il y a la diagonale principale, $n-1$ diagonales au-dessus et autant au-dessous :
$$\boxed{\dim\operatorname{Toep}_n(\mathbb C)=2n-1}$$

### Q2
> [!INDICATION]
> Commencer par un monôme dans chaque polynôme. Que permet la relation $AB=BA$ lorsqu’on déplace un facteur dans un produit de puissances ?

#### Solution

Pour $i\ge0$, une récurrence donne $A^iB=BA^i$ : au pas suivant on utilise $AB=BA$ pour franchir le facteur $A$ supplémentaire. En répétant l’opération avec les facteurs de $B^j$, on obtient $A^iB^j=B^jA^i$, y compris pour les puissances nulles puisque la matrice identité commute avec toute matrice.

Développons à présent avec $P=\sum_i p_iX^i$ et $Q=\sum_j q_jX^j$ :
$$\begin{aligned}
P(A)Q(B)&=\sum_{i,j}p_iq_j A^iB^j\\
&=\sum_{i,j}q_jp_i B^jA^i\\
&=Q(B)P(A).
\end{aligned}$$
La commutation des polynômes résulte ainsi de celle des monômes.

### I.B – Cas de la dimension 2

### Q3
> [!INDICATION]
> Former $XI_2-A$ en surveillant les deux signes hors de la diagonale.

#### Solution

On a
$$XI_2-A=\begin{pmatrix}X-a&-b\\-c&X-a\end{pmatrix}.$$
Le déterminant est le produit diagonal moins le produit des coefficients hors diagonale :
$$\boxed{\chi_A(X)=(X-a)^2-bc}$$

### Q4
> [!INDICATION]
> Séparer les cas selon le nombre de racines du polynôme caractéristique.

> [!INDICATION]
> Dans le cas d’une racine double, partir de la forme diagonale que devrait avoir la matrice si elle était diagonalisable.

#### Solution

Si $bc\ne0$, une racine carrée $s$ de $bc$ est non nulle. Les valeurs propres $a+s$ et $a-s$ sont distinctes. Leurs deux droites propres fournissent une base de $\mathbb C^2$.

Si $bc=0$, la seule valeur propre est $a$. La seule forme diagonale possible est $aI_2$. Or tout changement de base laisse une matrice scalaire inchangée : être semblable à $aI_2$ revient à lui être égal. Cela se produit exactement lorsque $b=c=0$.

**Conclusion :** il y a diagonalisabilité si $bc\ne0$ ou si $b=c=0$, et défaut de diagonalisabilité lorsqu’exactement un des coefficients $b,c$ est nul.

> [!PIEGE]
> Une racine double n’exclut pas à elle seule la diagonalisabilité. C’est la dimension de l’espace propre qui décide ; ici, il doit être tout $\mathbb C^2$.

### Réduction d’une matrice sous forme de Toeplitz

### Q5
> [!INDICATION]
> Sur $\mathbb C$, choisir d’abord un vecteur propre. Examiner comment compléter ce vecteur en une base selon le nombre de valeurs propres.

#### Solution

Le polynôme caractéristique est de degré deux et scindé. Si les deux racines $\alpha,\beta$ sont distinctes, on choisit un vecteur propre pour chacune ; dans cette base, la matrice est $\operatorname{diag}(\alpha,\beta)$.

S’il n’existe qu’une valeur propre $\alpha$, prenons un vecteur propre $u$ et complétons-le par un vecteur $v$. En écrivant $Mv=\gamma u+\delta v$, on trouve la matrice
$$\begin{pmatrix}\alpha&\gamma\\0&\delta\end{pmatrix}.$$
Son polynôme caractéristique doit être $(X-\alpha)^2$, ce qui impose $\delta=\alpha$. **C’est la seconde forme de l’énoncé.** Aucune hypothèse sur $\gamma$ n’est nécessaire : $\gamma=0$ inclut le cas scalaire.

### Q6
> [!INDICATION]
> En taille deux, quelle est la seule contrainte de Toeplitz ? Dans le cas de deux vecteurs propres $u,v$, essayer une base qui les fasse intervenir symétriquement.

#### Solution

La seule contrainte est l’égalité des deux coefficients diagonaux. Elle est déjà satisfaite dans le cas de la racine double de Q5.

Dans le cas de deux valeurs propres distinctes, prenons $u,v$ associés respectivement à $\alpha,\beta$. Posons $s=(\alpha+\beta)/2$ et $d=(\alpha-\beta)/2$. La famille $(u+v,u-v)$ est une base, car on en récupère $u$ par demi-somme et $v$ par demi-différence. Les images sont
$$\begin{aligned}
M(u+v)&=s(u+v)+d(u-v),\\
M(u-v)&=d(u+v)+s(u-v).
\end{aligned}$$
La matrice dans cette base est $\begin{pmatrix}s&d\\d&s\end{pmatrix}$, de Toeplitz. **Dans les deux cas, la similitude cherchée est construite.**

### I.C – Un autre cas particulier : les matrices tridiagonales

### Q7
> [!INDICATION]
> Écrire une ligne intérieure du système propre et comparer avec les deux lignes extrêmes.

> [!INDICATION]
> Distinguer les relations vérifiées par les coordonnées déjà données et la règle qui prolonge ces coordonnées à tous les rangs.

#### Solution

Pour une ligne intérieure $j$, l’équation $A_nX=\lambda X$ donne $cx_{j-1}+ax_j+bx_{j+1}=\lambda x_j$. En première ligne le terme précédent manque ; en dernière ligne le terme suivant manque. Les conventions $x_0=x_{n+1}=0$ rendent donc l’écriture uniforme :
$$bx_{j+1}+(a-\lambda)x_j+cx_{j-1}=0\qquad(1\le j\le n).$$
Partons de $x_0,x_1$. Puisque $b\ne0$, on peut, à tout rang, définir le terme suivant par
$$x_{k+2}=\frac{(\lambda-a)x_{k+1}-cx_k}{b}.$$
Pour $0\le k<n$, cette définition reproduit les équations de ligne avec $j=k+1$. Elle redonne donc tout le vecteur et la valeur nulle au rang $n+1$. En poursuivant, on obtient **la suite demandée sur $\mathbb N$**. En particulier, $x_1$ ne peut pas être nul, sinon toute la suite serait nulle.

### Q8
> [!INDICATION]
> Appliquer le cours sur les récurrences linéaires homogènes d’ordre deux à coefficients constants, sans oublier le cas d’une racine multiple.

#### Solution

Une suite géométrique $r^k$ est solution lorsque $r$ vérifie $br^2+(a-\lambda)r+c=0$. Comme $c\ne0$, toutes les racines sont non nulles.

- Pour deux racines distinctes, les suites $r_1^k,r_2^k$ sont indépendantes : leurs termes de rangs $0$ et $1$ suffisent à le voir. Le terme général est **$x_k=\alpha r_1^k+\beta r_2^k$**.
- Pour une racine double $r$, les deux solutions de base sont $r^k$ et $kr^k$. Le terme général est **$x_k=(\alpha+\beta k)r^k$**.

Dans les deux cas, il y a deux constantes complexes car les termes de rangs $0$ et $1$ déterminent une solution.

### Q9
> [!INDICATION]
> Tester la formule du cas double aux deux rangs où la suite s’annule. Le vecteur formé des termes intermédiaires peut-il être nul ?

#### Solution

Supposons la racine double. Au rang $0$, l’expression de Q8 vaut $\alpha$, d’où $\alpha=0$. Au rang $n+1$, elle devient $\beta(n+1)r^{n+1}$. Le facteur de $\beta$ n’est pas nul : le rang est strictement positif et la racine est non nulle. Il faut donc aussi $\beta=0$.

On obtiendrait une suite identiquement nulle et donc un vecteur propre nul, ce qui est exclu. **Pour une valeur propre $\lambda$, l’équation (I.1) a deux racines distinctes.**

### Q10
> [!INDICATION]
> Utiliser d’abord l’annulation en $0$ pour réduire le nombre de constantes, puis l’annulation en $n+1$ pour comparer deux puissances.

#### Solution

Le réel ou complexe $0$ n’est pas racine puisque le membre de gauche de (I.1) vaut $c\ne0$ en $0$. D’après Q9, on utilise la solution à racines distinctes. La condition $x_0=0$ donne $\beta=-\alpha$, donc
$$x_k=\alpha(r_1^k-r_2^k).$$
Ici $\alpha\ne0$, faute de quoi le vecteur propre serait nul. La condition $x_{n+1}=0$ se simplifie donc en $r_1^{n+1}=r_2^{n+1}$. En divisant par $r_2^{n+1}$, on trouve
$$\boxed{\left(\frac{r_1}{r_2}\right)^{n+1}=1}$$
Ce quotient est une racine de l’unité différente de $1$ puisque $r_1\ne r_2$.

### Q11
> [!INDICATION]
> Le produit et la somme des racines se lisent sur les coefficients. Le quotient se lit, lui, sur le cercle unité.

> [!INDICATION]
> Écrire l’argument du quotient sous la forme $2\theta$ et répartir les facteurs $e^{\mathrm i\theta}$ et $e^{-\mathrm i\theta}$ entre les deux racines.

#### Solution

En divisant (I.1) par $b$ et en identifiant avec le produit des deux facteurs unitaires, on trouve
$$\begin{aligned}
r_1r_2&=\frac cb,\\
r_1+r_2&=\frac{\lambda-a}{b}.
\end{aligned}$$
D’après Q10, on peut écrire $r_1/r_2=e^{2\mathrm i\ell\pi/(n+1)}$, avec $1\le\ell\le n$ puisque le quotient n’est pas $1$. Notons $\theta=\ell\pi/(n+1)$. Les deux nombres $r_1e^{-\mathrm i\theta}$ et $r_2e^{\mathrm i\theta}$ sont égaux ; notons $s$ leur valeur commune. Ainsi,
$$\begin{aligned}
r_1&=se^{\mathrm i\theta},\\
r_2&=se^{-\mathrm i\theta}.
\end{aligned}$$
Le produit donne $s^2=c/b$. Le choix $\rho=bs$ assure donc $\rho^2=bc$. La somme fournit alors
$$\boxed{\lambda=a+2\rho\cos\!\left(\frac{\ell\pi}{n+1}\right)}$$

> [!PIEGE]
> C’est le **quotient** des racines qui est de module $1$. Les racines elles-mêmes ne sont pas nécessairement sur le cercle unité, ni conjuguées l’une de l’autre. Le facteur commun $s$ évite ces deux hypothèses injustifiées.

### Q12
> [!INDICATION]
> Revenir à la différence des puissances obtenue en Q10. Quelle identité trigonométrique fait intervenir une différence d’exponentielles ?

#### Solution

Avec les notations de Q11, les deux puissances ont pour facteur commun $s^k=(\rho/b)^k$. Il vient
$$\begin{aligned}
x_k&=\alpha s^k\big(e^{\mathrm i k\theta}-e^{-\mathrm i k\theta}\big)\\
&=2\mathrm i\alpha s^k\sin(k\theta).
\end{aligned}$$
D’où, en particulier pour les coordonnées et les deux termes de bord,
$$\boxed{x_k=2\mathrm i\alpha\left(\frac{\rho}{b}\right)^k
\sin\!\left(\frac{\ell k\pi}{n+1}\right)\qquad(0\le k\le n+1)}$$

### Q13
> [!INDICATION]
> Jusqu’ici, le raisonnement partait d’une valeur propre. Pour faire la réciproque, fixer une racine carrée de $bc$ et construire un vecteur pour chaque entier $\ell$.

> [!INDICATION]
> Vérifier trois points : les équations de ligne, la non-nullité du vecteur, puis le nombre de valeurs distinctes effectivement obtenues.

#### Solution

Fixons $\rho$ tel que $\rho^2=bc$ et posons $q=\rho/b$. Pour $1\le\ell\le n$, prenons $\theta_\ell=\ell\pi/(n+1)$ et formons les candidats
$$\begin{aligned}
\lambda_\ell&=a+2\rho\cos\theta_\ell,\\
v_k^{(\ell)}&=q^k\sin(k\theta_\ell).
\end{aligned}$$
Les conditions aux bords sont satisfaites car $\sin 0=\sin(\ell\pi)=0$. Comme $bq=c/q=\rho$, l’équation de ligne, après division par $q^k$, se ramène à l’identité
$$\sin((k-1)\theta_\ell)+\sin((k+1)\theta_\ell)
=2\cos\theta_\ell\sin(k\theta_\ell).$$
Enfin $q\sin\theta_\ell\ne0$, donc les termes de rangs $1$ à $n$ forment bien un vecteur propre non nul.

Les angles sont distincts dans $(0,\pi)$ ; leurs cosinus sont donc distincts. L’application $x\mapsto a+2\rho x$ étant injective, les $n$ valeurs obtenues sont distinctes. **Elles forment tout le spectre, et les $n$ vecteurs construits forment une base propre.**

> [!METHODE]
> Dans une recherche spectrale par récurrence, les conditions de bord fournissent d’abord des candidats. La vérification en sens inverse est indispensable. Ici, changer $\rho$ en $-\rho$ ne change pas le spectre : cela échange les indices $\ell$ et $n+1-\ell$.

## Partie II — Matrices circulantes

Les coordonnées sont maintenant lues **modulo $n$**, sans extrémité où imposer un zéro. Le décalage est alors inversible ; comprendre ses puissances permet à la fois de décrire les circulantes et de les diagonaliser.

### Q14
> [!INDICATION]
> Lire l’image d’un vecteur canonique dans la colonne correspondante, y compris pour la première colonne. Itérer ce déplacement plutôt que de multiplier les matrices.

#### Solution

Pour $j\ge2$, la colonne $j$ de $M_n$ est $e_{j-1}$ ; la première colonne est $e_n$. En adoptant des indices cycliques, on peut donc écrire $M_n^pe_j=e_{j-p}$ pour tout $p\ge0$. La formule suivante donne tous les coefficients demandés :
$$(M_n^p)_{ij}=\begin{cases}
1&\text{si }j-i\equiv p\pmod n,\\
0&\text{sinon}.
\end{cases}$$
Pour $1\le p<n$, les deux différences d’indices possibles sont $p$ et $p-n$. Ainsi $M_n^p=D_p+D_{p-n}$. Au bout de $n$ déplacements, chaque vecteur revient à sa place, donc $M_n^n=I_n$. Par conséquent
$$\boxed{M_n^{-1}=M_n^{n-1}}$$
et **$X^n-1$ est annulateur de $M_n$**.

### Q15
> [!INDICATION]
> Utiliser le critère de diagonalisabilité par un polynôme annulateur.

> [!INDICATION]
> Pour savoir quelles racines sont réellement des valeurs propres, écrire les coordonnées successives d’un vecteur propre dont la première coordonnée vaut $1$.

#### Solution

Les racines de $X^n-1$ sont simples : aucune n’annule la dérivée $nX^{n-1}$. Ce polynôme étant scindé sur $\mathbb C$ et annulateur de $M_n$, la matrice est diagonalisable sur $\mathbb C$.

Pour obtenir le spectre exact, remarquons que $M_n$ appliqué à une colonne de coordonnées $x_1,\ldots,x_n$ produit les coordonnées $x_2,\ldots,x_n,x_1$. L’équation propre impose donc $x_{i+1}=\zeta x_i$ pour $i<n$, puis $x_1=\zeta x_n$. Pour $\zeta_j=\omega_n^j$, avec $0\le j<n$, le vecteur
$$v_j=(1,\zeta_j,\ldots,\zeta_j^{n-1})^{\mathsf T}$$
satisfait toutes ces équations, la dernière grâce à $\zeta_j^n=1$. Comme les valeurs propres ainsi réalisées sont distinctes, **les $v_j$ forment une base propre et $\operatorname{Sp}(M_n)=\mathbb U_n$**.

> [!PIEGE]
> Un polynôme annulateur donne une inclusion pour le spectre, pas forcément une égalité. La construction d’un vecteur propre pour chacune de ses racines justifie ici l’égalité.

### Q16
> [!INDICATION]
> Identifier la colonne de numéro $q$ en fonction des vecteurs de Q15. Dans quel ordre les valeurs propres apparaissent-elles ?

#### Solution

Le terme de ligne $p$ de la colonne $q$ est $(\omega_n^{q-1})^{p-1}$. La colonne est donc $v_{q-1}$. Comme ces colonnes forment une base, $\Phi_n$ est inversible.

**Rappel de changement de base :** si les colonnes d’une matrice de passage sont des vecteurs propres, la matrice dans la nouvelle base est diagonale, dans le même ordre que les colonnes. Sans calculer l’inverse,
$$\boxed{\Phi_n^{-1}M_n\Phi_n=\operatorname{diag}(1,\omega_n,\ldots,\omega_n^{n-1})}$$

### Q17
> [!INDICATION]
> Comparer la première ligne de $M_n^k$ et celle de la circulante à représenter. Vérifier ensuite les autres lignes avec la congruence de Q14.

#### Solution

Pour $0\le k<n$, le coefficient $(i,j)$ de $M_n^k$ indique si $j-i$ a pour reste $k$ modulo $n$. Chaque position de la matrice correspond à un et un seul de ces restes. Or dans la circulante de première ligne $(t_0,\ldots,t_{n-1})$, toutes les positions de reste $k$ ont pour coefficient $t_k$. On obtient donc
$$A=\sum_{k=0}^{n-1}t_kM_n^k.$$
Le polynôme demandé est **$P(X)=\sum_{k=0}^{n-1}t_kX^k$**. Ses coefficients sont entièrement déterminés par la première ligne si l’on impose le degré strictement inférieur à $n$.

### Q18
> [!INDICATION]
> Quel multiple polynomial peut-on retrancher à $P$ sans changer son évaluation en $M_n$ ?

#### Solution

Effectuons la division euclidienne par le polynôme annulateur de Q14 :
$$P=(X^n-1)Q+R,$$
avec $\deg R<n$ ou $R=0$. À l’évaluation, le terme contenant $M_n^n-I_n$ disparaît, donc $P(M_n)=R(M_n)$.

Notons $r_0,\ldots,r_{n-1}$ les coefficients de $R$, complétés par des zéros si nécessaire. Le coefficient $(i,j)$ de $R(M_n)$ est $r_k$, où $k$ est le reste de $j-i$ modulo $n$, d’après Q14. C’est précisément la règle d’une circulante. Ainsi **tout polynôme en $M_n$ est une circulante**, quel que soit son degré initial.

### Q19
> [!INDICATION]
> Utiliser la description polynomiale pour les opérations linéaires et le produit. Pour la transposition, se demander quel déplacement effectue la permutation transposée.

#### Solution

Les deux questions précédentes identifient l’ensemble des circulantes à $\mathbb C[M_n]$. C’est l’image d’une application linéaire, donc un sous-espace vectoriel ; de plus, chaque circulante est de Toeplitz par définition. Pour le produit, il suffit de multiplier les polynômes :
$$P(M_n)Q(M_n)=(PQ)(M_n).$$
Enfin, les colonnes de la matrice de permutation $M_n$ forment une base orthonormée réelle. Sa transposée est son inverse, c’est-à-dire $M_n^{n-1}$. On a donc
$$P(M_n)^{\mathsf T}=P(M_n^{n-1}),$$
qui est encore un polynôme en $M_n$. **Le sous-espace des circulantes est stable par produit et par transposition.**

> [!PIEGE]
> La stabilité par produit ne s’étend pas à toutes les matrices de Toeplitz. Par exemple $D_1D_{-1}=\operatorname{diag}(1,\ldots,1,0)$ n’a pas sa diagonale principale constante.

### Q20
> [!INDICATION]
> Si l’action de $M_n$ sur un vecteur est connue, appliquer successivement les puissances puis utiliser la linéarité.

#### Solution

Écrivons $A=P(M_n)$ avec le polynôme de Q17. Comme $M_n^kv_j=\zeta_j^kv_j$, on obtient
$$Av_j=P(\zeta_j)v_j.$$
La famille des $v_j$ de Q15 ne dépend pas de $A$ et reste une base. **C’est une base propre commune à toutes les circulantes.** Les valeurs propres portées par ses vecteurs sont
$$\boxed{P(\omega_n^j)=\sum_{k=0}^{n-1}t_k\omega_n^{jk}\qquad(0\le j<n)}$$
Si plusieurs indices donnent la même valeur, leurs vecteurs engendrent ensemble l’espace propre correspondant. Il n’est donc pas nécessaire que les valeurs affichées soient distinctes pour conclure à la diagonalisabilité.

## Partie III — Étude des matrices cycliques

« Circulante » décrit la disposition des coefficients ; « cyclique » signifie qu’un vecteur et ses itérés forment une base. On part de cette seconde notion, indépendante de la première. Dans III.A, on travaille sur $\mathbb C$ ; à partir de III.B, sur $\mathbb R$.

### III.A – Endomorphismes et matrices cycliques

### Q21
> [!INDICATION]
> Dans le sens direct, lire séparément les $n-1$ premières colonnes dans la base des itérés et la toute dernière colonne.

> [!INDICATION]
> Dans l’autre sens, chercher un vecteur cyclique pour la matrice compagnon elle-même, puis le transporter par le changement de base.

#### Solution

Notons $f=f_M$ et supposons $b_j=f^{j-1}(x_0)$, pour $1\le j\le n$, en base. L’image de $b_j$ est $b_{j+1}$ pour $j<n$. Les premières colonnes ont donc un $1$ juste sous la diagonale et des zéros ailleurs. Pour l’image du dernier vecteur, la base donne une décomposition unique :
$$f^n(x_0)=\sum_{k=0}^{n-1}a_k f^k(x_0).$$
Ces coordonnées forment exactement la dernière colonne de $C(a_0,\ldots,a_{n-1})$. C’est la matrice de $f$ dans cette base.

Réciproquement, si $S^{-1}MS=C$, les vecteurs $C^ke_1=e_{k+1}$, pour $0\le k<n$, forment la base canonique. En posant $x_0=Se_1$, on obtient $M^kx_0=Se_{k+1}$. La famille de ces colonnes est une base puisque $S$ est inversible. **L’équivalence est prouvée.**

### III.A.1) Cas d’un endomorphisme diagonalisable

### Q22
> [!INDICATION]
> Écrire en colonnes les coordonnées des itérés dans la base propre. Quels défauts peut-on détecter sur les lignes ?

> [!INDICATION]
> Pour prouver la liberté, interpréter une relation entre colonnes comme l’évaluation d’un polynôme de degré inférieur à $n$.

#### Solution

La $i$-ième coordonnée de $f_M^k(u)$ est $u_i\lambda_i^k$. Dans la matrice des itérés, la ligne $i$ est donc
$$u_i(1,\lambda_i,\lambda_i^2,\ldots,\lambda_i^{n-1}).$$
Un coefficient $u_i$ nul donne une ligne nulle. Deux valeurs propres égales donnent, lorsque les deux coefficients sont non nuls, des lignes proportionnelles. Dans chaque situation la matrice n’est pas inversible.

Pour la réciproque, supposons tous les $u_i$ non nuls et toutes les $\lambda_i$ distinctes. Une relation linéaire entre les colonnes, de coefficients $c_0,\ldots,c_{n-1}$, fournit le polynôme $P(X)=\sum_{k=0}^{n-1}c_kX^k$. Ligne par ligne, la relation dit que $u_iP(\lambda_i)=0$. Ainsi $P$ a au moins $n$ racines distinctes ; de degré strictement inférieur à $n$ s’il est non nul, il est nécessairement nul. La famille est libre et compte $n$ éléments. Finalement,
$$\boxed{u\text{ est cyclique}\ \Longleftrightarrow\
(\forall i,\ u_i\ne0)\ \text{et les }\lambda_i\text{ sont deux à deux distinctes}}$$

> [!METHODE]
> Les lignes $(1,\lambda_i,\ldots,\lambda_i^{n-1})$ forment une matrice de Vandermonde. Penser à l’évaluation des polynômes permet d’en justifier l’inversibilité sans retenir le signe de son déterminant.

### Q23
> [!INDICATION]
> La question porte maintenant sur l’existence d’un vecteur. Parmi les deux conditions de Q22, laquelle dépend du choix de ce vecteur ?

#### Solution

Si $f_M$ est diagonalisable et possède un vecteur cyclique, Q22 exige que ses valeurs propres soient toutes distinctes. Inversement, si $f_M$ possède $n$ valeurs propres distinctes, prenons $u=e_1+\cdots+e_n$ dans une base propre. Tous ses coefficients valent $1$, donc Q22 s’applique.

Ainsi **un endomorphisme diagonalisable est cyclique si et seulement s’il possède $n$ valeurs propres distinctes**. Dans ce cas, on peut choisir pour vecteur cyclique tout vecteur dont aucune composante dans la somme directe des droites propres n’est nulle, et seulement ces vecteurs. La condition ne dépend pas de la normalisation des $e_i$.

### III.A.2) Éléments propres de la matrice compagnon

### Q24
> [!INDICATION]
> Partir de la dernière ligne et remonter. Il est préférable d’exprimer les coordonnées en fonction de la dernière plutôt que de diviser par $\lambda$.

> [!INDICATION]
> Garder la première ligne pour le test de compatibilité. Pour la réciproque, il faudra effectivement produire une solution non nulle.

#### Solution

Notons $C$ la matrice compagnon de l’énoncé. Ses équations sont
$$\begin{aligned}
a_0x_n&=\lambda x_1,\\
x_{j-1}+a_{j-1}x_n&=\lambda x_j &&(2\le j\le n).
\end{aligned}$$
La dernière ligne donne $x_{n-1}=(\lambda-a_{n-1})x_n$ ; l’avant-dernière donne alors $x_{n-2}$, et ainsi de suite. Formalisons cette remontée avec $p_n=1$ et
$$p_{j-1}(X)=Xp_j(X)-a_{j-1}\qquad(2\le j\le n).$$
Toutes les lignes sauf la première sont satisfaites exactement lorsque $x_j=p_j(\lambda)x_n$ pour chaque $j$. Si $x_n=0$, toutes les coordonnées sont nulles. Pour un vecteur propre, il faut donc $x_n\ne0$. La première ligne impose alors $\lambda p_1(\lambda)-a_0=0$.

En déroulant la récurrence, le polynôme obtenu est
$$\boxed{H(X)=Xp_1(X)-a_0=X^n-\sum_{m=0}^{n-1}a_mX^m}$$
Si $\lambda$ en est racine, prenons $x_n=1$, puis les coordonnées calculées ci-dessus. Les dernières lignes sont satisfaites par construction et la première l’est par $H(\lambda)=0$. C’est un vecteur non nul : **la condition sur $\lambda$ est nécessaire et suffisante**, même pour $\lambda=0$.

### Q25
> [!INDICATION]
> Une fois la compatibilité acquise en Q24, combien de paramètres peut-on choisir librement ? Normaliser l’un d’eux pour donner un générateur.

#### Solution

Pour une racine $\lambda$ de $H$, on peut choisir arbitrairement $x_n$ et toutes les autres coordonnées sont imposées. La récurrence de Q24 s’explicite en
$$p_j(\lambda)=\lambda^{n-j}-\sum_{m=j}^{n-1}a_m\lambda^{m-j}.$$
En effet, cette formule donne $1$ pour $j=n$ et redonne la formule à l’indice $j-1$ après multiplication par $\lambda$ et soustraction de $a_{j-1}$. Le choix $x_n=1$ donne donc le générateur
$$w_\lambda=(p_1(\lambda),p_2(\lambda),\ldots,p_n(\lambda))^{\mathsf T}.$$
Son dernier coefficient vaut $1$. **L’espace propre est $\mathbb C w_\lambda$, de dimension un**, quelle que soit la multiplicité de la racine dans $H$.

### Q26
> [!INDICATION]
> Compter la dimension de la somme des sous-espaces propres, en utilisant Q25 et l’invariance de leurs dimensions par similitude.

#### Solution

Une matrice cyclique est semblable à une matrice compagnon. Chacun de ses sous-espaces propres est donc de dimension un. Les sous-espaces propres relatifs à des valeurs distinctes étant en somme directe, la dimension totale disponible pour former une base propre est exactement le nombre de valeurs propres distinctes.

Il y a donc une base propre **si et seulement s’il y a $n$ valeurs propres distinctes**. D’après Q24, cela signifie que $H$, de degré $n$, a $n$ racines simples.

> [!PIEGE]
> Le spectre simple est toujours une condition suffisante de diagonalisabilité, mais il n’est pas nécessaire en général. Il le devient ici grâce à la dimension **un** de chaque espace propre.

### III.A.3) Commutant d’un endomorphisme cyclique

### Q27
> [!INDICATION]
> Vérifier la commutation pour un monôme avant de la vérifier pour un polynôme.

#### Solution

Notons $f=f_M$. Composer $f^j$ avec $f$ donne $f^{j+1}$, de quelque côté que l’on compose. Cela reste vrai pour $j=0$ en prenant $f^0=\mathrm{Id}$. La composition étant bilinéaire, toute combinaison linéaire des $f^j$ commute également avec $f$. Ainsi **$P(f)\in\mathcal C(f)$**. Ce sens de l’inclusion ne nécessite pas la cyclicité.

### Q28
> [!INDICATION]
> Décomposer une seule image, celle de $x_0$, dans la base cyclique.

> [!INDICATION]
> Une fois un polynôme candidat trouvé, comparer les deux endomorphismes sur les autres vecteurs de cette même base.

#### Solution

Puisque $x_0,f(x_0),\ldots,f^{n-1}(x_0)$ forment une base, il existe d’uniques coefficients $\alpha_j$ tels que
$$g(x_0)=\sum_{j=0}^{n-1}\alpha_j f^j(x_0).$$
Posons $P(X)=\sum_{j=0}^{n-1}\alpha_jX^j$. Pour le moment, on sait seulement que $g(x_0)=P(f)x_0$. Mais $g$ commute avec chaque puissance de $f$ et il en va de même de $P(f)$. Pour tout $0\le k<n$,
$$\begin{aligned}
g(f^kx_0)&=f^k g(x_0)\\
&=f^k P(f)x_0\\
&=P(f)(f^kx_0).
\end{aligned}$$
L’égalité porte désormais sur tous les vecteurs d’une base. On peut conclure que **$g=P(f)$**, ce qui est le développement demandé.

> [!METHODE]
> Pour un endomorphisme qui commute avec $f$, l’image d’un vecteur cyclique détermine toutes les images de la base des itérés. C’est la raison précise pour laquelle une seule décomposition de vecteur suffit.

### Q29
> [!INDICATION]
> Rassembler les deux inclusions. Pour tester l’unicité de la représentation de degré inférieur à $n$, appliquer une relation éventuelle à $x_0$.

#### Solution

Q27 donne l’inclusion des polynômes en $f$ dans le commutant. Q28 fournit la réciproque, avec une borne sur le degré du représentant :
$$\boxed{\mathcal C(f)=\mathbb C[f]=\operatorname{Vect}(\mathrm{Id},f,\ldots,f^{n-1})}$$
Une combinaison des $n$ puissances affichées ne peut être l’endomorphisme nul que si, après application à $x_0$, la combinaison correspondante des vecteurs de la base cyclique est nulle. Tous les coefficients doivent donc être nuls. La famille affichée est une base : le commutant a dimension $n$ et le représentant de degré strictement inférieur à $n$ est unique.

### III.A.4) Cas de la matrice $N$

### Q30
> [!INDICATION]
> Lire la diagonale pour le spectre, puis les colonnes pour l’action sur les vecteurs de la base canonique.

#### Solution

La matrice est triangulaire inférieure de diagonale nulle. Son polynôme caractéristique est donc $X^n$ : sa seule valeur propre est $0$. Pour $j<n$, on a $Ne_j=e_{j+1}$ ; le dernier vecteur $e_n$ est envoyé sur $0$. Appliquer $N$ à une colonne de coordonnées $x_1,\ldots,x_n$ donne ainsi les coordonnées $0,x_1,\ldots,x_{n-1}$. Le noyau est exactement
$$\boxed{E_0(N)=\mathbb C e_n}$$
Cet unique espace propre n’est pas tout l’espace puisque $n\ge2$. **$N$ n’est pas diagonalisable.**

### Q31
> [!INDICATION]
> Essayer un vecteur canonique situé à l’une des extrémités du décalage effectué par $N$.

#### Solution

Partons de $e_1$. Avant d’atteindre le vecteur nul, on parcourt les $n$ vecteurs canoniques :
$$N^je_1=e_{j+1}\qquad(0\le j<n).$$
C’est exactement la condition i de Q21. **$N$ est cyclique.** Ainsi, la cyclicité n’implique pas la diagonalisabilité : Q30 et Q31 donnent un même exemple qui distingue les deux propriétés.

### Q32
> [!INDICATION]
> Passer du commutant abstrait de Q29 à une description des coefficients : sur quelles cases trouve-t-on les $1$ de $N^j$ ?

#### Solution

Puisque $N$ est cyclique, une matrice commute avec $N$ si et seulement si elle est de la forme $\sum_{j=0}^{n-1}c_jN^j$. La puissance $N^j$ envoie $e_h$ sur $e_{h+j}$ si $h+j\le n$, et sur $0$ sinon. Sa diagonale d’ordre $-j$ est donc remplie de $1$, tout le reste étant nul. Cela inclut $j=0$ pour la diagonale principale.

La somme précédente a ainsi pour valeur $c_j$ sur toute la diagonale d’ordre $-j$ et vaut zéro au-dessus de la diagonale principale. Réciproquement, chaque matrice de cette forme s’obtient en prenant pour $c_j$ la valeur de sa $j$-ième sous-diagonale. **Le commutant est exactement l’ensemble des Toeplitz triangulaires inférieures.**

### III.B – Quelques résultats de calcul matriciel dans $\mathcal M_n(\mathbb R)$

Désormais les matrices sont réelles. Attention à la distinction entre $D_k$, **une** matrice dont la diagonale d’ordre $k$ est remplie de $1$, et $\Delta_k$, **tout** l’espace des matrices portées par cette diagonale, dont les entrées peuvent varier. Les espaces $H_k$ sont décroissants : appartenir à $H_k$ signifie que les diagonales d’ordre strictement inférieur à $k$ sont nulles. On prend nulles les composantes d’ordre hors de $[1-n,n-1]$.

### Q33
> [!INDICATION]
> Suivre l’indice de sommation dans la formule d’un coefficient de produit. Quelles différences entre indices peuvent correspondre à un terme non nul ?

#### Solution

Écrivons
$$(AB)_{pq}=\sum_{h=1}^n a_{ph}b_{hq}.$$
Un terme ne peut être non nul que si $h-p=i$ pour le coefficient de $A$, et $q-h=j$ pour celui de $B$. L’addition de ces deux contraintes donne $q-p=i+j$. Par conséquent toutes les entrées situées ailleurs que sur cette diagonale sont nulles :
$$\boxed{AB\in\Delta_{i+j}}$$
Si $i+j$ est hors des ordres possibles, le raisonnement dit que toutes les entrées du produit sont nulles, ce qui est bien la convention de l’énoncé.

### Q34
> [!INDICATION]
> Décomposer chaque facteur en diagonales et multiplier par bilinéarité. On cherche une borne inférieure sur les ordres obtenus.

#### Solution

Les composantes $A^{(r)}$ qui interviennent ont $r\ge i$, celles de $B$ ont un ordre $s\ge j$. Le produit est la somme finie
$$AB=\sum_{r\ge i,\ s\ge j} A^{(r)}B^{(s)},$$
où seules les diagonales existantes sont à considérer. Q33 place le terme d’indices $r,s$ dans $\Delta_{r+s}$. Comme $r+s\ge i+j$, chacun appartient à $H_{i+j}$, de même que leur somme. Ainsi **$AB\in H_{i+j}$**.

> [!METHODE]
> Pour borner l’ordre des diagonales d’un produit, on n’a pas besoin de leurs valeurs : additionner les ordres minimaux suffit. Des annulations peuvent relever cet ordre minimal, mais pas l’abaisser.

### III.B.1) Conjugaison par $I_n+C$

### Q35
> [!INDICATION]
> Penser à la somme géométrique finie, dont le reste est ici une puissance d’une matrice nilpotente.

#### Solution

L’énoncé autorise à utiliser $C^n=0$. Posons $U=\sum_{p=0}^{n-1}(-C)^p$. En multipliant par $I_n+C$, les puissances intermédiaires se compensent deux à deux :
$$\begin{aligned}
(I_n+C)U&=I_n-(-C)^n\\
&=I_n.
\end{aligned}$$
Le produit dans l’autre ordre est identique puisque $U$ est un polynôme en $C$. La matrice est bien inversible et
$$\boxed{(I_n+C)^{-1}=I_n-C+C^2+\cdots+(-1)^{n-1}C^{n-1}}$$
Aucune hypothèse de petitesse sur $C$ n’intervient : l’identité est finie.

### Q36
> [!INDICATION]
> Localiser les puissances de $C$ au moyen de Q33. Que se passe-t-il lorsque l’ordre calculé dépasse la dernière surdiagonale ?

#### Solution

La matrice $C$ est portée par la diagonale d’ordre $k+1$, strictement positif. Par récurrence à l’aide de Q33, $C^p$ est portée par la diagonale d’ordre $p(k+1)$. Pour $p=n$, celle-ci n’existe plus, donc $C^n=0$. On peut appliquer Q35 à $P=I_n+C$. Chaque terme de l’inverse appartient à l’espace correspondant à son ordre :
$$\boxed{P^{-1}\in\bigoplus_{p=0}^{n-1}\Delta_{p(k+1)}}$$
Le terme constant est $I_n$ ; tous les autres ont un ordre au moins $k+1$. Retenons pour la suite les deux informations
$$\begin{aligned}
P^{-1}&\in H_0,\\
P^{-1}-I_n&\in H_{k+1}.
\end{aligned}$$

### Q37
> [!INDICATION]
> Avant de développer l’inverse, factoriser la différence $\varphi(M)-M$ en mettant $P^{-1}$ à gauche.

#### Solution

La différence entre la matrice conjuguée et la matrice initiale se calcule exactement :
$$\begin{aligned}
\varphi(M)-M&=P^{-1}(MP-PM)\\
&=P^{-1}(MC-CM).
\end{aligned}$$
Pour $M\in\Delta_i$, les deux termes $MC$ et $CM$ sont dans $\Delta_{i+k+1}$. Le facteur $P^{-1}\in H_0$ ne peut abaisser l’ordre minimal du produit, d’après Q34. La différence est donc dans $H_{i+k+1}$, inclus dans $H_{k+1}$ pour les indices considérés. **Il suffit de prendre $M'=\varphi(M)-M$.**

> [!METHODE]
> Cette factorisation est plus précise qu’un développement tronqué : elle est exacte et ne laisse qu’un seul produit dont il faut estimer l’ordre.

### Q38
> [!INDICATION]
> Appliquer la même factorisation à $N$. Cette matrice a un ordre négatif : isoler le terme provenant de l’identité dans $P^{-1}$.

#### Solution

L’ordre de $N$ est $-1$. Ainsi $D=NC-CN$ est dans $\Delta_k$, et non dans $\Delta_{k+1}$. L’identité de Q37 s’écrit $\varphi(N)-N=P^{-1}D$. En séparant le terme constant de l’inverse, on trouve
$$\varphi(N)=N+D+(P^{-1}-I_n)D.$$
Dans le dernier produit, les ordres minimaux sont $k+1$ et $k$. Leur somme vaut $2k+1$, qui est au moins $k+1$, même pour $k=0$. Par conséquent **$N'=(P^{-1}-I_n)(NC-CN)$ appartient à $H_{k+1}$**. Le seul terme correctif à garder à l’ordre $k$ est bien $NC-CN$.

### Q39
> [!INDICATION]
> Traiter séparément la sous-diagonale $N$ et la partie triangulaire supérieure $T$. Pour lire une égalité à l’ordre $k$, les termes de $H_{k+1}$ peuvent être écartés.

#### Solution

La triangularité de $T$ donne $T\in H_0$. Q34 place donc $TC$ et $CT$ dans $H_{k+1}$. En utilisant l’identité exacte de Q37 puis $P^{-1}\in H_0$, on obtient $\varphi(T)-T\in H_{k+1}$.

Additionnons avec le résultat de Q38. Pour un certain $R\in H_{k+1}$, on a
$$B=A+NC-CN+R.$$
Ici $A\in H_{-1}$, le commutateur est dans $\Delta_k$, et le reste est porté strictement au-dessus de l’ordre $k$. Cette écriture prouve d’abord $B\in H_{-1}$ : rien n’a été créé sous la première sous-diagonale. Elle permet ensuite de lire
$$\begin{aligned}
B^{(i)}&=A^{(i)} &&(-1\le i<k),\\
B^{(k)}&=A^{(k)}+NC-CN.
\end{aligned}$$
En particulier **$B$ est encore de la forme $N+$ une matrice triangulaire supérieure**. C’est ce qui autorisera plusieurs changements de base successifs.

### III.C – L’opérateur de Sylvester

### Q40
> [!INDICATION]
> Reformuler l’appartenance au noyau comme une relation de commutation. Revenir au résultat obtenu pour $N$ en III.A.4.

#### Solution

Par définition, $\mathcal S(X)=0$ signifie que $NX=XN$. Q32 a déjà déterminé ce commutant sur $\mathbb C$. Pour une matrice réelle, la description s’écrit
$$X=\sum_{p=0}^{n-1}c_pN^p,\qquad c_p\in\mathbb R,$$
car les coefficients $c_p$ sont précisément les coefficients successifs de la première colonne de $X$. Réciproquement, chaque combinaison réelle de ces puissances commute avec $N$. Donc **$\ker\mathcal S$ est l’espace des matrices de Toeplitz réelles triangulaires inférieures**.

### Q41
> [!INDICATION]
> Reprendre la règle d’addition des ordres pour chacun des deux produits d’un commutateur. Quels sont les ordres de $N$ et de sa transposée ?

#### Solution

Comme $N$ est dans $\Delta_{-1}$, les produits $NX$ et $XN$ sont dans $\Delta_k$ dès que $X\in\Delta_{k+1}$. Leur différence y reste. Pour $Y\in\Delta_k$, les produits $N^{\mathsf T}Y$ et $YN^{\mathsf T}$ sont dans $\Delta_{k+1}$, puisque la transposée de $N$ est dans $\Delta_1$. Cela démontre les deux inclusions :
$$\begin{aligned}
\mathcal S(\Delta_{k+1})&\subset\Delta_k,\\
\mathcal S^*(\Delta_k)&\subset\Delta_{k+1}.
\end{aligned}$$
Les restrictions de l’énoncé agissent donc entre les mêmes deux espaces, dans des sens opposés.

### Q42
> [!INDICATION]
> Calculer la transposée de $NX-XN$. Dans la trace, permuter cycliquement les facteurs pour remettre $X^{\mathsf T}$ en tête.

> [!INDICATION]
> Traduire « $Y$ est orthogonal à toute l’image » avec l’identité obtenue. Dans quel espace se trouve le vecteur $\mathcal S^*_kY$ que l’on teste ?

#### Solution

Pour $X\in\Delta_{k+1}$ et $Y\in\Delta_k$, le produit scalaire donne
$$\begin{aligned}
\langle\mathcal S_{k+1}X,Y\rangle
&=\operatorname{tr}(X^{\mathsf T}N^{\mathsf T}Y)-\operatorname{tr}(N^{\mathsf T}X^{\mathsf T}Y)\\
&=\operatorname{tr}(X^{\mathsf T}N^{\mathsf T}Y)-\operatorname{tr}(X^{\mathsf T}YN^{\mathsf T})\\
&=\operatorname{tr}\big(X^{\mathsf T}(N^{\mathsf T}Y-YN^{\mathsf T})\big)\\
&=\langle X,\mathcal S^*_kY\rangle .
\end{aligned}$$
À la deuxième ligne, on a utilisé la cyclicité de la trace, sans supposer que les matrices commutent.

Supposons maintenant que $Y$ soit orthogonal à l’image de $\mathcal S_{k+1}$. Pour tout $X\in\Delta_{k+1}$, l’identité donne $\langle X,\mathcal S^*_kY\rangle=0$. Or, par Q41, on peut prendre pour $X$ la matrice $\mathcal S^*_kY$ elle-même. Sa norme est donc nulle, d’où $Y\in\ker(\mathcal S^*_k)$. La réciproque résulte directement de la même identité.

Ainsi, **dans $\Delta_k$**, le noyau est l’orthogonal de l’image. Un sous-espace et son orthogonal étant supplémentaires en dimension finie,
$$\boxed{\Delta_k=\ker(\mathcal S^*_k)\overset{\perp}{\oplus}\operatorname{Im}(\mathcal S_{k+1})}$$

### Q43
> [!INDICATION]
> Identifier d’abord les matrices de $\Delta_k$ qui appartiennent au noyau admis pour $\mathcal S^*$. Décomposer ensuite $A^{(k)}$ selon Q42.

> [!INDICATION]
> Comparer la composante à supprimer à la correction de Q39. Quel signe faut-il donner au commutateur ?

#### Solution

Si $0\le k<n$, une matrice portée par la diagonale d’ordre $k$ est de Toeplitz triangulaire supérieure exactement lorsqu’elle est un multiple de $D_k$. L’information admise sur le noyau de $\mathcal S^*$ donne donc $\ker(\mathcal S^*_k)=\mathbb R D_k$. Par Q42, il existe une décomposition
$$A^{(k)}=\tau D_k+Y,\qquad Y\in\operatorname{Im}(\mathcal S_{k+1}).$$
Le premier terme est celui que l’on veut garder. Comme $-Y$ est aussi dans l’image, choisissons $C\in\Delta_{k+1}$ tel que $\mathcal S(C)=-Y$. Avec $P=I_n+C$, qui est inversible par Q36, posons $L=P^{-1}AP$. Q39 donne
$$\begin{aligned}
L^{(k)}&=A^{(k)}+\mathcal S(C)\\
&=\tau D_k.
\end{aligned}$$
Toutes les diagonales d’ordre $-1\le i<k$ ont été conservées. **On a donc réalisé la modification demandée par similitude**, et non par une simple addition à $A$. Pour $k=n-1$, la diagonale a déjà un seul coefficient. Pour $k\ge n$, il n’y a aucune case à traiter : on peut garder $A$.

**Complément : quelle constante obtient-on ?** Le terme $\tau D_k$ est la projection orthogonale de $A^{(k)}$ sur la droite $\mathbb R D_k$. Le produit scalaire de deux matrices est la somme des produits de leurs coefficients homologues. Comme $D_k$ comporte $n-k$ coefficients égaux à $1$, on trouve pour $0\le k<n$
$$\boxed{\tau=\frac{1}{n-k}\sum_{i=1}^{n-k}a_{i,i+k}}$$
La modification conserve donc la moyenne de la diagonale qu’on est en train de traiter et en annule les écarts à cette moyenne.

### Q44
> [!INDICATION]
> Revenir à la forme semblable fournie par la cyclicité. Où sont situés les coefficients par lesquels elle diffère de $N$ ?

> [!INDICATION]
> Choisir l’ordre des opérations de Q43 de façon à ne jamais défaire un travail déjà effectué. Vérifier que l’hypothèse « $N+T$ » reste vraie au pas suivant.

#### Solution

Partons d’une matrice cyclique réelle $M$. Avec une base cyclique réelle, la preuve de Q21 donne directement une matrice compagnon réelle. Si l’on part de la définition de la cyclicité sur $\mathbb C$, justifions l’existence de cette base réelle. Soit $u+\mathrm i v$ un vecteur cyclique complexe, avec $u,v$ réels. L’expression
$$h(t)=\det\big(u+tv,M(u+tv),\ldots,M^{n-1}(u+tv)\big)$$
est un polynôme en $t$, et $h(\mathrm i)\ne0$. Ce polynôme n’est pas identiquement nul ; il existe donc un réel $t$ qui n’en est pas racine. Le vecteur réel $u+tv$ est cyclique.

Dans la matrice compagnon $A_0$, les $n-1$ premières colonnes sont celles de $N$. Toute la différence est concentrée dans la dernière colonne, donc $A_0=N+T_0$ avec $T_0$ triangulaire supérieure. On peut appliquer Q43.

Procédons par **ordres croissants**, à partir de $k=0$. Supposons obtenue une matrice $A_k=N+T_k$, semblable à $M$, dont les diagonales d’ordres $0,\ldots,k-1$ sont constantes. Cette dernière condition est vide au départ. Par Q43, un nouveau changement de base rend constante la diagonale d’ordre $k$. Par Q39, il laisse en place toutes les diagonales précédemment traitées, conserve la sous-diagonale de $N$ et ne crée rien au-dessous. La nouvelle matrice $A_{k+1}$ vérifie donc l’hypothèse nécessaire au pas suivant.

Après le traitement des ordres $0$ à $n-1$, on obtient pour certains réels $\tau_k$ une matrice de la forme
$$A_n=N+\sum_{k=0}^{n-1}\tau_kD_k.$$
Ses diagonales supérieures et principale sont constantes, sa première sous-diagonale vaut $1$ et les autres valent $0$. Elle est de Toeplitz et tous les changements de base étaient réels. **Toute matrice cyclique réelle est donc semblable sur $\mathbb R$ à une matrice de Toeplitz.**

> [!PIEGE]
> Q43 ne garantit pas que les diagonales situées **au-dessus** de celle en cours soient préservées. En traitant les ordres dans le sens décroissant, on perdrait l’argument de récurrence.

## Bilan

- **Trois décalages à distinguer.** Dans I.C, il y a deux bords nuls : ils conduisent à des sinus. Dans II, il y a un retour périodique : il conduit aux racines de l’unité. Dans III.A.4, il y a une chaîne finie terminée par zéro : elle fournit une base cyclique mais pas une base propre.
- **Un test de cyclicité.** Pour un endomorphisme diagonalisable, écrire les itérés en base propre ramène la liberté à l’évaluation d’un polynôme en $n$ points. Pour un endomorphisme déjà connu comme cyclique, appliquer les relations au seul vecteur cyclique suffit souvent à les identifier.
- **La preuve finale à savoir reconstruire.** Q39 calcule ce qu’un changement de base peut modifier ; Q42 distingue ce qu’il faut garder de ce qu’il est possible d’annuler ; Q44 choisit l’ordre dans lequel agir. Sans le maintien de la forme $N+T$, une seule diagonale serait traitée, et non toute la matrice.
- **Pour vérifier ses acquis**, refaire Q13 sans supposer par avance que les candidats sont des valeurs propres, puis Q43 en retrouvant le signe de $NC-CN$ à partir de $P^{-1}AP-A$. Ces deux vérifications portent sur les passages décisifs du sujet.
