# Mines-Ponts PSI — Maths 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/366575bd187bc06d50dd4fd913a71de8c6c4ca8a#diff-913b07d58cb1164e106c16cdf00b5824b2b93051fe6ebf3e6264b3d64a15ec82) |

## Présentation du sujet

Épreuve de Mathématiques I du concours Mines-Ponts, filière PSI, session 2015 (durée 3 heures, calculatrice et ordinateur interdits). Le sujet est un problème de **méthode de Stein** en cinq parties et 22 questions :

- **Partie I — Préliminaires (Q1–Q3)** : la suite $p_n^{(\lambda)} = e^{-\lambda}\lambda^n/n!$ (loi de Poisson de paramètre $\lambda$), l'espace $\mathcal{P}$ des lois de probabilité sur $\mathbb{N}$ muni de la distance $\operatorname{dist}(P,Q) = \sup_{A\subset\mathbb{N}}|P(A)-Q(A)|$, et la convergence des séries $\sum f(n)p_n$ pour $f$ bornée ;
- **Partie II — Caractérisation (Q4–Q6)** : la loi de Poisson $P_\lambda$ est caractérisée par l'identité de Stein $\sum_{n\ge0}\lambda f(n+1)p_n^{(\lambda)} = \sum_{n\ge0} n f(n)p_n^{(\lambda)}$ pour toute $f$ bornée ;
- **Partie III — Résolution de l'équation de Stein (Q7–Q9)** : étude de $S_h = \{f : \lambda f(n+1)-nf(n) = \tilde h(n)\}$, formules explicites (3) et (4), bornitude des solutions ;
- **Partie IV — Propriété de Lipschitz (Q10–Q18)** : pour $f\in S_h$, $\sup_{n\ge1}|\Delta f(n)| \le \frac{1-e^{-\lambda}}{\lambda}(\sup h - \inf h)$, d'abord pour $h=\mathbb{1}_{\{m\}}$ ;
- **Partie V — Application probabiliste (Q19–Q22)** : si $S = \sum_{k=1}^n X_k$ avec $X_k$ indépendantes de Bernoulli de paramètres $r_k$ et $\lambda = \sum_{k=1}^n r_k$, alors $\operatorname{dist}(\operatorname{loi}(S), P_\lambda) \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$ (approximation poissonienne d'une somme de Bernoulli).

Notions mobilisées : séries (série exponentielle, changements d'indice, sommations par paquets), probabilités discrètes (loi de Poisson, Bernoulli, indépendance, espérance). Les difficultés sont les manipulations d'indices des parties III et IV.

On fixe $\lambda>0$ et une fonction bornée $h:\mathbb{N}\to\mathbb{R}$. On note $\tilde h(n)=h(n)-\sum_{k=0}^{+\infty}h(k)p_k^{(\lambda)}$.

## Partie I — Préliminaires

### Q1
#### Solution
La série $\sum_{n\ge0} c\lambda^n/n!$ est la série exponentielle : elle converge et vaut $c\,e^{\lambda}$. L'appartenance à $\mathcal{P}$ exige $c\lambda^n/n! \ge 0$ pour tout $n$ (donc $c\ge0$) et une somme égale à 1 :

$$c\,e^{\lambda} = 1$$

$$\boxed{c = e^{-\lambda}}$$

Cette valeur est strictement positive et vérifie donc les deux conditions.

### Q2
#### Solution
Notons $P=(1-p,p,0,\dots)$ et $Q=(1-q,q,0,\dots)$. Pour $A\subset\mathbb{N}$, seuls les éléments $0$ et $1$ peuvent contribuer à $P(A)-Q(A)$ ; selon $A$ on obtient l'une des valeurs $0$, $(1-p)-(1-q)=q-p$, $p-q$, $(1-p+p)-(1-q+q)=0$. Le supremum est donc atteint pour $A=\{0\}$ ou $A=\{1\}$ :

$$\boxed{\operatorname{dist}(P,Q) = |p-q|}$$

### Q3
#### Solution
Soit $M$ un réel tel que $|f(n)|\le M$ pour tout $n$ ($f$ est bornée). Alors

$$\sum_{n=0}^{+\infty}|f(n)|p_n \le M\sum_{n=0}^{+\infty}p_n = M < +\infty$$

La série $\sum f(n)p_n$ est absolument convergente, donc convergente.

## Partie II — Caractérisation

On note $P_\lambda = (p_n^{(\lambda)})_{n\ge0}$ avec $p_n^{(\lambda)} = e^{-\lambda}\frac{\lambda^n}{n!}$ (Q1).

### Q4
#### Solution
On a $\sum_{n\ge1} n\frac{\lambda^n}{n!} = \lambda\sum_{n\ge1}\frac{\lambda^{n-1}}{(n-1)!} = \lambda e^{\lambda}$. Avec $|f|\le M$ :

$$\sum_{n=0}^{+\infty}\bigl|n f(n)p_n^{(\lambda)}\bigr| \le M e^{-\lambda}\sum_{n=0}^{+\infty}n\frac{\lambda^n}{n!} = M\lambda < +\infty$$

La série de terme général $n f(n)p_n^{(\lambda)}$ converge absolument.

### Q5
#### Solution
Pour tout $n\ge0$ :

$$\lambda p_n^{(\lambda)} = (n+1)p_{n+1}^{(\lambda)}$$

En effet $\lambda p_n^{(\lambda)} = e^{-\lambda}\frac{\lambda^{n+1}}{n!} = (n+1)\,e^{-\lambda}\frac{\lambda^{n+1}}{(n+1)!}$. Donc

$$\sum_{n=0}^{+\infty}\lambda f(n+1)p_n^{(\lambda)} = \sum_{n=0}^{+\infty}(n+1)f(n+1)p_{n+1}^{(\lambda)}$$

Par le changement d'indice $m=n+1$ (justifié par la convergence absolue, Q4) :

$$\sum_{n=0}^{+\infty}\lambda f(n+1)p_n^{(\lambda)} = \sum_{m=1}^{+\infty}m f(m)p_m^{(\lambda)} = \sum_{m=0}^{+\infty}m f(m)p_m^{(\lambda)}$$

puisque le terme d'indice $m=0$ est nul. C'est l'identité (1).

### Q6
#### Solution
Appliquons l'hypothèse à $f=\mathbb{1}_{\{k\}}$ pour $k\ge1$ (fonction bornée). Le membre de gauche vaut $\lambda q_{k-1}$ et le membre de droite $k q_k$ :

$$\lambda q_{k-1} = k q_k \qquad (k\ge1)$$

Par récurrence, $q_k = \frac{\lambda^k}{k!}q_0$ pour tout $k\ge0$. La condition $\sum_{k\ge0}q_k = 1$ donne $q_0 e^{\lambda} = 1$, soit $q_0 = e^{-\lambda}$. Finalement :

$$\boxed{q_k = e^{-\lambda}\frac{\lambda^k}{k!} = p_k^{(\lambda)} \text{ pour tout } k,\ \text{soit } Q = P_\lambda}$$

## Partie III — Résolution de l'équation de Stein

### Q7
#### Solution
L'équation (2) s'écrit, pour $n\ge0$, $f(n+1) = \frac{n}{\lambda}f(n) + \frac{\tilde h(n)}{\lambda}$. En $n=0$, elle donne $\lambda f(1) = \tilde h(0)$ (le terme $0\cdot f(0)$ est nul) : $f(1)$ est imposée et $f(0)$ est **libre**. Pour $n\ge1$, la récurrence détermine $f(n+1)$ de manière unique à partir de $f(n)$. Ainsi, à chaque choix de $f(0)\in\mathbb{R}$ correspond une unique solution de (2) : $S_h$ est en bijection avec $\mathbb{R}$, donc possède une infinité d'éléments.

Vérifions (3). Posons $g(0)=0$ et, pour $n\ge1$,

$$g(n) = \frac{(n-1)!}{\lambda^n}\sum_{k=0}^{n-1}\tilde h(k)\frac{\lambda^k}{k!}$$

Alors $\lambda g(1) = \tilde h(0)$ et, pour $n\ge1$ :

$$\lambda g(n+1) = \frac{n!}{\lambda^n}\sum_{k=0}^{n}\tilde h(k)\frac{\lambda^k}{k!} = n\,g(n) + \tilde h(n)$$

Donc $g$ satisfait (2) pour tout $n\ge0$. Si $f\in S_h$, la fonction $u = f-g$ vérifie $u(1)=0$ et $\lambda u(n+1) = nu(n)$ pour $n\ge1$, d'où $u(n)=0$ pour tout $n\ge1$ par récurrence. Ainsi tout $f\in S_h$ vérifie, pour $n\ge1$ :

$$\boxed{f(n) = \frac{(n-1)!}{\lambda^n}\sum_{k=0}^{n-1}\tilde h(k)\frac{\lambda^k}{k!}}$$

### Q8
#### Solution
Par définition, $\tilde h(k) = h(k) - \sum_{j=0}^{+\infty}h(j)p_j^{(\lambda)}$. Comme $|h|\le\|h\|_\infty$ et $\sum_j p_j^{(\lambda)} = 1$ :

$$\sum_{k=0}^{+\infty}\tilde h(k)p_k^{(\lambda)} = \sum_k h(k)p_k^{(\lambda)} - \Bigl(\sum_j h(j)p_j^{(\lambda)}\Bigr)\sum_k p_k^{(\lambda)} = 0$$

Donc $\sum_{k=0}^{+\infty}\tilde h(k)\frac{\lambda^k}{k!} = e^{\lambda}\cdot 0 = 0$. En retranchant cette somme nulle à (3) :

$$\boxed{f(n) = -\frac{(n-1)!}{\lambda^n}\sum_{k=n}^{+\infty}\tilde h(k)\frac{\lambda^k}{k!} \qquad (n\ge1)}$$

### Q9
#### Solution
Soit $M = \|h\|_\infty$ ; alors $|\tilde h|\le 2M$. Par (4), pour $n\ge1$ :

$$|f(n)| \le 2M\,u_n, \qquad u_n := \frac{(n-1)!}{\lambda^n}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}$$

Or $\frac{(n-1)!}{\lambda^n}\frac{\lambda^{n+i}}{(n+i)!} = \frac{\lambda^i}{n(n+1)\cdots(n+i)}$, donc

$$u_n = \sum_{i=0}^{+\infty}\frac{\lambda^i}{n(n+1)\cdots(n+i)} \le \sum_{i=0}^{+\infty}\frac{\lambda^i}{n^{i+1}} = \frac{1}{n-\lambda} \qquad (n>\lambda)$$

Ainsi $u_n\to0$ quand $n\to+\infty$ : la suite $(u_n)_{n\ge1}$ est bornée. Il existe donc $C<+\infty$ telle que $|f(n)|\le C$ pour tout $n\ge1$, et $f(0)$ est un réel fixé : **toute fonction $f\in S_h$ est bornée**.

## Partie IV — Propriété de Lipschitz

On note $\Delta f(n) = f(n+1)-f(n)$, $p_m := p_m^{(\lambda)}$, $S_j = \sum_{k=0}^j\frac{\lambda^k}{k!}$ et $T_j = \sum_{k=j}^{+\infty}\frac{\lambda^k}{k!}$. Pour $h=\mathbb{1}_{\{m\}}$, on a $\tilde h(k) = \mathbb{1}_{\{m\}}(k) - p_m$.

### Q10
#### Solution
Pour $1\le n\le m$ et $0\le k\le n-1$, on a $k<m$ donc $\tilde h(k) = -p_m$. Par (3) :

$$\boxed{f_m(n) = -\frac{(n-1)!}{\lambda^n}\,p_m\sum_{k=0}^{n-1}\frac{\lambda^k}{k!} = -\frac{(n-1)!}{\lambda^n}\,p_m S_{n-1}}$$

### Q11
#### Solution
Pour $n>m\ge0$ et $k\ge n$, on a $k\ne m$ donc $\tilde h(k)=-p_m$. Par (4) :

$$\boxed{f_m(n) = \frac{(n-1)!}{\lambda^n}\,p_m\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!} = \frac{(n-1)!}{\lambda^n}\,p_m T_n > 0}$$

