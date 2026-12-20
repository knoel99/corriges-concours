# Centrale-Supélec PC — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5eb61471804a2fb96bfabc14a32d30509aa00465#diff-b33b9124b1d919e7696cc22cc7d1dca0d7e1ccd2a1736d9ad74d08bf5af8c0b0) |

## Présentation du sujet

Comment choisir quelques valeurs de $f$ pour approcher $\int_I fw$, et que peut-on garantir sur l'erreur ? Le sujet distingue deux critères : **le degré des polynômes intégrés exactement** et **la vitesse de décroissance de l'erreur quand on raffine une subdivision**. Ils ne désignent pas le même ordre.

- **Partie I, Q1 à Q14.** Les exemples mènent à l'interpolation de Lagrange. Puis la formule de Taylor fournit une représentation intégrale de l'erreur, appliquée aux trapèzes.
- **Partie II, Q15 à Q27.** L'intégrale définit un produit scalaire. L'orthogonalité permet de choisir, parmi tous les systèmes de nœuds, celui qui intègre exactement les polynômes de plus haut degré.
- **Partie III, Q28 à Q39.** Un calcul sur les séries entières construit les nombres puis les polynômes de Bernoulli. Leurs propriétés aux bornes expliquent les termes correctifs de la méthode des trapèzes.

**Gestion des 4 heures.** Une répartition possible est de consacrer 70 minutes à la partie I, 75 à la partie II, 80 à la partie III et 15 à la relecture. Les Q4 à Q8, Q15 à Q17 et Q24 à Q25 forment de courtes chaînes de questions à traiter ensemble. Les deux passages qui demandent le plus de recul sont la preuve d'optimalité de Q20 et le suivi des termes de bord en Q37 à Q39. Les parties II et III étant indépendantes entre elles, un blocage en II ne doit pas empêcher d'aborder les séries entières.

## Partie I — Généralités sur les formules de quadrature

Le fil conducteur est la linéarité de l'erreur $e$. Pour prouver une exactitude, il suffit de vérifier que $e$ s'annule sur une base ; pour la réfuter, un seul contre-exemple suffit.

### I.A — Exemples élémentaires

### Q1
> [!INDICATION]
> Tester d'abord la fonction constante égale à $1$, puis la fonction identité. Pour le dessin, chercher le rectangle dont l'aire algébrique vaut la quadrature.

#### Solution

Sur $[0,1]$, un rectangle de hauteur $c$ a pour aire algébrique $c$. La formule $f\mapsto f(0)$ est donc exacte sur les constantes. Mais pour $f(x)=x$, la formule donne $0$, alors que l'intégrale vaut $1/2$. **L'ordre est 0.**

Pour représenter l'erreur, il faut comparer deux hauteurs à chaque abscisse :
$$e(f)=\int_0^1\bigl(f(x)-f(0)\bigr)\,dx.$$
On trace le graphe et l'horizontale qui passe par son point de gauche. Sur le schéma croissant ci-dessous, toute la région entre les deux traits est comptée positivement.

```text
 y
 ↑                  ●  graphe de f
 │              /   │
 │          /   +   │
 │      /           │
 ●──────────────────┤  hauteur retenue : f(0)
 └──────────────────┴──→ x
 0                  1
```

Si le graphe descend sous cette horizontale, les portions correspondantes sont à soustraire : le dessin représente $e(f)$, non $|e(f)|$.

### Q2
> [!INDICATION]
> Reprendre les tests précédents au nouveau nœud. Si un test réussit, passer au monôme de degré suivant avant de conclure.

#### Solution

L'évaluation en $1/2$ donne la valeur exacte pour $1$ et pour $X$. Par linéarité, toute fonction affine est donc intégrée exactement. Le premier échec apparaît pour $X^2$ :
$$e(X^2)=\int_0^1 x^2\,dx-\left(\frac12\right)^2=\frac1{12}.$$
**L'ordre est 1.** L'erreur est l'aire algébrique entre la courbe et la droite d'équation $y=f(1/2)$, de $x=0$ à $x=1$. Voici le dessin pour une fonction affine croissante ; la règle de signe vaut pour toute courbe : $+$ là où le graphe est au-dessus de l'horizontale, $-$ là où il est au-dessous.

```text
 y
 ↑                    ●
 │                 /  │
 │              /  +  │
 │──────────●─────────┤  y = f(1/2)
 │   −   /            │
 │    /               │
 ●                    │
 └──────────┴─────────┴──→ x
 0         1/2        1
```

Dans le cas affine, les deux triangles ont même aire et se compensent. Pour un graphe non affine, il n'y a pas en général compensation.

### Q3
> [!INDICATION]
> Écrire les équations d'exactitude dans la base canonique de $\mathbb R_2[X]$.

> [!INDICATION]
> Le système détermine les coefficients, pas nécessairement l'ordre exact. Avec les coefficients trouvés, poursuivre les tests.

#### Solution

Pour un monôme $X^k$, la valeur à reproduire est $1/(k+1)$. Les trois équations pour $k=0,1,2$ sont
$$\begin{aligned}
\lambda_0+\lambda_1+\lambda_2&=1,\\
\tfrac12\lambda_1+\lambda_2&=\tfrac12,\\
\tfrac14\lambda_1+\lambda_2&=\tfrac13.
\end{aligned}$$
En soustrayant la dernière ligne à l'avant-dernière, il vient $\lambda_1/4=1/6$. On remonte alors le système :
$$\boxed{I_2(f)=\frac{f(0)+4f(1/2)+f(1)}6}.$$
Pour $X^3$, la somme vaut $(4/8+1)/6=1/4$, comme l'intégrale. Pour $X^4$, elle vaut $(4/16+1)/6=5/24$ tandis que l'intégrale vaut $1/5$. **Cette formule, dite de Simpson, est d'ordre 3.**

> [!PIEGE]
> « Exacte sur $\mathbb R_2[X]$ » signifie « d'ordre au moins 2 ». Pour établir l'ordre 3, il faut à la fois réussir le test cubique et exhiber un échec de degré 4.

### I.B — Construction de formules d'ordre quelconque

### Q4
> [!INDICATION]
> Les dimensions de départ et d'arrivée permettent de se limiter à l'étude du noyau. Interpréter l'appartenance au noyau en termes de racines.

#### Solution

L'application $\varphi$ est linéaire puisque chacune de ses composantes est une évaluation. Soit $P$ dans son noyau. Toutes les valeurs $P(x_i)$ sont nulles. Or un polynôme non nul de degré au plus $n$ ne peut pas avoir $n+1$ racines distinctes. Ainsi $P=0$ et $\varphi$ est injective.

