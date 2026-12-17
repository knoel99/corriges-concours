# Mines-Ponts PSI — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/064162a896d45ede23266433f6082ae79c4bfba6#diff-015e57da2c44d9476906dde2f4764015d5dd436548c6abfe422fd577da7e1ec3) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2023 : **3 heures, calculatrice et tout dispositif électronique interdits**, 22 questions en trois parties, sur un thème unique — la **distance en variation totale** entre distributions de probabilités sur $\mathbb{N}$, appliquée au nombre de points fixes d'une permutation aléatoire.

- **Partie 1 — Nombre de points fixes d'une permutation (Q1–Q9)** : dénombrement des dérangements, étude de la série entière $\sum \frac{d_n}{n!}x^n$, loi exacte du nombre $X_n$ de points fixes d'une permutation uniforme de $S_n$, puis convergence ponctuelle (Q8) et convergence des fonctions génératrices (Q9) vers la loi de Poisson $\mathcal{P}(1)$.
- **Partie 2 — Convergence en variation totale (Q10–Q15)** : $d_{VT}$ est une distance sur l'ensemble $D_N$ des distributions sur $\mathbb{N}$ (Q10) ; calculs exacts pour deux Bernoulli (Q11) et pour Bernoulli vs Poisson (Q12) ; identité exacte de Q13, majoration de la queue de factorielle (Q14), d'où $d_{VT}(p_{X_n},\pi_1) = O\!\left(\frac{2^n}{(n+1)!}\right) \to 0$ (Q15).
- **Partie 3 — Autres estimations de distances en variation totale (Q16–Q22)** : loi convolée $x*y$ (Q16), $p_{X+Y} = p_X * p_Y$ pour $X,Y$ indépendantes (Q17), inégalité de sous-additivité $d_{VT}(x*y,u*v) \le d_{VT}(x,u)+d_{VT}(y,v)$ (Q18–Q19), théorème de Poisson $d_{VT}(\mathcal{B}(n,\lambda),\pi_{n\lambda}) \le n\lambda^2$ (Q20), convergence $\mathcal{B}(n,\alpha/n) \to \mathcal{P}(\alpha)$ (Q21), continuité lipschitzienne $\lambda \mapsto \pi_\lambda$ (Q22).

Notions mobilisées : dénombrement, séries entières (produit de Cauchy, unicité des coefficients, rayon), séries numériques (série alternée, signe et majoration du reste), probabilités discrètes (lois de Bernoulli, binomiale, de Poisson ; espérance, variance ; fonction génératrice), interversion de sommes infinies (Tonelli, termes positifs). Difficulté croissante : la partie 1 est classique et très guidée ; la partie 2 exige de la rigueur sur les sommes infinies et le signe des restes ; Q15 et Q22 demandent une astuce (somme de coefficients binomiaux ; masse de Dirac).

## Partie 1 — Nombre de points fixes d'une permutation

### Q1
#### Solution

Une permutation $\sigma$ de $[[1,n]]$ est déterminée par le $n$-uplet ordonné $(\sigma(1),\dots,\sigma(n))$ de ses images, images toutes distinctes : $n$ choix pour $\sigma(1)$, $n-1$ pour $\sigma(2)$, etc. Donc

$$\boxed{|S_n| = n!}$$

Le nombre $d_n$ de dérangements vérifie $0 \le d_n \le n!$, donc les coefficients $a_n = \frac{d_n}{n!}$ de la série entière vérifient $|a_n| \le 1$. Une série entière à coefficients bornés a un rayon de convergence au moins $1$ (convergence absolue pour $|x|<1$ par comparaison à $\sum |x|^n$) :

$$\boxed{R \ge 1}$$

### Q2
#### Solution

Soit $k \in [[0,n]]$. Choisir une permutation ayant exactement $k$ points fixes, c'est :