**Signe de $f_m(n)$ pour $n\ge1$** : $f_m(n)<0$ si $1\le n\le m$ (Q10) et $f_m(n)>0$ si $n>m$ (Q11).

### Q12
#### Solution
- **Cas $1\le n<m$.** Q10 appliqué en $n$ et en $n+1$ (on a $n+1\le m$) donne

$$\Delta f_m(n) = -\frac{(n-1)!}{\lambda^{n+1}}p_m\,(nS_n-\lambda S_{n-1})$$

Posons $v_n = nS_n-\lambda S_{n-1} = (n-\lambda)S_{n-1}+\frac{\lambda^n}{(n-1)!}$. On a $v_1=1$ et, en isolant le dernier terme de chaque somme,

$$
\begin{aligned}
v_{n+1}-v_n
&=S_n+(n+1)\frac{\lambda^{n+1}}{(n+1)!}-\lambda\frac{\lambda^n}{n!}\\
&=S_n>0.
\end{aligned}
$$

Donc $v_n\ge1$ pour tout $n\ge1$. Ainsi $\Delta f_m(n)<0$.

- **Cas $n>m\ge0$.** Q11 appliqué en $n$ et en $n+1$ donne

$$\Delta f_m(n) = \frac{(n-1)!}{\lambda^{n+1}}p_m\,(nT_{n+1}-\lambda T_n)$$

