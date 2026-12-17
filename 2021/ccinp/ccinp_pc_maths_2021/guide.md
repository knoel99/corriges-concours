# CCINP PC — Mathématiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois exercices indépendants, 38 questions. **Exercice 1** : urnes de Pólya — chaque tirage a probabilité constante $\frac{b}{b+r}$ d'être blanc ($X_n\sim\mathcal B(\frac{b}{b+r})$), et pour $b=r=1$, $S_n$ (nombre de blanches) est uniforme sur $\llbracket1,n+1\rrbracket$. **Exercice 2** : équation fonctionnelle $f(x+1)+f(x)=\frac1{x^2}$ avec $f\to0$ en $+\infty$ — unique solution $\phi(x)=\sum\limits_{k\ge0}\frac{(-1)^k}{(x+k)^2}=-\int_0^1\frac{t^{x-1}\ln t}{1+t}dt$, décroissante, $\phi(x)\sim\frac1{x^2}$ en $0^+$, $\sim\frac1{2x^2}$ en $+\infty$. **Exercice 3** : méthode de Héron $f_{k+1}=\frac12(f_k+\frac{x}{f_k})$ — convergence vers $\sqrt x$ avec erreur $\le\frac{1+x}{2^k}$, puis version matricielle $U_{k+1}=\frac12(U_k+SU_k^{-1})\to R=\sqrt S$ pour $S$ symétrique définie positive. Questions les plus accessibles : Q1–Q5, Q7–Q8, Q12–Q15, Q25–Q27, Q30, Q33. Durée : environ 1 h 20 par exercice.

---

# EXERCICE 1 — Les urnes de Pólya

## Partie I — Préliminaires

### Q1

> [!INDICATION]
> Au premier tirage, l'urne contient $b$ blanches sur $b+r$.

#### Solution

$X_1\sim\mathcal B(\frac{b}{b+r})$.

### Q2

> [!INDICATION]
> Après un blanc, $b+1$ blanches sur $b+r+1$. Loi de $X_2$ par probabilités totales.

> [!METHODE]
> Le calcul redonne $\frac{b}{b+r}$ : c'est le phénomène clé de l'urne de Pólya (probabilité constante).

#### Solution

$P(X_2=1\,|\,X_1=1)=\frac{b+1}{b+r+1}$ ; $P(X_2=1)=\frac{b}{b+r}$.

> [!METHODE]
> Détail : $\frac{b}{b+r}\cdot\frac{b+1}{b+r+1}+\frac{r}{b+r}\cdot\frac{b}{b+r+1}=\frac{b(b+1+r)}{(b+r)(b+r+1)}=\frac{b}{b+r}$.

### Q3

> [!INDICATION]
> $S_n=b+$ nombre de tirages blancs parmi les $n$ premiers.

#### Solution

$S_n$ = nombre de boules blanches après $n$ tirages ; valeurs dans $\llbracket b,n+b\rrbracket$.

## Partie II — La loi de $X_n$

### Q4

> [!INDICATION]
> Si $S_n=k$, il y a $k$ blanches sur $b+r+n$ boules.

#### Solution

$P(X_{n+1}=1\,|\,S_n=k)=\frac{k}{b+r+n}$.

### Q5

> [!INDICATION]
> Probabilités totales : $\sum_k P(S_n=k)\frac{k}{b+r+n}$ fait apparaître $E(S_n)$.

#### Solution

$P(X_{n+1}=1)=\frac{E(S_n)}{b+r+n}$.

### Q6

> [!INDICATION]
> Récurrence : $E(S_n)=b+\sum_{k\le n}E(X_k)$, et Q5 pour passer au rang suivant.

> [!PIEGE]
> Ne pas oublier le $b$ initial dans $E(S_n)$.

#### Solution

$X_n\sim\mathcal B(\frac{b}{b+r})$ pour tout $n$.

## Partie III — $b=r=1$ : loi de $S_n$

### Q7

> [!INDICATION]
> $S_n=1$ ssi aucune boule blanche tirée.

#### Solution

$(S_n=1)=\bigcap_{k=1}^n(X_k=0)$.

### Q8

> [!INDICATION]
> Conditionner successivement : sachant $X_1=\dots=X_{k-1}=0$, il y a $k$ rouges sur $k+1$ boules.

#### Solution

$P(S_n=1)=\prod_{k=1}^n\frac{k}{k+1}=\frac1{n+1}$.

