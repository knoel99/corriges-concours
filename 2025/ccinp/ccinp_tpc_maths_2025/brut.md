# CCINP TPC — Mathématiques 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Trois exercices indépendants : probabilités (loi géométrique et processus de branchement), algèbre linéaire (matrices symétriques et racines carrées), analyse (séries alternées et intégrale de Gauss).

---

# EXERCICE 1

Toutes les variables aléatoires sont définies sur un même espace probabilisé $(\Omega,\mathcal A,P)$. On pose $q=1-p$ avec $p\in\,]0;1[$.

## Partie I — Résultats préliminaires

### Q1

Pour tout $x\in\mathbb R$ avec $|x|<1$ :
$$\frac{1}{1-x}=\sum_{k=0}^{+\infty}x^k.$$

En dérivant terme à terme (valable sur $]-1;1[$) :
$$\sum_{k=1}^{+\infty}k\,x^{k-1}=\frac{1}{(1-x)^2},\qquad \sum_{k=2}^{+\infty}k(k-1)\,x^{k-2}=\frac{2}{(1-x)^3}.$$

### Q2

$X$ suit la loi $P(X=k)=q^k p$ pour $k\in\mathbb N$.

$$E(X)=\sum_{k=0}^{+\infty}k\,q^k p=p\,q\sum_{k=1}^{+\infty}k\,q^{k-1}=p\,q\,\frac{1}{(1-q)^2}=\boxed{\frac{q}{p}}.$$

De même,
$$E\bigl(X(X-1)\bigr)=\sum_{k=0}^{+\infty}k(k-1)\,q^k p=p\,q^2\sum_{k=2}^{+\infty}k(k-1)\,q^{k-2}=p\,q^2\,\frac{2}{(1-q)^3}=\frac{2q^2}{p^2}.$$

Ainsi $E(X^2)=E(X(X-1))+E(X)=\dfrac{2q^2}{p^2}+\dfrac{q}{p}=\dfrac{q(2q+p)}{p^2}=\dfrac{q(1+q)}{p^2}$, puis
$$V(X)=E(X^2)-E(X)^2=\frac{q(1+q)}{p^2}-\frac{q^2}{p^2}=\boxed{\frac{q}{p^2}}.$$

Les sommes sont absolument convergentes (séries géométriques dérivées), donc $X$ admet bien une espérance et une variance.

### Q3

a) Pour $k\ge 1$, $P(Y=k)=P(X=k-1)=q^{k-1}p$ : **$Y$ suit la loi géométrique de paramètre $p$** sur $\mathbb N^*$. Donc
$$E(Y)=\frac{1}{p},\qquad V(Y)=\frac{q}{p^2}.$$

b) Comme $X=Y-1$ : $E(X)=E(Y)-1=\dfrac{1}{p}-1=\boxed{\dfrac{q}{p}}$ et $V(X)=V(Y)=\boxed{\dfrac{q}{p^2}}$.

## Partie II — Probabilité d’extinction

### Q4

a) $Z_0=1$ donc $u_0=P(Z_0=0)=\boxed{0}$. $Z_1$ suit la loi de $X$, donc $u_1=P(X=0)=\boxed{p}$.

b) Pour tout $n$, $u_n$ est une probabilité, donc $0\le u_n\le 1$ : la suite $(u_n)$ est **bornée**.

c) Si $Z_n=0$, il n'y a plus de plantes à la génération $n$, donc plus aucune à la génération $n+1$ : $[Z_n=0]\subset[Z_{n+1}=0]$. Ainsi $u_n\le u_{n+1}$ : la suite $(u_n)$ est **croissante**. Croissante et bornée, elle **converge** vers $\ell$.

### Q5

a) (i) Sachant $Z_1=1$, il y a une seule plante à la génération 1 ; $Z_2=0$ signifie qu'elle ne produit aucune graine, ce qui arrive avec probabilité $P(X=0)=p=u_1$.

