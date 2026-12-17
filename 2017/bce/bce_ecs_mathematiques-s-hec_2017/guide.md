# BCE ECS — Mathématiques S (HEC) 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Approcher et interpoler sont deux opérations différentes.** Le polynôme de Bernstein en un point $z$ est une moyenne pondérée de valeurs de $f$ : pourquoi cette moyenne tend-elle vers $f(z)$ ? Le polynôme de Lagrange, lui, reproduit exactement les valeurs prescrites : que devient son erreur *entre* deux nœuds ? La dernière question montre que cette erreur peut devenir arbitrairement grande, même pour une fonction de classe $C^\infty$.

- **Partie I, Q1 à Q4.** Deux matrices à distinguer, une diagonalisation, puis une interprétation des poids de Bernstein par la loi binomiale. Le programme Scilab combine deux approximations.
- **Partie II, Q5 et Q6.** La construction de la base de Lagrange repose sur le nombre de racines d’un polynôme. La formule du reste se démontre avec un nœud supplémentaire et le théorème de Rolle.
- **Partie III, Q7 à Q14.** On étudie $f_\rho(x)=1/(x^2+\rho^2)$. La difficulté est d’abord de majorer une dérivée dont l’ordre varie, puis de comparer deux produits à l’aide de Stirling et de sommes de Riemann.

**Gestion des quatre heures.** Une répartition possible est de consacrer une heure à la partie I, quarante minutes à la partie II, puis deux heures cinq à la partie III, en gardant quinze minutes de relecture. Q1, Q5 et Q7 fournissent de bons points d’entrée. En cas de blocage en Q8, utiliser sa majoration dans Q9c ; Q10 et Q11 peuvent ensuite être cherchées sans avoir achevé Q9.

## Partie I — Quelques propriétés des polynômes de Bernstein

On travaille dans $\mathbb R_n[X]$, de base canonique $\mathcal C_n=(1,X,\ldots,X^n)$, avec $A_k=X^k$. Le coefficient de $B_{n,k}=\binom nk X^k(1-X)^{n-k}$ dans la définition de $T_n(P)$ est la **valeur** $P(k/n)$, et non le coefficient de $X^k$ dans $P$.

### Q1
> [!INDICATION]
> Pour la première matrice, développer chaque polynôme et ranger ses coefficients dans une colonne. Pour la seconde, commencer par évaluer les trois monômes aux trois points d’échantillonnage.

> [!INDICATION]
> Une fois les valeurs propres lues sur la matrice triangulaire, revenir au polynôme général $a+bX+cX^2$ pour décrire les espaces propres.

#### Solution

**a)** Pour $n=2$, les développements sont
$$
\begin{aligned}
B_{2,0}&=1-2X+X^2,\\
B_{2,1}&=2X-2X^2,\\
B_{2,2}&=X^2.
\end{aligned}
$$
La première ligne de la matrice contient les termes constants ; la dernière contient les coefficients de degré deux. On trouve
$$
K_2=\begin{pmatrix}
1&0&0\\
-2&2&0\\
1&-2&1
\end{pmatrix}.
$$

**b)** Les coefficients diagonaux $1,2,1$ sont tous non nuls. La matrice triangulaire est inversible : ses colonnes sont indépendantes et **les trois polynômes forment une base** de l’espace de dimension trois.

**c)** Pour $A_0$, les trois valeurs utilisées comme poids sont $1,1,1$, et la somme des trois polynômes vaut $1$. Pour $A_1$, les poids sont $0,1/2,1$. Pour $A_2$, on doit les élever au carré. Cela donne
$$
\begin{aligned}
T_2(A_0)&=1,\\
T_2(A_1)&=\tfrac12 B_{2,1}+B_{2,2}\\
&=X,\\
T_2(A_2)&=\tfrac14 B_{2,1}+B_{2,2}\\
&=\tfrac12 X+\tfrac12 X^2.
\end{aligned}
$$
La matrice de l’endomorphisme est donc
$$
H_2=\begin{pmatrix}
1&0&0\\
0&1&1/2\\
0&0&1/2
\end{pmatrix}.
$$
Elle est triangulaire : les seules valeurs propres sont $1$ et $1/2$. L’image de $P=a+bX+cX^2$ a pour coefficients $a$, $b+c/2$ et $c/2$. Pour que $P$ soit fixé, il faut et il suffit que $c=0$. Pour que son image soit $P/2$, il faut et il suffit que $a=0$ et $b=-c$. Finalement,
$$
\begin{aligned}
E_1&=\operatorname{Vect}(1,X),\\
E_{1/2}&=\operatorname{Vect}(X^2-X).
\end{aligned}
$$

> [!PIEGE]
> $K_2$ décrit **une famille** ; $H_2$ décrit **une application**. C’est la diagonale de $H_2$ qui renseigne sur les valeurs propres de $T_2$.

### Q2
> [!INDICATION]
> Pour la liberté, chercher la plus petite puissance présente dans chaque $B_{n,k}$. Pour l’injectivité de l’opérateur, rechercher ce que la liberté impose aux valeurs de $P$.

> [!INDICATION]
> Pour les deux premiers monômes, utiliser le binôme ; dans la somme pondérée par $k$, absorber ce facteur dans le coefficient binomial.

> [!INDICATION]
> Dans la récurrence admise, ne suivre que la puissance la plus haute possible. Pour la diagonalisation, examiner à part les indices qui donnent le même coefficient diagonal.

#### Solution

**a)** Le terme constant de $(1-X)^{n-k}$ vaut $1$. Le terme de plus bas degré de $B_{n,k}$ est donc $\binom nk X^k$. Supposons qu’une combinaison linéaire de ces polynômes soit nulle avec au moins un coefficient non nul, et soit $j$ le plus petit indice correspondant. Le coefficient de $X^j$ dans la combinaison provient alors du seul $B_{n,j}$ ; il n’est pas nul. Contradiction. La famille est libre et comporte $n+1=\dim\mathbb R_n[X]$ éléments : **c’est une base**.

