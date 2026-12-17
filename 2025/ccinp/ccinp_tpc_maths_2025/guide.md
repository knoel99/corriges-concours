# CCINP TPC — Mathématiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois exercices indépendants, de difficulté croissante. **Exercice 1** (probabilités) : loi géométrique et processus de branchement — l’outil central est la fonction génératrice implicite $u_{n+1}=p/(1-qu_n)$. **Exercice 2** (algèbre) : diagonalisation d’une matrice $3\times3$ puis racines carrées matricielles, et les couples symétrique/antisymétrique. **Exercice 3** (analyse) : séries alternées appliquées à l’intégrale de Gauss $F(x)=\int_0^{+\infty}e^{-t^2/2}\cos(xt)\,\mathrm dt$. Questions abordables : Q1, Q3, Q10–Q14. Gestion du temps : compter environ 1 h 15 pour l’exercice 1, 1 h 30 pour l’exercice 2, le reste pour l’exercice 3.

---

# EXERCICE 1

## Partie I — Résultats préliminaires

### Q1

> [!INDICATION]
> La série géométrique et ses dérivées terme à terme donnent les deux sommes.

#### Solution

Pour $|x|<1$ : $\dfrac{1}{1-x}=\sum_{k\ge0}x^k$, d’où en dérivant deux fois :
$$\sum_{k=1}^{+\infty}k\,x^{k-1}=\frac{1}{(1-x)^2},\qquad \sum_{k=2}^{+\infty}k(k-1)\,x^{k-2}=\frac{2}{(1-x)^3}.$$

> [!METHODE]
> Dès qu’une loi géométrique intervient, les sommes $\sum k q^k$ et $\sum k(k-1)q^k$ se lisent sur les dérivées de la série géométrique.

### Q2

> [!INDICATION]
> Calculer $E(X)$ puis $E(X(X-1))$ avec Q1 ; en déduire $V(X)$.

#### Solution

$$E(X)=p\sum_{k\ge0}k q^k=\frac qp,\qquad E(X(X-1))=p\sum_{k\ge0}k(k-1)q^k=\frac{2q^2}{p^2},$$
donc $E(X^2)=\dfrac{2q^2}{p^2}+\dfrac qp=\dfrac{q(1+q)}{p^2}$ et $V(X)=\dfrac{q}{p^2}$.

### Q3

> [!INDICATION]
> Reconnaître la loi géométrique sur $\mathbb N^*$ ; utiliser la linéarité de l’espérance.

#### Solution

a) $P(Y=k)=q^{k-1}p$ pour $k\ge1$ : $Y\sim\mathcal G(p)$, $E(Y)=1/p$, $V(Y)=q/p^2$.

b) $X=Y-1$ donne $E(X)=\dfrac{1}{p}-1=\dfrac qp$ et $V(X)=V(Y)=\dfrac{q}{p^2}$.

## Partie II — Probabilité d’extinction

### Q4

> [!INDICATION]
> Lire les valeurs initiales sur les définitions ; pour la monotonie, passer par l’inclusion des événements.

#### Solution

a) $u_0=0$, $u_1=P(X=0)=p$.

b) $0\le u_n\le1$ : suite bornée.

c) $[Z_n=0]\subset[Z_{n+1}=0]$, donc $(u_n)$ croissante ; croissante bornée, elle converge vers $\ell$.

### Q5

> [!INDICATION]
> (ii) : indépendance des descendances des $k$ plantes. b) : formule des probabilités totales avec $([Z_1=k])_k$, puis somme géométrique.

#### Solution

a) (i) $P[Z_1=1]([Z_2=0])=P(X=0)=p=u_1$. (ii) $P[Z_1=k]([Z_2=0])=p^k=(u_1)^k$.

b) $u_{n+1}=\sum_{k\ge0}(u_n)^k q^k p=\dfrac{p}{1-q\,u_n}$ (série géométrique licite car $q\,u_n<1$).

> [!PIEGE]
> Ne pas oublier que $u_n\le1$ garantit $q\,u_n<1$ : c’est ce qui rend la somme géométrique convergente.

### Q6

> [!INDICATION]
> Passer à la limite dans la relation de récurrence ; discuter selon la position de $p/q$ par rapport à 1.

#### Solution

a) $\ell=\dfrac{p}{1-q\ell}$ donne $(\ell-1)(q\ell-p)=0$ : $\ell\in\{1;\,p/q\}$.

b) Si $p\ge1/2$, $p/q\ge1$ donc $\ell=1$ : $P(\mathcal E)=1$, extinction presque sûre.

