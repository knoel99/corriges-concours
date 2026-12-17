# X M prime — Deuxième composition de mathématiques 1994 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures et comporte quinze questions. Elle articule algèbre linéaire et analyse autour d'une même idée. La structure des colonnes impose de fortes contraintes au rang.

- La partie I étudie des matrices complexes finies. Elle mobilise les mineurs, la proportionnalité des colonnes et les matrices de décalage.
- La partie II conserve la disposition de Hankel avec des suites de carré sommable. Elle relie la norme d'une application à une forme bilinéaire, puis le rang fini aux séries entières rationnelles.
- La partie III passe à des suites indexées par tous les entiers. Elle utilise la multiplication de polynômes trigonométriques par une fonction périodique et la compacité en dimension finie.
- La partie IV reprend cet opérateur bilatéral et isole deux blocs de Hankel grâce à un commutateur.

Commencez par les calculs d'indices, en particulier les Q1, Q3 et Q9, et gardez visibles les formules de colonne qui en résultent. Les Q4–Q5 et Q12 demandent davantage de rédaction. Si vous bloquez sur un argument d'analyse, avancez vers les Q13–Q14, qui se traitent avec la seule description des colonnes de la partie III. Réservez du temps pour réindexer les blocs de la Q15 et décrire la droite image dans chacun des deux cas.

## Partie I

**Rappel de cours.** Une matrice de rang un a une colonne non nulle et toutes les autres lui sont proportionnelles. En particulier, chacun de ses mineurs d'ordre deux est nul. Pour cette partie, gardez à l'esprit que les lignes et colonnes sont numérotées à partir de $1$, tandis que la suite commence à $u_0$.

### Q1

> [!INDICATION]
> Pour remplir une colonne de la matrice, partez de l'image du vecteur de base correspondant. Vérifiez séparément les indices du premier et du dernier coefficient.

#### Solution

Le coefficient de $e_i$ dans $H_u(e_j)$ vaut $u_{i+j-2}$. Par conséquent,

$$\boxed{A_u=(u_{i+j-2})_{i,j\in\{1,\ldots,k\}}}$$

> [!METHODE]
> Dans une matrice de Hankel, les coefficients sont constants quand la somme des indices de ligne et de colonne est fixée. Dessiner les trois premières colonnes au brouillon permet de distinguer cette disposition de celle de la partie III, où c'est la différence des indices qui intervient.

### Q2

> [!INDICATION]
> Choisissez le premier terme non nul de la suite. S'il est intérieur, cherchez un mineur formé de deux lignes et deux colonnes consécutives avec ce terme dans ses deux coins opposés.

> [!INDICATION]
> Lorsque $u_0$ est non nul, utilisez-le comme pivot et comparez les colonnes à la première. Pour le noyau, factorisez l'image d'un vecteur par cette colonne. Pensez à évaluer directement le polynôme si le quotient de somme géométrique a un dénominateur nul.

#### Solution

**a)** Pour $k=1$, le rang vaut un exactement lorsque $u_0\ne0$. Supposons maintenant $k\ge2$ et $A_u$ de rang un.

Soit $m$ le premier indice tel que $u_m\ne0$. Si $1\le m\le 2k-3$, on peut choisir $i,j\in\{1,\ldots,k-1\}$ tels que

$$i+j-2=m-1$$

Le mineur formé des lignes $i,i+1$ et des colonnes $j,j+1$ vaut

$$\det\begin{pmatrix}u_{m-1}&u_m\\u_m&u_{m+1}\end{pmatrix}=-u_m^2$$

Il est non nul, ce qui exclut ces valeurs de $m$. Si $m=2k-2$, seule l'entrée en bas à droite de $A_u$ est non nulle. Cette configuration donne bien le rang un.

Si $m=0$, la première colonne est non nulle et chaque colonne lui est proportionnelle. La première ligne donne, pour $0\le i,j\le k-1$,

$$u_{i+j}=\frac{u_i u_j}{u_0}$$

Posons $r=u_1/u_0$. En prenant $i=1$, on obtient d'abord $u_j=u_0r^j$ jusqu'à l'indice $k-1$. Tout indice jusqu'à $2k-2$ est la somme de deux indices au plus égaux à $k-1$. La formule s'étend donc à la suite entière.