La base $(1,X,\ldots,X^n)$ montre que l'espace de départ a dimension $n+1$, comme $\mathbb R^{n+1}$. L'injectivité implique alors la surjectivité : **$\varphi$ est un isomorphisme.**

### Q5
> [!INDICATION]
> Quel est, dans $\mathbb R^{n+1}$, le vecteur des valeurs que doit prendre $L_i$ ? Utiliser la surjectivité puis l'injectivité de Q4.

#### Solution

Le vecteur demandé est $u_i$, dont la seule coordonnée non nulle est un $1$ à la position $i$. L'isomorphisme de Q4 lui donne un unique antécédent $L_i$ dans $\mathbb R_n[X]$.

On peut aussi écrire cet antécédent. Pour l'annuler aux autres nœuds, on prend les facteurs $X-x_j$ pour $j\ne i$. Pour lui donner la valeur $1$ en $x_i$, on divise par la valeur du produit en ce point :
$$\boxed{L_i(X)=\prod_{\substack{0\le j\le n\\j\ne i}}\frac{X-x_j}{x_i-x_j}}.$$
Le cas $n=0$ est inclus : le produit vide vaut $1$.

### Q6
> [!INDICATION]
> Regarder la famille obtenue après application de $\varphi$ à tous les $L_i$.

#### Solution

Les $\varphi(L_i)$ forment la base canonique de l'espace d'arrivée. L'image d'une base par un isomorphisme étant une base, l'application $\varphi^{-1}$ montre que **$(L_0,\ldots,L_n)$ est une base de $\mathbb R_n[X]$.**

Cette base a une propriété utile pour la suite : si $P=\sum_i c_iL_i$, l'évaluation en $x_j$ élimine tous les termes sauf $c_j$. On a donc, pour tout $P$ de degré au plus $n$,
$$\boxed{P=\sum_{j=0}^n P(x_j)L_j}.$$

### Q7
> [!INDICATION]
> Pour isoler un coefficient de quadrature, choisir un polynôme dont une seule des valeurs aux nœuds est non nulle.

#### Solution

Les hypothèses sur les moments permettent d'intégrer chaque $L_jw$. Supposons d'abord la formule exacte sur $\mathbb R_n[X]$. En l'appliquant à $L_j$, qui vaut $1$ en $x_j$ et $0$ aux autres nœuds, on trouve
$$\begin{aligned}
\int_I L_j(x)w(x)\,dx&=\sum_{i=0}^n\lambda_iL_j(x_i)\\
&=\lambda_j.
\end{aligned}$$

Réciproquement, prenons ces intégrales pour coefficients et considérons $P\in\mathbb R_n[X]$. Intégrer la décomposition de Q6 donne
$$\int_I P(x)w(x)\,dx=\sum_{j=0}^n P(x_j)\int_I L_j(x)w(x)\,dx.$$
Le membre de droite est exactement $I_n(P)$. **Pour les nœuds fixés, les poids d'exactitude sur $\mathbb R_n[X]$ existent et sont uniques.**

> [!METHODE]
> Pour une fonction $f$ quelconque, la somme $\sum_j f(x_j)L_j$ est son polynôme interpolateur de degré au plus $n$. Avec les coefficients de Q7, faire la quadrature revient à intégrer cet interpolateur, non à supposer que $f$ est polynomiale.

### Q8
> [!INDICATION]
> Construire chaque polynôme à partir des deux nœuds où il s'annule. Ne le développer qu'après l'avoir normalisé au troisième nœud.

#### Solution

Au nœud $0$, le produit $(X-1/2)(X-1)$ vaut $1/2$, d'où le facteur de normalisation $2$. Les deux autres normalisations se calculent de la même manière. On obtient
$$\begin{aligned}
L_0(X)&=2(X-1/2)(X-1),\\
L_1(X)&=4X(1-X),\\
L_2(X)&=2X(X-1/2).
\end{aligned}$$
Ces trois polynômes valent bien $1$ à leur nœud et $0$ aux deux autres. Pour intégrer le premier, on développe $2X^2-3X+1$, ce qui donne $2/3-3/2+1=1/6$. Le second donne $4(1/2-1/3)=2/3$. Enfin, $L_2(x)=L_0(1-x)$, donc leurs intégrales sur $[0,1]$ coïncident. Par Q7,
$$\boxed{(\lambda_0,\lambda_1,\lambda_2)=(1/6,\,2/3,\,1/6)}.$$

### I.C — Noyau de Peano et évaluation de l'erreur

### Q9
> [!INDICATION]
> Dans la formule de Taylor au point $a$, séparer ce que la quadrature sait intégrer exactement de ce qu'elle ne sait pas encore intégrer.

#### Solution

Comme $f$ est de classe $\mathcal C^{m+1}$, la formule de Taylor avec reste intégral donne
$$f(x)=\sum_{k=0}^m\frac{f^{(k)}(a)}{k!}(x-a)^k
+\frac1{m!}\int_a^x(x-t)^m f^{(m+1)}(t)\,dt.$$
Le premier terme est un polynôme de degré au plus $m$ : son erreur est nulle. Pour le second, $\varphi_m(x,t)$ vaut la puissance voulue jusqu'à $t=x$, puis zéro. Le reste vaut donc
$$R_m(x)=\frac1{m!}\int_a^b\varphi_m(x,t)f^{(m+1)}(t)\,dt.$$
Par linéarité, **$e(f)=e(R_m)$**. L'intérêt de la puissance tronquée est que les bornes de cette dernière intégrale ne dépendent plus de $x$.

### Q10
> [!INDICATION]
> Dans l'expression de $e(R_m)$, faire apparaître une seule intégrale extérieure en $t$. Quel facteur dépend de $t$ mais pas de $x$ ?

> [!INDICATION]
> Vérifier l'hypothèse de continuité sur le carré avant d'utiliser la permutation admise par l'énoncé.

#### Solution

Pour $m\ge1$, les deux expressions de $\varphi_m$ se raccordent continûment sur la diagonale $x=t$. Le produit de $\varphi_m(x,t)$, de $w(x)$ et de $f^{(m+1)}(t)$ est donc continu sur le carré compact. Dans $\int_a^b R_m(x)w(x)\,dx$, l'échange des intégrales laisse, devant $f^{(m+1)}(t)$, le facteur
$$\frac1{m!}\int_a^b \varphi_m(x,t)w(x)\,dx.$$
Dans la partie discrète de l'erreur, la somme sur les nœuds est finie : le facteur correspondant est $\sum_j\lambda_j\varphi_m(x_j,t)/m!$. En soustrayant, puis en utilisant Q9, on a
$$\boxed{e(f)=\frac1{m!}\int_a^b K_m(t)f^{(m+1)}(t)\,dt},$$
avec
$$K_m(t)=\int_a^b\varphi_m(x,t)w(x)\,dx-\sum_{j=0}^n\lambda_j\varphi_m(x_j,t).$$