**b)** Chacune des applications $P\mapsto P(k/n)$ est linéaire. Il en est de même de $T_n$, dont les valeurs sont des polynômes de degré au plus $n$. Si $P$ est dans son noyau, la combinaison
$$
\sum_{k=0}^n P(k/n)B_{n,k}=0
$$
est écrite dans une base. Tous ses coefficients sont nuls. Un polynôme non nul de degré au plus $n$ ne pouvant s’annuler aux $n+1$ points distincts $k/n$, il vient $P=0$. Un endomorphisme injectif en dimension finie est bijectif : **$T_n$ est un automorphisme.**

**c)** Pour la constante $1$, la somme des $B_{n,k}$ est le développement de $(X+1-X)^n$ : elle vaut $1$. Pour $A_1$, le terme d’indice zéro disparaît. On emploie $k\binom nk=n\binom{n-1}{k-1}$ avant le changement d’indice $j=k-1$ :
$$
\begin{aligned}
T_n(A_1)
&=\sum_{k=1}^n\binom{n-1}{k-1}X^k(1-X)^{n-k}\\
&=X\sum_{j=0}^{n-1}\binom{n-1}{j}X^j(1-X)^{n-1-j}\\
&=X.
\end{aligned}
$$
En particulier, **tous les polynômes affines sont fixés**.

**d)** Notons $R_k=T_n(A_k)$. L’initialisation est $R_0=1$. Supposons $\deg R_k=k$, avec pour coefficient dominant $\alpha_k\ne0$. Dans
$$
R_{k+1}=\tfrac1n X(1-X)R_k'+XR_k,
$$
aucun terme ne dépasse le degré $k+1$. Au degré $k+1$, la dérivée apporte $-k\alpha_k/n$ et le terme $XR_k$ apporte $\alpha_k$. Cela vaut aussi pour $k=0$, où la dérivée est nulle. La somme $(1-k/n)\alpha_k$ n’est pas nulle tant que $k<n$. La récurrence établit **$\deg R_k=k$ pour $0\le k\le n$.**

**e)** En partant de $\alpha_0=1$ et en multipliant les rapports successifs, on obtient
$$
\begin{aligned}
\alpha_k&=\prod_{j=0}^{k-1}\left(1-\frac jn\right)\\
&=\frac{n!}{n^k(n-k)!}.
\end{aligned}
$$
La colonne d’indice $k$ de la matrice de $T_n$ contient les coefficients de $R_k$. Rien ne figure sous le degré $k$ dans cette colonne, et le coefficient diagonal vaut $\alpha_k$. La matrice est donc triangulaire supérieure. La première valeur diagonale, $1$, se répète une fois ; toutes celles d’indices $2$ à $n$ sont strictement décroissantes et inférieures à $1$, d’après la récurrence.

Pour chacune des $n-1$ valeurs propres simples, prenons un vecteur propre non nul. Pour $1$, prenons $1$ et $X$, indépendants d’après c). Les espaces propres distincts sont en somme directe ; on a donc une base de $n+1$ vecteurs propres. **$T_n$ est diagonalisable.** Si $n=1$, les deux polynômes fixés constituent déjà toute la base.

> [!METHODE]
> La connaissance du degré transforme une question sur un opérateur en question sur une matrice triangulaire. La triangularité fournit les valeurs propres, mais pas, à elle seule, la diagonalisation : il restait ici à traiter la valeur double.

### Q3
> [!INDICATION]
> Calculer les deux premiers paramètres de position et de dispersion de $Z_n/n$. Quelle inégalité relie la dispersion à une probabilité d’écart ?

> [!INDICATION]
> Pour l’espérance, séparer l’événement où l’erreur dépasse le seuil et son complémentaire. Utiliser la continuité pour le premier et la définition du seuil pour le second.

#### Solution

**a)** On fixe $z$. La loi binomiale donne $\mathbb E[Z_n]=nz$ et $\operatorname{Var}(Z_n)=nz(1-z)$. Après division de la variable par $n$, l’espérance est divisée par $n$ et la variance par $n^2$. Par conséquent, pour tout $\eta>0$,
$$
\begin{aligned}
\mathbb P(|\overline Z_n-z|\ge\eta)
&\le\frac{\operatorname{Var}(\overline Z_n)}{\eta^2}\\
&=\frac{z(1-z)}{n\eta^2}.
\end{aligned}
$$
Cette borne tend vers zéro. C’est exactement la **convergence en probabilité vers $z$**. Il n’est pas nécessaire de supposer les variables $Z_n$ indépendantes entre elles.

**b)** Les arguments auxquels sera appliquée la fonction $f$ restent dans $[0,1]$. Comme $|f|$ est continue sur ce segment, elle est bornée et y atteint sa borne supérieure. Le nombre $M=\max_{[0,1]}|f|$ existe.

**c)** Sur $U_n$, on ne dispose pas de la petitesse de l’erreur, mais chacun des deux termes est de module au plus $M$. Sur $U_n^c$, le seuil n’est pas dépassé. Les deux cas sont résumés par l’inégalité de variables aléatoires
$$
|f(\overline Z_n)-f(z)|\le 2M\mathbf 1_{U_n}+\varepsilon\mathbf 1_{U_n^c}.
$$

