# Mines-Ponts PSI — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/00bef6ead2daecbcb5d7da380e7722f4277df189#diff-ff8bf3e6ef90e54745dd8d6f62b962606349f0ba9fa64e2458c515a179ebd54e) |

## Présentation du sujet

Comment lire sur une matrice réelle le comportement en temps long de toutes les solutions de $X'=MX$ ? L'épreuve, d'une durée de 3 heures sans calculatrice, traite cette question pour les matrices **semi-simples**, c'est-à-dire diagonalisables sur $\mathbb C$. Les valeurs propres peuvent ne pas être réelles alors que l'on cherche à contrôler la norme de vecteurs réels : le passage d'une base complexe à une base réelle est donc une étape essentielle.

- **Partie I, Q1 à Q6.** Construire des bases réelles dans lesquelles apparaissent des blocs de taille un ou deux. La difficulté de Q6 est de conserver une base lorsque les valeurs propres sont multiples.
- **Partie II, Q7 à Q10.** Caractériser la diagonalisabilité par l'existence de supplémentaires stables. Les deux outils sont une dimension maximale et un raisonnement par l'absurde.
- **Partie III, Q11 à Q16.** Relier les parties réelles des racines aux signes des coefficients. Le second polynôme du sujet permet d'appliquer un argument de signe sur l'axe réel à des racines qui ne sont pas réelles.
- **Partie IV, Q17 à Q21.** Résoudre un système plan puis comparer une convergence qualitative et une estimation exponentielle valable pour toutes les conditions initiales.

Les trois premières parties sont indépendantes. Q1, Q7–Q8, Q11–Q13 et Q17 offrent des points d'entrée courts. Une répartition possible est de garder 5 minutes pour la lecture, puis 45, 30, 35 et 55 minutes pour les quatre parties, avec 10 minutes pour relire. Il est notamment utile de conserver la matrice de passage de Q2 pour Q18 et de revenir à Q6, plutôt que de reprendre une diagonalisation, en Q21.

## Partie I — Matrices semi-simples

On utilise $\chi_M(X)=\det(XI_n-M)$. Une base de vecteurs propres sur $\mathbb C$ suffit pour la semi-simplicité ; pour obtenir la forme presque diagonale demandée, il faudra en revanche construire une matrice de passage **réelle**. On note $M(a,b)$ le bloc dont les lignes sont $(a,b)$ et $(-b,a)$.

### Q1
> [!INDICATION]
> Calculer le polynôme caractéristique. À quelle matrice diagonale $A$ pourrait-elle être semblable ?

#### Solution

Le calcul donne
$$\begin{aligned}
\chi_A(X)&=(X-1)(X-3)+1\\
&=(X-2)^2.
\end{aligned}$$
La seule diagonale possible serait $2I_2$. Or une matrice scalaire reste inchangée par conjugaison, et $A$ n'est pas égale à $2I_2$. **$A$ n'est donc pas semi-simple.**

> [!PIEGE]
> Une racine double ne suffit pas à exclure la diagonalisabilité. Ici, c'est l'association « une seule valeur propre » et « matrice non scalaire » qui l'exclut.

### Q2
> [!INDICATION]
> Utiliser la trace et le déterminant pour trouver le spectre. Distinguer la question de la diagonalisation complexe de celle du changement de base réel.

> [!INDICATION]
> Dans le calcul d'un vecteur propre, choisir une première coordonnée réelle qui évite les fractions. Séparer ensuite les parties réelle et imaginaire de l'équation propre.

#### Solution

La trace de $B$ vaut $4$ et son déterminant vaut $13$. On obtient
$$\begin{aligned}
\chi_B(X)&=X^2-4X+13\\
&=(X-2)^2+9.
\end{aligned}$$
Il y a deux racines distinctes, $2+3i$ et $2-3i$, en dimension deux. **$B$ est diagonalisable sur $\mathbb C$.**

Pour la première racine, la première ligne de l'équation propre est $(1-3i)v_1+2v_2=0$. On peut choisir $V=(2,-1+3i)^{\mathsf T}$, qui vérifie aussi la seconde ligne. Écrivons $V=U+iW$ ; ses deux composantes réelles vectorielles sont $U=(2,-1)^{\mathsf T}$ et $W=(0,3)^{\mathsf T}$. L'équation propre donne
$$\begin{aligned}
BU&=2U-3W,\\
BW&=3U+2W.
\end{aligned}$$
Formons la matrice de ces colonnes :
$$Q=\begin{pmatrix}2&0\\-1&3\end{pmatrix}.$$
Son déterminant, égal à $6$, garantit que $(U,W)$ est une base réelle. Les coordonnées de $BU$ constituent la première colonne de la matrice dans cette base, celles de $BW$ la seconde. Ainsi
$$Q^{-1}BQ=\begin{pmatrix}2&3\\-3&2\end{pmatrix}.$$
On a bien $B=QM(a,b)Q^{-1}$ avec **$(a,b)=(2,3)$**. Choisir le vecteur conjugué changerait le signe de $W$ et donnerait l'autre choix de signe pour $b$.

