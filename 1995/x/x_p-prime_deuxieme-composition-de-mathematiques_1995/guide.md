# X P prime — Deuxième composition de mathématiques 1995 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème en neuf questions relie le spectre d’une matrice réelle $M$ au comportement des solutions de $X'=MX$ quand $t$ tend vers $+\infty$. La quantité que l’on suit le long d’une solution est une forme quadratique. Sa dérivée fait intervenir l’endomorphisme $\widehat M$ étudié dans les deux premières parties.

- La partie I (Q1 et Q2) construit une base de l’espace des matrices symétriques complexes à partir d’une base orthonormée de $\mathbb C^N$.
- La partie II (Q3 à Q5) fait apparaître les sommes de valeurs propres, puis établit le spectre de $\widehat M$ en dimension deux par un calcul de déterminant.
- La partie III (Q6 à Q9) caractérise les matrices dont les valeurs propres sont toutes de partie réelle strictement négative. Elle mobilise la dérivation, la compacité de la sphère unité et les solutions d’un système différentiel linéaire.

Q1, Q2a, Q4 et Q6 sont des points d’entrée rapides. Si le déterminant de Q5b prend du temps, Q6 et Q8 restent abordables. Les passages délicats sont le signe strict en Q7a et le retour au spectre complexe en Q8c.

On note $A^{\mathsf T}$ la transposée et $\overline A$ la conjugaison coefficient par coefficient. Comme dans l’énoncé, $E$ désigne l’espace des matrices symétriques complexes et $E_0$ celui des matrices symétriques réelles.

## Partie I

**Rappel de cours.** Le produit scalaire hermitien de l’énoncé est donné par $(x\mid y)=\overline x^{\mathsf T}y$. Dans une base orthonormée, $(v_k\mid v_j)$ vaut $1$ si $j=k$ et $0$ sinon. Une matrice symétrique vérifie $A^{\mathsf T}=A$.

### Q1

> [!INDICATION]
> Repérez les positions que la symétrie laisse libres sur la diagonale et d’un seul côté de celle-ci.

#### Solution

Pour $i<j$, choisir le coefficient $a_{ij}$ impose $a_{ji}=a_{ij}$. Chaque coefficient diagonal est libre. Le nombre de couples strictement au-dessus de la diagonale vaut

$$\sum_{j=1}^N(j-1)=\frac{N(N-1)}2$$

L’extraction de ces coefficients et des $N$ coefficients diagonaux identifie $E$ à un espace de coordonnées complexes. On obtient

$$\boxed{\dim_{\mathbb C}E=\frac{N(N+1)}2}$$

### Q2

> [!INDICATION]
> En a), commencez par contracter le vecteur ligne de chaque produit de rang un avec le vecteur demandé. Reconnaissez un produit scalaire de la base orthonormée.

> [!INDICATION]
> En b), appliquez une combinaison linéaire nulle aux vecteurs conjugués de la base. Pour isoler le coefficient d’un couple $(i,j)$, demandez-vous quelle coordonnée lire dans l’image de $\overline{v_j}$.

> [!INDICATION]
> En c), développez les quatre produits de matrices de rang un et utilisez l’expression de la trace d’une matrice $uw^{\mathsf T}$.

#### Solution

**a)** La matrice du sujet est

$$B_{ij}=v_iv_j^{\mathsf T}+v_jv_i^{\mathsf T}$$

Dans le premier terme, la matrice ligne $v_j^{\mathsf T}$ appliquée à $\overline{v_k}$ donne le scalaire

$$v_j^{\mathsf T}\overline{v_k}=(v_k\mid v_j)$$

Ce scalaire vaut $\delta_{jk}$. Le second terme s’obtient en échangeant $i$ et $j$. Il vient

$$\boxed{B_{ij}\overline{v_k}=\delta_{jk}v_i+\delta_{ik}v_j}$$

**b)** La transposition échange les deux termes de $B_{ij}$, donc chaque $B_{ij}$ appartient à $E$. Supposons

$$\sum_{i\le j}c_{ij}B_{ij}=0$$

Pour chaque $k$, on applique cette égalité à $\overline{v_k}$. Par a), seuls les couples contenant $k$ contribuent. On obtient

$$\sum_{i<k}c_{ik}v_i+2c_{kk}v_k+\sum_{j>k}c_{kj}v_j=0$$

Les $v_i$ forment une base de $\mathbb C^N$, donc tous les coefficients de cette combinaison sont nuls. En laissant varier $k$, on obtient la nullité de tous les $c_{ij}$. La famille est libre et son cardinal est celui calculé à la Q1. **Les $B_{ij}$ forment une base de $E$.**

