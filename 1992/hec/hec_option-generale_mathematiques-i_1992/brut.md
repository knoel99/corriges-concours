# HEC Option générale — Mathématiques I 1992 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pour $N\ge 1$, on cherche à calculer $\tan\theta$ à $10^{-N}$ près lorsque $0\le\theta<\pi/4$. On note $\alpha_j$ les angles élémentaires étudiés en partie I et $\theta_n$ les sommes d’angles construites en partie II. Les angles sont exprimés en radians.

La première partie construit la table des $\alpha_j$ à l’aide de l’arc tangente. La deuxième donne l’algorithme et sa garantie d’erreur. La troisième compte les opérations sur les réels, la table étant supposée connue avec la précision prévue par l’énoncé.

## Partie I — Étude des angles élémentaires

**1. Étude de la fonction tangente**

### Q1
#### Solution

**I.1(a).** Sur $]-\pi/2,\pi/2[$, on a $\tan' x=1+\tan^2 x>0$. Le quotient $\sin x/\cos x$ donne les limites aux bornes, d’où le tableau :

$$
\begin{array}{c|ccccc}
x&-\pi/2&&0&&\pi/2\\ \hline
\tan' x&&+&1&+&\\
\tan x&-\infty&\nearrow&0&\nearrow&+\infty
\end{array}
$$

La courbe est symétrique par rapport à l’origine et admet les asymptotes verticales $x=\pm\pi/2$. Comme $\tan''x=2\tan x(1+\tan^2x)$, elle est concave à gauche de $0$, convexe à droite. Les tangentes demandées sont, respectivement,

$$\boxed{y=x}$$

et, au point $(\pi/4,1)$,

$$\boxed{y=1+2(x-\pi/4)}$$

### Q2
#### Solution

**I.1(b).** Pour tout $x$ où la tangente est définie, sa périodicité permet de ramener $x$ à un représentant $r\in]-\pi/2,\pi/2[$ modulo $\pi$. Par imparité, il suffit de traiter $|r|$. Si $|r|<\pi/4$, l’algorithme s’applique ; si $|r|=\pi/4$, la tangente de $r$ vaut exactement $1$ ou $-1$.

Si $|r|>\pi/4$, on pose $u=\pi/2-|r|$. Alors $0<u<\pi/4$ et

$$\boxed{\tan x=\frac{\operatorname{sgn}(r)}{\tan u}}$$

On peut affiner la précision avant l’inversion. En effet, $t=\tan u\ge u$ car $\tan'\ge1$. Si $v$ approche $t$ avec une erreur au plus $\delta\le u/2$, alors $v\ge u/2$ et

$$\left|\frac1v-\frac1t\right|\le\frac{2\delta}{u^2}.$$

Il suffit donc de demander en outre $\delta\le 10^{-N}u^2/2$.

**2. Étude de la fonction réciproque de la fonction tangente**

### Q3
#### Solution

**I.2(a).** La continuité, la stricte croissance et les limites de Q1 montrent que **$f:x\mapsto\tan x$ est une bijection strictement croissante de $]-\pi/2,\pi/2[$ sur $\mathbb R$**. Le graphe de sa réciproque $g$ est le symétrique de celui de $f$ par rapport à $y=x$. Il est croissant, symétrique par rapport à l’origine, passe par $(0,0)$ et $(1,\pi/4)$ et possède les asymptotes horizontales $y=\pm\pi/2$.

### Q4
#### Solution

**I.2(b).** La fonction $f$ est de classe $C^1$ et sa dérivée ne s’annule pas. Le théorème de dérivation d’une fonction réciproque donne $g\in C^1(\mathbb R)$ et, puisque $\tan(g(t))=t$,

$$\boxed{g'(t)=\frac{1}{f'(g(t))}=\frac{1}{1+t^2}}$$

### Q5
#### Solution

**I.2(c).** La somme géométrique finie de raison $-t^2$ vérifie

