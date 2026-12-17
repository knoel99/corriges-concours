# Mines-Ponts PC — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Le problème **Comportement asymptotique de sommes de séries entières** part d’une modification de la série exponentielle. On pondère le terme de rang $n$ par $n^r$, puis on ne garde que les rangs multiples d’un entier $p\ge 1$. Pour $r>0$, la somme étudiée est

$$
S_{r,p}(z)=\sum_{n=1}^{+\infty}\frac{(pn)^r}{(pn)!}z^{pn}.
$$

Les termes de la série ont des tailles très différentes. Pourquoi la sélection d’un indice sur $p$ conserve-t-elle tout de même, à l’infini, une fraction $1/p$ de la somme ? C’est ce qu’exprime la relation $H_{r,p}$ à établir,

$$
S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{x^r e^x}{p}.
$$

- **Partie I, Q1 et Q2.** La convergence et le cas de l’exponentielle donnent deux points de repère.
- **Partie II, Q3 à Q9.** Une loi de Poisson transforme le quotient à étudier en espérance. On construit séparément un minorant et un majorant.
- **Partie III, Q10 à Q17.** On localise le plus grand terme, puis on contrôle les compensations entre termes complexes. C’est la partie la plus longue. Les Q13 et Q14 demandent de distinguer les décalages fixes de ceux qui dépendent de $x$.
- **Partie IV, Q18 à Q20.** Une équation différentielle conduit à une série que l’on compare à l’une des sommes précédentes grâce à la formule de Stirling.

**Organisation des trois heures sans calculatrice.** On peut réserver 10 minutes à la partie I, 45 à la partie II, 75 à la partie III et 35 à la partie IV. Il reste 15 minutes pour la lecture et la vérification. En cas de blocage sur le maximum, Q15 se traite avec une somme géométrique. Les Q18 et Q19 sont également accessibles indépendamment de la partie III.

## Partie I — Généralités, cas particuliers

Les deux séries de Q1 ont les mêmes coefficients aux rangs écrits, mais les exposants diffèrent. **Rappel de cours.** Le rayon d’une série entière est infini dès qu’elle converge absolument pour tout complexe.

### Q1

> [!INDICATION]
> Pour la première série, regarder combien de facteurs supplémentaires apparaissent dans la factorielle quand on passe de $n$ à $n+1$.

> [!INDICATION]
> Quel changement de variable transforme la puissance $z^n$ en $z^{pn}$ ?

#### Solution

Pour $n\ge 1$, posons $a_n=(pn)^r/(pn)!$. Pour tout complexe $z\ne 0$, le quotient des modules de deux termes consécutifs de la première série vaut

$$
\begin{aligned}
\frac{|a_{n+1}z^{n+1}|}{|a_nz^n|}&=|z|\left(\frac{n+1}{n}\right)^r\frac{(pn)!}{(pn+p)!}\\
&=\frac{|z|(1+1/n)^r}{(pn+1)\cdots(pn+p)}.
\end{aligned}
$$

Le numérateur tend vers $|z|$ tandis que le dénominateur tend vers $+\infty$. Comme la limite du quotient est strictement inférieure à $1$, la règle de d’Alembert donne la convergence absolue. En zéro, tous les termes sont nuls.

La première série converge donc absolument pour tout argument $w\in\mathbb C$. Pour la seconde, il suffit de choisir $w=z^p$. **Les deux séries ont pour rayon de convergence $+\infty$.**

> [!PIEGE]
> Si l’on écrit la deuxième série suivant toutes les puissances de $z$, des coefficients nuls s’intercalent dès que $p>1$. Le quotient de deux coefficients consécutifs peut alors être indéfini.

### Q2

> [!INDICATION]
> Décomposer l’exponentielle en partie paire et partie impaire. Vérifier le premier indice de chaque somme du sujet.

#### Solution

Pour $r=0$, le poids vaut $1$ à tous les rangs retenus. Avec $p=1$, la seule différence avec la série de l’exponentielle est l’absence du terme constant. On trouve

$$
\boxed{S_{0,1}(x)=e^x-1}.
$$

Dans la demi-somme des développements de $e^x$ et de $e^{-x}$, les puissances impaires disparaissent et les puissances paires gardent leur coefficient. Là encore, il faut retirer le terme constant. Ainsi

$$
\boxed{S_{0,2}(x)=\frac{e^x+e^{-x}}{2}-1}.
$$

Le quotient de la première expression par $e^x$ vaut $1-e^{-x}$ et tend vers $1$. Pour la deuxième,

$$
\frac{S_{0,2}(x)}{e^x/2}=1+e^{-2x}-2e^{-x}.
$$

Ce quotient tend aussi vers $1$ à l’infini. On a prouvé **$H_{0,1}$ et $H_{0,2}$**.

> [!METHODE]
> Changer le signe de la variable multiplie le terme de rang $n$ par $(-1)^n$. La moyenne des deux séries sélectionne les indices pairs. La Q17 étendra cette opération à tous les multiples de $p$.

## Partie II — Une démonstration probabiliste de $H_{r,1}$

Pour $x>0$, on considère $X_x$ de loi de Poisson de paramètre $x$. On pose $Z_x=X_x/x$. Seule la loi de chaque variable prise séparément intervient.

On fixe $r>0$ et l’on utilise les conventions $0^0=1$ et $0^r=0$.

### Q3

> [!INDICATION]
> Dans la série $S_{r,1}(x)$, quelle constante faut-il introduire pour faire apparaître les probabilités de la loi de Poisson ?

#### Solution

