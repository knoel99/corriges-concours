# X PC — Deuxième composition de mathématiques 1999 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, avec calculatrice autorisée, part d’une question d’approximation. Comment reconstruire l’intégrale d’un polynôme à partir de quelques valeurs, puis appliquer la même formule à une fonction régulière ? Elle revient ensuite à l’intégration exacte et mesure la taille de cette opération à partir des coefficients du polynôme.

- La première partie mobilise la parité, l’interpolation et la formule de Taylor-Lagrange. Q1 et Q2 donnent les outils qui servent au calcul des poids en Q5. La dérivation répétée en Q5b demande un peu d’organisation.
- La deuxième partie utilise la compacité en dimension finie et les cas d’égalité de majorations classiques. Q7 se traite rapidement en comparant les carrés des coefficients.
- La troisième partie fait varier le degré. Le travail consiste à choisir les bonnes suites et à distinguer existence d’une borne et réalisation du supremum. Les polynômes de Q8 sont un bon point de départ.

Si le calcul de la dérivée sixième prend du temps, on peut poursuivre avec les deux dernières parties. Leurs preuves réutilisent les moments de Q1 et les résultats sur les normes, sans dépendre des valeurs numériques de Q5.

## Première partie

**Rappels de cours.** Une forme linéaire est déterminée par ses valeurs sur une base. Deux polynômes de degré au plus $n$ qui coïncident en $n+1$ points distincts sont égaux puisque leur différence admet alors trop de racines pour être non nulle. La formule de Taylor-Lagrange majore le reste à partir d’une dérivée bornée sur l’intervalle qui joint le point de développement au point d’évaluation.

### Q1

> [!INDICATION]
> Commencer par intégrer un monôme en distinguant les deux parités.

> [!INDICATION]
> Utiliser l’image de la constante $1$ pour calculer le rang. Pour fabriquer des éléments du noyau, corriger chaque monôme de degré positif par un terme constant.

#### Solution

L’espace $E$ est formé des polynômes de degré au plus $n$. Posons $m=\lfloor n/2\rfloor$. Les monômes impairs ont une intégrale nulle sur $[-1,1]$ et le monôme $x^{2j}$ a pour intégrale $2/(2j+1)$. Par linéarité,

$$
\boxed{L(P)=2\sum_{j=0}^{m}\frac{a_{2j}}{2j+1}.}
$$

Comme $L(1)=2$, la forme linéaire est de rang $1$. Le théorème du rang donne

$$
\boxed{\dim\ker L=n.}
$$

Pour $1\le p\le n$, définissons $B_p$ par

$$
B_p(x)=x^p-\frac{1}{2}\int_{-1}^{1}t^p\,\mathrm{d}t.
$$

Chaque $B_p$ appartient au noyau, et les $B_p$ sont libres par comparaison des coefficients de degré positif. **La famille $(B_p)_{1\le p\le n}$ est donc une base de $\ker L$.** Elle est vide lorsque $n=0$.

Concrètement, on garde les monômes impairs. Pour chaque $j\ge 1$ tel que $2j\le n$, le monôme pair corrigé s’écrit

$$
B_{2j}(x)=x^{2j}-\frac1{2j+1}.
$$

> [!METHODE]
> Pour construire une base du noyau d’une forme linéaire, partir d’une base de l’espace ambiant et isoler un vecteur d’image non nulle. En retranchant à chaque autre vecteur un multiple convenable de celui-ci, on obtient autant de vecteurs indépendants que le théorème du rang l’exige.

### Q2

> [!INDICATION]
> **a)** Construire un produit qui s’annule aux nœuds requis, puis choisir son facteur de normalisation.

> [!INDICATION]
> **b)** Écrire $P$ comme combinaison des polynômes de a) en comparant les valeurs aux nœuds. Pour l’unicité des poids, tester la formule sur des polynômes qui isolent chacun un nœud.

#### Solution

**a)** Pour $0\le i\le n$, le polynôme

$$
\boxed{P_i(x)=\prod_{\substack{0\le j\le n\\ j\ne i}}\frac{x-x_j}{x_i-x_j}}
$$

