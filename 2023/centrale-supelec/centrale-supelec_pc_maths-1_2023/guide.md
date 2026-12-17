# Centrale-Supélec PC — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/97e3b1897132fb73a018de383ff72df93204e485#diff-d6466c0c4f60a9d25b1cec53c9db6b27110cff671909d4d5e90d28451132796f) |

## Présentation du sujet

Comment passer du signe des **coefficients** d’une matrice à des informations sur ses **valeurs propres** ? Le sujet donne deux exemples de ce passage. Dans la preuve de Perron-Frobenius, on remplace les coordonnées d’un vecteur par leurs valeurs absolues sans changer sa norme euclidienne. Dans l’application de Ky Fan, on utilise les coordonnées d’un vecteur strictement positif pour changer l’échelle des axes.

- **I, Q1–Q4 :** produits matriciels, Cauchy-Schwarz et cas d’égalité dans l’inégalité triangulaire.
- **II, Q5–Q10 :** deux valeurs propres réelles en taille deux ; la plus grande en module commande la limite des puissances.
- **III, Q11–Q20 :** normes de matrices et trigonalisation sur $\mathbb C$. Le point délicat est de construire une norme adaptée à une matrice donnée, sans supposer cette matrice diagonalisable.
- **IV, Q21–Q35 :** théorème spectral réel, maximum d’une forme quadratique sur la sphère unité, puis étude des signes et des dimensions des espaces propres. Les deux dernières questions reviennent à une matrice complexe quelconque.

**Organisation possible des 4 heures** (calculatrice autorisée) : 20 minutes pour I, 30 pour II, 65 pour III, 105 pour IV, et 20 de relecture. Q5–Q7, Q14–Q15 et Q21–Q24 sont des applications directes du cours. Une difficulté sur les normes ne doit pas empêcher d’aborder IV, indépendante de II et III. De même, Q34 se résout en écrivant une seule ligne d’une équation propre.

## Partie I — Résultats préliminaires

Dans toute l’épreuve, $|A|$ désigne la matrice des modules et non un déterminant. Pour les inégalités de cette partie, on travaille sur un coefficient ou sur un terme de la somme, puis on revient à l’objet entier.

### Q1
> [!INDICATION]
> Pour montrer qu’une somme de réels positifs ou nuls est strictement positive, combien de termes strictement positifs faut-il repérer ?

> [!INDICATION]
> Pour le second résultat, écrire le coefficient en position $(i,j)$ avant de prendre sa valeur absolue.

#### Solution

Choisissons $h$ tel que $X_h>0$ ; il existe car $X$ est positif et non nul. Cette **même** coordonnée contribue strictement à chaque ligne : $A_{ih}>0$ pour tout $i$. Dans la somme définissant $(AX)_i$, il n’y a aucune compensation, donc
$$(AX)_i\ge A_{ih}X_h.$$
Le membre de droite est strictement positif : **toutes les coordonnées de $AX$ sont strictement positives**.

Pour le produit de deux matrices, en revanche, des compensations sont possibles. On les élimine en majorant :
$$\begin{aligned}
|(AB)_{ij}|&=\left|\sum_k A_{ik}B_{kj}\right|\\
&\le \sum_k |A_{ik}|\,|B_{kj}|\\
&=(|A|\,|B|)_{ij}.
\end{aligned}$$
C’est précisément l’inégalité matricielle **$|AB|\le |A|\,|B|$**.

### Q2
> [!INDICATION]
> Chercher deux vecteurs à coordonnées réelles dont le produit scalaire est la somme du membre de gauche.

#### Solution

Dans l’espace euclidien réel, Cauchy-Schwarz donne
$$\left|\sum_{k=1}^n X_kY_k\right|
\le\left(\sum_{k=1}^n X_k^2\right)^{1/2}
   \left(\sum_{k=1}^n Y_k^2\right)^{1/2}.$$
Prenons $X_k=|z_k|$ et $Y_k=|w_k|$. Ces coordonnées sont réelles et positives ou nulles, donc le produit scalaire est déjà égal à son module. On obtient
$$\boxed{\sum_{k=1}^n|z_k|\,|w_k|\le
\left(\sum_{k=1}^n|z_k|^2\right)^{1/2}
\left(\sum_{k=1}^n|w_k|^2\right)^{1/2}.}$$
Aucun choix de produit scalaire complexe n’est nécessaire.

### Q3
> [!INDICATION]
> Développer le carré des deux membres. Quelle information sur la partie réelle reste-t-il après simplification ?

> [!INDICATION]
> Dans le cas de deux nombres, normaliser la somme en mettant le terme non nul en facteur.

#### Solution

On a $|1+z|^2=1+2\operatorname{Re}z+|z|^2$. En comparant avec $(1+|z|)^2$, on trouve $\operatorname{Re}z=|z|$. En particulier $\operatorname{Re}z\ge 0$ ; l’identité $|z|^2=(\operatorname{Re}z)^2+(\operatorname{Im}z)^2$ impose alors $\operatorname{Im}z=0$. Ainsi **$z$ est réel positif ou nul**.

Pour la seconde assertion, $z\ne 0$ permet de poser $u=z'/z$. L’égalité des modules, divisée par $|z|$, devient $|1+u|=1+|u|$. Le premier résultat assure $u\in\mathbb R_+$. On a donc bien **$z'=\alpha z$ avec $\alpha=u\ge 0$**. Le cas $z'=0$ correspond à $\alpha=0$.

### Q4
> [!INDICATION]
> Que sait-on de la somme totale si les termes ne sont pas tous nuls et si l’égalité des modules a lieu ?

> [!INDICATION]
> Prendre la direction de cette somme pour axe réel par une rotation. Comparer ensuite, terme par terme, module et partie réelle.

#### Solution

