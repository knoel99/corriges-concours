# X P prime — Deuxième composition de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e98e080c3bc7dea308555d49434d1acfef7c9e0#diff-a64a4e4289b34a8f9741f7731fc55736496c569c2370eb16d582be8df843edb1) |

## Présentation du sujet

Ce problème de quatre heures porte sur le nombre de zéros d'une fonction lisse, comptés avec multiplicité. La partie I établit les règles de comptage. La partie II relie les zéros des sommes et séries d'exponentielles aux variations de signe de leurs coefficients. La partie III caractérise, par le signe de déterminants wronskiens, les familles de fonctions qui possèdent la même propriété.

Les questions Q1 à Q31 suivent l'ordre du sujet, avec le repère imprimé au début de chaque solution. On note $Z_I(f)$ le nombre noté $Z(f)$ dans l'énoncé lorsque l'intervalle $I$ doit être précisé.

## Partie I

### Q1

#### Solution

**I.1.a.** Si les dérivées d'ordre inférieur à $n$ s'annulent en $x_0$, Taylor-Young donne

$$
f(x)=\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n+o((x-x_0)^n)
$$

Le quotient $f(x)/(x-x_0)^n$ se prolonge donc continûment à $J$ en posant $g_n(x_0)=f^{(n)}(x_0)/n!$.

Réciproquement, si $f(x)=(x-x_0)^n g_n(x)$ avec $g_n$ continue, alors $f(x)=o((x-x_0)^{n-1})$. L'unicité du développement limité à l'ordre $n-1$ impose la nullité des dérivées correspondantes.

Dans les deux sens, **l'ordre vaut exactement $n$ si et seulement si $g_n(x_0)\ne0$**.

### Q2

#### Solution

**I.1.b.** Si l'ordre est fini, la continuité de $g_n$ et sa valeur non nulle en $x_0$ donnent un voisinage où $g_n$ ne s'annule pas.

**Le zéro est isolé.** Pour le contre-exemple, on prend $f(x)=0$ pour $x\le x_0$ et $f(x)=\exp(-1/(x-x_0)^2)$ pour $x>x_0$. À droite, chaque dérivée est un polynôme en $1/(x-x_0)$ multiplié par l'exponentielle et tend vers zéro. Les prolongements successifs des dérivées à gauche par zéro sont donc dérivables au raccord, par le théorème de la limite de la dérivée.

**Le zéro $x_0$ est d'ordre infini et n'est pas isolé.**

### Q3

#### Solution

**I.1.c.** Comme $f(x_0)=0$, le théorème fondamental de l'analyse appliqué entre $x_0$ et $x$ donne, après changement de variable,

