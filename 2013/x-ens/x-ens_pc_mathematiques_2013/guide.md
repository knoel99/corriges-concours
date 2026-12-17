# X–ENS–ESPCI PC — Mathématiques 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Le sujet construit la méthode de Jacobi pour approcher les valeurs propres d’une matrice symétrique réelle. Une rotation dans un plan de coordonnées efface un coefficient hors diagonale. Le choix du pivot détermine ensuite ce que l’on peut conclure sur la suite des matrices. La question 5, qui porte sur des distances entre réels, fournit le contrôle des déplacements diagonaux dans la troisième partie.

L’épreuve dure quatre heures. La question 7 mérite une rédaction soigneuse, car les signes de son bloc de taille deux servent jusqu’à la question 13. La quatrième partie, qui ne dépend que de la convergence des matrices et du déterminant, peut se traiter séparément.

## 1. Préliminaires

Les rotations conservent les normes. La dernière question compare les sommes de distances à deux couples d’extrémités de même milieu.

### Question 1

> [!INDICATION]
> Observer l’image des trois vecteurs de la base canonique.

#### Solution

En dimension trois, l’axe engendré par le vecteur de base dont l’indice est distinct de $p,q$ est fixé point par point. Dans le plan engendré par $(e_p,e_q)$, orienté dans cet ordre, $e_p$ a pour image $\cos\theta\,e_p+\sin\theta\,e_q$ et $e_q$ a pour image $-\sin\theta\,e_p+\cos\theta\,e_q$. **C’est la rotation d’angle $\theta$ dans ce plan, autour de l’axe perpendiculaire.**

### Question 2

> [!INDICATION]
> Séparer le plan des deux indices choisis de son orthogonal.

#### Solution

Sur le plan $(e_p,e_q)$, la transposée a pour bloc la rotation d’angle $-\theta$, inverse de celle d’angle $\theta$. Sur l’orthogonal, les deux transformations sont l’identité. Donc $R_{p,q}(\theta)^\top R_{p,q}(\theta)=I_n$. **La matrice est orthogonale.**

### Question 3

> [!INDICATION]
> Pour la symétrie, transposer le produit. Pour la similitude, identifier l’inverse du changement de base.

#### Solution

Puisque $S^\top=S$, on a $(R^\top SR)^\top=R^\top SR$. Puisque $R^\top=R^{-1}$, cette matrice est $R^{-1}SR$. Elle est donc **symétrique et semblable à $S$**.

### Question 4

> [!INDICATION]
> Passer au carré de la norme, puis utiliser la trace d’un produit.

#### Solution

On calcule $\|UAV\|^2=\operatorname{Tr}(V^\top A^\top U^\top UAV)=\operatorname{Tr}(V^\top A^\top AV)$. Par cyclicité de la trace et $VV^\top=I_n$, cette expression vaut $\operatorname{Tr}(A^\top A)$. **Les normes sont égales.**

### Question 5

> [!INDICATION]
> Sur chacun des intervalles découpés par les quatre nombres, remplacer les valeurs absolues par des expressions affines.

#### Solution

La condition $a+d=b+c$ donne $b-a=d-c$. La fonction vaut zéro pour $x\le a$ ou $x\ge d$. Sur $[a,b]$ elle vaut $2(x-a)$, sur $[b,c]$ elle vaut $2(b-a)$, et sur $[c,d]$ elle vaut $2(d-x)$. Elle est croissante, constante puis décroissante entre ses deux portions nulles. **Ses valeurs sont toutes positives ou nulles**, également lorsque certains des intervalles se réduisent à un point.

![Figure 1 — Graphe affine par morceaux dans le cas où les quatre abscisses sont distinctes. Les deux côtés obliques ont des pentes opposées.](figures/somme-de-distances.svg)

## 2. Conjugaison par une matrice de rotation

Dans chaque formule, les seuls indices distingués sont ceux du pivot. Distinguer les entrées du bloc central de celles à cheval sur le bloc et son extérieur.

### Question 6

> [!INDICATION]
> Utiliser l’invariance de la trace en regardant quels coefficients diagonaux peuvent changer.

#### Solution

