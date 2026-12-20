# Mines-Ponts MP — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a48c6b39c7d5151371da658813b0577bf1bfee55#diff-f03d3dc3eaf375ae181b1ea9d4a7d260209ed9b382c39a2c6f686a9af3aded4e) |

## Présentation du sujet

Que signifie appliquer une fonction $f$ à une matrice symétrique $S$ ? Il ne s'agit pas d'appliquer $f$ aux coefficients de $S$ dans la base canonique. Le sujet propose de diagonaliser $S$ en base orthonormée, d'appliquer $f$ aux valeurs propres et de revenir dans la base initiale. La première difficulté est de justifier ce retour : une même matrice possède plusieurs bases propres. Deux questions d'analyse suivent : que se passe-t-il si la matrice varie ? Si $f$ est convexe, quelle fonction de la matrice sera convexe ?

Les cinq parties ont chacune un rôle précis :

- **Q1–Q4 :** suivre l'effet d'un changement d'ordre sur une diagonale.
- **Q5–Q11 :** construire la fonction de matrice et la tester sur deux familles simples : les fonctions polynomiales et les matrices scalaires.
- **Q12–Q13 :** exprimer les valeurs propres extrêmes à l'aide d'une forme quadratique ; en tirer un critère de convexité du domaine et une norme.
- **Q14–Q19 :** associer la continuité des coefficients d'un polynôme à un argument d'extraction pour traiter les valeurs propres, puis les matrices.
- **Q20–Q22 :** comparer les coefficients diagonaux dans une base quelconque aux valeurs propres ; la convexité scalaire intervient à ce stade.

**Gestion des 4 heures, sans calculatrice.** Une répartition possible est de consacrer 20 minutes à la première partie, 65 à la deuxième, 30 à la troisième, 70 à la quatrième et 40 à la dernière ; il reste 15 minutes de relecture. Les questions Q1–Q3, Q5–Q6 et Q18 sont des applications directes du cours. Mieux vaut réserver du temps à Q19, où il faut distinguer la convergence des valeurs propres de celle des bases, et à Q20, qui fournit ensuite presque toute la fin du problème.

Dans ce guide, $e_j$ désigne la $j$-ième colonne de la base canonique. On abrège $\operatorname{Diag}(a_1,\ldots,a_n)$ en $D(a)$ et on note $\varphi(a)$ le tuple de composantes $\varphi(a_i)$ lorsqu'elles sont définies.

## Partie I — Matrices de permutations

La convention d'indices dans $\omega(\sigma)$ détermine le sens de toutes les permutations de cette partie. Pour la lire, il suffit de fixer l'indice de colonne, sans développer tout un produit matriciel.

### Q1
> [!INDICATION]
> Comparer les deux membres sur les vecteurs de la base canonique. Dans quel ordre agit un produit de deux matrices ?

#### Solution

