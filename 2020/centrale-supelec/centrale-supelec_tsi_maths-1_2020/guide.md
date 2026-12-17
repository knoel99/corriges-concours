# Centrale-Supélec TSI — Maths 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Traitement de signaux discrets** — 4 heures, calculatrice autorisée, 40 questions. Un signal est ici une suite ; avancer d’un instant revient à décaler ses indices. Le sujet demande comment résoudre une équation portant sur ces décalages et comment interpréter sa solution.

- **Partie I, Q1–Q14.** On remplace les dérivées d’une équation différentielle par des différences de termes successifs. Le calcul explicite des solutions permet de prouver leur convergence sans invoquer de théorème sur les schémas numériques.
- **Partie II, Q15–Q30.** Trois valeurs successives constituent l’état d’un filtre. L’algèbre linéaire explique pourquoi trois solutions homogènes bien choisies suffisent à reconstruire la réponse à une entrée quelconque. L’application à une rampe est le calcul le plus long.
- **Partie II, Q31–Q40.** On utilise les séries entières dans la variable $1/z$. Cette approche, qu’on peut commencer sans avoir résolu la rampe, conduit à une décomposition en éléments simples.

**Organisation possible.** Consacrer 70 minutes à la partie I, 90 minutes à II.A–C, 65 minutes à II.D–E et garder 15 minutes pour contrôler les indices et les valeurs initiales. Q1–Q3, Q12, Q15–Q18 et Q37–Q38 s’abordent directement avec les définitions. Les passages qui demandent le plus d’attention sont le choix de l’indice à temps fixé en Q13, le changement de base en Q24 et la lecture des coefficients en Q40.

## Partie I — Discrétisation d’une équation différentielle

Dans les deux modèles, on commence par déterminer une dérivée ou une différence. Il faut ensuite retrouver le signal de départ : dans le cas continu, on intègre ; dans le cas discret, on somme.

**I.A — Opérateurs agissant sur les signaux à temps discret**

### Q1
> [!INDICATION]
> Calculer la différence de deux carrés consécutifs. Pour le calcul suivant, appliquer la même opération à la suite que l’on vient d’obtenir.

#### Solution

Au rang $n+1$, le carré vaut $(n+1)^2$. La première différence est donc
$$[\Delta x]_n=(n+1)^2-n^2=2n+1.$$
La nouvelle suite est affine : son passage du rang $n$ au rang $n+1$ ajoute $2$. La suite ainsi obtenue est constante, donc sa différence est nulle :
$$\boxed{\big([\Delta x]_n,[\Delta^2x]_n,[\Delta^3x]_n\big)=(2n+1,2,0).}$$

### Q2
> [!INDICATION]
> Entre $x_ny_n$ et $x_{n+1}y_{n+1}$, introduire un produit intermédiaire de façon à ne changer qu’un seul facteur à chaque soustraction.

#### Solution

On veut faire apparaître une différence de $x$ multipliée par $y_n$. On ajoute et retranche donc $x_{n+1}y_n$ :
$$\begin{aligned}
x_{n+1}y_{n+1}-x_ny_n
&=(x_{n+1}y_n-x_ny_n)+(x_{n+1}y_{n+1}-x_{n+1}y_n)\\
&=[\Delta x]_n y_n+[\tau x]_n[\Delta y]_n.
\end{aligned}$$
Cette identité terme à terme est l’égalité de suites
$$\boxed{\Delta(x\cdot y)=\Delta(x)\cdot y+\tau(x)\cdot\Delta(y).}$$

> [!PIEGE]
> La règle de dérivation d’un produit ne se transpose pas en remplaçant simplement chaque dérivée par $\Delta$. Le facteur qui multiplie la seconde différence est évalué **un rang plus loin**.

### Q3
> [!INDICATION]
> Écrire le premier et le dernier accroissement de la somme. Quels termes ont à la fois un signe plus et un signe moins ?

#### Solution

Les accroissements sont pris sur les passages de $0$ à $1$, puis de $1$ à $2$, jusqu’au passage de $n-1$ à $n$. En séparant les deux sommes, on voit exactement leurs bornes :
$$\begin{aligned}
\sum_{k=0}^{n-1}(x_{k+1}-x_k)
&=\sum_{j=1}^{n}x_j-\sum_{j=0}^{n-1}x_j\\
&=x_n-x_0.
\end{aligned}$$

> [!METHODE]
> Pour reconstruire $x_n$ à partir de ses différences, partir de $x_0$ et ajouter **$n$ accroissements**. Le dernier porte l’indice $n-1$, pas $n$.

## I.B — Discrétisation d’une équation différentielle

**I.B.1) Étude d’une équation différentielle linéaire homogène**

### Q4
> [!INDICATION]
> Repérer la dérivée de plus bas ordre qui figure dans (I.1), puis exprimer les deux autres à partir d’elle.

#### Solution

Il n’y a pas de terme en $y$ dans (I.1). Pour $y$ trois fois dérivable, la fonction $z=y'$ a pour dérivées $z'=y''$ et $z''=y'''$. Ainsi, en tout point $t$,
$$y'''(t)+3y''(t)+2y'(t)=z''(t)+3z'(t)+2z(t).$$
Les deux équations sont donc la même condition après substitution. En particulier, **toute primitive d’une solution de (I.2) vérifie (I.1)**, et la dérivée de toute solution de (I.1) vérifie (I.2).

### Q5
> [!INDICATION]
> Utiliser le polynôme caractéristique de l’équation en $z$. En revenant à $y$, compter les constantes indépendantes.

> [!INDICATION]
> Pour établir la liberté de la famille de fonctions trouvée, comparer leurs comportements lorsque $t$ tend vers $+\infty$.

#### Solution

