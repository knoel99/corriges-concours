# CCINP PC — Mathématiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois exercices indépendants, 39 questions. **Exercice 1** : l'endomorphisme $\varphi(P)$ = reste de la division euclidienne de $AP$ par $B$ sur $\mathbb C_n[X]$ ; exemples (matrice $M$, matrice triangulaire $T$), puis cas $B$ scindé à racines simples : base de Lagrange et $\varphi(L_k)=A(x_k)L_k$. **Exercice 2** : séries de pile ou face — longueur $L_1$ de la première série ($E(L_1)=2$), nombre $N_n$ de séries ($E(N_n)=(n+1)/2$, loi $\binom{n-1}{k-1}/2^{n-1}$). **Exercice 3** : constante d'Euler $\gamma=\lim(H_n-\ln n)$ et $\gamma=-\int_0^{+\infty}e^{-t}\ln t\,dt$. Questions les plus accessibles : Q1–Q2, Q8–Q10, Q14–Q19, Q20–Q21, Q28–Q30. Durée : environ 1 h 20 par exercice.

---

# EXERCICE 1 — Endomorphisme « reste de la division »

## Partie I — Généralités

### Q1

> [!INDICATION]
> Le reste d'une division euclidienne par $B$ est de degré $<\deg B=n+1$, donc $\le n$.

#### Solution

$\varphi(P)\in\mathbb C_n[X]$.

### Q2

> [!INDICATION]
> Sommer les deux égalités $AP_i=BQ_i+R_i$ ; utiliser l'unicité du couple (quotient, reste).

> [!METHODE]
> Unicité de la division euclidienne : si $BQ+R=BQ'+R'$ avec $\deg R,\deg R'<\deg B$, alors $B(Q-Q')=R'-R$ et les degrés imposent $Q=Q'$, $R=R'$.

#### Solution

$\varphi(P_1+\lambda P_2)=\varphi(P_1)+\lambda\varphi(P_2)$ : $\varphi$ est un endomorphisme.

> [!METHODE]
> La linéarité vient de l'unicité du couple (quotient, reste) dans la division euclidienne : la combinaison linéaire des divisions est la division de la combinaison linéaire.

## Partie II — $A=X^2+2X$, $B=X^3+X^2-X-1$

### Q3

> [!INDICATION]
> Calculer $\varphi(1)$, $\varphi(X)$, $\varphi(X^2)$ par division euclidienne et lire les colonnes.

> [!PIEGE]
> $AX=X^3+2X^2$ a même degré que $B$ : il faut diviser (quotient 1, reste $X^2+X+1$).

#### Solution

$M=\begin{pmatrix}0&1&1\\2&1&2\\1&1&0\end{pmatrix}$.

> [!METHODE]
> Colonne $j$ = coordonnées de $\varphi(X^{j-1})$ dans la base $(1,X,X^2)$ ; penser à diviser quand le degré atteint 3.

### Q4

> [!INDICATION]
> Calculer $\chi_M$ ; chercher une racine évidente. Pour $E_{-1}$, résoudre $x+y+z=0$.

#### Solution

VP : $-1$ (double), $3$ (simple). $E_3=\operatorname{Vect}(1,2,1)$, $E_{-1}=\operatorname{Vect}((1,-1,0),(1,0,-1))$.

> [!METHODE]
> Pour vérifier la diagonalisabilité : comparer $\dim E_\lambda$ et la multiplicité de $\lambda$ dans $\chi_M$.

### Q5

> [!INDICATION]
> $\chi_M$ scindé + $\dim E_{-1}=2$ = multiplicité : diagonalisable.

#### Solution

Base de vecteurs propres : $1+2X+X^2$, $1-X$, $1-X^2$.

## Partie III — $B=X^3$, $A=\alpha+\beta X+\gamma X^2$

### Q6

> [!INDICATION]
> « Reste par $X^3$ » = troncature aux degrés $<3$ : $\varphi(P)=\mathrm{tronc}_{<3}(AP)$.

#### Solution

$T=\begin{pmatrix}\alpha&0&0\\\beta&\alpha&0\\\gamma&\beta&\alpha\end{pmatrix}$.

### Q7

