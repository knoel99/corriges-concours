# Mines-Ponts PSI — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2023 : **3 heures, calculatrice et tout dispositif électronique interdits**. Le problème comporte **22 questions en trois parties**, réunies par un thème unique : la **distance en variation totale** entre distributions de probabilités sur $\mathbb{N}$, appliquée au nombre de points fixes d'une permutation aléatoire.

- **Partie 1 — Nombre de points fixes d'une permutation (Q1–Q9)** : dénombrement des dérangements, étude de la série entière $\sum \frac{d_n}{n!}x^n$, loi exacte du nombre $X_n$ de points fixes d'une permutation uniforme, puis convergence vers la loi de Poisson $\mathcal{P}(1)$ (ponctuelle en Q8, par les fonctions génératrices en Q9).
- **Partie 2 — Convergence en variation totale (Q10–Q15)** : propriétés de distance de $d_{VT}$ (Q10), calculs exacts (Q11–Q12), identité exacte de Q13, majoration de la queue de factorielle (Q14), et la vitesse de convergence $d_{VT}(p_{X_n},\pi_1) = O(2^n/(n+1)!) \to 0$ (Q15).
- **Partie 3 — Autres estimations (Q16–Q22)** : convolution de distributions (Q16–Q17), sous-additivité de $d_{VT}$ pour la convolution (Q18–Q19), théorème de Poisson $d_{VT}(\mathcal{B}(n,\lambda),\pi_{n\lambda}) \le n\lambda^2$ (Q20), convergence $\mathcal{B}(n,\alpha/n) \to \mathcal{P}(\alpha)$ (Q21), continuité lipschitzienne $\lambda \mapsto \pi_\lambda$ (Q22).

**Notions mobilisées** : dénombrement ; séries entières (produit de Cauchy, unicité des coefficients, rayon de convergence) ; séries numériques (série alternée, signe et majoration du reste) ; probabilités discrètes (Bernoulli, binomiale, Poisson ; espérance, variance ; fonction génératrice) ; interversion de sommes infinies (Tonelli, termes positifs).

**Difficulté et gestion du temps** : la partie 1 est classique et très guidée (compter environ 1 h) ; la partie 2 demande de la rigueur sur les sommes infinies et sur le signe des restes d'une série alternée (environ 1 h 15) ; la partie 3 est plus astucieuse (Q15 : somme de coefficients binomiaux ; Q22 : masse de Dirac) pour environ 45 min. **Questions abordables à ne pas manquer** : Q1–Q7 (résultats courts, réutilisés ensuite), Q10–Q12 (calculs directs), Q16–Q17 (convolution), Q20–Q21 (théorème de Poisson).

**Limite de la source** : le texte fourni est une extraction sans figures. Deux formules ont perdu des valeurs absolues à l'extraction (Q13 et Q18) ; les corrigés rétablissent la forme exacte, déductible du reste de l'énoncé (voir la revue).

## Partie 1 — Nombre de points fixes d'une permutation

Cette partie dénombre les permutations selon leurs points fixes, en déduit la loi exacte de $X_n$, puis sa limite quand $n \to +\infty$. **Rappels de cours** : produit de Cauchy de deux séries entières de rayon $\ge 1$ ; unicité des coefficients d'une série entière ; série alternée $\sum (-1)^i u_i$ à termes $u_i \downarrow 0$ : convergence, et la queue est du signe du premier terme, majorée par sa valeur absolue ; linéarité de l'espérance.

### Q1
> [!INDICATION]
> Une permutation est caractérisée par le $n$-uplet ordonné de ses images ; compter les choix successifs de $\sigma(1), \sigma(2), \dots$

> [!INDICATION]
> Pour le rayon : les coefficients $d_n/n!$ sont compris entre $0$ et $1$ (les dérangements sont des permutations). Conclure par comparaison avec une série géométrique.

#### Solution
Une permutation $\sigma$ de $[[1,n]]$ est déterminée par le $n$-uplet ordonné $(\sigma(1),\dots,\sigma(n))$, images toutes distinctes : $n$ choix pour $\sigma(1)$, $n-1$ pour $\sigma(2)$, etc. Donc

$$\boxed{|S_n| = n!}$$

Le nombre $d_n$ de dérangements vérifie $0 \le d_n \le n!$, donc $|a_n| = \frac{d_n}{n!} \le 1$. La série entière converge absolument pour $|x|<1$ par comparaison à $\sum |x|^n$, d'où

$$\boxed{R \ge 1}$$

> [!METHODE]
> Retenir : une série entière à coefficients bornés par $M$ a un rayon de convergence $\ge 1$.

### Q2
> [!INDICATION]
> Pour compter les permutations à exactement $k$ points fixes : choisir d'abord lesquels sont fixés, puis décrire ce qui se passe sur le complémentaire.

> [!INDICATION]
> Sur le complémentaire (cardinal $n-k$), la restriction doit être une bijection sans point fixe : reconnaître la définition d'un dérangement. Diviser par $n!$ pour la probabilité uniforme.