### Q3
> [!INDICATION]
> Partir d'un vecteur propre complexe. Pour justifier que ses parties réelle et imaginaire sont indépendantes, les comparer au couple formé du vecteur propre et de son conjugué.

#### Solution

Comme $b\ne0$, les valeurs propres $\mu$ et $\overline\mu$ sont distinctes : cela donne immédiatement la semi-simplicité. Il reste à prouver la similitude réelle, cette fois sans disposer d'un déterminant numérique comme en Q2.

Prenons un vecteur propre $V=U+iW$ pour $\mu=a+ib$. La réalité des coefficients de $M$ permet de conjuguer l'équation propre : $\overline V$ est propre pour $\overline\mu$. Les deux vecteurs $V,\overline V$ forment donc une base complexe. Or
$$\begin{aligned}
V&=U+iW,\\
\overline V&=U-iW.
\end{aligned}$$
Ainsi $U,W$ engendrent $\mathbb C^2$ sur $\mathbb C$. Ils sont en particulier indépendants sur $\mathbb R$. Ce sont bien deux vecteurs d'une base de $\mathbb R^2$.

Dans le produit $(a+ib)(U+iW)$, la partie réelle est $aU-bW$ et la partie imaginaire est $bU+aW$. Ce sont respectivement $MU$ et $MW$. Pour la matrice de passage $R$ de colonnes $U,W$, on obtient donc
$$R^{-1}MR=\begin{pmatrix}a&b\\-b&a\end{pmatrix}.$$

> [!METHODE]
> Un vecteur propre pour une valeur propre non réelle fournit un **plan réel stable** : écrire les images de ses parties réelle et imaginaire donne à la fois la stabilité du plan et la matrice de la restriction.

### Q4
> [!INDICATION]
> Classer les possibilités pour un polynôme réel de degré deux. Lorsque les deux racines sont réelles, distinguer le cas d'une racine double.

#### Solution

**Suffisance.** Une base propre réelle est encore une base propre une fois les scalaires étendus à $\mathbb C$. L'autre condition, celle d'une paire de racines non réelles, suffit par Q3.

**Nécessité.** Supposons $M$ semi-simple. Si elle a une valeur propre non réelle, la conjugaison fournit l'autre racine de son polynôme caractéristique : c'est ii). À défaut, toutes ses valeurs propres sont réelles. Pour deux racines réelles distinctes, chacune donne un noyau non nul sur $\mathbb R$ ; les vecteurs propres obtenus sont indépendants, ce qui donne i). Pour une racine double $\rho$, la diagonalisation complexe ne peut donner que $\rho I_2$. La matrice $M$ elle-même est donc scalaire et vérifie encore i).

Ainsi **les deux possibilités du sujet décrivent exactement les matrices semi-simples de taille deux**.

### Q5
> [!INDICATION]
> Raisonner dans les espaces de coordonnées correspondant aux blocs. Comment assembler des bases obtenues sur ces espaces ?

#### Solution

Soit $T$ presque diagonale. Les axes de son bloc diagonal réel fournissent déjà des vecteurs propres. Sur chacun des plans restants, le bloc $M(a_j,b_j)$ a pour polynôme caractéristique
$$\chi_{M(a_j,b_j)}(X)=(X-a_j)^2+b_j^2.$$
Ses racines $a_j\pm ib_j$ sont distinctes puisque $b_j\ne0$. Par multiplication directe, $(1,\pm i)^{\mathsf T}$ est un vecteur propre pour $a_j\pm ib_j$, avec le même choix de signe. Ces vecteurs forment une base propre complexe du bloc.

On prolonge par zéro les vecteurs de chaque base sur les autres blocs. Les espaces de coordonnées étant en somme directe, la réunion est une base propre de $\mathbb C^n$, même si deux blocs ont des valeurs propres en commun.

La similitude entre $N$ et $T$ transporte cette base propre à $N$. **$N$ est semi-simple.**

### Q6
> [!INDICATION]
> Commencer par la factorisation, sans supposer la matrice semi-simple. Que devient la multiplicité d'une racine quand on conjugue la factorisation ?

> [!INDICATION]
> Sous l'hypothèse de semi-simplicité, distinguer la construction d'une base pour une valeur propre réelle et la construction pour une paire non réelle. Dans cette paire, choisir la base d'un seul des deux espaces propres.

> [!INDICATION]
> Pour vérifier la liberté de toute la famille finale, revenir à la base propre complexe dont elle est issue, plutôt que de tester les plans deux à deux.

