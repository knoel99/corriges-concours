# Mines-Ponts PC — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/79c34cca8e231019a424c35fdd60021dc7b532ca#diff-87c614cea4a046b0c787def552b226142266f7a9db77be2839c3e1f4066dd6c7) |

## Présentation du sujet

Après exactement $n$ impulsions, l’évolution du système est décrite par $K^n$. Mais si l’on regarde le système à un instant fixé $t$, le nombre d’impulsions est aléatoire. La matrice $H_t$ combine les différents $K^n$ avec les poids d’une loi de Poisson. Le but est de savoir si les lignes de $H_t$ finissent par devenir identiques, et de mesurer à quelle vitesse l’état initial est oublié.

- **Préliminaires, Q1 à Q5.** Passer des sommes de lignes à une identité matricielle, puis utiliser des séries pour établir la loi de composition des $H_t$.
- **Partie 1, Q6 à Q8.** Distinguer deux conditionnements : par l’état avant une impulsion, puis par le nombre d’impulsions.
- **Partie 2, Q9 et Q10.** Utiliser le théorème spectral pour minorer une forme quadratique sur l’orthogonal d’un noyau.
- **Partie 3, Q11 à Q21.** Choisir le produit scalaire adapté à la réversibilité, séparer la composante conservée et transformer une inégalité spectrale en estimation exponentielle.

**Gestion des 3 heures, sans calculatrice.** Un partage possible est de consacrer 50 minutes aux huit premières questions, 20 minutes à la partie 2, puis 1 h 40 à la partie 3, avec 10 minutes de relecture. Les Q1 à Q4, Q6, Q7, Q11 et Q12 reposent directement sur les définitions. La partie 2 peut être traitée même si la modélisation probabiliste a posé difficulté. Dans la dernière partie, le point à ne pas éluder est la justification de l’application de Q10 en Q18.

On utilise les abréviations $K_{ij}=K[i,j]$, $\pi_i=\pi[i]$ et $x_i=X[i]$.

## Préliminaires

Un noyau de Markov satisfait deux conditions distinctes : ses coefficients sont positifs ou nuls, et ses sommes de lignes valent $1$. Le vecteur colonne $U$, dont toutes les coordonnées valent $1$, permet de suivre la seconde condition au cours des produits de matrices.

### Q1
> [!INDICATION]
> Que calcule le produit de la ligne $i$ de $A$ par la colonne $U$ ? Pour le produit de deux noyaux, traiter séparément les deux conditions de la définition.

#### Solution

Par la règle du produit ligne-colonne,
$$(AU)[i]=\sum_{j=1}^N A[i,j]U[j]=\sum_{j=1}^N A[i,j].$$
Demander que cette coordonnée vaille $U[i]$ pour tout $i$, c’est donc exactement demander $(\mathrm M_2)$.

Si $A$ et $B$ sont deux noyaux, le coefficient $(AB)[i,j]$ est une somme de termes $A[i,k]B[k,j]$ tous positifs ou nuls. Pour les sommes de lignes, l’associativité donne
$$\begin{aligned}
(AB)U
&=A(BU)\\
&=AU\\
&=U.
\end{aligned}$$
Ainsi **le produit de deux noyaux de Markov est un noyau de Markov**.

### Q2
> [!INDICATION]
> Procéder par récurrence en vérifiant soigneusement le premier exposant demandé.

#### Solution

L’exposant $0$ est inclus. Or $K^0=I_N$ : chaque ligne contient un $1$ et des zéros ailleurs, donc $I_N$ est un noyau. Si $K^n$ est un noyau, Q1 s’applique aux deux noyaux $K^n$ et $K$. Leur produit $K^{n+1}$ est donc un noyau. La récurrence établit le résultat pour **tout entier $n\geq0$**.

### Q3
> [!INDICATION]
> Dans une ligne de $K^n$, comparer un coefficient à la somme de la ligne. Chercher ensuite une majorante tenant compte du fait que $t$ peut être négatif.