Posons $s=\sum_k z_k$. Par hypothèse $|s|=\sum_k|z_k|>0$, si bien qu’on peut choisir un argument $\theta$ de $s$. Après multiplication par $e^{-i\theta}$, la somme vaut le réel $|s|$. En prenant les parties réelles, il vient
$$\sum_k\bigl(|z_k|-\operatorname{Re}(e^{-i\theta}z_k)\bigr)=0.$$
Chaque parenthèse est positive ou nulle. Elles sont donc toutes nulles. Comme en Q3, un complexe dont la partie réelle égale le module est réel positif ou nul. Ainsi $e^{-i\theta}z_k=|z_k|$ pour tout $k$, soit
$$\boxed{z_k=e^{i\theta}|z_k|\quad\text{pour tout }k.}$$

> [!METHODE]
> On peut aussi isoler une paire $z_h,z_k$ avec $z_h\ne 0$. Si l’inégalité triangulaire était stricte pour cette paire, elle le serait pour la somme entière. Q3 permet alors d’aligner tous les termes sur $z_h$, sans parler d’argument pour un terme nul.

## Partie II — Matrices strictement positives de $\mathcal M_2(\mathbb R)$

On ne suppose pas ici que $b=c$ : le théorème spectral des matrices symétriques n’est pas l’outil approprié. Le discriminant permet de déterminer si le polynôme caractéristique a deux racines réelles distinctes. La trace sert ensuite à comparer les modules des valeurs propres.

### Q5
> [!INDICATION]
> Partir de $\det(tI_2-A)$. Regrouper les termes du discriminant de manière à faire apparaître son signe.

#### Solution

Le déterminant de $tI_2-A$ vaut $(t-a)(t-d)-bc$. Ainsi
$$\chi_A(t)=t^2-(a+d)t+ad-bc.$$
Le discriminant s’écrit
$$\begin{aligned}
\Delta&=(a+d)^2-4(ad-bc)\\
&=(a-d)^2+4bc.
\end{aligned}$$
C’est la seconde écriture qui sera utile.

### Q6
> [!INDICATION]
> Quel terme de l’expression précédente est strictement positif, même si les deux coefficients diagonaux coïncident ?

#### Solution

Le carré $(a-d)^2$ est positif ou nul et $4bc>0$. Donc $\Delta>0$. Le polynôme caractéristique possède deux racines réelles distinctes :
$$\begin{aligned}
\lambda&=\frac{a+d-\sqrt{\Delta}}2,\\
\mu&=\frac{a+d+\sqrt{\Delta}}2.
\end{aligned}$$
On a $\lambda<\mu$. En dimension deux, un vecteur propre pour chacune des deux valeurs propres fournit une base, car des vecteurs propres associés à des valeurs propres distinctes sont indépendants. En plaçant d’abord celui de $\mu$, on obtient la matrice
$$\begin{pmatrix}\mu&0\\0&\lambda\end{pmatrix}.$$
Ainsi la similitude demandée est bien **réelle**.

### Q7
> [!INDICATION]
> L’ordre des racines ne suffit pas pour comparer les modules. Utiliser aussi le signe de leur somme.

#### Solution

La trace de $A$ vaut $a+d>0$, donc $\mu+\lambda>0$. On en tire $\mu>-\lambda$. La relation $\mu>\lambda$ est déjà acquise. La plus grande des deux quantités $\lambda$ et $-\lambda$ étant $|\lambda|$, on obtient
$$\boxed{\mu>|\lambda|.}$$
En particulier $\mu$ est strictement positive, sans que l’on ait besoin de connaître le signe de $\lambda$.

### Q8
> [!INDICATION]
> Étudier les puissances dans la base propre. Un changement de base fixe et son inverse préservent la convergence.

> [!INDICATION]
> Séparer trois régimes pour la plus grande valeur propre. Dans le seul régime donnant une limite non nulle, regarder ce que fait la limite sur chacun des deux vecteurs propres.

#### Solution

Écrivons $A=P\operatorname{diag}(\mu,\lambda)P^{-1}$. Pour tout $k\ge 1$,
$$P^{-1}A^kP=\operatorname{diag}(\mu^k,\lambda^k).$$
La multiplication à gauche et à droite par des matrices fixes étant continue, on peut tester la convergence sur cette diagonale.

- Si $\mu<1$, alors $|\lambda|<\mu<1$, et les deux coefficients tendent vers zéro. La limite est nulle.
- Si $\mu>1$, le coefficient $\mu^k$ tend vers l’infini : il n’y a pas de limite matricielle.
- Si $\mu=1$, alors $|\lambda|<1$. Le second coefficient tend vers zéro tandis que le premier reste égal à un.

Dans le dernier cas, et seulement dans ce cas, la limite est non nulle :
$$L=P\operatorname{diag}(1,0)P^{-1}.$$
Elle fixe la droite propre de $\mu$ et annule celle de $\lambda$. Elle est donc de rang un et vérifie $L^2=L$ : c’est **le projecteur sur la première droite parallèlement à la seconde**.

> [!PIEGE]
> Un projecteur n’est pas nécessairement orthogonal. Ici, rien ne garantit que les deux droites propres de $A$ soient perpendiculaires.

### Q9
> [!INDICATION]
> Pour une première colonne de la matrice de passage, résoudre $(B-I_2)u=0$.

> [!INDICATION]
> La somme des coordonnées d’un vecteur est conservée par $B$. Examiner la droite des vecteurs dont cette somme est nulle.

#### Solution

