# CCINP PC — Mathématiques 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois exercices indépendants, 39 questions. **Exercice 1** : endomorphisme cyclique — définition (famille $(v,f(v),\dots,f^{n-1}(v))$ base), exemples en dimension 2 et 3, l'opérateur $\Delta(P)=P(X+1)-P(X)$ sur $\mathbb R_n[X]$, et critère : diagonalisable cyclique ssi $n$ valeurs propres distinctes (déterminant de Vandermonde). **Exercice 2** : fonction dilogarithme $L(x)=x\int_0^{+\infty}\frac{t}{e^t-x}dt=\sum\frac{x^n}{n^2}$ sur $]-\infty,1]$, identité $L(x)+L(1-x)+\ln x\ln(1-x)=\pi^2/6$. **Exercice 3** : jeu de société (pion, dés uniformes sur $\llbracket0,M-1\rrbracket$) — fonction génératrice de $T$ pour $M=2$ ($E(T)=2A$), puis cas $A\le M$ ($E(T)=(M/(M-1))^A$). Questions les plus accessibles : Q1–Q3, Q7–Q10, Q14–Q16, Q18–Q22, Q26–Q28, Q31–Q34. Durée : environ 1 h 20 par exercice.

---

# EXERCICE 1 — Endomorphisme cyclique

## Partie I — $f(x,y)=(4x-2y,x+y)$

### Q1

> [!INDICATION]
> Calculer $f(v)$ pour $v=(1,0)$ et vérifier que $(v,f(v))$ est libre (déterminant non nul).

#### Solution

$f(1,0)=(4,1)$ ; $\det\begin{pmatrix}1&4\\0&1\end{pmatrix}=1\neq0$ : $(v,f(v))$ est une base, $f$ est cyclique.

> [!METHODE]
> En dimension 2, $f$ est cyclique ssi il existe $v$ tel que $(v,f(v))$ soit libre, c'est-à-dire $f(v)\notin\operatorname{Vect}(v)$.

### Q2

> [!INDICATION]
> Matrice $A=\begin{pmatrix}4&-2\\1&1\end{pmatrix}$ ; polynôme caractéristique, puis résolution de $(A-\lambda I)X=0$.

> [!PIEGE]
> Ne pas confondre valeur propre et vecteur propre : donner une base de chaque sous-espace propre.

#### Solution

$\chi_A=(X-2)(X-3)$ ; $E_2=\operatorname{Vect}(1,1)$, $E_3=\operatorname{Vect}(2,1)$.

### Q3

> [!INDICATION]
> $(w,f(w))$ liée $\Leftrightarrow$ $f(w)$ colinéaire à $w$ $\Leftrightarrow$ $w$ vecteur propre.

#### Solution

Oui : tout vecteur propre non nul, par exemple $w=(1,1)$.

> [!METHODE]
> $(w,f(w))$ non base $\Leftrightarrow$ $f(w)$ colinéaire à $w$ $\Leftrightarrow$ $w$ vecteur propre : les « mauvais » vecteurs sont exactement les droites propres.

## Partie II — $g$ de matrice $M$

### Q4

> [!INDICATION]
> Calculer $M^2$ et reconnaître $M+2I_3$.

#### Solution

$M^2=M+2I_3$, donc $g^2=g+2\mathrm{Id}$.

### Q5

> [!INDICATION]
> Q4 donne un polynôme annulateur scindé à racines simples : conclure. Valeurs propres : racines de $X^2-X-2$.

#### Solution

$M$ diagonalisable, valeurs propres $2$ et $-1$ ($\dim E_{-1}=2$).

### Q6

> [!INDICATION]
> Utiliser le critère de Q13 (partie IV) : diagonalisable de dimension 3 avec seulement 2 valeurs propres distinctes.

#### Solution

$g$ n'est pas cyclique.

## Partie III — $\Delta(P)=P(X+1)-P(X)$

### Q7

> [!INDICATION]
> Linéarité évidente ; stabilité de $\mathbb R_n[X]$ car la différence de deux polynômes de degré $\le n$ reste de degré $\le n$.

#### Solution

$\Delta$ est un endomorphisme de $\mathbb R_n[X]$.

### Q8

> [!INDICATION]
> Formule du binôme de Newton.

#### Solution

$\Delta(X^k)=\sum\limits_{j=0}^{k-1}\binom kjX^j$.

### Q9

> [!INDICATION]
> Écrire $P=a_dX^d+\dots$ ; le terme de plus haut degré de $\Delta(P)$ vient de $a_d\Delta(X^d)=a_d(dX^{d-1}+\dots)$.

