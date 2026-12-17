# Centrale-Supélec MP — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50856fbc974ee3493dc2631a63e9f2457ce34fdb#diff-dfcff4eae4addca26a33a47e489d9b50846ed518a33c3cc6e253e693fcb43f92) |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures, comporte 34 questions. La partie I contrôle les dérivées d’une fonction à partir de sa dérivée d’ordre $K$ et de ses valeurs en $K$ points. La partie II en déduit un théorème de dérivation des séries de fonctions. La partie III établit la convergence presque sûre d’une série de Rademacher à coefficients de carrés sommables. La partie IV combine ces résultats pour dériver des séries aléatoires de fonctions.

On note $\|u\|_I=\sup_{x\in I}|u(x)|$ sur un segment $I$, et $\|u\|_\infty$ lorsque $I=[0,1]$.

## Partie I — Inégalités d’interpolation des dérivées

**I.A – Cas particulier $K=1$**

### Q1
#### Solution

Pour tout $x\in[0,1]$, l’inégalité des accroissements finis donne
$$|f(x)-f(x_1)|\le |x-x_1|\,\|f'\|_\infty.$$
Comme $|x-x_1|\le 1$, l’inégalité triangulaire puis le passage au supremum donnent
$$\boxed{\|f\|_\infty\le \|f'\|_\infty+|f(x_1)|}.$$

### Q2
#### Solution

Pour $f$ constante égale à $1$, l’inégalité (I.2) imposerait $1\le C$, puisque $f'=0$. **Elle est donc fausse pour tout $C\in]0,1[$.**

**I.B – Cas particulier $K=2$**

### Q3
#### Solution

Posons $d=x_2-x_1$. Par le théorème des accroissements finis, il existe $c\in]x_1,x_2[$ tel que $f'(c)=(f(x_2)-f(x_1))/d$. L’inégalité des accroissements finis appliquée à $f'$ donne $|f'(x)-f'(c)|\le |x-c|\,\|f''\|_\infty$. Comme $|x-c|\le1$,
$$\boxed{\left|f'(x)-\frac{f(x_2)-f(x_1)}{x_2-x_1}\right|\le\|f''\|_\infty}.$$

### Q4
#### Solution

Posons $M=|f(x_1)|+|f(x_2)|$. La pente de la sécante est de valeur absolue au plus $M/d$. Par Q3 et l’inégalité triangulaire, puis en prenant le supremum,
$$\boxed{\|f'\|_\infty\le\|f''\|_\infty+\frac{M}{d}}.$$

### Q5
#### Solution

D’après Q1, $\|f\|_\infty\le\|f'\|_\infty+|f(x_1)|$. En appliquant Q4 et en majorant $|f(x_1)|$ par $M$, il vient
$$\|f\|_\infty\le \|f''\|_\infty+(1+d^{-1})M.$$
Le membre de droite majore aussi $\|f'\|_\infty$ par Q4. Ainsi **(I.3) est vérifiée** avec
$$\boxed{C=1+\frac{1}{x_2-x_1}}.$$

**I.C – Cas général par interpolation de Lagrange**

### Q6
#### Solution

L’évaluation en chaque $x_\ell$ est linéaire, donc $\Psi$ est linéaire. Un polynôme de son noyau possède $K$ racines distinctes et est de degré au plus $K-1$ s’il est non nul : il est donc nul. L’application est injective entre deux espaces de dimension $K$, donc **$\Psi$ est un isomorphisme**.

### Q7
#### Solution

Si $e_j$ est le $j$-ième vecteur de la base canonique de $\mathbb R^K$, posons $L_j=\Psi^{-1}(e_j)$. Alors $L_j(x_\ell)=\delta_{j\ell}$. Le polynôme
$$\boxed{P=\sum_{j=1}^K f(x_j)L_j}$$
vérifie donc $P(x_\ell)=f(x_\ell)$ pour chaque $\ell$. Il est unique dans $\mathbb R_{K-1}[X]$ par Q6.

### Q8
#### Solution

Posons $h=f-P$. Pour $k=0$, les $K$ nœuds sont des zéros de $h$. Si $h^{(k)}$ possède $K-k\ge2$ zéros distincts, le théorème de Rolle appliqué entre deux zéros consécutifs en fournit au moins $K-k-1$ distincts pour $h^{(k+1)}$. Par récurrence, **$f^{(k)}-P^{(k)}$ possède au moins $K-k$ zéros distincts pour $0\le k<K$.**

### Q9
#### Solution

Pour $0\le k<K$, choisissons par Q8 un zéro $z_k$ de $h^{(k)}$. L’inégalité des accroissements finis donne
$$|h^{(k)}(x)|\le |x-z_k|\,\|h^{(k+1)}\|_\infty.$$
Le segment étant de longueur $1$, on obtient
$$\boxed{\|f^{(k)}-P^{(k)}\|_\infty\le\|f^{(k+1)}-P^{(k+1)}\|_\infty}.$$

### Q10
#### Solution

En itérant Q9 et en utilisant $P^{(K)}=0$, on obtient $\|f^{(k)}-P^{(k)}\|_\infty\le\|f^{(K)}\|_\infty$. Posons
$$C=\max_{\substack{1\le j\le K\\0\le k<K}}\|L_j^{(k)}\|_\infty.$$
Ce maximum est fini par continuité, et au moins égal à $1$ car $L_j(x_j)=1$. Par Q7, $\|P^{(k)}\|_\infty\le C\sum_{j=1}^K|f(x_j)|$. L’inégalité triangulaire donne donc
$$\boxed{\max_{0\le k<K}\|f^{(k)}\|_\infty\le \|f^{(K)}\|_\infty+C\sum_{j=1}^K|f(x_j)|}.$$
La constante ne dépend que des nœuds.

## Partie II — Dérivation $\mathcal C^K$ pour les séries de fonctions

**II.A – Énoncé général**

### Q11
#### Solution

Pour $0\le k<K$, l’inégalité de Q10 appliquée à chaque $f_n$ donne
$$\sum_{n\ge0}\|f_n^{(k)}\|_\infty
\le\sum_{n\ge0}\|f_n^{(K)}\|_\infty+C\sum_{\ell=1}^K\sum_{n\ge0}|f_n(x_\ell)|.$$
Le premier terme est fini par (H1), le second par (H2). **La série $\sum f_n^{(k)}$ converge normalement sur $[0,1]$.**

### Q12
#### Solution

Notons $d=b-a$, $\sigma(t)=a+dt$ et $g_n=f_n\circ\sigma$. Pour $0\le k\le K$, la dérivation composée et la surjectivité de $\sigma$ donnent
$$\|g_n^{(k)}\|_\infty=d^k\|f_n^{(k)}\|_{[a,b]}.$$
Les $g_n$ vérifient (H1) par cette égalité à l’ordre $K$, et (H2) aux nœuds $t_\ell=(x_\ell-a)/d$ car $g_n(t_\ell)=f_n(x_\ell)$. Par Q11, puis division par $d^k>0$,
$$\boxed{\sum_{n\ge0}\|f_n^{(k)}\|_{[a,b]}<\infty\qquad(0\le k<K)}.$$

### Q13
#### Solution

Pour tout $k\le K$, la convergence normale entraîne la convergence uniforme ; la somme $F_k$ est continue. Pour $0\le k<K$, en intégrant terme à terme la série uniformément convergente de somme $F_{k+1}$, on obtient
$$F_k(x)-F_k(a)=\int_a^x F_{k+1}(t)\,\mathrm dt.$$
Ainsi $F_k$ est de classe $\mathcal C^1$ et $F_k'=F_{k+1}$. Par itération, **$F_0$ est de classe $\mathcal C^K$ sur $[a,b]$** et
$$\boxed{F_0^{(k)}=F_k\qquad(1\le k\le K)}.$$

**II.B – Application sur un exemple**

### Q14
#### Solution

Posons $r_n(t)=(-1)^n2^{-nt^2}$ et
$$u_n(x)=\int_1^x(x-t)r_n(t)\,\mathrm dt.$$
On a $u_n(1)=0$. En écrivant $u_n(x)=x\int_1^x r_n(t)\,\mathrm dt-\int_1^x t r_n(t)\,\mathrm dt$, le théorème fondamental de l’analyse donne $u_n'(x)=\int_1^x r_n(t)\,\mathrm dt$, puis $u_n''=r_n$. La fonction
$$\boxed{f_n(x)=u_n(x)-(x-1)u_n(2)}$$
est de classe $\mathcal C^2$ sur $]0,+\infty[$, de dérivée seconde $r_n$, et s’annule en $1$ et en $2$. Deux solutions diffèrent d’une fonction affine nulle en ces deux points, donc sont égales.

### Q15
#### Solution

Soit $[u,v]\subset]0,+\infty[$. Posons $\alpha=\min(u,1)$ et $\beta=\max(v,2)$. Le segment $J=[\alpha,\beta]$ contient $1$, $2$ et $[u,v]$. Comme $\alpha>0$,
$$\|f_n''\|_J=2^{-n\alpha^2}$$
est le terme général d’une série géométrique convergente. Les séries des valeurs aux deux nœuds sont nulles terme à terme. Les questions Q12 et Q13 s’appliquent sur $J$ à l’ordre $2$. Par restriction, **$\sum_{n\ge1}f_n$ converge normalement sur tout segment de $]0,+\infty[$ et sa somme $F$ y est localement, donc partout, de classe $\mathcal C^2$.**

### Q16
#### Solution

Pour $x>0$, posons $r=2^{-x^2}\in]0,1[$. Par Q13 et Q15, $F''(x)$ est la somme de la série géométrique $\sum_{n\ge1}(-r)^n$. Sa somme est $-r/(1+r)$, soit
$$\boxed{F''(x)=-\frac{1}{1+2^{x^2}}}.$$

### Q17
#### Solution

Sur $I=[1,2]$, Q16 donne $\|F''\|_I=1/3$. Comme $F(1)=F(2)=0$, Rolle fournit $c\in]1,2[$ tel que $F'(c)=0$. Les accroissements finis entre $c$ et $x$ donnent $\|F'\|_I\le\|F''\|_I$, puisque $I$ est de longueur $1$. En repartant de $F(1)=0$, on obtient
$$\boxed{|F(x)|\le (x-1)\|F'\|_I\le \tfrac13\qquad(1\le x\le2)}.$$

## Partie III — Convergence d’une série aléatoire de Rademacher

Dans un bloc d’indice $j$, on abrège $\phi(j)$ en $p$, $\phi(j+1)$ en $q$ et $2^{-j}$ en $t$.

**III.A – Construction de la suite $(\phi(j))_{j\in\mathbb N}$ et majoration de $\mathbb P(A_j)$**

### Q18
#### Solution

Le reste $R_N=\sum_{n>N}a_n^2$ tend vers $0$. Choisissons $\phi(0)$ tel que $R_{\phi(0)}\le1$. Une fois $\phi(j)$ choisi, il existe $\phi(j+1)>\phi(j)$ tel que $R_{\phi(j+1)}\le8^{-(j+1)}$. On construit ainsi **une suite strictement croissante vérifiant $R_{\phi(j)}\le8^{-j}$ pour tout $j$.**

### Q19
#### Solution

Le bloc $S_q-S_p$ est la somme des $a_n X_n$ pour $p<n\le q$. Chaque $X_n$ est centrée et de variance $1$. Par linéarité de l’espérance, puis par indépendance des termes pour la variance,
$$\mathbb E(S_q-S_p)=0,$$
$$\boxed{\operatorname{Var}(S_q-S_p)=\sum_{n=p+1}^q a_n^2}.$$

### Q20
#### Solution

La variance de Q19 est majorée par $R_p\le8^{-j}$. L’inégalité de Bienaymé–Tchebychev appliquée au bloc centré donne $\mathbb P(A_j)\le 8^{-j}/t^2$. Puisque $t=2^{-j}$,
$$\boxed{\mathbb P(A_j)\le 2^{-j}}.$$

**III.B – Inégalité maximale de Lévy $\mathbb P(B_j)\le 2\mathbb P(A_j)$**

### Q21
#### Solution

Sur $B_j$, l’ensemble des indices $n$ du bloc tels que $|S_n-S_p|>t$ est fini et non vide. Son plus petit élément $m$ est l’unique indice tel que $B_{j,m}$ se réalise. Réciproquement, chaque $B_{j,m}$ entraîne $B_j$. Il s’agit donc de la réunion disjointe
$$\boxed{B_j=\bigsqcup_{m=p+1}^q B_{j,m}}.$$

### Q22
#### Solution

L’indice $q$ est pris en compte dans le maximum définissant $B_j$, donc $A_j\subset B_j$. En intersectant la réunion disjointe de Q21 avec $A_j$, on obtient
$$\boxed{\mathbb P(A_j)=\sum_{m=p+1}^q\mathbb P(A_j\cap B_{j,m})}.$$

### Q23
#### Solution

Notons $U_m=S_m-S_p$, $V_m=S_q-S_m$ et
$$D_m(\alpha)=B_{j,m}\cap\{|U_m+\alpha V_m|>t\}.$$
Cet événement ne dépend que des $q-p$ signes du bloc. Par indépendance, leurs $2^{q-p}$ configurations sont équiprobables. Ainsi $2^{q-p}\mathbb P(D_m(\alpha))$ compte les configurations réalisant $D_m(\alpha)$ : c’est un entier naturel.

Changer tous les signes d’indices $m+1$ à $q$ est une bijection des configurations. Elle conserve $B_{j,m}$ et $U_m$, et transforme $V_m$ en $-V_m$. Elle échange donc les configurations comptées pour $\alpha$ et pour $-\alpha$. **La fonction demandée est paire et à valeurs dans $\mathbb N$.**

### Q24
#### Solution

Sur $B_j$, choisissons le premier indice de franchissement $m$. On a $|U_m|>t$. Or
$$U_m=\tfrac12\big((U_m+V_m)+(U_m-V_m)\big).$$
Les deux termes de la demi-somme ne peuvent avoir tous deux une valeur absolue au plus $t$. **Pour l’un au moins des signes $\alpha=\pm1$, l’événement $D_m(\alpha)$ se réalise.**

### Q25
#### Solution

Le recouvrement de Q24 et la sous-additivité donnent
$$\mathbb P(B_j)\le\sum_{m=p+1}^q\big(\mathbb P(D_m(1))+\mathbb P(D_m(-1))\big).$$
Les deux probabilités sont égales par Q23. De plus $D_m(1)=A_j\cap B_{j,m}$, puisque $U_m+V_m=S_q-S_p$. Par Q22,
$$\boxed{\mathbb P(B_j)\le2\mathbb P(A_j)}.$$

**III.C – Convergence de la série aléatoire $\sum X_na_n$**

### Q26
#### Solution

Pour tout $J$, l’événement $B$ est inclus dans $\bigcup_{j\ge J}B_j$. Par Q20 et Q25,
$$\mathbb P(B)\le\sum_{j\ge J}2^{1-j}.$$
Ce reste géométrique tend vers $0$ quand $J$ tend vers l’infini. Ainsi $\boxed{\mathbb P(B)=0}$.

### Q27
#### Solution

Le complémentaire de $B$ est $\bigcup_{J\ge0}\bigcap_{j\ge J}B_j^c$. Sur $B_j^c$, tous les indices $p<n\le q$ vérifient $|S_n-S_p|\le2^{-j}$. L’événement demandé est donc exactement $B^c$, **de probabilité $1$**.

### Q28
#### Solution

Sur $B^c$, pour tout $j$ assez grand, Q27 appliquée au dernier indice du bloc donne
$$|S_{\phi(j+1)}-S_{\phi(j)}|\le 2^{-j}.$$
La série des accroissements de $S_{\phi(j)}$ est donc absolument convergente. Par télescopage, **la suite $(S_{\phi(j)})$ converge sur $B^c$, donc presque sûrement.**

### Q29
#### Solution

Sur $B^c$, notons $L$ la limite de Q28. Pour $n>\phi(0)$, choisissons $j$ tel que $\phi(j)<n\le\phi(j+1)$. Cet indice tend vers l’infini avec $n$. D’après Q27, pour tout $n$ assez grand,
$$|S_n-L|\le 2^{-j}+|S_{\phi(j)}-L|.$$
Le membre de droite tend vers $0$. Ainsi
$$\boxed{\mathbb P\!\left(\sum_{n\ge0}X_na_n\ \text{converge}\right)=1}.$$

## Partie IV — Dérivation $\mathcal C^K$ pour des séries aléatoires de fonctions

### Q30
#### Solution

Pour chaque nœud, si $\sum_n|f_n(x_\ell)|$ converge, alors $|f_n(x_\ell)|\le1$ à partir d’un certain rang. Dès ce rang, $f_n(x_\ell)^2\le |f_n(x_\ell)|$. Ainsi **(H2) implique (H2’)**. La réciproque est fausse : les fonctions constantes $f_n=1/(n+1)$ vérifient (H1) et (H2’), mais pas (H2), par divergence de la série harmonique.

### Q31
#### Solution

Pour $\ell$ fixé, (H2’) permet d’appliquer Q29 aux coefficients $a_n=f_n(x_\ell)$. La série signée converge avec probabilité $1$ en $x_\ell$. **L’intersection $E$ de ces $K$ événements a encore probabilité $1$.**

### Q32
#### Solution

Posons $R_n=f_n-P_n$. Cette fonction s’annule aux $K$ nœuds et $R_n^{(K)}=f_n^{(K)}$. Par Q10, pour $0\le k<K$,
$$\|R_n^{(k)}\|_\infty\le\|f_n^{(K)}\|_\infty.$$
Cette majoration vaut aussi à l’ordre $K$, avec égalité. Sur l’événement de probabilité $1$ où tous les $X_n$ sont de module $1$, (H1) assure ainsi la convergence normale, donc uniforme, de $\sum_n X_n R_n^{(k)}$ à tout ordre $k\le K$. Par Q13 appliquée à ces fonctions à signes fixés, **$\sum_n X_nR_n$ est de classe $\mathcal C^K$** et
$$\boxed{\left(\sum_{n\ge0}X_nR_n\right)^{(k)}=\sum_{n\ge0}X_nR_n^{(k)}\qquad(0\le k\le K)}.$$
Les propriétés demandées sont donc simultanées avec probabilité $1$.

### Q33
#### Solution

Sur $E$, notons $c_{\ell,N}=\sum_{n=0}^N X_nf_n(x_\ell)$ et $c_\ell$ sa limite. Par Q7,
$$\sum_{n=0}^N X_n P_n=\sum_{\ell=1}^K c_{\ell,N}L_\ell.$$
Posons $H=\sum_{\ell=1}^K c_\ell L_\ell$. À tout ordre $0\le k\le K$,
$$\left\|\sum_{n=0}^N X_nP_n^{(k)}-H^{(k)}\right\|_\infty
\le\sum_{\ell=1}^K |c_{\ell,N}-c_\ell|\,\|L_\ell^{(k)}\|_\infty.$$
Cette somme finie tend vers $0$. L’intersection de $E$ avec l’événement de Q32 est de probabilité $1$. Sur cette intersection, on additionne les conclusions pour $P_n$ et $R_n$. On obtient **la convergence uniforme de toutes les séries jusqu’à l’ordre $K$** et, à l’ordre $0$, **une somme de classe $\mathcal C^K$** dont les dérivées vérifient
$$\boxed{\left(\sum_{n\ge0}X_nf_n\right)^{(k)}=\sum_{n\ge0}X_nf_n^{(k)}\qquad(0\le k\le K)}.$$

### Q34
#### Solution

Prenons $\boxed{K=2}$. La fonction $h(t)=\ln(1+\sin t)$ est de classe $\mathcal C^2$ sur $[0,1]$. Pour $n\ge1$, on a $f_n(x)=h(x/n)$.

En dérivant $h'(t)=\cos t/(1+\sin t)$, on obtient $h''(t)=-1/(1+\sin t)$. La règle de dérivation en chaîne donne $f_n''(x)=n^{-2}h''(x/n)$, d’où
$$\|f_n''\|_\infty\le n^{-2}.$$
Ainsi (H1) est satisfaite. De plus, pour $0\le x\le1$,
$$0\le f_n(x)\le\sin(x/n)\le 1/n.$$
La série des carrés converge donc en tout point, en particulier aux deux nœuds $0$ et $1$. Le terme $f_0=0$ ne change rien. **Q33 s’applique à l’ordre $2$.**

## Bilan

L’interpolant porte les $K$ valeurs ponctuelles ; pour le reste, la seule dérivée d’ordre $K$ contrôle toutes les dérivées inférieures. Dans le cas déterministe, cela donne la convergence normale à chaque ordre. Dans le cas aléatoire, la convergence presque sûre des $K$ séries numériques de coefficients suffit pour obtenir la convergence uniforme et la dérivation terme à terme presque sûres.
