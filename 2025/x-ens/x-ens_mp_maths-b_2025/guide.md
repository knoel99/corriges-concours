# X-ENS MP — Maths B 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/38d4ecb81a1bca4af525947dd16a7e72ddc46bb6#diff-b546efb214fe32c173d73d06546d41bd96f6a8baf9eac8742d9d2ecf894254b4) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0c489d858d4c00e57494850a0a37e258caabdd2a#diff-b546efb214fe32c173d73d06546d41bd96f6a8baf9eac8742d9d2ecf894254b4) |

## Présentation du sujet

Comment choisir les nœuds d’interpolation d’une fonction absolument monotone sur $[-1,1]$ pour que l’interpolant vérifie une propriété de positivité sur la sphère ? Les **21 questions** du problème conduisent à construire l’interpolant un nœud à la fois. L’ordre dans lequel on introduit les nœuds sera décisif.

- **Première partie, Q1 à Q6.** Le théorème de Rolle et la formule de Taylor permettent de compter les zéros avec multiplicité et de prolonger le quotient d’interpolation.
- **Deuxième partie, Q7 à Q13.** Une formule d’intégration exacte remplace un poids qui change de signe par des masses positives en un nombre fini de points. C’est la partie la plus longue. L’entrelacement des racines y détermine le signe des coefficients d’un changement de base.
- **Troisième partie, Q14 à Q17.** On part d’une série entière pour obtenir une famille particulière de polynômes orthogonaux. Le point délicat est de suivre à la fois le degré et le paramètre lors des intégrations par parties.
- **Quatrième partie, Q18 à Q21.** On démontre une propriété du produit terme à terme des matrices symétriques positives. On l’emploie pour passer des facteurs linéaires à l’interpolant demandé.

**Gestion des quatre heures, sans calculatrice.** Les trois premières parties sont indépendantes. On peut réserver 45 minutes à la première, 80 à la deuxième, 55 à la troisième, 50 à la dernière et 10 à la relecture. Si l’entrelacement de Q10 résiste, les Q14 à Q16 et Q18 à Q19 permettent de reprendre la progression avec des outils de cours. En Q13, tester d’abord le cas $j=0$ avant de chercher à démontrer la stricte positivité annoncée.

## Première partie

L’interpolation d’Hermite permet d’imposer en un même point la valeur de la fonction et celles de plusieurs dérivées. La première étape consiste à compter combien de conditions subsistent après dérivation.