Réciproquement, pour $a\ne0$ et $u_n=ar^n$, la colonne d'indice $j$ est égale à la première multipliée par $r^{j-1}$. La première colonne étant non nulle, le rang vaut un.

**Pour $k\ge2$, les suites cherchées sont les suites géométriques de premier terme non nul et celles dont seul le dernier terme est non nul.**

**b)** Dans le cas géométrique, le noyau est l'hyperplan défini par

$$\sum_{j=1}^{k}r^{j-1}x_j=0$$

Avec la convention $r^0=1$, la somme demandée est

$$\boxed{\sum_{n=0}^{2k-2}u_nz^n=a\,\frac{1-(rz)^{2k-1}}{1-rz}}$$

Cette formule vaut si $rz\ne1$. Pour $rz=1$, la somme vaut $(2k-1)a$.

Si seul le dernier terme est non nul, le noyau est défini par $x_k=0$ et la somme vaut $u_{2k-2}z^{2k-2}$. Pour $k=1$, le noyau est $\{0\}$ et la somme vaut $u_0$.

> [!PIEGE]
> L'angle inférieur droit est un vrai cas de rang un. Au dernier indice, il manque une ligne ou une colonne pour former le mineur contigu. Dans la partie II, chaque colonne est infinie et l'argument change.

### Q3

> [!INDICATION]
> Calculez les quatre produits sur un vecteur de base. La multiplication à droite déplace la colonne que l'on prend, tandis que la multiplication à gauche déplace les composantes au sein de cette colonne.

> [!INDICATION]
> Pour chaque stabilité, cherchez l'identité qui permet de déplacer $S^*$ d'un côté à l'autre de $H_u$. Demandez-vous de quel côté il doit se trouver pour obtenir une image ou une annulation.

#### Solution

**a)** Pour $k=1$, les deux différences sont nulles. Pour $k\ge2$, posons $v=(u_k,\ldots,u_{2k-2},0)^{\mathsf T}$ et $w=(0,u_0,\ldots,u_{k-2})^{\mathsf T}$.

La multiplication par $B$ à droite avance l'indice de colonne d'une unité et annule la dernière colonne. Celle par $B^{\mathsf T}$ à gauche avance l'indice de ligne d'une unité et annule la dernière ligne. Les coefficients d'indice $i,j<k$ s'annulent dans la différence, car ils valent $u_{i+j-1}$ dans les deux produits. Les coefficients de bord donnent

$$\boxed{A_uB-B^{\mathsf T}A_u=e_kv^{\mathsf T}-ve_k^{\mathsf T}}$$

De même, $A_uB^{\mathsf T}$ et $BA_u$ reculent respectivement les indices de colonne et de ligne. Hors de la première ligne et de la première colonne, leurs coefficients valent tous $u_{i+j-3}$. On obtient

$$\boxed{A_uB^{\mathsf T}-BA_u=e_1w^{\mathsf T}-we_1^{\mathsf T}}$$

**b)** L'annulation des $u_n$ pour $k\le n\le 2k-2$ entraîne $B^{\mathsf T}A_u=A_uB$. Pour tout $x\in E$, on a l'identité suivante, qui donne la stabilité de l'image.

$$S^*(H_ux)=H_u(Sx)$$

L'annulation des $u_n$ pour $0\le n\le k-2$ entraîne $A_uB^{\mathsf T}=BA_u$. Si $x$ est dans le noyau de $H_u$, alors $S(H_ux)$ est nul. L'identité suivante donne la stabilité du noyau.

$$H_u(S^*x)=S(H_ux)$$

> [!METHODE]
> Pour prouver la stabilité d'une image, partez d'un vecteur écrit $H_u x$. Pour prouver la stabilité d'un noyau, partez de $H_u x=0$. Ces deux points de départ déterminent laquelle des deux identités de la question est pertinente.

## Partie II

**Rappels de cours.** Dans l'espace des suites, Cauchy–Schwarz contrôle un produit coordonnée par coordonnée en fonction des normes de carré sommable. La polarisation d'une forme bilinéaire symétrique se déduit en développant ses valeurs sur $x+y$ et $x-y$. Pour les séries entières, l'unicité des coefficients permet de traduire un produit par un polynôme en une récurrence.

Le domaine $E'$ est l'espace des suites à support fini. Pour connaître une application linéaire sur $E'$, il suffit de connaître ses colonnes, même lorsqu'il y en a une infinité.

