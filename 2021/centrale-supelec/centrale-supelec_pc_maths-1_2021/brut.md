# Centrale-Supélec PC — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f5291451ff71358ffcf96791a11b5a42ca020c9d#diff-ca9321c0440848b6f4ebe47e3e88c08aca797b4bbcfe3216ca0c83c9a7f1db17) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. La partie I (Q1 à Q20) détermine la loi du premier retour d'une marche aléatoire sur $\mathbb Z$ à l'aide des chemins de Dyck. La partie II (Q21 à Q26), indépendante, exprime un déterminant de Gram dans une base orthogonale. La partie III (Q27 à Q37) identifie les nombres de Catalan aux moments d'un produit scalaire et en déduit deux déterminants de Hankel.

On note $q=1-p$ et $a=pq$.

## Partie I — Étude d'une marche aléatoire sur $\mathbb Z$

### I.A – Espérance et variance de $S_n$

### Q1
#### Solution

$Y_n$ est la somme des indicatrices des événements $(X_k=1)$ pour $1\le k\le n$. Elles sont indépendantes, de même loi de Bernoulli de paramètre $p$. Ainsi **$Y_n$ suit la loi binomiale $\mathcal B(n,p)$** :

$$\mathbb P(Y_n=k)=\binom nk p^kq^{n-k}\qquad(0\le k\le n).$$

Ses moments sont

$$\begin{aligned}
\mathbb E(Y_n)&=np,\\
\operatorname{Var}(Y_n)&=npq.
\end{aligned}$$

### Q2
#### Solution

Il y a $Y_n$ sauts de $+1$ et $n-Y_n$ sauts de $-1$. Par conséquent,

$$\boxed{S_n=2Y_n-n}$$

La transformation affine donne

$$\begin{aligned}
\mathbb E(S_n)&=n(2p-1),\\
\operatorname{Var}(S_n)&=4npq.
\end{aligned}$$

Comme $S_n+n=2Y_n$ est pair, **$S_n$ et $n$ ont même parité**.

### I.B – Chemins de Dyck et loi du premier retour à l'origine

### Q3
#### Solution

**$C_3=5$.** Voici les cinq chemins, séparés par des barres verticales ; chaque trait oblique représente un pas.

```text
  /\   |        |        |        |
 /  \  |  /\/\  |  /\    |    /\  |
/    \ | /    \ | /  \/\ | /\/  \ | /\/\/\
```

### Q4
#### Solution

Le schéma de la décomposition au dernier zéro précédant l'arrivée est le suivant :

```text
                      (2r+1,1) --- β, à hauteur ≥ 1 --- (2n+1,1)
                         /                                  \
(0,0) --- α --- (2r,0)                                       (2n+2,0)
```

Depuis la hauteur $0$ à l'instant $2r$, seule une montée est permise. Symétriquement, pour arriver à $0$ à l'instant $2n+2$, il faut descendre depuis $1$. Ainsi **$\gamma_{2r+1}=1$ et $\gamma_{2n+2}=-1$.**

Le préfixe $\alpha$ reste à hauteur positive ou nulle et finit à $0$. Entre les instants $2r+1$ et $2n+1$ inclus, la hauteur est au moins $1$ : un zéro y serait nécessairement d'indice pair, en contradiction avec la maximalité de $r$. En abaissant cette portion d'une unité, on obtient $\beta$, qui part de $0$, reste à hauteur positive ou nulle et finit à $0$. **$\alpha$ et $\beta$ sont des chemins de Dyck**, de longueurs respectives $2r$ et $2(n-r)$.

### Q5
#### Solution

Un chemin revenant à zéro après $2n$ pas comporte $n$ montées et $n$ descentes. Par indépendance des sauts prescrits aux instants $t+1,\ldots,t+2n$,

$$\boxed{\mathbb P(A_{t,\gamma})=p^nq^n=a^n}$$

### Q6
#### Solution

D'après Q2, un retour ne peut se produire qu'à un instant pair ; la valeur conventionnelle $0$ est aussi paire.

Pour un premier retour à $2n+2$, toutes les hauteurs intermédiaires sont de même signe strict, car les pas sont unitaires. Dans le cas positif, le chemin s'écrit $(+1,\beta,-1)$, où $\beta$ est un chemin de Dyck de longueur $2n$ parcouru à partir de la hauteur $1$. Réciproquement, chaque tel $\beta$ convient. Dans le cas négatif, on obtient les opposés de ces chemins. Chaque trajet comporte $n+1$ montées et $n+1$ descentes. En sommant sur les $2C_n$ événements disjoints, y compris pour $n=0$ avec le chemin vide, on obtient

