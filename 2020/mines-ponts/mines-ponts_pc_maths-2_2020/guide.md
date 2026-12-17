# Mines-Ponts PC — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment approcher une fonction sur un intervalle non borné, alors que le théorème d’approximation uniforme fourni par l’énoncé porte sur $[0,1]$ ? Le problème distingue deux types d’approximation : l’approximation uniforme après un changement de variable, et l’approximation pour une norme définie par une intégrale pondérée. C’est la seconde qui permet d’utiliser des projections orthogonales.

- **Partie I, Q1 à Q7.** Une intégrale définissant $\Gamma$ sert à sommer une série entière. Indépendamment, la géométrie du produit scalaire donne une expression exacte de l’erreur de projection sur un sous-espace de dimension finie.
- **Partie II, Q8 à Q17.** On construit le produit scalaire pondéré, puis des polynômes adaptés à ce produit scalaire. Le calcul important n’est pas celui de tous leurs coefficients : il suffit de contrôler leur degré et certains termes de bord pour prouver l’orthogonalité.
- **Partie III, Q18 à Q23.** On calcule d’abord l’erreur de projection pour des fonctions particulières, les exponentielles $f_k$. On les utilise ensuite comme intermédiaires pour approcher une fonction donnée.

**Organisation des 3 heures sans calculatrice.** On peut réserver 35 minutes à la partie I, 60 à la partie II, 70 à la partie III et 15 à la relecture. Les Q5 à Q11 et Q20 sont courtes. Les passages à détailler sont la domination en Q4, les intégrations par parties en Q16 et Q18, et l’ajustement des erreurs en fin d’épreuve. Les parties I et II peuvent être abordées indépendamment.

## Partie I — Résultats préliminaires

Il faut obtenir deux formules utilisables en partie III : l’une concerne une série infinie, l’autre une somme **finie** de carrés de coordonnées. Le passage de l’une à l’autre ne se fera qu’en Q18–Q19.

**I.1. Étude d’une série entière**

### Q1
> [!INDICATION]
> Couper l’intervalle d’intégration en $1$. Chercher une puissance de référence près de zéro et une exponentielle intégrable à l’infini.

#### Solution