Or $\lambda T_n = \sum_{j=n+1}^{+\infty}j\frac{\lambda^j}{j!} > n\sum_{j=n+1}^{+\infty}\frac{\lambda^j}{j!} = nT_{n+1}$. Ainsi $\Delta f_m(n)<0$.

Conclusion : **$\Delta f_m$ est négative sur $\mathbb{N}\setminus\{0,m\}$**.

### Q13
#### Solution
Pour $m=0$, l'équation (2) en $n=0$ donne $\lambda f_0(1) = 1-p_0 = 1-e^{-\lambda}$. Ainsi

$$\boxed{\Delta f_0(0) = \frac{1-e^{-\lambda}}{\lambda}-f_0(0)}$$

L'énoncé laisse $f_0(0)$ libre (Q7). L'identité demandée $\Delta f_0(0)=(1-e^{-\lambda})/\lambda$ est donc vraie **si et seulement si $f_0(0)=0$**. Seuls les indices $n\ge1$ interviennent en Q14.

Pour $m\ge1$, Q10 en $n=m$ et Q11 en $n=m+1$ donnent

$$f_m(m) = -\frac{(m-1)!}{\lambda^m}p_m S_{m-1}, \qquad f_m(m+1) = \frac{m!}{\lambda^{m+1}}p_m T_{m+1}$$