> [!INDICATION]
> $T$ triangulaire : seule VP $\alpha$. Diagonalisable $\Rightarrow$ semblable à $\alpha I$ $\Rightarrow$ égale à $\alpha I$.

> [!PIEGE]
> Une matrice triangulaire avec une seule valeur propre $\alpha$ est diagonalisable ssi elle vaut $\alpha I$ (sinon le sous-espace propre est de dimension $<n$).

#### Solution

$\varphi$ diagonalisable $\Leftrightarrow$ $\beta=\gamma=0$ $\Leftrightarrow$ $A$ constant.

> [!METHODE]
> Argument général : si $T$ n'a qu'une valeur propre $\alpha$ et est diagonalisable, alors $T=P(\alpha I)P^{-1}=\alpha I$.

## Partie IV — $B$ scindé à racines simples

### Q8

> [!INDICATION]
> Évaluer $D$ en chaque $x_j$ avec $L_i(x_j)=\delta_{ij}$ ; $D$ a $n+1$ racines et degré $\le n$.

#### Solution

$D=0$.

### Q9

> [!INDICATION]
> Conséquence directe de Q8.

#### Solution

$P=\sum\limits_{i=0}^nP(x_i)L_i$.

### Q10

> [!INDICATION]
> Q9 = la famille engendre ; cardinal $n+1=\dim$ : c'est une base.

#### Solution

$(L_0,\dots,L_n)$ est une base de $\mathbb C_n[X]$.

### Q11

> [!INDICATION]
> Évaluer $AL_k=BQ_k+R_k$ en $x_j$ (où $B(x_j)=0$).

#### Solution

$R_k(x_j)=0$ si $j\neq k$, $R_k(x_k)=A(x_k)$.

### Q12

> [!INDICATION]
> Appliquer Q9 au polynôme $R_k=\varphi(L_k)$ et utiliser Q11.

#### Solution

$\varphi(L_k)=A(x_k)L_k$.

### Q13

> [!INDICATION]
> Q10 + Q12 : base de vecteurs propres.

#### Solution

$\varphi$ diagonalisable, VP $A(x_0),\dots,A(x_n)$.

---

# EXERCICE 2 — Séries de pile ou face

## Partie I — Longueur $L_1$ de la première série

### Q14

> [!INDICATION]
> Série géométrique : à réciter.

#### Solution

