# X PC — Première composition de mathématiques 1999 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, part d'un calcul de résistance équivalente et le transpose aux matrices symétriques positives. La quantité fondamentale est une puissance dissipée pour un courant fixé. On obtient alors des propriétés algébriques et spectrales en raisonnant sur la répartition de ce courant.

- **Première partie, Q1 à Q4.** La compacité de la sphère et la réduction orthogonale permettent d'identifier les extrema d'une forme quadratique. On termine par la minimisation d'une fonction quadratique avec un terme linéaire.
- **Deuxième partie, Q5 à Q11.** Le calcul scalaire prépare la définition de la somme parallèle matricielle. La symétrie, les formules avec des inverses et l'associativité donnent la résistance équivalente et le partage des courants.
- **Troisième partie, Q12 et Q13.** On compare des problèmes de minimisation pour établir des inégalités sur les formes quadratiques, les traces et les valeurs propres minimales.

Q1 à Q5 et le calcul diagonal de Q8 sont des points d'appui accessibles. En Q6b, garder par écrit la fonction d'une seule variable vectorielle et le minimiseur, qui resserviront en Q10 et Q11. Pour Q9 et Q12, prendre le temps de préciser les variables sur lesquelles porte chaque minimum. En Q13c, les matrices diagonales permettent de chercher un exemple avec deux directions propres.

## Première partie — Propriétés des matrices symétriques

Le théorème spectral fournit une base orthonormée de vecteurs propres d'une matrice symétrique réelle. L'orthonormalité permet de calculer la norme et la forme quadratique dans cette même base. Sur la sphère, les carrés des coordonnées forment des poids de somme $1$.

**Rappel de cours.** Pour une matrice symétrique $M$, le développement de $q_M(x+h)$ utilise

$$
q_M(x+h)=q_M(x)+2(Mx\mid h)+q_M(h).
$$

Le terme croisé donne la différentielle. Le signe du dernier terme suffit à étudier les variations autour d'un point critique.

### Q1

> [!INDICATION]
> Quel théorème garantit à la fois l'existence de bornes finies et leur atteinte ? Vérifier ses deux hypothèses sur le domaine et la fonction.

#### Solution

La sphère unité $S$ est non vide puisque $n\ge 1$. Elle est fermée comme image réciproque de $\{1\}$ par la norme et elle est bornée. Elle est donc compacte dans $\mathbb R^n$.

La fonction $q_M$ est polynomiale en les coordonnées de $x$, donc continue. **Elle est bornée sur $S$ et y atteint ses deux bornes.**

> [!METHODE]
> En dimension finie, pour appliquer le théorème des bornes atteintes, donnez séparément la fermeture et la bornitude du domaine. Ici la norme fournit les deux arguments.

### Q2

> [!INDICATION]
> Choisir la base dans laquelle le théorème spectral rend le calcul de la forme quadratique immédiat.

> [!INDICATION]
> Sur la sphère, examiner la somme des carrés des coordonnées. Pour atteindre une borne, chercher un point de la sphère dont une seule coordonnée est non nulle.

#### Solution

Par le théorème spectral, il existe une base orthonormée $(e_1,\ldots,e_n)$ de vecteurs propres de $M$, associés aux valeurs propres $\lambda_1,\ldots,\lambda_n$. Pour $x=\sum_{k=1}^n x_ke_k$ dans $S$, on a

$$
q_M(x)=\sum_k\lambda_kx_k^2.
$$

Les coefficients $x_k^2$ sont positifs ou nuls et leur somme vaut $1$. Par conséquent, $q_M(x)$ est compris entre $\lambda_{\min}(M)$ et $\lambda_{\max}(M)$. Chacune de ces bornes est atteinte en prenant un vecteur propre unitaire associé à la valeur propre correspondante. Ainsi

$$
\boxed{\alpha=\lambda_{\min}(M).}
$$

$$
\boxed{\beta=\lambda_{\max}(M).}
$$

