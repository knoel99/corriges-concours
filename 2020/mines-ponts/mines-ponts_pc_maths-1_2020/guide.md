# Mines-Ponts PC — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, pose une question de base commune. Un endomorphisme nilpotent se laisse représenter par une matrice triangulaire supérieure stricte. Mais si l’on a tout un espace $V$ de tels endomorphismes, la base choisie pour l’un peut ne pas convenir aux autres. Le théorème de Gerstenhaber demandé affirme qu’une **dimension maximale** de $V$ impose l’existence d’une base convenant à tous.

- **I, Q1 à Q4.** Les chaînes $x,u(x),\ldots$ relient le nilindice à la dimension. Q4 donne une information précise sur la dernière image non nulle quand la chaîne est longue.
- **II, Q5 à Q7.** Le produit scalaire permet de coder par un vecteur les endomorphismes d’image contenue dans une droite fixée. Leur trace sera l’outil de Q16.
- **III, Q8 à Q12.** Le paramètre réel $t$ introduit dans $u+tv$ fournit des identités valables sans commutation. On en tire un critère pour qu’un vecteur soit annulé par tout $V$.
- **IV, Q13 à Q23.** On descend en dimension en étudiant d’abord un vecteur $x$ arbitraire. Ce n’est qu’après avoir exploité l’égalité des dimensions que l’on choisit le bon $x$.

**Organisation possible.** Consacrer environ 35 minutes aux deux premières parties, 45 minutes aux deux lemmes, 1 h 30 à la récurrence et 10 minutes à la relecture. Les Q5 à Q7 ainsi que les deux applications du théorème du rang en Q13–Q14 sont abordables indépendamment des passages les plus difficiles. Pour la fin, conserver sur le brouillon les conclusions de Q4, Q12 et Q19 : elles portent sur trois espaces différents que Q21–Q23 vont relier.

## Partie I — Généralités sur les endomorphismes nilpotents

On travaille avec un seul endomorphisme à la fois. Son nilindice $\nu(u)$ est le plus petit $p$ tel que $u^p=0$. Comme $E$ est de dimension strictement positive, $u^0=\operatorname{id}_E$ est non nul.

### Q1
> [!INDICATION]
> Sur quel corps le polynôme caractéristique est-il automatiquement scindé ? Une fois la matrice triangulaire, examiner la diagonale de ses puissances.

#### Solution

Considérons $M$ comme une matrice complexe. Son polynôme caractéristique est scindé sur $\mathbb C$ ; le critère de trigonalisation donne une matrice inversible complexe $P$ telle que $T=P^{-1}MP$ soit triangulaire supérieure.

Prenons $r\ge 1$ tel que $M^r=0$. La matrice $T^r=P^{-1}M^rP$ est donc nulle. Dans le produit de matrices triangulaires supérieures, les coefficients diagonaux se multiplient indice par indice. Il en résulte $T_{ii}^r=0$ pour tout $i$, donc $T_{ii}=0$.

Pour chaque $k\ge 1$, les coefficients diagonaux de $T^k$ sont à leur tour nuls. La trace ne change pas lors du passage de $M^k$ à la matrice semblable $T^k$, d’où

$$\boxed{\operatorname{tr}(u^k)=0\qquad(k\ge 1).}$$

> [!PIEGE]
> Avoir une diagonale nulle dans une forme triangulaire n’implique pas que la matrice est nulle. La preuve utilise la trigonalisation, non la diagonalisation.

### Q2
> [!INDICATION]
> Dans la colonne $j$ d’une matrice triangulaire supérieure stricte, compter les coefficients libres. Pour le nilindice de l’exemple, suivre le dernier vecteur de la base.

#### Solution

L’application $v\mapsto\operatorname{Mat}_{\mathcal B}(v)$ est un isomorphisme vectoriel. Elle identifie exactement $N_{\mathcal B}$ à l’espace $T_n^{++}(\mathbb R)$. Il y a $j-1$ coefficients libres dans la colonne $j$, donc $N_{\mathcal B}$ est un sous-espace de dimension

$$\boxed{\dim N_{\mathcal B}=\frac{n(n-1)}2.}$$

Définissons $d$ par $d(e_1)=0$ et $d(e_j)=e_{j-1}$ pour $j\ge 2$. Sa matrice a des $1$ juste au-dessus de la diagonale et des zéros ailleurs. Chaque application de $d$ abaisse l’indice d’une unité jusqu’à annulation ; ainsi $d^n=0$. En revanche, après $n-1$ applications à $e_n$, il reste $e_1$. On a donc **$\nu(d)=n$**, y compris pour $n=1$ où l’on teste $d^0$.

> [!METHODE]
> Si $F_j$ est l’espace engendré par les $j$ premiers vecteurs de la base, avec $F_0=\{0\}$, la condition matricielle est exactement $v(F_j)\subset F_{j-1}$ pour chaque $j$. On voit ainsi pourquoi tous les éléments de $N_{\mathcal B}$ sont nilpotents.