c) Si $p<1/2$ : récurrence $u_n< p/q$ (l’initialisation $u_0=0$ et l’hérédité $u_{n+1}<p/(1-p)=p/q$), donc $\ell\le p/q<1$ : $P(\mathcal E)<1$.

d) La survie à long terme ($p<1/2$) correspond à un nombre moyen de descendants $E(X)=q/p>1$ par plante.

> [!METHODE]
> Processus de branchement : la probabilité d’extinction est la plus petite racine dans $[0;1]$ de $\ell=G(\ell)$, où $G$ est la fonction génératrice de la loi de descendance.

---

# EXERCICE 2

## Partie I — Étude de $B$

### Q7

> [!INDICATION]
> Résoudre $BX=0$ ; calculer le polynôme caractéristique (les valeurs propres se lisent sur les facteurs).

#### Solution

a) $x=y=z$, donc $\ker B=\mathrm{Vect}((1,1,1)^T)$.

b) $\chi_B(\lambda)=\lambda(\lambda-2)(\lambda-3)$ : trois valeurs propres simples, $B$ diagonalisable.

c) $P=\begin{pmatrix}1&1&1\\1&0&1\\1&-1&0\end{pmatrix}$, $D=\mathrm{diag}(0,2,3)$, $B=PDP^{-1}$.

### Q8

> [!INDICATION]
> Une matrice et sa transposée ont même polynôme caractéristique ; expliciter la similitude avec $P$.

#### Solution

a) $C=B^T=(P^{-1})^TDP^T$, semblable à $D$ donc à $B$.

b) $C=R^{-1}BR$ avec $R=PP^T$.

### Q9

> [!INDICATION]
> Se ramener à $N^2=D$ par changement de base ; montrer que $N$ commute avec $D$, donc est diagonale.

#### Solution

a) $X^2=B\iff N^2=D$.

b) $N^2=D\Rightarrow ND=N^3=DN$ ; $D$ à valeurs propres distinctes force $N$ diagonale, $N=\mathrm{diag}(a,b,c)$ avec $a=0$, $b=\pm\sqrt2$, $c=\pm\sqrt3$.

c) Quatre solutions : $X=P\,\mathrm{diag}(0,\varepsilon_1\sqrt2,\varepsilon_2\sqrt3)\,P^{-1}$, $\varepsilon_i\in\{\pm1\}$.

> [!PIEGE]
> $D$ a une valeur propre nulle : on ne peut pas « diviser » par $D$, mais la commutation avec une matrice diagonale à coefficients distincts suffit à diagonaliser $N$.

## Partie II — Endomorphismes de $E$

### Q10

> [!INDICATION]
> Stabilité par combinaison linéaire de la transposition.

#### Solution

$S_n$ et $A_n$ sont des sous-espaces vectoriels de $E$.

### Q11

> [!INDICATION]
> Écrire $X=U+V$ et $X^T=U-V$ ; résoudre le système.

#### Solution

a) $U=\dfrac{X+X^T}{2}$, $V=\dfrac{X-X^T}{2}$. b) $S_n\cap A_n=\{0\}$ et $E=S_n+A_n$ : somme directe. c) $\dim S_n+\dim A_n=n^2$.

### Q12

> [!INDICATION]
> $\varphi\circ\varphi=\mathrm{id}$ donne le polynôme annulateur.

#### Solution

a) $\varphi^2=\mathrm{id}$, valeurs propres dans $\{-1;1\}$. b) $\varphi$ bijectif. c) $E_1=S_n$, $E_{-1}=A_n$. d) diagonalisable car $E=E_1\oplus E_{-1}$.

### Q13

> [!INDICATION]
> Utiliser la décomposition $E=S_n\oplus A_n$ : $f_a$ agit par $1+a$ sur $S_n$ et $1-a$ sur $A_n$.

#### Solution

a) $f_a$ endomorphisme. b) Matrice $\mathrm{diag}((1+a)I_{\dim S_n},(1-a)I_{\dim A_n})$ dans une base adaptée. c) Bijectif ssi $a\neq\pm1$. d) Diagonalisable pour tout $a$.

### Q14

> [!INDICATION]
> $\ker f=A_3$ ; une solution particulière s’obtient en prenant la partie symétrique de $S$.

#### Solution

a) $\dim\ker f=3$, $\mathrm{rg}(f)=6$. b) $f(S/2)=S$. c) $X=\dfrac S2+V$ avec $V\in A_3(\mathbb R)$ quelconque.

---

# EXERCICE 3

## Partie I — Résultats préliminaires

### Q15

> [!INDICATION]
> Cours : DL usuel de cos et énoncé du critère des séries alternées.

#### Solution

