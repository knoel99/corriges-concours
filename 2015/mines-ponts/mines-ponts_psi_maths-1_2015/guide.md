# Mines-Ponts PSI — Maths 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/366575bd187bc06d50dd4fd913a71de8c6c4ca8a#diff-cd4c8a3e1c4a825c36f4624141febbe953a278d24f0e63c2d56b1d0690f3ef7e) |

## Présentation du sujet

Épreuve de Mathématiques I du concours Mines-Ponts, filière PSI, session 2015 : **3 heures, sans calculatrice ni ordinateur**, un seul problème en **cinq parties et 22 questions** sur la **méthode de Stein** (méthode de Chen–Stein d'approximation poissonienne).

**Découpage et notions mobilisées** :

- **Partie I — Préliminaires (Q1–Q3)** : la suite de Poisson $p_n^{(\lambda)} = e^{-\lambda}\lambda^n/n!$, l'espace $\mathcal{P}$ des lois de probabilité sur $\mathbb{N}$ et la distance $\operatorname{dist}(P,Q) = \sup_{A\subset\mathbb{N}}|P(A)-Q(A)|$ (distance en variation totale), la convergence des séries $\sum f(n)p_n$ pour $f$ bornée. Notions : série exponentielle, comparaison de séries à termes positifs.
- **Partie II — Caractérisation (Q4–Q6)** : la loi de Poisson $P_\lambda$ est **caractérisée** par l'identité de Stein $\sum\lambda f(n+1)p_n^{(\lambda)} = \sum n f(n)p_n^{(\lambda)}$ pour toute fonction bornée $f$. Notions : changement d'indice dans une série absolument convergente, choix de fonctions test.
- **Partie III — Résolution de l'équation de Stein (Q7–Q9)** : l'équation $\lambda f(n+1)-nf(n) = \tilde h(n)$ admet une infinité de solutions (paramètre $f(0)$), avec deux formules explicites (3) et (4) ; toute solution est bornée. Notions : récurrence linéaire d'ordre 1, unicité, queues de séries.
- **Partie IV — Propriété de Lipschitz (Q10–Q18)** : pour $f\in S_h$, $\sup_{n\ge1}|\Delta f(n)| \le \frac{1-e^{-\lambda}}{\lambda}(\sup h - \inf h)$, d'abord pour $h=\mathbb{1}_{\{m\}}$ (signe de $f_m$ et de $\Delta f_m$, pic en $n=m$ si $m\ge1$), puis cas général par superposition. C'est le cœur du sujet.
- **Partie V — Application probabiliste (Q19–Q22)** : si $S = \sum_{k=1}^n X_k$ avec $X_k$ indépendantes de Bernoulli de paramètres $r_k$ et $\lambda = \sum r_k$, alors $\operatorname{dist}(\operatorname{loi}(S), P_\lambda) \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$. Notions : indépendance, espérance d'un produit.

**Difficulté et gestion du temps** : 3 h pour 22 questions, soit environ 8 minutes par question en moyenne. Les parties I et II sont courtes et sûres (Q1–Q6 rapportent vite). Le cœur est la partie IV (Q10–Q18), qui demande des manipulations d'indices soignées ; ne pas s'y attarder plus de 70–80 minutes. La partie V est rapide une fois (5) acquise. **Questions à ne pas manquer** : Q1–Q6, Q7–Q9 (formules), Q19–Q22 (application directe).

On fixe $\lambda>0$ et une fonction bornée $h:\mathbb{N}\to\mathbb{R}$. On note $\tilde h(n)=h(n)-\sum_{k=0}^{+\infty}h(k)p_k^{(\lambda)}$.

## Partie I — Préliminaires

**Rappel de cours.** Série exponentielle : $\sum_{n\ge0} \frac{x^n}{n!} = e^x$ pour tout réel $x$. L'ensemble $\mathcal{P}$ est l'ensemble des lois de probabilité sur $\mathbb{N}$ ; pour $P\in\mathcal{P}$, $P(A) = \sum_{n\in A}p_n$ converge absolument. La distance $\operatorname{dist}(P,Q) = \sup_{A\subset\mathbb{N}}|P(A)-Q(A)|$ est la distance en variation totale.

### Q1
> [!INDICATION]
> Reconnaître une série usuelle et écrire la condition « somme égale à 1 » qui définit $\mathcal{P}$.

> [!INDICATION]
> La série $\sum \lambda^n/n!$ vaut $e^{\lambda}$ ; en déduire la valeur de $c$. Ne pas oublier la positivité.

#### Solution
La série $\sum_{n\ge0} c\lambda^n/n!$ est la série exponentielle : elle converge et vaut $c\,e^{\lambda}$. L'appartenance à $\mathcal{P}$ exige $c\lambda^n/n! \ge 0$ pour tout $n$ (donc $c\ge0$) et une somme égale à 1 :

$$c\,e^{\lambda} = 1$$

$$\boxed{c = e^{-\lambda}}$$

Cette valeur est strictement positive et vérifie donc les deux conditions.

> [!METHODE]
> Pour qu'une suite $(p_n)$ appartienne à $\mathcal{P}$, deux conditions : positivité terme à terme, et somme égale à 1 — ici, la série exponentielle donne la somme.

### Q2
> [!INDICATION]
> Quels éléments de $\mathbb{N}$ contribuent effectivement à $P(A)-Q(A)$ pour ces deux lois à deux points ?

> [!INDICATION]
> Examiner les quatre possibilités pour $A\cap\{0,1\}$ et comparer les valeurs absolues obtenues.

#### Solution
Notons $P=(1-p,p,0,\dots)$ et $Q=(1-q,q,0,\dots)$. Pour $A\subset\mathbb{N}$, seuls les éléments $0$ et $1$ peuvent contribuer à $P(A)-Q(A)$ ; selon $A$ on obtient l'une des valeurs $0$, $(1-p)-(1-q)=q-p$, $p-q$, $(1-p+p)-(1-q+q)=0$. Le supremum est donc atteint pour $A=\{0\}$ ou $A=\{1\}$ :

$$\boxed{\operatorname{dist}(P,Q) = |p-q|}$$

> [!PIEGE]
> Ne pas oublier que $A=\emptyset$ et $A=\mathbb{N}$ donnent une différence nulle : le supremum n'est pas toujours 0.

### Q3
> [!INDICATION]
> $f$ est bornée : majorer $|f(n)|p_n$ par une constante fois $p_n$, puis conclure sur la somme.

#### Solution
Soit $M$ un réel tel que $|f(n)|\le M$ pour tout $n$. Alors

$$\sum_{n=0}^{+\infty}|f(n)|p_n \le M\sum_{n=0}^{+\infty}p_n = M < +\infty$$

La série $\sum f(n)p_n$ est absolument convergente, donc convergente.

> [!METHODE]
> Dès qu'une série est indexée par une loi de probabilité, une fonction bornée s'y intègre : $\sum |f(n)|p_n \le \|f\|_\infty$. C'est le réflexe de toute la partie III.

## Partie II — Caractérisation

On note $P_\lambda = (p_n^{(\lambda)})_{n\ge0}$ avec $p_n^{(\lambda)} = e^{-\lambda}\frac{\lambda^n}{n!}$ (Q1).

**Rappel de cours.** Loi de Poisson de paramètre $\lambda$ : $p_n^{(\lambda)} = e^{-\lambda}\lambda^n/n!$ ; son espérance vaut $\lambda$, c'est-à-dire $\sum_{n\ge0} n p_n^{(\lambda)} = \lambda$. Changement d'indice $m=n+1$ dans une série : licite dès que la série est absolument convergente.

### Q4
> [!INDICATION]
> Montrer d'abord que $\sum n\lambda^n/n!$ converge : faire sortir un facteur $\lambda$ et reconnaître la série exponentielle.

> [!INDICATION]
> Conclure par comparaison : $|f(n)|\le M$ et $p_n^{(\lambda)} = e^{-\lambda}\lambda^n/n!$.

#### Solution
On a $\sum_{n\ge1} n\frac{\lambda^n}{n!} = \lambda\sum_{n\ge1}\frac{\lambda^{n-1}}{(n-1)!} = \lambda e^{\lambda}$. Avec $|f|\le M$ :

$$\sum_{n=0}^{+\infty}\bigl|n f(n)p_n^{(\lambda)}\bigr| \le M e^{-\lambda}\sum_{n=0}^{+\infty}n\frac{\lambda^n}{n!} = M\lambda < +\infty$$

La série de terme général $n f(n)p_n^{(\lambda)}$ converge absolument.

### Q5
> [!INDICATION]
> Relier $\lambda p_n^{(\lambda)}$ à $p_{n+1}^{(\lambda)}$ en faisant apparaître un facteur $(n+1)$.

> [!INDICATION]
> Changer d'indice $m=n+1$ dans la somme de gauche ; justifier ce changement par la convergence absolue (Q4).

#### Solution
Pour tout $n\ge0$ :

$$\lambda p_n^{(\lambda)} = (n+1)p_{n+1}^{(\lambda)}$$

En effet $\lambda p_n^{(\lambda)} = e^{-\lambda}\frac{\lambda^{n+1}}{n!} = (n+1)\,e^{-\lambda}\frac{\lambda^{n+1}}{(n+1)!}$. Donc

$$\sum_{n=0}^{+\infty}\lambda f(n+1)p_n^{(\lambda)} = \sum_{n=0}^{+\infty}(n+1)f(n+1)p_{n+1}^{(\lambda)}$$

Par le changement d'indice $m=n+1$ (justifié par la convergence absolue, Q4) :

$$\sum_{n=0}^{+\infty}\lambda f(n+1)p_n^{(\lambda)} = \sum_{m=1}^{+\infty}m f(m)p_m^{(\lambda)} = \sum_{m=0}^{+\infty}m f(m)p_m^{(\lambda)}$$

puisque le terme d'indice $m=0$ est nul. C'est l'identité (1).

> [!METHODE]
> **Identité de Stein de la loi de Poisson** : $\lambda p_n^{(\lambda)} = (n+1)p_{n+1}^{(\lambda)}$, équivalente à $\sum \lambda f(n+1)p_n = \sum nf(n)p_n$ pour toute fonction bornée $f$. C'est la propriété caractéristique utilisée en Q6 et en partie V.

### Q6
> [!INDICATION]
> Choisir des fonctions $f$ particulières de $\mathcal{F}$ : les indicatrices $\mathbb{1}_{\{k\}}$ pour $k\ge1$ (elles sont bornées).

> [!INDICATION]
> Lire l'égalité membre à membre pour obtenir une relation de récurrence entre $q_k$ et $q_{k-1}$, itérer, puis utiliser la normalisation $\sum_k q_k = 1$.

#### Solution
Appliquons l'hypothèse à $f=\mathbb{1}_{\{k\}}$ pour $k\ge1$. Le membre de gauche vaut $\lambda q_{k-1}$ et le membre de droite $k q_k$ :

$$\lambda q_{k-1} = k q_k \qquad (k\ge1)$$

Par récurrence, $q_k = \frac{\lambda^k}{k!}q_0$ pour tout $k\ge0$. La condition $\sum_{k\ge0}q_k = 1$ donne $q_0 e^{\lambda} = 1$, soit $q_0 = e^{-\lambda}$. Finalement :

$$\boxed{q_k = e^{-\lambda}\frac{\lambda^k}{k!} = p_k^{(\lambda)} \text{ pour tout } k,\ \text{soit } Q = P_\lambda}$$

> [!PIEGE]
> Ne pas appliquer l'identité à $f=\mathbb{1}_{\{0\}}$ : elle est tautologique ($0=0$) et ne donne rien sur $q_0$ ; c'est la normalisation $\sum q_k = 1$ qui fixe $q_0$.

#### Compléments de cours — Parties I et II

**Loi de Poisson.** $P_\lambda = (e^{-\lambda}\lambda^n/n!)_{n\ge0}$ est une loi de probabilité sur $\mathbb{N}$ (série exponentielle) ; $\sum n p_n^{(\lambda)} = \lambda$ (espérance) ; pour tout entier $r\ge1$, on a aussi $\sum n(n-1)\cdots(n-r+1)p_n^{(\lambda)} = \lambda^r$. En effet, les termes d'indice $n<r$ sont nuls et les autres valent $\lambda^r p_{n-r}^{(\lambda)}$.

L'identité $\lambda p_n^{(\lambda)} = (n+1)p_{n+1}^{(\lambda)}$ se lit aussi $p_{n+1}^{(\lambda)} = \frac{\lambda}{n+1}p_n^{(\lambda)}$ : c'est la relation de récurrence caractéristique, qui détermine toute la suite dès $p_0$.

**Distance en variation totale.** $\operatorname{dist}(P,Q) = \sup_{A\subset\mathbb{N}}|P(A)-Q(A)|$ ; pour deux lois à support fini contenu dans $\{0,\dots,N\}$, il suffit d'examiner les parties de ce support fini.

## Partie III — Résolution de l'équation de Stein

**Rappel de cours.** La récurrence $u_{n+1} = a_n u_n + b_n$ détermine tous les termes à partir du rang initial choisi. Ici $a_0=0$, donc $u_1=b_0$ quelle que soit la valeur de $u_0$.

### Q7
> [!INDICATION]
> En $n=0$, le terme $nf(n)$ est nul : que vaut $f(1)$ ? Quel paramètre reste libre ? Compter les degrés de liberté.

> [!INDICATION]
> Pour (3) : définir $g$ par la formule proposée, vérifier qu'elle satisfait (2), puis conclure par unicité de la récurrence une fois $f(1)$ fixée (comparer $f$ et $g$).

#### Solution
L'équation (2) s'écrit, pour $n\ge0$, $f(n+1) = \frac{n}{\lambda}f(n) + \frac{\tilde h(n)}{\lambda}$. En $n=0$, elle donne $\lambda f(1) = \tilde h(0)$ : $f(1)$ est imposée et $f(0)$ est **libre**. Pour $n\ge1$, la récurrence détermine $f(n+1)$ de manière unique à partir de $f(n)$. Ainsi, à chaque choix de $f(0)\in\mathbb{R}$ correspond une unique solution de (2) : $S_h$ est en bijection avec $\mathbb{R}$, donc possède une infinité d'éléments.

Vérifions (3). Posons $g(0)=0$ et, pour $n\ge1$,

$$g(n) = \frac{(n-1)!}{\lambda^n}\sum_{k=0}^{n-1}\tilde h(k)\frac{\lambda^k}{k!}$$

Alors $\lambda g(1) = \tilde h(0)$ et, pour $n\ge1$ :

$$\lambda g(n+1) = \frac{n!}{\lambda^n}\sum_{k=0}^{n}\tilde h(k)\frac{\lambda^k}{k!} = n\,g(n) + \tilde h(n)$$

Donc $g$ satisfait (2) pour tout $n\ge0$. Si $f\in S_h$, la fonction $u = f-g$ vérifie $u(1)=0$ et $\lambda u(n+1) = nu(n)$ pour $n\ge1$, d'où $u(n)=0$ pour tout $n\ge1$ par récurrence. Ainsi tout $f\in S_h$ vérifie, pour $n\ge1$ :

$$\boxed{f(n) = \frac{(n-1)!}{\lambda^n}\sum_{k=0}^{n-1}\tilde h(k)\frac{\lambda^k}{k!}}$$

> [!PIEGE]
> $f(0)$ est libre : la formule (3) ne vaut que pour $n\ge1$ et ne détermine pas $f(0)$. Inversement, ne pas croire que $f(1)$ est libre : elle est imposée par l'équation en $n=0$.

### Q8
> [!INDICATION]
> Calculer $\sum_{k\ge0}\tilde h(k)p_k^{(\lambda)}$ en remarquant que la moyenne de $h$ sous $P_\lambda$ est une constante. Justifier la convergence à l'aide de Q3.

> [!INDICATION]
> Retrancher cette somme nulle à la formule (3) pour obtenir (4).

#### Solution
Par définition, $\tilde h(k) = h(k) - \sum_{j=0}^{+\infty}h(j)p_j^{(\lambda)}$. Comme $|h|\le\|h\|_\infty$ et $\sum_j p_j^{(\lambda)} = 1$ :

$$\sum_{k=0}^{+\infty}\tilde h(k)p_k^{(\lambda)} = \sum_k h(k)p_k^{(\lambda)} - \Bigl(\sum_j h(j)p_j^{(\lambda)}\Bigr)\sum_k p_k^{(\lambda)} = 0$$

Donc $\sum_{k=0}^{+\infty}\tilde h(k)\frac{\lambda^k}{k!} = e^{\lambda}\cdot 0 = 0$. En retranchant cette somme nulle à (3) :

$$\boxed{f(n) = -\frac{(n-1)!}{\lambda^n}\sum_{k=n}^{+\infty}\tilde h(k)\frac{\lambda^k}{k!} \qquad (n\ge1)}$$

> [!METHODE]
> Les deux formules (3) et (4) sont équivalentes parce que $\sum_k \tilde h(k)p_k^{(\lambda)} = 0$ : le second membre $\tilde h$ de l'équation de Stein est centré sous $P_\lambda$. C'est (4), forme « queue », qui sert pour la bornitude.

### Q9
> [!INDICATION]
> Partir de (4) et majorer $|\tilde h|$ par $2\|h\|_\infty$ ; il reste à borner $u_n = \frac{(n-1)!}{\lambda^n}\sum_{k\ge n}\lambda^k/k!$.

> [!INDICATION]
> Développer $u_n$ en $\sum_i \frac{\lambda^i}{n(n+1)\cdots(n+i)}$, comparer à une série géométrique pour $n>\lambda$, conclure que $u_n\to0$ donc que $(u_n)$ est bornée.

#### Solution
Soit $M = \|h\|_\infty$ ; alors $|\tilde h|\le 2M$. Par (4), pour $n\ge1$ :

$$|f(n)| \le 2M\,u_n, \qquad u_n := \frac{(n-1)!}{\lambda^n}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}$$

