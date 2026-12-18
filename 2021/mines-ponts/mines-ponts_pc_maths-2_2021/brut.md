# Mines-Ponts PC — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a8df723d2b8f589d9f000b447fc2f118a27a071d#diff-3e37fa508b9251c8829dc588acadd099e37a992c2055136448967e3526bb891b) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2021 (durée 3 heures, calculatrice et tout dispositif électronique interdits). Le problème, « Polynômes à racines toutes réelles », comporte 31 questions réparties en six sections :

- **Log-concavité des suites** (Q1–Q3) : log-concavité, log-concavité ultra, unimodalité ;
- **Polynômes réels à racines toutes réelles** (Q4–Q8) : stabilité par dérivation, polynôme réciproque, opérateur différentiel $Q(D)$ (théorème de Rolle, comportement en $\pm\infty$) ;
- **Quelques exemples** (Q9–Q16) : matrices symétriques et racine carrée (théorème spectral, Q9–Q11), polynômes de Laguerre (produit scalaire $\int_0^{+\infty} PQe^{-x}\,dx$, Q12–Q14), sommes de variables de Bernoulli (fonctions génératrices, Q15–Q16) ;
- **Théorème de Hermite-Sylvester** (Q17–Q21) : formes de Vandermonde, forme quadratique $q(x)=\sum s_{i+j-2}x_ix_j$, caractérisation des polynômes à racines toutes réelles ;
- **Suite multiplicative de Polya-Schur** (Q22–Q25) : lemmes sur les suites multiplicatives (zéros, signe) ;
- **Théorème de Polya-Schur** (Q26–Q31) : caractérisation des suites strictement positives multiplicatives, via le théorème de composition de Schur admis (théorème 1) et des passages à la limite.

Notions mobilisées : théorème de Rolle et multiplicités, discriminant d'un trinôme, théorème spectral, orthonormalisation de Gram-Schmidt, fonctions génératrices, matrices de Vandermonde, formes quadratiques réelles, relations entre coefficients et racines, séries entières, passage à la limite dans une suite de polynômes à racines toutes réelles (minoration du module hors de l'axe réel).

## Log-concavité des suites

### Q1
#### Solution

Soit $1\le j\le n-1$. Par définition des coefficients binomiaux,

$$\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}=\frac{(j+1)(n-j+1)}{j(n-j)}.$$

Or

$$(j+1)(n-j+1)-j(n-j)=n+1>0,$$

donc le rapport ci-dessus est strictement supérieur à $1$, d'où

$$\boxed{\binom{n}{j}^{2}>\binom{n}{j-1}\binom{n}{j+1}\quad(1\le j\le n-1)}$$

La suite binomiale est donc log-concave (même strictement).

### Q2
#### Solution

Posons $b_k=\dfrac{a_k}{\binom{n}{k}}$. L'hypothèse « ultra log-concave » s'écrit $b_j^2\ge b_{j-1}b_{j+1}$, donc

$$a_j^2=\binom{n}{j}^{2}b_j^2\ge \binom{n}{j}^{2}b_{j-1}b_{j+1}=a_{j-1}a_{j+1}\,\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}.$$

D'après Q1, le rapport $\dfrac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}$ est $\ge 1$. Si $a_{j-1}a_{j+1}\le 0$, alors $a_j^2\ge 0\ge a_{j-1}a_{j+1}$. Si $a_{j-1}a_{j+1}>0$, alors

$$a_j^2\ge a_{j-1}a_{j+1}\cdot\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}\ge a_{j-1}a_{j+1}.$$

Dans les deux cas $a_j^2\ge a_{j-1}a_{j+1}$ : la suite $(a_k)$ est log-concave.

### Q3
#### Solution

Les $a_k$ étant strictement positifs, les rapports $r_j=\dfrac{a_j}{a_{j-1}}$ ($1\le j\le n$) sont bien définis, et la log-concavité $a_j^2\ge a_{j-1}a_{j+1}$ équivaut, après division par $a_{j-1}a_j>0$, à $r_j\ge r_{j+1}$ : la suite $(r_j)$ est décroissante.

Soit $j_0$ le plus grand indice $j\in\{1,\dots,n\}$ tel que $r_j\ge 1$, s'il en existe, et $j_0=0$ sinon. Pour $1\le i\le j_0$, on a $r_i\ge r_{j_0}\ge 1$, donc $a_i\ge a_{i-1}$. Pour $j_0<i\le n$, la maximalité de $j_0$ donne $r_i<1$, donc $a_i<a_{i-1}$. Ainsi

$$\boxed{a_0\le a_1\le\cdots\le a_{j_0}\ge a_{j_0+1}\ge\cdots\ge a_n}$$

La suite $(a_k)$ est donc unimodulaire.

## Polynômes réels à racines toutes réelles

### Q4
#### Solution