a) $\cos x=\sum_{n\ge0}\dfrac{(-1)^n}{(2n)!}x^{2n}$, rayon $+\infty$.

b) Si $(a_n)$ décroît vers 0, $\sum(-1)^n a_n$ converge et $|R_N|\le a_{N+1}$.

### Q16

> [!INDICATION]
> Montrer que $(S_{2n})$ croît, $(S_{2n+1})$ décroît et qu’elles sont encadrées l’une par l’autre ; pour b), distinguer $N$ pair et impair.

#### Solution

a) $S_{2n+2}-S_{2n}=a_{2n+2}-a_{2n+1}\le0$ et $S_{2n+1}\le S_{2n}$ : suites adjacentes, d’où l’encadrement $S_{2n+1}\le\sum(-1)^k a_k\le S_{2n}$.

b) Dans les deux cas de parité, $|R_N|\le a_{N+1}$.

## Partie II — Intégrales et intégrale généralisée

### Q17

> [!INDICATION]
> Croissances comparées pour a) ; pour b), comparer à $1/t^2$ en $+\infty$.

#### Solution

a) $\lim_{t\to+\infty}t^{2n+2}e^{-t^2/2}=0$. b) $t^{2n}e^{-t^2/2}=o(1/t^2)$ donc $I_n$ converge.

### Q18

> [!INDICATION]
> Intégration par parties avec $u=t^{2n-1}$, $\mathrm dv=t e^{-t^2/2}\mathrm dt$.

#### Solution

a) $I_n=(2n-1)I_{n-1}$. b) $I_n=\dfrac{(2n)!}{2^n n!}\sqrt{\dfrac\pi2}$.

### Q19

> [!INDICATION]
> Majorer $|\cos|$ par 1 et comparer à l’intégrale de Gauss.

#### Solution

$|e^{-t^2/2}\cos(xt)|\le e^{-t^2/2}$ intégrable : $F(x)$ converge pour tout $x$.

### Q20

> [!INDICATION]
> Étudier le quotient $u_{n+1}/u_n$.

#### Solution

$u_{n+1}/u_n=\dfrac{x^2}{(2n+1)(2n+2)}\to0$, donc $u_{n+1}\le u_n$ à partir d’un rang $N_0$.

### Q21

> [!INDICATION]
> Appliquer le reste des séries alternées (Q16b) à $\sum_{n\ge N_0}(-1)^n u_n$.

#### Solution

$\left|\sum_{n=N+1}^{+\infty}(-1)^n u_n\right|\le u_{N+1}=\dfrac{x^{2N+2}}{(2N+2)!}$.

### Q22

> [!INDICATION]
> Écrire la différence comme une seule intégrale ; majorer le reste du DL de cos par Q16b.

#### Solution

$\left|F(x)-\sum_{n=0}^{N}(-1)^n u_n I_n\right|\le\dfrac{x^{2N+2}}{(2N+2)!}I_{N+1}$.

### Q23

> [!INDICATION]
> Faire tendre $N\to+\infty$ dans Q22.

#### Solution

$F(x)=\sum_{n=0}^{+\infty}(-1)^n\dfrac{x^{2n}}{(2n)!}I_n$.

### Q24

> [!INDICATION]
> Remplacer $I_n$ par sa valeur (Q18b) et reconnaître l’exponentielle.

#### Solution

$F(x)=\sqrt{\dfrac\pi2}\sum_{n\ge0}\dfrac{(-1)^n}{n!}\left(\dfrac{x^2}{2}\right)^n=\boxed{\sqrt{\dfrac\pi2}\,e^{-x^2/2}}.$

---

## Bilan

- **Loi géométrique** : $E(X)=q/p$, $V(X)=q/p^2$ pour la loi sur $\mathbb N$ ; $1/p$ et $q/p^2$ sur $\mathbb N^*$. Les sommes $\sum kq^k$, $\sum k(k-1)q^k$ se lisent sur les dérivées de la série géométrique.
- **Processus de branchement** : $u_{n+1}=G(u_n)$ avec $G$ fonction génératrice de la loi de descendance ; la probabilité d’extinction est la plus petite racine de $\ell=G(\ell)$ dans $[0;1]$.
- **Matrices** : $E=S_n\oplus A_n$ avec $U=(X+X^T)/2$, $V=(X-X^T)/2$ ; $\varphi(X)=X^T$ est diagonalisable de valeurs propres $\pm1$ ; les racines carrées de $B$ se lisent sur celles de $D$ après diagonalisation.
- **Séries alternées** : encadrement par les sommes partielles d’indices pair/impair, reste majoré par le premier terme négligé — outil clé pour justifier le passage à la limite sous l’intégrale (Q22–Q24).
