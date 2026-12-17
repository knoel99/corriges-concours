# Centrale-Supélec PSI — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Analyse combinatoire de différents modèles d'urne » comporte 39 questions en cinq parties. La partie I établit deux développements en série entière. La partie II détermine directement la loi du nombre de boules blanches dans une urne de Pólya particulière. La partie III construit une série génératrice qui dénombre les issues de toute urne équilibrée. Les parties IV et V l'appliquent respectivement au renforcement de la couleur tirée et au renforcement de la couleur opposée. Ce dernier modèle conduit au dénombrement des permutations selon leur nombre de montées.

## Partie I — Résultats préliminaires

**I.A — Développement de la puissance réelle**

### Q1
#### Solution

Avec la définition de la puissance réelle par le logarithme, le domaine est **$D=]-\infty,1[$**. Sur cet intervalle, $f_\alpha(x)=\exp(-\alpha\ln(1-x))$ est de classe $C^1$ et sa dérivée vaut $\alpha(1-x)^{-\alpha-1}$. Ainsi,
$$\boxed{(1-x)f_\alpha'(x)=\alpha f_\alpha(x)}$$
avec $f_\alpha(0)=1$. Il s'agit du domaine commun à tous les exposants ; pour certains exposants particuliers, la fonction se prolonge, notamment en un polynôme lorsque $-\alpha\in\mathbb N$.

### Q2
#### Solution

Si $A$ et $B$ sont continues sur un intervalle $I$, alors, pour tout $x_0\in I$ et tout $y_0\in\mathbb R$, l'équation $y'=Ay+B$ admet une unique solution de classe $C^1$ sur $I$ telle que $y(x_0)=y_0$.

Posons $c_n=L_n(\alpha)/n!$. On a $c_0=1$ et
$$(n+1)c_{n+1}=(n+\alpha)c_n.$$
Si $\alpha$ est un entier négatif ou nul, la suite est nulle à partir d'un certain rang. Sinon, $|c_{n+1}/c_n|\to1$. Dans les deux cas, $S(x)=\sum_{n\ge0}c_nx^n$ converge pour $|x|<1$. Par dérivation terme à terme,
$$
\begin{aligned}
S'(x)&=\sum_{n\ge0}(n+\alpha)c_nx^n\\
&=xS'(x)+\alpha S(x).
\end{aligned}
$$
Comme $S(0)=1$ et que $x\mapsto\alpha/(1-x)$ est continue sur $]-1,1[$, l'unicité du problème de Cauchy donne
$$\boxed{f_\alpha(x)=\sum_{n=0}^{\infty}L_n(\alpha)\frac{x^n}{n!}\qquad (|x|<1).}$$

### Q3
#### Solution

Le produit de Cauchy des séries entières $\sum a_nx^n$ et $\sum b_nx^n$ est la série $\sum c_nx^n$ de coefficients
$$\boxed{c_n=\sum_{k=0}^n a_k b_{n-k}.}$$
Si les séries initiales ont pour rayons $R_1$ et $R_2$, celle du produit a un rayon au moins égal à $\min(R_1,R_2)$. Pour $|x|<\min(R_1,R_2)$, elle converge absolument et sa somme est le produit des deux sommes.

### Q4
#### Solution

Sur $]-1,1[$, on a $f_{\alpha+\beta}=f_\alpha f_\beta$. Par Q2, Q3 et unicité des coefficients d'une série entière,
$$\frac{L_n(\alpha+\beta)}{n!}=\sum_{k=0}^n\frac{L_k(\alpha)}{k!}\frac{L_{n-k}(\beta)}{(n-k)!}.$$
Par conséquent,
$$\boxed{L_n(\alpha+\beta)=\sum_{k=0}^n\binom nk L_k(\alpha)L_{n-k}(\beta).}$$

**I.B — Séries des puissances d'entiers**

### Q5
#### Solution

Pour $|x|<1$, la somme géométrique privée de son terme constant est
$$\boxed{\sum_{p=1}^\infty x^p=\frac{x}{1-x}.}$$
Sa dérivée, obtenue terme à terme à l'intérieur du rayon de convergence, est
$$\boxed{\sum_{p=1}^\infty p x^{p-1}=\frac{1}{(1-x)^2}.}$$

### Q6
#### Solution

Posons $S_n(x)=\sum_{p\ge1}p^n x^p$. Ces séries ont pour rayon $1$ par le critère de d'Alembert. La Q5 donne $R_1=X$. Supposons $S_n(x)=R_n(x)/(1-x)^{n+1}$ avec $\deg R_n\le n$. Comme $S_{n+1}(x)=xS_n'(x)$, on obtient la représentation voulue au rang suivant avec
$$\boxed{R_{n+1}(X)=X\bigl((1-X)R_n'(X)+(n+1)R_n(X)\bigr).}$$
Ce polynôme est de degré au plus $n+1$, d'où l'existence par récurrence. Deux numérateurs convenables prennent les mêmes valeurs sur $]-1,1[$ après multiplication par $(1-x)^{n+1}$ ; ils sont donc identiques. **Le polynôme est unique à chaque rang.**

## Partie II — Un modèle particulier d'urne de Pólya

### Q7
#### Solution

Après $j$ tirages, le total est $j+2$. Si l'urne contient alors $i$ boules blanches, leur nombre augmente de un avec probabilité $i/(j+2)$ et reste inchangé sinon. Le premier tirage donne donc les masses $(1,1)/2$. Au deuxième, les masses, dans l'ordre croissant des valeurs, sont $(2,1+1,2)/6$ ; au troisième, elles sont $(3,1+2,2+1,3)/12$. D'où :

| Variable | Loi | Fonction génératrice |
|---|---|---|
| $X_1$ | uniforme sur $\{1,2\}$ | $g_1(t)=(t+t^2)/2$ |
| $X_2$ | uniforme sur $\{1,2,3\}$ | $g_2(t)=(t+t^2+t^3)/3$ |
| $X_3$ | uniforme sur $\{1,2,3,4\}$ | $g_3(t)=(t+t^2+t^3+t^4)/4$ |

### Q8
#### Solution

Notons $p_{n,k}=\mathbb P(X_n=k)$, nul hors des valeurs possibles. Avant le tirage $n$, l'urne contient $n+1$ boules. Pour terminer avec $k$ blanches, il faut soit partir de $k-1$ blanches et tirer blanc, soit partir de $k$ blanches et tirer noir. La formule des probabilités totales donne
$$\boxed{p_{n,k}=\frac{k-1}{n+1}p_{n-1,k-1}+\frac{n+1-k}{n+1}p_{n-1,k}.}$$

### Q9
#### Solution

Multiplions la relation de Q8 par $(n+1)t^k$ et sommons sur $k\ge1$. La première somme du membre de droite vaut $t^2g_{n-1}'(t)$ après le changement d'indice $j=k-1$. La seconde vaut $(n+1)g_{n-1}(t)-tg_{n-1}'(t)$. Ainsi, pour tout réel $t$,
$$\boxed{g_n(t)=g_{n-1}(t)+\frac{t^2-t}{n+1}g_{n-1}'(t).}$$

### Q10
#### Solution

On a $g_0(t)=t$. Si $g_{n-1}(t)=\frac1n\sum_{j=1}^nt^j$, la Q9 donne
$$n(n+1)g_n(t)=(n+1)\sum_{j=1}^nt^j+\sum_{j=1}^nj(t^{j+1}-t^j).$$
Pour $1\le k\le n$, le coefficient de $t^k$ à droite est $(n+1)-k+(k-1)=n$. Celui de $t^{n+1}$ est également $n$. Par récurrence,
$$\boxed{g_n(t)=\frac1{n+1}\sum_{k=1}^{n+1}t^k.}$$

### Q11
#### Solution

Les coefficients de $g_n$ donnent **la loi uniforme sur $\{1,\ldots,n+1\}$**. Sa moyenne est
$$\boxed{\mathbb E(X_n)=\frac{1}{n+1}\sum_{k=1}^{n+1}k=\frac{n+2}{2}.}$$

## Partie III — Modèle général d'urne équilibrée

### Q12
#### Solution

Le premier tirage est $B_0$ et fait entrer $N_0$. Au deuxième tirage, $B_0$ fait entrer $N_1$, tandis que $N_0$ fait entrer $B_1$. La liste exhaustive est donc :

| Nombre final de blanches | Issues |
|---|---|
| $1$ | $(B_0,B_0,B_0)$ |
| $2$ | $(B_0,B_0,N_0)$, $(B_0,B_0,N_1)$, $(B_0,N_0,B_0)$, $(B_0,N_0,B_1)$ |
| $3$ | $(B_0,N_0,N_0)$ |

Chaque issue a pour probabilité $1/(1\cdot2\cdot3)$. Ainsi,
$$\boxed{\bigl(\mathbb P(X_3=j)\bigr)_{1\le j\le3}=\tfrac16(1,4,1).}$$

### Q13
#### Solution

Le nombre total de boules est $4$ après trois tirages. Chaque issue ayant $j$ blanches contribue donc pour $u^jv^{4-j}$. D'après la liste de Q12,
$$\boxed{P_3(u,v)=uv^3+4u^2v^2+u^3v.}$$

### Q14
#### Solution

Posons $T=a_0+b_0$, supposé strictement positif pour que le premier tirage soit possible. Après $j$ tirages, le total est $T_j=T+sj$, quelle que soit l'issue. Chaque historique de longueur $j$ a donc exactement $T_j$ prolongements. En notant $M_n=\operatorname{card}(\Omega_n)$ et $M_0=1$, il vient
$$M_n=\prod_{j=0}^{n-1}(T+sj).$$
Pour $s>0$, on factorise $s$ dans chacun des $n$ facteurs :
$$\boxed{M_n=s^nL_n(T/s).}$$
Si $s=0$, le produit donne directement **$M_n=T^n$**.

### Q15
#### Solution

La probabilité conditionnelle de tirer une boule numérotée spécifiée, sachant l'historique des $j$ premiers tirages où elle est présente, vaut $1/T_j$. La probabilité de toute issue de $\Omega_n$ est donc $\prod_{j=0}^{n-1}1/T_j=1/M_n$. Par réunion disjointe des issues favorables,
$$\boxed{\mathbb P(X_n=k)=\frac{\operatorname{card}\{\omega\in\Omega_n:b(\omega)=k\}}{M_n}.}$$

### Q16
#### Solution

En regroupant les issues selon $b(\omega)$, la Q15 donne
$$\boxed{g_n(t)=\frac{P_n(t,1)}{M_n}.}$$
Puisque $g_n$ est un polynôme, $g_n'(1)=\sum_k k\mathbb P(X_n=k)$. Ainsi,
$$\boxed{\mathbb E(X_n)=\frac{\partial_uP_n(1,1)}{M_n}.}$$

### Q17
#### Solution

Un historique de composition finale $(i,j)$ a $i$ prolongements blancs, de poids $u^{i+a}v^{j+b}$, et $j$ prolongements noirs, de poids $u^{i+c}v^{j+d}$. Leur somme est obtenue en appliquant à $u^iv^j$ l'opérateur
$$\mathcal D=u^{a+1}v^b\partial_u+u^cv^{d+1}\partial_v.$$
En sommant sur les historiques, y compris l'historique vide au rang zéro, on trouve
$$\boxed{P_{n+1}=\mathcal D P_n.}$$

### Q18
#### Solution

Chaque monôme de $P_n$ a pour degré total $T_n$. Sur $]0,2[^2$, on a donc $0\le P_n(u,v)\le M_n2^{T_n}$. Posons $C_n=M_n2^{T_n}/n!$. Alors
$$\frac{C_{n+1}}{C_n}=2^s\frac{T+sn}{n+1}\longrightarrow 2^s s.$$
Pour $s>0$, **$\rho=1/(2^s s)$ convient** : pour $|x|<\rho$, la série $\sum C_n|x|^n$ converge et majore absolument celle de $H$. Si $s=0$, tout $\rho>0$ convient.

### Q19
#### Solution

À $u,v$ fixés dans $]0,2[$, la série entière en $x$ de Q18 est de rayon au moins $\rho$. On peut donc la dériver terme à terme sur $]-\rho,\rho[$, d'où, après décalage d'indice,
$$\boxed{\partial_x H(x,u,v)=\sum_{n=0}^{\infty}P_{n+1}(u,v)\frac{x^n}{n!}.}$$

### Q20
#### Solution

La dérivée en $u$ d'un monôme de degré total $T_n$ est nulle ou est majorée en valeur absolue, sur $]0,2[^2$, par $T_n2^{T_n-1}$. Pour $|x|\le r<\rho$, il en résulte
$$\left|\partial_uP_n(u,v)\frac{x^n}{n!}\right|\le \frac{T_n}{2}C_nr^n.$$
La série majorante converge, par le même critère qu'en Q18 puisque $T_{n+1}/T_n\to1$. La série des dérivées converge donc normalement ; la série initiale converge par Q18 et ses termes sont de classe $C^1$ en $u$. Le théorème de dérivation des séries de fonctions, appliqué à $x,v$ fixés, donne sur $D_\rho$
$$\boxed{\partial_uH(x,u,v)=\sum_{n=0}^{\infty}\partial_uP_n(u,v)\frac{x^n}{n!}.}$$

### Q21
#### Solution

En $x=0$, il ne reste que $P_0$, donc **$H(0,u,v)=u^{a_0}v^{b_0}$**. En sommant la récurrence de Q17 avec les poids $x^n/n!$, les dérivations justifiées en Q19 et Q20 et celle admise en $v$ donnent
$$\boxed{\partial_xH=u^{a+1}v^b\partial_uH+u^cv^{d+1}\partial_vH.}$$

## Partie IV — Modèle général d'une urne de Pólya

On garde $T=a_0+b_0>0$. Dans les formules comportant une division par $a$, on suppose $a>0$ et on pose $\alpha=a_0/a$, $\beta=b_0/a$, $\gamma=T/a$.

### Q22
#### Solution

Prenons $\rho=1/(a2^a)$. Sur $D_\rho$, les deux nombres $axu^a$ et $axv^a$ ont une valeur absolue strictement inférieure à $1$. En particulier, $D_\rho\subset U$. On développe les deux facteurs de $G$ par Q2 et on forme leur produit de Cauchy. Le coefficient de $x^n/n!$ est
$$\boxed{Q_n(u,v)=a^n\sum_{k=0}^n\binom nk L_k(\alpha)L_{n-k}(\beta)\,u^{a_0+ak}v^{b_0+a(n-k)}.}$$
C'est un polynôme de degré total $T+an$, et **$G(x,u,v)=\sum_{n\ge0}Q_n(u,v)x^n/n!$** sur $D_\rho$.

### Q23
#### Solution

Pour $u,v$ fixés, on est à l'intérieur du rayon de la série entière de Q22 ; par conséquent,
$$\boxed{\partial_xG(x,u,v)=\sum_{n=0}^\infty Q_{n+1}(u,v)\frac{x^n}{n!}.}$$
La série à dériver à ce stade est celle de $G$ ; son identification avec celle de $H$, mentionnée dans le libellé, résulte de Q25.

### Q24
#### Solution

Les coefficients des monômes de $Q_n$ sont positifs ou nuls. Par Q4 leur somme $Q_n(1,1)$ vaut $a^nL_n(\gamma)=M_n$. Leur degré total étant $T_n=T+an$, il vient
$$|\partial_uQ_n(u,v)|\le T_n2^{T_n-1}M_n\qquad(0<u,v<2).$$
C'est la majoration de Q20 avec $s=a$. Elle donne la convergence normale de la série des dérivées pondérées par $x^n/n!$ pour $|x|\le r<\rho$. La série initiale convergeant par Q22, on peut dériver terme à terme :
$$\boxed{\partial_uG(x,u,v)=\sum_{n=0}^\infty\partial_u Q_n(u,v)\frac{x^n}{n!}.}$$
Comme en Q23, la mention de $H$ s'interprète après Q25.

### Q25
#### Solution

Injectons les séries dérivées dans l'équation (IV.1) admise pour $G$. Par unicité des coefficients en $x$ à $u,v$ fixés,
$$Q_{n+1}=u^{a+1}\partial_uQ_n+v^{a+1}\partial_vQ_n.$$
Cette égalité sur $]0,2[^2$ est une identité polynomiale : on peut fixer successivement chacune des variables et utiliser l'unicité en une variable. Or $Q_0=P_0$ et la récurrence est celle de Q17 pour $b=c=0$ et $d=a$. Par récurrence puis sommation,
$$\boxed{P_n=Q_n\quad(n\ge0)}$$
et **$H=G$ sur $D_\rho$**.

### Q26
#### Solution

D'après Q16, il faut diviser $Q_n(t,1)$ par $M_n=a^nL_n(\gamma)$. Les puissances $a_0+ak$ de $t$ sont distinctes. Pour $0\le k\le n$, leur coefficient donne
$$\boxed{\mathbb P(X_n=a_0+ak)=\binom nk\frac{L_k(\alpha)L_{n-k}(\beta)}{L_n(\alpha+\beta)}.}$$
La probabilité est nulle hors de ces valeurs.

### Q27
#### Solution

Dans le modèle de la partie II, $a_0=b_0=a=1$. On a $L_j(1)=j!$ et $L_n(2)=(n+1)!$. La Q26 donne donc $\mathbb P(X_n=1+k)=1/(n+1)$ pour $0\le k\le n$. D'où
$$\boxed{g_n(t)=\frac1{n+1}\sum_{j=1}^{n+1}t^j.}$$

### Q28
#### Solution

On a $H(x,1,1)=(1-ax)^{-\gamma}$. En dérivant l'expression de $G=H$ en $u$ puis en évaluant en $(u,v)=(1,1)$, on obtient
$$
\begin{aligned}
\partial_uH(x,1,1)&=a_0(1-ax)^{-\gamma-1}\\
&=\frac{a_0}{T}\partial_xH(x,1,1).
\end{aligned}
$$
En comparant les coefficients de $x^n/n!$ par Q19 et Q20, on trouve $\partial_uP_n(1,1)=a_0M_{n+1}/T$. Les Q14 et Q16 donnent alors
$$\boxed{\mathbb E(X_n)=\frac{a_0}{a_0+b_0}(a_0+b_0+an).}$$
Pour $a=0$, l'urne reste inchangée : l'espérance vaut $a_0$, en accord avec cette dernière formule.

## Partie V — Urne de Friedman et montées de permutations

**V.A — Loi du nombre de boules blanches**

### Q29
#### Solution

Posons $z=u/v\in]0,1[$. Pour $n\ge1$, la Q6 donne
$$
\begin{aligned}
(v-u)^{n+1}\sum_{p=1}^\infty p^nz^p
&=v^{n+1}R_n(u/v)\\
&=\sum_{j=0}^n r_{n,j}u^jv^{n+1-j},
\end{aligned}
$$
où $R_n(X)=\sum_{j=0}^n r_{n,j}X^j$. **C'est un polynôme homogène de degré $n+1$.** Pour $n=0$, la somme vaut $(v-u)z/(1-z)=u$ par Q5, également polynomiale.

### Q30
#### Solution

La queue de série s'écrit
$$t^{n+1}(1-t)^{n+1}\sum_{j=0}^\infty(n+1+j)^nt^j.$$
La dernière série est bornée en valeur absolue pour $|t|\le1/2$ par la somme convergente $\sum_{j\ge0}(n+1+j)^n2^{-j}$. Le facteur $(1-t)^{n+1}$ étant borné près de zéro, **la queue est $O(t^{n+1})$ en $0^+$**.

### Q31
#### Solution

À $O(t^{n+1})$ près, on peut ne garder que $1\le p\le n$ dans l'expression de $g_n$. Dans le produit de $\sum_{p=1}^np^nt^p$ par $(1-t)^{n+1}$, les termes de degré $m\le n$ correspondent à $p+k=m$, avec $0\le k\le m-1$. Le binôme donne donc
$$\boxed{g_n(t)=\frac1{n!}\sum_{m=1}^n\left(\sum_{k=0}^{m-1}(-1)^k\binom{n+1}{k}(m-k)^n\right)t^m+O(t^{n+1}).}$$
Obtenu pour $t\to0^+$, ce développement vaut en $0$ puisque $g_n$ est un polynôme.

### Q32
#### Solution

Dans $g_n$, le coefficient de $t^m$ est la probabilité cherchée. Par Q31, pour $1\le m\le n$,
$$\boxed{\mathbb P(X_n=m)=\frac1{n!}\sum_{k=0}^{m-1}(-1)^k\binom{n+1}{k}(m-k)^n.}$$
Ces valeurs couvrent toute la loi : le premier tirage laisse une seule blanche, puis chaque tirage en ajoute au plus une.

**V.B — Montées d'une permutation**

### Q33
#### Solution

Seul le couple $(u_i,u_{i+1})$ est remplacé, par une montée de $u_i$ à $a$ suivie d'une descente de $a$ à $u_{i+1}$. Ainsi :

- **Insertion dans une montée :** nombre de montées inchangé, une descente de plus.
- **Insertion dans une descente :** une montée de plus, nombre de descentes inchangé.

### Q34
#### Solution

| Nombre de montées | Permutations de $S_3$ | Effectif |
|---|---|---|
| $0$ | $(3,2,1)$ | $1$ |
| $1$ | $(1,3,2)$, $(2,1,3)$, $(2,3,1)$, $(3,1,2)$ | $4$ |
| $2$ | $(1,2,3)$ | $1$ |

Les autres effectifs sont nuls. Comme $P_3(X,1)=X+4X^2+X^3$, **l'effectif pour $m$ montées est le coefficient de $X^{m+1}$**, pour $0\le m\le2$.

### Q35
#### Solution

La seule permutation sans montée est la suite décroissante $(n,\ldots,1)$ et la seule à $n-1$ montées est la suite croissante $(1,\ldots,n)$. Il n'existe que $n-1$ couples consécutifs. Ainsi, **$A_{n,0}=A_{n,n-1}=1$ et $A_{n,m}=0$ pour $m\ge n$**.

### Q36
#### Solution

| Tirage | Suite après l'étape |
|---|---|
| $B_0$ | $(0,1,0)$ |
| $B_0$ | $(0,2,1,0)$ |
| $N_1$ | $(0,2,1,3,0)$ |
| $N_0$ | $(0,2,4,1,3,0)$ |
| $B_2$ | $(0,2,4,1,5,3,0)$ |

En supprimant les deux zéros, on trouve **$\sigma(\omega)=(2,4,1,5,3)$**.

### Q37
#### Solution

On encadre la permutation de deux zéros et on retire les maxima successifs. Le couple rétabli à chaque suppression donne la couleur et son rang, de gauche à droite parmi les couples de même sens, donne le numéro augmenté de un.

| Maximum retiré | Couple rétabli | Rang dans son sens | Tirage |
|---|---|---|---|
| $7$ | $0<1$ | $1$ | $B_0$ |
| $6$ | $3<5$ | $3$ | $B_2$ |
| $5$ | $3<4$ | $3$ | $B_2$ |
| $4$ | $3>2$ | $1$ | $N_0$ |
| $3$ | $1<2$ | $2$ | $B_1$ |
| $2$ | $1>0$ | $1$ | $N_0$ |

En rétablissant l'ordre chronologique et le premier tirage imposé,
$$\boxed{\omega=(B_0,N_0,B_1,N_0,B_2,B_2,B_0).}$$

### Q38
#### Solution

Après le premier tirage, la suite encadrée a une montée et une descente ; l'urne a une blanche et une noire. Un tirage blanc insère le maximum dans une montée : par Q33, il ajoute une descente, de même que l'urne gagne une noire. Un tirage noir ajoute de même une montée et une blanche. Par récurrence, les nombres de montées et de descentes de la suite encadrée sont les nombres de blanches et de noires. Supprimer les deux zéros enlève une montée initiale et une descente finale. Ainsi,
$$\boxed{X_n(\omega)=1+\text{nombre de montées de }\sigma(\omega).}$$

### Q39
#### Solution

Par la bijection admise, $A_{n,m}$ est le nombre d'issues donnant $m+1$ boules blanches. Les $n!$ issues étant équiprobables, $A_{n,m}=n!\,\mathbb P(X_n=m+1)$. D'après Q32, pour $n\ge2$ et $0\le m\le n-1$,
$$\boxed{A_{n,m}=\sum_{k=0}^{m}(-1)^k\binom{n+1}{k}(m+1-k)^n.}$$

## Bilan

L'équilibre rend le nombre de prolongements d'un historique déterministe, et les historiques numérotés équiprobables. Les polynômes $P_n$ donnent ainsi la loi par normalisation. Pour l'urne de Pólya, la proportion moyenne de blanches reste celle de l'urne initiale. Pour l'urne de Friedman étudiée, le nombre de blanches diminué de un a la loi du nombre de montées d'une permutation uniforme.
