# Mines-Ponts PC — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2021 (durée 3 heures, calculatrice et tout dispositif électronique interdits). Le problème, « Polynômes à racines toutes réelles », comporte 31 questions réparties en six sections :

- **Log-concavité des suites** (Q1–Q3) : log-concavité, log-concavité ultra, unimodalité ;
- **Polynômes réels à racines toutes réelles** (Q4–Q8) : stabilité par dérivation, polynôme réciproque, opérateur différentiel $Q(D)$ (théorème de Rolle, comportement en $\pm\infty$) ;
- **Quelques exemples** (Q9–Q16) : matrices symétriques et racine carrée (théorème spectral, Q9–Q11), polynômes de Laguerre (produit scalaire $\int_0^{+\infty} PQe^{-x}\,dx$, Q12–Q14), sommes de variables de Bernoulli (fonctions génératrices, Q15–Q16) ;
- **Théorème de Hermite-Sylvester** (Q17–Q21) : formes de Vandermonde, forme quadratique $q(x)=\sum s_{i+j-2}x_ix_j$, caractérisation des polynômes à racines toutes réelles ;
- **Suite multiplicative de Polya-Schur** (Q22–Q25) : lemmes sur les suites multiplicatives (zéros, signe) ;
- **Théorème de Polya-Schur** (Q26–Q31) : caractérisation des suites strictement positives multiplicatives, via le théorème de composition de Schur admis (théorème 1) et des passages à la limite.

Notions mobilisées : théorème de Rolle et multiplicités, discriminant d'un trinôme, théorème spectral, orthonormalisation de Gram-Schmidt, fonctions génératrices, matrices de Vandermonde, formes quadratiques réelles, sommes de Newton, séries entières, continuité des racines (limite de polynômes à racines toutes réelles de degré borné).

**Limite de la source** : le texte fourni est une extraction OCR imparfaite (quelques indices/exposants dégradés, notamment Q17 et Q29–Q30) ; il ne comporte aucune figure. Les lectures retenues sont signalées dans la revue.

## Log-concavité des suites

### Q1
#### Solution

Soit $1\le j\le n-1$. Par définition des coefficients binomiaux,

$$\frac{\binom{n}{j}^{2}}{\binom{n}{j-1}\binom{n}{j+1}}=\frac{(j+1)(n-j+1)}{j(n-j)}.$$

Or

$$(j+1)(n-j+1)-j(n-j)=n+1>0,$$

donc le rapport ci-dessus est strictement supérieur à $1$, d'où

$$\boxed{\binom{n}{j}^{2}>\binom{n}{j-1}\binom{n}{j+1}\quad(1\le j\le n-1)}$$

: la suite binomiale est log-concave (même strictement).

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

: la suite $(a_k)$ est unimodulaire.

## Polynômes réels à racines toutes réelles

### Q4
#### Solution