#### Solution

Grâce à Q2, les coefficients de $K^n$ sont positifs ou nuls et chaque ligne a pour somme $1$. On en déduit l’encadrement uniforme en $n$ :
$$0\leq K^n[i,j]\leq1.$$
La valeur absolue du terme de la série est donc au plus $|t|^n/n!$. La série de ces majorants converge pour tout réel $t$, avec pour somme $e^{|t|}$. Il y a **convergence absolue pour tout $t\in\mathbb R$**.

> [!METHODE]
> On n’a pas eu à calculer $K^n$. Pour étudier la série, la propriété de Markov fournit précisément l’information utile : une borne indépendante de la puissance.

### Q4
> [!INDICATION]
> Examiner le signe des poids des différentes matrices $K^n$, puis calculer l’action de leur somme pondérée sur le vecteur de Q1.

#### Solution

Pour $t\geq0$, le poids $e^{-t}t^n/n!$ est positif ou nul, comme chaque coefficient de $K^n$. Ainsi, $H_t$ vérifie $(\mathrm M_1)$. Pour $(\mathrm M_2)$, on peut appliquer la série à $U$ : chaque coordonnée du produit ne fait intervenir qu’une somme finie de séries convergentes. Il vient
$$\begin{aligned}
H_tU
&=e^{-t}\sum_{n=0}^{\infty}\frac{t^n}{n!}K^nU\\
&=e^{-t}\sum_{n=0}^{\infty}\frac{t^n}{n!}U\\
&=U.
\end{aligned}$$
Ainsi, **$H_t$ est un noyau de Markov pour $t\geq0$**. À $t=0$, seul le terme d’indice $0$ subsiste : $H_0=I_N$.

> [!PIEGE]
> Q3 définit bien $H_t$ pour les temps négatifs aussi. En revanche, la convergence d’une série ne garantit pas le signe de sa somme : l’argument de positivité de Q4 utilise $t\geq0$.

### Q5
> [!INDICATION]
> Enlever provisoirement les facteurs exponentiels devant les séries. Dans leur produit, quels couples d’indices donnent la même puissance de $K$ ?

> [!INDICATION]
> Regrouper ces couples, puis mettre une factorielle commune au dénominateur de la somme finie obtenue.

#### Solution

Notons $F(t)=e^tH_t$. En multipliant $F(t)$ et $F(s)$, le terme d’indices $m,n$ est
$$\frac{t^ms^n}{m!n!}K^{m+n}.$$
Pour chaque coefficient, la somme double des valeurs absolues est majorée par le produit des deux séries exponentielles de paramètres $t$ et $s$, donc est finie. Le regroupement du produit de Cauchy par $\ell=m+n$ est licite.

La contribution scalaire à la puissance $K^\ell$ s’écrit
$$\begin{aligned}
\sum_{m=0}^{\ell}\frac{t^ms^{\ell-m}}{m!(\ell-m)!}
&=\frac{1}{\ell!}\sum_{m=0}^{\ell}\binom{\ell}{m}t^ms^{\ell-m}\\
&=\frac{(t+s)^\ell}{\ell!}.
\end{aligned}$$
On reconnaît ainsi $F(t+s)$. Les facteurs enlevés au départ ont pour produit $e^{-(t+s)}$. Finalement,
$$\boxed{H_{t+s}=H_tH_s}$$

## Partie 1 - Modélisation probabiliste

Les états sont numérotés de $1$ à $N$. Dans $K_{ij}$, le premier indice désigne le départ et le second l’arrivée. Il importe de conserver cette convention : la loi à un instant donné sera un **vecteur ligne**, non une colonne.

### Q6
> [!INDICATION]
> Fixer l’état de départ. Quels événements décrivent toutes les possibilités à l’impulsion suivante ?

#### Solution

