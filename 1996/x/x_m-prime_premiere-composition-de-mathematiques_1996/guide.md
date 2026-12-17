# X M prime — Première composition de mathématiques 1996 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures et comporte seize questions, dont une en deux sous-questions. Elle relie la régularité d'une fonction à la vitesse de croissance de ses fréquences de Fourier. Les cinq parties construisent le parallèle entre une série à une variable et une équation fonctionnelle à deux variables.

- **Première partie (Q1 à Q3).** Sur une série de cosinus à fréquences géométriques, on compare ce que donnent les dérivées terme à terme et ce qu'impose la décroissance des coefficients de Fourier.
- **Deuxième partie (Q4 à Q6).** Les matrices du réseau entier fournissent deux directions propres, l'une dilatée et l'autre contractée.
- **Troisième partie (Q7 à Q9).** Un découpage en morceaux translatés prépare le changement de variables dans l'intégrale de Fourier.
- **Quatrième partie (Q10 à Q12).** Un décalage d'indice donne la solution de l'équation fonctionnelle. Les coordonnées propres permettent d'estimer ses dérivées.
- **Cinquième partie (Q13 à Q16).** Le réseau des fréquences est parcouru par les itérations de la transposée. L'inégalité de Bessel exploite ces fréquences pour imposer un seuil de régularité.

Les Q1, Q4 à Q6 et Q10 à Q11 reposent sur des arguments courts. À la Q7, tracer d'abord les contours, puis reporter les inégalités strictes et larges. Garder du temps pour la Q15, qui demande de justifier la croissance de **chacune** des deux coordonnées de la fréquence. Pour travailler ce sujet, chercher chaque question avant d'ouvrir ses indications, puis rédiger l'argument qui justifie le passage à la limite.

## Première partie

**Rappel de cours.** La convergence normale d'une série de fonctions sur un ensemble entraîne sa convergence uniforme. Pour dériver jusqu'à l'ordre $k$, on peut établir la convergence normale de toutes les séries de dérivées jusqu'à cet ordre et appliquer le théorème de dérivation de proche en proche. En sens inverse, si la somme est déjà supposée dérivable et périodique, on peut intégrer par parties dans ses coefficients de Fourier.

### Q1

> [!INDICATION]
> Pour a), cherchez un majorant indépendant de $x$. Pour la période, comparez l'angle en $x+1$ à l'angle en $x$.

> [!INDICATION]
> Pour b), comptez le facteur apporté par chaque dérivation et examinez la raison de la série géométrique qui majore la dérivée d'ordre $j$.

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

> [!METHODE]
> Commencer par écrire le majorant à l'ordre $j$. Puis le comparer au majorant pour l'ordre maximal demandé. On justifie ainsi d'un seul coup tous les passages à la dérivée.

### Q2

> [!INDICATION]
> Intégrez les termes de la série sur une période. Réécrivez le cosinus avec les exponentielles pour repérer les fréquences que l'orthogonalité laisse subsister.

#### Solution

Pour une fonction continue de période $1$, on note $c_m(g)=\int_0^1 g(x)e^{-2\pi i m x}\,dx$ pour $m\in\mathbb{Z}$. La convergence uniforme autorise l'intégration terme à terme. En écrivant chaque cosinus comme la demi-somme de deux exponentielles, on obtient par orthogonalité, pour $m\in\{-\alpha^n,\alpha^n\}$ avec $n\geq 0$,

$$
\boxed{c_m(f)=\frac{1}{2\beta^n}}.
$$

**Tous les autres coefficients sont nuls.** Les fréquences positives $\alpha^n$ sont distinctes, et chaque fréquence non nulle ainsi obtenue provient d'un seul terme.

> [!PIEGE]
> À l'indice $n=0$, la fréquence est $\alpha^0=1$. Le premier terme contribue aux fréquences $1$ et $-1$. Le coefficient de fréquence zéro est nul.

### Q3

> [!INDICATION]
> Supposez $f\in C^k$ et transférez la dérivation du côté des coefficients de Fourier par intégration par parties.

> [!INDICATION]
> Utilisez la décroissance des coefficients de la dérivée. Pour la justifier directement, cherchez une petite translation qui multiplie l'exponentielle de fréquence $m$ par $-1$.