$$(1+t^2)\sum_{j=0}^{p}(-1)^jt^{2j}=1-(-t^2)^{p+1}.$$

En divisant par $1+t^2$ puis en isolant son inverse, on obtient, pour tout réel $t$,

$$\boxed{\frac1{1+t^2}=\sum_{j=0}^{p}(-1)^jt^{2j}+(-1)^{p+1}\frac{t^{2p+2}}{1+t^2}}$$

### Q6
#### Solution

**I.2(d).** On a $1-t^2\le 1/(1+t^2)\le1$, la différence entre le terme central et le premier étant $t^4/(1+t^2)$. Comme $g(0)=0$, l’intégration de $0$ à $x\ge0$ donne

$$\boxed{x-\frac{x^3}{3}\le g(x)\le x}\tag{1}$$

### Q7
#### Solution

**I.2(e).** En intégrant l’identité de Q5 de $0$ à $x\ge0$, on trouve

$$\boxed{g(x)=\sum_{j=0}^{p}(-1)^j\frac{x^{2j+1}}{2j+1}+R_p(x)}$$

avec

$$R_p(x)=(-1)^{p+1}\int_0^x\frac{t^{2p+2}}{1+t^2}\,dt.$$

L’intégrande est compris entre $0$ et $t^{2p+2}$, donc

$$\boxed{|R_p(x)|\le\frac{x^{2p+3}}{2p+3}}\tag{2}$$

**3. Construction de la suite des angles élémentaires**

### Q8
#### Solution

**I.3(a).** Pour $0\le n\le N$, le nombre $10^{-n}$ appartient à $]0,1]$, image de $]0,\pi/4]$ par $f$. L’existence et l’unicité résultent de la bijectivité de $f$ :

$$\boxed{\alpha_n=g(10^{-n})}$$

En particulier, **$\alpha_0=\pi/4$**.

### Q9
#### Solution

**I.3(b).** Les $10^{-n}$ décroissent strictement et $g$ est strictement croissante. De plus, $\alpha_N>0$ et $\alpha_{N+1}=0$ par convention. Ainsi

$$\boxed{\alpha_0>\alpha_1>\cdots>\alpha_N>\alpha_{N+1}=0}$$

### Q10
#### Solution

