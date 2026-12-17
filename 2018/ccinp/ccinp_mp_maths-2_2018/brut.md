# CCINP MP — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2018 (jeudi 3 mai 2018, 8 h – 12 h, **calculatrices interdites**). Le sujet comporte **deux exercices et un problème, tous indépendants, soit 23 questions** :

- **Exercice I (Q1–Q3)** : on munit $E=C([-1,1],\mathbb{R})$ du produit scalaire $(f\,|\,g)=\int_{-1}^1 f(t)g(t)\,\mathrm{d}t$ ; base orthonormée de $F=\operatorname{vect}\{u,v\}$ avec $u:t\mapsto 1$ et $v:t\mapsto t$ ; projeté orthogonal de $w:t\mapsto e^t$ sur $F$, puis valeur de $\inf_{(a,b)\in\mathbb{R}^2}\int_{-1}^1\bigl(e^t-(a+bt)\bigr)^2\,\mathrm{d}t$ par le théorème de Pythagore ;
- **Exercice II (Q4–Q6)** : approximation de la loi binomiale $\mathcal{B}(n,\lambda/n)$ par la loi de Poisson $\mathcal{P}(\lambda)$ (limite de $\binom{n}{k}(\lambda/n)^k(1-\lambda/n)^{n-k}$) ; loi du nombre $X_n$ de candidats convoqués le jour de leur anniversaire et estimation pour $n=219$ ;
- **Problème (Q7–Q23)** : matrices par blocs $\begin{pmatrix}aA&bA\\cA&dA\end{pmatrix}\in M_{2n}(\mathbb{R})$. Questions préliminaires : $M$ diagonalisable si et seulement si un polynôme scindé à racines simples annule $M$ (lemme des noyaux). Premier exemple, $V=\begin{pmatrix}4&2\\-3&-1\end{pmatrix}$ diagonalisable : $\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$ diagonalisable si et seulement si $A$ l'est. Second exemple, $E=\begin{pmatrix}3&-2\\2&-1\end{pmatrix}$ trigonalisable : $\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$ diagonalisable si et seulement si $A=0$, trigonalisable si et seulement si $A$ l'est, avec $\chi_F=\chi_A^2$. Applications : sous-espaces stables de dimension 2, diagonalisation d'une matrice $4\times4$, résolution d'un système différentiel linéaire, calcul de $e^M$.

Notions mobilisées : produit scalaire, projection orthogonale, théorème de Pythagore ; lois binomiale et de Poisson ; réduction des endomorphismes (lemme des noyaux, polynôme annulateur scindé à racines simples) ; calcul matriciel par blocs et similitude ; systèmes différentiels linéaires à coefficients constants et exponentielle de matrice.

## Exercice I — Produit scalaire sur $C([-1,1],\mathbb{R})$

### Q1
#### Solution
Posons $(f\,|\,g)=\int_{-1}^1 f(t)g(t)\,\mathrm{d}t$. L'application est :

- **linéaire en chaque argument** : par linéarité de l'intégrale, $(af_1+f_2\,|\,g)=a(f_1\,|\,g)+(f_2\,|\,g)$, et de même à droite ;
- **symétrique** : $(g\,|\,f)=(f\,|\,g)$ car $f(t)g(t)=g(t)f(t)$ ;
- **positive** : $(f\,|\,f)=\int_{-1}^1 f(t)^2\,\mathrm{d}t\ge 0$ ;
- **définie** : si $(f\,|\,f)=0$, la fonction $t\mapsto f(t)^2$ est continue, positive et d'intégrale nulle sur $[-1,1]$, donc nulle en tout point, d'où $f=0$.

C'est donc un **produit scalaire** sur $E$.

### Q2
#### Solution
On calcule :

$$(u\,|\,u)=\int_{-1}^1 \mathrm{d}t=2$$

$$(u\,|\,v)=\int_{-1}^1 t\,\mathrm{d}t=0$$