- choisir l'ensemble de ses $k$ points fixes : $\binom{n}{k}$ choix ;
- restreindre $\sigma$ au complémentaire, de cardinal $n-k$ : il faut une bijection de cet ensemble vers lui-même **sans point fixe**, c'est-à-dire un dérangement : $d_{n-k}$ choix.

D'où le nombre cherché :

$$\boxed{\binom{n}{k} d_{n-k}}$$

Par équiprobabilité sur $S_n$, on obtient

$$P_n(X_n = k) = \frac{\binom{n}{k}d_{n-k}}{n!}$$

$$\boxed{P_n(X_n = k) = \frac{d_{n-k}}{k!\,(n-k)!}}$$

### Q3
#### Solution

Posons $a_n = \frac{d_n}{n!}$. Les deux séries convergent absolument pour $|x|<1$ d'après Q1 et le développement de l'exponentielle. Par produit de Cauchy, le coefficient de $x^n$ dans $s(x)e^x$ est

$$\sum_{k=0}^{n} \frac{d_k}{k!}\cdot\frac{1}{(n-k)!} = \frac{1}{n!}\sum_{k=0}^{n}\binom{n}{k}d_k$$

Or, d'après Q2, en classant les permutations de $[[1,n]]$ selon leur nombre de points fixes et en changeant l'indice ($k \mapsto n-k$) :

$$\sum_{k=0}^{n}\binom{n}{k}d_k = n!$$

Pour $n=0$, la même identité résulte de $d_0=1$. Le coefficient de $x^n$ dans $s(x)e^x$ vaut donc $1$, d'où, pour $|x|<1$ :

$$
\begin{aligned}
s(x)e^x &= \sum_{n\ge0} x^n \\
&= \frac{1}{1-x}
\end{aligned}
$$

$$\boxed{\forall x \in ]-1,1[,\quad s(x)e^x = \frac{1}{1-x}}$$