**Rappel de cours.** Soit $u$ continue sur $[c,d]$ et dérivable sur $]c,d[$. Si elle prend la même valeur aux deux extrémités, le théorème de Rolle fournit un zéro de $u'$ à l’intérieur. Pour un polynôme, la formule de Taylor transforme l’annulation des $k$ premières valeurs $u(c),\ldots,u^{(k-1)}(c)$ en divisibilité par $(X-c)^k$.

### Q1
> [!INDICATION]
> **1a.** Distinguer les zéros de la dérivée qui restent aux points $c_i$ de ceux que l’on peut trouver entre deux de ces points.

> [!INDICATION]
> **1b.** Suivre l’ordre total d’annulation après chaque dérivation et s’arrêter lorsque cet ordre vaut un.

#### Solution

**1a.** Soient $c_1<\cdots<c_m$ les points d’annulation retenus pour $h$. Les ordres $k_i$ ont pour somme $N+1$. Considérons un nœud $c_i$ tel que $k_i\ge 2$. En ce point, les dérivées de $h'$ d’ordres $0$ à $k_i-2$ s’annulent. De plus, comme $h(c_i)=h(c_{i+1})=0$, le théorème de Rolle donne un zéro de $h'$ dans chaque intervalle ouvert $]c_i,c_{i+1}[$. Ces nouveaux points sont distincts entre eux et des $c_i$. Il y en a $m-1$, alors que les nœuds anciens fournissent ensemble $N+1-m$ annulations. Si $m=1$, les annulations viennent toutes du nœud unique. L’ordre total ainsi obtenu est

$$\sum_{i=1}^m(k_i-1)+(m-1)=N.$$

**Ainsi $h'$ s’annule à l’ordre $N$ au sens de l’énoncé.**

**1b.** On applique 1a successivement à $h$ puis à ses dérivées jusqu’à $h^{(N-1)}$. On obtient pour $h^{(N)}$ une annulation d’ordre un. Il existe donc $c\in[a,b]$ tel que

$$\boxed{h^{(N)}(c)=0.}$$

> [!PIEGE]
> L’ordre du sujet compte des annulations garanties. Il n’impose aucune condition de non-annulation à la dérivée suivante. La fonction nulle satisfait donc la définition pour tout ordre.

### Q2
> [!INDICATION]
> **2a.** Que disent les premières dérivées nulles d’un polynôme sur les puissances de $X-t_i$ qui le divisent ?

> [!INDICATION]
> **2b.** Réunir toutes les conditions dans une même application linéaire. Identifier son noyau avant de compter les coordonnées à l’arrivée.

#### Solution

**2a.** Notons $d=\deg P$ et $\widehat P$ le polynôme unitaire associé à $P$. Par la formule de Taylor pour les polynômes, $k_i$ est la multiplicité de $t_i$ dans $P$. La même formule montre que $(X-t_i)^{k_i}$ divise $Q$. Ces facteurs sont deux à deux premiers entre eux. Leur produit

$$\widehat P=\prod_{i=1}^m(X-t_i)^{k_i}$$

divise donc $Q$. Il est de degré $d$ puisque $P$ est scindé. Comme $\deg Q<d$, **$Q$ est nul**.

Pour voir le rôle de chaque dérivée, on peut écrire, pour un polynôme non nul $R$ de degré $s$,

$$R(X)=\sum_{k=0}^s \frac{R^{(k)}(t_i)}{k!}(X-t_i)^k.$$

La première puissance de $X-t_i$ dont le coefficient est non nul donne exactement la multiplicité recherchée.

**2b.** Notons $E$ l’ensemble des couples d’indices $(i,k)$ des conditions d’interpolation. On a donc $1\le i\le m$ et $0\le k<k_i$. Considérons l’application linéaire de $\mathbb R_{d-1}[X]$ dans $\mathbb R^E$ donnée par

$$L(R)=\bigl(R^{(k)}(t_i)\bigr)_{(i,k)\in E}.$$

Elle est injective par 2a. L’espace de départ et l’espace d’arrivée ont même dimension $d$, puisque les multiplicités ont pour somme $d$. Ainsi $L$ est bijective. **Il existe un unique $H(f,P)$** dont l’image est la famille des $f^{(k)}(t_i)$ prescrits.

Si $P$ est constant non nul, l’espace de départ est réduit à zéro et la famille des conditions est vide. On a alors $H(f,P)=0$ et $Q(f,P)=f$.

> [!METHODE]
> Pour une interpolation linéaire avec autant de paramètres que de données, le problème homogène suffit. L’unicité pour les données nulles fournit alors l’existence pour toutes les données.

### Q3
> [!INDICATION]
> **3a.** Écrire la formule de Taylor de $g$ en $t_i$ et choisir l’ordre qui fait disparaître toute la partie polynomiale.

> [!INDICATION]
> **3b.** Isoler dans le dénominateur le seul facteur qui s’annule près de $t_i$. Pour justifier la régularité, examiner les dérivées de l’intégrande sur un rectangle compact.

#### Solution

**3a.** Posons $g=f-H(f,P)$. Les termes du polynôme de Taylor de $g$ en $t_i$ à l’ordre $k_i-1$ sont nuls. La formule de Taylor avec reste intégral donne

$$g(x)=\int_{t_i}^x\frac{(x-u)^{k_i-1}}{(k_i-1)!}\,g^{(k_i)}(u)\,du.$$

Pour $x\ne t_i$, posons $u=t_iv+x(1-v)$. Les bornes en $v$ sont alors $1$ et $0$, dans cet ordre. Ce changement de variable donne $x-u=v(x-t_i)$ et $du=-(x-t_i)\,dv$. L’inversion des bornes absorbe le signe moins. Ce calcul fonctionne de part et d’autre de $t_i$ car l’intégrale de départ est orientée. On obtient, avec égalité aussi en $x=t_i$,

$$\boxed{g(x)=(x-t_i)^{k_i}\int_0^1\frac{v^{k_i-1}}{(k_i-1)!}\,g^{(k_i)}(t_iv+x(1-v))\,dv.}$$

**3b.** Notons $G_i(x)$ l’intégrale de 3a sur $[0,1]$. L’intégrande admet des dérivées de tout ordre par rapport à $x$, continues sur le compact $[a,b]\times[0,1]$. En notant $\varphi_i(x,v)$ cet intégrande, on a

$$\partial_x^p\varphi_i(x,v)=\frac{v^{k_i-1}(1-v)^p}{(k_i-1)!}\,g^{(k_i+p)}(t_iv+x(1-v)).$$

Sa valeur absolue est majorée uniformément par le maximum de $|g^{(k_i+p)}|$ sur le segment, divisé par $(k_i-1)!$. Cette constante est intégrable en $v$ sur $[0,1]$. La dérivation sous l’intégrale donne donc $G_i\in C^\infty([a,b])$. Au voisinage de $t_i$, hors de ce point,

$$Q(f,P)(x)=\frac{G_i(x)}{\displaystyle\prod_{\ell\ne i}(x-t_\ell)^{k_\ell}}.$$

Le dénominateur ne s’annule pas en $t_i$. Cette formule définit le prolongement lisse en chaque nœud. Il est unique par densité du complémentaire des nœuds et continuité. En particulier, sur tout le segment,

$$\boxed{f=H(f,P)+\widehat P\,Q(f,P).}$$

> [!PIEGE]
> Un équivalent au voisinage d’un nœud permet parfois d’y calculer une limite. Pour obtenir toutes les dérivées du prolongement, il faut contrôler le quotient sur un voisinage entier.

### Q4
> [!INDICATION]
> **4a.** Reprendre la formule intégrale au nœud unique. Quelle dérivée du polynôme interpolateur disparaît par son degré ?

> [!INDICATION]
> **4b.** Décomposer le quotient $Q(f,P_1)$ suivant $P_2$, puis reporter dans la première décomposition. Vérifier séparément le degré et les annulations.

#### Solution

**4a.** Dans le cas d’un nœud unique, l’interpolant est le polynôme de Taylor de $f$ d’ordre $n-1$ en $s_0$. En effet, les $n$ données prescrites sont précisément les dérivées d’ordres $0$ à $n-1$ en ce point. L’unicité de Q2 impose

$$H(f,(X-s_0)^n)=\sum_{k=0}^{n-1}\frac{f^{(k)}(s_0)}{k!}(X-s_0)^k.$$

Cette description et la preuve de Q3 restent valables aux bornes, avec les dérivées unilatérales. Comme la dérivée $n$-ième de l’interpolant est nulle, 3a et 3b donnent

$$\begin{aligned}
Q(f,(X-s_0)^n)(s_0)&=\frac{f^{(n)}(s_0)}{(n-1)!}\int_0^1 v^{n-1}\,dv\\
&=\boxed{\frac{f^{(n)}(s_0)}{n!}}.
\end{aligned}$$

**4b.** Posons $u=Q(f,P_1)$. Décomposons $f$ suivant $P_1$. En remplaçant ensuite $u$ par sa décomposition suivant $P_2$, on obtient

$$f=H(f,P_1)+P_1H(u,P_2)+P_1P_2Q(u,P_2).$$

Notons $d_1$ et $d_2$ les degrés des deux polynômes. Le premier terme est de degré au plus $d_1-1$. Le deuxième est de degré au plus $d_1+d_2-1$. La somme des deux premiers termes est donc un polynôme de degré strictement inférieur à $\deg(P_1P_2)$.

Soit $t$ une racine du produit, de multiplicités respectives $k$ et $\ell$ dans les deux facteurs, l’une pouvant être nulle. Le dernier terme contient $(X-t)^{k+\ell}$ en facteur. En dérivant moins de $k+\ell$ fois par la formule de Leibniz, il reste dans chaque terme au moins un facteur $X-t$. Toutes les conditions d’interpolation sont donc satisfaites par la somme des deux premiers termes. L’unicité de l’interpolant, puis celle du prolongement du quotient, donnent

$$\boxed{H(f,P_1P_2)=H(f,P_1)+P_1H(Q(f,P_1),P_2)}$$

$$\boxed{Q(f,P_1P_2)=Q(Q(f,P_1),P_2).}$$

> [!METHODE]
> En présence de nœuds répétés, une factorisation du reste par le produit des polynômes enregistre directement les multiplicités. Vérifier seulement les valeurs aux racines communes ferait perdre des conditions.

### Q5
> [!INDICATION]
> **5a.** Le point $t$ joue un rôle différent des nœuds d’interpolation. Calculer la valeur de la fonction auxiliaire en ce point.

> [!INDICATION]
> **5b.** Déterminer combien de dérivations font disparaître l’interpolant tout en laissant subsister le terme dominant de $P$.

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
> [!INDICATION]
> Commencer par un seul facteur $X-u$. Chercher une représentation du quotient qui garde un sens au point $u$.

> [!INDICATION]
> Faire apparaître les dérivées de $f$ sous une intégrale sur $[0,1]$, puis utiliser l’identité de composition de 4b.

#### Solution

Une fonction absolument monotone est de classe $C^\infty$ et toutes ses dérivées, y compris celle d’ordre zéro, sont positives ou nulles. Il faut donc obtenir une formule valable à tout ordre.

Le remplacement de $P$ par $\widehat P$ ne change ni l’interpolant ni le quotient. En effet, les conditions ne font intervenir que les nœuds et leurs multiplicités, et le dénominateur choisi par l’énoncé est déjà unitaire. Pour un facteur $X-u$, le théorème fondamental de l’analyse et la continuité donnent sur tout $[a,b]$

$$Q(f,X-u)(x)=\int_0^1 f'\bigl(u+s(x-u)\bigr)\,ds.$$

Pour tout entier $p\ge 0$, la dérivation sous l’intégrale, justifiée comme en 3b, donne

$$\bigl(Q(f,X-u)\bigr)^{(p)}(x)=\int_0^1 s^p f^{(p+1)}\bigl(u+s(x-u)\bigr)\,ds.$$

L’argument de $f^{(p+1)}$ reste dans le segment et l’intégrande est positif ou nul. Chaque passage au quotient par un facteur linéaire préserve donc la monotonie absolue. Pour expliciter l’itération, écrivons $\widehat P$ comme produit des $X-u_k$ en répétant chaque nœud selon sa multiplicité. Partons de $h_0=f$ et posons $h_k=Q(h_{k-1},X-u_k)$. Par 4b, après $k$ étapes,

$$h_k=Q\left(f,\prod_{\ell=1}^k(X-u_\ell)\right).$$

Chaque $h_k$ est absolument monotone par le calcul précédent. Pour un produit vide, on conserve $f$. **La fonction $Q(f,P)$ est absolument monotone sur $[a,b]$.**

> [!PIEGE]
> La Q5 donne un point $\xi$ qui dépend de $t$ sans en préciser la régularité. La formule obtenue permet de contrôler le signe du quotient, mais la dériver par rapport à $t$ serait injustifié.

## Deuxième partie

On commence par intégrer exactement les polynômes à partir des valeurs aux racines de $D$. On retire ensuite les nœuds en commençant par le plus grand. À chaque retrait, on compare deux familles de polynômes orthogonaux.

**Rappel de cours.** Soit $(e_0,\ldots,e_s)$ une base orthogonale d’un espace euclidien. La coordonnée d’un vecteur $v$ selon $e_i$ est $\langle v,e_i\rangle/\|e_i\|^2$. Le dénominateur intervient même si les vecteurs de la base sont des polynômes unitaires. Ici, « unitaire » signifie que le coefficient dominant vaut $1$.

On utilise la formule intégrale de $\langle P,Q\rangle$ pour tous les polynômes. Le polynôme $D$, non nul et de degré au plus $n$, a $n$ racines distinctes. Il est donc de degré $n$. On les ordonne comme dans l’énoncé, de $r_1$ à $r_n$ par ordre décroissant.

### Q7
> [!INDICATION]
> **7a et 7b.** Interpoler aux $n$ points. Pour les degrés plus élevés, chercher un polynôme de degré inférieur à $n$ qui ait les mêmes valeurs et la même intégrale pondérée.

> [!INDICATION]
> **7c.** Pour étudier un poids à la fois, chercher un carré qui s’annule à tous les autres nœuds. Contrôler son degré.

> [!INDICATION]
> **7d.** Appliquer la formule de quadrature au produit complet sous l’intégrale. Quels nœuds subsistent et dans quel ordre sont-ils rangés ?

#### Solution

**7a.** Pour chaque indice $i$, introduisons le polynôme de Lagrange et le réel

$$L_i(X)=\prod_{k\ne i}\frac{X-r_k}{r_i-r_k},$$

$$\lambda_i=\int_{-1}^1 L_i(x)f(x)\,dx.$$

Au point $r_i$, chaque facteur de $L_i$ vaut $1$. En chacun des autres points, le numérateur de l’un des facteurs s’annule. Tout $P\in\mathbb R_{n-1}[X]$ coïncide avec $\sum_{i=1}^n P(r_i)L_i$ en $n$ points distincts. Les deux polynômes étant de degré au plus $n-1$, ils sont égaux. En intégrant, on trouve

$$\boxed{\int_{-1}^1 P(x)f(x)\,dx=\sum_{i=1}^n\lambda_i P(r_i).}$$

**7b.** Si $\deg P\le 2n-1$, la division euclidienne donne $P=DS+R$ avec $S,R\in\mathbb R_{n-1}[X]$. La borne sur le reste fait partie de la division euclidienne. Pour le quotient non nul, elle vient de la soustraction des degrés,

$$\deg S=\deg P-n.$$

C’est ici qu’intervient la borne $2n-1$. Par orthogonalité de $D$,

$$\int_{-1}^1 D(x)S(x)f(x)\,dx=0.$$

Comme $P(r_i)=R(r_i)$ à chaque nœud, la formule de 7a appliquée à $R$ établit **l’égalité (1) jusqu’au degré $2n-1$**.

**7c.** Pour $B_i=\prod_{k\ne i}(X-r_k)^2$, le degré vaut $2n-2$. Tous les termes de la somme de (1) disparaissent sauf celui d’indice $i$. Ainsi

$$\lambda_i B_i(r_i)=\int_{-1}^1 B_i(x)f(x)\,dx.$$

Le membre de droite est strictement positif car l’intégrande est continu, positif ou nul et non identiquement nul. Comme $B_i(r_i)>0$, **tous les $\lambda_i$ sont strictement positifs**.

**7d.** Posons $m=n-j$ et $f_j(X)=\prod_{k=1}^j(r_k-X)$, avec $f_0=1$. Pour $P,Q\in\mathbb R_{m-1}[X]$, le degré de $PQf_j$ est au plus $2n-j-2$. L’égalité (1) donne

$$\boxed{\langle P,Q\rangle_j=\sum_{s=j+1}^n\lambda_s f_j(r_s)P(r_s)Q(r_s).}$$

En effet, les $j$ premiers termes s’annulent parce que $f_j$ possède les racines $r_1,\ldots,r_j$. Pour $s>j$, chaque facteur $r_k-r_s$ avec $k\le j$ est strictement positif. Les $m$ poids restants sont donc strictement positifs. La forme est bilinéaire symétrique et positive. Si $\langle P,P\rangle_j=0$, le polynôme $P$ s’annule aux $m$ points restants, donc est nul par son degré. **On obtient un produit scalaire sur $\mathbb R_{m-1}[X]$.**

> [!PIEGE]
> Le facteur $f_1(x)=r_1-x$ devient négatif à droite de $r_1$ si $r_1<1$. La positivité se lit sur la somme finie de 7d, où seuls les nœuds restants interviennent.

### Q8
> [!INDICATION]
> **8a.** Pour conserver le coefficient dominant d’un monôme tout en le rendant orthogonal aux degrés inférieurs, quelle projection faut-il lui retrancher ?

> [!INDICATION]
> **8b.** Multiplier le candidat par $f_j$ et reconnaître un polynôme déjà connu. Pour l’unicité, regarder le degré de la différence de deux candidats.

#### Solution

**8a.** Pour $0\le i\le m-1$, soit $\pi_{i-1}$ la projection orthogonale sur $\mathbb R_{i-1}[X]$ pour le produit scalaire de 7d. Posons

$$\boxed{q_i=X^i-\pi_{i-1}(X^i).}$$

Ce polynôme est unitaire de degré $i$ et orthogonal à tous les polynômes de degré inférieur. En particulier $q_0=1$. Dans toute famille répondant à la question, les $i$ premiers polynômes forment une base de $\mathbb R_{i-1}[X]$ par leurs degrés. Le terme d’indice $i$ est donc imposé par l’unicité de la projection.

**8b.** Notons $\widehat D$ l’associé unitaire de $D$. Au degré $m$, la projection utilisée ci-dessus demanderait un produit scalaire sur un espace plus grand que celui de 7d. On utilise directement la factorisation de $D$. Chaque facteur $r_k-X$ de $f_j$ apporte un signe moins. Le polynôme $q_m=\prod_{s=j+1}^n(X-r_s)$ vérifie

$$f_jq_m=(-1)^j\widehat D.$$

Pour $R\in\mathbb R_{m-1}[X]$, on en déduit $\langle R,q_m\rangle_j=0$ par orthogonalité de $D$. La différence de deux solutions unitaires serait de degré au plus $m-1$ et orthogonale à tout cet espace. Elle est nulle par 7d. **Le polynôme $q_m$ est donc l’unique solution.**

> [!METHODE]
> La preuve d’unicité au degré limite utilise uniquement la positivité sur le sous-espace de degré inférieur. Celle-ci s’applique à la différence de deux polynômes unitaires de même degré.

### Q9
> [!INDICATION]
> **9a.** Développer la différence dans la base de Q8. Dans la formule intégrale de $\langle\cdot,\cdot\rangle_j$, le facteur $X$ peut passer d’un argument à l’autre.

> [!INDICATION]
> **9b et 9c.** Isoler la coordonnée selon $q_{i-2}$. Comparer ensuite $Xq_{i-2}$ et $q_{i-1}$ en commençant par leur terme dominant.

#### Solution

**9a.** Pour $2\le i\le m$, le polynôme $q_i-Xq_{i-1}$ est de degré au plus $i-1$ par annulation des termes dominants. Si $0\le k\le i-3$, la formule intégrale donne

$$\langle Xq_{i-1},q_k\rangle_j=\langle q_{i-1},Xq_k\rangle_j.$$

Cette quantité est nulle car $\deg(Xq_k)\le i-2$. C’est le plus grand degré pour lequel l’orthogonalité de $q_{i-1}$ soit acquise. Pour $k=i-2$, on atteint le degré $i-1$ et il faudra calculer la coordonnée. Le terme $q_i$ est également orthogonal à $q_k$. La décomposition dans la base orthogonale de $\mathbb R_{i-1}[X]$ se réduit donc à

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
> [!INDICATION]
> **10a et 10b.** Initialiser la récurrence aux degrés zéro et un. Aux zéros de $q_{i-1}$, quel terme de la relation de Q9 donne le signe de $q_i$ ?

> [!INDICATION]
> **10b.** Classer les zéros par ordre croissant. Après avoir étudié les intervalles bornés, comparer les signes extrêmes avec ceux donnés par le monôme dominant à l’infini.

> [!INDICATION]
> **10c.** Partir du seul polynôme dont toutes les racines sont connues et comparer les plus grandes racines de proche en proche.

#### Solution

**10a.** Le polynôme $q_0=1$ n’a **aucune racine**. Le polynôme $q_1$, unitaire de degré un à coefficients réels, a **une racine réelle simple**.

**10b.** Raisonnons par récurrence à partir de 10a. Pour $2\le i\le m$, soient $y_1<\cdots<y_{i-1}$ les racines de $q_{i-1}$. Supposons que $q_{i-2}$ ait une racine simple dans chaque intervalle entre deux $y_k$ consécutifs. Ces racines épuisent son degré, y compris pour $i=2$ où la liste est vide.

À droite de $y_k$, on compte $i-1-k$ racines de $q_{i-2}$. Ce polynôme étant unitaire, le signe de $q_{i-2}(y_k)$ est $(-1)^{i-1-k}$. Par Q9,

$$q_i(y_k)=b_iq_{i-2}(y_k).$$

Vérifions le décompte au dernier point $y_{i-1}$. Toutes les racines de $q_{i-2}$ sont à gauche. Le polynôme y est donc strictement positif, et $b_i<0$ impose une valeur strictement négative à $q_i$. Chaque fois qu’on passe d’un point au précédent, on franchit une seule racine de $q_{i-2}$. Le signe de $q_i(y_k)$ est donc $(-1)^{i-k}$. Il alterne, ce qui donne un zéro dans chaque intervalle $]y_k,y_{k+1}[$. En outre, le signe en $y_1$ est opposé au signe $(-1)^i$ au voisinage de $-\infty$. À droite, $q_i(y_{i-1})<0$ alors que $q_i$ est positif au voisinage de $+\infty$. Il y a donc aussi un zéro de chaque côté de la liste.

On a trouvé $i$ zéros distincts par le théorème des valeurs intermédiaires. Le degré impose qu’ils soient simples et uniques dans les intervalles considérés. En les notant $z_1<\cdots<z_i$, on a précisément $y_k\in\,]z_k,z_{k+1}[$ pour $1\le k\le i-1$. **Entre deux racines consécutives de $q_i$ se trouve exactement une racine de $q_{i-1}$.**

**10c.** La plus grande racine de $q_m$ est $r_{j+1}$. D’après 10b, la plus grande racine de $q_i$ croît strictement avec $i$ à partir de $i=1$. Ainsi, pour $1\le i<m$, tous les facteurs unitaires de degré un de $q_i$ sont strictement positifs en $r_{j+1}$. Avec $q_0=1$, on obtient pour $0\le i<m$

$$\boxed{q_i(r_{j+1})>0.}$$

> [!PIEGE]
> Les $i-1$ zéros du polynôme précédent délimitent seulement $i-2$ intervalles bornés. Les deux intervalles extérieurs sont indispensables pour atteindre le nombre de racines exigé par le degré.

### Q11
> [!INDICATION]
> **11a.** Examiner le degré du quotient qui apparaît dans le second argument, y compris pour $\ell=0$.

> [!INDICATION]
> **11b.** Remplacer le premier argument par un produit contenant $p_i$, puis faire passer le facteur linéaire dans le second argument.

> [!INDICATION]
> Une fois les coordonnées reliées à $c_0$, chercher celle que le coefficient dominant permet de connaître immédiatement.

#### Solution

Écrivons $r=r_{j+1}$. Par 10c, $\alpha_i=-q_{i+1}(r)/q_i(r)$ est bien défini pour $0\le i<m$. On rappelle la définition

$$p_i=\frac{q_{i+1}+\alpha_iq_i}{X-r}.$$

Le numérateur de $p_i$ s’annule en $r$. La division est donc exacte. Le terme de plus haut degré vient entièrement de $q_{i+1}$, donc $p_i$ est un polynôme unitaire de degré $i$.

**11a.** Soit $\ell$ compris entre $0$ et $i$. Le quotient de $q_\ell-q_\ell(r)$ par $X-r$ appartient à $\mathbb R_{i-1}[X]$. Il est nul si $\ell=0$. Par Q8, $q_{i+1}$ et $q_i$ sont orthogonaux à cet espace. Par suite,

$$\boxed{\left\langle q_{i+1}+\alpha_iq_i,\frac{q_\ell-q_\ell(r)}{X-r}\right\rangle_j=0.}$$

**11b.** En remplaçant $q_{i+1}+\alpha_i q_i$ par $(X-r)p_i$ dans l’intégrale de 11a, on obtient

$$\langle p_i,q_\ell\rangle_j=q_\ell(r)\langle p_i,1\rangle_j.$$

Décomposons $p_i$ sur les $q_\ell$ avec les coordonnées $c_\ell$ de l’énoncé. Le produit scalaire avec $q_\ell$ fait disparaître tous les termes sauf celui d’indice $\ell$, de sorte que

$$\langle p_i,q_\ell\rangle_j=c_\ell\|q_\ell\|_j^2.$$

En particulier, comme $q_0=1$, on obtient $\langle p_i,1\rangle_j=c_0\|1\|_j^2$. En reportant dans la relation précédente, il vient

$$c_\ell\|q_\ell\|_j^2=q_\ell(r)c_0\|1\|_j^2.$$

On a donc $c_\ell=\gamma_\ell c_0$ avec

$$\gamma_\ell=q_\ell(r)\frac{\|1\|_j^2}{\|q_\ell\|_j^2}.$$

D’après 10c et 7d, $\gamma_\ell>0$. Or $c_i=1$ par comparaison des coefficients dominants. Il en résulte $c_0=1/\gamma_i$, puis **$c_\ell>0$ pour tout $0\le\ell\le i$**.

> [!METHODE]
> La relation de 11b transforme une évaluation en produit scalaire. En effet, par linéarité, elle donne $\langle p_i,R\rangle_j=R(r)\langle p_i,1\rangle_j$ pour tout polynôme $R$ de degré au plus $i$.

### Q12
> [!INDICATION]
> Comparer les poids successifs $f_{j+1}$ et $f_j$. Dans l’intégrale, regrouper le nouveau facteur avec $p_i$ en surveillant le signe.

#### Solution

Supposons $j\le n-2$. Pour tout $R\in\mathbb R_{i-1}[X]$, l’identité $f_{j+1}=(r_{j+1}-X)f_j$ donne

$$\begin{aligned}
\langle p_i,R\rangle_{j+1}&=-\langle (X-r_{j+1})p_i,R\rangle_j\\
&=-\langle q_{i+1}+\alpha_iq_i,R\rangle_j\\
&=0
\end{aligned}$$

par Q8. **C’est l’orthogonalité demandée.** Pour $i=m-1$, elle s’entend au sens de la forme bilinéaire de l’énoncé. En effet, $q_m(r_{j+1})=0$ entraîne $\alpha_{m-1}=0$. Ainsi $p_{m-1}$ est le produit des facteurs $X-r_s$ pour $j+2\le s\le n$. Son produit par $f_{j+1}$ est proportionnel à $D$. Comme $\deg p_{m-1}\le n-1$, on a $\langle p_{m-1},p_{m-1}\rangle_{j+1}=0$ bien que ce polynôme soit non nul.

### Q13
> [!INDICATION]
> Tester les indices $j=0$ et $j=n-1$. Dans une base de polynômes de degrés successifs, quelles coordonnées le degré du produit autorise-t-il ?

> [!INDICATION]
> Distinguer l’indice du poids et celui du degré. À quel polynôme de la famille suivante correspond $p_i$ par unicité ?

> [!INDICATION]
> Revenir d’un poids au précédent en utilisant Q11. Suivre la contribution du terme de plus haut degré à chaque passage.

#### Solution

Posons $P_j=\prod_{\ell=j+1}^n(X-r_\ell)$. **La stricte positivité de toutes les coordonnées dans la base entière est fausse.** Pour $j=0$, le polynôme $P_0$ est l’associé unitaire de $D$. Ainsi $P_0=a_n$ par Q8. Ses $n$ premières coordonnées sont nulles. Pour $j\ge 1$, le degré $n-j$ impose la nullité des coordonnées d’indices supérieurs à $n-j$.

Montrons que, pour $1\le j\le n-1$, **toutes les coordonnées d’indices $0$ à $n-j$ sont strictement positives**. Notons $q_{h,i}$ les polynômes de Q8 pour l’indice $h$. Par unicité, $q_{0,i}=a_i$ et $q_{j,n-j}=P_j$.

Fixons $h$ entre $0$ et $n-2$. Pour $0\le i\le n-h-1$, le polynôme $p_i$ construit à cet indice est unitaire de degré $i$. D’après Q12 et l’unicité de Q8 à l’indice $h+1$ (8b au degré maximal), c’est $q_{h+1,i}$. D’après 11b, il admet le développement

$$q_{h+1,i}=\sum_{\ell=0}^i c_{h,i,\ell}\,q_{h,\ell}$$

avec $c_{h,i,\ell}>0$ pour tout $\ell\le i$.

Fixons $j\ge 1$ et notons $d=n-j$. Au premier passage, de l’indice $j$ à $j-1$, il suffit de développer le seul polynôme $q_{j,d}$. La formule ci-dessus fournit alors des coordonnées strictement positives de $0$ à $d$.

Supposons à présent que l’on ait, à l’indice $h+1$, le développement

$$P_j=\sum_{i=0}^d u_i q_{h+1,i}$$

avec tous les $u_i$ strictement positifs. Après substitution, la coordonnée d’indice $\ell$ à l’étape $h$ vaut

$$v_\ell=\sum_{i=\ell}^d u_i c_{h,i,\ell}.$$

Pour chaque $0\le\ell\le d$, le terme $u_d c_{h,d,\ell}$ est strictement positif et tous les autres le sont aussi lorsqu’ils existent. La descente jusqu’à $h=0$ prouve l’affirmation corrigée. Ainsi, **pour tout $0\le j\le n-1$, les coordonnées de $P_j$ dans $\mathcal B$ sont toutes positives ou nulles**.

> [!METHODE]
> Dans un changement de base à coefficients positifs ou nuls, une somme ne peut perdre une contribution strictement positive par compensation. Pour chaque coordonnée visée, il suffit de repérer un terme qui apporte une telle contribution.

## Troisième partie

La variable $r$ sert à numéroter les polynômes par les puissances qui les accompagnent. La variable $x$ est celle de ces polynômes. Une dérivation dans chacune de ces variables donnera deux relations différentes.

**Rappel de cours.** Une série entière peut être dérivée terme à terme à l’intérieur de son disque de convergence. Son coefficient de degré $n$ est la dérivée d’ordre $n$ en zéro divisée par $n!$. Ces faits portent ici sur la variable $r$ à $x$ fixé.

Pour $\lambda>0$, on développe en $r$ la fonction $F_\lambda(x,r)=(1-2rx+r^2)^{-\lambda}$. Pour distinguer les coefficients $a_n^{(\lambda)}$ des éléments de la base de Q13, on les notera $A_n^{(\lambda)}$, ou $A_n$ à paramètre fixé.

### Q14
> [!INDICATION]
> Regarder le trinôme en $r$ sous forme canonique. Il faut préciser le domaine sur lequel la puissance réelle est régulière.

#### Solution

Sur $]-1,1[^2$, on a

$$1-2rx+r^2=(r-x)^2+1-x^2.$$

Le membre de droite est strictement positif car $|x|<1$. La fonction puissance d’exposant $-\lambda$ est de classe $C^\infty$ sur $]0,+\infty[$. Par composition, **$F_\lambda$ est de classe $C^\infty$ sur le carré ouvert**.

### Q15
> [!INDICATION]
> Utiliser le développement usuel d’une puissance de $1-u$ en choisissant $u$ nul en $r=0$.

> [!INDICATION]
> Avant de regrouper par degrés, majorer les termes en remplaçant les deux monômes de $u$ par leurs valeurs absolues.

#### Solution

Posons $(\lambda)_0=1$ et $(\lambda)_k=\lambda(\lambda+1)\cdots(\lambda+k-1)$ pour $k\ge 1$. Pour $|u|<1$, le développement binomial donne

$$(1-u)^{-\lambda}=\sum_{k=0}^\infty\frac{(\lambda)_k}{k!}u^k.$$

Prenons $u=2xr-r^2$. Par exemple, pour $|r|\le 1/4$, la quantité $2|x||r|+|r|^2$ est majorée par $9/16$. Après développement de chaque puissance de $u$, la somme des valeurs absolues des termes est majorée par la série précédente évaluée en $2|x||r|+|r|^2$. La famille de ces termes est donc sommable et le théorème de sommation par paquets permet de les regrouper par puissances de $r$. **La fonction $r\mapsto F_\lambda(x,r)$ est développable en série entière au voisinage de zéro.**

> [!PIEGE]
> La régularité de Q14, même à tout ordre, ne garantit pas qu’une fonction coïncide avec la somme de sa série de Taylor. Le développement binomial fournit ici cette égalité.

### Q16
> [!INDICATION]
> **16a.** Calculer la dérivée en $r$ et éliminer le dénominateur. Isoler le terme constant avant de décaler les indices.

> [!INDICATION]
> **16b.** Chercher quel terme peut fournir la puissance de degré $n+1$. Pour la parité, comparer deux changements de signe dans la fonction génératrice.

#### Solution

**16a.** En dérivant la fonction génératrice, on trouve

$$(1-2xr+r^2)\partial_rF_\lambda(x,r)=2\lambda(x-r)F_\lambda(x,r).$$

La série de Q15 peut être dérivée terme à terme à l’intérieur de son intervalle de convergence. Le terme constant de $F_\lambda$ vaut $A_0(x)=1$. L’identification des termes constants de l’identité différentielle donne

$$\boxed{A_1(x)=2\lambda xA_0(x).}$$

Pour suivre les indices, écrivons

$$\partial_r F_\lambda(x,r)=\sum_{k=1}^\infty k A_k(x)r^{k-1}.$$

Pour $n\ge 1$, examinons les contributions au coefficient de $r^n$ à gauche.

- Dans la dérivée seule, l’indice $k=n+1$ donne $(n+1)A_{n+1}(x)$.
- Après multiplication par $-2xr$, l’indice $k=n$ donne $-2nxA_n(x)$.
- Après multiplication par $r^2$, l’indice $k=n-1$ donne $(n-1)A_{n-1}(x)$. Pour $n=1$, ce terme est nul.

À droite, la contribution est $2\lambda xA_n(x)-2\lambda A_{n-1}(x)$. En regroupant, on obtient

$$\boxed{(n+1)A_{n+1}(x)=2(n+\lambda)xA_n(x)-(n+2\lambda-1)A_{n-1}(x).}$$

**16b.** Les deux premiers termes sont $1$ et $2\lambda X$. Supposons que les deux polynômes précédents aient chacun pour degré leur indice. Seul le terme en $XA_n$ de 16a contribue au degré $n+1$. Son facteur est non nul. Ainsi **$A_n$ est un polynôme de degré $n$**. Son coefficient dominant $d_n^{(\lambda)}$, noté $d_n$ ici, vérifie $d_0=1$ et

$$d_{n+1}=\frac{2(n+\lambda)}{n+1}d_n.$$

À chaque étape, on multiplie par un nombre strictement positif. Le produit des numérateurs est $2^n\lambda(\lambda+1)\cdots(\lambda+n-1)$ et celui des dénominateurs est $n!$. On en déduit

$$\boxed{d_n^{(\lambda)}=\frac{2^n(\lambda)_n}{n!}.}$$

Enfin $F_\lambda(-x,r)=F_\lambda(x,-r)$. Par unicité des coefficients puis par identité polynomiale,

$$\boxed{A_n(-X)=(-1)^nA_n(X).}$$

Le polynôme est pair pour $n$ pair et impair pour $n$ impair.

> [!METHODE]
> Pour contrôler une récurrence de coefficients, essayer le premier indice admissible. Ici, le terme provenant de $r^2\partial_r F_\lambda$ doit disparaître au degré un.

### Q17
> [!INDICATION]
> **17a et 17b.** Extraire le coefficient par dérivation en zéro. Pour la dérivée en $x$, utiliser la régularité à deux variables afin de permuter les dérivations.

> [!INDICATION]
> **17c et 17d.** Dériver le poids d’exposant $\lambda+1/2$. L’intégration par parties transforme le facteur $t$ en une dérivée sur le polynôme. Suivre le paramètre du nouveau poids.

> [!INDICATION]
> **17e.** Remplacer le deuxième polynôme du produit scalaire par un monôme. Faire une récurrence sur son degré en déplaçant un facteur $X$ vers le premier polynôme.

#### Solution

On suppose désormais $\lambda>1/2$ et on pose $w_\lambda(t)=(1-t^2)^{\lambda-1/2}$. On note $\langle\,\cdot\,,\,\cdot\,\rangle_\lambda$ le produit scalaire associé à ce poids sur $[-1,1]$.

**17a.** À $x$ fixé, on dérive $n$ fois en $r$ la série de Q15 puis on évalue en zéro. Seul le terme de degré $n$ subsiste, avec un facteur $n!$. Ainsi

$$\boxed{A_n^{(\lambda)}(x)=\frac{1}{n!}\partial_r^nF_\lambda(x,0).}$$

**17b.** La dérivation directe donne

$$\partial_x F_\lambda(x,r)=2\lambda rF_{\lambda+1}(x,r).$$

La régularité de Q14 permet de permuter les dérivations par le théorème de Schwarz. Dans la dérivée d’ordre $n$ du produit $rF_{\lambda+1}$, les termes qui dérivent deux fois ou davantage le facteur $r$ sont nuls. Celui qui ne le dérive jamais s’annule en zéro. Il reste donc les $n$ choix de la dérivation qui porte sur ce facteur. Pour $n\ge 1$, la formule de Leibniz en $r=0$ donne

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

Avec $M_k=\int_{-1}^1t^k w_\lambda(t)\,dt$, le membre de gauche vaut $M_0-M_2$. On a donc $M_0=(2\lambda+2)M_2$. Pour relier ces moments au polynôme de degré deux, on prend $n=1$ dans 16a,

$$2A_2^{(\lambda)}=2(1+\lambda)XA_1^{(\lambda)}-2\lambda A_0^{(\lambda)}.$$

En remplaçant les deux premiers polynômes, on trouve

$$A_2^{(\lambda)}=2\lambda(\lambda+1)X^2-\lambda.$$

Son intégrale pondérée est donc $\lambda((2\lambda+2)M_2-M_0)$. Par conséquent,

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

Le changement de paramètre est double. La dérivation de $A_n^{(\lambda)}$ a produit un polynôme de paramètre $\lambda+1$, et le poids de la nouvelle intégrale est précisément $w_{\lambda+1}$. On a donc retrouvé le même problème à un degré inférieur.

On raisonne simultanément pour tout $\lambda>1/2$. Le moment $I_1(\lambda)$ est nul par imparité, et $I_2(\lambda)$ est nul par 17c. Soit $n\ge 2$. Supposons $I_k$ identiquement nul pour $1\le k\le n$. L’identité précédente annule $J_n$ car $\lambda+1>1/2$. En intégrant la récurrence de 16a, on obtient

$$(n+1)I_{n+1}(\lambda)=2(n+\lambda)J_n(\lambda)-(n+2\lambda-1)I_{n-1}(\lambda).$$

Le membre de droite est nul, ce qui achève la récurrence. **Le moment $I_n(\lambda)$ est nul dès le rang un et $J_n(\lambda)$ dès le rang deux.**

**17e.** À paramètre fixé, montrons par récurrence sur $k\ge 0$ que $\langle A_n,X^k\rangle_\lambda=0$ pour tout $n>k$. L’initialisation est 17d. Si le résultat est acquis à l’ordre $k$ et si $n>k+1$, alors

$$\langle A_n,X^{k+1}\rangle_\lambda=\langle XA_n,X^k\rangle_\lambda.$$

En isolant le terme en $XA_n$ dans 16a, on obtient

$$XA_n=\frac{n+1}{2(n+\lambda)}A_{n+1}+\frac{n+2\lambda-1}{2(n+\lambda)}A_{n-1}.$$

Le plus petit indice est $n-1$, encore strictement supérieur à $k$. En prenant le produit scalaire avec $X^k$, les deux termes s’annulent par l’hypothèse de récurrence. Cela prouve la propriété.

Ainsi $A_n$ est orthogonal à tout polynôme de degré inférieur à $n$. Les degrés successifs de 16b montrent que **$(A_0,\ldots,A_n)$ est une base orthogonale de $\mathbb R_n[X]$**.

> [!PIEGE]
> L’initialisation de 17d s’arrête à des rangs différents pour les deux suites. Le moment $J_1(\lambda)$ est l’intégrale de $2\lambda t^2w_\lambda(t)$, strictement positive. Il faut donc établir $I_2$ séparément.

## Quatrième partie

La positivité demandée se teste sur toutes les familles finies de points de la sphère. Les Q18 et Q19 donnent deux façons de produire des matrices qui satisfont ce test.

**Résultat classique, à redémontrer si on l’utilise.** Soit $M$ la matrice des produits scalaires de vecteurs $v_1,\ldots,v_k$. Pour une colonne $z$ de coordonnées $z_i$, sa forme quadratique s’écrit

$$z^TMz=\left\|\sum_{i=1}^k z_iv_i\right\|^2.$$

Une telle matrice, dite matrice de Gram, est symétrique positive. Les vecteurs peuvent être liés, donc le carré peut s’annuler pour une colonne non nulle.

On note $S_n^+$ l’ensemble des matrices symétriques réelles de taille $n$ dont la forme quadratique est positive ou nulle. On note $\odot$ le produit coefficient par coefficient.

### Q18
> [!INDICATION]
> **18a à 18c.** Tester les formes quadratiques sur des colonnes. Pour une matrice symétrique, chercher des colonnes adaptées au moyen du théorème spectral.

> [!INDICATION]
> **18d.** Commencer par deux matrices de rang un. À la position $(k,\ell)$, regrouper tous les facteurs qui portent le même indice.

> [!INDICATION]
> **18e.** Fixer une famille de points commune aux deux fonctions. Comparer les coefficients de leurs matrices à ceux de la matrice du produit.

#### Solution

**18a.** La matrice $UU^T$ est symétrique. Pour tout $X\in\mathbb R^n$,

$$X^T(UU^T)X=(U^TX)^2.$$

Ce carré est positif ou nul, donc **$UU^T\in S_n^+$**.

**18b.** À la position $(i,j)$, le coefficient de $A\odot(B+C)$ est $a_{ij}(b_{ij}+c_{ij})$. En développant ce réel, on trouve le coefficient de la somme des deux produits. Ainsi

$$\boxed{A\odot(B+C)=(A\odot B)+(A\odot C).}$$

**18c.** Le théorème spectral fournit une base orthonormée $(U_1,\ldots,U_n)$ de vecteurs propres de $M$, de valeurs propres respectives $d_i$. Comme $d_i=U_i^TMU_i$, ces réels sont positifs ou nuls. En décomposant tout vecteur dans cette base et en lui appliquant $M$, on obtient

$$\boxed{M=\sum_{i=1}^n d_iU_iU_i^T.}$$

**18d.** Décomposons $A$ comme en 18c et écrivons $B=\sum_{j=1}^n e_jV_jV_j^T$ de même. Notons $W_{ij}$ le vecteur de composante d’indice $k$ égale à $(U_i)_k(V_j)_k$. Pour deux indices de ligne et de colonne $k$ et $\ell$, la factorisation scalaire est

$$\begin{aligned}
(U_i)_k(U_i)_\ell(V_j)_k(V_j)_\ell&=\bigl((U_i)_k(V_j)_k\bigr)\bigl((U_i)_\ell(V_j)_\ell\bigr)\\
&=(W_{ij})_k(W_{ij})_\ell.
\end{aligned}$$

Le calcul coefficient par coefficient donne

$$(U_iU_i^T)\odot(V_jV_j^T)=W_{ij}W_{ij}^T.$$

Par bilinéarité du produit terme à terme,

$$A\odot B=\sum_{i=1}^n\sum_{j=1}^n d_i e_j W_{ij}W_{ij}^T.$$

C’est une somme de matrices de $S_n^+$ d’après 18a, pondérées par des réels positifs ou nuls. La symétrie et la positivité des formes quadratiques se conservent dans cette somme. **Ainsi $A\odot B\in S_n^+$.**

**18e.** Pour $x_1,\ldots,x_k$ sur la sphère unité de $\mathbb R^N$, posons $K_u=(u(x_i\cdot x_j))_{i,j}$. On a

$$K_{uv}=K_u\odot K_v.$$

Supposons $u$ et $v$ de type positif en dimension $N$. Alors $K_u$ et $K_v$ appartiennent à $S_k^+$. D’après 18d, il en est de même de $K_{uv}$, quel que soit le choix des points. **Le produit $uv$ est de type positif en dimension $N$.**

> [!PIEGE]
> Une matrice symétrique positive peut avoir des coefficients négatifs. Par exemple, prendre en 18a une colonne à deux composantes de signes opposés. Il faut donc vérifier le signe de la forme quadratique.

### Q19
> [!INDICATION]
> Paramétrer les points du cercle par des angles. Développer le cosinus d’une différence afin de séparer les indices $i$ et $j$.

#### Solution

Écrivons $x_i=(\cos\theta_i,\sin\theta_i)$ pour les points du cercle unité. Leur produit scalaire vaut $\cos(\theta_i-\theta_j)$. Par définition de $T_n$,

$$\begin{aligned}
T_n(x_i\cdot x_j)&=\cos(n\theta_i-n\theta_j)\\
&=\cos(n\theta_i)\cos(n\theta_j)+\sin(n\theta_i)\sin(n\theta_j).
\end{aligned}$$

En prenant les colonnes $C=(\cos(n\theta_i))_i$ et $S=(\sin(n\theta_i))_i$, la matrice obtenue est $CC^T+SS^T$. Elle appartient à $S_k^+$ par 18a. **Chaque $T_n$ est de type positif en dimension $2$**, y compris $T_0=1$.

> [!METHODE]
> On peut aussi reconnaître directement les produits scalaires des vecteurs unitaires d’angles $n\theta_i$. Cette interprétation donne une matrice de Gram de rang au plus deux, quel que soit le nombre de points.

### Q20
> [!INDICATION]
> Partir de l’identité d’interpolation de 4b. Quelle condition sur la nouvelle fonction permet d’appliquer la définition de la conductivité au deuxième polynôme ?

> [!INDICATION]
> La formule de 4b requiert des polynômes unitaires. Pour contrôler le signe du facteur de normalisation du premier polynôme, tester le type positif sur un seul point.

#### Solution

Rappelons les deux vérifications à faire. À toute fonction absolument monotone $f$, il faut associer l’interpolant correspondant au produit. Pour montrer qu’il est de type positif, on pourra multiplier et additionner des fonctions déjà connues comme telles.

On travaille avec les polynômes du domaine de définition de $H$, donc non nuls et scindés à racines dans $]-1,1[$. Un polynôme et son associé unitaire imposent les mêmes conditions d’interpolation. Ils sont donc simultanément $N$-conductifs.

Le type positif de $P_1$ appliqué à un seul point donne $P_1(1)\ge 0$. Comme $1$ n’est pas racine, cette valeur est strictement positive. Chaque facteur unitaire $X-u$ est positif en $1$. Ainsi le coefficient dominant de $P_1$ est strictement positif et $\widehat P_1$ reste de type positif par multiplication par un scalaire positif.

Soit $f$ absolument monotone sur $[-1,1]$. La fonction $u=Q(f,\widehat P_1)$ l’est aussi par Q6. L’identité de 4b donne

$$H(f,P_1P_2)=H(f,\widehat P_1)+\widehat P_1H(u,\widehat P_2).$$

Les deux interpolants du membre de droite sont de type positif par $N$-conductivité. Le produit l’est par 18e, puis la somme l’est par addition des formes quadratiques. Cela vaut pour toute fonction $f$ admissible. **Le produit $P_1P_2$ est $N$-conductif.**

> [!PIEGE]
> La conductivité porte sur les interpolants obtenus à partir de toutes les fonctions admissibles. Le type positif de $P_1$ lui-même intervient en plus, car ce polynôme multiplie le deuxième interpolant.

### Q21
> [!INDICATION]
> Associer le poids de la troisième partie au paramètre de l’énoncé et identifier la base unitaire de Q13. Examiner le rôle exact des deux extrémités dans la preuve de 7c.

> [!INDICATION]
> Pour une seule racine, quelle forme prend l’interpolant ? Distinguer la propriété ainsi obtenue de celle qui se déduit des coordonnées de Q13.

> [!INDICATION]
> Q20 est dissymétrique dans les deux facteurs. Choisir l’ordre d’introduction des racines pour que les produits déjà construits soient ceux de Q13.

#### Solution

**Choix de la base.** Fixons $N\ge 4$ et prenons $\lambda=N/2-1$, qui est strictement supérieur à $1/2$. Pour $0\le j\le n$, posons

$$P_j=\prod_{\ell=j+1}^n(X-r_\ell).$$

En particulier $P_n=1$. Avec $D=A_n^{(\lambda)}$, les racines sont celles admises dans l’énoncé et Q17 donne l’orthogonalité de $D$ à $\mathbb R_{n-1}[X]$ pour le poids

$$w_\lambda(t)=(1-t^2)^{(N-3)/2}.$$

Ce poids continu s’annule aux deux extrémités mais reste strictement positif sur $]-1,1[$. Cela suffit dans la deuxième partie, puisque l’intégrale de tout carré de polynôme non nul contre ce poids est strictement positive, en particulier en 7c.

**Type positif des produits partiels.** D’après 16b et 17e, les polynômes $A_i^{(\lambda)}/d_i^{(\lambda)}$ constituent la base orthogonale unitaire de Q13. Ils sont de type positif en dimension $N$ par le résultat admis et la stricte positivité des coefficients dominants. D’après Q13 corrigée, chaque $P_j$ pour $j<n$ est combinaison de ces polynômes à coefficients positifs ou nuls. **Chaque $P_j$ est donc de type positif**, y compris $P_n$, constante égale à $1$.

**Conductivité des facteurs.** Pour tout $r\in{]-1,1[}$, le polynôme $X-r$ est $N$-conductif. En effet, l’interpolant $H(f,X-r)$ est la constante $f(r)\ge 0$. Pour une famille de $k$ points, notons $\mathbf 1$ la colonne de taille $k$ dont chaque composante vaut un. La matrice obtenue est $f(r)\mathbf 1\mathbf 1^T$, positive par 18a.

**Ordre des facteurs.** Les racines sont numérotées par ordre décroissant. Les produits $P_j$ pour lesquels nous connaissons le type positif rassemblent les plus petites racines. On commence donc avec $P_{n-1}=X-r_n$, qui est $N$-conductif. Soit $1\le j\le n-1$ tel que $P_j$ soit $N$-conductif. Son type positif établi ci-dessus permet d’appliquer Q20 au couple $(P_j,X-r_j)$. On en déduit que

$$P_{j-1}=P_j\cdot(X-r_j)$$

est $N$-conductif. La récurrence descendante atteint $P_0$. Soit $f$ absolument monotone sur $[-1,1]$. Pour toute famille de points $x_1,\ldots,x_k$ de la sphère unité de $\mathbb R^N$, on obtient

$$\boxed{\left(H\left(f,\prod_{\ell=1}^n(X-r_\ell)\right)(x_i\cdot x_j)\right)_{i,j}\in S_k^+.}$$

**L’interpolant demandé est de type positif en dimension $N$.**

> [!METHODE]
> Pour vérifier l’ordre de la récurrence, essayer trois racines. On commence par $X-r_3$, on ajoute le facteur $X-r_2$ puis le facteur $X-r_1$. À chaque étape, la propriété matricielle du produit déjà obtenu permet d’utiliser Q20.

## Bilan

**Comment les quatre parties se rejoignent.** La relation de 4b écrit le nouvel interpolant comme une somme. L’un des termes fait intervenir le quotient précédent, dont Q6 contrôle toutes les dérivées. L’autre difficulté est de savoir quel polynôme peut multiplier un interpolant de type positif. La réponse vient des changements de base de Q11 à Q13 et de l’identification de la base en Q17. La stabilité démontrée en Q18 permet alors de conclure.

**Trois raisonnements à savoir refaire.**

- **Compter avec les multiplicités.** Retrouver la formule du reste de Q5 avec un seul nœud de multiplicité $d$. On retrouve le reste de Taylor avec un point intermédiaire. Avec $d$ nœuds simples, on retrouve le reste de l’interpolation de Lagrange.
- **Déplacer le facteur $X$.** En Q9, ce déplacement fait disparaître les coordonnées de faible indice. En Q17, il abaisse le degré du monôme contre lequel on intègre. Dans les deux cas, la formule intégrale permet de placer le facteur $X$ dans l’un ou l’autre des arguments.
- **Choisir l’ordre de la récurrence.** Pour Q17d, on fait croître le degré en gardant tous les paramètres disponibles. Pour Q21, on fait décroître l’indice du produit afin que le premier facteur de Q20 vérifie les deux hypothèses exigées.

**Pour se vérifier.** Refaire Q13 en degré deux. Le produit complet est le dernier vecteur de la base. Pour le facteur $X-r_2$, la coordonnée selon $a_0$ est strictement positive. Celle selon $a_1$ vaut un. Cette différence explique pourquoi la positivité au sens large est exactement celle dont on a besoin à la fin du problème.