### Q3
> [!INDICATION]
> Dans une relation sur une chaîne, chercher une puissance de $u$ qui élimine tous les termes à coefficient non nul sauf un.

> [!INDICATION]
> Pour comparer deux chaînes de longueurs différentes, numéroter les termes par le nombre d’applications de $u$ qu’il leur reste avant de s’annuler, plutôt que par leur indice depuis le début.

#### Solution

Supposons $\sum_{i=0}^{p-1}c_i u^i(x)=0$ avec au moins un coefficient non nul. Soit $r$ le plus petit indice correspondant. Appliquons $u^{p-1-r}$. Les termes d’indices supérieurs à $r$ ont maintenant un exposant au moins égal à $p$, tandis que le terme d’indice $r$ donne

$$c_r u^{p-1}(x)=0.$$

Les deux facteurs étant non nuls, c’est impossible. **La chaîne issue de $x$ est libre.**

Considérons maintenant les deux chaînes. Pour $1\le h\le p$, posons $X_h=u^{p-h}(x)$ ; pour $1\le h\le q$, posons $Y_h=u^{q-h}(y)$. Ainsi $X_1$ et $Y_1$ sont les deux vecteurs terminaux. Par construction, $u^{h-1}$ envoie $X_h$ sur $X_1$ et, lorsque $Y_h$ existe, $Y_h$ sur $Y_1$.

S’il y avait une relation non triviale, prenons le plus grand $h$ pour lequel un coefficient de $X_h$ ou de $Y_h$ est non nul. Appliquons $u^{h-1}$. Tous les termes d’indice moindre s’annulent. Il reste une relation entre $X_1$ et $Y_1$ avec au moins un coefficient non nul, en contradiction avec leur indépendance. **Les deux chaînes réunies sont libres.**

### Q4
> [!INDICATION]
> La minimalité du nilindice donne un vecteur auquel appliquer Q3. Pour étudier l’intersection de l’image et du noyau, partir du dernier terme de cette chaîne.

> [!INDICATION]
> Si l’intersection contenait un vecteur indépendant de ce dernier terme, en prendre un antécédent par $u$. Quelle serait la longueur de la chaîne supplémentaire ?

#### Solution

Puisque $p=\nu(u)$, la puissance $u^{p-1}$ n’est pas nulle. Choisissons $a$ tel que $w=u^{p-1}(a)\ne 0$. La chaîne issue de $a$ a $p$ vecteurs et Q3 montre qu’elle est libre. Par conséquent, **$p\le n$**.

Supposons maintenant $p\ge 2$ et $p\ge n-1$. L’image de $u^{p-1}$ est contenue dans celle de $u$ car $p-1\ge 1$, et dans son noyau car $u^p=0$. L’intersection $\operatorname{Im}u\cap\ker u$ contient donc $w$.

S’il existait dans cette intersection un vecteur $z$ hors de $\mathbb R w$, écrivons $z=u(b)$. On aurait $u(b)\ne 0$ et $u^2(b)=0$. La chaîne issue de $b$ aurait longueur $2$ et se terminerait par $z$, indépendant de $w$. Q3 construirait alors $p+2$ vecteurs libres dans $E$. Or $p\ge n-1$ laisse au plus une place en plus des $p$ vecteurs de la première chaîne. Contradiction.

L’intersection est donc la droite $\mathbb R w$. L’image de $u^{p-1}$ y est contenue et contient $w$, d’où

$$\boxed{\operatorname{Im}u^{p-1}=\operatorname{Im}u\cap\ker u.}$$

**Sa dimension vaut $1$.** Ce résultat porte sur l’intersection avec l’image, et non sur le noyau entier.

## Partie II — Endomorphismes de rang 1 d’un espace euclidien

On fixe maintenant un produit scalaire réel. Dans la notation du problème, $(a\otimes x)(z)=(a\mid z)x$ : le premier vecteur sert à former un scalaire, le second porte l’image.

### Q5
> [!INDICATION]
> Décrire une forme linéaire par ses valeurs sur une base. Pour étudier le noyau de $a\mapsto\varphi_a$, utiliser la positivité du produit scalaire.

#### Solution

Si $(e_1,\ldots,e_d)$ est une base de $E$, les $d$ réels $f(e_i)$ déterminent la forme linéaire $f$. Réciproquement, tout choix de ces réels définit une forme linéaire par prolongement à la base entière et à ses combinaisons linéaires. On a donc

$$\boxed{\dim\mathcal L(E,\mathbb R)=d=\dim E.}$$

Pour chaque $a$, l’application $\varphi_a:z\mapsto(a\mid z)$ est une forme linéaire. La linéarité du produit scalaire dans l’autre variable assure celle de $a\mapsto\varphi_a$. Si $\varphi_a$ est la forme nulle, on peut l’évaluer en $a$ : il vient $(a\mid a)=0$, donc $a=0$. L’application est injective entre espaces de même dimension finie, donc bijective. **Toute forme linéaire s’écrit d’une façon unique $z\mapsto(a\mid z)$.**

