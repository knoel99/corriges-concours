# X M prime — Première composition de mathématiques 1991 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures. Le fil directeur est la façon dont un opérateur agit sur des vecteurs ou des fonctions indexés par les entiers.

- **Partie I.** À partir d'un opérateur diagonal et de deux opérateurs de décalage, on étudie la stabilité de sous-espaces et la commutation. La question I.2 demande de distinguer les cas selon les zéros des coefficients. Un tableau des indices où chaque déplacement est possible aide à organiser la preuve.
- **Partie II.** Les restrictions à un sous-espace de dimension finie permettent de calculer des adjoints et d'étudier une forme hermitienne. Les deux dernières questions demandent de passer d'une formule d'exponentielle à une description géométrique complète.
- **Partie III.** On exploite un changement de variable sur les fonctions périodiques, puis on dérive la famille d'opérateurs. La dernière question relie les déplacements de fréquences aux décalages de la partie I.

Les commutateurs de I.1 et les débuts de la partie II donnent des calculs courts. Si la détermination des orbites prend du temps, passer aux questions III.1 à III.3, qui utilisent directement les définitions des applications $u_a$ et $U_t$. Garder du temps pour les deux réciproques les plus délicates, en II.6 et III.2.

## Partie I

**Rappel de cours.** Dans une base de vecteurs propres, une valeur propre simple correspond à une droite propre. Un endomorphisme qui commute avec l'opérateur préserve ses espaces propres. Ici, chaque vecteur est une combinaison linéaire finie de vecteurs de base, même si la famille entière est indexée par $\mathbb Z$.

### Q1

> [!INDICATION]
> Appliquer les deux produits dans le commutateur à un même vecteur de base. Comparer les valeurs propres de $A$ qui apparaissent.

#### Solution

Les opérateurs $B_\nu$ et $C_\nu$ décalent respectivement l'indice de $+1$ et $-1$. Sur $\phi_n$, le commutateur avec $A$ multiplie l'image décalée par la différence entre la valeur propre d'arrivée et celle de départ. Par exemple,

$$[A,B_\nu]\phi_n=\bigl(2i(n+1)-2in\bigr)B_\nu\phi_n$$

On obtient, sur toute la base,

$$\boxed{[A,B_\nu]=2iB_\nu}$$

$$\boxed{[A,C_\nu]=-2iC_\nu}$$

Comme $D_\nu=B_\nu+C_\nu$, la linéarité du commutateur donne

$$\boxed{[A,D_\nu]=2i(B_\nu-C_\nu)}$$

> [!METHODE]
> Pour un endomorphisme diagonal et un opérateur de décalage, le commutateur sur un vecteur propre dépend de la différence des valeurs propres d'arrivée et de départ. L'ordre $AB-BA$ fixe le signe de la différence.

### Q2

> [!INDICATION]
> Utiliser le résultat admis pour ramener la stabilité d'un sous-espace à une propriété de son ensemble d'indices.

> [!INDICATION]
> Dans chaque cas, repérer les indices où un déplacement s'arrête. Partir ensuite d'un indice quelconque et suivre les déplacements encore possibles.

#### Solution

D'après le résultat admis, un sous-espace stable par $A$ s'écrit $W=\bigoplus_{n\in J}\mathbb C\phi_n$ pour un ensemble $J\subseteq\mathbb Z$. Notons $b_n=\nu+1+2n$ et $c_n=\nu+1-2n$. La stabilité supplémentaire par $B_\nu$ et $C_\nu$ équivaut aux deux règles suivantes pour chaque $n\in J$.

- Si $b_n\ne 0$, alors $n+1\in J$.
- Si $c_n\ne 0$, alors $n-1\in J$.

**a)** Si $\nu$ n'est pas un entier impair, tous les coefficients sont non nuls. Tout indice présent dans $J$ impose, par itération dans les deux sens, la présence de tous les entiers. **Les seuls sous-espaces invariants sont $\{0\}$ et $E$.**

**b)** Pour $\nu=-2m-1$, les seuls zéros sont $b_m$ et $c_{-m}$. Les deux règles montrent que l'intervalle entier de $-m$ à $m$ est stable et que tout indice de cet intervalle permet d'atteindre tous les autres. Un indice $n<-m$ atteint $-m$ par applications successives de $B_\nu$. Un indice $n>m$ atteint $m$ par applications successives de $C_\nu$. Tout invariant non nul contient donc