**d)** Pour tout $\varepsilon>0$, la continuité en $z$ fournit un $\eta>0$ tel que la condition $|u-z|<\eta$ suffise pour que $|f(u)-f(z)|\le\varepsilon$. Ainsi $U_n$ est inclus dans l’événement $|\overline Z_n-z|\ge\eta$ et sa probabilité tend vers zéro. Par c),
$$
\begin{aligned}
|\mathbb E[f(\overline Z_n)]-f(z)|
&\le\mathbb E\!\left[|f(\overline Z_n)-f(z)|\right]\\
&\le 2M\mathbb P(U_n)+\varepsilon.
\end{aligned}
$$
La limite supérieure du membre de gauche est au plus $\varepsilon$, quel que soit $\varepsilon>0$ : elle est nulle. Enfin, la probabilité $\mathbb P(Z_n=k)$ est précisément $B_{n,k}(z)$. La formule de transfert donne
$$
\begin{aligned}
\mathbb E[f(\overline Z_n)]
&=\sum_{k=0}^n f(k/n)\mathbb P(Z_n=k)\\
&=f_n(z).
\end{aligned}
$$
On a prouvé **$f_n(z)\to f(z)$ en chaque point du segment**, extrémités comprises.

> [!METHODE]
> La borne $2M$ sert à contrôler l’amplitude d’une erreur rare. Sans un tel contrôle, la seule convergence en probabilité ne justifierait pas le passage à l’espérance. Ici, on pourrait même choisir $\eta$ indépendant de $z$ par continuité uniforme, puis utiliser $z(1-z)\le 1/4$ pour obtenir une convergence uniforme.

### Q4
> [!INDICATION]
> Distinguer le nombre d’épreuves de Bernoulli dans un tirage et le nombre de répétitions de la simulation. Quelle est l’espérance d’un terme ajouté à la somme ?

#### Solution

**a)** Le générateur `grand` permet de demander un tableau $1$ par $1$ de variables binomiales. Une complétion est donc :

```scilab
function Z=binom(n,z)
    Z=grand(1,1,"bin",n,z);
endfunction
```

On peut aussi simuler $n$ uniformes indépendantes sur $[0,1]$ et compter combien sont inférieures à $z$ : chaque comparaison est alors une épreuve de Bernoulli de paramètre $z$.

**b)** Lors d’un passage dans la boucle, `binom(n,z)/n` simule $\overline Z_n$. La fonction du programme est $f(x)=-x\ln x$ pour $x>0$, prolongée continûment par $f(0)=0$. En notant $Y_j$ la valeur ajoutée lors du $j$-ième passage, les $Y_j$ sont indépendantes, de même loi et bornées. Leur espérance commune est $f_n(z)$, d’après Q3d. L’affichage `S/N` est leur moyenne empirique : la loi des grands nombres justifie l’estimation de **$f_{100}(0{,}4)$ par Monte-Carlo**.

La seconde méthode est déterministe : **l’approximation par les polynômes de Bernstein** remplace $f(z)$ par $f_n(z)$. La cible finale vaut donc $-0{,}4\ln(0{,}4)$, soit environ $0{,}3665$. Ce nombre n’est pas une prédiction de l’affichage exact.

> [!PIEGE]
> Augmenter $N$ à $n$ fixé rend la moyenne plus précise autour de $f_n(z)$, pas autour de sa limite par magie. L’écart total est la somme de l’erreur de simulation $S/N-f_n(z)$ et de l’erreur d’approximation $f_n(z)-f(z)$.

## Partie II — Les polynômes d’interpolation de Lagrange

On utilise ici des nœuds distincts, sans hypothèse d’espacement. Le fait algébrique essentiel est qu’un polynôme de degré au plus $n$ est déterminé par ses valeurs en $n+1$ points distincts. La régularité de la fonction n’interviendra que pour estimer l’erreur.

### Q5
> [!INDICATION]
> Pour prouver la bijectivité, comparer les dimensions et étudier les racines d’un polynôme du noyau.

> [!INDICATION]
> Pour construire $L_i$, imposer d’abord les zéros, puis normaliser la valeur au nœud restant. Pour les questions de coordonnées, appliquer $\Phi$ à la décomposition d’un polynôme dans cette famille.

#### Solution

**a)** Évaluer une combinaison linéaire revient à combiner linéairement les valeurs ; $\Phi$ est donc linéaire. Un élément du noyau s’annule en tous les $x_i$. Comme il y en a $n+1$ distincts, cet élément de $\mathbb R_n[X]$ est nul. Ainsi $\Phi$ est injective ; entre espaces de même dimension $n+1$, cela prouve que **$\Phi$ est un isomorphisme**.

**b)** On veut $L_i(x_j)=0$ pour $j\ne i$. Le produit des $X-x_j$ pour ces indices possède tous les zéros voulus. Sa valeur en $x_i$ est non nulle, puisque les nœuds sont distincts. En divisant le produit par cette valeur, on réalise exactement la condition $\Phi(L_i)=e_i$. Par unicité,
$$\boxed{L_i(X)=\prod_{\substack{0\le k\le n\\k\ne i}}\frac{X-x_k}{x_i-x_k}.}$$

**c)** On reconnaît $\Psi(P,Q)=\Phi(P)\cdot\Phi(Q)$, le point désignant le produit scalaire usuel dans $\mathbb R^{n+1}$. Cela donne la bilinéarité et la symétrie. De plus,
$$
\Psi(P,P)=\sum_{k=0}^n P(x_k)^2.
$$
Cette quantité est positive ou nulle ; si elle est nulle, chaque carré l’est et l’injectivité de $\Phi$ donne $P=0$. Il s’agit bien d’un produit scalaire. Comme $\Phi(L_i)=e_i$, les $L_i$ constituent une base et leurs produits scalaires sont ceux des $e_i$ : **la base $\mathcal L=(L_0,\ldots,L_n)$ est orthonormée**.