$$(v\,|\,v)=\int_{-1}^1 t^2\,\mathrm{d}t=\frac{2}{3}$$

La famille $(u,v)$ est **orthogonale** (intégrale d'une fonction impaire) ; il suffit de normaliser :

$$e_1=\frac{u}{\sqrt{(u\,|\,u)}}=\frac{1}{\sqrt{2}}\,u$$

$$e_2=\frac{v}{\sqrt{(v\,|\,v)}}=\sqrt{\frac{3}{2}}\,v$$

$$\boxed{\Bigl(t\mapsto\frac{1}{\sqrt{2}},\; t\mapsto\sqrt{\frac{3}{2}}\,t\Bigr)\text{ est une base orthonormée de }F}$$

### Q3
#### Solution
Comme $(u,v)$ est orthogonale, le projeté orthogonal de $w$ sur $F$ est :

$$p_F(w)=\frac{(w\,|\,u)}{(u\,|\,u)}\,u+\frac{(w\,|\,v)}{(v\,|\,v)}\,v$$

Or :

$$(w\,|\,u)=\int_{-1}^1 e^t\,\mathrm{d}t=e-e^{-1}=2\sinh 1$$

$$(w\,|\,v)=\int_{-1}^1 t\,e^t\,\mathrm{d}t=\Bigl[e^t(t-1)\Bigr]_{-1}^{1}=2e^{-1}$$

Donc :

$$\boxed{p_F(w)(t)=\sinh(1)+\frac{3}{e}\,t}$$

Le minimum demandé est atteint en $(a,b)=(\sinh 1,\,3/e)$. Par le théorème de Pythagore ($w-p_F(w)\perp F$) :

$$\inf_{(a,b)\in\mathbb{R}^2}\int_{-1}^1\bigl(e^t-(a+bt)\bigr)^2\,\mathrm{d}t=\|w-p_F(w)\|^2=\|w\|^2-\|p_F(w)\|^2$$

avec :

$$\|w\|^2=\int_{-1}^1 e^{2t}\,\mathrm{d}t=\frac{e^2-e^{-2}}{2}=\sinh 2$$

$$\|p_F(w)\|^2=\frac{(w\,|\,u)^2}{(u\,|\,u)}+\frac{(w\,|\,v)^2}{(v\,|\,v)}=2\sinh^2 1+\frac{6}{e^2}$$

D'où :

$$\inf=\sinh 2-2\sinh^2 1-\frac{6}{e^2}$$

Comme $\sinh 2=2\sinh 1\cosh 1$ et $\cosh 1-\sinh 1=e^{-1}$, on obtient $\sinh 2-2\sinh^2 1=1-e^{-2}$, puis :

$$\boxed{\inf_{(a,b)\in\mathbb{R}^2}\int_{-1}^1\bigl(e^t-(a+bt)\bigr)^2\,\mathrm{d}t=1-\frac{7}{e^2}\approx 0{,}0527}$$

## Exercice II — Approximation de la loi binomiale par une loi de Poisson

### Q4
#### Solution
Pour $k\ge 1$ fixé et $0<\lambda<1$ :

$$\binom{n}{k}\Bigl(\frac{\lambda}{n}\Bigr)^k\Bigl(1-\frac{\lambda}{n}\Bigr)^{n-k}=\frac{n(n-1)\cdots(n-k+1)}{n^k}\cdot\frac{\lambda^k}{k!}\cdot\Bigl(1-\frac{\lambda}{n}\Bigr)^n\cdot\Bigl(1-\frac{\lambda}{n}\Bigr)^{-k}$$

Or :

$$\frac{n(n-1)\cdots(n-k+1)}{n^k}=\prod_{j=0}^{k-1}\Bigl(1-\frac{j}{n}\Bigr)\xrightarrow[n\to+\infty]{}1$$

$$\Bigl(1-\frac{\lambda}{n}\Bigr)^n\xrightarrow[n\to+\infty]{}e^{-\lambda}$$

$$\Bigl(1-\frac{\lambda}{n}\Bigr)^{-k}\xrightarrow[n\to+\infty]{}1$$

Donc :

$$\boxed{\lim_{n\to+\infty}\binom{n}{k}\Bigl(\frac{\lambda}{n}\Bigr)^k\Bigl(1-\frac{\lambda}{n}\Bigr)^{n-k}=\frac{\lambda^k e^{-\lambda}}{k!}}$$

Avec $p=\lambda/n$, $P(X_n=k)=\binom{n}{k}p^k(1-p)^{n-k}$ tend vers $\dfrac{\lambda^k e^{-\lambda}}{k!}=P(Y=k)$ où $Y\sim\mathcal{P}(\lambda)$.

### Q5
#### Solution
Un candidat donné est convoqué le jour de son anniversaire avec probabilité $\dfrac{1}{365}$ (sa date de naissance est uniformément répartie sur les 365 jours de l'année 1998), indépendamment des autres candidats. Donc :

$$\boxed{X_n\sim\mathcal{B}\Bigl(n,\frac{1}{365}\Bigr)}$$

et :

$$\boxed{\mathbb{E}[X_n]=n\times\frac{1}{365}=\frac{n}{365}}$$

### Q6
#### Solution
Pour $n=219$ : $\lambda=np=\dfrac{219}{365}=0{,}6$ (on a bien $n\ge 50$, $p=\frac{1}{365}\le 0{,}01$ et $np=0{,}6<10$, donc l'approximation de Q4 s'applique). Alors :

$$P(X_{219}=2)\approx e^{-0{,}6}\,\frac{0{,}6^2}{2!}$$

Avec $e^{-0{,}6}\approx 0{,}55$ :

$$\boxed{P(X_{219}=2)\approx 0{,}55\times 0{,}18=0{,}099}$$

## Problème — Réduction de matrices par blocs

**Questions préliminaires (Q7–Q8)** : diagonalisabilité et polynôme annulateur scindé à racines simples.

### Q7
#### Solution
$u$ diagonalisable, de valeurs propres distinctes $\lambda_1,\dots,\lambda_p$ ($p\ge 1$) :

$$\mathbb{R}^n=\bigoplus_{i=1}^p\ker(u-\lambda_i\,\mathrm{id})$$

Soit $P=\prod_{i=1}^p(X-\lambda_i)$. Les endomorphismes $u-\lambda_j\,\mathrm{id}$ commutent deux à deux. Pour $x\in\ker(u-\lambda_i\,\mathrm{id})$, le facteur d'indice $i$ annule $x$, donc :

$$P(u)(x)=\prod_{j=1}^p(u-\lambda_j\,\mathrm{id})(x)=0$$

Ceci vaut sur chaque somme directe, d'où $P(u)=0$ : **$P$ est un polynôme annulateur de $u$**.

### Q8
#### Solution
$Q=\prod_{i=1}^r(X-\mu_i)$ avec les $\mu_i$ distincts deux à deux, donc les polynômes $X-\mu_i$ sont deux à deux premiers entre eux. Le **lemme des noyaux** appliqué à $Q(u)=0$ donne :

$$\mathbb{R}^n=\bigoplus_{i=1}^r\ker(u-\mu_i\,\mathrm{id})$$

Sur chaque $\ker(u-\mu_i\,\mathrm{id})$, $u$ induit $\mu_i\,\mathrm{id}$ : en réunissant des bases de ces sous-espaces, on obtient une base de vecteurs propres de $u$, donc **$u$ est diagonalisable sur $\mathbb{R}$**. De plus, si $\lambda$ est une valeur propre de $u$ et $x\neq 0$ un vecteur propre associé, $0=Q(u)(x)=Q(\lambda)x$, donc $Q(\lambda)=0$ :

$$\boxed{\operatorname{Sp}(u)\subset\{\mu_1,\dots,\mu_r\}}$$

**Premier exemple (Q9–Q12)** : $V=\begin{pmatrix}4&2\\-3&-1\end{pmatrix}$ est diagonalisable sur $\mathbb{R}$.

### Q9
#### Solution
$V=\begin{pmatrix}4&2\\-3&-1\end{pmatrix}$. Son polynôme caractéristique est :

$$\chi_V(X)=\det(XI_2-V)=\det\begin{pmatrix}X-4&-2\\3&X+1\end{pmatrix}=X^2-3X+2=(X-1)(X-2)$$

Il est scindé à racines simples, donc **$V$ est diagonalisable sur $\mathbb{R}$**. Espaces propres :

- $\ker(V-I)$ : équation $3x+2y=0$, engendré par $\begin{pmatrix}2\\-3\end{pmatrix}$ ;
- $\ker(V-2I)$ : équation $x+y=0$, engendré par $\begin{pmatrix}1\\-1\end{pmatrix}$.

Avec $P=\begin{pmatrix}2&1\\-3&-1\end{pmatrix}$, on a $\det P=-2+3=1$, donc :

$$P^{-1}=\begin{pmatrix}-1&-1\\3&2\end{pmatrix}$$

$$\boxed{V=PDP^{-1}\quad\text{avec}\quad P=\begin{pmatrix}2&1\\-3&-1\end{pmatrix},\quad P^{-1}=\begin{pmatrix}-1&-1\\3&2\end{pmatrix},\quad D=\begin{pmatrix}1&0\\0&2\end{pmatrix}}$$

### Q10
#### Solution
Avec $(\alpha,\beta,\gamma,\delta)=(2,1,-3,-1)$ :

$$Q=\begin{pmatrix}2I_n&I_n\\-3I_n&-I_n\end{pmatrix}$$

Le produit par blocs avec $Q'=\begin{pmatrix}-I_n&-I_n\\3I_n&2I_n\end{pmatrix}$ donne $QQ'=\begin{pmatrix}I_n&0\\0&I_n\end{pmatrix}$, donc **$Q$ est inversible** et :

$$Q^{-1}=\begin{pmatrix}-I_n&-I_n\\3I_n&2I_n\end{pmatrix}$$

Posons $M=\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$. Par blocs :

$$MQ=\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}\begin{pmatrix}2I_n&I_n\\-3I_n&-I_n\end{pmatrix}=\begin{pmatrix}2A&2A\\-3A&-2A\end{pmatrix}$$

$$Q^{-1}MQ=\begin{pmatrix}-I_n&-I_n\\3I_n&2I_n\end{pmatrix}\begin{pmatrix}2A&2A\\-3A&-2A\end{pmatrix}=\begin{pmatrix}A&0\\0&2A\end{pmatrix}$$

$$\boxed{Q^{-1}\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}Q=\begin{pmatrix}A&0\\0&2A\end{pmatrix}}$$