> [!PIEGE]
> C'est la variable $x$ qui subit l'opération de quadrature ; $t$ est fixé dans $K_m(t)$. Pour $m=0$, la justification par continuité sur le carré ne s'applique pas. L'extension du résultat à ce cas est admise.

### I.D — Exemple : méthode des trapèzes

### Q11
> [!INDICATION]
> Pour $t$ fixé, dessiner la puissance tronquée en fonction de $x$. Calculer séparément son intégrale et la demi-somme de ses valeurs aux bornes.

#### Solution

La fonction de $x$ vaut zéro à gauche de $t$ et $x-t$ à droite. Son intégrale est donc l'aire d'un triangle :
$$\int_t^1(x-t)\,dx=\frac{(1-t)^2}{2}.$$
Les valeurs en $0$ et $1$ sont respectivement $0$ et $1-t$. En retranchant la demi-somme de ces valeurs, on trouve
$$\boxed{K_1(t)=-\frac12t(1-t)}.$$
Q10 exprime $e(g)$ comme l'intégrale de $K_1g''$. Or le noyau est négatif ou nul et
$$\int_0^1 |K_1(t)|\,dt=\frac12\int_0^1(t-t^2)\,dt=\frac1{12}.$$
On obtient **$|e(g)|\le\|g''\|_\infty/12$**.

> [!METHODE]
> Le signe se vérifie géométriquement : pour une fonction convexe, la corde est au-dessus du graphe, donc « intégrale moins trapèze » est négatif ou nul. Pour $g(x)=x^2$, il y a même égalité dans la majoration en valeur absolue.

### Q12
> [!INDICATION]
> Quelle fonction simple possède sur une maille les mêmes valeurs que $f$ aux deux extrémités et a pour intégrale le terme de $T_n$ associé à la maille ?

#### Solution

Notons $P_i=(a_i,f(a_i))$. Dans la bande comprise entre $a_i$ et $a_{i+1}$, traçons le segment $P_iP_{i+1}$. L'aire algébrique sous ce segment est la largeur de la bande, $h$, multipliée par la moyenne des ordonnées aux deux extrémités.

```text
                    ● P_{i+1}
                 /  │
              /     │
        P_i ●       │
            │       │
 ───────────┴───────┴────→ x
           a_i    a_{i+1}
```

En répétant cette construction de $a_0=a$ à $a_n=b$, on obtient **l'aire algébrique sous la ligne brisée $P_0P_1\cdots P_n$**. C'est $T_n(f)$. Si une portion de la ligne brisée se situe sous l'axe des abscisses, son aire est comptée négativement.

### Q13
> [!INDICATION]
> Paramétrer une maille par une variable parcourant $[0,1]$. Suivre à la fois l'élément d'intégration et les valeurs aux deux nœuds.

#### Solution

La transformation qui envoie $0$ sur $a_i$ et $1$ sur $a_{i+1}$ est $t\mapsto a_i+ht$. Prenons donc $g_i(t)=f(a_i+ht)$. La contribution de la maille à l'intégrale est $h\int_0^1g_i(t)\,dt$. Sa contribution aux trapèzes est $h(g_i(0)+g_i(1))/2$. La différence est exactement $h\,e(g_i)$, où $e$ est l'erreur sur **une maille unité** étudiée en Q11.

Par additivité de l'intégrale et de la somme de trapèzes,
$$\boxed{e_n(f)=h\sum_{i=0}^{n-1}e(g_i)}.$$

### Q14
> [!INDICATION]
> Dans la borne de Q11 appliquée à $g_i$, combien de facteurs $h$ proviennent des dérivations ? Combien de mailles faut-il additionner ?

#### Solution

La dérivation composée donne $g_i'(t)=h f'(a_i+ht)$, puis $g_i''(t)=h^2 f''(a_i+ht)$. Ainsi, dans Q11, la norme de la dérivée seconde peut se majorer par $h^2\|f''\|_{\infty,[a,b]}$. Avec le facteur $h$ de Q13, chaque maille contribue à la borne d'erreur pour au plus $h^3\|f''\|_\infty/12$. En sommant les $n$ contributions, on trouve
$$\boxed{|e_n(f)|\le\frac{(b-a)^3}{12n^2}\|f''\|_{\infty,[a,b]}}.$$

> [!METHODE]
> L'erreur **locale** sur un intervalle de longueur $h$ est ici en $O(h^3)$. Pour couvrir un segment fixé, il faut $(b-a)/h$ mailles : la borne **globale** est en $O(h^2)$.

## Partie II — Polynômes orthogonaux et applications

Le poids $w$ joue deux rôles : il entre dans les moments des polynômes et rend strictement positive l'intégrale du carré d'un polynôme non nul. C'est cette seconde propriété qui permet de prouver l'optimalité des nœuds de Gauss.

### II.A — Étude d'un produit scalaire

### Q15
> [!INDICATION]
> Chercher une inégalité issue d'un carré positif, utilisable même si les deux facteurs ont des signes opposés.

#### Solution

En développant $(|a|-|b|)^2\ge0$, on trouve $2|ab|\le a^2+b^2$. Appliquons-le en chaque point à $f(x)$ et $g(x)$, puis multiplions par le poids positif :
$$|f(x)g(x)w(x)|\le\frac{f(x)^2w(x)+g(x)^2w(x)}2.$$
Les deux termes du majorant ont une intégrale finie, puisque $f,g\in E$. Le produit est continu et sa valeur absolue admet un majorant intégrable. **Il est donc intégrable**, même si $I$ n'est pas borné.

### Q16
> [!INDICATION]
> Utiliser le critère de sous-espace de l'espace des fonctions continues. Pour la condition d'intégrabilité, développer un carré.

#### Solution

La fonction nulle est continue et son carré pondéré a pour intégrale zéro. Pour $f,g\in E$ et $\alpha,\beta\in\mathbb R$, la fonction $\alpha f+\beta g$ est encore continue. Il reste à examiner
$$(\alpha f+\beta g)^2w=\alpha^2 f^2w+2\alpha\beta fgw+\beta^2 g^2w.$$
Les termes extrêmes sont intégrables par hypothèse et celui du milieu par Q15. Le membre de gauche est intégrable, donc la combinaison linéaire appartient à $E$. **$E$ est un espace vectoriel réel.**