Notons $R=R_{p,q}(\theta)$. La trace de $S'=R^{-1}SR$ est celle de $S$. Pour $i\notin\{p,q\}$, $Re_i=e_i$ donc $s'_{ii}=s_{ii}$. En retirant ces termes des deux traces, il reste **$s'_{pp}+s'_{qq}=s_{pp}+s_{qq}$**.

### Question 7

> [!INDICATION]
> Écrire un coefficient comme la valeur de la forme bilinéaire associée à $S$ sur deux colonnes de la rotation.

> [!INDICATION]
> Distinguer les indices extérieurs au plan de rotation, puis terminer par le bloc de taille deux.

#### Solution

Posons $c=\cos\theta$, $h=\sin\theta$, $\alpha=s_{pp}$, $\beta=s_{qq}$ et $\gamma=s_{pq}$. Comme $s'_{ij}=(Re_i)^\top S(Re_j)$, on a $s'_{ij}=s_{ij}$ quand $i,j\notin\{p,q\}$. Si $k\notin\{p,q\}$, alors

$$s'_{kp}=c s_{kp}+h s_{kq},\qquad s'_{kq}=-h s_{kp}+c s_{kq}.$$

Par symétrie, $s'_{pk}=s'_{kp}$ et $s'_{qk}=s'_{kq}$. Enfin,

$$s'_{pp}=\alpha c^2+2\gamma ch+\beta h^2,\qquad s'_{qq}=\alpha h^2-2\gamma ch+\beta c^2,$$

$$s'_{pq}=s'_{qp}=\gamma(c^2-h^2)+(\beta-\alpha)ch.$$

> [!JURY]
> Le rapport de 2013 demande de distinguer explicitement les positions des indices. La conservation de la somme des deux termes diagonaux donne une vérification immédiate des signes dans le bloc central.

### Question 8(a)

> [!INDICATION]
> Diviser la formule du coefficient à annuler par le carré du cosinus.

#### Solution

On a $c>0$ puisque $|\theta|<\pi/2$. En posant $t=h/c$, la formule de 7 donne $s'_{pq}/c^2=\gamma(1-t^2)+(\beta-\alpha)t$. Comme $\gamma\ne0$, l’annulation équivaut à

$$\boxed{t^2+\frac{\alpha-\beta}{\gamma}t-1=0.}$$

### Question 8(b)

> [!INDICATION]
> Utiliser le produit des racines pour les situer en valeur absolue. Examiner séparément le cas où elles ont la même valeur absolue.

#### Solution

Le discriminant est strictement positif et le produit des racines vaut $-1$. Si leurs modules diffèrent, l’une a un module strictement inférieur à 1 et l’autre strictement supérieur à 1. Si leurs modules sont égaux, ce sont $-1$ et $1$, dont seule $1$ appartient à $(-1,1]$. Dans tous les cas **$t_0$ est l’unique racine dans $(-1,1]$**. Avec $\theta_j=\arctan t_j$, on a $\cos(\theta_1-\theta_0)=\cos\theta_1\cos\theta_0(1+t_0t_1)=0$. La différence appartient à $(-\pi,\pi)$, donc **$|\theta_1-\theta_0|=\pi/2$**.

### Question 8(c)

> [!INDICATION]
> Dans le bloc où le coefficient croisé s’annule, la première colonne de la rotation est un vecteur propre.

#### Solution

Dans le plan des deux indices, la matrice $\left(\begin{smallmatrix}\alpha&\gamma\\ \gamma&\beta\end{smallmatrix}\right)$ multipliée par la colonne $(c,h)^\top$ vaut $s'_{pp}(c,h)^\top$. En effet la matrice conjuguée de ce bloc est diagonale. La première coordonnée donne $s'_{pp}=\alpha+t\gamma$. Par 6, **$s'_{qq}=\beta-t\gamma$**.

### Question 8(d)

> [!INDICATION]
> Compter les coefficients symétriques deux fois. Comparer les normes des couples extérieurs au bloc avant et après rotation.

#### Solution