#### Solution

Comme $\chi_N$ est unitaire à coefficients réels, sa factorisation sur $\mathbb C$ est inchangée lorsqu'on conjugue toutes les racines. Les $s$ racines réelles distinctes sont notées $\rho_1,\ldots,\rho_s$, de multiplicités $m_1,\ldots,m_s$.

Notons $h$ le nombre de paires distinctes de racines non réelles conjuguées. Dans chaque paire, choisissons $\mu_j=a_j+ib_j$ avec $b_j>0$. Sa multiplicité $d_j$ est aussi celle de $\overline{\mu_j}$. Alors
$$\chi_N(X)=\prod_{i=1}^{s}(X-\rho_i)^{m_i}
\prod_{j=1}^{h}\big[(X-\mu_j)^{d_j}(X-\overline{\mu_j})^{d_j}\big].$$
Un produit est vide s'il n'existe pas de racine du type correspondant. La somme des multiplicités vaut $n$.

Supposons maintenant $N$ semi-simple. La somme directe de ses espaces propres complexes est $\mathbb C^n$, et la dimension de chacun est la multiplicité de la valeur propre correspondante.

- **Pour $\rho_i$ réelle**, prenons une base réelle de son espace propre réel. Si $Z=U+iW$ est un vecteur propre complexe pour $\rho_i$, les deux vecteurs $U,W$ vérifient la même équation réelle. Notre famille engendre donc l'espace propre complexe. Elle y est aussi libre : dans une relation complexe entre ses vecteurs réels, la partie réelle et la partie imaginaire sont deux relations réelles. Elle fournit ainsi $m_i$ vecteurs de base.
- **Pour $\mu_j$ non réelle**, choisissons une base $(V_{j,1},\ldots,V_{j,d_j})$ de l'espace propre de $\mu_j$. La conjugaison envoie cette base sur une base de l'espace propre de $\overline{\mu_j}$, car elle échange les deux espaces et est sa propre inverse.

Nous avons pour l'instant une base propre complexe complète. Dans celle-ci, à chaque couple $V,\overline V$, substituons les vecteurs
$$\begin{aligned}
U&=\frac{V+\overline V}{2},\\
W&=\frac{V-\overline V}{2i}.
\end{aligned}$$
Ce remplacement conserve une base, car on retrouve $V=U+iW$ et $\overline V=U-iW$. Après tous les remplacements, les $n$ vecteurs sont réels et toujours indépendants sur $\mathbb C$. Ils forment donc une base de $\mathbb R^n$.

Les vecteurs propres réels donnent la diagonale $D$, dans laquelle $\rho_i$ apparaît $m_i$ fois. Chaque couple $(U,W)$ donne le bloc calculé en Q3, de sorte que $M(a_j,b_j)$ apparaît $d_j$ fois. **La matrice obtenue est presque diagonale et le changement de base est réel.**

> [!PIEGE]
> Une paire de racines distinctes $\mu_j,\overline{\mu_j}$ ne donne pas nécessairement un seul plan. Si leur multiplicité commune vaut $d_j$, il faut construire $d_j$ plans pour obtenir le bon nombre de vecteurs.

## Partie II — Une caractérisation des matrices diagonalisables de $M_n(\mathbb C)$

Pour qu'un sous-espace $G$ soit un supplémentaire de $F$, deux vérifications sont nécessaires : l'intersection doit être nulle et la somme doit remplir $E$. On construira d'abord un sous-espace stable satisfaisant la première exigence, puis on utilisera sa dimension pour établir la seconde.

### Q7
> [!INDICATION]
> Utiliser le fait que les $v_k$ engendrent tout $E$, puis examiner les multiples non nuls d'un vecteur hors de $F$.

#### Solution

Si $F$ contenait tous les $v_k$, il contiendrait leurs combinaisons linéaires, donc tout $E$. Comme $F$ est propre, il existe $k$ tel que $v_k\notin F$.

Si $c v_k\in F$ avec $c\ne0$, on peut diviser par $c$. On obtiendrait alors $v_k\in F$. Ainsi
$$F\cap\mathbb C v_k=\{0\}.$$
**La somme est directe**, sans que l'on prétende encore qu'elle vaut $E$.

### Q8
> [!INDICATION]
> Avant de chercher un maximum, vérifier que $L$ n'est pas vide. La droite de Q7 possède-t-elle l'autre propriété exigée des éléments de $\mathcal A$ ?

#### Solution

Comme $v_k$ est propre, l'image de tout multiple de $v_k$ est un multiple de $v_k$. La droite obtenue en Q7 est donc stable et disjointe de $F$ en dehors de zéro. Elle appartient à $\mathcal A$, si bien que $1\in L$.

