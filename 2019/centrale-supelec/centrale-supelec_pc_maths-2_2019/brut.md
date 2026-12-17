# Centrale-Supélec PC — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve comporte 39 questions, pour une durée de 4 heures, avec calculatrice autorisée. La partie I construit une suite d'entiers $\alpha_n$ à partir des dérivées de $f(x)=(1+\sin x)/\cos x$. La partie II exprime les termes de rang impair à l'aide de la fonction zêta et en déduit leur comportement asymptotique. La partie III identifie $\alpha_n$ au nombre de permutations alternantes montantes de taille $n$, puis étudie la longueur de l'alternance initiale d'une permutation uniforme.

## Partie I — Introduction d'une fonction auxiliaire

**I.A — Dérivées successives**

### Q1
#### Solution

Notons $s=\sin x$ et $c=\cos x$, avec $c>0$ sur $I$. La dérivation du quotient donne pour numérateur de $f'$ l'expression $c^2+s(1+s)=1+s$. En dérivant encore deux fois et en utilisant $c^2=1-s^2$, on obtient **les trois dérivées** :
$$
\begin{aligned}
f'(x)&=\frac{1+s}{c^2},\\
f''(x)&=\frac{c^2+2s(1+s)}{c^3}
       =\frac{(1+s)^2}{c^3},\\
f^{(3)}(x)&=\frac{2(1+s)c^2+3s(1+s)^2}{c^4}
           =\frac{(1+s)^2(2+s)}{c^4}.
\end{aligned}
$$

### Q2
#### Solution