Notons $\alpha_1<\dots<\alpha_r$ les racines distinctes de $P$, de multiplicités $m_1,\dots,m_r$, avec $\sum_{i=1}^r m_i=n$. Si $m_i\ge2$, $\alpha_i$ est racine de $P'$ de multiplicité $m_i-1$ ; d'autre part, d'après le théorème de Rolle, $P'$ admet au moins une racine dans chaque intervalle $]\alpha_i,\alpha_{i+1}[$. Au total, $P'$ admet au moins

$$\sum_{i=1}^{r}(m_i-1)+(r-1)=n-1$$

racines réelles, comptées avec multiplicité. Comme $\deg P'=n-1$, toutes les racines de $P'$ sont réelles.

### Q5
#### Solution

Avec $P=\sum_{j=0}^{n}a_jX^{j}$, le développement de $X^nP(1/X)$ donne

$$Q(X)=\sum_{j=0}^{n}a_jX^{n-j},$$

qui est bien un polynôme. Soit $m$ la multiplicité de $0$ comme racine de $P$ ($m=0$ si $a_0\neq0$) : les coefficients $a_0,\dots,a_{m-1}$ sont nuls et $a_m\neq0$. Le terme de plus haut degré de $Q$ est donc $a_mX^{n-m}$ :

$$\boxed{\deg Q=n-m}$$

En particulier, $\deg Q=n$ si et seulement si $P(0)\neq0$.

Soit $z\in\mathbb C$ une racine de $Q$. Le terme constant de $Q$ est $a_n\neq0$, donc $z\neq0$. L'égalité $Q(z)=z^nP(1/z)$ donne alors $P(1/z)=0$. Comme $P$ est à racines toutes réelles, $1/z$ est réel, donc $z$ aussi.

Ainsi $Q$ est un polynôme à racines toutes réelles : ses racines sont les inverses des racines non nulles de $P$, et $0$ n'en fait pas partie.

### Q6
#### Solution

$Q_1=P^{(k-1)}$ est à racines toutes réelles, de degré $n-k+1$ (Q4 itérée). $Q_2(X)=X^{n-k+1}Q_1(1/X)$ est donc à racines toutes réelles (Q5), de degré $\le n-k+1$. Enfin $Q=Q_2^{(n-k-1)}$ est à racines toutes réelles (Q4 itérée), de degré $\le (n-k+1)-(n-k-1)=2$.

Calculons explicitement $Q$. On a

$$Q_2(X)=\sum_{j=k-1}^{n}a_j\,\frac{j!}{(j-k+1)!}\,X^{n-j}.$$

Après $n-k-1$ dérivations, il ne subsiste que les termes d'exposant $n-j\ge n-k-1$, c'est-à-dire $j\le k+1$ :

$$Q(X)=\frac{a_{k-1}(k-1)!(n-k+1)!}{2}\,X^{2}+a_k\,k!(n-k)!\,X+\frac{a_{k+1}(k+1)!(n-k-1)!}{2}.$$

Un polynôme réel de degré $\le2$ est à racines toutes réelles si et seulement si son discriminant est positif (le cas degré $\le1$ est inclus, le discriminant vaut alors $B^2\ge0$). En notant $A=\frac{a_{k-1}(k-1)!(n-k+1)!}{2}$, $B=a_k k!(n-k)!$, $C=\frac{a_{k+1}(k+1)!(n-k-1)!}{2}$, on a donc $B^2-4AC\ge0$, soit

$$a_k^{2}(k!)^{2}\bigl((n-k)!\bigr)^{2}\ge a_{k-1}a_{k+1}(k-1)!(k+1)!(n-k+1)!(n-k-1)!.$$

En divisant par $(k!)^2((n-k)!)^2$ et en utilisant $\frac{(k+1)!}{k!}=k+1$ et $\frac{(n-k+1)!}{(n-k)!}=n-k+1$ :

$$a_k^{2}\ge a_{k-1}a_{k+1}\,\frac{(k+1)(n-k+1)}{k(n-k)}.$$

D'après Q1, $\dfrac{(k+1)(n-k+1)}{k(n-k)}=\dfrac{\binom{n}{k}^{2}}{\binom{n}{k-1}\binom{n}{k+1}}$, donc

$$\boxed{\left(\frac{a_k}{\binom{n}{k}}\right)^{2}\ge \frac{a_{k-1}}{\binom{n}{k-1}}\cdot\frac{a_{k+1}}{\binom{n}{k+1}}\quad(1\le k\le n-1)}$$

La suite $(a_k)_{k=0,\dots,n}$ est donc ultra log-concave.

### Q7
#### Solution

On a $D\bigl(e^{-\alpha x}P(x)\bigr)=e^{-\alpha x}\bigl(P'(x)-\alpha P(x)\bigr)$, donc

$$e^{\alpha x}D\bigl(e^{-\alpha x}P(x)\bigr)=P'(x)-\alpha P(x)=:R(x),$$

polynôme de degré $n$ si $\alpha\neq0$, et $n-1$ si $\alpha=0$. Si $\alpha=0$, $R=P'$ et le résultat est celui de Q4. On suppose désormais $\alpha\neq0$.

Notons $x_1<\dots<x_r$ les racines distinctes de $P$, de multiplicités $m_1,\dots,m_r$ (de somme $n$), et posons $f(x)=e^{-\alpha x}P(x)$. La fonction $f$ s'annule exactement aux points $x_i$ et $f'(x)=e^{-\alpha x}R(x)$ : les racines réelles de $R$ sont les zéros de $f'$.

- Chaque $x_i$ est racine de $R$ de multiplicité au moins $m_i-1$, car $(X-x_i)^{m_i-1}$ divise à la fois $P'$ et $P$.
- Le théorème de Rolle, appliqué à $f$ sur $[x_i,x_{i+1}]$, fournit une racine de $R$ dans chaque intervalle $]x_i,x_{i+1}[$, pour $1\le i\le r-1$.
- Supposons $\alpha>0$. Alors $f(x_r)=0$ et $f(x)\to0$ quand $x\to+\infty$ (croissances comparées). Fixons $b>x_r$ : $f(b)\neq0$, et quitte à changer $f$ en $-f$, $f(b)>0$. Il existe $M>b$ tel que $f(M)<f(b)$. Continue sur le segment $[x_r,M]$, $f$ y atteint son maximum en un point $c$. Comme $f(c)\ge f(b)$ dépasse $f(x_r)$ et $f(M)$, le point $c$ est intérieur, donc $f'(c)=0$ : $R$ a une racine $c>x_r$.
- Si $\alpha<0$, le même argument sur $]-\infty,x_1]$, où $f(x)\to0$ quand $x\to-\infty$, fournit une racine $c<x_1$.

Au total, $R$ admet au moins

$$\sum_{i=1}^{r}(m_i-1)+(r-1)+1=n$$

racines réelles comptées avec multiplicité. Comme $\deg R=n$, toutes les racines de $R$ sont réelles.

### Q8
#### Solution

$Q$ étant à racines toutes réelles, écrivons $Q(X)=c\prod_{j=1}^{m}(X-\beta_j)$ avec $c\in\mathbb R^*$ et $\beta_j\in\mathbb R$. Alors

$$Q(D)P=c\prod_{j=1}^{m}(D-\beta_j)\,P.$$

D'après Q7, si $R$ est un polynôme à racines toutes réelles, $(D-\beta)R=R'-\beta R=e^{\beta x}D\bigl(e^{-\beta x}R\bigr)$ l'est aussi, quel que soit $\beta\in\mathbb R$. Par récurrence sur le nombre de facteurs, $Q(D)P$ est à racines toutes réelles.

Seul cas dégénéré : si $0$ est racine de $Q$ avec une multiplicité strictement supérieure à $\deg P$, alors $Q(D)P$ est le polynôme nul, pour lequel la question ne se pose pas.