### Q9

> [!INDICATION]
> Sachant $S_n=\ell$, proba de blanc $=\frac{\ell}{n+2}$. Trois cas selon $\ell$.

#### Solution

$\frac{\ell}{n+2}$ si $\ell=k-1$ ; $\frac{n+2-k}{n+2}$ si $\ell=k$ ; $0$ sinon.

### Q10

> [!INDICATION]
> Probabilités totales sur les valeurs de $S_n$, avec Q9.

#### Solution

$P(S_{n+1}=k)=\frac{k-1}{n+2}P(S_n=k-1)+\frac{n+2-k}{n+2}P(S_n=k)$.

### Q11

> [!INDICATION]
> Récurrence : si $S_n$ uniforme sur $\llbracket1,n+1\rrbracket$, Q10 donne $\frac1{n+1}\cdot\frac{n+1}{n+2}=\frac1{n+2}$ pour chaque $k$ ; traiter les bords $k=1$ et $k=n+2$ à part (Q8 et admis).

> [!METHODE]
> C'est la loi uniforme qui se « propage » : propriété caractéristique de l'urne de Pólya équilibrée $b=r=1$.

#### Solution

$S_n$ uniforme sur $\llbracket1,n+1\rrbracket$.

---

# EXERCICE 2 — Équation fonctionnelle

## Partie I — Existence et unicité

### Q12

> [!INDICATION]
> Série alternée à termes décroissants en module vers 0 (critère spécial).

#### Solution

