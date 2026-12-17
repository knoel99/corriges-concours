# Mines-Ponts MP — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, comporte vingt questions. Après deux inégalités préliminaires, les parties B et C établissent le lemme de Fekete et l’appliquent aux probabilités de dépassement d’un seuil par une moyenne. Les parties D et E étudient les extractions monotones d’une liste, puis la longueur moyenne de la plus longue extraction croissante d’une permutation uniforme.

## Partie A — Préliminaires

### Q1
#### Solution

Sur $\{X<m\}$, la variable entière $X$ est au plus égale à $m-1$. Sur $\{X\ge m\}$, elle est au plus égale à $n$. Ainsi,
$$X\le (m-1)\mathbf{1}_{\{X<m\}}+n\mathbf{1}_{\{X\ge m\}}.$$
En prenant l’espérance et en majorant $P(X<m)$ par $1$, on obtient
$$\boxed{\mathbb E(X)\le m-1+nP(X\ge m).}$$

### Q2
#### Solution

Pour $2\le k\le n$, la croissance du logarithme donne
$$\int_{k-1}^{k}\ln t\,dt\le \ln k.$$
En sommant et en utilisant $\ln 1=0$, on obtient
$$\boxed{n\ln n-n+1\le\sum_{k=1}^{n}\ln k.}$$
Le résultat vaut aussi pour $n=1$, avec égalité. Le membre de droite est $\ln(n!)$. L’exponentiation donne $n!\ge e(n/e)^n$, d’où, en particulier,
$$\boxed{\left(\frac ne\right)^n\le n!.}$$

## Partie B — Le lemme de sous-additivité de Fekete

### Q3
#### Solution

Chaque ensemble $U_n=\{u_k:k\ge n\}$ est non vide et borné, puisque $u$ est bornée. Ses bornes inférieure $\underline{u}_n$ et supérieure $\overline{u}_n$ existent dans $\mathbb R$. L’inclusion $U_{n+1}\subseteq U_n$ entraîne que $\underline{u}$ est croissante et $\overline{u}$ décroissante. Ces deux suites restent entre un minorant et un majorant de $u$ : **elles convergent par monotonie**.

### Q4
#### Solution

Comme $u_n\in U_n$, on a $\underline{u}_n\le u_n\le\overline{u}_n$. Soit $v$ une suite décroissante majorant $u$. Pour tout $k\ge n$, on a $u_k\le v_k\le v_n$. Ainsi $v_n$ majore $U_n$, donc $\overline{u}_n\le v_n$. Par Q3, **$\overline{u}$ est la plus petite majorante décroissante de $u$**.

De même, si $w$ est croissante et minore $u$, alors $w_n\le w_k\le u_k$ pour tout $k\ge n$. Il vient $w_n\le\underline{u}_n$. Ainsi **$\underline{u}$ est la plus grande minorante croissante de $u$**.

### Q5
#### Solution

Si $u_k\le v_k$ pour tout $k$, la comparaison des infimums sur les indices $k\ge n$ donne $\underline{u}_n\le\underline{v}_n$. Celle des supremums donne $\overline{u}_n\le\overline{v}_n$. Par passage à la limite,
$$\boxed{\liminf_{n\to\infty}u_n\le\liminf_{n\to\infty}v_n.}$$
$$\boxed{\limsup_{n\to\infty}u_n\le\limsup_{n\to\infty}v_n.}$$

### Q6
#### Solution

Si les deux enveloppes sont adjacentes, elles convergent vers une même limite. La suite $u$, encadrée par elles, converge vers cette limite.

Réciproquement, si $u_n\to\ell$, alors, pour tout $\varepsilon>0$, il existe $N$ tel que $U_n\subseteq[\ell-\varepsilon,\ell+\varepsilon]$ pour tout $n\ge N$. Les deux bornes de $U_n$ appartiennent aussi à cet intervalle. Elles tendent donc toutes deux vers $\ell$ ; leur différence tend vers zéro et leurs monotonies sont opposées. **Les enveloppes sont adjacentes si et seulement si $u$ converge ; les trois limites sont alors égales.**

### Q7
#### Solution

Écrivons $m=qn+r$, avec $0\le r<n$. Comme $m\ge 2n$, on peut décomposer $m$ en $q-1$ blocs de longueur $n$ et un bloc de longueur $n+r$. Par applications successives de la sous-additivité,
$$\boxed{u_m\le(q-1)u_n+u_{n+r}.}$$
Posons $M_n=\max\{u_n,\ldots,u_{2n-1}\}$. Comme $q-1=(m-n-r)/n$ et $u_{n+r}\le M_n$, la division par $m$ donne
$$\boxed{\frac{u_m}{m}\le\frac{m-n-r}{m}\,\frac{u_n}{n}+\frac{M_n}{m}.}$$

### Q8
#### Solution

Pour $n=1$, la première inégalité de Q7 donne $u_m\le m u_1$ pour $m\ge2$, et il y a égalité pour $m=1$. Par positivité, **la suite $(u_m/m)$ est bornée entre $0$ et $u_1$**.