$$
\boxed{g_1(x)=\int_0^1 f'\bigl(x+t(x_0-x)\bigr)\,dt}
$$

Plus généralement, le reste intégral de Taylor en $x_0$ donne

$$
\boxed{g_n(x)=\frac{1}{(n-1)!}\int_0^1 t^{n-1} f^{(n)}\bigl(x+t(x_0-x)\bigr)\,dt}
$$

L'identité s'étend en $x_0$ par continuité. Pour tout $k\ge0$, la dérivée d'ordre $k$ de l'intégrande par rapport à $x$ est $t^{n-1}(1-t)^k f^{(n+k)}(x+t(x_0-x))$.

Elle est continue et bornée lorsque $t$ parcourt $[0,1]$ et $x$ un compact de $J$. La dérivation sous l'intégrale à tout ordre donne **$g_n\in C^\infty(J)$**.

### Q4

#### Solution

**I.2.a.** Une infinité de zéros distincts dans $[a,b]$ aurait un point d'accumulation dans $[a,b]$. Ce serait un zéro par continuité, et la question I.1.b lui impose l'ordre infini. **Si tous les ordres sont finis, $Z(f)$ est fini.**

### Q5

#### Solution

**I.2.b.** Au voisinage d'un zéro d'ordre $m$, la factorisation de I.1.a montre que le signe de $f$ change exactement lorsque $m$ est impair. Entre deux zéros consécutifs le signe est constant, ce qui donne

$$
\boxed{(-1)^{Z(f)}=\operatorname{sgn}(f(a)f(b))}
$$

### Q6

#### Solution

**I.2.c.** S'il y a $r\ge1$ zéros distincts d'ordres $m_1,\ldots,m_r$, ceux d'ordre $m_j\ge2$ donnent des zéros de $f'$ d'ordre $m_j-1$. Rolle donne en plus au moins un zéro entre deux zéros consécutifs. Ainsi

$$
\boxed{Z(f')\ge Z(f)-1}
$$

L'inégalité est immédiate si $r=0$. Pour $f(x)=(x-c)^m$ avec $c\in(a,b)$ et $m\ge1$, il y a égalité.

Si $f(a)f'(a)>0$ et s'il existe au moins un zéro, le premier zéro $x_1$ vérifie $x_1>a$.

Le théorème des accroissements finis entre $a$ et $x_1$ fournit une valeur de $f'$ de signe opposé à $f(a)$, donc de signe opposé à $f'(a)$.

La continuité fournit un zéro de $f'$ dans $(a,x_1)$.

Si $f(b)f'(b)<0$, les accroissements finis entre le dernier zéro et $b$ fournissent de même une valeur de $f'$ de même signe que $f(b)$, puis un zéro de $f'$ après le dernier zéro de $f$.

Si $r\ge1$, les zéros déjà comptés (ceux d'ordre $m_j-1$ et ceux de Rolle) sont tous dans $[x_1,x_r]$ : le zéro supplémentaire, situé avant $x_1$ dans le premier cas et après $x_r$ dans le second, lui est donc distinct. Dans chacun de ces deux cas, **$Z(f')\ge Z(f)$**, y compris lorsque $Z(f)=0$, où l'inégalité est triviale.

### Q7

#### Solution

**I.2.d.** Un zéro d'ordre infini de $f$ l'est aussi pour $f'$. Une infinité de zéros distincts de $f$ permet, par Rolle sur des listes finies de longueur arbitraire, d'obtenir autant de zéros distincts de $f'$ qu'on le veut.

**Ainsi $Z(f)=+\infty$ entraîne $Z(f')=+\infty$.** La réciproque est fausse pour $f=1$.

### Q8

#### Solution

**I.3.** Écrivons $f(x)=\sum_{k\ge0}a_k x^k$ et choisissons $q$ tel que $a_k\ge0$ pour $k\ge q$.

S'il existe un indice $m\ge q$ tel que $a_m>0$, la dérivation terme à terme donne, pour $0\le x<\rho$,

$$
f^{(m)}(x)\ge m!a_m
$$

Sur tout segment $[0,r]$ avec $0<r<\rho$, les applications successives de I.2.d excluent un compte infini pour les dérivées d'ordre inférieur à $m$. En appliquant ensuite I.2.c à chaque ordre, on obtient $Z_{[0,r]}(f)\le m$. Tout zéro ou toute liste finie de zéros de $[0,\rho)$ appartient à un tel segment. **Il en résulte que $Z_{[0,\rho)}(f)\le m$.**

Si la queue est nulle, $f$ est un polynôme dont le nombre de zéros est fini dès qu'il est non nul. **La série identiquement nulle, de rayon $+\infty$, est un contre-exemple à l'énoncé pris littéralement.**

### Q9

#### Solution

**I.4.** Comme $u$ ne s'annule pas dans $I$, les zéros de $uf$ et de $f$ dans $I$ coïncident.

En un zéro fini d'ordre $m$, le facteur continu de I.1.a est multiplié par $u$ et garde une valeur non nulle. En un zéro d'ordre infini, la formule de Leibniz donne la nullité de toutes les dérivées du produit. On obtient dans tous les cas

$$
\boxed{Z_I(uf)=Z_I(f)}
$$

### Q10

#### Solution

**I.5.** La dérivée continue $\varphi'$ garde un signe strict sur $J_1$.

La fonction $\varphi$ est donc strictement monotone, et $I'=\varphi^{-1}(I)$ est un intervalle que $\varphi$ envoie bijectivement sur $I$, puisque $I\subset J\subset\varphi(J_1)$.

Soit $t_0\in I'$ et $x_0=\varphi(t_0)$. Par I.1.a, on écrit $\varphi(t)-x_0=(t-t_0)v(t)$ avec $v(t_0)=\varphi'(t_0)\ne0$.

Si $x_0$ est un zéro de $f$ d'ordre au moins $m$, alors

$$
(f\circ\varphi)(t)=(t-t_0)^m v(t)^m g_m(\varphi(t))
$$

Le facteur continu en $t_0$ est non nul si l'ordre est exactement $m$. Si l'ordre est infini, la factorisation s'applique à tout $m$. La bijection conserve donc chaque ordre et donne

$$
\boxed{Z_{I'}(f\circ\varphi)=Z_I(f)}
$$

## Partie II

On écrit en II.1 $f(x)=\sum_{j=0}^n a_j e^{-\lambda_j x}$, avec les exposants $\lambda_j$ rangés dans l'ordre croissant.

### Q11

#### Solution

**II.1.a.** Dans une combinaison exponentielle finie identiquement nulle, s'il existe un coefficient non nul, on multiplie par $e^{\lambda_* x}$, où $\lambda_*$ est le plus petit exposant affecté d'un tel coefficient. À $+\infty$, le coefficient correspondant est alors la limite de la combinaison multipliée, qui vaut pourtant zéro. Par différence de deux représentations, après réunion des exposants, **les termes de coefficient non nul sont donc les mêmes, dans le même ordre**. Le nombre $N(a)$ est intrinsèque.

### Q12

#### Solution

**II.1.b.** Pour $\lambda_{i-1}<\mu<\lambda_i$, le coefficient d'exposant $\lambda_j$ dans $g(x)=e^{-\mu x}(e^{\mu x}f(x))'$ vaut

$$
b_j=(\mu-\lambda_j)a_j
$$

Les signes sont conservés jusqu'à $i-1$ et renversés à partir de $i$. Le changement entre $i-1$ et $i$ est supprimé et les autres sont conservés. Ainsi

$$
\boxed{N(b)=N(a)-1}
$$

D'après I.4, $e^{\mu x}f$ a les mêmes zéros que $f$, et sa dérivée les mêmes que $g$. Les résultats I.2.c et I.2.d s'appliquent sur tout segment.

Ils donnent $Z(g)\ge Z(f)-1$ lorsque $Z(f)$ est fini et $Z(g)=+\infty$ lorsque $Z(f)=+\infty$ : il suffit de prendre un segment contenant tous les zéros dans le premier cas, ou un zéro plat ou des listes arbitrairement longues dans le second.

### Q13

#### Solution

**II.1.c.** On supprime les coefficients nuls et on renumérote les termes restants. Si $N(a)=0$, tous les termes possèdent le même signe et $Z(f)=0$. Par récurrence sur $N(a)$, II.1.b donne $Z(g)\le N(a)-1$ et impose que $Z(f)$ soit fini. Puis $Z(f)\le Z(g)+1$ donne

$$
\boxed{Z(f)\le N(a)}
$$

Aux deux extrémités, la multiplication par une exponentielle positive montre que $f$ a le signe de $a_0$ au voisinage de $+\infty$ et celui de $a_n$ au voisinage de $-\infty$. On applique I.2.b sur un segment contenant tous les zéros avec des extrémités assez éloignées.

Comme $(-1)^{N(a)}=\operatorname{sgn}(a_0a_n)$, on obtient **$N(a)-Z(f)$ entier pair et positif ou nul**.

### Q14

#### Solution

**II.2.** Pour le polynôme $f(x)=\sum_{j=0}^n a_j x^j$, la fonction $t\mapsto f(e^{-t})$ est la somme exponentielle de II.1 avec $\lambda_j=j$. La bijection $t\mapsto e^{-t}$ conserve les multiplicités par I.5, appliqué avec $J=]0,+\infty[=\varphi(\mathbb R)$. Ainsi

$$
\boxed{N(a)-Z_+(f)\in 2\mathbb N}
$$

Ici et dans la suite, $\mathbb N$ comprend zéro. Les racines négatives de $f$ correspondent aux racines positives de $f(-x)$, avec le même ordre. Les coefficients de $f(-x)$ sont les $a'_j=(-1)^j a_j$. Donc

$$
\boxed{N(a')-Z_-(f)\in 2\mathbb N}
$$

### Q15

#### Solution

**II.3.a.** Dans $F(x)=\sum_{k=1}^n(-1)^{n-k}\binom nk k^x$, les exposants au sens de II.1 sont les $-\log k$. Dans l'ordre croissant des exposants, les $k$ décroissent et les $n$ coefficients non nuls alternent. Par II.1.c,

$$
\boxed{Z(F)\le n-1}
$$

### Q16

#### Solution

**II.3.b.** L'opérateur $x\,d/dx$ envoie $x^k$ sur $kx^k$ et annule les constantes. Le développement de $f_0(x)=(x-1)^n$ donne donc, pour $j\ge1$,

$$
f_j(x)=\sum_{k=1}^n(-1)^{n-k}\binom nk k^j x^k
$$

Ainsi $F(j)=f_j(1)$ pour $j\ge1$. Au rang zéro, $f_0(1)=0$ et le terme constant du binôme est absent de $F(0)$, d'où

$$
F(0)=(-1)^{n+1}
$$

Chaque passage de $f_j$ à $f_{j+1}$ fait perdre exactement une unité à l'ordre en $1$ tant qu'il est positif, puisque $x$ ne s'annule pas en $1$.

Ainsi $F(j)=0$ pour $1\le j<n$. Ces $n-1$ zéros distincts atteignent la borne de II.3.a.

**Les zéros de $F$ sont exactement $1,\ldots,n-1$, tous simples.** Pour $n=1$, la liste est vide.

### Q17

#### Solution

**II.4.a.** On considère la série de terme général $a_n e^{-\lambda_n x}$. Au point où la série converge, elle converge absolument puisque la queue est de signe constant. Si elle converge en $x_0$ et si $x>x_0$, alors, à partir d'un rang où $\lambda_n\ge0$,

$$
|a_n|e^{-\lambda_n x}\le |a_n|e^{-\lambda_n x_0}
$$

L'ensemble des points de convergence contient tous les points situés à droite de chacun de ses éléments. Son infimum $\alpha$, avec les conventions usuelles pour l'ensemble vide et l'ensemble non minoré, a donc la propriété demandée.

### Q18

#### Solution

**II.4.b.** On prend $\lambda_n=n$ dans les trois exemples.

- Avec $a_n=e^{-n^2}$, à $x$ fixé le terme est majoré par $e^{-n}$ pour $n$ assez grand. **On a $\alpha=-\infty$.**
- Avec $a_n=e^{n^2}$, à $x$ fixé le terme général tend vers $+\infty$. **On a $\alpha=+\infty$.**
- Avec $a_n=1$, la série géométrique de raison $e^{-x}$ converge exactement pour $x>0$. **On a $\alpha=0$.**

### Q19

#### Solution

**II.4.c.** Soit $K$ un compact non vide de $I=(\alpha,+\infty)$, de minimum $u$. On choisit $y\in I$ avec $y<u$.

Pour tout entier $r\ge0$, la fonction $t\mapsto t^r e^{-(u-y)t}$ est bornée par une constante $C_r$ sur $[0,+\infty)$.

Pour tous les $n$ tels que $\lambda_n\ge0$,

$$
\sup_{x\in K}|a_n(-\lambda_n)^r e^{-\lambda_n x}|\le C_r|a_n|e^{-\lambda_n y}
$$

La série à droite converge. La convergence normale sur les compacts à tout ordre et le théorème de dérivation terme à terme donnent $F\in C^\infty(I)$ et

$$
\boxed{F'(x)=\sum_{n\ge0}(-\lambda_n a_n)e^{-\lambda_n x}}
$$

Si la série dérivée converge en un point, elle y converge absolument, puisque ses termes sont de signe constant à partir d'un rang. On a $|\lambda_n|\ge1$ pour $n$ assez grand. Par comparaison, la série initiale converge au même point. Réciproquement, pour $x>\alpha$, la majoration ci-dessus appliquée au compact $K=\{x\}$ (avec $\alpha<y<x$) donne la convergence absolue de la série dérivée en $x$. **L'abscisse de la série dérivée est donc $\alpha$.**

### Q20

#### Solution

**II.4.d.** Comme les coefficients sont de même signe à partir d'un rang, $N(a)$ compte tous les changements de signe de la suite après suppression des termes nuls. On raisonne par récurrence sur $s=N(a)$. Si $s=0$, tous les termes non nuls ont le même signe. La somme garde ce signe en tout point de $I$.

Si $s>0$, on choisit deux coefficients non nuls successifs de signes opposés dans la liste privée de ses zéros. On fixe $\mu$ strictement entre leurs exposants, distinct de tous les $\lambda_n$. Posons $H(x)=e^{\mu x}F(x)$.

Sa série, d'exposants $\lambda_n-\mu$, a la même abscisse que celle de $F$, car ses termes sont multipliés par le même facteur non nul en chaque $x$. D'après c, la série de $H'$ a encore cette abscisse. Ses coefficients sont

$$
c_n=(\mu-\lambda_n)a_n
$$

Le facteur est positif d'un côté de la paire choisie, négatif de l'autre. Comme en II.1.b, $N(c)=s-1$ et l'hypothèse de récurrence donne $Z_I(H')\le s-1$. Sur chaque segment inclus dans $I$, I.2.c et I.2.d donnent $Z(H)\le s$. Un zéro d'ordre infini ou une liste de zéros dont les ordres totalisent plus de $s$ appartiendrait à un tel segment. Enfin, par I.4,

$$
\boxed{Z_I(F)\le N(a)}
$$

### Q21

#### Solution

**II.5.a.** On prend $\lambda_n=n$ dans II.4 et on note $F$ la somme de $\sum_{n\ge0} a_n e^{-nt}$.

Pour $\rho<+\infty$, son abscisse vaut $\alpha=-\log\rho$, par convergence des séries entières pour $|x|<\rho$ et divergence pour $|x|>\rho$.

Si $\rho=+\infty$, on a $\alpha=-\infty$.

L'application $t\mapsto e^{-t}$ envoie bijectivement $(\alpha,+\infty)$ sur $(0,\rho)$ et $F(t)=f(e^{-t})$. Pour $f$ restreinte à l'intervalle $]0,\rho[$ (contenu dans $\varphi(\mathbb R)=]0,+\infty[$), I.5 et II.4.d donnent

$$
\boxed{Z_{(0,\rho)}(f)\le N(a)}
$$

### Q22

#### Solution

**II.5.b.** Prenons

$$
f(x)=-1+\sum_{n=1}^{\infty}\frac{x^n}{n(n+1)}
$$

Son rayon vaut $1$ par le critère du rapport. Ses coefficients présentent un seul changement de signe. Comme $\sum_{n\ge1}1/(n(n+1))=1$, la somme des termes de rang au moins un est strictement inférieure à $1$ pour $0<x<1$. Ainsi $Z_{(0,1)}(f)=0$ et **$N(a)-Z_{(0,1)}(f)=1$ est impair**.

## Partie III

Pour une famille ordonnée de $p$ fonctions, le wronskien a pour colonnes les fonctions et pour lignes les dérivées d'ordres $0$ à $p-1$. La propriété $P_n$ est la borne $Z(\sum a_jh_j)\le N(a)$ pour tout vecteur de coefficients non nul.

La propriété $Q_n$ demande que, pour chaque $p$, les wronskiens des $p$-sous-familles d'indices croissants soient partout non nuls et de même signe.

### Q23

#### Solution

**III.1.** Les conditions d'annulation des dérivées d'ordres $0$ à $p-1$ en $x_0$ de $\sum_{j=1}^p a_j h_{n_j}$ forment un système homogène en les coefficients $a_j$.

L'entrée à la ligne $k+1$ et à la colonne $j$ est $h_{n_j}^{(k)}(x_0)$. Le système possède une solution non nulle exactement quand son déterminant est nul. **C'est l'équivalence demandée entre annulation du wronskien et existence d'une combinaison à coefficients non tous nuls ayant un zéro d'ordre au moins $p$.**

### Q24

#### Solution

**III.2.a.** Si le wronskien d'une sous-famille de $p$ fonctions s'annulait, III.1 fournirait une combinaison ayant un zéro d'ordre au moins $p$. Son vecteur, complété par des zéros, a au plus $p-1$ changements de signe. Cela contredit $P_n$. **Chaque wronskien est non nul et de signe constant** par continuité sur $I$ ; on note $\varepsilon(n_1,\ldots,n_p)$ ce signe.

### Q25

#### Solution

**III.2.b.** Notons $\Delta$ le wronskien total évalué en $x_0$ et $\Delta_i$ celui obtenu en omettant $h_i$, évalué en $x_0$. La matrice du système demandé a pour déterminant $\Delta\ne0$. Le second membre vaut le dernier vecteur canonique. Le système a donc une unique solution et les cofacteurs de la dernière ligne donnent

$$
\boxed{a_i=(-1)^{n+i}\frac{\Delta_i}{\Delta}}
$$

La combinaison correspondante a un zéro d'ordre $n$ en $x_0$ pour $n\ge1$. Par $P_n$, son vecteur de $n+1$ coefficients réalise au moins $n$ changements de signe ; un vecteur de $n+1$ termes en réalise au plus $n$, donc exactement $n$. Tous les coefficients sont donc non nuls et leurs signes alternent. En particulier,

$$
\boxed{\operatorname{sgn}(a_0a_i)=(-1)^i}
$$

Le produit des formules pour $a_0$ et $a_i$ montre que $\operatorname{sgn}(a_0a_i)=(-1)^i\operatorname{sgn}(\Delta_0\Delta_i)$. Comme $\operatorname{sgn}(a_0a_i)=(-1)^i$, on en déduit $\operatorname{sgn}(\Delta_0\Delta_i)=1$. **Les wronskiens obtenus en omettant un indice quelconque ont le même signe**, chacun étant de signe constant par a. Ainsi $\varepsilon(0,\ldots,i-1,i+1,\ldots,n)$, signe de $\Delta_i$, ne dépend pas de $i$ : il vaut $\varepsilon(1,\ldots,n)$ pour $i=0$ et $\varepsilon(0,\ldots,n-1)$ pour $i=n$.

### Q26

#### Solution

**III.2.c.** Toute sous-famille vérifie la propriété $P$ correspondant à sa taille, puisque l'insertion de coefficients nuls ne modifie pas $N$. Deux ensembles de $p$ indices qui diffèrent d'un indice sont obtenus en ôtant chacun un indice à leur réunion de taille $p+1$. Leurs wronskiens ont donc le même signe, par b appliqué à la réunion (le raisonnement de b vaut pour cette sous-famille de $p+1$ fonctions, qui vérifie la propriété $P$ de sa taille). Une suite de tels remplacements relie deux ensembles quelconques de taille $p$.

Lorsque $p=n+1$, la famille est unique. **On a obtenu $Q_n$.**

### Q27

#### Solution

**III.2.d.** Pour $p=1$, **tous les $h_i$ sont de même signe strict sur $I$**. Pour $p=2$, si $i<j$, on a

$$
W(h_i,h_j)=h_i^2\left(\frac{h_j}{h_i}\right)'
$$

Sous la condition d'ordre $1$, la condition d'ordre $2$ équivaut donc à ce que **toutes les dérivées $(h_j/h_i)'$, pour $i<j$, aient le même signe strict sur $I$**.

### Q28

#### Solution

**III.3.a.** Par la formule de Leibniz, la matrice du wronskien de $\psi f_1,\ldots,\psi f_p$ est le produit $TM$, où $M$ est la matrice du wronskien des $f_j$.

La matrice $T$ est triangulaire inférieure d'entrée $\binom{k}{\ell}\psi^{(k-\ell)}$ à la ligne $k+1$ et à la colonne $\ell+1$ pour $\ell\le k$.

Sa diagonale vaut $\psi$. Ainsi

$$
\boxed{W(\psi f_1,\ldots,\psi f_p)=\psi^p W(f_1,\ldots,f_p)}
$$

Là où $f_j\ne0$, on applique cette identité à $\psi=1/f_j$. Dans le wronskien des quotients, la colonne $j$ a pour seule entrée non nulle le $1$ de la première ligne. En développant suivant cette colonne, on trouve

$$
\boxed{\frac{W(f_1,\ldots,f_p)}{f_j^p}
=(-1)^{j-1}W\left(\left(\frac{f_1}{f_j}\right)',\ldots,
\widehat{\left(\frac{f_j}{f_j}\right)'},\ldots,
\left(\frac{f_p}{f_j}\right)'\right)}
$$

Le chapeau indique l'omission du quotient d'indice $j$, les autres gardant leur ordre. Pour $p=1$, le déterminant vide vaut $1$.

### Q29

#### Solution

**III.3.b.** Pour chaque $j\ne i$, notons $G_j$ la fonction transformée correspondant à $h_j$.

D'après l'énoncé, $G_j=-(h_j/h_i)'$ si $j<i$ et $G_j=(h_j/h_i)'$ si $j>i$.

Prenons $p$ de ces fonctions dans l'ordre de leurs indices $j_1<\cdots<j_p$. Notons $r$ le nombre de ces indices inférieurs à $i$.

Insérons $i$ dans cette liste et notons $\ell_1<\cdots<\ell_{p+1}$ la liste obtenue. Les signes moins donnent un facteur $(-1)^r$.

En appliquant III.3.a au wronskien des fonctions d'indices $\ell_1,\ldots,\ell_{p+1}$, on obtient le même facteur $(-1)^r$, puisque $h_i$ est en colonne $r+1$. Ainsi

$$
W(G_{j_1},\ldots,G_{j_p})
=\frac{W(h_{\ell_1},\ldots,h_{\ell_{p+1}})}{h_i^{p+1}}
$$

Le numérateur est non nul et son signe ne dépend que de $p+1$ par $Q_n$. Le dénominateur a un signe constant par $Q_n$ à l'ordre $1$. **La famille transformée vérifie $Q_{n-1}$.**

### Q30

#### Solution

**III.3.c.** III.2 prouve $P_n\Rightarrow Q_n$. Montrons la réciproque par récurrence sur $n$.

Pour $n=0$, $Q_0$ dit que $h_0$ ne s'annule pas, donc $P_0$ est vérifiée. Supposons $n\ge1$ et l'implication $Q_{n-1}\Rightarrow P_{n-1}$ acquise, et soit $h_0,\ldots,h_n$ vérifiant $Q_n$.

Soit $h=\sum_{j=0}^n a_jh_j$ avec $a\ne0$. Si $N(a)=0$, les $h_j$ ont le même signe strict par $Q_n$ et les coefficients non nuls ont le même signe.

Ainsi $Z(h)=0$.

Si $N(a)>0$, choisissons $i$ comme le second indice d'une paire de coefficients non nuls consécutifs de signes opposés, après suppression des coefficients nuls.

La dérivée de $h/h_i$ est une combinaison des $H$ dont le vecteur $b$ s'obtient en supprimant $a_i$, en opposant les coefficients avant $i$ et en gardant ceux qui suivent.

Le terme non nul qui précédait $a_i$ prend alors le signe de $a_i$. La jonction avec le prochain terme non nul, s'il existe, conserve donc l'ancien changement ou l'ancienne absence de changement qui suivait $a_i$. Le changement avec son prédécesseur est supprimé. Ainsi $b\ne0$ et

$$
N(b)=N(a)-1
$$

D'après III.3.b, la suite $H_0,\ldots,H_{n-1}$ vérifie $Q_{n-1}$, donc $P_{n-1}$ par récurrence ; comme $(h/h_i)'=\sum_k b_kH_k$ avec $b\ne0$, on a $Z_I((h/h_i)')\le N(b)=N(a)-1$. Sur chaque segment de $I$, I.2.c et I.2.d donnent $Z(h/h_i)\le N(a)$. La borne vaut sur $I$ entier en prenant des segments contenant des listes finies de zéros ou un éventuel zéro d'ordre infini. La multiplication par $h_i$ conserve les ordres par I.4. **On a $P_n$, d'où l'équivalence des deux propriétés.**

### Q31

#### Solution

**III.3.d.** Prenons $h_i(x)=e^{\lambda_i x}$ pour une suite strictement croissante de réels $\lambda_i$. Pour $i_1<\cdots<i_p$, on sort $e^{\lambda_{i_j}x}$ de la colonne $j$. Le déterminant restant est celui de Vandermonde, d'où

$$
W(h_{i_1},\ldots,h_{i_p})(x)
=\exp\left(x\sum_j\lambda_{i_j}\right)
\prod_{u<v}(\lambda_{i_v}-\lambda_{i_u})
$$

Les indices du produit et de la somme parcourent $1,\ldots,p$. Ce wronskien est strictement positif pour toute sous-famille et tout $x$. **Cette famille vérifie $Q_n$ et donc $P_n$.**

## Bilan

La multiplicité se lit sur le facteur local $(x-x_0)^n$. Le théorème de Rolle relie le compte des zéros à celui de la dérivée. La dérivation après multiplication par une exponentielle, puis après division par un élément de la famille dans le cadre général, permet de diminuer d'une unité le nombre de changements de signe.