Or $\frac{(n-1)!}{\lambda^n}\frac{\lambda^{n+i}}{(n+i)!} = \frac{\lambda^i}{n(n+1)\cdots(n+i)}$, donc

$$u_n = \sum_{i=0}^{+\infty}\frac{\lambda^i}{n(n+1)\cdots(n+i)} \le \sum_{i=0}^{+\infty}\frac{\lambda^i}{n^{i+1}} = \frac{1}{n-\lambda} \qquad (n>\lambda)$$

Ainsi $u_n\to0$ quand $n\to+\infty$ : la suite $(u_n)_{n\ge1}$ est bornée. Il existe donc $C<+\infty$ telle que $|f(n)|\le C$ pour tout $n\ge1$, et $f(0)$ est un réel fixé : **toute fonction $f\in S_h$ est bornée**.

> [!METHODE]
> Borner une queue de la série exponentielle : $\frac{(n-1)!}{\lambda^n}\sum_{k\ge n}\frac{\lambda^k}{k!} = \sum_{i\ge0}\frac{\lambda^i}{n(n+1)\cdots(n+i)} \le \frac{1}{n-\lambda}$ pour $n>\lambda$. La suite tend vers 0, donc est bornée.

## Partie IV — Propriété de Lipschitz

On note $\Delta f(n) = f(n+1)-f(n)$, $p_m := p_m^{(\lambda)}$, $S_j = \sum_{k=0}^j\frac{\lambda^k}{k!}$ et $T_j = \sum_{k=j}^{+\infty}\frac{\lambda^k}{k!}$ (sommes partielles et queues de $e^{\lambda}$). Pour $h=\mathbb{1}_{\{m\}}$, on a $\tilde h(k) = \mathbb{1}_{\{m\}}(k) - p_m$.