Convergence simple sur $]0,+\infty[$.

### Q13

> [!INDICATION]
> Réindexer la série de $\phi(x+1)$ ($j=k+1$) pour faire apparaître l'opposée de la série de $\phi(x)$, sauf le premier terme.

#### Solution

$\phi(x+1)+\phi(x)=\frac1{x^2}$.

> [!METHODE]
> $\sum_{k\ge0}\frac{(-1)^k}{(x+1+k)^2}=\sum_{j\ge1}\frac{(-1)^{j-1}}{(x+j)^2}$ : les deux séries s'annulent terme à terme sauf le premier terme $\frac1{x^2}$.

### Q14

> [!INDICATION]
> Critère spécial : le reste d'une série alternée est majoré par le premier terme omis.

#### Solution

$\left|\sum\limits_{k=n+1}^{+\infty}\phi_k(x)\right|\le\frac1{(x+n+1)^2}$.

### Q15

> [!INDICATION]
> Q13 pour l'équation fonctionnelle ; Q14 (ou la majoration $|\phi(x)|\le\frac1{x^2}$) pour la limite en $+\infty$.

#### Solution

$\phi$ est solution de (P).

### Q16

> [!INDICATION]
> Itérer (P) : $f(x)=\frac1{x^2}-f(x+1)$, récurrence sur $n$.

#### Solution

$f(x)=(-1)^{n+1}f(x+n+1)+\sum\limits_{k=0}^n\frac{(-1)^k}{(x+k)^2}$.

### Q17

> [!INDICATION]
> Passer à la limite $n\to+\infty$ dans Q16 : le terme $(-1)^{n+1}f(x+n+1)$ tend vers 0.

#### Solution

$f=\phi$ : unicité.

## Partie II — Étude de $\phi$

### Q18

> [!INDICATION]
> Weierstrass sur $[\varepsilon,+\infty[$ avec $\frac1{(\varepsilon+k)^2}$.

#### Solution

Convergence normale, donc uniforme, sur $[\varepsilon,+\infty[$.

### Q19

> [!INDICATION]
> Continuité par convergence uniforme sur les segments ; puis (P) donne $\phi(x)=\frac1{x^2}-\phi(x+1)$ avec $\phi(x+1)\to\phi(1)$ en $0^+$.

#### Solution

$\phi$ continue ; $\phi(x)\sim\frac1{x^2}$ en $0^+$.

### Q20

> [!INDICATION]
> Dérivation terme à terme : convergence normale des dérivées $\frac{2}{(\varepsilon+k)^3}$ sur $[\varepsilon,+\infty[$.

#### Solution

$\phi'(x)=\sum\limits_{k\ge0}\frac{2(-1)^{k+1}}{(x+k)^3}$.

### Q21

> [!INDICATION]
> Série alternée : le critère spécial donne le signe de la somme = signe du premier terme $-\frac2{x^3}<0$.

#### Solution

$\phi'<0$ : $\phi$ décroissante.

### Q22

> [!INDICATION]
> Encadrer $2\phi(x)$ avec (P) en $x$ et en $x-1$, et la décroissance : $2\phi(x)=\frac1{x^2}+\phi(x)-\phi(x+1)\ge\frac1{x^2}$ et $2\phi(x)=\frac1{(x-1)^2}+\phi(x)-\phi(x-1)\le\frac1{(x-1)^2}$.

> [!METHODE]
> Le « sandwich » $\frac1{x^2}\le2\phi(x)\le\frac1{(x-1)^2}$ donne l'équivalent $\frac1{2x^2}$ en $+\infty$.

#### Solution

$\frac1{x^2}\le2\phi(x)\le\frac1{(x-1)^2}$ pour $x>1$ ; $\phi(x)\sim\frac1{2x^2}$ en $+\infty$.

## Partie III — Expression intégrale

### Q23

> [!INDICATION]
> Intégrabilité en 0 ($t^{a-1}\ln t=o(t^{a-3/2})$) ; IPP avec $d(\frac{t^a}{a})=t^{a-1}dt$.

#### Solution

$\int_0^1t^{x+k-1}\ln t\,dt=-\frac1{(x+k)^2}$.

### Q24

> [!INDICATION]
> Remplacer $\frac{(-1)^k}{(x+k)^2}$ par l'intégrale de Q23, sommer la série géométrique $\sum(-t)^k=\frac1{1+t}$ (Fubini justifié).

#### Solution

$\phi(x)=-\int_0^1\frac{t^{x-1}\ln t}{1+t}\,dt$.

---

# EXERCICE 3 — Méthode de Héron

## Partie I — Convergence scalaire

### Q25

> [!INDICATION]
> $f_k^2-x=\left(\frac{f_{k-1}^2-x}{2f_{k-1}}\right)^2\ge0$.

#### Solution

$f_k(x)\ge\sqrt x$ pour $k\ge1$.

### Q26

> [!INDICATION]
> $f_{k+1}-f_k=\frac{x-f_k^2}{2f_k}\le0$ par Q25.

#### Solution

$(f_k(x))_{k\ge1}$ décroissante.

### Q27

> [!INDICATION]
> Limite $\ell$ d'une suite décroissante minorée ; passer à la limite dans la récurrence.

#### Solution

$f_k(x)\to\sqrt x$.

> [!METHODE]
> La limite $\ell$ vérifie $\ell=\frac12(\ell+\frac{x}{\ell})$, soit $\ell^2=x$ ; comme $\ell\ge\sqrt x>0$ (sauf $x=0$), $\ell=\sqrt x$.

### Q28

> [!INDICATION]
> $f_{k+1}-\sqrt x=\frac{(f_k-\sqrt x)^2}{2f_k}$ (mettre au même dénominateur).

#### Solution

$f_{k+1}(x)-\sqrt x=\frac{f_k(x)-\sqrt x}{2}\left(1-\frac{\sqrt x}{f_k(x)}\right)$.

### Q29

> [!INDICATION]
> De Q28, $0\le f_{k+1}-\sqrt x\le\frac{f_k-\sqrt x}{2}$ ; récurrence, puis $f_1(x)-\sqrt x=\frac{(1-\sqrt x)^2}{2}\le\frac{1+x}{2}$.

> [!PIEGE]
> $(1-\sqrt x)^2\le1+x$ (car $(1-\sqrt x)^2=1+x-2\sqrt x\le1+x$).

#### Solution

$|f_k(x)-\sqrt x|\le\frac{1+x}{2^k}$.

## Partie II — Racines carrées matricielles

### Q30

> [!INDICATION]
> $\det(B^2)=(\det B)^2$.

#### Solution

$\det A\ge0$.

### Q31

> [!INDICATION]
> Contre-exemple $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ : écrire $B^2=A$ avec $B=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ et aboutir à une contradiction ($a+d\neq0$ et $a=d=0$).

> [!METHODE]
> $B^2=A$ donne $a^2+bc=0$, $d^2+bc=0$, $b(a+d)=1$, $c(a+d)=0$.

#### Solution

$\det A=0\ge0$ mais $A$ n'a pas de racine carrée : la réciproque est fausse en dimension 2.

### Q32

> [!INDICATION]
> Théorème spectral : symétrique réelle = diagonalisable en base orthonormée.

#### Solution

$S$ diagonalisable dans $M_n(\mathbb R)$.

### Q33

> [!INDICATION]
> $P$ orthogonale : $P^{-1}=P^T$ ; vérifier $R^T=R$ et $R^2=S$.

#### Solution

$R$ symétrique et $R^2=S$.

## Partie III — Approximation matricielle

### Q34

> [!INDICATION]
> $P^{-1}MP=\operatorname{diag}(\mu_i)$, $\mu_i>0$ ; alors $P^{-1}(\frac{M+SM^{-1}}2)P=\operatorname{diag}(\frac{\mu_i+\lambda_i/\mu_i}{2})\in D_n^+$.

> [!PIEGE]
> $\frac{\mu_i+\lambda_i/\mu_i}{2}>0$ car $\mu_i>0$ et $\lambda_i>0$ (hypothèse sur $S$).

#### Solution

$I_n\in C_P$ ; $M\in C_P\Rightarrow M$ inversible et $\frac{M+SM^{-1}}2\in C_P$.

### Q35

> [!INDICATION]
> $V_k=\frac12(V_{k-1}+DV_{k-1}^{-1})$ ; récurrence avec $V_0=I_n$ et la récurrence scalaire des $f_k$.

#### Solution

$V_k=\operatorname{diag}(f_k(\lambda_1),\dots,f_k(\lambda_n))$.

### Q36

> [!INDICATION]
> $R-U_k=P(\Delta-V_k)P^{-1}$ ; $N$ est invariante par conjugaison orthogonale (calculer $N(PBP^{-1})^2$).

#### Solution

$N(R-U_k)=N(\Delta-V_k)$.

### Q37

> [!INDICATION]
> $N(\Delta-V_k)^2=\sum_i(f_k(\lambda_i)-\sqrt{\lambda_i})^2\le\frac1{4^k}\sum_i(1+\lambda_i)^2\le\frac{(\operatorname{Tr}S+n)^2}{4^k}$ (Q29 et $\sum x_i^2\le(\sum x_i)^2$).

#### Solution

$N(R-U_k)\le\frac{\operatorname{Tr}S+n}{2^k}$.

### Q38

> [!INDICATION]
> Q37 : $N(R-U_k)\to0$.

#### Solution

$U_k\to R$ : la méthode de Héron matricielle converge vers la racine carrée symétrique de $S$.

> [!METHODE]
> L'astuce est de conjuguer par $P$ : $V_k=P^{-1}U_kP$ devient diagonale, et on applique le scalaire à chaque valeur propre $\lambda_i$.

---

## Bilan

- Exercice 1 : urne de Pólya — $X_n\sim\mathcal B(\frac{b}{b+r})$ pour tout $n$ (Q6), et pour $b=r=1$, $S_n$ uniforme sur $\llbracket1,n+1\rrbracket$ (Q11). Technique clé : $P(X_{n+1}=1)=\frac{E(S_n)}{b+r+n}$ (Q5).
- Exercice 2 : unique solution $\phi(x)=\sum\frac{(-1)^k}{(x+k)^2}=-\int_0^1\frac{t^{x-1}\ln t}{1+t}dt$ ; décroissante ; $\phi\sim\frac1{x^2}$ en $0^+$, $\sim\frac1{2x^2}$ en $+\infty$. Unicité par itération de (P) et limite en $+\infty$.
- Exercice 3 : Héron scalaire $f_k\to\sqrt x$ avec $|f_k-\sqrt x|\le\frac{1+x}{2^k}$ ; matriciel : $U_k=P V_k P^{-1}$ avec $V_k=\operatorname{diag}(f_k(\lambda_i))$, donc $U_k\to R$ et $N(R-U_k)\le\frac{\operatorname{Tr}S+n}{2^k}$.
- Pièges : ne pas oublier le $b$ initial (Q6), les bords dans la récurrence uniforme (Q11), le signe dans le critère spécial (Q21), la fausse réciproque en dimension 2 (Q31), l'invariance de $N$ par conjugaison orthogonale (Q36).
- Formules à retenir : $\int_0^1t^{a-1}\ln t\,dt=-\frac1{a^2}$ ; $\phi(x)=\sum\frac{(-1)^k}{(x+k)^2}$ ; $|f_k(x)-\sqrt x|\le\frac{1+x}{2^k}$ ; $N(R-U_k)\le\frac{\operatorname{Tr}S+n}{2^k}$.
