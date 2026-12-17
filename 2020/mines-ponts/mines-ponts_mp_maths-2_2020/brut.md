# Mines-Ponts MP — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On étudie le nombre $N_n$ de sites distincts visités entre les instants $0$ et $n$ par une marche à pas indépendants de même loi sur $\mathbb Z^d$. On note $R$ le premier instant de retour à l'origine, avec $R=+\infty$ en l'absence de retour. Posons
$$u_n=\mathbb P(S_n=0_d),\qquad r_n=\mathbb P(R>n),$$
et, pour $n\ge1$, $f_n=\mathbb P(R=n)$. En particulier, $u_0=r_0=1$.

Les parties A et D fournissent les résultats d'analyse. La partie B relie les trois suites de probabilités à l'espérance cherchée ; les parties C et E traitent respectivement la droite et le plan.

## Partie A — Préliminaires

### Q1
#### Solution

Le coefficient de $X^n$ dans $(1+X)^{2n}$ vaut $\binom{2n}{n}$. Dans le produit des deux facteurs $(1+X)^n$, il vaut $\sum_{k=0}^n\binom{n}{k}\binom{n}{n-k}$. Par symétrie des coefficients binomiaux,
$$\boxed{\sum_{k=0}^n\binom{n}{k}^2=\binom{2n}{n}}$$

### Q2
#### Solution

La formule de Stirling est
$$n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.$$
En l'appliquant au quotient $(2n)!/(n!)^2$, on obtient
$$\binom{2n}{n}\sim\frac{\sqrt{4\pi n}}{2\pi n}\frac{(2n/e)^{2n}}{(n/e)^{2n}}.$$
Ainsi $\binom{2n}{n}\sim 4^n/\sqrt{\pi n}$, soit
$$\boxed{c=\frac1{\sqrt{\pi}}}$$

### Q3
#### Solution

Pour $0<\alpha<1$, la décroissance de $t\mapsto t^{-\alpha}$ donne
$$\int_1^{n+1}t^{-\alpha}\,dt\le\sum_{k=1}^n k^{-\alpha}\le 1+\int_1^nt^{-\alpha}\,dt.$$
Les deux bornes ont le même équivalent, d'où
$$\boxed{\sum_{k=1}^n k^{-\alpha}\sim\frac{n^{1-\alpha}}{1-\alpha}}$$

Pour $\alpha>1$ et $n\ge1$, la comparaison sur la demi-droite donne
$$\int_{n+1}^{+\infty}t^{-\alpha}\,dt\le\sum_{k=n+1}^{+\infty}k^{-\alpha}\le\int_n^{+\infty}t^{-\alpha}\,dt.$$
L'intégrale de $a$ à $+\infty$ vaut $a^{1-\alpha}/(\alpha-1)$. Ainsi
$$\boxed{\sum_{k=n+1}^{+\infty}k^{-\alpha}\sim\frac{1}{(\alpha-1)n^{\alpha-1}}}$$

### Q4
#### Solution

Une intégration par parties, en dérivant $1/\ln t$ et en prenant $t$ pour primitive de $1$, donne
$$\boxed{I(x)=\frac{x}{\ln x}-\frac{2}{\ln 2}+\int_2^x\frac{dt}{(\ln t)^2}}$$
Notons $J(x)$ la dernière intégrale. Comme $I(x)\ge (x-2)/\ln x$, l'intégrale $I(x)$ tend vers $+\infty$. Pour $\varepsilon>0$, choisissons $T\ge2$ tel que $1/\ln T\le\varepsilon$. Pour $x\ge T$,
$$0\le J(x)\le J(T)+\varepsilon I(x).$$
En divisant par $I(x)$ et en faisant tendre $x$ vers $+\infty$, on obtient $J(x)=o(I(x))$. L'identité précédente entraîne alors
$$\boxed{I(x)\sim\frac{x}{\ln x}}$$

### Q5
#### Solution

Avec $\binom{\alpha}{0}=1$ et $\binom{\alpha}{n}=\alpha(\alpha-1)\cdots(\alpha-n+1)/n!$ pour $n\ge1$, la formule du binôme généralisée s'écrit, pour $|x|<1$,
$$(1+x)^\alpha=\sum_{n=0}^{+\infty}\binom{\alpha}{n}x^n.$$
Pour $\alpha=-1/2$, le coefficient $(-1)^n\binom{-1/2}{n}$ vaut le produit des $n$ premiers entiers impairs divisé par $2^n n!$, soit $(2n)!/(4^n(n!)^2)$. En remplaçant $x$ par $-x$, il vient
$$\boxed{\frac{1}{\sqrt{1-x}}=\sum_{n=0}^{+\infty}\frac{\binom{2n}{n}}{4^n}x^n\qquad(|x|<1)}$$