**d)** Si $P=\sum_i c_iL_i$, l’évaluation en $x_j$ donne $P(x_j)=c_j$. En particulier, pour écrire le monôme $X^j$ dans la base $\mathcal L$, on range en colonne ses valeurs $x_i^j$. La matrice de passage demandée, dont les colonnes expriment les vecteurs de la nouvelle base dans l’ancienne, est la matrice de Vandermonde
$$
A=\begin{pmatrix}
1&x_0&\cdots&x_0^n\\
1&x_1&\cdots&x_1^n\\
\vdots&\vdots&&\vdots\\
1&x_n&\cdots&x_n^n
\end{pmatrix}.
$$
Pour vérifier le sens, multiplions $A$ par les coefficients canoniques d’un polynôme : la ligne $i$ calcule bien $P(x_i)$. On a donc $[P]_{\mathcal L}=A[P]_{\mathcal C_n}$. Les colonnes de la matrice inverse sont, elles, les coefficients canoniques des produits obtenus en b).

**e)** On connaît les valeurs voulues $f(x_i)$. L’isomorphisme $\Phi$ fournit leur unique antécédent, et d) donne directement ses coordonnées :
$$\boxed{P_f(X)=\sum_{i=0}^n f(x_i)L_i(X).}$$
L’existence de l’interpolant ne requiert en fait que les valeurs aux nœuds, pas la continuité de $f$.

### Q6
> [!INDICATION]
> Comparer les deux interpolants à leurs nœuds communs, puis comparer leur différence avec le polynôme unitaire qui s’y annule.

> [!INDICATION]
> Ordonner tous les zéros de $f-Q_f$, y compris $\bar x$. Combien en reste-t-il au moins après chaque dérivation ? Regarder ensuite ce que devient le polynôme unitaire à l’ordre $n+1$.

#### Solution

**a)** $P_f$ et $Q_f$ coïncident avec $f$ en chacun des $x_k$. Leur différence a donc pour facteur chacun des $X-x_k$, et ces facteurs sont distincts. Le produit $w$ divise la différence. Comme $P_f$ est de degré au plus $n$ et $Q_f$ de degré au plus $n+1$, le quotient ne peut être qu’une constante $\delta$ :
$$
Q_f=P_f+\delta w.
$$
Si les deux interpolants sont égaux, cette écriture reste valable avec $\delta=0$.

**b)** Le choix de $Q_f$, et non de $P_f$, donne un zéro de $h=f-Q_f$ en $\bar x$ en plus des $n+1$ zéros aux nœuds. Rangeons les $n+2$ zéros par ordre croissant. Sur chacun des $n+1$ intervalles entre deux zéros consécutifs, Rolle donne un zéro intérieur de $h'$. Ces zéros sont distincts. Comme $h$ est de classe $C^{n+1}$, on peut recommencer sur $h'$, puis sur les dérivées suivantes. Après $n+1$ applications, on dispose d’au moins un $\theta\in{}]a,b[$ tel que $h^{(n+1)}(\theta)=0$.

**c)** Cette annulation détermine $\delta$. En effet, à l’ordre $n+1$, la dérivée de $P_f$ est nulle et celle du polynôme unitaire $w$ est la constante $(n+1)!$. On a donc $f^{(n+1)}(\theta)=\delta(n+1)!$. En revenant à la valeur et non à la dérivée en $\bar x$, on trouve
$$
\begin{aligned}
f(\bar x)-P_f(\bar x)&=Q_f(\bar x)-P_f(\bar x)\\
&=\frac{f^{(n+1)}(\theta)}{(n+1)!}w(\bar x).
\end{aligned}
$$

**d)** Pour tout $t$ différent des nœuds, on peut reprendre c) avec $\bar x=t$. Le point $\theta$ peut changer avec $t$, mais la norme uniforme de la dérivée le majore dans tous les cas. Aux nœuds, il n’est pas nécessaire d’appliquer Rolle : le reste et le produit $w$ s’annulent. Ainsi
$$\boxed{|f(t)-P_f(t)|\le\frac{|w(t)|}{(n+1)!}\max_{s\in[a,b]}|f^{(n+1)}(s)|.}$$

> [!METHODE]
> Pour faire apparaître un reste d’interpolation, ajouter le point où l’on veut l’erreur. On obtient ainsi juste assez de zéros pour que Rolle atteigne l’ordre auquel l’interpolant initial disparaît.

## Partie III — Exemple d’interpolation et phénomène de Runge

Les nœuds $x_{k,n}=-1+2k/n$ sont maintenant équidistants et symétriques. Fixons $\rho>0$ et abrégeons $P_{f_\rho,n}$ en $P_n$. On commencera par une **majoration** de l’erreur ; pour établir une divergence, il faudra au contraire une **minoration**, que permettra une expression exacte de l’erreur aux degrés impairs.

### Q7
> [!INDICATION]
> Examiner le dénominateur sur l’axe réel. Pour la série, mettre le terme constant du dénominateur en facteur et reconnaître une somme géométrique.

#### Solution

**a)** Pour tout réel $x$, on a $x^2+\rho^2\ge\rho^2>0$. Numérateur et dénominateur sont de classe $C^\infty$ ; le dénominateur ne s’annulant pas, **$f_\rho$ est de classe $C^\infty$ sur tout $\mathbb R$**.

**b)** La fonction est paire puisque le dénominateur dépend de $x^2$. En dérivant l’égalité $f_\rho(-x)=f_\rho(x)$ par rapport à $x$, chaque dérivation du membre de gauche introduit un facteur $-1$. À l’ordre $n$ on obtient
$$
(-1)^n f_\rho^{(n)}(-x)=f_\rho^{(n)}(x).
$$
Les dérivées d’ordre pair sont paires, celles d’ordre impair sont impaires ; **leurs modules sont tous pairs**.

**c)** Écrivons la fonction sous la forme $\rho^{-2}(1+x^2/\rho^2)^{-1}$. La raison géométrique est $-x^2/\rho^2$ ; son module est strictement inférieur à $1$ exactement lorsque $|x|<\rho$. Dans cet intervalle,
$$
\begin{aligned}
f_\rho(x)&=\frac1{\rho^2}\sum_{k=0}^{+\infty}\left(-\frac{x^2}{\rho^2}\right)^k\\
&=\sum_{k=0}^{+\infty}\frac{(-1)^k}{\rho^{2k+2}}x^{2k}.
\end{aligned}
$$
La régularité sur tout $\mathbb R$ établie en a) ne signifie pas que cette série centrée en zéro y converge partout.