$$\boxed{\mathbb P(T=2n+2)=2C_n p^{n+1}(1-p)^{n+1}}$$

### I.B.1) Série génératrice des nombres de Catalan

### Q7
#### Solution

D'après Q4, le dernier zéro avant l'arrivée détermine une écriture unique $\gamma=(\alpha,+1,\beta,-1)$. On autorise le chemin vide pour $\alpha$ si $r=0$, pour $\beta$ si $r=n$. Réciproquement, toute paire de chemins de Dyck de longueurs $2r$ et $2(n-r)$ donne par cette construction un chemin dont le dernier zéro avant l'arrivée est $2r$. La somme des effectifs de ces classes disjointes donne

$$\boxed{C_{n+1}=\sum_{r=0}^n C_r C_{n-r}\qquad(n\ge0)}$$

### Q8
#### Solution

Les $C_n$ ne dépendent pas de $p$. Prenons $p=1/2$ dans Q6. Pour tout $N\ge0$,

$$\begin{aligned}
\sum_{n=0}^N\frac{C_n}{4^n}
 &=2\sum_{n=0}^N\mathbb P(T=2n+2)\\
 &\le 2.
\end{aligned}$$

Les sommes partielles sont croissantes et majorées : **la série converge**.

### Q9
#### Solution

Sur $I=[-1/4,1/4]$, on a $\sup_{t\in I}|C_nt^n|=C_n/4^n$. La série de ces normes converge par Q8. Il y a donc **convergence normale sur $I$** ; en particulier, $f$ est continue sur $I$.

### Q10
#### Solution

Pour $|t|\le1$, l'argument $at^2$ appartient à $[0,1/4]$ puisque $a\le1/4$. Par Q6,

$$\begin{aligned}
G_T(t)
 &=\mathbb P(T=0)+\sum_{n=0}^{\infty}2C_n a^{n+1}t^{2n+2}\\
 &=\mathbb P(T=0)+2at^2 f(at^2).
\end{aligned}$$

Ainsi,

$$\boxed{G_T(t)=\mathbb P(T=0)+g(at^2)}$$

### Q11
#### Solution

Si $p\ne1/2$, alors $a<1/4$. Par Q9, $\sum C_nx^n$ converge absolument pour $|x|\le1/4$. La série en $t$ de Q10 converge donc absolument dès que $at^2\le1/4$, soit pour $|t|\le1/(2\sqrt a)$. Son rayon est donc strictement supérieur à $1$. La série dérivée converge en $1$, ce qui donne

$$\sum_{k\ge1}k\mathbb P(T=k)<\infty.$$

Ainsi **$T$ admet une espérance**.

### Q12
#### Solution

Pour tout $t\in I$, la convergence absolue autorise le produit de Cauchy. Par Q7,

$$\begin{aligned}
t f(t)^2
 &=\sum_{n=0}^{\infty}\left(\sum_{r=0}^n C_rC_{n-r}\right)t^{n+1}\\
 &=f(t)-1.
\end{aligned}$$

En multipliant par $4t$ et en utilisant $g(t)=2tf(t)$, on obtient

$$\boxed{g(t)^2=2g(t)-4t}$$

### Q13
#### Solution

L'équation précédente s'écrit $(g(t)-1)^2=1-4t$. Pour $t<1/4$, on prend pour $\varepsilon(t)$ le signe de $g(t)-1$. Au point $1/4$, on a $g(1/4)=1$ et les deux choix de signe conviennent. On a ainsi une fonction à valeurs dans $\{-1,1\}$ vérifiant

$$\boxed{g(t)=1+\varepsilon(t)\sqrt{1-4t}\qquad(t\in I)}$$

### Q14
#### Solution