**Rappel de cours.** Identités utiles : $\lambda T_n = \sum_{j\ge n+1} j\frac{\lambda^j}{j!}$ (car $\lambda\frac{\lambda^k}{k!} = (k+1)\frac{\lambda^{k+1}}{(k+1)!}$) ; $\lambda p_k = (k+1)p_{k+1}$ ; $S_j + T_{j+1} = e^{\lambda}$.

### Q10
> [!INDICATION]
> Dans (3), pour $1\le n\le m$, quels sont les $\tilde h(k)$ pour $k\in\{0,\dots,n-1\}$ quand $h=\mathbb{1}_{\{m\}}$ ?

> [!INDICATION]
> Pour $k<m$, $\tilde h(k) = -p_m^{(\lambda)}$ : sortir ce facteur constant de la somme.

#### Solution
Pour $1\le n\le m$ et $0\le k\le n-1$, on a $k<m$ donc $\tilde h(k) = -p_m$. Par (3) :

$$\boxed{f_m(n) = -\frac{(n-1)!}{\lambda^n}\,p_m\sum_{k=0}^{n-1}\frac{\lambda^k}{k!} = -\frac{(n-1)!}{\lambda^n}\,p_m S_{n-1}}$$

### Q11
> [!INDICATION]
> Pour $n>m$, utiliser plutôt (4) : quels sont les $\tilde h(k)$ pour $k\ge n$ ?

