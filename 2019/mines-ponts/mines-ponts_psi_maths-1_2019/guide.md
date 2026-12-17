# Mines-Ponts PSI — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le développement de $e^x$ a pour terme général $x^n/n!$. Que devient sa croissance si l'on multiplie chaque terme par $n^r$, puis si l'on ne garde que les indices multiples d'un entier $p$ ? C'est la question posée pour
$$S_{r,p}(z)=\sum_{n=1}^{\infty}\frac{(pn)^r}{(pn)!}z^{pn}.$$

L'équivalent à démontrer, noté $H_{r,p}$, est $S_{r,p}(x)\sim x^r e^x/p$ lorsque $x\to+\infty$. La preuve s'organise en quatre parties :

- **I, Q1 à Q2.** Établir la convergence et reconnaître deux séries usuelles. L'indice initial importe pour les formules exactes.
- **II, Q3 à Q9.** Pour $p=1$, interpréter le quotient à étudier comme une espérance. La concentration d'une variable de Poisson fournit un minorant ; ses moments d'ordres entiers fourniront le majorant.
- **III, Q10 à Q17.** Repérer le plus grand terme de la série et montrer qu'il est négligeable devant la somme. Ce fait permet d'utiliser une sommation par différences, puis les racines $p$-ièmes de l'unité.
- **IV, Q18 à Q20.** Résoudre une équation différentielle par série entière et rapprocher ses coefficients de ceux d'une série déjà étudiée.

**Organisation des 3 heures, sans calculatrice.** Une répartition possible est de consacrer 15 minutes à la partie I, 45 à la partie II, 75 à la partie III, 35 à la partie IV et 10 à la relecture. La difficulté principale se situe en Q13–Q16 : il faut distinguer ce qui est fixé de ce qui varie avec $x$. En cas de blocage, Q15 est un calcul géométrique indépendant, et Q18–Q19 peuvent être abordées sans avoir achevé la partie III.

## Partie I — Généralités, cas particuliers

Le critère de d'Alembert est adapté aux factorielles. Une fois la convergence connue pour toute valeur de la variable complexe, on pourra évaluer les séries aussi bien sur l'axe réel que sur des directions complexes.

### Q1
> [!INDICATION]
> Comparer les coefficients de rangs $n+1$ et $n$. Combien de facteurs reste-t-il au dénominateur après simplification des factorielles ?

> [!INDICATION]
> Pour passer de la première série à la seconde, chercher une substitution portant uniquement sur la variable.

#### Solution

Fixons $p\ge1$ et $r>0$, et notons $a_n=(pn)^r/(pn)!$. Pour $n\ge1$, les coefficients sont strictement positifs et vérifient
$$\frac{a_{n+1}}{a_n}
=\left(1+\frac{1}{n}\right)^r\frac{1}{(pn+1)(pn+2)\cdots(pn+p)}.$$

Le facteur en puissance tend vers $1$, tandis que le produit du dénominateur tend vers $+\infty$. À $w\ne0$ fixé, le quotient des modules de deux termes successifs de $\sum a_n w^n$ tend donc vers zéro. Il y a convergence absolue par d'Alembert ; elle est immédiate pour $w=0$.

Soit maintenant $z\in\mathbb C$. Le choix $w=z^p$ donne exactement les termes $a_n z^{pn}$ de la seconde série. **Chacune des deux séries converge absolument en tout point et a donc pour rayon $+\infty$.**

> [!PIEGE]
> Vue comme série en toutes les puissances de $z$, la seconde série a des coefficients nuls entre les degrés multiples de $p$ si $p\ge2$. Le quotient de deux coefficients consécutifs en degré n'est alors pas toujours défini. La substitution évite cette difficulté.

### Q2
> [!INDICATION]
> Comparer les degrés présents avec ceux de l'exponentielle et de sa partie paire. Vérifier ensuite le terme constant.

#### Solution

Pour $r=0$, le numérateur de chaque terme de la somme vaut $1$. Pour $p=1$, tous les degrés strictement positifs interviennent. Pour $p=2$, ce sont les degrés pairs strictement positifs. Ainsi, pour tout réel $x$,
$$S_{0,1}(x)=e^x-1,$$
$$S_{0,2}(x)=\frac{e^x+e^{-x}}{2}-1.$$

La seconde formule est aussi $S_{0,2}(x)=\cosh x-1$. Dans la première, le terme constant est négligeable devant $e^x$ à $+\infty$. Dans la seconde, $e^{-x}$ et le terme constant le sont également. On obtient donc
$$\boxed{S_{0,1}(x)\sim e^x},\qquad x\to+\infty,$$
$$\boxed{S_{0,2}(x)\sim \tfrac12 e^x},\qquad x\to+\infty.$$

