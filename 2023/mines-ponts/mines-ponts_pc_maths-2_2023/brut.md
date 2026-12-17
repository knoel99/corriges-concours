# Mines-Ponts PC — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/79c34cca8e231019a424c35fdd60021dc7b532ca#diff-deb8758debbe003420ffb44ed1b917b6c771dbfd1f405c67e1f9877fc2b0c59e) |

## Présentation du sujet

L’épreuve, d’une durée de 3 heures sans calculatrice, étudie en 21 questions une chaîne de Markov en temps continu. Les préliminaires construisent les matrices $H_t$ à partir d’un noyau $K$. La partie 1 en donne une interprétation probabiliste. La partie 2 établit une inégalité spectrale que la partie 3 applique à $I_N-K$ pour déterminer la limite de $H_t$ et majorer l’erreur de convergence.

On abrège $K[i,j]$ en $K_{ij}$, $\pi[i]$ en $\pi_i$ et $X[i]$ en $x_i$.

## Préliminaires

### Q1
#### Solution

Pour chaque $i$, le coefficient $(AU)[i]$ est la somme des coefficients de la ligne $i$ de $A$, puisque toutes les coordonnées de $U$ valent $1$. Ainsi, **$(\mathrm{M}_2)$ équivaut à $AU=U$**.

Si $A$ et $B$ sont des noyaux de Markov, chaque coefficient de $AB$ est une somme de produits de réels positifs ou nuls. De plus, $BU=U$, donc $(AB)U=AU=U$. Les deux conditions sont vérifiées : **$AB$ est un noyau de Markov**.

### Q2
#### Solution

La matrice $K^0=I_N$ est un noyau de Markov. Si $K^n$ en est un, le produit $K^nK$ en est encore un d’après Q1. Par récurrence, **$K^n$ est un noyau de Markov pour tout $n\in\mathbb N$**.

### Q3
#### Solution

Par Q2, chaque coefficient de $K^n$ est positif ou nul et majoré par la somme de sa ligne, qui vaut $1$. Ainsi, pour tout réel $t$,
$$\left|\frac{t^n K^n[i,j]}{n!}\right|\leq \frac{|t|^n}{n!}.$$
La série majorante a pour somme $e^{|t|}$. La série demandée est donc **absolument convergente**.

### Q4
#### Solution

Pour $t\geq 0$, tous les termes définissant les coefficients de $H_t$ sont positifs ou nuls. Comme $K^nU=U$, la convergence coefficient par coefficient donne
$$\begin{aligned}
H_tU
&=e^{-t}\sum_{n=0}^{\infty}\frac{t^n}{n!}K^nU\\
&=e^{-t}\left(\sum_{n=0}^{\infty}\frac{t^n}{n!}\right)U\\
&=U.
\end{aligned}$$
D’après Q1, **$H_t$ est un noyau de Markov**. En particulier, la définition donne $H_0=I_N$.

### Q5
#### Solution

Posons $F(t)=e^tH_t$. Dans le produit des séries donnant $F(t)$ et $F(s)$, le produit matriciel au couple d’indices $(m,n)$ fait intervenir $K^mK^n=K^{m+n}$. Chacun de ses coefficients, facteurs scalaires compris, est majoré en valeur absolue par $t^ms^n/(m!n!)$ pour $t,s\geq0$. La somme double des majorants est finie. On peut donc regrouper par $\ell=m+n$ :
$$\begin{aligned}
F(t)F(s)
&=\sum_{\ell=0}^{\infty}
\left(\sum_{m=0}^{\ell}\frac{t^ms^{\ell-m}}{m!(\ell-m)!}\right)K^\ell\\
&=\sum_{\ell=0}^{\infty}\frac{(t+s)^\ell}{\ell!}K^\ell\\
&=F(t+s).
\end{aligned}$$
La deuxième égalité vient de la formule du binôme. En multipliant par $e^{-(t+s)}$, on obtient
$$\boxed{H_{t+s}=H_tH_s}$$

