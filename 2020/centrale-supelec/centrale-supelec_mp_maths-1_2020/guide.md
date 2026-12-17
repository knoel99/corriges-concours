# Centrale-Supélec MP — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment retrouver une information individuelle lorsqu'on ne connaît que des sommes sur des diviseurs ? Cette question traverse les trois parties de **Fonctions arithmétiques multiplicatives et applications**. Les objets à retrouver changent : une fonction arithmétique, les nombres de cycles d'une permutation, puis les coefficients d'un polynôme caractéristique.

- **I — Q1 à Q19.** Les premières questions demandent surtout de choisir les bons indices de sommation. La fonction de Möbius fournit ensuite une formule d'inversion. La fin de la partie fait intervenir la convergence absolue des séries.
- **II — Q20 à Q35.** On part de l'action d'une permutation sur une base et l'on remonte du spectre au type cyclique. Les critères de la fin de cette partie demandent de savoir **construire** une permutation ayant des multiplicités prescrites.
- **III — Q36 à Q42.** Deux produits matriciels simplifient les déterminants. La difficulté est ensuite de reconnaître des factorisations ordonnées dans une série de Dirichlet, puis de revenir à un polynôme.

**Organisation possible des 4 heures** (calculatrice autorisée) : 1 h 15 pour I, 1 h 35 pour II, 1 h pour III et 10 minutes pour relire. Q1–Q8, Q20–Q25 et les calculs de lignes de Q36–Q38 sont de bons points d'entrée. Mieux vaut aborder la partie III même si le critère par les traces de la partie II n'est pas terminé : les deux applications sont indépendantes.

## Partie I — Quelques résultats utiles

Une somme sur les diviseurs de $n$ peut se lire comme une somme sur les produits égaux à $n$. Cette seconde lecture explique les propriétés algébriques de $*$ et, plus tard, son lien avec le produit de deux séries.

### I.A — Propriétés générales de la loi $*$

### Q1
> [!INDICATION]
> Dans chaque ordre de convolution, chercher pour quel diviseur l'argument de $\delta$ peut être égal à $1$.

#### Solution

Dans $(\delta*f)(n)$, le facteur $\delta(d)$ élimine tous les termes sauf celui de $d=1$. Ce terme est $f(n)$. Dans $(f*\delta)(n)$, c'est $\delta(n/d)$ qui élimine les termes : il reste celui de $d=n$, de valeur $f(n)$. Cela vaut aussi pour $n=1$. **$\delta$ est neutre des deux côtés.**

> [!PIEGE]
> La fonction constante $\mathbf 1$ n'est pas l'unité de convolution : convoluer par $\mathbf 1$ additionne toutes les valeurs sur les diviseurs.

### Q2
> [!INDICATION]
> Si l'on connaît le premier facteur d'un couple de produit $n$, reste-t-il un choix à faire pour le second ?

#### Solution

À tout diviseur positif $d$ de $n$ correspond le couple $(d,n/d)$ de $\mathcal C_n$. Réciproquement, le premier élément d'un tel couple est un diviseur de $n$ et détermine l'autre. Cette bijection permet de changer l'ensemble d'indices sans modifier les termes :
$$\boxed{(f*g)(n)=\sum_{(d_1,d_2)\in\mathcal C_n}f(d_1)g(d_2).}$$
Les couples sont ordonnés : pour $n=6$, par exemple, $(2,3)$ et $(3,2)$ représentent bien deux termes.

### Q3
> [!INDICATION]
> Quelle symétrie du nouvel ensemble d'indices échange les rôles des deux fonctions ?

#### Solution

L'application $(d_1,d_2)\mapsto(d_2,d_1)$ est une bijection de $\mathcal C_n$ sur lui-même. Après ce changement d'indice on peut écrire le terme $f(d_2)g(d_1)$ sous la forme $g(d_1)f(d_2)$. La somme devient $(g*f)(n)$, pour chaque $n$. **La convolution est commutative.**

### Q4
> [!INDICATION]
> Dans la convolution de trois fonctions, développer d'abord la convolution intérieure. Paramétrer ensuite les termes sans faire apparaître les parenthèses.

#### Solution

Dans $((f*g)*h)(n)$, la sommation extérieure choisit $a,d_3$ tels que $ad_3=n$. La sommation intérieure choisit $d_1,d_2$ tels que $d_1d_2=a$. Oublier $a$ donne exactement tous les triplets de produit $n$, sans répétition puisque le triplet permet de retrouver $a$.

