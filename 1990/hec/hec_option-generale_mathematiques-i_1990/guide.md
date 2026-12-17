# HEC Option générale — Mathématiques I 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un polynôme trigonométrique $g(t)=\sum_{k=1}^n a_k\sin(kt)$ a $n$ coefficients. Peut-on les déterminer en imposant $n$ valeurs de $g$ ? Le nombre d’équations est le bon, mais il reste à prouver que le système est inversible. Une seconde question est de savoir si, à mesure qu’on multiplie les nœuds, l’interpolant approche la fonction qui a fourni les données. Le sujet traite cette question pour la constante $1$.

- **Partie I :** lever une indétermination en zéro. Il faudra conserver non seulement la limite obtenue, mais aussi le maximum de la fonction sur le segment.
- **Partie II :** transformer les lignes d’un système matriciel en récurrence. Deux conditions aux extrémités sélectionnent les valeurs propres. C’est la partie la plus longue.
- **Partie III :** distinguer deux orthogonalités : l’une est une somme sur les nœuds, l’autre une intégrale sur $[0,\pi]$. La première donne les coefficients, la seconde mesure l’erreur.

**Organisation du travail.** Le cas $n=2$ en II.2 et le calcul d’intégrale en III.1(a) sont abordables indépendamment des passages plus techniques. En II.4, écrire explicitement les deux lignes extrêmes de la matrice évite de perdre un rang dans la récurrence. Réserver du temps pour III.3 : la convergence d’un coefficient fixé n’y suffit pas, car le nombre de coefficients augmente lui aussi.

## Partie I — Étude de la fonction $f$

La fonction vaut $0$ en zéro et $1/x-\cos x/\sin x$ pour $0<x\le\pi/2$. Les deux termes de la différence divergent en zéro ; c’est leur différence qu’il faut développer.

### Q1

**I.1 — Continuité.**

> [!INDICATION]
> Séparer les points où la formule définit une fonction continue du point où la valeur est prescrite à part.

> [!INDICATION]
> Réduire au même dénominateur. Dans le numérateur, jusqu’à quel ordre faut-il développer le sinus pour qu’un terme subsiste ?

#### Solution

Sur $]0,\pi/2]$, les fonctions intervenant dans la formule sont continues et les dénominateurs sont non nuls. À droite de zéro, écrivons
$$f(x)=\frac{\sin x-x\cos x}{x\sin x}.$$
Le développement de $\sin x$ à l’ordre trois et celui de $\cos x$ à l’ordre deux donnent
$$\begin{aligned}
\sin x-x\cos x
&=\left(x-\frac{x^3}{6}+o(x^3)\right)-x\left(1-\frac{x^2}{2}+o(x^2)\right)\\
&=\frac{x^3}{3}+o(x^3).
\end{aligned}$$
Le dénominateur est équivalent à $x^2$. Par division,
$$f(x)=\frac{x}{3}+o(x).$$
En particulier, $f(x)$ tend vers $0$, qui est la valeur prescrite : **$f$ est continue sur tout le segment.**

> [!PIEGE]
> Savoir que $1/x$ et $\cos x/\sin x$ sont équivalents ne permet pas de soustraire leurs équivalents. Il faut connaître le premier terme qui ne s’annule pas dans la différence.

### Q2

**I.2 — Dérivée hors de zéro.**

> [!INDICATION]
> Repartir de la différence initiale plutôt que de dériver le quotient obtenu en I.1. Simplifier à l’aide de l’identité trigonométrique fondamentale.

#### Solution

Pour $x>0$ dans l’intervalle considéré, le quotient se dérive ainsi :
$$\begin{aligned}
\left(\frac{\cos x}{\sin x}\right)'
&=\frac{-\sin^2 x-\cos^2 x}{\sin^2 x}\\
&=-\frac1{\sin^2 x}.
\end{aligned}$$
La dérivée de $1/x$ est $-1/x^2$. En tenant compte du signe qui précède le quotient, il vient
$$\boxed{f'(x)=\frac1{\sin^2 x}-\frac1{x^2}}.$$

### Q3

**I.3 — Régularité au bord.**

> [!INDICATION]
> Deux faits sont à établir : l’existence de la dérivée à droite en zéro, puis la continuité de la dérivée en ce point.

> [!INDICATION]
> Pour le premier, réutiliser I.1. Pour le second, mettre la formule de I.2 au même dénominateur et développer $\sin^2 x$.

#### Solution

Comme $f(0)=0$, le taux d’accroissement en zéro est $f(x)/x$. Le développement de I.1 donne donc $f'(0)=1/3$ au sens de la dérivée à droite.

Pour $x>0$, la dérivée s’écrit
$$f'(x)=\frac{x^2-\sin^2 x}{x^2\sin^2 x}.$$
En élevant le développement du sinus au carré, on trouve $\sin^2 x=x^2-x^4/3+o(x^4)$. Le numérateur est donc équivalent à $x^4/3$, le dénominateur à $x^4$. Leur quotient tend vers $1/3$, c’est-à-dire vers $f'(0)$. Sur le reste du segment la formule de I.2 est continue. Finalement,
$$\boxed{f\in C^1([0,\pi/2])}.$$

> [!PIEGE]
> Le développement $f(x)=x/3+o(x)$ donne la dérivée en zéro, mais on ne peut pas simplement dériver le reste $o(x)$ pour conclure à la continuité de $f'$.

### Q4

**I.4 — Variations et tracé.**

> [!INDICATION]
> Pour déterminer le signe de la dérivée, comparer $x$ et $\sin x$ en étudiant leur différence.

> [!INDICATION]
> Pour le tracé, calculer les ordonnées et les pentes aux deux bornes. Placer aussi le point d’abscisse $\pi/4$.

#### Solution

La fonction $x\mapsto x-\sin x$ vaut zéro en zéro. Sa dérivée $1-\cos x$ est strictement positive sur $]0,\pi/2]$. Ainsi $\sin x<x$ pour $x>0$ sur ce segment. Les deux nombres étant positifs, $1/\sin^2 x>1/x^2$ : la dérivée de $f$ est strictement positive.