Pour un état de départ fixé $i$, le modèle donne la loi de l’état après une impulsion : à l’arrivée $j$ correspond la probabilité $p_{ij}$. Chaque terme est positif ou nul. Comme le système arrive dans un et un seul des $N$ états, la somme sur $j$ des probabilités vaut $1$. Cela donne les deux propriétés requises pour **chaque ligne de $K$**.

On utilise ici la donnée d’une loi de transition *depuis chaque état*. Il n’est pas nécessaire que chaque état soit effectivement atteint par le système initialisé en $1$.

### Q7
> [!INDICATION]
> Décomposer l’événement d’arrivée en $j$ suivant l’état occupé une impulsion plus tôt.

> [!INDICATION]
> Regrouper ensuite toutes les probabilités d’arrivée dans un vecteur. De quel côté intervient la multiplication par la matrice de transition ?

#### Solution

Notons $L_n[j]=\mathbb P(Z_n=j)$. Les événements $\{Z_n=i\}$ forment un système complet. On obtient
$$\begin{aligned}
L_{n+1}[j]
&=\sum_{i=1}^N\mathbb P(Z_n=i,\,Z_{n+1}=j)\\
&=\sum_{i=1}^N L_n[i]K_{ij}.
\end{aligned}$$
Pour la seconde ligne, si $L_n[i]>0$, on multiplie par la probabilité conditionnelle donnée par le sujet. Si $L_n[i]=0$, les deux expressions de la contribution valent zéro sans avoir à définir une probabilité conditionnelle sur un événement négligeable.

La dernière somme est le coefficient $j$ du vecteur ligne $L_nK$. L’itération de $L_{n+1}=L_nK$ donne donc $L_n=L_0K^n$. Or $L_0=E_1^{\mathsf T}$, puisque le système part de $1$. Multiplier à gauche par cette ligne sélectionne la première ligne de $K^n$ :
$$\boxed{\mathbb P(Z_n=j)=K^n[1,j]}$$

### Q8
> [!INDICATION]
> Lorsque le compteur affiche $n$ à l’instant $t$, à quelle variable de la chaîne discrète correspond l’état observé ?

> [!INDICATION]
> Écrire les probabilités totales en gardant d’abord la condition sur le compteur. Préciser ce qui permet alors d’utiliser Q7.

#### Solution

Sur l’événement $\{Y_t=n\}$, l’état observé au temps $t$ est $Z_n$. Pour $t>0$, toutes les masses de la loi de Poisson de paramètre $t$ sont non nulles, d’où
$$\mathbb P(A_{t,j})=\sum_{n=0}^{\infty}\mathbb P(Y_t=n)\mathbb P(Z_n=j\mid Y_t=n).$$

Dans l’interprétation attendue, l’horloge décide **combien de transitions** ont eu lieu, sans modifier **le choix des états**. Plus précisément, il suffit que, conditionnellement à $Y_t=n$, la loi de $Z_n$ soit celle de Q7. C’est le cas si le compteur est indépendant de la chaîne discrète. La somme devient alors
$$\begin{aligned}
\mathbb P(A_{t,j})
&=\sum_{n=0}^{\infty}\frac{e^{-t}t^n}{n!}K^n[1,j]\\
&=H_t[1,j].
\end{aligned}$$
Pour $t=0$, le compteur vaut presque sûrement zéro : le résultat se lit dans la première ligne de $H_0=I_N$.

> [!PIEGE]
> La loi de Poisson seule ne donne pas le découplage utilisé. Pour le voir, imaginons que depuis $1$ on choisisse équiprobablement l’un de deux états absorbants $2$ et $3$. À $t=\ln 2$, l’événement $\{Y_t=0\}$ a probabilité $1/2$. Si l’on couple le premier choix avec le compteur en choisissant $2$ exactement sur cet événement, la loi du premier choix est bien celle annoncée. Pourtant, au temps $t$, on n’observe jamais $2$ : ou bien aucune impulsion n’a eu lieu, ou bien le choix a été $3$. Avec un compteur indépendant, la probabilité d’observer $2$ serait $1/4$.