On note $h_j=H_u(e_j)$ pour $j\ge0$. Sa coordonnée d'indice $p$ vaut $u_{p+j}$. Chaque colonne est de carré sommable, car elle est obtenue en retirant des termes au début de $u$.

L'image d'un vecteur de $E'$ est la combinaison finie des colonnes pondérées par ses coordonnées.

### Q4

> [!INDICATION]
> Pour passer de la norme de $H_uy$ à une borne sur la forme, fixez $y$ et cherchez le vecteur qui réalise l'égalité dans Cauchy–Schwarz. Servez-vous de la densité pour revenir à $B'$.

> [!INDICATION]
> Développez la différence entre les valeurs de la forme quadratique en $x+y$ et en $x-y$. Appliquez ensuite l'identité du parallélogramme.

#### Solution

La forme $\Phi_u(x,y)=\sum_{p\ge0}x_p(H_uy)_p$ est bilinéaire symétrique, car chaque coefficient $u_{p+j}$ est invariant par échange de ses deux indices. Notons $Q_u$ sa forme quadratique.

Les suprema de $|Q_u(x)|$ et de $\|H_ux\|$ sont pris sur $B'$. Celui de $|\Phi_u(x,y)|$ porte sur le produit $B'\times B'$.

La restriction à la diagonale donne $A_1(u)\le A_2(u)$. Par Cauchy–Schwarz, $A_2(u)\le A_3(u)$.

Fixons $y\in B'$ et posons $h=H_uy$. La forme linéaire $x\mapsto\sum_{p\ge0}x_ph_p$ est continue sur $E$.

Si $h$ est non nul, elle prend la valeur $\|h\|$ en $\overline h/\|h\|$ et Cauchy–Schwarz majore son module par cette valeur sur la boule unité.

Par densité de $B'$ dans $B$, le supremum de son module sur $B'$ vaut donc $\|h\|$. C'est aussi le cas lorsque $h$ est nul.

En prenant le supremum sur $y$, on obtient $A_2(u)=A_3(u)$.

Si $A_1(u)$ est fini, l'homogénéité fournit $|Q_u(v)|\le A_1(u)\|v\|^2$ pour tout $v\in E'$. La polarisation donne

$$4\Phi_u(x,y)=Q_u(x+y)-Q_u(x-y)$$

D'après l'identité du parallélogramme,

$$|\Phi_u(x,y)|\le \frac{A_1(u)}{2}\bigl(\|x\|^2+\|y\|^2\bigr)$$

Pour $x,y\in B'$, le membre de droite est majoré par $A_1(u)$. On a donc $A_2(u)\le A_1(u)$. Si $A_1(u)=+\infty$, les trois quantités sont infinies par les inégalités initiales. **Les trois suprema sont égaux dans tous les cas.**

> [!PIEGE]
> La forme de l'énoncé est bilinéaire. Le vecteur d'égalité dans l'argument de norme fait intervenir le conjugué de $H_uy$, même si la définition de $\Phi_u$ n'en contient aucun. Le cas d'un supremum infini fait également partie de la question.

### Q5

> [!INDICATION]
> Pour la sommabilité des coefficients, projetez d'abord sur un nombre fini d'exponentielles. Écrivez le carré de la norme de l'erreur de projection.

> [!INDICATION]
> Insérez l'intégrale qui définit $u_{p+j}$ dans la forme bilinéaire. Factorisez la double somme, puis utilisez Cauchy–Schwarz sur l'intégrale.

#### Solution

L'énoncé utilise les coefficients de Fourier sans facteur de normalisation,

$$\widehat f(n)=\int_0^{2\pi}f(\theta)e^{-in\theta}\,d\theta$$

Les fonctions $e^{in\theta}/\sqrt{2\pi}$ forment une famille orthonormale pour le produit scalaire intégral. En retranchant à $f$ sa projection sur une sous-famille finie et en utilisant Pythagore, puis en passant à la limite, on obtient

$$\sum_{n\in\mathbb Z}|\widehat f(n)|^2\le 2\pi\int_0^{2\pi}|f(\theta)|^2\,d\theta$$

En particulier, $u=(\widehat f(n))_{n\ge0}$ appartient à $E$ et $H_u$ est bien définie. Pour $x\in E'$, posons $\psi_x(\theta)=\sum_{n\ge0}x_ne^{-in\theta}$. Comme les sommes sont finies,