La courbe monte de $O=(0,0)$ à $B=(\pi/2,2/\pi)$ en passant par $C=(\pi/4,4/\pi-1)$. Elle part avec la pente $1/3$ et arrive avec la pente $1-4/\pi^2$, obtenue en I.2. Voici le tracé d’allure, avec $C$ marqué sur la ligne d’ordonnée $4/\pi-1$ :

```text
       y
       ↑
   2/π │                                  ··● B
       │                              ····
       │                          ····
       │                     ·····
 4/π−1 │                ··●··
       │          ······
       │    ······
     0 O···───────────────────────────────────→ x
       0                π/4               π/2
```

Pour préciser le tracé, les ordonnées en $\pi/6$ et en $\pi/3$ sont respectivement $6/\pi-\sqrt3$ et $3/\pi-1/\sqrt3$. Le résultat à conserver pour la suite est l’encadrement
$$\boxed{0\le f(x)\le\frac{2}{\pi}\qquad(0\le x\le\pi/2)}.$$

## Partie II — Étude des matrices $A_n$ et $M_n$

On note $\|X\|^2=X^{\mathsf T}X$. Le motif de $A_n$ est particulièrement simple : hormis aux bords, chaque ligne fait intervenir les deux coordonnées voisines. Cette observation sert aussi bien au calcul de la forme quadratique qu’à la recherche des vecteurs propres.

### Q5

**II.1 — Produit matriciel et forme quadratique.**

> [!INDICATION]
> Écrire une ligne intérieure du produit, puis les deux lignes extrêmes. Peut-on rendre la formule intérieure valable partout en ajoutant deux coordonnées fictives ?

#### Solution

La première ligne donne $x_2$, la dernière $x_{n-1}$, et la ligne intérieure $i$ donne $x_{i-1}+x_{i+1}$. Avec la convention $x_0=x_{n+1}=0$, on a donc
$$\boxed{(A_nX)_i=x_{i-1}+x_{i+1}\qquad(1\le i\le n)}.$$
Multiplier à gauche par $X^{\mathsf T}$ revient à multiplier chaque composante par $x_i$ puis à sommer. Dans la somme contenant $x_{i-1}$, le terme d’indice $1$ est nul ; dans celle contenant $x_{i+1}$, c’est le terme d’indice $n$ qui est nul. Ainsi
$$\begin{aligned}
q_n(X)&=\sum_{i=2}^n x_ix_{i-1}+\sum_{i=1}^{n-1}x_ix_{i+1}\\
&=2\sum_{i=1}^{n-1}x_ix_{i+1}.
\end{aligned}$$

### Q6

**II.2(a) — Encadrement dans le cas $n=2$.**

> [!INDICATION]
> Comparer $x_1^2+x_2^2$ à $2x_1x_2$ à l’aide de deux identités remarquables.

#### Solution

Ici $q_2(X)=2x_1x_2$. On contrôle séparément les deux écarts :
$$\begin{aligned}
\|X\|^2-q_2(X)&=(x_1-x_2)^2,\\
\|X\|^2+q_2(X)&=(x_1+x_2)^2.
\end{aligned}$$
Chacun est positif ou nul. Cela donne
$$\boxed{-X^{\mathsf T}X\le q_2(X)\le X^{\mathsf T}X}.$$

### Q7

**II.2(b) — Base propre de $A_2$.**

> [!INDICATION]
> Observer l’action de la matrice sur un couple de coordonnées. Quels couples gardent leur direction sous cette opération ?

#### Solution