Comme $p_m = e^{-\lambda}\frac{\lambda^m}{m!}$, on a $\frac{(m-1)!}{\lambda^m}p_m = \frac{e^{-\lambda}}{m}$ et $\frac{m!}{\lambda^{m+1}}p_m = \frac{e^{-\lambda}}{\lambda}$. Il vient :

$$\Delta f_m(m) = \frac{e^{-\lambda}}{\lambda}T_{m+1} + \frac{e^{-\lambda}}{m}S_{m-1}$$

En décalant l'indice dans $\lambda S_{m-1}$, on obtient bien, pour $m\ge1$,

$$\boxed{\Delta f_m(m) = \frac{e^{-\lambda}}{\lambda}\left(\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}+\sum_{k=1}^m\frac{k}{m}\frac{\lambda^k}{k!}\right)>0}$$

### Q14
#### Solution
Montrons que pour tout $n\ge1$, $|\Delta f_m(n)|\le\frac{1-e^{-\lambda}}{\lambda}$.

- **Cas $n>m$.** Alors $f_m(n),f_m(n+1)>0$ et $\Delta f_m(n)<0$ (Q12), donc $|\Delta f_m(n)| = f_m(n)-f_m(n+1)\le f_m(n)$. De plus $f_m$ décroît sur $\{n>m\}$ car $\frac{f_m(n+1)}{f_m(n)} = \frac{nT_{n+1}}{\lambda T_n}<1$ (Q12). Donc

$$|\Delta f_m(n)|\le f_m(m+1) = \frac{e^{-\lambda}}{\lambda}T_{m+1}\le\frac{e^{-\lambda}}{\lambda}(e^{\lambda}-1) = \frac{1-e^{-\lambda}}{\lambda}$$