$$\Phi_u(x,y)=\int_0^{2\pi} f(\theta)\psi_x(\theta)\psi_y(\theta)\,d\theta$$

L'orthogonalité des exponentielles donne $\int_0^{2\pi}|\psi_x(\theta)|^2\,d\theta=2\pi\|x\|^2$. Cauchy–Schwarz appliquée à l'intégrale conduit à

$$|\Phi_u(x,y)|\le 2\pi\|f\|_\infty\|x\|\|y\|$$

Par la Q4, $H_u$ est bornée sur $B'$ et

$$\boxed{A_3(u)\le 2\pi\|f\|_\infty}$$

> [!METHODE]
> Le facteur $\sqrt{2\pi}$ vient de la norme intégrale de chaque exponentielle. Pour une famille finie, le coefficient de projection sur $e^{in\theta}/\sqrt{2\pi}$ vaut $\widehat f(n)/\sqrt{2\pi}$. La somme des carrés des modules de ces coefficients est majorée par la norme intégrale au carré, d'où le facteur $2\pi$ dans la majoration de la série.

### Q6

> [!INDICATION]
> Placez $z$ sur le cercle unité. Quelle fonction périodique peut-on fabriquer à partir de la série entière, et quelle convergence permet de calculer ses coefficients ?

#### Solution

Comme le rayon de convergence est strictement supérieur à un, $\sum_{n\ge0}|u_n|$ converge. La série

$$f(\theta)=\frac{1}{2\pi}\sum_{n\ge0}u_ne^{in\theta}$$

converge uniformément et définit une fonction continue $2\pi$-périodique. L'intégration terme à terme donne $\widehat f(n)=u_n$ pour $n\ge0$. **La Q5 s'applique et $H_u$ est bornée sur $B'$.**

> [!METHODE]
> Un contrôle direct est aussi possible. Choisissez $\rho>1$ à l'intérieur du disque de convergence. La suite $(|u_n|\rho^n)$ est bornée et la série $\sum_{n\ge0}(n+1)|u_n|^2$ converge par comparaison avec une série géométrique pondérée. Cauchy–Schwarz sur chaque coordonnée de $H_u x$, puis sommation sur les coordonnées, donnent
>
> $$\|H_ux\|^2\le \|x\|^2\sum_{n\ge0}(n+1)|u_n|^2$$
>
> Le poids $n+1$ compte les couples $(p,j)$ d'entiers naturels tels que $p+j=n$.

### Q7

> [!INDICATION]
> Comparez les deux premières colonnes. La première contient toute la suite $u$. Lisez la proportionnalité coordonnée par coordonnée.

> [!INDICATION]
> Pour le bornage, écrivez $H_ux$ comme un vecteur fixe multiplié par une forme linéaire en $x$. Vérifiez aussi le cas où la deuxième colonne est nulle.

#### Solution

**a)** Si $H_u$ est de rang un, $h_0=u$ est non nul. La deuxième colonne lui est proportionnelle, de rapport $r\in\mathbb C$. On en tire, pour tout $n\ge0$,

$$u_{n+1}=ru_n$$

On en déduit $u_n=ar^n$ avec $a=u_0$. Comme la suite est non nulle et de carré sommable, on a $a\ne0$ et $|r|<1$.

Réciproquement, sous ces conditions, $u\in E$ et $h_j=r^jh_0$ pour tout $j\ge0$. La première colonne étant non nulle, **ces suites géométriques sont exactement celles qui donnent le rang un.**

**b)** Pour $x\in E'$, on a

$$H_ux=\left(\sum_{j\ge0}r^j x_j\right)u$$

Par Cauchy–Schwarz et la somme géométrique,

$$\boxed{\|H_ux\|\le \frac{|a|}{1-|r|^2}\|x\|}$$

Pour $|rz|<1$, la série entière a pour somme

$$\boxed{\sum_{n\ge0}u_nz^n=\frac{a}{1-rz}}$$

Son rayon vaut $1/|r|$ si $r\ne0$. Si $r=0$, la série est constante et son rayon vaut $+\infty$.

> [!PIEGE]
> Le critère $|r|<1$ vient de la sommabilité, même lorsque la raison est complexe. Le cas $r=0$ donne une série constante et reste un cas de rang un puisque le premier terme est non nul.