> [!METHODE]
> $\Delta$ abaisse le degré d'exactement 1 sur les polynômes non constants : c'est un endomorphisme « de dérivation discrète ».

#### Solution

$\deg\Delta(P)=\deg P-1$.

### Q10

> [!INDICATION]
> Choisir $v=X^n$ et montrer que $(X^n,\Delta(X^n),\dots,\Delta^n(X^n))$ est échelonnée en degrés.

> [!METHODE]
> $\Delta^k(X^n)=\frac{n!}{(n-k)!}X^{n-k}+\text{degré }<n-k$ : famille échelonnée de $n+1$ vecteurs dans un espace de dimension $n+1$.

#### Solution

$\Delta$ est cyclique (vecteur cyclique $X^n$).

## Partie IV — Diagonalisable $h$ sur $\mathbb C^n$

### Q11

> [!INDICATION]
> Récurrence sur $p$ : $h^p(v)=\sum\alpha_i\lambda_i^pv_i$.

#### Solution

$h^p(v)=\sum\limits_{i=1}^n\alpha_i\lambda_i^pv_i$.

### Q12

> [!INDICATION]
> Dans la base $B$, la matrice de $F$ a pour colonnes les coordonnées de $h^p(v)$ : c'est une matrice de Vandermonde « pondérée » par les $\alpha_i$.

> [!METHODE]
> $\det_B(F)=\left(\prod_i\alpha_i\right)\det(\lambda_i^p)_{i,p}=\left(\prod_i\alpha_i\right)\prod_{i<j}(\lambda_j-\lambda_i)$ (Vandermonde).

#### Solution

$\det_B(F)=\alpha_1\cdots\alpha_n\prod_{i<j}(\lambda_j-\lambda_i)$.

### Q13

> [!INDICATION]
> $h$ cyclique $\Leftrightarrow\exists v,\ \det_B(F)\neq0$. Choisir $v$ avec tous les $\alpha_i\neq0$ (par exemple $v=\sum v_i$), il reste la condition sur les $\lambda_i$.

> [!PIEGE]
> Il faut à la fois les $\alpha_i$ non nuls (réalisable) et les $\lambda_i$ deux à deux distincts (condition sur $h$).

#### Solution

$h$ cyclique $\Leftrightarrow$ $h$ admet $n$ valeurs propres distinctes.

---

# EXERCICE 2 — La fonction dilogarithme

$f(t,x)=\frac{t}{e^t-x}$, $L(x)=x\int_0^{+\infty}f(t,x)\,dt$.

## Partie I — Existence et premières propriétés

### Q14

> [!INDICATION]
> Pour $t>0$, $e^t>1\ge x$ : le dénominateur ne s'annule pas.

#### Solution

$f$ est bien définie.

### Q15

> [!INDICATION]
> Équivalent en $0$ ($\frac{t}{e^t-1}\to1$) ; en $+\infty$, $f(t,1)\sim te^{-t}$ intégrable.

#### Solution

$f(\cdot,1)$ intégrable sur $]0,+\infty[$.

### Q16

> [!INDICATION]
> Comparer les dénominateurs : $e^t-x\ge e^t-1>0$, donc $0\le f(t,x)\le f(t,1)$.

#### Solution

Par comparaison à $f(t,1)$ intégrable, $f(\cdot,x)$ est intégrable.

### Q17

> [!INDICATION]
> Convergence dominée : pour $x_n\to x$, dominer $f(t,x_n)$ par $f(t,a)$ avec $a<1$ (ou $f(t,1)$ si $x=1$).

#### Solution

$L$ est continue sur $]-\infty,1]$.

> [!METHODE]
> La domination par $f(t,a)$ avec $a<1$ (ou $f(t,1)$) est intégrable d'après Q15–Q16 : théorème de continuité sous le signe somme.

## Partie II — Série entière

### Q18

> [!INDICATION]
> $\int_0^{+\infty}te^{-at}dt=\frac1{a^2}$ (primitive ou IPP).

#### Solution

$\int_0^{+\infty}s_n(t)dt=\frac{x^n}{(n+1)^2}$.

### Q19

> [!INDICATION]
> $|xe^{-t}|<1$ : série géométrique. Vérifier que la somme redonne bien $f(t,x)=\frac{t}{e^t-x}$.

#### Solution

$\sum_{n\ge0}s_n(t)=\frac{te^{-t}}{1-xe^{-t}}=\frac{t}{e^t-x}=f(t,x)$.

### Q20