### Q6
> [!INDICATION]
> Pour un endomorphisme à valeurs dans $\mathbb R x$, isoler le coefficient de $x$ dans l’image d’un vecteur variable $z$. Quel objet Q5 permet-il de reconnaître ?

#### Solution

Fixons $x\ne 0$. Les applications d’image contenue dans $\mathbb R x$ forment un espace vectoriel $F_x$ puisque cette condition est stable par combinaison linéaire. L’application $\Phi_x:a\mapsto a\otimes x$ prend ses valeurs dans $F_x$. Elle est linéaire par bilinéarité du produit scalaire. Si $\Phi_x(a)=0$, alors $(a\mid z)x=0$ pour tout $z$ ; comme $x\ne 0$, la forme $\varphi_a$ est nulle. Q5 donne $a=0$.

Pour la surjectivité, prenons $w\in F_x$. Écrivons $w(z)=f(z)x$. Le coefficient est unique et on peut même l’extraire par la formule

$$f(z)=\frac{(x\mid w(z))}{\|x\|^2}.$$

Elle montre que $f$ est une forme linéaire. Q5 donne $a\in E$ tel que $f=\varphi_a$, ce qui signifie $w=a\otimes x$. On a établi **la bijection linéaire $\Phi_x:E\to F_x$**. L’endomorphisme nul est bien compris dans la description : il correspond à $a=0$.

### Q7
> [!INDICATION]
> La trace se calcule dans n’importe quelle base, pas nécessairement orthonormée. Choisir le premier vecteur selon l’image de l’application.

#### Solution

Complétons $x$ en une base de $E$. Pour tout vecteur de cette base, son image par $a\otimes x$ est un multiple du premier vecteur. Les lignes de la matrice autres que la première sont donc nulles. Pour calculer la trace, il ne reste qu’à lire le premier coefficient de la première colonne. Cette colonne représente l’image de $x$, qui vaut $(a\mid x)x$. On obtient

$$\boxed{\operatorname{tr}(a\otimes x)=(a\mid x).}$$

Pour la suite, remarquons que si le second vecteur est nul, la même formule donne correctement la trace de l’endomorphisme nul.

## Partie III — Deux lemmes

L’hypothèse décisive est que $V$ est à la fois vectoriel et formé d’endomorphismes nilpotents. Elle s’applique donc à $u+tv$ pour **tout** réel $t$. Le maximum $p$ des nilindices existe par Q4 et vérifie $p\ge 2$ puisque $V$ contient un élément non nul.

### Q8
> [!INDICATION]
> Distribuer les $k$ facteurs en gardant la trace des emplacements où l’on choisit $tv$. Pour l’unicité, repasser à des polynômes à coefficients réels.

#### Solution

Dans le produit $(u+tv)^k$, chaque choix d’un terme dans chacun des $k$ facteurs donne un produit ordonné de $u$ et de $v$, multiplié par $t^i$ si l’on a choisi $tv$ exactement $i$ fois. En sommant, pour chaque $i$, les produits d’endomorphismes correspondant à ces choix, on définit $f_i^{(k)}$ et l’on obtient

$$(u+tv)^k=\sum_{i=0}^k t^i f_i^{(k)}.$$

Le terme constant provient du seul choix de $u$ dans tous les facteurs : **$f_0^{(k)}=u^k$**. Si l’on choisit une seule fois $tv$, il y a $j$ facteurs $u$ à sa gauche et $k-1-j$ à sa droite, pour un unique $j$ entre $0$ et $k-1$. Ainsi

$$\boxed{f_1^{(k)}=\sum_{j=0}^{k-1}u^j v u^{k-1-j}.}$$

Enfin, si deux familles conviennent, écrivons leur différence dans une base fixée. En chaque position matricielle, la différence fournit un polynôme réel nul pour tout $t$. Chaque coefficient de ce polynôme est nul. Cela vaut en chaque position, donc les endomorphismes coefficients coïncident : **la famille est unique**.

> [!PIEGE]
> Pas de binôme de Newton commutatif ici. Par exemple, pour $k=3$, le coefficient linéaire contient $vu^2$, $uvu$ et $u^2v$ ; rien ne permet de les identifier.

### Q9
> [!INDICATION]
> Chercher une puissance qui annule $u+tv$ sans dépendre de $t$. Reprendre ensuite l’unicité obtenue en Q8.

#### Solution

La linéarité de $V$ donne $u+tv\in V$. Par définition du maximum $p$, le nilindice de cet élément est au plus $p$, donc $(u+tv)^p=0$. C’est vrai pour chaque réel $t$.