La matrice $\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$ est donc **semblable** à $B=\begin{pmatrix}A&0\\0&2A\end{pmatrix}$.

### Q11
#### Solution
Si $A=R\Delta R^{-1}$ avec $\Delta$ diagonale, alors par blocs :

$$\begin{pmatrix}R^{-1}&0\\0&R^{-1}\end{pmatrix}B\begin{pmatrix}R&0\\0&R\end{pmatrix}=\begin{pmatrix}R^{-1}AR&0\\0&2R^{-1}AR\end{pmatrix}=\begin{pmatrix}\Delta&0\\0&2\Delta\end{pmatrix}$$

D'après Q10, $\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}=QBQ^{-1}$ ; elle est donc semblable, via $Q\begin{pmatrix}R&0\\0&R\end{pmatrix}$, à la matrice diagonale $\begin{pmatrix}\Delta&0\\0&2\Delta\end{pmatrix}$ : **elle est diagonalisable sur $\mathbb{R}$**.

### Q12
#### Solution
Si $M=\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$ est diagonalisable, il existe (Q7–Q8) un polynôme $T$ scindé sur $\mathbb{R}$ à racines simples tel que $T(M)=0$. D'après Q10, $M=QBQ^{-1}$ avec $B=\begin{pmatrix}A&0\\0&2A\end{pmatrix}$, donc :