Pour une équation linéaire homogène d’ordre deux à coefficients constants, deux racines réelles distinctes du polynôme caractéristique donnent deux solutions exponentielles qui engendrent toutes les solutions. Ici,
$$X^2+3X+2=(X+1)(X+2),$$
d’où $z(t)=a e^{-t}+b e^{-2t}$. Une primitive générale est
$$y(t)=c-a e^{-t}-\tfrac b2 e^{-2t}.$$
Les trois coefficients de $1,e^{-t},e^{-2t}$ peuvent donc être choisis indépendamment. Pour vérifier la liberté, supposons $c+d e^{-t}+f e^{-2t}=0$ pour tout $t$. À la limite en $+\infty$, seul $c$ subsiste, donc $c=0$. Multiplions l’égalité restante par $e^t$ et reprenons la limite : $d=0$, puis $f=0$. Une base des solutions de (I.1) est
$$\boxed{\big(t\mapsto1,\ t\mapsto e^{-t},\ t\mapsto e^{-2t}\big).}$$

## I.B.2) Méthode de discrétisation de l’équation différentielle (I.1)

### Q6
> [!INDICATION]
> Dans chacun des trois termes de (I.3), mettre en évidence la première application de $\Delta$ à $u$.

#### Solution

Posons $v=\Delta u$. Comme les puissances de $\Delta$ désignent des compositions, on a $\Delta^2u=\Delta v$ et $\Delta^3u=\Delta^2v$. Le membre de gauche de (I.3) devient exactement
$$\Delta^2v+3h\Delta v+2h^2v.$$
Son annulation est (I.4). Cela donne les deux sens de l’équivalence, sans avoir à supposer que $\Delta$ est inversible.

### Q7
> [!INDICATION]
> Calculer la différence de la suite $n\mapsto v_{n+1}-v_n$. Grouper ensuite les termes selon qu’ils portent l’indice $n+2$, $n+1$ ou $n$.

#### Solution

Le premier point est d’écrire les deux décalages du terme central :
$$\begin{aligned}
[\Delta^2v]_n
&=(v_{n+2}-v_{n+1})-(v_{n+1}-v_n)\\
&=v_{n+2}-2v_{n+1}+v_n.
\end{aligned}$$
Dans (I.4), le terme $3h[\Delta v]_n$ ajoute $3h$ au coefficient de $v_{n+1}$ et retranche $3h$ à celui de $v_n$. Le terme $2h^2v_n$ ne modifie que ce dernier coefficient. Ainsi (I.4) s’écrit, de manière équivalente à chaque rang,
$$\boxed{v_{n+2}+(3h-2)v_{n+1}+(2h^2-3h+1)v_n=0.}$$

### Q8
> [!INDICATION]
> Chercher d’abord des solutions géométriques. Pour factoriser le polynôme obtenu, on peut l’écrire comme un polynôme en $X-1$.

> [!INDICATION]
> Une fois deux solutions trouvées, regarder si leurs combinaisons permettent de prescrire arbitrairement les deux premiers termes.

#### Solution

Pour une suite géométrique de raison $r$, le membre de gauche de Q7 vaut $r^nP(r)$ avec
$$\begin{aligned}
P(X)&=(X-1)^2+3h(X-1)+2h^2\\
&=(X-1+2h)(X-1+h).
\end{aligned}$$
Les deux raisons sont $r_1=1-2h$ et $r_2=1-h$. Elles sont distinctes car $h>0$. Au rang zéro, on prend $r^0=1$. Pour ajuster une combinaison aux termes $v_0,v_1$, il faut résoudre
$$\begin{cases}
C_1+C_2=v_0,\\
r_1C_1+r_2C_2=v_1.
\end{cases}$$
Le déterminant est $h$, d’où une unique combinaison. Comme le coefficient de $v_{n+2}$ est $1$, deux solutions coïncidant aux deux premiers rangs coïncident partout. Par conséquent
$$\boxed{v_n=C_1(1-2h)^n+C_2(1-h)^n.}$$

> [!PIEGE]
> Le sujet ne suppose pas $h$ petit à cette question. Une raison peut être nulle : la suite géométrique correspondante est alors $(1,0,0,\ldots)$. Éviter de diviser la récurrence par $r^n$.

### Q9
> [!INDICATION]
> Appliquer Q3 avec $x=u$, puis utiliser deux sommes géométriques **finies**. Examiner séparément ce que vaut la formule à l’indice zéro.

#### Solution

D’après Q6, les différences $v_k=u_{k+1}-u_k$ sont connues grâce à Q8. Pour aller de $u_0$ à $u_n$, on écrit
$$u_n=u_0+C_1\sum_{k=0}^{n-1}(1-2h)^k+C_2\sum_{k=0}^{n-1}(1-h)^k.$$
La somme de $n$ puissances consécutives à partir de $r^0$ vaut $(1-r^n)/(1-r)$ pour $r\ne1$. Ici les dénominateurs sont $2h$ et $h$, tous deux non nuls. Il vient
$$\boxed{u_n=u_0+C_1\frac{1-(1-2h)^n}{2h}+C_2\frac{1-(1-h)^n}{h}.}$$
À l’indice $0$, les deux numérateurs s’annulent : **$C_0=u_0$**. Aucune restriction sur le module des raisons n’est nécessaire pour ces sommes finies. En prenant la différence de la formule, on retrouve Q8, ce qui vérifie aussi la réciproque.

## I.B.3) Comparaison des solutions de (I.3) à celles de (I.1)

### Q10
> [!INDICATION]
> Les conditions sur $y'$ et $y''$ donnent directement deux conditions initiales pour $z$. Garder la valeur de $y(0)$ pour l’intégration finale.

#### Solution

Écrivons $z(t)=a e^{-t}+b e^{-2t}$. On sait que $z(0)=1$ et que $z'(0)=1$. Ainsi
$$\begin{cases}
a+b=1,\\
-a-2b=1.
\end{cases}$$
En ajoutant les lignes on obtient $b=-2$, puis $a=3$. Il reste à prendre l’unique primitive qui vaut $1$ en zéro :
$$\begin{aligned}
y(t)&=1+\int_0^t(3e^{-s}-2e^{-2s})\,\mathrm ds\\
&=1+3(1-e^{-t})-(1-e^{-2t}).
\end{aligned}$$
Les deux coefficients de $z$, puis la constante de la primitive, ont été déterminés de manière unique. La solution est donc
$$\boxed{y(t)=e^{-2t}-3e^{-t}+3.}$$