## Partie II — Une démonstration probabiliste de $H_{r,1}$

On fixe $r>0$. Pour chaque paramètre $x>0$, seules les probabilités $\mathbb P(X_x=n)$ de la loi de Poisson seront utilisées : il n'est pas nécessaire de connaître les relations entre les variables correspondant à des paramètres différents.

### Q3
> [!INDICATION]
> Écrire la formule de transfert pour la fonction $n\mapsto(n/x)^r$. Séparer ce qui dépend de l'indice de sommation de ce qui dépend du seul paramètre $x$.

#### Solution

Pour tout entier $n\ge0$, la probabilité de l'événement $\{X_x=n\}$ est $e^{-x}x^n/n!$. La variable $Z_x=X_x/x$ est positive ou nulle. Son moment d'ordre $r$ se calcule donc par une série à termes positifs ou nuls :
$$\begin{aligned}
\mathbb E(Z_x^r)
&=\sum_{n=0}^{\infty}\left(\frac{n}{x}\right)^r e^{-x}\frac{x^n}{n!}\\
&=\frac{e^{-x}}{x^r}\sum_{n=1}^{\infty}\frac{n^r x^n}{n!}.
\end{aligned}$$

Le terme de rang zéro disparaît parce que $r>0$. Q1 garantit la convergence de la dernière série : la variable admet bien une espérance finie. Ainsi,
$$\boxed{\mathbb E(Z_x^r)=\frac{S_{r,1}(x)}{x^r e^x}}.$$

Cette identité est exacte pour tout $x>0$. Il suffit désormais d'étudier le moment normalisé du membre de gauche.

### Q4
> [!INDICATION]
> Comment la variance change-t-elle lorsqu'on divise une variable aléatoire par un réel fixé ? Appliquer ensuite Bienaymé-Tchebychev à la variable normalisée.

#### Solution

Pour une loi de Poisson de paramètre $x$, l'espérance et la variance valent $x$. La division de $X_x$ par $x$ divise son espérance par $x$ et sa variance par $x^2$. On obtient donc $\mathbb E(Z_x)=1$ et $\operatorname{Var}(Z_x)=1/x$.

Pour une variable de variance finie, l'inégalité de Bienaymé-Tchebychev majore la probabilité d'un écart à la moyenne d'au moins $a>0$ par la variance divisée par $a^2$. Ici, avec $a=x^{-1/3}$,
$$\begin{aligned}
\mathbb P\bigl(|Z_x-1|\ge x^{-1/3}\bigr)
&\le \frac{x^{-1}}{x^{-2/3}}\\
&=x^{-1/3}.
\end{aligned}$$

**La probabilité demandée tend donc vers zéro.**

> [!METHODE]
> Comparer le seuil à l'écart-type. Ici le seuil $x^{-1/3}$ tend vers zéro, mais il représente $x^{1/6}$ fois l'écart-type de $Z_x$. Il devient donc grand à l'échelle des fluctuations que mesure la variance.

### Q5
> [!INDICATION]
> Sur quel événement dispose-t-on d'une minoration déterministe de $Z_x^r$ ? En dehors de cet événement, conserver seulement la positivité.

> [!INDICATION]
> Pour contrôler la probabilité de cet événement, comparer son complémentaire à celui des écarts étudiés en Q4, en écrivant les inégalités sur $Z_x$.

#### Solution

Pour $x>1$, le seuil $a_x=1-x^{-1/3}$ est strictement positif. Sur l'événement $A_x=\{Z_x\ge a_x\}$, la croissance de la puissance d'exposant $r$ donne $Z_x^r\ge a_x^r$. Ailleurs, $Z_x^r\ge0$. On a donc, sur tout l'espace probabilisé,
$$Z_x^r\ge a_x^r\mathbf{1}_{A_x}.$$

L'espérance de l'indicatrice est la probabilité de l'événement. Il en résulte
$$\boxed{\mathbb E(Z_x^r)\ge(1-x^{-1/3})^r\mathbb P(Z_x\ge1-x^{-1/3})}.$$

Si $Z_x<a_x$, alors $1-Z_x>x^{-1/3}$. Ainsi $\mathbb P(A_x^c)$ est majorée par la probabilité de Q4 et tend vers zéro. Le facteur $\mathbb P(A_x)$ tend vers $1$, de même que $a_x^r$. **Le minorant obtenu tend vers $1$.**

> [!PIEGE]
> Un événement de probabilité proche de $1$ suffit ici pour minorer l'espérance d'une variable positive. Il ne suffit pas pour la majorer : les grandes valeurs de $Z_x^r$ sur l'événement restant pourraient encore contribuer à l'espérance.

### Q6
> [!INDICATION]
> Évaluer le produit $Y_{x,N}$ sur chaque événement $\{X_x=n\}$, sans le développer. Séparer les cas où le produit contient ou non un facteur nul.