appartient à $E$ et possède les valeurs demandées aux nœuds. Le produit vide vaut $1$. Chaque facteur est bien défini puisque les nœuds sont distincts. Au nœud $x_i$, chaque quotient vaut $1$. À un autre nœud $x_j$, le facteur d’indice $j$ s’annule.

**b)** Pour $P\in E$, les deux membres de l’identité suivante ont les mêmes valeurs aux $n+1$ nœuds distincts et sont de degré au plus $n$.

$$
P=\sum_{i=0}^n P(x_i)P_i.
$$

Il suffit donc de prendre

$$
\boxed{\lambda_i=L(P_i).}
$$

Réciproquement, substituer $P_i$ à $P$ dans la représentation de $L$ impose cette valeur pour chaque coefficient, ce qui prouve l’unicité.

> [!METHODE]
> Les valeurs aux nœuds sont les coordonnées de $P$ dans la base $(P_i)$. Une forme linéaire appliquée à $P$ se lit alors comme une somme de ces coordonnées pondérées par les images des vecteurs de base.

### Q3

> [!INDICATION]
> Examiner les valeurs de $P_i(-x)$ aux nœuds et réutiliser le critère d’égalité de Q2.

> [!INDICATION]
> Pour passer du degré $n$ au degré $n+1$, isoler le seul monôme qui s’ajoute à la base. Étudier séparément son intégrale et sa somme pondérée.

#### Solution

La symétrie des nœuds donne $P_i(-x_j)=P_i(x_{n-j})$. Aux $n+1$ nœuds, $P_i(-x)$ et $P_{n-i}(x)$ coïncident. Ces polynômes sont de degré au plus $n$, donc ils sont égaux. Le changement de variable $t=-x$ dans l’intégrale donne

$$
\boxed{\lambda_{n-i}=\lambda_i.}
$$

Si $n$ est pair, $x^{n+1}$ est impair. Son intégrale est nulle. Dans la somme pondérée, la permutation $i\mapsto n-i$ change le signe de chaque puissance $x_i^{n+1}$ et conserve le poids associé. La somme est donc nulle. Lorsque $n$ est pair, le nœud central est $0$ et sa contribution est elle aussi nulle. En décomposant chaque polynôme de degré au plus $n+1$ en un élément de $E$ et un multiple de $x^{n+1}$, on obtient

$$
\boxed{\int_{-1}^{1}P(x)\,\mathrm{d}x=\sum_{i=0}^n\lambda_iP(x_i).}
$$

> [!METHODE]
> Ajouter un degré à une formule d’intégration déjà exacte revient à la tester sur le nouveau monôme de la base. Sur un intervalle centré en $0$, l’imparité donne l’annulation de l’intégrale. Pour la somme pondérée, il faut aussi vérifier la symétrie des poids.

### Q4

> [!INDICATION]
> **a)** Soustraire un polynôme que la formule de quadrature intègre exactement. La formule de Taylor-Lagrange permet de choisir ce polynôme en fonction de $f$.

> [!INDICATION]
> Développer autour de $0$ et garder la puissance de $|x|$ jusqu’au calcul de l’intégrale du reste. Pour les évaluations aux nœuds, appliquer l’inégalité triangulaire.

> [!INDICATION]
> **b)** Repérer dans Q3 jusqu’à quel ordre le même choix de polynôme est possible. Reprendre la preuve avec cet ordre.

#### Solution

**a)** Soit $T_m$ le polynôme de Taylor de $f$ en $0$ à l’ordre $m$.

$$
T_m(x)=\sum_{r=0}^{m}\frac{f^{(r)}(0)}{r!}x^r.
$$

Lorsque $f$ est de classe $\mathcal C^{m+1}$ et que la quadrature est exacte sur les polynômes de degré au plus $m$, on peut remplacer $f$ par $f-T_m$ dans l’erreur. Notons $M_{m+1}$ le supremum de $|f^{(m+1)}|$ sur $[-1,1]$. L’inégalité de Taylor-Lagrange donne, pour $x\in[-1,1]$,

$$
|f(x)-T_m(x)|\le \frac{M_{m+1}|x|^{m+1}}{(m+1)!}.
$$