- **Cas $1\le n<m$.** Alors $f_m(n),f_m(n+1)<0$ et $\Delta f_m(n)<0$, donc $|\Delta f_m(n)| = |f_m(n+1)|-|f_m(n)|\le|f_m(n+1)|$. De plus $|f_m|$ croît sur $\{1,\dots,m\}$ car $\frac{|f_m(n+1)|}{|f_m(n)|} = \frac{nS_n}{\lambda S_{n-1}}>1$ (c'est $v_n>0$, Q12). Donc $|\Delta f_m(n)|\le|f_m(m)| = \frac{e^{-\lambda}}{m}S_{m-1}$. Or

$$\lambda e^{-\lambda}S_{m-1} = \sum_{k=0}^{m-1}(k+1)p_{k+1} = \sum_{j=1}^m jp_j \le m\sum_{j=1}^m p_j \le m(1-e^{-\lambda})$$

donc $\frac{e^{-\lambda}}{m}S_{m-1}\le\frac{1-e^{-\lambda}}{\lambda}$.
- **Cas $n=m\ge1$.** Par Q13, $\Delta f_m(m) = \frac{e^{-\lambda}}{\lambda}\bigl(T_{m+1}+\frac{\lambda}{m}S_{m-1}\bigr)$, et

$$\frac{\lambda}{m}S_{m-1} = \frac1m\sum_{k=1}^m k\frac{\lambda^k}{k!}\le\sum_{k=1}^m\frac{\lambda^k}{k!}$$

(car $k\le m$ dans la somme). Donc $T_{m+1}+\frac{\lambda}{m}S_{m-1}\le\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}+\sum_{k=1}^m\frac{\lambda^k}{k!} = e^{\lambda}-1$, d'où $\Delta f_m(m)\le\frac{1-e^{-\lambda}}{\lambda}$.

$$\boxed{\sup_{n\ge1}\Delta f_m(n)\le\sup_{n\ge1}|\Delta f_m(n)| \le \frac{1-e^{-\lambda}}{\lambda}}$$

### Q15
#### Solution
On désigne par $h^+$ la fonction $h_+=h-\inf h$ de l'énoncé. Notons $C_h = \sum_{k\ge0}h(k)p_k^{(\lambda)}$, de sorte que $\tilde h = h - C_h$. Alors $C_{h^+} = C_h - \inf h$ et

$$\widetilde{h^+}(n) = h^+(n) - C_{h^+} = h(n) - \inf h - C_h + \inf h = \tilde h(n)$$

L'équation (2) définissant $S_{h^+}$ est donc la même que celle définissant $S_h$ :

$$\boxed{S_h = S_{h^+}}$$

### Q16
#### Solution
Montrons d'abord que pour $n\ge1$ et tout $m\ge0$ (en notant $p_j = p_j^{(\lambda)}$) :

$$|f_m(n)|\le\frac{p_m}{np_n}$$

Si $1\le n\le m$, Q10 donne $|f_m(n)| = \frac{(n-1)!}{\lambda^n}p_mS_{n-1}\le\frac{(n-1)!e^{\lambda}}{\lambda^n}p_m = \frac{p_m}{np_n}$ (car $S_{n-1}\le e^{\lambda}$ et $np_n = e^{-\lambda}\lambda^n/(n-1)!$). Si $n>m$, Q11 donne $f_m(n) = \frac{(n-1)!}{\lambda^n}p_mT_n\le\frac{p_m}{np_n}$. Alors, comme $0\le h^+(m)\le\sup h-\inf h$, on obtient

$$
\begin{aligned}
\sum_{m=0}^{+\infty}h^+(m)|f_m(n)|
&\le \frac{1}{np_n}\sum_{m=0}^{+\infty}h^+(m)p_m\\
&\le \frac{\sup h-\inf h}{np_n}<+\infty.
\end{aligned}
$$

La série $\sum_m h^+(m)f_m(n)$ converge (absolument) pour tout $n\ge1$.

### Q17
#### Solution
Définissons $f(0) = 0$ (choix arbitraire) et $f(n) = \sum_{m=0}^{+\infty}h^+(m)f_m(n)$ pour $n\ge1$. Sommons les équations (2) des $f_m$ pondérées par $h^+(m)$.

Pour $n\ge1$, Q16 assure la convergence absolue aux rangs $n$ et $n+1$. Pour $n=0$, chaque terme $nf_m(n)$ est nul et Q16 au rang $1$ suffit. Dans les deux cas, on obtient

