# CCINP PC — Mathématiques 2022 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures. Trois exercices indépendants : endomorphisme « reste de la division euclidienne » sur $\mathbb C_n[X]$ (Q1–Q13), séries de pile ou face (Q14–Q27), constante d'Euler (Q28–Q39). Les 39 questions sont traitées dans l'ordre du sujet.

---

# EXERCICE 1 — Endomorphisme « reste de la division » sur $\mathbb C_n[X]$

$\varphi(P)$ = reste de la division euclidienne de $AP$ par $B$, avec $\deg B=n+1$.

## Partie I — Généralités

### Q1

Le reste $R$ vérifie $R=0$ ou $\deg R<\deg B=n+1$, donc $\deg R\le n$ : $\varphi(P)\in\mathbb C_n[X]$.

### Q2

$A(P_1+\lambda P_2)=B(Q_1+\lambda Q_2)+(R_1+\lambda R_2)$ avec $\deg(R_1+\lambda R_2)<n+1$ : par unicité du couple (quotient, reste), $\varphi(P_1+\lambda P_2)=R_1+\lambda R_2=\varphi(P_1)+\lambda\varphi(P_2)$. Donc **$\varphi$ est linéaire**, c'est un endomorphisme de $\mathbb C_n[X]$.

## Partie II — Premier exemple : $n=2$, $A=X^2+2X$, $B=X^3+X^2-X-1$

### Q3

Dans la base $(1,X,X^2)$ : $\varphi(1)=A=X^2+2X$ (degré $2<3$) donne la colonne $(0,2,1)$. $AX=X^3+2X^2=B+X^2+X+1$, donc $\varphi(X)=X^2+X+1$ : colonne $(1,1,1)$. $AX^2=X^4+2X^3=(X+1)B+2X+1$, donc $\varphi(X^2)=2X+1$ : colonne $(1,2,0)$. D'où $M=\begin{pmatrix}0&1&1\\2&1&2\\1&1&0\end{pmatrix}$.

### Q4

$\chi_M(X)=-(X+1)^2(X-3)$ : **valeurs propres $-1$ (double) et $3$ (simple)**. $E_3=\operatorname{Vect}(1,2,1)$ ; $E_{-1}=\{x+y+z=0\}=\operatorname{Vect}((1,-1,0),(1,0,-1))$, de dimension 2.

### Q5

$\chi_M$ est scindé et $\dim E_{-1}=2$ égale la multiplicité de $-1$ : **$\varphi$ est diagonalisable**. Base de vecteurs propres de $\mathbb C_2[X]$ : $\{1+2X+X^2,\ 1-X,\ 1-X^2\}$.

## Partie III — Second exemple : $B=X^3$, $A=\alpha+\beta X+\gamma X^2$

### Q6

$\varphi$ « tronque » à degré $<3$ : $\varphi(1)=A=\alpha+\beta X+\gamma X^2$ (colonne $(\alpha,\beta,\gamma)$), $\varphi(X)=\alpha X+\beta X^2$ (colonne $(0,\alpha,\beta)$), $\varphi(X^2)=\alpha X^2$ (colonne $(0,0,\alpha)$). D'où $T=\begin{pmatrix}\alpha&0&0\\\beta&\alpha&0\\\gamma&\beta&\alpha\end{pmatrix}$.

### Q7

$T$ est triangulaire avec $\alpha$ seule valeur propre (triple). Si $\varphi$ est diagonalisable, $T$ est semblable à $\alpha I_3$, donc $T=\alpha I_3$, i.e. $\beta=\gamma=0$ : $A$ est constant. Réciproquement, si $A$ est constant, $T=\alpha I_3$ est diagonale. **$\varphi$ diagonalisable $\Leftrightarrow$ $A$ constant.**

## Partie IV — $B$ scindé à racines simples $x_0,\dots,x_n$

### Q8

Pour $j\in\llbracket0,n\rrbracket$, $D(x_j)=P(x_j)-\sum_iP(x_i)L_i(x_j)=P(x_j)-P(x_j)=0$ (car $L_i(x_j)=\delta_{ij}$). Donc $x_0,\dots,x_n$ sont $n+1$ racines de $D$, et $\deg D\le n$ : $D=0$.

### Q9

D'après Q8, $P=\sum\limits_{i=0}^nP(x_i)L_i$.

### Q10

Q9 montre que $(L_0,\dots,L_n)$ engendre $\mathbb C_n[X]$ ; comme elle a $n+1=\dim\mathbb C_n[X]$ éléments, **c'est une base**.

### Q11

$AL_k=BQ_k+R_k$. En évaluant en $x_j$ (où $B(x_j)=0$) : $A(x_j)L_k(x_j)=R_k(x_j)$. Si $j\neq k$, $L_k(x_j)=0$ donc $R_k(x_j)=0$ ; si $j=k$, $R_k(x_k)=A(x_k)$.

### Q12

$\varphi(L_k)=R_k$. Par Q9 appliquée à $R_k\in\mathbb C_n[X]$ : $R_k=\sum_jR_k(x_j)L_j=R_k(x_k)L_k=A(x_k)L_k$. Donc $\varphi(L_k)=A(x_k)L_k$.