**Rappel de cours.** Pour une variable aléatoire discrète $X$ à valeurs entières naturelles, la formule de transfert calcule l’espérance de $g(X)$ en sommant les produits $g(n)\mathbb P(X=n)$. La convergence absolue de cette série assure l’intégrabilité.

Ici, pour tout entier naturel $n$, la probabilité $p_n=\mathbb P(X_x=n)$ est donnée par

$$
p_n=e^{-x}\frac{x^n}{n!}.
$$

On choisit $g(n)=(n/x)^r$. Le terme de rang zéro s’annule puisque $r>0$. La série de termes positifs devient

$$
\begin{aligned}
\sum_{n=0}^{+\infty}\left(\frac n x\right)^r p_n&=\frac{e^{-x}}{x^r}\sum_{n=1}^{+\infty}\frac{n^r x^n}{n!}\\
&=\frac{e^{-x}}{x^r}S_{r,1}(x).
\end{aligned}
$$

Elle converge d’après Q1. Ainsi $Z_x^r$ admet une espérance et

$$
\boxed{\mathbb E(Z_x^r)=\frac{S_{r,1}(x)}{x^r e^x}}.
$$

Le quotient qui figure dans la définition de l’équivalent recherché est précisément cette espérance.

### Q4

> [!INDICATION]
> Calculer l’espérance et la variance après division de $X_x$ par $x$. Comparer ensuite la variance obtenue au carré du seuil demandé.

#### Solution

Une variable de Poisson de paramètre $x$ a pour espérance $x$ et pour variance $x$. La multiplication par $1/x$ multiplie la variance par $1/x^2$. Il vient

$$
\begin{aligned}
\mathbb E(Z_x)&=1,\\
\operatorname{Var}(Z_x)&=\frac1x.
\end{aligned}
$$

**Rappel de cours.** Pour une variable de variance finie, l’inégalité de Bienaymé-Tchebychev majore la probabilité d’un écart à la moyenne d’au moins $a>0$ par la variance divisée par $a^2$.

Notons $B_x$ l’événement $\{|Z_x-1|\ge x^{-1/3}\}$. En appliquant l’inégalité avec $a=x^{-1/3}$, on obtient

$$
\begin{aligned}
\mathbb P(B_x)&\le \frac{\operatorname{Var}(Z_x)}{(x^{-1/3})^2}\\
&=x^{-1/3}.
\end{aligned}
$$

Par encadrement, **la probabilité de $B_x$ tend vers zéro**.

> [!METHODE]
> Le seuil tend vers zéro tout en restant grand devant l’écart type $x^{-1/2}$. C’est ce qui permet de resserrer l’intervalle autour de $1$ en gardant une probabilité qui tend vers $1$.

### Q5

> [!INDICATION]
> Sur l’événement de l’énoncé, chercher un minorant constant de $Z_x^r$. Quel minorant reste valable en dehors de cet événement ?

> [!INDICATION]
> Pour la limite, chercher une inclusion entre le complémentaire de l’événement de Q5 et l’événement étudié en Q4.

#### Solution

Pour $x>1$, posons $b_x=1-x^{-1/3}$ et $A_x=\{Z_x\ge b_x\}$. Le nombre $b_x$ est strictement positif.

Sur $A_x$, la croissance de la fonction puissance donne $Z_x^r\ge b_x^r$. Ailleurs, $Z_x^r$ reste positif ou nul. Ces deux observations se résument en

$$
Z_x^r\ge b_x^r\mathbf 1_{A_x}.
$$

L’espérance d’une indicatrice étant la probabilité de son événement, il vient

$$
\boxed{(1-x^{-1/3})^r\,\mathbb P(A_x)\le\mathbb E(Z_x^r)}.
$$

Sur $A_x^c$, l’écart $1-Z_x$ est strictement supérieur à $x^{-1/3}$. Ainsi $A_x^c$ est inclus dans $B_x$ de Q4.

La probabilité du complémentaire tend donc vers zéro et celle de $A_x$ vers $1$. Puisque $b_x$ tend vers $1$, on a bien

$$
\boxed{(1-x^{-1/3})^r\,\mathbb P(A_x)\xrightarrow[x\to+\infty]{}1}.
$$

> [!PIEGE]
> Un événement de faible probabilité peut contribuer beaucoup à une espérance. Par exemple, une variable qui vaut $n$ avec probabilité $1/n$ et zéro sinon a toujours pour espérance $1$. Il reste donc à majorer le moment de $Z_x$.

### Q6

> [!INDICATION]
> Écrire le produit $Y_{x,N}$ quand $X_x$ prend la valeur $n$. Distinguer les valeurs de $n$ pour lesquelles l’un des facteurs s’annule.

> [!INDICATION]
> Une fois la factorielle de la loi de Poisson simplifiée, décaler l’indice pour retrouver une série exponentielle.

#### Solution

Pour un entier $N\ge 1$, on considère

$$
Y_{x,N}=\prod_{k=0}^{N-1}(X_x-k).
$$

Si $X_x$ prend une valeur $n<N$, le facteur d’indice $k=n$ est nul.

Si $n\ge N$, on multiplie les $N$ premiers facteurs de $n!$ en partant du plus grand. Le produit vaut alors $n!/(n-N)!$.

La variable est donc positive ou nulle. Pour calculer son espérance, on utilise la formule de transfert avec le changement d’indice $j=n-N$,

$$
\begin{aligned}
\sum_{n=N}^{+\infty}\frac{n!}{(n-N)!}e^{-x}\frac{x^n}{n!}&=e^{-x}\sum_{n=N}^{+\infty}\frac{x^n}{(n-N)!}\\
&=x^N e^{-x}\sum_{j=0}^{+\infty}\frac{x^j}{j!}\\
&=x^N.
\end{aligned}
$$