On dispose ainsi de deux écritures du même polynôme : celle de Q8 au rang $p$ et celle dont tous les coefficients sont nuls. Elles coïncident coefficient par coefficient. Au degré $1$, on obtient

$$\boxed{\sum_{i=0}^{p-1}u^i v u^{p-1-i}=0.}$$

L’argument ne repose pas seulement sur $u^p=v^p=0$ : c’est l’appartenance de toute la droite $u+tv$ à $V$ qui justifie l’identité.

### Q10
> [!INDICATION]
> Dans la trace de chaque produit de Q8, déplacer cycliquement le bloc situé à droite de $v$. Chercher ensuite un polynôme scalaire nul ayant le coefficient voulu.

#### Solution

À l’exposant $k+1$, il y a $k+1$ termes avec exactement un $v$. Pour $0\le i\le k$, la propriété $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ donne

$$
\begin{aligned}
\operatorname{tr}(u^i v u^{k-i})
&=\operatorname{tr}(u^{k-i}u^i v)\\
&=\operatorname{tr}(u^k v).
\end{aligned}
$$

Par linéarité de la trace, il vient

$$\boxed{\operatorname{tr}\bigl(f_1^{(k+1)}\bigr)=(k+1)\operatorname{tr}(u^k v).}$$

Cette fois, l’exposant $k+1$ ne suffit pas forcément à annuler l’endomorphisme $u+tv$ élevé à cette puissance. En revanche, **sa trace** est nulle par Q1. Dans le développement de $t\mapsto\operatorname{tr}((u+tv)^{k+1})$, le coefficient de $t$ est donc nul. Ce coefficient est précisément $\operatorname{tr}(f_1^{(k+1)})$. En divisant par $k+1$, on trouve le **lemme C** :

$$\boxed{\operatorname{tr}(u^k v)=0\qquad(k\in\mathbb N).}$$

Le raisonnement inclut $k=0$, où l’égalité dit que $v$ est de trace nulle.

### Q11
> [!INDICATION]
> Pour montrer qu’un vecteur appartient à un sous-espace, on peut le tester contre tous les vecteurs de son orthogonal. Appliquer ce test au développement de Q8.

> [!INDICATION]
> Dans la somme nulle de Q9, isoler le terme qui ne commence pas par $u$. Reconnaître dans le reste un coefficient calculé à l’exposant précédent.

#### Solution

Rappelons que $V^\bullet$ est la réunion des images des $w^{p-1}$ pour $w\in V$, et que $K(V)$ est l’espace engendré par cette réunion. Pour tout $t$, le vecteur $(u+tv)^{p-1}(y)$ appartient à l’une de ces images. Si $a\in K(V)^\perp$, le produit scalaire

$$(a\mid (u+tv)^{p-1}(y))$$

est donc nul pour tout $t$. D’après Q8, c’est un polynôme dont le coefficient linéaire est $(a\mid f_1^{(p-1)}(y))$. Ce coefficient est nul. Comme c’est vrai pour chaque $a$ de l’orthogonal, la propriété du double orthogonal en dimension finie donne

$$\boxed{f_1^{(p-1)}(y)\in K(V).}$$

Passons à l’image de $u^{p-1}$. Dans la somme de Q9, le terme d’indice $0$ est $vu^{p-1}$. En factorisant $u$ à gauche dans les autres termes, on reconnaît $u f_1^{(p-1)}$. D’où $vu^{p-1}=-u f_1^{(p-1)}$. Pour $x\in\operatorname{Im}u^{p-1}$, prenons $y$ tel que $x=u^{p-1}(y)$. Alors

$$v(x)=u\bigl(-f_1^{(p-1)}(y)\bigr).$$

Le vecteur entre parenthèses est dans $K(V)$, donc **$v(x)\in u(K(V))$**.

> [!METHODE]
> Un polynôme à valeurs vectorielles qui prend toutes ses valeurs dans un sous-espace a aussi tous ses coefficients dans ce sous-espace. Tester contre l’orthogonal ramène cette affirmation à l’unicité des coefficients d’un polynôme réel.

### Q12
> [!INDICATION]
> Commencer par calculer $u(x)$ à partir du choix de $x$. Utiliser Q11 pour préciser la nature du reste dans une décomposition de $y$ suivant l’hypothèse.

> [!INDICATION]
> Réappliquer la décomposition au vecteur qui se trouve sous la puissance de $u$, puis choisir un rang où cette puissance s’annule.

#### Solution

Notons $K=K(V)$ et $Vx=\{v(x):v\in V\}$. Pour l’endomorphisme $u$ choisi, $x$ est une image par $u^{p-1}$, donc $u(x)=0$. D’après Q11, tous les $v(x)$ appartiennent à $u(K)$. L’hypothèse $K\subset\mathbb R x+Vx$ entraîne alors

$$K\subset\mathbb R x+u(K).$$