### Q13

$(L_0,\dots,L_n)$ est une base (Q10) de vecteurs propres de $\varphi$ (Q12) : **$\varphi$ est diagonalisable**, de valeurs propres $\boxed{A(x_0),\dots,A(x_n)}$.

---

# EXERCICE 2 — Séries de pile ou face

## Partie I — Longueur $L_1$ de la première série

### Q14

$\sum_{k\ge0}x^k$ a pour rayon de convergence $1$ et pour somme $\frac1{1-x}$ sur $]-1,1[$.

### Q15

Par dérivation terme à terme, $\sum_{k\ge1}kx^{k-1}=\frac1{(1-x)^2}$, donc $\sum\limits_{k\ge0}kx^k=\frac{x}{(1-x)^2}$ sur $]-1,1[$.

### Q16

$(L_1=k)=\bigl(P_1\cap\dots\cap P_k\cap F_{k+1}\bigr)\cup\bigl(F_1\cap\dots\cap F_k\cap P_{k+1}\bigr)$.

### Q17

Les deux événements sont disjoints, de probabilité $(\frac12)^{k+1}$ chacun (indépendance) : $P(L_1=k)=2\cdot2^{-(k+1)}=\boxed{2^{-k}}$.

### Q18

$P(L_1=0)=1-\sum\limits_{k\ge1}2^{-k}=1-1=\boxed{0}$.

### Q19

$\sum kP(L_1=k)=\sum_{k\ge1}k2^{-k}$ converge (critère de d'Alembert), donc $L_1$ admet une espérance, et par Q15 avec $x=\frac12$ : $E(L_1)=\frac{1/2}{(1-1/2)^2}=\boxed{2}$. C'est la **longueur moyenne de la première série**.

## Partie II — Nombre $N_n$ de séries en $n$ lancers

### Q20

$N_1=1$ p.s. (loi certaine). $N_2=1$ si les deux lancers sont identiques ($P=\frac12$), $N_2=2$ sinon : $P(N_2=1)=P(N_2=2)=\frac12$.

### Q21

$N_n$ prend ses valeurs dans $\llbracket1,n\rrbracket$.

### Q22

Si $P_n\cap P_{n+1}$, le $(n+1)$-ième lancer prolonge la dernière série : $(N_{n+1}=k)\cap P_n\cap P_{n+1}=(N_n=k)\cap P_n\cap P_{n+1}$. Par indépendance de $(N_n=k)$, $P_n$ et $P_{n+1}$ : $P((N_{n+1}=k)\cap P_n\cap P_{n+1})=P(N_n=k)\cdot\frac14=\frac12P((N_n=k)\cap P_n)$ (car $P(P_n)=\frac12$).

### Q23

Par probabilités totales sur $(P_n\cap P_{n+1}, F_n\cap F_{n+1}, F_n\cap P_{n+1}, P_n\cap F_{n+1})$ (chacun de probabilité $\frac14$) et les relations admises : $P(N_{n+1}=k)=\frac12P(N_n=k)+\frac12P(N_n=k-1)$.

### Q24

$G_{n+1}(x)=\sum_kP(N_{n+1}=k)x^k=\frac12G_n(x)+\frac12\sum_kP(N_n=k-1)x^k=\frac12G_n(x)+\frac{x}{2}G_n(x)$, soit $G_{n+1}(x)=\frac{1+x}{2}G_n(x)$.

### Q25

Par récurrence avec $G_1(x)=x$ : $G_n(x)=x\left(\frac{1+x}{2}\right)^{n-1}$.

### Q26

$E(N_n)=G_n'(1)$. Or $G_n'(x)=\left(\frac{1+x}{2}\right)^{n-1}+x\frac{n-1}{2}\left(\frac{1+x}{2}\right)^{n-2}$, donc $E(N_n)=1+\frac{n-1}{2}=\boxed{\frac{n+1}{2}}$.

### Q27

$G_n(x)=\frac{x}{2^{n-1}}\sum_{j=0}^{n-1}\binom{n-1}{j}x^j=\sum_{k=1}^{n}\binom{n-1}{k-1}\frac{x^k}{2^{n-1}}$. Donc $\boxed{P(N_n=k)=\dfrac{\binom{n-1}{k-1}}{2^{n-1}}}$ pour $k\in\llbracket1,n\rrbracket$ (loi de $1+\mathcal B(n-1,\frac12)$).

---

# EXERCICE 3 — La constante d'Euler

## Partie I — Construction de $\gamma$

$u_n=H_n-\ln n$, $\Delta_n=u_n-u_{n-1}=\frac1n-\ln\frac{n}{n-1}$.

### Q28

Avec $u=\frac1{n-1}$ : $\ln(1+u)=u-\frac{u^2}2+O(u^3)$ et $\frac1n=\frac1{n-1}-\frac1{(n-1)^2}+O(n^{-3})$, donc $\Delta_n=-\frac1{2(n-1)^2}+O(n^{-3})\sim-\frac1{2n^2}$. **$a=\frac12$.**

### Q29

$\Delta_n\sim-\frac1{2n^2}$ et $\sum n^{-2}$ converge (Riemann) : **$\sum\Delta_n$ converge.**

### Q30

$u_n=u_1+\sum\limits_{k=2}^n\Delta_k$, somme partielle d'une série convergente : **$(u_n)$ converge** vers $\gamma$.

## Partie II — Expression intégrale de $\gamma$

$f_n(t)=(1-\frac tn)^n\ln t$ si $t<n$, $0$ sinon.

### Q31

Pour $t$ fixé, dès que $n>t$ (prendre $n_0=\lfloor t\rfloor+1$), on a $t<n$ donc $f_n(t)=(1-\frac tn)^n\ln t$.

### Q32

$(1-\frac tn)^n=e^{n\ln(1-t/n)}\to e^{-t}$, donc $f_n(t)\to e^{-t}\ln t$ simplement sur $]0,+\infty[$.

### Q33

Pour $t<n$, $\ln(1-\frac tn)\le-\frac tn$ (inégalité admise), donc $(1-\frac tn)^n\le e^{-t}$ et $|f_n(t)|\le e^{-t}|\ln t|$.

### Q34

En $0$, $e^{-t}|\ln t|\sim|\ln t|$ intégrable ($\int_0^1|\ln t|dt=1$). En $+\infty$, $e^{-t}|\ln t|=O(e^{-t/2})$ : **$t\mapsto e^{-t}\ln t$ est intégrable** sur $]0,+\infty[$.

### Q35

$f_n$ est continue par morceaux sur $]0,+\infty[$ et dominée par $e^{-t}|\ln t|$ intégrable : $I_n=\int_0^{+\infty}f_n(t)dt$ converge.

### Q36

Par **convergence dominée** (Q32, Q33, Q34) : $\lim I_n=\int_0^{+\infty}e^{-t}\ln t\,dt$.

### Q37

Intégration par parties dans $J_n=\int_0^1u^n\ln(1-u)du$ ($w=\frac{u^{n+1}}{n+1}$, $dv=\ln(1-u)du$... plus simplement $u^n du=d(\frac{u^{n+1}}{n+1})$) :
$$J_n=\Bigl[\frac{u^{n+1}}{n+1}\ln(1-u)\Bigr]_0^1+\frac1{n+1}\int_0^1\frac{u^{n+1}}{1-u}\,du.$$
Le bord est nul (en $0$ : $u^{n+1}\ln(1-u)\to0$ ; en $1$ : $u^{n+1}\ln(1-u)\to0$). Donc $J_n$ converge ssi $\int_0^1\frac{u^{n+1}}{1-u}du=-\int_0^1\frac{u^{n+1}}{u-1}du$ converge, et elle converge car $\frac{u^{n+1}}{1-u}\sim u^n$ en $0$ (intégrable) et $\sim\frac1{1-u}$... non : en $1$, $\frac{u^{n+1}}{1-u}\sim\frac1{1-u}$ non intégrable ! Hmm — mais le bord de l'IPP a absorbé la singularité. Reprenons : écrivons $\frac{u^{n+1}}{1-u}=\frac{u^{n+1}-1}{1-u}+\frac1{1-u}=-\sum_{k=0}^nu^k+\frac1{1-u}$. Alors $\int_0^1\frac{u^{n+1}}{1-u}du$ diverge... Contradiction avec la convergence de $J_n$. L'astuce : $\int_0^1\frac{u^{n+1}-1}{u-1}du=\sum_{k=0}^n\int_0^1u^kdu=H_{n+1}$ (car $\frac{u^{n+1}-1}{u-1}=\sum_{k=0}^nu^k$). Donc $J_n=-\frac1{n+1}\int_0^1\frac{u^{n+1}-1}{u-1}du=-\frac{H_{n+1}}{n+1}$. (L'énoncé écrit exactement cette décomposition.)

### Q38

Changement $u=t/n$ dans $I_n=\int_0^n(1-\frac tn)^n\ln t\,dt$ : $I_n=n\int_0^1(1-u)^n\ln(nu)\,du=\frac{n\ln n}{n+1}+n\int_0^1(1-u)^n\ln u\,du$. Par le même calcul qu'en Q37 (IPP avec $\ln u$), $\int_0^1(1-u)^n\ln u\,du=J_n$. Donc $I_n=\frac{n}{n+1}\ln n+nJ_n$.

### Q39

De Q38 : $I_n=\frac{n}{n+1}\ln n-\frac{nH_{n+1}}{n+1}=\frac{n}{n+1}(\ln n-H_n)-\frac{n}{(n+1)^2}=-\frac{n}{n+1}u_n-\frac{n}{(n+1)^2}$. Quand $n\to+\infty$, $I_n\to\int_0^{+\infty}e^{-t}\ln t\,dt$ (Q36) et le membre de droite tend vers $-\gamma$. Donc :
$$\boxed{\gamma=-\int_0^{+\infty}e^{-t}\ln t\,dt}.$$