La valeur absolue de l’intégrale du reste est majorée par l’intégrale de sa valeur absolue. La parité de $|x|^{m+1}$ permet de calculer le facteur qui en résulte.

$$
\int_{-1}^1 |x|^{m+1}\,\mathrm{d}x=\frac{2}{m+2}.
$$

Pour la somme, le reste au nœud $x_i$ est multiplié par un poids dont on prend la valeur absolue. Il vient

$$
\left|\int_{-1}^{1}f(x)\,\mathrm{d}x-\sum_{i=0}^n\lambda_i f(x_i)\right|\le \frac{M_{m+1}}{(m+1)!}\left(\frac{2}{m+2}+\sum_{i=0}^n|\lambda_i||x_i|^{m+1}\right).
$$

En prenant $m=n$ d’après Q2 et en utilisant $|x_i|\le 1$, on obtient les constantes

$$
\boxed{\alpha=\frac{2}{(n+2)!}}
$$

$$
\boxed{\beta=\frac{1}{(n+1)!}.}
$$

**b)** Sous les hypothèses de symétrie et de parité, Q3 permet de prendre $m=n+1$. La majoration de a) devient

$$
\boxed{\left|\int_{-1}^{1}f(x)\,\mathrm{d}x-\sum_{i=0}^n\lambda_i f(x_i)\right|\le M_{n+2}\left(\frac{2}{(n+3)!}+\frac{1}{(n+2)!}\sum_{i=0}^n|\lambda_i|\right).}
$$

> [!PIEGE]
> À ce stade, les poids sont des réels quelconques. Le facteur $\sum_i|\lambda_i|$ vient de l’inégalité triangulaire. L’exactitude sur les constantes donne $\sum_i\lambda_i=2$. Pour remplacer la somme des valeurs absolues par cette somme signée, il faut vérifier que les poids sont positifs.

### Q5

> [!INDICATION]
> **a)** Utiliser la symétrie pour réduire le nombre d’inconnues. Parmi les monômes de degré au plus $4$, choisir ceux qui apportent des équations indépendantes.

> [!INDICATION]
> **b)** À chaque dérivation, mettre l’exponentielle en facteur. Étudier ensuite la variation du facteur polynomial en fonction de $|x|$.

> [!INDICATION]
> Dans la preuve de Q4b, revenir à l’étape qui précède la majoration des puissances de $|x_i|$ par $1$. Calculer leur contribution pour les nœuds donnés.

#### Solution

**a)** Les nœuds, dans l’ordre, sont $(-1,-1/2,0,1/2,1)$. Par symétrie, on peut noter $a$ la valeur commune de $\lambda_0$ et $\lambda_4$. De même, notons $b$ la valeur commune de $\lambda_1$ et $\lambda_3$. Posons enfin $c=\lambda_2$. L’exactitude pour $1$, $x^2$ et $x^4$ fournit, après division par $2$,

$$
a+b+\frac c2=1.
$$

$$
a+\frac b4=\frac13.
$$

$$
a+\frac b{16}=\frac15.
$$

Les monômes impairs n’apportent aucune équation supplémentaire puisque les poids symétriques annulent leur contribution. La différence des deux dernières équations donne $3b/16=2/15$. On remonte ensuite de $b$ à $a$ avec la deuxième équation, puis à $c$ avec la première. On en déduit

$$
\boxed{(\lambda_0,\lambda_1,\lambda_2,\lambda_3,\lambda_4)=\frac1{45}(7,32,12,32,7).}
$$

**b)** Pour $f(x)=e^{x^2/16}$, écrivons $f^{(r)}=A_r f$. La relation $f'(x)=(x/8)f(x)$ donne la récurrence

$$
A_{r+1}(x)=A_r'(x)+\frac{x}{8}A_r(x).
$$

La dérivation de $A_r f$ produit le terme $A_r'f$. Le terme restant vient de $A_r f'$. En partant de $A_0=1$ et en répétant l’opération, l’avant-dernière étape donne

$$
A_5(x)=\frac{15x}{8^3}+\frac{10x^3}{8^4}+\frac{x^5}{8^5}.
$$

L’application suivante de la récurrence donne