L’équation $Bu=u$ pour $u=(x,y)^\top$ se réduit à $\alpha x=\beta y$. Prenons $u=(\beta,\alpha)^\top$. Sur la droite des vecteurs de somme nulle, choisissons $v=(1,-1)^\top$. Un calcul donne
$$Bv=\begin{pmatrix}1-\alpha-\beta\\-(1-\alpha-\beta)\end{pmatrix}.$$
Les vecteurs propres $u$ et $v$ correspondent aux valeurs propres dans l’ordre de la diagonale de $D$. Plaçons-les en colonnes.
$$S=\begin{pmatrix}\beta&1\\\alpha&-1\end{pmatrix}.$$
Son déterminant $-(\alpha+\beta)$ est strictement négatif puisque $\alpha,\beta>0$. En lisant colonne par colonne, on a $BS=SD$, donc **$B=SDS^{-1}$**.

### Q10
> [!INDICATION]
> Décomposer un vecteur quelconque dans la base $(u,v)$ de Q9. Pour trouver sa composante suivant $u$, additionner ses deux coordonnées.

#### Solution

Notons $s=\alpha+\beta$. On a $0<s<2$, d’où $|1-s|<1$. Pour $Y=(x,y)^\top$, écrivons $Y=c u+d v$. La somme des coordonnées de $u$ vaut $s$, et celle de $v$ est nulle. On obtient $c=(x+y)/s$, puis
$$B^kY=c u+(1-s)^k d v.$$
Le second terme disparaît à la limite. L’application limite envoie donc $Y$ sur $(x+y)u/s$. En particulier, les deux vecteurs de la base canonique ont la même image limite. En lisant les colonnes, on trouve que $B^k$ converge vers
$$\boxed{\Lambda=\frac{1}{\alpha+\beta}\begin{pmatrix}\beta&\beta\\ \alpha&\alpha\end{pmatrix}.}$$

> [!METHODE]
> Pour expliciter une limite de puissances diagonalisables, il n’est pas toujours nécessaire d’inverser la matrice de passage. On peut déterminer l’action du projecteur limite sur un vecteur arbitraire, puis lire sa matrice.

## Partie III — Normes sous-multiplicatives sur $\mathcal M_n(\mathbb C)$ ; rayon spectral

Une norme sous-multiplicative vérifie une condition portant sur le **produit**, en plus des axiomes de norme. Cette condition permet ensuite de majorer la norme d’une puissance par une puissance scalaire.

### III.A — Exemples de normes sous-multiplicatives sur $\mathcal M_n(\mathbb C)$

### Q11
> [!INDICATION]
> Vérifier d’abord les propriétés de norme à l’aide des sommes de modules par ligne.

> [!INDICATION]
> Pour le produit, garder la ligne $i$ fixée. Dans la somme sur la colonne $j$ et l’indice de produit $k$, choisir l’ordre qui fait apparaître des lignes entières de $B$.

#### Solution

Posons $\ell_i(A)=\sum_j|A_{ij}|$. Toutes ces sommes sont positives ou nulles. Si leur maximum est nul, chacune est nulle et chaque coefficient de $A$ est nul. La réciproque est immédiate. Pour un scalaire $c$, chaque somme de ligne est multipliée par $|c|$, donc le maximum aussi. Enfin, la somme de ligne de $A+B$ est majorée par $\ell_i(A)+\ell_i(B)$, donc par $\|A\|_\infty+\|B\|_\infty$. Le maximum sur $i$ conserve cette majoration : on a bien une norme.

Pour le produit, calculons avant de prendre le maximum :
$$\begin{aligned}
\ell_i(AB)&\le\sum_j\sum_k|A_{ik}|\,|B_{kj}|\\
&=\sum_k|A_{ik}|\,\ell_k(B)\\
&\le \ell_i(A)\,\|B\|_\infty.
\end{aligned}$$
Il reste à prendre le maximum sur les lignes de $AB$. On obtient **$\|AB\|_\infty\le\|A\|_\infty\|B\|_\infty$**.

> [!PIEGE]
> La norme de l’énoncé est le maximum des **sommes par ligne**, pas le maximum des modules des coefficients. Avec cette dernière expression, la même preuve ferait apparaître un facteur $n$.

### Q12
> [!INDICATION]
> À quelle ligne de $A$ et à quelle colonne de $B$ appliquer Q2 pour majorer un coefficient de $AB$ ?

> [!INDICATION]
> Élever la majoration au carré avant de sommer. Repérer le facteur qui ne dépend que de $i$ et celui qui ne dépend que de $j$.

#### Solution

Par inégalité triangulaire puis par Cauchy-Schwarz sur les modules,
$$\begin{aligned}
|(AB)_{ij}|&\le\sum_k |A_{ik}|\,|B_{kj}|\\
&\le \left(\sum_k|A_{ik}|^2\right)^{1/2}
      \left(\sum_k|B_{kj}|^2\right)^{1/2}.
\end{aligned}$$
Notons $a_i$ la somme des carrés des modules dans la ligne $i$ de $A$. Notons de même $b_j$ la somme des carrés des modules dans la colonne $j$ de $B$. Après élévation au carré, le majorant est $a_i b_j$. Sa somme sur les couples $(i,j)$ vaut $(\sum_i a_i)(\sum_j b_j)$. Ainsi
$$\|AB\|_2^2\le\|A\|_2^2\,\|B\|_2^2.$$
Les quantités étant positives ou nulles, **la racine carrée donne la sous-multiplicativité**.

> [!PIEGE]
> Ici $\|A\|_2$ est la racine de la somme des carrés des modules de tous les coefficients (norme de Frobenius). Il faut utiliser cette définition, sans la confondre avec la norme d’opérateur associée à la norme euclidienne des vecteurs.

### Q13
> [!INDICATION]
> Quelles opérations l’application $A\mapsto S^{-1}AS$ respecte-t-elle ? Distinguer ce qui sert aux axiomes de norme de ce qui sert au produit.

#### Solution