$$\boxed{E^0=\bigoplus_{n=-m}^{m}\mathbb C\phi_n}$$

**Ce sous-espace est l'unique invariant minimal non nul.**

**c)** Pour $\nu=2m+1$, les seuls zéros sont $b_{-m-1}$ et $c_{m+1}$. Chaque demi-droite d'indices $n\le -m-1$ ou $n\ge m+1$ est stable. À l'intérieur de chacune, tout indice permet d'atteindre tous les autres. Enfin, un indice compris entre $-m$ et $m$ atteint les deux demi-droites en itérant les décalages respectifs. Tout invariant non nul contient donc l'un au moins des deux invariants minimaux

$$\boxed{E_-=\bigoplus_{n\le -m-1}\mathbb C\phi_n}$$

$$\boxed{E_+=\bigoplus_{n\ge m+1}\mathbb C\phi_n}$$

On peut retrouver le résultat admis sur les sous-espaces stables par $A$ à l'aide d'un polynôme. Soit $v\in W$ et soit $F$ l'ensemble fini des indices de ses composantes non nulles. Pour $n\in F$, le polynôme

$$P_n(X)=\prod_{j\in F\setminus\{n\}}\frac{X-2ij}{2in-2ij}$$

vaut $1$ en $2in$ et $0$ aux autres valeurs propres intervenant dans $v$. Comme $W$ est stable par $A$, il est stable par $P_n(A)$. Le vecteur $P_n(A)v$ est alors la composante de $v$ sur $\mathbb C\phi_n$, ce qui justifie la décomposition par indices.

> [!METHODE]
> Pour établir la minimalité, partir d'un sous-espace invariant non nul inclus dans le candidat et montrer qu'à partir d'un seul de ses indices on retrouve tous ceux du candidat. Pour établir que la liste est complète, partir d'un invariant quelconque et montrer qu'il contient au moins un candidat.

### Q3

> [!INDICATION]
> Exploiter d'abord la commutation avec l'opérateur diagonal, puis comparer les coefficients associés à deux indices voisins.

> [!INDICATION]
> Pour une paire $(n,n+1)$ donnée, examiner séparément le passage de $n$ à $n+1$ et le passage inverse.

#### Solution

Soit $R$ un endomorphisme qui commute avec les trois opérateurs. Comme il commute avec $A$, il préserve chacun de ses espaces propres, qui sont les droites $\mathbb C\phi_n$. Écrivons $R\phi_n=\lambda_n\phi_n$. Les commutations avec $B_\nu$ sur $\phi_n$ et avec $C_\nu$ sur $\phi_{n+1}$ imposent respectivement

$$b_n(\lambda_{n+1}-\lambda_n)=0$$

$$c_{n+1}(\lambda_{n+1}-\lambda_n)=0$$

Or $b_n-c_{n+1}=4n+2$ est non nul pour tout $n\in\mathbb Z$. Il vient $\lambda_{n+1}=\lambda_n$, donc tous les $\lambda_n$ sont égaux. Les multiples de l'identité commutent bien avec les trois opérateurs. **Le commutant commun est $\mathbb C\,\mathrm{Id}_E$.**

> [!PIEGE]
> Lorsqu'un coefficient de décalage s'annule, la commutation avec ce seul décalage ne donne plus d'égalité entre les deux indices concernés. Vérifier aussi le déplacement dans l'autre sens.

## Partie II

**Rappel de cours.** Dans une base orthonormale complexe, la matrice de l'adjoint s'obtient par transposition puis conjugaison. Pour un opérateur $T$ hermitien, la forme $(Tx\mid x)$ est réelle. Ses coefficients diagonaux dans une base orthonormale de vecteurs propres de $T$ peuvent être de signes différents.

L'équation $TS+S^*T=0$ traduit l'annulation de la dérivée de cette forme le long des trajectoires de $y'=Sy$. Elle relie les calculs de matrices des premières questions à la géométrie des orbites.

### Q1

> [!INDICATION]
> Déterminer la dimension de $E^0$ pour cette valeur de $\nu$ et appliquer les opérateurs aux vecteurs de sa base.

#### Solution

Pour $\nu=-1$, on a $m=0$ et $E^0=\mathbb C\phi_0$. Les trois opérateurs $A$, $B_{-1}$ et $C_{-1}$ annulent $\phi_0$. **Les quatre restrictions $A^0$, $B_{-1}^0$, $C_{-1}^0$ et $D_{-1}^0$ sont donc nulles.**