### Q8
> [!INDICATION]
> Mettre les deux fractions simples au même dénominateur. Penser aussi à la parité pour réduire la comparaison des dérivées à une moitié de l’intervalle.

> [!INDICATION]
> Comparer les coefficients des séries après dérivation terme à terme. Revenir ensuite aux fractions simples pour obtenir une borne qui ne dépende plus de $x$.

#### Solution

**a)** Avec le dénominateur commun $\rho^2-x^2$, le numérateur est $p(\rho+x)+q(\rho-x)$. Pour qu’il soit constamment égal à $\rho^2$, son coefficient de $x$ doit être nul et son terme constant doit être $\rho^2$. Cela impose $p=q$ et $p+q=\rho$, donc
$$\boxed{p=q=\rho/2.}$$

**b)** La fonction $v(x)=\rho^2/(\rho^2-x^2)$ est paire sur son intervalle de définition considéré. Le raisonnement de Q7b s’applique : $v^{(n)}(-x)=(-1)^n v^{(n)}(x)$. **Les valeurs absolues sont égales.**

**c)** La série géométrique de $v$ est particulièrement utile :
$$
v(x)=\sum_{k=0}^{+\infty}\frac{x^{2k}}{\rho^{2k}}\qquad(|x|<\rho).
$$
À un facteur $\rho^{-2}$ près, ses coefficients sont les valeurs absolues de ceux de $f_\rho$. Pour justifier le passage aux dérivées, on utilise le résultat admis dans la question. Les termes de degré $2k<n$ disparaissent ; les autres reçoivent le facteur positif $(2k)!/(2k-n)!$. Pour $0\le x<\rho$,
$$
\begin{aligned}
|f_\rho^{(n)}(x)|
&=\frac1{\rho^2}\left|\sum_{2k\ge n}(-1)^k\frac{(2k)!}{(2k-n)!}\frac{x^{2k-n}}{\rho^{2k}}\right|\\
&\le\frac1{\rho^2}\sum_{2k\ge n}\frac{(2k)!}{(2k-n)!}\frac{x^{2k-n}}{\rho^{2k}}\\
&=\frac1{\rho^2}v^{(n)}(x).
\end{aligned}
$$
Sur cette moitié de l’intervalle, la dernière somme est positive ou nulle. Pour $x<0$, on applique ce résultat en $-x$ et on utilise les égalités de modules de Q7b et Q8b. Ainsi
$$\boxed{|f_\rho^{(n)}(x)|\le\frac1{\rho^2}|v^{(n)}(x)|\qquad(|x|<\rho).}$$

**d)** L’intérêt des fractions du a) est que leurs dérivées d’ordre quelconque sont explicites. Le signe reste positif en dérivant $(\rho-x)^{-1}$, tandis qu’il alterne pour $(\rho+x)^{-1}$. On trouve
$$
v^{(n)}(x)=\frac{\rho\,n!}{2}\left((\rho-x)^{-(n+1)}+(-1)^n(\rho+x)^{-(n+1)}\right).
$$
Quand $\rho>1$, le segment $[-1,1]$ est inclus dans l’intervalle d’application de c). Chacun des deux dénominateurs avant élévation à la puissance est au moins $\rho-1$. L’inégalité triangulaire fournit donc $|v^{(n)}(x)|\le \rho\,n!/(\rho-1)^{n+1}$. Après division par $\rho^2$ :
$$\boxed{|f_\rho^{(n)}(x)|\le\frac{n!}{\rho(\rho-1)^{n+1}}\qquad(|x|\le1).}$$

> [!PIEGE]
> On n’a pas dérivé une inégalité entre $f_\rho$ et $v$ : une telle opération ne conserverait pas l’ordre en général. On a dérivé **deux identités de séries**, puis majoré la série obtenue.

### Q9
> [!INDICATION]
> Situer $x$ dans une maille de la grille. Pour chaque facteur de $w_n$, remplacer $x$ par l’extrémité de cette maille la plus éloignée du nœud considéré.

> [!INDICATION]
> Pour obtenir une inégalité valable à partir d’un certain rang, appliquer Stirling au rapport « majorant obtenu sur majorant visé ». Dans le reste d’interpolation, vérifier l’indice de la dérivée.

#### Solution

**a)** Notons $d=2/n$ le pas et écrivons $x=x_{k,n}+sd$ avec $0<s<1$. Les distances aux nœuds de gauche et de droite vérifient respectivement
$$
\begin{aligned}
|x-x_{j,n}|&=(k-j+s)d &&(j\le k),\\
|x-x_{j,n}|&=(j-k-s)d &&(j\ge k+1).
\end{aligned}
$$
À gauche, on majore en remplaçant $s$ par $1$ ; à droite, en remplaçant $s$ par $0$. Les facteurs entiers vont de $k+1$ à $1$ à gauche et de $1$ à $n-k$ à droite. Cela donne le premier majorant $d^{n+1}(k+1)!(n-k)!$.

Pour le rendre indépendant de $k$, comparons $(k+1)!$ à $n!/(n-k)!$. Ce dernier produit contient $k$ facteurs, de $n-k+1$ à $n$. Comme $n-k\ge1$, ils majorent respectivement les entiers de $2$ à $k+1$. Pour $k=0$, les produits comparés valent tous deux $1$. Finalement,
$$
\begin{aligned}
|w_n(x)|&\le(2/n)^{n+1}(k+1)!(n-k)!\\
&\le(2/n)^{n+1}n!.
\end{aligned}
$$