Cette somme est finie, ce qui établit l’intégrabilité et donne

$$
\boxed{\mathbb E(Y_{x,N})=x^N}.
$$

> [!METHODE]
> Les espérances de ces produits sont les **moments factoriels**. Leur intérêt ici vient de la simplification avec $n!$ dans la loi de Poisson. Pour calculer un moment ordinaire, on va exprimer une puissance à l’aide de ces produits.

### Q7

> [!INDICATION]
> Dans l’espace des polynômes de degré au plus $N$, que peut-on dire d’une famille de $N+1$ polynômes de degrés tous différents ?

> [!INDICATION]
> Décomposer $T^N$ avant toute évaluation aléatoire. Examiner le coefficient dominant, puis la valeur en zéro.

#### Solution

On introduit les polynômes de l’énoncé, avec $H_0=1$ et, pour $j\ge 1$,

$$
H_j(T)=\prod_{i=0}^{j-1}(T-i).
$$

**Rappel de cours.** Une famille de polynômes non nuls de degrés distincts est libre. Dans une combinaison linéaire nulle, le terme de plus haut degré impose l’annulation de son coefficient et l’on poursuit en descendant.

Les polynômes $H_0,\ldots,H_N$ sont unitaires et de degrés respectifs $0,\ldots,N$. Leur nombre est la dimension de $\mathbb R_N[T]$. Ils forment donc une base et il existe des coefficients réels tels que

$$
T^N=a_0+\sum_{k=1}^N a_kH_k(T).
$$

Seul $H_N$ contribue au terme de degré $N$, d’où $a_N=1$. Tous les $H_k$ d’indice positif s’annulent en zéro. Comme $N\ge 1$, l’évaluation en zéro donne $a_0=0$.

Ces coefficients dépendent seulement de $N$. On peut donc substituer $X_x$ à $T$ pour tout $x>0$, ce qui donne

$$
\boxed{X_x^N=\sum_{k=1}^N a_kY_{x,k}}.
$$

La somme est finie et ses termes sont intégrables par Q6. On prend les espérances et on divise par $x^N$,

$$
\begin{aligned}
\mathbb E(Z_x^N)&=\frac{1}{x^N}\sum_{k=1}^Na_k x^k\\
&=1+\sum_{k=1}^{N-1}\frac{a_k}{x^{N-k}}.
\end{aligned}
$$

Pour $k<N$, les termes du reste tendent tous vers zéro. Ainsi

$$
\boxed{\mathbb E(Z_x^N)\xrightarrow[x\to+\infty]{}1}.
$$

> [!METHODE]
> Pour vérifier la décomposition au degré deux, écrire $T^2=T(T-1)+T$. On en tire $\mathbb E(X_x^2)=x^2+x$, en accord avec la variance rappelée en Q4.

### Q8

> [!INDICATION]
> L’expression affine proposée coïncide avec $t^s$ en un point simple. Comparer aussi les dérivées en ce point.

> [!INDICATION]
> Séparer le cas d’un exposant entier, puis multiplier l’inégalité par une puissance entière positive ou nulle de $t$.

#### Solution