D'autre part, pour $H\in\mathcal A$, la somme directe $F\oplus H$ est incluse dans $E$. En prenant les dimensions, on obtient
$$\dim H\le n-\dim F.$$
Ainsi $L$ est un ensemble non vide d'entiers compris entre $1$ et $n-\dim F$. **Il admet un maximum $r$.** Comme $r$ appartient à $L$, il existe effectivement un sous-espace admissible de dimension $r$.

### Q9
> [!INDICATION]
> Prendre un espace admissible de dimension maximale. Si sa somme avec $F$ n'est pas tout $E$, chercher une droite propre qui permette de l'agrandir.

> [!INDICATION]
> Après l'agrandissement, revérifier l'intersection avec $F$ en isolant le coefficient du vecteur qu'on vient d'ajouter.

#### Solution

Soit $H\in\mathcal A$ de dimension $r$. S'il manque des vecteurs à $F+H$, il manque en particulier au moins un vecteur $v_k$ de la base propre. Posons
$$H'=H+\mathbb C v_k.$$
La somme est directe puisque $v_k\notin H$. Ses deux termes sont stables par $u$, donc $H'$ l'est également.

Il reste l'intersection. Pour $f\in F\cap H'$, écrivons $f=h+c v_k$. Si $c\ne0$, alors $v_k=(f-h)/c$ appartient à $F+H$, ce qui contredit le choix du vecteur. Ainsi $c=0$. On en déduit que $f\in F\cap H$, donc $f=0$.

Nous avons construit un élément de $\mathcal A$ de dimension $r+1$, ce qui contredit Q8. Donc $F+H=E$. **Le supplémentaire stable cherché est $G=H$.**

> [!PIEGE]
> Choisir $v_k$ seulement hors de $H$ ne suffit pas : la dimension augmenterait, mais l'intersection avec $F$ pourrait devenir non nulle. C'est bien hors de $F+H$ qu'il faut le choisir. Aucune stabilité de $F$ n'est requise.

### Q10
> [!INDICATION]
> Traduire la non-diagonalisabilité par un défaut de dimension de la somme des espaces propres.

> [!INDICATION]
> Enfermer cette somme dans un hyperplan. Examiner ce que la stabilité du supplémentaire d'un hyperplan impose à un vecteur qui l'engendre.

#### Solution

Notons $S$ la somme des espaces propres. Si $u$ n'est pas diagonalisable, les vecteurs propres n'engendrent pas $E$, donc $\dim S\le n-1$. Par le théorème de la base incomplète, on peut compléter une base de $S$ en une famille libre de $n-1$ vecteurs. Son espace engendré $H$ est un hyperplan contenant $S$.

L'hypothèse fournit un supplémentaire stable de $H$. Il est de dimension un : écrivons-le $\mathbb C v$, avec $v\ne0$. Sa stabilité donne $u(v)=\lambda v$ pour un certain scalaire $\lambda$. Ce générateur est donc propre et appartient à $S$. On aurait ainsi $v\in H$, alors que $\mathbb C v$ est un supplémentaire de $H$. La contradiction prouve la diagonalisabilité.

Inversement, Q9 s'applique à tout sous-espace $F$ strictement compris entre le sous-espace nul et $E$. Pour $F=\{0\}$, on prend $G=E$. Pour $F=E$, on prend $G=\{0\}$. En identifiant une matrice à son endomorphisme de $\mathbb C^n$, on obtient la caractérisation suivante.

**La diagonalisabilité sur $\mathbb C$ équivaut à l'existence, pour tout sous-espace, d'un supplémentaire stable.**

> [!METHODE]
> Pour la réciproque, seuls les hyperplans ont servi. Leur intérêt est que la stabilité d'un supplémentaire, notion a priori géométrique, devient en dimension un une équation de vecteur propre.

## Partie III — Polynômes de Hurwitz

Être de Hurwitz est une condition sur **toutes les racines complexes** : leur partie réelle doit être strictement négative. Avoir des coefficients strictement positifs impose un signe à la valeur du polynôme sur la demi-droite réelle positive. L'enjeu est de passer de l'une de ces informations à l'autre sans confondre l'axe réel et le plan complexe.

### Q11
> [!INDICATION]
> Sur quelle demi-droite peut-on déterminer le signe de la somme sans aucune compensation entre ses termes ?

#### Solution

Soit $P(X)=\sum_{k=0}^d a_kX^k$ avec tous les $a_k>0$. Pour $x\ge0$, les termes de degré positif sont positifs ou nuls, tandis que $a_0$ reste strictement positif. On obtient
$$P(x)\ge a_0>0.$$
Aucun $x$ de cette demi-droite n'est racine. **Une racine réelle $\alpha$ vérifie donc $\alpha<0$.**

### Q12
> [!INDICATION]
> Écrire la relation de divisibilité et l'évaluer en une racine du diviseur.

#### Solution