## Partie 1 - Modélisation probabiliste

### Q6
#### Solution

Pour chaque état de départ $i$, les $p_{ij}$ sont, par définition du modèle, les probabilités des différents états d’arrivée après une impulsion. Ces issues sont incompatibles et exhaustives. Les $p_{ij}$ sont donc positifs ou nuls et leur somme sur $j$ vaut $1$. Ainsi, **$K$ est un noyau de Markov**.

### Q7
#### Solution

Notons $L_n$ le vecteur ligne de la loi de $Z_n$. En décomposant selon l’état après $n$ impulsions, on obtient
$$\mathbb P(Z_{n+1}=j)=\sum_{i=1}^N\mathbb P(Z_n=i)K_{ij}.$$
En effet, pour un état de probabilité non nulle, on utilise la probabilité conditionnelle donnée ; pour un état de probabilité nulle, la probabilité conjointe est nulle.

Ainsi $L_{n+1}=L_nK$. Comme $L_0=E_1^{\mathsf T}$, une récurrence donne $L_n=E_1^{\mathsf T}K^n$. En lisant sa $j$-ième coordonnée :
$$\boxed{\mathbb P(Z_n=j)=K^n[1,j]}$$

### Q8
#### Solution

L’état observé est $Z_{Y_t}$. Dans le modèle où le comptage des impulsions est indépendant des choix de transition, conditionner par $Y_t=n$ ne change pas la loi de $Z_n$. Par la formule des probabilités totales, pour $t>0$,
$$\begin{aligned}
\mathbb P(A_{t,j})
&=\sum_{n=0}^{\infty}\mathbb P(Y_t=n)\mathbb P(Z_n=j\mid Y_t=n)\\
&=e^{-t}\sum_{n=0}^{\infty}\frac{t^n}{n!}K^n[1,j]\\
&=H_t[1,j].
\end{aligned}$$
À $t=0$, il n’y a aucune impulsion presque sûrement et $H_0=I_N$. Ainsi **$\mathbb P(A_{t,j})=H_t[1,j]$ pour tout $t\geq0$**, sous l’hypothèse de modélisation précisée ci-dessus. La seule loi marginale de $Y_t$, donnée explicitement dans la question, ne suffit pas à justifier la deuxième égalité.

## Partie 2 - Étude d’un endomorphisme autoadjoint

### Q9
#### Solution

D’après le théorème spectral, un endomorphisme autoadjoint d’un espace euclidien admet une base orthonormée de vecteurs propres ; ses valeurs propres sont réelles et ses sous-espaces propres sont deux à deux orthogonaux.

Pour un vecteur propre $v$ de valeur propre $\alpha$, on a $q_u(v)=\alpha\|v\|^2$. Comme $q_u(v)\geq0$ et $v\neq0$, **toutes les valeurs propres de $u$ sont positives ou nulles**.

### Q10
#### Solution

Choisissons une base orthonormée propre $(e_1,\ldots,e_N)$ avec $e_1$ dans le noyau et les autres valeurs propres rangées par ordre croissant à partir de $\lambda_2$. Si $x=\sum_k c_ke_k$, la simplicité de $0$ donne $p(x)=c_1e_1$. Par orthonormalité,
$$\begin{aligned}
q_u(x-p(x))
&=\sum_{k=2}^N\lambda_k c_k^2\\
&\geq\lambda_2\sum_{k=2}^N c_k^2.
\end{aligned}$$
La dernière somme est le carré de la norme de $x-p(x)$. D’où
$$\boxed{q_u(x-p(x))\geq\lambda_2\|x-p(x)\|^2}$$

## Partie 3 - Convergence de $H_t[i,j]$

### Q11
#### Solution

Par réversibilité puis par sommation de la ligne $j$ de $K$,
$$\begin{aligned}
(\pi K)[j]
&=\sum_{i=1}^N\pi_i K_{ij}\\
&=\pi_j\sum_{i=1}^N K_{ji}\\
&=\pi_j.
\end{aligned}$$
Ainsi $\boxed{\pi K=\pi}$.