### Q11
> [!INDICATION]
> Traduire d’abord les différences initiales en conditions sur $u_1,u_2$. Pour trouver les constantes de Q8, utiliser ensuite les mêmes données sous la forme $v_0$ et $v_1-v_0$.

#### Solution

Les trois données continues valent $1$, mais leurs transcriptions discrètes font intervenir les puissances du pas :
$$\begin{aligned}
u_0&=1,\\
u_1-u_0&=h,\\
u_2-2u_1+u_0&=h^2.
\end{aligned}$$
On en tire $u_1=1+h$ et $u_2=1+2h+h^2$. Pour la suite $v=\Delta u$, la donnée $v_0=h$ donne $C_1+C_2=h$. La donnée $v_1-v_0=h^2$ s’écrit
$$\big((1-2h)-1\big)C_1+\big((1-h)-1\big)C_2=h^2.$$
Après division par $-h$, c’est $2C_1+C_2=-h$. Par soustraction, $C_1=-2h$, puis $C_2=3h$. En les reportant dans Q9, les constantes se regroupent pour donner
$$\boxed{u_n=(1-2h)^n-3(1-h)^n+3.}$$

> [!METHODE]
> Pour contrôler une formule discrète d’ordre trois, vérifier les trois premiers termes. Si la formule vérifie aussi la récurrence, ces trois contrôles suffisent pour tous les rangs.

### Q12
> [!INDICATION]
> Encadrer le quotient $t/h_N$ entre sa partie entière et l’entier suivant. Quel est le signe du facteur par lequel il faut multiplier ?

#### Solution

Pour tout réel $s$, la définition de $\lfloor s\rfloor$ donne $\lfloor s\rfloor\leq s<\lfloor s\rfloor+1$. Avec $s=t/h_N$, on multiplie par le pas strictement positif et l’on obtient
$$\boxed{\varphi_t(N)h_N\leq t<(\varphi_t(N)+1)h_N.}$$
En particulier, l’écart entre l’instant $t$ et l’instant de grille choisi est inférieur à un pas. À $t=A$ on a simplement $\varphi_A(N)=N$.

### Q13
> [!INDICATION]
> Traiter ensemble les deux puissances en introduisant un paramètre $a$. Avant de prendre un logarithme réel, vérifier le signe de sa base pour $N$ assez grand.

> [!INDICATION]
> Dans le logarithme de la puissance, faire apparaître le produit du temps de grille et d’un quotient qui tend vers une dérivée en zéro.

#### Solution

Fixons $a=1$ ou $a=2$. Le pas $h_N=A/N$ tend vers zéro, donc $1-ah_N$ est strictement positif à partir d’un certain rang. On peut alors écrire
$$\log\!\left((1-ah_N)^{\varphi_t(N)}\right)
=\big(\varphi_t(N)h_N\big)\frac{\log(1-ah_N)}{h_N}.$$
Pour le premier facteur, Q12 donne $0\leq t-\varphi_t(N)h_N<h_N$ ; il tend donc vers $t$. Pour le second, la dérivabilité en zéro de $s\mapsto\log(1-as)$ donne la limite $-a$. Le produit tend vers $-at$, y compris si $t=0$. L’exponentielle étant continue,
$$\begin{aligned}
(1-2h_N)^{\varphi_t(N)}&\longrightarrow e^{-2t},\\
(1-h_N)^{\varphi_t(N)}&\longrightarrow e^{-t}.
\end{aligned}$$

### Q14
> [!INDICATION]
> Dans la formule de Q11, remplacer à la fois le pas et l’indice par ceux qui correspondent à la grille de taille $N$.

#### Solution

Le terme que l’on observe à l’instant de grille précédant $t$ (ou égal à $t$) est
$$u^{(N)}_{\varphi_t(N)}
=(1-2h_N)^{\varphi_t(N)}-3(1-h_N)^{\varphi_t(N)}+3.$$
Chaque puissance a une limite connue d’après Q13. Les règles de calcul sur les limites donnent
$$\boxed{\lim_{N\to\infty}u^{(N)}_{\varphi_t(N)}=e^{-2t}-3e^{-t}+3=y(t).}$$

> [!PIEGE]
> On fixe le **temps** $t$, pas en général l’indice. Si l’on fixait $n$ en raffinant la grille, le temps $nh_N$ tendrait vers zéro et l’on ne comparerait pas les deux solutions à l’instant voulu.

## Partie II — Traitement d’un signal par filtre linéaire récursif

L’entrée $x$ est imposée ; la sortie $y$ est l’inconnue. On distingue la récurrence des rangs $n+3$, où intervient un triplet d’état, et les trois équations initiales qui choisissent le premier de ces triplets.

**II.A — Propriétés générales des filtres linéaires récursifs**

### Q15
> [!INDICATION]
> Examiner dans quel ordre on peut calculer les termes. À quel moment aurait-on un choix à faire entre plusieurs valeurs ?

#### Solution

La première équation donne $y_0=x_0$. La deuxième fixe $y_1$ à partir de $x_1$ et de la valeur déjà connue $y_0$. La troisième fixe $y_2$ à partir de $x_2,y_1,y_0$. Supposons maintenant connus les termes jusqu’à $y_{n+2}$. La quantité
$$x_{n+3}-p_{n+3}y_{n+2}-q_{n+3}y_{n+1}-r_{n+3}y_n$$
est un réel déterminé ; on le prend pour $y_{n+3}$. Cette construction définit un terme à chaque rang et satisfait les équations, d’où l’existence. Toute solution est forcée de suivre les mêmes étapes, d’où **l’unicité**.

### Q16
> [!INDICATION]
> Pour la linéarité, fabriquer une sortie candidate pour une combinaison de deux entrées, puis utiliser Q15. Pour l’injectivité, partir d’une **sortie** nulle.

#### Solution

Soient $y=T(x)$ et $\tilde y=T(\tilde x)$. Chaque équation, y compris aux trois indices initiaux, est linéaire en l’ensemble des termes de l’entrée et de la sortie. Ainsi $\lambda y+\mu\tilde y$ vérifie (II.1) pour l’entrée $\lambda x+\mu\tilde x$. L’unicité de Q15 donne
$$T(\lambda x+\mu\tilde x)=\lambda T(x)+\mu T(\tilde x).$$
Comme les entrées et sorties appartiennent à $\mathcal S$, c’est un endomorphisme.