> [!INDICATION]
> $\sum x^n/n^2$ converge pour $|x|\le1$ (Riemann). Intervertir somme et intégrale par Fubini ($\sum\int|s_n|<+\infty$).

#### Solution

$L(x)=\sum\limits_{n\ge1}\frac{x^n}{n^2}$.

> [!PIEGE]
> L'interversion somme/intégrale se justifie ici par $\sum\int|s_n|<+\infty$ (Fubini pour séries absolument convergentes), pas par la seule convergence simple.

### Q21

> [!INDICATION]
> Dans la série, les termes impairs se détruisent : il reste $2\sum x^{2k}/(2k)^2$.

#### Solution

$L(x)+L(-x)=\frac12L(x^2)$.

### Q22

> [!INDICATION]
> $L(1)=\pi^2/6$ (admis) ; évaluer Q21 en $x=1$.

#### Solution

$L(1)=\frac{\pi^2}{6}$, $L(-1)=-\frac{\pi^2}{12}$.

## Partie III — Identité du dilogarithme

### Q23

> [!INDICATION]
> $L$ est une série entière de rayon 1 : dérivable terme à terme sur $]-1,1[$. $L'(x)=\sum x^{n-1}/n=-\ln(1-x)/x$ ; valeur en 0 par continuité.

> [!PIEGE]
> La formule $-\ln(1-x)/x$ n'est valable que pour $x\neq0$ ; en $0$, $L'(0)=1$.

#### Solution

$L'(x)=-\frac{\ln(1-x)}x$ si $x\neq0$, $L'(0)=1$.

### Q24

> [!INDICATION]
> Dériver $h$ : les quatre termes se compensent deux à deux.

#### Solution

$h'(x)=0$ : $h$ est constante sur $]0,1[$.

### Q25

> [!INDICATION]
> Passer à la limite $x\to0^+$ dans $h(x)=\text{cste}$ : $L(x)\to0$, $\ln x\ln(1-x)\to0$, donc la constante vaut $L(1)$. Pour l'intégrale, poser $u=2t$.

#### Solution

$h(x)=\frac{\pi^2}{6}$ ; $\int_0^{+\infty}\frac{t}{e^{2t}-1}dt=\frac14L(1)=\frac{\pi^2}{24}$.

> [!METHODE]
> Le changement $u=2t$ ramène $\int_0^{+\infty}\frac{t}{e^{2t}-1}dt$ à $\frac14\int_0^{+\infty}\frac{u}{e^u-1}du=\frac14L(1)$.

---

# EXERCICE 3 — Un jeu de société

## Partie I — Préliminaires

### Q26

> [!INDICATION]
> Lire le modèle : $X_n$ est le tirage du $n$-ième tour, $S_n$ la somme cumulée.

#### Solution

$X_n$ = avance au tour $n$ ; $S_n$ = position du pion après $n$ tours.

### Q27

> [!INDICATION]
> $T$ est le temps d'arrêt « atteindre ou dépasser $A$ ».

#### Solution

$T$ = nombre de tours pour terminer la partie.

### Q28

> [!INDICATION]
> Série géométrique ; dériver $p$ fois terme à terme (rayon 1).

#### Solution

$f^{(p)}(x)=\frac{p!}{(1-x)^{p+1}}$.

### Q29

> [!INDICATION]
> $\binom np\sim n^p/p!$ : racine $n$-ième tend vers 1.

#### Solution

Rayon $R=1$.

### Q30

> [!INDICATION]
> Dériver $p$ fois l'égalité $\sum_{n\ge p}\binom np x^{n-p}=\frac1{(1-x)^{p+1}}$ (série de $\frac{x^p}{1-x}$).

#### Solution

$\sum_{n\ge p}\binom np x^n=\frac{x^p}{(1-x)^{p+1}}$.

## Partie II — Cas $M=2$

### Q31

> [!INDICATION]
> Somme de $n$ Bernoulli($1/2$) indépendantes.

#### Solution

$S_n\sim\mathcal B(n,\frac12)$.

### Q32

> [!INDICATION]
> Le pion peut stagner (tirage 0), donc $T$ peut être arbitrairement grand.

#### Solution

$T$ prend toutes les valeurs de $\mathbb N^*$ (0 avec probabilité nulle).

### Q33

> [!INDICATION]
> Pour $k\ge A$, $(T=k)$ impose $S_{k-1}=A-1$ et $X_k=1$ (pas de 0/1). Utiliser l'indépendance et la loi binomiale.

> [!PIEGE]
> La formule n'est valable que pour $k\ge A$ (pour $k<A$, l'événement est vide).

