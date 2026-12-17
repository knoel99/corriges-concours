# Centrale-Supélec TSI — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, calculatrices autorisées. Ses 42 questions relient la géométrie euclidienne de $\mathbb R^3$ à l’inertie d’un solide discret. La partie I étudie la contribution d’un point matériel ; la partie II caractérise des sous-espaces stables ; la partie III construit l’opérateur d’inertie du solide. Les parties IV et V en déduisent des directions principales par symétrie, puis les axes de rotation qui maximisent l’énergie cinétique.

On omet les flèches sur les vecteurs libres. La base canonique $(\mathbf i,\mathbf j,\mathbf k)$ est orthonormée directe.

## Partie I — Préliminaires

On pose $r=\|u\|>0$, $\Delta_0=\mathbb Ru$ et $\mathcal P_0=\Delta_0^\perp$.

### I.A — Endomorphisme associé à un produit vectoriel

### Q1
#### Solution

Le produit vectoriel est bilinéaire. À $u$ fixé, $x\mapsto u\wedge x$ est donc linéaire de $\mathbb R^3$ dans lui-même. Pour $x$ non colinéaire à $u$, le produit $u\wedge x$ est non nul. Ainsi **$g_u$ est un endomorphisme non nul**.

### Q2
#### Solution

Le produit $u\wedge x$ est nul si et seulement si $x$ est colinéaire à $u$. Par conséquent,

$$\boxed{\ker g_u=\Delta_0}$$

Tout produit $u\wedge x$ est orthogonal à $u$, donc $\operatorname{Im}g_u\subset\mathcal P_0$. Par le théorème du rang, l’image a pour dimension $3-1=2$, comme $\mathcal P_0$. Ainsi,

$$\boxed{\operatorname{Im}g_u=\mathcal P_0}$$

### Q3
#### Solution

Si $u\wedge x=\lambda x$, le produit scalaire avec $x$ donne $\lambda\|x\|^2=0$, par orthogonalité de $u\wedge x$ à $x$. Pour $\lambda\ne0$, **la seule solution est $x=0$**, qui convient effectivement.

### Q4
#### Solution

Puisque $u$ est non nul et appartient au noyau, $0$ est valeur propre. Q3 exclut toute autre valeur propre réelle. **L’unique sous-espace propre réel est $E_0(g_u)=\Delta_0$.** Sa dimension étant $1$, il n’existe pas de base de vecteurs propres : **$g_u$ n’est pas diagonalisable sur $\mathbb R$**.

### Q5
#### Solution

Pour $x=(a,b,c)$, les coordonnées de $u\wedge x$ sont $(\beta c-\gamma b,\gamma a-\alpha c,\alpha b-\beta a)$. La matrice cherchée est donc

$$G_u=\begin{pmatrix}
0&-\gamma&\beta\\
\gamma&0&-\alpha\\
-\beta&\alpha&0
\end{pmatrix}.$$

### Q6
#### Solution

D’après Q2, l’image de tout vecteur de $\mathbb R^3$ appartient à $\mathcal P_0$. En particulier $g_u(\mathcal P_0)\subset\mathcal P_0$ : **ce plan est stable**.

### Q7
#### Solution

Posons $w=u/r$. Prenons $e_1$ unitaire dans $\mathcal P_0$ et $e_2=w\wedge e_1$. Alors $(e_1,e_2,w)$ est orthonormée directe. C’est bien $w$, et non nécessairement $u$, qui est unitaire.

Pour $T=\widetilde g_u/r$, les règles du produit vectoriel donnent $T(e_1)=e_2$ et $T(e_2)=-e_1$. Ainsi **$T$ est la rotation de centre $0$ et d’angle $+\pi/2$ du plan orienté par $w$**, donc une isométrie vectorielle.

### Q8
#### Solution

Le plan $\mathcal P_0$ et la droite $\Delta_0$ sont orthogonaux, d’intersection nulle et de dimensions de somme $3$. D’où

$$\boxed{\mathbb R^3=\mathcal P_0\oplus\Delta_0}$$