Soit $R$ un diviseur dans $\mathbb R[X]$ du polynôme de Hurwitz $S$. Écrivons $S=RH$. Si $R(z)=0$, alors $S(z)=0$, d'où $\Re z<0$. L'ensemble des racines du diviseur est inclus dans celui du polynôme initial : **$R$ est de Hurwitz**. Pour un diviseur constant non nul, la condition sur les racines est satisfaite puisqu'il n'en a aucune.

### Q13
> [!INDICATION]
> Utiliser la liste des irréductibles réels. Pour un facteur quadratique, exprimer les coefficients à partir d'une racine et de sa conjuguée.

#### Solution

Soit $c>0$ le coefficient dominant. Dans le cas d'un facteur linéaire, on a $P(X)=c(X-\rho)$ avec une racine réelle $\rho<0$. Les deux coefficients sont $c$ et $-c\rho$, strictement positifs.

Le seul autre cas est un facteur de degré deux de discriminant strictement négatif. Écrivons ses racines $a+ib$ et $a-ib$. L'hypothèse de Hurwitz donne $a<0$, tandis que $b\ne0$ vient de l'irréductibilité. Ainsi
$$\begin{aligned}
P(X)&=c(X-a-ib)(X-a+ib)\\
&=c\bigl(X^2-2aX+a^2+b^2\bigr).
\end{aligned}$$
Le coefficient de $X$ est positif grâce au signe de $a$ ; le terme constant est positif car $a^2+b^2$ ne s'annule pas. **Tous les coefficients sont donc strictement positifs.**

### Q14
> [!INDICATION]
> Lister les racines de $Q$ à partir des couples d'indices, sans développer le produit.

> [!INDICATION]
> Distinguer deux racines réelles et une paire de racines conjuguées pour $P$. Dans chaque cas, repérer à quelles racines de $Q$ on peut appliquer Q11.

#### Solution

Les couples $(1,2)$ et $(2,1)$ fournissent le même facteur, tandis que les couples diagonaux comptent eux aussi. On a
$$Q(X)=(X-2z_1)(X-z_1-z_2)^2(X-2z_2).$$

- Si les deux racines de $P$ sont réelles, leurs doubles $2z_1$ et $2z_2$ sont des racines réelles du polynôme auxiliaire. Par Q11 appliquée à $Q$, elles sont strictement négatives. Les deux racines de $P$ le sont donc aussi, y compris dans le cas d'une racine double.
- Si une racine n'est pas réelle, l'autre est sa conjuguée, puisque $P$ est réel de degré deux. La racine $z_1+z_2$ de $Q$ est alors réelle et vaut $2\Re z_1$. Elle est strictement négative par Q11, et les deux racines de $P$ ont la même partie réelle.

**Oui, la positivité stricte des coefficients de $Q$ suffit ici à prouver que $P$ est de Hurwitz.**

### Q15
> [!INDICATION]
> Fixer un degré $k$ du produit. En plus du signe des produits qui contribuent à ce degré, vérifier qu'il en existe au moins un.

#### Solution

Notons $p=\deg A$ et $q=\deg B$. Leurs coefficients sont notés $a_i$ et $b_j$. Une contribution au coefficient de $X^k$ s'obtient en multipliant un terme $a_iX^i$ par un terme de $B$. Ce dernier doit être de degré $k-i$. Cela exige à la fois $0\le i\le p$ et $0\le k-i\le q$, d'où la formule
$$[X^k](AB)=\sum_{i=\max(0,k-q)}^{\min(p,k)}a_i b_{k-i},$$
où $[X^k]$ désigne l'extraction du coefficient de degré $k$.

Pour $0\le k\le p$, on peut prendre $i=k$ et utiliser le terme constant de $B$. Pour $p<k\le p+q$, on peut prendre $i=p$ puisque $k-p\le q$. La somme contient donc toujours au moins un terme et tous ses termes sont strictement positifs. **Il ne manque aucun degré entre $0$ et $\deg(AB)$, et tous les coefficients y sont strictement positifs.**

### Q16
> [!INDICATION]
> Dans le sens direct, comparer les parties réelles des racines des deux polynômes, puis exploiter leur normalisation et leur factorisation sur $\mathbb R$.

> [!INDICATION]
> Pour le sens réciproque, fixer une seule racine de $P$. Chercher dans la liste qui définit $Q$ une somme réelle qui renseigne sur cette racine.

#### Solution

**Du demi-plan aux coefficients.** Si $P$ est de Hurwitz, chaque racine $z_k$ a une partie réelle strictement négative. Il en est de même de $z_k+z_l$, puisque les parties réelles s'ajoutent. Ainsi $Q$ est aussi de Hurwitz.