**c)** Pour des vecteurs colonnes $u,w$, la somme des coefficients diagonaux de $uw^{\mathsf T}$ est $w^{\mathsf T}u$. Par exemple, le premier des quatre produits de $\overline{B_{ij}}B_{kl}$ est

$$\overline{v_i}\,\overline{v_j}^{\mathsf T}v_kv_l^{\mathsf T}=\delta_{jk}\overline{v_i}v_l^{\mathsf T}$$

Sa trace vaut donc $\delta_{jk}\delta_{il}$. Les autres produits s’obtiennent en échangeant $i$ et $j$, ou $k$ et $l$, ou les deux. Les quatre contributions se regroupent deux par deux.

$$\boxed{\operatorname{tr}(\overline{B_{ij}}B_{kl})=2(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})}$$

Le second produit de symboles de Kronecker vaut $1$ si les couples sont inversés, ce qui impose ici que les quatre indices coïncident. La trace vaut donc $4$ dans ce cas, $2$ pour deux couples égaux hors diagonale et $0$ sinon.

> [!PIEGE]
> Les $B_{ij}$ sont définies par des transposées ordinaires. Les barres apparaissent sur le vecteur en a) et sur le premier facteur matriciel en c). Dans le calcul diagonal, conservez les deux termes de la définition.

## Partie II

**Rappels de cours.** Pour obtenir la matrice d’un endomorphisme dans une base, on place les coordonnées des images des vecteurs de base en colonnes. Le polynôme caractéristique de $M^{\mathsf T}$ est celui de $M$, car la transposition conserve le déterminant. Le polynôme caractéristique donne les valeurs propres avec leur multiplicité algébrique, même pour une matrice non diagonalisable.

### Q3

> [!INDICATION]
> Cherchez une matrice de rang au plus deux en reprenant la construction symétrique de Q2. Quel endomorphisme agit à gauche dans $M^{\mathsf T}B+BM$ ?

> [!INDICATION]
> Vérifiez la non-nullité de votre matrice en examinant la ligne d’un coefficient non nul du premier vecteur, en commençant par l’entrée diagonale.

#### Solution

La formule $\widehat M(B)=M^{\mathsf T}B+BM$ est linéaire en $B$. Lorsque $B^{\mathsf T}=B$, la transposition échange les deux termes et leur somme est symétrique.

Les valeurs $\lambda$ et $\lambda'$ appartiennent au spectre de $M^{\mathsf T}$. Soient $x$ et $y$ des vecteurs propres associés, pris dans cet ordre. Transposons leurs équations.

$$x^{\mathsf T}M=\lambda x^{\mathsf T}$$

$$y^{\mathsf T}M=\lambda' y^{\mathsf T}$$

Appliquons l’expression $A\mapsto M^{\mathsf T}A+AM$, définie sur toutes les matrices, d’abord au produit $xy^{\mathsf T}$.

$$M^{\mathsf T}xy^{\mathsf T}+xy^{\mathsf T}M=(\lambda+\lambda')xy^{\mathsf T}$$

Le produit $yx^{\mathsf T}$ donne le même facteur $\lambda+\lambda'$. En sommant, on obtient une matrice symétrique $D=xy^{\mathsf T}+yx^{\mathsf T}$ telle que

$$\widehat M(D)=(\lambda+\lambda')D$$

Pour prouver que $D\ne 0$, prenons un indice $r$ tel que $x_r\ne 0$. Si $D=0$, son entrée diagonale $(r,r)$ impose $y_r=0$.

Les coefficients de la ligne $r$ sont alors les $x_ry_s$, dont la nullité contredit $y\ne 0$. Ainsi, **$\lambda+\lambda'$ est valeur propre de $\widehat M$**, y compris lorsque $\lambda=\lambda'$.

> [!METHODE]
> Dans un opérateur matriciel défini par des multiplications à gauche et à droite, un produit colonne-ligne permet de choisir séparément un vecteur propre pour chaque action.

### Q4

> [!INDICATION]
> Écrivez les produits des colonnes de la base canonique par leurs transposées. Dans quels emplacements se trouvent leurs coefficients non nuls ?

#### Solution

Le produit $e_ie_j^{\mathsf T}$ a un seul coefficient non nul, égal à $1$, en position $(i,j)$. Pour $i=j$, ce coefficient est pris deux fois dans $B_{ii}$. Pour $(i,j)=(1,2)$, on additionne les deux positions hors diagonale. Ainsi,

$$\boxed{B_{11}=\begin{pmatrix}2&0\\0&0\end{pmatrix}}$$

$$\boxed{B_{12}=\begin{pmatrix}0&1\\1&0\end{pmatrix}}$$

$$\boxed{B_{22}=\begin{pmatrix}0&0\\0&2\end{pmatrix}}$$

### Q5

> [!INDICATION]
> En a), calculez l’image d’une matrice symétrique écrite avec ses coordonnées dans la base demandée. Pour retrouver les coordonnées des images, tenez compte de la normalisation des deux vecteurs diagonaux.

> [!INDICATION]
> En b), développez le polynôme caractéristique suivant la première ligne. Regroupez les termes en $bc$ et comparez avec le polynôme caractéristique de $M$ évalué en $T/2$.