## Partie 2 - Étude d’un endomorphisme autoadjoint

Cette partie isole le résultat d’algèbre linéaire nécessaire pour la suite. Il s’agit de comprendre sur quels vecteurs la forme $q_u$ peut être petite : les composantes portées par le noyau y contribuent pour zéro.

### Q9
> [!INDICATION]
> Séparer ce qui provient de l’autoadjonction de ce qui provient du signe de la forme quadratique. Pour ce second point, tester la forme sur un vecteur propre.

#### Solution

Le théorème spectral affirme qu’un endomorphisme autoadjoint d’un espace euclidien est diagonalisable dans une base orthonormée. Autrement dit, ses valeurs propres sont réelles et l’espace est somme directe orthogonale de ses sous-espaces propres.

Soit $v$ un vecteur propre unitaire, de valeur propre $\alpha$. On a
$$\begin{aligned}
q_u(v)
&=(u(v)\mid v)\\
&=\alpha\|v\|^2\\
&=\alpha.
\end{aligned}$$
L’hypothèse sur $q_u$ donne donc **$\alpha\geq0$ pour toute valeur propre**. Sans cette hypothèse, l’autoadjonction seule n’imposerait pas ce signe.

### Q10
> [!INDICATION]
> Choisir une base propre dont le premier vecteur engendre la droite sur laquelle on projette.

> [!INDICATION]
> Écrire les coordonnées de $x-p(x)$ dans cette base. Parmi les valeurs propres qui interviennent encore, laquelle utiliser pour une minoration ?

#### Solution

Soit $(e_1,\ldots,e_N)$ une base orthonormée de vecteurs propres telle que $e_1$ engendre $\ker u$. On range les autres valeurs propres dans l’ordre croissant. Puisque $0$ est simple, la première de ces autres valeurs propres, $\lambda_2$, est strictement positive.

Écrivons $x=\sum_k c_ke_k$. La projection orthogonale retient seulement $c_1e_1$. Sur le vecteur restant, la forme et le carré de la norme s’écrivent dans la même base :
$$\begin{aligned}
q_u(x-p(x))
&=\sum_{k=2}^N\lambda_k c_k^2\\
&\geq\lambda_2\sum_{k=2}^N c_k^2\\
&=\lambda_2\|x-p(x)\|^2.
\end{aligned}$$

> [!METHODE]
> Une minoration par une valeur propre strictement positive nécessite ici de retirer le noyau. Sans cette opération, prendre pour $x$ un vecteur non nul du noyau contredirait immédiatement la minoration.

## Partie 3 - Convergence de $H_t[i,j]$

La réversibilité est l’égalité $\pi_iK_{ij}=\pi_jK_{ji}$. Elle ne signifie pas que $K$ est symétrique : ce sont les coefficients **pondérés** qui le sont. On va retrouver précisément ces poids dans le produit scalaire rendant $I_N-K$ autoadjoint.

### Q11
> [!INDICATION]
> Dans la coordonnée $j$ de $\pi K$ apparaît une colonne de $K$, alors que l’on connaît les sommes de lignes. Quelle hypothèse échange les indices ?

#### Solution

Pour une coordonnée $j$ fixée, on utilise d’abord la réversibilité, puis la normalisation de la ligne $j$ :
$$\begin{aligned}
(\pi K)[j]
&=\sum_i \pi_iK_{ij}\\
&=\sum_i\pi_jK_{ji}\\
&=\pi_j.
\end{aligned}$$
Ainsi $\boxed{\pi K=\pi}$. Cela signifie que si la loi de départ est $\pi$, une transition ne la change pas : $\pi$ est une **probabilité stationnaire**.

### Q12
> [!INDICATION]
> Parmi les axiomes du produit scalaire, lequel pourrait échouer si un des poids était nul ?

#### Solution

