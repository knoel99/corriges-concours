# X-ENS MP — Maths B 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra Ultra standard

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Les trois premières parties étudient indépendamment l’interpolation d’Hermite (Q1 à Q6), les polynômes orthogonaux associés à une formule de quadrature (Q7 à Q13) et les polynômes définis par une fonction génératrice (Q14 à Q17). La quatrième (Q18 à Q21) réunit ces résultats pour établir la positivité de matrices construites à partir de points d’une sphère.

## Première partie

### Q1
#### Solution

**1a.** Soient $c_1<\cdots<c_m$ les points d’annulation retenus pour $h$. Les ordres $k_i$ ont pour somme $N+1$. Considérons un nœud $c_i$ tel que $k_i\ge 2$. En ce point, les dérivées de $h'$ d’ordres $0$ à $k_i-2$ s’annulent. De plus, le théorème de Rolle donne un zéro de $h'$ dans chaque intervalle ouvert $]c_i,c_{i+1}[$. Ces nouveaux points sont distincts entre eux et des $c_i$. L’ordre total ainsi obtenu est

$$\sum_{i=1}^m(k_i-1)+(m-1)=N.$$

**Ainsi $h'$ s’annule à l’ordre $N$ au sens de l’énoncé.**

**1b.** On applique 1a successivement à $h$ puis à ses dérivées jusqu’à $h^{(N-1)}$. On obtient pour $h^{(N)}$ une annulation d’ordre un. Il existe donc $c\in[a,b]$ tel que

$$\boxed{h^{(N)}(c)=0}$$

### Q2
#### Solution

**2a.** Notons $d=\deg P$ et $\widehat P$ le polynôme unitaire associé à $P$. Par la formule de Taylor pour les polynômes, $k_i$ est la multiplicité de $t_i$ dans $P$. La même formule montre que $(X-t_i)^{k_i}$ divise $Q$. Ces facteurs sont deux à deux premiers entre eux. Leur produit

$$\widehat P=\prod_{i=1}^m(X-t_i)^{k_i}$$

divise donc $Q$. Il est de degré $d$ puisque $P$ est scindé. Comme $\deg Q<d$, **$Q$ est nul**.

**2b.** Notons $E$ l’ensemble des couples d’indices $(i,k)$ des conditions d’interpolation. On a donc $1\le i\le m$ et $0\le k<k_i$. Considérons l’application linéaire de $\mathbb R_{d-1}[X]$ dans $\mathbb R^E$ donnée par

$$L(R)=\bigl(R^{(k)}(t_i)\bigr)_{(i,k)\in E}.$$

Elle est injective par 2a. L’espace de départ et l’espace d’arrivée ont même dimension $d$, puisque les multiplicités ont pour somme $d$. Ainsi $L$ est bijective. **Il existe un unique $H(f,P)$** dont l’image est la famille des $f^{(k)}(t_i)$ prescrits.

Si $P$ est constant non nul, l’espace de départ est réduit à zéro et la famille des conditions est vide. On a alors $H(f,P)=0$ et $Q(f,P)=f$.

### Q3
#### Solution

**3a.** Posons $g=f-H(f,P)$. Les termes du polynôme de Taylor de $g$ en $t_i$ à l’ordre $k_i-1$ sont nuls. La formule de Taylor avec reste intégral donne

$$g(x)=\int_{t_i}^x\frac{(x-u)^{k_i-1}}{(k_i-1)!}\,g^{(k_i)}(u)\,du.$$

Pour $x\ne t_i$, posons $u=t_iv+x(1-v)$. Les bornes en $v$ sont alors $1$ et $0$, dans cet ordre. On obtient, avec égalité aussi en $x=t_i$,

$$\boxed{g(x)=(x-t_i)^{k_i}\int_0^1\frac{v^{k_i-1}}{(k_i-1)!}\,g^{(k_i)}(t_iv+x(1-v))\,dv.}$$

**3b.** Notons $G_i(x)$ l’intégrale de 3a sur $[0,1]$. L’intégrande admet des dérivées de tout ordre par rapport à $x$, continues sur le compact $[a,b]\times[0,1]$. La dérivation sous l’intégrale donne donc $G_i\in C^\infty([a,b])$. Au voisinage de $t_i$, hors de ce point,

$$Q(f,P)(x)=\frac{G_i(x)}{\displaystyle\prod_{\ell\ne i}(x-t_\ell)^{k_\ell}}.$$

Le dénominateur ne s’annule pas en $t_i$. Cette formule définit le prolongement lisse en chaque nœud. Il est unique par densité du complémentaire des nœuds et continuité. En particulier, sur tout le segment,

$$\boxed{f=H(f,P)+\widehat P\,Q(f,P).}$$

### Q4
#### Solution

**4a.** Dans le cas d’un nœud unique, l’interpolant est le polynôme de Taylor de $f$ d’ordre $n-1$ en $s_0$. Cette description et la preuve de Q3 restent valables aux bornes, avec les dérivées unilatérales. Comme la dérivée $n$-ième de l’interpolant est nulle, 3a et 3b donnent

$$\begin{aligned}
Q(f,(X-s_0)^n)(s_0)&=\frac{f^{(n)}(s_0)}{(n-1)!}\int_0^1 v^{n-1}\,dv\\
&=\boxed{\frac{f^{(n)}(s_0)}{n!}}.
\end{aligned}$$

**4b.** Posons $u=Q(f,P_1)$. Décomposons $f$ suivant $P_1$. En remplaçant ensuite $u$ par sa décomposition suivant $P_2$, on obtient

$$f=H(f,P_1)+P_1H(u,P_2)+P_1P_2Q(u,P_2).$$

La somme des deux premiers termes est un polynôme de degré strictement inférieur à $\deg(P_1P_2)$. Le dernier terme est le produit de $P_1P_2$ par une fonction lisse. Par la formule de Leibniz, il s’annule à chaque racine avec au moins la multiplicité requise, y compris aux racines communes. L’unicité de l’interpolant, puis celle du prolongement du quotient, donnent

$$\boxed{H(f,P_1P_2)=H(f,P_1)+P_1H(Q(f,P_1),P_2)}$$

$$\boxed{Q(f,P_1P_2)=Q(Q(f,P_1),P_2).}$$

### Q5
#### Solution

**5a.** On suppose $d\ge 1$ et on fixe $t$ distinct des nœuds. Par définition,

$$Q_t(s)=g(s)-Q(f,P)(t)\widehat P(s).$$

Chacun des deux termes s’annule à l’ordre au moins $k_i$ en $t_i$. De plus $Q_t(t)=0$ par définition du quotient. Les nœuds et $t$ appartiennent tous à $J=[\min(t,t_1),\max(t,t_m)]$. On a donc **une annulation d’ordre $d+1$ sur $J$**.

Pour un polynôme constant non nul, il n’y a ni premier ni dernier nœud. Dans ce cas $Q_t(s)=f(s)-f(t)$ s’annule en $t$, ce qui donne l’ordre un sur $[a,b]$.

**5b.** Pour $d\ge 1$, d’après 1b, il existe $\xi\in J$ tel que $Q_t^{(d)}(\xi)=0$. L’interpolant est de degré inférieur à $d$ et $P$ est unitaire, donc

$$0=f^{(d)}(\xi)-d!\,Q(f,P)(t).$$

En multipliant la valeur du quotient par $P(t)$, on conclut que

$$\boxed{f(t)-H(f,P)(t)=\frac{f^{(d)}(\xi)}{d!}\,P(t).}$$

Pour le produit vide $P=1$, la formule se lit directement avec $\xi=t$.

### Q6
#### Solution

Le remplacement de $P$ par $\widehat P$ ne change ni l’interpolant ni le quotient. Pour un facteur $X-u$, le théorème fondamental de l’analyse et la continuité donnent sur tout $[a,b]$

$$Q(f,X-u)(x)=\int_0^1 f'\bigl(u+s(x-u)\bigr)\,ds.$$

Pour tout entier $p\ge 0$, la dérivation sous l’intégrale, justifiée comme en 3b, donne

$$\bigl(Q(f,X-u)\bigr)^{(p)}(x)=\int_0^1 s^p f^{(p+1)}\bigl(u+s(x-u)\bigr)\,ds.$$

L’argument de $f^{(p+1)}$ reste dans le segment et l’intégrande est positif ou nul. Chaque passage au quotient par un facteur linéaire préserve donc la monotonie absolue. On itère par 4b sur tous les facteurs de $\widehat P$, répétés avec leurs multiplicités. Pour un produit vide, on conserve $f$. **La fonction $Q(f,P)$ est absolument monotone sur $[a,b]$.**

## Deuxième partie

On utilise la formule intégrale de $\langle P,Q\rangle$ pour tous les polynômes. Le polynôme $D$, non nul et de degré au plus $n$, a $n$ racines distinctes. Il est donc de degré $n$. On les ordonne comme dans l’énoncé, de $r_1$ à $r_n$ par ordre décroissant.

### Q7
#### Solution

**7a.** Pour chaque indice $i$, introduisons le polynôme de Lagrange et le réel

$$L_i(X)=\prod_{k\ne i}\frac{X-r_k}{r_i-r_k},$$

$$\lambda_i=\int_{-1}^1 L_i(x)f(x)\,dx.$$

Tout $P\in\mathbb R_{n-1}[X]$ coïncide avec $\sum_{i=1}^n P(r_i)L_i$ en $n$ points distincts. Les deux polynômes étant de degré au plus $n-1$, ils sont égaux. En intégrant, on trouve

$$\boxed{\int_{-1}^1 P(x)f(x)\,dx=\sum_{i=1}^n\lambda_i P(r_i).}$$

**7b.** Si $\deg P\le 2n-1$, la division euclidienne donne $P=DS+R$ avec $S,R\in\mathbb R_{n-1}[X]$. Par orthogonalité de $D$,

$$\int_{-1}^1 D(x)S(x)f(x)\,dx=0.$$

Comme $P(r_i)=R(r_i)$ à chaque nœud, la formule de 7a appliquée à $R$ établit **l’égalité (1) jusqu’au degré $2n-1$**.

**7c.** Pour $B_i=\prod_{k\ne i}(X-r_k)^2$, le degré vaut $2n-2$. Tous les termes de la somme de (1) disparaissent sauf celui d’indice $i$. Ainsi

$$\lambda_i B_i(r_i)=\int_{-1}^1 B_i(x)f(x)\,dx.$$

Le membre de droite est strictement positif car l’intégrande est continu, positif ou nul et non identiquement nul. Comme $B_i(r_i)>0$, **tous les $\lambda_i$ sont strictement positifs**.

**7d.** Posons $m=n-j$ et $f_j(X)=\prod_{k=1}^j(r_k-X)$, avec $f_0=1$. Pour $P,Q\in\mathbb R_{m-1}[X]$, le degré de $PQf_j$ est au plus $2n-j-2$. L’égalité (1) donne

$$\boxed{\langle P,Q\rangle_j=\sum_{s=j+1}^n\lambda_s f_j(r_s)P(r_s)Q(r_s).}$$

Pour $s>j$, chaque facteur $r_k-r_s$ avec $k\le j$ est strictement positif. Les $m$ poids restants sont donc strictement positifs. La forme est bilinéaire symétrique et positive. Si $\langle P,P\rangle_j=0$, le polynôme $P$ s’annule aux $m$ points restants, donc est nul par son degré. **On obtient un produit scalaire sur $\mathbb R_{m-1}[X]$.**

### Q8
#### Solution

**8a.** Pour $0\le i\le m-1$, soit $\pi_{i-1}$ la projection orthogonale sur $\mathbb R_{i-1}[X]$ pour le produit scalaire de 7d. Posons

$$\boxed{q_i=X^i-\pi_{i-1}(X^i).}$$

Ce polynôme est unitaire de degré $i$ et orthogonal à tous les polynômes de degré inférieur. En particulier $q_0=1$. Dans toute famille répondant à la question, les $i$ premiers polynômes forment une base de $\mathbb R_{i-1}[X]$ par leurs degrés. Le terme d’indice $i$ est donc imposé par l’unicité de la projection.

**8b.** Notons $\widehat D$ l’associé unitaire de $D$. Le polynôme $q_m=\prod_{s=j+1}^n(X-r_s)$ vérifie

$$f_jq_m=(-1)^j\widehat D.$$

Pour $R\in\mathbb R_{m-1}[X]$, on en déduit $\langle R,q_m\rangle_j=0$ par orthogonalité de $D$. La différence de deux solutions unitaires serait de degré au plus $m-1$ et orthogonale à tout cet espace. Elle est nulle par 7d. **Le polynôme $q_m$ est donc l’unique solution.**

### Q9
#### Solution

**9a.** Pour $2\le i\le m$, le polynôme $q_i-Xq_{i-1}$ est de degré au plus $i-1$ par annulation des termes dominants. Si $0\le k\le i-3$, la formule intégrale donne

$$\langle Xq_{i-1},q_k\rangle_j=\langle q_{i-1},Xq_k\rangle_j.$$

Cette quantité est nulle car $\deg(Xq_k)\le i-2$. Le terme $q_i$ est également orthogonal à $q_k$. La décomposition dans la base orthogonale de $\mathbb R_{i-1}[X]$ se réduit donc à

$$\boxed{q_i-Xq_{i-1}=a_iq_{i-1}+b_iq_{i-2}.}$$

**9b.** En prenant le produit avec $q_{i-2}$, les termes en $q_i$ et $q_{i-1}$ disparaissent. Il vient

$$\boxed{b_i\langle q_{i-2},q_{i-2}\rangle_j=-\langle Xq_{i-1},q_{i-2}\rangle_j.}$$

**9c.** Le polynôme $Xq_{i-2}-q_{i-1}$ est de degré au plus $i-2$. Par orthogonalité,

$$\begin{aligned}
\langle Xq_{i-1},q_{i-2}\rangle_j&=\langle q_{i-1},Xq_{i-2}\rangle_j\\
&=\langle q_{i-1},q_{i-1}\rangle_j.
\end{aligned}$$

Avec $\|R\|_j^2=\langle R,R\rangle_j$ sur $\mathbb R_{m-1}[X]$, on obtient

$$b_i=-\frac{\|q_{i-1}\|_j^2}{\|q_{i-2}\|_j^2}.$$

Ces deux carrés de normes sont strictement positifs par 7d, donc **$b_i<0$**.

### Q10
#### Solution

**10a.** Le polynôme $q_0=1$ n’a **aucune racine**. Le polynôme $q_1$, unitaire de degré un à coefficients réels, a **une racine réelle simple**.

**10b.** Raisonnons par récurrence à partir de 10a. Pour $2\le i\le m$, soient $y_1<\cdots<y_{i-1}$ les racines de $q_{i-1}$. Supposons que $q_{i-2}$ ait une racine simple dans chaque intervalle entre deux $y_k$ consécutifs. Ces racines épuisent son degré, y compris pour $i=2$ où la liste est vide.

À droite de $y_k$, on compte $i-1-k$ racines de $q_{i-2}$. Ce polynôme étant unitaire, le signe de $q_{i-2}(y_k)$ est $(-1)^{i-1-k}$. Par Q9,

$$q_i(y_k)=b_iq_{i-2}(y_k).$$

Le signe de $q_i(y_k)$ est donc $(-1)^{i-k}$. Il alterne, ce qui donne un zéro dans chaque intervalle $]y_k,y_{k+1}[$. En outre, le signe en $y_1$ est opposé au signe $(-1)^i$ au voisinage de $-\infty$. À droite, $q_i(y_{i-1})<0$ alors que $q_i$ est positif au voisinage de $+\infty$. Il y a donc aussi un zéro de chaque côté de la liste.

On a trouvé $i$ zéros distincts par le théorème des valeurs intermédiaires. Le degré impose qu’ils soient simples et uniques dans les intervalles considérés. **Entre deux racines consécutives de $q_i$ se trouve exactement une racine de $q_{i-1}$.**

**10c.** La plus grande racine de $q_m$ est $r_{j+1}$. D’après 10b, la plus grande racine de $q_i$ croît strictement avec $i$ à partir de $i=1$. Ainsi, pour $1\le i<m$, tous les facteurs unitaires de degré un de $q_i$ sont strictement positifs en $r_{j+1}$. Avec $q_0=1$, on obtient pour $0\le i<m$

$$\boxed{q_i(r_{j+1})>0.}$$

### Q11
#### Solution

Écrivons $r=r_{j+1}$. Par 10c, $\alpha_i=-q_{i+1}(r)/q_i(r)$ est bien défini pour $0\le i<m$. Le numérateur de $p_i$ s’annule en $r$. La division est exacte et donne un polynôme unitaire de degré $i$.

**11a.** Soit $\ell$ compris entre $0$ et $i$. Le quotient de $q_\ell-q_\ell(r)$ par $X-r$ appartient à $\mathbb R_{i-1}[X]$. Il est nul si $\ell=0$. Par Q8, $q_{i+1}$ et $q_i$ sont orthogonaux à cet espace. Par suite,

$$\boxed{\left\langle q_{i+1}+\alpha_iq_i,\frac{q_\ell-q_\ell(r)}{X-r}\right\rangle_j=0.}$$

**11b.** En remplaçant $q_{i+1}+\alpha_i q_i$ par $(X-r)p_i$ dans l’intégrale de 11a, on obtient

$$\langle p_i,q_\ell\rangle_j=q_\ell(r)\langle p_i,1\rangle_j.$$

Décomposons $p_i$ sur les $q_\ell$ avec les coordonnées $c_\ell$ de l’énoncé. L’orthogonalité de cette base et $q_0=1$ donnent

$$c_\ell\|q_\ell\|_j^2=q_\ell(r)c_0\|1\|_j^2.$$

On a donc $c_\ell=\gamma_\ell c_0$ avec

$$\gamma_\ell=q_\ell(r)\frac{\|1\|_j^2}{\|q_\ell\|_j^2}.$$

D’après 10c et 7d, $\gamma_\ell>0$. Or $c_i=1$ par comparaison des coefficients dominants. Il en résulte $c_0=1/\gamma_i$, puis **$c_\ell>0$ pour tout $0\le\ell\le i$**.

### Q12
#### Solution

Supposons $j\le n-2$. Pour tout $R\in\mathbb R_{i-1}[X]$, l’identité $f_{j+1}=(r_{j+1}-X)f_j$ donne

$$\begin{aligned}
\langle p_i,R\rangle_{j+1}&=-\langle (X-r_{j+1})p_i,R\rangle_j\\
&=-\langle q_{i+1}+\alpha_iq_i,R\rangle_j\\
&=0
\end{aligned}$$

par Q8. **C’est l’orthogonalité demandée.** Pour $i=m-1$, elle s’entend au sens de la forme bilinéaire de l’énoncé. En effet, $q_m(r_{j+1})=0$ entraîne $\alpha_{m-1}=0$. Ainsi $p_{m-1}$ est le produit des facteurs $X-r_s$ pour $j+2\le s\le n$. Son produit par $f_{j+1}$ est proportionnel à $D$. Comme $\deg p_{m-1}\le n-1$, on a $\langle p_{m-1},p_{m-1}\rangle_{j+1}=0$ bien que ce polynôme soit non nul.

### Q13
#### Solution

Posons $P_j=\prod_{\ell=j+1}^n(X-r_\ell)$. **La stricte positivité de toutes les coordonnées dans la base entière est fausse.** Pour $j=0$, le polynôme $P_0$ est l’associé unitaire de $D$. Ainsi $P_0=a_n$ par Q8. Ses $n$ premières coordonnées sont nulles. Pour $j\ge 1$, le degré $n-j$ impose la nullité des coordonnées d’indices supérieurs à $n-j$.

Montrons que, pour $1\le j\le n-1$, **toutes les coordonnées d’indices $0$ à $n-j$ sont strictement positives**. Notons $q_{h,i}$ les polynômes de Q8 pour l’indice $h$. Par unicité, $q_{0,i}=a_i$ et $q_{j,n-j}=P_j$.

Fixons $h$ entre $0$ et $n-2$. Pour $0\le i\le n-h-1$, le polynôme $p_i$ construit à cet indice est unitaire de degré $i$. D’après Q12 et l’unicité de Q8 à l’indice $h+1$ (8b au degré maximal), c’est $q_{h+1,i}$. D’après 11b, il admet le développement

$$q_{h+1,i}=\sum_{\ell=0}^i c_{h,i,\ell}\,q_{h,\ell}$$

avec $c_{h,i,\ell}>0$ pour tout $\ell\le i$.

Fixons $j\ge 1$. En passant à l’indice $j-1$, on obtient pour $P_j$ des coefficients strictement positifs jusqu’au degré $n-j$. À chaque passage suivant, le terme d’indice $n-j$ fournit une contribution strictement positive à chacun de ces indices, et les autres termes ajoutent des contributions positives ou nulles. La descente jusqu’à $h=0$ prouve l’affirmation corrigée. Ainsi, **pour tout $0\le j\le n-1$, les coordonnées de $P_j$ dans $\mathcal B$ sont toutes positives ou nulles**.

## Troisième partie

Pour $\lambda>0$, on développe en $r$ la fonction $F_\lambda(x,r)=(1-2rx+r^2)^{-\lambda}$. Pour distinguer les coefficients $a_n^{(\lambda)}$ des éléments de la base de Q13, on les notera $A_n^{(\lambda)}$, ou $A_n$ à paramètre fixé.

### Q14
#### Solution

Sur $]-1,1[^2$, on a

$$1-2rx+r^2=(r-x)^2+1-x^2.$$

Le membre de droite est strictement positif car $|x|<1$. La fonction puissance d’exposant $-\lambda$ est de classe $C^\infty$ sur $]0,+\infty[$. Par composition, **$F_\lambda$ est de classe $C^\infty$ sur le carré ouvert**.

### Q15
#### Solution

Posons $(\lambda)_0=1$ et $(\lambda)_k=\lambda(\lambda+1)\cdots(\lambda+k-1)$ pour $k\ge 1$. Pour $|u|<1$, le développement binomial donne

$$(1-u)^{-\lambda}=\sum_{k=0}^\infty\frac{(\lambda)_k}{k!}u^k.$$

Prenons $u=2xr-r^2$. Pour $|r|$ assez petit, $2|x||r|+|r|^2<1$. Après développement de chaque puissance de $u$, la somme des valeurs absolues des termes est majorée par la série précédente évaluée en $2|x||r|+|r|^2$. On peut donc regrouper les termes par puissances de $r$. **La fonction $r\mapsto F_\lambda(x,r)$ est développable en série entière au voisinage de zéro.**

### Q16
#### Solution

**16a.** En dérivant la fonction génératrice, on trouve

$$(1-2xr+r^2)\partial_rF_\lambda(x,r)=2\lambda(x-r)F_\lambda(x,r).$$

La série de Q15 peut être dérivée terme à terme à l’intérieur de son intervalle de convergence. Le terme constant de $F_\lambda$ vaut $A_0(x)=1$. L’identification des termes constants de l’identité différentielle donne

$$\boxed{A_1(x)=2\lambda xA_0(x).}$$

Pour $n\ge 1$, le coefficient de $r^n$ à gauche vaut $(n+1)A_{n+1}-2nxA_n+(n-1)A_{n-1}$. Celui de droite vaut $2\lambda xA_n-2\lambda A_{n-1}$. On obtient

$$\boxed{(n+1)A_{n+1}(x)=2(n+\lambda)xA_n(x)-(n+2\lambda-1)A_{n-1}(x).}$$

**16b.** Les deux premiers termes sont $1$ et $2\lambda X$. Supposons que les deux polynômes précédents aient chacun pour degré leur indice. Seul le terme en $XA_n$ de 16a contribue au degré $n+1$. Son facteur est non nul. Ainsi **$A_n$ est un polynôme de degré $n$**. Son coefficient dominant $d_n^{(\lambda)}$, noté $d_n$ ici, vérifie $d_0=1$ et

$$d_{n+1}=\frac{2(n+\lambda)}{n+1}d_n.$$

On en déduit

$$\boxed{d_n^{(\lambda)}=\frac{2^n(\lambda)_n}{n!}.}$$

Enfin $F_\lambda(-x,r)=F_\lambda(x,-r)$. Par unicité des coefficients puis par identité polynomiale,

$$\boxed{A_n(-X)=(-1)^nA_n(X).}$$

Le polynôme est pair pour $n$ pair et impair pour $n$ impair.

### Q17
#### Solution

On suppose désormais $\lambda>1/2$ et on pose $w_\lambda(t)=(1-t^2)^{\lambda-1/2}$. On note $\langle\,\cdot\,,\,\cdot\,\rangle_\lambda$ le produit scalaire associé à ce poids sur $[-1,1]$.

**17a.** À $x$ fixé, on dérive $n$ fois en $r$ la série de Q15 puis on évalue en zéro. Seul le terme de degré $n$ subsiste, avec un facteur $n!$. Ainsi

$$\boxed{A_n^{(\lambda)}(x)=\frac{1}{n!}\partial_r^nF_\lambda(x,0).}$$

**17b.** La dérivation directe donne

$$\partial_x F_\lambda(x,r)=2\lambda rF_{\lambda+1}(x,r).$$

La régularité de Q14 permet de permuter les dérivations par le théorème de Schwarz. Pour $n\ge 1$, la formule de Leibniz en $r=0$ donne

$$\begin{aligned}
\bigl(A_n^{(\lambda)}\bigr)'(x)&=\frac{2\lambda}{n!}\left.\partial_r^n(rF_{\lambda+1}(x,r))\right|_{r=0}\\
&=\frac{2\lambda n}{n!}\partial_r^{n-1}F_{\lambda+1}(x,0)\\
&=2\lambda A_{n-1}^{(\lambda+1)}(x).
\end{aligned}$$

Cette égalité sur $]-1,1[$ est une **identité polynomiale**.

**17c.** Comme $\lambda+1/2>1$, la fonction $w_{\lambda+1}$ est de classe $C^1$ sur le segment. Elle est nulle aux deux bornes et vérifie

$$w_{\lambda+1}'(t)=-(2\lambda+1)t\,w_\lambda(t).$$

En intégrant la dérivée de $t\mapsto t w_{\lambda+1}(t)$, il vient

$$\boxed{\int_{-1}^1(1-t^2)^{\lambda+1/2}\,dt=(2\lambda+1)\int_{-1}^1 t^2(1-t^2)^{\lambda-1/2}\,dt.}$$

Avec $M_k=\int_{-1}^1t^k w_\lambda(t)\,dt$, le membre de gauche vaut $M_0-M_2$. On a donc $M_0=(2\lambda+2)M_2$. D’après 16a,

$$A_2^{(\lambda)}=2\lambda(\lambda+1)X^2-\lambda.$$

Par conséquent,

$$\boxed{\langle A_2^{(\lambda)},1\rangle_\lambda=0.}$$

**17d.** Pour tout $\lambda>1/2$, notons

$$I_n(\lambda)=\langle A_n^{(\lambda)},1\rangle_\lambda,$$

$$J_n(\lambda)=\langle XA_n^{(\lambda)},1\rangle_\lambda.$$

Pour $n\ge 1$, la dérivée de $w_{\lambda+1}$ et une intégration par parties sans terme de bord donnent, grâce à 17b,

$$\begin{aligned}
J_n(\lambda)&=-\frac{1}{2\lambda+1}\int_{-1}^1 A_n^{(\lambda)}(t)w_{\lambda+1}'(t)\,dt\\
&=\frac{1}{2\lambda+1}\int_{-1}^1 \bigl(A_n^{(\lambda)}\bigr)'(t)w_{\lambda+1}(t)\,dt\\
&=\frac{2\lambda}{2\lambda+1} I_{n-1}(\lambda+1).
\end{aligned}$$

On raisonne simultanément pour tout $\lambda>1/2$. Le moment $I_1(\lambda)$ est nul par imparité, et $I_2(\lambda)$ est nul par 17c. Soit $n\ge 2$. Supposons $I_k$ identiquement nul pour $1\le k\le n$. L’identité précédente annule $J_n$ car $\lambda+1>1/2$. En intégrant la récurrence de 16a, on obtient

$$(n+1)I_{n+1}(\lambda)=2(n+\lambda)J_n(\lambda)-(n+2\lambda-1)I_{n-1}(\lambda).$$

Le membre de droite est nul, ce qui achève la récurrence. **Le moment $I_n(\lambda)$ est nul dès le rang un et $J_n(\lambda)$ dès le rang deux.**

**17e.** À paramètre fixé, montrons par récurrence sur $k\ge 0$ que $\langle A_n,X^k\rangle_\lambda=0$ pour tout $n>k$. L’initialisation est 17d. Si le résultat est acquis à l’ordre $k$ et si $n>k+1$, alors

$$\langle A_n,X^{k+1}\rangle_\lambda=\langle XA_n,X^k\rangle_\lambda.$$

Par 16a, $XA_n$ est combinaison de $A_{n+1}$ et $A_{n-1}$. Leurs deux indices sont strictement supérieurs à $k$, donc le membre de droite est nul. Cela prouve la propriété.

Ainsi $A_n$ est orthogonal à tout polynôme de degré inférieur à $n$. Les degrés successifs de 16b montrent que **$(A_0,\ldots,A_n)$ est une base orthogonale de $\mathbb R_n[X]$**.

## Quatrième partie

On note $S_n^+$ l’ensemble des matrices symétriques réelles de taille $n$ dont la forme quadratique est positive ou nulle. On note $\odot$ le produit coefficient par coefficient.

### Q18
#### Solution

**18a.** La matrice $UU^T$ est symétrique. Pour tout $X\in\mathbb R^n$,

$$X^T(UU^T)X=(U^TX)^2.$$

Ce carré est positif ou nul, donc **$UU^T\in S_n^+$**.

**18b.** À la position $(i,j)$, le coefficient de $A\odot(B+C)$ est $a_{ij}(b_{ij}+c_{ij})$. En développant ce réel, on trouve le coefficient de la somme des deux produits. Ainsi

$$\boxed{A\odot(B+C)=(A\odot B)+(A\odot C).}$$

**18c.** Le théorème spectral fournit une base orthonormée $(U_1,\ldots,U_n)$ de vecteurs propres de $M$, de valeurs propres respectives $d_i$. Comme $d_i=U_i^TMU_i$, ces réels sont positifs ou nuls. En décomposant tout vecteur dans cette base et en lui appliquant $M$, on obtient

$$\boxed{M=\sum_{i=1}^n d_iU_iU_i^T.}$$

**18d.** Décomposons $A$ comme en 18c et écrivons $B=\sum_{j=1}^n e_jV_jV_j^T$ de même. Notons $W_{ij}$ le vecteur de composante d’indice $k$ égale à $(U_i)_k(V_j)_k$. Le calcul coefficient par coefficient donne

$$(U_iU_i^T)\odot(V_jV_j^T)=W_{ij}W_{ij}^T.$$

Par bilinéarité du produit terme à terme,

$$A\odot B=\sum_{i=1}^n\sum_{j=1}^n d_i e_j W_{ij}W_{ij}^T.$$

C’est une somme de matrices de $S_n^+$ d’après 18a, pondérées par des réels positifs ou nuls. La symétrie et la positivité des formes quadratiques se conservent dans cette somme. **Ainsi $A\odot B\in S_n^+$.**

**18e.** Pour $x_1,\ldots,x_k$ sur la sphère unité de $\mathbb R^N$, posons $K_u=(u(x_i\cdot x_j))_{i,j}$. On a

$$K_{uv}=K_u\odot K_v.$$

Supposons $u$ et $v$ de type positif en dimension $N$. Alors $K_u$ et $K_v$ appartiennent à $S_k^+$. D’après 18d, il en est de même de $K_{uv}$, quel que soit le choix des points. **Le produit $uv$ est de type positif en dimension $N$.**

### Q19
#### Solution

Écrivons $x_i=(\cos\theta_i,\sin\theta_i)$ pour les points du cercle unité. Leur produit scalaire vaut $\cos(\theta_i-\theta_j)$. Par définition de $T_n$,

$$\begin{aligned}
T_n(x_i\cdot x_j)&=\cos(n\theta_i-n\theta_j)\\
&=\cos(n\theta_i)\cos(n\theta_j)+\sin(n\theta_i)\sin(n\theta_j).
\end{aligned}$$

En prenant les colonnes $C=(\cos(n\theta_i))_i$ et $S=(\sin(n\theta_i))_i$, la matrice obtenue est $CC^T+SS^T$. Elle appartient à $S_k^+$ par 18a. **Chaque $T_n$ est de type positif en dimension $2$**, y compris $T_0=1$.

### Q20
#### Solution

On travaille avec les polynômes du domaine de définition de $H$, donc non nuls et scindés à racines dans $]-1,1[$. Un polynôme et son associé unitaire imposent les mêmes conditions d’interpolation. Ils sont donc simultanément $N$-conductifs.

Le type positif de $P_1$ appliqué à un seul point donne $P_1(1)\ge 0$. Comme $1$ n’est pas racine, cette valeur est strictement positive. Chaque facteur unitaire $X-u$ est positif en $1$. Ainsi le coefficient dominant de $P_1$ est strictement positif et $\widehat P_1$ reste de type positif par multiplication par un scalaire positif.

Soit $f$ absolument monotone sur $[-1,1]$. La fonction $u=Q(f,\widehat P_1)$ l’est aussi par Q6. L’identité de 4b donne

$$H(f,P_1P_2)=H(f,\widehat P_1)+\widehat P_1H(u,\widehat P_2).$$

Les deux interpolants du membre de droite sont de type positif par $N$-conductivité. Le produit l’est par 18e, puis la somme l’est par addition des formes quadratiques. Cela vaut pour toute fonction $f$ admissible. **Le produit $P_1P_2$ est $N$-conductif.**

### Q21
#### Solution

Fixons $N\ge 4$ et prenons $\lambda=N/2-1$, qui est strictement supérieur à $1/2$. Pour $0\le j\le n$, posons

$$P_j=\prod_{\ell=j+1}^n(X-r_\ell).$$

En particulier $P_n=1$. Avec $D=A_n^{(\lambda)}$, les racines sont celles admises dans l’énoncé et Q17 donne l’orthogonalité de $D$ à $\mathbb R_{n-1}[X]$ pour le poids

$$w_\lambda(t)=(1-t^2)^{(N-3)/2}.$$

Ce poids continu s’annule aux deux extrémités mais reste strictement positif sur $]-1,1[$. Cela suffit dans la deuxième partie, puisque l’intégrale de tout carré de polynôme non nul contre ce poids est strictement positive, en particulier en 7c.

D’après 16b et 17e, les polynômes $A_i^{(\lambda)}/d_i^{(\lambda)}$ constituent la base orthogonale unitaire de Q13. Ils sont de type positif en dimension $N$ par le résultat admis et la stricte positivité des coefficients dominants. D’après Q13 corrigée, chaque $P_j$ pour $j<n$ est combinaison de ces polynômes à coefficients positifs ou nuls. **Chaque $P_j$ est donc de type positif**, y compris $P_n$, constante égale à $1$.

Pour tout $r\in{]-1,1[}$, le polynôme $X-r$ est $N$-conductif. En effet, l’interpolant $H(f,X-r)$ est la constante $f(r)\ge 0$. Pour une famille de $k$ points, notons $\mathbf 1$ la colonne de taille $k$ dont chaque composante vaut un. La matrice obtenue est $f(r)\mathbf 1\mathbf 1^T$, positive par 18a.

Ainsi $P_{n-1}=X-r_n$ est $N$-conductif. Si $1\le j\le n-1$ et si $P_j$ est $N$-conductif, il est aussi de type positif. Q20 appliquée au couple $(P_j,X-r_j)$ montre que

$$P_{j-1}=P_j\cdot(X-r_j)$$

est $N$-conductif. La récurrence descendante atteint $P_0$. Soit $f$ absolument monotone sur $[-1,1]$. Pour toute famille de points $x_1,\ldots,x_k$ de la sphère unité de $\mathbb R^N$, on obtient

$$\boxed{\left(H\left(f,\prod_{\ell=1}^n(X-r_\ell)\right)(x_i\cdot x_j)\right)_{i,j}\in S_k^+.}$$

**L’interpolant demandé est de type positif en dimension $N$.**

## Bilan

Le passage successif aux quotients par les facteurs linéaires préserve la monotonie absolue. L’orthogonalité et l’entrelacement donnent, dans la base unitaire, des coordonnées positives ou nulles pour les produits formés à partir des plus petites racines. Cette propriété suffit pour appliquer la stabilité du type positif par produit et établir la $N$-conductivité du polynôme complet.