#### Solution

**a)** Posons $\mathcal B=(B_{11},B_{12},B_{22})$. Avec

$$M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$$

une matrice de coordonnées $(u,v,w)$ dans $\mathcal B$ s’écrit

$$B=\begin{pmatrix}2u&v\\v&2w\end{pmatrix}$$

Le calcul de $M^{\mathsf T}B+BM$ donne

$$\widehat M(B)=\begin{pmatrix}4au+2cv&2bu+(a+d)v+2cw\\2bu+(a+d)v+2cw&2bv+4dw\end{pmatrix}$$

On divise par deux les coefficients diagonaux pour revenir aux coordonnées dans $\mathcal B$. Les coordonnées dans cet ordre sont $2au+cv$, $2bu+(a+d)v+2cw$ et $bv+2dw$. On obtient

$$\boxed{\operatorname{Mat}_{\mathcal B}(\widehat M)=\begin{pmatrix}2a&c&0\\2b&a+d&2c\\0&b&2d\end{pmatrix}}$$

**b)** Développons $\det(TI_3-\operatorname{Mat}_{\mathcal B}(\widehat M))$ suivant la première ligne.

$$\chi_{\widehat M}(T)=(T-2a)(T-a-d)(T-2d)-2bc(T-2a)-2bc(T-2d)$$

Les deux termes en $bc$ se regroupent et donnent le facteur commun $T-a-d$.

$$\chi_{\widehat M}(T)=(T-a-d)\bigl((T-2a)(T-2d)-4bc\bigr)$$

Or le polynôme caractéristique de $M$ est

$$\chi_M(s)=(s-a)(s-d)-bc$$

Le second facteur du polynôme de $\widehat M$ vaut donc $4\chi_M(T/2)$. On utilise la factorisation de $\chi_M$ par ses deux racines $\lambda_1,\lambda_2$ comptées avec multiplicité et l’égalité de leur somme avec la trace $a+d$. Il vient

$$\boxed{\chi_{\widehat M}(T)=(T-2\lambda_1)(T-\lambda_1-\lambda_2)(T-2\lambda_2)}$$

Ainsi, **le spectre de $\widehat M$ est constitué des sommes $\lambda_i+\lambda_j$ pour $1\le i\le j\le 2$**. Si les deux valeurs propres de $M$ coïncident, leur double est l’unique valeur propre de $\widehat M$ et sa multiplicité algébrique vaut trois. Pour $N>2$, l’énoncé admet la généralisation du résultat spectral.

> [!PIEGE]
> Lorsque $\lambda_1=\lambda_2$, la Q3 garantit la présence de la valeur propre $2\lambda_1$. Une seule valeur distincte est alors garantie par cet argument, et le calcul du polynôme caractéristique établit l’exhaustivité.

## Partie III

**Rappels de cours.** Une forme quadratique réelle vérifie $Q_B(rx)=r^2Q_B(x)$ pour tout réel $r$. La sphère unité de $\mathbb R^N$ est compacte. Une fonction continue et strictement positive sur cette sphère y atteint un minimum strictement positif.

On écrit désormais $X(t)=X(M,a,t)$ lorsqu’on a fixé la matrice réelle $M$ et le vecteur initial réel $a$. La forme bilinéaire de l’énoncé est $\Phi_B(x,y)=x^{\mathsf T}By$, et la forme quadratique associée est $Q_B(x)=x^{\mathsf T}Bx$.

### Q6

> [!INDICATION]
> Écrivez la forme quadratique en produit de matrices. Quels facteurs dépendent de $t$ ? Remplacez ensuite chaque occurrence de $X'$ par le membre de droite du système différentiel.

#### Solution

On dérive $X(t)^{\mathsf T}BX(t)$ par la règle du produit en tenant compte du fait que $B$ est constante. La transposition commute avec la dérivation.

$$\frac{\mathrm d}{\mathrm dt}Q_B(X(t))=X'(t)^{\mathsf T}BX(t)+X(t)^{\mathsf T}BX'(t)$$