Sur $[-1/4,1/4[$, le quotient $\varepsilon(t)=(g(t)-1)/\sqrt{1-4t}$ est continu par Q9. Cette fonction continue sur un intervalle, à valeurs dans $\{-1,1\}$, est constante par le théorème des valeurs intermédiaires. Or $g(0)=0$, donc $\varepsilon(0)=-1$. Compte tenu de $g(1/4)=1$,

$$\boxed{g(t)=1-\sqrt{1-4t}\qquad(t\in I)}$$

### Q15
#### Solution

On a $G_T(1)=1$. Les questions 10 et 14 donnent

$$\boxed{\mathbb P(T\ne0)=1-\sqrt{1-4p(1-p)}}$$

Comme $1-4p(1-p)=(2p-1)^2$, la probabilité de non-retour vaut $|2p-1|$. **Pour $p=1/2$, la particule revient presque sûrement à l'origine.**

### Q16
#### Solution

Si $p=1/2$, Q10 et Q15 donnent $G_T(t)=1-\sqrt{1-t^2}$. Pour $0<t<1$,

$$G_T'(t)=\frac{t}{\sqrt{1-t^2}}.$$

Si $\mathbb E(T)$ était finie, la dérivation de la série entière à l'intérieur de son intervalle de convergence donnerait $G_T'(t)\le\sum_{k\ge1}k\mathbb P(T=k)$. Or $G_T'(t)$ tend vers $+\infty$ lorsque $t$ tend vers $1$ par valeurs inférieures. **$T$ n'admet donc pas d'espérance finie.**

### I.C – Expression des nombres de Catalan et équivalent

### Q17
#### Solution

Le développement en série entière de $(1+x)^{1/2}$ est valable pour $|x|<1$. Le coefficient de $x^{n+1}$ est

$$a_n=\frac{\prod_{j=0}^n(1/2-j)}{(n+1)!}.$$

En utilisant $\prod_{j=1}^n(2j-1)=(2n)!/(2^n n!)$, avec produit vide pour $n=0$, on obtient

$$\boxed{a_n=\frac{(-1)^n}{2\,4^n(n+1)}\binom{2n}{n}}$$

### Q18
#### Solution

Pour $|t|<1/4$, on substitue $x=-4t$ dans Q17 et on utilise Q14 :

$$2\sum_{n=0}^{\infty}C_nt^{n+1}=-\sum_{n=0}^{\infty}a_n(-4t)^{n+1}.$$

Par unicité des coefficients, $2C_n=-a_n(-4)^{n+1}$. Ainsi

$$\boxed{C_n=\frac{1}{n+1}\binom{2n}{n}\qquad(n\ge0)}$$

### Q19
#### Solution

La formule de Stirling est $n!\sim\sqrt{2\pi n}(n/e)^n$ lorsque $n\to+\infty$. Appliquée à $(2n)!/(n!)^2$, elle donne $\binom{2n}{n}\sim 4^n/\sqrt{\pi n}$. Par Q18,

$$\boxed{C_n\sim\frac{4^n}{\sqrt{\pi}\,n^{3/2}}}$$

### Q20
#### Solution

D'après Q6 et Q19, le terme de la série définissant l'espérance vérifie

$$\begin{aligned}
(2n+2)\mathbb P(T=2n+2)
 &=4(n+1)C_na^{n+1}\\
 &\sim\frac{4a}{\sqrt{\pi}}\frac{(4a)^n}{\sqrt n}.
\end{aligned}$$

Si $p\ne1/2$, alors $4a<1$ et la série converge par comparaison géométrique. Si $p=1/2$, l'équivalent est $1/\sqrt{\pi n}$, terme d'une série de Riemann divergente. On retrouve que **l'espérance est finie si et seulement si $p\ne1/2$**.

## Partie II — Calcul d'un déterminant à l'aide d'un système orthogonal

### II.A – Définition et propriétés d'un système orthogonal

### Q21
#### Solution

Les polynômes $V_0,\ldots,V_n$ ont des degrés distincts : dans toute combinaison linéaire non triviale, le terme de plus haut degré ne peut s'annuler. La famille est donc libre. Elle compte $n+1$ éléments dans $\mathbb R_n[X]$, de dimension $n+1$, et elle est orthogonale par hypothèse. C'est donc **une base orthogonale de $\mathbb R_n[X]$**.

### Q22
#### Solution

Si $n\ge1$, tout $P$ de degré strictement inférieur à $n$ est combinaison linéaire de $V_0,\ldots,V_{n-1}$ par Q21. Chacun étant orthogonal à $V_n$, la bilinéarité donne

$$\boxed{(V_n\mid P)=0}$$

Pour $n=0$, seul le polynôme nul est à considérer.

### Q23
#### Solution

$V_n$ et $W_n$ étant unitaires de même degré, $R=V_n-W_n$ est nul ou de degré strictement inférieur à $n$. Par Q22 appliquée aux deux systèmes, $(V_n\mid R)$ et $(W_n\mid R)$ sont nuls. Leur différence vaut $\|R\|^2$, donc $R=0$. Ainsi **$W_n=V_n$ pour tout $n$**.

### II.B – Expression de $\det G_n$ à l'aide de la suite $(V_n)_{n\in\mathbb N}$

### Q24
#### Solution

$q_{i,j}$ est le coefficient de $X^{i-1}$ dans $V_{j-1}$. Il est nul pour $i>j$ et vaut $1$ pour $i=j$, puisque $V_{j-1}$ est unitaire de degré $j-1$. Donc **$Q_n$ est triangulaire supérieure à diagonale unité**, et

$$\boxed{\det Q_n=1}$$

### Q25
#### Solution

Par bilinéarité,

$$\begin{aligned}
(Q_n^\top G_nQ_n)_{ij}
 &=\sum_{r,s=1}^{n+1}q_{r,i}(X^{r-1}\mid X^{s-1})q_{s,j}\\
 &=(V_{i-1}\mid V_{j-1}).
\end{aligned}$$

On a donc **$Q_n^\top G_nQ_n=G'_n$**.

### Q26
#### Solution

Comme $\det Q_n=1$, Q25 donne $\det G'_n=\det G_n$. Or $G'_n$ est diagonale, de termes diagonaux $\|V_i\|^2$ pour $0\le i\le n$. Ainsi

$$\boxed{\det G_n=\prod_{i=0}^n\|V_i\|^2}$$

## Partie III — Déterminant de Hankel des nombres de Catalan

### III.A – Produit scalaire

### Q27
#### Solution

Le produit $x\mapsto P(4x)Q(4x)$ est continu, donc borné en valeur absolue par une constante $M$ sur $[0,1]$. Pour $0<x\le1$,

$$\left|P(4x)Q(4x)\frac{\sqrt{1-x}}{\sqrt{x}}\right|\le Mx^{-1/2}.$$

La fonction considérée est continue sur $]0,1]$ et le majorant est intégrable : **elle est intégrable sur $]0,1]$**.