Les images de $e_1,e_2$ se déduisent de Q7, et $g_u(u)=0$. Par conséquent,

$$\operatorname{Mat}_{(e_1,e_2,u)}(g_u)=
\begin{pmatrix}
0&-r&0\\
r&0&0\\
0&0&0
\end{pmatrix}.$$

### I.B — Cas particulier d’opérateur d’inertie pour un solide ponctuel

### Q9
#### Solution

La matrice $G_u$ est antisymétrique. Par suite, $F_u=-G_u^2=G_u^{\mathsf T}G_u$ est réelle symétrique. Le théorème spectral assure **l’existence d’une base orthonormée de vecteurs propres de $f_u$**.

### Q10
#### Solution

On a $f_u=-g_u\circ g_u$. Par antisymétrie puis par la formule du double produit vectoriel,

$$\begin{aligned}
f_u(x)&=u\wedge(x\wedge u)\\
&=\langle u,u\rangle x-\langle u,x\rangle u .
\end{aligned}$$

Ainsi,

$$\boxed{f_u(x)=r^2x-\langle u,x\rangle u}$$

### Q11
#### Solution

La composante de $x$ sur $\Delta_0$ est $\langle u,x\rangle u/r^2$. En la retranchant à $x$, on obtient sa projection orthogonale sur $\mathcal P_0$. La formule de Q10 s’écrit donc

$$\boxed{f_u(x)=r^2P_{\mathcal P_0}(x)}$$

### Q12
#### Solution

Sur $\Delta_0$, le projecteur est nul ; sur $\mathcal P_0$, il est l’identité. Ces deux espaces étant supplémentaires et $r^2\ne0$, **les deux valeurs propres et leurs espaces propres sont**

$$\begin{aligned}
E_0(f_u)&=\Delta_0,\\
E_{r^2}(f_u)&=\mathcal P_0 .
\end{aligned}$$

### I.C — Distance d’un point à un axe

### Q13
#### Solution

Ici $r=1$. Notons $P=P_{\mathcal P_0}$. Comme $x-Px$ est orthogonal à $Px$, Q11 donne

$$\boxed{q_u(x)=\|Px\|^2\ge0}$$

L’égalité équivaut à $Px=0$, soit **$x\in\Delta_0$**.

### Q14
#### Solution

Soit $H$ le projeté orthogonal de $M$ sur $\Delta_0$. Dans la décomposition de $\overrightarrow{OM}$, la composante orthogonale à $\Delta_0$ est $\overrightarrow{HM}$. D’après Q13,

$$\boxed{q_u(\overrightarrow{OM})=d(M,\Delta_0)^2}$$

### I.D — Distance d’une surface à une droite

### Q15
#### Solution

Pour $y=2+\cos\theta$ et $z=2\sin\theta$, on a $4(y-2)^2+z^2=4$ par l’identité trigonométrique fondamentale. Réciproquement, l’équation de la surface donne

$$(y-2)^2+(z/2)^2=1.$$

Le couple $(y-2,z/2)$ appartient au cercle unité ; il existe donc $\theta\in\mathbb R$ tel que ce couple soit $(\cos\theta,\sin\theta)$. L’abscisse étant libre, **la paramétrisation décrit toute la surface**.

### Q16
#### Solution

Avec $u=\mathbf k$, le carré de la distance à $\Delta_0$ est $x^2+y^2$. Sur la surface, $2+\cos\theta\ge1$. Par conséquent,

$$\boxed{h(x,\theta)=x^2+(2+\cos\theta)^2\ge1}$$

### Q17
#### Solution

La borne $1$ est atteinte exactement lorsque $x=0$ et $\cos\theta=-1$. Alors $\sin\theta=0$ ; tous les paramètres correspondants donnent le même point. Par Q15, **l’unique point minimisant est**

$$\boxed{M_0=(0,1,0)}$$

### Q18
#### Solution