### Q12
#### Solution

La forme donnée est bilinéaire et symétrique. Comme $\pi$ est une probabilité dont aucune coordonnée n’est nulle, tous les $\pi_i$ sont strictement positifs. La somme $\langle X,X\rangle=\sum_i\pi_i x_i^2$ est donc positive ou nulle et ne s’annule que si toutes les coordonnées de $X$ sont nulles. La forme est **un produit scalaire**.

### Q13
#### Solution

Le noyau de $u$ est le sous-espace propre de $K$ associé à $1$. Il contient $U$ par Q1 et est de dimension $1$ par simplicité de la valeur propre. Ainsi
$$\boxed{\ker u=\operatorname{Vect}(U)}$$

Pour $X,Y\in E$, la réversibilité donne
$$\begin{aligned}
\langle KX,Y\rangle
&=\sum_{i,j}\pi_iK_{ij}x_jy_i\\
&=\sum_{i,j}\pi_jK_{ji}x_jy_i\\
&=\langle X,KY\rangle.
\end{aligned}$$
L’endomorphisme associé à $K$ est donc autoadjoint, de même que l’identité. Par différence, **$u$ est autoadjoint**.

### Q14
#### Solution

Posons $w_{ij}=\pi_iK_{ij}$. Ses sommes sur $j$ valent $\pi_i$ par $(\mathrm M_2)$ ; ses sommes sur $i$ valent $\pi_j$ par Q11. En développant le carré, il vient
$$\begin{aligned}
\frac12\sum_{i,j}w_{ij}(x_i-x_j)^2
&=\sum_i\pi_ix_i^2-\sum_{i,j}w_{ij}x_ix_j\\
&=\langle (I_N-K)X,X\rangle.
\end{aligned}$$
Ainsi
$$\boxed{q_u(X)=\frac12\sum_{i=1}^N\sum_{j=1}^N(x_i-x_j)^2K_{ij}\pi_i}$$

Cette quantité est positive ou nulle. D’après Q9 et Q13, **$0$ est valeur propre simple et les autres valeurs propres sont strictement positives**. Elles sont même majorées par $2$ : l’inégalité $(x_i-x_j)^2\leq 2(x_i^2+x_j^2)$ donne $q_u(X)\leq2\|X\|^2$.

### Q15
#### Solution