Fixons $x>0$. L’intégrande de $\Gamma(x)$ est continu pour $t>0$. Lorsque $t\to0^+$, le facteur $e^{-t}$ tend vers $1$ : l’intégrande est équivalent à $t^{x-1}$. Or
$$\int_0^1 t^{x-1}\,dt=\frac1x<+\infty.$$
À l’autre borne, $t^{x-1}e^{-t/2}$ tend vers zéro. Ainsi $t^{x-1}e^{-t}=o(e^{-t/2})$, et la fonction de comparaison est intégrable sur $[1,+\infty[$. Les deux intégrales convergent.

Pour la stricte positivité, on peut minorer $\Gamma(x)$ par l’intégrale sur $[1,2]$ de son intégrande, continu et strictement positif sur ce segment. On a bien $\boxed{0<\Gamma(x)<+\infty}$.

### Q2
> [!INDICATION]
> Dans l’intégrale de $\Gamma(x+1)$, choisir le facteur à dériver pour retrouver l’intégrande de $\Gamma(x)$. Commencer sur un segment intérieur.

#### Solution

Soient $0<a<b$. Sur $[a,b]$, la fonction $t\mapsto t^x$ est de classe $C^1$ et $-e^{-t}$ est une primitive de $e^{-t}$. On obtient
$$\int_a^b t^xe^{-t}\,dt
=-b^xe^{-b}+a^xe^{-a}+x\int_a^b t^{x-1}e^{-t}\,dt.$$
Quand $b\to+\infty$, $b^xe^{-b}$ tend vers zéro. Quand $a\to0^+$, $a^x$ tend vers zéro puisque $x$ est **strictement** positif. Les intégrales aux deux membres ont des limites par Q1. Il reste
$$\boxed{\Gamma(x+1)=x\Gamma(x).}$$

> [!METHODE]
> Pour une intégration par parties sur un intervalle ouvert, l’identité sur $[a,b]$ permet de distinguer ce qu’il faut vérifier : les limites des termes de bord et la convergence des intégrales restantes.

### Q3
> [!INDICATION]
> Le quotient de deux coefficients consécutifs contient à la fois deux valeurs consécutives de $\Gamma$ et deux factorielles consécutives.

#### Solution

Puisque $\alpha>-1$, les arguments de $\Gamma$ qui figurent dans $a_n=\Gamma(n+\alpha+1)/n!$ sont positifs. Les coefficients sont donc non nuls et Q2 donne
$$
\begin{aligned}
\frac{a_{n+1}}{a_n}
&=\frac{\Gamma(n+\alpha+2)}{(n+1)\Gamma(n+\alpha+1)}\\
&=\frac{n+\alpha+1}{n+1}.
\end{aligned}
$$
Ce quotient tend vers $1$. Pour $x\ne0$, le quotient des valeurs absolues de deux **termes** consécutifs tend donc vers $|x|$. La règle de d’Alembert donne la convergence absolue pour $|x|<1$ et la divergence pour $|x|>1$ ; le cas $x=0$ est immédiat. Ainsi $\boxed{R=1}$. Le comportement en $1$ et en $-1$ n’est pas nécessaire pour déterminer le rayon.

### Q4
> [!INDICATION]
> Remplacer $\Gamma(n+\alpha+1)$ par son intégrale dans une somme partielle. Quelle série usuelle reconnaît-on dans l’intégrande ?

> [!INDICATION]
> Pour passer à la limite, majorer la valeur absolue de la somme partielle en remplaçant $x$ par $|x|$. Vérifier l’intégrabilité du majorant aux deux bornes.

#### Solution

Pour $|x|<1$, la linéarité de l’intégrale pour une somme finie donne
$$\sum_{n=0}^N a_nx^n
=\int_0^\infty t^\alpha e^{-t}\sum_{n=0}^N\frac{(xt)^n}{n!}\,dt.$$
Pour tout $t>0$, la somme intérieure tend vers $e^{xt}$. En outre,
$$\left|t^\alpha e^{-t}\sum_{n=0}^N\frac{(xt)^n}{n!}\right|
\le t^\alpha e^{-(1-|x|)t}.$$
Le majorant ne dépend pas de $N$. Il est intégrable près de zéro car $\alpha>-1$, et à l’infini car $1-|x|>0$. Par convergence dominée, la somme cherchée est donc l’intégrale de $t^\alpha e^{-(1-x)t}$.

Pour l’évaluer, remarquons que, pour $c>0$ et $s>0$, le changement de variable $u=ct$ donne
$$\int_0^\infty t^{s-1}e^{-ct}\,dt=c^{-s}\Gamma(s).$$
Il suffit de prendre $c=1-x$ et $s=\alpha+1$ :
$$\boxed{\sum_{n=0}^{\infty}a_nx^n=\frac{\Gamma(\alpha+1)}{(1-x)^{\alpha+1}}.}$$

> [!PIEGE]
> Pour $x<0$, les termes ne sont pas tous positifs. Il faut distinguer l’exponentielle contenant $|x|$, qui sert à dominer, et celle contenant $x$, que l’on intègre à la limite.

**I.2. Projections orthogonales**

### Q5
> [!INDICATION]
> Pour caractériser le projeté $y$, indiquer à quel espace appartient $y$ et à quel espace appartient l’erreur $x-y$.

#### Solution

On note $F^\perp$ l’ensemble des vecteurs orthogonaux à tout vecteur de $F$. Le théorème de projection sur un sous-espace de **dimension finie** donne $E=F\oplus F^\perp$, même si $E$ est de dimension infinie.

**La projection orthogonale sur $F$ est l’application $\pi_F$ qui associe à chaque $x$ sa composante dans $F$ selon cette décomposition.** Autrement dit, $y=\pi_F(x)$ si et seulement si $y\in F$ et $x-y\in F^\perp$. Deux vecteurs satisfaisant ces conditions auraient une différence dans $F\cap F^\perp=\{0\}$, d’où l’unicité.

### Q6
> [!INDICATION]
> Écrire le projeté dans la base de $F$, puis prendre le produit scalaire de l’erreur avec un vecteur de cette base.

#### Solution

Écrivons $y=\pi_F(x)=\sum_{i=1}^n c_i e_i$. Pour chaque $j$, la condition d’orthogonalité impose $\langle y,e_j\rangle=\langle x,e_j\rangle$. Le membre de gauche vaut $c_j$ puisque $\langle e_i,e_j\rangle=\delta_{ij}$. On obtient
$$\boxed{\pi_F(x)=\sum_{i=1}^n\langle x,e_i\rangle e_i.}$$
Réciproquement, le vecteur donné par cette somme est dans $F$ et sa différence avec $x$ est orthogonale à tous les $e_j$, donc à toutes leurs combinaisons linéaires. La formule construit bien le vecteur caractérisé en Q5.

### Q7
> [!INDICATION]
> Utiliser deux fois l’orthogonalité : pour décomposer $x$, puis pour calculer la norme au carré de son projeté.

#### Solution

D’une part, $x-\pi_F(x)$ est orthogonal à $\pi_F(x)$. D’après le théorème de Pythagore,
$$\|x\|^2=\|x-\pi_F(x)\|^2+\|\pi_F(x)\|^2.$$
D’autre part, dans la base orthonormale de $F$, la norme au carré est la somme des carrés des coordonnées. En employant les coordonnées de Q6, on trouve
$$\boxed{\|x-\pi_F(x)\|^2=\|x\|^2-\sum_{i=1}^n\langle x,e_i\rangle^2.}$$

> [!METHODE]
> Pour tout autre $z\in F$, la décomposition $x-z=(x-\pi_F(x))+(\pi_F(x)-z)$ est encore orthogonale. Elle montre que $\|x-z\|^2$ dépasse $\|x-\pi_F(x)\|^2$ de $\|\pi_F(x)-z\|^2$. Le projeté est donc la meilleure approximation dans $F$.

## Partie II — Polynômes de Laguerre

Écrivons $w_\alpha(x)=x^\alpha e^{-x}$ pour $x>0$. Avant d’utiliser la géométrie de la partie I, il faut établir que l’intégrale contre ce poids définit bien un produit scalaire sur l’espace $E_\alpha$ des fonctions continues dont le carré est intégrable contre $w_\alpha$.

### Q8
> [!INDICATION]
> Partir d’un carré positif qui fait apparaître $|a|\,|b|$ lorsqu’on le développe.

#### Solution

Le carré $(|a|-|b|)^2$ vaut $a^2+b^2-2|ab|$. Sa positivité donne, quels que soient les signes de $a$ et $b$,
$$\boxed{|ab|\le\frac{a^2+b^2}{2}.}$$
L’égalité a lieu exactement lorsque $|a|=|b|$.

### Q9
> [!INDICATION]
> Les hypothèses d’intégrabilité portent sur des carrés. Comparer le produit à ces carrés avant d’intégrer.

#### Solution

Appliquons Q8 avec $a=f(x)$ et $b=g(x)$. Puisque $w_\alpha(x)>0$ sur $]0,+\infty[$, on en déduit
$$\big|w_\alpha(x)f(x)g(x)\big|
\le\frac12 w_\alpha(x)f(x)^2+\frac12 w_\alpha(x)g(x)^2.$$
Les termes du membre de droite ont des intégrales finies par hypothèse. Le théorème de comparaison donne l’intégrabilité de la valeur absolue du membre de gauche. **L’intégrale demandée converge absolument**, ce qui permettra de la manipuler par linéarité.

### Q10
> [!INDICATION]
> Tester une combinaison linéaire quelconque de deux éléments de $E_\alpha$. Quel terme de son carré vient d’être traité ?

#### Solution

La fonction nulle est continue et son carré a une intégrale pondérée nulle. Elle appartient donc à $E_\alpha$.

Si $f,g\in E_\alpha$ et $\lambda,\mu\in\mathbb R$, la fonction $u=\lambda f+\mu g$ est encore continue sur $[0,+\infty[$. Il reste à considérer
$$w_\alpha u^2=\lambda^2w_\alpha f^2+2\lambda\mu w_\alpha fg+\mu^2w_\alpha g^2.$$
Les termes extrêmes sont intégrables par l’hypothèse sur $f$ et $g$, le terme central par Q9. Ainsi $u\in E_\alpha$. **L’ensemble $E_\alpha$ est un sous-espace vectoriel de l’espace des fonctions continues.**

### Q11
> [!INDICATION]
> Grâce à Q10, il suffit de traiter une famille qui engendre toutes les fonctions polynomiales.

#### Solution

Traitons le monôme $p_j(x)=x^j$ pour $j\in\mathbb N$. Dans l’intégrale de définition de $E_\alpha$, c’est le **carré** du monôme qui intervient :
$$\int_0^\infty w_\alpha(x)p_j(x)^2\,dx
=\int_0^\infty x^{2j+\alpha}e^{-x}\,dx.$$
Cette intégrale est $\Gamma(2j+\alpha+1)$ ; elle converge car l’argument est strictement positif. Tous les monômes sont donc dans $E_\alpha$. Un polynôme étant une combinaison linéaire finie de monômes, **il appartient lui aussi à $E_\alpha$.**

### Q12
> [!INDICATION]
> Dériver uniquement $\varphi_n$. Le facteur $x^{-\alpha}e^x$ intervient après les dérivations.

#### Solution

Pour $n=0$, il n’y a pas de dérivation : les facteurs dans $\psi_0=x^{-\alpha}e^x\varphi_0$ se compensent et $\boxed{\psi_0(x)=1}$.

Pour $n=1$, en dérivant $x^{1+\alpha}e^{-x}$, on trouve
$$\varphi_1'(x)=e^{-x}\big((1+\alpha)x^\alpha-x^{1+\alpha}\big).$$
Ainsi $\boxed{\psi_1(x)=\alpha+1-x}$.

Pour $n=2$, on peut utiliser l’identité $(ue^{-x})''=(u''-2u'+u)e^{-x}$ avec $u(x)=x^{2+\alpha}$. Les trois termes, après multiplication par $x^{-\alpha}$, sont respectivement $(\alpha+2)(\alpha+1)$, $-2(\alpha+2)x$ et $x^2$. Il vient
$$\boxed{\psi_2(x)=x^2-2(\alpha+2)x+(\alpha+2)(\alpha+1).}$$

### Q13
> [!INDICATION]
> Dans la formule de Leibniz, indexer les termes par le nombre de dérivations qui portent sur la puissance de $x$.

> [!INDICATION]
> Après les simplifications, examiner séparément le terme dans lequel aucune dérivation ne porte sur cette puissance.

#### Solution

Pour $0\le j\le n$, la dérivée d’ordre $j$ de $x^{n+\alpha}$ sur $]0,+\infty[$ est $c_{n,j}x^{n+\alpha-j}$, où
$$c_{n,j}=\prod_{\ell=0}^{j-1}(n+\alpha-\ell)$$
avec la convention du produit vide $c_{n,0}=1$. La dérivée d’ordre $n-j$ de $e^{-x}$ est $(-1)^{n-j}e^{-x}$. En appliquant Leibniz à $\varphi_n$ et en multipliant par $x^{-\alpha}e^x$, on obtient
$$\psi_n(x)=\sum_{j=0}^n\binom nj c_{n,j}(-1)^{n-j}x^{n-j}.$$
Même si $\alpha$ n’est pas entier, **les exposants restants sont entiers**. Le terme de degré le plus élevé correspond à $j=0$ : c’est $(-1)^nx^n$ et aucun autre terme ne peut le compenser. **Le degré est $n$, le coefficient dominant est $(-1)^n$.** Cette expression polynomiale fournit aussi le prolongement continu à $[0,+\infty[$.

### Q14
> [!INDICATION]
> Après avoir vérifié la bilinéarité et la symétrie, se concentrer sur la séparation : que se passerait-il si $f$ était non nulle en un point intérieur ?

#### Solution

Par Q9, la formule $\langle f,g\rangle=\int_0^\infty w_\alpha(x)f(x)g(x)\,dx$ donne un réel pour tout couple de $E_\alpha$. La symétrie est celle de la multiplication, la bilinéarité résulte de la linéarité de l’intégrale. Pour $g=f$, l’intégrande est positif ou nul.

Supposons que $\langle f,f\rangle=0$. S’il existait $x_0>0$ tel que $f(x_0)\ne0$, la fonction $w_\alpha f^2$ serait strictement positive en $x_0$ et, par continuité, minorée par une constante strictement positive sur un petit segment de longueur non nulle autour de $x_0$. Son intégrale serait alors strictement positive. Ainsi $f$ est nulle pour tout $x>0$ et, par continuité de $f$ en zéro, $f(0)=0$. **La forme est bilinéaire symétrique définie positive : c’est un produit scalaire.**

> [!PIEGE]
> Le poids n’a pas à être strictement positif et continu **en zéro**. Lorsque $\alpha<0$, il y est même singulier. L’argument de positivité s’applique à l’intérieur de l’intervalle ; la continuité de $f$ détermine ensuite sa valeur en zéro.

### Q15
> [!INDICATION]
> Reprendre le développement de Leibniz de Q13, cette fois avec seulement $k$ dérivations et sans enlever le facteur exponentiel.

> [!INDICATION]
> En zéro, repérer la plus petite puissance susceptible d’apparaître. À l’infini, diviser chaque terme par la fonction de comparaison demandée.

#### Solution

Pour $n\ge1$ et $0\le k<n$, on a
$$\varphi_n^{(k)}(x)
=e^{-x}\sum_{j=0}^k\binom kj(-1)^{k-j}c_{n,j}x^{n+\alpha-j}.$$
Au plus $k$ dérivations portent sur la puissance de $x$. Le plus petit exposant est donc $n+\alpha-k$, qui vaut au moins $\alpha+1$. Cette valeur est strictement positive, et le facteur exponentiel tend vers $1$ en zéro. D’où
$$\boxed{\lim_{x\to0^+}\varphi_n^{(k)}(x)=0.}$$

À l’infini, le quotient de chaque terme par $e^{-x/2}$ est une constante fois $x^{n+\alpha-j}e^{-x/2}$, de limite nulle par croissance comparée. La somme est finie, donc
$$\boxed{\varphi_n^{(k)}(x)=o(e^{-x/2})\quad(x\to+\infty).}$$

> [!PIEGE]
> La restriction $k\le n-1$ importe près de zéro. Pour $k=n$, le développement peut faire intervenir $x^\alpha$, qui ne tend pas nécessairement vers zéro. Ce sont seulement les dérivées d’ordre strictement inférieur à $n$ qui figureront aux bords en Q16.

### Q16
> [!INDICATION]
> Dans le produit scalaire, regrouper le poids avec $\psi_n$. Comment déplacer les dérivations sur l’autre facteur ?

> [!INDICATION]
> Travailler sur $[a,b]$ avant de passer aux limites. Pour l’orthogonalité, choisir d’abord l’ordre le plus favorable entre $m$ et $n$.

#### Solution

Le poids et le facteur extérieur de $\psi_n$ se compensent : $w_\alpha\psi_n=\varphi_n^{(n)}$. Le produit scalaire est donc l’intégrale de $\psi_m\varphi_n^{(n)}$. Si $n=0$, on a déjà la formule demandée. Si $n\ge1$, sur $[a,b]\subset ]0,+\infty[$, les fonctions sont de classe $C^\infty$. En intégrant par parties $n$ fois, on obtient
$$
\begin{aligned}
\int_a^b\psi_m(x)\varphi_n^{(n)}(x)\,dx
&=\sum_{j=0}^{n-1}(-1)^j
   \big[\psi_m^{(j)}\varphi_n^{(n-1-j)}\big]_a^b\\
&\quad+(-1)^n\int_a^b\psi_m^{(n)}(x)\varphi_n(x)\,dx.
\end{aligned}
$$
Près de zéro, les dérivées du polynôme $\psi_m$ sont bornées, tandis que les facteurs $\varphi_n^{(n-1-j)}$ tendent vers zéro par Q15. À l’infini, la décroissance établie en Q15 l’emporte sur chacune des puissances présentes dans $\psi_m^{(j)}$. Tous les termes de bord disparaissent donc.

L’intégrale finale converge : près de zéro, son intégrande est un $O(x^{n+\alpha})$ avec $n+\alpha>-1$ ; à l’infini, le facteur $e^{-x}$ assure son intégrabilité. Il reste
$$\boxed{\langle\psi_m,\psi_n\rangle=(-1)^n\int_0^\infty\psi_m^{(n)}(x)\varphi_n(x)\,dx.}$$
Si $m<n$, la dérivation d’ordre $n$ annule le polynôme de degré $m$ : le produit scalaire est nul. Si $m>n$, on échange les deux indices par symétrie. **Les polynômes $\psi_n$ sont deux à deux orthogonaux.**

### Q17
> [!INDICATION]
> Prendre les deux indices égaux dans Q16. De quelle donnée sur un polynôme de degré $n$ sa dérivée d’ordre $n$ dépend-elle ?

#### Solution

D’après Q13, le terme dominant de $\psi_n$ est $(-1)^nx^n$. Sa dérivée d’ordre $n$ est donc la constante $(-1)^nn!$, car tous les termes de degré inférieur disparaissent. En prenant $m=n$ dans Q16, le signe est compensé par celui des intégrations par parties :
$$
\begin{aligned}
\|\psi_n\|_\alpha^2
&=n!\int_0^\infty x^{n+\alpha}e^{-x}\,dx\\
&=n!\,\Gamma(n+\alpha+1).
\end{aligned}
$$
C’est la **norme au carré**, strictement positive pour tout $n$, y compris $n=0$.

## Partie III — Approximation

Pour chaque $N$, la famille de Laguerre fournit une base orthogonale de $V_N$, mais cela ne dit pas encore que l’erreur de projection tend vers zéro. On va la calculer pour les fonctions $f_k(x)=e^{-kx}$, puis exploiter le fait qu’un polynôme en $e^{-x}$ est une combinaison finie de ces fonctions.

### Q18
> [!INDICATION]
> Commencer par le produit scalaire non élevé au carré. Vérifier si le raisonnement par intégrations par parties de Q16 reste valable avec $f_k$.

> [!INDICATION]
> Après calcul du produit scalaire, utiliser Q17 et isoler dans le terme général le coefficient $a_n$ de la partie I. Examiner l’argument auquel il faut évaluer la série entière.

#### Solution

Si $k=0$, on a $f_0=\psi_0=1$. Par orthogonalité, le seul terme non nul de la somme est celui d’indice $0$, égal à $\|\psi_0\|_\alpha^2=\Gamma(\alpha+1)$.

Soit maintenant $k\ge1$. On a $f_k^{(j)}(x)=(-k)^je^{-kx}$. Toutes ces fonctions sont bornées sur $[0,+\infty[$. On peut donc reprendre la preuve de Q16 : chaque terme de bord est le produit d’une dérivée bornée de $f_k$ par une dérivée de $\varphi_n$ qui tend vers zéro aux deux bornes. Pour $n=0$, aucune intégration par parties n’est nécessaire. On trouve ainsi
$$
\begin{aligned}
\langle f_k,\psi_n\rangle
&=(-1)^n\int_0^\infty f_k^{(n)}(x)\varphi_n(x)\,dx\\
&=k^n\int_0^\infty x^{n+\alpha}e^{-(k+1)x}\,dx\\
&=\frac{k^n}{(k+1)^{n+\alpha+1}}\Gamma(n+\alpha+1).
\end{aligned}
$$
La dernière étape est le changement de variable $u=(k+1)x$ ; en particulier, l’intégrale restante converge.

Élevons au carré et divisons par la norme au carré trouvée en Q17. Un seul facteur $\Gamma(n+\alpha+1)$ subsiste au numérateur :
$$\frac{\langle f_k,\psi_n\rangle^2}{\|\psi_n\|_\alpha^2}
=\frac{1}{(k+1)^{2(\alpha+1)}}\frac{\Gamma(n+\alpha+1)}{n!}
 \left(\frac{k^2}{(k+1)^2}\right)^n.$$
On reconnaît un multiple de $a_n r_k^n$ avec $r_k=k^2/(k+1)^2$. Cet argument est strictement inférieur à $1$ et positif. La convergence est donc assurée par Q3 et Q4 donne la somme :
$$\sum_{n=0}^\infty\frac{\langle f_k,\psi_n\rangle^2}{\|\psi_n\|_\alpha^2}
=\frac{\Gamma(\alpha+1)}{\big((k+1)^2(1-r_k)\big)^{\alpha+1}}.$$
Pour simplifier le dénominateur, il suffit de calculer la différence $(k+1)^2-k^2$. Finalement, en incluant le cas $k=0$ traité séparément,
$$\boxed{\sum_{n=0}^\infty\frac{\langle f_k,\psi_n\rangle^2}{\|\psi_n\|_\alpha^2}
=\frac{\Gamma(\alpha+1)}{(2k+1)^{\alpha+1}}.}$$

### Q19
> [!INDICATION]
> Appliquer Q7 dans une base orthonormale de $V_N$. Évaluer par ailleurs l’intégrale donnant $\|f_k\|_\alpha^2$, puis comparer à Q18.

#### Solution

Les $\psi_n$ sont orthogonaux et non nuls d’après Q16 et Q17. En divisant chacun par sa norme, on obtient une base orthonormale du sous-espace qu’ils engendrent pour $0\le n\le N$. L’identité de Q7 s’écrit alors
$$\|f_k-\pi_N(f_k)\|_\alpha^2
=\|f_k\|_\alpha^2-\sum_{n=0}^N\frac{\langle f_k,\psi_n\rangle^2}{\|\psi_n\|_\alpha^2}.$$
Calculons le premier terme indépendamment de toute projection :
$$
\begin{aligned}
\|f_k\|_\alpha^2
&=\int_0^\infty x^\alpha e^{-(2k+1)x}\,dx\\
&=\frac{\Gamma(\alpha+1)}{(2k+1)^{\alpha+1}}.
\end{aligned}
$$
C’est exactement la somme de la série de Q18. Ainsi la norme au carré de l’erreur est le reste de cette série après le rang $N$. Il tend vers zéro, et sa racine carrée aussi :
$$\boxed{\|f_k-\pi_N(f_k)\|_\alpha\xrightarrow[N\to\infty]{}0.}$$

> [!PIEGE]
> L’orthogonalité seule donne une majoration des sommes partielles par $\|f_k\|_\alpha^2$, pas l’égalité de la somme infinie avec cette valeur. C’est précisément ce que le calcul de Q18 permet d’établir ici.

### Q20
> [!INDICATION]
> Chercher le polynôme parmi les approximants que Q19 vient de fournir, plutôt que d’utiliser un développement de Taylor.

#### Solution

La fonction $\pi_N(f_k)$ est une combinaison linéaire de $\psi_0,\ldots,\psi_N$ ; c’est donc un polynôme de degré au plus $N$. Pour $k$ et $\varepsilon>0$ fixés, Q19 permet de choisir $N$ assez grand pour que l’erreur soit au plus $\varepsilon$. **Le choix $p=\pi_N(f_k)$ convient.**

On peut même identifier l’approximant. Pour $k\ge1$, la formule de projection de Q6 et les calculs de Q17–Q18 donnent
$$\pi_N(f_k)=\frac1{(k+1)^{\alpha+1}}
 \sum_{n=0}^N\frac1{n!}\left(\frac{k}{k+1}\right)^n\psi_n.$$
Pour $k=0$, le polynôme constant $1$ est déjà exact.

### Q21
> [!INDICATION]
> Quel changement de variable transforme toutes les exponentielles $e^{-kx}$ en monômes d’une même variable ? Examiner ce que devient l’infini.

> [!INDICATION]
> Le théorème sur $[0,1]$ donne une erreur uniforme. Pour la convertir en norme pondérée, tenir compte de l’intégrale totale du poids.

#### Solution

Posons $t=e^{-x}$. Lorsque $x$ parcourt $[0,+\infty[$, la variable $t$ parcourt $]0,1]$. La fonction $g(t)=f(-\ln t)$ est continue sur $]0,1]$. Lorsque $t\to0^+$, $-\ln t$ tend vers $+\infty$, donc $g(t)$ tend vers zéro **par l’hypothèse sur $f$**. La définition $g(0)=0$ rend ainsi $g$ continue sur le segment fermé $[0,1]$.

Soit $\delta>0$. Le théorème d’approximation uniforme admis fournit un polynôme $q(t)=\sum_{k=0}^n\lambda_k t^k$ tel que $|g(t)-q(t)|\le\delta$ sur ce segment. Pour chaque $x\ge0$, nous avons
$$q(e^{-x})=\sum_{k=0}^n\lambda_k f_k(x).$$
Comme $g(e^{-x})=f(x)$, l’erreur ponctuelle entre $f$ et cette combinaison est au plus $\delta$. En élevant au carré et en intégrant, on trouve
$$
\begin{aligned}
\left\|f-\sum_{k=0}^n\lambda_k f_k\right\|_\alpha^2
&\le\delta^2\int_0^\infty x^\alpha e^{-x}\,dx\\
&=\delta^2\Gamma(\alpha+1).
\end{aligned}
$$
L’argument vaut pour toute précision uniforme $\delta$. En choisissant $\delta=\varepsilon/\sqrt{\Gamma(\alpha+1)}$, on obtient **une erreur en norme au plus égale à $\varepsilon$**.

> [!METHODE]
> Sur un intervalle de longueur infinie, une borne uniforme ne contrôle pas à elle seule une intégrale quadratique non pondérée. Ici le passage fonctionne parce que la masse totale du poids est finie. Le facteur qui multiplie l’erreur uniforme est la racine carrée de cette masse.

### Q22
> [!INDICATION]
> Fixer d’abord une combinaison finie d’exponentielles qui approche $f$. Ensuite seulement, remplacer ses termes par des polynômes.

> [!INDICATION]
> Dans l’inégalité triangulaire, l’erreur commise sur $f_k$ est multipliée par $|\lambda_k|$. Choisir la précision des approximations en conséquence.

#### Solution

Donnons à la première approximation une tolérance $\varepsilon/2$. La Q21 fournit une fonction $F=\sum_{k=0}^n\lambda_k f_k$ telle que $\|f-F\|_\alpha\le\varepsilon/2$. Désormais, le nombre de termes et les coefficients sont **fixés**.

Notons $S=\sum_{k=0}^n|\lambda_k|$ et choisissons $\eta=\varepsilon/(2(1+S))$. D’après Q20, pour chaque $k$ entre $0$ et $n$, il existe un polynôme $p_k$ tel que $\|f_k-p_k\|_\alpha\le\eta$. Le candidat $p=\sum_{k=0}^n\lambda_kp_k$ est polynomial. Par l’inégalité triangulaire et l’homogénéité de la norme,
$$\|F-p\|_\alpha\le\sum_{k=0}^n|\lambda_k|\|f_k-p_k\|_\alpha
\le S\eta.$$
Cette erreur est au plus $\varepsilon/2$ ; le choix de $1+S$ au dénominateur est valable même si tous les coefficients sont nuls. Une dernière inégalité triangulaire donne
$$\boxed{\|f-p\|_\alpha\le\|f-F\|_\alpha+\|F-p\|_\alpha\le\varepsilon.}$$

> [!PIEGE]
> Le polynôme $q$ de Q21 est un polynôme en la variable $t$. Après le retour à $x$, la fonction $q(e^{-x})$ n’est en général pas polynomiale en $x$. C’est pourquoi la seconde approximation, par les $p_k$, est nécessaire.

### Q23
> [!INDICATION]
> Pour respecter la parité de $h$, chercher un polynôme en $x^2$. Réduire alors l’intégrale à la demi-droite.

> [!INDICATION]
> Lors du passage de $x$ à $t=x^2$, distinguer le facteur issu de $dx$, celui issu du carré de la gaussienne et la précision à demander dans Q22.

#### Solution

Soit $q$ un polynôme à choisir, et posons $p(x)=q(x^2)$. La fonction $p$ est paire, donc le carré de l’erreur est pair. Pour déterminer la norme qui doit contrôler l’erreur, faisons le calcul **avant de choisir $q$** :
$$
\begin{aligned}
\int_{\mathbb R}\big(h(x)-p(x)e^{-x^2/2}\big)^2\,dx
&=2\int_0^\infty\big(h(x)-q(x^2)e^{-x^2/2}\big)^2\,dx\\
&=\int_0^\infty \big(h(\sqrt t)-q(t)e^{-t/2}\big)^2\,\frac{dt}{\sqrt t}.
\end{aligned}
$$
En effet, $dx=dt/(2\sqrt t)$ et le facteur $2$ est compensé par celui de la parité. Pour faire apparaître le poids de Laguerre, factorisons maintenant $e^{-t/2}$ dans la différence. La fonction à approcher est donc
$$f(t)=h(\sqrt t)e^{t/2}.$$
Elle est continue sur $[0,+\infty[$. Malgré le facteur exponentiel croissant, elle est nulle pour $t>A^2$, car $h$ est nulle hors de $[-A,A]$. Elle vérifie bien l’hypothèse de limite nulle de Q22.

L’intégrale calculée plus haut prend alors la forme
$$\int_0^\infty t^{-1/2}e^{-t}\big(f(t)-q(t)\big)^2\,dt
=\|f-q\|_{-1/2}^2.$$
C’est le jacobien qui impose $\alpha=-1/2$, valeur admissible car strictement supérieure à $-1$. Par Q22, choisissons $q$ tel que $\|f-q\|_{-1/2}\le\sqrt{\varepsilon}$ : la borne demandée porte sur **le carré** de la norme. Le polynôme réel $p(x)=q(x^2)$ vérifie finalement
$$\boxed{\int_{-\infty}^{+\infty}\big(h(x)-p(x)e^{-x^2/2}\big)^2\,dx\le\varepsilon.}$$

## Bilan

- **Intégrales impropres.** Pour sommer sous une intégrale, exhiber un majorant intégrable indépendant du rang. Pour intégrer par parties plusieurs fois, identifier les ordres de dérivation qui figurent aux bords : ce ne sont pas les mêmes que dans l’intégrale initiale.
- **Polynômes orthogonaux.** L’écriture $w_\alpha\psi_n=\varphi_n^{(n)}$ permet de transférer les dérivées sur l’autre polynôme. Un degré strictement inférieur à $n$ donne zéro ; le degré $n$ fait apparaître le coefficient dominant.
- **Erreur de projection.** Normaliser la famille avant d’utiliser Pythagore. Pour conclure que l’erreur tend vers zéro, comparer la **somme effective** de la série des coefficients au carré avec la norme au carré de la fonction.
- **Choix de variable et de norme.** La substitution $t=e^{-x}$ relie les exponentielles à l’approximation uniforme sur un segment. La substitution $t=x^2$ relie les fonctions paires à une norme pondérée sur la demi-droite. Dans les deux cas, conserver le facteur exact qui convertit l’erreur permet de choisir la bonne tolérance.