### Q17
> [!INDICATION]
> La propriété à détailler est la positivité définie. Si $f$ n'est pas la fonction nulle, exploiter la continuité au voisinage d'un point où elle ne s'annule pas.

#### Solution

La forme est définie sur $E\times E$ grâce à Q15. Elle est bilinéaire par distributivité du produit et linéarité de l'intégrale, et symétrique puisque $fg=gf$. De plus, $f^2w$ est positive ou nulle.

Si $f(x_0)\ne0$, alors $f(x_0)^2w(x_0)>0$. Par continuité, $f^2w$ reste minorée par une constante strictement positive sur un petit intervalle de longueur non nulle contenu dans $I$ ; un intervalle d'un seul côté suffit si $x_0$ est une extrémité. Ainsi $\int_I f^2w>0$. Cela prouve la positivité définie et termine la vérification : **la forme donnée est un produit scalaire**.

### II.B — Polynômes orthogonaux associés à un poids

### Q18
> [!INDICATION]
> Traduire l'orthogonalité à $p_0,\ldots,p_{n-1}$ en une propriété qui porte sur tous les polynômes d'un certain espace.

> [!INDICATION]
> En traversant une racine intérieure, comparer les signes de $p_n$ et de $q$ de part et d'autre de la racine. Que peut-on en déduire pour l'intégrale de leur produit ?

#### Solution

La famille $(p_0,\ldots,p_{n-1})$ est une base de $\mathbb R_{n-1}[X]$ : les degrés sont échelonnés de $0$ à $n-1$. Par linéarité, **$p_n$ est orthogonal à tout polynôme de degré strictement inférieur à $n$.**

Une racine réelle de multiplicité impaire fait changer le signe d'un polynôme ; une racine de multiplicité paire ne le fait pas. Or $q$ contient un facteur simple pour chaque racine intérieure de multiplicité impaire de $p_n$, et aucun autre facteur. Toutes les multiplicités intérieures de $p_nq$ sont donc paires. Le produit garde un même signe sur l'intérieur de $I$, et il est non nul sur un sous-intervalle puisque ce n'est pas le polynôme nul. Avec $w>0$, cela entraîne
$$\langle p_n,q\rangle\ne0.$$

Si $\deg q<n$, on aurait obtenu zéro par orthogonalité. Donc $\deg q\ge n$. Comme $q$ est un produit de facteurs distincts de $p_n$, il a au plus le degré $n$. Il a donc exactement $n$ facteurs : **$p_n$ a $n$ racines intérieures distinctes**. Elles épuisent son degré, donc sont simples.

> [!PIEGE]
> Rien ne garantit a priori que $p_nq$ soit positif. Un signe constant, positif **ou** négatif, suffit pour interdire la nullité de l'intégrale.

### II.C — Applications : méthodes de quadrature de Gauss

### Q19
> [!INDICATION]
> Le polynôme nodal est invisible pour la somme de quadrature. Le modifier pour garantir que son intégrale pondérée, elle, ne soit pas nulle.

#### Solution

Notons $\omega(X)=\prod_{i=0}^n(X-x_i)$. On sait que $I_n(\omega)=0$, mais l'intégrale de $\omega w$ pourrait être nulle aussi. Prenons plutôt $\omega^2$. Il s'annule encore à tous les nœuds et sa somme de quadrature vaut zéro. En revanche,
$$\int_I \omega(x)^2w(x)\,dx>0,$$
par positivité définie. La formule ne peut donc pas être exacte sur $\mathbb R_{2n+2}[X]$, puisque $\omega^2$ a degré $2n+2$. **L'ordre est au plus $2n+1$.**

### Q20
> [!INDICATION]
> Pour la nécessité, multiplier le polynôme nodal par un polynôme de degré au plus $n$. Que dit l'exactitude au degré maximal sur l'intégrale du produit ?

> [!INDICATION]
> Pour la réciproque, diviser le polynôme à intégrer par le candidat au rôle de polynôme nodal. Les deux termes de la division ne relèvent pas du même argument d'exactitude.

#### Solution

**Nécessité.** Supposons la formule d'ordre $2n+1$. Pour $S\in\mathbb R_n[X]$, le produit $S\omega$ est de degré au plus $2n+1$. L'intégrale est donc donnée par la somme de quadrature, qui est nulle puisque $\omega$ s'annule à tous les nœuds. En termes de produit scalaire, $\omega$ est orthogonal à $\mathbb R_n[X]$.

C'est également le cas de $p_{n+1}$. De plus, $p_{n+1}$ et $\omega$ sont unitaires de même degré. Leur différence est donc dans $\mathbb R_n[X]$ tout en lui étant orthogonale. Sa norme est nulle, ce qui prouve $\omega=p_{n+1}$.

**Suffisance.** Choisissons pour nœuds les racines de $p_{n+1}$, admissibles d'après Q18. Soit $P$ de degré au plus $2n+1$. La division euclidienne donne
$$P=S p_{n+1}+R.$$
Le reste a degré au plus $n$ et le quotient aussi, puisque $(2n+1)-(n+1)=n$.
- Pour $S p_{n+1}$, la quadrature est nulle aux nœuds et l'intégrale est nulle par orthogonalité.
- Pour $R$, la quadrature égale l'intégrale par la construction des coefficients en Q7.

On obtient l'exactitude sur $P$. La borne de Q19 montre que l'ordre est **exactement $2n+1$**. La nécessité montre aussi que le choix des nœuds, rangés dans l'ordre croissant, est unique.

> [!METHODE]
> On peut contrôler le signe des poids de cette formule sans les calculer. L'exactitude s'applique à $L_j^2$, de degré au plus $2n$. Sa somme de quadrature vaut $\lambda_j$, et son intégrale pondérée est strictement positive. Les poids de Gauss sont donc tous positifs.

### II.D — Exemple 1

### Q21
> [!INDICATION]
> Sur un segment symétrique avec un poids pair, bien des produits ont une intégrale nulle par parité. Ne calculer que les projections qui restent.

#### Solution

Le seul polynôme unitaire constant est $p_0=1$. Le polynôme $X$ est impair, donc orthogonal à $1$ : c'est $p_1$. Pour le degré deux, essayons $X^2+c$. Il est automatiquement orthogonal à $X$. Il reste à annuler son intégrale :
$$\int_{-1}^1(x^2+c)\,dx=\frac23+2c.$$
On trouve $c=-1/3$.