> [!INDICATION]
> Pour $k>m$, $\tilde h(k)=-p_m^{(\lambda)}$ ; en déduire une formule avec une queue $T_n$ et le signe de $f_m(n)$.

#### Solution
Pour $n>m\ge0$ et $k\ge n$, on a $k\ne m$ donc $\tilde h(k)=-p_m$. Par (4) :

$$\boxed{f_m(n) = \frac{(n-1)!}{\lambda^n}\,p_m\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!} = \frac{(n-1)!}{\lambda^n}\,p_m T_n > 0}$$

**Signe de $f_m(n)$ pour $n\ge1$** : $f_m(n)<0$ si $1\le n\le m$ (Q10) et $f_m(n)>0$ si $n>m$ (Q11).

> [!METHODE]
> Retenir le signe de $f_m(n)$ pour $n\ge1$. Il est strictement négatif jusqu'à l'indice $m$ inclus, strictement positif au-delà. La valeur $f_m(0)$ reste libre.

### Q12
> [!INDICATION]
> Distinguer $1\le n<m$ et $n>m$ (indication de l'énoncé) et calculer $\Delta f_m(n)$ avec Q10 ou Q11 appliquées en $n$ et $n+1$.

> [!INDICATION]
> Poser $v_n = nS_n-\lambda S_{n-1}$. Calculer $v_1$, puis simplifier $v_{n+1}-v_n$ en développant les derniers termes des sommes. Pour $n>m$, comparer $\lambda T_n$ et $nT_{n+1}$ grâce à $\lambda T_n = \sum_{j\ge n+1} j\lambda^j/j!$.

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

> [!PIEGE]
> Le signe de $\Delta f_m(0)$ dépend du choix de $f_m(0)$. Pour $m\ge1$, le cas $n=m$ relève de Q13.

### Q13
> [!INDICATION]
> Pour $m=0$, lire l'équation (2) en $n=0$, puis écrire $\Delta f_0(0)$ en tenant compte de la liberté de choisir $f_0(0)$.

> [!INDICATION]
> Pour $m\ge1$, calculer $\Delta f_m(m) = f_m(m+1)-f_m(m)$ avec Q10 ($n=m$) et Q11 ($n=m+1$), et simplifier $\frac{(m-1)!}{\lambda^m}p_m$ et $\frac{m!}{\lambda^{m+1}}p_m$ grâce à $p_m = e^{-\lambda}\lambda^m/m!$.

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
> [!INDICATION]
> Trois cas : $n>m$, $1\le n<m$, $n=m$. Utiliser la monotonie de $f_m$ (resp. de $|f_m|$) de part et d'autre de $m$, et la valeur du pic calculée en Q13.

> [!INDICATION]
> Pour $n=m\ge1$ : écrire $\Delta f_m(m) = \frac{e^{-\lambda}}{\lambda}\bigl(T_{m+1}+\frac{\lambda}{m}S_{m-1}\bigr)$ et majorer $\frac{\lambda}{m}S_{m-1} = \frac1m\sum_{k=1}^m k\frac{\lambda^k}{k!}$ par $\sum_{k=1}^m\frac{\lambda^k}{k!}$ (car $k\le m$). Pour $1\le n<m$ : utiliser $\lambda e^{-\lambda}S_{m-1} = \sum_{j=1}^m jp_j$.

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

> [!METHODE]
> Pour borner $\sup_{n\ge1}|\Delta f_m(n)|$ : signe de $\Delta f_m$ (Q12) + monotonie de part et d'autre du point de bascule $m$ + valeur du pic pour $m\ge1$ (Q13) + comparaison de sommes partielles/queues de $e^{\lambda}$. La constante $\frac{1-e^{-\lambda}}{\lambda}$ est la queue $\sum_{k\ge1}p_k$ divisée par $\lambda$.

### Q15
> [!INDICATION]
> Comparer les moyennes de $h$ et de $h_+=h-\inf h$ sous $P_\lambda$. Que devient la constante soustraite lors du centrage ?

#### Solution
On désigne par $h^+$ la fonction $h_+=h-\inf h$ de l'énoncé. Notons $C_h = \sum_{k\ge0}h(k)p_k^{(\lambda)}$, de sorte que $\tilde h = h - C_h$. Alors $C_{h^+} = C_h - \inf h$ et

$$\widetilde{h^+}(n) = h^+(n) - C_{h^+} = h(n) - \inf h - C_h + \inf h = \tilde h(n)$$

L'équation (2) définissant $S_{h^+}$ est donc la même que celle définissant $S_h$ :

$$\boxed{S_h = S_{h^+}}$$

> [!METHODE]
> Ajouter une constante à $h$ ne change pas $\tilde h$ (car $\sum p_k = 1$) : on se ramène toujours au cas $\inf h = 0$, $h\ge0$. C'est le rôle de Q15.

### Q16
> [!INDICATION]
> Majorer $|f_m(n)|$ par une quantité sommable contre $h^+(m)$ : utiliser Q10/Q11 et $S_{n-1}, T_n \le e^{\lambda}$ pour obtenir $|f_m(n)|\le \frac{p_m}{np_n}$.

> [!INDICATION]
> Majorer $h^+(m)=h(m)-\inf h$ à l'aide des bornes de $h$, puis utiliser $\sum_m p_m=1$.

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
> [!INDICATION]
> Sommer les équations (2) satisfaites par les $f_m$, pondérées par $h^+(m)$. Pour $n\ge1$, utiliser Q16 aux rangs $n$ et $n+1$. Quel terme disparaît pour $n=0$ ?

> [!INDICATION]
> Reconnaître $\widetilde{h^+}(n)$ au second membre et conclure avec Q15. Ne pas oublier de définir $f(0)$ (l'équation en $n=0$ ne l'utilise pas).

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

> [!METHODE]
> Dans la décomposition $h^+=\sum_m h^+(m)\mathbb{1}_{\{m\}}$, les mêmes coefficients pondèrent les solutions $f_m$. C'est la convergence établie en Q16 qui permet de sommer les équations pour obtenir une solution associée à $h^+$.

### Q18
> [!INDICATION]
> Écrire $\Delta f(n) = \sum_m h^+(m)\Delta f_m(n)$ (Q16 en $n$ et $n+1$). Quel terme peut être strictement positif d'après Q12 et Q13 ? Le majorer par Q14.

> [!INDICATION]
> Pour la minoration, appliquer le résultat à $-f\in S_{h^-}$ avec $h^- = \sup h - h$ : vérifier que $\widetilde{h^-} = -\tilde h$ et que $\inf h^- = 0$, donc $(h^-)^+ = h^-$.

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

> [!METHODE]
> Pour majorer $|\Delta f(n)|$, isoler le seul terme susceptible d'être strictement positif, puis appliquer le même raisonnement à $-f$. La constante est optimale uniformément en $h$. Pour $h=\mathbb{1}_{\{1\}}$, l'oscillation vaut $1$ et Q13 donne $\Delta f_1(1)=\frac{e^{-\lambda}}{\lambda}(T_2+\lambda)=\frac{1-e^{-\lambda}}{\lambda}$.

#### Compléments de cours — Partie IV

**Équation de Stein et oscillation.** Pour $h$ bornée, $\operatorname{osc}(h) = \sup h - \inf h$. Si $Z$ suit la loi $P_\lambda$, toute solution $f$ de $\lambda f(n+1)-nf(n) = h(n)-\mathbb{E}h(Z)$ vérifie $\sup_{n\ge1}|\Delta f(n)| \le \frac{1-e^{-\lambda}}{\lambda}\operatorname{osc}(h)$ — c'est (5). La démonstration suivie ici : cas $h=\mathbb{1}_{\{m\}}$ par formules explicites (Q10–Q14), puis superposition (Q15–Q18).

**Formules à retenir pour $h=\mathbb{1}_{\{m\}}$.** $f_m(n) = -\frac{(n-1)!}{\lambda^n}p_m S_{n-1}$ pour $1\le n\le m$ ; $f_m(n) = \frac{(n-1)!}{\lambda^n}p_m T_n$ pour $n>m$ ; $\Delta f_m<0$ sur $\mathbb{N}\setminus\{0,m\}$ et, pour $m\ge1$, $\Delta f_m(m) = \frac{e^{-\lambda}}{\lambda}T_{m+1}+\frac{e^{-\lambda}}{m}S_{m-1}>0$.

## Partie V — Application probabiliste

**Rappel de cours.** Si $X$ et $Y$ sont indépendantes et d'espérance finie, $\mathbb{E}[XY] = \mathbb{E}X\,\mathbb{E}Y$. Une variable de Bernoulli de paramètre $r$ vaut 1 avec probabilité $r$ et 0 sinon : $\mathbb{E}X = r$. Ici $S = \sum_{k=1}^n X_k$ et $W_k = S-X_k = \sum_{j\ne k}X_j$ est indépendante de $X_k$.

### Q19
> [!INDICATION]
> On a $S = W_k+X_k$ et $X_k\in\{0,1\}$ : discuter ponctuellement selon $X_k=0$ ou $X_k=1$.

> [!INDICATION]
> $W_k$ est une fonction des $X_j$, $j\ne k$ : elle est indépendante de $X_k$. Penser à $\mathbb{E}[XY]=\mathbb{E}X\,\mathbb{E}Y$.

#### Solution
On a $S = W_k+X_k$ avec $X_k\in\{0,1\}$. Sur $\{X_k=0\}$, $X_kf(S)=0=X_kf(W_k+1)$ ; sur $\{X_k=1\}$, $S=W_k+1$ donc $X_kf(S)=f(W_k+1)=X_kf(W_k+1)$. D'où l'égalité ponctuelle

$$X_kf(S) = X_kf(W_k+1)$$

L'événement $\{W_k=j\}$ est la réunion disjointe des configurations des autres variables dont la somme vaut $j$. Par indépendance mutuelle, chacune de ces configurations est indépendante de $\{X_k=x\}$ pour $x\in\{0,1\}$. En sommant les probabilités, on obtient

$$P(W_k=j,X_k=x)=P(W_k=j)P(X_k=x).$$

Ainsi, $f(W_k)$ et $X_k$ sont indépendantes et bornées, d'où

$$\mathbb{E}[f(W_k)X_k] = \mathbb{E}[f(W_k)]\,\mathbb{E}[X_k] = r_k\,\mathbb{E}[f(W_k)]$$

> [!PIEGE]
> L'indépendance de $X_k$ et $W_k$ est cruciale : $W_k$ ne contient pas $X_k$. Ne pas écrire $\mathbb{E}[f(W_k)X_k] = r_k\mathbb{E}[f(W_k)]$ sans la justifier.

### Q20
> [!INDICATION]
> Écrire $Sf(S)=\sum_k X_k f(S)$ et utiliser Q19 ; pour le terme $\lambda f(S+1)$, écrire ponctuellement $f(S+1)=X_kf(W_k+2)+(1-X_k)f(W_k+1)$.

> [!INDICATION]
> Prendre les espérances (indépendance de $X_k$ et $W_k$), multiplier par $r_k$, sommer sur $k$ et retrancher les deux expressions.

#### Solution
D'une part $Sf(S) = \sum_{k=1}^n X_kf(S)$, donc par Q19 :

$$\mathbb{E}[Sf(S)] = \sum_{k=1}^n\mathbb{E}[X_kf(W_k+1)] = \sum_{k=1}^n r_k\mathbb{E}[f(W_k+1)]$$

D'autre part, ponctuellement, $f(S+1) = X_kf(W_k+2)+(1-X_k)f(W_k+1)$ ; par indépendance de $X_k$ et $W_k$ :

$$r_k\mathbb{E}[f(S+1)] = r_k^2\mathbb{E}[f(W_k+2)] + r_k(1-r_k)\mathbb{E}[f(W_k+1)]$$

En sommant sur $k$ (et en utilisant $\lambda = \sum_k r_k$) et en retranchant, il vient

$$\mathbb{E}[\lambda f(S+1)-Sf(S)] = \sum_{k=1}^n r_k^2\bigl(\mathbb{E}[f(W_k+2)]-\mathbb{E}[f(W_k+1)]\bigr)$$

et par Q19, $r_k^2\mathbb{E}[f(W_k+2)-f(W_k+1)] = r_k\mathbb{E}[X_k(f(W_k+2)-f(W_k+1))]$, d'où

$$\boxed{\mathbb{E}[\lambda f(S+1)-Sf(S)] = \sum_{k=1}^n r_k\,\mathbb{E}\bigl[X_k(f(W_k+2)-f(W_k+1))\bigr]}$$

### Q21
> [!INDICATION]
> Évaluer l'équation (2) satisfaite par $f_A\in S_{\mathbb{1}_A}$ au point $n=S$, puis prendre l'espérance des deux côtés.

> [!INDICATION]
> Prendre les valeurs absolues avant de passer au supremum sur les parties $A$ de $\mathbb{N}$.

#### Solution
Soit $A\subset\mathbb{N}$ et $f_A\in S_{\mathbb{1}_A}$ (bornée d'après Q9). L'équation (2) évaluée en $n=S$ donne ponctuellement

$$\lambda f_A(S+1)-Sf_A(S) = \mathbb{1}_A(S)-P_\lambda(A)$$

En prenant l'espérance :

$$\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)] = P(S\in A)-P_\lambda(A)$$

