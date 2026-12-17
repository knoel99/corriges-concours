# CCINP PC — Mathématiques 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Trois exercices indépendants : endomorphisme cyclique (Q1–Q13), fonction dilogarithme (Q14–Q25), jeu de société et espérance du nombre de tours (Q26–Q39). Les 39 questions sont traitées dans l'ordre du sujet.

---

# EXERCICE 1 — Endomorphisme cyclique

## Partie I — Premier exemple : $f(x,y)=(4x-2y,\,x+y)$ sur $\mathbb R^2$

### Q1

Avec $v=(1,0)$ : $f(v)=(4,1)$. La famille $(v,f(v))$ a pour matrice dans la base canonique $\begin{pmatrix}1&4\\0&1\end{pmatrix}$, de déterminant $1\neq0$ : c'est une base de $\mathbb R^2$. **$f$ est cyclique.**

### Q2

Matrice de $f$ : $A=\begin{pmatrix}4&-2\\1&1\end{pmatrix}$. $\chi_A(X)=(4-X)(1-X)+2=X^2-5X+6=(X-2)(X-3)$. **Valeurs propres : $2$ et $3$.** Sous-espaces propres : $E_2=\operatorname{Vect}(1,1)$ (car $A-2I=\begin{pmatrix}2&-2\\1&-1\end{pmatrix}$ donne $x=y$) ; $E_3=\operatorname{Vect}(2,1)$ (car $x=2y$).

### Q3

$(w,f(w))$ n'est pas une base ssi elle est liée, i.e. ssi $f(w)=\lambda w$ avec $w\neq0$ : ce sont les vecteurs propres. **Oui** : par exemple $w=(1,1)\in E_2$.

## Partie II — Deuxième exemple : $g$ de matrice $M=\begin{pmatrix}0&-1&1\\-1&0&-1\\1&-1&0\end{pmatrix}$

### Q4

$M^2=\begin{pmatrix}2&-1&1\\-1&2&-1\\1&-1&2\end{pmatrix}=M+2I_3$, donc $g^2=g+2\,\mathrm{Id}_{\mathbb R^3}$.

### Q5

$(X-2)(X+1)=X^2-X-2$ est annulateur de $M$ et scindé à racines simples : **$M$ est diagonalisable**, valeurs propres $\boxed{2\text{ et }-1}$ (avec $\dim E_2=\dim E_{-1}=...$ : $E_2=\operatorname{Vect}(1,-1,1)$ et $E_{-1}=\operatorname{Vect}(1,1,0),(1,0,-1)$, de dimension 2).

### Q6

$g$ est diagonalisable de dimension 3 mais n'a que **2 valeurs propres distinctes** ; d'après Q13, un endomorphisme diagonalisable est cyclique ssi il a $n$ valeurs propres distinctes. **Donc $g$ n'est pas cyclique.**

## Partie III — $\Delta(P)=P(X+1)-P(X)$ sur $\mathbb R_n[X]$, $n\ge2$

### Q7

$\Delta$ est linéaire ; si $\deg P\le n$, alors $\Delta(P)=P(X+1)-P(X)$ a un degré $\le n$ (voire $n-1$) : **$\Delta$ est un endomorphisme de $\mathbb R_n[X]$**.

### Q8

Par la formule du binôme : $\Delta(X^k)=(X+1)^k-X^k=\sum\limits_{j=0}^{k-1}\binom{k}{j}X^j$.

### Q9

Si $P=a_dX^d+\dots$ avec $a_d\neq0$, $d\ge1$ : $\Delta(P)=a_d\Delta(X^d)+\Delta(\text{termes de degré }<d)$. Or $\Delta(X^d)=dX^{d-1}+\text{(degré }<d-1)$ et $\deg\Delta(Q)\le\deg Q-1<d-1$ pour $\deg Q<d$. Donc le coefficient de $X^{d-1}$ dans $\Delta(P)$ est $a_dd\neq0$ : $\deg\Delta(P)=d-1$.

### Q10