La somme $\sum_i\pi_i x_i y_i$ est bilinéaire en $X,Y$ et symétrique. Sur la diagonale, elle vaut $\sum_i\pi_i x_i^2$, somme de réels positifs ou nuls. Si elle est nulle, chacun de ses termes est nul. Or la condition (a) et le fait que $\pi$ soit une probabilité assurent $\pi_i>0$ pour tout $i$. Il s’ensuit que tous les $x_i$ sont nuls.

La forme est donc **un produit scalaire**. En particulier, dans toute la suite, la norme d’une colonne est donnée par
$$\|X\|^2=\sum_{i=1}^N\pi_i x_i^2.$$

### Q13
> [!INDICATION]
> Traduire l’équation du noyau de $u$ en équation de vecteur fixe pour $K$. Quel vecteur fixe connaît-on déjà ?

> [!INDICATION]
> Pour l’autoadjonction, développer $\langle KX,Y\rangle$ en une somme double et chercher où s’applique la réversibilité.

#### Solution

L’équation $u(X)=0$ équivaut à $KX=X$. Son espace de solutions est de dimension $1$, car $1$ est valeur propre simple de $K$. Or $U$ est non nul et $KU=U$. D’où
$$\boxed{\ker u=\operatorname{Vect}(U)}$$

Vérifions l’autoadjonction pour le produit scalaire de Q12 :
$$\begin{aligned}
\langle KX,Y\rangle
&=\sum_{i,j}\pi_i K_{ij}x_jy_i\\
&=\sum_{j}\pi_jx_j\sum_i K_{ji}y_i\\
&=\langle X,KY\rangle.
\end{aligned}$$
Le passage à la deuxième ligne utilise la réversibilité. Comme l’identité est aussi autoadjointe, la différence **$u=I_N-K$ est autoadjointe**.

### Q14
> [!INDICATION]
> Développer le carré proposé dans l’énoncé. Pour les deux termes carrés, veiller à ce que l’indice du carré ne soit pas celui sur lequel on somme en premier.

> [!INDICATION]
> L’un des termes fait intervenir les sommes de lignes de $K$ ; pour l’autre, utiliser la stationnarité établie en Q11.

#### Solution

Notons $w_{ij}=\pi_iK_{ij}$. À $i$ fixé, la somme des $w_{ij}$ sur $j$ vaut $\pi_i$. À $j$ fixé, leur somme sur $i$ est la coordonnée $j$ de $\pi K$, donc vaut $\pi_j$. Ainsi les deux termes carrés du développement fournissent chacun une demi-norme au carré :
$$\begin{aligned}
\frac12\sum_{i,j}w_{ij}(x_i-x_j)^2
&=\frac12\sum_i\pi_i x_i^2+\frac12\sum_j\pi_j x_j^2-\sum_{i,j}\pi_iK_{ij}x_ix_j\\
&=\|X\|^2-\sum_i\pi_i x_i(KX)[i]\\
&=\langle (I_N-K)X,X\rangle.
\end{aligned}$$
C’est l’identité demandée. Son intérêt est que $q_u(X)$ apparaît comme une **somme de carrés à coefficients positifs ou nuls**. Par Q9, les valeurs propres de $u$ sont donc positives ou nulles. Le noyau étant de dimension $1$ et $u$ diagonalisable, $0$ est simple.

On peut aussi lire une borne supérieure sur le même calcul : en majorant $(x_i-x_j)^2$ par $2(x_i^2+x_j^2)$, on obtient $q_u(X)\leq2\|X\|^2$. **Les valeurs propres non nulles sont donc dans $]0,2]$.**

### Q15
> [!INDICATION]
> Travailler d’abord sur les coefficients de la série sans son facteur $e^{-t}$. Quel théorème permet de dériver cette série ?

> [!INDICATION]
> Après dérivation, décaler l’indice de sommation et isoler le facteur matriciel supplémentaire. Ne pas oublier ensuite de dériver le facteur scalaire.

#### Solution