Fixons $y\in K$. Au rang $0$, on prend $y_0=y$ et $\lambda_0=0$. Au rang $1$, l’inclusion précédente donne un scalaire $\lambda_1$ et un vecteur $y_1\in K$ tels que $y=\lambda_1x+u(y_1)$.

Supposons maintenant $y=\lambda_kx+u^k(y_k)$ avec $k\ge 1$ et $y_k\in K$. On peut donc décomposer **$y_k$** sous la forme $\mu x+u(y_{k+1})$ avec $y_{k+1}\in K$. En appliquant $u^k$, le terme $\mu x$ disparaît car $u(x)=0$. Il reste

$$y=\lambda_kx+u^{k+1}(y_{k+1}),$$

ce qui donne l’écriture au rang suivant. Elle est ainsi justifiée pour tout $k$.

Prenons $k=p$. Le second terme s’annule, donc $K\subset\mathbb R x$. L’inclusion inverse tient à $x\in V^\bullet$. Ainsi $u(K)=\{0\}$ puisque $u(x)=0$. Une dernière utilisation de Q11 donne **$Vx=\{0\}$**, autrement dit le lemme D.

> [!PIEGE]
> On n’a pas besoin de prouver que $K$ est stable par $u$. À chaque étape, c’est l’antécédent $y_k$ qui appartient à $K$ par construction, et c’est lui que l’on redécompose.

## Partie IV — Démonstration du théorème B

On suppose le théorème acquis en dimension $n-1$ et l’on considère un espace nilpotent $V$ de dimension $n(n-1)/2$ en dimension $n\ge 2$. Pour un vecteur $x\ne 0$ encore arbitraire, on décompose $E=\mathbb R x\oplus H$ orthogonalement. La projection $\pi$ sur $H$ permet de garder la composante dans $H$ même si $H$ n’est pas stable.

### Q13
> [!INDICATION]
> Identifier les images et les noyaux de deux applications successives. Bien préciser le domaine de la seconde.

#### Solution

La première application est l’évaluation $\varepsilon_x:V\to E$ qui à $v$ associe $v(x)$. Elle est linéaire. Par définition, son image est $Vx$, sous-espace de $E$, et son noyau est $W$, sous-espace de $V$.

Pour $u\in W$, posons $\bar u(z)=\pi(u(z))$ pour $z\in H$. La seconde application est $\rho:W\to\mathcal L(H)$, définie par $\rho(u)=\bar u$. La restriction à $H$ et la composition à gauche par la projection fixée respectent les combinaisons linéaires ; $\rho$ est donc linéaire. Son image $\bar V$ est un sous-espace de $\mathcal L(H)$. Son noyau $Z$ est un sous-espace de $W$, donc de $V$. Cela établit **les quatre propriétés de sous-espace**.

### Q14
> [!INDICATION]
> Écrire le théorème du rang pour la première application, puis décomposer de la même manière la dimension de son noyau.

#### Solution

Pour $\varepsilon_x$ définie sur $V$, le théorème du rang donne

$$\dim V=\dim W+\dim(Vx).$$

Pour $\rho$ définie sur $W$, il donne

$$\dim W=\dim Z+\dim\bar V.$$

En remplaçant $\dim W$ dans la première égalité, on obtient

$$\boxed{\dim V=\dim(Vx)+\dim Z+\dim\bar V.}$$

Le premier terme mesure ce que les endomorphismes peuvent faire à $x$. Les deux autres distinguent, parmi les endomorphismes annulant $x$, ce qui disparaît ou non après projection sur $H$.

### Q15
> [!INDICATION]
> Pour $w\in Z$, examiner séparément l’image de $x$ et celle de $H$. Appliquer ensuite la paramétrisation de Q6.

#### Solution

Si $w\in Z$, alors $w\in W$, donc $w(x)=0$. De plus $\bar w=0$, ce qui veut dire que pour $z\in H$, le vecteur $w(z)$ a une projection nulle sur $H$. Il appartient donc à $\ker\pi=\mathbb R x$. Ces deux informations portent sur les deux facteurs de la décomposition de $E$ : **toute l’image de $w$ est dans $\mathbb R x$**.

On peut maintenant voir $Z$ comme un sous-espace de l’espace $F_x$ de Q6. Posons $L=\Phi_x^{-1}(Z)$, où $\Phi_x(a)=a\otimes x$. Puisque $\Phi_x$ est un isomorphisme, $L$ est un sous-espace et $\Phi_x$ induit un isomorphisme de $L$ sur $Z$. Ainsi

$$\boxed{Z=\{a\otimes x:a\in L\},\qquad \dim L=\dim Z.}$$

Il reste à exploiter $Z\subset W$. Pour tout $a\in L$, l’application $a\otimes x$ annule $x$. Cela donne $(a\mid x)x=0$, donc $(a\mid x)=0$ puisque $x$ n’est pas nul. C’est exactement **$x\in L^\perp$**.