## Quelques exemples

### Q9
#### Solution

Le théorème spectral assure que $A$ symétrique réelle est diagonalisable dans une base orthonormée : il existe $P\in O(n)$ et $\lambda_1,\dots,\lambda_n\in\mathbb R$ telles que $A=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}$. Alors

$$\chi_A(X)=\prod_{i=1}^{n}(X-\lambda_i)$$

est scindé sur $\mathbb R$ : toutes les racines de $\chi_A$ sont réelles.

### Q10
#### Solution

Avec les notations de Q9, les $\lambda_i$ sont positives ($\lambda_i\ge0$). Posons

$$C=P\,\mathrm{diag}\bigl(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n}\bigr)\,P^{-1}.$$

$C$ est réelle, et symétrique car $P^{-1}=P^{\mathsf T}$. De plus

$$C^2=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}=A.$$

### Q11
#### Solution

D'après Q10, $A=C^2$ avec $C$ symétrique réelle. La matrice $CBC$ est réelle et symétrique, car $(CBC)^{\mathsf T}=C^{\mathsf T}B^{\mathsf T}C^{\mathsf T}=CBC$ ; d'après Q9, ses valeurs propres complexes sont toutes réelles.

Soit $\lambda\in\mathbb C$ une valeur propre de $AB$ et $U\in\mathcal M_{n,1}(\mathbb C)$ non nul tel que $ABU=\lambda U$. Si $\lambda=0$, $\lambda$ est réel. Sinon, posons $V=CBU$. Comme $C^2=A$,

$$CV=ABU=\lambda U\neq0,$$

donc $V\neq0$, et

$$\begin{aligned}(CBC)V&=CB(CV)\\&=\lambda\,CBU\\&=\lambda V.\end{aligned}$$

Ainsi $\lambda$ est valeur propre de $CBC$, donc $\lambda$ est réel. **Les valeurs propres de $AB$ sont toutes réelles.**

Lorsque les $\lambda_i$ sont strictement positives, $C$ est inversible et l'on retrouve ce résultat par similitude : $C^{-1}(AB)C=CBC$. L'argument ci-dessus évite de supposer $A$ inversible, ce que l'énoncé ne fait pas.

### Q12
#### Solution