La conjugaison $\Phi(A)=S^{-1}AS$ est linéaire et inversible, d’inverse $M\mapsto SMS^{-1}$. Ainsi $\nu(A)=N(\Phi(A))$ est positive ou nulle ; elle ne s’annule que si $\Phi(A)=0$, c’est-à-dire $A=0$. La linéarité de $\Phi$ et les axiomes de $N$ donnent l’homogénéité et l’inégalité triangulaire.

Pour le produit, on insère $SS^{-1}$ entre $A$ et $B$ :
$$\Phi(AB)=(S^{-1}AS)(S^{-1}BS).$$
La sous-multiplicativité de $N$ donne alors **$\nu(AB)\le\nu(A)\nu(B)$**. On a construit une nouvelle norme ; on n’a pas affirmé que $N$ elle-même était invariante par similitude.

### III.B — Rayon spectral

### III.B.1)

### Q14
> [!INDICATION]
> Revenir à l’objet dont les racines constituent le spectre. Comment se comporte-t-il par similitude ?

#### Solution

On a $tI_n-S^{-1}AS=S^{-1}(tI_n-A)S$. En prenant les déterminants, les facteurs $\det(S^{-1})$ et $\det S$ se compensent. Les polynômes caractéristiques sont donc identiques, ainsi que les ensembles de valeurs propres. Leur maximum en module est le même :
$$\boxed{\rho(S^{-1}AS)=\rho(A).}$$

### Q15
> [!INDICATION]
> Utiliser le corps de base pour réduire $A$. Il n’est pas nécessaire d’obtenir une matrice diagonale : où se lisent les valeurs propres d’une matrice triangulaire ?

#### Solution

**Rappel de cours :** une matrice est trigonalisable lorsque son polynôme caractéristique est scindé sur le corps considéré. C’est le cas ici puisque ce corps est $\mathbb C$. Notons $T$ une matrice triangulaire supérieure semblable à $A$. Son coefficient diagonal d’indice $i$ est noté $\lambda_i$.

Le produit de matrices triangulaires supérieures est triangulaire supérieur, et ses coefficients diagonaux sont les produits des coefficients diagonaux correspondants. Ainsi $T^k$ porte les $\lambda_i^k$ sur sa diagonale. Comme $A^k$ lui est semblable, on obtient, pour $k\ge 1$,
$$\boxed{\rho(A^k)=\rho(A)^k.}$$
La diagonale de $\alpha T$ est constituée des $\alpha\lambda_i$. En prenant les modules puis le maximum, il vient
$$\boxed{\rho(\alpha A)=|\alpha|\rho(A).}$$
La formule comprend le cas $\alpha=0$.

### Q16
> [!INDICATION]
> La relation $AX=\lambda X$ fait intervenir un vecteur, or $N$ n’est définie que sur les matrices carrées. Comment conserver cette relation en ajoutant des colonnes ?

#### Solution

Fixons $\lambda$ et un vecteur propre associé $X\ne 0$. Prenons pour $H$ la matrice dont la première colonne est $X$ et dont les autres colonnes sont nulles. La multiplication par $A$ agit séparément sur les colonnes, donc $AH=\lambda H$. Par conséquent
$$\begin{aligned}
|\lambda|\,N(H)&=N(AH)\\
&\le N(A)N(H).
\end{aligned}$$
On peut simplifier par $N(H)$ car $H$ est non nulle. Ainsi $|\lambda|\le N(A)$ pour **chaque** valeur propre, et donc
$$\boxed{\rho(A)\le N(A).}$$

> [!METHODE]
> Ce raisonnement n’utilise aucune norme sur les vecteurs. L’ajout de colonnes nulles permet d’exploiter la sous-multiplicativité d’une norme matricielle quelconque, pas seulement d’une norme d’opérateur.

### III.B.2)

On veut maintenant garder les valeurs propres de la forme triangulaire $T$ tout en réduisant le poids des coefficients hors diagonale. Le changement d’échelle est donné par $D_\tau=\operatorname{diag}(1,\tau,\ldots,\tau^{n-1})$.

### Q17
> [!INDICATION]
> Traiter séparément la multiplication à droite, qui agit sur les colonnes, et celle à gauche, qui agit sur les lignes.

#### Solution

La multiplication à droite par $D_\tau$ agit sur les colonnes. Elle multiplie la colonne $j$ de $T$ par $\tau^{j-1}$. De même, à gauche, $D_\tau^{-1}$ multiplie la ligne $i$ par $1/\tau^{i-1}$. Ainsi, pour $\tau>0$,
$$(D_\tau^{-1}TD_\tau)_{ij}=\tau^{j-i}T_{ij}.$$
Sous la diagonale, le coefficient est nul puisque $T_{ij}=0$. Sur la diagonale il vaut $T_{ii}$. **Au-dessus de la diagonale, le facteur est une puissance de $\tau$ d’exposant strictement positif**, par exemple $\tau$ sur la première surdiagonale et $\tau^2$ sur la suivante.

### Q18
> [!INDICATION]
> Pour une ligne fixée, isoler le terme diagonal dans la somme des modules. Que deviennent les autres termes quand $\tau$ tend vers zéro ?

> [!INDICATION]
> Examiner le domaine de définition de l’inverse, puis celui des expressions obtenues coefficient par coefficient : ces domaines sont-ils identiques ?

#### Solution

Pour $\tau\ne 0$, la même formule diagonale définit $D_\tau$ même si $\tau<0$. En notant $U(\tau)=D_\tau^{-1}TD_\tau$, la somme des modules de sa ligne $i$ est
$$f_i(\tau)=|T_{ii}|+\sum_{j>i}|\tau|^{j-i}|T_{ij}|.$$
Le membre de droite définit une fonction continue sur $\mathbb R$, qui vaut $|T_{ii}|$ en zéro. Le maximum $f$ de ces $n$ fonctions est continu. Puisque $T$ est triangulaire, $f(0)=\max_i|T_{ii}|=\rho(T)$.