Dans la formule de $B_\nu\phi_0$ comme dans celle de $C_\nu\phi_0$, le coefficient est $\nu+1$. On peut donc évaluer dans $E$ avant de restreindre à la droite $E^0$.

### Q2

> [!INDICATION]
> En a), calculer l'adjoint de $A^0$ dans la base donnée et revenir aux espaces propres.

> [!INDICATION]
> En b), supposer $T$ diagonal et calculer un coefficient situé juste sous la diagonale de $TD_\nu^0+(D_\nu^0)^*T$.

> [!INDICATION]
> En c), revenir au commutateur de I.1. Vérifier la condition relative à $T$ sur une différence de deux produits.

#### Solution

**a)** Dans la base orthonormale donnée, $A^0$ est diagonale de coefficients imaginaires purs. Ainsi $(A^0)^*=-A^0$ et l'équation d'antihermiticité relative à $T$ équivaut à $TA^0=A^0T$. Les espaces propres de $A^0$ sont les droites $\mathbb C\phi_n$. La commutation équivaut donc à la préservation de chacune de ces droites. **La condition cherchée est que $T$ soit diagonal dans la base donnée.**

**b)** Supposons $T$ diagonal et notons $d_n=(T\phi_n\mid\phi_n)$. Ces nombres sont réels et non nuls. L'endomorphisme $TD_\nu^0+(D_\nu^0)^*T$ est hermitien et seuls ses coefficients reliant des indices adjacents peuvent être non nuls. Pour $-m\le n<m$, le coefficient de $\phi_{n+1}$ dans l'image de $\phi_n$ par cet opérateur vaut

$$2(n-m)d_{n+1}-2(m+n+1)d_n$$

L'annulation de ces coefficients suffit, puisque les coefficients symétriques sont leurs conjugués. Elle équivaut à la récurrence

$$d_{n+1}=-\frac{m+n+1}{m-n}d_n$$

En itérant à partir de $-m$, on obtient

$$\boxed{d_n=k(-1)^n\frac{(m+n)!(m-n)!}{(2m)!}}$$

Ici $k=(-1)^m d_{-m}$ est réel non nul. Comme $\dfrac{(2m)!}{(m-n)!}$ est le produit décroissant de $2m$ à $m+1-n$, avec produit vide pour $n=-m$, c'est bien la formule demandée. Réciproquement, ces coefficients vérifient la récurrence et définissent un $T$ diagonal hermitien inversible pour tout $k\in\mathbb R\setminus\{0\}$.

**c)** Si $TS=-S^*T$ et $TR=-R^*T$, alors $TSR=S^*R^*T$ et $TRS=R^*S^*T$. Par soustraction,

$$T[S,R]=-[S,R]^*T$$

D'après I.1, appliquée aux restrictions sur $E^0$,

$$i(B_\nu^0-C_\nu^0)=\tfrac12[A^0,D_\nu^0]$$

La multiplication par le réel $1/2$ préserve l'antihermiticité relative à $T$. **L'opérateur $i(B_\nu^0-C_\nu^0)$ est donc antihermitien relativement à $T$.**

Pour détailler l'itération de b), le passage de $-m$ à $n$ fait apparaître $m+n$ rapports. Leurs numérateurs, pris en valeur absolue, sont les entiers de $1$ à $m+n$. Leurs dénominateurs sont les entiers de $2m$ à $m+1-n$, dans l'ordre décroissant. Il y a un changement de signe à chaque étape. Cette lecture donne aussi la valeur au premier indice, où aucun facteur n'intervient.

> [!PIEGE]
> Hermitien et inversible autorise des coefficients diagonaux négatifs. La récurrence peut faire alterner les signes. Une forme hermitienne ainsi obtenue peut être indéfinie.

### Q3

> [!INDICATION]
> Développer $x$ dans la base orthonormale des $\phi_n$ pour utiliser la diagonale de $T$. Les $x_j$ sont réels.

#### Solution

Pour $m=1$, les coordonnées de $x$ dans la base $(\phi_{-1},\phi_0,\phi_1)$ sont

$$\begin{pmatrix}
(x_1-ix_3)/\sqrt{2}\\
\sqrt{2}\,x_2\\
(x_1+ix_3)/\sqrt{2}
\end{pmatrix}$$

On multiplie les carrés de leurs modules par les coefficients diagonaux de $T$, respectivement $1$, $-1/2$ et $1$. Comme les $x_j$ sont réels, on obtient

