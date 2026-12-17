# X M prime — Première composition de mathématiques 1996 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comporte cinq parties. La première détermine la régularité d'une série trigonométrique à fréquences géométriques. Les deuxième et troisième étudient les automorphismes du réseau entier de déterminant $1$ et l'invariance de l'intégrale d'une fonction périodique. La quatrième résout une équation fonctionnelle et établit un résultat de régularité. La cinquième utilise les coefficients de Fourier pour montrer que ce résultat est optimal pour un second membre particulier.

## Première partie

### Q1

#### Solution

**a)** Pour $\alpha$ entier supérieur ou égal à $2$ et $\beta>1$, posons

$$
f_n(x)=\beta^{-n}\cos(2\pi\alpha^n x).
$$

La série des majorants $\sum_{n\geq 0}\beta^{-n}$ converge. La série de fonctions converge donc normalement, et en particulier uniformément sur $\mathbb{R}$, vers une fonction continue.

Chaque $f_n$ est de période $1$ puisque $\alpha^n$ est entier. **La somme $f$ est continue et de période $1$.**

**b)** Pour $0\leq j\leq k$, les dérivées des termes vérifient

$$
\|f_n^{(j)}\|_\infty\leq (2\pi)^j\left(\frac{\alpha^j}{\beta}\right)^n.
$$

Si $k<\ln\beta/\ln\alpha$, alors $\alpha^j/\beta\leq\alpha^k/\beta<1$. Les séries des dérivées jusqu'à l'ordre $k$ convergent normalement. Le théorème de dérivation terme à terme appliqué successivement donne **$f\in C^k(\mathbb{R})$**.

### Q2

#### Solution

Pour une fonction continue de période $1$, on note $c_m(g)=\int_0^1 g(x)e^{-2\pi i m x}\,dx$ pour $m\in\mathbb{Z}$. La convergence uniforme autorise l'intégration terme à terme. En écrivant chaque cosinus comme la demi-somme de deux exponentielles, on obtient par orthogonalité, pour $m\in\{-\alpha^n,\alpha^n\}$ avec $n\geq 0$,

$$
\boxed{c_m(f)=\frac{1}{2\beta^n}}.
$$

**Tous les autres coefficients sont nuls.** Les fréquences positives $\alpha^n$ sont distinctes, et chaque fréquence non nulle ainsi obtenue provient d'un seul terme.

### Q3

#### Solution

Pour $g$ continue de période $1$ et $m\neq 0$, on prend $h=1/(2m)$. La périodicité de $x\mapsto g(x)e^{-2\pi i m x}$ donne

$$
2c_m(g)=\int_0^1\bigl(g(x)-g(x+h)\bigr)e^{-2\pi i m x}\,dx.
$$

La continuité uniforme de $g$ donne donc $c_m(g)\to 0$ lorsque $|m|\to\infty$.

Si $f\in C^k$, toutes ses dérivées jusqu'à l'ordre $k$ sont périodiques. Les $k$ intégrations par parties, dont les termes de bord s'annulent, donnent

$$
c_m(f^{(k)})=(2\pi i m)^k c_m(f).
$$

En particulier, la Q2 donne

$$
\bigl|c_{\alpha^n}(f^{(k)})\bigr|=\frac{(2\pi)^k}{2}\left(\frac{\alpha^k}{\beta}\right)^n.
$$

Pour que cette suite tende vers zéro, il faut $\alpha^k<\beta$. Avec la Q1, on conclut

$$
\boxed{f\in C^k(\mathbb{R})\iff k<\frac{\ln\beta}{\ln\alpha}}.
$$

## Deuxième partie

### Q4

#### Solution

Les colonnes de la matrice de $A$ sont les coordonnées de $A(e_1)$ et $A(e_2)$. Elles sont entières si $A$ préserve $\mathbb{Z}^2$. Réciproquement, une matrice entière de déterminant $1$ est inversible et son inverse, donné par la formule des cofacteurs, est entier. Elle et son inverse préservent donc le réseau.

**Les matrices de $G_0$ sont exactement les matrices entières de taille $2$ et de déterminant $1$.**

### Q5

#### Solution

Pour $A\in G$, les matrices de $A$ et $A^{-1}$ sont entières. Leurs déterminants sont donc des entiers de produit $1$, ce qui impose $\det A\in\{-1,1\}$.

La matrice identité et la matrice de la transformation $(x_1,x_2)\mapsto(-x_1,x_2)$ appartiennent à $G$ et réalisent respectivement $1$ et $-1$.

**Les valeurs possibles sont $1$ et $-1$.**

### Q6

#### Solution

En posant $t=\operatorname{tr}A$, on a

$$
\chi_A(X)=X^2-tX+1.
$$