Fixons $\varepsilon>0$. Par continuité, il existe $\eta>0$ tel que $f(\tau)<\rho(T)+\varepsilon$ dès que $|\tau|<\eta$. Avec $\delta=\eta/2$, on obtient donc, pour $0<|\tau|\le\delta$,
$$\boxed{\|U(\tau)\|_\infty\le\rho(T)+\varepsilon.}$$

**Précision en zéro.** Pour $n\ge 2$, la matrice diagonale $D_0$ serait singulière. Ce n’est donc pas le produit avec $D_0^{-1}$ que l’on évalue. On prolonge $U$ par la matrice diagonale de coefficients $T_{ii}$ ; sa norme est $f(0)$ et vérifie aussi la majoration. Pour la suite du problème, seuls les $\tau$ strictement positifs sont nécessaires.

### Q19
> [!INDICATION]
> Composer le passage de $A$ à $T$ avec le changement d’échelle de Q17. Dans quel ordre faut-il multiplier les matrices de passage ?

#### Solution

Soit $P$ inversible tel que $P^{-1}AP=T$ soit triangulaire supérieure. Fixons $0<\tau\le\delta$ comme en Q18 pour cette matrice $T$, puis posons $S=PD_\tau$. On a
$$S^{-1}AS=D_\tau^{-1}(P^{-1}AP)D_\tau.$$
Sur **tout** l’espace des matrices, définissons
$$N(M)=\|S^{-1}MS\|_\infty.$$
Q11 et Q13 assurent qu’il s’agit d’une norme sous-multiplicative. Évaluée en $A$, elle est majorée par $\rho(T)+\varepsilon$, d’après le choix de $\tau$. Or $T$ et $A$ sont semblables, donc
$$\boxed{N(A)\le\rho(A)+\varepsilon.}$$

> [!METHODE]
> Q16 donne une borne inférieure valable pour toutes les normes sous-multiplicatives ; Q19 construit des normes qui l’approchent. Il faut garder le $\varepsilon$ : pour une matrice nilpotente non nulle, le rayon spectral vaut zéro, mais aucune norme ne vaut zéro en cette matrice.

### III.B.3)

### Q20
> [!INDICATION]
> Dans le sens nécessaire, appliquer la borne de Q16 aux puissances, pas seulement à $A$.

> [!INDICATION]
> Pour la réciproque, choisir $\varepsilon$ en fonction de l’écart entre le rayon spectral et un. Fixer ensuite une seule norme, indépendante de $k$.

#### Solution

**Nécessité.** Supposons $A^k\to 0$. En particulier $\|A^k\|_\infty\to 0$. Les questions 15 et 16 donnent
$$\begin{aligned}
\rho(A)^k&=\rho(A^k)\\
&\le\|A^k\|_\infty.
\end{aligned}$$
La suite géométrique de terme général $\rho(A)^k$ tend donc vers zéro. Comme $\rho(A)\ge 0$, cela impose $\rho(A)<1$.

**Suffisance.** Supposons $\rho(A)<1$ et prenons $\varepsilon=(1-\rho(A))/2$. Par Q19, on dispose d’une norme sous-multiplicative telle que $N(A)\le(1+\rho(A))/2<1$. Une récurrence sur $k$ donne $N(A^k)\le N(A)^k$. La majoration géométrique entraîne $N(A^k)\to 0$. L’espace des matrices étant de dimension finie, les normes y sont équivalentes : cette convergence est bien la convergence matricielle usuelle. Finalement,
$$\boxed{A^k\to 0\quad\Longleftrightarrow\quad \rho(A)<1.}$$

## Partie IV — Théorème de Perron-Frobenius pour une classe de matrices symétriques positives

Deux bases ont des rôles différents : la base propre orthonormée sert à évaluer la forme quadratique, et la base canonique est celle dans laquelle on connaît le signe des coefficients. Dans IV.A à IV.C, les vecteurs considérés sont réels.

### IV.A

### Q21
> [!INDICATION]
> Repérer l’hypothèse qui permet non seulement de diagonaliser, mais de choisir une base de diagonalisation orthonormée.

#### Solution

Le **théorème spectral réel** s’applique puisque $A$ est réelle et symétrique. Ses valeurs propres sont réelles et il existe une base orthonormée de $\mathbb R^n$ formée de vecteurs propres de $A$. En particulier $A$ est diagonalisable sur $\mathbb R$.

Les espaces propres pour des valeurs propres distinctes sont deux à deux orthogonaux. En effet, si $AX=\lambda X$ et $AY=\gamma Y$, la symétrie donne $(AX\mid Y)=(X\mid AY)$. Il vient $(\lambda-\gamma)(X\mid Y)=0$, d’où l’orthogonalité si $\lambda\ne\gamma$. La somme de tous les espaces propres est l’espace entier.

### Q22
> [!INDICATION]
> Si le maximum des modules était nul, quelle serait la forme diagonale de $A$ ?

#### Solution

Si $r=0$, chaque valeur propre a un module nul et vaut donc zéro. Dans une base propre, la matrice de l’endomorphisme serait la matrice nulle ; elle serait alors nulle dans toute base. Ceci contredit $A\ne 0$. On en déduit **$r>0$**.

> [!PIEGE]
> Une matrice non nulle peut en général avoir un spectre réduit à zéro. C’est la diagonalisabilité, et non la seule condition $A\ne 0$, qui permet ici de conclure.

### Q23
> [!INDICATION]
> Décomposer $X$ sur la base de Q21. Quels poids, de somme un, apparaissent devant les valeurs propres ?