$$\boxed{(Tx\mid x)=x_1^2-x_2^2+x_3^2}$$

Autrement dit, les $\psi_j$ sont deux à deux orthogonaux pour la forme $(Tx\mid y)$. Pour $\psi_1$ et $\psi_3$, les produits croisés venant des deux coordonnées extérieures se compensent. Le facteur $\sqrt{2}$ devant $\phi_0$ transforme son coefficient $-1/2$ en $-1$.

### Q4

> [!INDICATION]
> Dériver les deux arguments du produit scalaire. Ramener les deux opérateurs du même côté en utilisant l'adjoint.

#### Solution

Posons $y(t)=e^{tA^0}x$. La dérivation de l'exponentielle donne $y'(t)=A^0y(t)$. En dérivant le produit scalaire puis en utilisant l'adjoint,

$$f'(t)=\bigl((TA^0+(A^0)^*T)y(t)\mid y(t)\bigr)$$

Le terme entre parenthèses s'annule par II.2a. **La fonction est constante**, et sa valeur en $0$ donne

$$\boxed{f(t)=x_1^2-x_2^2+x_3^2}$$

Le calcul s'applique de la même manière à toute solution de $y'=Sy$ avec $TS+S^*T=0$. En particulier, les trajectoires de II.6 conservent aussi la forme calculée en II.3. Cette conservation donne une équation de niveau, et la description de l'orbite exacte exige encore d'étudier quels points sont atteints.

### Q5

> [!INDICATION]
> Calculer l'action de $A^0$ sur chacun des $\psi_j$, puis examiner son carré sur le plan où il agit.

> [!INDICATION]
> Dans la série exponentielle, regrouper les termes pairs et impairs et reconnaître deux séries usuelles.

#### Solution

Les expressions de $\psi_1,\psi_2,\psi_3$ dans la base des $\phi_n$ donnent

$$A^0\psi_1=2\psi_3$$

$$A^0\psi_2=0$$

$$A^0\psi_3=-2\psi_1$$

Sur le plan engendré par $\psi_1$ et $\psi_3$, le carré de $A^0$ vaut $-4\,\mathrm{Id}$. En séparant les termes pairs et impairs dans la série de l'exponentielle, l'application dans les coordonnées $(x_1,x_3)$ est une rotation d'angle $2t$. La deuxième coordonnée est fixe.

L'orbite dans $E_r^0$ est donc **le cercle du plan $y_2=x_2$, de centre $x_2\psi_2$ et de rayon $\sqrt{x_1^2+x_3^2}$** dans les coordonnées de la base $(\psi_1,\psi_2,\psi_3)$. Si le rayon est nul, l'orbite est le point $x$.

On peut lire explicitement la rotation en factorisant $-4$ à chaque application de $(A^0)^2$ sur le plan $(\psi_1,\psi_3)$. Pour $y=e^{tA^0}x$,

$$y_1=x_1\cos(2t)-x_3\sin(2t)$$

$$y_3=x_1\sin(2t)+x_3\cos(2t)$$

Comme $2t$ parcourt $\mathbb R$, chaque angle est réalisé. Cela montre que l'orbite est le cercle entier lorsque le rayon est positif.

### Q6

> [!INDICATION]
> Calculer l'action de $D_{-3}^0$ sur les trois vecteurs de la nouvelle base, puis rechercher des vecteurs propres réels.

> [!INDICATION]
> Dans les coordonnées propres, suivre les signes et le produit des deux coordonnées qui varient. Examiner le cas où l'une d'elles est nulle.

#### Solution

Pour $\nu=-3$, on a

$$D_{-3}^0\psi_1=-4\psi_2$$

$$D_{-3}^0\psi_2=-4\psi_1$$

$$D_{-3}^0\psi_3=0$$

Les vecteurs $\psi_1+\psi_2$ et $\psi_1-\psi_2$ ont pour valeurs propres respectives $-4$ et $4$. Si $y=e^{tD_{-3}^0}x$, l'exponentielle agit donc dans les coordonnées somme et différence selon

$$y_1+y_2=e^{-4t}(x_1+x_2)$$

$$y_1-y_2=e^{4t}(x_1-x_2)$$

$$y_3=x_3$$