Posons $F(x,y,z)=4(y-2)^2+z^2-4$. Son gradient en $M_0$ est $(0,-8,0)$, donc non nul. Ainsi **$M_0$ est régulier et le plan tangent a pour équation $y=1$**.

En tout point de $\mathcal S$, on a $4(y-2)^2\le4$, donc $|y-2|\le1$. Ainsi **$\mathcal S$ est contenue dans la région $1\le y\le3$**.

## Partie II — Droites et plans stables par un endomorphisme de $\mathbb R^3$

### II.A — Une remarque sur le polynôme caractéristique

### Q19
#### Solution

Soit $p(t)$ de degré $3$, de coefficient dominant $a\ne0$. Comme $p(t)\sim at^3$ à chacune des deux extrémités de $\mathbb R$, il existe $A>0$ tel que $p(-A)$ et $p(A)$ soient de signes opposés. Par continuité et par le théorème des valeurs intermédiaires, **$p$ a une racine dans $[-A,A]$**.

### II.B — Cas d’un endomorphisme de $\mathbb R^3$

### Q20
#### Solution

Le polynôme caractéristique de $f$ est réel de degré $3$. D’après Q19, il a une racine réelle $\lambda$. L’endomorphisme $f-\lambda\operatorname{Id}$ est alors non inversible et son noyau est non nul : **$\lambda$ est valeur propre réelle de $f$**.

### Q21
#### Solution

Pour $v\ne0$, la droite $\mathbb Rv$ est stable si et seulement si $f(v)\in\mathbb Rv$, par linéarité. Cela équivaut à l’existence de $\lambda\in\mathbb R$ tel que $f(v)=\lambda v$, donc à ce que **$v$ soit un vecteur propre**. Par Q20, **il existe au moins une droite stable**.

### Q22
#### Solution

Deux plans distincts $P_1,P_2$ ont pour somme $\mathbb R^3$. La formule des dimensions donne $\dim(P_1\cap P_2)=1$. Si $x$ appartient à l’intersection, son image appartient à chacun des deux plans par stabilité. L’intersection est donc une droite stable, **engendrée par un vecteur propre** d’après Q21.

### II.C — Cas d’une isométrie vectorielle de $\mathbb R^3$

### Q23
#### Solution

L’isométrie $f$ est injective. Si $f(F)\subset F$, l’égalité des dimensions entraîne $f(F)=F$. Pour $x\in F^\perp$ et $y\in F$, écrivons $y=f(z)$ avec $z\in F$. La conservation du produit scalaire donne

$$\langle f(x),y\rangle=\langle x,z\rangle=0.$$

Ainsi **$f(F^\perp)\subset F^\perp$**.

### Q24
#### Solution

D’après Q23, la droite $\mathcal P^\perp$ est stable. D’après Q21, **elle est engendrée par un vecteur propre de $f$**.

### Q25
#### Solution

**i. Réflexion.** Elle fixe le plan $\mathcal P_0$ point par point et change tout vecteur normal en son opposé. Par décomposition orthogonale,

$$\begin{aligned}
E_1(f)&=\mathcal P_0,\\
E_{-1}(f)&=\mathcal P_0^\perp .
\end{aligned}$$

**ii. Rotation.** Elle fixe $\Delta_0$ et agit sur $\Delta_0^\perp$ par une rotation plane d’angle $\theta$. Une valeur propre réelle d’isométrie vaut $1$ ou $-1$, par conservation de la norme. Dans le plan normal, un vecteur non nul n’est colinéaire à son image que pour $\theta\in\pi\mathbb Z$. D’où la liste exhaustive :

- Si $\theta\notin\pi\mathbb Z$, **seul $E_1(f)=\Delta_0$** est un espace propre réel.
- Si $\theta\in2\pi\mathbb Z$, **$f=\operatorname{Id}$ et $E_1(f)=\mathbb R^3$**, seul espace propre.
- Si $\theta\in\pi+2\pi\mathbb Z$, **$E_1(f)=\Delta_0$ et $E_{-1}(f)=\Delta_0^\perp$**.

### II.D — Endomorphismes qui commutent et stabilisation de sous-espaces

