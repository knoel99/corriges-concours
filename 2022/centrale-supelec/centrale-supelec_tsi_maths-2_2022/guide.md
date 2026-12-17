# Centrale-Supélec TSI — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9ad27fdda937514d38fa1f35ef77ae63caa67f48#diff-d7978191c8b648152465545cb08c950112d150df4baa77d3a33c478414602512) |

## Présentation du sujet

Comment reconstruire $N$ valeurs d'un signal à partir de ses fréquences, et comment le faire sans calculer $N$ sommes indépendantes de longueur $N$ ? Ce sont les deux fils directeurs de cette épreuve de 4 heures (calculatrice autorisée). Elle comporte 43 questions en cinq parties :

- **I, Q1 à Q11.** Les racines de l'unité fournissent une identité de sommation. Pour un signal continu, Parseval puis une intégration par parties relient la décroissance des coefficients de Fourier à la régularité.
- **II, Q12 à Q25.** Une matrice décale cycliquement les coordonnées. Sa diagonalisation donne, dans une même base, celle de toutes les matrices circulantes.
- **III, Q26 à Q32.** Les sommes de Riemann justifient l'échantillonnage à fréquence fixée. La matrice de la partie II permet ensuite d'inverser la TFD. La réalité des données économise une partie des calculs.
- **IV, Q33 à Q37.** On sépare les indices pairs des indices impairs. L'enjeu est d'utiliser deux fois les résultats de demi-taille sans les calculer deux fois.
- **V, Q38 à Q43.** La périodicité justifie un changement d'indice dans la convolution. On peut alors choisir entre un calcul direct et un calcul par TFD.

**Organisation possible.** Réserver 35 minutes à I, 70 à II, 50 à III, 35 à IV et 35 à V, ce qui laisse 15 minutes de vérification. Les questions de cours de I, la lecture des colonnes en Q21–Q23 et les calculs de Q38–Q41 sont abordables indépendamment d'une bonne partie du reste. Les difficultés les plus localisées sont le signe d'un angle en Q12, les indices en Q18 et le décompte des facteurs égaux à $1$ en Q28–Q32. Pour la relecture, contrôler en priorité la fréquence zéro, le signe des exponentielles et la place de $1/N$.

## Partie I — Première partie

On fixe $\omega=e^{2i\pi/N}$. Les calculs de I.A sont finis ; dans I.B, il s'agit de séries et de limites. Il faudra distinguer la convergence d'une série de la convergence vers zéro de ses termes.

### I.A — Calculs préliminaires

### Q1
> [!INDICATION]
> Écrire un complexe non nul sous forme polaire. Qu'imposent séparément le module et l'argument de sa puissance $N$-ième ?

#### Solution

Zéro n'est pas solution. Pour $z=\rho e^{i\theta}$ avec $\rho>0$, la condition sur le module est $\rho^N=1$, donc $\rho=1$. Pour l'argument, il faut et il suffit que $N\theta$ soit un multiple entier de $2\pi$. On obtient les nombres $e^{2i\pi k/N}$.

Ajouter $N$ à $k$ ne change pas le nombre et deux indices distincts entre $0$ et $N-1$ donnent des arguments distincts modulo $2\pi$. Il y a donc exactement $N$ solutions :

$$\boxed{1,\ \omega,\ \omega^2,\ \ldots,\ \omega^{N-1}}$$

### Q2
> [!INDICATION]
> Revenir à l'exponentielle qui définit $\omega$, sans supposer que $j$ est positif.

#### Solution

Le nombre $\omega^j$ est l'exponentielle de $2i\pi j/N$. Il vaut $1$ si et seulement si $2\pi j/N$ est un multiple de $2\pi$. **Les indices cherchés sont donc les multiples de $N$ dans $\mathbb Z$.** Cela inclut zéro et les multiples négatifs.

> [!METHODE]
> Pour comparer $\omega^a$ et $\omega^b$, passer au quotient. La question devient alors une condition de divisibilité sur la différence $a-b$.

### Q3
> [!INDICATION]
> Quelle identité relie un complexe, son conjugué et le carré de son module ?

#### Solution

Posons $w=\omega^k$. Comme $|w|=1$, l'identité $w\bar w=|w|^2$ montre que $\bar w$ est l'inverse de $w$. La conjugaison étant compatible avec les produits,

$$\boxed{\begin{aligned}
\omega^{-k}&=\overline{\omega^k}\\
&=\bar\omega^{\,k}
\end{aligned}}$$

### Q4
> [!INDICATION]
> Multiplier la somme par sa raison et soustraire. Examiner séparément le cas où l'on ne peut pas diviser.

#### Solution

Soit $S=1+q+\cdots+q^{N-1}$. La somme $qS$ contient les puissances de $1$ à $N$ de $q$. En faisant $S-qS$, seuls restent le premier terme de $S$ et l'opposé du dernier de $qS$. On a donc $(1-q)S=1-q^N$.

- Pour $q\ne1$, **$S=(1-q^N)/(1-q)$**.
- Pour $q=1$, chaque terme vaut $1$ : **$S=N$**.

### Q5
> [!INDICATION]
> Appliquer Q4, mais vérifier la raison de la somme avant de simplifier son numérateur.

#### Solution

La raison est $q=\omega^r$. Sa puissance $N$-ième vaut toujours $1$. Pour $r=0$, la raison elle-même vaut $1$ et la somme vaut $N$. Pour $1\leq r\leq N-1$, elle n'est pas égale à $1$ d'après Q2 : la formule du quotient donne zéro. Le même raisonnement s'applique à $-(N-1)\leq r\leq-1$.

On peut retenir la version valable pour tout $r\in\mathbb Z$ :

$$\sum_{n=0}^{N-1}\omega^{rn}=
\begin{cases}
N,&N\mid r,\\
0,&N\nmid r.
\end{cases}$$

> [!PIEGE]
> Un numérateur nul ne suffit pas pour conclure que la somme est nulle : lorsque la raison vaut $1$, le dénominateur du quotient est nul lui aussi. C'est précisément ce cas qui produira la diagonale en Q20.

### I.B — Comportement asymptotique des coefficients de Fourier

### Q6
> [!INDICATION]
> Développer l'exponentielle par la formule d'Euler. Comparer les coefficients des intégrales avec les facteurs de normalisation du sujet.

#### Solution