$\phi$ est clairement bilinéaire et symétrique. Pour $P,Q\in\mathbb R[X]$, la fonction $x\mapsto P(x)Q(x)e^{-x}$ est continue sur $[0,+\infty[$ et dominée au voisinage de $+\infty$ par $Me^{-x/2}$ (croissance comparée), donc intégrable sur $[0,+\infty[$ : $\phi(P,Q)$ est bien défini.

Pour tout $P$, $\phi(P,P)\ge0$ comme intégrale d'une fonction positive. Si $P\neq0$, la fonction $x\mapsto P(x)^2e^{-x}$ est continue, positive, et strictement positive sur $[0,+\infty[$ sauf aux racines de $P$, en nombre fini ; elle n'est pas identiquement nulle, donc

$$\phi(P,P)=\int_0^{+\infty}P(x)^2e^{-x}\,dx>0.$$

Ainsi $\phi$ est définie positive : c'est un produit scalaire sur $\mathbb R[X]$.

### Q13
#### Solution

La famille $(1,X,X^2,\dots)$ est libre dans l'espace préhilbertien $(\mathbb R[X],\phi)$ (degrés échelonnés). Le procédé d'orthonormalisation de Gram-Schmidt fournit une famille orthonormée $(L_i)_{i\in\mathbb N}$ telle que $\mathrm{Vect}(L_0,\dots,L_i)=\mathrm{Vect}(1,X,\dots,X^i)$ pour tout $i$ ; en particulier $\deg L_i=i$ et $\phi(L_i,L_j)=\delta_{i,j}$ pour tous $i,j$.

### Q14
#### Solution

Pour $k<n$, $X^k\in\mathrm{Vect}(L_0,\dots,L_k)$, donc $\phi(L_n,X^k)=0$ : $L_n$ est orthogonale à tout polynôme de degré $<n$.

Notons $\alpha_1<\dots<\alpha_p$ les racines réelles de $L_n$ en lesquelles $L_n$ change de signe (racines de multiplicité impaire). Si $p<n$, posons $R(X)=\prod_{i=1}^{p}(X-\alpha_i)$, de degré $p<n$ : on a $\phi(L_n,R)=0$. Mais $L_nR$ garde un signe constant sur $\mathbb R$ (chaque changement de signe de $L_n$ est compensé par celui de $R$) et, polynôme non nul, ne s'annule qu'un nombre fini de fois ; la fonction $x\mapsto L_n(x)R(x)e^{-x}$ est donc continue, de signe constant et non identiquement nulle sur $[0,+\infty[$, d'où $\int_0^{+\infty}L_n(x)R(x)e^{-x}\,dx\neq0$, contradiction. Donc $p=n$ : $L_n$ a $n$ racines réelles distinctes, donc toutes ses racines sont réelles (et simples).

### Q15
#### Solution

$P(X)=\mathbb E\bigl[X^{B}\bigr]$ est la fonction génératrice de $B=\sum_{i=1}^nB_i$. Par indépendance des $B_i$,

$$P(X)=\prod_{i=1}^{n}\mathbb E\bigl[X^{B_i}\bigr]=\prod_{i=1}^{n}\bigl((1-b_i)+b_iX\bigr).$$

Chaque facteur est un polynôme réel de degré au plus $1$, et $P$ n'est pas nul puisque $P(1)=1$ : les racines de $P$ sont celles des facteurs de degré $1$, donc toutes réelles.

### Q16
#### Solution

Pour $x>0$, $P(x)=\sum_{k=0}^n p_kx^k>0$ (coefficients $\ge0$, non tous nuls puisque $P(1)=1$) : $P$ n'a pas de racine strictement positive. Ses racines étant toutes réelles, elles sont toutes $\le0$. Supposons d'abord $p_n\neq0$ et écrivons, avec des $\alpha_j\le0$,

$$P(X)=p_n\prod_{j=1}^{n}(X-\alpha_j).$$

Pour chaque $j$, posons $b_j=\dfrac{1}{1-\alpha_j}\in\,]0,1]$ (avec $b_j=1\iff\alpha_j=0$). On a $(1-b_j)+b_jX=b_j(X-\alpha_j)$, et comme $P(1)=p_n\prod_{j=1}^{n}(1-\alpha_j)=1$,

$$\prod_{j=1}^{n}b_j=\frac{1}{\prod_{j=1}^{n}(1-\alpha_j)}=p_n.$$

Donc

$$P(X)=\prod_{j=1}^{n}\bigl((1-b_j)+b_jX\bigr).$$

Chaque facteur est la fonction génératrice d'une variable de Bernoulli de paramètre $b_j\in\,]0,1]$. Si les $B_j\sim\mathcal B(b_j)$ sont indépendantes, la fonction génératrice de $\sum_{j=1}^nB_j$ est le produit des fonctions génératrices, c'est-à-dire $P$ ; en identifiant les coefficients,

$$\boxed{p_k=\mathbb P\Bigl(\sum_{j=1}^{n}B_j=k\Bigr)\quad\text{pour tout }k=0,\dots,n.}$$

Si $\deg P=d<n$, le même raisonnement fournit $d$ variables ; on les complète par $n-d$ variables de Bernoulli de paramètre $0$ (presque sûrement nulles, de fonction génératrice $1$), l'ensemble étant choisi indépendant : la somme a la même loi.

## Théorème de Hermite-Sylvester

Notations de l'énoncé : $\phi_k(x)=\sum_{i=1}^{n}x_i\alpha_k^{\,i-1}$, $\psi_k(x)=\sum_{i=1}^{n}x_i\beta_k^{\,i-1}$ et $\bar\psi_k(x)=\sum_{i=1}^{n}x_i\bar\beta_k^{\,i-1}$ pour $x=(x_1,\dots,x_n)$.

### Q17
#### Solution

Posons $N=r+2s$ et notons $\lambda_1,\dots,\lambda_N$ les nombres $\alpha_1,\dots,\alpha_r,\beta_1,\bar\beta_1,\dots,\beta_s,\bar\beta_s$. Ce sont les racines complexes distinctes de $P$ : ils sont deux à deux distincts, et $N\le n$ puisque la somme des multiplicités vaut $n$. Les formes de l'énoncé sont les $\Phi_p:x\mapsto\sum_{i=1}^{n}x_i\lambda_p^{\,i-1}$, pour $1\le p\le N$.

Soit $c_1,\dots,c_N\in\mathbb C$ tels que $\sum_{p=1}^{N}c_p\Phi_p=0$. En évaluant cette forme sur le $i$-ième vecteur de la base canonique de $\mathbb C^n$, on obtient, pour tout $i\in\{1,\dots,N\}$,

$$\sum_{p=1}^{N}c_p\lambda_p^{\,i-1}=0.$$

C'est un système linéaire homogène carré d'inconnues $c_1,\dots,c_N$. Sa matrice $(\lambda_p^{\,i-1})_{1\le i,p\le N}$ est une matrice de Vandermonde (transposée), de déterminant

$$\prod_{1\le p<q\le N}(\lambda_q-\lambda_p)\neq0.$$

Le système n'a donc que la solution nulle : tous les $c_p$ sont nuls, et la famille $(\phi_1,\dots,\phi_r,\psi_1,\bar\psi_1,\dots,\psi_s,\bar\psi_s)$ est libre.

### Q18
#### Solution

Pour tout $\lambda\in\mathbb C$ et tout $x\in\mathbb C^n$, en développant le carré,

$$\Bigl(\sum_{i=1}^{n}x_i\lambda^{i-1}\Bigr)^{2}=\sum_{i,i'=1}^{n}x_ix_{i'}\lambda^{i+i'-2}.$$

Appliquons ceci à $\lambda=\alpha_\ell$, $\beta_j$ et $\bar\beta_j$ dans la définition de $q$, puis regroupons :

$$q(x)=\sum_{i,i'=1}^{n}x_ix_{i'}\Bigl[\sum_{\ell=1}^{r}m_\ell\alpha_\ell^{\,i+i'-2}+\sum_{j=1}^{s}n_j\bigl(\beta_j^{\,i+i'-2}+\bar\beta_j^{\,i+i'-2}\bigr)\Bigr].$$

Le crochet est exactement $s_{i+i'-2}$, d'où

$$\boxed{q(x)=\sum_{i,i'=1}^{n}s_{i+i'-2}\,x_ix_{i'}.}$$

### Q19
#### Solution

Si $P$ est à racines toutes réelles, alors $s=0$ et, d'après Q18, pour $x\in\mathbb R^n$,

$$q(x)=\sum_{\ell=1}^{r}m_\ell\phi_\ell(x)^{2},$$

où chaque $\phi_\ell(x)=\sum_{i=1}^{n}x_i\alpha_\ell^{\,i-1}$ est réel. Donc

$$\boxed{q(x)\ge0\quad\text{pour tout }x\in\mathbb R^n.}$$

### Q20
#### Solution

Supposons $r<n$ et soit une combinaison linéaire réelle nulle sur $\mathbb R^n$ :

$$\sum_{\ell=1}^{r}a_\ell\phi_\ell+\sum_{j=1}^{s}\bigl(b_j\,\mathrm{Re}\,\psi_j+c_j\,\mathrm{Im}\,\psi_j\bigr)=0\quad\text{sur }\mathbb R^n,$$

avec $a_\ell,b_j,c_j\in\mathbb R$. Pour $x\in\mathbb R^n$, $\bar\psi_j(x)$ est le conjugué de $\psi_j(x)$, donc $\mathrm{Re}\,\psi_j=\dfrac{\psi_j+\bar\psi_j}{2}$ et $\mathrm{Im}\,\psi_j=\dfrac{\psi_j-\bar\psi_j}{2i}$ sur $\mathbb R^n$. En posant $u_j=\dfrac{b_j-ic_j}{2}$ et $v_j=\dfrac{b_j+ic_j}{2}$, la forme linéaire complexe

$$L=\sum_{\ell=1}^{r}a_\ell\phi_\ell+\sum_{j=1}^{s}\bigl(u_j\psi_j+v_j\bar\psi_j\bigr)$$

s'annule donc sur $\mathbb R^n$, puis sur $\mathbb C^n$ tout entier (tout $z\in\mathbb C^n$ s'écrit $z=x+iy$ avec $x,y\in\mathbb R^n$, et $L(z)=L(x)+iL(y)=0$). D'après Q17, $L=0$ entraîne $a_\ell=0$ et $u_j=v_j=0$, donc $b_j=u_j+v_j=0$ et $c_j=i(u_j-v_j)=0$. Les formes $\phi_1,\dots,\phi_r,\mathrm{Re}\,\psi_1,\mathrm{Im}\,\psi_1,\dots,\mathrm{Re}\,\psi_s,\mathrm{Im}\,\psi_s$ sont donc $\mathbb R$-linéairement indépendantes.

### Q21
#### Solution

($\Rightarrow$) C'est Q19.

($\Leftarrow$) Supposons $q\ge0$ sur $\mathbb R^n$ et montrons que $P$ est à racines toutes réelles. Sinon $s\ge1$, et comme $\sum m_\ell+2\sum n_j=n$ avec $m_\ell,n_j\ge1$, on a $r+2s\le n$. Les $r+2s$ formes réelles indépendantes de Q20 définissent une application linéaire de $\mathbb R^n$ dans $\mathbb R^{r+2s}$, de rang $r+2s$, donc surjective (c'est l'existence que l'énoncé autorise à utiliser sans justification). Il existe donc $x\in\mathbb R^n$ tel que $\phi_\ell(x)=0$ pour tout $\ell$, $\mathrm{Re}\,\psi_1(x)=0$, $\mathrm{Im}\,\psi_1(x)=1$, et $\mathrm{Re}\,\psi_j(x)=\mathrm{Im}\,\psi_j(x)=0$ pour $j\ge2$. Pour ce $x$, avec l'identité $\psi^2+\bar\psi^2=2(\mathrm{Re}\,\psi)^2-2(\mathrm{Im}\,\psi)^2$ de l'énoncé et l'écriture de $q$ en somme de carrés (Q18) :

$$q(x)=2n_1\bigl((\mathrm{Re}\,\psi_1(x))^{2}-(\mathrm{Im}\,\psi_1(x))^{2}\bigr)=-2n_1<0,$$

ce qui contredit $q\ge0$. Donc $s=0$ : toutes les racines de $P$ sont réelles. On a bien l'équivalence

$$\boxed{P\text{ à racines toutes réelles}\iff q\ge0\text{ sur }\mathbb R^n.}$$

## Suite multiplicative de Polya-Schur

### Q22
#### Solution

Si $\gamma_n=n$, alors pour $P=\sum_{k=0}^{n}a_kX^k$,

$$\Gamma(P)=\sum_{k=0}^{n}a_k\,k\,X^{k}=XP'(X).$$

Si $P$ est à racines toutes réelles, $P'$ l'est aussi (Q4), donc $XP'$ l'est encore (multiplication par $X$, qui ajoute la racine $0$) : la suite $(n)_{n\ge0}$ est multiplicative au sens de Polya-Schur. (Pour $P$ constant, $\Gamma(P)$ est le polynôme nul : cas dégénéré, sans objet.)

### Q23
#### Solution

Soit $\Gamma_k$ l'opérateur associé à la suite décalée $(\gamma_{k+j})_{j\ge0}$. Pour $P=\sum_{j\ge0}a_jX^j$,

$$\Gamma(X^{k}P)=\sum_{j\ge0}a_j\gamma_{j+k}X^{j+k}=X^{k}\,\Gamma_k(P).$$

Si $P$ est à racines toutes réelles, $X^kP$ l'est aussi, donc $\Gamma(X^kP)$ l'est encore (multiplicativité de $(\gamma_n)$), et $X^k$ divise ce polynôme ; le quotient $\Gamma_k(P)$ est à son tour à racines toutes réelles. La suite $(\gamma_n)_{n\ge k}$ est donc multiplicative.

### Q24
#### Solution

Supposons $\gamma_k=0$ et $\gamma_{k-1}\neq0$ avec $k>0$. La suite étant non nulle et multiplicative, $\Gamma$ envoie tout polynôme à racines toutes réelles sur un tel polynôme.

**Étape 1 : $\gamma_{k+1}=0$.** Raisonnons par l'absurde et supposons $\gamma_{k+1}\neq0$. Alors $\Gamma((1+X)^{k+1})=\sum_{j=0}^{k+1}\binom{k+1}{j}\gamma_jX^j$ est de degré $k+1$ et à racines toutes réelles. D'après Q6, la suite de ses coefficients $a_j=\binom{k+1}{j}\gamma_j$ est ultra log-concave : la suite des $a_j/\binom{k+1}{j}=\gamma_j$, pour $0\le j\le k+1$, est log-concave. À l'indice $k$, où $\gamma_k=0$ :

$$0=\gamma_k^{2}\ge\gamma_{k-1}\gamma_{k+1}.$$

D'autre part, $X^{k+1}-X^{k-1}=X^{k-1}(X-1)(X+1)$ est à racines toutes réelles, donc

$$\Gamma(X^{k+1}-X^{k-1})=X^{k-1}\bigl(\gamma_{k+1}X^{2}-\gamma_{k-1}\bigr)$$

l'est aussi. Le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$, de degré $2$, est donc à racines toutes réelles : son discriminant $4\gamma_{k+1}\gamma_{k-1}$ est positif. Finalement $\gamma_{k-1}\gamma_{k+1}=0$, ce qui est absurde puisque $\gamma_{k-1}$ et $\gamma_{k+1}$ sont non nuls. Donc

$$\boxed{\gamma_{k+1}=0.}$$

**Étape 2 : récurrence.** Montrons que $\gamma_m=0$ pour tout $m\ge k+2$. Supposons $\gamma_j=0$ pour tout $k\le j\le m-1$. Le polynôme

$$\Gamma((1+X)^{m})=\sum_{j=0}^{m}\binom{m}{j}\gamma_jX^j=\sum_{j=0}^{k-1}\binom{m}{j}\gamma_jX^{j}+\gamma_mX^{m}$$

est à racines toutes réelles. Supposons $\gamma_m\neq0$ : il est de degré $m$ ; notons $r_1,\dots,r_m$ ses racines (toutes réelles) et $c_j$ son coefficient de $X^j$. La relation rappelée par l'énoncé s'écrit

$$c_{m-1}^{2}-2c_mc_{m-2}=c_m^{2}\sum_{i=1}^{m}r_i^{2}.$$

Or $c_{m-1}$ et $c_{m-2}$ sont nuls, car $\gamma_{m-1}=\gamma_{m-2}=0$ (on a $m-2\ge k$), et $c_m=\gamma_m\neq0$. Donc $\sum_{i=1}^{m}r_i^{2}=0$ : les $r_i$, réelles, sont toutes nulles, et $\Gamma((1+X)^m)=\gamma_mX^m$. Cela contredit le coefficient non nul $\binom{m}{k-1}\gamma_{k-1}$ de $X^{k-1}$. Donc $\gamma_m=0$. Par récurrence,

$$\boxed{\gamma_m=0\quad\text{pour tout }m\ge k.}$$

### Q25
#### Solution

La suite ne s'annule jamais. Pour tout $k\ge1$, $X^{k+1}-X^{k-1}$ est à racines toutes réelles, donc $\Gamma(X^{k+1}-X^{k-1})=X^{k-1}(\gamma_{k+1}X^2-\gamma_{k-1})$ l'est aussi ; comme $\gamma_{k+1}\neq0$, le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$ est de degré 2 à racines toutes réelles, de discriminant

$$4\gamma_{k+1}\gamma_{k-1}\ge0.$$

Les deux facteurs étant non nuls, $\gamma_{k+1}\gamma_{k-1}>0$ : $\gamma_{k+1}$ et $\gamma_{k-1}$ sont de même signe. Ainsi tous les termes d'indices de même parité sont de même signe (signe de $\gamma_0$ pour les indices pairs, signe de $\gamma_1$ pour les indices impairs). La suite est donc de signe constant si $\gamma_0\gamma_1>0$, et alternée si $\gamma_0\gamma_1<0$.

## Théorème de Polya-Schur

Dans toute cette section, la suite $(\gamma_n)_{n\ge0}$ est strictement positive. Elle est de plus supposée multiplicative en Q26 et en Q28–Q30 ; en Q27 et en Q31, la multiplicativité est au contraire ce qu'il faut démontrer.

### Q26
#### Solution

$Q_n(X)=\sum_{k=0}^{n}\gamma_k\binom{n}{k}X^{k}=\Gamma((1+X)^{n})$. Le polynôme $(1+X)^n$ est à racines toutes réelles (racine $-1$, de multiplicité $n$), donc $Q_n$ l'est aussi. Comme $\gamma_n>0$, $\deg Q_n=n$. Enfin tous les coefficients de $Q_n$ sont strictement positifs, donc $Q_n(x)>0$ pour tout $x\ge0$ : $Q_n$ n'a aucune racine $\ge0$. Ses $n$ racines, toutes réelles, sont donc strictement négatives :

$$\boxed{\text{les racines de }Q_n\text{ sont toutes réelles et négatives.}}$$

### Q27
#### Solution

Réciproquement, supposons que pour tout $n$, $Q_n(X)=\sum_{k=0}^{n}\gamma_k\binom{n}{k}X^k$ a toutes ses racines réelles et négatives. Fixons un polynôme $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles, avec $a_n\neq0$. Pour $m\ge\max(n,1)$, posons $P_m(X)=Q_m(X/m)$ ; les racines de $P_m$ sont celles de $Q_m$ multipliées par $m>0$, donc toutes réelles et négatives. De plus, puisque $\binom{m}{k}\dfrac{1}{m^{k}}=\dfrac{1}{k!}\prod_{j=0}^{k-1}\Bigl(1-\dfrac{j}{m}\Bigr)$,

$$P_m(X)=\sum_{k=0}^{m}\frac{\gamma_k}{k!}\,c_{m,k}\,X^{k},$$

où $c_{m,k}=\prod_{j=1}^{k-1}\Bigl(1-\dfrac{j}{m}\Bigr)$ appartient à $]0,1]$ pour $k\le m$.

Appliquons le théorème 1 (composition de Schur) à $P$ et à $P_m$ (dont les racines sont toutes de même signe) :

$$R_m(X):=P\circ P_m(X)=\sum_{k=0}^{n}a_k\gamma_k\,c_{m,k}\,X^{k}$$

est à racines toutes réelles. Il est de degré $n$, de coefficient dominant $a_n\gamma_nc_{m,n}\neq0$.

**Passage à la limite.** Soit $S$ un polynôme réel de degré $d$, de coefficient dominant $c$, à racines toutes réelles $\rho_1,\dots,\rho_d$. Pour tout $z\in\mathbb C$, on a $|z-\rho_i|\ge|\mathrm{Im}(z-\rho_i)|=|\mathrm{Im}\,z|$, donc

$$\begin{aligned}|S(z)|&=|c|\prod_{i=1}^{d}|z-\rho_i|\\&\ge|c|\,|\mathrm{Im}\,z|^{d}.\end{aligned}$$

Appliquée à $R_m$, cette minoration donne, pour tout $z\in\mathbb C$ et tout $m\ge n$,

$$|R_m(z)|\ge|a_n|\,\gamma_n\,c_{m,n}\,|\mathrm{Im}\,z|^{n}.$$

Lorsque $m\to+\infty$, $c_{m,k}\to1$ pour chaque $k\le n$, donc $R_m(z)$, somme de $n+1$ termes, tend vers $\Gamma(P)(z)$. À la limite,

$$|\Gamma(P)(z)|\ge|a_n|\,\gamma_n\,|\mathrm{Im}\,z|^{n}.$$

Si $z$ n'est pas réel, le membre de droite est strictement positif, donc $\Gamma(P)(z)\neq0$ : toutes les racines de $\Gamma(P)$ sont réelles. Ceci valant pour tout polynôme $P$ à racines toutes réelles, la suite $(\gamma_n)$ est multiplicative au sens de Polya-Schur.

### Q28
#### Solution

$R:=\Gamma((1+X)^{k+1})=\sum_{j=0}^{k+1}\binom{k+1}{j}\gamma_jX^j$ est à racines toutes réelles et de degré $k+1$ (car $\gamma_{k+1}>0$). Appliquons Q6 à l'indice $k$, avec les coefficients $a_j=\binom{k+1}{j}\gamma_j$ :

$$\Bigl(\binom{k+1}{k}\gamma_k\Bigr)^{2}\ge \binom{k+1}{k-1}\gamma_{k-1}\cdot\binom{k+1}{k+1}\gamma_{k+1}\cdot\frac{\binom{k+1}{k}^{2}}{\binom{k+1}{k-1}\binom{k+1}{k+1}}.$$

Or $\binom{k+1}{k}=k+1$, $\binom{k+1}{k-1}=\frac{k(k+1)}{2}$ et $\frac{\binom{k+1}{k}^{2}}{\binom{k+1}{k-1}}=\frac{2(k+1)}{k}$, donc

$$(k+1)^{2}\gamma_k^{2}\ge (k+1)^{2}\gamma_{k-1}\gamma_{k+1},$$

d'où

$$\boxed{\gamma_k^{2}\ge\gamma_{k-1}\gamma_{k+1}\quad(k\ge1)}$$

La suite $(\gamma_n)$ est donc log-concave.

### Q29
#### Solution

La suite est strictement positive et log-concave, donc $\dfrac{\gamma_k^{2}}{\gamma_{k-1}\gamma_{k+1}}\ge1$, c'est-à-dire $\dfrac{\gamma_{k+1}}{\gamma_k}\le\dfrac{\gamma_k}{\gamma_{k-1}}$ : les rapports $r_k=\dfrac{\gamma_{k+1}}{\gamma_k}$, pour $k\ge0$, forment une suite décroissante. Ils sont donc tous majorés par $M=r_0=\dfrac{\gamma_1}{\gamma_0}$, d'où, pour tout $n\ge0$,

$$\gamma_n=\gamma_0\,r_0r_1\cdots r_{n-1}\le\gamma_0M^{n}.$$

Pour $|x|<\dfrac1M$, on a $|\gamma_nx^n|\le\gamma_0(M|x|)^n$, terme général d'une série géométrique convergente. Par comparaison, la série entière $\sum_{n\ge0}\gamma_nx^{n}$ converge absolument pour $|x|<\dfrac1M$ : son rayon de convergence est $\ge\dfrac1M>0$.

### Q30
#### Solution

D'après Q29, $\gamma_n\le AB^{n}$ pour tout $n$, avec $A=\gamma_0$ et $B=M$. Alors

$$\sum_{n\ge0}\frac{|\gamma_nx^{n}|}{n!}\le A\sum_{n\ge0}\frac{(B|x|)^{n}}{n!}=Ae^{B|x|}$$

pour tout $x\in\mathbb R$ : la série entière $F(X)=\sum_{n\ge0}\gamma_n\dfrac{X^{n}}{n!}$ a un rayon de convergence infini.

Posons $P_n(X)=\Gamma\bigl((1+X/n)^{n}\bigr)=\sum_{k=0}^{n}\binom{n}{k}\gamma_k\dfrac{X^{k}}{n^{k}}$. D'après Q26, $Q_n(X)=\Gamma((1+X)^n)$ a toutes ses racines réelles négatives, donc $P_n(X)=Q_n(X/n)$ aussi. De plus

$$P_n(X)=\sum_{k=0}^{n}\frac{\gamma_k}{k!}\,c_{n,k}\,X^{k},$$

où $c_{n,k}=\prod_{j=1}^{k-1}\Bigl(1-\dfrac{j}{n}\Bigr)$ vérifie $0<c_{n,k}\le1$ pour $k\le n$ (calcul de Q27). Tout intervalle fermé borné étant inclus dans un segment $[-R,R]$, il suffit d'établir la convergence uniforme sur $[-R,R]$, où $R>0$ est fixé. Pour $|x|\le R$,

$$|P_n(x)-F(x)|\le\sum_{k=0}^{n}\frac{\gamma_k}{k!}(1-c_{n,k})R^{k}+\sum_{k>n}\frac{\gamma_k}{k!}R^{k}.$$

Le second terme, indépendant de $x$, tend vers $0$ (reste d'une série convergente). Pour le premier, on utilise l'inégalité $\prod_j(1-u_j)\ge1-\sum_ju_j$, valable pour des $u_j\in[0,1]$ (récurrence immédiate sur le nombre de facteurs) : elle donne $1-c_{n,k}\le\sum_{j=1}^{k-1}\frac{j}{n}$, c'est-à-dire $1-c_{n,k}\le\frac{k(k-1)}{2n}$. Le premier terme est donc majoré par $\frac{1}{2n}\sum_{k\ge0}\gamma_k\frac{k^{2}R^{k}}{k!}$, où la série converge puisque $\gamma_k\le AB^{k}$ ; il tend vers $0$. Ainsi $P_n\to F$ uniformément sur $[-R,R]$ : $F$ s'obtient comme limite uniforme, sur tout intervalle fermé borné, de polynômes à racines toutes réelles et négatives.

### Q31
#### Solution

Supposons que $F(x)=\sum_{k\ge0}\dfrac{\gamma_k}{k!}x^{k}$ a un rayon de convergence infini et qu'il existe des polynômes $F_m$, à racines toutes réelles et négatives, qui convergent vers $F$ uniformément sur tout segment de $\mathbb R$. Écrivons $F_m(X)=\sum_{k\ge0}b_k^{(m)}X^{k}$ (somme finie) et fixons $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles, avec $a_n\neq0$. Le point délicat est l'étape 2 : la convergence uniforme sur les segments ne donne pas, à elle seule, la convergence des coefficients.

**Étape 1 : les coefficients de $F_m$ sont positifs.** Comme $F_m(0)\to F(0)=\gamma_0>0$, on a $F_m(0)>0$ pour $m$ assez grand, ce que l'on suppose désormais. Les racines de $F_m$ sont alors strictement négatives : en les notant $-\rho_1,\dots,-\rho_d$ avec $\rho_i>0$,

$$F_m(X)=F_m(0)\prod_{i=1}^{d}\Bigl(1+\frac{X}{\rho_i}\Bigr).$$

En développant ce produit, $b_k^{(m)}\ge0$ pour tout $k$.

**Étape 2 : $b_k^{(m)}\to\gamma_k/k!$ pour tout $k$.** La suite $(F_m(2))_m$ converge, donc elle est majorée par une constante $C$. Les coefficients étant positifs, $b_j^{(m)}2^{j}\le F_m(2)$, donc $b_j^{(m)}\le C\,2^{-j}$ pour tous $j$ et $m$.

Raisonnons par récurrence forte sur $k$ : supposons $b_j^{(m)}\to\gamma_j/j!$ pour tout $j<k$ (rien à supposer si $k=0$). Pour $x\in\,]0,1]$, posons

$$\begin{aligned}D_m(x)&=\frac{1}{x^{k}}\Bigl(F_m(x)-\sum_{j<k}b_j^{(m)}x^{j}\Bigr),\\D(x)&=\frac{1}{x^{k}}\Bigl(F(x)-\sum_{j<k}\frac{\gamma_j}{j!}x^{j}\Bigr).\end{aligned}$$

On a $D_m(x)-b_k^{(m)}=\sum_{j>k}b_j^{(m)}x^{j-k}$. Comme $x^{j-k}\le x$ pour $j>k$, et comme $\sum_{j>k}2^{-j}\le1$,

$$0\le D_m(x)-b_k^{(m)}\le Cx.$$

De même, $D(x)-\dfrac{\gamma_k}{k!}=\sum_{j>k}\dfrac{\gamma_j}{j!}x^{j-k}$, d'où

$$0\le D(x)-\frac{\gamma_k}{k!}\le F(1)\,x.$$

Enfin, à $x$ fixé, $D_m(x)\to D(x)$ quand $m\to+\infty$, par convergence de $F_m(x)$ vers $F(x)$ et par hypothèse de récurrence. Soit $\varepsilon>0$. Fixons $x\in\,]0,1]$ tel que $(C+F(1))\,x\le\varepsilon$, puis $m_0$ tel que $|D_m(x)-D(x)|\le\varepsilon$ pour $m\ge m_0$. Pour $m\ge m_0$, l'inégalité triangulaire donne

$$\Bigl|b_k^{(m)}-\frac{\gamma_k}{k!}\Bigr|\le Cx+|D_m(x)-D(x)|+F(1)\,x\le2\varepsilon.$$

Donc $b_k^{(m)}\to\gamma_k/k!$, ce qui achève la récurrence.

**Étape 3 : conclusion.** Le théorème 1, appliqué à $P$ et à $F_m$ (dont les racines sont toutes négatives, donc de même signe), montre que

$$P\circ F_m(X)=\sum_{k=0}^{n}a_k\,b_k^{(m)}\,k!\,X^{k}$$

est à racines toutes réelles (les termes d'indice $k>\deg F_m$ sont nuls). D'après l'étape 2, son coefficient de $X^k$ tend vers $a_k\gamma_k$. En particulier, pour $m$ assez grand, ce polynôme est de degré $n$, de coefficient dominant $a_nb_n^{(m)}n!\neq0$. La minoration établie en Q27 donne, pour tout $z\in\mathbb C$,

$$|P\circ F_m(z)|\ge|a_n|\,b_n^{(m)}\,n!\,|\mathrm{Im}\,z|^{n},$$

puis, en faisant tendre $m$ vers $+\infty$,

$$|\Gamma(P)(z)|\ge|a_n|\,\gamma_n\,|\mathrm{Im}\,z|^{n}.$$

Ainsi $\Gamma(P)$ ne s'annule en aucun $z$ non réel : il est à racines toutes réelles. Ceci valant pour tout polynôme $P$ à racines toutes réelles, la suite $(\gamma_n)$ est multiplicative au sens de Polya-Schur.

## Bilan

- **Stabilité des polynômes à racines toutes réelles** : théorème de Rolle avec multiplicités (Q4), polynôme réciproque $X^nP(1/X)$ (Q5), opérateur $D-\beta$ via $e^{\beta x}D(e^{-\beta x}\cdot)$ et limite en $\pm\infty$ (Q7), d'où $Q(D)P$ (Q8). L'ultra log-concavité des coefficients s'obtient en poussant la dérivation jusqu'au degré 2 et en écrivant le discriminant (Q6).
- **Log-concavité des suites** : la suite binomiale est strictement log-concave (Q1) ; ultra log-concave $\Rightarrow$ log-concave (Q2) ; strictement positive + log-concave $\Rightarrow$ unimodale, via la décroissance des rapports successifs (Q3).
- **Exemples** : théorème spectral et racine carrée symétrique (Q9–Q10) ; valeurs propres de $AB$ réelles, car toute valeur propre non nulle de $AB$ est valeur propre de la matrice symétrique $CBC$ (Q11) ; produit scalaire $\int_0^{+\infty}PQe^{-x}\,dx$ et polynômes de Laguerre, à racines toutes réelles simples (Q12–Q14, argument du signe constant) ; fonctions génératrices de Bernoulli (Q15) et réciproque : coefficients $\ge0$, racines toutes réelles, $P(1)=1$ $\Rightarrow$ loi d'une somme de Bernoulli indépendantes (Q16).
- **Hermite-Sylvester** : Vandermonde sur les racines distinctes (Q17) ; forme quadratique $q=\sum s_{i+j-2}x_ix_j$ (Q18) ; équivalence « $P$ à racines toutes réelles $\iff q\ge0$ » (Q19–Q21), par indépendance des formes réelles $\phi_\ell,\mathrm{Re}\,\psi_j,\mathrm{Im}\,\psi_j$ et choix d'un vecteur annulant toutes ces formes sauf une.
- **Polya-Schur** : $\Gamma(P)=XP'$ pour $\gamma_n=n$ (Q22) ; suites décalées via $\Gamma(X^kP)=X^k\Gamma_k(P)$ (Q23) ; après un premier zéro, une suite multiplicative non nulle est nulle (Q24 : Q6, discriminant, relation entre coefficients et racines rappelée par l'énoncé) ; une suite multiplicative sans zéro est de signe constant ou alternée (Q25). Théorème, pour une suite strictement positive : multiplicative $\iff$ tous les $Q_n=\sum\gamma_k\binom{n}{k}X^k$ sont à racines toutes réelles et négatives (Q26–Q27, théorème de Schur puis passage à la limite dans la minoration $|S(z)|\ge|c|\,|\mathrm{Im}\,z|^{d}$). On en tire la log-concavité (Q28), le rayon strictement positif de $\sum\gamma_nx^n$ (Q29), et le rayon infini de $\sum\gamma_nx^n/n!$, limite uniforme sur tout segment de polynômes à racines toutes réelles et négatives (Q30). La réciproque (Q31) repose sur la positivité des coefficients de ces polynômes, qui donne la convergence des coefficients.