$$T(M)=Q\,T(B)\,Q^{-1}=Q\begin{pmatrix}T(A)&0\\0&T(2A)\end{pmatrix}Q^{-1}$$

Comme $Q$ est inversible, $T(M)=0$ équivaut à $T(A)=0$ et $T(2A)=0$. En particulier :

$$\boxed{T(A)=0_n}$$

Réciproquement, si $A$ est diagonalisable, Q11 montre que $M$ l'est. **Condition nécessaire et suffisante :**

$$\boxed{\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}\text{ diagonalisable sur }\mathbb{R}\iff A\text{ diagonalisable sur }\mathbb{R}}$$

**Second exemple (Q13–Q19)** : $E=\begin{pmatrix}3&-2\\2&-1\end{pmatrix}$ est trigonalisable sur $\mathbb{R}$.

### Q13
#### Solution
$E=\begin{pmatrix}3&-2\\2&-1\end{pmatrix}$ :

$$\chi_E(X)=X^2-(\operatorname{tr}E)\,X+\det E=X^2-2X+1=(X-1)^2$$

Le polynôme caractéristique est scindé sur $\mathbb{R}$, donc **$E$ est trigonalisable sur $\mathbb{R}$**. On cherche $P$ inversible telle que $E=P\begin{pmatrix}1&-2\\0&1\end{pmatrix}P^{-1}$, c'est-à-dire une base $(v_1,v_2)$ avec $Ev_1=v_1$ et $Ev_2=v_2-2v_1$, soit $(E-I)v_1=0$ et $(E-I)v_2=-2v_1$.