Fixons maintenant $n$. Quand $m\to\infty$, le reste $r$ demeure inférieur à $n$, donc $(m-n-r)/m\to1$. De plus, $M_n$ est indépendant de $m$. Le majorant de Q7 tend vers $u_n/n$, d’où
$$\boxed{\limsup_{m\to\infty}\frac{u_m}{m}\le\frac{u_n}{n}.}$$

### Q9
#### Solution

Soit $L=\inf_{n\ge1}u_n/n$. D’après Q8, la limite supérieure de $(u_m/m)$ est au plus $L$. Or $L$ minore tous les termes, donc aussi la limite inférieure. Comme la limite inférieure ne dépasse pas la limite supérieure, elles valent toutes deux $L$. Par Q6,
$$\boxed{\lim_{n\to\infty}\frac{u_n}{n}=\inf_{n\ge1}\frac{u_n}{n}.}$$

## Partie C — Une application probabiliste

### Q10
#### Solution

Si $P(X_1<x)=1$, alors, par identité des lois, chacun des événements $\{X_k<x\}$ est de probabilité $1$. Leur intersection pour $1\le k\le n$ est de probabilité $1$ ; sur celle-ci, la moyenne est strictement inférieure à $x$. Donc **$P(Y_n<x)=1$**.

Si $p=P(X_1\ge x)>0$, l’indépendance donne la probabilité $p^n$ à l’événement où les $n$ premières variables sont toutes au moins égales à $x$. Cet événement implique $Y_n\ge x$, donc
$$\boxed{P(Y_n\ge x)\ge p^n>0.}$$

### Q11
#### Solution

Notons $Z_{m,n}=\frac1n\sum_{k=m+1}^{m+n}X_k$. On a
$$Y_{m+n}=\frac{mY_m+nZ_{m,n}}{m+n},$$
d’où l’inclusion
$$\boxed{\{Y_m\ge x\}\cap\{Z_{m,n}\ge x\}\subseteq\{Y_{m+n}\ge x\}.}$$
Les deux moyennes de gauche portent sur des blocs disjoints de variables indépendantes ; elles sont donc indépendantes. En outre, $Z_{m,n}$ a même loi que $Y_n$. Ainsi,
$$\boxed{P(Y_{m+n}\ge x)\ge P(Y_m\ge x)P(Y_n\ge x).}$$

### Q12
#### Solution

Posons $p_n=P(Y_n\ge x)$. Si $p_1=0$, alors Q10 donne $p_n=0$ pour tout $n$ et la suite étudiée est nulle.

Sinon, tous les $p_n$ sont strictement positifs. La suite $u_n=-\ln p_n$ est à valeurs réelles positives ou nulles, et Q11 donne $u_{m+n}\le u_m+u_n$. Par Q9, $u_n/n$ converge vers $\inf_{k\ge1}u_k/k$. En appliquant la fonction continue $t\mapsto e^{-t}$, on obtient la convergence demandée, avec, dans les deux cas,
$$\boxed{\lim_{n\to\infty}p_n^{1/n}=\sup_{k\ge1}p_k^{1/k}.}$$

## Partie D — Le théorème de Erdös-Szekeres

### Q13
#### Solution

Notons $t_i$ le numéro d’origine du jeton de valeur $b_i$ : c’est le **rang de sa pile** qui doit être $i$, et non son numéro d’origine.

Montrons par récurrence sur $j$ que tout jeton de la pile $j$ termine une extraction décroissante passant successivement par les piles $1$ à $j$. Pour $j=1$, le jeton seul convient.

Supposons la propriété vraie au rang $j$ et considérons un jeton de valeur $z$ déposé dans la pile $j+1$. Au moment de son dépôt, la pile $j$ existait et n’a pas été choisie. La valeur $y$ de son sommet était donc supérieure à $z$, puisque les valeurs sont distinctes. Par hypothèse de récurrence, une extraction décroissante passant par les $j$ premières piles se termine en $y$. Le jeton de valeur $y$ étant antérieur à celui de valeur $z$, l’ajout de $z$ préserve l’ordre des indices et prolonge la décroissance.

En prenant $j=s$, on obtient **une extraction décroissante de longueur $s$, avec un jeton dans chaque pile, se terminant au jeton prescrit de valeur $z$**.

### Q14
#### Solution

Si le nombre de piles est au moins $q+1$, Q13 fournit une extraction décroissante dont on peut garder les $q+1$ premiers termes.

S’il y a au plus $q$ piles, l’une d’elles contient au moins $p+1$ jetons, sans quoi le total ne dépasserait pas $pq$. Lue du bas vers le haut, cette pile respecte l’ordre d’arrivée et ses valeurs sont croissantes. On a donc **une extraction croissante de longueur $p+1$ ou une extraction décroissante de longueur $q+1$**.

## Partie E — Comportement asymptotique d’une suite aléatoire

### Q15
#### Solution

Pour toute position $i$, exactement $(n-1)!$ permutations vérifient $A_i=1$, donc $P(A_i=1)=1/n$. Or $\{A_1=1\}\cap\{A_2=1\}$ est impossible, alors que le produit des deux probabilités vaut $1/n^2>0$. **Les variables ne sont pas mutuellement indépendantes.**