La relation $X'=MX$ donne $(X')^{\mathsf T}=X^{\mathsf T}M^{\mathsf T}$. En regroupant les deux contributions,

$$\frac{\mathrm d}{\mathrm dt}Q_B(X(t))=X(t)^{\mathsf T}(M^{\mathsf T}B+BM)X(t)$$

La matrice qui apparaît entre les deux facteurs est $\widehat M(B)$. Elle est symétrique réelle puisque $B$ l’est et que $M$ est réelle. Ainsi,

$$\boxed{\frac{\mathrm d}{\mathrm dt}Q_B(X(M,a,t))=Q_{\widehat M(B)}(X(M,a,t))}$$

### Q7

> [!INDICATION]
> En a), déduisez de Q6 le sens de variation de $Q_B(X(t))$. Comparez sa valeur au temps initial avec sa limite à l’infini, en examinant aussi le signe de sa dérivée en $0$.

> [!INDICATION]
> En b), la partie II renseigne sur l’inversibilité de $\widehat M$. Expliquez ce que vous pouvez en déduire en vous restreignant aux matrices symétriques réelles.

#### Solution

**a)** Fixons $a\ne 0$ et posons $f(t)=Q_B(X(M,a,t))$. Si $\widehat M(B)$ est définie négative, Q6 donne $f'(t)\le 0$ à tout instant. Comme $X(0)=a$, on a

$$f'(0)=Q_{\widehat M(B)}(a)$$

Cette dérivée est strictement négative. Sous l’hypothèse spectrale de Q7, l’énoncé admet que la trajectoire tend vers zéro. Par continuité de $Q_B$, la fonction décroissante $f$ a donc pour limite zéro et vérifie $f(t)\ge 0$ à tout instant positif.

La dérivée à l’origine assure l’existence d’un $t>0$ pour lequel $f(t)<f(0)$. On obtient $f(0)>0$, c’est-à-dire $Q_B(a)>0$. Comme $a\ne 0$ est arbitraire, **$B$ est définie positive**.

**b)** Pour $N\ge 2$, Q5b et sa généralisation admise donnent le spectre de $\widehat M$ sous la forme de sommes de valeurs propres de $M$. Chaque somme a une partie réelle strictement négative, donc zéro est exclu du spectre.

Pour $N=1$, $\widehat M$ multiplie par le double de l’unique coefficient de $M$, non nul d’après l’hypothèse. L’endomorphisme est donc injectif sur $E$ pour tout $N\ge 1$.

Si $B\in E_0$, sa symétrie et la réalité de $M$ assurent que $\widehat M(B)\in E_0$. La restriction est donc un endomorphisme réel injectif, puis bijectif par dimension finie. Il existe un unique $B$ dans $E_0$ tel que

$$\boxed{\widehat M(B)=-I_N}$$

Pour cette matrice, $Q_{\widehat M(B)}(x)=-\|x\|^2$ pour tout vecteur réel $x$. Q7a donne alors le signe demandé. **$B$ est définie positive.**

### Q8

> [!INDICATION]
> En a), comparez les deux formes sur la sphère unité. Quelle fonction continue faut-il borner inférieurement pour que le même $k$ convienne dans toutes les directions ?

> [!INDICATION]
> En b), cherchez un facteur multiplicatif exponentiel qui élimine le terme d’ordre zéro dans l’inégalité différentielle. Reliez ensuite la forme quadratique à la norme.

> [!INDICATION]
> En c), partez d’un vecteur propre complexe et construisez la solution exponentielle qui lui correspond. Utilisez ses composantes réelle et imaginaire pour appliquer b).

#### Solution

**a)** Notons $S=\{x\in\mathbb R^N\mid\|x\|=1\}$. Sur $S$, le dénominateur $Q_B(x)$ et le numérateur $-Q_{\widehat M(B)}(x)$ sont strictement positifs. Le quotient est continu sur la sphère compacte. Il y atteint donc un minimum

$$k=\min_{x\in S}\frac{-Q_{\widehat M(B)}(x)}{Q_B(x)}$$

Ce minimum est strictement positif puisqu’il est atteint. Pour $x\ne 0$, on applique la définition de $k$ au vecteur $x/\|x\|$. On multiplie ensuite par $\|x\|^2$. Les deux formes sont nulles en zéro, ce qui donne pour tout $x$ réel

$$\boxed{kQ_B(x)\le -Q_{\widehat M(B)}(x)}$$

**b)** Posons $f(t)=Q_B(X(M,a,t))$. On applique Q8a en $X(M,a,t)$ puis on utilise Q6.