Fixons d'abord $k>0$. La partie réelle de l'intégrale de $f(t)e^{-ikt}$ divisée par $2\pi$ est $a_k(f)/2$ ; sa partie imaginaire est $-b_k(f)/2$. C'est donc $c_k(f)$. À l'indice opposé, le cosinus ne change pas et le sinus change de signe, ce qui donne exactement $c_{-k}(f)$.

Pour $k=0$, l'exponentielle est constante égale à $1$. On retrouve la moyenne de $f$, que le sujet note $a_0(f)$, sans facteur supplémentaire. L'écriture unifiée est

$$\boxed{c_k(f)=\frac{1}{2\pi}\int_0^{2\pi}f(t)e^{-ikt}\,dt\qquad(k\in\mathbb Z)}$$

### Q7
> [!INDICATION]
> Énoncer l'identité d'énergie en vérifiant la convention choisie pour le terme constant. On peut la tester sur une fonction constante.

#### Solution

Pour une fonction réelle, continue et $2\pi$-périodique, **le théorème de Parseval** donne

$$\boxed{\frac{1}{2\pi}\int_0^{2\pi} f(t)^2\,dt
=a_0(f)^2+\frac12\sum_{k=1}^{\infty}\bigl(a_k(f)^2+b_k(f)^2\bigr)}$$

L'énoncé comprend la convergence de la série à droite. Le facteur $1/2$ porte sur les harmoniques non constantes : par exemple, la moyenne de $\cos^2(t)$ sur une période est $1/2$, tandis que celle du carré de la constante $1$ est $1$.

### Q8
> [!INDICATION]
> Utiliser le fait que $a_k$ et $b_k$ sont réels pour calculer les modules.

> [!INDICATION]
> Quelle propriété nécessaire du terme général d'une série convergente peut-on appliquer à Q7 ?

#### Solution

Pour chacun des deux signes, les carrés des parties réelle et imaginaire s'additionnent. Ainsi, pour $k>0$,

$$\boxed{|c_{\pm k}(f)|^2=\frac14\bigl(a_k(f)^2+b_k(f)^2\bigr)}$$

L'intégrale de Q7 est finie. La série de terme général $a_k(f)^2+b_k(f)^2$ converge donc, et ce terme général tend vers zéro. Le carré du module, puis le module lui-même, tendent vers zéro pour les deux signes. Par conséquent, **$c_k(f)\to0$ et $c_{-k}(f)\to0$ lorsque $k\to+\infty$.**

> [!METHODE]
> Pour montrer qu'une suite complexe tend vers zéro, il suffit de contrôler son module. Ici, aucune hypothèse sur la convergence ponctuelle de la série de Fourier n'est nécessaire.

### Q9
> [!INDICATION]
> Contrôler à la fois la continuité de la dérivée et son comportement sous une translation de $2\pi$.

#### Solution

L'hypothèse $f\in C^1$ assure que $f'$ est continue. En dérivant en $t$ l'égalité $f(t+2\pi)=f(t)$, on voit que $f'$ est encore $2\pi$-périodique. Elle appartient donc à l'espace des fonctions pour lesquelles les coefficients ont été définis. En particulier, les deux intégrandes $f'(t)\cos(kt)$ et $f'(t)\sin(kt)$ sont continus sur le segment d'intégration : **$a_k(f')$ et $b_k(f')$ existent**.

### Q10
> [!INDICATION]
> Dans chaque intégration par parties, prendre $f$ comme primitive de $f'$. Écrire les crochets avant de les simplifier.

> [!INDICATION]
> Pour passer des indices positifs aux indices négatifs, examiner les coefficients de deux indices opposés d'une fonction réelle.

#### Solution

La fonction $f$ et les fonctions trigonométriques en jeu sont de classe $C^1$. Dans l'intégration par parties de $a_k(f')$, le signe moins de la dérivée du cosinus compense celui de la formule.