**b)** Le dernier membre, divisé par $(2/e)^{n+1}$, vaut $e^{n+1}n!/n^{n+1}$. Avec $n!\sim\sqrt{2\pi n}(n/e)^n$, on obtient
$$
\frac{e^{n+1}n!}{n^{n+1}}\sim e\sqrt{\frac{2\pi}{n}}.
$$
Ce rapport est donc inférieur à $1$ pour tout $n$ assez grand. Le rang ne dépend que de la suite numérique comparée, pas de la maille ni de $x$. Aux nœuds que le a) avait exclus, $w_n$ est nul. D’où **$|w_n(x)|\le(2/e)^{n+1}$ sur tout le segment à partir d’un même rang.**

**c)** Il faut contrôler $f_\rho^{(n+1)}$, et non $f_\rho^{(n)}$. Pour $\rho>1$, le numérateur factoriel de Q8d devient $(n+1)!$ et compense celui du reste de Q6d. Il reste, pour $n$ assez grand,
$$
\begin{aligned}
|f_\rho(x)-P_n(x)|
&\le\frac{|w_n(x)|}{\rho(\rho-1)^{n+2}}\\
&\le\frac1{\rho(\rho-1)}
\left(\frac{2}{e(\rho-1)}\right)^{n+1}.
\end{aligned}
$$
La puissance tend vers zéro si sa base est strictement inférieure à $1$, soit **$\rho>1+2/e$**. Le majorant ne dépend plus de $x$ : on a obtenu la convergence uniforme, plus forte que la convergence en chaque point demandée.

> [!PIEGE]
> C’est une condition **suffisante**. Lorsque le majorant ne tend pas vers zéro, on ne sait pas, par cette seule majoration, ce que fait l’erreur réelle.

### Q10
> [!INDICATION]
> Utiliser la parité sous l’intégrale et intégrer le logarithme par parties. Dans la fraction qui apparaît, faire ressortir une constante.

> [!INDICATION]
> Pour le produit évalué en un point complexe, passer au logarithme du module. Repérer le pas de la subdivision et vérifier combien de termes a une somme de Riemann ordinaire.

#### Solution

**a)** Pour $\rho>0$ il n’y a aucune singularité. La parité ramène l’intégrale à $[0,1]$, avec un coefficient $1/2$. On prend pour primitive de $1$ la fonction $t\mapsto t$ et on dérive le logarithme :
$$
\begin{aligned}
H(\rho)
&=\tfrac12[t\ln(t^2+\rho^2)]_0^1-\int_0^1\frac{t^2}{t^2+\rho^2}\,dt\\
&=\tfrac12\ln(1+\rho^2)-1+\int_0^1\frac{\rho^2}{t^2+\rho^2}\,dt\\
&=\tfrac12\ln(1+\rho^2)-1+\rho\arctan(1/\rho).
\end{aligned}
$$
Pour le passage à zéro, nul besoin d’intégrer un logarithme singulier : le terme logarithmique dans la dernière ligne tend vers zéro et $0<\rho\arctan(1/\rho)<\pi\rho/2$. Le prolongement continu est donné par **$H(0)=-1$.**

**b)** En dérivant le dernier terme, on trouve $\arctan(1/\rho)-\rho/(1+\rho^2)$. La fraction se simplifie avec la dérivée du terme logarithmique, d’où
$$
H'(\rho)=\arctan(1/\rho)>0.
$$
La fonction est strictement croissante, y compris sur le segment prolongé à gauche par continuité. Pour la borne supérieure de son image, observons dans l’intégrale que $\ln(t^2+\rho^2)\ge 2\ln\rho$. On en déduit $H(\rho)\ge\ln\rho$, donc $H(\rho)\to+\infty$. Par continuité et stricte monotonie, **l’image est $[-1,+\infty[$ et chaque valeur y est atteinte une seule fois**.

**c)** La valeur $\ln2-1$ est strictement supérieure à $-1$ : elle définit un unique $\rho_0>0$. Pour la comparer à $H(1)$, le plus simple est de comparer les signes. D’une part $\ln2-1<0$ ; d’autre part, l’intégrande de $H(1)$ est positif sauf en $t=0$ où il est nul. Donc $H(1)>0$. Par stricte croissance, **$\rho_0<1$.**

**d)** La distance de $i\rho$ au réel $t$ est $\sqrt{t^2+\rho^2}$, strictement positive. Le produit $w_n(i\rho)$ ne s’annule donc pas. Posons $g(t)=\ln|i\rho-t|=\tfrac12\ln(t^2+\rho^2)$. Le logarithme transforme le produit en somme :
$$
\frac1n\ln|w_n(i\rho)|
=\frac12\left(\frac2n\sum_{k=0}^{n-1}g(x_{k,n})\right)+\frac{g(1)}n.
$$
La parenthèse est une somme de Riemann sur $[-1,1]$ pour la fonction continue $g$. Le terme supplémentaire tend vers zéro. La limite est donc $\tfrac12\int_{-1}^1g(t)\,dt$, c’est-à-dire
$$\boxed{\lim_{n\to\infty}\frac{\ln|w_n(i\rho)|}{n}=H(\rho).}$$

> [!METHODE]
> Pour comparer des produits de longueurs croissantes, le logarithme divisé par $n$ révèle leur taux exponentiel. Un facteur constant est invisible à cette échelle : il faut un calcul plus précis si l’on veut un équivalent du produit lui-même.

### Q11
> [!INDICATION]
> Examiner ce que conserve chaque test de signe. Comparer ensuite la constante dans le logarithme du programme avec la valeur cible de Q10c.

#### Solution

**a)** Pour $x>0$, la fonction programmée est
$$
G(x)=\tfrac12\ln((1+x^2)/4)+x\arctan(1/x).
$$
Le terme dû à la division par $4$ vaut $-\ln2$ : en comparant avec Q10a, on voit que $G(x)=H(x)-(\ln2-1)$. Cette fonction est strictement croissante. Son prolongement vérifie $G(0)=-\ln2$. Comme sa dérivée est inférieure à $\pi/2$, le théorème des accroissements finis donne $G(1/4)\le-\ln2+\pi/8<0$. À l’autre borne, Q10c donne $G(1)>0$. L’encadrement initial contient bien le zéro.

