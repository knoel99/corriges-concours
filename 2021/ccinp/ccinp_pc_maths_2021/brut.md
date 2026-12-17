# CCINP PC — Mathématiques 2021 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures. Trois exercices indépendants : urnes de Pólya (Q1–Q11), équation fonctionnelle $f(x+1)+f(x)=\frac1{x^2}$ (Q12–Q24), méthode de Héron scalaire puis matricielle (Q25–Q38). Les 38 questions sont traitées dans l'ordre du sujet.

---

# EXERCICE 1 — Les urnes de Pólya

Urne initiale : $b$ blanches, $r$ rouges ; tirage avec remise + ajout d'une boule de la couleur tirée. $X_n=1$ si blanc au $n$-ième tirage, $S_n=b+\sum_{k=1}^nX_k$.

## Partie I — Préliminaires

### Q1

$P(X_1=1)=\dfrac{b}{b+r}$ : $X_1\sim\mathcal B\left(\frac{b}{b+r}\right)$.

### Q2

Après un tirage blanc, l'urne contient $b+1$ blanches sur $b+r+1$ : $P(X_2=1\,|\,X_1=1)=\dfrac{b+1}{b+r+1}$. Par probabilités totales :
$$P(X_2=1)=\frac{b}{b+r}\cdot\frac{b+1}{b+r+1}+\frac{r}{b+r}\cdot\frac{b}{b+r+1}=\frac{b(b+1+r)}{(b+r)(b+r+1)}=\frac{b}{b+r}.$$
Donc $X_2\sim\mathcal B\left(\frac{b}{b+r}\right)$.

### Q3

$S_n$ est le **nombre de boules blanches** dans l'urne après le $n$-ième tirage. Valeurs : $\llbracket b,\,n+b\rrbracket$.

## Partie II — La loi de $X_n$

### Q4

Sachant $S_n=k$, l'urne contient $k$ blanches sur $b+r+n$ boules : $P(X_{n+1}=1\,|\,S_n=k)=\dfrac{k}{b+r+n}$.

### Q5

Par probabilités totales : $P(X_{n+1}=1)=\sum_kP(S_n=k)\frac{k}{b+r+n}=\frac{E(S_n)}{b+r+n}$.

### Q6

$E(S_n)=b+\sum_{k=1}^nE(X_k)$. Initialisation : $E(X_1)=\frac{b}{b+r}$. Hérédité : si $E(X_k)=\frac{b}{b+r}$ pour $k\le n$, alors $E(S_n)=b+\frac{nb}{b+r}$ et par Q5 : $P(X_{n+1}=1)=\frac{b+\frac{nb}{b+r}}{b+r+n}=\frac{b}{b+r}$. Donc **$X_n\sim\mathcal B\left(\frac{b}{b+r}\right)$** pour tout $n$.

## Partie III — Loi de $S_n$ pour $b=r=1$

### Q7

$(S_n=1)=(X_1=0)\cap\dots\cap(X_n=0)$ (aucun tirage blanc).

### Q8

$P(S_n=1)=\prod_{k=1}^nP(X_k=0\,|\,X_1=\dots=X_{k-1}=0)=\prod_{k=1}^n\frac{k}{k+1}=\frac1{n+1}$ (télescopage).

### Q9

Sachant $S_n=\ell$, l'urne contient $\ell$ blanches sur $n+2$ boules : $P(X_{n+1}=1\,|\,S_n=\ell)=\frac{\ell}{n+2}$. Donc $P(S_{n+1}=k\,|\,S_n=\ell)$ vaut $\frac{\ell}{n+2}$ si $\ell=k-1$ (tirage blanc), $\frac{n+2-\ell}{n+2}=\frac{n+2-k}{n+2}$ si $\ell=k$ (tirage rouge), et $0$ sinon.

### Q10

Par probabilités totales avec Q9 : $P(S_{n+1}=k)=\frac{k-1}{n+2}P(S_n=k-1)+\frac{n+2-k}{n+2}P(S_n=k)$.

### Q11