La matrice $A_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ échange $x_1$ et $x_2$. Si ces coordonnées sont égales, elle laisse le vecteur inchangé ; si elles sont opposées, elle le change en son opposé. On obtient donc deux vecteurs propres :
$$v_+=\begin{pmatrix}1\\1\end{pmatrix},\qquad v_-=\begin{pmatrix}1\\-1\end{pmatrix}.$$
Les valeurs propres associées sont respectivement $1$ et $-1$. Les deux vecteurs ne sont pas colinéaires ; en dimension deux, ils forment **une base propre de $\mathbb R^2$**, et il n’existe pas d’autre valeur propre.

### Q8

**II.2(c) — Cas d’égalité.**

> [!INDICATION]
> Une égalité en valeur absolue correspond à l’annulation de l’un ou l’autre des écarts calculés en II.2(a).

#### Solution

Si $q_2(X)=\|X\|^2$, alors $(x_1-x_2)^2=0$, ce qui caractérise la droite $\mathbb Rv_+$. Si $q_2(X)=-\|X\|^2$, alors $(x_1+x_2)^2=0$, ce qui caractérise $\mathbb Rv_-$. Les deux raisonnements sont réversibles. L’ensemble cherché est donc
$$\boxed{\mathbb Rv_+\cup\mathbb Rv_-}.$$

> [!PIEGE]
> Les vecteurs propres sont non nuls par définition, mais la question porte sur tous les $X$. L’origine vérifie bien l’égalité.

### Q9

**II.3(a) — Encadrement en dimension $n$.**

> [!INDICATION]
> Appliquer le calcul à deux coordonnées de II.2(a) à chaque paire de coordonnées voisines, puis additionner les encadrements.

#### Solution

Pour chacune des $n-1$ paires $(x_i,x_{i+1})$, la positivité des carrés de la somme et de la différence donne
$$-(x_i^2+x_{i+1}^2)\le 2x_ix_{i+1}\le x_i^2+x_{i+1}^2.$$
Après sommation, le membre du milieu est exactement $q_n(X)$ par II.1. Par conséquent,
$$\boxed{-\sum_{i=1}^{n-1}(x_i^2+x_{i+1}^2)\le q_n(X)\le\sum_{i=1}^{n-1}(x_i^2+x_{i+1}^2)}.$$

### Q10

**II.3(b) — Rôle des bornes et égalité.**

> [!INDICATION]
> Compter combien de fois apparaît chaque $x_i^2$ dans la somme majorante. Les deux coordonnées extrêmes n’ont pas la même multiplicité que les autres.

> [!INDICATION]
> En cas d’égalité, suivre toutes les conditions d’annulation des carrés, à partir de la première coordonnée.

#### Solution

Chaque carré intérieur est compté deux fois, mais $x_1^2$ et $x_n^2$ ne sont comptés qu’une fois. La somme majorante est donc
$$\sum_{i=1}^{n-1}(x_i^2+x_{i+1}^2)=2\|X\|^2-x_1^2-x_n^2.$$
Elle est au plus égale à $2\|X\|^2$. Par II.3(a), **$-2\|X\|^2\le q_n(X)\le2\|X\|^2$.**

Pour traiter les deux signes, prenons $\varepsilon=1$ ou $-1$. En développant les carrés, on retrouve exactement l’écart :
$$2\|X\|^2-\varepsilon q_n(X)
=x_1^2+x_n^2+\sum_{i=1}^{n-1}(x_{i+1}-\varepsilon x_i)^2.$$
S’il est nul, chacun des termes de droite est nul. On part de $x_1=0$, puis la relation $x_{i+1}=\varepsilon x_i$ impose successivement $x_2=0,\ldots,x_n=0$. Inversement, le vecteur nul donne l’égalité. En particulier,
$$\boxed{X\ne0\ \Longrightarrow\ |q_n(X)|<2\|X\|^2}.$$

> [!PIEGE]
> La seule condition $x_1=x_n=0$ ne suffit pas à conclure que $X=0$. C’est l’égalité dans les estimations entre voisins qui propage la nullité.

### Q11

**II.3(c) — Application aux valeurs propres.**

> [!INDICATION]
> Dans la définition de $q_n$, remplacer le produit $A_nX$ par son expression lorsque $X$ est un vecteur propre.

#### Solution

La matrice $A_n$ est réelle symétrique, donc ses valeurs propres sont réelles. Soit $X$ un vecteur propre réel associé à $\lambda$. On a
$$\begin{aligned}
q_n(X)&=X^{\mathsf T}A_nX\\
&=X^{\mathsf T}(\lambda X)\\
&=\lambda\|X\|^2.
\end{aligned}$$
Le vecteur $X$ n’est pas nul. On peut donc utiliser l’inégalité stricte de II.3(b) puis diviser par sa norme au carré. On obtient $\boxed{-2<\lambda<2}$.

> [!METHODE]
> Encadrer une forme quadratique pour tout vecteur, puis l’évaluer sur un vecteur propre, permet de localiser le spectre sans calculer de déterminant.

### Q12

**II.4(a) — Résolution de la récurrence.**

> [!INDICATION]
> Avec $\lambda=2\cos t$, chercher deux suites solutions à l’aide des formules d’addition des angles.