Or $P$ et $Q$ sont réels par hypothèse et unitaires par leur définition. On peut donc factoriser chacun d'eux en produit d'irréductibles réels unitaires, sans facteur scalaire négatif devant le produit. Chaque irréductible est un diviseur, donc de Hurwitz par Q12. Q13 donne la positivité stricte de ses coefficients. En multipliant les facteurs un à un et en appliquant Q15 à chaque étape, on obtient la positivité stricte de tous les coefficients de $P$ et de $Q$.

**Des coefficients au demi-plan.** Supposons maintenant cette positivité acquise. Comme $P$ est réel, le conjugué $\overline{z_k}$ de chaque racine est encore une racine. Choisissons un indice $l$ correspondant, éventuellement $l=k$ pour une racine réelle. La liste des racines de $Q$ contient donc le nombre réel
$$z_k+\overline{z_k}=2\Re z_k.$$
Par Q11 appliquée à $Q$, ce nombre est strictement négatif. Ceci vaut pour tout $k$, donc **$P$ est de Hurwitz**. Dans ce dernier sens, seule la positivité des coefficients de $Q$ a été nécessaire.

> [!PIEGE]
> La positivité des coefficients de $P$ seul ne contrôle pas ses racines non réelles. Par exemple, $(X+1)(X^2+1)$ a tous ses coefficients égaux à $1$, mais possède deux racines de partie réelle nulle. Le rôle de $Q$ est de rendre détectables les parties réelles sur l'axe réel.

## Partie IV — Système différentiel de matrice associée semi-simple

La similitude transforme le système en équations sur des droites et des plans indépendants. Il faut distinguer deux opérations : transporter une **limite**, ce que permet tout changement de base constant, et transporter une **inégalité de normes**, ce qui peut changer la constante de l'estimation.

### Q17
> [!INDICATION]
> Fixer le sens de la similitude, puis écrire les nouvelles coordonnées d'une solution. Quelle matrice peut-on sortir de la dérivée ?

#### Solution

Prenons la convention $M=RTR^{-1}$. Si $X'=MX$, posons $Y=R^{-1}X$. La multiplication par $R^{-1}$ est une application linéaire fixe et commute avec la dérivation. On obtient
$$\begin{aligned}
Y'&=R^{-1}X'\\
&=R^{-1}MRY\\
&=TY.
\end{aligned}$$
L'égalité $X=RY$ donne alors exactement les combinaisons demandées :
$$x_i(t)=\sum_{j=1}^n r_{ij}y_j(t).$$
Réciproquement, si $Y'=TY$, la dérivée de $RY$ vaut $RTY=MRY$. On dispose ainsi d'une **bijection entre les ensembles de solutions**, avec correspondance des conditions initiales par la même matrice.

### Q18
> [!INDICATION]
> Calculer $x'+iy'$ et factoriser par $x+iy$. Le signe du coefficient de $x$ dans l'équation de $y'$ permet de contrôler le signe de la partie imaginaire du facteur.

> [!INDICATION]
> Pour $B$, utiliser la base de Q2. Il faut changer les coordonnées de la condition initiale aussi bien que celles du vecteur au temps $t$.

#### Solution

Les deux équations réelles du bloc sont
$$\begin{aligned}
x'&=ax+by,\\
y'&=-bx+ay.
\end{aligned}$$
Leur combinaison complexe donne
$$\begin{aligned}
z'&=ax+by+i(-bx+ay)\\
&=(a-ib)(x+iy).
\end{aligned}$$
Réciproquement, cette dernière égalité implique les deux équations réelles en identifiant ses parties réelle et imaginaire. Il s'agit donc bien de l'équivalence avec **$z'=(a-ib)z$**.

La fonction $t\mapsto e^{-(a-ib)t}z(t)$ est constante. En écrivant $z(0)=u+iv$ et en séparant les parties de $(u+iv)e^{at}e^{-ibt}$, on obtient toutes les solutions :
$$\begin{aligned}
x(t)&=e^{at}\bigl(u\cos(bt)+v\sin(bt)\bigr),\\
y(t)&=e^{at}\bigl(-u\sin(bt)+v\cos(bt)\bigr).
\end{aligned}$$
Le signe moins est dans l'angle de la rotation ; il n'affecte pas le facteur de norme $e^{at}$.