(ii) Sachant $Z_1=k$, les $k$ plantes de la génération 1 produisent chacune un nombre de graines indépendant et de même loi que $X$. $Z_2=0$ exige que chacune produise 0 graine :
$$P\bigl[Z_1=k\bigr]([Z_2=0])=\prod_{i=1}^{k}P(X_i=0)=p^k=\boxed{(u_1)^k}.$$

b) Par la formule des probabilités totales avec le système complet $([Z_1=k])_{k\in\mathbb N}$ :
$$u_{n+1}=\sum_{k=0}^{+\infty}(u_n)^k\,P(Z_1=k)=\sum_{k=0}^{+\infty}(u_n)^k\,q^k p=p\sum_{k=0}^{+\infty}(q\,u_n)^k.$$

Comme $0\le q\,u_n\le q<1$, la série géométrique converge :
$$\boxed{u_{n+1}=\frac{p}{1-q\,u_n}}.$$

### Q6

a) À la limite, $\ell=\dfrac{p}{1-q\,\ell}$, donc $\ell(1-q\,\ell)=p$, soit $q\,\ell^2-\ell+p=0$. Comme $p=1-q$ :
$$q\,\ell^2-\ell+1-q=(\ell-1)(q\,\ell-p)=0,$$
soit $\boxed{(\ell-1)(q\,\ell-p)=0}$. Les valeurs possibles sont $\ell=1$ et $\ell=\dfrac{p}{q}$.

b) Si $p\ge\dfrac12$, alors $q\le p$ donc $\dfrac{p}{q}\ge 1$. Or $u_n\le 1$ pour tout $n$, donc $\ell\le 1$ : la racine $\ell=\dfrac pq$ est exclue, il reste $\ell=1$. Ainsi $P(\mathcal E)=\boxed{1}$ : **l’espèce s’éteint presque sûrement**, aucune chance de survie à long terme.

c) Si $p<\dfrac12$, montrons par récurrence que $u_n\in\left[0;\dfrac pq\right[$. Initialisation : $u_0=0<\dfrac pq$. Hérédité : si $u_n<\dfrac pq$, alors $q\,u_n<p<1$ et
$$u_{n+1}=\frac{p}{1-q\,u_n}<\frac{p}{1-q\cdot\frac pq}=\frac{p}{1-p}=\frac pq.$$

Donc $\ell=\lim u_n\le\dfrac pq<1$, d’où $P(\mathcal E)=\ell<\boxed{1}$ : l’extinction n’est plus certaine.

d) L’espèce a une chance de survie à long terme quand $p<\dfrac12$, c’est-à-dire quand le nombre moyen de descendants par plante $E(X)=\dfrac qp$ vérifie $\boxed{E(X)>1}$.

---

# EXERCICE 2

$E=\mathcal M_n(\mathbb R)$, $n\ge 2$.

## Partie I — Étude de la matrice $B$

$$B=\begin{pmatrix}-1&4&-3\\-3&6&-3\\-2&2&0\end{pmatrix},\qquad C=\begin{pmatrix}-1&-3&-2\\4&6&2\\-3&-3&0\end{pmatrix}=B^T.$$

### Q7

a) $BX=0$ avec $X=(x,y,z)^T$ équivaut à $-x+4y-3z=0$, $-3x+6y-3z=0$ (soit $-x+2y-z=0$) et $-2x+2y=0$ (soit $x=y$). En reportant : $-y+2y-z=0$ donne $z=y$. Donc
$$\ker B=\mathrm{Vect}\bigl((1,1,1)^T\bigr),\qquad \dim\ker B=1.$$

b) Le polynôme caractéristique :
$$\chi_B(\lambda)=\det(\lambda I-B)=\lambda(\lambda-2)(\lambda-3).$$

Les trois valeurs propres $0,2,3$ sont simples : **$B$ est diagonalisable**.

c) Vecteurs propres : pour $\lambda=0$ : $(1,1,1)^T$ ; pour $\lambda=2$ : $(1,0,-1)^T$ ; pour $\lambda=3$ : $(1,1,0)^T$. Avec
$$P=\begin{pmatrix}1&1&1\\1&0&1\\1&-1&0\end{pmatrix},\qquad D=\begin{pmatrix}0&0&0\\0&2&0\\0&0&3\end{pmatrix},$$
on a $B=PDP^{-1}$.