### Q26
#### Solution

Pour $x\in E_\lambda(f_1)$, la commutation donne

$$\begin{aligned}
f_1(f_2(x))&=f_2(f_1(x))\\
&=\lambda f_2(x).
\end{aligned}$$

Ainsi $f_2(x)\in E_\lambda(f_1)$ : **cet espace est stable par $f_2$**.

### Q27
#### Solution

Notons $R_1,R_2$ les rotations et $D_1,D_2$ leurs axes. Comme $R_1$ n’est pas l’identité, $D_1=E_1(R_1)$. Par Q26, $D_1$ est stable par $R_2$. Un vecteur directeur de $D_1$ est donc propre pour $R_2$.

Si sa valeur propre vaut $1$, il appartient à $D_2$, donc $D_1=D_2$. Si elle vaut $-1$, Q25 le situe dans $D_2^\perp$. Ce sont les seuls cas : **les axes sont confondus ou orthogonaux**.

## Partie III — Matrice d’inertie d’un solide indéformable

### III.A — Définitions

On note $G=G_{\mathcal S}$ le centre d’inertie et $r_i=\overrightarrow{QM_i}$ les vecteurs de position par rapport au point de calcul $Q$. Les moments principaux sont les valeurs propres de l’opérateur calculé en $G$.

### III.B — Un exemple de système mécanique

### Q28
#### Solution

Vue en perspective du repère d’origine $O$ ; les masses sont entre crochets. Les trois points autres que $O$ sont à distance $1$ de $O$ sur leurs axes respectifs.

```text
                 z
                 ^
                 |
                 * M4 [2]
                 |
                 |
                 *-------------*----> y
                / O = M1 [1]   M3 [1]
               /
              * M2 [1]
             /
            x
```

### Q29
#### Solution

La masse totale vaut $5$ et le vecteur somme $\sum_i m_i\overrightarrow{OM_i}$ a pour coordonnées $(1,1,2)$. Ainsi,

$$\boxed{G=(1/5,1/5,2/5)}$$

Le vecteur $v=(1,1,1)/\sqrt3$ est unitaire. Pour chacun des points $M_2,M_3,M_4$, le carré de la distance à l’axe est $1-(1/\sqrt3)^2=2/3$ par projection orthogonale. La contribution de $M_1=O$ est nulle. On obtient

$$\boxed{I_{\mathbb Rv}(\mathcal S)=(1+1+2)\frac23=\frac83}$$

### III.C — Cas général : matrice d’inertie d’un système mécanique

### Q30
#### Solution

Par antisymétrie du produit vectoriel, $r_i\wedge(x\wedge r_i)=-g_{r_i}^2(x)$. Il s’agit donc de $f_{r_i}(x)$, avec $f_0=0$ si $M_i=Q$. En sommant dans la définition de l’opérateur,

$$\boxed{J_{\mathcal S,Q}(x)=\sum_{i=1}^n m_i f_{r_i}(x)}$$

### Q31
#### Solution

Soit $\Delta=Q+\mathbb Rv$, avec $v\ne0$. La formule de projection donne

$$d(M_i,\Delta)^2=\|r_i\|^2-\frac{\langle r_i,v\rangle^2}{\|v\|^2}.$$

D’après Q10, $\langle f_{r_i}(v),v\rangle=\|v\|^2d(M_i,\Delta)^2$. En sommant les égalités pondérées par les $m_i$ et en utilisant Q30, il vient

$$\boxed{I_\Delta(\mathcal S)=\frac{\langle J_{\mathcal S,Q}(v),v\rangle}{\|v\|^2}}$$

### Q32
#### Solution

La matrice $A$ de $J_{\mathcal S,Q}$ est la somme des $m_i F_{r_i}$, toutes réelles symétriques par Q9. **$A$ est donc réelle symétrique.** Pour un vecteur de la base canonique, de norme $1$, le coefficient diagonal correspondant est donné par Q31 :