$$
A_6(x)=\frac{15}{8^3}+\frac{45x^2}{8^4}+\frac{15x^4}{8^5}+\frac{x^6}{8^6}.
$$

Le produit $A_6(x)f(x)$ est positif et croissant en $|x|$ sur $[-1,1]$. Ainsi,

$$
M_6=\frac{10681e^{1/16}}{262144}.
$$

Les poids sont positifs et leur somme vaut $2$. La borne de Q4b donne donc déjà une erreur au plus égale à $M_6/315$. En conservant les facteurs $|x_i|^6$ dans l’estimation établie en Q4, les nœuds extrêmes apportent $14/45$ et les nœuds intermédiaires apportent $1/45$. Le centre ne contribue pas. On calcule donc

$$
\sum_{i=0}^4|\lambda_i||x_i|^6=\frac13.
$$

On en déduit la majoration

$$
\boxed{\left|\int_{-1}^{1}e^{(x/4)^2}\,\mathrm{d}x-\sum_{i=0}^4\lambda_i e^{(x_i/4)^2}\right|\le \frac{13M_6}{15120}.}
$$

Ce majorant est inférieur à $3{,}74\times 10^{-5}$, comme on le vérifie avec $e^{1/16}\le 16/15$, conséquence de $e^{-t}\ge 1-t$.

> [!METHODE]
> Quand la formule de quadrature est appliquée à des nœuds concrets, garder les distances à l’origine dans la majoration du reste. Une évaluation près du centre peut avoir un poids important et contribuer très peu à la borne, à cause de la puissance de cette distance.

## Deuxième partie

**Rappels de cours.** En dimension finie, les normes sont équivalentes, les formes linéaires sont continues et les parties fermées bornées sont compactes. L’égalité dans Cauchy–Schwarz pour deux vecteurs non nuls a lieu lorsqu’ils sont colinéaires.

### Q6

> [!INDICATION]
> **a)** Identifier le théorème d’optimisation applicable à la boule unité fermée. Si un maximiseur est à l’intérieur de cette boule, essayer de le multiplier par un scalaire.

> [!INDICATION]
> **b)** Lire ce que l’inégalité proposée donne sur la boule, puis utiliser le polynôme pour lequel l’égalité est atteinte.

#### Solution

**a)** En dimension finie, $L$ est continue et la boule unité fermée de $N$ est compacte. La fonction $|L|$ y atteint donc son maximum $N(L)$ en un polynôme $Q$. Ce maximum est strictement positif car la constante $1/N(1)$ appartient à la boule et son image vaut $2/N(1)$. Ainsi $Q\ne 0$. Si $N(Q)<1$, le polynôme $Q/N(Q)$ est dans la boule et son image en valeur absolue est strictement supérieure à $N(L)$. Par conséquent,

$$
\boxed{N(Q)=1.}
$$

**b)** Si $|L(P)|\le K N(P)$ pour tout $P\in E$, alors $|L(P)|\le K$ sur la boule unité et donc $N(L)\le K$. Si un polynôme $Q$ vérifie $N(Q)=1$ et $|L(Q)|=K$, la définition du supremum donne aussi $N(L)\ge K$. **Dans ce cas, $N(L)=K$.**

> [!METHODE]
> Chercher d’abord une majoration valable pour tout $P$. Chercher ensuite un polynôme unitaire qui réalise l’égalité. Ces deux vérifications suffisent pour calculer la norme et guident la rédaction de Q8.

### Q7

> [!INDICATION]
> Raisonner sur les carrés. Comparer le plus grand terme à la somme, puis majorer séparément tous les termes de cette somme.

#### Solution

Le plus grand carré des coefficients est au plus leur somme, et chacun des $n+1$ carrés est majoré par $N_\infty(P)^2$. En prenant les racines carrées,

$$
\boxed{N_\infty(P)\le N_2(P)}
$$

et

$$
\boxed{N_2(P)\le \sqrt{n+1}\,N_\infty(P).}
$$

Les constantes sont optimales. Pour $P(x)=1$, un seul coefficient est non nul et le rapport des normes vaut $1$. Les $n+1$ coefficients du polynôme $P(x)=\sum_{p=0}^n x^p$ valent tous $1$. Le rapport $N_2(P)/N_\infty(P)$ vaut alors $\sqrt{n+1}$. Le facteur obtenu dans la seconde inégalité dépend donc du degré autorisé.