#### Solution

Pour $g$ continue de période $1$ et $m\neq 0$, on prend $h=1/(2m)$. La périodicité de $x\mapsto g(x)e^{-2\pi i m x}$ donne

$$
2c_m(g)=\int_0^1\bigl(g(x)-g(x+h)\bigr)e^{-2\pi i m x}\,dx.
$$

Pour obtenir cette identité, on change de variable dans $c_m(g(\,\cdot+h))$. Le nouvel intervalle d'intégration est encore de longueur $1$ et le facteur $e^{2\pi i m h}$ vaut $-1$.

La continuité uniforme de $g$ et le fait que $h\to 0$ donnent donc $c_m(g)\to 0$ lorsque $|m|\to\infty$.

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

> [!PIEGE]
> Une simple borne uniforme sur les coefficients de $f^{(k)}$ laisserait ouverte l'égalité $\alpha^k=\beta$. À ce seuil, les coefficients le long des fréquences $\alpha^n$ ont un module constant et strictement positif, ce qui contredit leur convergence vers zéro.

## Deuxième partie

**Rappel de cours.** Les colonnes d'une matrice représentent les images des vecteurs de base. En dimension $2$, le polynôme caractéristique s'écrit $X^2-(\operatorname{tr} A)X+\det A$. Le produit des valeurs propres permet d'exploiter le déterminant dès que le discriminant est connu.

### Q4

> [!INDICATION]
> Appliquez $A$ à chacun des vecteurs de base. Pour la réciproque, rappelez-vous la formule de l'inverse à l'aide du déterminant et des cofacteurs.

#### Solution

Les colonnes de la matrice de $A$ sont les coordonnées de $A(e_1)$ et $A(e_2)$. Elles sont entières si $A$ préserve $\mathbb{Z}^2$. Réciproquement, une matrice entière de déterminant $1$ est inversible et son inverse, donné par la formule des cofacteurs, est entier. Elle et son inverse préservent donc le réseau.

**Les matrices de $G_0$ sont exactement les matrices entières de taille $2$ et de déterminant $1$.**

### Q5

> [!INDICATION]
> Examinez ensemble le déterminant de $A$ et celui de $A^{-1}$. Pour réaliser les valeurs possibles, comparez l'identité et une symétrie par rapport à un axe de coordonnées.

#### Solution

Pour $A\in G$, les matrices de $A$ et $A^{-1}$ sont entières. Leurs déterminants sont donc des entiers de produit $1$, ce qui impose $\det A\in\{-1,1\}$.

La matrice identité et la matrice de la transformation $(x_1,x_2)\mapsto(-x_1,x_2)$ appartiennent à $G$ et réalisent respectivement $1$ et $-1$.

**Les valeurs possibles sont $1$ et $-1$.**

> [!METHODE]
> Quand une matrice à coefficients entiers admet aussi un inverse entier, appliquez le déterminant à la relation entre les deux. Elle devient un problème de divisibilité dans $\mathbb{Z}$.

### Q6

> [!INDICATION]
> Écrivez le polynôme caractéristique en fonction de la trace. Après le discriminant, exploitez la somme et le produit des racines.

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

**Rappel de cours.** Tout réel s'écrit de manière unique comme la somme d'un entier et d'un élément de $[0,1[$. Dans le plan, l'appliquer dans les deux coordonnées permet de ramener un point à un représentant unique dans le carré. Une translation entière conserve la valeur de toute fonction de $C^0_{\mathrm{per}}$.