Prenons $v=X^n$. Par récurrence, $\Delta^k(X^n)=\frac{n!}{(n-k)!}X^{n-k}+\text{(degré }<n-k)$ pour $0\le k\le n$. La famille $(X^n,\Delta(X^n),\dots,\Delta^n(X^n))$ est donc échelonnée en degrés $n,n-1,\dots,0$ : elle est libre, de cardinal $n+1=\dim\mathbb R_n[X]$ : c'est une base. **$\Delta$ est cyclique.**

## Partie IV — Endomorphisme diagonalisable $h$ sur $\mathbb C^n$

### Q11

Récurrence immédiate : $h^p(v)=\sum\limits_{i=1}^n\alpha_i\lambda_i^pv_i$ (les $v_i$ étant des vecteurs propres de valeur propre $\lambda_i$).

### Q12

Dans la base $B$, la colonne $p$ ($0\le p\le n-1$) de la matrice de $F=(v,h(v),\dots,h^{n-1}(v))$ a pour coordonnées $(\alpha_i\lambda_i^p)_{1\le i\le n}$. C'est le produit (élément par élément sur les lignes) de la matrice de Vandermonde $(\lambda_i^p)$ par le vecteur $(\alpha_i)$. Donc :
$$\det_B(F)=\Bigl(\prod_{i=1}^n\alpha_i\Bigr)\prod_{1\le i<j\le n}(\lambda_j-\lambda_i).$$

### Q13

$h$ cyclique $\Leftrightarrow$ il existe $v$ tel que $F$ soit une base $\Leftrightarrow\det_B(F)\neq0$ $\Leftrightarrow$ tous les $\alpha_i\neq0$ **et** tous les $\lambda_j-\lambda_i\neq0$ ($i<j$). La première condition se réalise (prendre $v=\sum v_i$) ; il reste : **$h$ est cyclique si et seulement si elle admet $n$ valeurs propres distinctes.**

---

# EXERCICE 2 — La fonction dilogarithme

$f(t,x)=\dfrac{t}{e^t-x}$ sur $]0,+\infty[\times]-\infty,1]$, $L(x)=x\displaystyle\int_0^{+\infty}f(t,x)\,dt$.

## Partie I — Existence et premières propriétés

### Q14

Pour $t>0$ et $x\le1$, $e^t>1\ge x$, donc $e^t-x>0$ : $f$ est bien définie.

### Q15

