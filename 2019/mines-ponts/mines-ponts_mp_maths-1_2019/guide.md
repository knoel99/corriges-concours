# Mines-Ponts MP — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment estimer une série exponentielle quand on ne garde qu'un terme sur $p$ et qu'on pondère le terme de degré $pn$ par $(pn)^r$ ? L'épreuve définit
$$S_{r,p}(z)=\sum_{n=1}^{\infty}\frac{(pn)^r}{(pn)!}z^{pn}$$
et appelle $(H_{r,p})$ la propriété $S_{r,p}(x)\sim x^r e^x/p$ lorsque $x\to+\infty$.

- **Q1, puis partie A (Q2 à Q7).** On repère les plus grands termes de la série à pas $1$. Leur taille permet de contrôler les sommes obtenues en remplaçant $x$ par $zx$, où $z$ est une racine de l'unité. C'est ce qui explique le facteur $1/p$.
- **Partie B (Q8 à Q13).** Les coefficients de l'exponentielle, une fois normalisés, sont les probabilités d'une loi de Poisson. La difficulté n'est pas de situer la variable près de sa moyenne, mais de contrôler le poids des grandes valeurs dans une espérance. Un argument sur les coefficients traite ensuite les exposants négatifs.
- **Partie C (Q14 à Q18).** On construit la solution de $f''=tf$ en série entière. Pour identifier son équivalent, il faut conserver les constantes dans deux calculs successifs : celui des coefficients, puis celui de la somme.

**Organisation possible des trois heures, sans calculatrice.** Compter environ 55 minutes jusqu'à Q7, 60 minutes pour B, 55 minutes pour C et 10 minutes de relecture. Q1, Q8 et Q15 sont des entrées directes. En cas de blocage sur la majoration de Q5 ou sur les moments de Q10–Q12, on peut aborder Q14–Q17 : seule la dernière question réutilise l'équivalent établi dans les deux premières parties.

## Question préliminaire

### Q1
> [!INDICATION]
> Commencer par la série dont les exposants sont consécutifs : combien de facteurs supplémentaires apparaissent dans la factorielle lorsqu'on passe de $n$ à $n+1$ ?

> [!INDICATION]
> Pour la série dont certains coefficients sont nuls, chercher un changement de variable plutôt que de diviser deux coefficients consécutifs.

#### Solution
Posons $c_n=(pn)^r/(pn)!$. L'entier $p$ et le réel $r$ sont fixés. Dans le quotient des coefficients, le numérateur ne fait intervenir qu'une puissance de $1+1/n$ :
$$\frac{c_{n+1}}{c_n}=\frac{(1+1/n)^r}{(pn+1)(pn+2)\cdots(pn+p)}.$$
Le numérateur tend vers $1$ et le dénominateur tend vers $+\infty$. Pour tout $w\ne0$, le quotient des modules des termes de $\sum c_n w^n$ tend donc vers zéro. La convergence est absolue pour tout $w$, y compris $w=0$.

Dans la seconde série, $z^{pn}=(z^p)^n$ : il suffit d'évaluer la première en $w=z^p$. **Les deux rayons sont donc $+\infty$.**

## Partie A — Équivalence entre $(H_{r,p})$ et $(H_{r,1})$ lorsque $r>0$

On travaille avec les termes positifs $u_n(x)=n^r x^n/n!$ pour $x>0$, en particulier $u_0(x)=0$. Le passage du pas $1$ au pas $p$ utilisera des termes complexes ; les variations de la suite réelle $u_n(x)$ serviront alors à mesurer les compensations.