Supposons $T(x)=0$. En remplaçant tous les termes de sortie par zéro, on lit $x_0=x_1=x_2=0$, puis $x_{n+3}=0$ pour tout $n\geq0$. Donc **$\ker T=\{0\}$ et $T$ est injectif**.

> [!PIEGE]
> Montrer que l’entrée nulle a pour sortie la suite nulle ne démontre pas l’injectivité. Ce qu’il faut exclure, c’est une **autre entrée** donnant cette même sortie.

### Q17
> [!INDICATION]
> Associer à une suite le membre de gauche de sa récurrence, à tous les indices. Comment reconnaître $\mathcal H$ à partir de cette application ?

#### Solution

Définissons une application $L$ sur toutes les suites par
$$[L(y)]_n=y_{n+3}+p_{n+3}y_{n+2}+q_{n+3}y_{n+1}+r_{n+3}y_n.$$
À chaque rang, c’est une combinaison linéaire des valeurs de $y$, avec des coefficients indépendants de $y$. L’application $L:\mathcal S\to\mathcal S$ est donc linéaire. La condition sur $\mathcal H$ est précisément $L(y)=0$ : **$\mathcal H$, noyau de $L$, est un sous-espace vectoriel.**

Il ne s’agit pas du noyau de $T$ : dans la définition de $\mathcal H$, les trois premiers termes ne sont pas imposés.

### Q18
> [!INDICATION]
> Pour un triplet initial arbitraire, compter les prolongements possibles dans $\mathcal H$. Penser aussi à vérifier la linéarité.

#### Solution

Prendre les trois premiers termes d’une combinaison de suites revient à combiner leurs triplets initiaux : $\psi$ est linéaire. Donnons-nous maintenant $(s_0,s_1,s_2)\in\mathbb R^3$. En posant $y_0=s_0$, $y_1=s_1$ et $y_2=s_2$, on construit la suite suivante de proche en proche par
$$y_{n+3}=-p_{n+3}y_{n+2}-q_{n+3}y_{n+1}-r_{n+3}y_n.$$
Elle appartient à $\mathcal H$ et est la seule qui possède ce triplet initial. Tout élément de $\mathbb R^3$ a donc exactement un antécédent. Ainsi **$\psi$ est un isomorphisme** et
$$\boxed{\dim\mathcal H=3.}$$

## II.B — Méthode algébrique de calcul du signal de sortie $y$ pour un signal d’entrée $x\in\mathcal S$ donné

On cherche à exploiter la base $(a,b,c)$ du problème homogène même quand le second membre n’est pas nul. Le point décisif est de décomposer non pas le nombre $y_n$, mais la colonne de trois termes consécutifs $\mathbf Y_n$.

### Q19
> [!INDICATION]
> Écrire l’état au rang suivant sous l’état actuel. Deux composantes sont simplement recopiées ; seule la dernière demande un calcul.

#### Solution

Dans $\mathbf Y_n$, les termes sont rangés du plus ancien au plus récent. Pour passer à $\mathbf Y_{n+1}$, on garde, dans cet ordre, les deuxième et troisième composantes ; d’où les deux premières lignes de la matrice ci-dessous. Il reste à calculer $y_{n+3}$. Le coefficient de $y_n$ se place dans la **première** colonne de la dernière ligne :
$$M_n=\begin{pmatrix}
0&1&0\\
0&0&1\\
-r_{n+3}&-q_{n+3}&-p_{n+3}
\end{pmatrix}.$$
En notant $e_3=(0,0,1)^{\mathsf T}$, les deux premières lignes de $\mathbf Y_{n+1}=M_n\mathbf Y_n+x_{n+3}e_3$ sont toujours satisfaites. La troisième s’écrit
$$y_{n+3}=-r_{n+3}y_n-q_{n+3}y_{n+1}-p_{n+3}y_{n+2}+x_{n+3}.$$
Cela prouve **l’équivalence** : la formulation vectorielle n’ajoute aucune contrainte à la récurrence.

### Q20
> [!INDICATION]
> Utiliser la colonne qui ne contient qu’un seul coefficient susceptible d’être non nul en dehors des deux lignes de décalage.

#### Solution

Développons suivant la première colonne. Son seul terme non nul est en position $(3,1)$ ; son cofacteur est $+1$ puisque le mineur restant est l’identité d’ordre deux. Ainsi
$$\boxed{\det M_n=-r_{n+3}\ne0.}$$
L’hypothèse sur $r$ assure donc l’inversibilité à chaque rang.

> [!METHODE]
> La récurrence se résout vers l’avant parce que le coefficient de $y_{n+3}$ vaut $1$. Elle peut aussi se résoudre vers l’arrière, à entrée connue, précisément parce que le coefficient de $y_n$ n’est pas nul.

### Q21
> [!INDICATION]
> Appliquer la traduction matricielle de Q19 aux trois suites de la base. Quel second membre figure dans leur équation de définition ?

#### Solution

Pour $a\in\mathcal H$, la dernière composante de l’état au rang $n+1$ vaut
$$a_{n+3}=-r_{n+3}a_n-q_{n+3}a_{n+1}-p_{n+3}a_{n+2}.$$
Avec les deux simples décalages, cela donne $\mathbf A_{n+1}=M_n\mathbf A_n$. La même récurrence homogène vaut pour $b$ et $c$, d’où $\mathbf B_{n+1}=M_n\mathbf B_n$ et $\mathbf C_{n+1}=M_n\mathbf C_n$. Il n’est pas nécessaire que les premiers termes de ces suites soient nuls.

### Q22
> [!INDICATION]
> Commencer au rang zéro à l’aide de Q18. Chercher ensuite quelle application transporte simultanément les trois colonnes d’un rang au suivant.

#### Solution

Puisque $\psi$ est un isomorphisme, elle envoie la base $(a,b,c)$ de $\mathcal H$ sur une base de $\mathbb R^3$. En écrivant les triplets sous forme de colonnes, cette base est exactement $(\mathbf A_0,\mathbf B_0,\mathbf C_0)$.