Fixons $j$. Dans la colonne $j$ de $\omega(\sigma)$, le coefficient de ligne $i$ vaut $1$ exactement lorsque $i=\sigma(j)$. Cette colonne, qui est aussi l'image de $e_j$, vaut donc $e_{\sigma(j)}$. On peut alors lire le produit de droite à gauche :
$$\begin{aligned}
\omega(\sigma)\omega(\sigma')e_j
&=\omega(\sigma)e_{\sigma'(j)}\\
&=e_{\sigma(\sigma'(j))}.
\end{aligned}$$
C'est l'image de $e_j$ par $\omega(\sigma\circ\sigma')$. L'égalité sur chaque vecteur d'une base donne
$$\boxed{\omega(\sigma\circ\sigma')=\omega(\sigma)\omega(\sigma')}$$

### Q2
> [!INDICATION]
> Utiliser le critère d'orthogonalité qui porte sur les colonnes.

#### Solution

Comme $\sigma$ est bijective, les colonnes $e_{\sigma(j)}$ parcourent toute la base canonique sans répétition. Leur matrice de produits scalaires est donc l'identité. Or cette matrice est précisément $\omega(\sigma)^\top\omega(\sigma)$. Ainsi **toute matrice $\omega(\sigma)$ est orthogonale**.

On peut aussi identifier son inverse : Q1 appliquée à $\sigma$ et à $\sigma^{-1}$ montre que c'est $\omega(\sigma^{-1})$, puisque $\omega(\mathrm{id})=I_n$. L'inverse ainsi obtenu est donc aussi la transposée.

### Q3
> [!INDICATION]
> Suivre un vecteur $e_j$ dans chaque produit. Pour connaître le facteur apporté par une matrice diagonale, repérer le numéro du vecteur au moment où elle agit.

#### Solution

À gauche, la permutation agit d'abord : on obtient $e_{\sigma(j)}$. La matrice $D(d)$ multiplie ensuite ce vecteur par son coefficient de numéro $\sigma(j)$, soit $d_{\sigma(j)}$.

À droite, posons $d\circ\sigma=(d_{\sigma(i)})_{1\le i\le n}$. La matrice $D(d\circ\sigma)$ multiplie d'abord $e_j$ par $d_{\sigma(j)}$, puis $\omega(\sigma)$ déplace le vecteur vers $e_{\sigma(j)}$. Les deux images sont donc identiques, pour tout $j$ :
$$\boxed{D(d)\omega(\sigma)=\omega(\sigma)D(d\circ\sigma)}$$

> [!PIEGE]
> Échanger la place de la transposée dans une conjugaison échange les rôles de $\sigma$ et de $\sigma^{-1}$. Pour vérifier une convention par un exemple, une transposition ne permet pas de distinguer ces deux permutations ; un cycle de longueur trois le permet.

### Q4
> [!INDICATION]
> Isoler la diagonale obtenue par conjugaison dans le résultat de Q3.

> [!INDICATION]
> Dans le sens réciproque, ne pas choisir indépendamment un indice pour chaque coefficient : comment garantir que deux indices distincts ne seront pas envoyés au même endroit ?

#### Solution

Soit $M=\omega(\sigma)$. Multiplions l'égalité de Q3 à gauche par $M^\top$. L'orthogonalité donne
$$M^\top D(d)M=D(d\circ\sigma).$$
Si $D'=M^\top D M$, la diagonale de $D'$ est donc celle de $D$ parcourue dans l'ordre $\sigma(1),\ldots,\sigma(n)$. Aucune occurrence n'est perdue ni ajoutée : (ii) entraîne (i).

Supposons maintenant (i). Pour une valeur diagonale $a$, relevons toutes ses positions dans $D'$, puis toutes ses positions dans $D$. Les listes ont même longueur. Associons la première position de la première liste à la première de la seconde, puis la deuxième à la deuxième, et ainsi de suite. On obtient une bijection entre les positions de $a$ dans $D'$ et celles de $a$ dans $D$.

Les différents ensembles de positions forment une partition de part et d'autre. Les bijections construites se réunissent donc en une permutation $\sigma$ telle que $d'_j=d_{\sigma(j)}$ pour chaque $j$. La formule de conjugaison donne (ii). **C'est bien le nombre d'occurrences de chaque valeur qui caractérise le réordonnement possible.**

## Partie II — Fonctions de matrices symétriques

Le théorème spectral fournit la base propre. Pour montrer que le résultat ne dépend pas de cette base, le point décisif est que, sur le spectre d'une matrice fixée, on peut remplacer une fonction quelconque par un polynôme.

### Q5
> [!INDICATION]
> Placer des vecteurs propres orthonormés en colonnes d'une matrice $V$, puis comparer le sens du changement de base avec celui demandé dans l'énoncé.

#### Solution

Le théorème spectral réel s'applique car $S$ est réelle symétrique. Prenons une base orthonormée de vecteurs propres et notons $V$ la matrice de ses colonnes. Si $s_j$ est la valeur propre associée à la colonne $j$, alors $SV=VD(s)$. Comme $V$ est orthogonale, il vient $S=VD(s)V^\top$.

L'énoncé met la transposée **à gauche** de la diagonale : il suffit de prendre $\Omega=V^\top$. Enfin, l'appartenance de $S$ à $S_n(I)$ assure que tous les $s_j$ sont dans $I$. On a donc la décomposition voulue :
$$\boxed{S=\Omega^\top D(s)\Omega}$$

### Q6
> [!INDICATION]
> Sur combien d'abscisses distinctes faut-il réellement prescrire la valeur du polynôme ?

> [!INDICATION]
> Pour chacune de ces abscisses, construire un polynôme qui vaut $1$ en ce point et $0$ aux autres.

#### Solution

Si deux $s_i$ sont égaux, ils imposent exactement la même condition, puisque $f$ est une fonction. Notons $a_1,\ldots,a_r$ les abscisses distinctes. Pour $1\le j\le r$, posons
$$L_j(T)=\prod_{\substack{1\le m\le r\\m\ne j}}\frac{T-a_m}{a_j-a_m}.$$
Aucun dénominateur ne s'annule. L'évaluation en $a_\ell$ donne $L_j(a_\ell)=\delta_{j,\ell}$, y compris pour $r=1$ avec la convention du produit vide. Par suite, le polynôme
$$\boxed{P(T)=\sum_{j=1}^r f(a_j)L_j(T)}$$
réalise toutes les valeurs prescrites. **Aucune continuité de $f$ n'est nécessaire** : seules ses valeurs aux $r$ points interviennent.

### Q7
> [!INDICATION]
> Les deux diagonales peuvent être ordonnées différemment. Sur quel ensemble commun de points peut-on néanmoins choisir un seul polynôme d'interpolation ?

> [!INDICATION]
> Calculer une puissance de $S$ dans chacune des deux bases, puis passer des puissances à un polynôme.

#### Solution

L'ensemble des valeurs qui figurent sur chacune des deux diagonales est le spectre de la même matrice $S$. Q6 permet donc de choisir **un même** polynôme $P$ qui vaut $f$ en tous ces points.

Pour chaque puissance entière positive, les facteurs $\Omega\Omega^\top$ se simplifient dans le produit donnant la puissance de $\Omega^\top D(s)\Omega$. L'identité vaut aussi à la puissance zéro. En combinant les puissances avec les coefficients de $P$, on obtient
$$\begin{aligned}
P(S)&=\Omega^\top P(D(s))\Omega\\
&=\Omega^\top D(f(s))\Omega.
\end{aligned}$$
Avec $\Omega'$ et $s'$, on calcule encore $P(S)$. Les deux expressions demandées sont donc égales.

Enfin, la transposée de $\Omega^\top D(f(s))\Omega$ est $\Omega^\top D(f(s))^\top\Omega$, c'est-à-dire cette matrice elle-même, car le facteur central $D(f(s))$ est une matrice diagonale réelle, donc symétrique. **Le résultat est indépendant de la diagonalisation et appartient à $S_n(\mathbb R)$.**

> [!PIEGE]
> Q4 ne règle pas à elle seule la question. Dans un espace propre de dimension supérieure à un, on peut changer de base orthonormée autrement qu'en permutant les vecteurs. Le passage par $P(S)$ couvre aussi ces changements de base.

### Q8
> [!INDICATION]
> Pour tester la linéarité, fixer la matrice et sa diagonalisation, puis faire varier la fonction. Pour calculer la trace, choisir la base dans laquelle elle se lit le plus simplement.

#### Solution

Fixons $S=\Omega^\top D(s)\Omega$. Sur la diagonale, appliquer $a\varphi+b\psi$ revient à additionner les deux diagonales obtenues avec $\varphi$ et $\psi$, affectées des coefficients $a$ et $b$. La multiplication à gauche et à droite par des matrices fixées est linéaire. Ainsi,
$$u(a\varphi+b\psi)(S)=a\,u(\varphi)(S)+b\,u(\psi)(S).$$
Cette égalité vaut pour tout $S$, d'où la linéarité de $u$. En prenant la trace, qui est linéaire, on obtient celle de $v$.

La trace est invariante par changement de base. On dispose donc de la formule
$$v(\varphi)(S)=\sum_{i=1}^n\varphi(s_i).$$
Pour $S=xI_n$, on peut utiliser la base canonique. Les $n$ valeurs diagonales sont $x$, d'où
$$\boxed{u(\varphi)(xI_n)=\varphi(x)I_n}$$
En particulier $v(\varphi)(xI_n)=n\varphi(x)$. La linéarité démontrée porte sur **la fonction $\varphi$**, non sur la variable matricielle $S$.

### Q9
> [!INDICATION]
> Peut-on retrouver la valeur de $\varphi$ en un réel arbitraire à partir de la seule connaissance de $u(\varphi)$ ?

> [!INDICATION]
> Pour la surjectivité, comparer la contrainte obtenue en Q8 à la liberté d'une application quelconque de $S_n(I)$ dans $S_n(\mathbb R)$. Examiner séparément la taille $1$.

#### Solution

Supposons que deux fonctions aient même image par $u$. Pour chaque $x\in I$, elles ont alors la même image matricielle en $xI_n$. En lisant le premier coefficient diagonal dans la formule de Q8, on trouve $\varphi(x)=\psi(x)$. Ceci pour tout $x$, donc **$u$ est injective**.

Si $n=1$, le domaine matriciel $S_1(I)$ s'identifie à $I$, et $S_1(\mathbb R)$ à $\mathbb R$. La fonction $u(\varphi)$ s'identifie à $\varphi$ : toute fonction du but est obtenue.

Si $n\ge2$, choisissons la matrice symétrique non scalaire $H=\operatorname{Diag}(1,0,\ldots,0)$. L'application constante $S\mapsto H$ a bien le domaine et le but prescrits. Mais elle envoie chaque matrice $xI_n$ sur une matrice non scalaire, ce qu'aucun $u(\varphi)$ ne fait. Comme $I$ n'est pas vide, il s'agit d'un contre-exemple. **La surjectivité a lieu exactement en taille $1$.**

### Q10
> [!INDICATION]
> Comparer les quantificateurs : le polynôme donné en Q6 pouvait dépendre de la matrice ; celui de Q10 doit fonctionner pour toutes. Sur quelles matrices peut-on le tester ?

#### Solution

Soit d'abord $f=P$ sur $I$. Dans chaque diagonalisation de chaque $S\in S_n(I)$, les valeurs $P(s_i)$ et $f(s_i)$ coïncident. On peut donc évaluer $P$ avant ou après le changement de base, comme en Q7 :
$$u(f)(S)=P(S).$$

Réciproquement, supposons qu'il existe $P$ vérifiant cette égalité sur tout le domaine. Prenons $S=xI_n$. Ses puissances sont des matrices scalaires, ce qui donne $P(xI_n)=P(x)I_n$. Q8 donne de son côté $u(f)(xI_n)=f(x)I_n$. L'égalité des coefficients diagonaux impose $f(x)=P(x)$ pour tout $x\in I$. **La propriété caractérise les fonctions polynomiales sur $I$.**

> [!METHODE]
> Pour une matrice fixée, interpoler sur son spectre est toujours possible. Pour montrer qu'un polynôme convient à la fonction scalaire tout entière, faire varier la matrice sur la famille $xI_n$ : son spectre visite alors chaque point de $I$.

### Q11
> [!INDICATION]
> À matrice fixée, dénombrer les points de $I$ auxquels il faut contrôler l'erreur.

> [!INDICATION]
> Pour rendre la majoration indépendante du changement de base, écrire un coefficient de l'erreur matricielle et appliquer Cauchy-Schwarz aux colonnes de la matrice orthogonale.

#### Solution

Posons $h_k=\varphi_k-\varphi$. Grâce à Q8, les erreurs à étudier sont $u(h_k)$ et $v(h_k)$. Fixons $S=\Omega^\top D(s)\Omega$. Chacune des $n$ suites $h_k(s_i)$ tend vers zéro. Comme il n'y en a qu'un nombre fini, leur maximum en valeur absolue, noté $m_k(S)$, tend aussi vers zéro.

Le coefficient de ligne $i$ et colonne $j$ de la première erreur est
$$[u(h_k)(S)]_{ij}=\sum_{r=1}^n\Omega_{ri}\,h_k(s_r)\,\Omega_{rj}.$$
Les colonnes $i$ et $j$ de $\Omega$ étant de norme euclidienne $1$, Cauchy-Schwarz donne $\sum_r|\Omega_{ri}\Omega_{rj}|\le1$. Chaque coefficient est donc majoré en valeur absolue par $m_k(S)$. Pour la trace, la formule de Q8 est une somme de $n$ termes majorés en valeur absolue par ce même nombre. On a ainsi
$$\|u(h_k)(S)\|\le m_k(S),$$
$$|v(h_k)(S)|\le n m_k(S).$$
Cela établit la **convergence simple** vers $u(\varphi)$ et $v(\varphi)$.

Si la convergence scalaire est uniforme, l'erreur $\delta_k=\sup_{x\in I}|h_k(x)|$ est finie à partir d'un certain rang et tend vers zéro. Elle majore $m_k(S)$ pour **toute** matrice du domaine. Les deux inégalités donnent donc aussi la **convergence uniforme**. Les constantes $1$ et $n$ sont même optimales : en prenant $S=xI_n$, les deux erreurs ont respectivement pour norme $|h_k(x)|$ et $n|h_k(x)|$.

> [!PIEGE]
> La norme donnée au début du sujet est le maximum des coefficients en valeur absolue. On ne peut pas simplement effacer les matrices orthogonales sous cette norme ; c'est l'estimation coefficient par coefficient qui justifie la borne.

## Partie III — Norme et convexité

On considère maintenant la forme quadratique $q_S(X)=X^\top S X$ sur la sphère unité $\Sigma$. À $X$ fixé, $q_S(X)$ est linéaire en $S$ : cette linéarité servira à traiter les combinaisons de matrices, même quand elles n'ont pas la même base propre.

### Q12
> [!INDICATION]
> Transporter le vecteur unitaire dans une base propre. Que sait-on du signe et de la somme des carrés de ses nouvelles coordonnées ?

> [!INDICATION]
> Une fois les bornes établies, choisir des vecteurs particuliers pour montrer que ce sont des extrema atteints.

#### Solution

Écrivons $S=\Omega^\top D(s)\Omega$ et $Y=\Omega X$. Le changement de base orthogonal préserve la norme euclidienne : pour $X\in\Sigma$, on a $\sum_i y_i^2=1$. Ainsi,
$$q_S(X)=\sum_{i=1}^n y_i^2s_i.$$
Cette moyenne pondérée des $s_i$ est au moins leur minimum et au plus leur maximum. Pour obtenir l'une de ces valeurs, choisissons $j$ tel que $s_j$ soit l'extrême voulu et prenons $X=\Omega^\top e_j$. Les poids sont alors tous nuls sauf celui de $s_j$, égal à $1$.

$$\boxed{\min_{X\in\Sigma}q_S(X)=\min\operatorname{Sp}(S)}$$
$$\boxed{\max_{X\in\Sigma}q_S(X)=\max\operatorname{Sp}(S)}$$

Ce calcul identifie à la fois les valeurs extrêmes et des vecteurs qui les réalisent. La seule compacité de la sphère aurait assuré l'existence des extrema, sans les identifier.

### Q13
> [!INDICATION]
> Reformuler la condition « spectre inclus dans $I$ » à l'aide de tous les $q_S(X)$ sur la sphère. Appliquer ce test à un segment de matrices.

> [!INDICATION]
> Pour la norme, réunir les deux extrema de Q12 en faisant intervenir une valeur absolue. Traiter à part la séparation des points.

#### Solution

**Convexité du domaine.** Si toutes les valeurs propres de $S$ sont dans $I$, le segment entre la plus petite et la plus grande y est inclus. Q12 donne donc $q_S(X)\in I$ pour tout $X\in\Sigma$. Inversement, si tous ces réels appartiennent à $I$, chaque valeur propre y appartient : elle se lit en prenant un vecteur propre unitaire.

Soient maintenant $A,B\in S_n(I)$. Pour $0\le t\le1$ et $C=(1-t)A+tB$,
$$q_C(X)=(1-t)q_A(X)+tq_B(X).$$
Le membre de droite est dans $I$ pour tout $X$ unitaire, par convexité de l'intervalle. Comme $C$ est symétrique, le critère précédent garantit $C\in S_n(I)$. Ce raisonnement ne suppose pas que les bornes de $I$ lui appartiennent.

**Propriétés de la norme.** D'après Q12, $q_S$ reste compris sur $\Sigma$ entre la plus petite et la plus grande valeur propre de $S$, et atteint ces deux valeurs. Le maximum de $|q_S|$ est donc le plus grand module d'une valeur propre extrême, qui est aussi le plus grand module d'une valeur propre quelconque :
$$\rho(S)=\max_{X\in\Sigma}|q_S(X)|.$$
La positivité est immédiate ; l'homogénéité absolue découle de $q_{aS}(X)=a q_S(X)$. Pour la somme, on a pour tout $X\in\Sigma$,
$$|q_{A+B}(X)|\le \rho(A)+\rho(B).$$
Le maximum sur $X$ donne l'inégalité triangulaire. Si $\rho(S)=0$, la diagonale d'une diagonalisation de $S$ est nulle, donc $S=0$. Réciproquement, $\rho(0)=0$. **La restriction aux matrices symétriques permet bien d'obtenir une norme.**

> [!METHODE]
> On peut même comparer les deux normes du sujet. Le calcul sur les colonnes de Q11, appliqué à une diagonalisation de $S$, donne $\|S\|\le\rho(S)$. Dans l'autre sens, $|q_S(X)|\le\|S\|(\sum_i|x_i|)^2$ ; sur la sphère, Cauchy-Schwarz majore la somme des $|x_i|$ par $\sqrt n$. D'où $\rho(S)\le n\|S\|$.

## Partie IV — Continuité des fonctions de matrices symétriques

On part d'un objet dont la dépendance en la matrice est polynomiale : le polynôme caractéristique. Le passage aux racines ordonnées nécessite un argument de compacité ; le passage aux fonctions de matrices en nécessite un second, portant cette fois sur les bases.

### Q14
> [!INDICATION]
> Ne pas chercher à suivre les racines. Regarder le degré du polynôme caractéristique puis ses coordonnées dans la base des monômes.

#### Solution

Écrivons le polynôme caractéristique dans l'indéterminée $T$ :
$$\chi(S)(T)=\det(TI_n-S).$$
Le développement du déterminant est une somme finie de produits d'entrées de $TI_n-S$. En regroupant les termes de même degré en $T$, on voit que chaque coefficient $c_j(S)$ est polynomial en les entrées de $S$. Il est donc continu pour la norme des coefficients, et pour $\rho$ par équivalence des normes en dimension finie.

Il reste à préciser la convergence à l'arrivée. Tous ces polynômes ont degré au plus $n$. Pour n'importe quelle norme $N$ sur les polynômes et pour $S_k\to S$, on a
$$N\big(\chi(S_k)-\chi(S)\big)\le\sum_{j=0}^n |c_j(S_k)-c_j(S)|\,N(T^j).$$
La somme est finie et tend vers zéro. **L'application $\chi$ est continue** : aucune comparaison entre des normes sur tout l'espace de dimension infinie $\mathbb R[T]$ n'est nécessaire.

### Q15
> [!INDICATION]
> Relier la plus grande valeur absolue d'une composante de $\Lambda_k$ à la norme de $M_k$. Dans quel compact de $\mathbb R^n$ les tuples se trouvent-ils alors ?

#### Solution

La convergence de $M_k$ vers $M$ assure que $\rho(M_k)$ est bornée, par exemple en utilisant l'inégalité triangulaire avec $M_k-M$ et $M$. Choisissons une borne $C$ valable pour tout $k$. Par définition de $\rho$, chaque valeur propre de $M_k$ est comprise entre $-C$ et $C$.

Ainsi les $\Lambda_k$ sont dans le cube compact $[-C,C]^n$. On peut en extraire une suite convergente vers un tuple $\ell$. Pour chaque $i<n$, l'inégalité entre les composantes $i$ et $i+1$ reste vraie à la limite. Par conséquent **$\ell$ est une valeur d'adhérence croissante**.

Ici, « croissante » concerne l'ordre des composantes de $\ell$, non une monotonie de la suite par rapport à l'indice $k$.

### Q16
> [!INDICATION]
> Écrire le même polynôme de deux façons : comme polynôme caractéristique d'une matrice et comme produit de facteurs associés aux composantes du tuple. Passer à la limite des deux côtés.

#### Solution

Supposons que $\Lambda_{\alpha(k)}$ tende vers $\ell$. Comme précédemment, $\ell$ est croissant. D'une part, $M_{\alpha(k)}\to M$ et Q14 donne la convergence coefficient par coefficient des polynômes caractéristiques vers $\chi(M)$. D'autre part, par le théorème spectral,
$$\chi(M_{\alpha(k)})(T)=\prod_{i=1}^n\big(T-\Lambda_{\alpha(k),i}\big).$$
Chaque coefficient du produit est une somme de produits des composantes du tuple, au signe près. Il converge donc vers le coefficient correspondant de $\prod_i(T-\ell_i)$. Par unicité de la limite,
$$\chi(M)(T)=\prod_{i=1}^n(T-\ell_i).$$
Cette égalité livre plus que l'ensemble des racines : le nombre d'occurrences de chaque racine parmi les $\ell_i$ est son ordre de multiplicité. Il n'y a qu'une façon de ranger cette liste en ordre croissant. Ainsi
$$\boxed{\Lambda_{\alpha(k)}\longrightarrow\operatorname{Sp}_{\uparrow}(M)}$$

### Q17
> [!INDICATION]
> Nier la convergence vers la seule limite possible. Que peut-on alors extraire hors d'une boule centrée en ce point ?

#### Solution

Notons $\lambda=\operatorname{Sp}_{\uparrow}(M)$. Si la suite $(\Lambda_k)$ ne converge pas vers $\lambda$, il existe un rayon $\varepsilon>0$ et une sous-suite dont tous les termes restent à distance au moins $\varepsilon$ de $\lambda$.

Cette sous-suite est bornée par Q15 et possède donc une sous-suite convergente. Sa limite est encore à distance au moins $\varepsilon$ de $\lambda$, par continuité de la distance. Mais Q16 impose que toute sous-suite convergente de la suite initiale ait pour limite $\lambda$. C'est contradictoire.

On a montré que $M_k\to M$ entraîne $\operatorname{Sp}_{\uparrow}(M_k)\to\operatorname{Sp}_{\uparrow}(M)$. Dans les espaces normés considérés, c'est **la continuité de $\operatorname{Sp}_{\uparrow}$**.

> [!PIEGE]
> L'unicité d'une valeur d'adhérence ne suffirait pas si une sous-suite pouvait partir à l'infini. C'est la borne de Q15 qui permet d'extraire à nouveau dans la preuve.

### Q18
> [!INDICATION]
> Utiliser le critère « fermé et borné » dans l'espace ambiant. Pour la fermeture, traduire l'orthogonalité par une équation matricielle.

#### Solution

L'espace ambiant $M_n(\mathbb R)$ est de dimension finie. L'application $V\mapsto V^\top V$ est continue car chacun de ses coefficients est une somme de produits de coefficients de $V$. Or
$$O_n(\mathbb R)=\{V:V^\top V=I_n\}.$$
Il s'agit de l'image réciproque du singleton fermé $\{I_n\}$ : l'ensemble est fermé.

Pour la borne, chaque colonne d'une matrice orthogonale a une somme de carrés égale à $1$. Aucun coefficient ne dépasse donc $1$ en valeur absolue. La norme de l'énoncé est ainsi majorée par $1$ sur cet ensemble. Étant fermé et borné en dimension finie, **$O_n(\mathbb R)$ est compact**.

### Q19
> [!INDICATION]
> Choisir pour chaque matrice d'une suite une diagonalisation dont la diagonale est rangée. Quelles sont alors les matrices diagonales dont on connaît déjà la limite ?

> [!INDICATION]
> Pour les matrices de changement de base, partir d'une sous-suite arbitraire et utiliser Q18. À quoi Q7 sert-elle pour identifier la limite finale ?

#### Solution

Fixons $S_k\to S$ avec $S_k,S\in S_n(I)$. Notons $\lambda_k=\operatorname{Sp}_{\uparrow}(S_k)$ et $\lambda=\operatorname{Sp}_{\uparrow}(S)$. D'après Q17, les composantes de $\lambda_k$ convergent vers les composantes correspondantes de $\lambda$. Comme ces dernières appartiennent à $I$, la continuité de $\varphi$ donne aussi
$$D(\varphi(\lambda_k))\longrightarrow D(\varphi(\lambda)).$$

Pour chaque $k$, choisissons $\Omega_k$ orthogonale telle que $S_k=\Omega_k^\top D(\lambda_k)\Omega_k$. Nous n'avons pas de raison de faire converger tous ces choix. En revanche, **de toute sous-suite** nous pouvons, par compacité de $O_n(\mathbb R)$, extraire des indices $k_j$ tels que $\Omega_{k_j}$ tende vers une matrice orthogonale $\Omega$.

Passons à la limite dans la diagonalisation le long de ces indices. La continuité du produit et de la transposition donne $S=\Omega^\top D(\lambda)\Omega$. En passant de même à la limite après application de $\varphi$ sur la diagonale, on obtient
$$u(\varphi)(S_{k_j})\longrightarrow\Omega^\top D(\varphi(\lambda))\Omega.$$
Or on vient précisément d'obtenir une diagonalisation de $S$ : par Q7, le membre de droite est $u(\varphi)(S)$, quelle que soit la base limite obtenue.

Si la suite entière des images ne convergeait pas vers $u(\varphi)(S)$, on pourrait en choisir une sous-suite restant hors d'une boule autour de cette matrice ; l'extraction précédente serait alors impossible. Cela établit **la continuité de $u(\varphi)$**. La continuité de $v(\varphi)$ s'ensuit par composition avec la trace, forme linéaire continue en dimension finie. Elle se lit aussi directement sur la somme des $\varphi(\lambda_{k,i})$.

> [!METHODE]
> Variante pour éviter les bases mobiles : interpoler $\varphi$ par un polynôme $P$ sur le seul spectre **de la limite** $S$. En diagonalisant $S_k$, on voit que $\rho(u(\varphi)(S_k)-P(S_k))$ est le maximum des $|\varphi(\lambda_{k,i})-P(\lambda_{k,i})|$. Ces $n$ écarts tendent vers zéro par continuité et par le choix de $P$. Or $P(S_k)$ tend vers $P(S)$ par continuité des opérations matricielles, et $P(S)=u(\varphi)(S)$.

## Partie V — Convexité des fonctions de matrices symétriques

La fonction étudiée est ici **scalaire** : c'est la trace de la matrice obtenue après application de $f$. Le rappel de cours utile est l'inégalité de convexité pour une combinaison convexe finie, que l'on déduit par récurrence de l'inégalité à deux points.

### Q20
> [!INDICATION]
> Écrire un coefficient diagonal de $Q^\top D(s)Q$. Pour ce coefficient, sur quel indice les poids somment-ils à $1$ ?

> [!INDICATION]
> Après l'inégalité de convexité, sommer sur toutes les positions diagonales. Exploiter cette fois l'orthogonalité dans l'autre sens, puis chercher une base où la majoration devient une égalité.

#### Solution

Prenons $S=R^\top D(s)R$. Pour $U=\Omega^\top S\Omega$, posons $Q=R\Omega$ ; c'est encore une matrice orthogonale et $U=Q^\top D(s)Q$. En isolant la colonne $k$ de $Q$, on trouve
$$[U]_{kk}=\sum_{i=1}^n q_{ik}^2s_i.$$
Les réels $q_{ik}^2$ sont positifs ou nuls, et leur somme sur $i$ vaut $1$, car **la colonne** $k$ est unitaire. Le coefficient diagonal appartient donc à l'intervalle $I$. On peut lui appliquer $f$, puis écrire par convexité
$$f([U]_{kk})\le\sum_{i=1}^n q_{ik}^2 f(s_i).$$

Sommons sur $k$ et regroupons les contributions de chaque $i$. Cette fois **la ligne** $i$ est unitaire, si bien que le poids total de $f(s_i)$ vaut $1$ :
$$\begin{aligned}
\sum_{k=1}^n f([U]_{kk})
&\le\sum_{i=1}^n\left(\sum_{k=1}^n q_{ik}^2\right)f(s_i)\\
&=\sum_{i=1}^n f(s_i).
\end{aligned}$$
La somme finale vaut $v(f)(S)$. Pour montrer qu'il s'agit d'un maximum et non d'un simple majorant, choisissons $\Omega=R^\top$. Alors $U=D(s)$ et la somme des images des coefficients diagonaux est exactement celle des $f(s_i)$. On a prouvé
$$\boxed{\max_{U\in\mathcal U_S}\sum_{k=1}^n f([U]_{kk})=v(f)(S)}$$

> [!PIEGE]
> Nul besoin d'affirmer que $f$ est continue sur tout $I$ pour obtenir le maximum. La convexité n'assure pas nécessairement la continuité à une extrémité incluse de l'intervalle. Ici, une matrice qui réalise le maximum est explicitement connue.

### Q21
> [!INDICATION]
> Pour comparer les diagonales de trois matrices liées linéairement, travailler dans une même base orthonormée, sans chercher à diagonaliser les deux extrémités du segment.

> [!INDICATION]
> Pour une base fixée, établir d'abord une inégalité entre sommes d'images de coefficients diagonaux. Utiliser ensuite le maximum de Q20.

#### Solution

Fixons $A,B\in S_n(I)$ et $t\in[0,1]$. Leur combinaison $C=(1-t)A+tB$ appartient au domaine par Q13. Pour une matrice orthogonale $\Omega$ fixée, définissons
$$F_\Omega(S)=\sum_{k=1}^n f\big([\Omega^\top S\Omega]_{kk}\big).$$
Les arguments de $f$ sont dans $I$ par Q20. À chaque position $k$, le coefficient transformé dépend linéairement de $S$. Pour $C$, c'est donc la combinaison de coefficients de $A$ et de $B$ avec les poids $1-t$ et $t$. L'inégalité de convexité de $f$, sommée sur les positions, donne
$$F_\Omega(C)\le (1-t)F_\Omega(A)+t F_\Omega(B).$$
Or Q20 majore $F_\Omega(A)$ par $v(f)(A)$ et $F_\Omega(B)$ par $v(f)(B)$. Le majorant qui en résulte ne dépend plus de $\Omega$. Prenons le maximum sur $\Omega$ à gauche et appliquons encore Q20, cette fois à $C$ :
$$\boxed{v(f)\big((1-t)A+tB\big)\le(1-t)v(f)(A)+t v(f)(B)}$$

> [!METHODE]
> On vient d'utiliser le principe du maximum de fonctions convexes : les $F_\Omega$ sont convexes dans des bases fixées, et leur maximum reste convexe. Les bases qui réalisent les maxima pour $A$, $B$ et $C$ peuvent parfaitement être différentes.

### Q22
> [!INDICATION]
> Pour la réciproque, restreindre l'inégalité matricielle à une famille à un paramètre sur laquelle on sait calculer la trace sans aucun changement de base.

#### Solution

Q21 donne la convexité de $v(f)$ dès que $f$ est convexe. Supposons maintenant $v(f)$ convexe sur $S_n(I)$. Pour tout $x\in I$, la matrice $xI_n$ appartient à cet ensemble et
$$v(f)(xI_n)=n f(x).$$
Pour $x,y\in I$, la combinaison de $xI_n$ et de $yI_n$ de poids $1-t$ et $t$ est la matrice scalaire de coefficient $(1-t)x+ty$. L'inégalité supposée sur les matrices devient donc
$$n f\big((1-t)x+ty\big)\le n\big((1-t)f(x)+tf(y)\big).$$
Comme $n$ est strictement positif, on peut le simplifier. L'inégalité obtenue pour tous $x,y,t$ est exactement celle de la convexité de $f$. Ainsi,
$$\boxed{f\text{ convexe sur }I\iff v(f)\text{ convexe sur }S_n(I)}$$

## Bilan

- **Pour définir une fonction de matrice**, distinguer ce qui dépend de la base et ce qui dépend de la matrice seule. Un polynôme interpolant sur les valeurs propres fournit une expression $P(S)$ indépendante de la base.
- **Pour retrouver une propriété scalaire**, essayer les matrices $xI_n$. Le même test donne l'injectivité en Q9, la réciproque polynomiale en Q10 et la nécessité de la convexité en Q22.
- **Pour passer à la limite**, ranger les valeurs propres, conserver les multiplicités par le polynôme caractéristique et extraire les bases sur le compact orthogonal. Il faut identifier la limite de toute extraction convergente, et non simplement en produire une.
- **Pour utiliser la convexité**, chercher les poids de la combinaison convexe. En Q20, les carrés des coefficients orthogonaux jouent deux rôles : la somme sur une colonne autorise l'inégalité scalaire, la somme sur une ligne reconstitue la trace.

Un exemple à refaire est $f(x)=|x|$ sur $\mathbb R$ : la somme des valeurs absolues des valeurs propres d'une matrice symétrique est convexe. La preuve ne demande pas de calculer les valeurs propres d'une somme de matrices.