Reprenons $F(t)=e^tH_t$. Chacun de ses coefficients est une série entière en $t$ qui converge sur tout $\mathbb R$ d’après Q3. Son rayon est donc infini. Le théorème de dérivation des séries entières s’applique en tout point réel. Comme il n’y a qu’un nombre fini de coefficients, on peut regrouper leurs dérivées en une matrice :
$$\begin{aligned}
F'(t)
&=\sum_{n=1}^{\infty}\frac{t^{n-1}}{(n-1)!}K^n\\
&=K\sum_{m=0}^{\infty}\frac{t^m}{m!}K^m\\
&=KF(t).
\end{aligned}$$
Il reste à dériver $e^{-t}F(t)X$ à $X$ fixé :
$$\begin{aligned}
\psi'_X(t)
&=-e^{-t}F(t)X+e^{-t}KF(t)X\\
&=-(I_N-K)H_tX.
\end{aligned}$$
**Cette dérivabilité vaut sur $\mathbb R$**, même si l’interprétation probabiliste ne concerne que $t\geq0$.

### Q16
> [!INDICATION]
> Revenir à l’expression du carré de la norme comme produit scalaire d’un vecteur avec lui-même.

#### Solution

On a $\phi_X(t)=\langle\psi_X(t),\psi_X(t)\rangle$. C’est une fonction dérivable, puisque les deux vecteurs le sont et que le produit scalaire est bilinéaire en dimension finie. Sa symétrie permet de réunir les deux termes de dérivation :
$$\begin{aligned}
\phi'_X(t)
&=2\langle\psi'_X(t),\psi_X(t)\rangle\\
&=-2\langle u(H_tX),H_tX\rangle\\
&=-2q_u(H_tX).
\end{aligned}$$
On connaît déjà le signe de cette dérivée par Q14. Pour obtenir une vitesse de décroissance, il faudra minorer $q_u$ par un multiple du carré de la norme.

### Q17
> [!INDICATION]
> Écrire la projection sur la droite des constantes. Calculer la norme de $U$ avec le produit scalaire de la partie 3, et non avec le produit scalaire usuel.

> [!INDICATION]
> Dans le coefficient de projection de $H_tX$, utiliser l’autoadjonction de $H_t$, admise par l’énoncé.

#### Solution

Le carré de la norme de $U$ est la somme des $\pi_i$, soit $1$. La formule de projection sur une droite engendrée par un vecteur unitaire donne donc
$$p(X)=\langle X,U\rangle U.$$
Le coefficient $\langle X,U\rangle$ est la moyenne pondérée $\sum_i\pi_i x_i$, c’est-à-dire le scalaire $\pi X$.

Pour $t\geq0$, Q4 donne $H_tU=U$. Il vient alors
$$\begin{aligned}
p(H_tX)
&=\langle H_tX,U\rangle U\\
&=\langle X,H_tU\rangle U\\
&=\langle X,U\rangle U\\
&=p(X).
\end{aligned}$$
Par ailleurs, **$H_tp(X)=p(X)$** puisque $p(X)$ est un multiple de $U$. Les deux faits sont utiles : la moyenne de $X$ est conservée et une colonne constante n’évolue pas.

### Q18
> [!INDICATION]
> À quelle condition peut-on appliquer Q10 à $H_tY$ sans soustraire son projeté ? Vérifier que cette condition est satisfaite pendant l’évolution.

> [!INDICATION]
> Une fois l’inégalité différentielle obtenue, chercher un facteur exponentiel qui rende décroissante la fonction multipliée par ce facteur.

#### Solution