Dans $(f*(g*h))(n)$, le facteur intermédiaire est cette fois $d_2d_3$. En l'oubliant, on obtient encore la somme
$$\sum_{(d_1,d_2,d_3)\in\mathcal C'_n}f(d_1)g(d_2)h(d_3).$$
Les deux parenthésages sont donc égaux : **$*$ est associative**.

### Q5
> [!INDICATION]
> Outre les propriétés déjà prouvées, examiner le lien entre la convolution et l'addition point par point.

#### Solution

L'addition fait de $\mathbb A$ un groupe abélien ; plus précisément, la multiplication externe usuelle en fait un espace vectoriel complexe. La définition de $*$ est linéaire en $f$ à $g$ fixé, et en $g$ à $f$ fixé. Elle donne donc la distributivité. Avec Q1, Q3 et Q4, on obtient **une algèbre commutative unitaire sur $\mathbb C$, en particulier un anneau commutatif d'unité $\delta$**.

On peut préciser que l'anneau est intègre. Si $f$ et $g$ ne sont pas nulles, soient $a$ et $b$ leurs premiers indices non nuls. Dans la somme de Q2 pour $n=ab$, un terme non nul demande $d_1\ge a$ et $d_2\ge b$. L'égalité des produits impose alors le couple $(a,b)$ ; le coefficient vaut $f(a)g(b)\ne0$.

### I.B — Groupe des fonctions multiplicatives

### Q6
> [!INDICATION]
> Examiner séparément la valeur en $1$, puis écrire la décomposition en facteurs premiers en regroupant les facteurs égaux.

#### Solution

Comme $1$ est premier à lui-même, la multiplicativité impose $f(1)=f(1)^2$. La définition exclut zéro, donc $f(1)=1$, et il en va de même pour $g$.

Pour $n>1$, écrivons $n=p_1^{\alpha_1}\cdots p_r^{\alpha_r}$ avec les $p_i$ distincts. Chaque puissance est première au produit de celles qui la précèdent. On peut donc appliquer successivement la multiplicativité :
$$f(n)=\prod_{j=1}^r f(p_j^{\alpha_j}).$$
Les valeurs de $g$ étant les mêmes sur chacun de ces facteurs, **$f(n)=g(n)$ pour tout $n$**.

> [!PIEGE]
> Connaître $f(p)$ ne suffit pas. Rien n'impose $f(p^2)=f(p)^2$, car $p$ n'est pas premier à lui-même.

### Q7
> [!INDICATION]
> Partir d'un diviseur de $mn$ et chercher dans lequel des deux facteurs $m,n$ se trouve chacune de ses puissances premières.

#### Solution

Le produit d'un diviseur $d_1$ de $n$ par un diviseur $d_2$ de $m$ divise $mn$ : l'application est bien définie.

Pour l'inverser, fixons $d\mid mn$. Si un premier $p$ divise $d$, il divise exactement l'un des deux entiers $m,n$, qui sont premiers entre eux. Toute la puissance de $p$ dans $d$ va donc du même côté, où son exposant ne dépasse pas celui disponible. Ce partage donne deux diviseurs de produit $d$, et aucun autre partage n'est possible. Plus précisément, **l'inverse de $\pi$ est $d\mapsto(d\wedge n,d\wedge m)$**.

### Q8
> [!INDICATION]
> Utiliser Q7 à la fois pour écrire le diviseur et pour reconnaître les deux facteurs premiers entre eux dans le quotient complémentaire.

#### Solution

La condition à l'origine est satisfaite : $(f*g)(1)=f(1)g(1)=1$. Soient maintenant $m,n$ premiers entre eux. Dans la somme donnant $(f*g)(mn)$, un diviseur s'écrit de manière unique $uv$, où $u\mid n$ et $v\mid m$. On peut scinder $f(uv)$ car $u$ et $v$ sont premiers entre eux. Pour $g$, le quotient est $(n/u)(m/v)$, dont les facteurs sont eux aussi premiers entre eux. Ainsi
$$\begin{aligned}
(f*g)(mn)
&=\sum_{u\mid n}\sum_{v\mid m} f(u)g(n/u)\,f(v)g(m/v)\\
&=\left(\sum_{u\mid n}f(u)g(n/u)\right)
  \left(\sum_{v\mid m}f(v)g(m/v)\right).
\end{aligned}$$
C'est le produit des valeurs de $f*g$ en $n$ et $m$. **La multiplicativité est établie.**

### Q9
> [!INDICATION]
> Chercher l'inverse d'abord sur les puissances d'un seul premier. Dans l'équation au rang $k$, isoler le terme encore inconnu.

> [!INDICATION]
> Après la construction sur chaque premier, distinguer le prolongement aux autres entiers et la vérification de l'identité de convolution.

#### Solution

Pour avoir $(f*g)(1)=1$, il faut prendre $g(1)=1$. Sur $p^k$, la liste des diviseurs donne
$$(f*g)(p^k)=g(p^k)+\sum_{i=1}^k f(p^i)g(p^{k-i}),$$
où le premier terme a pour coefficient $f(1)=1$. Définissons $g(p^k)$ comme l'opposé de la somme. C'est bien une récurrence : pour un $p$ fixé, toutes les valeurs requises sont déjà définies. Ainsi, par exemple, $g(p)=-f(p)$ puis $g(p^2)=f(p)^2-f(p^2)$.

Pour un entier quelconque, définissons $g(n)$ par le produit de ces valeurs sur les puissances premières de sa décomposition. L'unicité de la factorisation rend la définition non ambiguë ; la juxtaposition de deux décompositions sans premier commun prouve la multiplicativité. Par Q8, $f*g$ est alors multiplicative. Ses valeurs sur les puissances premières d'exposant positif sont nulles par construction, d'où **$f*g=\delta$** par Q6.

> [!METHODE]
> Une construction « sur les puissances premières » comporte deux arguments distincts : l'existence d'un prolongement multiplicatif par produit, puis l'identification de fonctions multiplicatives par Q6.

### Q10
> [!INDICATION]
> Faire l'inventaire des axiomes et vérifier en particulier dans quel ensemble a été construit l'inverse.

#### Solution

La fermeture est Q8. L'associativité et la commutativité se restreignent de $\mathbb A$ à $\mathbb M$. La fonction $\delta$ est multiplicative, donc le neutre appartient bien au sous-ensemble considéré. Enfin, l'inverse de Q9 est lui-même multiplicatif. Ainsi **$\mathbb M$ muni de $*$ est un groupe abélien**.

### I.C — La fonction de Möbius

### Q11
> [!INDICATION]
> Pour deux entiers premiers entre eux, séparer le cas où un carré premier divise leur produit et le cas où aucun carré premier ne le divise.

#### Solution

Soient $m,n$ premiers entre eux. Si $p^2$ divise l'un d'eux, $\mu$ s'annule sur cet entier et sur $mn$, ce qui donne l'égalité voulue. Dans le cas contraire, les deux entiers sont sans facteur carré. Puisqu'ils n'ont pas de premier en commun, leur produit est encore sans facteur carré. Si les nombres de premiers distincts sont $a$ et $b$, le produit en a $a+b$, et son signe $(-1)^{a+b}$ est le produit des deux signes. Avec la valeur $1$ à l'origine, **$\mu$ est multiplicative**.

### Q12
> [!INDICATION]
> Combiner les tests de Q6 et Q8 : choisir les entiers sur lesquels la somme des valeurs de $\mu$ est la plus courte à évaluer.

#### Solution

Les deux fonctions $\mu$ et $\mathbf 1$ sont multiplicatives ; leur convolution l'est donc aussi. Pour $p$ premier et $k\ge1$, elle vaut
$$(\mu*\mathbf 1)(p^k)=\sum_{i=0}^k\mu(p^i).$$
Le terme d'indice $0$ vaut $1$, celui d'indice $1$ vaut $-1$, et les autres valent zéro parce que $p^2$ divise $p^i$. On trouve zéro à chaque puissance première d'exposant positif et $1$ à l'entier $1$. C'est exactement **$\mu*\mathbf 1=\delta$**. En particulier, pour $n>1$, la somme de $\mu$ sur *tous* les diviseurs de $n$ est nulle.

### Q13
> [!INDICATION]
> Traduire la relation qui définit $F$ en une convolution, puis chercher l'opération qui la défait.

#### Solution

Dans $F(n)=\sum_{d\mid n}f(d)$, on peut insérer un facteur $\mathbf 1(n/d)$ dans chaque terme. La relation est donc $F=f*\mathbf 1$. L'associativité et Q12 donnent
$$\begin{aligned}
\mu*F&=f*(\mu*\mathbf 1)\\
&=f*\delta\\
&=f.
\end{aligned}$$
En évaluant le membre de gauche à l'entier $n$, on obtient la **formule d'inversion de Möbius** :
$$\boxed{f(n)=\sum_{d\mid n}\mu(d)F(n/d).}$$

> [!METHODE]
> La multiplicativité a servi à construire l'inverse de $\mathbf 1$. Elle n'est plus une hypothèse sur la fonction $f$ à laquelle on applique l'inversion.

### Q14
> [!INDICATION]
> Chercher d'abord une somme de valeurs de $\varphi$ que l'on saurait inverser. Partager les entiers de $1$ à $n$ d'après leur pgcd avec $n$.

> [!INDICATION]
> Pour compter une classe de pgcd $d$, diviser à la fois l'entier et $n$ par $d$.

#### Solution

Fixons $d\mid n$. Écrire $k=dr$ nous donne l'équivalence entre $k\wedge n=d$ et $r\wedge(n/d)=1$, parmi ces multiples de $d$. Quand $k$ parcourt les multiples de $d$ entre $1$ et $n$, l'entier $r$ parcourt exactement les entiers de $1$ à $n/d$. La classe a donc $\varphi(n/d)$ éléments.

Tous les $k$ appartiennent à une et une seule des classes, d'où $n=\sum_{d\mid n}\varphi(n/d)$. Cette fois la fonction sommée est $\varphi$ et la somme connue est $\mathbf I$. Q13 donne
$$\boxed{\varphi=\mu*\mathbf I.}$$

**Complément.** Dans cette convolution, $\mathbf I(n/d)=n/d$. En ne gardant que les diviseurs sans facteur carré, on retrouve le produit usuel $\varphi(n)=n\prod_{p\mid n}(1-1/p)$, où le produit porte sur les premiers divisant $n$.

### I.D — Déterminant de Smith

### Q15
> [!INDICATION]
> Écrire le coefficient du produit sans oublier la transposition. Quelles sont les deux conditions sur l'indice de sommation ?

#### Solution

De $g=f*\mu$ et Q12 on déduit $g*\mathbf 1=f$ : la somme des $g(k)$ sur les diviseurs de $a$ vaut $f(a)$. Il reste à reconnaître une telle somme dans la matrice.

Dans le produit de la ligne $i$ de $M'$ par la colonne $j$ de $D^\top$, on multiplie $m'_{ik}$ par $d_{jk}$. Le premier facteur impose $k\mid i$ pour contribuer et fournit alors $g(k)$. Le second sélectionne $k\mid j$. On obtient donc
$$\begin{aligned}
(M'D^\top)_{ij}
&=\sum_{k\mid i\wedge j}g(k)\\
&=f(i\wedge j).
\end{aligned}$$
C'est bien **$M=M'D^\top$**, sans aucune hypothèse de multiplicativité sur $f$.

### Q16
> [!INDICATION]
> Un diviseur positif peut-il être strictement supérieur à l'entier qu'il divise ? En déduire où sont les zéros dans chaque facteur.

#### Solution

Pour $j>i$, l'entier $j$ ne peut pas diviser $i$. Les matrices $M'$ et $D$ sont donc triangulaires inférieures. Pour $j=i$, la divisibilité est toujours vraie : l'entrée vaut $g(i)$ pour $M'$ et $1$ pour $D$. Le déterminant de $D^\top$ vaut ainsi $1$. Le produit de Q15 donne
$$\boxed{\det M=\prod_{k=1}^n g(k).}$$
Le raisonnement ne demande pas que $M'$ soit inversible.

**Application.** Pour $f=\mathbf I$, Q14 identifie $g$ à $\varphi$. Le déterminant de la matrice des pgcd est donc $\prod_{k=1}^n\varphi(k)$.

### I.E — Séries de Dirichlet

### Q17
> [!INDICATION]
> L'infimum n'est pas forcément atteint. Chercher un exposant de convergence situé strictement en dessous de $s$.

#### Solution

Appelons $S$ l'ensemble des réels où la série converge absolument. Si $S$ est vide, l'abscisse vaut $+\infty$ et il n'y a rien à démontrer. Sinon, pour $s>\inf S$, il existe $t\in S$ tel que $t<s$ ; à défaut $s$ serait un minorant de $S$. Cela reste vrai si $\inf S=-\infty$.

Pour tout entier $k\ge1$ on a
$$\frac{|f(k)|}{k^s}\le\frac{|f(k)|}{k^t}.$$
Le majorant est le terme d'une série convergente, d'où **la convergence absolue à l'exposant $s$**. Aucune conclusion à la borne $s=A_c(f)$ n'est nécessaire.

### Q18
> [!INDICATION]
> Si les deux fonctions diffèrent, partir du premier entier où cela se produit. Comment empêcher son terme de tendre vers zéro quand $s$ augmente ?

> [!INDICATION]
> Pour les termes suivants, réserver une partie de l'exposant à la sommabilité et utiliser le reste pour obtenir une majoration qui tend vers zéro.

#### Solution

Posons $h=f-g$. S'il existe un premier $m$ tel que $h(m)\ne0$, le début de $L_f-L_g$ est $h(m)m^{-s}$. Multiplions par $m^s$ pour isoler ce coefficient. Pour un réel $s_0$ fixé au-dessus des deux abscisses et pour tout $s\ge s_0$ :
$$0=h(m)+\sum_{k>m}h(k)(m/k)^s.$$
La série $\sum_{k>m}|h(k)|(m/k)^{s_0}$ converge, par l'inégalité triangulaire et Q17. Notons $C$ sa somme. Pour $k>m$, on a $m/k\le m/(m+1)<1$. En séparant l'exposant $s_0$ de l'exposant $s-s_0$, on obtient
$$\left|\sum_{k>m}h(k)(m/k)^s\right|\le C\left(\frac{m}{m+1}\right)^{s-s_0}.$$
En faisant tendre $s$ vers $+\infty$, il vient $h(m)=0$, contradiction. Il n'y a donc aucun indice où les fonctions diffèrent.

> [!METHODE]
> L'unicité des coefficients vient de leurs échelles de décroissance distinctes : une fois le premier terme normalisé, même la somme de tous les suivants est négligeable. La preuve n'utilise l'égalité des séries que pour $s$ suffisamment grand.

### Q19
> [!INDICATION]
> Le produit des deux sommes est indexé par des couples. Les regrouper d'après le dénominateur, après avoir vérifié le droit de réordonner.

#### Solution

Fixons $s>\max(A_c(f),A_c(g))$. Le contrôle nécessaire est
$$\sum_{i,j\ge1}\frac{|f(i)g(j)|}{(ij)^s}
=\left(\sum_{i\ge1}\frac{|f(i)|}{i^s}\right)
 \left(\sum_{j\ge1}\frac{|g(j)|}{j^s}\right).$$
Le membre de droite est fini par Q17. La famille complexe est donc sommable et sa somme est $L_f(s)L_g(s)$. Pour une valeur fixée $k=ij$, le dénominateur est $k^s$ et la somme des numérateurs vaut $(f*g)(k)$ par Q2. Le regroupement fournit une série absolument convergente, de somme
$$\boxed{L_{f*g}(s)=L_f(s)L_g(s).}$$

> [!PIEGE]
> Pour les séries entières, on regroupe en général selon $i+j$. Ici $i^{-s}j^{-s}=(ij)^{-s}$ : c'est le **produit** des indices qui reste fixé.

## Partie II — Matrices et endomorphismes de permutation

Une permutation se décrit par ses orbites, mais un changement de base quelconque peut masquer ces orbites. On va montrer que leur taille reste lisible dans les multiplicités des racines de l'unité. **Rappel de cours :** sur $\mathbb C$, un polynôme annulateur scindé à racines simples garantit la diagonalisabilité ; le polynôme caractéristique, lui, enregistre les multiplicités algébriques.

### II.A — Similitude de deux matrices de permutation

### Q20
> [!INDICATION]
> Plutôt que de multiplier les coefficients, appliquer les matrices aux vecteurs de la base canonique en respectant l'ordre de composition.

#### Solution

La colonne $j$ de $P_\rho$ est $e_{\rho(j)}$. Ainsi $P_\rho P_{\rho'}$ envoie $e_j$ d'abord sur $e_{\rho'(j)}$ par le facteur de droite, puis sur $e_{\rho(\rho'(j))}$ par le facteur de gauche. Son action sur une base est celle de $P_{\rho\rho'}$, ce qui prouve l'identité de produit.

Prendre $\rho'=\rho^{-1}$ donne $P_{\rho^{-1}}=P_\rho^{-1}$, puisque la permutation identité a pour matrice $I_n$. Dès lors, de $\tau=\rho\sigma\rho^{-1}$ on déduit
$$P_\tau=P_\rho P_\sigma P_\rho^{-1}.$$
**La conjugaison des permutations entraîne la similitude des matrices.**

### Q21
> [!INDICATION]
> Suivre successivement les images de $\rho(1)$, $\rho(3)$ et $\rho(7)$, puis traiter un point qui n'est pas dans cette liste.

#### Solution

Sur un élément écrit $\rho(a)$, le conjugué agit en donnant $\rho(\gamma_1(a))$. Le parcours $1\mapsto3\mapsto7\mapsto1$ se transporte donc en $2\mapsto6\mapsto4\mapsto2$. Si $x$ est extérieur à $\{2,6,4\}$, son antécédent est extérieur à $\{1,3,7\}$ et n'est pas déplacé par $\gamma_1$. Le conjugué fixe donc $x$. Ces deux vérifications donnent **$\rho\gamma_1\rho^{-1}=(2\,6\,4)$**, quelle que soit la complétion de $\rho$.

### Q22
> [!INDICATION]
> Chercher un changement de noms qui respecte l'ordre de parcours des deux cycles. Reste à en faire une permutation de tout l'ensemble.

#### Solution

Écrivons les cycles $(a_1\,\ldots\,a_\ell)$ et $(b_1\,\ldots\,b_\ell)$. Posons $\rho(a_j)=b_j$. C'est une bijection entre supports. Les deux complémentaires ayant chacun $n-\ell$ éléments, on peut choisir une bijection entre eux pour compléter $\rho$.

Comme en Q21, le conjugué envoie $b_j$ sur $b_{j+1}$, avec retour de $b_\ell$ à $b_1$. Il fixe tous les autres points. Ainsi **deux cycles de même longueur sont conjugués**. Les deux supports n'ont pas besoin d'être disjoints.

### Q23
> [!INDICATION]
> Pour la réciproque, il faut un seul changement de noms pour tous les cycles. Comment le définir par morceaux sans incompatibilité ?

#### Solution

Dans le sens direct, la conjugaison transporte le cycle $(a_1\,\ldots\,a_\ell)$ sur $(\rho(a_1)\,\ldots\,\rho(a_\ell))$. Les supports disjoints restent disjoints. Un point fixe est de même transporté sur un point fixe. Ainsi tous les nombres $c_\ell$ sont conservés.

Réciproquement, quand les nombres coïncident, on peut associer à chaque cycle de $\sigma$ un cycle distinct de $\tau$ de même longueur. Sur chaque support, on envoie les éléments sur ceux du cycle associé, dans l'ordre de parcours. On apparie aussi bijectivement les points fixes. Les domaines forment une partition de l'ensemble, tout comme les images : on obtient une permutation $\rho$. Par construction, appliquer $\sigma$ puis $\rho$ revient à appliquer $\rho$ puis $\tau$. Cela donne $\tau=\rho\sigma\rho^{-1}$. **Le type cyclique caractérise la classe de conjugaison.**

### Q24
> [!INDICATION]
> Partir d'un seul vecteur du cycle et examiner ses $\ell$ premiers itérés. Quelle contrainte cela impose-t-il au degré d'un polynôme annulateur ?

#### Solution

Pour $P=P_\gamma$, choisissons le vecteur $e_{a_1}$ correspondant à l'origine d'un parcours du cycle. Ses itérés $e_{a_1},Pe_{a_1},\ldots,P^{\ell-1}e_{a_1}$ sont tous les vecteurs de la base canonique, dans l'ordre du parcours. Si un polynôme de degré au plus $\ell-1$ annule $P$, son application à $e_{a_1}$ donne une combinaison nulle de ces vecteurs. Tous ses coefficients doivent être nuls.

Or $P^\ell=I_\ell$, donc $X^\ell-1$ annule $P$. Le théorème de Cayley-Hamilton donne un autre annulateur, $\chi_\gamma$. Les deux sont unitaires de degré $\ell$, si bien que leur différence a degré au plus $\ell-1$ si elle est non nulle. Elle annule $P$ : elle est donc nulle. Ainsi
$$\boxed{\chi_\gamma(X)=X^\ell-1.}$$

> [!METHODE]
> Lorsque les itérés d'un vecteur forment une base, une relation polynomiale sur l'endomorphisme se teste sur ce seul vecteur. Cela évite ici le développement d'un déterminant d'ordre $\ell$.

### Q25
> [!INDICATION]
> Ranger ensemble les vecteurs de base appartenant à la même orbite et examiner la matrice dans cet ordre.

#### Solution

Pour chaque cycle, prenons les vecteurs de base dans l'ordre du cycle. Leur sous-espace est stable et la restriction de $P_\sigma$ a pour matrice $\Gamma_\ell$. Pour chaque point fixe, le sous-espace correspondant est une droite sur laquelle la restriction est l'identité. La réunion de ces bases, cycle après cycle, donne une base de l'espace entier.

Dans cette base, la matrice est diagonale par blocs. Le déterminant de $XI_n-P_\sigma$ est le produit des déterminants analogues des blocs. D'après Q24, un bloc de taille $\ell$ donne $X^\ell-1$ ; c'est également vrai de la taille $1$. D'où
$$\boxed{\chi_\sigma(X)=\prod_{\ell=1}^n(X^\ell-1)^{c_\ell(\sigma)}.}$$
La somme des degrés est bien $n$ : chaque point est compté une fois dans la longueur de son orbite.

### Q26
> [!INDICATION]
> Choisir une racine de l'unité d'ordre **exactement** $q$. Dans quels facteurs de Q25 peut-elle intervenir ?

> [!INDICATION]
> Avant d'additionner les multiplicités, examiner la dérivée de chaque facteur qui s'annule.

#### Solution

Prenons $\zeta=e^{2\pi i/q}$, d'ordre $q$, y compris $\zeta=1$ pour $q=1$. La condition $\zeta^\ell=1$ équivaut à $q\mid\ell$. De plus, lorsque $\zeta$ est racine de $X^\ell-1$, la dérivée en ce point est $\ell\zeta^{\ell-1}\ne0$. Le facteur non élevé à une puissance ne fournit donc qu'une racine simple.

Dans le produit de Q25, la multiplicité cherchée est par conséquent
$$m_q(\sigma)=\sum_{1\le\ell\le n,\,q\mid\ell}c_\ell(\sigma).$$
Si $P_\sigma$ et $P_\tau$ sont semblables, leurs polynômes caractéristiques sont égaux, donc **$m_q(\sigma)=m_q(\tau)$ pour tout $q$**.

> [!PIEGE]
> Pour $q=1$, cette somme compte les cycles, points fixes compris, et non les points : chaque cycle a une seule fois la valeur propre $1$.

### Q27
> [!INDICATION]
> Le vecteur $T_\sigma$ est une ligne. Lire la colonne $q$ de $D$ et utiliser le déterminant déjà calculé en partie I.

#### Solution

Dans la colonne $q$ de $D$, l'entrée de ligne $\ell$ vaut $1$ si $q\mid\ell$. Le produit de $T_\sigma$ par cette colonne est exactement $m_q(\sigma)$ de Q26. La similitude implique donc
$$T_\sigma D=T_\tau D.$$
La matrice $D$ est triangulaire inférieure à diagonale unité. Elle est inversible : on peut la simplifier **à droite**, ce qui donne l'égalité des types cycliques. Q23 conclut à la conjugaison. Comme Q20 donnait l'autre implication, on a **l'équivalence (S)**.

**Autre lecture.** Connaissant le nombre $m_q$, on retrouve $c_q$ en retranchant les contributions des multiples stricts de $q$. Cela se fait de $n$ jusqu'à $1$ : c'est la résolution du même système triangulaire.

### II.B — Endomorphismes de permutation

### Q28
> [!INDICATION]
> Revenir à la définition de la colonne de la matrice d'un endomorphisme dans une base.

#### Solution

Pour la base $(e_1,\ldots,e_n)$, la colonne $j$ est le vecteur des coordonnées de $u(e_j)$. Elle comporte un $1$ en position $\sigma(j)$ et des zéros ailleurs si et seulement si $u(e_j)=e_{\sigma(j)}$. En parcourant toutes les colonnes, on voit que **permuter cette base selon $\sigma$ équivaut à y avoir pour matrice $P_\sigma$**. L'existence de la base est donc la même dans les deux définitions.

### Q29
> [!INDICATION]
> Pour diagonaliser, chercher une puissance connue de la matrice. Pour la trace, revenir aux coefficients diagonaux dans une base bien choisie.

#### Solution

Prenons une base permutée selon $\sigma$. Sur chaque orbite, un nombre de pas égal à sa longueur ramène au point initial. Comme chaque longueur divise $n!$, la permutation $\sigma^{n!}$ est l'identité. Il s'ensuit que $u^{n!}=\mathrm{Id}_E$. Le polynôme $X^{n!}-1$ qui annule $u$ a toutes ses racines dans $\mathbb C$ ; elles sont simples car aucune n'annule sa dérivée. **$u$ est donc diagonalisable.**

Sur la diagonale de $P_\sigma$, le coefficient $j,j$ vaut $1$ exactement lorsque $\sigma(j)=j$. La trace est invariante par changement de base, donc **elle vaut le nombre de points fixes**, entier compris entre $0$ et $n$.

### Q30
> [!INDICATION]
> Une fois les deux matrices diagonalisées, que permet de lire le polynôme caractéristique sur chaque diagonale ?

#### Solution

Deux matrices semblables ont même polynôme caractéristique par invariance du déterminant sous similitude. Réciproquement, supposons l'égalité des polynômes et choisissons une base propre pour chaque matrice, ce qui est possible par hypothèse. Chaque valeur propre figure sur chaque diagonale un nombre de fois égal à sa multiplicité dans le polynôme caractéristique. On peut donc réordonner les deux bases propres pour obtenir la même diagonale. **Les deux matrices sont semblables.**

> [!PIEGE]
> Sans diagonalisabilité, cette réciproque est fausse : une matrice identité et une matrice triangulaire non identité avec uniquement des $1$ sur la diagonale ont même polynôme caractéristique, mais ne sont pas semblables.

### Q31
> [!INDICATION]
> Une involution n'a que deux valeurs propres possibles. Exprimer la trace en fonction de leurs multiplicités.

> [!INDICATION]
> Pour construire un modèle de permutation, regarder le spectre d'une transposition sur les deux coordonnées qu'elle échange.

#### Solution

Si $u$ permute une base, la nécessité est Q29. Pour la réciproque, $X^2-1$ est un annulateur scindé à racines simples : $u$ est diagonalisable. Soient $a$ la multiplicité de $1$ et $b$ celle de $-1$. On a $n=a+b$ et la trace vaut $a-b$. L'intégralité est automatique ; l'hypothèse utile est donc $a\ge b$.

Une transposition apporte une fois $1$ et une fois $-1$, tandis qu'un point fixe apporte seulement $1$. Prenons $b$ transpositions disjointes, puis $a-b$ points fixes. Le nombre total de points utilisés est $2b+(a-b)=n$. La matrice de cette permutation et $u$ ont les mêmes valeurs propres avec les mêmes multiplicités. Les deux sont diagonalisables, donc Q30 fournit une base où $u$ est représenté par cette matrice. **L'équivalence est vraie.**

### Q32
> [!INDICATION]
> Pour la puissance troisième, commencer par la partie imaginaire de la trace, puis seulement utiliser sa positivité au sens large.

> [!INDICATION]
> Pour la puissance quatrième, tester en petite dimension un couple de valeurs propres non réelles. Comparer avec ce que fixe nécessairement une permutation de base.

#### Solution

Dans les deux cas, la nécessité est toujours Q29. Pour la réciproque, $X^k-1$ a des racines simples, donc $u$ est diagonalisable.

**Cas $k=3$.** Notons $a,b,c$ les multiplicités de $1,\omega,\omega^2$ avec $\omega=e^{2\pi i/3}$. La trace s'écrit $a+b\omega+c\omega^2$. Les parties imaginaires de $\omega$ et $\omega^2$ sont opposées et non nulles. Une trace réelle impose donc $b=c$. Comme $\omega+\omega^2=-1$, la trace est alors $a-b$. Si elle est naturelle, on dispose d'au moins $b$ valeurs propres $1$.

Un cycle de longueur $3$ fournit une fois chacune des trois racines cubiques. Prenons $b$ tels cycles et utilisons les $a-b$ valeurs propres $1$ restantes pour des points fixes. On obtient le bon nombre de points et le bon polynôme caractéristique. Comme en Q31, **la trace naturelle est suffisante**.

**Cas $k=4$.** Sur $\mathbb C^2$, considérons la matrice
$$A=\begin{pmatrix}i&0\\0&-i\end{pmatrix}.$$
Sa puissance quatrième est $I_2$, sa trace vaut $0$, mais elle n'a pas de vecteur fixe non nul. Or, si une base est permutée, la somme de ses vecteurs est un vecteur fixe non nul. **L'équivalence ne subsiste pas.**

**Ce que la trace ne voit pas.** Un cycle de longueur $4$ apporte non seulement $i$ et $-i$, mais également $-1$ et $1$. Une trace entière ne garantit pas que ces valeurs propres soient toutes disponibles.

### Q33
> [!INDICATION]
> Dans le sens réciproque, attribuer un rôle différent à chaque hypothèse : l'une suggère une permutation à construire, l'autre permet d'appliquer Q30.

#### Solution

Si $u$ permute une base, Q25 donne (a) avec les nombres de cycles, et la puissance $n!$ convient dans (b). Réciproquement, supposons les deux conditions satisfaites. Les degrés dans (a) imposent
$$n=\sum_{\ell=1}^n\ell c_\ell.$$
On peut partitionner $n$ points en $c_\ell$ ensembles de taille $\ell$ pour chaque $\ell$. En permutant cycliquement chaque ensemble, on construit une permutation dont le polynôme caractéristique est $\chi_u$ par Q25.

Il reste à passer de cette égalité de polynômes à la similitude. C'est ici que sert (b) : pour un entier $N\ge1$, le polynôme $X^N-1$ est scindé à racines simples et annule $u$. Les deux endomorphismes sont donc diagonalisables. Q30 puis Q28 montrent que **$u$ permute une base**.

> [!PIEGE]
> L'exposant de (b) est strictement positif. Autoriser $N=0$ ne donnerait aucune information ; (a) seule n'écarte pas, par exemple, une matrice non diagonalisable de polynôme caractéristique $(X-1)^2$.

### Q34
> [!INDICATION]
> On ne suppose pas les endomorphismes diagonalisables. Que peut-on néanmoins lire sur la diagonale après trigonalisation sur $\mathbb C$ ?

> [!INDICATION]
> Passer des puissances aux polynômes par linéarité. Chercher un polynôme qui isole une seule valeur dans la réunion des deux spectres.

#### Solution

L'égalité de toutes les traces de puissances donne, par combinaison linéaire, l'égalité des traces de $P(u)$ et de $P(v)$ pour tout polynôme $P$. Soit $\Lambda$ la réunion des valeurs propres de $u$ et $v$. Pour $\alpha\in\Lambda$, choisissons le polynôme
$$P_\alpha(X)=\prod_{\beta\in\Lambda,\,\beta\ne\alpha}\frac{X-\beta}{\alpha-\beta}.$$
Il vaut $1$ en $\alpha$ et $0$ en tout autre point de $\Lambda$.

Sur $\mathbb C$, $u$ est trigonalisable. Dans une base de trigonalisation, la diagonale liste ses valeurs propres avec leurs multiplicités algébriques. Pour $P_\alpha(u)$, la diagonale liste les images de ces entrées par $P_\alpha$ : cela découle de la multiplication des matrices triangulaires, puis de la linéarité. Sa trace compte donc exactement les occurrences de $\alpha$, même si $u$ n'est pas diagonalisable. Le même calcul pour $v$ et l'égalité des traces montrent que les multiplicités coïncident pour chaque $\alpha$. Ainsi **$\chi_u=\chi_v$**.

> [!METHODE]
> Pour isoler un élément d'un ensemble fini de scalaires, l'interpolation polynomiale remplace une famille d'égalités de moments par une égalité portant sur cet élément seul.

### Q35
> [!INDICATION]
> Sur une orbite donnée, combien de points reviennent à leur place après $k$ pas ?

> [!INDICATION]
> Pour la réciproque, utiliser $k=0$ avant de construire la permutation de comparaison. Identifier ensuite les rôles distincts de Q34 et de Q30.

#### Solution

Si $u$ est représenté par $P_\sigma$, alors $u^k$ est représenté par $P_{\sigma^k}$. Sa trace compte les points fixes de $\sigma^k$. Sur une orbite de longueur $\ell$, faire $k$ pas revient à l'identité sur cette orbite si $\ell\mid k$. Sinon, aucun de ses points ne revient à sa position initiale. La contribution de chaque telle orbite est donc soit $\ell$, soit zéro, d'où
$$\operatorname{Tr}(u^k)=\sum_{1\le\ell\le n,\,\ell\mid k}\ell c_\ell(\sigma).$$

Inversement, supposons l'existence des entiers $c_\ell$ dans la formule. Puisque tout entier positif divise $0$, l'égalité à $k=0$ exprime $n=\sum_{\ell=1}^n\ell c_\ell$. On peut donc construire sur une base de $E$ un endomorphisme de permutation $v$ avec ces nombres d'orbites. Le calcul direct montre qu'il a les mêmes traces de puissances que $u$. Par Q34, il a le même polynôme caractéristique. Enfin, $v$ est diagonalisable par Q29 et $u$ l'est par hypothèse. Par Q30, une base représente $u$ par la même matrice de permutation que $v$. **Les deux conditions sont équivalentes.**

## Partie III — Valeurs propres de la matrice de Redheffer

La première colonne de $H_n$ fait exception à la règle de divisibilité. On exploite cette dissymétrie : une combinaison des lignes annule la première ligne sauf dans cette colonne. Le bloc restant est triangulaire. Le même calcul, effectué sur $\lambda I_n-H_n$, conduit ensuite à une récurrence arithmétique.

### Q36
> [!INDICATION]
> Distinguer la première colonne des autres quand on calcule la première ligne du produit. Que change $A_n$ aux lignes suivantes ?

#### Solution

La première ligne de $A_n$ est la liste des $\mu(k)$. Face à la première colonne, toute en $1$, le produit scalaire des coefficients donne $(C_n)_{11}=M(n)$. Face à la colonne $j>1$, il sélectionne les $k$ qui divisent $j$ et donne
$$(C_n)_{1j}=\sum_{k\mid j}\mu(k).$$
C'est zéro par Q12.

Pour $i>1$, la ligne $i$ de $A_n$ est celle de l'identité. La ligne $i$ du produit est donc la ligne $i$ de $H_n$ : son premier terme vaut $1$ et son terme de colonne $j>1$ est l'indicatrice de $i\mid j$. Le bloc obtenu en supprimant la première ligne et la première colonne est triangulaire supérieur, avec uniquement des $1$ sur la diagonale. Développer le déterminant selon la première ligne donne $\det C_n=M(n)$, sans avoir à diviser par $M(n)$. Enfin $A_n$ est triangulaire supérieure à diagonale unité, d'où
$$\boxed{\det H_n=M(n).}$$

### Q37
> [!INDICATION]
> Refaire le produit de Q36 sur la matrice caractéristique. Pour la colonne $j>1$, mettre à part le diviseur $j$ lui-même.

#### Solution

Écrivons $t=\lambda-1$, qui est non nul pendant le calcul. La première colonne de $\lambda I_n-H_n$ comporte $t$ en première position puis des $-1$. Comme $\mathbf b(1)=1$, le produit par la première ligne de $B_n(\lambda)$ donne le coefficient
$$t-\sum_{j=2}^n\mathbf b(j).$$
Pour la colonne $j>1$, il y a $t$ au rang $j$, et $-1$ sur les rangs des diviseurs propres de $j$. Le coefficient de la première ligne vaut donc
$$t\mathbf b(j)-\sum_{d\mid j,\,d<j}\mathbf b(d).$$
Il est nul : c'est précisément pour cela que la récurrence de $\mathbf b$ a été choisie.

Toutes les lignes d'indice supérieur à $1$ restent inchangées ; leur premier coefficient vaut $-1$, et le bloc privé de la première colonne est triangulaire supérieur de diagonale $t$. Le déterminant du produit est donc le premier coefficient calculé, multiplié par $t^{n-1}$. Or $B_n(\lambda)$ est de déterminant $1$. Il vient
$$\boxed{\chi_n(\lambda)=t^n-t^{n-1}\sum_{j=2}^n\mathbf b(j).}$$

> [!PIEGE]
> La fonction $\mathbf b$ dépend de $\lambda$. À ce stade, on ne peut pas substituer $\lambda=1$ dans le membre de droite pour lire une multiplicité.

### Q38
> [!INDICATION]
> Écrire les valeurs de $\mathbf f$ en $1$ et ailleurs, puis reconnaître la somme sur les diviseurs **propres** de la récurrence.

#### Solution

Dans $\mathbf f=(1+w)\delta-w\mathbf 1$, la valeur en $1$ est $1$ et toutes les autres valent $-w$. Écrivons la convolution en plaçant $\mathbf b$ sur le diviseur $d$. Le facteur $\mathbf f(j/d)$ vaut $1$ pour $d=j$ et $-w$ sinon. Par suite
$$(\mathbf f*\mathbf b)(j)=\mathbf b(j)-w\sum_{d\mid j,\,d<j}\mathbf b(d).$$
Pour $j=1$, il reste seulement $\mathbf b(1)=1$. Pour $j>1$, la récurrence avec $w=1/(\lambda-1)$ annule cette expression. Ainsi **$\mathbf f*\mathbf b=\delta$**. On n'a pas eu besoin de supposer ces fonctions multiplicatives.

### Q39
> [!INDICATION]
> Calculer d'abord la série de $\delta$. À partir du deuxième terme, identifier la série qui décide de la convergence.

#### Solution

La série de $\delta$ est réduite à son premier terme, donc vaut $1$. Celle de $\mathbf 1$ est la série de Riemann $\sum_{j\ge1} j^{-s}$, convergente pour $s>1$. Par linéarité,
$$\boxed{L_{\mathbf f}(s)=1+w-wL_{\mathbf 1}(s)\qquad(s>1).}$$
Ce domaine est exact : à partir de l'indice $2$, les termes de la série de $\mathbf f$ sont ceux de la série de Riemann multipliés par la constante non nulle $-w$.

### Q40
> [!INDICATION]
> Faire apparaître une quantité qui tend vers zéro avec $s$, pour développer l'inverse de Q39 en série géométrique.

> [!INDICATION]
> Dans la puissance d'ordre $k$, indexer les termes par des listes de $k$ entiers. Avant de rassembler les listes de même produit, contrôler la somme des valeurs absolues.

#### Solution

Notons $R(s)=L_{\mathbf 1}(s)-1$, de sorte que $L_{\mathbf f}(s)=1-wR(s)$. Pour $s>1$, la décroissance de $x^{-s}$ donne
$$R(s)=\sum_{a\ge2}a^{-s}\le\int_1^\infty x^{-s}\,dx=\frac{1}{s-1}.$$
Il suffit donc de choisir **$s>1+|w|$** pour que la raison $wR(s)$ ait un module strictement inférieur à $1$. La série géométrique de l'inverse commence par $1$. Son terme de rang $k\ge1$ est
$$w^kR(s)^k=\sum_{a_1,\ldots,a_k\ge2}w^k(a_1\cdots a_k)^{-s}.$$
L'ordre compte, car les $a_i$ proviennent de facteurs successifs dans cette puissance. Ainsi les listes $(2,3)$ et $(3,2)$ apportent toutes deux une contribution au produit $6$.

La somme des modules sur toutes les listes et tous les $k$, produit vide compris, vaut $\sum_{k\ge0}|w|^kR(s)^k$, qui est finie. On peut donc regrouper par produit $m$. Pour $m$ fixé, une liste de longueur $k$ a un produit au moins égal à $2^k$ ; elle n'existe donc que si $k\le\lfloor\log_2 m\rfloor$. On obtient exactement
$$\boxed{\frac{1}{L_{\mathbf f}(s)}=1+\sum_{m\ge2}m^{-s}\sum_{k=1}^{\lfloor\log_2 m\rfloor}w^kD_k(m).}$$

### Q41
> [!INDICATION]
> Le coefficient associé à $m$ dans Q40 est un poids total : un facteur supplémentaire coûte un facteur $w$. Que reste-t-il d'une liste lorsqu'on retire son dernier élément ?

> [!INDICATION]
> Une fois les coefficients identifiés, passer de $D_k$ à $S_k$ en permutant deux sommes finies. Vérifier ensuite la nature des puissances de $\lambda-1$.

#### Solution

Appelons $a(m)$ le coefficient de $m^{-s}$ dans le développement obtenu, avec $a(1)=1$. Pour $m>1$, c'est la somme, sur ses décompositions ordonnées, du poids $w^k$ d'une décomposition de longueur $k$.

Retirer le dernier facteur donne une décomposition d'un diviseur propre $d$ de $m$. Si la liste n'avait qu'un seul facteur, il reste la liste vide de produit $1$. Réciproquement, toute liste de produit $d$, pour $d\mid m$ et $d<m$, se prolonge de façon unique par le dernier facteur $m/d$. En le rétablissant, on multiplie le poids par $w$. D'où
$$a(m)=w\sum_{d\mid m,\,d<m}a(d).$$
Par récurrence sur $m$, **$a(m)=\mathbf b(m)$**. Cette identification ne suppose pas à l'avance la convergence d'une série de Dirichlet pour $\mathbf b$.

Notons $r=\lfloor\log_2 n\rfloor$. Pour $j\le n$, les termes $D_k(j)$ sont nuls au-delà de $r$, et la permutation des sommes donne
$$\begin{aligned}
\sum_{j=2}^n\mathbf b(j)
&=\sum_{k=1}^r w^k\sum_{j=2}^n D_k(j)\\
&=\sum_{k=1}^r w^k S_k(n).
\end{aligned}$$
Dans Q37, la puissance extérieure $(\lambda-1)^{n-1}$ compense les puissances négatives venant de $w$. Il reste
$$\boxed{\chi_n(\lambda)=(\lambda-1)^n-\sum_{k=1}^r(\lambda-1)^{n-k-1}S_k(n).}$$
En effet $r+1\le 2^r\le n$, donc aucun exposant n'est négatif. Les deux polynômes coïncident pour une infinité de réels $\lambda\ne1$. Ils sont identiques, et l'on peut désormais étudier le point $1$.

### Q42
> [!INDICATION]
> Dans la variable $t=\lambda-1$, chercher la plus petite puissance effectivement présente. Pourquoi le dernier nombre $S_k(n)$ de la somme serait-il non nul ?

> [!INDICATION]
> Distinguer une racine d'ordre positif, un ordre nul et le cas où la somme qui fournit le dernier terme est vide.

#### Solution

Supposons d'abord $n\ge2$, de sorte que $r=\lfloor\log_2 n\rfloor\ge1$. En factorisant la plus petite puissance possible dans Q41, on trouve
$$\chi_n(1+t)=t^{n-r-1}\left(t^{r+1}-\sum_{k=1}^r t^{r-k}S_k(n)\right).$$
La valeur à $t=0$ de la parenthèse est $-S_r(n)$. Pour montrer qu'elle n'est pas nulle, une seule liste suffit : prendre $r$ facteurs égaux à $2$. Leur produit $2^r$ est compris entre $2$ et $n$, si bien que cette liste est comptée dans $S_r(n)$. Les autres contributions à ce nombre sont toutes positives ou nulles.

L'ordre d'annulation en $\lambda=1$ est donc exactement $n-r-1$. Pour $n\ge3$, on a $2^{n-1}>n$ (par récurrence à partir de $3$), donc $r\le n-2$. L'ordre est positif : **$1$ est valeur propre, de multiplicité algébrique $n-\lfloor\log_2 n\rfloor-1$**.

Il reste deux vérifications pour la portée de l'énoncé :

- **$n=2$.** On a $r=1$ et l'ordre calculé est $0$. En effet, Q41 donne $\chi_2(1+t)=t^2-1$ : $1$ n'est pas valeur propre.
- **$n=1$.** On a $r=0$, donc aucune somme à factoriser. La matrice est $\begin{pmatrix}1\end{pmatrix}$, de polynôme caractéristique $\lambda-1$. La multiplicité est $1$ et non celle de la formule annoncée.

> [!METHODE]
> Pour prouver une multiplicité **exacte**, extraire une puissance ne suffit pas : il faut exhiber un coefficient non nul dans le facteur restant. Ici cette vérification algébrique se réduit à l'existence d'une factorisation d'entier.

## Bilan

Trois raisonnements se réutilisent au-delà de cette épreuve :

- **Inverser une somme sur les diviseurs.** La traduire d'abord en convolution par $\mathbf 1$. On peut alors convoluer par $\mu$, comme pour $\varphi$, ou reconnaître la somme dans un produit matriciel, comme pour le déterminant de Smith.
- **Construire un modèle de permutation.** Les degrés donnent le nombre de points à répartir ; un cycle de taille $\ell$ apporte les racines de $X^\ell-1$. Ce n'est qu'après avoir vérifié la diagonalisabilité que l'égalité des polynômes caractéristiques permet de conclure à la similitude.
- **Passer d'une série à un coefficient.** Le regroupement d'une série infinie demande un contrôle de convergence absolue. Une fois le coefficient identifié comme un dénombrement fini, un argument direct peut être plus court : retirer le dernier facteur donne la récurrence de $\mathbf b$, et choisir tous les facteurs égaux à $2$ prouve l'exactitude de la multiplicité.

Pour vérifier les sens de divisibilité, retenir deux tests : une racine d'ordre $q$ appartient au spectre d'un cycle de longueur **multiple** de $q$ ; un point de ce cycle est fixé à la puissance $k$ lorsque la longueur du cycle **divise** $k$.