La représentation demandée est vraie au rang zéro avec $P_0(X)=1+X$. Si elle est vraie au rang $n$, la dérivation donne
$$
f^{(n+1)}(x)=\frac{c^2P'_n(s)+(n+1)sP_n(s)}{c^{n+2}}.
$$
La récurrence est donc établie en posant
$$\boxed{P_{n+1}(X)=(1-X^2)P'_n(X)+(n+1)XP_n(X).}$$
D'après Q1, les premiers polynômes sont
$$
\begin{aligned}
P_0(X)&=1+X,\\
P_1(X)&=1+X,\\
P_2(X)&=(1+X)^2,\\
P_3(X)&=(1+X)^2(2+X).
\end{aligned}
$$

### Q3
#### Solution

$P_1$ vérifie les propriétés annoncées. Supposons-les vraies pour $P_n$, avec $n\geq 1$. Dans la récurrence de Q2, l'image d'un monôme $X^k$, pour $0\leq k\leq n$, est
$$
kX^{k-1}+(n+1-k)X^{k+1},
$$
le premier terme étant omis pour $k=0$. Les deux multiplicateurs sont des entiers naturels. De plus, seul le monôme dominant $X^n$ contribue au degré $n+1$, avec le coefficient $n+1-n=1$. Ainsi, par récurrence, **$P_n$ est unitaire de degré $n$, à coefficients dans $\mathbb N$, pour tout $n\geq 1$.**

### Q4
#### Solution

Puisque $(1+s)^2+c^2=2(1+s)$, la formule de Q1 donne
$$\boxed{f(x)^2+1=2f'(x).}$$

### Q5
#### Solution

En $x=0$, Q4 donne $\boxed{2\alpha_1=\alpha_0^2+1}$ ; en particulier $\alpha_0=\alpha_1=1$. Pour $n\geq 1$, la dérivée d'ordre $n$ de la constante est nulle. Par la formule de Leibniz appliquée à $f^2$ puis évaluée en zéro,
$$\boxed{2\alpha_{n+1}=\sum_{k=0}^n\binom nk\alpha_k\alpha_{n-k}.}$$

**I.B — Développement en série entière**

### Q6
#### Solution

La fonction $f$ est de classe $\mathcal C^\infty$ sur $I$. Pour $0\leq x<\pi/2$, la formule de Taylor avec reste intégral donne
$$
f(x)-\sum_{n=0}^N\frac{\alpha_n}{n!}x^n
=\frac{1}{N!}\int_0^x(x-u)^N f^{(N+1)}(u)\,du.
$$
Sur $[0,x]$, le numérateur $P_{N+1}(\sin u)$ est positif ou nul par Q3, et le dénominateur $\cos^{N+2}u$ est strictement positif. Le reste est donc positif ou nul :
$$\boxed{\sum_{n=0}^N\frac{\alpha_n}{n!}x^n\leq f(x).}$$

### Q7
#### Solution

À $x$ fixé dans $[0,\pi/2[$, les sommes partielles sont croissantes puisque les $\alpha_n$ sont positifs ou nuls. Elles sont majorées par Q6, donc convergent. La convergence en tout point de cet intervalle entraîne
$$\boxed{R\geq \pi/2.}$$

### Q8
#### Solution

Sur $I$, on est à l'intérieur de l'intervalle de convergence. Par dérivation terme à terme, le coefficient de $x^n/n!$ dans $2g'$ est $2\alpha_{n+1}$. Par produit de Cauchy, celui de $g^2$ est
$$
\sum_{k=0}^n\binom nk\alpha_k\alpha_{n-k}.
$$
D'après Q5, la différence vaut $0$ pour $n\geq 1$ et $1$ pour $n=0$. Ainsi
$$\boxed{2g'=g^2+1\quad\text{sur }I.}$$

### Q9
#### Solution

D'après Q4 et Q8, les fonctions $\arctan f$ et $\arctan g$ ont toutes deux pour dérivée $1/2$ sur $I$. Elles coïncident en zéro, où elles valent $\pi/4$, donc sur tout l'intervalle. L'injectivité de l'arctangente donne
$$\boxed{f=g\quad\text{sur }I.}$$

### Q10
#### Solution

Si $R>\pi/2$, la somme $g$ serait continue et finie en $\pi/2$. Or, lorsque $x\to(\pi/2)^-$, le numérateur de $f$ tend vers $2$ et son dénominateur vers $0$ par valeurs positives. La divergence de $f$ vers $+\infty$ contredit Q9. Avec Q7,
$$\boxed{R=\pi/2.}$$

**I.C — Partie paire et partie impaire du développement en série entière**

### Q11
#### Solution

Si $h=p+i$ avec les parités demandées, alors $h(-x)=p(x)-i(x)$. Par addition et soustraction, on obtient nécessairement
$$
\begin{aligned}
p(x)&=\frac{h(x)+h(-x)}{2},\\
i(x)&=\frac{h(x)-h(-x)}{2}.
\end{aligned}
$$
Réciproquement, ces fonctions sont respectivement paire et impaire, et leur somme vaut $h$. **La décomposition existe et est unique.**

### Q12
#### Solution

Dans $f=1/\cos+\tan$, le premier terme est pair et le second impair. Dans la série de $f$, les puissances paires et impaires donnent ces mêmes parties par Q11. Ainsi, pour $x\in I$,
$$\boxed{\tan x=\sum_{n=0}^{\infty}\frac{\alpha_{2n+1}}{(2n+1)!}x^{2n+1}.}$$
$$\boxed{\frac{1}{\cos x}=\sum_{n=0}^{\infty}\frac{\alpha_{2n}}{(2n)!}x^{2n}.}$$

### Q13
#### Solution

La dérivée d'ordre $n$ en zéro est $n!$ fois le coefficient de $x^n$ dans la série de $t$. Elle est donc nulle pour $n$ pair et vaut $\alpha_n$ pour $n$ impair :
$$\boxed{t^{(n)}(0)=\frac{1-(-1)^n}{2}\,\alpha_n.}$$

### Q14
#### Solution

$$\boxed{t'=1+t^2.}$$

### Q15
#### Solution

Pour $n\geq 1$, dérivons Q14 à l'ordre $2n$ et évaluons en zéro. Par Leibniz,
$$
\alpha_{2n+1}=\sum_{j=0}^{2n}\binom{2n}{j}t^{(j)}(0)t^{(2n-j)}(0).
$$
D'après Q13, seuls les indices impairs $j=2k-1$ contribuent. Il vient
$$\boxed{\alpha_{2n+1}=\sum_{k=1}^{n}\binom{2n}{2k-1}\alpha_{2k-1}\alpha_{2n-2k+1}.}$$

## Partie II — Équivalent de $\alpha_{2n+1}$

**II.A — La fonction zêta**

### Q16
#### Solution

Pour $a>1$ et $s\geq a$, on a $0<k^{-s}\leq k^{-a}$. La série de Riemann de terme général $k^{-a}$ converge. La série définissant $\zeta$ converge donc normalement sur $[a,+\infty[$, et ses termes sont continus. Sa somme y est continue pour tout $a>1$ : **$\zeta$ est continue sur $]1,+\infty[$.**

### Q17
#### Solution

Par décroissance de $u\mapsto u^{-s}$, pour $s>1$,
$$
\int_2^\infty u^{-s}\,du
\leq \sum_{k=2}^{\infty}k^{-s}
\leq \int_1^\infty u^{-s}\,du .
$$
Les bornes valent respectivement $2^{1-s}/(s-1)$ et $1/(s-1)$. La somme encadrée tend vers zéro, d'où
$$\boxed{\lim_{s\to+\infty}\zeta(s)=1.}$$

### Q18
#### Solution

La somme sur les entiers pairs vaut $2^{-s}\zeta(s)$. En la retranchant de $\zeta(s)$, on obtient la somme sur les impairs, donc
$$\boxed{C(s)=1-2^{-s}.}$$

**II.B — Une formule pour la fonction cosinus**

### Q19
#### Solution

Posons $w_n(t)=\cos^n t$ et $v(t)=\cos(2xt)$. Pour $n\geq 2$,
$$
w_n''=n(n-1)w_{n-2}-n^2w_n.
$$
Deux intégrations par parties donnent $\int_0^{\pi/2}w_n''v=\int_0^{\pi/2}w_nv''$ : en zéro, $w_n'$ et $v'$ sont nuls ; en $\pi/2$, $w_n$ et $w_n'$ sont nuls. Comme $v''=-4x^2v$, il vient
$$\boxed{\left(1-\frac{4x^2}{n^2}\right)I_n(x)=\frac{n-1}{n}I_{n-2}(x).}$$
En $x=0$, cette relation donne $I_n(0)=\frac{n-1}{n}I_{n-2}(0)$. Ces intégrales sont strictement positives, d'où la forme normalisée
$$\boxed{\left(1-\frac{4x^2}{n^2}\right)\frac{I_n(x)}{I_n(0)}=\frac{I_{n-2}(x)}{I_{n-2}(0)}.}$$

### Q20
#### Solution

En appliquant Q19 aux indices $2,4,\ldots,2n$, on obtient
$$
\frac{I_0(x)}{I_0(0)}
=\frac{I_{2n}(x)}{I_{2n}(0)}\prod_{k=1}^n\left(1-\frac{x^2}{k^2}\right).
$$
Or $I_0(0)=\pi/2$ et, pour $x\ne 0$, $I_0(x)=\sin(\pi x)/(2x)$. On en déduit
$$\boxed{\sin(\pi x)=\pi x\,\frac{I_{2n}(x)}{I_{2n}(0)}\prod_{k=1}^n\left(1-\frac{x^2}{k^2}\right).}$$
Pour $x=0$, les deux membres sont nuls.

### Q21
#### Solution

**Le facteur $1/2$ figurant dans le texte fourni est en trop.** Pour $0<x<1$, Q20 montre que $I_{2n}(x)>0$, car le sinus et tous les facteurs du produit y sont strictement positifs. Écrivons
$$
\cos(\pi x)=\frac{\sin(2\pi x)}{2\sin(\pi x)}.
$$
On applique Q20 au couple $(2n,2x)$ au numérateur et au couple $(n,x)$ au dénominateur. Les préfacteurs $2\pi x$ se simplifient, ainsi que les facteurs d'indices pairs du produit au numérateur avec le produit au dénominateur. L'identité exacte est donc
$$\boxed{\cos(\pi x)=\frac{I_{4n}(2x)I_{2n}(0)}{I_{4n}(0)I_{2n}(x)}\prod_{p=1}^n\left(1-\frac{4x^2}{(2p-1)^2}\right).}$$
Par continuité des intégrales en $x$, le membre de droite tend vers $1$ lorsque $x\to0^+$. Avec le facteur supplémentaire du texte, il tendrait vers $1/2$.

**II.C — Un autre développement de tangente**

### Q22
#### Solution

Pour $n\geq 1$ et $s>1$, la décroissance de $u\mapsto(2u-1)^{-s}$ sur $[n,+\infty[$ donne
$$
\sum_{k=n+1}^\infty (2k-1)^{-s}\leq \int_n^\infty(2u-1)^{-s}\,du.
$$
Après intégration,
$$\boxed{\sum_{k=n+1}^\infty \frac{1}{(2k-1)^s}\leq \frac{1}{2(s-1)(2n-1)^{s-1}}.}$$

### Q23
#### Solution

Posons $T_n=\sum_{k=n+1}^\infty(2k-1)^{-2}$, fini même pour $n=0$ par comparaison à $\zeta(2)$. Pour $p\geq 1$, la somme des $(2k-1)^{-2p}$ sur ces mêmes indices est majorée par $T_n$. Sur $J=[0,1/2[$, les termes définissant $S_n$ sont donc positifs ou nuls et les sommes partielles en $p$ sont majorées par
$$
8xT_n\sum_{p=1}^\infty (4x^2)^{p-1}=\frac{8xT_n}{1-4x^2}.
$$
Ainsi **$S_n$ est définie sur $J$ pour tout $n\in\mathbb N$.**

### Q24
#### Solution

Pour $n\geq 1$, Q22 appliquée à $s=2$ donne $T_n\leq 1/[2(2n-1)]$. Par Q23,
$$
0\leq S_n(x)\leq\frac{4x}{(1-4x^2)(2n-1)}.
$$
Le majorant tend vers zéro à $x\in J$ fixé. **La suite $(S_n)$ converge simplement vers zéro sur $J$.**

### Q25
#### Solution

Les fonctions $I_m$ sont dérivables sous le signe intégral : l'intégrande et sa dérivée partielle en $x$ sont continues, et cette dérivée est majorée en valeur absolue par $2t$ sur $[0,\pi/2]$. Par Q20, $I_{2n}(x)$ et $I_{4n}(2x)$ sont strictement positives pour $x\in J$, car $x,2x\in[0,1[$. Les facteurs du produit de Q21 sont également strictement positifs.

En prenant le logarithme de l'identité corrigée de Q21 puis en dérivant, on obtient pour $0<x<1/2$ :
$$\boxed{\pi\tan(\pi x)=-\frac{2I'_{4n}(2x)}{I_{4n}(2x)}+\frac{I'_{2n}(x)}{I_{2n}(x)}+\sum_{k=1}^n\frac{8x}{(2k-1)^2-4x^2}.}$$
L'égalité s'étend en zéro par continuité. Une constante multiplicative n'intervient pas dans une dérivée logarithmique.

### Q26
#### Solution

Pour $x\in J$, le développement géométrique donne
$$
\frac{8x}{(2k-1)^2-4x^2}
=\sum_{p=1}^\infty \frac{2^{2p+1}x^{2p-1}}{(2k-1)^{2p}}.
$$
On somme sur les $n$ indices de Q25 puis on ajoute $S_n(x)$, ce qui complète la somme sur $k$ à tous les $k\geq 1$. Par Q18,
$$
2^{2p+1}\sum_{k=1}^\infty(2k-1)^{-2p}=2(2^{2p}-1)\zeta(2p).
$$
Ainsi
$$\boxed{\pi\tan(\pi x)+S_n(x)=-\frac{2I'_{4n}(2x)}{I_{4n}(2x)}+\frac{I'_{2n}(x)}{I_{2n}(x)}+\sum_{p=1}^\infty 2(2^{2p}-1)\zeta(2p)x^{2p-1}.}$$

### Q27
#### Solution

La fonction $t\mapsto\sin t-t\cos t$ s'annule en zéro et sa dérivée $t\sin t$ est positive ou nulle sur $[0,\pi/2]$. Donc
$$\boxed{t\cos t\leq\sin t\quad(0\leq t\leq\pi/2).}$$

### Q28
#### Solution

Pour $0\leq x\leq 1$, on a $\sin(2xt)\geq 0$ sur l'intervalle d'intégration. La dérivation sous l'intégrale et Q27 donnent, pour $n\geq 1$,
$$
\begin{aligned}
-I'_n(x)
&=\int_0^{\pi/2}2t\sin(2xt)\cos^n t\,dt\\
&\leq 2\int_0^{\pi/2}\sin(2xt)\sin t\cos^{n-1}t\,dt\\
&=-\frac{2}{n}\int_0^{\pi/2}\sin(2xt)(\cos^n t)'\,dt\\
&=\frac{4x}{n}I_n(x).
\end{aligned}
$$
Le terme de bord est nul aux deux extrémités. La première intégrale est positive ou nulle, strictement positive pour $0<x\leq 1$. Par conséquent
$$\boxed{0\leq -I'_n(x)\leq \frac{4x}{n}I_n(x).}$$
On a $I_n(x)>0$ pour $x>0$ par cet encadrement, et aussi $I_n(0)>0$ par définition. Après division, la valeur absolue du quotient est majorée par $4x/n$, d'où
$$\boxed{\lim_{n\to\infty}\frac{I'_n(x)}{I_n(x)}=0\quad(x\in[0,1]).}$$

### Q29
#### Solution

Pour $x\in J$ fixé, les quotients de Q26 tendent vers zéro par Q28 appliquée en $2x$ et en $x$. De plus $S_n(x)\to 0$ par Q24. La série en $p$ étant indépendante de $n$, il reste
$$\boxed{\pi\tan(\pi x)=\sum_{p=1}^{\infty}2(2^{2p}-1)\zeta(2p)x^{2p-1}.}$$

**II.D — Un équivalent de $\alpha_{2n+1}$**

### Q30
#### Solution

Pour $|x|<1/2$, Q12 donne comme coefficient de $x^{2n+1}$ dans $\pi\tan(\pi x)$ le nombre $\pi^{2n+2}\alpha_{2n+1}/(2n+1)!$. Dans Q29, le même degré correspond à $p=n+1$. Les deux séries entières coïncidant sur $[0,1/2[$, l'unicité des coefficients donne
$$\boxed{\alpha_{2n+1}=\frac{2(2^{2n+2}-1)(2n+1)!}{\pi^{2n+2}}\,\zeta(2n+2)\quad(n\geq 0).}$$

### Q31
#### Solution

On a $\zeta(2n+2)\to 1$ par Q17 et $2^{2n+2}-1\sim 2^{2n+2}$. Par conséquent
$$\boxed{\alpha_{2n+1}\sim 2\left(\frac{2}{\pi}\right)^{2n+2}(2n+1)!.}$$

## Partie III — Permutations alternantes

**III.A — Dénombrement des permutations alternantes**

### Q32
#### Solution

Pour une alternance montante de taille $2$ ou $3$, le maximum est en deuxième position. Pour la taille $4$, il est en deuxième position, auquel cas les deux dernières valeurs sont en ordre croissant, ou en dernière position, auquel cas le préfixe est alternant montant de taille $3$. On obtient la liste exhaustive :

| Taille | Permutations alternantes montantes |
|---|---|
| $2$ | $(1,2)$ |
| $3$ | $(1,3,2)$ ; $(2,3,1)$ |
| $4$ | $(1,3,2,4)$ ; $(2,3,1,4)$ ; $(1,4,2,3)$ ; $(2,4,1,3)$ ; $(3,4,1,2)$ |

### Q33
#### Solution

L'application qui à $\sigma$ associe la permutation $\tau$ définie par $\tau(j)=n+1-\sigma(j)$ inverse toutes les inégalités. Étant sa propre réciproque, elle réalise **une bijection entre permutations alternantes montantes et descendantes**, d'où l'égalité des effectifs.

### Q34
#### Solution

Écrivons $A=\{a_1,\ldots,a_k\}$ avec $a_1<\cdots<a_k$. L'application $\sigma\mapsto(a_{\sigma(1)},\ldots,a_{\sigma(k)})$ est une bijection entre permutations de $\{1,\ldots,k\}$ et listes sans répétition de longueur $k$ sur $A$. Elle conserve toutes les comparaisons, donc **le nombre de listes alternantes montantes est $\beta_k$.**

### Q35
#### Solution

Fixons le maximum $n+1$ en position $k+1$. Il y a $\binom nk$ choix des valeurs à sa gauche ; celles à sa droite sont alors déterminées. Les comparaisons adjacentes au maximum sont imposées : on monte pour l'atteindre s'il y a un terme à gauche, et on descend pour le quitter s'il y a un terme à droite. L'alternance impose donc le sens de chacun des deux blocs de longueur au moins deux. Par Q33 et Q34, on a $\beta_k$ ordres possibles à gauche et $\beta_{n-k}$ à droite. La convention des tailles $0$ et $1$ couvre les blocs vides ou réduits à un élément.

Ces choix donnent chacun une permutation alternante et la décomposition est unique. Comme $n+1\geq 2$, les deux types d'alternance sont disjoints et leur effectif total est $2\beta_{n+1}$. En sommant sur $k$,
$$\boxed{2\beta_{n+1}=\sum_{k=0}^n\binom nk\beta_k\beta_{n-k}\quad(n\geq 1).}$$

### Q36
#### Solution

Les valeurs initiales $\beta_0=\beta_1=1$ sont celles de $\alpha_0,\alpha_1$. Q5 et Q35 donnent la même récurrence, qui détermine le terme de rang $n+1$ à partir des précédents. Par récurrence forte,
$$\boxed{\beta_n=\alpha_n\quad(n\in\mathbb N).}$$

**III.B — Permutations aléatoires**

### Q37
#### Solution

Par uniformité et par Q36, $p_n=\alpha_n/n!$, ce qui vaut aussi aux rangs $0$ et $1$. Comme $1<\pi/2$, la série de somme $g(1)$ converge. Son terme général $p_n$ tend donc vers zéro. En divisant l'équivalent de Q31 par $(2n+1)!$, on trouve
$$\boxed{p_{2n+1}\sim 2\left(\frac{2}{\pi}\right)^{2n+2}.}$$

### Q38
#### Solution

L'événement $M_n>i$ signifie que les $i$ premières valeurs forment un préfixe alternant montant. Pour $2\leq i\leq n$, on choisit leurs valeurs de $\binom ni$ façons, puis leur ordre de $\beta_i$ façons par Q34 ; les autres valeurs se placent de $(n-i)!$ façons. Ainsi
$$
\mathbb P(M_n>i)=\frac{\binom ni\beta_i(n-i)!}{n!}=\frac{\beta_i}{i!}.
$$
Pour $i=0,1$, l'événement est certain. Avec les conventions du sujet,
$$\boxed{\mathbb P(M_n>i)=p_i\quad(0\leq i\leq n).}$$

### Q39
#### Solution

Comme $M_n$ est entière et comprise entre $2$ et $n+1$, on a $M_n=\sum_{i=0}^n\mathbf 1_{\{M_n>i\}}$. En prenant l'espérance et en utilisant Q38,
$$\boxed{\mathbb E(M_n)=\sum_{i=0}^n p_i.}$$
Il s'agit de la somme partielle de la série de $g$ en $1$. Par Q9,
$$\boxed{\lim_{n\to\infty}\mathbb E(M_n)=\frac{\sin(1)+1}{\cos(1)}.}$$

## Bilan

La même récurrence détermine les dérivées $\alpha_n$ et les effectifs $\beta_n$. Après division par $n!$, les coefficients de $f$ deviennent donc les probabilités $p_n$. Le développement de la tangente précise leur décroissance aux rangs impairs, tandis que la valeur de $f$ en $1$ donne la limite de l'espérance.