#### Solution
Choisir l'ensemble des $k$ points fixes : $\binom{n}{k}$ choix ; restreindre au complémentaire : $d_{n-k}$ dérangements possibles. D'où

$$\boxed{\binom{n}{k} d_{n-k}}$$

permutations, et

$$P_n(X_n = k) = \frac{\binom{n}{k}d_{n-k}}{n!}$$

$$\boxed{P_n(X_n = k) = \frac{d_{n-k}}{k!\,(n-k)!}}$$

> [!METHODE]
> Partitionner $S_n$ selon le nombre de points fixes est la clé de toute la partie 1 : $n! = \sum_{k=0}^{n}\binom{n}{k}d_{n-k}$ (on s'en ressert en Q3).

### Q3
> [!INDICATION]
> Calculer le produit de Cauchy $s(x)e^x$ ; au coefficient de $x^n$, faire apparaître $\sum_k \binom{n}{k}d_k$.

> [!INDICATION]
> Ce coefficient vaut $n!$ (Q2, après changement d'indice). Pour $R=1$ : utiliser la formule obtenue pour $s(x)$ et supposer $R>1$ pour aboutir à une contradiction.

#### Solution
Posons $a_n = \frac{d_n}{n!}$. Le coefficient de $x^n$ dans $s(x)e^x$ est

$$
\begin{aligned}
\sum_{k=0}^{n} \frac{d_k}{k!}\cdot\frac{1}{(n-k)!} &= \frac{1}{n!}\sum_{k=0}^{n}\binom{n}{k}d_k \\
&= \frac{n!}{n!} \\
&= 1
\end{aligned}
$$

(car $\sum_{k=0}^{n}\binom{n}{k}d_k = n!$ d'après Q2). Donc $s(x)e^x = \sum_{n\ge0}x^n = \frac{1}{1-x}$ pour $|x|<1$ :

$$\boxed{\forall x \in ]-1,1[,\quad s(x)e^x = \frac{1}{1-x}}$$

On en tire $s(x) = \frac{e^{-x}}{1-x}$ sur $]-1,1[$. Si $R>1$, $s$ serait développable en série entière au voisinage de $1$, donc bornée au voisinage de $1$ ; or $s(x) \to +\infty$ quand $x \to 1^-$. Contradiction, donc $R \le 1$, et avec Q1 :

$$\boxed{R = 1}$$

> [!PIEGE]
> Ne pas conclure $R=1$ seulement de $R\ge1$ : c'est la formule explicite $s(x)=e^{-x}/(1-x)$, qui a un pôle en $1$, qui donne $R\le1$.

### Q4
> [!INDICATION]
> Sur $]-1,1[$, écrire $(1-x)s(x)$ comme série entière et identifier ses coefficients avec ceux de $e^{-x}$ (unicité des coefficients).

> [!INDICATION]
> On obtient $a_0 = 1$ et une relation de récurrence $a_n - a_{n-1} = \dots$ ; sommer (télescopage).

#### Solution
Avec $a_n = \frac{d_n}{n!}$ :

$$(1-x)s(x) = a_0 + \sum_{n\ge1}(a_n-a_{n-1})x^n$$

et

$$e^{-x} = \sum_{n\ge0}\frac{(-1)^n}{n!}x^n$$

Par unicité des coefficients (égalité sur $]-1,1[$ des deux séries entières) :

$$a_0 = 1$$

et, pour tout $n\ge1$ :

$$a_n-a_{n-1} = \frac{(-1)^n}{n!}$$

Sommation télescopique :

$$\boxed{\frac{d_n}{n!} = \sum_{i=0}^{n}\frac{(-1)^i}{i!}}$$

### Q5
> [!INDICATION]
> Combiner directement Q2 et Q4.

#### Solution

$$
\begin{aligned}
P_n(X_n=k) &= \frac{d_{n-k}}{k!(n-k)!} \\
&= \frac{1}{k!}\cdot\frac{d_{n-k}}{(n-k)!}
\end{aligned}
$$

$$\boxed{\forall k \in [[0,n]],\quad P_n(X_n=k) = \frac{1}{k!}\sum_{i=0}^{n-k}\frac{(-1)^i}{i!}}$$

### Q6
> [!INDICATION]
> Compter les permutations telles que $\sigma(i)=i$ (resp. $\sigma(i)=i$ et $\sigma(j)=j$) : il reste à permuter librement les autres éléments.

> [!INDICATION]
> $U_iU_j$ vaut $1$ exactement quand $U_i=U_j=1$ : c'est une indicatrice, donc une Bernoulli dont le paramètre est $P(U_i=1, U_j=1)$.

#### Solution
Les permutations telles que $\sigma(i)=i$ s'identifient à $S_{n-1}$ :

$$
\begin{aligned}
P_n(U_i=1) &= \frac{(n-1)!}{n!} \\
&= \frac{1}{n}
\end{aligned}
$$

$$\boxed{U_i \sim \mathcal{B}\!\left(\frac{1}{n}\right)}$$

Si $i \ne j$, celles telles que $\sigma(i)=i$ et $\sigma(j)=j$ s'identifient à $S_{n-2}$ :

$$
\begin{aligned}
P_n(U_iU_j=1) &= \frac{(n-2)!}{n!} \\
&= \frac{1}{n(n-1)}
\end{aligned}
$$

$$\boxed{i \ne j \ \Longrightarrow\ U_iU_j \sim \mathcal{B}\!\left(\frac{1}{n(n-1)}\right)}$$

> [!PIEGE]
> $U_i$ et $U_j$ ne sont pas indépendantes : $E(U_iU_j) = \frac{1}{n(n-1)} \ne \frac{1}{n^2} = E(U_i)E(U_j)$. C'est ce qui fait toute la question Q7.

### Q7
> [!INDICATION]
> $X_n$ compte les points fixes, c'est la somme des $U_i$. L'espérance est linéaire (pas besoin d'indépendance).

> [!INDICATION]
> Pour la variance, développer $\left(\sum U_i\right)^2$ et utiliser $U_i^2 = U_i$ ainsi que Q6.

#### Solution

$$\boxed{X_n = \sum_{i=1}^{n} U_i}$$

$$
\begin{aligned}
E(X_n) &= \sum_{i=1}^{n}\frac{1}{n} \\
&= 1
\end{aligned}
$$

$$
\begin{aligned}
E(X_n^2) &= \sum_{i=1}^{n}E(U_i^2) + \sum_{i\ne j}E(U_iU_j) \\
&= 1 + n(n-1)\cdot\frac{1}{n(n-1)} \\
&= 2
\end{aligned}
$$

$$\boxed{E(X_n) = 1}$$

et, comme $E(X_n^2) = 2$ :

$$\boxed{V(X_n) = E(X_n^2) - E(X_n)^2}$$

$$\boxed{V(X_n) = 1}$$

> [!METHODE]
> Technique des indicatrices : $E(X_n)=\sum E(U_i)$ sans hypothèse d'indépendance ; pour la variance, il faut les produits deux à deux (Q6).

### Q8
> [!INDICATION]
> Passer à la limite $n\to+\infty$ dans la formule de Q5 (à $k$ fixé) ; reconnaître la somme de la série $\sum (-1)^i/i!$.

> [!INDICATION]
> Vérifier que les $y_k$ forment une distribution (somme 1) et reconnaître une loi usuelle.

#### Solution
Pour $k$ fixé et $n\ge k$ :

$$
\begin{aligned}
P_n(X_n=k) &= \frac{1}{k!}\sum_{i=0}^{n-k}\frac{(-1)^i}{i!} \\
&\xrightarrow[n\to+\infty]{} \frac{1}{k!}\sum_{i=0}^{+\infty}\frac{(-1)^i}{i!} \\
&= \frac{e^{-1}}{k!}
\end{aligned}
$$

$$\boxed{y_k = \frac{e^{-1}}{k!}}$$

On a $\sum_k y_k = e^{-1}e = 1$ et $y_k = e^{-1}\frac{1^k}{k!}$, donc

$$\boxed{Y \sim \mathcal{P}(1)}$$

### Q9
> [!INDICATION]
> Écrire $G_{X_n}(s) = \sum_k s^k P_n(X_n=k)$ et introduire la formule de Q5.

> [!INDICATION]
> Pour la limite : convergence simple de chaque terme (Q8), puis justifier l'interversion limite/somme par une domination : les sommes partielles de la série alternée $\sum (-1)^i/i!$ sont bornées par $1$, donc $|s^k P_n(X_n=k)| \le |s|^k/k!$ (théorème de Tannery).

#### Solution

$$G_{X_n}(s) = \sum_{k=0}^{n}s^k P_n(X_n=k)$$

$$\boxed{G_{X_n}(s) = \sum_{k=0}^{n}\frac{s^k}{k!}\sum_{i=0}^{n-k}\frac{(-1)^i}{i!}}$$

Pour $s \in \mathbb{R}$ fixé, $|s^k P_n(X_n=k)| \le \frac{|s|^k}{k!}$ et $\sum \frac{|s|^k}{k!} < +\infty$ : par convergence dominée (Tannery),

$$
\begin{aligned}
\lim_{n\to+\infty}G_{X_n}(s) &= \sum_{k=0}^{+\infty} y_k s^k \\
&= e^{-1}\sum_{k\ge0}\frac{s^k}{k!} \\
&= e^{s-1}
\end{aligned}
$$

Or $G_Y(s) = e^{s-1}$, donc :

$$\boxed{\forall s\in\mathbb{R},\quad \lim_{n\to+\infty}G_{X_n}(s) = G_Y(s)}$$

#### Compléments de cours — Partie 1

**Dérangements.** Le nombre $d_n$ de permutations de $[[1,n]]$ sans point fixe vérifie la formule explicite (obtenue ici par les séries entières, Q3–Q4) :
$$d_n = n!\sum_{i=0}^{n}\frac{(-1)^i}{i!}$$
C'est aussi la formule d'inclusion-exclusion appliquée aux événements « $i$ est fixé ». On en déduit $d_n \sim \frac{n!}{e}$.

**Produit de Cauchy et unicité.** Si $\sum a_n x^n$ et $\sum b_n x^n$ ont un rayon $\ge 1$, leur produit a un rayon $\ge 1$ et $\sum_n \left(\sum_{k=0}^n a_k b_{n-k}\right)x^n$ pour $|x|<1$. Deux séries entières égales sur un intervalle ouvert non vide ont mêmes coefficients.

**Série alternée.** Pour $\sum (-1)^i u_i$ avec $u_i \ge 0$ décroissant vers $0$ : la série converge, les sommes partielles encadrent la somme, et la queue $\sum_{i\ge m}(-1)^i u_i$ est du signe de $(-1)^m u_m$ et majorée par $u_m$ en valeur absolue. C'est ce qui fera le signe de Q13.

**Convergence vers la loi de Poisson $\mathcal{P}(1)$.** Q8 donne la convergence des probabilités ponctuelles ; Q9 la convergence des fonctions génératrices. Remarquer la cohérence : $E(X_n) = V(X_n) = 1$ (Q7), moyenne et variance de $\mathcal{P}(1)$.

## Partie 2 — Convergence en variation totale

Cette partie établit que $d_{VT}$ est une distance, la calcule dans des cas explicites, puis prouve quantitativement que $p_{X_n}$ tend vers $\pi_1$ en variation totale, à vitesse $O(2^n/(n+1)!)$. **Rappels de cours** : une distance vérifie positivité, séparation, symétrie, inégalité triangulaire ; $e^u \ge 1+u$ ; pour $k \ge n+1$, minorer $k!$ par $(n+1)!(n+2)^{k-n-1}$.

### Q10
> [!INDICATION]
> Positivité : claire. Majoration : inégalité triangulaire sur chaque $|x(k)-y(k)|$, puis utiliser que $x$ et $y$ somment à 1.

> [!INDICATION]
> Séparation : une somme de réels positifs est nulle ssi chaque terme est nul. Symétrie : évidente. Triangle : inégalité triangulaire terme à terme sur $|x(k)-z(k)| \le |x(k)-y(k)|+|y(k)-z(k)|$.

#### Solution
Par inégalité triangulaire :

$$
\begin{aligned}
2d_{VT}(x,y) &= \sum_{k\ge0}|x(k)-y(k)| \\
&\le \sum_{k\ge0}x(k) + \sum_{k\ge0}y(k) \\
&= 2
\end{aligned}
$$

$$\boxed{0 \le d_{VT}(x,y) \le 1}$$

$d_{VT}(x,y)=0$ entraîne $x(k)=y(k)$ pour tout $k$, donc $x=y$ ; réciproquement si $x=y$ alors $d_{VT}=0$ :

$$\boxed{d_{VT}(x,y)=0 \iff x=y}$$

Symétrie :

$$\boxed{d_{VT}(y,x)=d_{VT}(x,y)}$$

Inégalité triangulaire, terme à terme :

$$
\begin{aligned}
2d_{VT}(x,z) &= \sum_{k\ge0}|x(k)-z(k)| \\
&\le \sum_k \bigl(|x(k)-y(k)|+|y(k)-z(k)|\bigr) \\
&= 2d_{VT}(x,y)+2d_{VT}(y,z)
\end{aligned}
$$

$$\boxed{d_{VT}(x,z) \le d_{VT}(x,y)+d_{VT}(y,z)}$$

### Q11
> [!INDICATION]
> Écrire les distributions $p_X$ et $p_Y$ : seules les masses en $0$ et $1$ sont non nulles. Calculer la somme des deux écarts.

#### Solution
$p_X = (1-\lambda,\lambda,0,\dots)$ et $p_Y = (1-\mu,\mu,0,\dots)$ :

$$
\begin{aligned}
2d_{VT}(p_X,p_Y) &= |(1-\lambda)-(1-\mu)| + |\lambda-\mu| \\
&= 2|\lambda-\mu|
\end{aligned}
$$

$$\boxed{d_{VT}(p_X,p_Y) = |\lambda-\mu|}$$

### Q12
> [!INDICATION]
> Écrire $2d_{VT}(p_X,\pi_\lambda)$ comme somme des écarts en $k=0$, $k=1$, et la queue $k\ge2$. Déterminer les signes : comparer $e^{-\lambda}$ à $1-\lambda$ et à $1$. La queue de Poisson vaut $1-e^{-\lambda}(1+\lambda)$.

> [!INDICATION]
> Pour la minoration par $\lambda^2$ : utiliser $e^{-\lambda} \ge 1-\lambda$.

#### Solution

$$2d_{VT}(p_X,\pi_\lambda) = \bigl(e^{-\lambda}-(1-\lambda)\bigr) + \lambda(1-e^{-\lambda}) + \bigl(1-e^{-\lambda}-\lambda e^{-\lambda}\bigr)$$

$$\boxed{d_{VT}(p_X,\pi_\lambda) = \lambda(1-e^{-\lambda})}$$

Puis $1-e^{-\lambda} \le \lambda$ :

$$\boxed{d_{VT}(p_X,\pi_\lambda) \le \lambda^2}$$

> [!METHODE]
> Astuce utile : $d_{VT}(x,y) = \sum_{k\,:\,x(k)>y(k)}(x(k)-y(k))$ (somme des « excès »), car les masses totales sont égales. Ici, seule la masse en $1$ de la Bernoulli dépasse celle de la Poisson.

### Q13
> [!INDICATION]
> Exprimer $p_{X_n}(k)-\pi_1(k)$ avec Q5 et la somme $e^{-1}$ de la série alternée : faire apparaître la queue $S_{n-k+1} = \sum_{i\ge n-k+1}(-1)^i/i!$.

> [!INDICATION]
> Attention au signe : la queue d'une série alternée est du signe de son premier terme, donc sa valeur absolue vaut $(-1)^{n-k+1}S_{n-k+1}$. Pour $k>n$, $p_{X_n}(k)=0$ et l'écart vaut $\pi_1(k)=e^{-1}/k!$. Sommer.

#### Solution
Avec $a_m = \sum_{i=0}^m \frac{(-1)^i}{i!}$ et $S_m = e^{-1}-a_{m-1}$, pour $0\le k\le n$ :

$$
\begin{aligned}
p_{X_n}(k)-\pi_1(k) &= \frac{a_{n-k}-e^{-1}}{k!} \\
&= -\frac{S_{n-k+1}}{k!}
\end{aligned}
$$

La queue $S_m$ de la série alternée est du signe de $(-1)^m$ et $|S_m|\le 1/m!$, donc

$$
\begin{aligned}
\left|p_{X_n}(k)-\pi_1(k)\right| &= \frac{1}{k!}\left|S_{n-k+1}\right| \\
&= \frac{(-1)^{n-k+1}}{k!}S_{n-k+1}\quad(k\le n)
\end{aligned}
$$

et pour $k\ge n+1$ : $\left|p_{X_n}(k)-\pi_1(k)\right| = \frac{e^{-1}}{k!}$. En sommant :

$$\boxed{2d_{VT}(p_{X_n},\pi_1) = \sum_{k=0}^{n}\frac{1}{k!}\left|\sum_{i=n-k+1}^{+\infty}\frac{(-1)^i}{i!}\right| + e^{-1}\sum_{k=n+1}^{+\infty}\frac{1}{k!}}$$

> [!PIEGE]
> Sans la valeur absolue, l'identité est fausse (vérifié pour $n=1$ : $2d_{VT}(\delta_1,\pi_1) = 2-2e^{-1}$). Dans l'extraction du sujet, la barre de valeur absolue et le facteur $e^{-1}$ de la queue ont disparu ; la relation correcte est celle ci-dessus (voir la revue).

### Q14
> [!INDICATION]
> Pour $k\ge n+1$, minorer $k! = (n+1)!(n+2)\cdots k$ par $(n+1)!(n+2)^{k-n-1}$, puis sommer une série géométrique.

> [!INDICATION]
> Pour l'équivalent : écrire $r_n = \frac{1}{(n+1)!}\times(\text{parenthèse})$ ; encadrer la parenthèse entre $1$ et la somme de la série géométrique, qui tend vers $1$.

#### Solution

$$\frac{1}{k!} \le \frac{1}{(n+1)!\,(n+2)^{k-n-1}}\quad(k\ge n+1)$$

d'où, avec $j=k-n-1$ :

$$\boxed{r_n \le \frac{1}{(n+1)!}\sum_{j=0}^{+\infty}\frac{1}{(n+2)^j}}$$

Écrivons $r_n = \frac{1}{(n+1)!}\left(1+\frac{1}{n+2}+\frac{1}{(n+2)(n+3)}+\cdots\right)$ : la parenthèse est $\ge 1$ et $\le \frac{n+2}{n+1} \to 1$, donc elle tend vers $1$ :

$$\boxed{r_n \sim \frac{1}{(n+1)!}}$$

### Q15
> [!INDICATION]
> Majorer chaque queue alternée de Q13 par son premier terme : $|S_{n-k+1}| \le \frac{1}{(n-k+1)!}$.

> [!INDICATION]
> Poser $j=n-k$ et reconnaître $\frac{1}{(n-j)!(j+1)!} = \frac{1}{(n+1)!}\binom{n+1}{j+1}$ ; sommer les coefficients binomiaux avec la formule du binôme. La queue $e^{-1}r_n$ est négligeable devant $\frac{2^n}{(n+1)!}$.

#### Solution

$$
\begin{aligned}
\sum_{k=0}^{n}\frac{1}{k!}\left|S_{n-k+1}\right| &\le \sum_{k=0}^{n}\frac{1}{k!(n-k+1)!} \\
&= \sum_{j=0}^{n}\frac{1}{(n-j)!(j+1)!} \\
&= \frac{1}{(n+1)!}\sum_{j=0}^{n}\binom{n+1}{j+1} \\
&= \frac{2^{n+1}-1}{(n+1)!} \\
&\le \frac{2^{n+1}}{(n+1)!}
\end{aligned}
$$

et $e^{-1}r_n = O\!\left(\frac{1}{(n+1)!}\right)$ (Q14). En reportant dans Q13 :

$$2d_{VT}(p_{X_n},\pi_1) \le \frac{2^{n+1}}{(n+1)!} + O\!\left(\frac{1}{(n+1)!}\right)$$

$$\boxed{d_{VT}(p_{X_n},\pi_1) = O\!\left(\frac{2^n}{(n+1)!}\right)\quad(n\to+\infty)}$$

En particulier $d_{VT}(p_{X_n},\pi_1) \to 0$.

> [!METHODE]
> L'astuce est la reconnaissance de $\binom{n+1}{j+1}$ : dès qu'on a $\frac{1}{k!(n-k+1)!}$, penser à $\frac{(n+1)!}{k!(n-k+1)!} = \binom{n+1}{k}$ et à la somme $2^{n+1}$.

#### Compléments de cours — Partie 2

**Distance en variation totale.** Pour deux distributions $x,y$ sur $\mathbb{N}$, $d_{VT}(x,y) = \frac12\sum_k |x(k)-y(k)|$ est une distance, à valeurs dans $[0,1]$. Comme $\sum x(k) = \sum y(k) = 1$, on a aussi $d_{VT}(x,y) = \sum_{x(k)>y(k)}(x(k)-y(k))$ : seule compte la masse « en excès ». Interprétation (hors preuve ici) : c'est la probabilité que deux variables optimalement couplées diffèrent.

**Série alternée et queue de factorielle.** Pour $r_n = \sum_{k\ge n+1}\frac{1}{k!}$, l'encadrement $\frac{1}{(n+1)!} \le r_n \le \frac{1}{(n+1)!}\cdot\frac{n+2}{n+1}$ donne $r_n \sim \frac{1}{(n+1)!}$.

**De Q13 à Q15.** L'identité de Q13 exprime $2d_{VT}$ comme une somme de queues de série alternée (termes $k\le n$) plus la queue de Poisson (termes $k>n$). Les majorations de Q14–Q15 montrent que tout se concentre sur $\frac{1}{k!(n-k+1)!}$, dont la somme fait intervenir $2^{n+1}$ — d'où la vitesse $O(2^n/(n+1)!)$, bien meilleure qu'une simple convergence vers $0$.

## Partie 3 — Autres estimations de distances en variation totale

Cette partie généralise : la convolution de distributions, l'inégalité de sous-additivité de $d_{VT}$, le théorème de Poisson et la continuité de $\lambda \mapsto \pi_\lambda$. **Rappels de cours** : si $X,Y$ indépendantes à valeurs dans $\mathbb{N}$, $P(X+Y=k) = \sum_{i+j=k}P(X=i)P(Y=j)$ ; Tonelli : on peut réarranger les sommes de termes positifs ; formule du binôme.

### Q16
> [!INDICATION]
> Positivité claire. Pour la somme : développer $\sum_k (x*y)(k)$, poser $j = k-i$ et réarranger (termes positifs, Tonelli) ; faire le produit des deux sommes.

#### Solution

$$
\begin{aligned}
\sum_{k=0}^{+\infty}(x*y)(k) &= \sum_{k\ge0}\sum_{i=0}^{k}x(i)y(k-i) \\
&= \sum_{i\ge0}\sum_{j\ge0}x(i)y(j) \\
&= \left(\sum_i x(i)\right)\!\left(\sum_j y(j)\right) \\
&= 1
\end{aligned}
$$

$$\boxed{x*y \in D_N}$$

### Q17
> [!INDICATION]
> Écrire $P(X+Y=k)$ en partitionnant selon la valeur de $X$ (ou de $Y$) ; utiliser l'indépendance pour factoriser.

#### Solution

$$
\begin{aligned}
p_{X+Y}(k) &= \sum_{i+j=k}P(X=i,Y=j) \\
&= \sum_{i+j=k}P(X=i)P(Y=j)
\end{aligned}
$$

$$\boxed{p_{X+Y} = p_X * p_Y}$$

### Q18
> [!INDICATION]
> Pour chaque paire $(i,j)$ de somme $k$, écrire $x(i)y(j)-u(i)v(j) = y(j)(x(i)-u(i)) + u(i)(y(j)-v(j))$ (faire apparaître $u(i)y(j)$ au milieu).

> [!INDICATION]
> Conclure par l'inégalité triangulaire, avec les valeurs absolues.

#### Solution

$$(x*y)(k)-(u*v)(k) = \sum_{i+j=k}y(j)(x(i)-u(i)) + \sum_{i+j=k}u(i)(y(j)-v(j))$$

$$\boxed{\left|(x*y)(k)-(u*v)(k)\right| \le \sum_{i+j=k}y(j)|x(i)-u(i)| + \sum_{i+j=k}u(i)|y(j)-v(j)|}$$

### Q19
> [!INDICATION]
> Sommer l'inégalité de Q18 sur tous les $k$, réarranger (Tonelli) : chaque $|x(i)-u(i)|$ est multiplié par $\sum_j y(j) = 1$, et chaque $|y(j)-v(j)|$ par $\sum_i u(i) = 1$.

#### Solution

$$2d_{VT}(x*y,u*v) \le \sum_{i\ge0}|x(i)-u(i)|\sum_{j\ge0}y(j) + \sum_{j\ge0}|y(j)-v(j)|\sum_{i\ge0}u(i)$$

$$= 2d_{VT}(x,u) + 2d_{VT}(y,v)$$

$$\boxed{d_{VT}(x*y,u*v) \le d_{VT}(x,u) + d_{VT}(y,v)}$$

> [!METHODE]
> C'est l'analogue, pour la convolution, de l'inégalité triangulaire : on « transporte » l'erreur sur chaque facteur. C'est le ressort de Q20 et Q22.

### Q20
> [!INDICATION]
> Écrire $U$ comme somme de $n$ variables de Bernoulli i.i.d. ; par Q17, $p_U$ est la convolution $n$-ième des $p_{U_i}$.

> [!INDICATION]
> Montrer que $\pi_\lambda * \pi_\mu = \pi_{\lambda+\mu}$ (formule du binôme), donc $\pi_{n\lambda} = \pi_\lambda^{*n}$. Appliquer Q19 en cascade, puis Q12.

#### Solution
Avec $U = U_1+\dots+U_n$, $U_i$ i.i.d. $\mathcal{B}(\lambda)$ :

$$p_U = p_{U_1} * \cdots * p_{U_n}, \qquad \pi_{n\lambda} = \pi_\lambda * \cdots * \pi_\lambda$$

(car $\pi_\lambda*\pi_\mu = \pi_{\lambda+\mu}$ : $\sum_{i=0}^k \frac{e^{-\lambda}\lambda^i}{i!}\frac{e^{-\mu}\mu^{k-i}}{(k-i)!} = \frac{e^{-(\lambda+\mu)}(\lambda+\mu)^k}{k!}$). Par Q19 en récurrence :

$$
\begin{aligned}
d_{VT}(p_U,\pi_{n\lambda}) &\le \sum_{i=1}^{n}d_{VT}(p_{U_i},\pi_\lambda) \\
&\le n\lambda^2
\end{aligned}
$$

$$\boxed{d_{VT}(p_U,\pi_{n\lambda}) \le n\lambda^2}$$

### Q21
> [!INDICATION]
> Appliquer Q20 avec $\lambda = \alpha/n$ : $d_{VT}(p_{B_n},\pi_\alpha) \le \alpha^2/n \to 0$.

> [!INDICATION]
> Passer de la convergence en variation totale à la convergence des masses ponctuelles : $|p_{B_n}(k)-\pi_\alpha(k)| \le 2d_{VT}(p_{B_n},\pi_\alpha)$.

#### Solution

$$
\begin{aligned}
d_{VT}(p_{B_n},\pi_\alpha) &\le n\left(\frac{\alpha}{n}\right)^2 \\
&= \frac{\alpha^2}{n} \\
&\to 0
\end{aligned}
$$

Pour $k$ fixé :

$$
\begin{aligned}
\left|P(B_n=k)-e^{-\alpha}\frac{\alpha^k}{k!}\right| &= \left|p_{B_n}(k)-\pi_\alpha(k)\right| \\
&\le 2d_{VT}(p_{B_n},\pi_\alpha) \\
&\to 0
\end{aligned}
$$

$$\boxed{\forall k\in\mathbb{N},\quad \lim_{n\to+\infty}P(B_n=k) = e^{-\alpha}\frac{\alpha^k}{k!}}$$

### Q22
> [!INDICATION]
> Par symétrie, supposer $\beta > \alpha$ et poser $h = \beta-\alpha$. Écrire $\pi_\beta = \pi_\alpha * \pi_h$.

> [!INDICATION]
> Appliquer Q19 à $(\pi_\alpha, \delta_0, \pi_\alpha, \pi_h)$ où $\delta_0$ est la masse de Dirac en $0$ (élément neutre de $*$) : il reste à calculer $d_{VT}(\delta_0,\pi_h)$, puis conclure avec $e^{-h} \ge 1-h$.

#### Solution
Avec $\delta_0 \in D_N$ (loi de la variable constante $0$) :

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
2d_{VT}(\delta_0,\pi_h) &= (1-e^{-h}) + \sum_{k\ge1}\frac{e^{-h}h^k}{k!} \\
&= 2(1-e^{-h})
\end{aligned}
$$

donc $d_{VT}(\delta_0,\pi_h) = 1-e^{-h} \le h = |\beta-\alpha|$ :

$$\boxed{d_{VT}(\pi_\alpha,\pi_\beta) \le 1-e^{-|\beta-\alpha|} \le |\beta-\alpha|}$$

> [!PIEGE]
> Ne pas appliquer Q19 « brutalement » à $(\pi_\alpha,\pi_\beta)$ : il faut faire apparaître $\pi_\beta$ comme convolution dont un facteur est $\pi_\alpha$ — d'où l'astuce $\pi_\beta = \pi_\alpha*\pi_h$ et l'introduction de $\delta_0$.

#### Compléments de cours — Partie 3

**Convolution de lois discrètes.** Si $X,Y$ sont indépendantes à valeurs dans $\mathbb{N}$, alors $p_{X+Y} = p_X * p_Y$ (Q17). La convolution est commutative, associative, et admet pour élément neutre $\delta_0$. La famille des lois de Poisson est stable : $\pi_\lambda * \pi_\mu = \pi_{\lambda+\mu}$ (somme de Poissons indépendantes).

**Sous-additivité de $d_{VT}$ pour la convolution (Q18–Q19).** L'inégalité $d_{VT}(x*y,u*v) \le d_{VT}(x,u)+d_{VT}(y,v)$ se prouve en écrivant la différence des convolutions comme somme de deux écarts pondérés, puis par Tonelli. C'est l'outil qui « découple » les facteurs.

**Théorème de Poisson (loi des événements rares).** Q20–Q21 : $d_{VT}(\mathcal{B}(n,\lambda),\pi_{n\lambda}) \le n\lambda^2$, donc pour $\lambda = \alpha/n$, $d_{VT}(\mathcal{B}(n,\alpha/n),\pi_\alpha) \le \alpha^2/n \to 0$, ce qui entraîne la convergence ponctuelle $P(B_n=k) \to e^{-\alpha}\alpha^k/k!$. La borne $n\lambda^2$ est le « coût » de la comparaison Bernoulli/Poisson (Q12), accumulé sur $n$ facteurs indépendants.

**Continuité de $\lambda \mapsto \pi_\lambda$.** Q22 : $d_{VT}(\pi_\alpha,\pi_\beta) \le |\beta-\alpha|$ — la famille de Poisson est 1-lipschitzienne en variation totale, via la décomposition $\pi_\beta = \pi_\alpha * \pi_{\beta-\alpha}$ et la masse de Dirac.

## Bilan

**Méthodes à retenir** :

- Partitionner les permutations selon leurs points fixes : $\binom{n}{k}d_{n-k}$ (Q2), d'où $s(x) = \frac{e^{-x}}{1-x}$, $R=1$ (Q3) et $\frac{d_n}{n!} = \sum_{i=0}^n \frac{(-1)^i}{i!}$ (Q4, produit de Cauchy + unicité des coefficients).
- Variables indicatrices $U_i$ : loi de Bernoulli, produit deux à deux (Q6), puis $X_n = \sum U_i$, $E(X_n)=V(X_n)=1$ (Q7).
- Série alternée : la queue est du signe de son premier terme et majorée par sa valeur absolue — penser à la valeur absolue dans Q13 ; Tannery (convergence dominée pour les séries) en Q9.
- $d_{VT}$ est une distance sur $D_N$ à valeurs dans $[0,1]$ (Q10) ; $d_{VT}(\mathcal{B}(\lambda),\mathcal{B}(\mu)) = |\lambda-\mu|$ (Q11) ; $d_{VT}(\mathcal{B}(\lambda),\pi_\lambda) = \lambda(1-e^{-\lambda}) \le \lambda^2$ (Q12).
- Queue de factorielle : $r_n \sim \frac{1}{(n+1)!}$ (Q14) ; somme des $\frac{1}{k!(n-k+1)!}$ = $\frac{2^{n+1}-1}{(n+1)!}$ par les coefficients binomiaux (Q15), d'où $d_{VT}(p_{X_n},\pi_1) = O(2^n/(n+1)!) \to 0$.
- Convolution : $x*y \in D_N$ (Q16), $p_{X+Y} = p_X*p_Y$ (Q17), sous-additivité (Q19), théorème de Poisson $d_{VT}(\mathcal{B}(n,\lambda),\pi_{n\lambda}) \le n\lambda^2$ (Q20) et $\mathcal{B}(n,\alpha/n) \to \mathcal{P}(\alpha)$ (Q21) ; continuité $d_{VT}(\pi_\alpha,\pi_\beta) \le |\beta-\alpha|$ par la masse de Dirac (Q22).

**Pré-requis à revoir** : produit de Cauchy et rayon d'une série entière ; série alternée (signe et reste) ; espérance/variance d'une somme de variables (indicatrices) ; fonctions génératrices et théorème de Tannery ; manipulation des sommes infinies à termes positifs (Tonelli) ; lois usuelles discrètes et stabilité de la Poisson par somme.

**Questions classiques transposables à d'autres sujets** : Q2 (dénombrement par points fixes), Q4 (formule des dérangements), Q7 (indicatrices), Q9 (convergence de fonctions génératrices par Tannery), Q12 (distance Bernoulli/Poisson), Q14 (équivalent d'une queue de série), Q19 (sous-additivité de la variation totale), Q20–Q21 (théorème de Poisson), Q22 (lipschitzianité de la Poisson).

**Limites** : le sujet fourni est un texte sans figures ; les seules pertes d'extraction (valeurs absolues en Q13 et Q18) ont été rétablies par le calcul et sont signalées dans la revue.