Posons $c=x_1^2-x_2^2$. Le produit $(y_1+y_2)(y_1-y_2)$ vaut $c$. Pour $c\ne 0$, les signes de ces deux facteurs sont conservés. Réciproquement, si $y$ vérifie l'égalité du produit, la condition de signe et $y_3=x_3$, le rapport $(y_1+y_2)/(x_1+x_2)$ est strictement positif. Il détermine un unique $t$ dans la première équation et l'égalité du produit impose la deuxième.

- Si $c>0$, l'orbite est **la branche de l'hyperbole** $y_1^2-y_2^2=c$ dans le plan $y_3=x_3$ où $y_1$ a le signe de $x_1$. En effet les deux facteurs $y_1+y_2$ et $y_1-y_2$ y ont le signe de $y_1$.
- Si $c<0$, l'orbite est **la branche de la même hyperbole** où $y_2$ a le signe de $x_2$. Les deux facteurs ont alors des signes opposés, et $y_1+y_2$ a le signe de $y_2$.
- Si $c=0$ et $(x_1,x_2)\ne(0,0)$, un seul facteur est non nul et son multiplicateur parcourt $\mathbb R_{>0}$. L'orbite est **la demi-droite** des points de coordonnées $(\lambda x_1,\lambda x_2,x_3)$ pour $\lambda>0$.
- Si $(x_1,x_2)=(0,0)$, l'orbite est **le point fixe $x$**.

Pour retrouver la matrice, les deux vecteurs $\phi_{-1}$ et $\phi_1$ ont même image $-4\phi_0$. De son côté, $\phi_0$ a pour image $-2(\phi_{-1}+\phi_1)$. Le calcul dans la base $(\psi_1,\psi_2,\psi_3)$ exploite donc directement la somme et la différence des vecteurs extérieurs.

> [!METHODE]
> Une quantité conservée situe l'orbite sur une courbe de niveau. Pour déterminer l'orbite exacte, relever les signes conservés et résoudre les équations des coordonnées pour retrouver le temps de parcours. Examiner séparément les coordonnées initialement nulles.

## Partie III

**Rappel de cours.** Pour un changement de variable croissant $s=u(\theta)$, le facteur $u'(\theta)$ fait passer de $d\theta$ à $ds$. Pour dériver une puissance complexe $x^\alpha$ sur $x>0$, on écrit $\exp(\alpha\log x)$ avec le logarithme réel. Ces deux règles s'appliquent au même poids, d'abord pour les normes, puis pour le générateur.

### Q1

> [!INDICATION]
> Utiliser une branche d'arc tangente sur chaque intervalle du sujet. Près d'un pôle, exprimer la relation dans une coordonnée centrée au pôle.

> [!INDICATION]
> Composer les applications correspondant aux facteurs $a$ et $1/a$ pour déterminer l'inverse.

#### Solution

Entre deux pôles de la tangente, la relation $\tan(u_a(\theta))=a\tan\theta$ définit $u_a$ par la branche d'arc tangente correspondant à l'intervalle. Au voisinage d'un pôle $\theta_0=\pi/2+k\pi$, la relation entre les cotangentes dans la coordonnée centrée en $\theta_0$ donne, pour $h$ assez petit,

$$u_a(\theta_0+h)=\theta_0+\arctan(a^{-1}\tan h)$$

Cette expression vaut aussi en $h=0$, donc $u_a$ est de classe $C^\infty$ en tout point. La multiplication de la tangente par $a^{-1}$, effectuée sur le même intervalle, ramène à $\theta$ et les pôles sont fixes. Ainsi l'inverse de $u_a$ est $u_{1/a}$, lui aussi de classe $C^\infty$.

Hors des pôles, on différencie la relation des tangentes et on remplace $\tan(u_a(\theta))$ par $a\tan\theta$. Il vient

$$u_a'(\theta)=\frac{a(1+\tan^2\theta)}{1+a^2\tan^2\theta}$$

En multipliant numérateur et dénominateur par $\cos^2\theta$, puis en utilisant la continuité aux pôles, on obtient sur $\mathbb R$