### Q28
#### Solution

La forme est bien définie par Q27, symétrique et bilinéaire par les propriétés du produit et de l'intégrale. Pour $P=Q$, l'intégrande est positif ou nul. Si $(P\mid P)=0$, cet intégrande, continu et positif ou nul sur $]0,1[$, y est identiquement nul. Le poids étant strictement positif sur cet intervalle, $P$ s'annule sur $]0,4[$, donc $P=0$. La forme est définie positive : **c'est un produit scalaire**.

### III.B – Système orthogonal

### Q29
#### Solution

$U_0$ et $U_1$ sont unitaires de degrés $0$ et $1$. Si la propriété est acquise aux rangs $n$ et $n+1$, le terme dominant de $(X-2)U_{n+1}$ est $X^{n+2}$ et ne peut être modifié par la soustraction de $U_n$. Par récurrence, **$U_n$ est unitaire de degré $n$**.

Les valeurs $u_n=U_n(0)$ vérifient $u_{n+2}=-2u_{n+1}-u_n$, avec $u_0=1$ et $u_1=-1$. La suite $((-1)^n)$ vérifie les mêmes conditions, donc

$$\boxed{U_n(0)=(-1)^n}$$

### Q30
#### Solution

À $\theta$ fixé, posons $v_n=U_n(4\cos^2\theta)\sin\theta$. Comme $4\cos^2\theta-2=2\cos(2\theta)$,

$$v_{n+2}=2\cos(2\theta)v_{n+1}-v_n.$$

Les valeurs initiales sont $\sin\theta$ et $(4\cos^2\theta-1)\sin\theta=\sin(3\theta)$. Par la formule d'addition des sinus, la suite $(\sin((2n+1)\theta))$ vérifie la même récurrence. Ainsi, pour tout réel $\theta$,

$$\boxed{U_n(4\cos^2\theta)\sin\theta=\sin((2n+1)\theta)}$$

### Q31
#### Solution

Le double du produit des sinus est $\cos(2(m-n)\theta)-\cos(2(m+n+1)\theta)$. Pour tout entier $k\ne0$, l'intégrale de $\cos(2k\theta)$ sur $[0,\pi/2]$ vaut $\sin(k\pi)/(2k)=0$. Pour $k=0$, elle vaut $\pi/2$. En notant $\delta_{mn}$ le symbole de Kronecker,

$$\boxed{\int_0^{\pi/2}\sin((2m+1)\theta)\sin((2n+1)\theta)\,\mathrm d\theta=\frac{\pi}{4}\delta_{mn}}$$

### Q32
#### Solution

Posons $x=\cos^2\theta$, avec $\theta\in[0,\pi/2]$. Après inversion des bornes, le poids multiplié par l'élément d'intégration devient $2\sin^2\theta\,\mathrm d\theta$. Par Q30 puis Q31,

$$\begin{aligned}
(U_m\mid U_n)
 &=\frac4\pi\int_0^{\pi/2} U_m(4\cos^2\theta)U_n(4\cos^2\theta)\sin^2\theta\,\mathrm d\theta\\
 &=\frac4\pi\int_0^{\pi/2}\sin((2m+1)\theta)\sin((2n+1)\theta)\,\mathrm d\theta\\
 &=\delta_{mn}.
\end{aligned}$$

Compte tenu de Q29, **$(U_n)$ est un système orthogonal et $\|U_n\|=1$ pour tout $n$**.

### III.C – Application

### Q33
#### Solution

En posant $K_n=2\,4^n/\pi$, on a

$$\mu_n=K_n\int_0^1 x^{n-1/2}(1-x)^{1/2}\,\mathrm dx.$$

Pour $n\ge1$, la soustraction des intégrandes, après factorisation de $K_n$, donne

$$4\mu_{n-1}-\mu_n=K_n\int_0^1 x^{n-3/2}(1-x)^{3/2}\,\mathrm dx.$$

On primitive $x^{n-3/2}$ et on dérive $(1-x)^{3/2}$. Le terme de bord est nul aux deux bornes, puisque $n-1/2>0$. L'intégration par parties donne donc

$$\begin{aligned}
4\mu_{n-1}-\mu_n
 &=\frac{3K_n}{2n-1}\int_0^1 x^{n-1/2}(1-x)^{1/2}\,\mathrm dx\\
 &=\boxed{\frac{3}{2n-1}\mu_n}.
\end{aligned}$$

### Q34
#### Solution

La question 33 se réécrit

$$\mu_n=\frac{2(2n-1)}{n+1}\mu_{n-1}\qquad(n\ge1).$$

D'après la formule de Q18, $C_n/C_{n-1}=2(2n-1)/(n+1)$. Enfin $\mu_0=\|U_0\|^2=1$ par Q32, et $C_0=1$. Par récurrence,

$$\boxed{\mu_n=C_n\qquad(n\ge0)}$$

### Q35
#### Solution

Pour le produit scalaire de la partie III, $(X^i\mid X^j)=(X^{i+j}\mid1)$ par multiplication des monômes dans l'intégrande. Par Q34, cette quantité vaut $C_{i+j}$. Ainsi $H_n=\det G_n$. On applique Q26 avec les polynômes $U_i$, tous de norme $1$ par Q32 :

$$\boxed{H_n=1\qquad(n\ge0)}$$

### III.D – Un autre déterminant de Hankel

### Q36
#### Solution

Notons $b_j$ le cofacteur de la colonne $j+1$ dans la dernière ligne de $D_n$. En développant selon cette ligne, on obtient $D_n(X)=\sum_{j=0}^n b_j X^j$. Ainsi

$$(D_n\mid X^k)=\sum_{j=0}^n b_j C_{j+k}.$$

Le membre de droite est le déterminant obtenu en remplaçant la dernière ligne par $(C_k,\ldots,C_{k+n})$, puisque les cofacteurs sont inchangés. Pour $0\le k<n$, cette ligne figure déjà au rang $k+1$. Le déterminant est nul :

$$\boxed{(D_n\mid X^k)=0\qquad(0\le k<n)}$$

### Q37
#### Solution

Pour $n\ge1$, le coefficient de $X^n$ dans $D_n$ est le cofacteur inférieur droit, soit $H_{n-1}=1$. De plus $D_0=1$. Ainsi $D_n$ est unitaire de degré $n$. Par Q36, il est orthogonal à tout polynôme de degré strictement inférieur à $n$, donc en particulier aux $D_j$ pour $j<n$. Par unicité du système orthogonal (Q23),

$$\boxed{D_n=U_n\qquad(n\ge0)}$$

Pour $n\ge1$, la dernière ligne en $X=0$ est $(1,0,\ldots,0)$. Le mineur associé à son premier coefficient est $H'_n$, de taille $n$, avec le signe $(-1)^{n+2}$. Ainsi $D_n(0)=(-1)^n H'_n$. Or $U_n(0)=(-1)^n$ par Q29. Il vient

$$\boxed{H'_n=1\qquad(n\ge1)}$$

## Bilan

Les chemins de Dyck comptent les excursions qui conduisent au premier retour. Leur série génératrice donne à la fois la probabilité de retour et la formule explicite des nombres de Catalan. Identifiés ensuite aux moments du produit scalaire de la partie III, ces nombres fournissent deux déterminants égaux à $1$ : le premier par changement de base, le second par évaluation en zéro du polynôme orthogonal unitaire.