### Q8

a) $C=B^T=(PDP^{-1})^T=(P^{-1})^T D P^T$ : $C$ est semblable à $D$, donc au même titre que $B$, **$B$ et $C$ sont semblables** (transitivité).

b) En posant $R=PP^T$ (inversible comme produit de matrices inversibles) :
$$R^{-1}BR=(P^T)^{-1}P^{-1}\,PDP^{-1}\,PP^T=(P^{-1})^TDP^T=C,$$
soit $\boxed{C=R^{-1}BR\text{ avec }R=PP^T}$.

### Q9

On cherche $X\in\mathcal M_3(\mathbb R)$ telle que $X^2=B$, et on pose $N=P^{-1}XP$.

a) $X^2=B\iff P N^2 P^{-1}=PDP^{-1}\iff \boxed{N^2=D}$.

b) Si $N^2=D$, alors $ND=N^3=DN$ : $N$ commute avec $D=\mathrm{diag}(0,2,3)$. Comme les valeurs propres de $D$ sont distinctes, $N$ est diagonale : $N=\mathrm{diag}(a,b,c)$ avec $a^2=0$, $b^2=2$, $c^2=3$. D’où $a=0$, $b=\pm\sqrt2$, $c=\pm\sqrt3$ :
$$N\in\left\{\mathrm{diag}\bigl(0,\varepsilon_1\sqrt2,\varepsilon_2\sqrt3\bigr)\;:\;\varepsilon_1,\varepsilon_2\in\{\pm1\}\right\}.$$

c) Les solutions sont $X=PDP^{-1}$... précisément $X=P N P^{-1}$ où $N$ parcourt les 4 matrices ci-dessus :
$$\boxed{\text{4 solutions }X=P\,\mathrm{diag}\bigl(0,\varepsilon_1\sqrt2,\varepsilon_2\sqrt3\bigr)\,P^{-1},\quad \varepsilon_1,\varepsilon_2\in\{\pm1\}.}$$

## Partie II — Endomorphismes de $E$

### Q10

$S_n(\mathbb R)$ et $A_n(\mathbb R)$ contiennent la matrice nulle et sont stables par combinaison linéaire (la transposition est linéaire) : ce sont des **sous-espaces vectoriels** de $E$.

### Q11

a) Soit $X=U+V$ avec $U\in S_n$, $V\in A_n$. Alors $X^T=U^T+V^T=U-V$. Le système $\{U+V=X,\;U-V=X^T\}$ donne
$$\boxed{U=\frac{X+X^T}{2}\in S_n(\mathbb R),\qquad V=\frac{X-X^T}{2}\in A_n(\mathbb R).}$$

b) Si $X\in S_n\cap A_n$, alors $X=X^T=-X$ donc $X=0$ (car $2\neq 0$ dans $\mathbb R$) : $S_n\cap A_n=\{0\}$. Avec la décomposition précédente, $E=S_n+A_n$. Donc $\boxed{E=S_n(\mathbb R)\oplus A_n(\mathbb R)}$.

c) Par la formule de Grassmann : $\boxed{\dim S_n+\dim A_n=\dim E=n^2}$.

### Q12

$\varphi(X)=X^T$.

a) $\varphi\circ\varphi=\mathrm{id}_E$, donc le polynôme $X^2-1$ est annulateur de $\varphi$ : les valeurs propres sont dans $\{-1,1\}$.

b) $\varphi$ est sa propre réciproque : **$\varphi$ est bijectif**.

c) $E_1(\varphi)=\{X:X^T=X\}=S_n(\mathbb R)$ et $E_{-1}(\varphi)=\{X:X^T=-X\}=A_n(\mathbb R)$.

d) D’après Q11, $E=E_1\oplus E_{-1}$ : **$\varphi$ est diagonalisable**.

### Q13

$f_a(X)=X+aX^T$.

a) $f_a$ est linéaire (combinaison de l’identité et de $\varphi$) : c’est un **endomorphisme** de $E$.