> [!INDICATION]
> Une récurrence d’ordre deux est déterminée par deux valeurs initiales. Ajuster les coefficients de la combinaison cherchée aux rangs zéro et un.

#### Solution

Pour $0<t<\pi$, l’identité
$$\sin((k+2)t)+\sin(kt)=2\cos t\,\sin((k+1)t)$$
montre que $(\sin(kt))_{k\ge0}$ satisfait la récurrence. La formule analogue pour le cosinus montre que $(\cos(kt))_{k\ge0}$ la satisfait également.

Cherchons $v_k=C\cos(kt)+D\sin(kt)$ ayant les mêmes valeurs initiales que $u_k$. Au rang zéro, il faut $C=u_0$. Au rang un, il faut $C\cos t+D\sin t=u_1$. Comme $\sin t$ est non nul, cela détermine $D$. Les suites $u$ et $v$ coïncident ensuite à tous les rangs par récurrence. Ainsi
$$\boxed{u_k=u_0\cos(kt)+\frac{u_1-u_0\cos t}{\sin t}\sin(kt)}.$$

### Q13

**II.4(b) — Deux conditions de bord.**

> [!INDICATION]
> Imposer les deux conditions l’une après l’autre. Pour la seconde, distinguer la nullité d’un coefficient de celle d’un facteur trigonométrique.

#### Solution

La condition $u_0=0$ supprime le terme en cosinus : il reste $u_k=C\sin(kt)$, où $C$ est un réel arbitraire. Au bord droit, on doit avoir
$$C\sin((n+1)t)=0.$$
Si le sinus n’est pas nul, alors $C=0$ et la seule suite possible est la suite nulle. Si le sinus est nul, toute valeur de $C$ convient.

Enfin, $(n+1)t$ est strictement compris entre $0$ et $(n+1)\pi$. Ses seules valeurs multiples de $\pi$ sont donc $p\pi$, pour $1\le p\le n$. D’où la description suivante :