$$\begin{aligned}
A_{11}&=I_{Q+\mathbb R\mathbf i}(\mathcal S),\\
A_{22}&=I_{Q+\mathbb R\mathbf j}(\mathcal S),\\
A_{33}&=I_{Q+\mathbb R\mathbf k}(\mathcal S).
\end{aligned}$$

### Q33
#### Solution

Par le théorème spectral, $J_{\mathcal S,Q}$ est diagonalisable sur $\mathbb R$. Si ses trois valeurs propres sont distinctes, les espaces propres sont trois droites ; ce sont exactement les droites stables par Q21. Si une valeur propre est multiple, son espace propre a dimension au moins $2$ et contient une infinité de droites, toutes stables. Ainsi **il y a exactement trois droites stables si et seulement si les trois valeurs propres sont distinctes**.

## Partie IV — Symétries mécaniques et directions principales d’inertie

### IV.A — Définitions

L’origine est désormais $G$. On pose $s_i=\overrightarrow{GM_i}$ et $J=J_{\mathcal S,G}$. Une symétrie mécanique est une isométrie $\phi$ qui permute les $s_i$ en conservant leurs masses.

### IV.B — Mise en évidence d’une symétrie mécanique sur le système du III.B

### Q34
#### Solution

La disposition des coefficients de la matrice est ambiguë dans l’extrait. La **réflexion** annoncée, dont la première colonne donne $\Psi(\mathbf i)=\mathbf j$, a pour normale $\mathbf i-\mathbf j$ : la différence entre un vecteur et son réfléchi est normale au plan de réflexion. Il s’agit donc de la réflexion de plan $x=y$ :

$$\Psi(x,y,z)=(y,x,z).$$

Le vecteur $\overrightarrow{OG}$ est fixe puisque ses deux premières coordonnées sont égales. La réflexion échange $\overrightarrow{OM_2}$ et $\overrightarrow{OM_3}$ et fixe $\overrightarrow{OM_1}$ et $\overrightarrow{OM_4}$. En retranchant $\overrightarrow{OG}$, on obtient la même permutation des $s_i$. Comme $m_2=m_3$, **$\Psi$ est une symétrie mécanique, de permutation $(2\ 3)$**.

Si l’on prend littéralement les lignes de coefficients dans l’ordre apparent du texte, l’application cyclique $(x,y,z)\mapsto(z,x,y)$ n’est pas une réflexion et ne fixe pas $s_4=(-1,-1,3)/5$, seul vecteur portant la masse $2$. **L’affirmation serait fausse pour cette lecture.**

### IV.C — Cas général : recherche des moments principaux et des directions principales en utilisant les symétries mécaniques du système

### Q35
#### Solution

Pour tout vecteur $s$, Q10 et la conservation du produit scalaire donnent

$$\begin{aligned}
\phi(f_s(x))&=\|s\|^2\phi(x)-\langle s,x\rangle\phi(s)\\
&=f_{\phi(s)}(\phi(x)).
\end{aligned}$$

Si $\sigma$ est la permutation associée à $\phi$, Q30 donne donc

$$\begin{aligned}
\phi(J(x))&=\sum_i m_i f_{s_{\sigma(i)}}(\phi(x))\\
&=\sum_i m_{\sigma(i)}f_{s_{\sigma(i)}}(\phi(x))\\
&=J(\phi(x)).
\end{aligned}$$

La dernière égalité est une réindexation de la somme. Ainsi **$\phi\circ J=J\circ\phi$**.

### Q36
#### Solution

Appliquons Q26 à $f_1=\phi$ et $f_2=J$, qui commutent par Q35. **Tout sous-espace propre de $\phi$ est stable par $J$.**

### Q37
#### Solution

La réflexion associée au plan de symétrie $P$ a pour espaces propres $P$ et $P^\perp$. Tous deux sont stables par $J$ d’après Q36. En particulier, $P^\perp$ est une droite stable, donc une droite propre par Q21. Ainsi **$P$ est stable et $P^\perp$ est une droite principale d’inertie**.

### Q38
#### Solution