Rayon $1$, somme $\frac1{1-x}$ sur $]-1,1[$.

### Q15

> [!INDICATION]
> Dériver terme à terme la série géométrique (rayon 1).

#### Solution

$\sum\limits_{k\ge0}kx^k=\frac{x}{(1-x)^2}$.

### Q16

> [!INDICATION]
> La première série a longueur $k$ si les $k$ premiers lancers sont identiques et le $(k+1)$-ième est différent.

#### Solution

$(L_1=k)=(P_1\cap\dots\cap P_k\cap F_{k+1})\cup(F_1\cap\dots\cap F_k\cap P_{k+1})$.

### Q17

> [!INDICATION]
> Indépendance des lancers ; deux cas disjoints de probabilité $2^{-(k+1)}$.

#### Solution

$P(L_1=k)=2^{-k}$.

> [!METHODE]
> $P(L_1=k)=2\times(\frac12)^{k+1}$ : deux « motifs » possibles (que des piles puis face, ou que des faces puis pile).

### Q18

> [!INDICATION]
> $L_1=0$ est le complémentaire de $\bigcup_{k\ge1}(L_1=k)$.

#### Solution

$P(L_1=0)=0$.

### Q19

> [!INDICATION]
> $E(L_1)=\sum kP(L_1=k)$ existe car la série converge (d'Alembert) ; utiliser Q15 en $x=\frac12$.

> [!METHODE]
> Pour $x\in]0,1[$, $\sum_{k\ge1}kx^k=\frac{x}{(1-x)^2}$ : en $x=\frac12$, cela vaut $2$.

#### Solution

$E(L_1)=2$ : longueur moyenne de la première série.

> [!PIEGE]
> $L_1=0$ (série infinie) a probabilité nulle, mais il faut le justifier (Q18) avant de sommer sur $\mathbb N^*$.

## Partie II — Nombre $N_n$ de séries

### Q20

> [!INDICATION]
> Après 1 lancer il y a toujours 1 série. Après 2 lancers : 1 série si identiques, 2 sinon.

#### Solution

$N_1=1$ p.s. ; $P(N_2=1)=P(N_2=2)=\frac12$.

### Q21

> [!INDICATION]
> Chaque lancer ajoute au plus une série.

#### Solution

$N_n\in\llbracket1,n\rrbracket$.

### Q22

> [!INDICATION]
> Si $P_n\cap P_{n+1}$, le $(n+1)$-ième lancer ne crée pas de nouvelle série. Indépendance de $(N_n=k)$ ( lancers $1..n$) et de $P_{n+1}$.

#### Solution

$P((N_{n+1}=k)\cap P_n\cap P_{n+1})=\frac12P((N_n=k)\cap P_n)$.

### Q23

> [!INDICATION]
> Probabilités totales sur les 4 événements de probabilité $\frac14$ ; les 4 relations (2 données, 2 admises) donnent chacune la moitié.

#### Solution

$P(N_{n+1}=k)=\frac12P(N_n=k)+\frac12P(N_n=k-1)$.

### Q24

> [!INDICATION]
> Multiplier Q23 par $x^k$ et sommer : le terme en $k-1$ fait apparaître un facteur $x$.

#### Solution

$G_{n+1}(x)=\frac{1+x}{2}G_n(x)$.

### Q25

> [!INDICATION]
> Récurrence avec $G_1(x)=x$.

#### Solution

$G_n(x)=x\left(\frac{1+x}{2}\right)^{n-1}$.

> [!METHODE]
> La récurrence $G_{n+1}=\frac{1+x}{2}G_n$ avec $G_1=x$ « itère » la transformation affine : $G_n=x(\frac{1+x}2)^{n-1}$.

### Q26

> [!INDICATION]
> $E(N_n)=G_n'(1)$.

#### Solution

$E(N_n)=\frac{n+1}{2}$.

### Q27

> [!INDICATION]
> Développer $G_n$ par le binôme de Newton et identifier les coefficients de $x^k$.

#### Solution

$P(N_n=k)=\binom{n-1}{k-1}/2^{n-1}$, $k\in\llbracket1,n\rrbracket$.

> [!METHODE]
> Interprétation : $N_n=1+$ nombre de changements de côté parmi les $n-1$ transitions, chaque transition étant un succès de probabilité $\frac12$ indépendant : loi binomiale décalée.

---

# EXERCICE 3 — La constante d'Euler

## Partie I — Construction de $\gamma$

### Q28

> [!INDICATION]
> $\Delta_n=\frac1n-\ln(1+\frac1{n-1})$ ; DL de $\ln(1+u)$ à l'ordre 2 et de $\frac1n$ en $\frac1{n-1}$.

> [!METHODE]
> $\frac1n=\frac1{n-1}\cdot\frac1{1+1/(n-1)}=\frac1{n-1}-\frac1{(n-1)^2}+O(n^{-3})$.

#### Solution

$\Delta_n\sim-\frac1{2n^2}$ : $a=\frac12$.

### Q29

> [!INDICATION]
> Équivalent + Riemann ($\alpha=2>1$).

#### Solution

$\sum\Delta_n$ converge.

### Q30

> [!INDICATION]
> $u_n=u_1+\sum_{k=2}^n\Delta_k$ : somme partielle d'une série convergente.

#### Solution

$(u_n)$ converge vers $\gamma$.

## Partie II — Expression intégrale

### Q31

> [!INDICATION]
> Pour $n>t$, la condition $t<n$ est réalisée.

#### Solution

$n_0=\lfloor t\rfloor+1$ convient.

### Q32

> [!INDICATION]
> $(1-\frac tn)^n\to e^{-t}$ (passer par le logarithme).

#### Solution

$f_n(t)\to e^{-t}\ln t$ simplement.

### Q33

> [!INDICATION]
> $\ln(1-\frac tn)\le-\frac tn$ (inégalité admise avec $x=-\frac tn>-1$).

#### Solution

$|f_n(t)|\le e^{-t}|\ln t|$.

### Q34

> [!INDICATION]
> En $0$ : $|\ln t|$ intégrable. En $+\infty$ : l'exponentielle domine le logarithme.

#### Solution

$e^{-t}\ln t$ intégrable sur $]0,+\infty[$.

### Q35

> [!INDICATION]
> Domination par $e^{-t}|\ln t|$.

#### Solution

$I_n$ converge.

### Q36

> [!INDICATION]
> Théorème de convergence dominée avec Q32, Q33, Q34.

#### Solution

$\lim I_n=\int_0^{+\infty}e^{-t}\ln t\,dt$.

### Q37

> [!INDICATION]
> IPP avec $d(\frac{u^{n+1}}{n+1})=u^n du$ ; puis $\frac{u^{n+1}-1}{u-1}=\sum_{k=0}^nu^k$ (somme géométrique).

> [!PIEGE]
> Ne pas oublier de justifier que le bord $[\frac{u^{n+1}}{n+1}\ln(1-u)]_0^1$ est nul.

#### Solution

$J_n=-\frac1{n+1}\int_0^1\frac{u^{n+1}-1}{u-1}du=-\frac{H_{n+1}}{n+1}$.

> [!METHODE]
> Identité clé : $\frac{u^{n+1}-1}{u-1}=\sum_{k=0}^nu^k$ (somme géométrique), dont l'intégrale sur $[0,1]$ vaut $H_{n+1}$.

### Q38

> [!INDICATION]
> Changement $u=t/n$ : $I_n=n\int_0^1(1-u)^n\ln(nu)du$ ; séparer $\ln n$ et $\ln u$ ; $\int_0^1(1-u)^ndu=\frac1{n+1}$ et $\int_0^1(1-u)^n\ln u\,du=J_n$ (même IPP).

#### Solution

$I_n=\frac{n}{n+1}\ln n+nJ_n$.

### Q39

> [!INDICATION]
> Exprimer $J_n$ avec $H_{n+1}=H_n+\frac1{n+1}$ et $u_n=H_n-\ln n$ ; passer à la limite dans Q38 avec Q36 et Q30.

> [!METHODE]
> $I_n=-\frac{n}{n+1}u_n-\frac{n}{(n+1)^2}\to-\gamma$, et $I_n\to\int e^{-t}\ln t$ : d'où $\gamma=-\int_0^{+\infty}e^{-t}\ln t\,dt$.

#### Solution

$\gamma=-\int_0^{+\infty}e^{-t}\ln t\,dt$.

---

## Bilan

- Exercice 1 : $\varphi$ (reste de $AP$ par $B$) est un endomorphisme ; exemples de matrices ; si $B$ est scindé à racines simples $x_i$, la base de Lagrange diagonalise $\varphi$ avec $\varphi(L_k)=A(x_k)L_k$. Piège : $B=X^3$ donne une matrice triangulaire diagonalisable ssi $A$ constant.
- Exercice 2 : $P(L_1=k)=2^{-k}$, $E(L_1)=2$ ; récurrence $P(N_{n+1}=k)=\frac12P(N_n=k)+\frac12P(N_n=k-1)$, $G_n(x)=x(\frac{1+x}2)^{n-1}$, $E(N_n)=\frac{n+1}2$, $P(N_n=k)=\binom{n-1}{k-1}/2^{n-1}$.
- Exercice 3 : $\Delta_n\sim-\frac1{2n^2}$, $(H_n-\ln n)$ converge vers $\gamma$ ; convergence dominée avec $f_n=(1-t/n)^n\ln t$, IPP sur $J_n$, et $\gamma=-\int_0^{+\infty}e^{-t}\ln t\,dt$.
- Formules à retenir : $\sum kx^k=\frac{x}{(1-x)^2}$ ; $\sum_{k\ge0}\binom{n-1}{k-1}x^k/2^{n-1}=x(\frac{1+x}2)^{n-1}$ ; $\gamma=\lim(H_n-\ln n)=-\int_0^{+\infty}e^{-t}\ln t\,dt$.
- Conseils de rédaction : justifier l'unicité de la division euclidienne (Q2), les interversions (convergence dominée), et les bords nuls dans les IPP (Q37).