- pour $t=p\pi/(n+1)$ avec $1\le p\le n$, **$F_\lambda(n)$ est la droite engendrée par $(\sin(kt))_{k\ge0}$** ; cette suite est non nulle dès le rang un ;
- pour toute autre valeur de $t$ dans $]0,\pi[$, **$F_\lambda(n)=\{0\}$.**

### Q14

**II.4(c) — Équivalence entre suite et vecteur propre.**

> [!INDICATION]
> Comparer la ligne $i$ de l’équation matricielle à la récurrence prise au rang $i-1$. Vérifier séparément ce qui est imposé et ce qui reste à démontrer dans la définition de la suite.

#### Solution

On part de $X\ne0$. On recopie ses composantes aux rangs $1$ à $n$, on met zéro aux rangs $0$ et $n+1$, et on poursuit la suite par la récurrence à partir de $u_n,u_{n+1}$. Ainsi, les deux conditions de bord sont déjà vraies. Pour appartenir à $F_\lambda(n)$, il reste exactement à vérifier les relations
$$u_{i+1}=\lambda u_i-u_{i-1}\qquad(1\le i\le n).$$
Or la ligne $i$ de $A_nX=\lambda X$ s’écrit $u_{i-1}+u_{i+1}=\lambda u_i$. Cela vaut aussi pour $i=1$ et $i=n$, grâce aux zéros ajoutés. Chaque relation scalaire correspond à une ligne de la matrice, dans les deux sens.

Par conséquent, **l’appartenance de la suite à $F_\lambda(n)$ équivaut à ce que $\lambda$ soit valeur propre avec vecteur propre $X$.** La lecture par les équations de récurrence vaut pour tout $\lambda$ réel ; si elles sont satisfaites avec $X\ne0$, II.3(c) garantit automatiquement que $\lambda\in]-2,2[$, domaine où l’énoncé a introduit $F_\lambda(n)$.

### Q15

**II.4(d) — Valeurs propres et diagonalisation.**

> [!INDICATION]
> Traduire les angles admissibles de II.4(b) en valeurs de $\lambda$. Vérifier que les vecteurs construits ne sont pas nuls et compter les valeurs distinctes.

#### Solution

Pour qu’il existe un vecteur propre, il faut une suite non nulle de II.4(b). Les angles possibles sont donc $\theta_p=p\pi/(n+1)$ avec $1\le p\le n$. Réciproquement, pour chacun de ces angles, la suite $u_k=\sin(k\theta_p)$ vérifie la récurrence et s’annule aux deux rangs imposés. En la restreignant aux rangs $1,\ldots,n$, on obtient
$$X_p=\begin{pmatrix}\sin\theta_p\\\sin(2\theta_p)\\\vdots\\\sin(n\theta_p)\end{pmatrix}.$$
Sa première composante est strictement positive. II.4(c) montre donc que c’est un vecteur propre pour
$$\boxed{\lambda_p=2\cos\!\left(\frac{p\pi}{n+1}\right)}.$$
À mesure que $p$ croît de $1$ à $n$, l’angle augmente dans $]0,\pi[$ et son cosinus décroît strictement. Les $n$ valeurs sont distinctes. Les vecteurs associés sont donc linéairement indépendants et constituent une base de $\mathbb R^n$.

Si $M_n$ a pour colonnes les $X_p$, on a $A_nM_n=M_n\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$. C’est la diagonalisation cherchée, puisque $M_n$ est inversible.

### Q16

**II.5(a) — Orthogonalité de deux colonnes.**

> [!INDICATION]
> Calculer $X^{\mathsf T}A_nY$ de deux façons : faire agir $A_n$ sur $Y$, puis utiliser sa symétrie pour le faire agir sur $X$.

#### Solution

Si $X,Y$ sont propres pour $\lambda,\mu$, respectivement, on a d’une part $X^{\mathsf T}A_nY=\mu X^{\mathsf T}Y$. D’autre part, $A_n^{\mathsf T}=A_n$, donc
$$\begin{aligned}
X^{\mathsf T}A_nY&=(A_nX)^{\mathsf T}Y\\
&=\lambda X^{\mathsf T}Y.
\end{aligned}$$
La différence donne $(\lambda-\mu)X^{\mathsf T}Y=0$. Lorsque les valeurs propres sont distinctes, les vecteurs sont donc orthogonaux. En particulier, si $p\ne q$, les valeurs propres de $X_p$ et $X_q$ sont distinctes par II.4(d). Leur produit scalaire donne l’identité discrète
$$\boxed{\sum_{k=1}^n\sin(k\theta_p)\sin(k\theta_q)=0}.$$

### Q17

**II.5(b) — Norme d’une colonne.**

> [!INDICATION]
> Vérifier les deux conditions qui rendent nulle une somme géométrique : une certaine puissance de la raison vaut $1$, mais la raison elle-même ne vaut pas $1$.

> [!INDICATION]
> Prendre la partie réelle de la somme avant d’utiliser la formule de duplication du cosinus.

#### Solution

Avec $z=e^{2\mathrm{i}\theta_p}$, on a $z^{n+1}=e^{2\mathrm{i}p\pi}=1$. Comme $0<2\theta_p<2\pi$, on a bien $z\ne1$. Ainsi,
$$\sum_{k=0}^n z^k=\frac{1-z^{n+1}}{1-z}=0.$$
La partie réelle du terme d’indice zéro est $1$. En l’isolant, on obtient $\sum_{k=1}^n\cos(2k\theta_p)=-1$. Il reste à écrire le carré des sinus :
$$\begin{aligned}
X_p^{\mathsf T}X_p
&=\sum_{k=1}^n\sin^2(k\theta_p)\\
&=\frac12\left(n-\sum_{k=1}^n\cos(2k\theta_p)\right)\\
&=\frac{n+1}{2}.
\end{aligned}$$

> [!PIEGE]
> La somme géométrique commence à $0$, alors que la norme de la colonne commence à $1$. Oublier cette différence ferait perdre le $1$ dans $n+1$.

### Q18

**II.5(c) — Carré et inverse de $M_n$.**

> [!INDICATION]
> Quelle matrice regroupe tous les produits scalaires entre colonnes de $M_n$ ? Examiner ensuite l’effet d’un échange des indices dans le coefficient de $M_n$.

#### Solution

La matrice des produits scalaires des colonnes est $M_n^{\mathsf T}M_n$ : en position $(p,q)$, on trouve $X_p^{\mathsf T}X_q$. Les termes hors diagonale sont nuls par II.5(a), et les termes diagonaux valent $(n+1)/2$ par II.5(b).

En général, cela ne calcule pas le carré de $M_n$. Ici, cependant, l’entrée $\sin(k\ell\pi/(n+1))$ est symétrique en $k$ et $\ell$, donc $M_n^{\mathsf T}=M_n$. Par conséquent,
$$\boxed{M_n^2=\frac{n+1}{2}I_n}.$$
En multipliant $M_n$ par $2M_n/(n+1)$, on obtient l’identité, dans les deux ordres :
$$\boxed{M_n^{-1}=\frac{2}{n+1}M_n}.$$

> [!METHODE]
> Les colonnes sont orthogonales mais pas de norme $1$. C’est la matrice $\sqrt{2/(n+1)}\,M_n$ qui est orthogonale. La distinction explique le facteur de normalisation dans l’inverse.

## Partie III — Interpolation et convergence pour la constante $1$

Les sinus sont maintenant considérés comme fonctions d’une variable continue $t$. On va relier trois objets : la colonne des coefficients, la colonne des valeurs aux nœuds et l’intégrale du carré de la fonction.

### Q19

**III.1(a) — Intégrale du produit de deux sinus.**

> [!INDICATION]
> Utiliser la formule produit-somme. Distinguer les fréquences non nulles de la fréquence nulle avant d’écrire une primitive.

#### Solution

Pour un entier $m\ne0$, une primitive de $\cos(mt)$ est $\sin(mt)/m$, qui vaut zéro aux deux bornes $0,\pi$. Pour $m=0$, on intègre la constante $1$, ce qui donne $\pi$.

Appliquons ce calcul aux fréquences $k-\ell$ et $k+\ell$ dans
$$2\sin(kt)\sin(\ell t)=\cos((k-\ell)t)-\cos((k+\ell)t).$$
Si $k$ et $\ell$ sont distincts et positifs, les deux intégrales sont nulles. S’ils sont égaux et strictement positifs, la première intégrale vaut $\pi$ et la seconde est nulle. Enfin, si l’un des indices est zéro, le produit des sinus est identiquement nul. Ainsi
$$\int_0^\pi\sin(kt)\sin(\ell t)\,dt
=\begin{cases}
\pi/2 & \text{si }k=\ell\ge1,\\
0 & \text{sinon}.
\end{cases}$$

### Q20

**III.1(b) — Intégrale du carré de $g$.**

> [!INDICATION]
> Développer le carré comme une double somme, en donnant deux noms différents aux indices. Quels termes survivent à l’intégration ?

#### Solution

Dans $g(t)^2$, un couple $(k,\ell)$ donne le terme $a_ka_\ell\sin(kt)\sin(\ell t)$. Les sommes sont finies, donc on peut intégrer terme à terme :
$$\int_0^\pi g(t)^2\,dt
=\sum_{k=1}^n\sum_{\ell=1}^n a_ka_\ell\int_0^\pi\sin(kt)\sin(\ell t)\,dt.$$
III.1(a) annule chaque terme pour lequel $k\ne\ell$. Sur la diagonale, l’intégrale vaut $\pi/2$, d’où
$$\boxed{\int_0^\pi g(t)^2\,dt=\frac{\pi}{2}\sum_{k=1}^n a_k^2}.$$

> [!METHODE]
> Cette identité permet de mesurer une erreur entre deux sommes de sinus : on l’applique à leur différence, dont les coefficients sont les différences des coefficients.

### Q21

**III.1(c) — Valeurs aux nœuds et reconstruction.**

> [!INDICATION]
> Lire la ligne $p$ de $M_nA$ comme l’évaluation d’une fonction. Pour le trajet inverse, réutiliser II.5(c).

#### Solution

L’entrée située à la ligne $p$ et à la colonne $k$ de $M_n$ vaut $\sin(k\theta_p)$. En la multipliant par $a_k$ puis en sommant en $k$, on reconnaît $g(\theta_p)$. Donc
$$M_nA=\begin{pmatrix}g(\theta_1)\\g(\theta_2)\\\vdots\\g(\theta_n)\end{pmatrix}.$$
Pour revenir à $A$, on multiplie à gauche par $2M_n/(n+1)$. La ligne $k$ du résultat donne
$$\boxed{a_k=\frac{2}{n+1}\sum_{p=1}^n g(\theta_p)\sin(k\theta_p)}.$$

> [!PIEGE]
> Dans la formule d’évaluation, on fixe le nœud $p$ et on somme sur les fréquences $k$. Dans la formule de reconstruction, on fixe la fréquence $k$ et on somme sur les nœuds $p$.

### Q22

**III.1(d) — Existence et unicité.**

> [!INDICATION]
> Traduire les $n$ prescriptions sur $g$ en une équation dont l’inconnue est la colonne des coefficients.

#### Solution

Notons $B$ la colonne des valeurs $b_p$ à réaliser. Par III.1(c), toutes les prescriptions sont satisfaites exactement lorsque $M_nA=B$. L’inverse trouvé dans la partie II fournit le candidat
$$A=\frac{2}{n+1}M_nB.$$
Il convient puisque $M_n^2=(n+1)I_n/2$. Si une autre colonne $A'$ convenait, on aurait $M_n(A-A')=0$, puis $A=A'$ par inversibilité. **L’interpolant existe et est unique** dans l’espace des combinaisons de $\sin t,\ldots,\sin(nt)$.