### Q16
> [!INDICATION]
> Composer $a\otimes x$ avec une puissance de $u$ et appliquer le composé à un vecteur test. Calculer sa trace de deux façons.

#### Solution

Fixons $a\in L$ et $u\in V$. D’après Q15, $a\otimes x$ appartient à $Z$, donc à $V$. Le lemme C appliqué au couple $(u,a\otimes x)$ affirme pour tout $k\ge 0$ que

$$\operatorname{tr}\bigl(u^k(a\otimes x)\bigr)=0.$$

Sur un vecteur $z$, le composé à l’intérieur de la trace donne $(a\mid z)u^k(x)$. Il s’agit donc de $a\otimes u^k(x)$, dont la trace vaut $(a\mid u^k(x))$ par Q7, y compris si $u^k(x)=0$. On a prouvé l’orthogonalité à tout $a\in L$ :

$$\boxed{u^k(x)\in L^\perp.}$$

En particulier pour $k=1$, puis en faisant varier $u$, on a **$Vx\subset L^\perp$**.

> [!PIEGE]
> Rien ne dit que $u^k$ appartient à $V$. Le lemme C n’exige que l’appartenance à $V$ de $u$ et du second endomorphisme $a\otimes x$.

### Q17
> [!INDICATION]
> Que signifierait l’égalité $v(x)=\lambda x$ pour les puissances de $v$ ? Utiliser ensuite l’orthogonal qui contient à la fois $x$ et $Vx$.

#### Solution

Supposons que $\lambda x\in Vx$ pour un scalaire $\lambda\ne 0$. Il existe alors $v\in V$ tel que $v(x)=\lambda x$. Par récurrence, $v^r(x)=\lambda^r x$ pour tout entier $r\ge 1$. Pour $r=\nu(v)$, le membre de gauche est nul alors que celui de droite ne l’est pas. Ainsi $Vx$ ne contient aucun multiple non nul de $x$.

La somme de $\mathbb R x$ et de $Vx$ est donc directe ; notons-la $D_x$. Q15 place la droite dans $L^\perp$, et Q16 y place $Vx$. Ainsi $\dim D_x\le\dim L^\perp$. En utilisant la somme directe à gauche et la formule de la dimension de l’orthogonal à droite, on trouve

$$1+\dim(Vx)\le n-\dim L.$$

C’est bien la borne **$\dim(Vx)+\dim L\le n-1$**.

### Q18
> [!INDICATION]
> Le passage d’un vecteur à sa projection lui retire une composante suivant $x$. Que devient cette composante quand on lui applique un élément de $W$ ?

#### Solution

Pour tout $y\in E$, le vecteur $y-\pi(y)$ appartient à $\mathbb R x$. Comme $u\in W$ annule $x$, on a $u(\pi(y))=u(y)$ sur tout $E$.

Fixons maintenant $z\in H$. Au rang zéro, $\bar u^0(z)$ et $\pi(u^0(z))$ valent tous deux $z$. Si $\bar u^k(z)=\pi(u^k(z))$, alors, par définition de $\bar u$,

$$
\begin{aligned}
\bar u^{k+1}(z)
&=\pi\bigl(u(\bar u^k(z))\bigr)\\
&=\pi\bigl(u(\pi(u^k(z)))\bigr)\\
&=\pi(u^{k+1}(z)).
\end{aligned}
$$

La récurrence donne **$\bar u^k(z)=\pi(u^k(z))$ pour tout $k\ge 0$**. En particulier, au rang $\nu(u)$, le membre de droite est nul pour tout $z\in H$. Ainsi $\bar u$ est nilpotent. Tout élément de $\bar V$ a un antécédent dans $W$ ; on a donc établi que **$\bar V$ est un sous-espace vectoriel nilpotent de $\mathcal L(H)$**.

> [!PIEGE]
> $\bar u$ n’est pas nécessairement la restriction de $u$ à un hyperplan stable. La suppression de la projection intermédiaire est justifiée par $u(x)=0$, pas par une stabilité de $H$.

### Q19
> [!INDICATION]
> Dans la formule de Q14, regrouper les termes selon les deux majorations disponibles, l’une sur $E$ et l’autre sur $H$. Comparer la somme des majorants à la dimension imposée.

> [!INDICATION]
> Reprendre l’inclusion de sous-espaces qui a servi à Q17. Que peut-on dire maintenant de leurs dimensions ?

#### Solution

Par Q18, le théorème A s’applique à $\bar V$ en dimension $n-1$. Il donne

$$\dim\bar V\le\frac{(n-1)(n-2)}2.$$

D’autre part, Q17 donne $\dim(Vx)+\dim L\le n-1$. Par Q14 et Q15, la somme des membres de gauche de ces deux inégalités est $\dim V$. Or la somme des majorants est

$$\frac{(n-1)(n-2)}2+(n-1)=\frac{n(n-1)}2.$$

C’est exactement la valeur de $\dim V$. Une inégalité stricte, même pour un seul des termes, est donc impossible. On a d’abord