### Q8

> [!INDICATION]
> Multipliez la série génératrice par le dénominateur et comparez les coefficients aux indices où ceux du numérateur s'annulent.

> [!INDICATION]
> Repérez à partir de quel indice de colonne cette relation est vraie simultanément pour toutes les lignes.

#### Solution

Écrivons $U(z)=\sum_{n\ge0}u_nz^n$, et notons $d$ le degré de $Q$. Écrivons les coefficients du dénominateur sous la forme

$$Q(z)=\sum_{\ell=0}^{d}q_\ell z^\ell$$

Le coefficient $q_0$ est non nul. Choisissons $N\ge \max(1,d)$ tel que les coefficients de $P$ soient nuls à partir de l'indice $N$. L'identité $QU=P$ près de zéro donne, pour $n\ge N$,

$$u_n=-\frac{1}{q_0}\sum_{\ell=1}^{d}q_\ell u_{n-\ell}$$

Pour $j\ge N$, appliquons cette relation à chaque indice $n=p+j$ avec $p\ge0$. On obtient

$$h_j=-\frac{1}{q_0}\sum_{\ell=1}^{d}q_\ell h_{j-\ell}$$

Par récurrence, toutes les colonnes appartiennent à $\operatorname{Vect}(h_0,\ldots,h_{N-1})$. Si $d=0$, les colonnes d'indice $j\ge N$ sont nulles, ce que traduit la somme vide. **L'application $H_u$ est de rang fini.**

> [!PIEGE]
> La récurrence de cette question peut commencer tard si le numérateur est de degré élevé. Pour passer des coefficients aux colonnes, il faut choisir l'indice à partir duquel toutes les lignes satisfont la même relation.

### Q9

> [!INDICATION]
> Écrivez la condition en $e_j$ et suivez ce qu'elle impose à la colonne suivante. Pour la réciproque, quelle suite suffit à déterminer toutes les colonnes ?

#### Solution

Le décalage $S$ ajoute un zéro en tête de suite et $S^*$ retire la première coordonnée.

Si $T=H_u$, alors $S^*h_j=h_{j+1}$ d'après les coordonnées des colonnes. Comme $Se_j=e_{j+1}$, l'égalité $S^*T=TS$ vaut sur chaque vecteur de base, donc sur $E'$.

Réciproquement, supposons cette égalité et posons $u=T(e_0)\in E$. Par récurrence,

$$T(e_j)=(S^*)^j u$$

Cette suite a pour coordonnée d'indice $p$ le terme $u_{p+j}$. Les applications $T$ et $H_u$ coïncident donc sur chaque vecteur de base. **Ainsi $T=H_u$ sur $E'$.**

> [!METHODE]
> Sur $E'$, chaque vecteur est une combinaison linéaire finie des $e_j$. Une identité vérifiée sur ces vecteurs se propage par linéarité. La preuve fonctionne même pour un opérateur qui ne serait pas borné sur $B'$.

### Q10

> [!INDICATION]
> Dans une image de dimension finie, prenez une famille assez longue de colonnes consécutives en commençant par $h_0$. Traduisez une dépendance linéaire en polynôme de décalage.

> [!INDICATION]
> Pour convertir la relation sur $u_n,u_{n+1},\ldots$ en produit de séries, identifiez le terme qui doit multiplier la puissance constante du dénominateur.

#### Solution

Soit $r=\operatorname{rg}H_u$. Les $r+1$ premiers vecteurs $h_0,\ldots,h_r$ sont liés. Normalisons une relation non triviale pour que le dernier coefficient non nul, noté $r_d$, vaille un.

$$\sum_{j=0}^{d}r_jh_j=0$$

Posons $R(X)=\sum_{j=0}^{d}r_jX^j$. La Q9 donne $h_j=(S^*)^ju$ et la relation fournit $R(S^*)u=0$. Comme les polynômes en $S^*$ commutent avec ses puissances, $R(S^*)$ annule chaque $h_j$. Ainsi,

$$\boxed{R(S^*)H_u=0}$$

En prenant la coordonnée d'indice $n$ dans $R(S^*)u=0$, on obtient

$$\sum_{j=0}^{d}r_ju_{n+j}=0$$

Posons

$$Q(z)=\sum_{j=0}^{d}r_j z^{d-j}$$