**Application de l’inégalité spectrale.** Le vecteur $Y=X-p(X)$ est orthogonal au noyau, donc $p(Y)=0$. Par Q17, le projeté de $H_tY$ est nul lui aussi. Dans Q10 on peut ainsi prendre pour argument $H_tY$ : soustraire son projeté ne change rien. La plus petite valeur propre non nulle $\lambda$ de $u$ existe et est strictement positive, par Q13, Q14 et $N\geq2$. On obtient
$$q_u(H_tY)\geq\lambda\|H_tY\|^2.$$
En multipliant par $-2$, le sens de l’inégalité s’inverse. La formule de Q16 devient
$$\boxed{\phi_Y'(t)\leq-2\lambda\phi_Y(t)}$$

**Intégration.** Posons $g(t)=e^{2\lambda t}\phi_Y(t)$. Sa dérivée vérifie
$$g'(t)=e^{2\lambda t}\bigl(\phi'_Y(t)+2\lambda\phi_Y(t)\bigr)\leq0.$$
Ainsi $g(t)\leq g(0)$ sur $\mathbb R_+$. Comme $H_0=I_N$, on a $g(0)=\|Y\|^2$. On en déduit
$$\|H_tY\|^2\leq e^{-2\lambda t}\|Y\|^2.$$
Enfin $H_tY=H_tX-p(X)$ puisque les colonnes constantes sont fixées. Le résultat est donc
$$\boxed{\|H_tX-p(X)\|^2\leq e^{-2\lambda t}\|X-p(X)\|^2}$$

> [!METHODE]
> Multiplier par le facteur intégrant évite de diviser par $\phi_Y(t)$. La preuve reste ainsi valable si $X$ est déjà constant, auquel cas $\phi_Y$ est identiquement nulle.

### Q19
> [!INDICATION]
> Spécialiser Q18 à une colonne de la base canonique. Calculer son projeté, puis utiliser l’orthogonalité pour estimer la norme de la partie restante.

#### Solution

Seule la coordonnée $i$ de $E_i$ vaut $1$. On en déduit $\langle E_i,U\rangle=\pi_i$, donc $p(E_i)=\pi_iU$. La norme au carré de $E_i$ vaut $\pi_i$, et celle de son projeté vaut $\pi_i^2$ puisque $U$ est unitaire. Le théorème de Pythagore donne
$$\|E_i-p(E_i)\|^2=\pi_i(1-\pi_i).$$
En prenant la racine carrée de la majoration de Q18, on trouve même
$$\|H_tE_i-\pi_iU\|\leq e^{-\lambda t}\sqrt{\pi_i(1-\pi_i)}.$$
En majorant $1-\pi_i$ par $1$, on obtient bien
$$\boxed{\|H_tE_i-\pi_iU\|\leq e^{-\lambda t}\sqrt{\pi_i}}$$

> [!PIEGE]
> $H_tE_i$ est la **colonne** $i$ de $H_t$. En revanche, la loi issue de l’état $i$ est la **ligne** $i$ de $H_t$. La distinction explique l’échange d’indices à effectuer en Q21.

### Q20
> [!INDICATION]
> Identifier la matrice dont toutes les lignes valent $\pi$. Quel est le lien avec le projecteur de Q17 ?

> [!INDICATION]
> À mi-temps, soustraire cette matrice à $H_{t/2}$ et développer le carré de la différence. Examiner les deux produits croisés séparément.

#### Solution

La formule $p(X)=(\pi X)U$ fait apparaître la matrice du projecteur : c’est $\Pi=U\pi$. Son coefficient $(i,j)$ vaut $\pi_j$, indépendamment de $i$. De plus, $\Pi^2=\Pi$.

Posons $s=t/2$. On dispose des deux identités suivantes :

- $H_s\Pi=\Pi$ : multiplier $H_s$ par $U$ donne $U$ ;
- $\Pi H_s=\Pi$ : d’après Q17, la projection de $H_sX$ est celle de $X$, pour toute colonne $X$.

La loi de composition de Q5 donne $H_s^2=H_t$. On a donc
$$\begin{aligned}
(H_s-\Pi)^2
&=H_s^2-H_s\Pi-\Pi H_s+\Pi^2\\
&=H_t-\Pi.
\end{aligned}$$
Il suffit de lire cette identité au coefficient $(i,j)$. Dans le premier facteur du produit, le coefficient de $\Pi$ à soustraire est celui de la colonne $k$ ; dans le second, celui de la colonne $j$. Ainsi
$$\boxed{H_t[i,j]-\pi_j=\sum_{k=1}^N(H_{t/2}[i,k]-\pi_k)(H_{t/2}[k,j]-\pi_j)}$$