b) Dans une base adaptée à $E=S_n\oplus A_n$, tout $X$ s’écrit $U+V$ et $f_a(X)=(1+a)U+(1-a)V$ : la matrice de $f_a$ est
$$\mathrm{diag}\bigl((1+a)I_{\dim S_n},\,(1-a)I_{\dim A_n}\bigr).$$

c) $f_a$ bijectif $\iff$ toutes les valeurs propres sont non nulles $\iff\boxed{a\notin\{-1,1\}}$.

d) La matrice ci-dessus est déjà diagonale : **$f_a$ est diagonalisable** pour tout $a$.

### Q14

$E=\mathcal M_3(\mathbb R)$, $a=1$, $f(X)=X+X^T$.

$$S=\begin{pmatrix}-2&1&-5\\1&12&-1\\-5&-1&0\end{pmatrix}.$$

a) $\ker f=\{X:X^T=-X\}=A_3(\mathbb R)$, donc $\dim\ker f=\boxed{3}$ et, par le théorème du rang, $\mathrm{rg}(f)=9-3=\boxed{6}$.

b) $S$ est symétrique et $f\left(\dfrac S2\right)=\dfrac S2+\dfrac{S^T}{2}=S$ : **$S\in\mathrm{Im}(f)$**.

c) $f(X)=S$ admet pour solution particulière $X_0=\dfrac S2$, et le noyau est $A_3(\mathbb R)$. Les solutions sont
$$\boxed{X=\frac{S}{2}+V,\quad V\in A_3(\mathbb R)\text{ (matrice antisymétrique quelconque)}.}$$

---

# EXERCICE 3

## Partie I — Résultats préliminaires

### Q15

a) $\cos x=\sum_{n=0}^{+\infty}\dfrac{(-1)^n}{(2n)!}\,x^{2n}$, de rayon de convergence $R=\boxed{+\infty}$.

b) **Théorème des séries alternées** : si $(a_n)$ est décroissante et tend vers 0, alors $\sum(-1)^n a_n$ converge, et le reste $R_N=\sum_{n>N}(-1)^n a_n$ vérifie $|R_N|\le a_{N+1}$.

### Q16

a) $S_{2n+2}-S_{2n}=a_{2n+2}-a_{2n+1}\le 0$ (décroissance) et $S_{2n+3}-S_{2n+1}=a_{2n+3}-a_{2n+2}\le 0$ : $(S_{2n})$ est **croissante**, $(S_{2n+1})$ est **décroissante**. De plus $S_{2n+1}=S_{2n}-a_{2n+1}\le S_{2n}$. Les deux suites sont adjacentes, donc convergent vers une même limite $\ell=\sum_{n\ge0}(-1)^n a_n$, avec
$$\boxed{S_{2n+1}\le\sum_{k=0}^{+\infty}(-1)^k a_k\le S_{2n}.}$$

b) Si $N=2p$ est pair, $R_N=S-S_{2p}\ge 0$ et $R_N=S_{2p+1}-S_{2p}+\ldots$ ; plus directement, $0\le R_{2p}\le a_{2p+1}$ d’après l’encadrement appliqué à la série tronquée. Si $N=2p+1$ impair, $R_{2p+1}=S-S_{2p+1}\le 0$ et $|R_{2p+1}|\le a_{2p+2}$. Dans les deux cas :
$$\boxed{|R_N|\le a_{N+1}.}$$

## Partie II — Suite d’intégrales et intégrale généralisée

$I_n=\int_0^{+\infty}t^{2n}e^{-t^2/2}\,\mathrm dt$, avec $I_0=\sqrt{\pi/2}$, et $F(x)=\int_0^{+\infty}e^{-t^2/2}\cos(xt)\,\mathrm dt$.

### Q17

a) Par croissances comparées, $\boxed{\lim_{t\to+\infty}t^{2n+2}e^{-t^2/2}=0}$.