Par définition de $\operatorname{dist}$ :

$$\boxed{\operatorname{dist}(\operatorname{loi}(S),P_\lambda) = \sup_{A\subset\mathbb{N}}\bigl|\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]\bigr|}$$

### Q22
> [!INDICATION]
> Combiner Q21 et Q20 appliquées à $f_A$ ; appliquer (5) à $h=\mathbb{1}_A$ (fonction bornée, d'oscillation $\le1$) pour borner $|\Delta f_A(W_k+1)|$ (on a $W_k+1\ge1$).

> [!INDICATION]
> Terminer avec $\mathbb{E}[X_k]=r_k$ (Q19) pour faire apparaître $\sum r_k^2$.

#### Solution
Par Q21 et Q20 appliquées à $f_A\in S_{\mathbb{1}_A}$ :

$$\bigl|\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]\bigr| \le \sum_{k=1}^n r_k\,\mathbb{E}\bigl[X_k\,|\Delta f_A(W_k+1)|\bigr]$$

Comme $W_k+1\ge1$ et que (5) appliquée à $h=\mathbb{1}_A$ (oscillation $\le1$) donne $|\Delta f_A(j)|\le\frac{1-e^{-\lambda}}{\lambda}$ pour tout $j\ge1$ :

$$\bigl|\mathbb{E}[\lambda f_A(S+1)-Sf_A(S)]\bigr| \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k\mathbb{E}[X_k] = \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$$