$E-I=\begin{pmatrix}2&-2\\2&-2\end{pmatrix}$ : on prend $v_1=\begin{pmatrix}1\\1\end{pmatrix}$, puis $(E-I)v_2=-2v_1$ s'écrit $2x-2y=-2$, par exemple $v_2=\begin{pmatrix}0\\1\end{pmatrix}$. Ainsi :

$$P=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad \det P=1,\qquad P^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$$

$$\boxed{E=P\begin{pmatrix}1&-2\\0&1\end{pmatrix}P^{-1}\quad\text{avec}\quad P=\begin{pmatrix}1&0\\1&1\end{pmatrix},\ P^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}}$$

### Q14
#### Solution
$F=\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$. Avec $Q=\begin{pmatrix}I_n&0\\I_n&I_n\end{pmatrix}$ (matrice de passage de Q13 « par blocs »), $Q^{-1}=\begin{pmatrix}I_n&0\\-I_n&I_n\end{pmatrix}$, le produit par blocs donne :

$$Q^{-1}FQ=\begin{pmatrix}I_n&0\\-I_n&I_n\end{pmatrix}\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}\begin{pmatrix}I_n&0\\I_n&I_n\end{pmatrix}=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$$

$$\boxed{Q^{-1}\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}Q=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}}$$

### Q15
#### Solution
D'après Q14, $F$ est semblable à $G=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$, donc $U(F)=0$ équivaut à $U(G)=0$. Par récurrence (les blocs $A$ et $-2A$ commutent) :

$$G^k=\begin{pmatrix}A^k&-2kA^k\\0&A^k\end{pmatrix}$$

donc, si $U=\sum_k u_k X^k$ :

$$U(G)=\begin{pmatrix}\sum_k u_k A^k&-2\sum_k k\,u_k A^k\\0&\sum_k u_k A^k\end{pmatrix}=\begin{pmatrix}U(A)&-2AU'(A)\\0&U(A)\end{pmatrix}$$

Comme $U(F)=Q\,U(G)\,Q^{-1}=0$ et $Q$ inversible, $U(G)=0$ :