b) En $+\infty$, $t^{2n}e^{-t^2/2}=o\left(\dfrac{1}{t^2}\right)$, donc l’intégrande est négligeable devant $\dfrac{1}{t^2}$ intégrable en $+\infty$ : **$I_n$ converge** pour tout $n$.

### Q18

a) Par intégration par parties avec $u=t^{2n-1}$, $\mathrm dv=t\,e^{-t^2/2}\mathrm dt$ (donc $v=-e^{-t^2/2}$) :
$$I_n=\Bigl[-t^{2n-1}e^{-t^2/2}\Bigr]_0^{+\infty}+(2n-1)\int_0^{+\infty}t^{2n-2}e^{-t^2/2}\mathrm dt=(2n-1)I_{n-1},$$
le crochet s’annulant aux deux bornes d’après Q17a.

b) Par récurrence, $I_n=(2n-1)(2n-3)\cdots 1\,I_0=(2n-1)!!\,\sqrt{\pi/2}$, et $(2n-1)!!=\dfrac{(2n)!}{2^n n!}$ :
$$\boxed{I_n=\frac{(2n)!}{2^n n!}\sqrt{\frac{\pi}{2}}.}$$

### Q19

Pour tout $t\ge 0$, $\left|e^{-t^2/2}\cos(xt)\right|\le e^{-t^2/2}$, et $t\mapsto e^{-t^2/2}$ est intégrable sur $[0;+\infty[$ (négligeable devant $1/t^2$). Par comparaison, **$F(x)$ converge pour tout $x\in\mathbb R$**.

### Q20

$u_n=\dfrac{x^{2n}}{(2n)!}>0$ et $\dfrac{u_{n+1}}{u_n}=\dfrac{x^2}{(2n+1)(2n+2)}\xrightarrow[n\to+\infty]{}0$. Il existe donc $N_0\in\mathbb N$ tel que pour $n\ge N_0$, $\dfrac{u_{n+1}}{u_n}\le 1$, c’est-à-dire
$$\boxed{u_{n+1}-u_n\le 0\quad(n\ge N_0).}$$

### Q21

La série $\sum_{n\ge N_0}(-1)^n u_n$ est alternée à termes décroissant vers 0 (Q20), donc convergente et son reste est majoré par le premier terme négligé (Q16b) :
$$\boxed{\left|\sum_{n=N+1}^{+\infty}(-1)^n u_n\right|\le u_{N+1}=\frac{x^{2N+2}}{(2N+2)!}.}$$

### Q22

Par définition de $F$ et linéarité de l’intégrale,
$$F(x)-\sum_{n=0}^{N}(-1)^n u_n I_n=\int_0^{+\infty}e^{-t^2/2}\left[\cos(xt)-\sum_{n=0}^{N}(-1)^n\frac{(xt)^{2n}}{(2n)!}\right]\mathrm dt.$$

Le crochet est le reste d’ordre $N$ du DL de $\cos$, donc sa valeur absolue est majorée par $\dfrac{|x|^{2N+2}t^{2N+2}}{(2N+2)!}$ (Q16b appliqué à la série alternée de cosinus). D’où
$$\left|F(x)-\sum_{n=0}^{N}(-1)^n u_n I_n\right|\le\frac{x^{2N+2}}{(2N+2)!}I_{N+1}.$$

### Q23

D’après Q22, le reste tend vers 0 quand $N\to+\infty$ (car $I_{N+1}$ est borné par une croissance factorielle contre $(2N+2)!$), donc
$$\boxed{F(x)=\sum_{n=0}^{+\infty}(-1)^n\frac{x^{2n}}{(2n)!}\,I_n.}$$

### Q24

Avec Q18b, $\dfrac{I_n}{(2n)!}=\dfrac{1}{2^n n!}\sqrt{\pi/2}$, donc
$$F(x)=\sqrt{\frac{\pi}{2}}\sum_{n=0}^{+\infty}\frac{(-1)^n}{n!}\left(\frac{x^2}{2}\right)^n=\sqrt{\frac{\pi}{2}}\,e^{-x^2/2}=\boxed{\sqrt{\frac{\pi}{2}}\,e^{-x^2/2}}.$$