$$\boxed{\operatorname{dist}(\operatorname{loi}(S),P_\lambda) \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2}$$

> [!METHODE]
> **Inégalité de Chen–Stein** : la distance en variation totale entre la loi d'une somme de Bernoulli indépendantes et la loi de Poisson de même paramètre $\lambda$ est bornée par $\frac{1-e^{-\lambda}}{\lambda}\sum r_k^2$ ; elle est petite quand les $r_k$ sont petits (régime « beaucoup de petites contributions »).

#### Compléments de cours — Partie V

**Stein pour les sommes de Bernoulli.** Si $X_1,\dots,X_n$ sont indépendantes, $X_k\sim\mathrm{Bernoulli}(r_k)$, $S=\sum X_k$, $\lambda=\sum r_k$, alors pour toute partie $A$ de $\mathbb{N}$, avec $f_A$ solution de l'équation de Stein pour $\mathbb{1}_A$ :

$$|P(S\in A)-P_\lambda(A)| \le \frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$$

d'où la borne sur $\operatorname{dist}(\operatorname{loi}(S),P_\lambda)$. L'étape centrale est l'identité de Q20, qui exprime $\mathbb{E}[\lambda f(S+1)-Sf(S)]$ à l'aide des $W_k = S-X_k$. Pour chaque $k$, $W_k$ est indépendante de $X_k$.