$$\boxed{\dim\bar V=\frac{(n-1)(n-2)}2.}$$

On a ensuite $\dim(Vx)+\dim L=n-1$. En ajoutant la dimension de la droite $\mathbb R x$, en somme directe avec $Vx$, cela donne

$$\boxed{\dim D_x+\dim L=n.}$$

Or $D_x\subset L^\perp$ et le membre de gauche de cette inclusion a maintenant dimension $n-\dim L$. Les espaces sont égaux :

$$\boxed{L^\perp=\mathbb R x\oplus Vx.}$$

Q16 plaçait dans $L^\perp$ tous les vecteurs $v^k(x)$ pour $v\in V$. Ils appartiennent donc tous à $D_x$.

> [!METHODE]
> Repérer les deux conséquences distinctes de l’égalité : la dimension de $\bar V$ autorise la récurrence, et l’identité des sous-espaces donne une information sur les vecteurs. C’est la seconde qui servira en Q21.

### Q20
> [!INDICATION]
> La récurrence donne une inclusion de $\bar V$ dans un espace de matrices particulier. Se demander si la dimension laisse la place à une inclusion stricte.

> [!INDICATION]
> Pour remonter de $H$ à $E$, utiliser Q18 pour les puissances et choisir où placer $x$ dans la base pour lire les matrices par blocs.

#### Solution

Les hypothèses de la récurrence sont remplies par $(H,\bar V)$ : $H$ a dimension $n-1$, le sous-espace $\bar V$ est nilpotent par Q18 et sa dimension est la valeur requise par Q19. Il existe donc une base $\mathcal C$ de $H$ telle que $\bar V\subset N_{\mathcal C}$. Par Q2, $N_{\mathcal C}$ a la même dimension que $\bar V$ ; l’inclusion est une égalité.

Ainsi le décalage construit en Q2 dans cette base de $H$ appartient à $\bar V$. Son nilindice est $n-1$. Notons-le $\bar u$ et relevons-le en un élément $u$ de $W$. Par Q18, si $u^r=0$, alors $\bar u^r=0$. La première puissance nulle de $u$ ne peut donc survenir avant celle de $\bar u$. Par définition du nilindice générique de $V$, il en résulte

$$\boxed{p\ge n-1.}$$

L’argument reste valable pour $n=2$ : sur l’espace $H$ de dimension $1$, le décalage nul a nilindice $1$.

Supposons en outre $Vx=\{0\}$. Tous les éléments de $V$ annulent alors $x$, si bien que $W=V$. Plaçons $x$ en premier dans une base de $E$, puis écrivons les vecteurs de $\mathcal C$. Pour $v\in V$, la première colonne de la matrice est nulle. Pour les colonnes suivantes, la composante selon $x$ donne une ligne $\ell_v$ et les composantes dans $H$ donnent la matrice de $\bar v$. La forme obtenue est

$$\begin{pmatrix}0&\ell_v\\0&\operatorname{Mat}_{\mathcal C}(\bar v)\end{pmatrix}.$$

Le bloc inférieur droit est triangulaire supérieur strict pour **chaque** $v$, dans **la même** base $\mathcal C$. La ligne supérieure ne crée aucun coefficient interdit. **La base de $E$ convient donc à tout $V$.**

### Q21
> [!INDICATION]
> Distinguer les cas suivant le nilindice de $v$. Lorsque Q4 s’applique avec le bon exposant, il suffit de trouver un vecteur non nul d’une certaine droite.

> [!INDICATION]
> Le vecteur $x$ ne fournit pas nécessairement une chaîne de longueur $p$ pour $v$. Examiner son dernier itéré non nul, quelle que soit sa position.

#### Solution

On choisit désormais $x\in V^\bullet\setminus\{0\}$. Un tel choix est possible : pour un endomorphisme de nilindice $p$, l’image de la puissance $p-1$ n’est pas nulle. Les résultats jusqu’à Q20 ayant été établis pour un vecteur arbitraire non nul, ils restent applicables avec ce $x$ et $D_x=\mathbb R x\oplus Vx$.

Prenons $v\in V$ avec $v(x)\ne 0$. Si $\nu(v)<p$, on a $v^{p-1}=0$ et il n’y a rien à vérifier. Si $\nu(v)=p$, on peut utiliser Q4 : par Q20, $p\ge n-1$, et $p\ge 2$ puisque $V$ est non nul. On sait alors que

$$\operatorname{Im}v^{p-1}=\operatorname{Im}v\cap\ker v$$

est une droite. Pour l’identifier, prenons $s$ maximal tel que $v^s(x)\ne 0$. Comme $v(x)\ne 0$, on a $s\ge 1$ : l’itéré $v^s(x)$ appartient donc à $\operatorname{Im}v$. Par maximalité de $s$, il appartient aussi à $\ker v$. Il engendre ainsi la droite cherchée. Q19 donne précisément $v^s(x)\in D_x$, d’où, dans les deux cas,