Initialisation : $S_1\in\{1,2\}$ avec $P=\frac12$ chaque (uniforme sur $\llbracket1,2\rrbracket$). Hérédité : si $S_n$ uniforme sur $\llbracket1,n+1\rrbracket$, alors pour $k\in\llbracket2,n+1\rrbracket$, Q10 donne $P(S_{n+1}=k)=\frac1{n+1}\left(\frac{k-1}{n+2}+\frac{n+2-k}{n+2}\right)=\frac1{n+2}$ ; les bords $k=1$ et $k=n+2$ donnent aussi $\frac1{n+2}$ (Q8 et l'admis). Donc **$S_{n+1}$ est uniforme sur $\llbracket1,n+2\rrbracket$**.

---

# EXERCICE 2 — Équation fonctionnelle $f(x+1)+f(x)=\frac1{x^2}$, $\lim_{+\infty}f=0$

$\phi_k(x)=\frac{(-1)^k}{(x+k)^2}$, $\phi=\sum_{k\ge0}\phi_k$.

## Partie I — Existence et unicité

### Q12

Pour $x>0$ fixé, $|\phi_k(x)|=\frac1{(x+k)^2}$ décroît vers $0$ : série alternée convergente. **Convergence simple** sur $]0,+\infty[$.

### Q13

$\phi(x+1)+\phi(x)=\sum\limits_{k\ge0}\frac{(-1)^k}{(x+1+k)^2}+\sum\limits_{k\ge0}\frac{(-1)^k}{(x+k)^2}$. En réindexant la première ($j=k+1$) : $\sum\limits_{j\ge1}\frac{(-1)^{j-1}}{(x+j)^2}=-\sum\limits_{j\ge1}\frac{(-1)^j}{(x+j)^2}$. Il reste le terme $k=0$ de la seconde : $\frac1{x^2}$.

### Q14

Critère spécial des séries alternées : le reste est majoré par la valeur absolue du premier terme omis, $\frac1{(x+n+1)^2}$.

### Q15

Q13 donne l'équation fonctionnelle ; Q14 avec $n=0$... plus précisément $|\phi(x)|\le\frac1{x^2}\to0$ en $+\infty$. Donc $\phi$ convient.

### Q16

De (P) : $f(x)=\frac1{x^2}-f(x+1)$. Par récurrence : $f(x)=(-1)^{n+1}f(x+n+1)+\sum\limits_{k=0}^n\frac{(-1)^k}{(x+k)^2}$.

### Q17

Quand $n\to+\infty$, $(-1)^{n+1}f(x+n+1)\to0$ (car $f(y)\to0$), donc $f(x)=\sum\limits_{k\ge0}\frac{(-1)^k}{(x+k)^2}=\phi(x)$. **Unicité.**

## Partie II — Étude de $\phi$

### Q18

Sur $[\varepsilon,+\infty[$, $|\phi_k(x)|\le\frac1{(\varepsilon+k)^2}$ et $\sum\frac1{(\varepsilon+k)^2}$ converge : **convergence normale**, donc uniforme.

### Q19

Chaque $\phi_k$ est continue, et la convergence est uniforme sur tout $[\varepsilon,A]$ : $\phi$ est continue sur $]0,+\infty[$. De (P) : $\phi(x)=\frac1{x^2}-\phi(x+1)$, et $\phi(x+1)\to\phi(1)$ quand $x\to0^+$, donc $\boxed{\phi(x)\sim\frac1{x^2}}$ au voisinage de $0^+$.

### Q20

Les dérivées $\phi_k'(x)=\frac{2(-1)^{k+1}}{(x+k)^3}$ vérifient $|\phi_k'(x)|\le\frac2{(\varepsilon+k)^3}$ sur $[\varepsilon,+\infty[$ : convergence normale des dérivées, donc $\phi$ est dérivable et $\phi'(x)=\sum\limits_{k\ge0}\frac{2(-1)^{k+1}}{(x+k)^3}$.

### Q21

La série $\sum\frac{2(-1)^{k+1}}{(x+k)^3}$ est alternée, à termes décroissants en module ; par le critère spécial, sa somme a le signe du premier terme, $-\frac2{x^3}<0$. Donc $\phi'<0$ : **$\phi$ est décroissante**.

### Q22

Pour $x>1$ : $\phi$ décroissante donne $\phi(x+1)\le\phi(x)$ et $\phi(x)\le\phi(x-1)$. Alors $2\phi(x)=\frac1{x^2}-\phi(x+1)+\phi(x)\ge\frac1{x^2}$ (car $\phi(x)\ge\phi(x+1)$) ; et $2\phi(x)=\frac1{(x-1)^2}-\phi(x-1)+\phi(x)\le\frac1{(x-1)^2}$ (car $\phi(x)\le\phi(x-1)$). Donc $\frac1{x^2}\le2\phi(x)\le\frac1{(x-1)^2}$, d'où $\boxed{\phi(x)\sim\frac1{2x^2}}$ en $+\infty$.

## Partie III — Expression intégrale

### Q23

En $0$, $t^{x+k-1}\ln t=o(t^{x+k-3/2})$ avec $x+k-3/2>-1$ : intégrable sur $]0,1]$. Par IPP ($a=x+k$) :
$$\int_0^1t^{a-1}\ln t\,dt=\Bigl[\frac{t^a}{a}\ln t\Bigr]_0^1-\frac1a\int_0^1t^{a-1}dt=-\frac1{a^2}.$$

### Q24

Par Q23, $\frac{(-1)^k}{(x+k)^2}=-(-1)^k\int_0^1t^{x+k-1}\ln t\,dt$. Donc $\phi(x)=-\sum\limits_{k\ge0}(-1)^k\int_0^1t^{x+k-1}\ln t\,dt=-\int_0^1\frac{t^{x-1}\ln t}{1+t}\Bigl(\sum_{k\ge0}(-t)^k\Bigr)... $ plus simplement, par Fubini (série géométrique $\sum(-t)^k=\frac1{1+t}$ absolument convergente sur $[0,1[$ et domination) :
$$\phi(x)=-\int_0^1\frac{t^{x-1}\ln t}{1+t}\,dt.$$

---

# EXERCICE 3 — Méthode de Héron

$f_0(x)=1$, $f_{k+1}(x)=\frac12\left(f_k(x)+\frac{x}{f_k(x)}\right)$.

## Partie I — Convergence scalaire

### Q25

$f_k(x)^2-x=\left(\frac{f_{k-1}(x)^2-x}{2f_{k-1}(x)}\right)^2\ge0$, donc $f_k(x)\ge\sqrt x$ pour $k\ge1$.

### Q26

$f_{k+1}(x)-f_k(x)=\frac{x-f_k(x)^2}{2f_k(x)}\le0$ (Q25) : la suite $(f_k(x))_{k\ge1}$ est **décroissante**.

### Q27

Décroissante et minorée par $\sqrt x$ : elle converge vers $\ell\ge\sqrt x$, et $\ell=\frac12(\ell+\frac{x}{\ell})$ donne $\ell^2=x$, donc $\ell=\sqrt x$. **Convergence simple vers $x\mapsto\sqrt x$.**

### Q28

$f_{k+1}(x)-\sqrt x=\frac{(f_k(x)-\sqrt x)^2}{2f_k(x)}=\frac{f_k(x)-\sqrt x}{2}\left(1-\frac{\sqrt x}{f_k(x)}\right)$.

### Q29

De Q28, $0\le f_{k+1}(x)-\sqrt x\le\frac{f_k(x)-\sqrt x}{2}$ (car $0\le1-\frac{\sqrt x}{f_k}\le1$). Par récurrence, $f_k(x)-\sqrt x\le\frac{f_1(x)-\sqrt x}{2^{k-1}}=\frac{(1-\sqrt x)^2}{2^k}\le\frac{1+x}{2^k}$ (car $(1-\sqrt x)^2\le1+x$). Donc $\left|f_k(x)-\sqrt x\right|\le\dfrac{1+x}{2^k}$.

## Partie II — Racines carrées matricielles

### Q30

$A=B^2\Rightarrow\det A=(\det B)^2\ge0$.

### Q31

En dimension 2, la réciproque est fausse : $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ a $\det A=0\ge0$ mais pas de racine carrée. En effet, si $B=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ vérifiait $B^2=A$, alors $a^2+bc=0$, $d^2+bc=0$, $b(a+d)=1$, $c(a+d)=0$. Les deux dernières donnent $a+d\neq0$ et $c=0$, donc $a=d=0$, contredisant $a+d\neq0$.

### Q32

$S$ symétrique réelle : par le **théorème spectral**, elle est diagonalisable dans une base orthonormée de $\mathbb R^n$.

### Q33

$P$ orthogonale ($P^{-1}=P^T$), $\Delta$ diagonale : $R^T=(P\Delta P^{-1})^T=P\Delta^TP^T=R$, donc $R$ est symétrique ; et $R^2=P\Delta^2P^{-1}=PDP^{-1}=S$ : **$R$ est une racine carrée symétrique de $S$**.

## Partie III — Approximation matricielle

### Q34

$P^{-1}I_nP=I_n\in D_n^+$, donc $I_n\in C_P$. Si $M\in C_P$, $P^{-1}MP=\operatorname{diag}(\mu_1,\dots,\mu_n)$ avec $\mu_i>0$ : $M$ est inversible. Alors $P^{-1}\left(\frac{M+SM^{-1}}2\right)P=\operatorname{diag}\left(\frac{\mu_i+\lambda_i/\mu_i}{2}\right)\in D_n^+$ (car $\mu_i>0$, $\lambda_i>0$), donc $\frac{M+SM^{-1}}2\in C_P$.

### Q35

$V_k=P^{-1}U_kP$. De $U_k=\frac12(U_{k-1}+SU_{k-1}^{-1})$ : $V_k=\frac12(V_{k-1}+DV_{k-1}^{-1})$. Par récurrence, comme $V_0=I_n=\operatorname{diag}(f_0(\lambda_i))$ et $f_k$ vérifie la même récurrence scalaire, $V_k=\operatorname{diag}(f_k(\lambda_1),\dots,f_k(\lambda_n))$.

### Q36

$R-U_k=P(\Delta-V_k)P^{-1}$, et $N$ est invariante par conjugaison orthogonale : $N(PBP^{-1})^2=\operatorname{Tr}(PBP^{-1}P^{-T}B^TP^T)=\operatorname{Tr}(BB^T)=N(B)^2$. Donc $N(R-U_k)=N(\Delta-V_k)$.

### Q37

$N(\Delta-V_k)^2=\sum\limits_{i=1}^n\left(f_k(\lambda_i)-\sqrt{\lambda_i}\right)^2\le\sum\limits_{i=1}^n\frac{(1+\lambda_i)^2}{4^k}\le\frac{\left(\sum_i(1+\lambda_i)\right)^2}{4^k}=\frac{(\operatorname{Tr}S+n)^2}{4^k}$ (Q29). Donc $N(R-U_k)\le\dfrac{\operatorname{Tr}S+n}{2^k}$.

### Q38

$N(R-U_k)\to0$ : **$(U_k)$ converge vers $R$**, racine carrée symétrique de $S$.