Notons $W_n$ la matrice de ces trois colonnes au rang $n$. Q21 s’écrit en une seule relation :
$$W_{n+1}=M_nW_n.$$
La matrice $W_0$ est inversible d’après l’initialisation. Si $W_n$ est inversible, Q20 montre que le produit $M_nW_n$ l’est aussi. La récurrence prouve que **les colonnes de $W_n$ forment une base** de $\mathcal M_{3,1}(\mathbb R)$ pour tout $n$.

### Q23
> [!INDICATION]
> Fixer provisoirement un rang $n$. Utiliser la caractérisation d’une base par l’existence et l’unicité des coordonnées de tout vecteur.

#### Solution

Au rang fixé, $\mathbf Y_n$ est un vecteur de $\mathcal M_{3,1}(\mathbb R)$. Il possède donc un unique triplet de coordonnées dans la base de Q22. Appelons-le $(u_n,v_n,w_n)$. En faisant varier $n$, on définit ainsi trois suites et, pour chacune des colonnes d’état,
$$\boxed{\mathbf Y_n=u_n\mathbf A_n+v_n\mathbf B_n+w_n\mathbf C_n.}$$

> [!METHODE]
> Pour une solution homogène, les mêmes constantes à tous les rangs peuvent convenir. Pour une solution avec entrée, laisser les coordonnées varier : ce sont leurs **différences** que l’équation va déterminer.

### Q24
> [!INDICATION]
> Dans la récurrence vectorielle, comparer les coordonnées de $\mathbf Y_{n+1}$ à celles de $M_n\mathbf Y_n$. Il faut exprimer les deux colonnes dans la base du **même rang**.

#### Solution

Avec $K_n=(u_n,v_n,w_n)^{\mathsf T}$, on a $\mathbf Y_n=W_nK_n$. Par Q21, l’image de la base au rang $n$ est exactement la base au rang $n+1$. Ainsi
$$M_n\mathbf Y_n=W_{n+1}K_n.$$
Or la colonne d’état suivante s’écrit $\mathbf Y_{n+1}=W_{n+1}K_{n+1}$. Par soustraction, la récurrence de Q19 devient
$$W_{n+1}(K_{n+1}-K_n)=x_{n+3}e_3.$$
En développant suivant les colonnes de $W_{n+1}$, on obtient
$$\boxed{[\Delta u]_n\mathbf A_{n+1}+[\Delta v]_n\mathbf B_{n+1}+[\Delta w]_n\mathbf C_{n+1}=x_{n+3}e_3.}$$

### Q25
> [!INDICATION]
> L’équation de Q24 est un système linéaire en trois différences. Quelle colonne de la matrice inverse intervient quand le second membre est porté par $e_3$ ?

#### Solution

À gauche de Q24, la matrice du système est $W_{n+1}$, inversible par Q22. Par multiplication à gauche par son inverse,
$$\begin{pmatrix}[\Delta u]_n\\[\Delta v]_n\\[\Delta w]_n\end{pmatrix}
=x_{n+3}W_{n+1}^{-1}e_3.$$
Les trois différences s’obtiennent en lisant, de haut en bas, **la troisième colonne de $W_{n+1}^{-1}$**, puis en la multipliant par $x_{n+3}$. Pour un calcul à la main, résoudre le système avec ce second membre évite de calculer toute l’inverse.

### Q26
> [!INDICATION]
> Séparer trois tâches : initialiser les coordonnées, les mettre à jour à l’aide de leurs accroissements, puis revenir à une valeur scalaire du signal.

#### Solution

1. **Initialisation.** Calculer les premiers termes de sortie par les trois premières lignes de (II.1) :
   $$\begin{aligned}
   y_0&=x_0,\\
   y_1&=x_1-p_1y_0,\\
   y_2&=x_2-p_2y_1-q_2y_0.
   \end{aligned}$$
   Former $\mathbf Y_0$ et résoudre $W_0K_0=\mathbf Y_0$.
2. **Évolution des coordonnées.** Pour chaque $k$, résoudre $W_{k+1}D_k=x_{k+3}e_3$. Par Q25, $D_k=K_{k+1}-K_k$. La sommation télescopique donne donc
   $$K_n=W_0^{-1}\mathbf Y_0+\sum_{k=0}^{n-1}x_{k+3}W_{k+1}^{-1}e_3.$$
3. **Lecture de la sortie.** Former $W_nK_n$. Seule sa première composante est demandée :
   $$\boxed{y_n=a_nu_n+b_nv_n+c_nw_n.}$$

> [!PIEGE]
> Le triplet $(y_0,y_1,y_2)$ est donné dans la base canonique. Ce n’est pas en général le triplet $(u_0,v_0,w_0)$ : oublier le système initial introduit une erreur homogène qui persiste dans toute la sortie.

## II.C — Exemple de mise en œuvre de cette méthode algébrique pour un signal d’entrée de type rampe

### Q27
> [!INDICATION]
> Partir de la somme des puissances de $q$. Quelle opération fait descendre un exposant $k$ devant $q^{k-1}$ ?

#### Solution

Pour $q\ne1$, la somme géométrique finie est
$$G_n(q)=\sum_{k=0}^{n}q^k=\frac{q^{n+1}-1}{q-1}.$$
Sa dérivée s’obtient terme à terme puisqu’il s’agit d’une somme finie. Pour retrouver la puissance $k$ après dérivation, on multiplie par $q$ :
$$\begin{aligned}
\sum_{k=1}^{n}kq^k
&=qG'_n(q)\\
&=q\frac{(n+1)q^n(q-1)-(q^{n+1}-1)}{(q-1)^2}\\
&=\frac{q\big(nq^{n+1}-(n+1)q^n+1\big)}{(q-1)^2}.
\end{aligned}$$
Le calcul ne fait intervenir aucune division par $q$ ; en particulier il couvre $q=0$.

### Q28
> [!INDICATION]
> Pour l’appartenance à $\mathcal H$, substituer une suite géométrique dans la récurrence. Pour la liberté, il suffit de regarder trois rangs bien choisis.