En $0$, $f(t,1)=\frac{t}{e^t-1}\to1$ (prolongeable par continuité). En $+\infty$, $f(t,1)\sim te^{-t}$, intégrable. Donc $t\mapsto f(t,1)$ est intégrable sur $]0,+\infty[$.

### Q16

Pour $x\le1\le e^t$... plus précisément $e^t-x\ge e^t-1>0$, donc $0\le f(t,x)=\frac{t}{e^t-x}\le\frac{t}{e^t-1}=f(t,1)$. Par comparaison (fonctions positives, $f(t,1)$ intégrable d'après Q15), $t\mapsto f(t,x)$ est intégrable.

### Q17

Si $x_n\to x\le1$, alors $f(t,x_n)\to f(t,x)$ simplement, et pour $n$ assez grand $x_n\le a$ avec $a=\frac{1+x}2<1$ si $x<1$ (ou $a=1$), d'où $0\le f(t,x_n)\le f(t,a)$ intégrable. Par **convergence dominée**, $L(x_n)\to L(x)$ : **$L$ est continue** sur $]-\infty,1]$.

## Partie II — Développement en série entière

$s_n(t)=te^{-(n+1)t}x^n$.

### Q18

$\int_0^{+\infty}s_n(t)\,dt=x^n\int_0^{+\infty}te^{-(n+1)t}\,dt=\frac{x^n}{(n+1)^2}$ (car $\int_0^{+\infty}te^{-at}dt=\frac1{a^2}$).

### Q19

Pour $t>0$, $|xe^{-t}|<1$ (car $x\le1<e^t$), donc la série géométrique $\sum_{n\ge0}(xe^{-t})^n=\frac1{1-xe^{-t}}$ converge, d'où $\sum_{n\ge0}s_n(t)=\frac{te^{-t}}{1-xe^{-t}}=\frac{t}{e^t-x}=f(t,x)$.

### Q20

$\sum_{n\ge1}\frac{x^n}{n^2}$ converge pour $|x|\le1$ (Riemann). De plus $\sum_n\int_0^{+\infty}|s_n|=\sum\frac{|x|^n}{(n+1)^2}<+\infty$, donc par Fubini :
$$L(x)=x\int_0^{+\infty}f(t,x)\,dt=x\sum_{n=0}^{+\infty}\int_0^{+\infty}s_n(t)\,dt=x\sum_{n=0}^{+\infty}\frac{x^n}{(n+1)^2}=\sum_{n=1}^{+\infty}\frac{x^n}{n^2}.$$

### Q21

$L(x)+L(-x)=\sum\limits_{n\ge1}\frac{x^n+(-x)^n}{n^2}=2\sum\limits_{k\ge1}\frac{x^{2k}}{(2k)^2}=\frac12\sum\limits_{k\ge1}\frac{(x^2)^k}{k^2}=\frac12L(x^2)$.

### Q22

$L(1)=\sum\limits_{n\ge1}\frac1{n^2}=\frac{\pi^2}{6}$. En $x=1$, Q21 donne $L(1)+L(-1)=\frac12L(1)$, donc $L(-1)=-\frac12L(1)=\boxed{-\frac{\pi^2}{12}}$.

## Partie III — Une autre propriété

### Q23

$L(x)=\sum\frac{x^n}{n^2}$ est une série entière de rayon $1$, donc dérivable sur $]-1,1[$ avec $L'(x)=\sum\limits_{n\ge1}\frac{x^{n-1}}{n}=-\frac{\ln(1-x)}x$ pour $x\neq0$, et $L'(0)=1$.

### Q24

$h(x)=L(x)+L(1-x)+\ln x\,\ln(1-x)$ sur $]0,1[$. Alors :
$$h'(x)=L'(x)-L'(1-x)+\frac{\ln(1-x)}x-\frac{\ln x}{1-x}=-\frac{\ln(1-x)}x+\frac{\ln x}{1-x}+\frac{\ln(1-x)}x-\frac{\ln x}{1-x}=0.$$
Donc **$h$ est constante** sur $]0,1[$.

### Q25

Quand $x\to0^+$ : $L(x)\to0$ (continuité en 0, Q17) et $\ln x\ln(1-x)\sim-x\ln x\to0$, donc $h(x)\to L(1)$. Par Q24, $h(x)=L(1)=\frac{\pi^2}{6}$ pour tout $x\in\,]0,1[$. L'intégrale : $\int_0^{+\infty}\frac{t}{e^{2t}-1}dt=\frac14\int_0^{+\infty}\frac{u}{e^u-1}du=\frac14L(1)=\boxed{\frac{\pi^2}{24}}$.

---

# EXERCICE 3 — Un jeu de société

## Partie I — Préliminaires

### Q26

$X_n$ est le nombre de cases avancées au $n$-ième tour ; $S_n$ est la position du pion (numéro de la case) après $n$ tours.

### Q27

$T$ est le nombre de tours nécessaires pour que le pion atteigne ou dépasse la case $A$ (0 dans le cas, de probabilité nulle, où cela n'arrive jamais).

### Q28

$f(x)=\frac1{1-x}=\sum_{n\ge0}x^n$ sur $]-1,1[$ : série entière de rayon 1, donc $f$ est $C^\infty$ et $f^{(p)}(x)=\sum\limits_{n\ge p}n(n-1)\cdots(n-p+1)x^{n-p}=\frac{p!}{(1-x)^{p+1}}$.

### Q29

$\binom np\sim\frac{n^p}{p!}$, donc $\left(\binom np\right)^{1/n}\to1$ : **rayon de convergence $R=1$**.

### Q30

$\sum_{n\ge p}\binom np x^n=x^p\sum_{m\ge0}\binom{m+p}{p}x^m=\frac{x^p}{(1-x)^{p+1}}$ (série dérivée $p$-ième de $\frac1{1-x}$ divisée par $p!$).

## Partie II — Premier cas : $M=2$

### Q31

$S_n=X_1+\dots+X_n$ avec $X_k$ i.i.d. de Bernoulli($\frac12$) : **$S_n\sim\mathcal B(n,\frac12)$.**

### Q32

$T$ prend toutes les valeurs de $\mathbb N^*$ (et $0$ avec probabilité nulle) : si les $X_k$ valent 0, le pion n'avance pas.

### Q33

Pour $k\ge A$ : $(T=k)=(S_{k-1}<A)\cap(S_k\ge A)$. Comme les pas sont dans $\{0,1\}$, cela équivaut à $(S_{k-1}=A-1)\cap(X_k=1)$. Par indépendance :
$$P(T=k)=P(S_{k-1}=A-1)\,P(X_k=1)=\binom{k-1}{A-1}\frac1{2^{k-1}}\cdot\frac12=\binom{k-1}{A-1}\frac1{2^k}.$$

### Q34

$P(T=0)=P(\forall n,\ S_n<A)=0$ (car $S_n\to+\infty$ p.s. ; par exemple l'événement $\{X_n=1\}\subset\{S_n\ge n\}$ est réalisé une infinité de fois p.s.).

### Q35

$a_k=\binom{k-1}{A-1}/2^k\sim\frac{k^{A-1}}{(A-1)!}\,2^{-k}$, donc $|a_k|^{1/k}\to\frac12$ : **$R_T=2$**. Pour $|x|<2$ :
$$G_T(x)=\sum_{k\ge A}\binom{k-1}{A-1}\left(\frac x2\right)^k=\left(\frac x2\right)^A\sum_{m\ge0}\binom{m+A-1}{A-1}\left(\frac x2\right)^m=\left(\frac{x}{2-x}\right)^A.$$

### Q36

$E(T)=G_T'(1)$. Or $G_T'(x)=A\left(\frac{x}{2-x}\right)^{A-1}\cdot\frac{2}{(2-x)^2}$, donc $E(T)=A\cdot1\cdot2=\boxed{2A}$.

## Partie III — Second cas : $A\le M$

### Q37

Par le système complet $(X_{n+1}=\ell)$, $\ell=0,\dots,M-1$ :
$$P(S_{n+1}\le k)=\sum_{\ell=0}^{M-1}P(X_{n+1}=\ell)\,P(S_n\le k-\ell)=\frac1M\sum_{\ell=0}^{M-1}P(S_n\le k-\ell).$$

### Q38

Initialisation ($n=1$, $k\le A-1\le M-1$) : $P(S_1\le k)=\frac{k+1}M=\frac1M\binom{1+k}{1}$. Hérédité : avec Q37 et $k\le A-1$ (les termes $k-\ell<0$ sont nuls, et $k-\ell\le k\le A-1$ donc l'hypothèse de récurrence s'applique) :
$$P(S_{n+1}\le k)=\frac1M\sum_{\ell=0}^{k}P(S_n\le k-\ell)=\frac1{M^{n+1}}\sum_{j=0}^{k}\binom{n+j}{n}=\frac1{M^{n+1}}\binom{n+k+1}{n+1},$$
par la formule du hockey-stick. Donc $P(S_n\le k)=\dfrac1{M^n}\dbinom{n+k}{n}$.

### Q39

$(T>n)=(S_n<A)$ pour tout $n$. Donc $E(T)=\sum\limits_{n\ge0}P(T>n)=\sum\limits_{n\ge0}P(S_n\le A-1)=\sum\limits_{n\ge0}\frac1{M^n}\binom{n+A-1}{n}$. Or $\sum\limits_{n\ge0}\binom{n+A-1}{n}x^n=\frac1{(1-x)^A}$, d'où avec $x=\frac1M$ :
$$\boxed{E(T)=\left(1-\frac1M\right)^{-A}=\left(\frac{M}{M-1}\right)^A}.$$