**Application à $B$.** Posons
$$J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.$$
Le bloc de Q2 est $2I_2+3J$. Dans les coordonnées $Y=Q^{-1}X$, la formule que l'on vient d'obtenir s'écrit
$$Y(t)=e^{2t}\bigl(\cos(3t)I_2+\sin(3t)J\bigr)Y(0).$$
Pour revenir à $X$, on multiplie à gauche par $Q$. La condition initiale dans la base du bloc est $Y(0)=Q^{-1}X(0)$. La relation de similitude en Q2 donne $QJQ^{-1}=(B-2I_2)/3$. Par conséquent,
$$X(t)=e^{2t}\left(\cos(3t)I_2+\frac{\sin(3t)}3(B-2I_2)\right)X(0).$$
Explicitement, notons $(x_0,y_0)$ la condition initiale, $c_t=\cos(3t)$ et $s_t=\sin(3t)$. Les coordonnées dans la base d'origine sont
$$\begin{aligned}
x(t)&=e^{2t}\left(x_0c_t+\frac{x_0+2y_0}{3}s_t\right),\\
y(t)&=e^{2t}\left(y_0c_t-\frac{5x_0+y_0}{3}s_t\right).
\end{aligned}$$
À $t=0$, on retrouve bien $(x_0,y_0)$. Les dérivées initiales sont $3x_0+2y_0$ et $-5x_0+y_0$.

### Q19
> [!INDICATION]
> Reprendre l'alternative de Q4. Pour le bloc non réel, examiner le module de la solution complexe plutôt que les limites des deux fonctions trigonométriques séparées.

#### Solution

En dimension finie, tendre vers le vecteur nul revient à avoir toutes ses coordonnées de limite nulle. De plus, la relation $X=RY$ montre que si $Y$ tend vers zéro, alors $X$ aussi. En appliquant $R^{-1}$, on obtient la réciproque. On peut donc étudier la limite dans la base la plus adaptée.

**Valeurs propres réelles.** La matrice semi-simple est alors diagonalisable sur $\mathbb R$ par Q4. Chaque coordonnée propre évolue selon $y_j(t)=y_j(0)e^{\lambda_j t}$. Si toutes les valeurs propres sont strictement négatives, toutes les coordonnées tendent vers zéro. À l'inverse, une seule valeur propre positive ou nulle empêche cette propriété : il suffit de choisir une condition initiale non nulle sur sa droite propre.

**Paire non réelle $a\pm ib$.** Dans la base de Q3, Q18 donne
$$|z(t)|=e^{at}|z(0)|.$$
Si $a<0$, le module tend vers zéro pour toute condition initiale. Si $a\ge0$, il ne tend pas vers zéro dès que $z(0)\ne0$. En particulier, une oscillation à amplitude constante ne convient pas.

Le critère commun est **$\Re\lambda<0$ pour toute valeur propre $\lambda$**. La partie imaginaire commande la rotation sur un plan, mais aucune borne ni condition de signe sur celle-ci n'est nécessaire.

### Q20
> [!INDICATION]
> Dériver le carré de la norme, puis chercher comment le facteur exponentiel proposé se combine avec l'inégalité (C).

#### Solution

L'hypothèse (C) fournit un même $\beta>0$ pour tous les vecteurs. Pour une solution $\Phi$ de $\Phi'=T\Phi$, la dérivation du produit scalaire donne
$$\frac{d}{dt}\|\Phi(t)\|^2=2\langle T\Phi(t),\Phi(t)\rangle.$$
L'inégalité (C) majore donc cette dérivée par $-2\beta\|\Phi(t)\|^2$. Posons $f(t)=e^{2\beta t}\|\Phi(t)\|^2$. En dérivant cette fois le produit, il vient
$$\begin{aligned}
f'(t)&=2e^{2\beta t}\bigl(\beta\|\Phi(t)\|^2+\langle T\Phi(t),\Phi(t)\rangle\bigr)\\
&\le0.
\end{aligned}$$
Pour $t\ge0$, la décroissance donne $f(t)\le f(0)$. On divise par l'exponentielle positive puis on prend la racine carrée :
$$\boxed{\|\Phi(t)\|\le e^{-\beta t}\|\Phi(0)\|.}$$
Les constantes **$k=1$ et $\alpha=\beta$** conviennent quelle que soit la solution.

> [!METHODE]
> Le carré de la norme se dérive même en un point où la solution est nulle. La multiplication par une exponentielle évite de diviser par la norme et transforme l'inégalité différentielle en simple monotonie.

### Q21
> [!INDICATION]
> Commencer par l'implication où l'on dispose déjà d'un majorant uniforme. Pour remonter d'une limite vers le spectre, tester ensuite des conditions initiales particulières plutôt qu'une solution générale.

> [!INDICATION]
> Dans la base presque diagonale, calculer la contribution de chaque bloc à $\langle TY,Y\rangle$. Comment choisir une seule constante pour tous les blocs ?

> [!INDICATION]
> Au retour dans la base d'origine, comparer les normes à l'aide de la matrice de passage dans les deux sens : l'un au temps $t$, l'autre au temps initial.

#### Solution

**1. De $A_3$ à $A_2$ : utiliser le majorant.** Fixons une solution $\Phi$. Le nombre $k\|\Phi(0)\|$ est constant, tandis que $e^{-\alpha t}$ tend vers zéro pour $\alpha>0$. L'estimation $A_3$ entraîne donc que $\Phi(t)$ tend vers zéro. On obtient $A_2$.