#### Solution

La substitution de $y_n=r^n$ donne $r^n(r^3-7r+6)$ au membre de gauche. Or
$$r^3-7r+6=(r-1)(r+3)(r-2).$$
Les trois suites proposées sont donc des solutions homogènes. Regardons leurs images par l’isomorphisme des valeurs initiales :
$$W_0=\begin{pmatrix}1&1&1\\1&-3&2\\1&9&4\end{pmatrix}.$$
Soustraire la première ligne à chacune des deux suivantes ramène le calcul du déterminant à celui de
$$\begin{pmatrix}-4&1\\8&3\end{pmatrix}.$$
Le déterminant est $-20$, non nul. Les trois colonnes initiales sont libres ; il en est donc de même des trois suites. Comme Q18 donne la dimension trois pour cette récurrence, **$(a,b,c)$ est une base de $\mathcal H$.**

### Q29
> [!INDICATION]
> Absorber dans les inconnues le facteur commun à chaque colonne. On peut alors éliminer la première inconnue sans manipuler de grandes puissances.

#### Solution

Posons $B=(-3)^{n+1}\beta$ et $C=2^{n+1}\gamma$. Ce changement est réversible. D’une ligne à la suivante, le coefficient de $B$ est multiplié par $-3$, celui de $C$ par $2$. Le système s’écrit
$$\begin{cases}
\alpha+B+C=0,\\
\alpha-3B+2C=0,\\
\alpha+9B+4C=n+3.
\end{cases}$$
En retranchant la première ligne à la deuxième on trouve $-4B+C=0$. En retranchant la première à la troisième on trouve $8B+3C=n+3$. On en déduit $B=(n+3)/20$, puis $C=4B$ et $\alpha=-5B$. On revient aux inconnues d’origine :
$$\boxed{(\alpha,\beta,\gamma)=\left(-\frac{n+3}{4},\ \frac{n+3}{20(-3)^{n+1}},\ \frac{n+3}{5\cdot2^{n+1}}\right).}$$
Les opérations étant réversibles, cette solution est unique.

### Q30
> [!INDICATION]
> La matrice de Q29 n’est pas $W_0$. Identifier séparément le système qui donne les coordonnées initiales et celui qui donne leur accroissement au rang $n$.

> [!INDICATION]
> Pour sommer les accroissements des deux dernières coordonnées, prendre $j=k+1$. Il reste une somme de $(j+2)q^j$, à séparer en une somme de Q27 et une somme géométrique.

#### Solution

**Initialisation.** L’état initial est $(0,1,2)^{\mathsf T}$. Dans le système $W_0K_0=\mathbf Y_0$, soustraire la première ligne aux deux autres donne
$$\begin{cases}
-4v_0+w_0=1,\\
8v_0+3w_0=2.
\end{cases}$$
Il vient $v_0=-1/20$ et $w_0=4/5$. La première ligne impose alors $u_0=-3/4$.

**Sommation.** Le second membre de la récurrence est $n+3$. Q29 résout donc exactement le système de Q25 au rang $n$ : ses inconnues sont les différences de $u,v,w$. Pour $u$, on obtient
$$\begin{aligned}
u_n&=-\frac34-\frac14\sum_{k=0}^{n-1}(k+3)\\
&=-\frac{(n+2)(n+3)}8.
\end{aligned}$$
Pour les deux autres coordonnées, posons $S_n(q)=\sum_{j=1}^{n}(j+2)q^j$, avec $S_0(q)=0$. Le changement $j=k+1$ donne
$$\begin{aligned}
v_n&=-\frac1{20}+\frac1{20}S_n(-1/3),\\
w_n&=\frac45+\frac15 S_n(1/2).
\end{aligned}$$
En ajoutant $2\sum_{j=1}^{n}q^j$ à la formule de Q27, on trouve
$$S_n(q)=\frac{q(3-2q)-q^{n+1}\big((n+3)-(n+2)q\big)}{(1-q)^2}.$$
Ses deux valeurs utiles sont
$$\begin{aligned}
S_n(-1/3)&=-\frac{11}{16}+\frac{4n+11}{16}(-1/3)^n,\\
S_n(1/2)&=4-\frac{n+4}{2^n}.
\end{aligned}$$

**Retour au signal.** Multiplions $v_n$ par $(-3)^n$ et $w_n$ par $2^n$ avant de regrouper :
$$\begin{aligned}
(-3)^nv_n&=-\frac{27}{320}(-3)^n+\frac{4n+11}{320},\\
2^nw_n&=\frac85\,2^n-\frac{n+4}{5}.
\end{aligned}$$
En ajoutant $u_n$, conformément à Q26, on obtient
$$\boxed{y_n=\frac{512\cdot2^n-27(-3)^n-40n^2-260n-485}{320}.}$$

> [!METHODE]
> Contrôle court de ce calcul long : l’opérateur $L$ de la récurrence annule les deux modes exponentiels et les constantes. Appliqué aux suites $n\mapsto n$ et $n\mapsto n^2$, il donne respectivement $-4$ et $-8n+2$. La partie polynomiale de la réponse donne donc bien $n+3$ sous l’action de $L$ ; les valeurs aux rangs $0,1,2$ sont $0,1,2$.

## II.D — Méthode analytique de calcul d’un signal de sortie

**Rappel de cours.** Dans le disque ouvert de convergence d’une série entière, sa somme détermine ses coefficients de manière unique. La transformation en Z utilise la variable inverse : le disque en $s=1/z$ devient l’extérieur d’un disque en $z$.

### Q31
> [!INDICATION]
> Ramener l’égalité de deux transformées pour $|z|$ grand à une égalité de séries entières au voisinage de zéro.

#### Solution

Notons $F_u(s)=\sum_{n\geq0}u_ns^n$ et de même $F_v$. Les deux rayons sont strictement positifs puisque les transformées existent. Pour $0<|s|<\min(\rho_u,\rho_v)$, le nombre $1/s$ appartient aux deux domaines de transformation et
$$F_u(s)=U(1/s)=V(1/s)=F_v(s).$$
Les deux sommes sont continues à l’origine, donc égales aussi en zéro. L’unicité des coefficients d’une série entière donne **$u_n=v_n$ à chaque indice**. On peut, par exemple, obtenir le coefficient d’indice $n$ en prenant la dérivée d’ordre $n$ en zéro sur l’axe réel et en divisant par $n!$.