Le programme met en œuvre une **dichotomie**. Si la valeur au milieu est positive, le zéro est à gauche ; si elle est négative, il est à droite. Les trois `if` sont successifs, de sorte qu’un test peut porter sur le milieu d’un intervalle déjà réduit. Chaque réduction conserve le zéro et la largeur est au moins divisée par deux à chaque tour. Même dans le cas d’égalité, la nouvelle borne supérieure est le zéro et la nouvelle borne inférieure reste en dessous. Lorsque la boucle cesse, le milieu est à au plus $0{,}0005$ du zéro. L’équation satisfaite par le réel approché est
$$\boxed{\tfrac12\ln((1+s_0^2)/4)+s_0\arctan(1/s_0)=0.}$$

**b)** L’égalité $G(s_0)=0$ signifie exactement $H(s_0)=\ln2-1$. Cette équation n’a qu’une solution positive. Ainsi **$s_0$ et $\rho_0$ désignent le même réel**, et non deux réels simplement proches à $0{,}001$ près.

### Q12
> [!INDICATION]
> Au lieu de développer $S_n$, l’évaluer aux nœuds. Pour la parité, comparer deux candidats au même problème d’interpolation.

> [!INDICATION]
> Au point $y_n$, réindexer les facteurs par $j=n-k$. Séparer les facteurs impairs des facteurs pairs de $(2n)!$ avant d’appliquer Stirling.

> [!INDICATION]
> En d), faire d’abord la déduction sous l’hypothèse admise. Pour contrôler la constante avec le produit imprimé, comparer la somme des logarithmes à la somme des trapèzes, en surveillant les poids des extrémités.

#### Solution

**a)** Par construction, $(x_{k,n}^2+\rho^2)P_n(x_{k,n})=1$ pour chaque nœud. Le polynôme $S_n=1-(X^2+\rho^2)P_n$ s’y annule donc. Comme les $x_{k,n}$ sont distincts, on peut prendre simultanément tous les facteurs : **$w_n$ divise $S_n$.**

**b)** Les nœuds sont symétriques puisque $x_{n-k,n}=-x_{k,n}$. Évaluons $P_n(-X)$ en $x_{k,n}$ : c’est la valeur de $P_n$ au nœud opposé, donc celle de $f_\rho$ en ce nœud. Or $f_\rho$ est paire. Le polynôme $P_n(-X)$ a ainsi les mêmes valeurs que $P_n$ sur toute la grille et son degré est au plus $n$. Par unicité de l’interpolant, **$P_n(-X)=P_n(X)$.**

**c)** $y_n$ est le milieu de la dernière maille : sa distance à $1$ vaut $1/n$, la moitié du pas. Exactement,
$$
y_n-x_{k,n}=\frac{2(n-k)-1}{n}.
$$
Pour $j=n-k$ allant de $0$ à $n$, les numérateurs sont $-1,1,3,\ldots,2n-1$. Le module du premier facteur vaut $1$ ; les autres sont les $n$ entiers impairs contenus dans $(2n)!$. Les $n$ entiers pairs restants ont pour produit $2^n n!$. On en déduit
$$
|w_n(y_n)|=\frac{(2n)!}{2^n n!\,n^{n+1}}.
$$
En appliquant Stirling au numérateur et au dénominateur, il vient
$$
\begin{aligned}
|w_n(y_n)|
&\sim \frac{\sqrt{4\pi n}(2n/e)^{2n}}
 {2^n\sqrt{2\pi n}(n/e)^n n^{n+1}}\\
&=\frac{\sqrt2}{n}\left(\frac2e\right)^n.
\end{aligned}
$$
La forme demandée a donc **$\tau=\sqrt2$ et $\sigma=2/e$**. Le facteur $1/n$ vient du fait que $w_n$ a $n+1$ facteurs, pas $n$.

**d) Déduction demandée.** Si l’on admet, comme le demande le texte, $\ln|w_n(i\rho)|-nH(\rho)\to0$, alors le quotient $|w_n(i\rho)|/e^{nH(\rho)}$ tend vers $1$ par continuité de l’exponentielle. Posons $D_\rho=\ln2-1-H(\rho)$. En divisant l’équivalent du c) par celui fourni par cette admission, on trouve **sous cette hypothèse**
$$
\left|\frac{w_n(y_n)}{w_n(i\rho)}\right|\sim \frac{\sqrt2}{n}e^{nD_\rho}.
$$

**Contrôle de l’admission.** Avec les définitions du sujet, le taux exponentiel est correct, mais pas la constante. Pour le vérifier sans formule sommatoire supplémentaire, reprenons $g(t)=\tfrac12\ln(t^2+\rho^2)$ et posons $d=2/n$. Sur une maille de longueur $d$, approchons $g$ par son interpolant affine. Par Q6d appliquée à deux nœuds, l’erreur en valeur absolue est au plus $\|g''\|_\infty d^2/8$, car le produit des distances aux extrémités est au plus $d^2/4$. La dérivée seconde est bien bornée pour $\rho>0$ fixé.

L’intégrale de l’interpolant sur une maille est $d$ fois la moyenne des valeurs aux deux extrémités. En sommant sur le segment de longueur $2$, l’erreur intégrée est $O(d^2)$ :
$$
\int_{-1}^1g(t)\,dt
=d\left(\sum_{k=0}^{n}g(x_{k,n})-\frac{g(-1)+g(1)}2\right)+O(d^2).
$$
Or l’intégrale divisée par $d$ vaut $nH(\rho)$, et la somme vaut $\ln|w_n(i\rho)|$. La demi-somme des valeurs extrêmes vaut $g(1)$ par parité. Par conséquent,
$$
\ln|w_n(i\rho)|-nH(\rho)=\tfrac12\ln(1+\rho^2)+O(1/n).
$$
Le dénominateur réel est donc équivalent à $\sqrt{1+\rho^2}\,e^{nH(\rho)}$. **Avec le produit $w_n$ tel qu’il est défini**, la réponse mathématique corrigée est
$$\boxed{\left|\frac{w_n(y_n)}{w_n(i\rho)}\right|\sim\frac{\sqrt2}{n\sqrt{1+\rho^2}}e^{nD_\rho}.}$$
La conclusion de divergence en Q14 ne dépendra pas de ce facteur constant.