Le discriminant $t^2-4$ est strictement positif. Les deux racines sont réelles, distinctes et réciproques. Elles ont le signe de $t$, car leur produit vaut $1$ et leur somme vaut $t$.

L'une, notée $a$, est de module strictement supérieur à $1$. L'autre est $a^{-1}$, de module strictement inférieur à $1$. **La transformation $A$ est diagonalisable sur $\mathbb{R}$.**

Ces deux racines sont irrationnelles. Supposons qu'une racine s'écrive $r/s$ en fraction irréductible avec $s>0$. La relation $r^2-trs+s^2=0$ impose $s\mid r^2$, donc $s=1$.

La racine entière $r$ diviserait alors $1$, ce qui est exclu par les modules obtenus.

## Troisième partie

On écrit $\Delta_0=[0,1[^2$ et $\Delta_p=p+\Delta_0$ pour $p\in\mathbb{Z}^2$. On note $U_p=\Delta_p\cap A(\Delta_0)$ et $T_p=U_p-p$.

### Q7

#### Solution

Pour la matrice demandée

$$
A=\begin{pmatrix}1&1\\1&2\end{pmatrix},
$$

l'antécédent de $(X,Y)$ est $(2X-Y,Y-X)$. Le parallélogramme $P=A(\Delta_0)$ est ainsi défini par $0\leq 2X-Y<1$ et $0\leq Y-X<1$.

Les conditions $0\leq X<2$, $0\leq Y<3$ et $X\leq Y\leq 2X$ ne laissent que les quatre indices du tableau.

Dans la colonne $U_p$, on impose en outre $(X,Y)\in\Delta_p$. Dans la colonne $T_p$, on impose $(u,v)\in\Delta_0$.

| $p$ | Condition sur $(X,Y)$ dans $U_p$ | Condition sur $(u,v)=(X,Y)-p$ dans $T_p$ |
| --- | --- | --- |
| $(0,0)$ | $X\leq Y\leq 2X$ | $u\leq v\leq 2u$ |
| $(0,1)$ | $Y\leq 2X$ | $v\leq 2u-1$ |
| $(1,1)$ | $Y>2X-1$ | $v>2u$ |
| $(1,2)$ | $2X-1<Y<X+1$ | $2u-1<v<u$ |

**Pour les autres indices, $U_p$ et $T_p$ sont vides.** Les deux schémas donnent les contours des quatre pièces. Le tableau précise l'appartenance des bords.

Les $U_p$ dans le parallélogramme, avec les indices abrégés en $00$, $01$, $11$ et $12$.

```text
Y
3                                  +
                                 //
                               / /
                             /  /
                           /12 /
                         /    /
                       /     /
                     /      /
2                  +-------+
                  /|      /
                 / |     /
                /  |    /
               /01 |11 /
              /    |  /
             /     | /
            /      |/
1          +-------+
          /      /
         /     /
        /    /
       /00 /
      /  /
     / /
    //
0  +
   0               1               2  X
```

Les $T_p$ dans le carré obtenu en translatant chaque pièce de $-p$.

```text
v
1  +-------+-------+
   |      /      //|
   |     /     / / |
   |    /    /  /  |
   |11 /00 /12 /01 |
   |  /  /    /    |
   | / /     /     |
   |//      /      |
0  +-------+-------+
   0      1/2      1  u
```

### Q8

#### Solution

Les $\Delta_p$ forment une partition de $\mathbb{R}^2$ par unicité des parties entières des coordonnées. En intersectant cette partition avec $A(\Delta_0)$, on obtient la réunion disjointe des $U_p$.

Chaque $T_p$ est contenu dans $\Delta_0$ puisque $U_p\subset\Delta_p$.

Pour $y\in\Delta_0$, il existe un unique $q\in\mathbb{Z}^2$ tel que $A^{-1}y-q\in\Delta_0$. On pose $p=-Aq\in\mathbb{Z}^2$.

Le point $y+p=A(A^{-1}y-q)$ appartient à $A(\Delta_0)$ et à $\Delta_p$. Ainsi $y\in T_p$.

Si $y\in T_p\cap T_{p'}$, les antécédents $A^{-1}(y+p)$ et $A^{-1}(y+p')$ sont dans $\Delta_0$.

Leur différence $A^{-1}(p-p')$ est entière. Chacune de ses coordonnées est de module strictement inférieur à $1$, donc la différence est nulle et $p=p'$. **Les $T_p$ forment une partition de $\Delta_0$.**

### Q9

#### Solution

Seul un nombre fini de $U_p$ est non vide car $A(\Delta_0)$ est borné. Pour $f\in C^0_{\mathrm{per}}$, la translation $x=y+p$ et la périodicité donnent

$$
\iint_{U_p} f(x)\,dx=\iint_{T_p}f(y)\,dy.
$$

En sommant sur les deux partitions de la Q8, on trouve la relation (1).

$$
\boxed{\iint_{\Delta_0}f(x)\,dx=\iint_{A(\Delta_0)}f(x)\,dx}.
$$

## Quatrième partie

On fixe $A$ comme en Q6 et $b>1$. Pour $\varphi$ de classe $C^\infty$ et périodique, on cherche $\psi\in C^0_{\mathrm{per}}$ vérifiant l'équation (2).

$$
b\psi-\psi\circ A=\varphi.
$$

### Q10

#### Solution

La fonction $\varphi$ est bornée par périodicité et continuité sur $[0,1]^2$. Pour tout $n\geq 0$, la fonction $\varphi\circ A^n$ est continue et périodique car $A^n$ préserve $\mathbb{Z}^2$. La série

$$
\boxed{\psi=\sum_{n=0}^{\infty}b^{-n-1}\varphi\circ A^n}
$$

converge normalement, les normes des termes étant majorées par $b^{-n-1}\|\varphi\|_\infty$. Sa somme appartient donc à $C^0_{\mathrm{per}}$. Pour la somme partielle $\psi_N$ jusqu'à l'indice $N$, les termes intermédiaires se compensent.

$$
b\psi_N-\psi_N\circ A=\varphi-b^{-N-1}\varphi\circ A^{N+1}.
$$

Le dernier terme tend uniformément vers zéro. En passant à la limite, on obtient **$b\psi-\psi\circ A=\varphi$**.

### Q11

#### Solution

La différence $h$ de deux solutions de $C^0_{\mathrm{per}}$ est bornée et vérifie $bh=h\circ A$. Puisque $A$ est bijective, on a

$$
b\|h\|_\infty=\|h\circ A\|_\infty.
$$

Le membre de droite vaut $\|h\|_\infty$. Comme $b>1$, on obtient $h=0$. **La solution de la Q10 est unique dans $C^0_{\mathrm{per}}$.**

### Q12

#### Solution

Soient $u,v$ des vecteurs propres associés respectivement à $a$ et $a^{-1}$. On pose $\Phi(s,t)=\varphi(su+tv)$.

Toutes les dérivées de $\varphi$ sont périodiques et bornées. Celles de $\Phi$, combinaisons linéaires à coefficients constants des dérivées de $\varphi$ évaluées en $su+tv$, sont donc bornées.

Dans ces coordonnées, le terme d'indice $n$ de la série de $\psi$ est $b^{-n-1}\Phi(a^n s,a^{-n}t)$. Pour $j_1,j_2\geq 0$, sa dérivée partielle d'ordre $(j_1,j_2)$ vérifie

$$
\left\|\partial_s^{j_1}\partial_t^{j_2} \bigl[b^{-n-1}\Phi(a^n s,a^{-n}t)\bigr]\right\|_\infty \leq \frac{\|\partial_s^{j_1}\partial_t^{j_2}\Phi\|_\infty}{b} \left(\frac{|a|^{j_1+j_2}}{b}\right)^n.
$$

On a utilisé $|a|^{j_1-j_2}\leq |a|^{j_1+j_2}$. Pour $k<\ln b/\ln|a|$, on a $|a|^k<b$. Les séries des dérivées d'ordre total au plus $k$ convergent alors normalement. En appliquant le théorème de dérivation de séries à chaque variable, pour tous les ordres jusqu'à $k$, puis en revenant aux coordonnées initiales, on obtient **$\psi\in C^k_{\mathrm{per}}$**.

## Cinquième partie

Pour $f\in C^0_{\mathrm{per}}$ et $p\in\mathbb{Z}^2$, on note

$$
\widehat f(p)=\iint_{\Delta_0} f(x)e^{-2\pi i\langle p,x\rangle}\,dx.
$$

### Q13

#### Solution

Dans la base orthonormée usuelle, $D=(A^{-1})^{\mathsf T}$. Il préserve $\mathbb{Z}^2$ puisque $A^{-1}$ est entier. Le changement de variables $y=Ax$ a un jacobien de déterminant $1$. On a $\langle p,A^{-1}y\rangle=\langle Dp,y\rangle$, donc

$$
\widehat{f\circ A}(p)=\iint_{A(\Delta_0)} f(y)e^{-2\pi i\langle Dp,y\rangle}\,dy.
$$

L'intégrande est continu et périodique car $Dp\in\mathbb{Z}^2$. La relation (1) permet de revenir à $\Delta_0$.

$$
\boxed{\widehat{f\circ A}=\widehat f\circ D}.
$$

### Q14

#### Solution

Pour $\varphi(x_1,x_2)=\cos(2\pi x_1)$, l'orthogonalité des exponentielles sur le carré donne **$\widehat\varphi(e_1)=\widehat\varphi(-e_1)=1/2$**, et **$\widehat\varphi(p)=0$ pour tout autre $p$**.

Posons $p_n=D^{-n}e_1$. Ce sont des vecteurs entiers car $D^{-1}=A^{\mathsf T}$. La Q13 itérée et l'intégration terme à terme de la série uniformément convergente de la Q10 donnent

$$
\widehat\psi(p_n)=\sum_{m=0}^{\infty}b^{-m-1}\widehat\varphi(D^{m-n}e_1).
$$

La transposée de $A$ a le même polynôme caractéristique que $A$. Son inverse $D$ a donc pour valeurs propres $a$ et $a^{-1}$.

Pour tout entier non nul $j$, les valeurs propres de $D^j$ ont pour modules $|a|^j$ et $|a|^{-j}$. Ces modules sont différents de $1$.

Ainsi $D^je_1$ ne peut être égal à $e_1$ ou à son opposé pour $j\neq 0$.

Seul $m=n$ contribue donc. Le même argument montre que les fréquences $p_n$ sont deux à deux distinctes.

$$
\boxed{\widehat\psi(p_n)=\frac{1}{2b^{n+1}}}.
$$

### Q15

#### Solution

Posons $B=D^{-1}=A^{\mathsf T}$. Ses valeurs propres $a$ et $a^{-1}$ sont irrationnelles d'après la Q6. Or, si un vecteur propre non nul a des coordonnées rationnelles, le quotient d'une coordonnée non nulle du vecteur image par la coordonnée correspondante du vecteur initial fournit une valeur propre rationnelle, puisque $B$ est entier. Il s'ensuit que $e_1$ n'est pas propre et qu'aucun des deux axes n'est une droite propre.

Décomposons $e_1=v+w$ suivant les droites propres de $B$ pour $a$ et $a^{-1}$. On a $v\neq 0$ et les deux coordonnées de $v$ sont non nulles. Puis

$$
a^{-n}p_n=v+a^{-2n}w.
$$

Le membre de droite tend vers $v$, y compris lorsque $a<0$. D'après la Q14, pour $k_1,k_2\geq 0$, le terme général de la série demandée vérifie

$$
(p_n)_1^{2k_1}(p_n)_2^{2k_2}|\widehat\psi(p_n)|^2 \sim \frac{|v_1|^{2k_1}|v_2|^{2k_2}}{4b^2} \left(\frac{|a|^{k_1+k_2}}{b}\right)^{2n}.
$$

Un facteur d'exposant zéro vaut $1$, même si la coordonnée est nulle. La constante de l'équivalent est strictement positive. La comparaison avec la série géométrique donne la convergence exactement lorsque

$$
\boxed{k_1+k_2<\frac{\ln b}{\ln|a|}}.
$$

À l'égalité, le terme général tend vers une constante strictement positive.

### Q16

#### Solution

La suffisance est la Q12. Supposons $\psi\in C^k$ et fixons $k_1+k_2=k$ avec $k_1,k_2\geq 0$. La fonction $g=\partial_1^{k_1}\partial_2^{k_2}\psi$ est continue et périodique. Des intégrations par parties dans chacune des coordonnées, avec annulation des termes de bord, donnent

$$
\widehat g(p)=(2\pi i)^k p_1^{k_1}p_2^{k_2}\widehat\psi(p).
$$

L'inégalité de Bessel admise, appliquée à $g$ et à l'ensemble des fréquences distinctes $p_0,\ldots,p_N$, donne

$$
(2\pi)^{2k}\sum_{n=0}^{N}(p_n)_1^{2k_1}(p_n)_2^{2k_2}|\widehat\psi(p_n)|^2 \leq\iint_{\Delta_0}|g(x)|^2\,dx.
$$

Les sommes partielles de la série positive de la Q15 sont donc bornées. Cette question impose $k<\ln b/\ln|a|$. Pour ce choix de $\varphi$,

$$
\boxed{\psi\in C^k(\mathbb{R}^2)\iff k<\frac{\ln b}{\ln|a|}}.
$$

## Bilan

Les deux seuils stricts de régularité proviennent de la comparaison entre la décroissance géométrique des amplitudes et la croissance des fréquences. La convergence normale des dérivées donne la suffisance. Les coefficients de Fourier des dérivées imposent la nécessité, par décroissance en première partie et par l'inégalité de Bessel en cinquième partie. L'invariance de l'intégrale sur les deux domaines de la troisième partie assure le passage de $A$ à l'action de $D$ sur les fréquences.