On a $Q(0)=1$. Le coefficient de $z^{n+d}$ dans le produit $Q(z)U(z)$ est donné par la somme précédente. Il s'annule pour tout $n\ge0$.

Le produit est donc un polynôme $P$ de degré strictement inférieur à $d$, ou nul. Si $d=0$, on peut choisir l'unité pour $R$ et $Q$, et le polynôme nul pour $P$.

La série $U$ converge près de zéro puisque $u$ est bornée. **On a bien $U=P/Q$ dans un voisinage de zéro.**

> [!METHODE]
> Le passage de $R$ à $Q$ renverse l'ordre des coefficients. Le coefficient dominant de $R$ devient le coefficient constant de $Q$. La relation entre les termes $u_{n+j}$ annule ainsi tous les coefficients du produit à partir du degré $d$.

## Partie III

**Rappel de cours.** Intégrées sur une période, deux exponentielles d'indices entiers distincts sont orthogonales pour le produit scalaire intégral. En dimension finie, toute suite bornée possède une sous-suite convergente en norme. Dans un espace de suites de carré sommable, la convergence en norme entraîne celle de chaque coordonnée.

### Q11

> [!INDICATION]
> Multipliez $f$ par une seule exponentielle et suivez le déplacement de son coefficient d'indice $p$. Étendez ensuite le calcul à la somme finie qui définit $g$.

> [!INDICATION]
> Appliquez la majoration issue des projections de la Q5 à la fonction produit. Il reste à exprimer la norme intégrale de $g$ avec les coefficients de $x$.

#### Solution

Pour $x\in E'$, posons $g(\theta)=\sum_{n\in\mathbb Z}x_ne^{in\theta}$. La somme est finie. Pour tout $p\in\mathbb Z$,

$$\widehat{fg}(p)=\sum_{n\in\mathbb Z}x_n\widehat f(p-n)$$

C'est la coordonnée d'indice $p$ de $T_f(x)$. L'inégalité de Bessel obtenue en Q5, appliquée à $fg$, donne

$$\|T_f(x)\|^2\le 2\pi\int_0^{2\pi}|f(\theta)g(\theta)|^2\,d\theta$$

Comme $\int_0^{2\pi}|g(\theta)|^2\,d\theta=2\pi\|x\|^2$, on en déduit

$$\boxed{\|T_f(x)\|\le 2\pi\|f\|_\infty\|x\|}$$

**L'application $T_f$ est donc bornée sur la boule unité de $E'$.**

### Q12

> [!INDICATION]
> Comparez la norme d'une colonne translatée à celle de la colonne initiale. Puis fixez un indice de sortie et faites partir l'indice de la colonne vers $+\infty$.

> [!INDICATION]
> Utilisez la compacité dans l'image supposée de dimension finie. Pour reconstruire une fonction à partir de ses coefficients, cherchez des moyennes qui concentrent progressivement leur poids près de chaque point.

#### Solution

Écrivons $u=(\widehat f(p))_{p\in\mathbb Z}$. La coordonnée d'indice $p$ de $T_f(e_n)$ vaut $u_{p-n}$. Tous ces vecteurs ont donc la même norme $\|u\|$.

Lorsque $n$ tend vers $+\infty$, chaque coordonnée tend vers zéro, car $u$ est de carré sommable.

Si $T_f$ est de rang fini, la suite $(T_f(e_n))_{n\ge0}$ appartient à une boule compacte de son image et admet une sous-suite convergente en norme. Chaque coordonnée de la limite est nulle, puisque $|x_p|\le\|x\|$ pour tout $p$. Comme la norme de la sous-suite est constante, on en déduit $\|u\|=0$.

Pour conclure, établissons l'unicité des coefficients de Fourier d'une fonction continue $2\pi$-périodique. Pour $N\ge1$, le polynôme trigonométrique

$$K_N(t)=\frac{1}{N}\left|\sum_{j=0}^{N-1}e^{ijt}\right|^2$$

est positif au sens large et son intégrale sur $[-\pi,\pi]$ vaut $2\pi$ par orthogonalité. Pour $\delta\le |t|\le\pi$ avec $0<\delta<\pi$, la somme géométrique donne

$$K_N(t)\le \frac{1}{N\sin^2(\delta/2)}$$

Posons