### Q13
> [!INDICATION]
> Regrouper les nœuds opposés. Quelle borne sur le degré d’un polynôme pair obtient-on lorsque le degré maximal autorisé est impair ? Choisir ensuite une valeur de $X$ qui élimine le terme contenant $P_n$ dans $S_n$.

#### Solution

**a)** Écrivons $n=2m+1$. Il y a $m+1$ paires de nœuds opposés, aucun nœud nul. En prenant un représentant par paire,
$$
w_n(X)=\prod_{k=0}^{m}(X^2-x_{k,n}^2).
$$
Pour $X=i\rho$, chaque facteur vaut $-\rho^2-x_{k,n}^2$. Aucun n’est nul et tous sont réels : **$w_n(i\rho)$ est un réel non nul**, sans être nécessairement positif.

La divisibilité de Q12a ne suffisait pas encore à identifier le quotient, car $S_n$ était a priori de degré au plus $n+2$. Mais $P_n$ est pair ; son coefficient de degré $n$ est donc nul lorsque $n$ est impair. On en déduit $\deg P_n\le n-1$, puis $\deg S_n\le n+1$. Le diviseur $w_n$ étant de degré $n+1$, il existe une constante $c$ telle que $S_n=cw_n$. En évaluant en $i\rho$, le facteur $X^2+\rho^2$ disparaît de la définition de $S_n$ ; il reste $1=cw_n(i\rho)$. D’où
$$\boxed{S_n(X)=\frac{w_n(X)}{w_n(i\rho)}.}$$

**b)** Pour tout réel $x$, en divisant l’expression de $S_n(x)$ par $x^2+\rho^2$, on obtient $f_\rho(x)-P_n(x)$. Le facteur $1/(x^2+\rho^2)$ est positif. Il vient donc, en particulier sur le segment,
$$\boxed{|f_\rho(x)-P_n(x)|=f_\rho(x)\left|\frac{w_n(x)}{w_n(i\rho)}\right|.}$$

> [!METHODE]
> Pour une fonction rationnelle, multiplier l’erreur par le dénominateur produit ici un polynôme. Ses zéros imposent un facteur, son degré fixe la forme du quotient, puis une racine complexe du dénominateur détermine la constante.

### Q14
> [!INDICATION]
> Comparer les taux exponentiels au point $y_n$. Pour passer au supremum, demander si l’on a besoin de savoir en quel point l’erreur est maximale.

#### Solution

**a)** Toutes les limites de cette question portent sur les entiers impairs. Comme $\rho<\rho_0$ et que $H$ est strictement croissante,
$$
D_\rho=H(\rho_0)-H(\rho)>0.
$$
On peut se passer entièrement de l’admission de Q12d. En effet, Q12c donne pour le numérateur
$$
\frac1n\ln|w_n(y_n)|\longrightarrow\ln2-1
$$
car $\ln n/n\to0$. Q10d donne la limite correspondante $H(\rho)$ pour le dénominateur. Le logarithme du quotient des modules, divisé par $n$, tend donc vers $D_\rho>0$. Pour $n$ assez grand, le quotient des modules est ainsi au moins $e^{nD_\rho/2}$.

Enfin, $y_n\to1$ et $f_\rho$ est continue : $f_\rho(y_n)$ tend vers $1/(1+\rho^2)$, qui est strictement positif. Dans la formule exacte de Q13b, ce facteur ne compense pas la croissance du quotient. On conclut que **$|f_\rho(y_n)-P_n(y_n)|\to+\infty$.**

**b)** Pour chaque $n$, $y_n$ appartient au segment. On a donc
$$
\sup_{x\in[-1,1]}|f_\rho(x)-P_n(x)|\ge |f_\rho(y_n)-P_n(y_n)|.
$$
Le minorant tend vers $+\infty$. **L’erreur uniforme tend vers $+\infty$ le long des degrés impairs** : c’est le phénomène de Runge mis en évidence par le sujet.

> [!PIEGE]
> Les points $y_n$ varient. La preuve ne montre pas que l’erreur diverge au point fixe $1$ : elle y est au contraire nulle pour tout $n$, car $1$ est un nœud. C’est précisément *entre* les deux derniers nœuds que l’on a détecté la grande erreur.

## Bilan

- **Changer de point de vue sur un polynôme.** Ses coefficients canoniques renseignent sur son degré ; ses valeurs aux nœuds sont ses coordonnées de Lagrange ; une somme pondérée de ses valeurs peut se lire comme une espérance.
- **Distinguer existence et qualité d’approximation.** Le nombre de racines suffit à prouver l’unicité de l’interpolant. Pour contrôler son erreur, il faut une information supplémentaire sur les dérivées et sur le produit des distances aux nœuds.
- **Choisir le bon sens d’inégalité.** Pour la convergence uniforme en Q9, un majorant valable pour tout $x$ suffit. Pour la divergence en Q14, une suite de points judicieusement choisis fournit un minorant du supremum.
- **Respecter la précision d’un résultat asymptotique.** Une limite de logarithmes divisés par $n$ détermine un taux exponentiel, pas un facteur multiplicatif. Ici, ce taux suffit pour décider de la divergence lorsque $0<\rho<\rho_0$ ; la condition $\rho>1+2/e$ obtenue par majoration n’est pas présentée comme nécessaire.