Au degré trois, $X^3+dX$ est déjà orthogonal aux deux polynômes pairs $p_0$ et $p_2$. L'orthogonalité à $p_1$ requiert
$$\int_{-1}^1(x^4+d x^2)\,dx=\frac25+\frac{2d}3=0.$$
D'où $d=-3/5$. Les quatre polynômes ont les bons degrés, sont unitaires et vérifient toutes les orthogonalités. Par unicité,
$$\boxed{(p_0,p_1,p_2,p_3)=\left(1,X,X^2-\tfrac13,X^3-\tfrac35X\right)}.$$

### Q22
> [!INDICATION]
> Déterminer d'abord le nombre de nœuds puis le polynôme dont ils sont racines. Pour les poids, revenir aux moments de degrés $0,1,2$.

#### Solution

Avec trois nœuds, on a $n=2$ et l'ordre maximal vaut $5$. Comme $p_3=X(X^2-3/5)$, ses racines sont $-r,0,r$, où $r=\sqrt{3/5}$.

L'équation du moment de degré un est $-r\lambda_0+r\lambda_2=0$. Notons $\lambda$ la valeur commune des deux poids extrêmes. L'intégrale de $x^2$ vaut $2/3$ et la quadrature sur $X^2$ vaut $2r^2\lambda$. Il vient $\lambda=5/9$. Enfin la somme des poids doit être l'intégrale de $1$, soit $2$ ; le poids central vaut donc $8/9$.

Ainsi, pour l'intégrale sur $[-1,1]$,
$$\boxed{I_2(f)=\tfrac59 f(-\sqrt{3/5})+\tfrac89 f(0)+\tfrac59 f(\sqrt{3/5})}.$$
Ces poids assurent l'exactitude jusqu'au degré 2. C'est **le choix des racines de $p_3$** qui permet d'appliquer Q20 et d'affirmer l'ordre 5 sans tester de nouveaux monômes.

### II.E — Exemple 2

### Q23
> [!INDICATION]
> Sur cet intervalle, contrôler le monôme en valeur absolue. Pour la singularité du poids, chercher une primitive ayant une limite finie aux deux bornes.

#### Solution

On a $|x|^k\le1$. Le seul obstacle à l'intégrabilité absolue pourrait donc être le poids aux extrémités. Mais pour $-1<u<v<1$,
$$\int_u^v\frac{dx}{\sqrt{1-x^2}}=\arcsin v-\arcsin u.$$
Quand $u$ tend vers $-1$ et $v$ vers $1$, on obtient $\pi$. Par comparaison avec le poids intégrable, **$x\mapsto x^kw(x)$ est intégrable pour tout $k\in\mathbb N$**.

### Q24
> [!INDICATION]
> Écrire $x$ comme le cosinus d'un angle et utiliser une formule de somme de cosinus dont les deux angles diffèrent de deux fois cet angle.

#### Solution

Si $\theta=\arccos x$, alors $Q_0(x)=\cos 0=1$ et $Q_1(x)=\cos\theta=x$. La formule de somme donne
$$\cos((n+2)\theta)+\cos(n\theta)=2\cos((n+1)\theta)\cos\theta.$$
Chaque terme s'exprime désormais avec les $Q_k$ ou avec $x$, d'où
$$\boxed{Q_{n+2}(x)=2xQ_{n+1}(x)-Q_n(x)}.$$

### Q25
> [!INDICATION]
> Mener une récurrence sur deux indices consécutifs. Une fois leurs degrés connus, examiner si les deux termes de Q24 peuvent se compenser au plus haut degré.

#### Solution

Les fonctions initiales $1$ et $x\mapsto x$ sont polynomiales de degrés $0$ et $1$. Si les rangs $n$ et $n+1$ sont polynomiaux, la relation de Q24 montre que le rang suivant l'est aussi. Avec des degrés égaux aux indices, le terme $2XQ_{n+1}$ a degré $n+2$, alors que $Q_n$ n'a que le degré $n$ : il ne peut y avoir d'annulation du terme dominant. Cela établit par récurrence que **$Q_n$ est de degré $n$**.

Le même raisonnement donne $c_{n+2}=2c_{n+1}$ pour les coefficients dominants. Comme $c_1=1$, on obtient, pour tout $n\ge1$,
$$\boxed{c_n=2^{n-1}}.$$
Le terme initial est à part : $c_0=1$ et non $2^{-1}$.

### Q26
> [!INDICATION]
> Chercher un changement de variable qui simplifie simultanément $\arccos x$ et $dx/\sqrt{1-x^2}$. Puis utiliser la linéarisation d'un produit de cosinus.

#### Solution