### Q21
> [!INDICATION]
> Dans le produit de Q20, le second facteur est déjà un coefficient d’une colonne centrée comme en Q19. Comment transformer le premier pour qu’il s’interprète de la même façon ?

> [!INDICATION]
> Faire apparaître le poids $\pi_k$ sous le signe somme. Quelle inégalité relie alors la somme obtenue aux deux normes connues à mi-temps ?

#### Solution

Posons toujours $s=t/2$ et notons $V_r=H_sE_r-\pi_rU$ la colonne $r$ centrée. Sa coordonnée $k$ vaut $H_s[k,r]-\pi_r$. Pour passer de la ligne $i$ à la colonne $i$ dans le premier facteur de Q20, on utilise la réversibilité de $H_s$ :
$$\begin{aligned}
H_s[i,k]-\pi_k
&=\frac{\pi_k}{\pi_i}H_s[k,i]-\pi_k\\
&=\frac{\pi_k}{\pi_i}V_i[k].
\end{aligned}$$
La division est licite car $\pi_i>0$. La somme de Q20 s’interprète maintenant dans le produit scalaire de Q12 :
$$\begin{aligned}
H_t[i,j]-\pi_j
&=\frac{1}{\pi_i}\sum_{k=1}^N\pi_k V_i[k]V_j[k]\\
&=\frac{\langle V_i,V_j\rangle}{\pi_i}.
\end{aligned}$$
Par Cauchy-Schwarz, la valeur absolue est majorée par $\|V_i\|\,\|V_j\|/\pi_i$. Chacune des deux normes est estimée par Q19 au temps $s$. On en déduit
$$\begin{aligned}
|H_t[i,j]-\pi_j|
&\leq\frac{e^{-\lambda s}\sqrt{\pi_i}\,e^{-\lambda s}\sqrt{\pi_j}}{\pi_i}\\
&=e^{-\lambda t}\sqrt{\frac{\pi_j}{\pi_i}}.
\end{aligned}$$
Puisque $\lambda>0$, le majorant tend vers zéro :
$$\boxed{\lim_{t\to+\infty}H_t[i,j]=\pi[j]}$$

> [!METHODE]
> Un contrôle direct permet de vérifier le sens du quotient : pour toute colonne $Z$, on a $\sqrt{\pi_i}|Z[i]|\leq\|Z\|$. En prenant $Z=H_tE_j-\pi_jU$, Q19 fait apparaître $\sqrt{\pi_j}$ au numérateur et le passage à la coordonnée $i$ place $\sqrt{\pi_i}$ au dénominateur.

## Bilan

Trois idées sont transposables à d’autres problèmes :

1. **Suivre les deux invariances.** À droite, $H_tU=U$ exprime les sommes de lignes. À gauche, $\pi H_t=\pi$ exprime la conservation de la loi stationnaire. Leur produit $U\pi$ est le projecteur qui subsiste à la limite.
2. **Centrer avant de minorer.** La forme $q_u$ est positive, mais elle s’annule sur les constantes. C’est seulement après soustraction de la moyenne que la plus petite valeur propre non nulle donne un contrôle de la norme.
3. **Distinguer norme et norme au carré.** La dérivation fait apparaître $-2q_u$, d’où le facteur $e^{-2\lambda t}$ pour la norme au carré et $e^{-\lambda t}$ pour la norme.

Il n’a pas été nécessaire de prouver la convergence des puissances $K^n$. La distinction est importante : sur un vecteur propre de $K$ de valeur propre $-1$, ces puissances alternent de signe, alors que leur somme pondérée dans $H_t$ multiplie ce vecteur par $e^{-2t}$.