## Bilan

**Méthodes à retenir** :

- **Identité de Stein de la loi de Poisson** : $\lambda p_n^{(\lambda)} = (n+1)p_{n+1}^{(\lambda)}$, d'où $\sum\lambda f(n+1)p_n^{(\lambda)} = \sum nf(n)p_n^{(\lambda)}$ pour $f$ bornée ; réciproquement cette identité caractérise $P_\lambda$ (Q5–Q6 : prendre $f=\mathbb{1}_{\{k\}}$, obtenir $q_k=\frac{\lambda}{k}q_{k-1}$, normaliser).
- **Résolution de l'équation de Stein** : paramètre libre $f(0)$, $f(1)$ imposée ; formules (3) (somme partielle) et (4) (queue), équivalentes car $\sum_k\tilde h(k)p_k^{(\lambda)} = 0$ ; bornitude par la queue $u_n\le\frac{1}{n-\lambda}$ pour $n>\lambda$ (Q7–Q9).
- **Cas indicatrice $h=\mathbb{1}_{\{m\}}$**. Pour $n\ge1$, $f_m(n)$ est négative jusqu'en $m$, positive ensuite. On a $\Delta f_m(n)<0$ pour $n\ne m$ et $\Delta f_m(m)>0$ si $m\ge1$ (Q13). La distinction des trois cas donne $\sup_{n\ge1}|\Delta f_m(n)|\le\frac{1-e^{-\lambda}}{\lambda}$ (Q10–Q14).
- **Cas général et superposition**. On a $S_h = S_{h^+}$ (Q15). Pour $n\ge1$, la borne $|f_m(n)|\le\frac{p_m}{np_n}$ (Q16) permet d'écrire $f(n)=\sum_m h^+(m)f_m(n)$ (Q17). En isolant le seul terme éventuellement strictement positif, d'indice $m=n$, on obtient (5) (Q18).
- **Application** : Q19–Q22, inégalité de Chen–Stein $\operatorname{dist}(\operatorname{loi}(S),P_\lambda)\le\frac{1-e^{-\lambda}}{\lambda}\sum r_k^2$.

**Pré-requis à revoir** : série exponentielle et queues de séries, convergence absolue et changements d'indice, récurrence linéaire d'ordre 1, loi de Poisson (définition, espérance $\lambda$), indépendance et espérance d'un produit, distance en variation totale.

**Questions classiques transposables à d'autres sujets** : Q2 (variation totale de lois à deux points), Q5–Q6 (identité caractéristique de Poisson), Q7–Q8 (résolution d'une récurrence à l'aide de sommes partielles et de restes), Q9 (bornitude via la queue), Q12–Q14 (étude du signe et du sup de $\Delta f_m$), Q19–Q20 (lemme de $W_k = S-X_k$), Q22 (borne de Chen–Stein).