### Q23

**III.2(a) — Coefficients de l’interpolant de $1$.**

> [!INDICATION]
> Remplacer les données par $1$ dans la formule de reconstruction. La somme de sinus qui apparaît est la partie imaginaire d’une somme géométrique.

> [!INDICATION]
> Ajouter le terme d’indice zéro à la somme complexe : sa partie imaginaire est nulle. Examiner alors la puissance d’exposant $n+1$ de la raison.

#### Solution

Fixons $1\le k\le n$ et posons $d=k\pi/(2(n+1))$. Aux nœuds, $k\theta_p=2pd$. La formule de III.1(c) s’écrit donc
$$a_k(n)=\frac{2}{n+1}\sum_{p=1}^n\sin(2pd).$$
Posons $w=e^{2\mathrm{i}d}$. Comme $0<d<\pi/2$, on a $w\ne1$. D’autre part, $w^{n+1}=(-1)^k$. La somme cherchée est la partie imaginaire de
$$\sum_{p=0}^n w^p=\frac{1-(-1)^k}{1-e^{2\mathrm{i}d}}.$$
Pour $k$ pair, le numérateur est nul. Pour $k$ impair, il vaut $2$. Afin de prendre la partie imaginaire, utilisons
$$\begin{aligned}
\frac{1}{1-e^{2\mathrm{i}d}}
&=\frac{\mathrm{i}e^{-\mathrm{i}d}}{2\sin d}\\
&=\frac12+\frac{\mathrm{i}}2\cot d.
\end{aligned}$$
La somme des sinus vaut donc $0$ pour $k$ pair et $\cot d$ pour $k$ impair. Après multiplication par le facteur de reconstruction,
$$a_k(n)=\begin{cases}
0 & \text{si }k\text{ est pair},\\
\displaystyle\frac{2}{n+1}\cot\!\left(\frac{k\pi}{2(n+1)}\right) & \text{si }k\text{ est impair}.
\end{cases}$$