$$F_N(\theta)=\frac{1}{2\pi}\int_{-\pi}^{\pi}K_N(t)f(\theta-t)\,dt$$

L'écart à $f(\theta)$ est l'intégrale normalisée de $K_N(t)(f(\theta-t)-f(\theta))$. Sur $|t|<\delta$, sa contribution est uniformément petite quand $\delta$ est petit, par continuité uniforme et parce que la masse normalisée est au plus un.

Sur le complément, sa contribution est bornée par $2\|f\|_\infty/(N\sin^2(\delta/2))$. Ainsi $F_N$ converge uniformément vers $f$.

Si tous les $\widehat f(p)$ sont nuls, le développement de $K_N$ en exponentielles donne $F_N=0$. En effet, par changement de variable et périodicité,

$$\int_{-\pi}^{\pi}e^{ijt}f(\theta-t)\,dt=e^{ij\theta}\widehat f(j)$$

À la limite, on a donc $f=0$.

Réciproquement, pour $f=0$, le rang est nul. **La fonction nulle est le seul symbole donnant un opérateur $T_f$ de rang fini.**

> [!PIEGE]
> Une suite de vecteurs peut tendre vers zéro coordonnée par coordonnée tout en gardant une norme constante. Les vecteurs $e_n$ eux-mêmes en sont un exemple. La compacité de la boule dans une image de dimension finie fournit ici la sous-suite convergente en norme.

> [!METHODE]
> Pour l'unicité de Fourier, la moyenne avec $K_N$ exploite trois propriétés. Le poids est positif, sa masse normalisée vaut un et la masse hors de tout voisinage de zéro tend vers zéro. Par continuité uniforme de $f$, remplacer $f(\theta-t)$ par $f(\theta)$ coûte peu près de zéro. La formule de somme géométrique contrôle le reste.

## Partie IV

**Rappel de cours.** Si un opérateur diagonal multiplie chaque vecteur de base par un scalaire, son commutateur avec une application linéaire multiplie chacun des coefficients de cette application par une différence de deux scalaires diagonaux. Les calculs qui suivent exploitent ce fait avec deux valeurs diagonales, de part et d'autre de la coupure entre $-1$ et $0$.

### Q13

> [!INDICATION]
> Calculez séparément le signe choisi par $D$ à l'indice d'entrée et à l'indice de sortie. Dans le commutateur, regardez quand leur différence s'annule.

#### Solution

Puisque $D=2P-\mathrm{id}_E$, on a $D(e_n)=\varepsilon_ne_n$. Le signe $\varepsilon_n$ vaut $1$ pour les indices positifs ou nuls, et $-1$ pour les indices strictement négatifs.

La coordonnée d'indice $p$ du commutateur est donc

$$\bigl(\Delta_f(e_n)\bigr)_p=(\varepsilon_p-\varepsilon_n)u_{p-n}$$

Pour $n\ge0$, il reste seulement les termes d'indice $p<0$,

$$\boxed{\Delta_f(e_n)=-2\sum_{p<0}u_{p-n}e_p}$$

Pour $n<0$, il reste seulement les termes d'indice $p\ge0$,

$$\boxed{\Delta_f(e_n)=2\sum_{p\ge0}u_{p-n}e_p}$$

### Q14

> [!INDICATION]
> Déterminez les coefficients de Fourier d'une exponentielle en intégrant. Après la translation d'indice correspondante, comptez les vecteurs de base qui franchissent la coupure.

#### Solution

Pour $g_n(\theta)=e^{in\theta}$, on a $\widehat{g_n}(p)=2\pi\delta_{p,n}$. Ainsi $T_{g_n}(e_j)=2\pi e_{j+n}$.

Par la Q13, $\Delta_{g_n}(e_j)$ est nul lorsque $j$ et $j+n$ restent du même côté de la coupure entre $-1$ et $0$.

Si $n>0$, seuls les indices $-n\le j\le-1$ donnent des images non nulles, égales à $4\pi e_{j+n}$. Elles sont libres et au nombre de $n$.

Si $n<0$, seuls les indices $0\le j\le -n-1$ donnent des images non nulles, égales à $-4\pi e_{j+n}$. Elles sont libres et au nombre de $-n$.

Pour $n=0$, le commutateur est nul. Par conséquent,

$$\boxed{\operatorname{rg}\Delta_{g_n}=|n|}$$