Pour un vecteur quelconque, la somme des poids est $\lVert x\rVert^2$. La même démonstration donne donc l'encadrement homogène suivant, valable aussi en $x=0$.

$$
q_M(x)\ge\lambda_{\min}(M)\lVert x\rVert^2.
$$

$$
q_M(x)\le\lambda_{\max}(M)\lVert x\rVert^2.
$$

Dans l'inégalité inférieure, l'écart est la somme des termes $(\lambda_k-\lambda_{\min}(M))x_k^2$, tous positifs ou nuls. L'égalité exige donc que les coordonnées associées aux valeurs propres strictement supérieures au minimum soient nulles. Cette lecture sera utile pour comprendre le cas d'égalité en Q13b.

### Q3

> [!INDICATION]
> Ramener un vecteur non nul à la sphère, puis distinguer le signe large et le signe strict au point où le minimum est atteint.

> [!INDICATION]
> Pour c), exprimer l'inversibilité en fonction des valeurs propres et utiliser le signe obtenu en a).

#### Solution

**a)** Pour $x\ne 0$, l'homogénéité donne

$$
q_M(x)=\lVert x\rVert^2 q_M\!\left(\frac{x}{\lVert x\rVert}\right).
$$

Il suffit donc de tester la positivité de $q_M$ sur $S$. D'après Q2, **$M$ est positive si et seulement si $\lambda_{\min}(M)\ge 0$.**

**b)** Si $\lambda_{\min}(M)>0$, la même identité donne $q_M(x)>0$ pour tout $x\ne 0$. Réciproquement, si $M$ est définie positive, $q_M$ est strictement positive au point de $S$ où elle atteint son minimum.

**$M$ est définie positive si et seulement si $\lambda_{\min}(M)>0$.**

**c)** Une matrice positive a toutes ses valeurs propres positives ou nulles. Elle est inversible exactement lorsque aucune d'elles n'est nulle. D'après b), **$M$ est définie positive si et seulement si elle est positive et inversible.**

> [!PIEGE]
> Le signe strict se teste sur les vecteurs non nuls. Pour passer à une minoration stricte sur la sphère, utilisez l'atteinte du minimum. Par exemple, une fonction strictement positive sur un ensemble ouvert peut approcher $0$ au bord.

### Q4

> [!INDICATION]
> Développer $f_M(x+h)$ en séparant les termes constants, linéaires et quadratiques en $h$.

> [!INDICATION]
> Après avoir déterminé le point critique, reprendre le même développement autour de ce point. Quel terme disparaît ?

#### Solution

**a)** La symétrie de $M$ donne, pour tous $x,h\in\mathbb R^n$,

$$
\mathrm df_M(x)[h]=2(Mx+c\mid h).
$$

La différentielle est nulle exactement lorsque $Mx+c=0$. Comme $M$ est inversible par Q3c, **l'unique point critique** est

$$
\boxed{x_0=-M^{-1}c.}
$$

**b)** Développons $f_M(x_0+h)-f_M(x_0)$ pour $h\in\mathbb R^n$. Le terme linéaire en $h$ est nul, puisque $Mx_0+c=0$. Il reste

$$
f_M(x_0+h)-f_M(x_0)=q_M(h).
$$

Ce terme est positif ou nul et ne s'annule que pour $h=0$. La borne inférieure est donc atteinte uniquement en $x_0$ et vaut

$$
\boxed{\inf_{x\in\mathbb R^n} f_M(x)=r-(c\mid M^{-1}c).}
$$

On peut retrouver la valeur du minimum en évaluant $f_M$ au point critique. On utilise $Mx_0=-c$, ce qui donne $f_M(x_0)=r+(c\mid x_0)$. La substitution de $x_0=-M^{-1}c$ donne la valeur annoncée.

> [!METHODE]
> Le terme linéaire fixe le point autour duquel centrer la fonction. La partie quadratique contrôle ensuite tout l'écart à la valeur au centre. La stricte positivité de cette partie justifie à la fois le caractère global et l'unicité du minimum.

