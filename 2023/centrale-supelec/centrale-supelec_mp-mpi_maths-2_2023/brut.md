# Centrale-Supélec MP-MPI — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/af289fe25949b2febd982b803265d989c98d1baf#diff-bfd376c49b522b46191b51daaf4d0fff6afe6c870e1754773ce57be635ae60c5) |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures avec calculatrice autorisée, comporte 33 questions. La partie I calcule l’intégrale de Gauss, estime la queue gaussienne et établit une inégalité maximale pour des sommes de variables indépendantes. La partie II démontre la convergence uniforme d’un histogramme binomial vers la densité gaussienne. La partie III en déduit un théorème central limite et un contrôle du maximum d’une marche aléatoire symétrique.

## Partie I — Résultats préliminaires

**I.A — Calcul d’une intégrale classique**

**I.A.1)**

### Q1
#### Solution

Sur $[0,1]$, on a $1+t^2\le 2$. En intégrant la minoration de l’intégrande, on obtient
$$\boxed{I_n\ge 2^{-n}.}$$

On dispose aussi de la borne $I_n\ge 1/(2n)$ : en effet, $\log(1+t^2)\le t$ sur cet intervalle, donc $I_n\ge (1-e^{-n})/n$.

### Q2
#### Solution

L’intégrande est continue sur $\mathbb R_+$ et majorée sur $[1,+\infty[$ par $t^{-2n}$, intégrable puisque $2n>1$. Ainsi **$K_n$ existe**. Pour $n=1$, une primitive est l’arctangente, d’où
$$\boxed{K_1=\frac{\pi}{2}.}$$

### Q3
#### Solution

L’inégalité $(t-1)^2\ge 0$ donne $1+t^2\ge 2t$. Pour $n\ge 2$, on a donc
$$\begin{aligned}
\int_1^\infty\frac{dt}{(1+t^2)^n}
&\le 2^{-n}\int_1^\infty t^{-n}\,dt\\
&=\frac{2^{-n}}{n-1}.
\end{aligned}$$
Par conséquent,
$$\boxed{\int_1^\infty\frac{dt}{(1+t^2)^n}=O\!\left(\frac{1}{n2^n}\right).}$$

### Q4
#### Solution

La différence $K_n-I_n$ est l’intégrale estimée en Q3. En divisant par la minoration de Q1, on obtient, pour $n\ge 2$,
$$0\le \frac{K_n-I_n}{I_n}\le\frac{1}{n-1}.$$
Ainsi $K_n/I_n\to 1$, soit
$$\boxed{I_n\sim K_n.}$$

### Q5
#### Solution

Par soustraction puis intégration par parties,
$$\begin{aligned}
K_n-K_{n+1}
&=\int_0^\infty \frac{t^2}{(1+t^2)^{n+1}}\,dt\\
&=-\frac{1}{2n}\int_0^\infty t\,\frac{d}{dt}(1+t^2)^{-n}\,dt\\
&=\frac{1}{2n}K_n.
\end{aligned}$$
Le terme de bord $t(1+t^2)^{-n}$ est nul en $0$ et tend vers $0$ à l’infini. Ainsi
$$\boxed{K_n=K_{n+1}+\frac{1}{2n}K_n.}$$

### Q6
#### Solution

La récurrence donne, pour $m\ge 1$,
$$\begin{aligned}
K_{m+1}
&=\frac{\pi}{2}\prod_{j=1}^m\frac{2j-1}{2j}\\
&=\frac{\pi}{2}\frac{(2m)!}{4^m(m!)^2}.
\end{aligned}$$
Par la formule de Stirling,
$$\frac{(2m)!}{4^m(m!)^2}\sim\frac{1}{\sqrt{\pi m}}.$$
En prenant $m=n-1$ et en utilisant Q4, il vient
$$\boxed{I_n\sim\frac{\sqrt{\pi}}{2\sqrt n}.}$$

**I.A.2)**

### Q7
#### Solution

Le changement de variable $u=\sqrt n\,t$ transforme $[0,1]$ en $[0,\sqrt n]$ et donne $dt=du/\sqrt n$. Ainsi
$$\boxed{\sqrt n\,I_n=\int_0^{\sqrt n}\frac{du}{(1+u^2/n)^n}.}$$

### Q8
#### Solution

Sur $\mathbb R_+$, posons $g_n(u)=\mathbf 1_{[0,\sqrt n]}(u)(1+u^2/n)^{-n}$. Pour $u$ fixé, l’indicatrice vaut finalement $1$ et $n\log(1+u^2/n)\to u^2$. Donc $g_n(u)\to e^{-u^2}$.

Par la formule du binôme, $(1+u^2/n)^n\ge 1+u^2$. Les $g_n$, continues par morceaux, sont donc dominées par $u\mapsto (1+u^2)^{-1}$, intégrable d’après Q2. La convergence dominée et Q7 donnent
$$\boxed{\lim_{n\to\infty}\sqrt n\,I_n=\int_0^\infty e^{-u^2}\,du.}$$

### Q9
#### Solution

L’identification des limites de Q6 et Q8 donne
$$\boxed{\int_0^\infty e^{-u^2}\,du=\frac{\sqrt\pi}{2}.}$$
Par parité puis par le changement de variable $u=\sqrt 2\,v$, l’intégrale sur $\mathbb R$ de $e^{-u^2/2}$ vaut $2\sqrt 2$ fois la précédente. Ainsi
$$\boxed{\int_{-\infty}^{+\infty}e^{-u^2/2}\,du=\sqrt{2\pi}.}$$

**I.B — Comportement asymptotique de $1-\Phi$**

### Q10
#### Solution

D’après Q9, $\varphi$ est d’intégrale $1$. Notons $H(x)=1-\Phi(x)=\int_x^\infty\varphi(t)\,dt$. Pour $t\ge x>0$, on a $x\varphi(t)\le t\varphi(t)$. Or $\varphi'(t)=-t\varphi(t)$ et $\varphi$ tend vers $0$ en $+\infty$. Ainsi
$$xH(x)\le \int_x^\infty t\varphi(t)\,dt=\varphi(x),$$
soit
$$\boxed{H(x)\le\frac{\varphi(x)}{x}.}$$

### Q11
#### Solution

Posons $F(x)=H(x)-x\varphi(x)/(1+x^2)$. En utilisant $H'=-\varphi$ et $\varphi'(x)=-x\varphi(x)$, on obtient
$$F'(x)=-\frac{2\varphi(x)}{(1+x^2)^2}.$$
La fonction $F$ est décroissante et tend vers $0$ en $+\infty$. Elle est donc positive ou nulle, ce qui donne
$$\boxed{\frac{x}{1+x^2}\varphi(x)\le H(x).}$$

### Q12
#### Solution

En divisant les bornes de Q10 et Q11 par $\varphi(x)/x$, on obtient
$$\frac{x^2}{1+x^2}\le\frac{H(x)}{\varphi(x)/x}\le 1.$$
Par encadrement,
$$\boxed{1-\Phi(x)\underset{x\to+\infty}{\sim}\frac{\varphi(x)}{x}.}$$

**I.C — Une inégalité maximale**

### Q13
#### Solution

Sur $A$, il existe un premier indice $p$ tel que $|R_p|\ge 3x$. L’événement « le premier indice est $p$ » est exactement $A_p$. Ainsi
$$\boxed{A=\bigsqcup_{p=1}^n A_p.}$$
Pour $n=1$, on prend simplement $A_1=A$.

### Q14
#### Solution

On partage $A$ suivant que $|R_n|\ge x$ ou $|R_n|<x$. La probabilité du premier morceau est majorée par $\mathbb P(|R_n|\ge x)$ ; le second se décompose en union disjointe d’après Q13. Ainsi
$$\boxed{\mathbb P(A)\le \mathbb P(|R_n|\ge x)+\sum_{p=1}^n\mathbb P(A_p\cap\{|R_n|<x\}).}$$

### Q15
#### Solution

Sur $A_p\cap\{|R_n|<x\}$, l’inégalité triangulaire donne $|R_n-R_p|\ge |R_p|-|R_n|>2x$, puisque $|R_p|\ge 3x$. Donc
$$\boxed{A_p\cap\{|R_n|<x\}\subset A_p\cap\{|R_n-R_p|>2x\}.}$$

### Q16
#### Solution

L’événement $A_p$ dépend des variables $Z_1,\ldots,Z_p$, tandis que $R_n-R_p$ ne dépend que des variables suivantes. Ils sont indépendants au sens où $A_p$ est indépendant de tout événement défini par $R_n-R_p$ ; pour $p=n$, l’accroissement est constant. D’après Q15,
$$\mathbb P(A_p\cap\{|R_n|<x\})\le\mathbb P(A_p)\mathbb P(|R_n-R_p|>2x).$$
On somme en majorant le second facteur par son maximum. Comme $\sum_p\mathbb P(A_p)=\mathbb P(A)\le 1$, Q14 donne
$$\boxed{\mathbb P(A)\le\mathbb P(|R_n|\ge x)+\max_{1\le p\le n}\mathbb P(|R_n-R_p|>2x).}$$

### Q17
#### Solution

Si $|R_n-R_p|>2x$, alors $|R_n|\ge x$ ou $|R_p|\ge x$, par l’inégalité triangulaire. En posant $M=\max_{1\le p\le n}\mathbb P(|R_p|\ge x)$, on en déduit $\mathbb P(|R_n-R_p|>2x)\le 2M$. La Q16 donne donc, pour tout $x>0$,
$$\boxed{\mathbb P\!\left(\max_{1\le p\le n}|R_p|\ge 3x\right)\le 3\max_{1\le p\le n}\mathbb P(|R_p|\ge x).}$$

## Partie II — Étude d’une suite de fonctions

Notons $h_n=1/\sqrt n$ et $C_{n,k}=[x_{n,k}-h_n,x_{n,k}+h_n[$. La hauteur de $B_n$ sur cette cellule est $b_{n,k}=(\sqrt n/2)\,2^{-n}\binom nk$.

**II.A**

### Q18
#### Solution

Comme $x_{n,k}=(2k-n)/\sqrt n$, on a
$$\boxed{x_{n,n-k}=-x_{n,k}.}$$

### Q19
#### Solution

Pour $n$ fixé, $B_n$ est bornée car elle ne prend qu’un nombre fini de valeurs ; $\varphi$ est bornée par $\varphi(0)$. L’ensemble des valeurs de $|B_n-\varphi|$ est non vide et majoré. **Le réel $\Delta_n$ existe.**

### Q20
#### Solution

En dehors de l’ensemble fini $D_n$ des extrémités de cellules, on a $B_n(-x)=B_n(x)$ par Q18 et par la symétrie des coefficients binomiaux. Cette égalité vaut aussi à l’extérieur des cellules hors de $D_n$.

Pour $x<0$, choisissons $y_j\in ]x,0[\setminus D_n$ tendant vers $x$ par la droite. Comme $B_n$ est continue à droite et $\varphi$ continue et paire,
$$|B_n(x)-\varphi(x)|=\lim_{j\to\infty}|B_n(-y_j)-\varphi(-y_j)|.$$
Cette limite est majorée par le supremum sur $\mathbb R_+$. L’inégalité inverse résultant de l’inclusion $\mathbb R_+\subset\mathbb R$, on obtient
$$\boxed{\Delta_n=\sup_{x\ge 0}|B_n(x)-\varphi(x)|.}$$

### Q21
#### Solution

La première cellule rencontrée sur $\mathbb R_+$ a pour indice $\lceil n/2\rceil$ : son centre est $0$ si $n$ est pair, et $h_n$ si $n$ est impair. Pour $\lceil n/2\rceil\le k<n$,
$$\frac{b_{n,k+1}}{b_{n,k}}=\frac{n-k}{k+1}\le 1.$$
Les hauteurs successives ne croissent donc pas, et la dernière est suivie de la valeur $0$. **$B_n$ est décroissante sur $\mathbb R_+$.**

**II.B**

Dans cette sous-partie, $I_n$ désigne l’ensemble d’indices du sujet. Posons $a=x_{n,k}$ pour $k\in I_n$ ; ainsi $0\le a\le\ell+1$. Les estimations qui suivent sont uniformes en $k\in I_n$, à $\ell$ fixé.

### Q22
#### Solution

On a $k=(n+a\sqrt n)/2$ et $n-k=(n-a\sqrt n)/2$. Ces deux entiers sont donc au moins égaux à $n/4$ pour $n$ assez grand. Les erreurs relatives dans les formules de Stirling pour leurs factorielles sont toutes deux en $O(1/n)$. Par multiplication,
$$\boxed{k!(n-k)!=2\pi e^{-n}k^{k+1/2}(n-k)^{n-k+1/2}\bigl(1+O(n^{-1})\bigr).}$$

### Q23
#### Solution

Au centre de la cellule, $B_n(a)=\sqrt n\,n!/(2^{n+1}k!(n-k)!)$. En appliquant Stirling au numérateur et Q22 au dénominateur, les exponentielles se simplifient. Il reste le facteur $(n/2)^{n+1}/\sqrt{2\pi}$ devant l’inverse des deux puissances de Q22. En répartissant la puissance de $n/2$, on trouve
$$\boxed{B_n(a)=\frac{1}{\sqrt{2\pi}}\frac{1+O(n^{-1})}{(2k/n)^{k+1/2}(2-2k/n)^{n-k+1/2}}.}$$

### Q24
#### Solution

Posons $s=a/\sqrt n$. Les bases du dénominateur précédent sont $1+s$ et $1-s$, et leurs exposants sont respectivement $(n+1)/2+a\sqrt n/2$ et $(n+1)/2-a\sqrt n/2$. Par regroupement,
$$B_n(a)=\frac{1}{\sqrt{2\pi}}\frac{1+O(n^{-1})}{(1-a^2/n)^{(n+1)/2}(1+s)^{a\sqrt n/2}(1-s)^{-a\sqrt n/2}}.$$
Notons $D$ ce dénominateur de puissances. Comme $s=O(n^{-1/2})$, les développements du logarithme donnent uniformément
$$\begin{aligned}
\log D
&=\frac{n+1}{2}\log(1-s^2)+\frac{a\sqrt n}{2}\bigl(\log(1+s)-\log(1-s)\bigr)\\
&=-\frac{n+1}{2}s^2+a\sqrt n\,s+O\bigl(ns^4+|a|\sqrt n\,|s|^3\bigr)\\
&=\frac{a^2}{2}+O(n^{-1}).
\end{aligned}$$
En prenant l’exponentielle, on obtient même $B_n(a)=\varphi(a)(1+O(n^{-1}))$. En particulier,
$$\boxed{B_n(x_{n,k})=\frac{1}{\sqrt{2\pi}}e^{-x_{n,k}^2/2}\bigl(1+O(n^{-1/2})\bigr).}$$

### Q25
#### Solution

Pour $n$ assez grand, $[0,\ell]$ est couvert par les cellules. Pour tout $x$ de cet intervalle, le centre $a$ de sa cellule est non négatif par Q21 et vérifie $|x-a|\le h_n$. Ainsi $a\le\ell+1$, et Q24 s’applique. Comme $B_n(x)=B_n(a)$, le théorème des accroissements finis donne
$$|B_n(x)-\varphi(x)|\le |B_n(a)-\varphi(a)|+h_n\sup_{[0,\ell+1]}|\varphi'|.$$
Le premier terme est uniformément en $O(n^{-1})$ par l’estimation renforcée de Q24 et la bornitude de $\varphi$. Le second tend aussi vers $0$. Il existe donc $n_1$ tel que
$$\boxed{\forall n\ge n_1,\qquad \sup_{x\in[0,\ell]}|B_n(x)-\varphi(x)|\le\frac{\varepsilon}{2}.}$$

**II.C**

### Q26
#### Solution

L’estimation de Q25 vaut sur tout segment fixé $[0,\ell]$. Pour $\ell>0$, on a donc $B_n(\ell)\to\varphi(\ell)$, avec $\varphi(\ell)>0$. En prenant cette valeur pour tolérance, on obtient un entier $n_2$ tel que
$$\boxed{\forall n\ge n_2,\qquad B_n(\ell)\le 2\varphi(\ell).}$$

### Q27
#### Solution

Choisissons $\ell>0$ tel que $\varphi(\ell)\le\varepsilon/2$. Pour $n\ge n_2$ et $x\ge\ell$, la décroissance et la positivité de $B_n$ et de $\varphi$ donnent
$$|B_n(x)-\varphi(x)|\le\max\{B_n(\ell),\varphi(\ell)\}\le\varepsilon.$$
Pour $n\ge\max(n_1,n_2)$, cette borne et Q25 couvrent $\mathbb R_+$. Par Q20, $\Delta_n\le\varepsilon$. Ainsi
$$\boxed{\lim_{n\to\infty}\Delta_n=0.}$$

## Partie III — Applications

**III.A — Théorème central limite**

### Q28
#### Solution

Les deux suites de bornes et leurs limites sont contenues dans un segment $J\subset I$ : on peut prendre pour extrémités le minimum et le maximum de la réunion des deux suites avec leurs limites. Comme $f$ est continue par morceaux, $M=\sup_J|f|$ est fini. Par la relation de Chasles,
$$\left|\int_{u_n}^{v_n}f_n-\int_u^v f\right|
\le |v_n-u_n|\sup_J|f_n-f|+M\bigl(|u_n-u|+|v_n-v|\bigr).$$
Les longueurs $|v_n-u_n|$ sont bornées et $f_n\to f$ uniformément. Le majorant tend vers $0$, d’où
$$\boxed{\lim_{n\to\infty}\int_{u_n}^{v_n} f_n(x)\,dx=\int_u^v f(x)\,dx.}$$

### Q29
#### Solution

Les $Y_i=(X_i+1)/2$ sont des variables de Bernoulli indépendantes de paramètre $1/2$. Ainsi $T_n$ suit la loi binomiale de paramètres $n$ et $1/2$. Sur la cellule de centre $x_{n,j}$, le produit de la largeur $2/\sqrt n$ par la hauteur de $B_n$ vaut $2^{-n}\binom nj$, soit la masse binomiale cherchée. Donc
$$\boxed{\mathbb P(T_n=j)=\int_{x_{n,j}-1/\sqrt n}^{x_{n,j}+1/\sqrt n}B_n(x)\,dx.}$$

### Q30
#### Solution

D’après Q29, $T_n$ est presque sûrement à valeurs dans $\{0,\ldots,n\}$. L’identité $S_n=2T_n-n$ montre alors que les événements $\{u\le S_n/\sqrt n\le v\}$ et $\{T_n\in J_n\}$ coïncident à un événement de probabilité nulle près. Par disjonction des événements $\{T_n=j\}$,
$$\boxed{\mathbb P\!\left(u\le\frac{S_n}{\sqrt n}\le v\right)=\sum_{j\in J_n}\mathbb P(T_n=j).}$$

### Q31
#### Solution

Notons $W_n=S_n/\sqrt n$. Les indices de $J_n$ sont ceux des centres appartenant à $[u,v]$. Pour $n$ assez grand, les centres extrêmes encadrent $[u,v]$ et leur pas $2h_n$ est inférieur à $v-u$. Alors $J_n$ est non vide et formé d’indices consécutifs. Posons
$$\begin{aligned}
a_n&=x_{n,\min J_n}-h_n,\\
b_n&=x_{n,\max J_n}+h_n.
\end{aligned}$$
Le premier centre est dans $[u,u+2h_n[$ et le dernier dans $]v-2h_n,v]$. Ainsi $|a_n-u|\le h_n$ et $|b_n-v|\le h_n$. Les cellules étant jointives, Q29 et Q30 donnent $\mathbb P(u\le W_n\le v)=\int_{a_n}^{b_n}B_n$. Par Q27 et Q28,
$$\boxed{\lim_{n\to\infty}\mathbb P(u\le W_n\le v)=\int_u^v\varphi(t)\,dt.}$$

Les pas sont indépendants, centrés et de variance $1$, donc $W_n$ est centrée et de variance $1$. Pour $v>\max(u,0)$, l’inégalité de Bienaymé-Tchebychev donne $\mathbb P(W_n>v)\le v^{-2}$. En décomposant la probabilité et l’intégrale en $v$, on obtient
$$\left|\mathbb P(W_n\ge u)-(1-\Phi(u))\right|
\le \left|\mathbb P(u\le W_n\le v)-\int_u^v\varphi(t)\,dt\right|
+\frac{1}{v^2}+\int_v^\infty\varphi(t)\,dt.$$
Pour tout $\eta>0$, on choisit $v$ assez grand pour que la somme des deux derniers termes soit inférieure à $\eta/2$. À $v$ fixé, la première limite de Q31 rend le premier terme inférieur à $\eta/2$ pour $n$ assez grand. Ainsi
$$\boxed{\lim_{n\to\infty}\mathbb P(W_n\ge u)=1-\Phi(u).}$$

**III.B — Critère de tension**

### Q32
#### Solution

Par symétrie des pas indépendants, $S_n$ et $-S_n$ ont même loi. Pour $x>0$, les deux queues sont disjointes et de même probabilité. La Q31 donne donc
$$\lim_{n\to\infty}x^2\mathbb P(|S_n|\ge x\sqrt n)=2x^2(1-\Phi(x)).$$
D’après Q10, cette limite est majorée par $2x\varphi(x)$, qui tend vers $0$ quand $x\to+\infty$. Il existe $x_0\ge 1$ tel que la limite soit au plus $\varepsilon/2$ pour tout $x\ge x_0$. Pour chacun de ces $x$, la convergence en $n$ fournit un rang $n_x$ tel que
$$\boxed{\forall n\ge n_x,\qquad x^2\mathbb P(|S_n|\ge x\sqrt n)\le\varepsilon.}$$

### Q33
#### Solution

Pour $n_x\le p\le n$, le seuil $x\sqrt n$ est au moins $x\sqrt p$ ; Q32 au rang $p$ donne donc $x^2\mathbb P(|S_p|\ge x\sqrt n)\le\varepsilon$.

Pour $1\le p<n_x$, $S_p$ est centrée et de variance $p$. L’inégalité de Bienaymé-Tchebychev donne
$$x^2\mathbb P(|S_p|\ge x\sqrt n)\le\frac{p}{n}\le\varepsilon,$$
car $n\ge N\ge n_x/\varepsilon$. En appliquant Q17 aux $X_i$ avec le seuil $x\sqrt n$, on conclut :
$$\boxed{x^2\mathbb P\!\left(\max_{1\le p\le n}|S_p|\ge 3x\sqrt n\right)\le 3\varepsilon.}$$

## Bilan

L’approximation uniforme de la hauteur des cellules binomiales par $\varphi$ donne, par intégration sur des intervalles bornés, la limite gaussienne de la marche normalisée. Le contrôle du maximum demande en plus deux estimations distinctes : celle des queues pour les grands indices et celle des variances pour les petits indices.