#### Solution

Soit $(u_i)$ une base orthonormée de vecteurs propres, avec $Au_i=\lambda_i u_i$. Écrivons $X=\sum_i x_i u_i$. L’orthonormalité donne $\sum_i x_i^2=\|X\|^2=1$. Dans le produit scalaire de $X$ et de $AX$, les termes d’indices distincts s’annulent, si bien que
$$X^\top AX=\sum_i\lambda_i x_i^2.$$
Il s’agit d’une moyenne des $\lambda_i$ avec les poids positifs ou nuls $x_i^2$. En majorant chacune des valeurs propres par $\mu$, on trouve
$$\boxed{X^\top AX\le \mu.}$$

### Q24
> [!INDICATION]
> Étudier la différence entre le majorant et la forme quadratique. Une somme de termes positifs ou nuls peut-elle s’annuler par compensation ?

#### Solution

Comme $\sum_i x_i^2=1$, la différence s’écrit
$$\mu-X^\top AX=\sum_i(\mu-\lambda_i)x_i^2.$$
Si elle est nulle, chaque terme est nul. En particulier, dès que $\lambda_i<\mu$, on a $x_i=0$. La décomposition de $X$ ne comporte alors que des vecteurs propres pour $\mu$, donc $AX=\mu X$. Réciproquement, pour un vecteur propre unitaire de $\mu$, le produit $X^\top AX$ vaut $\mu\|X\|^2=\mu$. Ceci prouve l’équivalence.

> [!METHODE]
> Un majorant sur la sphère unité et son cas d’égalité donnent plus que la valeur du maximum : ils caractérisent les vecteurs qui l’atteignent. On pourra ainsi prouver qu’un vecteur est propre sans calculer directement son image.

### Q25
> [!INDICATION]
> Pour introduire $|X|$, dans quelle base les coefficients de $A$ sont-ils connus comme positifs ou nuls ?

> [!INDICATION]
> Vérifier la norme euclidienne du nouveau vecteur avant de lui appliquer Q23.

#### Solution

Revenons aux coordonnées canoniques $X_i$. Dans cette base, l’expression de la forme est une somme de termes $A_{ij}X_iX_j$. Comme $A_{ij}\ge 0$, l’inégalité triangulaire donne
$$\begin{aligned}
|X^\top AX|&\le\sum_{i,j} A_{ij}|X_i|\,|X_j|\\
&=|X|^\top A|X|.
\end{aligned}$$
D’autre part, les carrés des coordonnées n’ont pas changé : $|X|$ est unitaire. La majoration de Q23, valable pour **tout** vecteur unitaire, donne donc
$$\boxed{|X|^\top A|X|\le\mu.}$$
La combinaison des deux estimations est l’inégalité demandée.

### Q26
> [!INDICATION]
> Pour comparer le module d’une valeur propre à $\mu$, choisir dans Q25 un vecteur sur lequel la forme quadratique vaut cette valeur propre.

#### Solution

Pour $\lambda\in\operatorname{sp}(A)$, soit $X$ un vecteur propre associé que l’on a normalisé. On a $X^\top AX=\lambda$, car $X^\top X=1$. Q25 implique alors **$|\lambda|\le\mu$**, y compris lorsque $\lambda$ est négative. En prenant le maximum sur toutes les valeurs propres, on trouve $r\le\mu$. Dans l’autre sens, puisque $\mu$ est valeur propre, $|\mu|\le r$. On conclut
$$\boxed{\mu=r.}$$

> [!PIEGE]
> « Symétrique à coefficients positifs ou nuls » ne signifie pas que toutes les valeurs propres sont positives ou nulles. L’argument compare les **modules** des valeurs propres à la plus grande valeur propre ; Q31 donnera un exemple avec une valeur propre négative.

### IV.B

On renforce maintenant l’hypothèse en $A>0$. Il faut distinguer trois conclusions : existence d’un vecteur propre strictement positif, dimension de son espace propre, et absence d’une autre valeur propre de même module.

### Q27
> [!INDICATION]
> Examiner les deux extrémités de la majoration de Q25 pour le vecteur propre de l’énoncé. Puis utiliser le cas d’égalité.

> [!INDICATION]
> Pour exclure des coordonnées nulles dans $|X|$, utiliser son équation propre et revenir à Q1.

#### Solution

On a $\|X\|=1$ et $AX=rX$, d’où $X^\top AX=r$. D’après Q25, le nombre $|X|^\top A|X|$ est compris entre $r$ et $\mu$. Comme $\mu=r$, le vecteur $|X|$ réalise lui aussi le maximum de la forme sur la sphère unité. Q24 montre que
$$A|X|=r|X|.$$
Le vecteur $|X|$ est positif ou nul coefficient par coefficient, et n’est pas nul puisque sa norme vaut un. Q1 avec $A>0$ assure donc que $A|X|$ est strictement positif. En divisant par $r>0$, on obtient $|X|>0$. Ainsi **$|X|$ est un vecteur propre unitaire strictement positif de $A$ associé à $r$**.

### Q28
> [!INDICATION]
> Comparer $|AX|$ et $A|X|$ en utilisant les deux équations propres disponibles.

> [!INDICATION]
> Sur une ligne fixée, interpréter l’égalité obtenue comme un cas d’égalité de l’inégalité triangulaire de la partie I.

#### Solution

Comme $AX=rX$, on a $|AX|=r|X|$. Par Q27, le membre de droite est aussi $A|X|$. Considérons par exemple la première ligne :
$$\left|\sum_j A_{1j}X_j\right|=\sum_j A_{1j}|X_j|.$$
Le membre de droite est la somme des modules des termes de gauche. Par Q4, tous les termes non nuls $A_{1j}X_j$ ont la même direction dans le plan complexe ; ici ils sont réels, donc ils ont le même signe. Or tous sont non nuls par Q27 et chaque $A_{1j}$ est strictement positif. Les $X_j$ ont donc tous le même signe. **Ainsi $X=|X|$ ou $X=-|X|$.**