> [!METHODE]
> Pour compter les images indépendantes, comptez les indices d'arrivée. La translation est injective sur les indices qui franchissent la coupure. Chacun donne donc un vecteur porté par une coordonnée différente.

### Q15

> [!INDICATION]
> Décomposez les entrées et les sorties en deux demi-axes. Cherchez comment le rang total dépend des rangs des deux applications entre demi-axes.

> [!INDICATION]
> Numérotez les indices négatifs par $-j-1$ avec $j\ge0$. Une fois les indices ramenés à des entiers naturels, comparez les coefficients des deux blocs à ceux de la Q7.

#### Solution

Séparons les suites à support fini selon que leurs indices sont positifs ou nuls, ou strictement négatifs. Par la Q13, leurs images sont portées par les demi-axes opposés et s'intersectent seulement en zéro. Pour $i,j\ge0$, les deux blocs ont pour coefficients

$$\bigl(\Delta_f(e_j)\bigr)_{-i-1}=-2u_{-i-j-1}$$

$$\bigl(\Delta_f(e_{-j-1})\bigr)_i=2u_{i+j+1}$$

À un facteur non nul près, on reconnaît les opérateurs de Hankel de la partie II formés à partir de $(u_{-m-1})_{m\ge0}$ et $(u_{m+1})_{m\ge0}$. Ces deux suites sont de carré sommable par la Q5.

Le rang total vaut un exactement quand un bloc est nul et l'autre de rang un. Un bloc nul équivaut à l'annulation de sa suite de coefficients, comme le montre sa première colonne. Par la Q7, il existe donc un signe $\varepsilon\in\{-1,1\}$, un $a\ne0$ et un $r$ de module strictement inférieur à un tels que, pour $m\ge0$,

$$u_{\varepsilon(m+1)}=ar^m$$

$$u_{-\varepsilon(m+1)}=0$$

Le coefficient $u_0$ est libre. Par sommation géométrique et unicité des coefficients (Q12), **les fonctions cherchées sont exactement**

$$\boxed{f(\theta)=c+\frac{a}{2\pi}\frac{e^{i\varepsilon\theta}}{1-r e^{i\varepsilon\theta}}}$$

où $c=u_0/(2\pi)$. En effet, la série géométrique qui développe cette expression converge uniformément et donne précisément les coefficients ci-dessus par intégration terme à terme. Réciproquement, toute fonction de cette forme a un bloc nul et un bloc de rang un.

Pour $\varepsilon=1$, la première colonne du bloc non nul est portée par les indices positifs ou nuls et engendre

$$\boxed{\operatorname{Im}\Delta_f=\mathbb C\left(\sum_{j\ge0}r^je_j\right)}$$

Pour $\varepsilon=-1$, elle est portée par les indices strictement négatifs et engendre

$$\boxed{\operatorname{Im}\Delta_f=\mathbb C\left(\sum_{j\ge0}r^je_{-j-1}\right)}$$

> [!PIEGE]
> Les deux blocs ont des images sur des demi-axes disjoints. Deux blocs non nuls donnent au moins deux directions indépendantes. Le coefficient constant disparaît du commutateur, car les seuls termes qu'il produirait ont des indices d'entrée et de sortie égaux.

## Bilan

- **Rang faible et colonnes.** La Q2 combine un mineur bien choisi et le choix d'un pivot non nul. La Q7 retrouve la suite géométrique à partir de deux colonnes, parce que la première contient déjà tous les termes.
- **Bornage.** Les Q4–Q5 combinent la polarisation, l'identité du parallélogramme et Cauchy–Schwarz. En Q11, la projection sur des exponentielles donne aussi le contrôle de la norme après multiplication par une fonction bornée.
- **Récurrences et séries génératrices.** Refaire les Q8 et Q10 dans les deux sens aide à retenir le rôle du coefficient constant du dénominateur et à placer correctement les indices.
- **Translations et compacité.** La Q12 est un exemple où la convergence coordonnée par coordonnée identifie la seule limite possible. La norme des colonnes permet ensuite d'exclure cette limite pour un symbole non nul.
- **Décomposition sur deux demi-axes.** Les Q13–Q15 montrent comment reconnaître deux blocs de Hankel dans un problème bilatéral. La coupure détermine le support des images et le rang total se lit sur la somme directe de ces espaces.