## Deuxième partie — L’addition parallèle

Le partage du courant total laisse une seule variable libre dans un montage à deux branches. La substitution $z=x-y$ permet d'appliquer les résultats de la première partie à cette variable.

**Rappel de cours.** L'inverse d'un produit de matrices inversibles s'écrit dans l'ordre inverse. En particulier,

$$
(UV)^{-1}=V^{-1}U^{-1}.
$$

Pour des matrices symétriques, la connaissance de la forme quadratique suffit à retrouver la matrice. L'identité de polarisation récupère le produit bilinéaire pour tous $u,v$.

$$
(Mu\mid v)=\frac{q_M(u+v)-q_M(u-v)}{4}.
$$

On récupère les coefficients de $M$ en prenant des vecteurs de la base canonique pour $u$ et $v$. Cette propriété permet de prouver en Q9 une égalité matricielle en établissant l'égalité des coûts pour chaque courant.

### Q5

> [!INDICATION]
> Éliminer $z$ avec la contrainte de somme. Mettre le polynôme en $y$ sous forme canonique pour lire son minimum et son minimiseur.

> [!INDICATION]
> Pour l'interprétation physique, comparer les chutes de tension dans les deux branches et identifier la grandeur que représente le coût à minimiser.

#### Solution

**a)** La contrainte impose $z=x-y$. On complète le carré

$$
ay^2+b(x-y)^2=(a+b)\left(y-\frac{bx}{a+b}\right)^2+\frac{ab}{a+b}x^2.
$$

Comme $a+b>0$, **le minimum vaut $(a//b)x^2$.**

**b)** Le carré s'annule pour une seule valeur de $y$. L'unique couple réalisant le minimum est

$$
\boxed{(y_0,z_0)=\left(\frac{b}{a+b}x,\frac{a}{a+b}x\right).}
$$

**c)** Les deux branches ont la même tension $U$. La loi d'Ohm impose $ay=bz$, tandis que la loi des nœuds impose $y+z=x$. Le couple de b) vérifie ces deux conditions et correspond à l'unique répartition physique. La tension est donnée par

$$
\boxed{U=(a//b)x.}
$$

La **résistance équivalente est $a//b$**. La puissance totale dissipée, $ay_0^2+bz_0^2$, est minimale parmi les répartitions de courant de somme $x$. Si une résistance est nulle, elle reçoit tout le courant et la tension commune est nulle.

Les formules des courants restent valables pour les deux signes de $x$. Quand $x>0$ et que les deux résistances sont strictement positives, la plus petite résistance reçoit le courant le plus grand. Pour relier le calcul de tension à celui de puissance, on peut écrire

$$
ay_0^2+bz_0^2=U(y_0+z_0).
$$

Le membre de droite est $Ux$. Cette relation est valable aussi pour $x=0$, et le calcul de $U$ par la loi d'Ohm évite alors toute division par $x$.

### Q6

> [!INDICATION]
> Appeler $T$ la somme $A+B$ et étudier sa forme quadratique. Dans le produit à transformer, remplacer l'un des facteurs extérieurs par sa différence avec $T$.

> [!INDICATION]
> Pour b), éliminer $z$. Développer la forme quadratique restante en utilisant la symétrie de $B$, puis identifier les trois paramètres de Q4. Pour c), spécialiser le produit de a) à l'ordre un.

#### Solution

**a)** Posons $T=A+B$. Pour $x\ne 0$, le terme correspondant à une matrice définie positive dans $q_T(x)=q_A(x)+q_B(x)$ est strictement positif et l'autre est positif ou nul. Ainsi $T$ est définie positive, donc inversible. En utilisant $B=T-A$, on trouve

$$
AT^{-1}B=A-AT^{-1}A.
$$

Le membre de droite est symétrique. Par transposition, puis en écrivant $A=T-B$, on obtient

$$
BT^{-1}A=AT^{-1}B.
$$

$$
BT^{-1}A=B-BT^{-1}B.
$$