Posons $x=\cos\theta$. Quand $x$ croît de $-1$ à $1$, $\theta$ décroît de $\pi$ à $0$ ; sur $]0,\pi[$, on a $\sqrt{1-\cos^2\theta}=\sin\theta$. Le facteur $\sin\theta$ du changement de variable est donc exactement compensé par le poids. Il reste
$$\langle Q_i,Q_j\rangle=\int_0^\pi\cos(i\theta)\cos(j\theta)\,d\theta.$$
Pour $i\ne j$, le produit est la demi-somme de $\cos((i-j)\theta)$ et $\cos((i+j)\theta)$. Les deux fréquences sont des entiers non nuls. Or pour un tel entier $k$, l'intégrale de $\cos(k\theta)$ entre $0$ et $\pi$ est nulle. La famille est donc orthogonale.

Pour obtenir les $p_n$, il ne faut pas imposer une norme égale à $1$, mais un **coefficient dominant égal à $1$**. Q25 et l'unicité admise donnent $p_0=Q_0$ et, pour tout $n\ge1$,
$$\boxed{p_n=\frac{Q_n}{2^{n-1}}}.$$

### Q27
> [!INDICATION]
> Traduire la condition de Q20 en une équation sur l'angle $\theta\in]0,\pi[$. Attention au sens de variation du changement de variable lors de la numérotation.

#### Solution

Les $n+1$ nœuds optimaux sont les racines de $p_{n+1}$, donc celles de $Q_{n+1}$. En posant $x=\cos\theta$, l'équation devient $\cos((n+1)\theta)=0$. Dans l'intervalle requis, les solutions sont, pour $k=0,\ldots,n$,
$$\theta_k=\frac{(2k+1)\pi}{2(n+1)}.$$
Ces angles sont croissants, mais leurs cosinus sont décroissants. Pour respecter $x_0<\cdots<x_n$, on prend $x_j=\cos\theta_{n-j}$. Comme $\theta_{n-j}=\pi-\theta_j$, cela s'écrit, pour $0\le j\le n$,
$$\boxed{x_j=-\cos\left(\frac{(2j+1)\pi}{2(n+1)}\right)}.$$
Tous ces points sont strictement intérieurs à $]-1,1[$ ; avec les poids de Q7, l'ordre est $2n+1$.

## Partie III — Accélération de la méthode des trapèzes

Il s'agit d'expliquer pourquoi l'erreur des trapèzes possède des termes successifs en $n^{-2},n^{-4},\ldots$. Les séries entières servent à construire les coefficients ; le passage à l'intégrale se fait ensuite par intégrations par parties sur les mailles.

### III.A — Nombres $b_m$ et polynômes $B_m$

### Q28
> [!INDICATION]
> Évaluer la série strictement à l'intérieur de son disque de convergence. Que sait-on alors de la suite de ses termes ?

#### Solution

Prenons un réel $r$ strictement positif et strictement inférieur à $R$. La série $\sum\alpha_n r^n$ converge, donc ses termes tendent vers zéro. Ils sont en particulier bornés en module par un nombre $M\ge1$. Ainsi $|\alpha_n|\le Mr^{-n}$.

On veut une borne de la forme $q^n$, sans facteur devant. Pour $n\ge1$, on peut absorber ce facteur grâce à $M\le M^n$. On obtient $|\alpha_n|\le(M/r)^n$. Au rang zéro, l'hypothèse $\alpha_0=1$ donne directement l'égalité avec $q^0$. **Le choix $q=M/r$ convient.**

### Q29
> [!INDICATION]
> Identifier dans le produit des deux séries le coefficient constant, puis le coefficient de $z^n$. Isoler le seul terme où figure $\beta_n$.

> [!INDICATION]
> Pour la majoration, faire une récurrence forte. Après avoir sorti le facteur $(2q)^n$, reconnaître une somme géométrique.

#### Solution

Sur un disque où les deux séries convergent vers $S$ et $1/S$, leur produit vaut $1$. Au rang zéro, $\alpha_0\beta_0=1$, donc $\beta_0=1$. Aux rangs $n\ge1$, le coefficient du produit est nul :
$$0=\beta_n+\sum_{k=1}^n\alpha_k\beta_{n-k}.$$
Le terme $k=n$ étant $\alpha_n$, il vient
$$\boxed{\beta_n=-\alpha_n-\sum_{k=1}^{n-1}\alpha_k\beta_{n-k}}.$$

Le rang zéro vérifie la borne voulue. Supposons tous les rangs inférieurs à $n$ majorés. Q28 et l'inégalité triangulaire donnent
$$\begin{aligned}
|\beta_n|&\le \sum_{k=1}^n q^k(2q)^{n-k}\\
&=(2q)^n\sum_{k=1}^n2^{-k}\\
&=(2q)^n(1-2^{-n}).
\end{aligned}$$
C'est au plus $(2q)^n$, ce qui ferme la récurrence. Cette preuve de l'estimation n'utilise que la relation entre coefficients.

### Q30
> [!INDICATION]
> Renverser la démarche : se servir de la relation nécessaire de Q29 comme définition d'une série candidate, puis vérifier qu'elle fait le travail.

#### Solution

Définissons $\beta_0=1$, puis chacun des $\beta_n$ par la récurrence de Q29. Il ne s'agit pas encore de supposer que l'inverse est développable. La majoration démontrée à partir de cette seule récurrence donne
$$|\beta_nz^n|\le(2q|z|)^n.$$
La série candidate converge donc absolument si $|z|<1/(2q)$. Sur le disque commun de rayon $\min(R,1/(2q))$, le produit de Cauchy est justifié. Son coefficient constant vaut $1$ et tous les autres sont nuls par construction. Si $H$ est la somme candidate, on a donc $S(z)H(z)=1$ sur ce disque. Cela assure à la fois que $S$ ne s'y annule pas et que **$H=1/S$**.

> [!METHODE]
> L'identification des coefficients donne une candidate, pas encore une fonction. La majoration géométrique apporte le rayon positif ; la vérification du produit identifie ensuite la somme. Cet ordre évite un raisonnement circulaire.

### Q31
> [!INDICATION]
> Le dénominateur $e^z-1$ n'a pas de terme constant. Avant d'utiliser Q30, simplifier le zéro commun du numérateur et du dénominateur.

#### Solution

Pour $z\ne0$, la série de l'exponentielle donne
$$\frac{e^z-1}{z}=\sum_{k=0}^{\infty}\frac{z^k}{(k+1)!}.$$
La série de droite converge partout et vaut $1$ à l'origine. Sa somme satisfait donc exactement aux hypothèses de Q30. Son inverse admet sur un disque de rayon $r>0$ un développement $\sum_{n\ge0}\beta_n z^n$. Pour $z\ne0$ dans ce disque, l'inverse est la fonction demandée. En posant $b_n=n!\beta_n$, on trouve, pour $0<|z|<r$,
$$\boxed{\frac{z}{e^z-1}=\sum_{n=0}^\infty\frac{b_n}{n!}z^n}.$$
Deux développements vérifiant cette identité coïncident près de zéro hors de l'origine, donc aussi à l'origine par continuité. L'unicité des coefficients entraîne l'unicité de la suite. Le rayon $r$ est seulement un rayon convenable : on peut toujours le diminuer.

### Q32
> [!INDICATION]
> Remultiplier par $e^z-1$. Dans le coefficient d'un produit, repérer quel indice est exclu du fait que cette série commence en degré un.

#### Solution

Sur un disque assez petit, le produit de la série de Q31 par $\sum_{k\ge1}z^k/k!$ a pour somme $z$. Pour former le coefficient de $z^n$, on prend $p$ dans la série des $b_p$ et $n-p\ge1$ dans l'autre série. Le coefficient est donc
$$\sum_{p=0}^{n-1}\frac{b_p}{p!(n-p)!}.$$
Pour $n=1$, cette somme se réduit à $b_0$, tandis que le coefficient de $z$ au second membre vaut $1$. Ainsi $b_0=1$. Pour $n\ge2$, le coefficient de $z^n$ au second membre vaut zéro. Après multiplication par $n!$, pour tout $n\ge2$,
$$\boxed{\sum_{p=0}^{n-1}\binom np b_p=0}.$$

### Q33
> [!INDICATION]
> À l'indice $n$, quelle est la dernière inconnue présente dans la somme de Q32 ? En déduire jusqu'à quel indice écrire la relation.

#### Solution

La dernière inconnue est $b_{n-1}$, accompagnée du coefficient $\binom n{n-1}=n$. Pour trouver $b_1$ à $b_4$, il faut donc les indices $2$ à $5$. Avec $b_0=1$, on obtient successivement
$$\begin{aligned}
1+2b_1&=0,\\
1+3b_1+3b_2&=0,\\
1+4b_1+6b_2+4b_3&=0,\\
1+5b_1+10b_2+10b_3+5b_4&=0.
\end{aligned}$$
La première ligne donne $b_1=-1/2$ ; la deuxième impose alors $3b_2=1/2$. Dans la troisième, les termes connus s'annulent. Dans la quatrième, leur somme vaut $1/6$. Ainsi
$$\boxed{(b_1,b_2,b_3,b_4)=\left(-\tfrac12,\tfrac16,0,-\tfrac1{30}\right)}.$$

### Q34
> [!INDICATION]
> Comparer la fonction génératrice en $z$ et en $-z$. Peut-on corriger son terme linéaire pour obtenir une fonction paire ?

#### Solution

Notons $F(z)=z/(e^z-1)$ avec le prolongement $F(0)=1$. Pour $z$ non nul assez petit,
$$\begin{aligned}
F(-z)&=\frac{ze^z}{e^z-1}\\
&=z+F(z).
\end{aligned}$$
La fonction $H(z)=F(z)+z/2$ vérifie donc $H(-z)=H(z)$. Par unicité du développement en série entière, tous ses coefficients d'indices impairs sont nuls. Aux degrés impairs au moins égaux à $3$, les coefficients de $H$ sont exactement $b_{2p+1}/(2p+1)!$. On obtient, pour tout $p\ge1$,
$$\boxed{b_{2p+1}=0}.$$

> [!PIEGE]
> La fonction $F$ elle-même n'est pas paire : son coefficient linéaire vaut $-1/2$. Il ne faut donc pas inclure $p=0$ dans la conclusion.

### Q35
> [!INDICATION]
> Développer la définition binomiale en classant les puissances de $X$ dans l'ordre décroissant. Le terme constant fournit un contrôle immédiat.

#### Solution

Le coefficient de $X^{m-k}$ est $\binom mk b_k$. Pour $m=3$, par exemple, les coefficients dans l'ordre décroissant sont $b_0,3b_1,3b_2,b_3$. Avec les valeurs de Q32 et Q33, on trouve
$$\begin{aligned}
B_0(X)&=1,\\
B_1(X)&=X-\frac12,\\
B_2(X)&=X^2-X+\frac16,\\
B_3(X)&=X^3-\frac32X^2+\frac12X.
\end{aligned}$$
Chacun est bien unitaire et sa valeur en zéro redonne le nombre $b_m$ correspondant.

### Q36
> [!INDICATION]
> En $1$, séparer le dernier terme de la somme définissant $B_m$. Pour la dérivée, comparer les coefficients des puissances de même degré avec ceux de $B_{m-1}$.

#### Solution

Pour $m\ge2$, on a
$$B_m(1)-b_m=\sum_{k=0}^{m-1}\binom mk b_k.$$
Le second membre est nul d'après Q32. Ainsi **$B_m(1)=B_m(0)=b_m$ pour $m\ge2$**.

Pour la dérivée, le terme constant disparaît et l'indice $k$ va jusqu'à $m-1$. En utilisant l'identité $(m-k)\binom mk=m\binom{m-1}k$, on obtient
$$\begin{aligned}
B_m'(X)&=\sum_{k=0}^{m-1}(m-k)\binom mk b_kX^{m-1-k}\\
&=m\sum_{k=0}^{m-1}\binom{m-1}k b_kX^{m-1-k}\\
&=mB_{m-1}(X).
\end{aligned}$$
Cette seconde propriété vaut dès $m=1$. La première, en revanche, échoue pour $B_1$ : ses valeurs aux bornes sont opposées. Cette distinction explique le premier terme de la formule des trapèzes dans la suite.

### III.B — Développement asymptotique de l'erreur dans la méthode des trapèzes

### Q37
> [!INDICATION]
> Découper l'intégrale aux points entiers. Sur une maille, remplacer la partie fractionnaire par une expression affine et intégrer par parties.

#### Solution

Écrivons $\{x\}=x-\lfloor x\rfloor$. Sur $[k,k+1[$, on a $B_1(\{x\})=x-k-1/2$. Pour calculer l'intégrale jusqu'à $k+1$, on utilise le prolongement polynomial de cette expression : changer la valeur en un seul point ne change pas l'intégrale. Il vient
$$\begin{aligned}
\int_k^{k+1}B_1(\{x\})g'(x)\,dx
&=\left[(x-k-\tfrac12)g(x)\right]_k^{k+1}-\int_k^{k+1}g(x)\,dx\\
&=\frac{g(k+1)+g(k)}2-\int_k^{k+1}g(x)\,dx .
\end{aligned}$$
Les demi-sommes aux bornes sont précisément les trapèzes de largeur unité. En notant $U_n(g)=\sum_{k=0}^{n-1}(g(k)+g(k+1))/2$, on conclut que
$$\boxed{\int_0^n g(x)\,dx=U_n(g)-\int_0^n B_1(\{x\})g'(x)\,dx}.$$

> [!PIEGE]
> À droite de la maille, le terme de bord de l'intégration par parties utilise $B_1(1)=1/2$, valeur du prolongement depuis la gauche. Remplacer cette valeur par $B_1(\{k+1\})=-1/2$ ferait disparaître la demi-somme cherchée.

### Q38
> [!INDICATION]
> Dans l'intégrale restante, choisir une primitive à l'aide de Q36. Travailler encore maille par maille pour voir ce qui arrive aux termes de bord intérieurs.

> [!INDICATION]
> Nommer l'intégrale contenant la dérivée d'ordre $r$ de $g$. Établir une relation entre deux intégrales consécutives avant d'itérer : elle fixe les signes et les factorielles.

#### Solution

Notons $D_r=g^{(r)}(n)-g^{(r)}(0)$ et
$$J_r=\int_0^n B_r(\{x\})g^{(r)}(x)\,dx.$$
Pour $p\ge2$, sur la maille d'indice $k$, une primitive de $B_{p-1}(x-k)$ est $B_p(x-k)/p$. Dans le calcul de $J_{p-1}$, l'intégration par parties donne donc le terme de bord
$$\frac{B_p(1)g^{(p-1)}(k+1)-B_p(0)g^{(p-1)}(k)}p.$$
Cette fois, Q36 donne la **même valeur $b_p$ aux deux extrémités**. Ainsi, après sommation en $k$, toutes les contributions aux points intérieurs s'annulent deux à deux. Il ne reste que $b_p D_{p-1}/p$. L'intégrale qui suit l'intégration par parties est $-J_p/p$. En résumé,
$$J_{p-1}=\frac{b_p}pD_{p-1}-\frac1pJ_p.$$

Au départ, Q37 donne $\int_0^n g=U_n(g)-J_1$. La première substitution donne le terme de bord $-b_2D_1/2$ et le reste $+J_2/2$.

Plus généralement, si le reste au rang $p-1$ est $(-1)^{p-1}J_{p-1}/(p-1)!$, la substitution produit le terme de bord $(-1)^{p-1}b_pD_{p-1}/p!$ et le nouveau reste $(-1)^pJ_p/p!$. D'où, pour tout $m\ge2$,
$$\boxed{\int_0^n g(x)\,dx=U_n(g)+\sum_{p=2}^m\frac{(-1)^{p-1}b_p}{p!}D_{p-1}+\frac{(-1)^m}{m!}J_m}.$$

### Q39
> [!INDICATION]
> Passer de $[0,n]$ à $[a,b]$ par une transformation affine. Suivre séparément le facteur de longueur, les dérivées aux bornes et le changement de variable dans le reste.

> [!INDICATION]
> Pour majorer le reste, distinguer la borne universelle du polynôme de Bernoulli et la borne de la dérivée de $f$. Tester la dépendance annoncée de la constante en multipliant $f$ par un scalaire.

> [!INDICATION]
> Pour obtenir le grand $O$ du développement final, on dispose de la formule à tout rang. Choisir le rang en fonction de la première puissance que l'on veut laisser dans le grand $O$.

#### Solution

**Changement d'échelle.** Posons $\ell=b-a$, $h=\ell/n$ et $g(u)=f(a+hu)$. Alors $h\int_0^n g=\int_a^b f$ et $hU_n(g)=T_n(f)$. Chaque dérivation par rapport à $u$ fournit un facteur $h$ :
$$g^{(r)}(u)=h^r f^{(r)}(a+hu).$$
Utilisons Q38 à l'indice **$2m$**, puis multiplions toute la formule par $h$. Les termes de bord d'indice impair au moins égal à 3 sont nuls par Q34. Pour un indice pair $2p$, le signe est négatif et la puissance de $h$ est $h\cdot h^{2p-1}=h^{2p}$. Il vient
$$\int_a^b f(x)\,dx=T_n(f)-\sum_{p=1}^m\frac{\gamma_{2p}}{n^{2p}}+\rho_{2m}(n),$$
où
$$\boxed{\gamma_{2p}=\frac{\ell^{2p}b_{2p}}{(2p)!}\bigl(f^{(2p-1)}(b)-f^{(2p-1)}(a)\bigr)}.$$
En particulier, le premier coefficient est $\gamma_2=\ell^2(f'(b)-f'(a))/12$. Pour une fonction convexe, son signe est cohérent avec une surestimation de l'intégrale par les trapèzes.

**Reste et constante.** Le reste de rang pair a un signe $+$ devant son intégrale. En revenant à $x=a+hu$ dans cette intégrale, on trouve
$$\boxed{\rho_{2m}(n)=\frac{h^{2m}}{(2m)!}\int_a^b B_{2m}\left(\left\{\frac{x-a}{h}\right\}\right)f^{(2m)}(x)\,dx}.$$
La partie fractionnaire reste entre $0$ et $1$. Le polynôme est donc majoré en valeur absolue par $M_{2m}=\max_{[0,1]}|B_{2m}|$. Il en résulte
$$|\rho_{2m}(n)|\le
\frac{\ell^{2m+1}M_{2m}}{(2m)!\,n^{2m}}\|f^{(2m)}\|_{\infty,[a,b]}.$$
Le facteur devant la norme, une fois $n^{-2m}$ extrait, ne dépend que de $m,a,b$. **La constante de la borne complète dépend aussi de $f$**, à moins que l'on n'impose d'avance une borne sur la norme de sa dérivée. La restriction de dépendance écrite dans le sujet n'est pas réalisable telle quelle.

Pour le vérifier sans se limiter à la méthode de majoration choisie, prenons $n=1$ et $f_A(x)=A\cos(2\pi(x-a)/\ell)$. L'intégrale sur une période est nulle, et toutes les dérivées ont mêmes valeurs aux deux bornes : tous les $\gamma_{2p}$ sont nuls. Or les deux évaluations des trapèzes valent $A$, donc $T_1(f_A)=A\ell$. Le reste est nécessairement $-A\ell$. Aucune constante ne peut le borner en module indépendamment de $A$.

**Développement asymptotique.** Pour $f$ fixée, la borne est bien uniforme en $n$. Au rang $2m$, elle donne un reste en $O(n^{-2m})$ ; cela ne suffit pas, à ce seul rang, pour justifier un reste en $O(n^{-2m-2})$. Appliquons plutôt la formule au rang $2m+2$. En isolant $T_n(f)$, on peut regrouper le terme $\gamma_{2m+2}/n^{2m+2}$ et le reste de ce nouveau rang dans le même grand $O$. Finalement,
$$\boxed{T_n(f)=\int_a^b f(x)\,dx+\sum_{p=1}^m\frac{\gamma_{2p}}{n^{2p}}+O(n^{-2m-2})}.$$

## Bilan

- **Exactitude.** Sur des nœuds imposés, intégrer la base de Lagrange donne les seuls poids possibles pour l'exactitude jusqu'au degré $n$. Un test réussi ne détermine pas à lui seul l'ordre exact : il faut aussi établir où l'exactitude cesse.
- **Optimalité.** Le carré du polynôme nodal donne l'obstruction au degré $2n+2$. La division euclidienne par $p_{n+1}$ explique comment atteindre tous les degrés jusqu'à $2n+1$. C'est un exemple où le choix du diviseur est dicté par le produit scalaire.
- **Estimation.** Le noyau de Peano sépare ce qui dépend de la formule de ce qui dépend de $f$. Pour les trapèzes, son signe contrôle le sens de l'erreur pour une fonction convexe, et son intégrale en valeur absolue donne la constante de la borne.
- **Accélération.** Le premier terme de $T_n(f)-\int_a^b f$ est $\gamma_2/n^2$. Doubler $n$ divise ce terme par quatre sans changer $\gamma_2$. Ainsi la combinaison $(4T_{2n}(f)-T_n(f))/3$ approche l'intégrale avec une erreur en $O(n^{-4})$ pour la fonction régulière de la partie III : c'est l'intérêt pratique de connaître les puissances du développement.