$$\boxed{\begin{pmatrix}U(A)&-2AU'(A)\\0&U(A)\end{pmatrix}=0_{2n}}$$

### Q16
#### Solution
D'après Q15 : $U(A)=0$ et $AU'(A)=0$. Le polynôme $U$ est scindé à racines simples, donc $U$ et $U'$ sont premiers entre eux : il existe des polynômes $S,T$ tels que $SU+TU'=1$. En évaluant en $A$ et comme $U(A)=0$ :

$$T(A)U'(A)=I_n$$

Ainsi $U'(A)$ est **inversible**, et $AU'(A)=0$ entraîne :

$$\boxed{A=0_n}$$

Le polynôme minimal $\pi_A$ divise $X$ ; comme $A=0_n$, c'est exactement :

$$\boxed{\pi_A=X}$$

### Q17
#### Solution
- Si $F=\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$ est diagonalisable, soit $U$ un polynôme scindé à racines simples annulateur de $F$ (Q7–Q8). Q15–Q16 donnent alors $A=0_n$.
- Réciproquement, si $A=0_n$, alors $F=0_{2n}$, qui est diagonalisable.

$$\boxed{\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}\text{ diagonalisable sur }\mathbb{R}\iff A=0_n}$$

### Q18
#### Solution
D'après Q14, $F$ est semblable à $G=\begin{pmatrix}A&-2A\\0&A\end{pmatrix}$, donc $\chi_F=\chi_G$. Par la formule du déterminant triangulaire par blocs rappelée dans l'énoncé :

$$\chi_F(X)=\det\begin{pmatrix}XI_n-A&2A\\0&XI_n-A\end{pmatrix}=\det(XI_n-A)^2=\chi_A(X)^2$$

$$\boxed{\chi_F=\chi_A^2}$$

$F$ est trigonalisable sur $\mathbb{R}$ si et seulement si $\chi_F$ est scindé sur $\mathbb{R}$, c'est-à-dire si et seulement si $\chi_A$ est scindé, soit si et seulement si $A$ est trigonalisable :

$$\boxed{F\text{ trigonalisable sur }\mathbb{R}\iff A\text{ trigonalisable sur }\mathbb{R}}$$

### Q19
#### Solution
Prenons $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\in M_2(\mathbb{R})$ (matrice de la rotation d'angle $\frac{\pi}{2}$) :

$$\chi_A(X)=\det\begin{pmatrix}X&1\\-1&X\end{pmatrix}=X^2+1$$

non scindé sur $\mathbb{R}$. Alors $\chi_F=(X^2+1)^2$ n'est pas scindé sur $\mathbb{R}$, donc $F\in M_4(\mathbb{R})$ n'est pas trigonalisable :

$$\boxed{A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\text{ convient}}$$

**Applications (Q20–Q23).**

### Q20
#### Solution
En blocs $2\times2$, avec $A_0=\begin{pmatrix}1&3\\2&2\end{pmatrix}$ :

$$M=\begin{pmatrix}A_0&2A_0\\2A_0&A_0\end{pmatrix}=\begin{pmatrix}1&2\\2&1\end{pmatrix}\otimes A_0$$

La matrice $V_0=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ a pour polynôme caractéristique $(X-1)^2-4=(X-3)(X+1)$ : elle est diagonalisable, de vecteurs propres $\begin{pmatrix}1\\1\end{pmatrix}$ (valeur propre $3$) et $\begin{pmatrix}1\\-1\end{pmatrix}$ (valeur propre $-1$). Avec $Q_0=\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}$ (inversible, $Q_0^{-1}=\frac{1}{2}Q_0$), on obtient $Q_0^{-1}MQ_0=\begin{pmatrix}3A_0&0\\0&-A_0\end{pmatrix}$.

Considérons les deux sous-espaces de dimension 2 :

$$F_1=\{(x,x):x\in\mathbb{R}^2\}=\operatorname{vect}(e_1+e_3,\,e_2+e_4)$$