Pour les deux implications suivantes, la semi-simplicité et Q6 permettent d'écrire $M=RTR^{-1}$ avec $T$ presque diagonale.

**2. De $A_2$ à $A_1$ : isoler chaque bloc.** Prenons une solution $Y$ pour $T$. La solution $RY$ tend vers zéro par $A_2$. En appliquant $R^{-1}$, on obtient la convergence de $Y$ vers zéro.

Les équations des blocs de $T$ sont indépendantes. Sur une droite correspondant à une valeur propre réelle $\rho$, on peut choisir la solution $e^{\rho t}$ et prendre zéro sur tous les autres blocs. Sa convergence vers zéro impose $\rho<0$. Sur un plan de bloc $M(a_j,b_j)$, on choisit un vecteur initial non nul, encore avec zéro ailleurs. Sa norme est multipliée par $e^{a_jt}$, d'après Q18, donc $a_j<0$. Ces droites et ces plans épuisent le spectre. Ainsi **toutes les racines de $\chi_M$ ont une partie réelle strictement négative** : c'est $A_1$.

**3. De $A_1$ à $A_3$ : obtenir une estimation commune.** Si $\chi_M$ est de Hurwitz, le nombre
$$\beta=-\max_{\lambda\in\operatorname{Sp}_{\mathbb C}(M)}\Re\lambda$$
est strictement positif, puisque le spectre est fini et non vide. Sur un plan réel, pour $w=(u,v)$, le calcul utile est
$$\begin{aligned}
\langle M(a,b)w,w\rangle
&=(au+bv)u+(-bu+av)v\\
&=a(u^2+v^2).
\end{aligned}$$
Les termes en $b$ s'annulent. Ainsi la contribution de ce bloc est majorée par $-\beta\|w\|^2$. De même, sur une droite de valeur propre $\rho$, la contribution $\rho u^2$ est majorée par $-\beta u^2$. En sommant sur tous les blocs de coordonnées, on trouve précisément
$$\langle TY,Y\rangle\le-\beta\|Y\|^2.$$
Q20 s'applique à $T$.

Il reste à transporter l'estimation. Pour une matrice réelle fixe $R=(r_{ij})$, l'inégalité de Cauchy-Schwarz appliquée à chaque ligne donne
$$\|RY\|^2\le\left(\sum_{i,j}r_{ij}^2\right)\|Y\|^2.$$
Notons $c_R$ la racine carrée de la somme entre parenthèses, et définissons de même $c_{R^{-1}}$. Si $\Phi$ est une solution pour $M$, alors $Y=R^{-1}\Phi$ résout le système transformé. Pour $t\ge0$,
$$\begin{aligned}
\|\Phi(t)\|&\le c_R\|Y(t)\|\\
&\le c_R e^{-\beta t}\|Y(0)\|\\
&\le c_R c_{R^{-1}}e^{-\beta t}\|\Phi(0)\|.
\end{aligned}$$
Le produit $c_R c_{R^{-1}}$ est strictement positif et indépendant de $\Phi$. Il fournit $k$ dans $A_3$, avec $\alpha=\beta$. La boucle d'implications est complète :
$$\boxed{A_1\ \Longleftrightarrow\ A_2\ \Longleftrightarrow\ A_3.}$$

> [!PIEGE]
> C'est la matrice presque diagonale $T$ qui a été montrée conforme à (C) dans la norme euclidienne. Une similitude réelle n'est pas nécessairement orthogonale : on ne peut pas en déduire sans comparaison des normes que la constante $k=1$ convient pour $M$.

## Bilan

- **Réduction réelle.** Pour une valeur propre non réelle, passer du couple $V,\overline V$ au couple $\Re V,\Im V$. Le premier prouve l'indépendance, le second donne les colonnes réelles du bloc.
- **Supplémentaire stable.** Pour compléter un sous-espace, agrandir une somme directe à l'aide de droites propres. Pour prouver la réciproque, tester les hyperplans : le générateur de leur supplémentaire stable est nécessairement un vecteur propre.
- **Critère polynomial.** Soit $z$ une racine du polynôme réel $P$. Le point décisif du sens réciproque est que $2\Re z$ est une racine de $Q$.
- **Stabilité différentielle.** Tester une condition initiale sur un seul bloc donne une condition nécessaire. Pour obtenir une estimation suffisante uniforme, sommer les inégalités sur les blocs, puis contrôler le changement de base aux deux extrémités de l'évolution.

Pour reprendre le problème sans aide, deux exercices concentrent ses difficultés : reconstruire toute la base de Q6 en tenant compte des multiplicités, puis refaire Q21 en indiquant à chaque étape dans quelles coordonnées la norme est estimée.