## Partie B — Marches aléatoires, récurrence

### Q6
#### Solution

Les coefficients $u_n$ et $f_n$ sont compris entre $0$ et $1$. Pour $|x|<1$, les deux séries sont donc absolument convergentes par comparaison à la série géométrique. **Leurs rayons sont au moins égaux à $1$ et leurs sommes sont de classe $C^\infty$ sur $]-1,1[$.**

Les événements $\{R=n\}$, pour $n\ge1$, sont disjoints et leur réunion est $\{R<+\infty\}$. Ainsi $\sum_{n\ge1} f_n\le1$. Comme $|f_n x^n|\le f_n$ sur $[-1,1]$, la série de $G$ converge normalement sur ce segment. Sa somme y est donc définie et continue, avec
$$\boxed{G(1)=\mathbb P(R<+\infty)}$$

### Q7
#### Solution

Sur $\{R=k\}$, on a $S_k=0_d$, si bien que $S_n=0_d$ équivaut à $S_n-S_k=0_d$. Or $S_n-S_k$ est indépendant des $k$ premiers pas, dont dépend $\{R=k\}$, et a même loi que $S_{n-k}$. Cela reste vrai pour $k=n$, avec un accroissement nul. Donc
$$\boxed{\mathbb P(\{S_n=0_d\}\cap\{R=k\})=f_k u_{n-k}}$$
Pour $n\ge1$, sur $\{S_n=0_d\}$, le premier retour a nécessairement lieu à un instant de $1$ à $n$. En sommant sur ces cas disjoints,
$$\boxed{u_n=\sum_{k=1}^n f_k u_{n-k}}$$

### Q8
#### Solution

Pour $|x|<1$, le produit de Cauchy $FG$ a un terme constant nul et, d'après Q7, un coefficient de degré $n\ge1$ égal à $u_n$. Comme $u_0=1$,
$$\boxed{F(x)=1+F(x)G(x)}$$
On a $|G(x)|\le |x|\sum_{n\ge1}f_n\le |x|$, donc $F(x)=1/(1-G(x))$. Posons $\rho=\mathbb P(R<+\infty)$. Par continuité de $G$ en $1$ et positivité du dénominateur pour $0\le x<1$,
$$\lim_{x\to1^-}F(x)=
\begin{cases}
\dfrac{1}{1-\rho}&\text{si }\rho<1,\\
+\infty&\text{si }\rho=1.
\end{cases}$$

### Q9
#### Solution

Fixons $A>0$. Les sommes partielles des $c_k$ tendent vers $+\infty$ : il existe $N$ tel que le polynôme $P_N(x)=\sum_{k=0}^N c_kx^k$ vérifie $P_N(1)>A$. Par continuité, il existe $\alpha\in]0,1[$ tel que $P_N(x)>A$ pour $1-\alpha<x<1$. Sur cet intervalle, tous les termes du reste sont positifs ou nuls, donc la série entière a une somme supérieure à $A$. Ainsi
$$\boxed{\lim_{x\to1^-}\sum_{k=0}^{+\infty}c_kx^k=+\infty}$$

### Q10
#### Solution

Si $\sum u_n$ diverge, le rayon de $F$, au moins égal à $1$, ne peut être strictement supérieur à $1$. Q9 s'applique et donne une limite infinie en $1^-$. Si $\sum u_n$ converge, $F$ est majorée sur $[0,1[$ par cette somme. La divergence équivaut donc à la limite infinie, que Q8 caractérise :
$$\boxed{\sum_{n=0}^{+\infty}\mathbb P(S_n=0_d)=+\infty\quad\Longleftrightarrow\quad\mathbb P(R<+\infty)=1}$$

### Q11
#### Solution

Le site $S_i$ est nouveau si et seulement si $S_i-S_{i-j}\ne0_d$ pour tout $j$ de $1$ à $i$. Ces différences sont les sommes partielles du vecteur de pas $(X_i,\ldots,X_1)$. Par indépendance et identité des lois, ce vecteur a même loi que $(X_1,\ldots,X_i)$. La probabilité cherchée est donc celle qu'aucune des positions $S_1,\ldots,S_i$ ne soit nulle :
$$\boxed{\mathbb P(Y_i=1)=\mathbb P(R>i)}$$
Chaque site distinct est compté à sa première visite. Ainsi $N_n=1+\sum_{i=1}^nY_i$, le $1$ comptant l'origine. Par linéarité,
$$\boxed{\mathbb E(N_n)=1+\sum_{i=1}^n\mathbb P(R>i)}$$

### Q12
#### Solution

Les événements $\{R>i\}$ décroissent vers $\{R=+\infty\}$. Par continuité décroissante des probabilités, $r_i$ tend vers $\mathbb P(R=+\infty)$. En divisant la formule de Q11 par $n$ et en appliquant le théorème de Cesàro,
$$\boxed{\lim_{n\to+\infty}\frac{\mathbb E(N_n)}{n}=\mathbb P(R=+\infty)}$$

## Partie C — Les marches de Bernoulli sur $\mathbb Z$

### Q13
#### Solution

La position a la parité du nombre de pas, donc
$$\boxed{u_{2n+1}=0}$$
Être en $0$ au temps $2n$ revient à avoir fait exactement $n$ pas $+1$ et $n$ pas $-1$. Chacun des $\binom{2n}{n}$ ordres possibles a pour probabilité $(pq)^n$. D'où, y compris pour $n=0$,
$$\boxed{u_{2n}=\binom{2n}{n}(pq)^n}$$

### Q14
#### Solution

Comme $4pq\le1$, on peut appliquer Q5 à $4pqx^2$ pour $|x|<1$. Avec Q13, il vient $F(x)=(1-4pqx^2)^{-1/2}$. Q8 donne alors
$$\boxed{G(x)=1-\sqrt{1-4pqx^2}}$$
Par continuité en $1$, la masse à l'infini vaut $\sqrt{1-4pq}$. Comme $p+q=1$,
$$\boxed{\mathbb P(R=+\infty)=|p-q|}$$
Les masses aux instants impairs sont nulles. Par dérivation, $G'(x)=4pqxF(x)$. L'identification du coefficient de degré $2n-1$ donne $2n f_{2n}=4pq\,u_{2n-2}$. En remplaçant $u_{2n-2}$ par sa valeur et en simplifiant les factorielles, on obtient les masses restantes :
$$\boxed{\mathbb P(R=2n)=\frac{1}{2n-1}\binom{2n}{n}(pq)^n\qquad(n\ge1)}$$

### Q15
#### Solution

Pour $p=q=1/2$, Q14 et Q2 donnent
$$\boxed{\mathbb P(R=2n)\sim\frac{1}{2\sqrt{\pi}\,n^{3/2}}}$$
Le retour est presque sûr et ne peut avoir lieu qu'à un instant pair. Ainsi $r_{2m+1}=r_{2m}$ et $r_{2m}=\sum_{k=m+1}^{+\infty}f_{2k}$. Par comparaison des restes de séries positives et par Q3 avec $\alpha=3/2$,
$$r_{2m}\sim\frac{1}{\sqrt{\pi m}}.$$
Comme $\lfloor i/2\rfloor\sim i/2$, on a $r_i\sim\sqrt{2/\pi}\,i^{-1/2}$. En sommant ces équivalents positifs de série divergente dans Q11 et en utilisant Q3 avec $\alpha=1/2$,
$$\boxed{\mathbb E(N_n)\sim\sqrt{\frac{8n}{\pi}}}$$

## Partie D — Un résultat asymptotique

### Q16
#### Solution

Dans $\sum_{j=0}^n b_j a_{n-j}=1$, chaque $a_{n-j}$ est supérieur ou égal à $a_n$. D'où $1\ge a_n B_n$, soit
$$\boxed{a_n\le\frac{1}{B_n}}$$
À l'indice $m>n$, pour $0\le j\le m-n$, on a $a_{m-j}\le a_n$ ; pour $m-n<j\le m$, on a $a_{m-j}\le a_0$. En majorant ainsi la convolution à l'indice $m$,
$$\boxed{1\le a_n B_{m-n}+a_0(B_m-B_{m-n})}$$

### Q17
#### Solution

Écrivons $h_n=m_n-n$ pour $n$ assez grand. Les deux inégalités de Q16 donnent
$$\frac{B_n}{B_{h_n}}\bigl(1-a_0(B_{m_n}-B_{h_n})\bigr)\le a_nB_n\le1.$$
Par les deux hypothèses, le membre de gauche tend vers $1$. Ainsi $a_nB_n\to1$, soit
$$\boxed{a_n\sim\frac{1}{B_n}}$$

### Q18
#### Solution

Puisque $b_n\sim C/n$ et que les sommes harmoniques sont équivalentes à $\ln n$ par comparaison intégrale, la sommation des équivalents positifs donne $B_n\sim C\ln n$.

Pour $n\ge2$, prenons $h_n=\lfloor n\ln n\rfloor$ et $m_n=n+h_n$. On a $\ln h_n\sim\ln n$, donc $B_{m_n-n}\sim B_n$. Pour $n$ assez grand, $b_k\le2C/k$ pour tout $k>h_n$, d'où
$$0\le B_{m_n}-B_{h_n}\le\frac{2Cn}{h_n+1}.$$
Cette borne tend vers $0$. Les conditions de Q17 sont satisfaites, donc
$$\boxed{a_n\sim\frac{1}{C\ln n}}$$

## Partie E — La marche aléatoire simple sur $\mathbb Z^2$ : un théorème d’Erdös et Dvoretzky

### Q19
#### Solution

Il existe un dernier instant de visite à $0_d$ dans $\{0,\ldots,n\}$ puisque $S_0=0_d$. Cet instant vaut $k$ si et seulement si $S_k=0_d$ et si les $n-k$ sommes partielles des pas suivant $k$ sont non nulles. Ces deux conditions sont indépendantes ; la seconde a pour probabilité $r_{n-k}$ et est vide si $k=n$. En sommant les probabilités de cette partition,
$$\boxed{1=\sum_{k=0}^n\mathbb P(S_k=0_d)\,\mathbb P(R>n-k)}$$
La formule vaut aussi pour $n=0$.

### Q20
#### Solution

Un chemin de retour de longueur $2n$ comporte $k$ pas vers l'est, $k$ vers l'ouest, $n-k$ vers le nord et $n-k$ vers le sud pour un unique $k\in\{0,\ldots,n\}$. Pour $k$ fixé, le nombre d'ordres possibles vaut
$$\frac{(2n)!}{(k!)^2((n-k)!)^2}=\binom{2n}{n}\binom{n}{k}^2.$$
Par Q1, le nombre total de chemins de retour vaut $\binom{2n}{n}^2$. Chacun a pour probabilité $4^{-2n}$, d'où
$$\boxed{\mathbb P(S_{2n}=0_2)=\left(\frac{\binom{2n}{n}}{4^n}\right)^2}$$

### Q21
#### Solution

La somme des coordonnées change de parité à chaque pas. Ainsi $u_{2n+1}=0$ et $r_{2n+1}=r_{2n}$. Posons $b_n=u_{2n}$ et $a_n=r_{2n}$. Q19 à l'instant $2n$ donne
$$\sum_{j=0}^n b_j a_{n-j}=1.$$
Les $b_n$ sont strictement positifs par Q20 et, d'après Q2,
$$b_n\sim\frac{1}{\pi n}.$$
Les $a_n$ décroissent et sont strictement positifs : faire $2n$ pas vers l'est assure l'absence de retour. Q18 s'applique avec $C=1/\pi$ et donne $a_n\sim\pi/\ln n$. Comme $r_i=a_{\lfloor i/2\rfloor}$, on en déduit $r_i\sim\pi/\ln i$.

Par décroissance de $1/\ln t$ sur $[2,+\infty[$,
$$I(n+1)\le\sum_{i=2}^n\frac1{\ln i}\le\frac1{\ln 2}+I(n).$$
Q4 montre que cette somme est équivalente à $n/\ln n$. La sommation des $r_i$ dans Q11 fournit finalement
$$\boxed{\mathbb E(N_n)\sim\frac{\pi n}{\ln n}}$$

## Bilan

La pente asymptotique de $\mathbb E(N_n)$ est la probabilité de ne jamais revenir à l'origine. Sur la droite biaisée, elle vaut $|p-q|$. Lorsque le retour est presque sûr, l'équivalent dépend de la dimension : $\sqrt{8n/\pi}$ pour la marche simple symétrique sur la droite, contre $\pi n/\ln n$ pour la marche simple sur le plan.