$$f'(t)+kf(t)\le 0$$

Par la règle du produit,

$$\frac{\mathrm d}{\mathrm dt}\bigl(e^{kt}f(t)\bigr)=e^{kt}\bigl(f'(t)+kf(t)\bigr)$$

Le membre de droite est négatif ou nul. Entre $0$ et $t\ge 0$, la quantité $e^{kt}f(t)$ ne peut donc pas augmenter, d’où

$$f(t)\le e^{-kt}Q_B(a)$$

Le minimum $m$ de $Q_B$ sur $S$ est strictement positif. Par homogénéité, la borne $m\|x\|^2\le Q_B(x)$ vaut pour tout vecteur réel. D’où

$$\|X(M,a,t)\|^2\le \frac{Q_B(a)}m e^{-kt}$$

Puisque $k>0$, la majoration donne **$\displaystyle\lim_{t\to+\infty}X(M,a,t)=0$** pour tout $a\in\mathbb R^N$.

**c)** Soit $\lambda$ une valeur propre de $M$ dans $\mathbb C$, avec un vecteur propre associé $z\ne 0$. Posons

$$Z(t)=e^{\lambda t}z$$

On a $Z'=MZ$ puisque $Mz=\lambda z$. Les coefficients de $M$ étant réels, prendre la partie réelle ou la partie imaginaire commute avec la multiplication par $M$. Par unicité des solutions réelles,

$$\operatorname{Re}Z(t)=X(M,\operatorname{Re}z,t)$$

$$\operatorname{Im}Z(t)=X(M,\operatorname{Im}z,t)$$

D’après b), chacune de ces deux trajectoires tend vers $0$, donc $Z(t)$ tend vers $0$ dans $\mathbb C^N$. Or sa norme hermitienne vérifie

$$\|Z(t)\|=e^{t\operatorname{Re}\lambda}\|z\|$$

Comme $\|z\|>0$, on doit avoir **$\operatorname{Re}\lambda<0$**. Ce raisonnement s’applique séparément à chaque valeur propre.

> [!PIEGE]
> La convergence de la forme quadratique entraîne celle du vecteur grâce à la borne uniforme $m\|x\|^2\le Q_B(x)$. En c), il faut traiter aussi les valeurs propres non réelles. Les deux trajectoires réelles issues des composantes du vecteur propre permettent d’utiliser exactement le résultat de b).

### Q9

> [!INDICATION]
> Quel choix de matrice définie positive simplifie les deux produits dans $\widehat M(B)$ ? Prenez $M$ triangulaire pour maîtriser son spectre, puis faites varier un coefficient hors diagonale. Testez la forme obtenue sur un vecteur aux deux composantes égales.

#### Solution

Fixons $B=I_2$ et choisissons $M$ triangulaire supérieure de diagonale $(-1,-1)$.

Si son coefficient supérieur vaut $c$, la forme associée à $M^{\mathsf T}+M$ vaut $2c-4$ en $u=(1,1)^{\mathsf T}$. Le choix $c=3$ donne

$$M=\begin{pmatrix}-1&3\\0&-1\end{pmatrix}$$

$$B=I_2$$

La seule valeur propre de $M$ est $-1$, de multiplicité algébrique deux. La matrice $B$ est définie positive et

$$\widehat M(B)=\begin{pmatrix}-2&3\\3&-2\end{pmatrix}$$

En évaluant la forme en $u$, on trouve

$$Q_{\widehat M(B)}(u)=2$$

Cette valeur positive montre que **$\widehat M(B)$ n’est pas définie négative**, comme demandé.

## Bilan

Le problème établit l’équivalence entre la stricte négativité des parties réelles des valeurs propres de $M$ et l’existence d’une matrice symétrique réelle $B$ définie positive pour laquelle $M^{\mathsf T}B+BM$ est définie négative. La Q7 construit un choix de $B$ à partir d’une équation linéaire. La Q8 transforme l’inégalité sur les formes en une estimation exponentielle uniforme pour les trajectoires. La Q9 distingue ce critère d’existence du test portant sur une matrice $B$ particulière.

- Pour refaire Q2 et Q3, révisez les produits colonne-ligne, la trace d’un produit de rang un et l’effet de la transposition sur une équation propre.
- Pour transposer Q7b à un autre espace réel de matrices, vérifiez qu’il est stable par l’endomorphisme avant d’utiliser l’injectivité et la dimension finie.
- Pour retrouver l’estimation de Q8b, ramenez la comparaison entre la forme quadratique et la norme à la sphère unité, puis utilisez le facteur intégrant exponentiel.