**b)** Pour $x$ fixé, la quantité à minimiser est

$$
q_A(y)+q_B(x-y)=q_T(y)-2(Bx\mid y)+q_B(x).
$$

Par Q4, l'unique minimiseur est $y_0=T^{-1}Bx$. La valeur minimale est $q_B(x)-(Bx\mid T^{-1}Bx)$. Comme $B$ est symétrique, il s'agit de $q_M(x)$ avec

$$
\boxed{M=B-BT^{-1}B.}
$$

Cette matrice est symétrique car $B$ et $T^{-1}$ le sont. Pour tout $x$, la valeur minimale est la somme de deux quantités positives ou nulles. Ainsi **$M$ est positive**.

**c)** Notons $a$ et $b$ les uniques coefficients des matrices d'ordre un. Le produit de a) se réduit à $ab/(a+b)$. **La somme parallèle a pour seul coefficient $a//b$.**

Pour expliciter l'application de Q4b, on peut aussi écrire le coût sous forme centrée.

$$
q_A(y)+q_B(x-y)=q_T(y-y_0)+q_M(x).
$$

Le premier terme est strictement positif dès que $y$ s'écarte de $y_0$. La positivité définie de la somme des deux matrices suffit à fixer le partage de façon unique, même si une branche possède un noyau.

> [!PIEGE]
> En général les matrices ne commutent pas. La symétrie de $AT^{-1}B$ se déduit de son écriture comme différence de matrices symétriques. Conservez l'ordre des facteurs dans le carré complété comme dans les produits.

### Q7

> [!INDICATION]
> Pour a), exploiter les deux écritures de Q6a. Pour b), factoriser $BA^{-1}+I$ en mettant $A^{-1}$ à droite.

> [!INDICATION]
> Pour c), partir du produit matriciel de Q6a et l'inverser en respectant l'ordre des facteurs.

#### Solution

**a)** En échangeant $A$ et $B$ dans la formule de Q6, on obtient l'autre produit de Q6a. D'où **$A//B=B//A$.**

**b)** Si $A$ est définie positive, elle est inversible et l'on a $BA^{-1}+I=TA^{-1}$. En inversant ce produit, il vient

$$
\boxed{A//B=(BA^{-1}+I)^{-1}B.}
$$

**c)** Si $A$ et $B$ sont définies positives, $AT^{-1}B$ est un produit de matrices inversibles. Son inverse s'écrit

$$
(A//B)^{-1}=B^{-1}TA^{-1}.
$$

En remplaçant $T$ par $A+B$, on obtient $(A//B)^{-1}=B^{-1}+A^{-1}$. Par conséquent

$$
\boxed{A//B=(A^{-1}+B^{-1})^{-1}.}
$$

> [!METHODE]
> En b), l'écriture $TA^{-1}$ rend immédiatement visibles les deux facteurs inversibles. En c), la forme $B^{-1}TA^{-1}$ est utile parce que le remplacement de $T$ par $A+B$ place chaque matrice à côté de son inverse dans l'un des termes.

### Q8

> [!INDICATION]
> En a), effectuer le calcul diagonal coefficient par coefficient.

> [!INDICATION]
> En b), vérifier que $B$ envoie chaque espace propre de $A$ dans lui-même. Sur chaque espace stable, à quel endomorphisme peut-on appliquer le théorème spectral ?

#### Solution

**a)** Notons $a_i$ le coefficient diagonal de rang $i$ de la première matrice et $b_i$ celui de la seconde. Chaque somme $a_i+b_i$ est strictement positive puisque $A+B$ est définie positive. La formule de Q6 donne

$$
\boxed{A//B=\operatorname{diag}(a_1//b_1,\ldots,a_n//b_n).}
$$

**b)** Soit $E_\lambda$ un espace propre de $A$. La commutation donne $A(Bu)=\lambda Bu$ pour $u\in E_\lambda$. L'espace $E_\lambda$ est donc stable par $B$.