### Q32
> [!INDICATION]
> Comparer les sommes partielles en multipliant la série décalée par la variable. Il n’est pas nécessaire que les quotients de coefficients soient définis ou aient une limite.

#### Solution

Pour tout $s\ne0$ et tout $m\geq0$, on a
$$s\sum_{n=0}^m u_{n+1}s^n=\sum_{j=0}^{m+1}u_js^j-u_0.$$
Passer de la somme partielle de droite à celle de gauche ne demande que de retrancher une constante à la somme initiale. Le facteur $s$ est fixe et non nul. Ainsi les deux séries convergent pour les mêmes $s\ne0$. Elles convergent toutes deux à l’origine, si bien que leurs rayons coïncident :
$$\boxed{\rho_{\tau(u)}=\rho_u.}$$
Cette preuve couvre aussi une suite à support fini, dont le rayon est infini.

### Q33
> [!INDICATION]
> Bien distinguer les deux variables : calculer le rayon pour $\sum u_ns^n$, puis seulement remplacer $s$ par $1/z$.

#### Solution

Ici $u_ns^n=(-2s)^n$. C’est le terme général d’une série géométrique convergente exactement pour $2|s|<1$, de somme $1/(1+2s)$. Donc $\rho_u=1/2$. Dans la variable de la transformée, la condition devient $|z|>2$ et
$$\boxed{U(z)=\frac{1}{1+2/z}=\frac{z}{z+2}\qquad(|z|>2).}$$

> [!PIEGE]
> Une expression rationnelle peut être définie en dehors du domaine de la série qui l’a fournie. Par exemple, la fraction de Q33 a une valeur en $z=1$, mais la série de la transformée n’y converge pas.

## II.E — Exemple de mise en œuvre de la méthode analytique pour un signal d’entrée exponentiel

### Q34
> [!INDICATION]
> Partir de la définition de la transformée de la suite décalée. Changer d’indice pour retrouver une somme portant sur $y_j$ ; vérifier à quel rang elle commence.

#### Solution

La suite $\tau^k(y)$ a pour terme d’indice $n$ le terme $y_{n+k}$. En appliquant Q32 $k$ fois, on sait que sa transformée existe et se calcule sur $\mathcal D_y$. Pour $z$ dans ce domaine,
$$\begin{aligned}
Y_{\tau^k}(z)
&=\sum_{n=0}^{\infty}y_{n+k}z^{-n}\\
&=\sum_{j=k}^{\infty}y_jz^{k-j}\\
&=z^k\left(Y(z)-\sum_{j=0}^{k-1}y_jz^{-j}\right).
\end{aligned}$$
En distribuant le facteur $z^k$, on retrouve la formule
$$\boxed{Y_{\tau^k}(z)=z^kY(z)-\sum_{j=0}^{k-1}y_jz^{k-j}.}$$

> [!METHODE]
> Un décalage vers les indices plus grands élimine des termes initiaux. Dans une transformée qui commence au rang zéro, ces termes réapparaissent sous forme d’un polynôme correctif.

### Q35
> [!INDICATION]
> Lire la combinaison de suites directement dans la dernière ligne de la récurrence. Écrire ensuite les trois transformées décalées, sans supprimer les valeurs initiales.

> [!INDICATION]
> Avant de diviser, factoriser le polynôme qui multiplie $Y$. Une simplification avec le numérateur est possible.

#### Solution

Au rang $n$, la combinaison demandée est $y_{n+3}+y_{n+2}-y_{n+1}-y_n$, soit $(-2)^n$. Donc
$$\tau^3(y)+\tau^2(y)-\tau(y)-y=\big((-2)^n\big)_{n\geq0}.$$
Sur $\mathcal D_y$, les quatre séries du membre de gauche convergent absolument. En les combinant terme à terme, on obtient une série géométrique de raison $-2/z$ : nécessairement $|z|>2$, et sa somme est donnée par Q33.

Employons les trois valeurs $y_0=0$, $y_1=-1$, $y_2=-1$. Les corrections de Q34 sont particulièrement importantes pour les décalages de deux et trois rangs :
$$\begin{aligned}
Y_{\tau}(z)&=zY(z),\\
Y_{\tau^2}(z)&=z^2Y(z)+z,\\
Y_{\tau^3}(z)&=z^3Y(z)+z^2+z.
\end{aligned}$$
La relation entre les transformées donne alors
$$(z^3+z^2-z-1)Y(z)+z^2+2z=\frac{z}{z+2}.$$
Le coefficient de $Y(z)$ se factorise en $(z-1)(z+1)^2$. Quant au membre de droite après soustraction des corrections, il vaut
$$\begin{aligned}
\frac{z}{z+2}-z(z+2)
&=\frac{z\big(1-(z+2)^2\big)}{z+2}\\
&=-\frac{z(z+1)(z+3)}{z+2}.
\end{aligned}$$
Sur le domaine considéré, aucun des facteurs par lesquels on divise n’est nul. Après simplification d’un facteur $z+1$,
$$\boxed{Y(z)=\frac{-z(z+3)}{(z-1)(z+1)(z+2)}.}$$

### Q36
> [!INDICATION]
> Faire disparaître les dénominateurs avant d’évaluer aux trois valeurs interdites de la fraction. À chacune de ces valeurs, deux termes doivent s’annuler.

#### Solution

L’identité recherchée équivaut à l’identité polynomiale
$$-z(z+3)=\alpha(z-1)(z+2)+\beta(z-1)(z+1)+\gamma(z+1)(z+2).$$
En $-1$, le membre de gauche vaut $2$ et le seul terme restant à droite est $-2\alpha$. En $-2$, on obtient $2=3\beta$. Enfin, en $1$, on obtient $-4=6\gamma$. Ces valeurs donnent
$$\boxed{(\alpha,\beta,\gamma)=\left(-1,\tfrac23,-\tfrac23\right).}$$
Réciproquement, pour ce triplet, la différence des deux polynômes, de degré au plus deux, possède trois racines distinctes : elle est nulle. Cela justifie la décomposition sur tout le domaine demandé.