$$
\begin{aligned}
\lambda f(n+1)-nf(n)
&=\sum_{m=0}^{+\infty}h^+(m)\bigl(\mathbb{1}_{\{m\}}(n)-p_m\bigr)\\
&=h^+(n)-\sum_m h^+(m)p_m\\
&=\widetilde{h^+}(n).
\end{aligned}
$$

Or $\widetilde{h^+} = \tilde h$ (Q15). L'équation (2) est satisfaite pour tout $n\ge0$ (en $n=0$, elle ne fait pas intervenir $f(0)$) :

$$\boxed{f\in S_h}$$

### Q18
#### Solution
D'après Q7, toutes les solutions de $S_h$ coïncident sur les entiers strictement positifs. On peut donc utiliser celle de Q17 pour calculer $\Delta f(n)$ pour tout $n\ge1$.

Par Q16 aux rangs $n$ et $n+1$, on a $\Delta f(n) = \sum_m h^+(m)\Delta f_m(n)$. Par Q12, $\Delta f_m(n)\le0$ pour $m\ne n$. Comme $h^+\ge0$, tous les termes d'indice $m\ne n$ sont négatifs ou nuls. Ainsi

$$\Delta f(n) \le h^+(n)\Delta f_n(n)$$

Par Q13, $\Delta f_n(n)>0$, et par Q14, $\Delta f_n(n)\le\frac{1-e^{-\lambda}}{\lambda}$. Comme $h^+(n)\le\sup h^+ = \sup h - \inf h$ :

$$\Delta f(n) \le \frac{1-e^{-\lambda}}{\lambda}\Bigl(\sup h-\inf h\Bigr)$$

Appliquons ce résultat à $-f$ et à $h^- = h_- = \sup h - h$. On a $\widetilde{h^-} = -\tilde h$, donc $-f\in S_{h^-}$. Comme $\inf h^-=0$ et $\sup h^-=\sup h-\inf h$, il vient

$$-\Delta f(n) \le \frac{1-e^{-\lambda}}{\lambda}\Bigl(\sup h-\inf h\Bigr)$$

En réunissant ces deux bornes puis en prenant le supremum sur $n\ge1$, on obtient l'inégalité (5).

$$\boxed{\sup_{n\ge1}|\Delta f(n)| \le \frac{1-e^{-\lambda}}{\lambda}\Bigl(\sup_{k\in\mathbb{N}}h(k)-\inf_{k\in\mathbb{N}}h(k)\Bigr)}$$

## Partie V — Application probabiliste

### Q19
#### Solution
On a $S = W_k+X_k$ avec $X_k\in\{0,1\}$. Sur $\{X_k=0\}$, $X_kf(S)=0=X_kf(W_k+1)$ ; sur $\{X_k=1\}$, $S=W_k+1$ donc $X_kf(S)=f(W_k+1)=X_kf(W_k+1)$. D'où l'égalité ponctuelle

$$X_kf(S) = X_kf(W_k+1)$$

L'événement $\{W_k=j\}$ est la réunion disjointe des configurations des autres variables dont la somme vaut $j$. Par indépendance mutuelle, chacune de ces configurations est indépendante de $\{X_k=x\}$ pour $x\in\{0,1\}$. En sommant les probabilités, on obtient

$$P(W_k=j,X_k=x)=P(W_k=j)P(X_k=x).$$

Ainsi, $f(W_k)$ et $X_k$ sont indépendantes et bornées, d'où

$$\mathbb{E}[f(W_k)X_k] = \mathbb{E}[f(W_k)]\,\mathbb{E}[X_k] = r_k\,\mathbb{E}[f(W_k)]$$

### Q20
#### Solution
D'une part $Sf(S) = \sum_{k=1}^n X_kf(S)$, donc par Q19 :

$$\mathbb{E}[Sf(S)] = \sum_{k=1}^n\mathbb{E}[X_kf(W_k+1)] = \sum_{k=1}^n r_k\mathbb{E}[f(W_k+1)]$$

D'autre part, ponctuellement, $f(S+1) = X_kf(W_k+2)+(1-X_k)f(W_k+1)$ ; par indépendance de $X_k$ et $W_k$ :