La restriction de $B$ à $E_\lambda$ est symétrique pour le produit scalaire induit et admet une base orthonormée de vecteurs propres. Les espaces propres de $A$ étant orthogonaux, la réunion de ces bases donne une base orthonormée commune. **Dans cette base, $A//B$ est diagonale**, avec, sur chaque direction propre commune, la somme parallèle des deux valeurs propres correspondantes.

La stabilité des espaces propres est utile même quand une valeur propre de $A$ est multiple. À l'intérieur de l'espace propre correspondant, $A$ agit par multiplication par un scalaire, ce qui laisse la liberté de choisir des vecteurs propres de $B$. C'est ainsi que l'on obtient les bons appariements pour le calcul.

> [!PIEGE]
> Le coefficient diagonal de la somme parallèle dépend des deux valeurs propres sur un même axe. Trier séparément les deux listes de valeurs propres peut donc produire de mauvais couples.

### Q9

> [!INDICATION]
> Pour chacun des deux parenthésages, vérifier d'abord que la somme extérieure est définie.

> [!INDICATION]
> Traduire chaque parenthésage par un minimum emboîté. Que deviennent les contraintes quand on élimine la variable qui représente la somme intermédiaire ?

#### Solution

Par Q6 et Q7c, $A//B$ est positive et inversible, donc définie positive. De plus, $B//C$ est positive par Q6. Les deux sommes parallèles de l'énoncé sont donc définies.

Fixons $x\in\mathbb R^n$. Notons $m(x)$ la borne inférieure du coût $q_A(u)+q_B(v)+q_C(w)$ sur les triplets de somme $x$.