#### Solution

$P(T=k)=\binom{k-1}{A-1}\frac1{2^k}$.

### Q34

> [!INDICATION]
> $T=0$ signifie $S_n<A$ pour tout $n$ : probabilité nulle car $S_n\ge n$ dès que...

#### Solution

$P(T=0)=0$.

### Q35

> [!INDICATION]
> $a_k^{1/k}\to1/2$ donc $R_T=2$. Pour la somme, reconnaître $\sum_{m\ge0}\binom{m+A-1}{A-1}y^m=\frac1{(1-y)^A}$.

#### Solution

$G_T(x)=\left(\frac{x}{2-x}\right)^A$ pour $|x|<2$.

### Q36

> [!INDICATION]
> $E(T)=G_T'(1)$ (fonction génératrice).

#### Solution

$E(T)=2A$.

> [!METHODE]
> Pour une variable à valeurs dans $\mathbb N$, $E(T)=G_T'(1)$ où $G_T(x)=\sum P(T=k)x^k$ est la fonction génératrice.

## Partie III — Cas $A\le M$

### Q37

> [!INDICATION]
> Formule des probabilités totales avec le système complet $(X_{n+1}=\ell)$.

#### Solution

$P(S_{n+1}\le k)=\frac1M\sum_{\ell=0}^{M-1}P(S_n\le k-\ell)$.

### Q38

> [!INDICATION]
> Récurrence : initialisation $n=1$ ($P(S_1\le k)=\frac{k+1}M$ car $k\le A-1\le M-1$) ; hérédité avec Q37, les termes d'indice négatif étant nuls, et la formule du hockey-stick $\sum_{j=0}^k\binom nj=\binom{n+k+1}{n+1}$.

> [!PIEGE]
> La formule n'est valable que pour $k\le A-1$ : dans la récurrence, tous les indices $k-\ell$ restent $\le A-1$.

#### Solution

$P(S_n\le k)=\frac1{M^n}\binom{n+k}{n}$ pour $k\in\llbracket0,A-1\rrbracket$.

### Q39

> [!INDICATION]
> $(T>n)=(S_n<A)$. Utiliser $E(T)=\sum_{n\ge0}P(T>n)$, puis Q38 avec $k=A-1$ et la série $\sum\binom{n+A-1}{n}x^n=\frac1{(1-x)^A}$ en $x=1/M$.

> [!METHODE]
> C'est la formule $E(Z)=\sum P(Z>n)$ qui évite de calculer la loi de $T$.

#### Solution

$E(T)=\left(\frac{M}{M-1}\right)^A$.

---

## Bilan

- Exercice 1 : le déterminant de la famille $(v,h(v),\dots,h^{n-1}(v))$ est un Vandermonde pondéré ; critère : diagonalisable cyclique ssi $n$ valeurs propres distinctes. $\Delta$ est cyclique avec $X^n$ comme vecteur cyclique (famille échelonnée).
- Exercice 2 : $L(x)=x\int_0^{+\infty}\frac{t}{e^t-x}dt=\sum\limits_{n\ge1}\frac{x^n}{n^2}$ sur $]-\infty,1]$ ; $L(x)+L(-x)=\frac12L(x^2)$ ; $L(1)=\pi^2/6$, $L(-1)=-\pi^2/12$ ; identité $L(x)+L(1-x)+\ln x\ln(1-x)=\pi^2/6$ et $\int_0^{+\infty}\frac{t}{e^{2t}-1}dt=\pi^2/24$.
- Exercice 3 : pour $M=2$, $G_T(x)=\left(\frac{x}{2-x}\right)^A$ et $E(T)=2A$ ; pour $A\le M$, $P(S_n\le k)=\frac1{M^n}\binom{n+k}{n}$ et $E(T)=\left(\frac{M}{M-1}\right)^A$.
- Pièges relevés : Vandermonde pondéré (Q12), validité des formules selon les plages de $k$ (Q33, Q38), interversion somme/intégrale justifiée (Q20), dérivation terme à terme sur $]-1,1[$ seulement (Q23).
- Formules à retenir : $\det(v,h(v),\dots)=\prod\alpha_i\prod_{i<j}(\lambda_j-\lambda_i)$ ; $L(x)=\sum x^n/n^2$ ; $G_T(x)=(x/(2-x))^A$ ; $E(T)=(M/(M-1))^A$.
- Conseils de rédaction : citer les théorèmes (Vandermonde, hockey-stick, Fubini, convergence dominée), et vérifier les plages de validité des formules.
