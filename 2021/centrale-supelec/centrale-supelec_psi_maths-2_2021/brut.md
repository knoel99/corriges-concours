# Centrale-Supélec PSI — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f53e71f095ee2203e892a0c8b0d4d6ee65472c4d#diff-2d202d38c2cf3e2e9f9346db1da28882ef04e45a9a2fb1abd32f2c09e5a88b48) |

## Présentation du sujet

L'épreuve « Autour des fonctions hypergéométriques » comporte 40 questions en quatre heures, calculatrice autorisée. Les parties I et II étudient respectivement les récurrences hypergéométriques et la fonction $\Gamma$. La partie III construit deux familles de fonctions à partir de leurs coefficients de série entière. Les parties IV et V en donnent deux applications : les polynômes de Laguerre et la loi du nombre de boules blanches dans un tirage sans remise. On note $D=\mathbb R\setminus\{0,-1,-2,\ldots\}$.

## Partie I — Suites et séries hypergéométriques

### Q1
#### Solution

Si la raison $r$ est non nulle, la relation $ru_n=u_{n+1}$ donne les polynômes associés **$P=r$ et $Q=1$**. Si $r=0$, tous les termes d'indice au moins $1$ sont nuls : la relation $nu_n=u_{n+1}$ est alors vraie pour tout $n\geq 0$. On prend **$P=X$ et $Q=1$**.

### Q2
#### Solution

Pour $n\geq p$, l'écriture factorielle donne
$$(n+1)\binom np=(n+1-p)\binom{n+1}{p}.$$
Pour $n<p-1$, les deux coefficients binomiaux sont nuls. Au rang $n=p-1$ s'il existe, le membre de gauche et le facteur $n+1-p$ sont nuls. Ainsi, des polynômes associés sont **$P=X+1$ et $Q=X+1-p$**.

### Q3
#### Solution

L'ensemble cherché est le noyau de l'application linéaire $u\mapsto(P(n)u_n-Q(n)u_{n+1})_{n\geq 0}$. Aux rangs $0$ et $2$, la relation n'impose rien ; au rang $1$, elle impose $u_2=0$. Pour $n\geq 3$, elle devient $u_{n+1}=(n-1)u_n$, d'où
$$u_n=(n-2)!\,u_3\qquad(n\geq 3).$$

Les coordonnées $u_0,u_1,u_3$ sont arbitraires. Notons $e_j$ la suite valant $1$ au rang $j$ et $0$ ailleurs, et $w$ la suite nulle avant le rang $3$, de terme $(n-2)!$ ensuite. Toute solution s'écrit de façon unique $u_0e_0+u_1e_1+u_3w$. **Une base est $(e_0,e_1,w)$ ; la dimension vaut $3$.**

### Q4
#### Solution

Au rang $n_0$, la relation donne $Q(n_0)u_{n_0+1}=0$, donc $u_{n_0+1}=0$. Comme $Q(n)\neq 0$ pour tout $n\geq n_0$, un terme nul à l'un de ces rangs entraîne la nullité du suivant. Par récurrence, **$u_n=0$ pour tout $n\geq n_0+1$**.

## Partie II — Extension de la factorielle

### Q5
#### Solution

Pour $x>0$, l'intégrande est continu sur $]0,+\infty[$. En $0$, il est équivalent à $t^{x-1}$, intégrable car $x-1>-1$. En $+\infty$, il est négligeable devant $e^{-t/2}$, intégrable. **L'intégrale définissant $\Gamma(x)$ converge pour tout $x>0$.**

### Q6
#### Solution