On écrit $\Delta_0=[0,1[^2$ et $\Delta_p=p+\Delta_0$ pour $p\in\mathbb{Z}^2$. On note $U_p=\Delta_p\cap A(\Delta_0)$ et $T_p=U_p-p$.

### Q7

> [!INDICATION]
> Calculez l'antécédent d'un point du plan et imposez-lui d'appartenir au carré semi-ouvert. Vous obtenez les inégalités du parallélogramme.

> [!INDICATION]
> Repérez les carrés entiers rencontrés par le parallélogramme. Dans chacun, soustrayez les coordonnées du coin inférieur gauche pour passer de $U_p$ à $T_p$.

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

**Pour les autres indices, $U_p$ et $T_p$ sont vides.**

Dans la case $p=(0,1)$, par exemple, on a $X<1$ et $Y\geq 1$. Ainsi $Y\geq X$ et $Y>2X-1$.

La condition restante $Y\leq 2X$ assure aussi $Y<X+1$. En écrivant $(X,Y)=(u,1+v)$, elle devient $v\leq 2u-1$.

Les deux schémas donnent les contours des quatre pièces. Le tableau précise l'appartenance des bords.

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

> [!PIEGE]
> Les schémas tracent aussi les côtés exclus. Pour placer un point du bord, revenez aux inégalités du tableau. Par exemple, $(1,1)$ est un sommet du parallélogramme fermé. Son antécédent vaut $(1,0)$, qui sort du carré semi-ouvert.

### Q8

> [!INDICATION]
> Pour les $U_p$, partez de la partie entière de chaque coordonnée d'un point de $A(\Delta_0)$.

> [!INDICATION]
> Pour couvrir le carré par les $T_p$, réduisez d'abord $A^{-1}y$ à un représentant dans $\Delta_0$. Pour l'unicité, comparez deux antécédents dans ce même carré.

#### Solution

Les $\Delta_p$ forment une partition de $\mathbb{R}^2$ par unicité des parties entières des coordonnées. En intersectant cette partition avec $A(\Delta_0)$, on obtient la réunion disjointe des $U_p$.

Chaque $T_p$ est contenu dans $\Delta_0$ puisque $U_p\subset\Delta_p$.

Pour $y\in\Delta_0$, il existe un unique $q\in\mathbb{Z}^2$ tel que $A^{-1}y-q\in\Delta_0$. On pose $p=-Aq\in\mathbb{Z}^2$.

Le signe de $p$ vient du fait qu'on retranche $q$ avant d'appliquer $A$.

Le point $y+p=A(A^{-1}y-q)$ appartient à $A(\Delta_0)$ et à $\Delta_p$. Ainsi $y\in T_p$.

Si $y\in T_p\cap T_{p'}$, les antécédents $A^{-1}(y+p)$ et $A^{-1}(y+p')$ sont dans $\Delta_0$.

Leur différence $A^{-1}(p-p')$ est entière. Chacune de ses coordonnées est de module strictement inférieur à $1$, donc la différence est nulle et $p=p'$. **Les $T_p$ forment une partition de $\Delta_0$.**

> [!METHODE]
> Pour trouver le représentant d'un point modulo $\mathbb{Z}^2$ dans un domaine transformé par $A$, on ramène le point dans les coordonnées avant transformation, on retranche les parties entières, puis on applique $A$.

### Q9

> [!INDICATION]
> Sur chaque $U_p$, traduisez le point d'intégration d'un vecteur entier pour intégrer sur $T_p$. Justifiez ensuite que la somme des intégrales est finie.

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

**Rappel de cours.** Une fonction continue et périodique selon le réseau entier est bornée par son maximum en module sur le carré fermé. Si elle possède des dérivées continues, celles-ci héritent de la périodicité en dérivant l'identité de translation. Les majorations uniformes qui en résultent servent à la fois pour la série de fonctions et pour ses dérivées.

On fixe $A$ comme en Q6 et $b>1$. Pour $\varphi$ de classe $C^\infty$ et périodique, on cherche $\psi\in C^0_{\mathrm{per}}$ vérifiant l'équation (2).

$$
b\psi-\psi\circ A=\varphi.
$$

### Q10

> [!INDICATION]
> Majorez les termes de la série par une suite géométrique. Justifiez que composer avec $A^n$ conserve la périodicité.

> [!INDICATION]
> Effectuez la soustraction de l'équation avec une somme partielle. Repérez le terme d'indice zéro et l'autre terme de bord.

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

> [!PIEGE]
> Vérifier l'exposant du premier terme de la série en regardant l'indice zéro après multiplication par $b$. Le terme restant dans $b\psi_N-\psi_N\circ A$ à cet indice doit être exactement $\varphi$.

### Q11

> [!INDICATION]
> Soustrayez les équations de deux solutions et prenez la norme uniforme. Quel effet la bijectivité de $A$ a-t-elle sur cette norme après composition ?

#### Solution

La différence $h$ de deux solutions de $C^0_{\mathrm{per}}$ est bornée et vérifie $bh=h\circ A$. Puisque $A$ est bijective, on a

$$
b\|h\|_\infty=\|h\circ A\|_\infty.
$$

Le membre de droite vaut $\|h\|_\infty$. Comme $b>1$, on obtient $h=0$. **La solution de la Q10 est unique dans $C^0_{\mathrm{per}}$.**

### Q12

> [!INDICATION]
> Dans une base propre, les deux coordonnées de l'argument de $\varphi\circ A^n$ dépendent chacune d'une seule variable.

> [!INDICATION]
> Faites apparaître le facteur produit par une dérivée dans chacune des deux directions. Cherchez un majorant commun valable pour tous les ordres au plus $k$.

#### Solution

Soient $u,v$ des vecteurs propres associés respectivement à $a$ et $a^{-1}$. On pose $\Phi(s,t)=\varphi(su+tv)$.

Toutes les dérivées de $\varphi$ sont périodiques et bornées. Celles de $\Phi$, combinaisons linéaires à coefficients constants des dérivées de $\varphi$ évaluées en $su+tv$, sont donc bornées.

Dans ces coordonnées, le terme d'indice $n$ de la série de $\psi$ est $b^{-n-1}\Phi(a^n s,a^{-n}t)$. Pour $j_1,j_2\geq 0$, sa dérivée partielle d'ordre $(j_1,j_2)$ vérifie

$$
\left\|\partial_s^{j_1}\partial_t^{j_2} \bigl[b^{-n-1}\Phi(a^n s,a^{-n}t)\bigr]\right\|_\infty \leq \frac{\|\partial_s^{j_1}\partial_t^{j_2}\Phi\|_\infty}{b} \left(\frac{|a|^{j_1+j_2}}{b}\right)^n.
$$

La règle de la chaîne fait apparaître $a^{nj_1}$ pour les dérivées en $s$. Pour les dérivées en $t$, le facteur est $a^{-nj_2}$. On a utilisé $|a|^{j_1-j_2}\leq |a|^{j_1+j_2}$. Pour l'application du théorème, on fixe une variable pendant la dérivation par rapport à l'autre. La convergence uniforme sur tout le plan assure ensuite la continuité conjointe de chaque dérivée obtenue.

Pour $k<\ln b/\ln|a|$, on a $|a|^k<b$. Les séries des dérivées d'ordre total au plus $k$ convergent alors normalement. En appliquant le théorème de dérivation de séries à chaque variable, pour tous les ordres jusqu'à $k$, puis en revenant aux coordonnées initiales, on obtient **$\psi\in C^k_{\mathrm{per}}$**.

> [!METHODE]
> Pour une estimation de majoration, on peut borner toutes les directions par la croissance de la direction propre dilatée. Pour tester l'optimalité, il faudra en plus démontrer qu'une composante dilatée est effectivement présente.

## Cinquième partie

**Rappel de cours.** Sur le carré, les exponentielles de fréquences entières sont orthonormées pour le produit scalaire intégral. L'inégalité de Bessel donnée par l'énoncé borne la somme des carrés des coefficients sur toute famille finie de fréquences distinctes. On peut ainsi concentrer la preuve sur une seule suite de fréquences.

Pour $f\in C^0_{\mathrm{per}}$ et $p\in\mathbb{Z}^2$, on note

$$
\widehat f(p)=\iint_{\Delta_0} f(x)e^{-2\pi i\langle p,x\rangle}\,dx.
$$

### Q13

> [!INDICATION]
> Posez $y=Ax$, puis déplacez $A^{-1}$ d'un argument à l'autre dans le produit scalaire de l'exponentielle.

> [!INDICATION]
> Avant d'utiliser la Q9, vérifiez que l'intégrande obtenu vérifie la périodicité requise.

#### Solution

Dans la base orthonormée usuelle, $D=(A^{-1})^{\mathsf T}$. Il préserve $\mathbb{Z}^2$ puisque $A^{-1}$ est entier. Le changement de variables $y=Ax$ a un jacobien de déterminant $1$. On a $\langle p,A^{-1}y\rangle=\langle Dp,y\rangle$, donc

$$
\widehat{f\circ A}(p)=\iint_{A(\Delta_0)} f(y)e^{-2\pi i\langle Dp,y\rangle}\,dy.
$$

L'intégrande est continu et périodique car $Dp\in\mathbb{Z}^2$. La relation (1) permet de revenir à $\Delta_0$.

$$
\boxed{\widehat{f\circ A}=\widehat f\circ D}.
$$

> [!PIEGE]
> La composition par $A$ fait intervenir l'inverse transposé dans la formule du coefficient à fréquence fixée. Si l'on suit la fréquence du caractère $x\mapsto e^{2\pi i\langle p,Ax\rangle}$, c'est la transposée $A^{\mathsf T}$ qui apparaît. Dans les deux calculs, préciser quelle fréquence est fixée.

### Q14

> [!INDICATION]
> Calculez d'abord le support de $\widehat\varphi$ comme en Q2 et appliquez ensuite la Q13 aux itérées.

> [!INDICATION]
> Pour savoir si deux indices contribuent à la même fréquence, demandez-vous si une puissance non triviale de $D$ pourrait avoir $1$ ou $-1$ pour valeur propre.

#### Solution

Pour $\varphi(x_1,x_2)=\cos(2\pi x_1)$, l'orthogonalité des exponentielles sur le carré donne **$\widehat\varphi(e_1)=\widehat\varphi(-e_1)=1/2$**, et **$\widehat\varphi(p)=0$ pour tout autre $p$**.

Posons $p_n=D^{-n}e_1$. Ce sont des vecteurs entiers car $D^{-1}=A^{\mathsf T}$. La Q13 itérée et l'intégration terme à terme de la série uniformément convergente de la Q10 donnent

$$
\widehat\psi(p_n)=\sum_{m=0}^{\infty}b^{-m-1}\widehat\varphi(D^{m-n}e_1).
$$

Il reste à déterminer pour quels $m$ le vecteur $D^{m-n}e_1$ atteint le support $\{-e_1,e_1\}$.

La transposée de $A$ a le même polynôme caractéristique que $A$. Son inverse $D$ a donc pour valeurs propres $a$ et $a^{-1}$.

Pour tout entier non nul $j$, les valeurs propres de $D^j$ ont pour modules $|a|^j$ et $|a|^{-j}$. Ces modules sont différents de $1$.

Ainsi $D^je_1$ ne peut être égal à $e_1$ ou à son opposé pour $j\neq 0$.

Seul $m=n$ contribue donc. Le même argument montre que les fréquences $p_n$ sont deux à deux distinctes.

$$
\boxed{\widehat\psi(p_n)=\frac{1}{2b^{n+1}}}.
$$

### Q15

> [!INDICATION]
> Décomposez le vecteur initial suivant les deux directions propres de $D^{-1}$, puis divisez son itérée par la puissance de la valeur propre de plus grand module.

> [!INDICATION]
> Pour comparer le terme général à une suite géométrique, il faut une limite non nulle pour chaque coordonnée utile. Exploitez le fait que la matrice est à coefficients entiers et une propriété des valeurs propres établie en Q6.

#### Solution

Posons $B=D^{-1}=A^{\mathsf T}$. Ses valeurs propres $a$ et $a^{-1}$ sont irrationnelles d'après la Q6. Or, si un vecteur propre non nul a des coordonnées rationnelles, le quotient d'une coordonnée non nulle du vecteur image par la coordonnée correspondante du vecteur initial fournit une valeur propre rationnelle, puisque $B$ est entier. Il s'ensuit que $e_1$ n'est pas propre et qu'aucun des deux axes n'est une droite propre.

Décomposons $e_1=v+w$ suivant les droites propres de $B$ pour $a$ et $a^{-1}$. On a $v\neq 0$ et les deux coordonnées de $v$ sont non nulles. Puis

$$
a^{-n}p_n=v+a^{-2n}w.
$$

Le membre de droite tend vers $v$, y compris lorsque $a<0$. En prenant le module dans chaque coordonnée, on obtient pour $i\in\{1,2\}$

$$
|(p_n)_i|\sim |v_i|\,|a|^n.
$$

D'après la Q14, pour $k_1,k_2\geq 0$, le terme général de la série demandée vérifie

$$
(p_n)_1^{2k_1}(p_n)_2^{2k_2}|\widehat\psi(p_n)|^2 \sim \frac{|v_1|^{2k_1}|v_2|^{2k_2}}{4b^2} \left(\frac{|a|^{k_1+k_2}}{b}\right)^{2n}.
$$

Un facteur d'exposant zéro vaut $1$, même si la coordonnée est nulle. La constante de l'équivalent est strictement positive. La comparaison avec la série géométrique donne la convergence exactement lorsque

$$
\boxed{k_1+k_2<\frac{\ln b}{\ln|a|}}.
$$

À l'égalité, le terme général tend vers une constante strictement positive.

> [!PIEGE]
> Un équivalent pour la norme du vecteur ne garantit la croissance d'aucune coordonnée fixée. Pour la série de la Q15, l'argument sur les axes propres permet de traiter tous les choix de $k_1$ et $k_2$.

### Q16

> [!INDICATION]
> Supposez $\psi\in C^k$ et choisissez une dérivée mixte d'ordre total $k$. Faites apparaître les puissances des deux coordonnées dans ses coefficients de Fourier.

> [!INDICATION]
> Appliquez l'inégalité de Bessel de l'énoncé à un ensemble fini de fréquences de la Q14. Comparez avec les sommes partielles de la Q15.

#### Solution

La suffisance est la Q12. Supposons $\psi\in C^k$ et fixons $k_1+k_2=k$ avec $k_1,k_2\geq 0$. La fonction $g=\partial_1^{k_1}\partial_2^{k_2}\psi$ est continue et périodique. On intègre par parties dans chacune des coordonnées, l'autre étant fixée. À chaque ordre intermédiaire, les dérivées sont continues et les termes de bord en zéro et en un s'annulent par périodicité. On obtient

$$
\widehat g(p)=(2\pi i)^k p_1^{k_1}p_2^{k_2}\widehat\psi(p).
$$

L'inégalité de Bessel admise, appliquée à $g$ et à l'ensemble des fréquences distinctes $p_0,\ldots,p_N$, donne

$$
(2\pi)^{2k}\sum_{n=0}^{N}(p_n)_1^{2k_1}(p_n)_2^{2k_2}|\widehat\psi(p_n)|^2 \leq\iint_{\Delta_0}|g(x)|^2\,dx.
$$

Comme $g$ est bornée sur le carré fermé, l'intégrale à droite de Bessel est finie et indépendante de $N$.

Les sommes partielles de la série positive de la Q15 sont donc bornées. Cette question impose $k<\ln b/\ln|a|$. Pour ce choix de $\varphi$,

$$
\boxed{\psi\in C^k(\mathbb{R}^2)\iff k<\frac{\ln b}{\ln|a|}}.
$$

> [!METHODE]
> Lorsqu'on cherche une condition nécessaire de régularité, on peut supposer la dérivée continue, puis tester ses coefficients sur des fréquences où ceux-ci sont connus. Bessel donne une borne commune à toutes les sommes partielles testées.

## Bilan

- **Prouver la régularité.** Majorer les séries des dérivées à tous les ordres utiles (Q1 et Q12). En présence d'une matrice itérée, commencer par choisir une base propre.
- **Établir l'obstruction.** Transférer les dérivées aux coefficients par intégration par parties. Exploiter la convergence vers zéro (Q3) ou l'inégalité de Bessel (Q16). Au seuil, vérifier la limite du terme général avant de conclure.
- **Changer de domaine.** Pour intégrer une fonction périodique, découper les deux domaines en pièces reliées par des translations du réseau (Q8 et Q9). Pour transformer un coefficient, contrôler aussi la périodicité de l'exponentielle (Q13).
- **Suivre la croissance d'une fréquence.** Vérifier la distinction des fréquences (Q14), puis étudier les coordonnées de la projection suivant la direction dilatée (Q15).

Avant de reprendre le problème, revoir la convergence normale et la dérivation des séries de fonctions, la réduction d'une matrice réelle de taille $2$, les parties entières et le changement de variables. Les Q1 à Q3 forment un exercice autonome sur la régularité d'une série à fréquences géométriques. Les Q10 à Q11 illustrent la résolution d'une équation de composition par une série et une estimation en norme uniforme.