$$\pi a_k(f')=[f(t)\cos(kt)]_0^{2\pi}+k\int_0^{2\pi}f(t)\sin(kt)\,dt.$$

Le crochet vaut $f(2\pi)-f(0)=0$. Pour le sinus, on obtient au contraire

$$\pi b_k(f')=[f(t)\sin(kt)]_0^{2\pi}-k\int_0^{2\pi}f(t)\cos(kt)\,dt.$$

Les deux valeurs du sinus aux bornes sont nulles. On a ainsi **$a_k(f')=kb_k(f)$ et $b_k(f')=-ka_k(f)$**. En reportant ces expressions dans $c_k(f')$ pour $k>0$, il vient

$$\begin{aligned}
c_k(f')&=\tfrac{k}{2}\bigl(b_k(f)+ia_k(f)\bigr)\\
&=ikc_k(f).
\end{aligned}$$

Enfin, pour toute fonction réelle $h$, on a $c_{-k}(h)=\overline{c_k(h)}$. Conjuguer la dernière relation remplace $i$ par $-i$ et donne donc le bon facteur à l'indice négatif. Ainsi

$$\boxed{c_k(f')=ikc_k(f)\qquad(k\in\mathbb Z^*)}$$

### Q11
> [!INDICATION]
> À quelle fonction faut-il maintenant appliquer Q8 ? Réécrire ensuite l'objectif sans utiliser la notation « petit $o$ ».

#### Solution

La fonction $f'$ satisfait les hypothèses de Q8. Donc $|c_k(f')|$ et $|c_{-k}(f')|$ tendent vers zéro. Or Q10 donne, pour $k>0$,

$$k|c_{\pm k}(f)|=|c_{\pm k}(f')|.$$

Cela signifie bien que le quotient de $|c_{\pm k}(f)|$ par $1/k$ tend vers zéro :

$$\boxed{|c_{\pm k}(f)|=o(1/k)}$$

> [!PIEGE]
> Majorer l'intégrale définissant $c_k(f')$ par une constante ne donnerait que $O(1/k)$ pour $c_k(f)$. Le petit $o$ vient de la **limite nulle** des coefficients de $f'$.

## Partie II — Diagonalisation des matrices circulantes

On commence par interpréter un décalage dans l'espace réel de dimension trois. Pour le cas général, il sera plus utile de reconnaître des colonnes géométriques, c'est-à-dire dont les composantes sont les puissances successives d'un même nombre.

### II.A — Étude du cas $N=3$

### Q12
> [!INDICATION]
> Lire l'image des trois vecteurs de base. Examiner ensuite l'orientation et les vecteurs fixes.

> [!INDICATION]
> Pour déterminer un angle signé, orienter d'abord l'axe, puis suivre un vecteur du plan orthogonal à cet axe.

#### Solution

Les colonnes de $G_3$ sont $e_3,e_1,e_2$ : elles sont orthonormées. La matrice est donc réelle orthogonale. Deux échanges de colonnes suffisent pour passer de $(e_3,e_1,e_2)$ à $(e_1,e_2,e_3)$. Chaque échange change le signe du déterminant, donc $\det G_3=1$. L'isométrie est directe et, puisqu'elle n'est pas l'identité, c'est une rotation.

Un point de coordonnées $(x,y,z)$ a pour image $(y,z,x)$. Il est fixe si et seulement si $x=y=z$. L'axe est donc la droite engendrée par $a=(1,1,1)$ ; orientons-la par $a$.

Prenons $v=(1,-1,0)$, dans le plan orthogonal à $a$. Son image est $w=(-1,0,1)$. Puisque $v\cdot w=-1$ et que leurs normes valent $\sqrt2$, le cosinus de l'angle est $-1/2$. Pour le signe, le produit vectoriel $v\times w=(-1,-1,-1)$ pointe dans le sens contraire à $a$ : le sinus est négatif. On obtient **la rotation d'axe orienté par $(1,1,1)$ et d'angle $-2\pi/3$ modulo $2\pi$**.

> [!PIEGE]
> La trace permet de trouver le cosinus, pas le signe du sinus. L'angle $+2\pi/3$ décrirait la même rotation si l'on orientait l'axe par $(-1,-1,-1)$.

### Q13
> [!INDICATION]
> Calculer $\det(XI_3-G_3)$. Avant de conclure à la diagonalisabilité, préciser dans quel corps se trouvent les racines.

#### Solution

La matrice dont il faut prendre le déterminant est

$$XI_3-G_3=\begin{pmatrix}X&-1&0\\0&X&-1\\-1&0&X\end{pmatrix}.$$

Le terme supérieur de la première colonne contribue pour $X^3$, le terme inférieur pour $-1$. Le polynôme caractéristique est donc **$X^3-1$**. Il se factorise en $(X-1)(X^2+X+1)$.

Sur $\mathbb C$, les racines $1$, $\eta=e^{2i\pi/3}$ et $\eta^2$ sont distinctes : on dispose de trois valeurs propres en dimension trois, d'où la diagonalisabilité. Sur $\mathbb R$, le facteur quadratique n'a pas de racine. Le polynôme caractéristique d'une matrice diagonale réelle serait scindé sur $\mathbb R$ : **la diagonalisation réelle est impossible**.

### Q14
> [!INDICATION]
> Écrire ce que devient le triplet $(x,y,z)$ quand son image est $\lambda(x,y,z)$. Essayer de fixer la première coordonnée.

#### Solution

L'équation propre se lit $y=\lambda x$, puis $z=\lambda y$, puis $x=\lambda z$. En choisissant $x=1$, on obtient la colonne de coordonnées $(1,\lambda,\lambda^2)$. La dernière équation est satisfaite pour chacune des racines de Q13.

En plaçant ces colonnes dans l'ordre $1,\eta,\eta^2$ et en utilisant $\eta^3=1$, on obtient

$$P_3=\begin{pmatrix}1&1&1\\1&\eta&\eta^2\\1&\eta^2&\eta\end{pmatrix}.$$

Dans le même ordre, on prend $D_3=\operatorname{diag}(1,\eta,\eta^2)$. Les colonnes de $P_3$ sont non nulles et associées à des valeurs propres distinctes, donc indépendantes. L'identité colonne par colonne $G_3P_3=P_3D_3$ devient

$$\boxed{G_3=P_3D_3P_3^{-1}}$$

### Q15
> [!INDICATION]
> Repérer les positions occupées par les $1$ dans $I_3$, dans $G_3$ et dans son carré.

#### Solution

L'identité porte les coefficients de la diagonale. La première ligne de $G_3$ est $(0,1,0)$ ; celle de $G_3^2$ est $(0,0,1)$, puisque l'on effectue le décalage deux fois. Les lignes suivantes sont leurs décalées circulaires. Ainsi

$$C(a_0,a_1,a_2)=a_0I_3+a_1G_3+a_2G_3^2.$$

Conjuguons cette égalité par $P_3$ en utilisant Q14 :

$$P_3^{-1}C(a_0,a_1,a_2)P_3=a_0I_3+a_1D_3+a_2D_3^2.$$

Le membre de droite est diagonal ; **la même base diagonalise toutes les matrices $C(a_0,a_1,a_2)$.**

> [!METHODE]
> Si $Av=\lambda v$, alors $A^mv=\lambda^m v$. Un polynôme en $A$ garde donc ses vecteurs propres et applique le polynôme aux valeurs propres. Il n'est pas nécessaire de recalculer un polynôme caractéristique.

### II.B — Étude du cas général

### Q16
> [!INDICATION]
> Dans $XI_N-G_N$, choisir une colonne qui donne deux mineurs triangulaires.

#### Solution

Développons suivant la première colonne. Elle porte $X$ en position $(1,1)$ et $-1$ en position $(N,1)$. Dans le premier mineur, il reste une matrice triangulaire supérieure de diagonale constante $X$ ; son déterminant vaut $X^{N-1}$. Dans le second, les coefficients $-1$ de l'ancienne surdiagonale forment maintenant la diagonale d'une matrice triangulaire inférieure. Son déterminant est $(-1)^{N-1}$.

Avec le signe du cofacteur de position $(N,1)$, la deuxième contribution est $(-1)(-1)^{N+1}(-1)^{N-1}=-1$. Finalement,

$$\boxed{\det(XI_N-G_N)=X^N-1}$$

### Q17
> [!INDICATION]
> Appliquer le critère de diagonalisation qui fait intervenir le nombre de valeurs propres distinctes.

#### Solution

Les racines trouvées en Q1 sont les $N$ racines du polynôme caractéristique de Q16. Elles sont toutes distinctes. On dispose donc de $N$ valeurs propres distinctes dans $\mathbb C$ en dimension $N$. **$G_N$ est diagonalisable sur $\mathbb C$.**

### Q18
> [!INDICATION]
> Écrire la colonne $C_k$ à partir de son premier terme et de sa raison. Que fait un décalage cyclique à cette liste ?

> [!INDICATION]
> Contrôler le numéro de la colonne associée à la valeur propre $1$ : les colonnes et les exposants ne sont pas numérotés à partir du même entier.

#### Solution

La première composante de $C_k$ est $1$, la deuxième est $\omega^{k-1}$. En posant $\lambda=\omega^{k-1}$, les suivantes sont les puissances de $\lambda$ jusqu'à $\lambda^{N-1}$. Le décalage par $G_N$ produit la liste de $\lambda$ à $\lambda^{N-1}$ suivie de $1$. Ce dernier terme est précisément $\lambda^N$ : toutes les composantes initiales ont donc été multipliées par $\lambda$.

$$\boxed{G_N C_k=\omega^{k-1}C_k}$$

Pour répondre à la question sur **$\omega^k$**, on choisit **$C_{k+1}$ si $1\leq k<N$**. Si $k=N$, on retrouve la valeur propre $1$ et l'on choisit **$C_1$**. Chacune de ces colonnes est non nulle puisque sa première composante vaut $1$.

### Q19
> [!INDICATION]
> Comparer les valeurs propres portées par les colonnes ; aucun calcul de déterminant n'est requis.

#### Solution

La colonne $C_1$ est associée à $1$ et la dernière, $C_N$, à $\omega^{N-1}$. Entre les deux, toutes les valeurs propres de Q1 apparaissent exactement une fois. Des vecteurs propres relatifs à des valeurs propres distinctes forment une famille libre. Il y a ici $N$ vecteurs en dimension $N$ : c'est une base, et **la matrice $P_N$ de ses colonnes est inversible**.

### Q20
> [!INDICATION]
> Calculer un coefficient du produit avec la matrice conjuguée plutôt que l'inverse par élimination.

> [!INDICATION]
> L'exposant obtenu dans la somme dépend d'une différence d'indices. Séparer la diagonale des autres positions.

#### Solution

Le coefficient de la ligne $r$ et de la colonne $s$ du produit se calcule en faisant varier un indice intermédiaire $h$ de $0$ à $N-1$ :

$$\begin{aligned}
(P_N\overline{P_N})_{rs}
&=\sum_{h=0}^{N-1}\omega^{(r-1)h}\omega^{-(s-1)h}\\
&=\sum_{h=0}^{N-1}\omega^{(r-s)h}.
\end{aligned}$$

Sur la diagonale, tous les termes valent $1$. Hors de la diagonale, $r-s$ est un entier non nul de module inférieur à $N$ : Q5 donne zéro. Le produit vaut donc $NI_N$, et sa conjugaison donne aussi $\overline{P_N}P_N=NI_N$. Par conséquent,

$$\boxed{P_N^{-1}=\frac{1}{N}\overline{P_N}}$$

> [!PIEGE]
> Sans la barre de conjugaison, on aurait l'exposant $(r+s-2)h$. Dans $P_N^2$, le coefficient vaut donc $N$ si $r+s-2$ est divisible par $N$, zéro sinon : ce n'est pas en général $NI_N$.

### Q21
> [!INDICATION]
> L'image de $e_j$ se lit dans une colonne, non dans une ligne.

#### Solution

La colonne $1$ a son unique $1$ à la dernière ligne, donc **$g(e_1)=e_N$**. Pour $2\leq j\leq N$, la colonne $j$ a son unique $1$ à la ligne $j-1$, d'où **$g(e_j)=e_{j-1}$**. C'est le sens du décalage sur les **indices des vecteurs de base**.

### Q22
> [!INDICATION]
> Reculer de $k$ positions en partant de $j$. Dans quel cas franchit-on la coupure entre $1$ et $N$ ?

#### Solution

Si $j>k$, les $k$ applications de $g$ diminuent simplement l'indice de $k$, sans rencontrer la coupure. Si $j\leq k$, après $j-1$ applications on est à $e_1$ ; la suivante donne $e_N$. Il reste alors $k-j$ applications, qui abaissent l'indice à $N-(k-j)$. On a montré

$$g^k(e_j)=\begin{cases}
e_{j-k},&j>k,\\
e_{N+j-k},&j\leq k.
\end{cases}$$

La borne $k<N$ garantit qu'il n'y a pas un deuxième passage par la coupure.

### Q23
> [!INDICATION]
> Chercher à quelle condition la colonne $j$ a son unique $1$ à la ligne $i$. Commencer par $i=1$.

#### Solution

D'après Q22, l'indice de l'image est le représentant de $j-k$ entre $1$ et $N$. La matrice $G_N^k$ a donc pour coefficient $(i,j)$ un $1$ exactement lorsque $j-i\equiv k\pmod N$. À la ligne $1$, cela place le $1$ en colonne $k+1$ ; passer à la ligne suivante décale sa position d'une colonne vers la droite, cycliquement.

Si $\delta_{mk}$ vaut $1$ pour $m=k$ et $0$ sinon, il vient

$$\boxed{G_N^k=C(\delta_{0k},\ldots,\delta_{N-1,k})}$$

Pour $k=0$, la condition devient $j=i$ et la formule redonne l'identité.

### Q24
> [!INDICATION]
> Décomposer la première ligne de la circulante sur les premières lignes des matrices de Q23.

> [!INDICATION]
> Appliquer ensuite la combinaison obtenue à une colonne de $P_N$. Cela détermine l'entrée diagonale sans aucun produit matriciel complet.

#### Solution

Une matrice circulante est entièrement définie par sa première ligne. Les matrices de Q23 placent chacune le coefficient $1$ à une seule position de cette ligne. En les pondérant par les coefficients voulus, on obtient

$$C(a_0,\ldots,a_{N-1})=\sum_{m=0}^{N-1}a_mG_N^m.$$

Introduisons $p(X)=\sum_{m=0}^{N-1}a_mX^m$. La colonne $C_k$ est propre pour $G_N$ avec la valeur propre $\omega^{k-1}$, et les colonnes forment une base par Q19. Dans cette base, $G_N$ est représentée par $D=\operatorname{diag}(1,\omega,\ldots,\omega^{N-1})$. Pour $m\geq0$, en calculant la puissance terme à terme sur la diagonale, on obtient

$$\begin{aligned}
P_N^{-1}G_N^mP_N&=D^m\\
&=\operatorname{diag}\bigl(1,\omega^m,\ldots,\omega^{(N-1)m}\bigr).
\end{aligned}$$

La circulante est représentée dans cette base par $p(D)$, dont le $k$-ième coefficient diagonal est $p(\omega^{k-1})$. D'où la diagonalisation

$$\boxed{C=P_N\operatorname{diag}\bigl(p(1),p(\omega),\ldots,p(\omega^{N-1})\bigr)P_N^{-1}}$$

La matrice de passage dont les colonnes décrivent la base propre dans la base canonique est **$P_N$**. Si l'on dispose des coordonnées canoniques d'un vecteur et que l'on cherche ses coordonnées propres, on les multiplie par **$P_N^{-1}$**.

> [!PIEGE]
> Il n'est pas nécessaire que les nombres $p(\omega^k)$ soient distincts. C'est l'indépendance des vecteurs de la base, déjà établie pour $G_N$, qui assure la diagonalisation de $C$.

### Q25
> [!INDICATION]
> Le déterminant varie-t-il lors d'un changement de base ? Quelle expression prend-il sur une matrice diagonale ?

#### Solution

Dans le déterminant du produit de Q24, les facteurs $\det P_N$ et $\det P_N^{-1}$ se compensent. Le déterminant restant est le produit des $N$ valeurs diagonales :

$$\boxed{\det C(a_0,\ldots,a_{N-1})=\prod_{k=0}^{N-1}\left(\sum_{m=0}^{N-1}a_m\omega^{km}\right)}$$

En particulier, si la somme des coefficients $a_m$ est nulle, le facteur $p(1)$ s'annule. Cela se contrôle directement : le vecteur dont toutes les composantes valent $1$ appartient alors au noyau.

## Partie III — Discrétisation et transformée de Fourier discrète

Il y a deux opérations de nature différente : **approcher** les coefficients d'un signal continu lorsque $N$ augmente, et **reconstruire exactement** un échantillon fixé à partir de $N$ valeurs transformées.

### III.A — Approximation des coefficients de Fourier

### Q26
> [!INDICATION]
> Mettre en évidence le pas de la subdivision de $[0,2\pi]$. Le facteur devant une somme de Riemann est ce pas, pas nécessairement le facteur écrit dans le sujet.

#### Solution

Le pas est $h=2\pi/N$ et les points retenus sont les extrémités gauches $nh$, pour $0\leq n<N$. Le théorème des sommes de Riemann affirme que, pour $F$ continue sur le segment, les sommes $h\sum_{n=0}^{N-1}F(nh)$ convergent vers l'intégrale de $F$ sur ce segment lorsque $N\to\infty$.

Pour la moyenne, le facteur $1/N$ s'écrit $h/(2\pi)$. En appliquant le théorème à $F=f$, on obtient la limite $a_0$. Pour $k>0$ **fixé**, les fonctions $t\mapsto f(t)\cos(kt)$ et $t\mapsto f(t)\sin(kt)$ sont continues. Leur somme de Riemann doit ici être divisée par $\pi$, puisque $2/N=h/\pi$. On obtient donc

$$\begin{aligned}
a'_0(N)&\longrightarrow a_0,\\
a'_k(N)&\longrightarrow a_k,\\
b'_k(N)&\longrightarrow b_k.
\end{aligned}$$

### Q27
> [!INDICATION]
> Pour chaque signe de l'indice, repérer la combinaison linéaire dont tous les termes ont une limite connue.

#### Solution

Pour $k>0$, on prend la demi-somme de $a'_k(N)$ et de $-ib'_k(N)$. Sa limite est $(a_k-ib_k)/2=c_k$. En prenant le signe opposé devant $i$, on obtient la limite $c_{-k}$. Enfin la fréquence nulle a été traitée directement en Q26. En conclusion,

$$\boxed{c'_k(N)\longrightarrow c_k\quad\text{pour tout }k\in\mathbb Z\text{ fixé}}$$

> [!PIEGE]
> Pour $k$ fixé, on garde la même fonction dans toutes les sommes de Riemann. Cette preuve n'affirme pas que l'approximation soit bonne pour toutes les fréquences simultanément, notamment si $k$ augmente avec $N$.

### III.B — Formule d'inversion

### Q28
> [!INDICATION]
> Compter séparément les additions d'une ligne et les produits qui y ont un coefficient différent de $1$.

> [!INDICATION]
> Chercher le plus petit indice positif pour lequel la phase vaut $1$. Que donne la division euclidienne de $n$ par cet indice ?

#### Solution

La formule directe calcule chaque $\widehat u_k$ par une somme de $N$ termes, soit $N-1$ additions. Le nombre total d'additions est donc **$N(N-1)$**.

Pour les produits, on cherche les indices $n$ tels que $\omega^{-kn}=1$. Par Q2, cela revient à demander $N\mid kn$. Soit $p_k$ le plus petit entier strictement positif vérifiant cette condition. Il existe puisque $N$ la vérifie.

Écrivons $n=qp_k+r$ avec $0\leq r<p_k$. Comme $kp_k$ est divisible par $N$, la condition équivaut à $N\mid kr$. Par le choix de $p_k$, elle est donc réalisée exactement lorsque $r=0$. Les indices cherchés sont les multiples de $p_k$. En particulier, $p_k$ divise $N$, et on compte $d_k=N/p_k$ multiples de $p_k$ entre $0$ et $N-1$, en incluant zéro.

L'entier $d_k$ divise $k$, puisque $kp_k$ est un multiple de $N=d_kp_k$. De plus, si $d$ est un diviseur commun positif de $k$ et $N$, alors $k(N/d)$ est un multiple de $N$. Donc $N/d$ est un multiple de $p_k$, ce qui donne $d\mid d_k$. Ainsi $d_k=\operatorname{pgcd}(k,N)$.

Avec $d_0=N$, le décompte direct, pour des données génériques, est donc

$$\begin{aligned}
M_N&=\sum_{k=0}^{N-1}(N-d_k) &&\text{multiplications},\\
A_N&=N(N-1)+M_N &&\text{opérations au total}.
\end{aligned}$$

Si l'on ne repère que la première ligne et la première colonne, on trouve **au plus $(N-1)^2$ multiplications**, donc au plus $(N-1)(2N-1)$ opérations. Ce majorant est atteint pour $N$ premier et des données génériques. Pour $N=4$, à la ligne $k=2$ les indices $n=0$ **et** $n=2$ donnent le facteur $1$.

Le décompte ne suppose aucune valeur spéciale des données. Si l'on connaît aussi des entrées $u_n=1$, il faut omettre les produits encore comptés sur leurs colonnes : en comptant par colonnes, le nombre de multiplications avec la seule exclusion des facteurs $1$ est $\sum_{0\leq n<N,\ u_n\ne1}(N-d_n)$.

### Q29
> [!INDICATION]
> Écrire une sortie comme produit d'une ligne par la colonne des données. Comparer le signe dans l'exponentielle avec celui des coefficients de $P_N$.

#### Solution

Rangeons les données dans une colonne $U$ commençant par $u_0$, et les sorties dans une colonne $\widehat U$ commençant par $\widehat u_0$. Le coefficient de ligne $k+1$ et de colonne $n+1$ de la matrice de transformation est $\omega^{-kn}$. C'est le conjugué du coefficient de $P_N$ : on a $\widehat U=\overline{P_N}U$.

Multiplions à gauche par $P_N$. D'après Q20, le résultat est $P_N\widehat U=NU$. En revenant aux composantes,

$$\boxed{u_k=\frac{1}{N}\sum_{n=0}^{N-1}\widehat u_n e^{2i\pi kn/N}\qquad(0\leq k<N)}$$

> [!METHODE]
> Tester les conventions sur un échantillon constant égal à $1$. Sa TFD vaut $N$ à l'indice zéro et zéro ailleurs d'après Q5. La division par $N$ à l'inversion redonne bien $1$ partout. Pour l'échantillon de Q26 et pour tout indice entier fixé $k$, la formule d'Euler donne $c'_k(N)=\widehat u_{k\bmod N}/N$. Ce quotient tend vers $c_k$.

### Q30
> [!INDICATION]
> Conjuguer la définition d'un coefficient. Examiner séparément ce qui arrive aux données et à l'exponentielle.

#### Solution

Les entrées $u_n$ étant réelles, elles ne changent pas par conjugaison. En revanche, $\omega^{-\ell n}$ devient $\omega^{\ell n}$. Or l'exposant $\ell n$ est congru à $-(N-\ell)n$ modulo $N$. D'où

$$\begin{aligned}
\overline{\widehat u_\ell}
&=\sum_{n=0}^{N-1}u_n\omega^{\ell n}\\
&=\widehat u_{N-\ell}.
\end{aligned}$$

**Les fréquences opposées sont conjuguées**, non nécessairement égales. Pour $N$ pair, la fréquence $N/2$ est sa propre opposée modulo $N$ ; son coefficient est donc réel, tout comme $\widehat u_0$.

### Q31
> [!INDICATION]
> Pour $N$ pair, répartir les indices en paires de fréquences opposées. Repérer les indices qui restent seuls.

> [!INDICATION]
> Garder un représentant par paire et les indices isolés pour le calcul direct. Compter les conjugaisons uniquement pour les sorties manquantes.

#### Solution

Posons $m=N/2$. Les indices $0$ et $m$ sont isolés ; chaque indice de $1$ à $m-1$ est apparié à un indice strictement supérieur à $m$. On calcule donc directement les $m+1$ coefficients d'indices $0,1,\ldots,m$. On complète ensuite le tableau par $m-1$ conjugaisons.

Avec $d_k=\operatorname{pgcd}(k,N)$ et la convention de Q28, il suffit de compter

- $(m+1)(N-1)$ additions dans les sommes
- $\sum_{k=1}^{m}(N-d_k)$ multiplications par un coefficient différent de $1$
- $m-1$ conjugaisons

En additionnant ces trois nombres et en utilisant $2m=N$, on trouve

$$\boxed{B_N=N(N+1)-2-\sum_{k=1}^{m}d_k}$$

Pour un majorant ne faisant pas intervenir de pgcd, notons que $d_m=m$ et que les $m-1$ autres termes valent au moins $1$. La somme retranchée vaut donc au moins $2m-1=N-1$. Ainsi **$N^2-1$ opérations suffisent**. Il ne s'agit pas d'une affirmation de minimalité.

### Q32
> [!INDICATION]
> Dans l'expression de Q31, il faut comparer la somme des pgcd à $N^2$. Regrouper les indices d'après la valeur du pgcd.

> [!INDICATION]
> Pour majorer le nombre de diviseurs de $N$, associer chaque diviseur à son diviseur complémentaire.

#### Solution

Pour un diviseur $d$ de $N$, les $k$ tels que $d_k=d$ sont parmi les multiples de $d$. Jusqu'à $m$, il y en a donc au plus $\lfloor m/d\rfloor$. Ainsi

$$\begin{aligned}
\sum_{k=1}^{m}d_k
&\leq\sum_{d\mid N} d\left\lfloor\frac{m}{d}\right\rfloor\\
&\leq m\tau(N),
\end{aligned}$$

où $\tau(N)$ désigne le nombre de diviseurs positifs de $N$. Dans chaque paire $\{d,N/d\}$, l'un des deux est au plus $\sqrt N$. Il y a donc au plus $2\sqrt N$ diviseurs, même si $N$ est un carré. La somme des pgcd est ainsi $O(N^{3/2})$ ; elle est négligeable devant $N^2$.

En divisant le résultat de Q31 par $N^2$, le quotient tend vers $1$. **Pour $N$ pair tendant vers l'infini, $B_N\sim N^2$.** Le majorant simplifié $N^2-1$ a le même équivalent.

> [!METHODE]
> Une économie d'un facteur constant, ici grâce aux fréquences conjuguées, ne change pas l'ordre quadratique. La partie IV cherche un gain d'une autre nature.

## Partie IV — Transformée de Fourier rapide

La taille est maintenant $N=2^j$. Notons $m=N/2$, $y_r=u_{2r}$ et $z_r=u_{2r+1}$. Les indices $r$ des deux nouveaux échantillons vont de $0$ à $m-1$ : leurs propres TFD sont de taille $m$, pas $N$.

### Q33
> [!INDICATION]
> Évaluer le facteur de phase à la fréquence $N/2$. Comment dépend-il de la parité de l'indice temporel ?

#### Solution

Comme $\omega^m=-1$, le poids du terme $u_n$ à la fréquence $m$ est $(-1)^n$. Les termes d'indices pairs ont un signe positif et ceux d'indices impairs un signe négatif. Ainsi

$$\begin{aligned}
\widehat u_m
&=\sum_{r=0}^{m-1}y_r-\sum_{r=0}^{m-1}z_r\\
&=\boxed{\widehat y_0-\widehat z_0}.
\end{aligned}$$

La deuxième ligne utilise le fait qu'une TFD à fréquence nulle additionne simplement toutes les données, quelle que soit sa taille.

### Q34
> [!INDICATION]
> Pour une fréquence $k$ quelconque, poser successivement $n=2r$ et $n=2r+1$. Identifier la racine de l'unité de la demi-taille.

> [!INDICATION]
> Refaire la lecture des facteurs de phase pour $k+m$, sans recalculer les deux sommes en $r$.

#### Solution

La racine à exposant négatif pour la taille $m$ est $e^{-2i\pi/m}=\bar\omega^2$. On peut donc reconnaître la TFD de $y$ dans la somme des termes pairs. Sur les termes impairs, on extrait d'abord le facteur indépendant de $r$ :

$$\begin{aligned}
\widehat u_k
&=\sum_{r=0}^{m-1}y_r(\bar\omega^2)^{kr}
 +\sum_{r=0}^{m-1}z_r\bar\omega^{\,k(2r+1)}\\
&=\widehat y_k+\bar\omega^{\,k}\widehat z_k.
\end{aligned}$$

Pour passer à $k+m$, chaque poids est multiplié par $\bar\omega^{mn}=(-1)^n$. La somme paire reste donc identique ; la somme impaire change de signe. Pour tout $0\leq k<m$, les deux sorties sont

$$\boxed{\widehat u_k=\widehat y_k+\bar\omega^{\,k}\widehat z_k}$$

$$\boxed{\widehat u_{k+m}=\widehat y_k-\bar\omega^{\,k}\widehat z_k}$$

> [!METHODE]
> Fixer $k$ et lire les deux formules ensemble : elles utilisent les mêmes $\widehat y_k$ et $\widehat z_k$, et même le même produit par $\bar\omega^{\,k}$. Cette réutilisation est ce qui réduit le coût.

### Q35
> [!INDICATION]
> En taille $2$, écrire les deux sorties sans symbole de soustraction, avec seulement les opérations que compte l'énoncé.

> [!INDICATION]
> Pour une taille supérieure, séparer le coût des deux sous-problèmes et celui de la combinaison d'une paire de sorties.

#### Solution

Pour deux entrées, les sorties sont $u_0+u_1$ et $u_0+(-1)u_1$. Le calcul demande deux additions et une multiplication par $-1$ : **$T(2)=3$** avec la convention de l'énoncé.

Pour la taille $2^r$, la taille de $y$ et celle de $z$ valent chacune $2^{r-1}$. Une fois payées ces deux TFD, on dispose de toutes les données nécessaires aux formules de Q34. Pour chaque $k$ :

1. calculer $w=\bar\omega^{\,k}\widehat z_k$ ;
2. calculer $-w$ par multiplication par $-1$ ;
3. effectuer les deux additions de $\widehat y_k$ avec $w$ et avec $-w$.

Ce sont au plus quatre opérations pour une paire de sorties ; quand $k=0$, le premier produit ne coûte rien. Il y a $2^{r-1}$ paires, d'où

$$\boxed{T(2^r)\leq 2T(2^{r-1})+4\cdot2^{r-1}\qquad(2\leq r\leq j)}$$

> [!PIEGE]
> Si l'on traitait la soustraction comme une opération primitive de même coût qu'une addition, on obtiendrait un autre compte en taille $2$. Il faut maintenir la convention choisie du cas de base jusqu'à la récurrence.

### Q36
> [!INDICATION]
> Diviser la relation de Q35 par la taille du problème. Observer le terme qui reste en plus du coût normalisé du niveau précédent.

#### Solution

Pour $t_r=T(2^r)/2^r$, la contribution des deux sous-problèmes, une fois divisée par $2^r$, vaut exactement $t_{r-1}$. La combinaison ajoute au plus $2$. On a donc

$$t_r-t_{r-1}\leq2.$$

Du niveau $1$ au niveau $j$, il y a $j-1$ écarts. Comme $t_1=3/2$, on obtient $t_j\leq 3/2+2(j-1)=2j-1/2$. En multipliant par $N$ et en utilisant $j=\ln N/\ln 2$, il vient, en particulier,

$$\boxed{T(N)\leq\frac{2}{\ln 2}\,N\ln N}$$

### Q37
> [!INDICATION]
> Comparer le majorant de Q36 au coût du calcul direct, et non au coût d'un seul coefficient.

#### Solution

Le calcul direct de tout l'échantillon est quadratique : il nécessite déjà $N(N-1)$ additions et comporte au plus autant de multiplications. La nouvelle méthode coûte $O(N\ln N)$ pour les tailles considérées. Comme le quotient $(N\ln N)/N^2$ tend vers zéro, **l'avantage relatif du calcul rapide augmente avec $N$**.

Ce gain ne repose pas sur une approximation des coefficients. Les identités de Q34 sont exactes : c'est l'organisation des opérations, et non la transformation mathématique, qui a changé.

## Partie V — Convolution circulaire

La périodisation permet d'interpréter tout indice négatif sans ajouter de données. Le point essentiel pour passer en fréquences est qu'une somme sur une période ne dépend pas du point de départ.

### Q38
> [!INDICATION]
> Comparer deux sommes de longueur $N$ dont les premiers indices sont deux entiers consécutifs. Quels termes entrent et sortent ?

#### Solution

Notons $S(p)$ la somme des termes de $u_p$ à $u_{p+N-1}$. Dans $S(p+1)$, on a supprimé $u_p$ et ajouté $u_{p+N}$. Par périodicité, ces deux termes ont la même valeur. Ainsi $S(p+1)=S(p)$ pour tout $p$.

On peut donc ramener le début de la somme en zéro, en particulier pour tous les $p$ demandés :

$$\boxed{\sum_{k=p}^{p+N-1}u_k=\sum_{k=0}^{N-1}u_k}$$

Autre lecture : $N$ entiers consécutifs représentent exactement une fois chaque reste modulo $N$.

### Q39
> [!INDICATION]
> Écrire la définition au rang $n+N$ ; il n'est pas nécessaire de changer l'indice de sommation.

#### Solution

À chaque $k$ fixé, le passage de $n$ à $n+N$ ne change pas $v_{n-k}$ car $v$ a pour période $N$. Comme ni les coefficients $u_k$ ni les bornes de la somme ne changent,

$$\begin{aligned}
(u*v)_{n+N}&=\sum_{k=0}^{N-1}u_kv_{n-k}\\
&=(u*v)_n.
\end{aligned}$$

**La convolée admet donc $N$ pour période.** Il n'est pas demandé que ce soit sa plus petite période positive.

### Q40
> [!INDICATION]
> Garder $r_0,r_1,r_2$ dans cet ordre. Pour chaque $n$, écrire en face les valeurs de $s_n,s_{n-1},s_{n-2}$.

#### Solution

Par périodisation, $s_{-1}=s_2=4$ et $s_{-2}=s_1=5$. On pondère chaque triplet $(s_n,s_{n-1},s_{n-2})$ par $(1,2,3)$.

- Pour $n=0$, le triplet $(6,4,5)$ donne $6+8+15=29$.
- Pour $n=1$, le triplet $(5,6,4)$ donne $5+12+12=29$.
- Pour $n=2$, le triplet $(4,5,6)$ donne $4+10+18=32$.

Le germe, dans l'ordre des indices, est **$(29,29,32)$**.

> [!PIEGE]
> À $n=0$, le deuxième facteur parcourt les indices $0,-1,-2$ et non $0,1,2$. Un simple produit scalaire des deux germes dans leur ordre initial ne calcule pas le premier terme de la convolution.

### Q41
> [!INDICATION]
> Compter les produits pour une sortie, puis le nombre d'additions pour réunir ces produits. Combien de sorties faut-il ?

#### Solution

Un terme de la convolée contient $N$ produits, dont la sommation demande $N-1$ additions. La réduction des indices modulo $N$ sert à lire les données et n'est pas une opération arithmétique sur leurs valeurs. En répétant le calcul direct pour les $N$ indices, on obtient **$N^2$ multiplications et $N(N-1)$ additions**, soit

$$\boxed{2N^2-N\text{ opérations}}$$

### Q42
> [!INDICATION]
> Substituer la définition de la convolution dans celle de la TFD. Les sommes sont finies : choisir l'ordre qui regroupe les termes contenant $v_{n-k}$.

> [!INDICATION]
> Après changement d'indice, justifier le retour aux bornes usuelles pour le **produit** de la suite et du facteur exponentiel.

#### Solution

Fixons la fréquence $\ell$ entre $0$ et $N-1$. On développe puis on échange les sommes :

$$\begin{aligned}
\widehat{u*v}_\ell
&=\sum_{n=0}^{N-1}\sum_{k=0}^{N-1}u_kv_{n-k}\omega^{-\ell n}\\
&=\sum_{k=0}^{N-1}u_k\sum_{n=0}^{N-1}v_{n-k}\omega^{-\ell n}.
\end{aligned}$$

Pour chaque $k$ fixé, posons $m=n-k$. L'exposant devient $-\ell(m+k)$, ce qui permet de sortir un facteur $\omega^{-\ell k}$ de la somme intérieure. Celle qui reste est

$$\sum_{m=-k}^{N-1-k}v_m\omega^{-\ell m}.$$

Le produit sommé est périodique de période $N$ : c'est vrai de $v_m$, et $\omega^{-\ell N}=1$. De plus, le premier indice $-k$ est entre $-N+1$ et $0$. La question 38 permet donc de remplacer l'intervalle de sommation par celui de $0$ à $N-1$. La somme vaut exactement $\widehat v_\ell$, indépendamment de $k$. Finalement,

$$\begin{aligned}
\widehat{u*v}_\ell&=\widehat v_\ell\sum_{k=0}^{N-1}u_k\omega^{-\ell k}\\
&=\widehat u_\ell\widehat v_\ell .
\end{aligned}$$

Les deux membres se périodisent de la même façon : **l'égalité vaut pour toutes les fréquences entières**.

> [!METHODE]
> Vérifier le résultat à la fréquence zéro : la somme du germe de la convolée doit être le produit des sommes des deux germes. Pour Q40, on trouve bien $29+29+32=6\cdot15$.

### Q43
> [!INDICATION]
> Choisir le domaine dans lequel la convolution coûte le moins cher, puis compter les transformations nécessaires pour y aller et en revenir.

> [!INDICATION]
> Comparer la somme d'inversion à une TFD directe lue à l'indice opposé. Cela permet de compter l'inversion sans introduire de conjugaisons.

#### Solution

Partant des deux germes, on procède en trois étapes :

1. Calculer $\widehat u$ et $\widehat v$ par deux TFD rapides : coût au plus $2T(N)$.
2. Former $W_k=\widehat u_k\widehat v_k$ pour tout $k$ : $N$ multiplications. Par Q42, on possède maintenant la TFD de la convolée.
3. Revenir aux valeurs du germe par inversion.

Précisons le coût du retour. Si $H$ est la TFD directe de $W$, alors $H_{(-n)\bmod N}$ utilise les facteurs $\omega^{nk}$ cherchés pour l'inversion au rang $n$. Il suffit donc de calculer **une** TFD rapide supplémentaire, de lire les indices dans l'ordre correspondant et de diviser chacune des $N$ sorties par $N$. Aucun calcul de conjugaison n'est nécessaire. L'algorithme de Q34 est applicable à $W$ même s'il est complexe, car sa preuve ne fait pas intervenir la réalité des entrées.

Le nombre d'opérations demandées est ainsi majoré par $3T(N)+2N$. Avec Q36 :

$$\boxed{\text{Coût de la convolution par TFD rapide}\ \leq\ \frac{6}{\ln 2}\,N\ln N+2N}$$

On remplace donc le coût quadratique de Q41 par un coût en $O(N\ln N)$ pour $N$ puissance de deux.

## Bilan

- **Racines de l'unité.** Avant de sommer des puissances, tester si la raison vaut $1$. L'alternative « $N$ ou zéro » de Q5 est le calcul décisif pour l'inversion.
- **Fourier continu et discret.** Parseval et la dérivation donnent une décroissance à haute fréquence pour une fonction fixée. Les sommes de Riemann donnent, elles, une limite lorsque le nombre d'échantillons augmente à fréquence fixée. Ce ne sont pas les mêmes limites.
- **Algèbre linéaire.** Reconnaître un polynôme en une matrice déjà diagonalisée évite de rechercher de nouveaux vecteurs propres. Les colonnes géométriques de $P_N$ rendent le décalage cyclique particulièrement simple.
- **Coût d'un calcul.** Distinguer décompte exact, majorant et équivalent. La symétrie de conjugaison évite le calcul direct de certains coefficients. La séparation paire/impaire réutilise des sous-calculs entiers et change l'ordre de complexité.
- **Convolution.** Pour justifier le produit en fréquences, vérifier la périodicité de tout le terme sommé après le changement d'indice. Pour revenir au germe, ne pas oublier la normalisation de l'inverse.