**I.3(c).** Les intervalles $[\alpha_n,\alpha_{n-1}[$, pour $1\le n\le N+1$, sont deux à deux disjoints. Leur réunion est $[\alpha_{N+1},\alpha_0[=[0,\pi/4[$. **Chaque $x$ de cet intervalle vérifie donc $\alpha_n\le x<\alpha_{n-1}$ pour un unique indice $n$.**

**4. Étude de la suite des angles élémentaires**

### Q11
#### Solution

**I.4(a).** Par le changement de variable $t=10u$,

$$g(10x)=10\int_0^x\frac{du}{1+100u^2}.$$

Pour $u>0$, l’intégrande est strictement inférieur à $1/(1+u^2)$. Si $x>0$, il vient **$g(10x)<10g(x)$**. Avec $x=10^{-(n+1)}$, on en déduit

$$\boxed{\alpha_n<10\alpha_{n+1}\qquad(0\le n\le N-1)}\tag{3}$$

### Q12
#### Solution

**I.4(b).** En appliquant (1) à $x=10^{-n}$ et en factorisant le minorant, on obtient

$$\boxed{10^{-n}\left(1-\frac{1}{3\cdot10^{2n}}\right)\le\alpha_n\le 10^{-n}\qquad(0\le n\le N)}$$

### Q13
#### Solution

**I.4(c).** Prenons $N\ge n+1$ lorsque $n$ varie. L’encadrement de Q12 donne $10^n\alpha_n\to1$ et $10^{n+1}\alpha_{n+1}\to1$. Par conséquent,

$$\frac{\alpha_n}{\alpha_{n+1}}=10\,\frac{10^n\alpha_n}{10^{n+1}\alpha_{n+1}}\longrightarrow 10.$$

**Aucune constante strictement inférieure à $10$ ne convient uniformément en $n$ et $N$.**

### Q14
#### Solution

**I.4(d).** Si $1\le n\le N-1$, le facteur entre parenthèses de Q12 est au moins $299/300$, donc supérieur à $9/10$. Ainsi $\alpha_n\ge 9\cdot10^{-(n+1)}$. Or $\alpha_{n+1}\le10^{-(n+1)}$, d’où

$$\boxed{9\alpha_{n+1}\le\alpha_n}$$

### Q15
#### Solution

**I.4(e).** Q12 donne $299/3000\le\alpha_1\le1/10$. Avec les bornes usuelles $3<\pi<22/7$, on a $7\alpha_1\le7/10<3/4<\pi/4$. D’autre part,

$$\frac{\pi}{4}<\frac{11}{14}<\frac{299}{375}\le8\alpha_1.$$

Comme $\alpha_0=\pi/4$, on conclut :

$$\boxed{7\alpha_1\le\alpha_0<8\alpha_1}$$

**5. Algorithme de calcul de valeurs approchées des angles**

### Q16
#### Solution

**I.5.** Pour $1\le n\le N$, on approche $\alpha_n$ par la somme de Q7 évaluée en $10^{-n}$. Initialiser $S=0$ et $u=10^{-n}$. Pour $j$ allant de $0$ à $p$, ajouter $u/(2j+1)$ à $S$, puis remplacer $u$ par $-10^{-2n}u$. Renvoyer $S$.

D’après (2), l’erreur est au plus $10^{-n(2p+3)}/(2p+3)$. Il suffit que $2np+3n\ge K$. Puisque $3n\ge3$, le choix demandé convient :

$$\boxed{p=\max\left(0,\left\lceil\frac{K-3}{2n}\right\rceil\right)}$$

Ce calcul prépare la table ; il n’est pas répété dans l’algorithme des parties suivantes.

## Partie II — Approximation de l’angle et de sa tangente

**1. Construction de la suite $\bigl(\tan\theta_n\bigr)$**

### Q17
#### Solution

**II.1(a).** Posons $h(0)=0$ et $r_0=\theta$. Pour $n\ge1$, si $r_{n-1}\in[0,\pi/4[$, Q10 définit un unique $h(n)\in\{1,\ldots,N+1\}$ par

$$\boxed{\alpha_{h(n)}\le r_{n-1}<\alpha_{h(n)-1}}$$

Posons $r_n=r_{n-1}-\alpha_{h(n)}$. Alors $0\le r_n\le r_{n-1}<\pi/4$, ce qui autorise l’itération. Comme $r_{n-1}=\theta-\sum_{i=1}^{n-1}\alpha_{h(i)}$, on obtient exactement les conditions de l’énoncé. **L’existence et l’unicité de $h$ suivent par récurrence.**

### Q18
#### Solution

**II.1(b).** Puisque $r_n\le r_{n-1}<\alpha_{h(n)-1}$, le classement de $r_n$ ne peut donner un indice inférieur à $h(n)$. Ainsi **$h$ est croissante au sens large**.

Chaque choix d’indice au plus $N$ retranche au reste au moins $\alpha_N>0$. Le nombre de tels retraits est fini, leur somme n’excédant pas $\theta$. Ensuite, seul intervient l’indice $N+1$. Il existe donc **un dernier rang utile $m$**, avec $h(m)<N+1$ et $h(n)=N+1$ pour tout $n\ge m+1$. On a $m=0$ si aucun pas positif n’est effectué.

### Q19
#### Solution

**II.1(c).** Initialiser le reste à $r=\theta$ et la somme à $s=0$. Parcourir $j=1,\ldots,N$ dans cet ordre. Tant que $r\ge\alpha_j$, enregistrer $j$ comme prochain indice, effectuer $r\leftarrow r-\alpha_j$ et $s\leftarrow s+\alpha_j$, puis enregistrer $s$ comme prochaine valeur de $\theta_n$. Dès que le test échoue, passer à l’indice suivant.

Les angles précédemment écartés dépassent encore le reste, puisque celui-ci ne croît pas. Le parcours réalise donc le choix de Q17. **Il n’emploie que des comparaisons et des additions, soustractions comprises.** Pour obtenir les seuls indices, la variable $s$ est inutile.

**2. Propriétés de la suite $(\theta_n)$**

### Q20
#### Solution

**II.2(a).** L’accroissement $\theta_n-\theta_{n-1}=\alpha_{h(n)}$ est strictement positif pour $1\le n\le m$ et nul pour $n\ge m+1$. Par sommation,

$$\boxed{\theta_n<\theta_m\ \text{si }n<m,\qquad \theta_n=\theta_m\ \text{si }n\ge m}$$

### Q21
#### Solution

**II.2(b).** Au rang $m+1$, l’indice choisi est $N+1$. Q17 donne donc $0\le r_m<\alpha_N$. Comme $r_m=\theta-\theta_m$,

$$\boxed{\theta_m\le\theta<\theta_m+\alpha_N}$$

### Q22
#### Solution

**II.2(c).** Sur $[0,\pi/4]$, la dérivée de la tangente est positive et majorée par $2$. L’inégalité des accroissements finis donne

$$0\le\tan\theta-\tan\theta_m\le2(\theta-\theta_m).$$

Or $\theta-\theta_m<\alpha_N\le10^{-N}$. Par conséquent,

$$\boxed{\tan\theta_m\le\tan\theta<\tan\theta_m+2\cdot10^{-N}}$$

Le milieu de cet intervalle fournit la précision demandée :

$$\boxed{\big|(\tan\theta_m+10^{-N})-\tan\theta\big|\le10^{-N}}$$

**3. Algorithme de calcul de $\tan\theta_m$**

### Q23
#### Solution

**II.3(a).** Posons $k_n=10^{-h(n)}$. Pour $1\le n\le m$, on a $h(n)\le N$, donc $\tan(\alpha_{h(n)})=k_n$. La formule d’addition appliquée à $\theta_n=\theta_{n-1}+\alpha_{h(n)}$ donne

$$\boxed{\tan\theta_n=\frac{\tan\theta_{n-1}+k_n}{1-k_n\tan\theta_{n-1}}}$$

Le dénominateur est positif : $k_n\le1/10$ et $0\le\tan\theta_{n-1}<1$.

### Q24
#### Solution

**II.3(b).** Au rang $0$, $a_0=1>0$ et $b_0/a_0=0=\tan\theta_0$. Supposons $a_{n-1}>0$ et $b_{n-1}/a_{n-1}=\tan\theta_{n-1}$. Alors

$$a_n=a_{n-1}(1-k_n\tan\theta_{n-1})>0.$$

En divisant les expressions de $b_n$ et $a_n$ par $a_{n-1}$ dans leur quotient, on retrouve la fraction de Q23. Ainsi, par récurrence,

$$\boxed{\tan\theta_n=\frac{b_n}{a_n}\qquad(0\le n\le m)}$$

### Q25
#### Solution

**II.3(c).** Une mise à jour de $(a,b)$ forme les deux produits $k_nb$ et $k_na$, puis effectue une soustraction et une addition à partir des anciennes coordonnées. On ne forme le quotient qu’au rang $m$. Pour la récurrence telle qu’elle est écrite, le coût est donc de **$2m$ additions, $2m$ multiplications par une puissance de $10$ et une seule division**, celle de $b_m$ par $a_m$.

## Partie III — Complexité de l’algorithme

**1. Nombre d’occurrences de chaque angle**

### Q26
#### Solution

**III.1(a).** Les rangs $1,\ldots,m$ se répartissent suivant les valeurs $1,\ldots,N$ de $h$. Aucun rang ultérieur ne contribue à un $X_k$. D’où

$$\boxed{m=\sum_{k=1}^N X_k}$$

### Q27
#### Solution

**III.1(b).** L’angle $\alpha_1$ est retranché tant que le reste le permet ; à la fin de ce premier niveau, $0\le\theta-X_1\alpha_1<\alpha_1$. Comme $\theta<\alpha_0<8\alpha_1$,

$$\boxed{X_1=\left\lfloor\frac{\theta}{\alpha_1}\right\rfloor\le7}$$

### Q28
#### Solution

**III.1(c).** Avant de traiter le niveau $k\ge2$, le reste est

$$s_{k-1}=\theta-\sum_{j=1}^{k-1}X_j\alpha_j.$$

Il est strictement inférieur à $\alpha_{k-1}$. Après $X_k$ retraits, on a $0\le s_{k-1}-X_k\alpha_k<\alpha_k$. Ainsi,

$$\boxed{X_k=\left\lfloor\frac{\theta-\sum_{j=1}^{k-1}X_j\alpha_j}{\alpha_k}\right\rfloor}$$

D’après (3), $\alpha_{k-1}<10\alpha_k$. Le quotient dont on prend la partie entière est donc strictement inférieur à $10$, d’où **$X_k\le9$**.

### Q29
#### Solution

**III.1(d).** En séparant le premier niveau des $N-1$ suivants, on obtient $m\le7+9(N-1)$, soit

$$\boxed{m\le9N-2}$$

**2. Complexité de la détermination des indices**

### Q30
#### Solution

**III.2(a).** On utilise le parcours de Q19, par comparaison du reste avec l’angle courant. Au niveau $k$, il y a $X_k$ tests réussis et un test échoué, même si $X_k=0$. Le dernier échec au niveau $N$ termine le parcours. Ainsi,

$$\boxed{T_N=\sum_{k=1}^N(X_k+1)=m+N}$$

En particulier, **$T_N\le10N-2$**, indépendamment de $\theta$.

### Q31
#### Solution

**III.2(b).** Pour obtenir les seuls $h(1),\ldots,h(m)$, un succès exige une soustraction sur le reste et un échec n’exige aucune addition. Ainsi,

$$\boxed{A_N=\sum_{k=1}^N X_k=m\le9N-2}$$

**3. Coût total pour la valeur approchée de $\tan\theta$**

### Q32
#### Solution

**III.3(a).** Le calcul du couple et celui de la valeur finale ne demandent pas d’autre comparaison de réels. Le nombre total est donc $T_N$, soit **au plus $10N-2$ comparaisons**.

### Q33
#### Solution

**III.3(b).** Aux $m$ soustractions sur le reste s’ajoutent $2m$ additions pour les couples et une addition pour renvoyer $b_m/a_m+10^{-N}$. Le total vérifie

$$\boxed{3m+1\le27N-5}$$

### Q34
#### Solution

**III.3(c).** Seule la mise à jour des couples utilise des multiplications par des puissances de $10$, à raison de deux par pas :

$$\boxed{2m\le18N-4}$$

### Q35
#### Solution

**III.3(d).** Les indices sont obtenus sans division. Les couples sont aussi mis à jour sans quotient intermédiaire. Le calcul de $b_m/a_m$ demande donc **au plus une division au total**.

## Bilan

À partir de la table $\alpha_j=\arctan(10^{-j})$, la décomposition de l’angle nécessite au plus $9N-2$ pas positifs. La valeur renvoyée, **$b_m/a_m+10^{-N}$**, a une erreur absolue au plus égale à $10^{-N}$. Hors préparation de la table, le nombre d’opérations sur les réels est linéaire en $N$, avec une seule division finale.