**Vérification en dimension deux.** Les deux nœuds sont $\pi/3$ et $2\pi/3$. On trouve $g_2(t)=(2/\sqrt3)\sin t$, qui prend bien la valeur $1$ en chacun des deux points.

### Q24

**III.2(b) — Estimation de l’écart.**

> [!INDICATION]
> Pour $k$ impair, écrire les deux termes de l’écart avec le facteur commun $2/(n+1)$. Reconnaître alors la fonction de la partie I.

#### Solution

Avec $d=k\pi/(2(n+1))$, le terme $4/(k\pi)$ s’écrit $2/((n+1)d)$. En retranchant le coefficient trouvé en III.2(a), il vient
$$\begin{aligned}
\frac{4}{k\pi}-a_k(n)
&=\frac{2}{n+1}\left(\frac1d-\cot d\right)\\
&=\frac{2}{n+1}f(d).
\end{aligned}$$
L’angle $d$ appartient à $]0,\pi/2[$ pour **tous** les indices considérés. L’encadrement de I.4 s’applique donc et donne
$$\boxed{0\le\frac{4}{k\pi}-a_k(n)\le\frac{4}{(n+1)\pi}}.$$

> [!METHODE]
> L’intérêt de l’étude sur tout le segment apparaît ici : lorsque $k$ est proche de $n$, l’angle $d$ n’est pas proche de zéro. Un équivalent de $f$ en zéro ne donnerait pas cette estimation pour tous les indices.

### Q25

**III.2(c) — Limite d’un coefficient fixé.**

> [!INDICATION]
> Fixer la fréquence avant de faire tendre $n$ vers l’infini. À partir de quel $n$ le coefficient de cette fréquence est-il défini ?

#### Solution

Fixons $k\ge1$. Le coefficient $a_k(n)$ existe pour tout $n\ge k$. Si $k$ est pair, il est nul pour chacun de ces $n$. Si $k$ est impair, III.2(b) montre que la différence entre $4/(k\pi)$ et $a_k(n)$ tend vers zéro, par encadrement. Ainsi
$$\alpha_k=\lim_{n\to\infty}a_k(n)=\begin{cases}
0 & \text{si }k\text{ est pair},\\
4/(k\pi) & \text{si }k\text{ est impair}.
\end{cases}$$
Il n’y a pas de coefficient $a_0(n)$ dans $g_n$ : la première fréquence est $1$.

### Q26

**III.3(a) — Comparaison de $g_n$ et $h_n$.**

> [!INDICATION]
> Écrire $g_n-h_n$ comme une seule somme de sinus et utiliser III.1(b).

> [!INDICATION]
> Après avoir borné chaque carré, tenir compte du nombre de termes de la somme. Vérifier que ce facteur ne détruit pas la convergence.

#### Solution

Par définition, $h_n$ contient les fréquences de $1$ à $n$, avec les coefficients limites $\alpha_k$. La différence $g_n-h_n$ a donc pour coefficient de fréquence $k$ le nombre $a_k(n)-\alpha_k$. L’identité intégrale de III.1(b) donne exactement
$$\int_0^\pi[g_n(t)-h_n(t)]^2\,dt=\frac{\pi}{2}\sum_{k=1}^n(a_k(n)-\alpha_k)^2.$$
Les termes pairs sont nuls, et III.2(b) majore la valeur absolue de chaque différence d’indice impair par $4/((n+1)\pi)$. Il y a au plus $n$ termes à majorer. On obtient donc
$$0\le\int_0^\pi[g_n(t)-h_n(t)]^2\,dt\le\frac{8n}{\pi(n+1)^2}.$$
Le majorant tend vers zéro. **L’erreur quadratique entre les deux sommes tend vers zéro.**

> [!PIEGE]
> La convergence vers zéro de chaque terme à indice fixé ne permet pas, à elle seule, de conclure lorsque le nombre de termes tend vers l’infini. C’est la borne indépendante de $k$ qui justifie la conclusion.

### Q27

**III.3(b) — Comparaison de $h_n$ et de la constante.**

> [!INDICATION]
> Développer $(1-h_n)^2$. Le terme quadratique est connu ; pour le terme linéaire, il reste à intégrer chaque sinus.

> [!INDICATION]
> Comparer l’intégrale d’un sinus au coefficient $\alpha_k$ en distinguant les parités. N’utiliser la série donnée qu’après le calcul de l’intégrale à $n$ fixé.

#### Solution

Pour $k\ge1$, une primitive de $\sin(kt)$ est $-\cos(kt)/k$. Son accroissement entre les bornes vaut
$$s_k=\int_0^\pi\sin(kt)\,dt=\frac{1-(-1)^k}{k}.$$
Pour $k$ pair, $s_k$ et $\alpha_k$ sont nuls. Pour $k$ impair, $s_k=2/k$ tandis que $\alpha_k=4/(k\pi)$. Ainsi, dans les deux cas, $s_k=(\pi/2)\alpha_k$.

Le terme linéaire dans le développement du carré fait intervenir $\int_0^\pi h_n(t)\,dt=\sum_{k=1}^n\alpha_ks_k$. Le terme quadratique est donné par III.1(b). On a donc
$$\begin{aligned}
\int_0^\pi(1-h_n(t))^2\,dt
&=\pi-2\sum_{k=1}^n\alpha_ks_k+\frac{\pi}{2}\sum_{k=1}^n\alpha_k^2\\
&=\pi-\frac{\pi}{2}\sum_{k=1}^n\alpha_k^2\\
&=\pi-\frac{8}{\pi}\sum_{j=0}^{\lfloor(n-1)/2\rfloor}\frac{1}{(2j+1)^2}.
\end{aligned}$$
La dernière somme parcourt exactement les impairs de $1$ à $n$. La série admise a pour somme $\pi^2/8$ : le terme soustrait tend donc vers $\pi$. D’où
$$\boxed{\lim_{n\to\infty}\int_0^\pi(1-h_n(t))^2\,dt=0}.$$

> [!METHODE]
> On n’a pas eu besoin de supposer que la série de sinus représente déjà la constante. Le calcul porte sur des sommes finies ; seule la limite d’une série numérique est utilisée à la fin.

### Q28

**III.3(c) — Retour à l’interpolant.**

> [!INDICATION]
> Intercaler $h_n$ entre la constante et $g_n$. Chercher une majoration du carré d’une somme par les carrés de ses deux termes.

#### Solution

On décompose l’erreur :
$$1-g_n(t)=(1-h_n(t))+(h_n(t)-g_n(t)).$$
Pour deux réels $u,v$, l’inégalité $2uv\le u^2+v^2$ entraîne $(u+v)^2\le2u^2+2v^2$. En l’appliquant à la décomposition précédente, puis en intégrant, on obtient
$$0\le J_n\le2\int_0^\pi(1-h_n(t))^2\,dt+2\int_0^\pi(h_n(t)-g_n(t))^2\,dt.$$
Le premier terme tend vers zéro par III.3(b) et le second par III.3(a). Finalement,
$$\boxed{\lim_{n\to\infty}\int_0^\pi(1-g_n(t))^2\,dt=0}.$$

**Complément.** Le terme croisé est même nul. En effet, pour $1\le k\le n$, III.1(a) donne $\int_0^\pi h_n(t)\sin(kt)\,dt=(\pi/2)\alpha_k$, qui est aussi l’intégrale de $\sin(kt)$ d’après III.3(b). Ainsi $1-h_n$ est orthogonal à chaque sinus de fréquence au plus $n$, donc à $h_n-g_n$. Dans la décomposition de $J_n$, les deux erreurs quadratiques s’ajoutent exactement.

## Bilan

- **Une matrice à deux diagonales voisines** conduit à une récurrence d’ordre deux. Les zéros aux rangs $0$ et $n+1$ traduisent les lignes extrêmes et sélectionnent les angles $p\pi/(n+1)$.
- **Deux produits scalaires, deux normalisations.** Sur les nœuds, la norme au carré d’une colonne vaut $(n+1)/2$ : c’est ce qui permet de reconstruire les coefficients. Sur l’intervalle, l’intégrale du carré d’un sinus de fréquence entière positive vaut $\pi/2$ : c’est ce qui permet de mesurer l’erreur.
- **Deux approximations à distinguer.** L’interpolant $g_n$ réalise exactement les données aux nœuds ; $h_n$ utilise les coefficients limites. L’estimation de la partie I permet de passer de l’un à l’autre malgré le nombre croissant de fréquences.
- **Portée de la conclusion.** L’erreur intégrée au carré tend vers zéro. Cela n’impose pas une petite erreur en chaque point : en $0$ et en $\pi$, les interpolants valent toujours $0$, et non $1$. La convergence obtenue n’est donc pas uniforme sur le segment.