Sur tout segment $[a,b]\subset ]0,+\infty[$, l'intégrande est continu en $x$ à $t>0$ fixé. Il est majoré par $t^{a-1}e^{-t}$ pour $0<t\leq 1$ et par $t^{b-1}e^{-t}$ pour $t\geq 1$. Ce majorant est intégrable par Q5. Le théorème de continuité des intégrales à paramètre s'applique sur chaque segment. Enfin l'intégrande est strictement positif, notamment sur $[1,2]$. **Ainsi $\Gamma$ est continue et strictement positive sur $]0,+\infty[$.**

### Q7
#### Solution

Pour $x>0$, le produit $t^xe^{-t}$ tend vers zéro aux deux bornes. On intègre par parties sur un segment, puis on passe aux limites puisque les intégrales définissant $\Gamma(x+1)$ et $\Gamma(x)$ convergent d'après Q5. On obtient
$$\begin{aligned}
\Gamma(x+1)&=\left[-t^xe^{-t}\right]_0^{+\infty}+x\int_0^{+\infty}t^{x-1}e^{-t}\,\mathrm dt\\
&=x\Gamma(x).
\end{aligned}$$

### Q8
#### Solution

L'intégrale de $e^{-t}$ sur $[0,+\infty[$ vaut $1$, donc $\Gamma(1)=1$. La relation de Q7 donne par récurrence
$$\boxed{\Gamma(n)=(n-1)!\qquad(n\geq 1).}$$

## Partie III — Fonctions hypergéométriques

### III.A — Symbole de Pochhammer

### Q9
#### Solution

Si $a=-m$ avec $m\in\mathbb N$, le facteur $a+m=0$ apparaît dans le produit $[a]_n$ dès que $n-1\geq m$. Ainsi **$[-m]_n=0$ exactement pour $n\geq m+1$**.

### Q10
#### Solution

En isolant le premier facteur, on obtient
$$\begin{aligned}
[a]_{n+1}&=a\prod_{j=1}^{n}(a+j)\\
&=a[a+1]_n.
\end{aligned}$$
Pour $n=0$, le produit suivant $a$ est vide et vaut $1$.

### Q11
#### Solution

Si $a\in\mathbb N^*$, le produit des entiers de $a$ à $a+n-1$ donne
$$\boxed{[a]_n=\frac{(a+n-1)!}{(a-1)!}.}$$

Si $a\in D$, tous les $a+k$, pour $k\in\mathbb N$, appartiennent à $D$. L'itération de (II.1) donne $\Gamma(a+n)=[a]_n\Gamma(a)$. En choisissant $m$ tel que $a+m>0$, on voit que $\Gamma(a)\neq 0$, puisque $\Gamma(a+m)>0$. Ainsi
$$\boxed{[a]_n=\frac{\Gamma(a+n)}{\Gamma(a)}.}$$
Les deux formules valent aussi pour $n=0$.

### III.B — Fonction hypergéométrique de Gauss

### Q12
#### Solution

Aucun facteur $c+j$ avec $j\in\mathbb N$ ne peut s'annuler lorsque $c\in D$. Comme de plus $[c]_0=1$, **le dénominateur $[c]_n$ est non nul pour tout $n$**, d'où l'existence du quotient.

### Q13
#### Solution

Notons $h_n=[a]_n[b]_n/([c]_n n!)$. La relation $[a]_{n+1}=(n+a)[a]_n$, et les relations analogues pour $b$ et $c$, donnent
$$(n+a)(n+b)h_n=(n+1)(n+c)h_{n+1}.$$
La série est donc hypergéométrique, avec **$P=(X+a)(X+b)$ et $Q=(X+1)(X+c)$**.

### Q14
#### Solution

La relation de Q13 est linéaire et homogène sur les coefficients. Comme $(n+1)(n+c)\neq 0$ pour tout $n\geq 0$, le coefficient initial détermine tous les autres. La série définissant $F_{a,b,c}$ a pour coefficient initial $1$ : toute série solution est donc son produit par un unique réel. **L'espace est de dimension $1$, de base la série définissant $F_{a,b,c}$.**

### Q15
#### Solution

Si $a\notin D$ ou $b\notin D$, les coefficients sont nuls à partir d'un certain rang par Q9 : **le rayon est $+\infty$**. Sinon ils sont tous non nuls et
$$\left|\frac{h_{n+1}}{h_n}\right|=\left|\frac{(n+a)(n+b)}{(n+1)(n+c)}\right|\longrightarrow 1.$$
Pour $x\neq 0$, le rapport en valeur absolue des termes successifs $h_nx^n$ tend donc vers $|x|$. Par le critère de d'Alembert, la série converge absolument pour $0<|x|<1$ et diverge pour $|x|>1$. Comme elle converge aussi en $0$, **son rayon vaut $1$**.

### Q16
#### Solution

La série se dérive terme à terme sur $]-1,1[$, intérieur au disque de convergence. Par Q10, le coefficient de $x^k$ dans sa dérivée est
$$(k+1)h_{k+1}=\frac{ab}{c}\frac{[a+1]_k[b+1]_k}{[c+1]_k k!}.$$
Comme $c+1\in D$, la fonction est de classe $\mathcal C^1$ sur cet intervalle et
$$\boxed{F'_{a,b,c}(x)=\frac{ab}{c}F_{a+1,b+1,c+1}(x).}$$

### Q17
#### Solution

La somme d'une série entière est de classe $\mathcal C^\infty$ à l'intérieur de son intervalle de convergence. En itérant Q16, chaque dérivation augmente les trois paramètres de $1$. Le produit des facteurs successifs donne
$$\boxed{F_{a,b,c}^{(n)}(x)=\frac{[a]_n[b]_n}{[c]_n}F_{a+n,b+n,c+n}(x)\qquad(|x|<1).}$$

### Q18
#### Solution

On a $[1]_n=n!$, et la simplification des facteurs communs à $[1/2]_n$ et $[3/2]_n$ donne un quotient égal à $1/(2n+1)$. La série cherchée est donc $\sum_{n\geq 0}(-1)^nx^{2n}/(2n+1)$.

Pour $|x|\leq 1$, intégrons de $0$ à $x$ la somme géométrique finie en $-t^2$. L'erreur entre $\arctan x$ et $\sum_{n=0}^m(-1)^n x^{2n+1}/(2n+1)$ est majorée en valeur absolue par $|x|^{2m+3}/(2m+3)$, donc tend vers $0$. Ainsi
$$\boxed{F_{1/2,1,3/2}(-x^2)=\frac{\arctan x}{x}\qquad(0<|x|\leq 1).}$$
La valeur en $0$ est **$1$**, et celle en $\pm1$ est $\pi/4$. Pour $|x|>1$, le terme général ne tend pas vers $0$ : le domaine défini par la série est **$[-1,1]$**.

### Q19
#### Solution

Les coefficients de $F_{1,1,2}$ sont $1/(n+1)$ car $[2]_n=(n+1)!$. Le développement de $\ln(1+x)$ sur $]-1,1[$ donne, après division par $x\neq 0$,
$$\frac{\ln(1+x)}x=\sum_{n=0}^{\infty}\frac{(-x)^n}{n+1}.$$
La série vaut aussi $1$ en $0$. **La fonction demandée est $x\mapsto F_{1,1,2}(-x)$.**

### Q20
#### Solution

Le paramètre $-N$ termine la série au plus tard au degré $N$. Pour $0\leq k\leq N$, on a $[-N]_k/k!=(-1)^k\binom Nk$. Ainsi $F_{a,-N,c}(1)$ existe et vaut le membre de gauche de l'identité demandée.

Les arguments $c,c-a,c+N,c-a+N$ appartiennent à $D$, et $\Gamma$ ne s'y annule pas par Q11. D'après la formule de Gauss admise,
$$\begin{aligned}
F_{a,-N,c}(1)&=\frac{\Gamma(c)\Gamma(c-a+N)}{\Gamma(c-a)\Gamma(c+N)}\\
&=\frac{[c-a]_N}{[c]_N}.
\end{aligned}$$
On a donc
$$\boxed{\sum_{k=0}^N(-1)^k\binom Nk\frac{[a]_k}{[c]_k}=\frac{[c-a]_N}{[c]_N}.}$$

### Q21
#### Solution

Posons $a=-u$ et $c=v-N+1$. Les entiers $c$ et $c-a$ sont strictement positifs. Multiplions l'identité de Q20 par $\binom vN$. Pour $k\leq N$, l'écriture factorielle donne
$$\binom vN(-1)^k\binom Nk\frac{[-u]_k}{[v-N+1]_k}=\binom uk\binom v{N-k}.$$
En effet $(-1)^k[-u]_k=u!/(u-k)!$ et $[v-N+1]_k=(v-N+k)!/(v-N)!$. De même, le membre de droite multiplié par $\binom vN$ vaut $(u+v)!/(N!(u+v-N)!)$. D'où
$$\boxed{\binom{u+v}{N}=\sum_{k=0}^{N}\binom uk\binom v{N-k}.}$$

### Q22
#### Solution

Dans la réunion de deux ensembles disjoints de tailles $u$ et $v$, il y a $\binom{u+v}{N}$ parties de taille $N$. Celles qui contiennent exactement $k$ éléments du premier ensemble sont au nombre de $\binom uk\binom v{N-k}$. Ces classes forment une **partition des parties de taille $N$**, ce qui donne Vandermonde, y compris lorsque certains choix sont impossibles.

### III.C — Fonction hypergéométrique confluente

### Q23
#### Solution

Écrivons $y(x)=\sum_{k\geq 0}d_kx^k$ au voisinage de $0$. En dérivant terme à terme, puis en identifiant le coefficient de $x^k$ dans (III.1), on trouve pour tout $k\geq 0$
$$(k+1)(k+c)d_{k+1}=(k+a)d_k.$$
Le facteur de $d_{k+1}$ ne s'annule pas. Par récurrence,
$$d_k=d_0\frac{[a]_k}{[c]_k k!}.$$
Si la série ne se termine pas et $d_0\neq 0$, le quotient $|d_{k+1}/d_k|$ tend vers $0$ ; dans tous les cas le rayon est infini. Réciproquement, par dérivation terme à terme, la récurrence assure que la somme satisfait (III.1) sur $\mathbb R$.

Toute solution sur $\mathbb R$ développable en série entière en $0$ coïncide avec cette somme au voisinage de $0$. Sur chacun des intervalles $]-\infty,0[$ et $]0,+\infty[$, on peut diviser (III.1) par $x$ et appliquer l'unicité du problème de Cauchy pour une équation linéaire à coefficients continus. La coïncidence s'étend ainsi à $\mathbb R$. Les solutions développables en série entière en $0$ forment **la droite $\mathbb R M_{a,c}$**, où
$$\boxed{M_{a,c}(x)=\sum_{k=0}^{\infty}\frac{[a]_k}{[c]_k}\frac{x^k}{k!}.}$$

## Partie IV — Les polynômes de Laguerre

### Q24
#### Solution

Pour tout polynôme $H$, on a $(e^{-x}H)'=e^{-x}(H'-H)$. En appliquant cette règle $n$ fois à $H(x)=x^n$ puis en divisant le polynôme obtenu par $n!$, on trouve
$$\begin{aligned}
L_0(x)&=1,\\
L_1(x)&=1-x,\\
L_2(x)&=1-2x+\tfrac12 x^2,\\
L_3(x)&=1-3x+\tfrac32 x^2-\tfrac16 x^3.
\end{aligned}$$

### Q25
#### Solution

Dans la formule de Leibniz, affectons $k$ dérivations à $e^{-x}$ et $n-k$ à $x^n$. Il vient
$$\Phi_n^{(n)}(x)=e^{-x}\sum_{k=0}^n\binom nk(-1)^k\frac{n!}{k!}x^k.$$
En multipliant par $e^x/n!$, on obtient
$$\boxed{c_{n,k}=\frac{(-1)^k}{k!}\binom nk.}$$
Le coefficient dominant $(-1)^n/n!$ étant non nul, **$L_n$ est de degré $n$**.

### Q26
#### Solution

La définition de $L_n$ donne directement
$$\boxed{\Phi_n^{(n)}(x)=n!e^{-x}L_n(x).}$$
En dérivant les deux membres, on obtient
$$\boxed{\Phi_n^{(n+1)}(x)=n!e^{-x}\bigl(L_n'(x)-L_n(x)\bigr).}$$

### Q27
#### Solution

L'identité $\Phi_{n+1}=x\Phi_n$ justifie l'égalité à dériver. La formule de Leibniz, puisque les dérivées de $x$ d'ordre au moins deux sont nulles, donne
$$\Phi_{n+1}^{(n+1)}=x\Phi_n^{(n+1)}+(n+1)\Phi_n^{(n)}.$$
En multipliant par $e^x/(n+1)!$ et en utilisant Q26, on trouve
$$\boxed{L_{n+1}(x)=\left(1-\frac{x}{n+1}\right)L_n(x)+\frac{x}{n+1}L_n'(x).}$$

### Q28
#### Solution

Une première dérivation donne $\Phi_{n+1}'=(n+1)\Phi_n-\Phi_{n+1}$. En dérivant cette égalité $n+1$ fois,
$$\Phi_{n+1}^{(n+2)}=(n+1)\Phi_n^{(n+1)}-\Phi_{n+1}^{(n+1)}.$$
Par Q26 et après division par $(n+1)!e^{-x}$, cela donne $L_{n+1}'-L_{n+1}=L_n'-L_n-L_{n+1}$. Ainsi
$$\boxed{L_{n+1}'=L_n'-L_n.}$$

### Q29
#### Solution

La dérivation de Q27, après multiplication par $n+1$, donne
$$(n+1)L_{n+1}'=(n+2-x)L_n'-L_n+xL_n''.$$
En remplaçant $L_{n+1}'$ par $L_n'-L_n$ d'après Q28 et en regroupant, on obtient, sur $\mathbb R$,
$$\boxed{xL_n''(x)+(1-x)L_n'(x)+nL_n(x)=0.}$$

### Q30
#### Solution

L'équation de Q29 est (III.1) pour $c=1$ et $a=-n$. Le polynôme $L_n$ est développable en série entière en $0$ et $L_n(0)=c_{n,0}=1$ par Q25. L'unicité dans la classe étudiée en Q23 donne
$$\boxed{L_n=M_{-n,1}.}$$

## Partie V — Loi hypergéométrique

### V.A — Premiers résultats

### Q31
#### Solution

Posons $B=pA$ et $C=qA=A-B$. Ce sont des entiers naturels. Les masses sont positives ou nulles et $\binom An>0$ puisque $n\leq A$. L'identité de Vandermonde donne
$$\sum_{k=0}^n\binom Bk\binom C{n-k}=\binom An.$$
**La somme des masses vaut donc $1$.**

### Q32
#### Solution

Si $n=0$ ou $B=0$, $X$ est nulle presque sûrement et $\mathbb E(X)=np=0$. Sinon, l'identité $k\binom Bk=B\binom{B-1}{k-1}$ et Vandermonde donnent
$$\begin{aligned}
\binom An\mathbb E(X)&=B\sum_{j=0}^{n-1}\binom{B-1}{j}\binom C{n-1-j}\\
&=B\binom{A-1}{n-1}.
\end{aligned}$$
Le quotient des deux coefficients binomiaux est $n/A$. Ainsi
$$\boxed{\mathbb E(X)=np.}$$

### Q33
#### Solution

Écrivons $u_k=\mathbb P(X=k)$, $s=\max(0,n-C)$ et $m=\min(n,B)$. Les masses sont non nulles exactement pour $s\leq k\leq m$. Par quotient des factorielles pour $s\leq k<m$, on obtient la relation
$$(k-B)(k-n)u_k=(k+1)(k+C-n+1)u_{k+1}.$$
Elle vaut aussi au bord supérieur $k=m$, car le facteur de $u_m$ s'annule, et au bord inférieur $k=s-1$ si $s>0$, car le facteur de $u_s$ s'annule. Ailleurs hors du support les deux masses sont nulles. **La suite est hypergéométrique**, de polynômes associés $(X-B)(X-n)$ et $(X+1)(X+C-n+1)$.

Posons $v_j=u_{s+j}$. Les deux entiers $s$ et $s+C-n$ sont, à l'ordre près, $0$ et $|C-n|$. Ainsi
$$(j+1)(j+1+|C-n|)v_{j+1}=(j+s-B)(j+s-n)v_j.$$
Par Q14, avec $u_s=\binom Bs\binom C{n-s}/\binom An$, la fonction génératrice est le polynôme
$$\boxed{G_X(z)=u_s z^s F_{s-B,s-n,1+|C-n|}(z).}$$
En particulier, si $C\geq n$, on a $s=0$ et $G_X(z)=u_0F_{-B,-n,C-n+1}(z)$.

### V.B — Modélisation

### Q34
#### Solution

Si $n\geq 1$, avant chaque tirage, quelle que soit l'issue des précédents, l'urne contient toujours $pA$ boules blanches parmi $A$ boules. Le tirage est équiprobable, donc la probabilité conditionnelle de tirer une blanche est toujours $p$. Les indicatrices sont ainsi indépendantes et de loi de Bernoulli de paramètre $p$. Leur somme $Z$ suit **la loi binomiale $\mathcal B(n,p)$**, avec
$$\boxed{\mathbb E(Z)=np}$$
et
$$\boxed{\operatorname{Var}(Z)=npq.}$$
Pour $n=0$, la somme est vide. Sa loi est encore $\mathcal B(0,p)$, concentrée en zéro.

### Q35
#### Solution

Les $\binom An$ sous-ensembles de $n$ boules sont équiprobables. Obtenir $k$ boules blanches exige de choisir $k$ boules parmi les $B$ blanches et $n-k$ boules parmi les $C$ noires. Comme $0\leq Y\leq n$ et que
$$\mathbb P(Y=k)=\frac{\binom Bk\binom C{n-k}}{\binom An},$$
on a **$Y\sim\mathcal H(n,p,A)$**.

### V.C — Calcul de la variance

### Q36
#### Solution

Chaque boule blanche tirée compte pour une unité, donc $Y=\sum_{i=1}^B Y_i$. Si $A>0$, la probabilité de présence d'une boule donnée est $n/A$ par symétrie : les $A$ indicatrices de présence ont même espérance et leur somme vaut $n$. Par linéarité,
$$\boxed{\mathbb E(Y)=np.}$$
C'est aussi l'espérance de $Z$.
Si $A=0$, on a $n=0$ et les deux tirages sont vides, avec le même résultat.

### Q37
#### Solution

L'existence de deux indices distincts implique $A\geq 2$. Le produit $Y_iY_j$ est l'indicatrice de la présence simultanée des deux boules. Pour $n\geq 2$, il reste à choisir $n-2$ boules parmi $A-2$. Le paramètre est donc
$$\frac{\binom{A-2}{n-2}}{\binom An}=\frac{n(n-1)}{A(A-1)}.$$
Pour $n=0$ ou $1$, le produit est nul et la dernière expression vaut encore $0$. Ainsi **$Y_iY_j$ suit la loi de Bernoulli de paramètre $n(n-1)/(A(A-1))$.**

### Q38
#### Solution

Supposons $A\geq 2$ et posons $h=n/A$. Pour deux indices distincts, Q37 donne
$$\begin{aligned}
\operatorname{Cov}(Y_i,Y_j)&=\frac{n(n-1)}{A(A-1)}-h^2\\
&=-\frac{h(1-h)}{A-1}.
\end{aligned}$$
Chaque variance individuelle vaut $h(1-h)$. En sommant les variances et deux fois les covariances sur les paires, on obtient
$$\begin{aligned}
\operatorname{Var}(Y)&=Bh(1-h)-B(B-1)\frac{h(1-h)}{A-1}\\
&=Bh(1-h)\frac{A-B}{A-1}.
\end{aligned}$$
Par conséquent,
$$\boxed{\operatorname{Var}(Y)=npq\,\frac{A-n}{A-1}\qquad(A\geq 2).}$$

Pour $n\geq 1$, le facteur correctif est au plus $1$ ; pour $n=0$, les deux variances sont nulles. Si $A=0$ ou $1$, les comptages sont déterministes et les deux variances sont également nulles. **La variance de $Y$ est inférieure ou égale à celle de $Z$, strictement si et seulement si $n\geq 2$ et $0<p<1$.**

### V.D — Résultats asymptotiques

### Q39
#### Solution

Prenons $A>0$ parmi les entiers admissibles, c'est-à-dire tels que $A\geq n$ et $pA\in\mathbb N$. L'écriture des coefficients binomiaux en produits décroissants, suivie d'une division par $A^n$ au numérateur et au dénominateur, donne
$$\mathbb P(X=k)=\binom nk
\frac{\displaystyle\prod_{j=0}^{k-1}(p-j/A)\prod_{j=0}^{n-k-1}(q-j/A)}
{\displaystyle\prod_{j=0}^{n-1}(1-j/A)}.$$
Les produits ont des longueurs fixes, un produit vide valant $1$. Le passage à la limite facteur par facteur donne
$$\boxed{\lim_{A\to+\infty}\mathbb P(X=k)=\binom nk p^k(1-p)^{n-k}.}$$
À $p$ fixé, une suite de tailles admissibles tendant vers l'infini existe pour $p$ rationnel ; pour $p$ irrationnel, il n'existe aucun $A>0$ admissible.

### Q40
#### Solution

D'après Q39, pour chaque $k\in\{0,\ldots,n\}$, **la probabilité d'obtenir $k$ boules blanches sans remise tend vers celle du même résultat avec remise**. Pour un échantillon de taille fixe, l'effet du retrait des boules s'atténue quand la population augmente. Les espérances sont déjà égales à $np$ pour tout $A$. Comme $(A-n)/(A-1)\to 1$, la variance sans remise tend vers **$npq$**, variance avec remise.

## Bilan

La récurrence des coefficients détermine la série normalisée lorsque le facteur de son terme suivant ne s'annule pas. Un paramètre supérieur entier négatif ou nul termine la série : ce mécanisme donne notamment $L_n=M_{-n,1}$ et une écriture de la fonction génératrice hypergéométrique comme polynôme. En probabilités, Vandermonde normalise la loi ; les covariances entre indicatrices rendent compte de la réduction de variance due au tirage sans remise.