$$\boxed{u_a'(\theta)=\frac{a}{a^2+(1-a^2)\cos^2\theta}}$$

Dans le voisinage du pôle $\theta_0$, écrivons $\delta=u_a(\theta_0+h)-\theta_0$. La tangente de $\theta_0+h$ vaut $-\cot h$, et celle de $\theta_0+\delta$ vaut $-\cot\delta$. Pour $h\ne 0$ proche de zéro, la branche choisie donne $\tan\delta=a^{-1}\tan h$. Ici $\delta$ tend vers $0$ car l'arc tangente de la branche initiale tend vers son extrémité lorsqu'on approche le pôle. On peut donc prendre l'arc tangente dans sa branche principale en coordonnée centrée.

### Q2

> [!INDICATION]
> Calculer le carré du module du poids, puis transporter l'intégrale en posant $s=u_a(\theta)$.

> [!INDICATION]
> Pour la nécessité, tester d'abord sur une constante puis sur une fonction lisse construite à partir du poids qui subsiste.

#### Solution

Notons $J_a=u_a'$. La définition par branches donne $u_a(\theta+\pi)=u_a(\theta)+\pi$ et $u_a$ fixe $0$ et $\pi$. Pour $J_a>0$, la puissance complexe est définie par le logarithme réel de $J_a$. Le carré du module du poids dans $U_t$ est

$$\left|J_a^{(\nu+1)/2}\right|^2=J_a^{1+\operatorname{Re}\nu}$$

Le changement de variable $s=u_a(\theta)$ absorbe un facteur $J_a$ et ramène l'égalité des normes à

$$\int_0^\pi (w(s)-1)|f(s)|^2\,ds=0$$

où

$$w(s)=\bigl(J_a(u_{1/a}(s))\bigr)^{\operatorname{Re}\nu}$$

Si $\operatorname{Re}\nu=0$, on a $w=1$ et l'égalité est vérifiée pour tout $t$. Réciproquement, si elle vaut pour tout $f\in F^r$, on peut prendre successivement $f=1$ et $f=\sqrt w$, car $w$ est strictement positive, lisse et $\pi$-périodique. En soustrayant les deux égalités obtenues,

$$\int_0^\pi (w(s)-1)^2\,ds=0$$

La continuité donne $w=1$. Pour $t\ne 0$, l'égalité $w(0)=a^{\operatorname{Re}\nu}$ impose $\operatorname{Re}\nu=0$, puisque $a=e^t\ne 1$. Ainsi **la famille $(U_t)$ est unitaire au sens demandé exactement pour $\operatorname{Re}\nu=0$**. L'opérateur $U_0$ est l'identité pour tout $\nu$.

La méthode de preuve fonctionne pour tout $r$ grâce à la régularité du poids transporté. En soustrayant le test constant du test avec $\sqrt w$, on fait apparaître un carré. La continuité impose alors son annulation en chaque point, y compris aux bornes.

> [!PIEGE]
> Le passage au carré du module et le changement de variable sont deux opérations différentes. La première prend la partie réelle de l'exposant et le double. La seconde retire exactement un facteur de jacobien.

### Q3

> [!INDICATION]
> Dériver séparément le poids et la fonction composée. Pour celle-ci, dériver l'identité des tangentes par rapport à $t$.

> [!INDICATION]
> Le dénominateur explicite de $u_a'$ en III.1 donne directement la dérivée du poids en $t=0$.

#### Solution

Pour $t=0$, on a $u_1(\theta)=\theta$ et $J_1(\theta)=1$. Hors des pôles, on dérive $\tan(u_{e^t}(\theta))=e^t\tan\theta$ par rapport à $t$, puis on évalue en $0$. Aux pôles, $u_{e^t}(\theta)$ est fixe et le membre de droite ci-dessous est nul. Ainsi

$$\left.\frac{\partial}{\partial t}u_{e^t}(\theta)\right|_{t=0}=\tfrac12\sin(2\theta)$$

La formule de III.1 donne

$$J_{e^t}(\theta)=\frac{e^t}{\cos^2\theta+e^{2t}\sin^2\theta}$$

En la dérivant en $t=0$, il vient

$$\left.\frac{\partial}{\partial t}J_{e^t}(\theta)\right|_{t=0}=\cos(2\theta)$$

Pour $f\in F^r$ avec $r>0$, la règle du produit et celle de la dérivation d'une composée donnent

$$\boxed{(U^0 f)(\theta)=\tfrac12\sin(2\theta)f'(\theta)+\tfrac{\nu+1}{2}\cos(2\theta)f(\theta)}$$

Pour le poids, la dérivée de $x^{(\nu+1)/2}$ en $x=1$ vaut $(\nu+1)/2$. Pour l'argument, la dérivée du membre de gauche de l'identité des tangentes comporte le facteur $1/\cos^2\theta$ en $t=0$. Multiplier par $\cos^2\theta$ donne $\sin\theta\cos\theta$, ce qui explique le facteur $1/2$ de la formule finale.

### Q4

> [!INDICATION]
> Regrouper les deux termes comportant des dérivées, puis intégrer par parties.

> [!INDICATION]
> Pour la nécessité, choisir des fonctions périodiques lisses qui rendent non nulle l'intégrale restante.

#### Solution

Posons $b(\theta)=\frac12\sin(2\theta)$, de sorte que $b'(\theta)=\cos(2\theta)$. Pour $f,g\in F^\infty$, les termes dérivés de la somme des intégrales forment $\int_0^\pi b(f\overline g)'$. Le terme de bord de son intégration par parties est nul par périodicité. Les termes d'ordre zéro apportent $(1+\operatorname{Re}\nu)\int_0^\pi b'f\overline g$. Il reste

$$\int_0^\pi \overline{g}\,U^0 f\,d\theta+\int_0^\pi \overline{U^0g}\,f\,d\theta=\operatorname{Re}\nu\int_0^\pi \cos(2\theta) f(\theta)\overline{g(\theta)}\,d\theta$$

Pour $f=1$ et $g(\theta)=\cos(2\theta)$, l'intégrale de droite vaut $\pi/2$ avant multiplication par $\operatorname{Re}\nu$. **L'opérateur $U^0$ est donc antihermitien au sens demandé exactement pour $\operatorname{Re}\nu=0$.**

La dérivée tombe, après intégration par parties, sur le coefficient $b$. On peut lire la condition d'antihermiticité comme l'identité entre $b'$ et la somme du coefficient d'ordre zéro et de son conjugué. Ici ces deux expressions sont des multiples de la même fonction $\cos(2\theta)$, ce qui permet de les comparer par un seul test.

### Q5

> [!INDICATION]
> Écrire le sinus et le cosinus en exponentielles. Que devient une fréquence lorsqu'on multiplie l'exponentielle correspondante par $e^{2i\theta}$ ou $e^{-2i\theta}$ ?

#### Solution

Pour les fonctions $\phi_n(\theta)=e^{2in\theta}$, on a $\phi_n'=2in\phi_n$. En écrivant le sinus et le cosinus en exponentielles dans le résultat de III.3, on trouve

$$U^0\phi_n=\tfrac14\bigl((\nu+1+2n)\phi_{n+1}+(\nu+1-2n)\phi_{n-1}\bigr)$$

Les fonctions $\phi_n$ sont linéairement indépendantes par orthogonalité sur $[0,\pi]$. Soit $\Phi$ l'isomorphisme de $E$ sur l'espace des polynômes trigonométriques $\pi$-périodiques qui envoie chaque vecteur de base de la partie I sur la fonction de même nom. Le calcul sur cette base donne

$$\boxed{U^0\circ\Phi=\tfrac14\,\Phi\circ D_\nu}$$

Pour voir l'origine des coefficients, $\cos(2\theta)\phi_n$ fournit la somme des deux modes voisins divisée par $2$. Dans le terme dérivé, $f'$ apporte le facteur $2in$ et le sinus fournit la différence des modes divisée par $2i$. Ces apports s'ajoutent pour le mode $n+1$ et se soustraient pour le mode $n-1$.

> [!PIEGE]
> Dans la partie I, une combinaison dans la base est finie. L'identification se fait donc sur les polynômes trigonométriques. Elle ne demande aucune convergence de séries de Fourier.

## Bilan

- **Algèbre linéaire.** Revoir les espaces propres, la stabilité et les commutateurs. I.2 et I.3 illustrent deux usages différents des indices voisins. Pour la stabilité, suivre les déplacements disponibles. Pour la commutation, examiner si au moins un des deux passages impose l'égalité des coefficients.
- **Adjoints et exponentielle.** En II.2, la symétrie hermitienne réduit le calcul à une seule diagonale adjacente. En II.5 et II.6, on lit l'exponentielle sur un plan invariant ou dans une base propre. Une équation de niveau et une condition de signe peuvent ensemble décrire toute l'orbite.
- **Analyse.** En III.1, le choix d'une coordonnée régulière résout la difficulté locale aux pôles. En III.2 et III.4, le changement de variable et l'intégration par parties ramènent des propriétés d'opérateurs à l'annulation d'une fonction. En III.5, les exponentielles complexes permettent de lire directement les coefficients des fréquences voisines.