Posons $N=\lfloor r\rfloor$ et $s=r-N$. On a $s\in[0,1[$. Si $s=0$, les deux membres de la première inégalité valent $1$ pour tout $t\ge 0$, par convention en zéro.

Supposons $0<s<1$. Pour $g(t)=t^s$ et $t>0$, on calcule

$$
g''(t)=s(s-1)t^{s-2}.
$$

Cette dérivée seconde est négative. **Une fonction concave dérivable est majorée par chacune de ses tangentes.** Au point d’abscisse $1$, la tangente passe par $(1,1)$ et sa pente est $s$. Il vient donc

$$
\boxed{t^s\le 1+s(t-1)}.
$$

L’inégalité reste vraie en zéro par continuité. Le membre de droite s’écrit $(1-s)+st$. En multipliant par $t^N$, qui est positif ou nul, on obtient pour tout $t\ge 0$

$$
t^r\le (1-s)t^N+st^{N+1}.
$$

L’évaluation en $Z_x$ donne alors

$$
\boxed{Z_x^r\le (1-s)Z_x^N+sZ_x^{N+1}}.
$$

> [!PIEGE]
> Si $0<r<1$, alors $N=0$. Le premier terme du majorant est la constante $1-s$, même sur l’événement où $Z_x$ est nul. Multiplier par $t^N$ évite toute division en zéro.

### Q9

> [!INDICATION]
> Rapprocher le minorant de Q5 du majorant obtenu en prenant l’espérance en Q8. Quel moment éventuel n’est pas couvert par Q7 ?

#### Solution

Pour $x>1$, Q5 donne un minorant de $\mathbb E(Z_x^r)$ qui tend vers $1$. D’après Q8, la croissance et la linéarité de l’espérance donnent

$$
\mathbb E(Z_x^r)\le (1-s)\mathbb E(Z_x^N)+s\mathbb E(Z_x^{N+1}).
$$

Le moment d’ordre $N+1$ tend vers $1$ par Q7. Il en va de même pour celui d’ordre $N$ si $N\ge 1$. Si $N=0$, ce moment vaut exactement $1$.

Comme les coefficients du majorant ont pour somme $1$, le majorant tend lui aussi vers $1$. Par encadrement,

$$
\boxed{\mathbb E(Z_x^r)\xrightarrow[x\to+\infty]{}1}.
$$

En remplaçant l’espérance par l’expression de Q3, on reconnaît la définition de $H_{r,1}$,

$$
\boxed{S_{r,1}(x)\underset{x\to+\infty}{\sim}x^r e^x}.
$$

## Partie III — Démonstration de $H_{r,p}$ pour $p\ge 2$

On fixe $p\ge 2$ et $r>0$. Pour $x>0$, on écrit $q=\lfloor x\rfloor$ et, pour $n\in\mathbb N$,

$$
u_n(x)=\frac{n^r x^n}{n!}.
$$

Les Q10 à Q14 comparent le maximum des $u_n(x)$ à la somme de la série. Les Q15 à Q17 exploitent cette comparaison pour sélectionner les indices multiples de $p$.

### Q10

> [!INDICATION]
> Regrouper les puissances de $t$ dans $\varphi_x(t)$ pour faire apparaître un produit de fonctions croissantes positives.

> [!INDICATION]
> Pour comparer $u_{n-1}(x)$ et $u_n(x)$, choisir le sens du quotient qui reste défini dès $n=1$. Comparer ce quotient à $1$.

#### Solution

**Signe de la fonction.** Pour $t\ge 1$, on factorise

$$
\begin{aligned}
\varphi_x(t)&=t^{1-r}(t-1)^r-x\\
&=t\left(1-\frac1t\right)^r-x.
\end{aligned}
$$

Les fonctions $t\mapsto t$ et $t\mapsto (1-1/t)^r$ sont continues et strictement croissantes sur cet intervalle. La seconde est nulle en $1$ et strictement positive ensuite. Leur produit est donc strictement croissant. Il tend vers $+\infty$ car le second facteur tend vers $1$.

En $1$, la fonction prend la valeur strictement négative $-x$. Le théorème des valeurs intermédiaires et la stricte croissance assurent l’existence d’un **unique zéro $t_x$**. La fonction est strictement négative sur $[1,t_x[$ et strictement positive sur $]t_x,+\infty[$.

**Variations de la suite.** Le terme $u_0(x)$ est nul et tous les suivants sont strictement positifs. Pour $n\ge 1$, le quotient suivant est donc bien défini,

$$
\begin{aligned}
\frac{u_{n-1}(x)}{u_n(x)}&=\frac{(n-1)^r}{n^r}\frac{n}{x}\\
&=\frac{n^{1-r}(n-1)^r}{x}\\
&=1+\frac{\varphi_x(n)}{x}.
\end{aligned}
$$

Posons $h=\lfloor t_x\rfloor$. Pour $1\le n\le h$, le quotient est au plus égal à $1$. Le terme de rang $n$ est donc au moins égal au précédent.

Dès $n=h+1$, le quotient est strictement supérieur à $1$ et le terme de rang $n$ est plus petit que le précédent.

La suite **croît du rang zéro au rang $h$ et décroît à partir de ce rang**. Son maximum est

$$
\boxed{M_x=u_h(x)}.
$$

> [!PIEGE]
> L’unicité du zéro réel ne garantit pas l’unicité du rang du maximum. Si $t_x$ est entier, le rapport vaut $1$ au rang $h$. Les termes d’indices $h-1$ et $h$ réalisent alors tous deux le maximum.

### Q11

> [!INDICATION]
> Dans $\varphi_x(x+\alpha)$, deux termes d’ordre $x$ se compensent. Développer le facteur qui tend vers $1$ avec une précision suffisante.

> [!INDICATION]
> Une fois la limite obtenue pour un décalage fixe, choisir deux décalages distants de $2\varepsilon$ pour lesquels les limites sont de signes opposés.

#### Solution

Fixons $\alpha\in\mathbb R$. Pour $x$ assez grand, $x+\alpha$ appartient au domaine de $\varphi_x$. Lorsque $v$ tend vers zéro, la dérivabilité en zéro donne

$$
(1-v)^r=1-rv+o(v).
$$

On prend $v=1/(x+\alpha)$. En multipliant le reste par $x+\alpha$, on obtient un terme qui tend vers zéro. Ainsi

$$
\begin{aligned}
\varphi_x(x+\alpha)&=(x+\alpha)\left(1-\frac{r}{x+\alpha}+o\left(\frac{1}{x+\alpha}\right)\right)-x\\
&=\alpha-r+o(1).
\end{aligned}
$$

La limite cherchée est **$\alpha-r$**.

Fixons maintenant $\varepsilon>0$. Pour $\alpha=r-\varepsilon$, la limite est strictement négative. Pour $\alpha=r+\varepsilon$, elle est strictement positive. Au-delà d’un même seuil, ces deux signes sont donc ceux de la fonction aux deux points considérés.

Par Q10, le zéro $t_x$ appartient alors à l’intervalle $]x+r-\varepsilon,x+r+\varepsilon[$. C’est exactement la condition $|t_x-x-r|<\varepsilon$. On a établi

$$
\boxed{t_x-x-r\xrightarrow[x\to+\infty]{}0}.
$$

> [!METHODE]
> Pour localiser le zéro d’une fonction qui dépend d’un paramètre, on peut tester le signe de la fonction de part et d’autre du point visé. Ici le seul équivalent $t_x\sim x$ aurait laissé une erreur trop grande pour localiser les indices entiers en Q14.

### Q12

> [!INDICATION]
> Comparer d’abord deux termes consécutifs dont les indices restent à distance bornée de $x$. Le quotient de Q10 se simplifie avant le passage à la limite.

> [!INDICATION]
> Pour un décalage négatif, partir du terme de plus petit indice et faire attention au sens des rapports dans le produit.

#### Solution

On fixe un entier relatif $j$ et l’on prend $n=q+j$. La différence entre $q$ et $x$ est bornée en valeur absolue par $1$.

Ainsi $n/x$ tend vers $1$ et $n$ tend vers l’infini. On peut en particulier supposer $n\ge 2$.

Le quotient calculé en Q10 s’écrit

$$
\frac{u_{n-1}(x)}{u_n(x)}=\frac{n}{x}\left(1-\frac1n\right)^r.
$$

Chacun des deux facteurs tend vers $1$. Le rapport et son inverse ont donc pour limite $1$.

Pour $k>0$, la simplification des facteurs intermédiaires donne

$$
\frac{u_{q+k}(x)}{u_q(x)}=\prod_{j=1}^{k}\frac{u_{q+j}(x)}{u_{q+j-1}(x)}.
$$

Si $k<0$, on a au contraire

$$
\frac{u_{q+k}(x)}{u_q(x)}=\prod_{j=k+1}^{0}\frac{u_{q+j-1}(x)}{u_{q+j}(x)}.
$$

Dans chaque cas le nombre de facteurs est fixe et la limite du produit est $1$. Pour $k=0$, le quotient vaut déjà $1$. On en déduit, pour tout entier relatif $k$ fixé,

$$
\boxed{u_{q+k}(x)\underset{x\to+\infty}{\sim}u_q(x)}.
$$

### Q13

> [!INDICATION]
> Combien de termes la somme contient-elle, bornes comprises ? Diviser chacun par $u_q(x)$ et utiliser Q12.

> [!INDICATION]
> Pour la seconde inégalité, comparer la somme partielle à la série entière. Garder une marge dans la première minoration en l’appliquant à un entier un peu plus grand.

#### Solution

Fixons $m\ge 1$. Pour $x$ assez grand, $q>m$. Notons

$$
L_m(x)=\sum_{i=q-m}^{q}u_i(x).
$$

Les décalages $-m,-m+1,\ldots,0$ sont fixes. En divisant par $u_q(x)$ et en posant $j=q-i$, on obtient

$$
\frac{L_m(x)}{u_q(x)}=\sum_{j=0}^{m}\frac{u_{q-j}(x)}{u_q(x)}.
$$

Les $m+1$ termes du membre de droite tendent chacun vers $1$ par Q12. Comme $m+1$ est strictement supérieur à $m$, la définition d’une limite assure, pour $x$ assez grand,

$$
\boxed{\sum_{i=q-m}^{q}u_i(x)\ge m\,u_q(x)}.
$$

**Obtention de la constante exacte.** La première minoration vaut pour tout entier strictement positif. On l’applique à $m+1$. La somme de tous les termes étant au moins égale à celle du groupe retenu, on obtient

$$
(m+1)u_q(x)\le S_{r,1}(x).
$$

Or $S_{r,1}(x)/(x^r e^x)$ tend vers $1$ par Q9. Comme $1+1/m$ est strictement supérieur à cette limite, on a, pour $x$ assez grand,

$$
S_{r,1}(x)\le \left(1+\frac1m\right)x^r e^x.
$$

On réunit les deux estimations et on divise par $m+1$. Le facteur $(1+1/m)/(m+1)$ se simplifie en $1/m$. Ainsi

$$
\boxed{u_q(x)\le \frac{x^r e^x}{m}}.
$$

> [!PIEGE]
> Deux fonctions équivalentes peuvent rester strictement ordonnées dans un sens ou dans l’autre. Par exemple, $e^x+1$ est équivalent à $e^x$ et lui reste supérieur. La marge fournie par $m+1$ permet d’utiliser Q9 sans supposer le signe de l’erreur.

### Q14

> [!INDICATION]
> Pour établir une limite nulle, partir d’un $\varepsilon>0$ et choisir l’entier $m$ de Q13 avant de choisir le seuil sur $x$.

> [!INDICATION]
> Le décalage $\lfloor t_x\rfloor-q$ peut varier. Encadrer ses valeurs possibles en écrivant séparément les parties entières et les parties fractionnaires de $x$ et de $r$.

#### Solution

**Un décalage fixé.** Pour $\varepsilon>0$, choisissons un entier $m>1/\varepsilon$. En Q13, le seuil à partir duquel l’inégalité est vraie peut dépendre de cet entier. Au-delà de ce seuil, le quotient positif $u_q(x)/(x^r e^x)$ est au plus égal à $1/m$, donc strictement inférieur à $\varepsilon$. Ce quotient tend vers zéro.

Pour tout entier relatif $k$ fixé, on écrit

$$
\frac{u_{q+k}(x)}{x^r e^x}=\frac{u_{q+k}(x)}{u_q(x)}\frac{u_q(x)}{x^r e^x}.
$$

Le premier facteur tend vers $1$ par Q12 et le second vers zéro. Ainsi

$$
\boxed{u_{q+k}(x)=o(x^r e^x)}.
$$

**Le décalage du maximum.** Posons $b=\lfloor r\rfloor$ et $\eta_x=t_x-x-r$. D’après Q11, on a $|\eta_x|<1$ pour $x$ assez grand. Or

$$
t_x=q+b+(x-q)+(r-b)+\eta_x.
$$

Les deux parties fractionnaires sont dans $[0,1[$. Leur somme augmentée de $\eta_x$ appartient donc à $]-1,3[$. Comme $q+b$ est entier, on en déduit

$$
\lfloor t_x\rfloor-q\in\{b-1,b,b+1,b+2\}.
$$

Le maximum de Q10 est l’un des quatre termes correspondants. Ils sont positifs ou nuls, de sorte que

$$
M_x\le\sum_{k=b-1}^{b+2}u_{q+k}(x).
$$

La somme comporte quatre termes à décalage fixe, tous négligeables devant $x^r e^x$. Par comparaison,

$$
\boxed{M_x=o(x^r e^x)}.
$$

> [!METHODE]
> Lorsqu’un indice variable ne prend qu’un nombre fini de valeurs, une même majoration par la somme des modules traite tous les cas. Cela évite de faire passer une limite à travers la partie entière, discontinue aux entiers.

### Q15

> [!INDICATION]
> Écrire $D_n$ sous forme de quotient et utiliser le module de $z^n$. Pour la convergence absolue, chercher une majoration indépendante de $n$ du facteur complexe.

#### Solution

On fixe $z\in\mathbb C$ de module $1$, distinct de $1$. Pour $n\ge 1$, la formule de la somme géométrique donne

$$
\begin{aligned}
D_n&=\sum_{k=0}^{n-1}z^k\\
&=\frac{1-z^n}{1-z}.
\end{aligned}
$$

Le numérateur est de module au plus $1+|z^n|$, soit $2$. Le dénominateur est non nul par hypothèse. Ainsi

$$
\boxed{|D_n|\le\frac{2}{|1-z|}}.
$$

Pour $x>0$, la série des $u_n(x)$ converge par Q1. Le terme de rang zéro est nul. La série des $u_{n-1}(x)$ prise à partir du rang $1$ a donc la même somme $S_{r,1}(x)$.

Les termes $u_n(x)$ étant positifs ou nuls, on a

$$
\begin{aligned}
|D_n u_{n-1}(x)|&\le \frac{2}{|1-z|}u_{n-1}(x),\\
|D_n u_n(x)|&\le \frac{2}{|1-z|}u_n(x).
\end{aligned}
$$

Par comparaison, **les deux séries demandées convergent absolument**.

> [!PIEGE]
> On utilise les sommes partielles de la série géométrique. Elles sont bornées pour ce $z$ fixé, alors que la série de terme général $z^k$ diverge puisque son terme général est de module $1$.

### Q16

> [!INDICATION]
> Séparer la somme en deux séries et décaler l’indice dans celle qui contient $u_{n-1}(x)$. Quel coefficient de $u_n(x)$ reste-t-il ?

> [!INDICATION]
> Après passage aux modules, couper la somme des valeurs absolues des différences au rang du maximum. De chaque côté, le signe des différences est connu.

#### Solution

**Identité de sommation.** On fixe d’abord $x>0$. Les deux séries de Q15 convergent absolument, ce qui autorise la séparation et le décalage d’indice. On garde à part le terme d’indice zéro,

$$
\begin{aligned}
\sum_{n=1}^{+\infty}D_nu_{n-1}(x)&=\sum_{j=0}^{+\infty}D_{j+1}u_j(x)\\
&=D_1u_0(x)+\sum_{j=1}^{+\infty}D_{j+1}u_j(x).
\end{aligned}
$$

Le premier terme de droite est nul. Par définition des sommes géométriques, $D_{n+1}-D_n=z^n$. Après soustraction de l’autre série, il vient

$$
\begin{aligned}
\sum_{n=1}^{+\infty}D_n\bigl(u_{n-1}(x)-u_n(x)\bigr)&=\sum_{n=1}^{+\infty}(D_{n+1}-D_n)u_n(x)\\
&=\sum_{n=1}^{+\infty}\frac{n^r}{n!}(zx)^n\\
&=S_{r,1}(zx).
\end{aligned}
$$

**Somme des variations.** Avec $h=\lfloor t_x\rfloor$, les termes croissent de $u_0(x)$ à $M_x$ puis décroissent. Sur la première portion, Q10 et le télescopage donnent

$$
\begin{aligned}
\sum_{n=1}^{h}|u_{n-1}(x)-u_n(x)|&=\sum_{n=1}^{h}\bigl(u_n(x)-u_{n-1}(x)\bigr)\\
&=M_x.
\end{aligned}
$$

Sur la seconde, pour $L>h$, le sens de la différence s’inverse,

$$
\sum_{n=h+1}^{L}|u_{n-1}(x)-u_n(x)|=M_x-u_L(x).
$$

Quand $L$ tend vers l’infini à $x$ fixé, $u_L(x)$ tend vers zéro car la série converge. Les deux portions contribuent donc chacune pour $M_x$. Avec la borne uniforme en $n$ de Q15, on en déduit

$$
|S_{r,1}(zx)|\le\frac{2}{|1-z|}\sum_{n=1}^{+\infty}|u_{n-1}(x)-u_n(x)|.
$$

Ainsi, pour tout $x>0$,

$$
\boxed{|S_{r,1}(zx)|\le\frac{4M_x}{|1-z|}}.
$$

Faisons maintenant tendre $x$ vers $+\infty$. Le dénominateur est constant, strictement positif, et Q14 donne le résultat,

$$
\boxed{S_{r,1}(zx)=o(x^r e^x)}.
$$

> [!METHODE]
> C’est une **sommation d’Abel**, analogue discret d’une intégration par parties. En majorant directement chaque $z^nu_n(x)$ en module, on retrouverait la somme complète $S_{r,1}(x)$. Le passage aux différences permet d’exploiter les compensations entre les puissances de $z$.

### Q17

> [!INDICATION]
> Dans chaque série, isoler le coefficient de $x^n$. Sommer les facteurs de rotation à $n$ fixé, en distinguant le cas où la raison de la somme géométrique vaut $1$.

> [!INDICATION]
> Pour l’équivalent, déterminer quelle rotation échappe à l’hypothèse de Q16 et revenir à la partie II pour ce terme.

#### Solution

Posons $\xi=\exp(2i\pi/p)$. Pour chaque $n\ge 1$, le coefficient de $n^r x^n/n!$ dans la somme des séries est

$$
C_n=\sum_{k=0}^{p-1}(\xi^n)^k.
$$

**Rappel de cours.** On a $\xi^n=1$ exactement lorsque $n$ est un multiple de $p$. Dans ce cas, les $p$ termes de la somme valent chacun $1$, donc $C_n=p$. Dans tous les autres cas, la somme géométrique donne

$$
\begin{aligned}
C_n&=\frac{1-(\xi^n)^p}{1-\xi^n}\\
&=0,
\end{aligned}
$$

car $\xi^p=1$.

Les séries convergent absolument pour tout $x$ réel. On peut donc sommer sur les $p$ rotations terme à terme et ne conserver que les indices $n=pj$,

$$
\begin{aligned}
\sum_{k=0}^{p-1}S_{r,1}(\xi^k x)&=\sum_{n=1}^{+\infty}C_n\frac{n^r x^n}{n!}\\
&=p\sum_{j=1}^{+\infty}\frac{(pj)^r x^{pj}}{(pj)!}\\
&=pS_{r,p}(x).
\end{aligned}
$$

Cette identité est exacte, y compris pour $x$ négatif ou nul. Pour étudier la limite en $+\infty$, on distingue deux contributions.

- Pour $k=0$, le terme est $S_{r,1}(x)$, équivalent à $x^r e^x$ d’après Q9.
- Pour $1\le k<p$, le complexe $\xi^k$ est de module un et différent de $1$. Chaque terme est négligeable devant $x^r e^x$ par Q16.

Le nombre de rotations est fixe. Après addition et division par $p$, on obtient la relation $H_{r,p}$,

$$
\boxed{S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{x^r e^x}{p}}.
$$

> [!METHODE]
> Pour $p=2$, les racines de l’unité sont $1$ et $-1$. On retrouve exactement la demi-somme de Q2 pour extraire les puissances paires. C’est la division par le nombre de racines qui fournit le facteur $1/p$.

## Partie IV — Application à une équation différentielle

L’équation $(E)$ s’écrit $t x''(t)-x(t)=0$. On cherche une solution réelle $f$ sur $\mathbb R$, somme d’une série entière, telle que $f'(0)=1$. Pour l’étude à l’infini, la factorielle qui apparaît en Q19 guidera le choix de la série de comparaison.

### Q18

> [!INDICATION]
> Commencer par examiner l’équation en zéro. Quelle valeur de la solution est déjà imposée par l’équation elle-même ?

> [!INDICATION]
> Une fois la série dérivée deux fois et multipliée par $t$, repérer le rang du coefficient qui accompagne $t^n$. Traiter le terme constant à part.

> [!INDICATION]
> Après avoir trouvé les seuls coefficients possibles, vérifier que la série correspondante définit bien une solution sur tout l’intervalle demandé.

#### Solution

**Détermination des coefficients.** Supposons qu’une solution $f$ s’écrive sur $\mathbb R$ sous la forme

$$
f(t)=\sum_{n=0}^{+\infty}c_nt^n.
$$

En zéro, l’équation donne $f(0)=0$, donc $c_0=0$. La condition sur la dérivée donne $c_1=1$.

**Rappel de cours.** Une série entière se dérive terme à terme à l’intérieur de son intervalle de convergence, sans modification du rayon. Deux séries entières de même somme au voisinage de zéro ont les mêmes coefficients.

On calcule, en posant $n=j-1$ à la deuxième ligne,

$$
\begin{aligned}
tf''(t)&=\sum_{j=2}^{+\infty}j(j-1)c_jt^{j-1}\\
&=\sum_{n=1}^{+\infty}n(n+1)c_{n+1}t^n.
\end{aligned}
$$

Comme $tf''(t)=f(t)$, l’identification au rang $n\ge 1$ impose

$$
c_{n+1}=\frac{c_n}{n(n+1)}.
$$

En itérant à partir de $c_1$, on obtient pour $n\ge 1$

$$
\begin{aligned}
c_n&=\frac{1}{\displaystyle\prod_{k=1}^{n-1}k(k+1)}\\
&=\frac{1}{(n-1)!\,n!}.
\end{aligned}
$$

Le produit vide vaut $1$ pour $n=1$. La récurrence détermine toute la suite, ce qui démontre l’unicité dans la classe demandée.

**Existence.** Pour les coefficients trouvés et pour $t\ne 0$, le rapport en module vaut

$$
\left|\frac{c_{n+1}t^{n+1}}{c_nt^n}\right|=\frac{|t|}{n(n+1)}.
$$

Il tend vers zéro quel que soit $t$ fixé. La série a un rayon infini. En reprenant le calcul de $tf''(t)$, la récurrence assure l’égalité avec $f(t)$ pour tout réel $t$, puisque le terme constant est nul. Le coefficient de $t$ vaut bien $1$. La solution cherchée est donc

$$
\boxed{f(t)=\sum_{n=1}^{+\infty}\frac{t^n}{(n-1)!\,n!}}.
$$

> [!PIEGE]
> Diviser l’équation par $t$ ferait disparaître le point où la dérivée est prescrite. Le théorème usuel d’existence et d’unicité pour une équation linéaire résolue en $f''$ ne s’applique pas directement en zéro.

### Q19

> [!INDICATION]
> Transformer $(n-1)!$ pour obtenir un carré de factorielle. Faire apparaître ensuite $(2n)!$ au numérateur et au dénominateur.

> [!INDICATION]
> Appliquer la formule de Stirling au coefficient binomial central en séparant les racines carrées des puissances d’exposant $2n$.

#### Solution

Pour $n\ge 1$, le résultat de Q18 s’écrit

$$
\begin{aligned}
c_n&=\frac{n}{(n!)^2}\\
&=\frac{n}{(2n)!}\binom{2n}{n}.
\end{aligned}
$$

**Rappel de cours.** La formule de Stirling donne

$$
n!\underset{n\to+\infty}{\sim}\sqrt{2\pi n}\left(\frac ne\right)^n.
$$

On l’applique à $(2n)!$ et à chacun des deux facteurs $n!$ du dénominateur du coefficient binomial,

$$
\begin{aligned}
\binom{2n}{n}&\underset{n\to+\infty}{\sim}\frac{\sqrt{4\pi n}}{2\pi n}\frac{(2n/e)^{2n}}{(n/e)^{2n}}\\
&=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}
$$

Le quotient des puissances fournit $2^{2n}$. Il reste à multiplier par $n/(2n)!$, ce qui transforme le facteur $1/\sqrt n$ en $\sqrt n$ au numérateur. On a donc

$$
\boxed{c_n\underset{n\to+\infty}{\sim}\frac{1}{\sqrt{\pi}}\frac{\sqrt n}{(2n)!}\,4^n}.
$$

### Q20

> [!INDICATION]
> Prendre pour coefficients de comparaison l’expression obtenue en Q19 et vérifier toutes les hypothèses du lemme admis, en particulier celle sur le rayon.

> [!INDICATION]
> Lire le pas des indices dans la factorielle. Chercher ensuite l’argument positif dont la puissance d’ordre $2n$ absorbe le produit $4^nt^n$.

> [!INDICATION]
> Pour déterminer la constante, comparer la racine carrée présente dans le coefficient à celle du rang retenu dans $S_{r,p}$.

#### Solution

**Comparaison des sommes.** Pour $n\ge 0$, posons

$$
b_n=\frac{4^n\sqrt n}{\sqrt{\pi}\,(2n)!}.
$$

Le premier coefficient est nul, ce que permet le lemme. Les suivants sont strictement positifs et Q19 donne $c_n\sim b_n$. Pour $n\ge 1$, on calcule

$$
\frac{b_{n+1}}{b_n}=\frac{4\sqrt{1+1/n}}{(2n+1)(2n+2)}.
$$

Ce quotient tend vers zéro, donc la série entière de coefficients $b_n$ a un rayon de convergence infini. Notons

$$
B(t)=\sum_{n=0}^{+\infty}b_nt^n.
$$

Les trois hypothèses du lemme de comparaison asymptotique sont vérifiées. En l’appliquant avec $a_n=c_n$, on obtient

$$
f(t)\underset{t\to+\infty}{\sim}B(t).
$$

**Choix de la série.** La présence de $(2n)!$ conduit à prendre $p=2$. Le poids en racine carrée correspond à $r=1/2$. Pour $t>0$, la puissance à utiliser est donnée par

$$
4^nt^n=(2\sqrt t)^{2n}.
$$

Il faut encore passer de $\sqrt n$ à $\sqrt{2n}$ pour retrouver le poids du terme de rang $2n$. Ainsi

$$
\begin{aligned}
B(t)&=\frac{1}{\sqrt\pi}\sum_{n=1}^{+\infty}\frac{\sqrt n}{(2n)!}(2\sqrt t)^{2n}\\
&=\frac{1}{\sqrt{2\pi}}\sum_{n=1}^{+\infty}\frac{\sqrt{2n}}{(2n)!}(2\sqrt t)^{2n}\\
&=\frac{1}{\sqrt{2\pi}}S_{1/2,2}(2\sqrt t).
\end{aligned}
$$

L’argument $2\sqrt t$ tend vers $+\infty$. Avec le couple **$(r,p)=(1/2,2)$**, Q17 donne

$$
B(t)\underset{t\to+\infty}{\sim}\frac{1}{\sqrt{2\pi}}\frac{(2\sqrt t)^{1/2}}{2}e^{2\sqrt t}.
$$

Le facteur $\sqrt 2$ provenant de la puissance compense celui du dénominateur. Par transitivité des équivalents,

$$
\boxed{f(t)\underset{t\to+\infty}{\sim}\frac{t^{1/4}}{2\sqrt{\pi}}e^{2\sqrt t}}.
$$

> [!PIEGE]
> Q19 concerne les coefficients quand $n$ tend vers l’infini. L’équivalent demandé concerne les sommes quand $t$ tend vers l’infini. C’est le lemme admis qui justifie le passage de l’un à l’autre.

## Bilan

- **Reconnaître une loi dans une série.** Le facteur $e^{-x}$ transforme les poids $x^n/n!$ en probabilités. Pour passer de la concentration à un résultat sur les moments, Q5 construit une minoration et Q6 à Q9 contrôlent les grandes valeurs.
- **Comparer un terme à la somme.** En Q13, chaque voisin à distance fixe est équivalent au terme central. On peut retenir autant de voisins que l’on veut, à condition de choisir la taille du groupe avant de faire tendre $x$ vers l’infini.
- **Exploiter les compensations.** En Q16, les sommes partielles géométriques sont bornées et la somme des variations des poids vaut deux fois leur maximum. Ces deux propriétés expliquent pourquoi les rotations non triviales deviennent négligeables en Q17.
- **Changer de série de référence.** En Q18 à Q20, l’identification des coefficients fournit une formule exacte. Stirling puis le lemme de comparaison permettent de retrouver une série dont on sait déjà estimer la somme.

Pour retravailler le sujet, on peut refaire Q13 en justifiant la constante $1/m$, Q16 en surveillant les deux termes de bord et Q20 en retrouvant séparément la puissance de $t$ et le facteur numérique.