### Q8

> [!INDICATION]
> **a)** Observer le signe des moments non nuls calculés en Q1. Pour une norme $N_\infty$ fixée, chercher à faire contribuer chaque coefficient pair autant que possible.

> [!INDICATION]
> **b)** Voir $L(P)$ comme un produit scalaire de vecteurs de coefficients. Utiliser le cas d’égalité de Cauchy–Schwarz, puis normaliser le vecteur retenu.

#### Solution

On reprend $m=\lfloor n/2\rfloor$.

**a)** La formule de Q1 donne

$$
|L(P)|\le 2N_\infty(P)\sum_{j=0}^m\frac1{2j+1}.
$$

Les moments pairs sont tous positifs. Mettre tous les coefficients pairs à $1$ réalise à la fois l’égalité dans l’inégalité triangulaire et la plus grande contribution permise par la norme. On peut choisir les coefficients impairs nuls puisque leurs moments sont nuls. Le polynôme suivant est de norme $N_\infty$ égale à $1$ et réalise l’égalité.

$$
\boxed{Q_\infty(x)=\sum_{j=0}^m x^{2j}.}
$$

D’après Q6b,

$$
\boxed{N_\infty(L)=2\sum_{j=0}^m\frac1{2j+1}.}
$$

**b)** Posons

$$
S_m=\sum_{j=0}^m\frac1{(2j+1)^2}.
$$

Par Cauchy–Schwarz appliquée aux coefficients pairs,

$$
|L(P)|\le 2\sqrt{S_m}\left(\sum_{j=0}^m a_{2j}^2\right)^{1/2}.
$$

La racine de la somme des seuls carrés pairs est majorée par $N_2(P)$. Pour réaliser simultanément les deux égalités, on prend les coefficients impairs nuls et les coefficients pairs proportionnels aux nombres $1/(2j+1)$. Le facteur $1/\sqrt{S_m}$ rend la norme égale à $1$. Le polynôme

$$
\boxed{Q_2(x)=\frac1{\sqrt{S_m}}\sum_{j=0}^m\frac{x^{2j}}{2j+1}}
$$

a pour norme $N_2$ la valeur $1$ et pour image $2\sqrt{S_m}$. Ainsi,

$$
\boxed{N_2(L)=2\sqrt{S_m}.}
$$

> [!PIEGE]
> Donner la même valeur à tous les coefficients pairs est adapté à la contrainte $N_\infty$. Avec la contrainte $N_2$, ces coefficients partagent une même somme de carrés. Le cas d’égalité impose de tenir compte des moments, qui varient avec le degré.

## Troisième partie

**Rappels de cours.** Une forme linéaire sur un espace normé est continue si et seulement si sa valeur absolue est majorée par une constante fois la norme, avec une constante valable sur tout l’espace. La série harmonique diverge, tandis qu’une série de Riemann d’exposant strictement supérieur à $1$ converge.

### Q9

> [!INDICATION]
> **a)** Reprendre le choix des coefficients de Q8a en augmentant le degré. Comparer la somme des moments à une somme partielle classique.

> [!INDICATION]
> **b)** Pour obtenir un argument direct de discontinuité en $0$, chercher comment renormaliser les polynômes de a) pour que leurs images restent constantes.

#### Solution

**a)** Dans $F$, l’espace des polynômes de degré quelconque, posons pour $k\in\mathbb N$

$$
\boxed{P_k(x)=\sum_{j=0}^k x^{2j}.}
$$

On a $N_\infty(P_k)=1$ et, en intégrant chaque monôme,

$$
L(P_k)\ge \sum_{j=0}^k \frac1{j+1}.
$$

Cette inégalité résulte de $L(P_k)=2\sum_{j=0}^k 1/(2j+1)$. On compare terme à terme en utilisant $2j+1\le 2(j+1)$. La série harmonique diverge, donc $L(P_k)$ tend vers $+\infty$.