Choisissons des normales unitaires $n_1,n_2$ à $P_1,P_2$. Elles sont orthogonales car les plans sont perpendiculaires. Leurs droites sont principales par Q37. Le vecteur unitaire $n_1\wedge n_2$ dirige $P_1\cap P_2$ ; cette intersection de deux plans stables distincts est une droite propre par Q22. Un repère convenable est donc le repère orthonormé direct

$$\boxed{(G,n_1,n_2,n_1\wedge n_2)}$$

### Q39
#### Solution

Les normales $n_1,n_2$ des deux plans distincts sont indépendantes ; elles ne sont pas orthogonales puisque les plans ne sont pas perpendiculaires. Par Q37, elles sont propres pour $J$, de valeurs propres $\lambda_1,\lambda_2$. La symétrie de $J$ donne

$$(\lambda_1-\lambda_2)\langle n_1,n_2\rangle=0.$$

Ainsi $\lambda_1=\lambda_2$. L’espace propre correspondant contient les deux normales indépendantes : **au moins deux des trois moments principaux sont égaux**.

## Partie V — Recherche du maximum d’énergie cinétique d’un solide en rotation autour d’un axe fixe

### Q40
#### Solution

Notons $s_i(t)=R_{\omega t}s_i$. L’identité admise sur les colonnes s’écrit $R'_{\omega t}=\omega G_nR_{\omega t}$, la dérivée étant prise par rapport à $t$. On a donc $s_i'(t)=\omega n\wedge s_i(t)$. Par définition de l’énergie,

$$\boxed{E_{\mathcal R_G}=\frac{\omega^2}{2}\sum_i m_i\|n\wedge s_i(t)\|^2}$$

Puisque $n$ est unitaire, chaque norme au carré est le carré de la distance de $M_i(t)$ à l’axe $\mathcal D$. Cette distance est conservée par la rotation autour de $\mathcal D$. La somme pondérée est donc $I_{\mathcal D}(\mathcal S)$, calculé sur le système initial. Q31 donne

$$\boxed{E_{\mathcal R_G}=\frac{\omega^2}{2}\langle J(n),n\rangle}$$

### Q41
#### Solution

Soit $\lambda_i$ la valeur propre associée à $e_i$. Puisque $e_i$ est unitaire, Q31 donne $\lambda_i=I_{\Delta_i}(\mathcal S)$. En développant $\langle J(n),n\rangle$ dans la base orthonormée de vecteurs propres, tous les termes croisés sont nuls. Ainsi,

$$\boxed{E_{\mathcal R_G}=\frac{\omega^2}{2}\left(\alpha^2 I_{\Delta_1}(\mathcal S)+\beta^2 I_{\Delta_2}(\mathcal S)+\gamma^2 I_{\Delta_3}(\mathcal S)\right)}$$

### Q42
#### Solution

Posons $\lambda_*=\max_i I_{\Delta_i}(\mathcal S)$. Comme $n$ est unitaire, $\alpha^2+\beta^2+\gamma^2=1$ : la combinaison de Q41 est majorée par $\lambda_*$. D’où

$$\boxed{E_{\max}=\frac12\omega^2\lambda_*}$$

Pour $\omega\ne0$, l’égalité exige et il suffit que toute composante associée à une valeur propre strictement inférieure à $\lambda_*$ soit nulle. **Les axes maximisants sont les droites passant par $G$ et dirigées par un vecteur unitaire de $E_{\lambda_*}(J)$.** Il y a un seul axe si $\lambda_*$ est simple, toutes les directions d’un plan si elle est double, toutes les directions si elle est triple. Pour **$\omega=0$**, toute direction convient et l’énergie est nulle.

## Bilan

L’opérateur d’inertie est une somme pondérée d’opérateurs réels symétriques positifs au sens large. Sa forme quadratique sur un vecteur unitaire donne le moment d’inertie autour de l’axe correspondant. Au centre d’inertie, les réflexions mécaniques fournissent des directions principales, et le plus grand moment principal détermine l’énergie maximale à vitesse angulaire fixée.