### Q29
> [!INDICATION]
> Si la dimension était au moins deux, choisir dans le même espace propre deux vecteurs unitaires dont le produit scalaire est nul. Quel signe ce produit peut-il avoir après orientation des vecteurs ?

#### Solution

Par Q26, $r$ est une valeur propre, donc son espace propre est de dimension au moins un. Si sa dimension était au moins deux, il contiendrait deux vecteurs unitaires orthogonaux $U$ et $V$ (prendre deux éléments d’une base orthonormée de cet espace). Q27 et Q28 permettent de choisir séparément leur signe pour que $U>0$ et $V>0$.

Changer ces signes n’affecte pas l’orthogonalité. Pourtant $U^\top V=\sum_i U_iV_i$ est une somme de termes strictement positifs. Cette contradiction donne
$$\boxed{\dim\ker(A-rI_n)=1.}$$

### Q30
> [!INDICATION]
> Relier d’abord multiplicité algébrique et dimension de l’espace propre en utilisant la réduction de $A$.

> [!INDICATION]
> Pour traiter le signe opposé, chercher une puissance de $A$ qui reste strictement positive et pour laquelle les deux valeurs $r$ et $-r$ donneraient la même valeur propre.

#### Solution

Dans une base de diagonalisation, le nombre d’occurrences de $r$ sur la diagonale donne à la fois sa multiplicité dans le polynôme caractéristique et la dimension de son espace propre. Par Q29, **$r$ est donc une valeur propre simple**.

Considérons maintenant $C=A^2$. Elle est symétrique, et chacun de ses coefficients $\sum_k A_{ik}A_{kj}$ est strictement positif. Les valeurs propres de $C$ se lisent en élevant au carré la diagonale d’une forme diagonale de $A$ ; son rayon spectral est ainsi $r^2$. Q29 s’applique donc également à $C$ : l’espace propre de $C$ pour $r^2$ est une droite.

Si $A$ avait une valeur propre $-r$, un vecteur propre associé et un vecteur propre pour $r$ seraient indépendants. Leurs valeurs propres sont en effet distinctes car $r>0$. Mais $C$ multiplierait chacun d’eux par $r^2$, et la droite précédente contiendrait deux vecteurs indépendants. C’est impossible. Le spectre étant réel, **$r$ est la seule valeur propre de module $r$**.

> [!PIEGE]
> La simplicité de $r$ **pour $A$ seule** n’empêche pas l’existence d’une autre valeur propre simple $-r$. C’est la dimension de l’espace propre **pour $A^2$** qui fournit la contradiction.

### Q31
> [!INDICATION]
> En dimension deux, quelle relation entre les valeurs propres permettrait d’en obtenir deux distinctes de même module ? Quel coefficient du polynôme caractéristique permettrait d’imposer cette relation ?

#### Solution

Prenons
$$A=\begin{pmatrix}0&1\\1&0\end{pmatrix}.$$
Elle est symétrique et positive, mais pas strictement positive. Elle fixe $(1,1)^\top$ et envoie $(1,-1)^\top$ sur son opposé. On a donc $\operatorname{sp}(A)=\{1,-1\}$. Le rayon spectral est $1$, et **deux valeurs propres distinctes ont ce module**.

Il s’agit bien d’un contre-exemple à l’unicité, et non à la simplicité de $1$, qui est simple dans cet exemple. Pour voir que la simplicité aussi peut être perdue sous la seule hypothèse $A\ge 0$, on peut prendre $I_2$.

### IV.C

Seule une puissance $C=A^p$ est supposée strictement positive. Il faut rapatrier sur $A$ les conclusions établies pour $C$, alors que deux valeurs propres distinctes peuvent devenir égales après élévation à la puissance $p$.

### Q32
> [!INDICATION]
> Commencer par déterminer le rayon spectral de $C$ dans une base propre de $A$.

> [!INDICATION]
> Dans quel sens l’équation propre pour $A$ donne-t-elle automatiquement une équation propre pour $C$ ? Comparer ensuite les dimensions.

#### Solution

La matrice $C=A^p$ est réelle symétrique, et elle est strictement positive par hypothèse. Dans une base propre orthonormée de $A$, la diagonale de $C$ est formée des $\lambda_i^p$. Ainsi $\rho(C)=r^p$. Par Q27 et Q29, l’espace propre de $C$ pour $r^p$ est une droite admettant un générateur $W>0$.

Pour tout $X$ tel que $AX=rX$, l’itération de l’équation donne $CX=r^pX$. On en déduit
$$\ker(A-rI_n)\subset\ker(C-r^pI_n).$$
Le membre de gauche n’est pas nul puisque $r$ est valeur propre de $A$ par Q26. Un sous-espace non nul d’une droite est la droite entière. Ainsi
$$\boxed{\ker(A-rI_n)=\mathbb R W.}$$

### Q33
> [!INDICATION]
> Le spectre de $A$ est réel. Si une autre valeur propre atteignait le module maximal, quelle serait sa puissance $p$-ième selon la parité de $p$ ?

> [!INDICATION]
> Dans un cas on peut contredire l’unicité d’une valeur propre de $C$ de module maximal ; dans l’autre, examiner directement l’espace propre déterminé en Q32.

#### Solution

Comme $r>0$ et que toutes les valeurs propres sont réelles, le seul concurrent de $r$ est $-r$. Supposons qu’il existe $Y\ne 0$ tel que $AY=-rY$.