Pour $k\notin\{p,q\}$, le couple $(s'_{kp},s'_{kq})$ a la même somme de carrés que $(s_{kp},s_{kq})$ par 7. Ceci vaut aussi pour les positions symétriques. Hors des deux lignes et colonnes, rien ne change. Les deux coefficients $(p,q)$ et $(q,p)$, qui contribuaient chacun pour $\gamma^2$, disparaissent. Donc **$\|E'\|^2=\|E\|^2-2\gamma^2$**.

### Question 8(e)

> [!INDICATION]
> Partager le carré de la norme en deux sommes sur des positions disjointes.

#### Solution

La question 4 donne $\|S'\|=\|S\|$ en prenant $U=R^\top$, $V=R$. Les coefficients diagonaux et hors diagonale occupent des positions disjointes. Donc $\|D'\|^2=\|S\|^2-\|E'\|^2=\|D\|^2+2\gamma^2$.

### Question 9

> [!INDICATION]
> La tangente détermine-t-elle le signe du cosinus dans l’intervalle imposé ?

#### Solution

Puisque $c>0$ et $1+\tan^2\theta=1/c^2$, on a $c=1/\sqrt{1+t^2}$ et $h=t/\sqrt{1+t^2}$. Les formules de 7 expriment donc **chaque coefficient de $S'$ à partir de ceux de $S$ et de la racine choisie**.

### Question 10(a)

> [!INDICATION]
> Combien de coefficients sont comptés dans la norme de la partie hors diagonale ? Majorer chacun par celui choisi.

#### Solution

Comme $|\gamma|$ est maximal, $\|E\|^2\le n(n-1)\gamma^2$. D’après 8(d),