#### Solution

Soit $N\ge1$. Quand $X_x=n<N$, le facteur d'indice $k=n$ dans $\prod_{k=0}^{N-1}(n-k)$ vaut zéro. Quand $n\ge N$, le produit contient les $N$ entiers consécutifs de $n-N+1$ à $n$, et vaut $n!/(n-N)!$.

En particulier $Y_{x,N}\ge0$. On calcule par transfert :
$$\begin{aligned}
\mathbb E(Y_{x,N})
&=\sum_{n=N}^{\infty}\frac{n!}{(n-N)!}e^{-x}\frac{x^n}{n!}\\
&=e^{-x}x^N\sum_{j=0}^{\infty}\frac{x^j}{j!}\\
&=x^N.
\end{aligned}$$

La somme est finie : **$Y_{x,N}$ est intégrable, d'espérance $x^N$.**

> [!METHODE]
> Pour une loi de Poisson, les produits décroissants sont adaptés au dénominateur $n!$ de la probabilité. Le calcul de leur espérance se ramène à un simple décalage de la série exponentielle.

### Q7
> [!INDICATION]
> Dans l'espace des polynômes de degré au plus $N$, que peut-on dire de $N+1$ polynômes de degrés tous distincts ?

> [!INDICATION]
> Une fois $T^N$ décomposé, examiner son coefficient dominant et sa valeur en zéro. Ces deux informations évitent de calculer tous les coefficients de la décomposition.

#### Solution

Pour $j\ge1$, le polynôme $H_j=\prod_{i=0}^{j-1}(T-i)$ est unitaire de degré $j$. Avec $H_0=1$, la famille a des degrés échelonnés de $0$ à $N$ ; elle est libre et compte autant d'éléments que la dimension de $\mathbb R_N[T]$. C'est une base. Écrivons
$$T^N=\sum_{k=0}^{N}a_kH_k.$$

Seul $H_N$ contribue au coefficient de $T^N$, d'où $a_N=1$. Tous les $H_k$ d'indice $k\ge1$ ont $T$ en facteur. L'évaluation en zéro donne donc $a_0=0$ puisque $N\ge1$. En substituant $X_x$ à $T$, pour tout $x>0$, on obtient bien
$$X_x^N=\sum_{k=1}^{N}a_kY_{x,k}.$$

Les coefficients proviennent d'une identité polynomiale : ils ne dépendent pas de $x$. Chaque terme est intégrable par Q6. En prenant l'espérance et en divisant par $x^N$, on obtient
$$\begin{aligned}
\mathbb E(Z_x^N)
&=\sum_{k=1}^{N}a_k x^{k-N}\\
&=1+\sum_{k=1}^{N-1}a_k x^{k-N}.
\end{aligned}$$

Tous les exposants de la dernière somme sont strictement négatifs. Ainsi
$$\boxed{\mathbb E(Z_x^N)\underset{x\to+\infty}{\longrightarrow}1}.$$

### Q8
> [!INDICATION]
> Examiner la courbure de la fonction $t\mapsto t^s$ lorsque $0<s<1$. À quel point sa tangente a-t-elle l'expression affine suggérée par l'énoncé ?

> [!INDICATION]
> Traiter séparément l'exposant nul, puis utiliser la décomposition de $r$ en sa partie entière et sa partie fractionnaire.

#### Solution

Par définition, $N=\lfloor r\rfloor$ et $0\le s=r-N<1$. Si $s=0$, les deux membres de l'inégalité sur $t^s$ valent $1$ pour tout $t\ge0$, avec la convention de l'énoncé.