Chaque coefficient de $F(t)=\sum_{n\geq0}t^nK^n/n!$ est une série entière de rayon infini par Q3. La dérivation terme à terme est donc valable sur $\mathbb R$ et donne
$$\begin{aligned}
F'(t)
&=\sum_{m=0}^{\infty}\frac{t^m}{m!}K^{m+1}\\
&=KF(t).
\end{aligned}$$
En dérivant $\psi_X(t)=e^{-t}F(t)X$, on obtient, pour tout réel $t$,
$$\boxed{\psi_X'(t)=-(I_N-K)H_tX}$$

### Q16
#### Solution

Le produit scalaire étant bilinéaire et symétrique, $\phi_X$ est dérivable sur $\mathbb R$ et
$$\begin{aligned}
\phi_X'(t)
&=2\langle\psi_X'(t),\psi_X(t)\rangle\\
&=-2\langle u(H_tX),H_tX\rangle.
\end{aligned}$$
Ainsi $\boxed{\phi_X'(t)=-2q_u(H_tX)}$.

### Q17
#### Solution

Le vecteur $U$ est unitaire puisque $\sum_i\pi_i=1$. La projection sur le noyau vaut donc $p(X)=\langle X,U\rangle U$. Pour $t\geq0$, on a $H_tU=U$ par Q4. Par autoadjonction de $H_t$,
$$\begin{aligned}
\langle H_tX,U\rangle
&=\langle X,H_tU\rangle\\
&=\langle X,U\rangle.
\end{aligned}$$
Il en résulte que $\boxed{p(H_tX)=p(X)}$.

### Q18
#### Solution

Posons $Y=X-p(X)$. Comme $p(Y)=0$, Q17 donne $p(H_tY)=0$. La question 10 s’applique donc à $H_tY$ lui-même. Avec Q16, on obtient
$$\boxed{\phi_Y'(t)\leq-2\lambda\phi_Y(t)}$$
Ici $\lambda>0$ existe puisque $N\geq2$ et que $0$ est valeur propre simple de l’endomorphisme autoadjoint positif $u$.

La dérivée de $t\mapsto e^{2\lambda t}\phi_Y(t)$ vaut $e^{2\lambda t}(\phi_Y'(t)+2\lambda\phi_Y(t))\leq0$. Cette fonction est donc décroissante. Or $\phi_Y(0)=\|Y\|^2$, et $H_tp(X)=p(X)$ puisque $p(X)$ est proportionnel à $U$. Il vient
$$\boxed{\|H_tX-p(X)\|^2\leq e^{-2\lambda t}\|X-p(X)\|^2}$$

### Q19
#### Solution

On a $p(E_i)=\pi_iU$ et $\|E_i\|^2=\pi_i$. Par orthogonalité,
$$\|E_i-p(E_i)\|^2=\pi_i-\pi_i^2\leq\pi_i.$$
En appliquant Q18 à $E_i$ et en prenant les racines carrées, on obtient
$$\boxed{\|H_tE_i-\pi_iU\|\leq e^{-\lambda t}\sqrt{\pi_i}}$$

### Q20
#### Solution

Posons $\Pi=U\pi$ et $s=t/2$. Toutes les lignes de $\Pi$ valent $\pi$, et $\Pi^2=\Pi$ car $\pi U=1$. On a $H_s\Pi=\Pi$ puisque $H_sU=U$. De plus, Q11 donne $\pi K^n=\pi$ pour tout $n$, donc $\pi H_s=\pi$ par sommation de la série. Ainsi $\Pi H_s=\Pi$.

En développant le carré et en utilisant Q5, on trouve
$$\begin{aligned}
(H_s-\Pi)^2
&=H_s^2-H_s\Pi-\Pi H_s+\Pi^2\\
&=H_t-\Pi.
\end{aligned}$$
La lecture du coefficient $(i,j)$ donne
$$\boxed{H_t[i,j]-\pi_j=\sum_{k=1}^N(H_{t/2}[i,k]-\pi_k)(H_{t/2}[k,j]-\pi_j)}$$

### Q21
#### Solution

Avec $s=t/2$, posons $V_r=H_sE_r-\pi_rU$. La réversibilité de $H_s$ entraîne
$$H_s[i,k]-\pi_k=\frac{\pi_k}{\pi_i}(H_s[k,i]-\pi_i).$$
Par Q20, on a donc $H_t[i,j]-\pi_j=\langle V_i,V_j\rangle/\pi_i$. Par Cauchy-Schwarz puis Q19,
$$\begin{aligned}
|H_t[i,j]-\pi_j|
&\leq\frac{\|V_i\|\,\|V_j\|}{\pi_i}\\
&\leq\frac{e^{-2\lambda s}\sqrt{\pi_i\pi_j}}{\pi_i}.
\end{aligned}$$
D’où la majoration demandée :
$$\boxed{|H_t[i,j]-\pi[j]|\leq e^{-\lambda t}\sqrt{\frac{\pi[j]}{\pi[i]}}}$$
Comme $\lambda>0$, on en déduit
$$\boxed{\lim_{t\to+\infty}H_t[i,j]=\pi[j]}$$

## Bilan

La composante constante $p(X)=(\pi X)U$ est conservée. La norme de la composante orthogonale décroît au moins au taux exponentiel $\lambda$, plus petite valeur propre non nulle de $I_N-K$. Ainsi $H_t$ converge coefficient par coefficient vers $U\pi$ : la loi limite est la même pour chaque état initial.