Pour un couple $(s,w)$ de somme $x$, Q6b donne le coût minimal parmi les triplets tels que $u+v=s$. Ce coût vaut $q_{A//B}(s)+q_C(w)$. En le minimisant sur les couples de somme $x$, Q6b donne

$$
m(x)=q_{(A//B)//C}(x).
$$

On peut aussi fixer $(u,t)$ de somme $x$. On minimise alors d'abord sur les couples $(v,w)$ tels que $v+w=t$. Le coût minimal intérieur vaut alors $q_A(u)+q_{B//C}(t)$. En le minimisant sur les couples de somme $x$, on obtient

$$
m(x)=q_{A//(B//C)}(x).
$$

Les deux matrices symétriques ont donc la même forme quadratique. Par polarisation,

$$
\boxed{(A//B)//C=A//(B//C).}
$$

> [!METHODE]
> Pour montrer qu'une opération définie par minimisation est associative, écrivez l'ensemble des variables libres et la contrainte finale. Cette voie autorise ici une matrice $C$ singulière.

### Q10

> [!INDICATION]
> La deuxième égalité de l'énoncé caractérise le minimiseur de Q6b. Retrouver le second vecteur par la contrainte de somme.

> [!INDICATION]
> Multiplier chaque composante du couple par la matrice de sa branche, puis comparer les produits à l'aide de Q6a.

#### Solution

D'après Q6b, l'égalité des formes quadratiques de l'énoncé n'est réalisée que pour le couple minimisant. Celui-ci est donné par

$$
\boxed{y_0=T^{-1}Bx.}
$$

En soustrayant cette expression de $x$ et en utilisant $T=A+B$, on obtient

$$
\boxed{z_0=T^{-1}Ax.}
$$

On a bien $y_0+z_0=x$. Par les deux expressions du produit établies en Q6a,

$$
Ay_0=(A//B)x.
$$

$$
Bz_0=(A//B)x.
$$

**Le couple ainsi obtenu est l'unique solution des trois conditions.**

En substituant $z_0=x-y_0$ dans l'égalité $Ay_0=Bz_0$, on retrouve l'équation linéaire du point critique de Q6b, $Ty_0=Bx$. C'est le lien entre équilibre des tensions et minimisation du coût.

### Q11

> [!INDICATION]
> Associer chaque condition de Q10 à la loi des nœuds, à la loi d'Ohm généralisée ou à l'expression de la puissance. Quelle grandeur électrique est commune aux branches ?

> [!INDICATION]
> Lire les parenthèses de Q9 comme les étapes de remplacement de sous-réseaux par leur résistance équivalente.

#### Solution

Pour deux réseaux en parallèle, le courant total se répartit suivant $I=I_1+I_2$ et les tensions correspondantes des deux branches sont communes. D'après Q10, l'unique partage qui satisfait la loi d'Ohm généralisée avec cette tension commune vérifie

$$
\boxed{U=(A//B)I.}
$$

En effet, Q10 fournit $AI_1=U$ et $BI_2=U$. Réciproquement, le partage du courant et l'égalité des tensions imposent $(A+B)I_1=BI$, qui fixe $I_1$ de façon unique. La puissance totale dissipée est

$$
P=(AI_1\mid I_1)+(BI_2\mid I_2).
$$

**Pour un courant total fixé, le partage physique minimise cette puissance.** La valeur minimale est $(U\mid I)$.

Q9 signifie que **trois réseaux montés en parallèle ont la même résistance généralisée équivalente quel que soit le regroupement**. On peut ainsi commencer par remplacer le premier et le deuxième réseau, ou le deuxième et le troisième, par leur parallèle équivalent.

Les deux réseaux relient les mêmes entrées et sorties correspondantes. L'égalité des tensions se lit donc composante par composante. Dans chaque réseau, les termes hors diagonale de la matrice traduisent l'influence des autres courants sur la tension d'une entrée-sortie. La règle de répartition se calcule sur les vecteurs entiers.

Sous les hypothèses de Q9, le même raisonnement donne, pour trois branches, le minimum de la puissance dissipée par les trois réseaux à courant total imposé. Remplacer un sous-ensemble de branches par sa résistance équivalente conserve la relation entre sa tension commune et la somme de ses courants. C'est ce qui autorise le regroupement dans le calcul du montage complet.

## Troisième partie — Quelques propriétés de la somme parallèle

Deux comparaisons d'infima organisent la partie. Restreindre le domaine de minimisation peut augmenter la valeur minimale. Minorer le coût en chaque point du même domaine peut la diminuer. Q12 emploie la première idée et Q13b la seconde.

**Rappel de cours.** Pour des fonctions $f$ et $g$ minorées sur un même ensemble non vide $E$, on peut écrire

$$
\inf_E(f+g)\ge\inf_E f+\inf_E g.
$$

En effet, chaque fonction est supérieure ou égale à sa borne inférieure en chaque point. Il y a égalité lorsque $f$ et $g$ atteignent leurs minima en un même point.

### Q12

> [!INDICATION]
> Pour a), chercher dans la formule de Q6b un partage où chaque courant est proportionnel à $x$. Le paramètre restant relève de Q5.

> [!INDICATION]
> Pour b), comparer deux choix indépendants du partage à un seul choix commun. Pour c), refaire ce raisonnement en dimension un en autorisant les paires nulles.

> [!INDICATION]
> Pour d), représenter la trace comme une somme de valeurs de la forme quadratique sur une base orthonormée.

#### Solution

On prolonge l'opération scalaire par la convention **$0//0=0$**. Elle conserve la formule de Q5a, puisque le coût est alors identiquement nul. Elle donne aussi le prolongement continu à l'origine, car $0\le ab/(a+b)\le\min(a,b)$ si $a+b>0$.

**a)** Pour $x$ fixé, on restreint les décompositions de Q6b à celles de la forme $y=tx$ et $z=(1-t)x$, où le paramètre parcourt les réels. On obtient

$$
q_{A//B}(x)\le\inf_{t\in\mathbb R}\bigl(t^2 q_A(x)+(1-t)^2q_B(x)\bigr).
$$

En appliquant Q5a au membre de droite avec courant total $1$, on trouve

$$
\boxed{q_{A//B}(x)\le q_A(x)//q_B(x).}
$$

**b)** Pour toute décomposition $y+z=x$, Q6b minore $q_A(y)+q_C(z)$ par $q_{A//C}(x)$. De même, Q6b minore $q_B(y)+q_D(z)$ par $q_{B//D}(x)$. En additionnant, on en déduit

$$
q_{A//C}(x)+q_{B//D}(x)\le q_{A+B}(y)+q_{C+D}(z).
$$

On minimise le membre de droite sur les décompositions de $x$. Comme $A+B$ est définie positive et $C+D$ positive, Q6b donne

$$
\boxed{q_{A//C}(x)+q_{B//D}(x)\le q_{(A+B)//(C+D)}(x).}
$$

En série, le courant vectoriel est le même dans les deux réseaux et leurs tensions s'ajoutent. La résistance généralisée équivalente est donc la somme ordinaire. Le membre de gauche est la puissance à courant fixé dans la mise en série des deux parallèles $A//C$ et $B//D$. Leurs partages internes sont libres de différer.

Le membre de droite est la puissance dans la mise en parallèle des deux séries $A+B$ et $C+D$. Le courant traversant $A$ traverse aussi $B$. Le courant traversant $C$ traverse aussi $D$. **Cette contrainte de partage commun ne peut que relever le minimum de puissance.**

**c)** Dans les deux formules suivantes, les sommes portent sur les indices de $1$ à $k$. Pour tout $t\in\mathbb R$, Q5a appliquée à chaque paire avec courant total $1$ donne

$$
\sum_i(\alpha_i//\beta_i)\le\left(\sum_i\alpha_i\right)t^2+\left(\sum_i\beta_i\right)(1-t)^2.
$$

En minimisant à droite et en appliquant encore Q5a, on obtient

$$
\boxed{\sum_i(\alpha_i//\beta_i)\le\left(\sum_i\alpha_i\right)//\left(\sum_i\beta_i\right).}
$$

**d)** Soit $(e_1,\ldots,e_n)$ une base orthonormée. Pour une matrice $N$, sa trace est la somme des $(Ne_i\mid e_i)$. On applique a) à chaque $e_i$, puis c) aux suites $(q_A(e_i))$ et $(q_B(e_i))$, constituées de réels positifs ou nuls. Il vient

$$
\operatorname{Tr}(A//B)\le \sum_i\bigl(q_A(e_i)//q_B(e_i)\bigr).
$$

$$
\boxed{\operatorname{Tr}(A//B)\le(\operatorname{Tr}A)//(\operatorname{Tr}B).}
$$

> [!METHODE]
> Pour visualiser b), représentez le coût du premier montage avec deux paramètres libres $y_1$ et $y_2$. Les courants complémentaires valent $x-y_1$ et $x-y_2$. Le second montage impose $y_1=y_2$. Cette égalité restreint l'ensemble des partages admissibles du premier montage.

> [!PIEGE]
> La trace se calcule dans une base orthonormée quelconque commune aux trois formes quadratiques. Les nombres $q_A(e_i)$ et $q_B(e_i)$ sont alors des puissances pour les courants unitaires $e_i$. Il suffit de connaître leur signe pour appliquer c), même lorsque les matrices ne commutent pas.

### Q13

> [!INDICATION]
> Pour a), suivre un vecteur propre commun dans le produit de Q6a. Pour b), appliquer Q2 séparément aux deux termes du coût et minimiser la borne obtenue.

> [!INDICATION]
> Pour c), essayer deux matrices diagonales dont les minima se trouvent sur des axes différents. Calculer la somme parallèle en appariant les valeurs le long de chaque axe.

#### Solution

**a)** Soit $v$ un vecteur propre commun, tel que $Av=av$ et $Bv=bv$. Alors $Tv=(a+b)v$ et $a+b>0$ puisque $T$ est définie positive.

En appliquant le produit $AT^{-1}B$ à $v$, on obtient

$$
\boxed{(A//B)v=(a//b)v.}
$$

**b)** Posons $a=\lambda_{\min}(A)$ et $b=\lambda_{\min}(B)$. Par Q2 et homogénéité, toute décomposition $x=y+z$ vérifie

$$
q_A(y)+q_B(z)\ge a\lVert y\rVert^2+b\lVert z\rVert^2.
$$

Le minimum du membre de droite à somme fixée est $(a//b)\lVert x\rVert^2$, d'après Q6 et Q8a appliquées à $aI$ et $bI$. Ces matrices satisfont bien les hypothèses, car l'une au moins de $a$ et $b$ est strictement positive. Il suit que, pour tout $x$,

$$
q_{A//B}(x)\ge(a//b)\lVert x\rVert^2.
$$

En prenant le minimum sur la sphère unité et en utilisant Q2, on conclut

$$
\boxed{\lambda_{\min}(A//B)\ge\lambda_{\min}(A)//\lambda_{\min}(B).}
$$

**c)** **L'inégalité peut être stricte.** Prenons

$$
A=\begin{pmatrix}1&0\\0&2\end{pmatrix}.
$$

$$
B=\begin{pmatrix}2&0\\0&1\end{pmatrix}.
$$

Les deux valeurs propres minimales valent $1$. Par Q8a, $A//B=\frac23 I_2$. Or

$$
\lambda_{\min}(A)//\lambda_{\min}(B)=\frac12.
$$

La valeur propre minimale de $A//B$, égale à $\frac23$, est donc strictement supérieure au membre de droite.

**Cas d'égalité en b).** Si $A$ et $B$ sont définies positives, l'égalité a lieu exactement lorsque leurs espaces propres minimaux ont un vecteur non nul en commun. En effet, s'il y a égalité, on prend un vecteur unitaire $x$ réalisant le minimum de $q_{A//B}$ et le couple $(y_0,z_0)$ qui réalise son coût.

Pour atteindre la borne, il faut l'égalité dans la minoration des deux formes et dans la minimisation du coût de $aI$ et $bI$. Cette dernière impose

$$
y_0=\frac{b}{a+b}x.
$$

$$
z_0=\frac{a}{a+b}x.
$$

Comme $a$ et $b$ sont strictement positifs, les deux courants sont non nuls. L'égalité dans l'encadrement de Q2 signifie alors que $x$ appartient aux deux espaces propres minimaux. La réciproque découle de a) et de la borne de b). Si l'une des matrices est singulière, le membre de droite vaut $0$. En prenant un vecteur unitaire dans le noyau de cette matrice et en lui attribuant tout le courant, on obtient un coût nul, donc l'égalité.

## Bilan

- **Passer du spectre aux formes quadratiques.** Retrouver les deux bornes de Q2 dans une base orthonormée propre, puis préciser les conditions d'égalité. Réutiliser en Q13 le fait que la minoration par la valeur propre minimale vaut pour tous les vecteurs.
- **Calculer un minimum quadratique sous contrainte.** Réduire à une variable grâce à la contrainte de somme. Identifier la partie quadratique et le terme linéaire, puis exploiter la positivité définie. Refaire ensemble Q5, Q6b et Q10 pour suivre le passage du modèle scalaire au modèle matriciel.
- **Comparer des valeurs minimales.** En Q9, éliminer les sommes intermédiaires pour comparer les ensembles admissibles. En Q12a et Q12b, repérer le partage imposé qui restreint les possibilités. En Q13b, conserver toutes les décompositions et abaisser le coût en chaque point.
- **Exploiter une base orthonormée.** En Q8, la commutation permet de choisir une base de diagonalisation commune. En Q12d, n'importe quelle base orthonormée suffit à sommer les termes diagonaux. En Q13c, construire un exemple diagonal rend visibles les différentes directions propres minimales.

Les prérequis à revoir sont le théorème spectral réel, la polarisation, la différentielle d'une forme quadratique et les lois des circuits en série et en parallèle. Les preuves de Q6b, Q9 et Q12b se transposent à d'autres exercices où un coût minimal est défini par un partage sous contrainte.