Notons $\alpha_1<\dots<\alpha_r$ les racines distinctes de $P$, de multiplicités $m_1,\dots,m_r$, avec $\sum_{i=1}^r m_i=n$. Si $m_i\ge2$, $\alpha_i$ est racine de $P'$ de multiplicité $m_i-1$ ; d'autre part, d'après le théorème de Rolle, $P'$ admet au moins une racine dans chaque intervalle $]\alpha_i,\alpha_{i+1}[$. Au total, $P'$ admet au moins

$$\sum_{i=1}^{r}(m_i-1)+(r-1)=n-1$$

racines réelles, comptées avec multiplicité. Comme $\deg P'=n-1$, toutes les racines de $P'$ sont réelles.

### Q5
#### Solution

$Q(X)=X^nP(1/X)=\sum_{j=0}^{n}a_jX^{n-j}$ est un polynôme. Soit $m$ la multiplicité de $0$ comme racine de $P$ ($m=0$ si $a_0\neq0$) et écrivons $P(X)=X^mR(X)$ avec $R(0)\neq0$, $\deg R=n-m$. Alors

$$Q(X)=X^{n-m}R(1/X),$$

donc $\deg Q=n-m$ (en particulier $\deg Q=n$ si $P(0)\neq0$). Les racines de $Q$ sont $0$, de multiplicité $n-m$, et les $\dfrac{1}{\beta}$ pour $\beta$ racine non nulle de $P$, avec les mêmes multiplicités : elles sont toutes réelles. Ainsi $Q$ est un polynôme à racines toutes réelles.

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

: la suite $(a_k)_{k=0,\dots,n}$ est ultra log-concave.

### Q7
#### Solution

On a $D\bigl(e^{-\alpha x}P(x)\bigr)=e^{-\alpha x}\bigl(P'(x)-\alpha P(x)\bigr)$, donc

$$e^{\alpha x}D\bigl(e^{-\alpha x}P(x)\bigr)=P'(x)-\alpha P(x)=:R(x),$$

polynôme de degré $n$ si $\alpha\neq0$, et $n-1$ si $\alpha=0$. Montrons que $R$ est à racines toutes réelles. Posons $f(x)=e^{-\alpha x}P(x)$ : $f$ a les mêmes racines que $P$, avec les mêmes multiplicités, et $f'(x)=e^{-\alpha x}R(x)$ ; les racines de $R$ sont donc celles de $f'$.

Notons $\alpha_1\le\dots\le\alpha_n$ les racines de $P$ comptées avec multiplicité. Comme en Q4, le théorème de Rolle fournit au moins $n-1$ racines réelles de $f'$. Si $\alpha=0$, $\deg R=n-1$ et c'est terminé. Si $\alpha\neq0$, $\deg R=n$ et il manque une racine : supposons $\alpha>0$. Alors $f(x)\to0$ quand $x\to+\infty$ (croissance comparée) et $f(\alpha_n)=0$. Lemme de Rolle « à l'infini » : si $g$ est continue sur $[a,+\infty[$, dérivable sur $]a,+\infty[$, avec $g(a)=\lim_{x\to+\infty}g(x)=0$, alors $g'$ s'annule en un point de $]a,+\infty[$ (si $g$ n'est pas identiquement nulle, choisir $b>a$ avec $g(b)\neq0$, par exemple $g(b)>0$, puis $M>b$ avec $g(M)<g(b)$ ; le maximum de $g$ sur $[a,M]$ est atteint en un point intérieur $c$, et $g'(c)=0$). Il existe donc $c>\alpha_n$ tel que $f'(c)=0$. Si $\alpha<0$, le même argument en $-\infty$ fournit $c<\alpha_1$ avec $f'(c)=0$. Dans les deux cas, $R$ admet $n$ racines réelles, donc toutes ses racines sont réelles.

### Q8
#### Solution

$Q$ étant à racines toutes réelles, écrivons $Q(X)=c\prod_{j=1}^{m}(X-\beta_j)$ avec $c\in\mathbb R^*$ et $\beta_j\in\mathbb R$. Alors

$$Q(D)P=c\prod_{j=1}^{m}(D-\beta_j)\,P.$$

D'après Q7, si $R$ est un polynôme à racines toutes réelles, $(D-\beta)R=R'-\beta R=e^{\beta x}D\bigl(e^{-\beta x}R\bigr)$ l'est aussi, quel que soit $\beta\in\mathbb R$. Par récurrence sur le nombre de facteurs, $Q(D)P$ est à racines toutes réelles.

## Quelques exemples

### Q9
#### Solution

Le théorème spectral assure que $A$ symétrique réelle est diagonalisable dans une base orthonormée : il existe $P\in O(n)$ et $\lambda_1,\dots,\lambda_n\in\mathbb R$ telles que $A=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}$. Alors

$$\chi_A(X)=\prod_{i=1}^{n}(X-\lambda_i)$$

est scindé sur $\mathbb R$ : toutes les racines de $\chi_A$ sont réelles.

### Q10
#### Solution

Avec les notations de Q9, les $\lambda_i$ sont $>0$. Posons

$$C=P\,\mathrm{diag}\bigl(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n}\bigr)\,P^{-1}.$$

$C$ est symétrique réelle, et

$$C^2=P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^{-1}=A.$$

### Q11
#### Solution

D'après Q10, $A=C^2$ avec $C$ symétrique réelle inversible (ses valeurs propres $\sqrt{\lambda_i}$ sont strictement positives). Alors

$$C^{-1}(AB)C=C^{-1}C^{2}BC=CBC,$$

donc $AB$ est semblable à la matrice symétrique réelle $CBC$. Les valeurs propres de $AB$ sont celles de $CBC$, qui sont toutes réelles.

### Q12
#### Solution