Si $0<s<1$, la dérivée seconde de $t^s$ sur $]0,+\infty[$ est $s(s-1)t^{s-2}<0$. La fonction est donc concave et sa courbe est au-dessous de sa tangente en $1$. En ce point, la valeur est $1$ et la pente est $s$. D'où
$$t^s\le 1+s(t-1).$$

À $t=0$, l'inégalité subsiste par continuité. Multiplions ensuite par $t^N\ge0$. Le membre de gauche devient $t^r$, tandis que celui de droite devient $(1-s)t^N+st^{N+1}$. Le choix $t=Z_x$ donne
$$\boxed{Z_x^r\le(1-s)Z_x^N+sZ_x^{N+1}}.$$

Cette écriture vaut aussi si $0<r<1$ : alors $N=0$ et $Z_x^0$ est la variable constante $1$, même sur $\{X_x=0\}$.

### Q9
> [!INDICATION]
> Placer le moment recherché entre le minorant de Q5 et l'espérance du majorant de Q8. De quelles limites dispose-t-on pour les deux extrémités ?

#### Solution

Le minorant de Q5 tend vers $1$. Pour le majorant, les coefficients $1-s$ et $s$ sont positifs ou nuls. La linéarité et la croissance de l'espérance donnent
$$\mathbb E(Z_x^r)\le(1-s)\mathbb E(Z_x^N)+s\mathbb E(Z_x^{N+1}).$$

Le moment d'ordre $N+1$ tend vers $1$ par Q7. C'est aussi vrai du moment d'ordre $N$ par Q7 si $N\ge1$, et par l'identité $\mathbb E(Z_x^0)=1$ sinon. Le majorant tend donc vers $(1-s)+s$, c'est-à-dire $1$. Par encadrement,
$$\mathbb E(Z_x^r)\underset{x\to+\infty}{\longrightarrow}1.$$

Q3 identifie cette espérance au quotient de la série par $x^r e^x$. Cela prouve, pour tout $r>0$,
$$\boxed{S_{r,1}(x)\underset{x\to+\infty}{\sim}x^r e^x}.$$

## Partie III — Démonstration de $H_{r,p}$ pour $p\ge 2$

On fixe $p\ge2$ et $r>0$. On note $u_n(x)=n^r x^n/n!$ et $B(x)=x^r e^x$ pour $x>0$. La somme des $u_n(x)$ est équivalente à $B(x)$ ; il faut maintenant distinguer ce qui se passe sur l'axe réel positif de ce qui se passe après rotation de l'argument.

### Q10
> [!INDICATION]
> Mettre un facteur $t$ en évidence dans $t^{1-r}(t-1)^r$ pour lire ses variations sur $[1,+\infty[$.

> [!INDICATION]
> Comparer $u_n(x)$ à $u_{n-1}(x)$ en choisissant $n$ comme variable entière dans $\varphi_x$. Vérifier à part le premier pas de la suite.

#### Solution

Posons $g(t)=t(1-1/t)^r$. Sur $[1,+\infty[$, les facteurs $t$ et $(1-1/t)^r$ sont croissants, le second passant de zéro à des valeurs strictement positives. Leur produit est strictement croissant. Il est continu, vaut zéro en $1$ et est équivalent à $t$ à l'infini.

L'équation $g(t)=x$ a donc pour chaque $x>0$ une unique solution $t_x>1$. Puisque $\varphi_x(t)=g(t)-x$, son signe est strictement négatif sur $[1,t_x[$, nul en $t_x$ et strictement positif sur $]t_x,+\infty[$.

Pour $n\ge2$, les termes consécutifs sont strictement positifs et
$$\begin{aligned}
\frac{u_n(x)}{u_{n-1}(x)}
&=\frac{x}{n}\left(\frac{n}{n-1}\right)^r\\
&=\frac{x}{g(n)}.
\end{aligned}$$

Le quotient est supérieur ou égal à $1$ exactement pour $n\le t_x$. Comme $u_0(x)=0$ et $u_1(x)=x$, la suite croît jusqu'à l'indice $\lfloor t_x\rfloor$ inclus, puis décroît à partir de cet indice. En particulier,
$$\boxed{M_x=u_{\lfloor t_x\rfloor}(x)}.$$

Si $t_x$ est entier, le quotient au rang $t_x$ vaut exactement $1$. Deux termes voisins atteignent alors le maximum ; la formule de $M_x$ reste valable.

### Q11
> [!INDICATION]
> L'équivalence $g(t)\sim t$ ne donne pas la limite d'une différence avec $t$. Pousser le développement de $(1-1/t)^r$ jusqu'au premier ordre.

> [!INDICATION]
> Pour encadrer un zéro d'une fonction croissante, tester le signe en deux points, l'un légèrement avant et l'autre légèrement après la position présumée.

#### Solution

Lorsque $t\to+\infty$, le développement au premier ordre de la puissance donne
$$\left(1-\frac1t\right)^r=1-\frac{r}{t}+o\left(\frac1t\right).$$

Après multiplication par $t$, on obtient $g(t)=t-r+o(1)$. Pour tout $\alpha$ fixé, $x+\alpha$ appartient au domaine de $g$ dès que $x$ est assez grand. Il vient
$$\begin{aligned}
\varphi_x(x+\alpha)
&=(x+\alpha)-r+o(1)-x\\
&=\alpha-r+o(1).
\end{aligned}$$

**La limite demandée vaut $\alpha-r$.** Pour en déduire la position du zéro, fixons $\varepsilon>0$. En choisissant successivement $\alpha=r-\varepsilon$ et $\alpha=r+\varepsilon$, on obtient des limites égales à $-\varepsilon$ et $+\varepsilon$. Pour $x$ assez grand, le premier point est donc avant le zéro et le second après :
$$x+r-\varepsilon<t_x<x+r+\varepsilon.$$

C'est précisément
$$\boxed{t_x=x+r+o(1)}\qquad(x\to+\infty).$$

### Q12
> [!INDICATION]
> Commencer par deux indices voisins de la forme $\lfloor x\rfloor+j$ et $\lfloor x\rfloor+j+1$, avec $j$ fixé. Relier ensuite les indices demandés par un produit fini.

#### Solution

Notons $q=\lfloor x\rfloor$. La différence $x-q$ reste dans $[0,1[$. Pour un entier relatif $j$ fixé, les indices $q+j$ sont donc strictement positifs pour $x$ assez grand, et
$$\frac{u_{q+j+1}(x)}{u_{q+j}(x)}
=\frac{x}{q+j+1}\left(1+\frac{1}{q+j}\right)^r.$$

Le premier facteur tend vers $1$ car $q+j+1=x+O(1)$. Le second tend aussi vers $1$ car $q+j\to+\infty$.

Si $k>0$, il suffit de multiplier ces quotients pour $j$ allant de $0$ à $k-1$ : le produit se simplifie en $u_{q+k}(x)/u_q(x)$ et tend vers $1$. Si $k<0$, on multiplie les quotients pour $j$ allant de $k$ à $-1$, puis on prend l'inverse. Le quotient recherché vaut identiquement $1$ si $k=0$. Dans tous les cas,
$$\boxed{u_{\lfloor x\rfloor+k}(x)\underset{x\to+\infty}{\sim}u_{\lfloor x\rfloor}(x)}.$$

### Q13
> [!INDICATION]
> Combien de termes contient la somme de l'indice $\lfloor x\rfloor-m$ à l'indice $\lfloor x\rfloor$, bornes comprises ? Normaliser chacun par le terme de droite.

> [!INDICATION]
> Comparer la tranche à la somme totale. Pour obtenir l'inégalité exacte demandée, conserver la marge entre le nombre de termes et $m$.

#### Solution

On fixe $m\ge1$ avant de faire tendre $x$ vers $+\infty$. Notons
$$A_m(x)=\sum_{i=q-m}^{q}u_i(x),\qquad q=\lfloor x\rfloor,$$
pour $x$ assez grand pour que les indices soient positifs. D'après Q12, chacun des $m+1$ termes de $A_m(x)$, divisé par $u_q(x)$, tend vers $1$. Ainsi
$$\frac{A_m(x)}{u_q(x)}\longrightarrow m+1.$$

Puisque la limite est strictement supérieure à $m$, **$A_m(x)\ge m u_q(x)$ pour $x$ assez grand.**

Pour la seconde assertion, la positivité des termes donne $A_m(x)\le S_{r,1}(x)$. Par conséquent,
$$\frac{u_q(x)}{B(x)}
\le \frac{u_q(x)}{A_m(x)}\,\frac{S_{r,1}(x)}{B(x)}.$$

Le premier facteur à droite tend vers $1/(m+1)$ et le second vers $1$ par Q9. Le produit tend vers $1/(m+1)$, nombre **strictement inférieur** à $1/m$. Il est donc inférieur à $1/m$ dès que $x$ est assez grand. Finalement,
$$\boxed{u_{\lfloor x\rfloor}(x)\le\frac{x^r e^x}{m}\quad\text{pour }x\text{ assez grand}}.$$

> [!PIEGE]
> De $S_{r,1}(x)\sim B(x)$, on ne peut pas déduire $S_{r,1}(x)\le B(x)$, même pour $x$ grand. C'est le terme supplémentaire dans la tranche de $m+1$ termes qui donne une marge stricte.

### Q14
> [!INDICATION]
> Dans la dernière borne de Q13, choisir d'abord $m$ en fonction d'une précision voulue, puis faire croître $x$.

> [!INDICATION]
> Le maximum n'est pas nécessairement à un décalage constant de $\lfloor x\rfloor$. Utiliser Q11 pour limiter le nombre de décalages possibles.

#### Solution

Soit $\varepsilon>0$. Choisissons $m$ tel que $1/m<\varepsilon$. D'après Q13, pour tout $x$ assez grand, $u_q(x)/B(x)$ est positif ou nul et majoré par $1/m$. Il tend donc vers zéro. Pour un entier relatif $k$ fixé, on a
$$\frac{u_{q+k}(x)}{B(x)}
=\frac{u_{q+k}(x)}{u_q(x)}\frac{u_q(x)}{B(x)}.$$

Le premier facteur tend vers $1$ par Q12. Ainsi **tout terme de rang $\lfloor x\rfloor+k$, avec $k$ fixé, est un $o(x^r e^x)$.**

Pour passer au maximum, posons $a=\lfloor r\rfloor$. Q11 donne $|t_x-x-r|<1$ pour $x$ assez grand. En utilisant $q\le x<q+1$ et $a\le r<a+1$, on obtient
$$q+a-1<t_x<q+a+3.$$

Par passage aux parties entières, l'indice $\lfloor t_x\rfloor$ est donc de la forme $q+j$ avec $a-1\le j\le a+2$. D'après Q10 et la positivité des termes,
$$0\le\frac{M_x}{B(x)}\le\sum_{j=a-1}^{a+2}\frac{u_{q+j}(x)}{B(x)}.$$

C'est une somme de quatre termes qui tendent chacun vers zéro. Par conséquent,
$$\boxed{M_x=o(x^r e^x)}\qquad(x\to+\infty).$$

> [!METHODE]
> Un résultat démontré pour chaque entier fixé ne s'applique pas directement à un entier qui dépend de $x$. Si cet entier reste dans un ensemble fini indépendant de $x$, majorer par la somme ou le maximum sur cet ensemble suffit.

### Q15
> [!INDICATION]
> Écrire la formule de la somme géométrique avant de prendre le module. Utiliser ensuite la convergence à $x$ fixé de la série à termes positifs étudiée en Q1.

#### Solution

L'hypothèse $z\ne1$ permet d'écrire
$$D_n=\frac{1-z^n}{1-z}.$$

Comme $|z|=1$, on a $|1-z^n|\le 1+|z^n|=2$. On dispose ainsi de la borne indépendante de $n$
$$\boxed{|D_n|\le\frac{2}{|1-z|}}.$$

Pour chaque $x>0$, la somme des $u_n(x)$ sur $n\ge1$ est $S_{r,1}(x)$, finie d'après Q1. La somme des $u_{n-1}(x)$ sur les mêmes indices est également finie : le décalage n'ajoute que $u_0(x)=0$. En multipliant les termes par $D_n$, leur module reste majoré par la constante ci-dessus fois le terme positif correspondant. **Les deux séries demandées sont donc absolument convergentes.**

### Q16
> [!INDICATION]
> Que vaut la différence de deux sommes géométriques partielles successives ? Faire un décalage d'indice pour la faire apparaître dans la somme proposée.

> [!INDICATION]
> Pour contrôler la somme des valeurs absolues des différences de $u_n(x)$, la couper à l'indice du maximum. Sur chaque morceau, le signe des différences est connu.

#### Solution

Fixons $x>0$ et écrivons $u_n=u_n(x)$. Pour un entier $L\ge1$, le décalage dans la première des deux sommes finies donne
$$\sum_{n=1}^{L}D_n(u_{n-1}-u_n)
=D_1u_0+\sum_{n=1}^{L-1}(D_{n+1}-D_n)u_n-D_Lu_L.$$

Le premier terme est nul. Dans la somme, $D_{n+1}-D_n=z^n$. Enfin, $D_L$ est borné par Q15 et $u_L\to0$ quand $L\to\infty$, car c'est le terme général d'une série convergente. En passant à la limite, avec la convergence absolue de Q15, on trouve
$$\boxed{\sum_{n=1}^{\infty}D_n(u_{n-1}-u_n)=S_{r,1}(zx)}.$$

Notons $h=\lfloor t_x\rfloor$. De $n=1$ à $n=h$, on a $|u_{n-1}-u_n|=u_n-u_{n-1}$. Cette première somme vaut $u_h-u_0$, soit $M_x$. À partir de $n=h+1$, la valeur absolue vaut $u_{n-1}-u_n$. La seconde somme vaut $u_h-\lim_{n\to\infty}u_n$, soit encore $M_x$. Ainsi,
$$\sum_{n=1}^{\infty}|u_{n-1}-u_n|=2M_x.$$

On peut maintenant utiliser l'inégalité triangulaire sans perdre le bénéfice des oscillations, déjà prises en compte dans $D_n$ :
$$\begin{aligned}
|S_{r,1}(zx)|
&\le\frac{2}{|1-z|}\sum_{n=1}^{\infty}|u_{n-1}-u_n|\\
&\le\frac{4M_x}{|1-z|}.
\end{aligned}$$

Cette borne vaut pour tout $x>0$. À $z\ne1$ fixé, le dénominateur est une constante strictement positive. Q14 donne
$$\boxed{S_{r,1}(zx)=o(x^r e^x)}\qquad(x\to+\infty).$$

> [!METHODE]
> Prendre d'emblée les modules des $z^n u_n$ redonnerait seulement la somme totale des $u_n$. La sommation par différences regroupe d'abord les phases $z^n$ en sommes partielles bornées ; le prix à payer est la variation totale des poids $u_n$, ici égale à deux fois leur maximum.

### Q17
> [!INDICATION]
> Pour un monôme de degré $n$, étudier l'effet de la somme des $p$ rotations de l'argument. Distinguer selon que $\xi^n$ vaut ou non $1$.

> [!INDICATION]
> Une fois l'identité exacte obtenue, séparer la direction réelle positive des autres directions pour utiliser les deux équivalences ou estimations déjà démontrées.

#### Solution

Avec $\xi=\exp(2\pi i/p)$, la condition $\xi^n=1$ équivaut à $p\mid n$. Dans ce cas, chaque terme de la somme $\sum_{k=0}^{p-1}\xi^{kn}$ vaut $1$. Dans le cas contraire, c'est une somme géométrique de raison différente de $1$ dont le numérateur $1-(\xi^n)^p$ vaut zéro. Ainsi
$$\frac1p\sum_{k=0}^{p-1}\xi^{kn}
=\begin{cases}
1 & \text{si }p\mid n,\\
0 & \text{sinon}.
\end{cases}$$

Pour tout réel $x$, Q1 permet d'évaluer les séries aux points $\xi^k x$. On permute la somme finie en $k$ et les séries convergentes en $n$ :
$$\begin{aligned}
\sum_{k=0}^{p-1}S_{r,1}(\xi^k x)
&=\sum_{n=1}^{\infty}\frac{n^r x^n}{n!}\sum_{k=0}^{p-1}\xi^{kn}\\
&=p\sum_{j=1}^{\infty}\frac{(pj)^r x^{pj}}{(pj)!}\\
&=pS_{r,p}(x).
\end{aligned}$$

Divisons cette identité par $B(x)$ pour $x>0$. Dans le membre de gauche, le terme $k=0$ divisé par $B(x)$ tend vers $1$ par Q9. Tous les autres termes divisés par $B(x)$ tendent vers zéro par Q16 : les $\xi^k$ correspondants ont un module égal à $1$ mais sont différents de $1$. Le nombre $p$ est fixé, donc on peut additionner ces limites. Finalement,
$$\boxed{S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{x^r e^x}{p}}.$$

## Partie IV — Application à une équation différentielle

Le coefficient de $f''$ dans l'équation s'annule à l'origine. On cherche une solution en série entière : l'identification des coefficients traitera aussi le point $t=0$. Il restera à vérifier les hypothèses du lemme de comparaison pour exploiter la partie III.

### Q18
> [!INDICATION]
> Dans $tf''(t)$, quel coefficient de la série de $f$ contribue au degré $n$ ? Examiner séparément le terme constant de l'équation.

> [!INDICATION]
> La récurrence ne fait d'abord que déterminer des coefficients candidats. Que reste-t-il à vérifier pour obtenir une solution sur toute la droite réelle ?

#### Solution

Supposons que $f(t)=\sum_{n\ge0}c_nt^n$ soit une solution représentée par une série entière sur $\mathbb R$. Par dérivation dans l'intervalle de convergence,
$$tf''(t)=\sum_{n=1}^{\infty}n(n+1)c_{n+1}t^n.$$

Il n'y a pas de terme constant dans cette expression, donc l'identité $tf''=f$ impose $c_0=0$. Au degré $n\ge1$, elle impose
$$c_{n+1}=\frac{c_n}{n(n+1)}.$$

Le coefficient initial de cette récurrence est donné par la normalisation : $c_1=f'(0)=1$. En multipliant les facteurs successifs, on trouve
$$c_n=\frac{1}{(1\cdot2\cdots(n-1))(2\cdot3\cdots n)}$$
pour $n\ge2$. La formule qui en résulte est également vraie au rang $1$ :
$$\boxed{c_0=0,\qquad c_n=\frac{1}{(n-1)!\,n!}\ \ (n\ge1)}.$$

Ces coefficients sont nécessaires, ce qui prouve qu'il y a **au plus une** solution de la forme demandée. Pour l'existence, formons la série ayant ces coefficients. Le quotient $c_{n+1}/c_n$ tend vers zéro, donc la série a un rayon de convergence infini. Elle peut être dérivée deux fois terme à terme pour tout réel $t$. La relation de récurrence et la valeur de $c_0$ donnent alors $tf''(t)=f(t)$, et le coefficient de degré $1$ assure $f'(0)=1$. **La solution cherchée existe donc bien sur $\mathbb R$.**

> [!PIEGE]
> Diviser l'équation par $t$ ferait disparaître le point où la condition initiale est donnée. En particulier, on ne peut pas invoquer en zéro un théorème d'unicité pour une équation résolue en $f''$ à coefficients continus.

### Q19
> [!INDICATION]
> Réécrire $c_n$ en fonction de $(n!)^2$, puis faire apparaître $(2n)!$ pour reconnaître un coefficient binomial auquel appliquer la formule de Stirling.

#### Solution

Puisque $(n-1)!=n!/n$, on a $c_n=n/(n!)^2$. On met alors en évidence le coefficient binomial central :
$$c_n=\frac{n}{(2n)!}\binom{2n}{n}.$$

Rappelons la formule de Stirling, $n!\sim\sqrt{2\pi n}(n/e)^n$. En l'utilisant au rang $2n$ au numérateur et au rang $n$ au dénominateur, on obtient
$$\begin{aligned}
\binom{2n}{n}
&\sim\frac{\sqrt{4\pi n}}{2\pi n}\,\frac{(2n/e)^{2n}}{(n/e)^{2n}}\\
&=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}$$

La multiplication par $n/(2n)!$ fournit
$$\boxed{c_n\underset{n\to\infty}{\sim}\frac{1}{\sqrt\pi}\frac{\sqrt n\,4^n}{(2n)!}}.$$

### Q20
> [!INDICATION]
> Prendre comme coefficients de comparaison l'équivalent trouvé en Q19. Vérifier les trois hypothèses du lemme avant d'identifier la série obtenue.

> [!INDICATION]
> Comparer le terme en $(2n)!$ au terme général de $S_{r,p}$. Il faut à la fois transformer $(4t)^n$ en une puissance de degré $2n$ et ajuster le facteur portant sur l'indice.

#### Solution

Définissons $b_0=0$ et, pour $n\ge1$,
$$b_n=\frac{\sqrt n\,4^n}{\sqrt\pi\,(2n)!}.$$

Vérifions les hypothèses du lemme de comparaison de l'énoncé :

- La série entière de coefficients $b_n$ a un rayon infini : à partir du rang $1$, le quotient $b_{n+1}/b_n$ vaut $4\sqrt{1+1/n}/((2n+1)(2n+2))$ et tend vers zéro.
- Les $b_n$ sont strictement positifs dès le rang $1$.
- L'équivalence $c_n\sim b_n$ est précisément celle de Q19.

Le lemme assure donc que $f(t)$ est équivalente à $\sum_{n\ge1}b_nt^n$ pour $t\to+\infty$. Identifions cette seconde somme. La factorielle $(2n)!$ indique $p=2$ et la racine de l'indice indique $r=1/2$. Pour $t\ge0$, on a $(4t)^n=(2\sqrt t)^{2n}$. Enfin, le numérateur de $S_{1/2,2}$ contient $\sqrt{2n}$ et non $\sqrt n$. Cela donne l'identité exacte
$$\begin{aligned}
\sum_{n=1}^{\infty}b_n t^n
&=\frac{1}{\sqrt{2\pi}}\sum_{n=1}^{\infty}\frac{(2n)^{1/2}(2\sqrt t)^{2n}}{(2n)!}\\
&=\frac{1}{\sqrt{2\pi}}S_{1/2,2}(2\sqrt t).
\end{aligned}$$

Lorsque $t\to+\infty$, l'argument $2\sqrt t$ tend aussi vers $+\infty$. Le résultat $H_{1/2,2}$ donne
$$S_{1/2,2}(2\sqrt t)\sim\frac12(2\sqrt t)^{1/2}e^{2\sqrt t}.$$

Comme $(2\sqrt t)^{1/2}=\sqrt2\,t^{1/4}$, il reste
$$\boxed{f(t)\underset{t\to+\infty}{\sim}\frac{t^{1/4}}{2\sqrt\pi}\,e^{2\sqrt t}}.$$

## Bilan

- **Passer d'une série à une espérance.** Le facteur $e^{-x}$ transforme les $x^n/n!$ en probabilités. Pour une puissance non entière, la concentration fournit ici le minorant, mais il faut encore contrôler les moments pour obtenir le majorant.
- **Comparer un terme maximal à une somme.** Il n'a pas été nécessaire de calculer un équivalent du maximum. Il suffit que, pour tout entier $m$ fixé, on trouve $m+1$ termes voisins comparables, et que le maximum reste à distance bornée des indices étudiés.
- **Exploiter des compensations.** La sommation par différences utilise les sommes partielles bornées d'une suite géométrique. La moyenne sur les racines de l'unité sélectionne ensuite exactement les indices multiples de $p$.
- **Relier coefficients et comportement à l'infini.** Pour l'équation différentielle, la récurrence détermine la série ; la vérification du rayon donne l'existence ; enfin, le lemme admis, avec sa condition de positivité, permet de passer de l'équivalent des coefficients à celui des sommes.

Pour vérifier le facteur $1/p$ sur un cas calculable, prendre $r=1$ et $p=2$ : en dérivant la série de $\cosh x$ puis en multipliant par $x$, on retrouve $S_{1,2}(x)=x\sinh x$, bien équivalent à $xe^x/2$.