$$\boxed{\operatorname{Im}v^{p-1}\subset D_x.}$$

### Q22
> [!INDICATION]
> Combien de paramètres peuvent empêcher l’application de Q21 à $v+tv_0$ ? Transformer ensuite l’inclusion voulue en une identité scalaire, comme en Q11.

#### Solution

Supposons donné $v_0\in V$ avec $v_0(x)\ne 0$. Fixons un $v\in V$ quelconque, même s’il annule $x$. Si $v(x)+tv_0(x)$ s’annulait pour deux paramètres distincts, la différence donnerait un multiple non nul de $v_0(x)$ égal à zéro. Il y a donc au plus une valeur exceptionnelle de $t$.

Pour toutes les autres valeurs, $v+tv_0$ appartient à $V$ et n’annule pas $x$. Q21 place alors toute l’image de $(v+tv_0)^{p-1}$ dans $D_x$. Fixons $z\in E$ et $a\in D_x^\perp$. Par Q8, la fonction

$$P(t)=(a\mid(v+tv_0)^{p-1}(z))$$

est polynomiale. Elle s’annule pour tous les $t$ non exceptionnels ; ayant une infinité de racines, elle est identiquement nulle. En particulier, $P(0)=0$, que $0$ ait été exceptionnel ou non. Le vecteur $v^{p-1}(z)$ est ainsi orthogonal à tout $D_x^\perp$, ce qui le place dans $D_x$. Cela vaut pour chaque $z$ et prouve

$$\boxed{\operatorname{Im}v^{p-1}\subset D_x\qquad\text{pour tout }v\in V.}$$

> [!METHODE]
> On ne fait pas de passage à la limite sur des espaces images. On fixe un vecteur $z$, puis un test scalaire $a$ ; l’identité polynomiale qui en résulte restitue même la valeur du paramètre que Q21 ne traitait pas.

### Q23
> [!INDICATION]
> Sous l’hypothèse de Q22, passer de toutes les images considérées à leur espace engendré. Revenir au critère de Q12 et vérifier la compatibilité de sa conclusion avec cette hypothèse.

#### Solution

Gardons le vecteur non nul $x\in V^\bullet$ choisi en Q21. Raisonnons par l’absurde en supposant $Vx\ne\{0\}$. Cela fournit exactement le $v_0$ exigé en Q22. On en déduit que $D_x$ contient l’image de $v^{p-1}$ pour chaque $v\in V$. Il contient leur réunion $V^\bullet$ et, comme c’est un espace vectoriel, il contient aussi $K(V)$.

Nous avons vérifié les deux hypothèses du lemme D : $x$ est un vecteur non nul de $V^\bullet$, et

$$K(V)\subset\mathbb R x+Vx.$$

Le lemme donne $v(x)=0$ pour tout $v\in V$, en contradiction avec $v_0(x)\ne 0$. Par conséquent, **$Vx=\{0\}$**. Q20 transforme ce vecteur commun du noyau en une base de triangularisation supérieure stricte de tout $V$.

L’étape de dimension $n-1$ à la dimension $n$ est acquise. En dimension $1$, l’espace $V$ de dimension imposée est nul et toute base convient. **La récurrence démontre le théorème B pour tout $n>0$.**

## Bilan

La preuve distingue deux choix de vecteur. Pour **tout** $x\ne 0$, la dimension maximale force tous ses itérés $v^k(x)$ à rester dans $\mathbb R x\oplus Vx$. Pour **un** $x$ choisi dans la dernière image non nulle d’un élément de nilindice maximal, cette contrainte et les deux lemmes imposent $Vx=\{0\}$. C’est seulement à ce moment que la base construite sur $H$ peut être complétée en une base commune de $E$.

Trois méthodes se transposent à d’autres problèmes d’algèbre linéaire :

- **Compter les longueurs de chaînes.** Des vecteurs terminaux indépendants certifient l’indépendance des chaînes entières. Une contrainte de dimension devient alors une contrainte sur les images et les noyaux.
- **Extraire le coefficient linéaire d’une puissance.** Dans $(u+tv)^k$, il faut conserver l’ordre des facteurs ; la trace ou un test contre un orthogonal permet ensuite de travailler avec un polynôme scalaire.
- **Exploiter chaque cas d’égalité.** Le théorème du rang et deux majorations suffisent ici à la fois pour descendre la propriété de dimension à $H$ et pour obtenir une égalité de sous-espaces dans $E$.

Enfin, une fois la base commune trouvée, l’égalité des dimensions donne $V=N_{\mathcal B}$. On peut alors conclure par Q2 que le nilindice générique vaut en fait $n$ pour $n\ge 2$ ; **la borne $p\ge n-1$ de Q20 suffisait pour la preuve**, sans supposer prématurément ce résultat plus fort.