$$r_k\mathbb{E}[f(S+1)] = r_k^2\mathbb{E}[f(W_k+2)] + r_k(1-r_k)\mathbb{E}[f(W_k+1)]$$

En sommant sur $k$ et en retranchant, il vient

$$\mathbb{E}[\lambda f(S+1)-Sf(S)] = \sum_{k=1}^n r_k^2\bigl(\mathbb{E}[f(W_k+2)]-\mathbb{E}[f(W_k+1)]\bigr)$$

et par Q19, $r_k^2\mathbb{E}[f(W_k+2)-f(W_k+1)] = r_k\mathbb{E}[X_k(f(W_k+2)-f(W_k+1))]$, d'où

$$\boxed{\mathbb{E}[\lambda f(S+1)-Sf(S)] = \sum_{k=1}^n r_k\,\mathbb{E}\bigl[X_k(f(W_k+2)-f(W_k+1))\bigr]}$$

### Q21
#### Solution
Soit $A\subset\mathbb{N}$ et $f_A\in S_{\mathbb{1}_A}$ (bornée d'après Q9). L'équation (2) évaluée en $n=S$ donne ponctuellement

$$\lambda f_A(S+1)-Sf_A(S) = \mathbb{1}_A(S)-P_\lambda(A)$$

En prenant l'espérance :

$$\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)] = P(S\in A)-P_\lambda(A)$$

Par définition de $\operatorname{dist}$ :

$$\boxed{\operatorname{dist}(\operatorname{loi}(S),P_\lambda) = \sup_{A\subset\mathbb{N}}\bigl|\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]\bigr|}$$

### Q22
#### Solution
Par Q21 et Q20 appliquées à $f_A\in S_{\mathbb{1}_A}$ :

$$\bigl|\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]\bigr| \le \sum_{k=1}^n r_k\,\mathbb{E}\bigl[X_k\,|\Delta f_A(W_k+1)|\bigr]$$

Comme $W_k+1\ge1$ et que (5) appliquée à $h=\mathbb{1}_A$ (fonction bornée, d'oscillation $\le1$) donne $|\Delta f_A(j)|\le\frac{1-e^{-\lambda}}{\lambda}$ pour tout $j\ge1$ :

$$\bigl|\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]\bigr| \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k\mathbb{E}[X_k] = \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$$

$$\boxed{\operatorname{dist}(\operatorname{loi}(S),P_\lambda) \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2}$$

## Bilan

- **Identité de Stein pour la loi de Poisson** : $\lambda p_n^{(\lambda)} = (n+1)p_{n+1}^{(\lambda)}$, d'où $\sum\lambda f(n+1)p_n^{(\lambda)} = \sum nf(n)p_n^{(\lambda)}$ pour toute $f$ bornée ; réciproquement, cette identité caractérise $P_\lambda$ (Q6 : $q_k = \frac{\lambda}{k}q_{k-1}$, puis normalisation).
- **Équation de Stein** : $\lambda f(n+1)-nf(n) = \tilde h(n)$ admet une infinité de solutions, paramétrées par $f(0)$ ; formules explicites (3) et (4), la seconde utilisant $\sum_k \tilde h(k)p_k^{(\lambda)} = 0$ ; toute solution est bornée (Q9).
- **Propriété de Lipschitz** : pour $f\in S_h$, $\sup_{n\ge1}|\Delta f(n)|\le\frac{1-e^{-\lambda}}{\lambda}\operatorname{osc}(h)$ (Q18 et (5)) ; le cas $h=\mathbb{1}_{\{m\}}$ se traite par les signes de $f_m$ et $\Delta f_m$ (Q10–Q14). Pour $m\ge1$ le pic $\Delta f_m(m)$ vaut $\frac{e^{-\lambda}}{\lambda}T_{m+1}+\frac{e^{-\lambda}}{m}S_{m-1}$.
- **Application** : distance entre la loi d'une somme de Bernoulli indépendantes et la loi de Poisson $P_\lambda$, bornée par $\frac{1-e^{-\lambda}}{\lambda}\sum r_k^2$ (Q22) — méthode de Chen–Stein.
- **Précautions** : convergence absolue avant tout changement d'indice ou sommation par paquets ; la constante $\frac{1-e^{-\lambda}}{\lambda}$ provient des queues de la série exponentielle.