- **Si $p$ est impair**, alors $CY=-r^pY$. Or $C$ est symétrique strictement positive de rayon spectral $r^p$. Par Q30, $-r^p$ n’est pas valeur propre de $C$. D’où une contradiction.
- **Si $p$ est pair**, alors $CY=r^pY$. L’égalité des espaces démontrée en Q32 implique $AY=rY$. En comparant avec $AY=-rY$, on trouve $2rY=0$, impossible.

Par conséquent **$r$ est l’unique valeur propre de module maximal**. Dans le cas pair, la seule connaissance de la valeur numérique $(-r)^p$ ne suffisait pas : c’est l’identification de l’espace propre qui permet de conclure.

### IV.D — Une application : un théorème de Ky Fan

La matrice complexe $A$ à étudier n’est plus supposée symétrique. La matrice strictement positive $B$ sert à contrôler les modules des coefficients hors diagonale de $A$. On utilise pour $B$ l’extension du théorème admise dans l’énoncé.

### Q34
> [!INDICATION]
> Pour une valeur propre et un vecteur propre associé, isoler dans une ligne le terme diagonal. Quel choix de ligne permettra de majorer tous les rapports de modules de coordonnées ?

#### Solution

Fixons une valeur propre $\lambda$ et un vecteur propre associé $Y$. Comme $Y\ne 0$, l’une de ses coordonnées, d’indice $i$, a un module maximal strictement positif. Sur cette ligne, l’équation propre devient
$$(\lambda-A_{ii})Y_i=\sum_{j\ne i}A_{ij}Y_j.$$
En prenant les modules et en divisant par $|Y_i|$, il vient
$$\begin{aligned}
|\lambda-A_{ii}|
&\le \sum_{j\ne i}|A_{ij}|\frac{|Y_j|}{|Y_i|}\\
&\le \sum_{j\ne i}|A_{ij}|.
\end{aligned}$$
On vient d’associer à $\lambda$ **au moins un** disque qui la contient. L’indice peut changer avec $\lambda$, ce qui donne une réunion :
$$\boxed{\operatorname{sp}(A)\subset
\bigcup_{i=1}^n\left\{z\in\mathbb C:\ |z-A_{ii}|\le\sum_{j\ne i}|A_{ij}|\right\}.}$$

### Q35
> [!INDICATION]
> Le spectre ne change pas par similitude. Examiner l’effet d’une similitude diagonale sur les centres et sur les rayons des disques de Q34.

> [!INDICATION]
> Choisir les coefficients diagonaux du changement de base à partir du vecteur propre positif de $B$. Dans la somme de ligne pondérée, réintroduire le terme diagonal pour utiliser l’équation propre.

#### Solution

Le résultat admis fournit un vecteur $X>0$ tel que $BX=\rho(B)X$. La stricte positivité a deux usages : $D=\operatorname{diag}(X_1,\ldots,X_n)$ est inversible et les rapports $X_j/X_i$ sont positifs. Posons $C=D^{-1}AD$. Comme en Q17,
$$C_{ij}=\frac{X_j}{X_i}A_{ij}.$$
Ainsi les centres des disques sont inchangés : $C_{ii}=A_{ii}$. Pour le rayon associé à la ligne $i$, utilisons seulement l’hypothèse portant sur les couples $j\ne i$ :
$$\begin{aligned}
\sum_{j\ne i}|C_{ij}|
&=\frac1{X_i}\sum_{j\ne i}|A_{ij}|X_j\\
&\le\frac1{X_i}\sum_{j\ne i}B_{ij}X_j\\
&=\frac{(BX)_i}{X_i}-B_{ii}\\
&=\rho(B)-B_{ii}.
\end{aligned}$$
Ce dernier nombre est bien positif ou nul puisqu’il représente une somme de termes positifs ou nuls. Q34 appliquée à $C$ localise son spectre dans les disques de centres $A_{ii}$ et de ces rayons majorés. Comme $C$ est semblable à $A$, on a finalement
$$\boxed{\operatorname{sp}(A)\subset
\bigcup_{i=1}^n\left\{z\in\mathbb C:\ |z-A_{ii}|\le \rho(B)-B_{ii}\right\}.}$$

> [!METHODE]
> Si $Y$ est un vecteur propre de $A$, le vecteur $D^{-1}Y$ est propre pour la matrice conjuguée. La « plus grande coordonnée » de Q34 est devenue celle qui maximise $|Y_i|/X_i$. Le changement de base introduit les poids qui permettent d’exploiter $B$.

## Bilan

- **Pour les puissances**, choisir une base propre si elle existe. À défaut, une base de trigonalisation et un changement d’échelle suffisent pour construire une norme dans laquelle une matrice de rayon spectral strictement inférieur à un est de norme strictement inférieure à un.
- **Pour les signes**, repérer où une inégalité devient une égalité. En Q27, cela caractérise $|X|$ comme vecteur propre ; en Q28, cela exclut toute compensation entre les coordonnées de $X$.
- **Pour les multiplicités**, distinguer le nombre de valeurs propres d’un certain module, la multiplicité algébrique d’une valeur propre et la dimension de son espace propre. Le passage à une puissance peut confondre deux valeurs propres, d’où l’importance de comparer aussi les espaces.
- **Pour localiser le spectre**, partir d’un vecteur propre et choisir une coordonnée maximale, éventuellement après pondération. On obtient une information sans calculer de polynôme caractéristique.

Un prolongement relie II et IV : pour une matrice symétrique positive admettant une puissance strictement positive, soit $U$ le vecteur propre strictement positif unitaire de $r$. Dans une base propre orthonormée commençant par $U$, la première valeur propre de $A/r$ est un et toutes les autres sont de module strictement inférieur à un. Ainsi $(A/r)^k$ tend vers $UU^\top$, le projecteur **orthogonal** sur la droite de $U$.