### Q37
> [!INDICATION]
> Identifier la raison d’une série géométrique dont le premier terme est $1$. Pour le rayon, raisonner en module.

#### Solution

Les sommes partielles des puissances de $cz$ tendent vers $1/(1-cz)$ dès que $|cz|<1$. On en déduit le développement en zéro
$$\boxed{\frac{1}{1-cz}=\sum_{n=0}^{\infty}c^nz^n,\qquad |z|<\frac1{|c|}.}$$
Comme $c\ne0$, le cercle $|z|=1/|c|$ est bien défini : sur ce cercle, les termes ont pour module $1$ et ne tendent pas vers zéro. Le rayon est donc exactement $1/|c|$.

### Q38
> [!INDICATION]
> Pour un développement valable à grand $|z|$, mettre $z$ en facteur au dénominateur. Quelle variable est alors petite ?

#### Solution

Pour $|z|>|c|$, on a $z\ne0$ et $|-c/z|<1$. Le signe du paramètre dans la série géométrique est celui de $-c$ :
$$\begin{aligned}
\frac{1}{z+c}
&=\frac1z\frac{1}{1-(-c/z)}\\
&=\frac1z\sum_{n=0}^{\infty}(-c/z)^n\\
&=\sum_{n=0}^{\infty}(-c)^nz^{-(n+1)}.
\end{aligned}$$
Le facteur $1/z$ explique pourquoi le premier terme est en $z^{-1}$, non en $z^0$.

### Q39
> [!INDICATION]
> Plutôt que de compter sur les changements de signe, majorer séparément les trois contributions et comparer leurs raisons géométriques à $1$.

#### Solution

Soit $r=|z|>2$. Par inégalité triangulaire,
$$\begin{aligned}
\left|\left((-1)^n-\frac{(-2)^n}{3}-\frac23\right)z^{-(n+1)}\right|
&\leq\left(1+\frac{2^n}{3}+\frac23\right)r^{-(n+1)}\\
&=\frac{5}{3r}\left(\frac1r\right)^n+\frac{1}{3r}\left(\frac2r\right)^n.
\end{aligned}$$
Les deux séries à droite convergent car $1/r<1$ et $2/r<1$. On obtient donc la **convergence absolue**, plus forte que la convergence demandée. Cette preuve n’utilise aucune hypothèse sur la suite $y$.

### Q40
> [!INDICATION]
> Développer séparément les trois fractions de Q36 avec Q38. Pour lire $y_n$, chercher le coefficient de $z^{-n}$, et non celui de $z^{-(n+1)}$.

> [!INDICATION]
> L’existence de la transformée n’était supposée que pour Q34–Q35. Pour lever l’hypothèse, chercher dans la récurrence une majoration géométrique des $|y_n|$, ou vérifier la suite candidate dans le problème initial.

#### Solution

**Existence de la transformée.** Aux rangs $j=0,1,2$, on a $|y_j|\leq 2^j$. Si la borne vaut aux rangs $n,n+1,n+2$, la récurrence donne
$$\begin{aligned}
|y_{n+3}|&\leq 2^n+|y_{n+2}|+|y_{n+1}|+|y_n|\\
&\leq 2^n(1+4+2+1)=2^{n+3}.
\end{aligned}$$
La borne vaut donc à tout rang et assure la convergence absolue de $\sum y_nz^{-n}$ pour $|z|>2$. On peut effectivement appliquer Q35 sur cet ensemble.

**Identification.** La décomposition de Q36 est
$$Y(z)=-\frac{1}{z+1}+\frac{2}{3(z+2)}-\frac{2}{3(z-1)}.$$
Pour $|z|>2$, les trois développements de Q38 y sont simultanément valables. On trouve
$$Y(z)=\sum_{m=0}^{\infty}\left(-(-1)^m+\frac23(-2)^m-\frac23\right)z^{-(m+1)}.$$
En tant que série en $1/z$, cette expression n’a pas de terme constant : $y_0=0$. Pour $n\geq1$, l’unicité des coefficients oblige à prendre $m=n-1$, d’où
$$\begin{aligned}
y_n&=-(-1)^{n-1}+\frac23(-2)^{n-1}-\frac23\\
&=(-1)^n-\frac13(-2)^n-\frac23.
\end{aligned}$$
En $n=0$, la seconde ligne vaut aussi $0$. Le résultat à tous les rangs est donc
$$\boxed{y_n=(-1)^n-\frac{(-2)^n}{3}-\frac23.}$$

> [!METHODE]
> Vérification indépendante : sur une suite de raison $r$, l’opérateur de la récurrence multiplie $r^n$ par $(r-1)(r+1)^2$. Les termes de raisons $1$ et $-1$ disparaissent. Pour $r=-2$, le multiplicateur vaut $-3$ : le coefficient $-1/3$ produit exactement l’entrée $(-2)^n$. Les trois premiers termes sont bien $0,-1,-1$.

## Bilan

- **Reconstruire à partir d’accroissements.** La primitive continue a une constante d’intégration ; son analogue discret a une valeur initiale et une somme allant jusqu’à $n-1$. C’est le même calcul télescopique qui sert en Q9 et en Q26.
- **Choisir la quantité à maintenir fixe dans une limite.** En Q13, c’est le temps $t$ qui a un sens dans les deux modèles. La partie entière permet de choisir un indice qui dépend de la grille avec une erreur en temps inférieure à un pas.
- **Exploiter les valeurs initiales en algèbre linéaire.** Trois valeurs déterminent une solution homogène ; une matrice inversible transporte ces triplets sans perdre leur indépendance. Pour traiter une entrée, on fait varier les coordonnées, non les suites de base.
- **Inverser une transformée en Z.** Vérifier un domaine commun de convergence, décomposer la fraction, puis lire les puissances de $1/z$. Deux contrôles peu coûteux détectent bien des erreurs : retrouver les premiers termes et appliquer le polynôme caractéristique aux modes de la réponse.