### Q2
> [!INDICATION]
> Dans le premier terme de $\varphi_x(t)$, mettre $t$ en facteur et étudier séparément les deux facteurs sur $[1,+\infty[$.

> [!INDICATION]
> Comparer $u_{n-1}(x)$ à $u_n(x)$ en choisissant le sens du quotient qui reste défini pour $n=1$.

#### Solution
Notons $g(t)=t(1-1/t)^r$, de sorte que $\varphi_x(t)=g(t)-x$. La fonction $g$ est continue en $1$ puisque $r>0$, et $g(1)=0$. Sur $]1,+\infty[$, les fonctions $t\mapsto t$ et $t\mapsto(1-1/t)^r$ sont strictement croissantes et positives ; leur produit est strictement croissant. Enfin, $g(t)/t\to1$. Ainsi $g$ prend chaque valeur $x>0$ une fois et une seule, en un point $t_x>1$. La fonction $\varphi_x$ est strictement négative sur $[1,t_x[$, nulle en $t_x$ et strictement positive au-delà.

À présent, pour $n\ge1$, le terme $u_n(x)$ est non nul. Le quotient utile est
$$\frac{u_{n-1}(x)}{u_n(x)}=\frac{n(1-1/n)^r}{x}.$$
Il est inférieur ou égal à $1$ si $n\le t_x$. Il est supérieur ou égal à $1$ si $n\ge t_x$. **Un rang du maximum est donc $m_x=\lfloor t_x\rfloor$** : la suite est croissante de $0$ à $m_x$, puis décroissante à partir de $m_x$. Si $t_x$ est entier, l'égalité a lieu entre les rangs $t_x-1$ et $t_x$ ; cela ne change pas la valeur $M_x$ du maximum.

### Q3
> [!INDICATION]
> Un équivalent de $g(t)$ à l'infini suffit-il après la soustraction de $x$ ? Chercher le terme constant dans le développement de $g$.

> [!INDICATION]
> Tester le signe de $\varphi_x$ en deux points séparés d'une distance $2\varepsilon$ autour du zéro présumé.

#### Solution
Lorsque $t\to+\infty$, la formule de Taylor donne
$$\left(1-\frac1t\right)^r=1-\frac rt+O(t^{-2}).$$
La multiplication par $t$ fait apparaître le terme constant $-r$. Pour $\alpha$ fixé, $x+\alpha$ appartient au domaine pour $x$ assez grand et
$$\varphi_x(x+\alpha)=\alpha-r+O(x^{-1}).$$
**La limite est $\alpha-r$.** Prenons successivement $\alpha=r-\varepsilon$ et $\alpha=r+\varepsilon$ avec $\varepsilon>0$. Les limites sont de signes strictement opposés. Pour $x$ assez grand, la stricte croissance de $\varphi_x$ permet donc de situer $t_x$ entre $x+r-\varepsilon$ et $x+r+\varepsilon$. C'est exactement la définition de
$$\boxed{t_x-x-r\longrightarrow0}$$

### Q4
> [!INDICATION]
> Pour un décalage entier fixé, passer d'un terme à l'autre par des pas de longueur $1$. Que devient le quotient de Q2 près de $\lfloor x\rfloor$ ?

> [!INDICATION]
> Dans la somme demandée, compter les termes avant de prendre une limite.

#### Solution
Soit $m=\lfloor x\rfloor$. Pour tout entier relatif $j$ fixé, $m+j\sim x$ et cet indice est positif pour $x$ assez grand. Comme $g(t)\sim t$, on a
$$\frac{u_{m+j-1}(x)}{u_{m+j}(x)}=\frac{g(m+j)}{x}\longrightarrow1.$$
Si $k>0$, le quotient $u_{m+k}(x)/u_m(x)$ est un produit de $k$ inverses de tels quotients. Si $k<0$, on utilise $-k$ quotients dans l'autre sens. Le cas $k=0$ est immédiat. Ainsi **$u_{m+k}(x)\sim u_m(x)$ à décalage fixé.**

Pour un entier $n\ge0$ fixé, divisons la somme de l'énoncé par $u_m(x)$. Chacun des $n+1$ termes a pour limite $1$ ; la somme a donc pour limite $n+1$, strictement supérieure à $n$. On obtient bien, pour $x$ assez grand,
$$\sum_{i=m-n}^{m}u_i(x)>n\,u_m(x).$$

### Q5
> [!INDICATION]
> Ne pas chercher à majorer toute la série pondérée. De quel côté de $m=\lfloor x\rfloor$ peut-on remplacer $i^r$ par $x^r$ dans une majoration ?

> [!INDICATION]
> Utiliser d'abord un nombre fixé mais arbitraire de termes de Q4. Pour passer ensuite au maximum, examiner les valeurs possibles de $\lfloor t_x\rfloor-m$.

#### Solution
Fixons un entier $n\ge1$. Pour $x$ assez grand, les indices de $m-n$ à $m$ sont positifs et ne dépassent pas $x$. Comme $r>0$,
$$\sum_{i=m-n}^{m}u_i(x)\le x^r\sum_{i=m-n}^m\frac{x^i}{i!}\le x^r e^x.$$
Mais cette même somme dépasse $n\,u_m(x)$ par Q4. Le quotient $u_m(x)/(x^r e^x)$ est donc, pour $x$ assez grand, inférieur à $1/n$. Pour le rendre inférieur à un $\varepsilon>0$ donné, on choisit **d'abord** $n>1/\varepsilon$, **puis** $x$ assez grand pour ce $n$. On a prouvé $u_m(x)=o(x^r e^x)$ sans supposer connu l'équivalent de la série entière. Q4 donne alors
$$\boxed{u_{m+k}(x)=o(x^r e^x)\quad\text{pour chaque entier }k\text{ fixé}}$$

Reste le rang du maximum, dont le décalage peut varier avec $x$. Écrivons $t_x=x+r+\eta_x$, avec $\eta_x\to0$ d'après Q3. Alors
$$\lfloor t_x\rfloor-m=\lfloor (x-m)+r+\eta_x\rfloor.$$
Puisque $0\le x-m<1$ et que $|\eta_x|<1$ pour $x$ assez grand, cet entier reste entre $\lfloor r\rfloor-1$ et $\lfloor r\rfloor+2$. Pour chacun de ces décalages, le quotient par $x^r e^x$ tend vers zéro ; il en est de même du plus grand de ces quotients. Cela donne **$M_x=o(x^r e^x)$.**

> [!PIEGE]
> De $t_x=x+r+o(1)$, on ne peut pas déduire que $\lfloor t_x\rfloor=\lfloor x+r\rfloor$ pour tout $x$ assez grand. Une erreur arbitrairement petite peut faire franchir un entier. Ici, un ensemble fini de décalages suffit.

### Q6
> [!INDICATION]
> Les sommes partielles des puissances de $z$ sont bornées. Faire une sommation par parties à un rang fini pour exploiter ce fait avant de prendre le module.

> [!INDICATION]
> Pour sommer les valeurs absolues des différences de $u_n(x)$, couper la somme au rang où le sens de variation change.

#### Solution
À $x$ fixé, notons simplement $u_n=u_n(x)$. Pour $|z|=1$ et $z\ne1$, la formule géométrique donne $D_n=(1-z^n)/(1-z)$, donc
$$|D_n|\le\frac{2}{|1-z|}.$$
Dans la somme suivante, décalons l'indice du terme contenant $u_{n-1}$ et utilisons $D_{n+1}-D_n=z^n$ :
$$
\begin{aligned}
\sum_{n=1}^N D_n(u_{n-1}-u_n)
&=D_1u_0+\sum_{n=1}^{N-1}(D_{n+1}-D_n)u_n-D_Nu_N\\
&=\sum_{n=0}^{N-1}z^nu_n-D_Nu_N.
\end{aligned}
$$
Le terme de bord tend vers zéro : $D_N$ est borné et $u_N\to0$, puisque la série de terme général $u_N$ converge par Q1. Comme $u_0=0$, **la série proposée a pour somme $S_{r,1}(zx)$.**

Pour la majorer en module, revenons à la première écriture. Jusqu'à $\lfloor t_x\rfloor$, les différences en valeur absolue se télescopent et leur somme vaut $M_x-u_0$. Après ce rang, elles se télescopent dans l'autre sens et leur somme vaut $M_x$, car $u_n\to0$. La somme totale vaut donc $2M_x$. Cela justifie aussi la convergence absolue de la série transformée et donne
$$|S_{r,1}(zx)|\le\frac{4M_x}{|1-z|}.$$
Pour $z$ fixé, Q5 permet de conclure : **$S_{r,1}(zx)=o(x^r e^x)$.**

> [!METHODE]
> Prendre les modules terme à terme dans la série initiale effacerait les oscillations de $z^n$. La sommation par parties les prend en compte dans $D_n$ ; il ne reste ensuite qu'à estimer la variation de la suite réelle.

### Q7
> [!INDICATION]
> Dans la somme des $p$ séries, calculer le facteur qui multiplie le terme de degré $n$. Distinguer les cas selon la divisibilité de $n$.

> [!INDICATION]
> Pour l'équivalence logique, isoler le terme $k=0$ et rapporter les deux membres à l'échelle $x^r e^x$.

#### Solution
Soit $\lambda=\exp(2i\pi/p)$. Si $p$ divise $n$, alors $\lambda^n=1$. Sinon, $\lambda^n$ est une racine $p$-ième de l'unité distincte de $1$. La somme géométrique vérifie donc
$$\sum_{k=0}^{p-1}\lambda^{kn}=
\begin{cases}
p & \text{si }p\mid n,\\
0 & \text{sinon}.
\end{cases}$$
Dans la somme finie des séries $S_{r,1}(\lambda^kx)$, toutes absolument convergentes, seuls subsistent les indices $n$ multiples de $p$. Pour tout $x$ réel,
$$\boxed{\sum_{k=0}^{p-1}S_{r,1}(\lambda^k x)=pS_{r,p}(x)}$$
Lorsque $x\to+\infty$, chaque terme d'indice $k$ entre $1$ et $p-1$ est négligeable devant $x^r e^x$ par Q6. Il n'y en a qu'un nombre fixé. Ainsi
$$\frac{pS_{r,p}(x)}{x^r e^x}-\frac{S_{r,1}(x)}{x^r e^x}\longrightarrow0.$$
Le premier quotient tend vers $1$ si et seulement si le second tend vers $1$. **C'est l'équivalence entre $(H_{r,p})$ et $(H_{r,1})$.**

## Partie B — Une démonstration probabiliste

Pour $X_x$ de loi de Poisson de paramètre $x$, la probabilité de la valeur $n$ vaut $e^{-x}x^n/n!$. Cette formule explique le choix de la loi. On étudie $Z_x=X_x/x$ et, jusqu'à Q12, on suppose $r>0$.

### Q8
> [!INDICATION]
> Comparer le carré du seuil de l'énoncé à la variance de la variable. Quelle inégalité de concentration n'utilise que cette variance ?

#### Solution
On connaît l'espérance $\mathbb E(X_x)=x$ et la variance $\operatorname{Var}(X_x)=x$. L'inégalité de Bienaymé-Tchebychev majore la probabilité d'un écart à la moyenne de plus de $a$ par la variance divisée par $a^2$. Ici,
$$
\begin{aligned}
\mathbb P\bigl(|X_x-x|>\alpha x^{2/3}\bigr)
&\le\frac{x}{(\alpha x^{2/3})^2}\\
&=\frac{1}{\alpha^2 x^{1/3}}.
\end{aligned}
$$
Pour tout $\alpha>0$ fixé, **cette probabilité tend vers zéro.**

> [!METHODE]
> Le seuil $x^{2/3}$ joue deux rôles : il est grand devant l'écart type $\sqrt{x}$, mais petit devant la moyenne $x$. La bande contient donc une probabilité qui tend vers $1$, tout en devenant étroite après division par $x$.

### Q9
> [!INDICATION]
> Traduire l'événement central portant sur $Z_x$ en un événement portant sur $X_x$. Encadrer la puissance $Z_x^r$ sur cet événement.

> [!INDICATION]
> À gauche de la bande, distinguer la borne sur la puissance et la borne sur la probabilité de l'événement.

#### Solution
Posons $\delta=x^{-1/3}$ pour $x>1$ et $C_x=\{|Z_x-1|\le\delta\}$. Le complémentaire de $C_x$ s'écrit $\{|X_x-x|>x^{2/3}\}$. Sa probabilité tend vers zéro par Q8.

Sur l'événement $Z_x<1-\delta$, on a $0\le Z_x^r\le1$, puisque $r>0$. Cet événement est inclus dans $C_x^c$. La variable $A_x$ est donc bornée et
$$0\le\mathbb E(A_x)\le\mathbb P(C_x^c).$$
Ainsi **$\mathbb E(A_x)\to0$.**

Sur $C_x$, la puissance est comprise entre $(1-\delta)^r$ et $(1+\delta)^r$. En dehors de $C_x$, la variable $B_x$ est nulle. Elle est donc également bornée, en particulier intégrable, et
$$(1-\delta)^r\mathbb P(C_x)\le\mathbb E(B_x)\le(1+\delta)^r\mathbb P(C_x).$$
Les deux bornes tendent vers $1$, d'où **$\mathbb E(B_x)\to1$.**

### Q10
> [!INDICATION]
> Décomposer l'espérance selon les valeurs entières $m$ de $X_x$. Examiner les petites valeurs de $m$ avant d'écrire le produit comme quotient de factorielles.

> [!INDICATION]
> Dans la somme restante, changer d'indice pour retrouver les probabilités d'une loi de Poisson. Transformer aussi la condition qui porte sur l'indice.

#### Solution
Notons $h_x=x+x^{2/3}$ et $P_N(T)=T(T-1)\cdots(T-N+1)$. Si $0\le m<N$, le produit $P_N(m)$ contient un facteur nul. Si $m\ge N$, il vaut $m!/(m-N)!$. Dans les deux cas, il est positif ou nul : on peut calculer l'espérance de $Y_{N,x}$ par une somme de termes positifs avant même de savoir qu'elle est finie.

Le facteur $m!$ se simplifie contre celui de la probabilité de Poisson. En posant $j=m-N$, on obtient
$$
\begin{aligned}
\mathbb E(Y_{N,x})
&=\sum_{\substack{m\ge N\\m>h_x}}e^{-x}\frac{x^m}{(m-N)!}\\
&=x^N\sum_{\substack{j\ge0\\j>h_x-N}}e^{-x}\frac{x^j}{j!}\\
&=x^N\mathbb P(X_x>h_x-N).
\end{aligned}
$$
En particulier, l'espérance est majorée par $x^N$, ce qui prouve l'intégrabilité pour tout $x>0$.

Comme $N$ est fixé, on a $N\le x^{2/3}/2$ pour $x$ assez grand. L'événement $X_x>h_x-N$ implique alors $X_x-x>x^{2/3}/2$. Q8 avec $\alpha=1/2$ montre que sa probabilité tend vers zéro. Finalement,
$$\boxed{\mathbb E(Y_{N,x})=o(x^N)}$$

### Q11
> [!INDICATION]
> Remplacer provisoirement la variable aléatoire par une indéterminée $T$. Dans quel espace de polynômes les produits de Q10 forment-ils une famille de degrés distincts ?

> [!INDICATION]
> Après retour à la variable aléatoire, comparer la normalisation $x^N$ avec celle qui convient à chacun des produits.

#### Solution
Pour $1\le k\le N$, le polynôme $P_k(T)=\prod_{j=0}^{k-1}(T-j)$ est unitaire de degré $k$ et s'annule en zéro. Les $P_k$ sont linéairement indépendants car leurs degrés sont distincts. Ils sont au nombre de $N$, dimension de l'espace de base $T,T^2,\ldots,T^N$. Ils forment donc une autre base de ce même espace. En particulier, il existe des réels $a_1,\ldots,a_N$, indépendants de $x$, tels que
$$T^N=\sum_{k=1}^Na_kP_k(T).$$
Évaluons en $X_x$ et multiplions par $\mathbf 1_{\{X_x>h_x\}}$. Chaque produit du membre de droite devient $Y_{k,x}$, ce qui prouve l'identité demandée.

L'événement $\{X_x>h_x\}$ est aussi $\{Z_x>1+x^{-1/3}\}$. Après division par $x^N$, la linéarité de l'espérance donne
$$\mathbb E\bigl(\mathbf 1_{\{Z_x>1+x^{-1/3}\}}Z_x^N\bigr)
=\sum_{k=1}^Na_k x^{k-N}\frac{\mathbb E(Y_{k,x})}{x^k}.$$
Pour $x\ge1$, le facteur $x^{k-N}$ est borné et le quotient qui le suit tend vers zéro par Q10. La somme est finie : **l'espérance cherchée tend vers zéro.**

> [!METHODE]
> Le choix de la base polynomiale dépend du calcul à faire. Par exemple, $T^2=T(T-1)+T$ : sous une loi de Poisson, chacun des deux termes à droite simplifie la factorielle de la probabilité, alors que $T^2$ ne le fait pas directement.

### Q12
> [!INDICATION]
> Sur l'événement de droite, de quel côté de $1$ se trouve $Z_x$ ? Comparer sa puissance réelle à une puissance entière.

> [!INDICATION]
> Une fois les trois régions réunies, développer l'espérance selon les valeurs de $X_x$ pour retrouver la série de départ.

#### Solution
Prenons un entier $N\ge r$. Lorsque $Z_x>1+x^{-1/3}$, on a $Z_x>1$ et donc $Z_x^r\le Z_x^N$. L'espérance de la puissance réelle sur cet événement est positive ou nulle et majorée par celle de Q11. Par conséquent,
$$\mathbb E\bigl(\mathbf 1_{\{Z_x>1+x^{-1/3}\}}Z_x^r\bigr)\longrightarrow0.$$
Pour $x>1$, la région de gauche, la bande centrale avec ses bords et la région de droite forment une partition. Les deux premières contributions à l'espérance ont été traitées en Q9. En les additionnant à la troisième, on obtient **$\mathbb E(Z_x^r)\to1$.**

Enfin, le terme de rang zéro ne contribue pas puisque $r>0$. La formule de la loi de Poisson donne
$$
\begin{aligned}
\mathbb E(Z_x^r)
&=\sum_{n=1}^{\infty}\left(\frac nx\right)^r e^{-x}\frac{x^n}{n!}\\
&=\frac{S_{r,1}(x)}{x^r e^x}.
\end{aligned}
$$
La limite obtenue est donc exactement $(H_{r,1})$. Par Q7, **$(H_{r,p})$ est vraie pour tout entier $p\ge1$ lorsque $r>0$.**

> [!PIEGE]
> La concentration de $Z_x$ près de $1$ ne suffit pas à elle seule pour conclure sur $\mathbb E(Z_x^r)$. Un événement de petite probabilité peut porter des valeurs très grandes : c'est précisément la contribution contrôlée en Q10 et Q11.

### Q13
> [!INDICATION]
> Décaler l'indice après avoir extrait $x^p$, puis écrire les deux séries en une variable qui rend leurs exposants consécutifs.

> [!INDICATION]
> Simplifier le quotient des coefficients en isolant les $p$ facteurs issus des factorielles. Pour conclure pour un exposant quelconque, choisir un exposant de départ où le résultat est acquis.

#### Solution
La variable adaptée est $y=x^p$. Après décalage d'un rang, on a
$$x^{-p}S_{r,p}(x)=\sum_{n=0}^{\infty}c_ny^n,\qquad c_n=\frac{(p(n+1))^r}{(p(n+1))!}.$$
Pour écrire $S_{r-p,p}(x)$ en la même variable, prenons $b_0=0$ et $b_n=(pn)^{r-p}/(pn)!$ pour $n\ge1$. Ainsi aucun terme $0^{r-p}$ n'est à définir. Pour $n\ge1$, le quotient se simplifie :
$$
\begin{aligned}
\frac{c_n}{b_n}
&=\frac{(pn+p)^r}{(pn)^{r-p}}\frac{(pn)!}{(pn+p)!}\\
&=\left(1+\frac1n\right)^r\prod_{j=1}^p\frac{pn}{pn+j}.
\end{aligned}
$$
Chaque facteur tend vers $1$ et $p$ est fixé. Les coefficients sont donc équivalents. De plus, $b_n>0$ dès $n=1$ et la série en $y$ des $b_n$ a un rayon infini par Q1. Les hypothèses du lemme de comparaison de l'énoncé sont vérifiées. En l'appliquant lorsque $y=x^p\to+\infty$, on obtient
$$\boxed{S_{r,p}(x)\sim x^p S_{r-p,p}(x)}$$
Si le membre de gauche est équivalent à $x^r e^x/p$, la division par $x^p$ donne $(H_{r-p,p})$. Pour atteindre un réel $r$ quelconque, fixons $m\ge0$ entier tel que $r+mp>0$. On connaît $(H_{r+mp,p})$ par Q12 et Q7. En appliquant $m$ fois l'implication précédente, on arrive à **$(H_{r,p})$, sans aucune restriction sur le signe de $r$.**

> [!PIEGE]
> Pour $p>1$, les coefficients en la variable $x$ sont nuls à une infinité de rangs. Le lemme exige une positivité stricte à partir d'un certain rang : c'est la raison du passage à $y=x^p$.

## Partie C — Application à l'équation d'Airy

Il faut à présent trouver la solution de $f''(t)=t f(t)$ avec $f(0)=1$ et $f'(0)=0$. La récurrence sur ses coefficients fera apparaître un produit de facteurs décalés. Q14 prépare l'estimation de ce produit sans supposer de formule préalable sur la fonction Gamma.

### Q14
> [!INDICATION]
> Dans $v_n-v_{n-1}$, simplifier les deux sommes de logarithmes avant d'effectuer un développement limité.

> [!INDICATION]
> Observer les termes d'ordre $1/n$. Quelle précision faut-il pour justifier la convergence de la série des différences ?

#### Solution
Fixons $x>0$. Les différences sont définies pour $n\ge2$. Dans la première somme de $v_n$ il reste le terme $\ln n$, et dans la dernière il reste $-\ln(n+x)$. D'où
$$
\begin{aligned}
v_n-v_{n-1}
&=\ln n-\ln(n+x)+x\ln\!\left(\frac n{n-1}\right)\\
&=-\ln(1+x/n)-x\ln(1-1/n).
\end{aligned}
$$
Le premier logarithme avec son signe vaut $-x/n+x^2/(2n^2)+O(n^{-3})$. Le second terme vaut $x/n+x/(2n^2)+O(n^{-3})$. Les termes d'ordre un en $1/n$ se compensent :
$$v_n-v_{n-1}=\frac{x(x+1)}{2n^2}+O(n^{-3}).$$
Par comparaison avec $\sum n^{-2}$, la série des différences converge absolument. Sa somme partielle jusqu'à $n$ est $v_n-v_1$, donc $v_n$ a une limite réelle $\ell_x$.

Posons $\Gamma(x)=\exp(\ell_x)$. Ce nombre est fini et strictement positif. En exponentiant la définition de $v_n$, on trouve
$$e^{v_n}=\frac{n^x n!}{\prod_{k=0}^n(x+k)}.$$
Le passage à la limite donne la formule d'Euler sous la forme voulue :
$$\boxed{\prod_{k=0}^n(x+k)\sim\frac{n^x n!}{\Gamma(x)}}$$

### Q15
> [!INDICATION]
> Introduire deux inconnues pour se ramener à un système linéaire du premier ordre. Vérifier sur quel intervalle ses coefficients sont continus.

#### Solution
Prenons pour inconnues $u=f$ et $v=f'$. Le système sur la colonne $U=(u,v)^{\mathsf T}$ s'écrit
$$U'(t)=\begin{pmatrix}0&1\\t&0\end{pmatrix}U(t),$$
avec $U(0)=(1,0)^{\mathsf T}$. Le théorème de Cauchy pour un système **linéaire** à coefficients continus donne une unique solution sur tout l'intervalle de continuité, ici $\mathbb R$. Sa première composante vérifie $u'=v$ et admet pour dérivée seconde $v'=tu$. Réciproquement, toute solution du problème initial fournirait une solution de ce système. Il existe donc **une unique solution $f$ sur $\mathbb R$ avec les données initiales prescrites.**

### Q16
> [!INDICATION]
> Chercher d'abord les coefficients d'une solution éventuelle. Traiter séparément le coefficient constant de $f''$ et comparer ensuite les puissances de même degré.

> [!INDICATION]
> Regrouper les indices selon leur reste modulo le pas de la récurrence. Que reste-t-il à vérifier avant d'invoquer l'unicité de Q15 ?

#### Solution
Écrivons une série candidate $\sum_{n\ge0}a_n t^n$. Il faut $a_0=1$ et $a_1=0$. Le terme constant de la dérivée seconde vaut $2a_2$, tandis que celui de $tf(t)$ est nul. Il faut donc aussi $a_2=0$.

Pour $n\ge0$, le coefficient de $t^{n+1}$ dans la dérivée seconde provient de $a_{n+3}t^{n+3}$. Dans $tf(t)$, il provient de $a_nt^n$. L'égalité impose
$$a_{n+3}=\frac{a_n}{(n+3)(n+2)}.$$
Les classes d'indices $1$ et $2$ modulo $3$ restent nulles. Pour la classe de $0$, on trouve en partant de $a_0=1$ :
$$
\begin{aligned}
a_{3n}
&=\frac{1}{\prod_{j=1}^n(3j)(3j-1)}\\
&=\frac{1}{9^n n!\prod_{k=0}^{n-1}(k+2/3)}.
\end{aligned}
$$
Le produit vide pour $n=0$ redonne bien $a_0=1$.

Vérifions que ces coefficients construisent effectivement une fonction. Pour $t\ne0$, le quotient des valeurs absolues des termes de rangs $3n+3$ et $3n$ vaut
$$\frac{|t|^3}{(3n+3)(3n+2)}.$$
Il tend vers zéro. La série converge donc absolument pour tout $t$ et son rayon est infini. Elle peut être dérivée deux fois terme à terme ; la récurrence assure alors que sa somme satisfait l'équation. Les valeurs en zéro sont celles demandées, donc Q15 identifie la somme :
$$\boxed{f(t)=\sum_{n=0}^{\infty}a_{3n}t^{3n}\qquad(t\in\mathbb R)}$$

> [!METHODE]
> Pour résoudre une équation différentielle par série entière, la récurrence fournit des coefficients candidats, pas encore une solution. C'est la preuve de convergence qui autorise la dérivation et permet ensuite d'utiliser l'unicité.

### Q17
> [!INDICATION]
> Aligner le dernier indice du produit de Q16 sur celui de la formule d'Euler. Conserver la factorielle exacte avant de simplifier la puissance de $n$.

> [!INDICATION]
> Pour passer de $(n!)^2$ à $(2n)!$, introduire le coefficient binomial central et lui appliquer la formule de Stirling.

#### Solution
Dans le produit de Q16, l'indice $k$ va de $0$ à $n-1$. Appliquons donc Q14 au rang $n-1$ et au paramètre $x=2/3$ :
$$\prod_{k=0}^{n-1}(k+2/3)\sim\frac{(n-1)^{2/3}(n-1)!}{\Gamma(2/3)}.$$
La puissance $(n-1)^{2/3}$ peut être remplacée par $n^{2/3}$ dans un équivalent, tandis que la factorielle $(n-1)!$ vaut exactement $n!/n$. Le membre de droite est ainsi équivalent à $n^{-1/3}n!/\Gamma(2/3)$. En reportant dans le dénominateur de $a_{3n}$, on obtient
$$\boxed{a_{3n}\sim\frac{\Gamma(2/3)n^{1/3}}{9^n(n!)^2}}$$

Pour la seconde forme, la formule de Stirling donne
$$
\begin{aligned}
\binom{2n}{n}
&\sim\frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}\\
&=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}
$$
On écrit alors $1/(n!)^2=\binom{2n}{n}/(2n)!$. Le facteur $4^n$ se combine avec $9^{-n}$ pour donner $(2/3)^{2n}$ ; la puissance $n^{1/3}$ se combine avec $n^{-1/2}$ pour donner $n^{-1/6}$. Finalement,
$$\boxed{a_{3n}\sim\frac{\Gamma(2/3)}{\sqrt{\pi}}\,\frac{n^{-1/6}(2/3)^{2n}}{(2n)!}}$$

### Q18
> [!INDICATION]
> Le lemme de comparaison porte sur deux séries en une même variable. Commencer par celle qui regroupe les termes non nuls de la série de $f$.

> [!INDICATION]
> Dans la série modèle de Q17, la factorielle fixe le pas à choisir. Chercher l'argument dont la puissance $2n$ absorbe à la fois la puissance de $t$ et celle de $2/3$.

#### Solution
Notons $K=\Gamma(2/3)/\sqrt{\pi}$. Pour comparer les séries en $y=t^3$, prenons $b_0=0$ et
$$b_n=K\,\frac{n^{-1/6}(2/3)^{2n}}{(2n)!}\qquad(n\ge1).$$
Ces coefficients sont positifs pour $n\ge1$ ; le quotient $b_{n+1}/b_n$ tend vers zéro, donc la série de comparaison a un rayon infini. Par Q17, $a_{3n}\sim b_n$. Le lemme donne, lorsque $t\to+\infty$,
$$f(t)\sim\sum_{n=1}^{\infty}b_n t^{3n}.$$
La différence au rang zéro ne pose aucun problème : le lemme ne demande l'équivalence des coefficients qu'à l'infini.

Identifions cette somme. Pour $t>0$, posons $s=\frac23 t^{3/2}$, de sorte que $s^{2n}=(2/3)^{2n}t^{3n}$. Il reste à faire porter la puissance $-1/6$ sur $2n$, comme dans la définition de $S_{r,2}$ :
$$
\begin{aligned}
\sum_{n=1}^{\infty}b_n t^{3n}
&=K\sum_{n=1}^{\infty}\frac{n^{-1/6}}{(2n)!}s^{2n}\\
&=2^{1/6}K S_{-1/6,2}(s).
\end{aligned}
$$
Q13 est indispensable ici, car l'exposant est négatif. Elle donne $S_{-1/6,2}(s)\sim s^{-1/6}e^s/2$. Or $s^{-1/6}=(2/3)^{-1/6}t^{-1/4}$. On en déduit
$$\boxed{f(t)\sim C\,t^{-1/4}\exp\!\left(\frac23t^{3/2}\right)\qquad(t\to+\infty)}$$
où la constante se simplifie en
$$
\begin{aligned}
C&=\frac{2^{1/6}}{2}\frac{\Gamma(2/3)}{\sqrt{\pi}}\left(\frac23\right)^{-1/6}\\
&=\frac{3^{1/6}\Gamma(2/3)}{2\sqrt{\pi}}.
\end{aligned}
$$

> [!PIEGE]
> Les deux facteurs liés au pas $2$ ont des origines différentes : $2^{1/6}$ convertit le poids $n^{-1/6}$ en $(2n)^{-1/6}$, tandis que $1/2$ provient de l'équivalent de la somme à pas $2$. Aucun des deux ne doit disparaître lors du changement de variable.

## Bilan

- **Estimer un terme sans connaître la somme.** Autour de $\lfloor x\rfloor$, un nombre arbitraire mais fixé de termes sont équivalents. Majorer leur somme du côté où $i^r\le x^r$ suffit à montrer qu'un seul terme est négligeable devant $x^r e^x$.
- **Séparer les degrés d'une série.** La somme sur les racines $p$-ièmes de l'unité sélectionne exactement les multiples de $p$. Pour en déduire un équivalent, le travail supplémentaire est la majoration des sommes oscillantes, obtenue ici par sommation par parties.
- **Passer d'une concentration à un moment.** Sur la bande centrale, on encadre la variable ; sur la queue de droite, on change de base polynomiale pour exploiter la loi de Poisson. Ces arguments répondent à deux questions différentes : où est la probabilité, et combien pèsent les grandes valeurs ?
- **Passer des coefficients à la fonction.** Vérifier la positivité et le rayon de convergence avant d'appliquer le lemme. Dans Q18, il y a deux choix de variable successifs : $t^3$ pour comparer les coefficients, puis $\frac23t^{3/2}$ pour reconnaître la série dont on connaît l'équivalent.

Un contrôle simple du résultat général est le cas $r=0$, $p=2$ : la série vaut $\cosh x-1$, bien équivalente à $e^x/2$.