$\phi$ est clairement bilinéaire et symétrique. Pour $P,Q\in\mathbb R[X]$, la fonction $x\mapsto P(x)Q(x)e^{-x}$ est continue sur $[0,+\infty[$ et dominée au voisinage de $+\infty$ par $Me^{-x/2}$ (croissance comparée), donc intégrable sur $[0,+\infty[$ : $\phi(P,Q)$ est bien défini.

Si $P\neq0$, la fonction $x\mapsto P(x)^2e^{-x}$ est continue, positive sur $[0,+\infty[$ sauf en un nombre fini de points, donc

$$\phi(P,P)=\int_0^{+\infty}P(x)^2e^{-x}\,dx>0.$$

Ainsi $\phi$ est définie positive : c'est un produit scalaire sur $\mathbb R[X]$.

### Q13
#### Solution

La famille $(1,X,X^2,\dots)$ est libre dans l'espace préhilbertien $(\mathbb R[X],\phi)$ (degrés échelonnés). Le procédé d'orthonormalisation de Gram-Schmidt fournit une famille orthonormée $(L_i)_{i\in\mathbb N}$ telle que $\mathrm{Vect}(L_0,\dots,L_i)=\mathrm{Vect}(1,X,\dots,X^i)$ pour tout $i$ ; en particulier $\deg L_i=i$ et $\phi(L_i,L_j)=\delta_{i,j}$ pour tous $i,j$.

### Q14
#### Solution

Pour $k<n$, $X^k\in\mathrm{Vect}(L_0,\dots,L_k)$, donc $\phi(L_n,X^k)=0$ : $L_n$ est orthogonale à tout polynôme de degré $<n$.

Notons $\alpha_1<\dots<\alpha_p$ les racines réelles de $L_n$ en lesquelles $L_n$ change de signe (racines de multiplicité impaire). Si $p<n$, posons $R(X)=\prod_{i=1}^{p}(X-\alpha_i)$, de degré $p<n$ : on a $\phi(L_n,R)=0$. Mais $L_nR$ garde un signe constant sur $\mathbb R$ (chaque changement de signe de $L_n$ est compensé par celui de $R$) et n'est pas identiquement nul ; la fonction $x\mapsto L_n(x)R(x)e^{-x}$ est donc de signe constant sur $[0,+\infty[$ et strictement non nulle sur un intervalle de $[0,+\infty[$, d'où $\int_0^{+\infty}L_n(x)R(x)e^{-x}\,dx\neq0$, contradiction. Donc $p=n$ : $L_n$ a $n$ racines réelles distinctes, donc toutes ses racines sont réelles (et simples).

### Q15
#### Solution

$P(X)=\mathbb E\bigl[X^{B}\bigr]$ est la fonction génératrice de $B=\sum_{i=1}^nB_i$. Par indépendance des $B_i$,

$$P(X)=\prod_{i=1}^{n}\mathbb E\bigl[X^{B_i}\bigr]=\prod_{i=1}^{n}\bigl((1-b_i)+b_iX\bigr).$$

Chaque facteur est un polynôme réel de degré $\le1$ : $P$ est un produit de polynômes de degré $1$, donc toutes ses racines sont réelles.

### Q16
#### Solution

Pour $x>0$, $P(x)=\sum_{k=0}^n p_kx^k>0$ (coefficients $\ge0$, non tous nuls puisque $P(1)=1$) : $P$ n'a pas de racine strictement positive. Ses racines étant toutes réelles, elles sont toutes $\le0$. Écrivons

$$P(X)=p_n\prod_{j=1}^{n}(X-\alpha_j),\qquad \alpha_j\le0.$$

Pour chaque $j$, posons $b_j=\dfrac{1}{1-\alpha_j}\in(0,1]$ (avec $b_j=1\iff\alpha_j=0$). On a $(1-b_j)+b_jX=b_j(X-\alpha_j)$, et comme $P(1)=p_n\prod_{j=1}^{n}(1-\alpha_j)=1$,

$$\prod_{j=1}^{n}b_j=\frac{1}{\prod_{j=1}^{n}(1-\alpha_j)}=p_n.$$

Donc

$$P(X)=\prod_{j=1}^{n}\bigl((1-b_j)+b_jX\bigr).$$

Chaque facteur est la fonction génératrice d'une variable de Bernoulli de paramètre $b_j\in(0,1]$. Si les $B_j\sim\mathcal B(b_j)$ sont indépendantes, la fonction génératrice de $\sum_{j=1}^nB_j$ est le produit des fonctions génératrices, c'est-à-dire $P$ ; ainsi

$$\boxed{p_k=\mathbb P\Bigl(\sum_{j=1}^{n}B_j=k\Bigr)\quad\text{pour tout }k=0,\dots,n.}$$

## Théorème de Hermite-Sylvester

(Les formes se lisent $\phi_k(x_1,\dots,x_n)=\sum_{i=1}^{n}x_i\alpha_k^{\,i-1}$, $\psi_k(x)=\sum_{i=1}^{n}x_i\beta_k^{\,i-1}$, $\bar\psi_k(x)=\sum_{i=1}^{n}x_i\bar\beta_k^{\,i-1}$ : l'exposant $i-1$ porte sur la racine d'indice fixé $k$.)

### Q17
#### Solution

Les $r+2s$ nombres $\alpha_1,\dots,\alpha_r,\beta_1,\dots,\beta_s,\bar\beta_1,\dots,\bar\beta_s$ sont deux à deux distincts. Une combinaison linéaire nulle des formes s'écrit, pour tout $x=(x_1,\dots,x_n)\in\mathbb C^n$,

$$\sum_{
\ell=1}^{r}c_\ell\sum_{i=1}^{n}x_i\alpha_\ell^{\,i-1}+\sum_{j=1}^{s}\Bigl(u_j\sum_{i=1}^{n}x_i\beta_j^{\,i-1}+v_j\sum_{i=1}^{n}x_i\bar\beta_j^{\,i-1}\Bigr)=0.$$

En ne retenant que les $r+2s$ premières coordonnées $x_1,\dots,x_{r+2s}$, la matrice du système est la matrice de Vandermonde $(\lambda^{i-1})$, où $\lambda$ parcourt les $r+2s$ racines distinctes et $i$ va de $1$ à $r+2s$ ; son déterminant $\prod_{\lambda<\lambda'}(\lambda'-\lambda)$ est non nul. Tous les coefficients $c_\ell,u_j,v_j$ sont donc nuls : la famille $(\phi_1,\dots,\phi_r,\psi_1,\bar\psi_1,\dots,\psi_s,\bar\psi_s)$ est libre.

### Q18
#### Solution

En développant $s_{i+j-2}=\sum_{\ell=1}^{r}m_\ell\alpha_\ell^{\,i+j-2}+\sum_{j=1}^{s}n_j\bigl(\beta_j^{\,i+j-2}+\bar\beta_j^{\,i+j-2}\bigr)$ et en utilisant $\sum_{i,i'=1}^{n}x_ix_{i'}\lambda^{i+i'-2}=\bigl(\sum_{i=1}^{n}x_i\lambda^{i-1}\bigr)^2$, on obtient

$$q(x)=\sum_{i,i'=1}^{n}s_{i+i'-2}x_ix_{i'}=\sum_{
\ell=1}^{r}m_\ell\Bigl(\sum_{i=1}^{n}x_i\alpha_\ell^{\,i-1}\Bigr)^{2}+\sum_{j=1}^{s}n_j\Bigl[\Bigl(\sum_{i=1}^{n}x_i\beta_j^{\,i-1}\Bigr)^{2}+\Bigl(\sum_{i=1}^{n}x_i\bar\beta_j^{\,i-1}\Bigr)^{2}\Bigr],$$

soit

$$\boxed{q(x)=\sum_{\ell=1}^{r}m_\ell\,\phi_\ell(x)^{2}+\sum_{j=1}^{s}n_j\bigl(\psi_j(x)^{2}+\bar\psi_j(x)^{2}\bigr).}$$

### Q19
#### Solution

Si $P$ est à racines toutes réelles, alors $s=0$ et, pour $x\in\mathbb R^n$,

$$q(x)=\sum_{\ell=1}^{r}m_\ell\phi_\ell(x)^{2},$$

où chaque $\phi_\ell(x)=\sum_{i=1}^{n}x_i\alpha_\ell^{\,i-1}$ est réel. Donc

$$\boxed{q(x)\ge0\quad\text{pour tout }x\in\mathbb R^n.}$$

### Q20
#### Solution

Supposons $r<n$ et soit une combinaison linéaire réelle nulle sur $\mathbb R^n$ :

$$\sum_{\ell=1}^{r}a_\ell\phi_\ell+\sum_{j=1}^{s}\bigl(b_j\,\mathrm{Re}\,\psi_j+c_j\,\mathrm{Im}\,\psi_j\bigr)=0\quad\text{sur }\mathbb R^n,$$

avec $a_\ell,b_j,c_j\in\mathbb R$. Comme $b\,\mathrm{Re}\,\psi+c\,\mathrm{Im}\,\psi=\dfrac{b-ic}{2}\psi+\dfrac{b+ic}{2}\bar\psi$, la forme linéaire complexe

$$L=\sum_{\ell=1}^{r}a_\ell\phi_\ell+\sum_{j=1}^{s}\bigl(u_j\psi_j+v_j\bar\psi_j\bigr)$$

s'annule sur $\mathbb R^n$, donc sur $\mathbb C^n$ tout entier (tout $z\in\mathbb C^n$ s'écrit $z=x+iy$ avec $x,y\in\mathbb R^n$, et $L(z)=L(x)+iL(y)=0$). D'après Q17, $L=0$ entraîne $a_\ell=0$, $u_j=v_j=0$, donc $b_j=c_j=0$. Les formes $\phi_1,\dots,\phi_r,\mathrm{Re}\,\psi_1,\mathrm{Im}\,\psi_1,\dots,\mathrm{Re}\,\psi_s,\mathrm{Im}\,\psi_s$ sont donc $\mathbb R$-linéairement indépendantes.

### Q21
#### Solution

($\Rightarrow$) C'est Q19.

($\Leftarrow$) Supposons $q\ge0$ sur $\mathbb R^n$ et montrons que $P$ est à racines toutes réelles. Sinon $s\ge1$, et comme $\sum m_\ell+2\sum n_j=n$ avec $m_\ell,n_j\ge1$, on a $r+2s\le n$. Les $r+2s$ formes réelles indépendantes de Q20 définissent une application linéaire surjective $x\mapsto(f_1(x),\dots,f_{r+2s}(x))$ de $\mathbb R^n$ sur $\mathbb R^{r+2s}$. Il existe donc $x\in\mathbb R^n$ tel que $\phi_\ell(x)=0$ pour tout $\ell$, $\mathrm{Re}\,\psi_1(x)=0$, $\mathrm{Im}\,\psi_1(x)=1$, et $\mathrm{Re}\,\psi_j(x)=\mathrm{Im}\,\psi_j(x)=0$ pour $j\ge2$. Pour ce $x$, avec l'identité $\psi^2+\bar\psi^2=2(\mathrm{Re}\,\psi)^2-2(\mathrm{Im}\,\psi)^2$ et la formule de Q18 :

$$q(x)=2n_1\bigl((\mathrm{Re}\,\psi_1(x))^{2}-(\mathrm{Im}\,\psi_1(x))^{2}\bigr)=-2n_1<0,$$

ce qui contredit $q\ge0$. Donc $s=0$ : toutes les racines de $P$ sont réelles. On a bien l'équivalence

$$\boxed{P\text{ à racines toutes réelles}\iff q\ge0\text{ sur }\mathbb R^n.}$$

## Suite multiplicative de Polya-Schur

### Q22
#### Solution

Si $\gamma_n=n$, alors pour $P=\sum_{k=0}^{n}a_kX^k$,

$$\Gamma(P)=\sum_{k=0}^{n}a_k\,k\,X^{k}=XP'(X).$$

Si $P$ est à racines toutes réelles, $P'$ l'est aussi (Q4), donc $XP'$ l'est encore (multiplication par $X$, qui ajoute la racine $0$) : la suite $(n)_{n\ge0}$ est multiplicative au sens de Polya-Schur.

### Q23
#### Solution

Soit $\Gamma_k$ l'opérateur associé à la suite décalée $(\gamma_{k+j})_{j\ge0}$. Pour $P=\sum_{j\ge0}a_jX^j$,

$$\Gamma(X^{k}P)=\sum_{j\ge0}a_j\gamma_{j+k}X^{j+k}=X^{k}\,\Gamma_k(P).$$

Si $P$ est à racines toutes réelles, $X^kP$ l'est aussi, donc $\Gamma(X^kP)$ l'est encore (multiplicativité de $(\gamma_n)$), et $X^k$ divise ce polynôme ; le quotient $\Gamma_k(P)$ est à son tour à racines toutes réelles. La suite $(\gamma_n)_{n\ge k}$ est donc multiplicative.

### Q24
#### Solution

Supposons $\gamma_k=0$ et $\gamma_{k-1}\neq0$ avec $k>0$. La suite étant non nulle et multiplicative, $\Gamma$ envoie tout polynôme à racines toutes réelles sur un tel polynôme.

**Étape 1 : $\gamma_{k+1}=0$.** Si $\gamma_{k+1}=0$, c'est acquis ; sinon $R:=\Gamma((1+X)^{k+1})=\sum_{j=0}^{k+1}\binom{k+1}{j}\gamma_jX^j$ est de degré $k+1$ et à racines toutes réelles. La question 6 (log-concavité ultra des coefficients) appliquée à l'indice $k$, où le coefficient $a_k=\binom{k+1}{k}\gamma_k$ est nul, donne

$$0=a_k^{2}\ge a_{k-1}a_{k+1}\,\frac{\binom{k+1}{k}^{2}}{\binom{k+1}{k-1}\binom{k+1}{k+1}}=\binom{k+1}{k-1}\gamma_{k-1}\gamma_{k+1}\,(k+1)^{2},$$

donc $\gamma_{k-1}\gamma_{k+1}\le0$. D'autre part, $X^{k+1}-X^{k-1}=X^{k-1}(X^2-1)$ est à racines toutes réelles, donc

$$\Gamma(X^{k+1}-X^{k-1})=X^{k-1}\bigl(\gamma_{k+1}X^{2}-\gamma_{k-1}\bigr)$$

l'est aussi ; le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$ est donc à racines toutes réelles, de discriminant $4\gamma_{k+1}\gamma_{k-1}\ge0$, d'où $\gamma_{k-1}\gamma_{k+1}\ge0$. On conclut $\gamma_{k-1}\gamma_{k+1}=0$, et comme $\gamma_{k-1}\neq0$ :

$$\boxed{\gamma_{k+1}=0.}$$

**Étape 2 : récurrence.** Montrons que $\gamma_m=0$ pour tout $m\ge k+2$. Supposons $\gamma_j=0$ pour tout $k\le j\le m-1$. Le polynôme

$$\Gamma((1+X)^{m})=\sum_{j=0}^{m}\binom{m}{j}\gamma_jX^j=\sum_{j=0}^{k-1}\binom{m}{j}\gamma_jX^{j}+\gamma_mX^{m}$$

est à racines toutes réelles. Si $\gamma_m\neq0$, il est de degré $m$ ; notons $r_1,\dots,r_m$ ses racines (toutes réelles). Les coefficients de $X^{m-1}$ et de $X^{m-2}$ sont nuls car $\gamma_{m-1}=\gamma_{m-2}=0$ ; par les relations entre coefficients et racines (sommes de Newton),

$$\sum_{i=1}^{m}r_i=0,\qquad \sum_{i<i'}r_ir_{i'}=0,$$

d'où $\sum_{i=1}^{m}r_i^{2}=\bigl(\sum_i r_i\bigr)^{2}-2\sum_{i<i'}r_ir_{i'}=0$ : toutes les $r_i$ sont nulles, et $\Gamma((1+X)^m)=\gamma_mX^m$, ce qui contredit le coefficient non nul $\binom{m}{k-1}\gamma_{k-1}$ de $X^{k-1}$. Donc $\gamma_m=0$. Par récurrence,

$$\boxed{\gamma_m=0\quad\text{pour tout }m\ge k.}$$

### Q25
#### Solution

La suite ne s'annule jamais. Pour tout $k\ge1$, $X^{k+1}-X^{k-1}$ est à racines toutes réelles, donc $\Gamma(X^{k+1}-X^{k-1})=X^{k-1}(\gamma_{k+1}X^2-\gamma_{k-1})$ l'est aussi ; comme $\gamma_{k+1}\neq0$, le trinôme $\gamma_{k+1}X^2-\gamma_{k-1}$ est de degré 2 à racines toutes réelles, de discriminant

$$4\gamma_{k+1}\gamma_{k-1}\ge0.$$

Les deux facteurs étant non nuls, $\gamma_{k+1}\gamma_{k-1}>0$ : $\gamma_{k+1}$ et $\gamma_{k-1}$ sont de même signe. Ainsi tous les termes d'indices de même parité sont de même signe (signe de $\gamma_0$ pour les indices pairs, signe de $\gamma_1$ pour les indices impairs). La suite est donc de signe constant si $\gamma_0\gamma_1>0$, et alternée si $\gamma_0\gamma_1<0$.

## Théorème de Polya-Schur

On conserve ici l'hypothèse introduite en Q26 : $(\gamma_n)_{n\ge0}$ est strictement positive et multiplicative.

### Q26
#### Solution

$Q_n(X)=\sum_{k=0}^{n}\gamma_k\binom{n}{k}X^{k}=\Gamma((1+X)^{n})$. Le polynôme $(1+X)^n$ est à racines toutes réelles (racine $-1$, de multiplicité $n$), donc $Q_n$ l'est aussi. Comme $\gamma_n>0$, $\deg Q_n=n$. Enfin tous les coefficients de $Q_n$ sont strictement positifs, donc $Q_n(x)>0$ pour tout $x\ge0$ : $Q_n$ n'a aucune racine $\ge0$. Ses $n$ racines, toutes réelles, sont donc strictement négatives :

$$\boxed{\text{les racines de }Q_n\text{ sont toutes réelles et négatives.}}$$

### Q27
#### Solution

Réciproquement, supposons que pour tout $n$, $Q_n(X)=\sum_{k=0}^{n}\gamma_k\binom{n}{k}X^k$ a toutes ses racines réelles et négatives. Fixons un polynôme $P=\sum_{k=0}^{n}a_kX^k$ à racines toutes réelles. Pour $m\ge n$, posons $P_m(X)=Q_m(X/m)$ ; les racines de $P_m$ sont celles de $Q_m$ divisées par $m>0$, donc toutes réelles et négatives. De plus

$$P_m(X)=\sum_{k=0}^{m}\frac{\gamma_k}{k!}\,c_{m,k}\,X^{k},\qquad c_{m,k}=\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{m}\Bigr)\in(0,1].$$

Appliquons le théorème 1 (composition de Schur) à $P$ et à $P_m$ (dont les racines sont toutes de même signe) :

$$R_m(X):=P\circ P_m(X)=\sum_{k=0}^{n}a_k\gamma_k\,c_{m,k}\,X^{k}$$

est à racines toutes réelles. Lorsque $m\to+\infty$, $c_{m,k}\to1$ pour chaque $k$ fixé, donc $R_m$ tend coefficient par coefficient vers $\Gamma(P)=\sum_{k=0}^{n}a_k\gamma_kX^k$ ; les degrés restent $\le n$, et une limite de polynômes à racines toutes réelles de degré borné est à racines toutes réelles (continuité des racines). Ainsi $\Gamma(P)$ est à racines toutes réelles. Ceci valant pour tout polynôme $P$ à racines toutes réelles, la suite $(\gamma_n)$ est multiplicative au sens de Polya-Schur.

### Q28
#### Solution

$R:=\Gamma((1+X)^{k+1})=\sum_{j=0}^{k+1}\binom{k+1}{j}\gamma_jX^j$ est à racines toutes réelles et de degré $k+1$ (car $\gamma_{k+1}>0$). Appliquons Q6 à l'indice $k$, avec les coefficients $a_j=\binom{k+1}{j}\gamma_j$ :

$$\Bigl(\binom{k+1}{k}\gamma_k\Bigr)^{2}\ge \binom{k+1}{k-1}\gamma_{k-1}\cdot\binom{k+1}{k+1}\gamma_{k+1}\cdot\frac{\binom{k+1}{k}^{2}}{\binom{k+1}{k-1}\binom{k+1}{k+1}}.$$

Or $\binom{k+1}{k}=k+1$, $\binom{k+1}{k-1}=\frac{k(k+1)}{2}$ et $\frac{\binom{k+1}{k}^{2}}{\binom{k+1}{k-1}}=\frac{2(k+1)}{k}$, donc

$$(k+1)^{2}\gamma_k^{2}\ge (k+1)^{2}\gamma_{k-1}\gamma_{k+1},$$

d'où

$$\boxed{\gamma_k^{2}\ge\gamma_{k-1}\gamma_{k+1}\quad(k\ge1)}$$

: la suite $(\gamma_n)$ est log-concave.

### Q29
#### Solution

La suite est strictement positive et log-concave, donc $\dfrac{\gamma_k^{2}}{\gamma_{k-1}\gamma_{k+1}}\ge1$, c'est-à-dire $\dfrac{\gamma_{k+1}}{\gamma_k}\le\dfrac{\gamma_k}{\gamma_{k-1}}$ : les rapports $r_k=\dfrac{\gamma_{k+1}}{\gamma_k}$ forment une suite décroissante. Ils sont donc tous $\le r_1=\dfrac{\gamma_2}{\gamma_1}=:M$, d'où

$$\gamma_n=\gamma_1r_1r_2\cdots r_{n-1}\le\gamma_1M^{n-1}.$$

Par comparaison, la série entière $\sum_{n\ge0}\gamma_nx^{n}$ converge absolument pour $|x|<\dfrac1M$ : son rayon de convergence est $\ge\dfrac1M>0$.

### Q30
#### Solution

D'après Q29, il existe $A,B>0$ avec $\gamma_n\le AB^{n}$. Alors

$$\sum_{n\ge0}\frac{|\gamma_nx^{n}|}{n!}\le A\sum_{n\ge0}\frac{(B|x|)^{n}}{n!}=Ae^{B|x|}$$

pour tout $x\in\mathbb R$ : la série entière $F(X)=\sum_{n\ge0}\gamma_n\dfrac{X^{n}}{n!}$ a un rayon de convergence infini.

Posons $P_n(X)=\Gamma\bigl((1+X/n)^{n}\bigr)=\sum_{k=0}^{n}\binom{n}{k}\gamma_k\dfrac{X^{k}}{n^{k}}$. D'après Q26, $Q_n(X)=\Gamma((1+X)^n)$ a toutes ses racines réelles négatives, donc $P_n(X)=Q_n(X/n)$ aussi. De plus

$$P_n(X)=\sum_{k=0}^{n}\frac{\gamma_k}{k!}\,c_{n,k}\,X^{k},\qquad c_{n,k}=\prod_{j=1}^{k-1}\Bigl(1-\frac{j}{n}\Bigr),$$

avec $0<c_{n,k}\le1$ et $c_{n,k}\to1$ quand $n\to+\infty$. Soit $K$ un compact de $\mathbb R$ et $R=\sup_{x\in K}|x|$. Alors

$$|P_n(x)-F(x)|\le\sum_{k=0}^{n}\frac{\gamma_k}{k!}(1-c_{n,k})R^{k}+\sum_{k>n}\frac{\gamma_k}{k!}R^{k}.$$

Le second terme tend vers $0$ (reste d'une série convergente, uniformément en $x\in K$). Pour le premier, l'inégalité $1-c_{n,k}\le\sum_{j=1}^{k-1}\frac{j}{n}=\frac{k(k-1)}{2n}$ donne la majoration $\frac{1}{2n}\sum_{k\ge0}\gamma_k\frac{k^{2}R^{k}}{k!}$, où la série converge puisque $\gamma_k\le AB^{k}$ ; ce terme tend donc vers $0$. Ainsi $P_n\to F$ uniformément sur $K$ : $F$ s'obtient comme limite uniforme sur tout intervalle fermé borné de polynômes à racines toutes réelles et négatives.

### Q31
#### Solution

Supposons $F(X)=\sum_{n\ge0}\gamma_n\dfrac{X^{n}}{n!}$ de rayon de convergence infini, limite uniforme sur tout compact de polynômes $F_m$ à racines toutes réelles et négatives. Soit $P=\sum_{k=0}^{n}a_kX^k$ un polynôme à racines toutes réelles. Écrivons $F_m(X)=\sum_{k\ge0}b_k^{(m)}X^{k}$ ; la convergence uniforme sur les compacts entraîne, par les inégalités de Cauchy appliquées sur un cercle fixe, $b_k^{(m)}\to\dfrac{\gamma_k}{k!}$ pour chaque $k$.

Pour $m$ assez grand ($
\deg F_m\ge n$), le théorème 1 appliqué à $P$ et à $F_m$ (dont les racines sont toutes négatives, donc de même signe) montre que

$$P\circ F_m(X)=\sum_{k=0}^{n}a_kb_k^{(m)}k!\,X^{k}$$

est à racines toutes réelles. Ces polynômes, de degré $\le n$, tendent coefficient par coefficient vers $\Gamma(P)=\sum_{k=0}^{n}a_k\gamma_kX^{k}$. Une limite de polynômes à racines toutes réelles de degré borné étant à racines toutes réelles, $\Gamma(P)$ est à racines toutes réelles. Ceci valant pour tout polynôme $P$ à racines toutes réelles, la suite $(\gamma_n)$ est multiplicative au sens de Polya-Schur.

## Bilan

- **Stabilité des polynômes à racines toutes réelles** : théorème de Rolle avec multiplicités (Q4), polynôme réciproque $X^nP(1/X)$ (Q5), opérateur $D-\beta$ via $e^{\beta x}D(e^{-\beta x}\cdot)$ et limite en $\pm\infty$ (Q7), d'où $Q(D)P$ (Q8). L'ultra log-concavité des coefficients s'obtient en poussant la dérivation jusqu'au degré 2 et en écrivant le discriminant (Q6).
- **Log-concavité des suites** : la suite binomiale est strictement log-concave (Q1) ; ultra log-concave $\Rightarrow$ log-concave (Q2) ; strictement positive + log-concave $\Rightarrow$ unimodale, via la décroissance des rapports successifs (Q3).
- **Exemples** : théorème spectral et racine carrée symétrique (Q9–Q10) ; valeurs propres de $AB$ réelles par similitude avec la matrice symétrique $CBC$ (Q11) ; produit scalaire $\int_0^{+\infty}PQe^{-x}\,dx$ et polynômes de Laguerre, à racines toutes réelles simples (Q12–Q14, argument du signe constant) ; fonctions génératrices de Bernoulli (Q15) et réciproque : coefficients $\ge0$, racines toutes réelles, $P(1)=1$ $\Rightarrow$ loi d'une somme de Bernoulli indépendantes (Q16).
- **Hermite-Sylvester** : Vandermonde sur les racines distinctes (Q17) ; forme quadratique $q=\sum s_{i+j-2}x_ix_j$ (Q18) ; équivalence « $P$ à racines toutes réelles $\iff q\ge0$ » (Q19–Q21), par indépendance des formes réelles $\phi_\ell,\mathrm{Re}\,\psi_j,\mathrm{Im}\,\psi_j$ et choix d'un vecteur annulant toutes ces formes sauf une.
- **Polya-Schur** : $\Gamma(P)=XP'$ pour $\gamma_n=n$ (Q22) ; suites décalées via $\Gamma(X^kP)=X^k\Gamma_k(P)$ (Q23) ; les zéros d'une suite multiplicative non nulle forment une suite terminale (Q24 : Q6 + discriminant + sommes de Newton) ; une suite multiplicative sans zéro est de signe constant ou alternée (Q25). Théorème : strictement positive + multiplicative $\iff$ $Q_n=\sum\gamma_k\binom{n}{k}X^k$ à racines toutes négatives (Q26–Q27, théorème de Schur et limite de degré borné), d'où log-concavité (Q28), rayon strictement positif de $\sum\gamma_nx^n$ (Q29), et $\sum\gamma_nx^n/n!$ entière, limite uniforme sur les compacts de polynômes à racines toutes réelles et négatives (Q30–Q31).