**b)** Les polynômes $P_k/L(P_k)$ tendent vers $0$ pour $N_\infty$, tandis que leurs images valent constamment $1$. **La forme $L$ est discontinue pour $N_\infty$.**

> [!METHODE]
> Lorsque les images de vecteurs unitaires deviennent arbitrairement grandes, diviser chaque vecteur par son image donne une suite qui tend vers $0$ tout en gardant une image égale à $1$. Cette stratégie établit directement la discontinuité en $0$.

### Q10

> [!INDICATION]
> **a)** Appliquer l’inégalité de Q8b au degré de chaque polynôme. Vérifier que la constante est majorée indépendamment du degré. Puis tester la borne avec les polynômes qui réalisaient l’égalité en degré fixé.

> [!INDICATION]
> **b)** Fixer un polynôme de la sphère unité, puis comparer la borne au degré de ce polynôme et la borne obtenue après passage à la limite.

#### Solution

**a)** La série à termes positifs

$$
S=\sum_{j=0}^{\infty}\frac1{(2j+1)^2}
$$

converge par comparaison avec la série de Riemann d’exposant $2$. Pour tout polynôme non nul $P$ de degré $d$, Q8b appliquée avec $n=d$ donne

$$
|L(P)|\le 2\sqrt{S_{\lfloor d/2\rfloor}}\,N_2(P).
$$

On en déduit $|L(P)|\le 2\sqrt{S}\,N_2(P)$ pour tout $P\in F$, y compris le polynôme nul. Les valeurs de $|L|$ sur la boule unité sont donc bornées et leur supremum existe. Cette majoration donne aussi la continuité de $L$ pour $N_2$.

Pour vérifier que cette borne est optimale, appliquons Q8b avec $n=2k$. Le polynôme qui atteint la norme à ce degré est

$$
R_k(x)=\frac1{\sqrt{S_k}}\sum_{j=0}^k\frac{x^{2j}}{2j+1}.
$$

Il a pour norme $N_2$ la valeur $1$ et pour image $2\sqrt{S_k}$. Ainsi $|\!|\!|L|\!|\!|$ est au moins égal à chacun de ces nombres. Leur limite est la borne supérieure obtenue par Cauchy–Schwarz, d’où

$$
\boxed{|\!|\!|L|\!|\!|=2\sqrt{S}.}
$$

**b)** Tout polynôme $Q$ de norme $N_2$ égale à $1$ a un degré fini $d$. La somme partielle $S_{\lfloor d/2\rfloor}$ est strictement inférieure à $S$, car la série comporte encore des termes strictement positifs. La majoration de a) donne

$$
|L(Q)|<|\!|\!|L|\!|\!|.
$$

**Aucun polynôme de la sphère unité n’atteint le supremum.**

> [!PIEGE]
> Les polynômes $R_k$ sont des maximiseurs en degré borné et leurs images tendent vers le supremum sur $F$. Chaque polynôme pris individuellement a cependant un degré fini, donc l’estimation stricte s’applique à chacun d’eux. Le théorème de compacité utilisé en Q6 suppose une dimension finie.

## Bilan

- Pour étudier une quadrature, commencer par l’exactitude sur les monômes. Sur un intervalle symétrique, vérifier si les monômes impairs s’annulent aussi dans la somme. Pour majorer l’erreur, soustraire un polynôme intégré exactement et estimer ses restes aux nœuds et sous l’intégrale.
- Pour calculer la norme d’une forme linéaire, mettre en regard une borne et un vecteur qui l’atteint. Une contrainte sur le maximum des coefficients invite à étudier chaque coefficient séparément. Une contrainte sur la somme de leurs carrés invite à chercher le cas d’égalité de Cauchy–Schwarz.
- Quand le degré varie, vérifier si chaque borne reste uniforme en degré. Ici, les moments pairs ont une somme divergente et une somme de carrés convergente. Cette différence explique les deux comportements de continuité. La queue strictement positive de la somme de carrés explique la non-atteinte du supremum.

Pour refaire le sujet, reprendre Q4 en justifiant chaque terme de l’erreur, puis Q8b et Q10 dans la foulée. Cette succession fait travailler les deux usages de Cauchy–Schwarz, d’abord avec un cas d’égalité, puis avec un passage au supremum.