$$F_2=\{(x,-x):x\in\mathbb{R}^2\}=\operatorname{vect}(e_1-e_3,\,e_2-e_4)$$

Stabilité : si $v=(x,x)\in F_1$, alors :

$$Mv=\begin{pmatrix}A_0x+2A_0x\\2A_0x+A_0x\end{pmatrix}=\begin{pmatrix}3A_0x\\3A_0x\end{pmatrix}\in F_1$$

et si $v=(x,-x)\in F_2$, alors :

$$Mv=\begin{pmatrix}A_0x-2A_0x\\2A_0x-A_0x\end{pmatrix}=\begin{pmatrix}-A_0x\\A_0x\end{pmatrix}\in F_2$$

$$\boxed{F_1=\operatorname{vect}(e_1+e_3,\,e_2+e_4)\quad\text{et}\quad F_2=\operatorname{vect}(e_1-e_3,\,e_2-e_4)\text{ sont stables par }u,\ \dim F_1=\dim F_2=2}$$

### Q21
#### Solution
$M=\begin{pmatrix}4&0&2&0\\0&4&0&2\\2&0&4&0\\0&2&0&4\end{pmatrix}=\begin{pmatrix}4I_2&2I_2\\2I_2&4I_2\end{pmatrix}$ est du type du premier exemple avec $A=I_2$ et $V=\begin{pmatrix}4&2\\2&4\end{pmatrix}$. $V$ est symétrique réelle, donc diagonalisable ; de plus :

$$\chi_V(X)=(X-4)^2-4=X^2-8X+12=(X-6)(X-2)$$

Vecteurs propres : $\begin{pmatrix}1\\1\end{pmatrix}$ pour $6$, $\begin{pmatrix}1\\-1\end{pmatrix}$ pour $2$. Avec $P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ ($\det P=-2$ et $P^2=2I_2$, donc $P^{-1}=\frac{1}{2}P$) et $D=\begin{pmatrix}6&0\\0&2\end{pmatrix}$, la matrice par blocs $P_4=\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}$ vérifie $P_4^{-1}MP_4=\begin{pmatrix}6I_2&0\\0&2I_2\end{pmatrix}$ :

$$\boxed{P_4=\begin{pmatrix}1&0&1&0\\0&1&0&1\\1&0&-1&0\\0&1&0&-1\end{pmatrix},\qquad D_4=\begin{pmatrix}6&0&0&0\\0&6&0&0\\0&0&2&0\\0&0&0&2\end{pmatrix},\qquad M=P_4D_4P_4^{-1}}$$

($P_4$ est inversible car $P_4^2=2I_4$, donc $P_4^{-1}=\frac{1}{2}P_4$ ; $M$ est diagonalisable, de spectre $\{6,6,2,2\}$.)

### Q22
#### Solution
$X'=MX$ avec $M=P_4D_4P_4^{-1}$ (Q21). En posant $X=P_4Y$, le système devient $Y'=D_4Y$, soit :

$$\begin{aligned}
y_1'&=6y_1\\
y_2'&=6y_2\\
y_3'&=2y_3\\
y_4'&=2y_4
\end{aligned}$$

d'où $y_i(t)=y_i(0)e^{\lambda_i t}$ avec $(\lambda_1,\lambda_2,\lambda_3,\lambda_4)=(6,6,2,2)$. Or $Y(0)=P_4^{-1}X(0)=\frac{1}{2}\begin{pmatrix}x_1(0)+x_3(0)\\x_2(0)+x_4(0)\\x_1(0)-x_3(0)\\x_2(0)-x_4(0)\end{pmatrix}$, et $x_1=y_1+y_3$, $x_2=y_2+y_4$, $x_3=y_1-y_3$, $x_4=y_2-y_4$. Les solutions sont donc :

$$x_1(t)=\frac{x_1(0)+x_3(0)}{2}e^{6t}+\frac{x_1(0)-x_3(0)}{2}e^{2t}$$