### Q16
#### Solution

Pour des indices d’extraction $s_1<\cdots<s_k$ fixés, il y a $\binom nk$ choix de l’ensemble des valeurs situées à ces positions. Un seul ordre de ces valeurs est croissant. Les autres valeurs se placent de $(n-k)!$ façons. Par uniformité,
$$\boxed{P(A_s)=\frac{\binom nk(n-k)!}{n!}=\frac1{k!}.}$$

La distinction des indices est nécessaire : si « croissante » autorise des répétitions dans $s$, supprimer ces répétitions ne change pas l’événement. Sa probabilité est alors $1/d!$, où $d$ est le nombre d’indices distincts.

### Q17
#### Solution

Soit $\rho(j)=n+1-j$. L’application $\sigma\mapsto\rho\circ\sigma$ est une bijection de $S_n$, donc $\rho\circ B$ est uniforme. Elle renverse l’ordre des valeurs sans changer les positions : la plus longue extraction croissante de $\rho\circ B$ a pour longueur $D_n$. Ainsi **$C_n$ et $D_n$ ont la même loi**.

Pour une permutation fixée, notons $c$ et $d$ ses deux longueurs maximales. Si $cd<n$, ses $cd+1$ premiers termes admettent, par Q14, une extraction croissante de longueur $c+1$ ou décroissante de longueur $d+1$, ce qui est impossible. Ainsi $cd\ge n$. Par l’inégalité arithmético-géométrique, $c+d\ge2\sqrt n$. En prenant l’espérance et en utilisant l’égalité des lois, on obtient même $\mathbb E(C_n)\ge\sqrt n$, donc a fortiori
$$\boxed{\mathbb E(C_n)\ge\frac{\sqrt n}{2}.}$$

### Q18
#### Solution

L’événement $\{C_n\ge k\}$ est la réunion des $A_s$ pour les $\binom nk$ choix de $k$ indices strictement croissants : toute extraction de longueur au moins $k$ peut être tronquée à la longueur $k$. Par sous-additivité des probabilités et par Q16,
$$\boxed{P(C_n\ge k)\le\frac{\binom nk}{k!}.}$$

### Q19
#### Solution

On prolonge la définition par $C_1=1$, longueur associée à l’unique permutation de $S_1$. Posons $t=\alpha e\sqrt n$ et $k=\lceil t\rceil$. C’est l’unique entier tel que $k-1<t\le k$, et il est strictement positif. Comme $C_n$ est entière, $\{C_n\ge t\}=\{C_n\ge k\}$. Si $k>n$, l’événement est vide.

Sinon, on utilise Q18, puis $\binom nk\le n^k/k!$ et la minoration de $k!$ de Q2 :
$$\begin{aligned}
P(C_n\ge t)&\le\frac{n^k}{(k!)^2}\\
&\le\left(\frac{e\sqrt n}{k}\right)^{2k}\\
&\le\alpha^{-2k}.
\end{aligned}$$
Puisque $\alpha>1$ et $k\ge t$, il vient, dans tous les cas,
$$\boxed{P(C_n\ge\alpha e\sqrt n)\le\left(\frac1\alpha\right)^{2\alpha e\sqrt n}.}$$

### Q20
#### Solution

Prenons $\alpha_n=1+n^{-1/4}$ et $t_n=\alpha_n e\sqrt n$. Comme en Q1, on découpe selon le seuil : $C_n\le t_n+n\mathbf{1}_{\{C_n\ge t_n\}}$. En prenant l’espérance, puis en appliquant Q19, on obtient
$$\boxed{\frac{\mathbb E(C_n)}{\sqrt n}\le (1+n^{-1/4})e+\varepsilon_n,}$$
où $\varepsilon_n=\sqrt n\,\alpha_n^{-2\alpha_n e\sqrt n}$. Pour $h\ge0$, l’intégration de $1/(1+t)$ sur $[0,h]$ donne $\ln(1+h)\ge h/(1+h)$. Ainsi $\alpha_n\ln\alpha_n\ge n^{-1/4}$, d’où
$$0\le\varepsilon_n\le\sqrt n\,\exp(-2e n^{1/4})\longrightarrow0.$$

La suite des espérances normalisées est positive et bornée ; sa limite supérieure existe donc dans $\mathbb R$. Par comparaison avec le majorant qui tend vers $e$,
$$\boxed{\limsup_{n\to\infty}\frac{\mathbb E(C_n)}{\sqrt n}\le e.}$$

## Bilan

La sous-additivité identifie la limite de $u_n/n$ à son infimum ; appliquée au logarithme négatif d’une probabilité, elle donne un taux exponentiel. Pour les permutations, le rangement en piles fournit la minoration, tandis que le dénombrement des extractions fournit la majoration : $\mathbb E(C_n)$ est de l’ordre de $\sqrt n$. La dernière majoration porte sur une **limite supérieure**, non sur la valeur d’une limite ordinaire.