Comme $e^x \ne 0$, on en tire $s(x) = \frac{e^{-x}}{1-x}$ sur $]-1,1[$. Si $R > 1$, $s$ serait continue en $1$, point intérieur de son intervalle de convergence, donc bornée au voisinage de $1$ ; or $s(x) = \frac{e^{-x}}{1-x} \to +\infty$ quand $x \to 1^-$, contradiction. Donc $R \le 1$, et avec Q1 :

$$\boxed{R = 1}$$

### Q4
#### Solution

Écrivons $s(x) = \sum_{n\ge0} a_n x^n$ avec $a_n = \frac{d_n}{n!}$. Sur $]-1,1[$ :

$$(1-x)s(x) = a_0 + \sum_{n\ge1} (a_n - a_{n-1})x^n$$

et

$$e^{-x} = \sum_{n\ge0} \frac{(-1)^n}{n!}x^n$$

D'après Q3, $(1-x)s(x) = e^{-x}$ sur $]-1,1[$ ; par unicité des coefficients d'une série entière :

$$a_0 = 1$$

et, pour tout $n \ge 1$ :

$$a_n - a_{n-1} = \frac{(-1)^n}{n!}$$

Par sommation télescopique ($a_n = a_0 + \sum_{i=1}^n (a_i - a_{i-1})$) :

$$\boxed{\frac{d_n}{n!} = \sum_{i=0}^{n}\frac{(-1)^i}{i!}}$$

### Q5
#### Solution

D'après Q2 :

$$P_n(X_n = k) = \frac{d_{n-k}}{k!\,(n-k)!}$$

et d'après Q4, $\frac{d_{n-k}}{(n-k)!} = \sum_{i=0}^{n-k}\frac{(-1)^i}{i!}$, donc :

$$\boxed{\forall k \in [[0,n]],\quad P_n(X_n = k) = \frac{1}{k!}\sum_{i=0}^{n-k}\frac{(-1)^i}{i!}}$$

### Q6
#### Solution

On convient que $S_0$ contient l'unique permutation de l'ensemble vide. L'ensemble des permutations telles que $\sigma(i) = i$ s'identifie à $S_{n-1}$ (permutations des $n-1$ autres éléments), donc

$$
\begin{aligned}
P_n(U_i = 1) &= \frac{(n-1)!}{n!} \\
&= \frac{1}{n}
\end{aligned}
$$

$$\boxed{U_i \sim \mathcal{B}\!\left(\frac{1}{n}\right)}$$

Si $i \ne j$, les permutations telles que $\sigma(i)=i$ et $\sigma(j)=j$ s'identifient à $S_{n-2}$ :

$$
\begin{aligned}
P_n(U_iU_j = 1) &= P_n(U_i = 1,\ U_j = 1) \\
&= \frac{(n-2)!}{n!} \\
&= \frac{1}{n(n-1)}
\end{aligned}
$$

$$\boxed{i \ne j \ \Longrightarrow\ U_iU_j \sim \mathcal{B}\!\left(\frac{1}{n(n-1)}\right)}$$

### Q7
#### Solution

$X_n(\sigma)$ compte les $i$ tels que $\sigma(i)=i$, donc

$$\boxed{X_n = \sum_{i=1}^{n} U_i}$$

Par linéarité de l'espérance et Q6 :

$$
\begin{aligned}
E(X_n) &= \sum_{i=1}^{n} E(U_i) \\
&= n\cdot\frac{1}{n}
\end{aligned}
$$

$$\boxed{E(X_n) = 1}$$

Pour $n=1$, $X_1=1$ presque sûrement, donc $V(X_1)=0$. Pour $n\ge 2$, on développe le carré en utilisant $U_i^2 = U_i$ et Q6.

$$
\begin{aligned}
E(X_n^2) &= \sum_{i=1}^{n} E(U_i^2) + \sum_{i \ne j} E(U_iU_j) \\
&= 1 + n(n-1)\cdot\frac{1}{n(n-1)} \\
&= 2
\end{aligned}
$$

On en déduit pour $n\ge 2$ que $V(X_n)=E(X_n^2)-E(X_n)^2=2-1=1$. Ainsi

$$\boxed{V(X_n)=\begin{cases}0 & \text{si } n=1,\\ 1 & \text{si } n\ge 2.\end{cases}}$$

### Q8
#### Solution

D'après Q5, pour $k$ fixé et $n \ge k$ :

$$P_n(X_n = k) = \frac{1}{k!}\sum_{i=0}^{n-k}\frac{(-1)^i}{i!}$$

La série $\sum \frac{(-1)^i}{i!}$ converge (série alternée) et sa somme vaut $e^{-1}$, donc

$$\lim_{n\to+\infty} P_n(X_n = k) = \frac{e^{-1}}{k!}$$

$$\boxed{y_k = \frac{e^{-1}}{k!}}$$

On vérifie $\sum_{k\ge0} y_k = e^{-1}\sum_{k\ge0}\frac{1}{k!} = e^{-1}e = 1$, et $P(Y=k) = y_k = e^{-1}\frac{1^k}{k!}$ :

$$\boxed{Y \sim \mathcal{P}(1)}$$

### Q9
#### Solution

Par définition de la fonction génératrice $G_{X_n}(s) = E\!\left(s^{X_n}\right)$, puis Q5 :

$$G_{X_n}(s) = \sum_{k=0}^{n} s^k P_n(X_n = k)$$

$$\boxed{G_{X_n}(s) = \sum_{k=0}^{n} \frac{s^k}{k!}\sum_{i=0}^{n-k}\frac{(-1)^i}{i!}}$$

Soit $s \in \mathbb{R}$. Pour $k$ fixé, $P_n(X_n = k) \to y_k = \frac{e^{-1}}{k!}$ (Q8). De plus, les sommes partielles $a_m = \sum_{i=0}^{m}\frac{(-1)^i}{i!}$ de la série alternée $\sum \frac{(-1)^i}{i!}$ (termes décroissants en valeur absolue) vérifient $|a_m| \le 1$ pour tout $m$, donc

$$\left|s^k P_n(X_n = k)\right| \le \frac{|s|^k}{k!}$$

et $\sum_{k\ge0} \frac{|s|^k}{k!} = e^{|s|} < +\infty$.

Pour justifier le passage à la limite, fixons un entier $K\ge 0$. Comme $P_n(X_n=k)=0$ pour $k>n$ et $y_k=e^{-1}/k!$, on a

$$
\left|G_{X_n}(s)-\sum_{k\ge0}y_k s^k\right|
\le \sum_{k=0}^{K}|s|^k\left|P_n(X_n=k)-y_k\right|
+2\sum_{k>K}\frac{|s|^k}{k!}.
$$

On peut rendre le second terme arbitrairement petit en choisissant $K$ assez grand, puis le premier en faisant tendre $n$ vers l'infini à $K$ fixé (Q8). Ainsi

$$
\begin{aligned}
\lim_{n\to+\infty} G_{X_n}(s) &= \sum_{k=0}^{+\infty} y_k s^k \\
&= e^{-1}\sum_{k=0}^{+\infty}\frac{s^k}{k!} \\
&= e^{-1}e^{s}
\end{aligned}
$$

Or $G_Y(s) = E(s^Y) = e^{s-1}$, donc :

$$\boxed{\forall s \in \mathbb{R},\quad \lim_{n\to+\infty} G_{X_n}(s) = G_Y(s)}$$

avec $G_Y(s) = e^{s-1}$.

## Partie 2 — Convergence en variation totale

### Q10
#### Solution

Positivité : évidente. Majorant : par inégalité triangulaire,

$$
\begin{aligned}
2d_{VT}(x,y) &= \sum_{k\ge0}|x(k)-y(k)| \\
&\le \sum_{k\ge0}x(k) + \sum_{k\ge0}y(k) \\
&= 2
\end{aligned}
$$

donc

$$\boxed{0 \le d_{VT}(x,y) \le 1}$$

Si $d_{VT}(x,y) = 0$, alors $\sum_k |x(k)-y(k)| = 0$, donc $x(k) = y(k)$ pour tout $k$, i.e. $x = y$ ; la réciproque est immédiate :

$$\boxed{d_{VT}(x,y) = 0 \iff x = y}$$

Symétrie, terme à terme ($|x(k)-y(k)| = |y(k)-x(k)|$) :

$$\boxed{d_{VT}(y,x) = d_{VT}(x,y)}$$

Inégalité triangulaire, terme à terme :

$$
\begin{aligned}
2d_{VT}(x,z) &= \sum_{k\ge0}|x(k)-z(k)| \\
&\le \sum_{k\ge0}\bigl(|x(k)-y(k)| + |y(k)-z(k)|\bigr) \\
&= 2d_{VT}(x,y) + 2d_{VT}(y,z)
\end{aligned}
$$

$$\boxed{d_{VT}(x,z) \le d_{VT}(x,y) + d_{VT}(y,z)}$$

### Q11
#### Solution

$p_X = (1-\lambda,\ \lambda,\ 0,\ 0,\dots)$ et $p_Y = (1-\mu,\ \mu,\ 0,\dots)$, donc

$$
\begin{aligned}
2d_{VT}(p_X,p_Y) &= |(1-\lambda)-(1-\mu)| + |\lambda-\mu| \\
&= 2|\lambda-\mu|
\end{aligned}
$$

$$\boxed{d_{VT}(p_X,p_Y) = |\lambda - \mu|}$$

### Q12
#### Solution

On a $p_X(0) = 1-\lambda$, $p_X(1) = \lambda$, $p_X(k) = 0$ pour $k \ge 2$, et $\pi_\lambda(k) = e^{-\lambda}\frac{\lambda^k}{k!}$. Pour $\lambda \in ]0,1[$ : $e^{-\lambda} > 1-\lambda$ et $e^{-\lambda} < 1$, donc

$$2d_{VT}(p_X,\pi_\lambda) = \bigl(e^{-\lambda}-(1-\lambda)\bigr) + \lambda(1-e^{-\lambda}) + \sum_{k\ge2}\frac{e^{-\lambda}\lambda^k}{k!}$$

Or $\sum_{k\ge2}\frac{e^{-\lambda}\lambda^k}{k!} = 1 - e^{-\lambda} - \lambda e^{-\lambda}$ (queue de la loi de Poisson), d'où

$$2d_{VT}(p_X,\pi_\lambda) = e^{-\lambda} - 1 + \lambda + \lambda - \lambda e^{-\lambda} + 1 - e^{-\lambda} - \lambda e^{-\lambda}$$

$$\boxed{d_{VT}(p_X,\pi_\lambda) = \lambda\left(1-e^{-\lambda}\right)}$$

Enfin $e^{-\lambda} \ge 1-\lambda$ (inégalité $e^{u} \ge 1+u$), donc $1-e^{-\lambda} \le \lambda$ :

$$\boxed{d_{VT}(p_X,\pi_\lambda) \le \lambda^2}$$

### Q13
#### Solution

Posons $a_m = \sum_{i=0}^{m}\frac{(-1)^i}{i!}$ et, pour $m\ge 1$, $S_m = \sum_{i=m}^{+\infty}\frac{(-1)^i}{i!}$, de sorte que $e^{-1} = a_{m-1} + S_m$. Par Q5, pour $0 \le k \le n$ :

$$
\begin{aligned}
p_{X_n}(k) - \pi_1(k) &= \frac{a_{n-k} - e^{-1}}{k!} \\
&= -\frac{S_{n-k+1}}{k!}
\end{aligned}
$$

La série $\sum_{i\ge m}\frac{(-1)^i}{i!}$ est alternée à termes décroissants en valeur absolue : $S_m$ est du signe de son premier terme $(-1)^m/m!$ et $|S_m| \le \frac{1}{m!}$. La valeur absolue est donc indispensable, et pour $k \le n$ :

$$
\begin{aligned}
\left|p_{X_n}(k)-\pi_1(k)\right| &= \frac{1}{k!}\left|S_{n-k+1}\right| \\
&= \frac{(-1)^{n-k+1}}{k!}\,S_{n-k+1}
\end{aligned}
$$

Pour $k \ge n+1$, $p_{X_n}(k) = 0$ donc $\left|p_{X_n}(k)-\pi_1(k)\right| = \frac{e^{-1}}{k!}$. En sommant sur $k$ :

$$\boxed{2d_{VT}(p_{X_n},\pi_1) = \sum_{k=0}^{n}\frac{1}{k!}\left|\sum_{i=n-k+1}^{+\infty}\frac{(-1)^i}{i!}\right| + e^{-1}\sum_{k=n+1}^{+\infty}\frac{1}{k!}}$$

### Q14
#### Solution

Pour $k \ge n+1$ :

$$k! = (n+1)!\,(n+2)(n+3)\cdots k \ge (n+1)!\,(n+2)^{k-n-1}$$

donc

$$\frac{1}{k!} \le \frac{1}{(n+1)!\,(n+2)^{k-n-1}}$$

En sommant sur $k \ge n+1$ (changement d'indice $j = k-n-1$) :

$$\boxed{r_n \le \frac{1}{(n+1)!}\sum_{j=0}^{+\infty}\frac{1}{(n+2)^j}}$$

Pour l'équivalent, écrivons

$$r_n = \frac{1}{(n+1)!}\left(1 + \frac{1}{n+2} + \frac{1}{(n+2)(n+3)} + \cdots\right)$$

Le facteur entre parenthèses est minoré par $1$ et majoré par $\sum_{j\ge0}(n+2)^{-j} = \frac{n+2}{n+1}$, qui tend vers $1$. Par encadrement, il tend vers $1$, donc :

$$\boxed{r_n \underset{n\to+\infty}{\sim} \frac{1}{(n+1)!}}$$

### Q15
#### Solution

Reprenons l'égalité de Q13. D'une part, $|S_m| \le \frac{1}{m!}$ (série alternée), donc

$$\sum_{k=0}^{n}\frac{1}{k!}\left|S_{n-k+1}\right| \le \sum_{k=0}^{n}\frac{1}{k!\,(n-k+1)!}$$

Avec $j = n-k$ :

$$
\begin{aligned}
\sum_{k=0}^{n}\frac{1}{k!\,(n-k+1)!} &= \sum_{j=0}^{n}\frac{1}{(n-j)!\,(j+1)!} \\
&= \frac{1}{(n+1)!}\sum_{j=0}^{n}\binom{n+1}{j+1} \\
&= \frac{2^{n+1}-1}{(n+1)!} \\
&\le \frac{2^{n+1}}{(n+1)!}
\end{aligned}
$$

D'autre part, par Q14, $e^{-1}r_n \le \frac{e^{-1}}{(n+1)!}\cdot\frac{n+2}{n+1} = O\!\left(\frac{1}{(n+1)!}\right)$. En reportant dans Q13 :

$$2d_{VT}(p_{X_n},\pi_1) \le \frac{2^{n+1}}{(n+1)!} + O\!\left(\frac{1}{(n+1)!}\right)$$

$$\boxed{d_{VT}(p_{X_n},\pi_1) = O\!\left(\frac{2^n}{(n+1)!}\right)\quad (n\to+\infty)}$$

En particulier $d_{VT}(p_{X_n},\pi_1) \to 0$, puisque $\frac{2^n}{(n+1)!} \to 0$.

## Partie 3 — Autres estimations de distances en variation totale

### Q16
#### Solution

Positivité : $(x*y)(k) \ge 0$ est clair. Sommabilité : tous les termes étant positifs, on peut réarranger les sommes (Tonelli) :

$$
\begin{aligned}
\sum_{k=0}^{+\infty}(x*y)(k) &= \sum_{k=0}^{+\infty}\sum_{i=0}^{k}x(i)y(k-i) \\
&= \sum_{i=0}^{+\infty}\sum_{j=0}^{+\infty}x(i)y(j) \\
&= \left(\sum_{i\ge0}x(i)\right)\!\left(\sum_{j\ge0}y(j)\right) \\
&= 1
\end{aligned}
$$

$$\boxed{x*y \in D_N}$$

### Q17
#### Solution

Par indépendance de $X$ et $Y$, en partitionnant selon la valeur de $X$ :

$$
\begin{aligned}
p_{X+Y}(k) &= P(X+Y=k) \\
&= \sum_{i+j=k} P(X=i,\ Y=j) \\
&= \sum_{i+j=k} P(X=i)P(Y=j)
\end{aligned}
$$

$$\boxed{p_{X+Y} = p_X * p_Y}$$

### Q18
#### Solution

Fixons $k$. On décompose chaque terme de la différence :

$$(x*y)(k)-(u*v)(k) = \sum_{i+j=k}\bigl(x(i)y(j)-u(i)v(j)\bigr)$$

$$= \sum_{i+j=k} y(j)\bigl(x(i)-u(i)\bigr) + \sum_{i+j=k} u(i)\bigl(y(j)-v(j)\bigr)$$

Par inégalité triangulaire :

$$\boxed{\left|(x*y)(k)-(u*v)(k)\right| \le \sum_{i+j=k} y(j)\left|x(i)-u(i)\right| + \sum_{i+j=k} u(i)\left|y(j)-v(j)\right|}$$

### Q19
#### Solution

Sommons l'inégalité de Q18 sur $k \ge 0$ et réarrangeons (Tonelli, termes positifs) :

$$2d_{VT}(x*y,u*v) \le \sum_{i\ge0}\left|x(i)-u(i)\right|\underbrace{\sum_{j\ge0}y(j)}_{=\,1} + \sum_{j\ge0}\left|y(j)-v(j)\right|\underbrace{\sum_{i\ge0}u(i)}_{=\,1}$$

$$= 2d_{VT}(x,u) + 2d_{VT}(y,v)$$

$$\boxed{d_{VT}(x*y,u*v) \le d_{VT}(x,u) + d_{VT}(y,v)}$$

### Q20
#### Solution

Soient $Z_1,\ldots,Z_n$ des variables de Bernoulli indépendantes de paramètre $\lambda$. Leur somme suit la loi binomiale $\mathcal{B}(n,\lambda)$, donc a même loi que $U$. Par Q17 appliquée de proche en proche, $p_U = p_{Z_1} * \cdots * p_{Z_n}$. De plus, pour tous $\lambda,\mu>0$, $\pi_\lambda * \pi_\mu = \pi_{\lambda+\mu}$ car

$$
\begin{aligned}
\sum_{i=0}^{k}\frac{e^{-\lambda}\lambda^i}{i!}\cdot\frac{e^{-\mu}\mu^{k-i}}{(k-i)!} &= \frac{e^{-(\lambda+\mu)}}{k!}\sum_{i=0}^{k}\binom{k}{i}\lambda^i\mu^{k-i} \\
&= \frac{e^{-(\lambda+\mu)}(\lambda+\mu)^k}{k!}
\end{aligned}
$$

(formule du binôme), donc $\pi_{n\lambda} = \pi_\lambda^{*n}$. Par Q19 appliquée récursivement :

$$d_{VT}(p_U,\pi_{n\lambda}) \le \sum_{i=1}^{n} d_{VT}(p_{Z_i},\pi_\lambda)$$

et Q12 donne $d_{VT}(p_{Z_i},\pi_\lambda) \le \lambda^2$ pour chaque $i$, d'où :

$$\boxed{d_{VT}(p_U,\pi_{n\lambda}) \le n\lambda^2}$$

### Q21
#### Solution

Comme $n>\lfloor\alpha\rfloor$ et $n$ est entier, $0<\alpha/n<1$. On peut appliquer Q20 avec $\lambda = \frac{\alpha}{n}$.

$$
\begin{aligned}
d_{VT}(p_{B_n},\pi_\alpha) &\le n\left(\frac{\alpha}{n}\right)^2 \\
&= \frac{\alpha^2}{n} \\
&\xrightarrow[n\to+\infty]{} 0
\end{aligned}
$$

Pour tout $k$ fixé, $\left|P(B_n=k) - \frac{e^{-\alpha}\alpha^k}{k!}\right| = \left|p_{B_n}(k)-\pi_\alpha(k)\right| \le 2d_{VT}(p_{B_n},\pi_\alpha) \to 0$. Donc

$$\boxed{\forall k \in \mathbb{N},\quad \lim_{n\to+\infty} P(B_n = k) = e^{-\alpha}\frac{\alpha^k}{k!}}$$

(la binomiale $\mathcal{B}(n,\alpha/n)$ converge vers la loi de Poisson $\mathcal{P}(\alpha)$ — loi des événements rares).

### Q22
#### Solution

Si $\alpha=\beta$, la distance est nulle. Sinon, par symétrie de $d_{VT}$, supposons $\beta > \alpha$ et posons $h = \beta - \alpha > 0$. Alors $\pi_\beta = \pi_\alpha * \pi_h$ (Q20). Notons $\delta_0 \in D_N$ la distribution de la variable constante égale à $0$ (élément neutre de $*$). Appliquons Q19 à $(x,y,u,v) = (\pi_\alpha,\delta_0,\pi_\alpha,\pi_h)$ :

$$
\begin{aligned}
d_{VT}(\pi_\alpha,\pi_\beta) &= d_{VT}(\pi_\alpha*\delta_0,\ \pi_\alpha*\pi_h) \\
&\le d_{VT}(\pi_\alpha,\pi_\alpha) + d_{VT}(\delta_0,\pi_h) \\
&= d_{VT}(\delta_0,\pi_h)
\end{aligned}
$$

Or

$$
\begin{aligned}
2d_{VT}(\delta_0,\pi_h) &= |1-e^{-h}| + \sum_{k\ge1}\frac{e^{-h}h^k}{k!} \\
&= (1-e^{-h}) + (1-e^{-h})
\end{aligned}
$$

donc $d_{VT}(\delta_0,\pi_h) = 1-e^{-h} \le h$ (car $e^{-h} \ge 1-h$). Finalement :

$$\boxed{d_{VT}(\pi_\alpha,\pi_\beta) \le 1-e^{-|\beta-\alpha|} \le |\beta-\alpha|}$$

## Bilan

- **Partie 1** : permutations à $k$ points fixes : $\binom{n}{k}d_{n-k}$ (Q2) ; série entière des dérangements $s(x) = \frac{e^{-x}}{1-x}$, rayon $R=1$ (Q3) ; formule explicite $\frac{d_n}{n!} = \sum_{i=0}^{n}\frac{(-1)^i}{i!}$ (Q4) ; loi exacte de $X_n$ (Q5) ; $U_i \sim \mathcal{B}(1/n)$ et $U_iU_j \sim \mathcal{B}(1/(n(n-1)))$ pour $i \ne j$ (Q6) ; $X_n = \sum U_i$, $E(X_n)=1$, $V(X_1)=0$ et $V(X_n)=1$ pour $n\ge 2$ (Q7) ; $P_n(X_n=k) \to \frac{e^{-1}}{k!}$ (Q8) et $G_{X_n}(s) \to e^{s-1} = G_Y(s)$ (Q9) : $X_n$ converge vers $\mathcal{P}(1)$.
- **Partie 2** : $d_{VT}$ est une distance sur $D_N$, à valeurs dans $[0,1]$ (Q10) ; $d_{VT}(\mathcal{B}(\lambda),\mathcal{B}(\mu)) = |\lambda-\mu|$ (Q11) ; $d_{VT}(\mathcal{B}(\lambda),\pi_\lambda) = \lambda(1-e^{-\lambda}) \le \lambda^2$ (Q12) ; identité exacte de Q13 ; $r_n \sim \frac{1}{(n+1)!}$ (Q14) ; $d_{VT}(p_{X_n},\pi_1) = O\!\left(\frac{2^n}{(n+1)!}\right) \to 0$ (Q15).
- **Partie 3** : $x*y \in D_N$ (Q16) ; $p_{X+Y} = p_X*p_Y$ si $X,Y$ indépendantes (Q17) ; sous-additivité $d_{VT}(x*y,u*v) \le d_{VT}(x,u)+d_{VT}(y,v)$ (Q18–Q19) ; $d_{VT}(\mathcal{B}(n,\lambda),\pi_{n\lambda}) \le n\lambda^2$ (Q20) ; $\mathcal{B}(n,\alpha/n) \to \mathcal{P}(\alpha)$ en variation totale (Q21) ; $d_{VT}(\pi_\alpha,\pi_\beta) \le |\beta-\alpha|$ (Q22).
- **Méthodes à retenir** : partitionner selon les points fixes (Q2) ; produit de Cauchy + unicité des coefficients (Q3–Q4) ; variables indicatrices pour l'espérance et la variance (Q6–Q7) ; série alternée : pour des termes décroissant en valeur absolue vers $0$, le reste est du signe du premier terme omis et sa valeur absolue est majorée par celle de ce terme (Q13 et Q15) ; contrôle uniforme du reste en Q9 ; inégalité triangulaire + Tonelli pour manipuler les convolutions (Q16–Q19) ; reconnaître la loi binomiale comme loi d'une somme de Bernoulli indépendantes de même paramètre et appliquer Q19 en cascade (Q20) ; insérer une masse de Dirac $\delta_0$ pour comparer $\pi_\alpha$ et $\pi_\beta$ (Q22).
- **Précautions** : justifier toute interversion de sommes infinies (Tonelli, car les termes sont positifs) ; ne pas oublier la valeur absolue sur la queue de série alternée (Q13) ; utiliser $e^{u} \ge 1+u$ (Q12, Q22).