$$\boxed{\|E'\|\le\rho\|E\|,\qquad \rho=\sqrt{1-\frac{2}{n(n-1)}}<1.}$$

Pour $n=2$, on a $\rho=0$ et une seule rotation annule les deux coefficients hors diagonale.

### Question 10(b)

> [!INDICATION]
> Quels sont les termes du changement diagonal ? Se servir du module de la petite racine.

#### Solution

Par 8(c), $\|D'-D\|^2=2t_0^2\gamma^2$. Comme $|t_0|\le1$ et que $\|E\|^2$ contient au moins les deux termes $\gamma^2$, on obtient **$\|D'-D\|\le\|E\|$**.

### Question 11

> [!INDICATION]
> Exprimer le nouvel écart à l’aide de la racine, développer son carré puis employer l’équation satisfaite par celle-ci.

#### Solution

En posant $\delta=\beta-\alpha$, l’équation de 8(a) donne $\delta t=\gamma(t^2-1)$. Le nouvel écart diagonal vaut $\delta-2t\gamma$. Donc

$$(\delta-2t\gamma)^2-\delta^2=4t^2\gamma^2-4t\gamma\delta=4\gamma^2.$$

**L’écart absolu augmente**, strictement ici puisque $\gamma\ne0$.

### Question 12(a)

> [!INDICATION]
> Étudier le produit du déplacement par l’ancien écart. Vérifier ce que devient la racine choisie lorsque cet écart est nul.

#### Solution

Posons $v=\alpha-s'_{pp}=s'_{qq}-\beta=-t_0\gamma$. L’équation de 8(a) donne $\delta v=\gamma^2(1-t_0^2)$. Si $\delta\ne0$, alors $|t_0|<1$, et **$v$ est de même signe strict que $\delta$**.

Si $\alpha=\beta$, on a $t_0=1$, donc $v=-\gamma\ne0$ et $\delta=0$. L’assertion de même signe, au sens strict ou au sens de l’égalité des signes, échoue dans ce cas prévu par l’énoncé. La relation **$\delta v\ge0$** est toujours vraie. Lorsque les deux termes diagonaux sont initialement égaux, les nouveaux termes $\alpha-v$ et $\alpha+v$ encadrent leur valeur commune.

> [!PIEGE]
> Pour la matrice de taille deux dont la diagonale est nulle et les deux autres coefficients valent 1, l’ancien écart vaut zéro. La petite racine vaut 1 et les nouvelles valeurs diagonales sont 1 et −1. Il faut conserver cette possibilité dans les questions suivantes.

### Question 12(b)

> [!INDICATION]
> Ordonner les deux anciennes valeurs diagonales et les deux nouvelles. Vérifier que les sommes des extrémités coïncident.

#### Solution

Si $\alpha\le\beta$, $\delta v\ge0$ et, pour $\alpha<\beta$, on a $\alpha-v\le\alpha\le\beta\le\beta+v$. Pour $\beta<\alpha$, on obtient l’ordre inverse en échangeant les labels. Si $\alpha=\beta$, l’encadrement a été établi en 12(a). Dans chaque cas, les deux nouvelles valeurs sont les extrémités d’un intervalle qui contient les deux anciennes, et les sommes des deux paires sont égales par 6. La question 5 appliquée à $x=s_{ii}$ donne **l’inégalité demandée**.

### Question 13

> [!INDICATION]
> Distinguer dans la somme double les paires contenant un seul indice modifié et les deux paires contenant les deux indices.

#### Solution

Les paires d’indices extérieurs à $\{p,q\}$, ainsi que les termes $i=j$, ne changent pas. Pour chaque indice extérieur $k$, la variation des termes de paires $(k,p),(k,q),(p,k),(q,k)$ est positive ou nulle par 12(b) et par symétrie. Les deux paires $(p,q),(q,p)$ contribuent ensemble pour $2(|\delta+2v|-|\delta|)$. Comme $\delta v\ge0$, cela vaut $4|v|$, y compris pour $\delta=0$. Or seuls les deux termes diagonaux d’indices $p,q$ se déplacent, de $-v$ et $v$. Ainsi

$$\boxed{R'-R\ge4|v|=2\sum_i|s'_{ii}-s_{ii}|.}$$

## 3. Algorithme de Jacobi incomplet

Même sans choisir le pivot le plus grand, les mouvements des coefficients diagonaux sont sommables. Le contrôle utilise une somme de distances qui augmente à chaque étape.

### Question 14

> [!INDICATION]
> Télescoper les variations successives. Chercher une borne uniforme des termes diagonaux dans la norme totale de la matrice.

#### Solution

La question 13 à l’étape $m$ donne $2\varepsilon_m\le R_{m+1}-R_m$. La norme $\|\Sigma^{(m)}\|$ reste égale à $\|\Sigma\|$ par 4, et majore le module de chaque coefficient. Ainsi $0\le R_m\le 2n^2\|\Sigma\|$. En sommant, $2\sum_{m=0}^{N}\varepsilon_m\le R_{N+1}-R_0$. Les sommes partielles sont croissantes et majorées, donc **la série converge**. Si un pivot nul est présenté, on peut omettre l’étape, ou prendre la rotation identité. Une matrice déjà diagonale peut être prolongée par une suite constante.

### Question 15

> [!INDICATION]
> Comparer le changement d’une coordonnée au changement total et appliquer le critère de Cauchy.

#### Solution

Pour chaque $i$ et $k>m$, $|\sigma_{ii}^{(k)}-\sigma_{ii}^{(m)}|\le\sum_{\ell=m}^{k-1}\varepsilon_\ell$. Le reste de la série de 14 tend vers zéro avec $m$. Chaque suite diagonale est donc de Cauchy dans $\mathbb R$ et converge. Comme il y a un nombre fini de termes diagonaux, **$D^{(m)}$ converge vers la matrice diagonale $D$ de leurs limites**.

## 4. Convergence et polynôme caractéristique

La similitude conserve le polynôme caractéristique. Les coefficients de ce polynôme possèdent également une propriété de continuité qui permet de le lire sur une limite diagonale.

### Question 16

> [!INDICATION]
> Composer les changements de base successifs.

#### Solution

La matrice $A^{(0)}$ est semblable à elle-même. Si $A^{(m)}=P_m^{-1}A^{(0)}P_m$ et $A^{(m+1)}=Q_m^{-1}A^{(m)}Q_m$, alors $A^{(m+1)}=(P_mQ_m)^{-1}A^{(0)}(P_mQ_m)$. Les produits sont inversibles. La récurrence établit **la similitude pour tout $m$**.

### Question 17

> [!INDICATION]
> Dans la formule du déterminant, identifier la dépendance de chaque coefficient polynomial envers les entrées de la matrice.

#### Solution

La formule du déterminant de $XI_n-A^{(m)}$ est une somme finie de produits d’entrées. Le coefficient de chaque puissance de $X$ est donc un polynôme des entrées de $A^{(m)}$ et dépend continûment de celles-ci. Par convergence des entrées, il tend vers le coefficient correspondant de $\det(XI_n-D)$. Or la similitude donne $P_m=P_0$ pour tout $m$ par invariance du déterminant. Ainsi **$\det(XI_n-D)=P_0$**.

### Question 18

> [!INDICATION]
> Factoriser le déterminant de la matrice diagonale en conservant les répétitions.

#### Solution

On a $P_0(X)=\prod_{i=1}^{n}(X-d_{ii})$. **Les valeurs diagonales de $D$ sont exactement les valeurs propres de $A^{(0)}$, chacune répétée selon sa multiplicité algébrique.** Cette seule hypothèse de similitude et de convergence ne fixe pas, en général, la multiplicité géométrique de $A^{(0)}$.

## 5. Algorithme de Jacobi, version optimale

Le choix du plus grand pivot assure la disparition de la partie hors diagonale. La somme des déplacements restants donne ensuite une borne sur l’erreur.

### Question 19

> [!INDICATION]
> Appliquer la contraction à chaque étape et reprendre le résultat de convergence de la diagonale.

#### Solution

Par 10(a) appliquée au pivot maximal, $\|E^{(m)}\|\le\rho^m\|E^{(0)}\|$. Comme $\rho<1$, la partie hors diagonale tend vers zéro. Avec $D^{(m)}\to D$ par 15, **$\Sigma^{(m)}=D^{(m)}+E^{(m)}\to D$**. Pour $n=2$, la première étape suffit.

### Question 20

> [!INDICATION]
> Vérifier les deux hypothèses requises à la question 18.

#### Solution

Par 3, chaque rotation conjugue $\Sigma^{(m)}$ en une matrice semblable. Par 19, la limite est diagonale. D’après 18, **ses termes diagonaux sont les valeurs propres de $\Sigma$ comptées avec leurs multiplicités**. Ici $\Sigma$ est réelle symétrique, donc ses multiplicités algébriques et géométriques coïncident.

### Question 21

> [!INDICATION]
> Télescoper le déplacement diagonal restant à partir de l’étape courante. Borner chaque déplacement par la norme hors diagonale à cette même étape.

#### Solution

Pour $k>m$, les questions 10(b) et 19 donnent

$$\|D^{(k)}-D^{(m)}\|\le\sum_{j=m}^{k-1}\|D^{(j+1)}-D^{(j)}\|\le\sum_{j=m}^{k-1}\rho^j\|E^{(0)}\|.$$

En faisant tendre $k$ vers l’infini, on trouve $\boxed{\|D-D^{(m)}\|\le\rho^m\|E^{(0)}\|/(1-\rho)}$. Pour $\rho=0$, le terme initial de la somme géométrique vaut 1 lorsque $j=0$.

### Question 22

> [!INDICATION]
> La borne sur la norme contrôle-t-elle chaque coefficient diagonal ? Que devient le facteur de contraction lorsque la dimension augmente ?

#### Solution

Pour chaque $i$, l’erreur $|d_{ii}-d_{ii}^{(m)}|$ est majorée par $\rho^m\|E^{(0)}\|/(1-\rho)$. **La convergence est au moins géométrique au sens de cette borne**, pour une dimension fixée. Pour $n>2$, obtenir une tolérance $\eta$ est assuré dès que $\rho^m\|E^{(0)}\|\le(1-\rho)\eta$. La borne devient moins favorable quand $n$ augmente et ne mesure pas nécessairement la vitesse observée. Le texte du sujet mentionne une convergence plus rapide dans le cas de valeurs propres simples. Les estimations précédentes établissent la borne géométrique.

## Bilan

Pour vérifier le calcul d’une rotation, contrôler la trace du bloc, puis la norme totale. La perte du carré de la norme hors diagonale se retrouve intégralement dans la diagonale. Pour prouver une convergence matricielle, distinguer la partie que contracte directement l’algorithme de celle dont les déplacements sont sommables. Enfin, la continuité du polynôme caractéristique identifie les valeurs propres limites sans supposer la convergence d’une base de vecteurs propres.