$$x_2(t)=\frac{x_2(0)+x_4(0)}{2}e^{6t}+\frac{x_2(0)-x_4(0)}{2}e^{2t}$$

$$x_3(t)=\frac{x_1(0)+x_3(0)}{2}e^{6t}-\frac{x_1(0)-x_3(0)}{2}e^{2t}$$

$$x_4(t)=\frac{x_2(0)+x_4(0)}{2}e^{6t}-\frac{x_2(0)-x_4(0)}{2}e^{2t}$$

### Q23
#### Solution
$e^M=P_4e^{D_4}P_4^{-1}$ avec $e^{D_4}=\begin{pmatrix}e^6I_2&0\\0&e^2I_2\end{pmatrix}$. Par blocs :

$$e^M=\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}\begin{pmatrix}e^6I_2&0\\0&e^2I_2\end{pmatrix}\frac{1}{2}\begin{pmatrix}I_2&I_2\\I_2&-I_2\end{pmatrix}=\begin{pmatrix}\alpha I_2&\beta I_2\\\beta I_2&\alpha I_2\end{pmatrix}$$

avec $\alpha=\dfrac{e^6+e^2}{2}$ et $\beta=\dfrac{e^6-e^2}{2}$, soit explicitement :

$$\boxed{e^M=\frac{1}{2}\begin{pmatrix}e^6+e^2&0&e^6-e^2&0\\0&e^6+e^2&0&e^6-e^2\\e^6-e^2&0&e^6+e^2&0\\0&e^6-e^2&0&e^6+e^2\end{pmatrix}}$$

## Bilan

- **Exercice I** : produit scalaire usuel sur $C([-1,1])$ ; la famille $(1,t)$ est déjà orthogonale, base orthonormée $\bigl(\frac{1}{\sqrt2},\sqrt{\frac32}\,t\bigr)$ ; projeté orthogonal de $e^t$ sur $F$ : $p_F(w)(t)=\sinh 1+\frac{3}{e}t$ ; minimum quadratique obtenu par Pythagore : $\|w\|^2-\|p_F(w)\|^2=1-\frac{7}{e^2}\approx 0{,}0527$.
- **Exercice II** : $\binom{n}{k}(\frac{\lambda}{n})^k(1-\frac{\lambda}{n})^{n-k}\to\frac{\lambda^k e^{-\lambda}}{k!}$ ; $X_n\sim\mathcal{B}(n,\frac{1}{365})$, $\mathbb{E}[X_n]=\frac{n}{365}$ ; pour $n=219$ ($\lambda=0{,}6$) : $P(X_{219}=2)\approx 0{,}099$.
- **Problème** : $M$ diagonalisable ssi un polynôme scindé à racines simples annule $M$ (lemme des noyaux, Q7–Q8) ; matrices par blocs vues comme $V\otimes A$, similitude via $P\otimes I_n$ (Q10, Q14) ; $\begin{pmatrix}4A&2A\\-3A&-A\end{pmatrix}$ diagonalisable ssi $A$ diagonalisable (Q11–Q12) ; $\begin{pmatrix}3A&-2A\\2A&-A\end{pmatrix}$ diagonalisable ssi $A=0$ (Q15–Q17), trigonalisable ssi $A$ trigonalisable, et $\chi_F=\chi_A^2$ (Q18) ; applications : sous-espaces stables $F_1=\operatorname{vect}(e_1+e_3,e_2+e_4)$ et $F_2=\operatorname{vect}(e_1-e_3,e_2-e_4)$ (Q20), diagonalisation de $M$ $4\times4$ de spectre $\{6,6,2,2\}$ (Q21), système différentiel découplé par $P_4$ (Q22), et $e^M=\begin{pmatrix}\alpha I_2&\beta I_2\\\beta I_2&\alpha I_2\end{pmatrix}$ avec $\alpha=\frac{e^6+e^2}{2}$, $\beta=\frac{e^6-e^2}{2}$ (Q23).
