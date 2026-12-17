# Centrale-Supélec PSI — Maths 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, calculatrice autorisée. Elle étudie le risque que le nombre cumulé d'erreurs d'un processus industriel dépasse un seuil proportionnel à sa durée de fonctionnement. La partie I donne un équivalent de cette probabilité pour des erreurs indépendantes de loi de Poisson. La partie II établit des propriétés spectrales des matrices strictement positives. La partie III les applique à une chaîne de Markov pour obtenir une majoration exponentielle et en estimer le taux.

## Partie I — Cas de la loi de Poisson

**I.A**

### Q1
#### Solution
Par indépendance mutuelle, le vecteur $(X_1,\ldots,X_n)$ est indépendant de $X_{n+1}$. La somme $S_n$ étant une fonction de ce vecteur, **$S_n$ et $X_{n+1}$ sont indépendantes**.

### Q2
#### Solution
La série exponentielle converge absolument pour tout argument réel. Pour tout $t\in\mathbb R$,
$$
\begin{aligned}
G_{X_1}(t)
&=\sum_{r=0}^{\infty}t^r\,\mathbb P(X_1=r)\\
&=e^{-1/2}\sum_{r=0}^{\infty}\frac{(t/2)^r}{r!}.
\end{aligned}
$$
Ainsi,
$$\boxed{G_{X_1}(t)=e^{(t-1)/2}}$$

### Q3
#### Solution
Les $t^{X_j}$ sont indépendantes et intégrables, puisque $G_{X_j}(|t|)$ est fini d'après Q2. L'espérance de leur produit se factorise. Les variables $X_j$ ayant même loi, on obtient
$$\boxed{G_{S_n}(t)=\mathbb E\!\left(\prod_{j=1}^n t^{X_j}\right)=\bigl(G_{X_1}(t)\bigr)^n}$$

### Q4
#### Solution
D'après Q2 et Q3,
$$
G_{S_n}(t)=e^{-n/2}\sum_{r=0}^{\infty}\frac{(n/2)^r}{r!}t^r.
$$
Le coefficient de $t^r$ est $\mathbb P(S_n=r)$. On reconnaît donc la loi
$$\boxed{S_n\sim\mathcal P(n/2)}$$

**I.B**

### Q5
#### Solution
L'événement $S_n>n$ correspond aux valeurs $n+k$ pour $k\ge1$. Par Q4,
$$
\mathbb P(S_n>n)=e^{-n/2}\sum_{k=1}^{\infty}\frac{(n/2)^{n+k}}{(n+k)!}.
$$
En multipliant par $n!(2/n)^n$, on trouve
$$\boxed{n!\left(\frac2n\right)^n\mathbb P(S_n>n)=e^{-n/2}\sum_{k=1}^{\infty}\frac{n!\,n^k}{(n+k)!}\,2^{-k}}$$

### Q6
#### Solution
Le quotient de factorielles s'écrit
$$
\frac{n!\,n^k}{(n+k)!}=\prod_{j=1}^k\frac{n}{n+j}.
$$
Chacun des $k$ facteurs est compris entre $n/(n+k)$ et $1$. Ils sont positifs, donc
$$\boxed{\left(\frac{n}{n+k}\right)^k\le\frac{n!\,n^k}{(n+k)!}\le1}$$

### Q7
#### Solution
Sur $[0,+\infty[$, on a $0\le u_k(x)\le 2^{-k}$, avec égalité à droite pour $x=0$. Ainsi $\|u_k\|_\infty=2^{-k}$. La série de ces normes a pour somme $1$ : **la série $\sum_{k\ge1}u_k$ converge normalement sur $[0,+\infty[$**.

### Q8
#### Solution
La convergence normale assure la convergence en $1/n$ pour tout $n\ge1$, et la convergence uniforme sur $[0,+\infty[$. Les $u_k$ étant continues, leur somme $U$ est continue en $0$. Ainsi $U(1/n)\to U(0)$, d'où
$$\boxed{\lim_{n\to\infty}\sum_{k=1}^{\infty}\left(1+\frac{k}{n}\right)^{-k}2^{-k}=\sum_{k=1}^{\infty}2^{-k}=1}$$

### Q9
#### Solution
Par Q5, le quotient de $\mathbb P(S_n>n)$ par $\mathbb P(S_n=n)$ est la somme des termes $\frac{n!\,n^k}{(n+k)!}2^{-k}$ pour $k\ge1$. Q6 l'encadre entre $U(1/n)$ et $1$. Les deux bornes tendent vers $1$ d'après Q8. Par conséquent,
$$\boxed{\mathbb P(S_n>n)\sim\frac{e^{-n/2}}{n!}\left(\frac n2\right)^n}$$

### Q10
#### Solution
La formule de Stirling, $n!\sim\sqrt{2\pi n}(n/e)^n$, donne
$$
\mathbb P(S_n>n)\sim\frac{1}{\sqrt{2\pi n}}\left(\frac{\sqrt e}{2}\right)^n.
$$
Puisque $e<4$, le choix $\alpha=\sqrt e/2$ appartient à $]0,1[$ et convient :
$$\boxed{\mathbb P(S_n>n)=O(\alpha^n)}$$

## Partie II — Quelques résultats sur les matrices

**II.A**

### Q11
#### Solution
Pour $x\ge0$, chaque composante $(Ax)_i=\sum_j a_{ij}x_j$ est une somme de termes positifs ou nuls. Si $x\ne0$, il existe $j_0$ tel que $x_{j_0}>0$ ; le terme $a_{ij_0}x_{j_0}$ est strictement positif pour chaque $i$. Ainsi **$Ax\ge0$ si $x\ge0$, et $Ax>0$ si, de plus, $x\ne0$**.

### Q12
#### Solution
Le produit de deux matrices strictement positives est strictement positif : chacun de ses coefficients est une somme de produits strictement positifs. Partant de $A>0$, une récurrence donne
$$\boxed{\forall k\ge1,\quad A^k>0}$$

### Q13
#### Solution
Si $\rho(A)=0$, le polynôme caractéristique de $A$ est $X^n$. Le théorème de Cayley-Hamilton donnerait $A^n=0$, contrairement à Q12. Donc **$\rho(A)>0$**. Les valeurs propres de $A/\rho(A)$ sont les $\lambda/\rho(A)$ pour $\lambda\in\operatorname{sp}(A)$ ; le maximum de leurs modules vaut
$$\boxed{\rho\bigl(A/\rho(A)\bigr)=1}$$

### Q14
#### Solution
Écrivons $A=PDP^{-1}$ avec $D$ diagonale complexe. Si $\rho(A)<1$, tous les coefficients diagonaux de $D$ sont de module strictement inférieur à $1$. Leurs puissances tendent vers $0$, donc $D^k\to0$. Par conséquent,
$$\boxed{A^k=PD^kP^{-1}\longrightarrow0}$$

**II.B — On suppose $\rho(A)=1$.**

### Q15
#### Solution
Comme $Ax=\lambda x$ avec $|\lambda|=1$, l'inégalité triangulaire donne, pour chaque $i$,
$$
\begin{aligned}
|x_i|&=\left|\sum_j a_{ij}x_j\right|\\
&\le\sum_j a_{ij}|x_j|.
\end{aligned}
$$
C'est l'inégalité vectorielle $\boxed{|x|\le A|x|}$.

### Q16
#### Solution
Posons $u=A|x|$ et $d=u-|x|$. Il suffit de supposer $d\ge0$ et $d\ne0$, même si certaines composantes de $d$ sont nulles. Par Q11, $u>0$ et $Ad>0$. Le nombre
$$
\varepsilon=\frac12\min_{1\le i\le n}\frac{(Ad)_i}{u_i}
$$
est strictement positif et vérifie $Ad>\varepsilon u$. Ainsi
$$\boxed{A^2|x|-A|x|>\varepsilon A|x|}$$

### Q17
#### Solution
Q16 donne $Au>(1+\varepsilon)u$, donc $Bu\ge u$. Comme $B$ est positive, elle préserve l'ordre : si $B^ku\ge u$, alors $B^{k+1}u\ge Bu\ge u$. Par récurrence,
$$\boxed{\forall k\ge1,\quad B^kA|x|\ge A|x|}$$

### Q18
#### Solution
Le rayon spectral de $B$ vaut $1/(1+\varepsilon)<1$. L'implication admise après Q14, sans hypothèse de diagonalisabilité, donne
$$\boxed{\lim_{k\to\infty}B^k=0}$$

### Q19
#### Solution
On aurait à la fois $B^ku\to0$ et $B^ku\ge u$ avec $u>0$, ce qui est impossible. L'écart $d$ est donc nul : $A|x|=|x|$. Comme $|x|\ne0$, **$1$ est valeur propre de $A$**.

**II.C — Toujours sous l'hypothèse $\rho(A)=1$.**

### Q20
#### Solution
Pour le vecteur propre $x$ de Q15, le vecteur $|x|$ est positif non nul. Par Q11 et Q19, $|x|=A|x|>0$. Ainsi **$|x|$ est un vecteur propre strictement positif associé à $1$**.

### Q21
#### Solution
Soit $\lambda$ une valeur propre de module $1$ et $x$ un vecteur propre associé. D'après Q19–Q20, tous les $x_j$ sont non nuls et il y a égalité dans l'inégalité triangulaire de Q15. Sur la première ligne, les $a_{1j}x_j$ ont donc tous le même argument. Comme $a_{1j}>0$, il en est de même des $x_j$. Il existe ainsi un scalaire $\omega$ de module $1$ tel que $x=\omega|x|$. On en déduit $Ax=\omega A|x|=x$, donc **$\lambda=1$ est la seule valeur propre de module $1$**.

### Q22
#### Solution
Tout vecteur propre non nul associé à $1$ a sa première coordonnée non nulle, par Q20 appliquée à ce vecteur. Sur $\ker(A-I_n)$, la forme linéaire $y\mapsto y_1$ est donc injective. L'espace est de dimension au plus $1$, et Q20 montre qu'il n'est pas nul. Ainsi
$$\boxed{\dim\ker(A-I_n)=1}$$

### Q23
#### Solution
Pour $A>0$ quelconque, la matrice $A/\rho(A)$ est strictement positive de rayon spectral $1$ d'après Q13. Q19–Q22 s'y appliquent. En multipliant ses valeurs propres par $\rho(A)$, sans changer les espaces propres correspondants, on obtient la **proposition 1** : **$\rho(A)$ est valeur propre dominante de $A$, et son espace propre est une droite dirigée par un vecteur strictement positif**.

**II.D — On suppose $A$ diagonalisable sur $\mathbb C$.**

### Q24
#### Solution
Notons $\rho=\rho(A)$. Pour $Y\in E_\lambda(A)$, on a
$$
Y_p=\left(\frac{\lambda}{\rho}\right)^pY.
$$
Si $\lambda\ne\rho$, la proposition 1 donne $|\lambda|<\rho$. Ainsi **$Y_p\to0$**.

### Q25
#### Solution
Par diagonalisabilité, $Y$ se décompose de façon unique sur les espaces propres complexes :
$$
Y=Y_\rho+\sum_{\lambda\in S}Y_\lambda,\qquad Y_\mu\in E_\mu(A).
$$
Les puissances de $A/\rho$ laissent $Y_\rho$ fixe et, par Q24, envoient chaque autre composante vers $0$. Ainsi **$Y_p$ converge vers $Y_\rho$, le projeté demandé**.

Pour $Y\ge0$, chaque $Y_p$ est réel positif, donc $Y_\rho\ge0$ par passage à la limite. Si $Y_\rho\ne0$, alors $AY_\rho>0$ par Q11. Comme $AY_\rho=\rho Y_\rho$ et $\rho>0$, **$Y_\rho$ est strictement positif**. Cela établit la proposition 2.

**II.E**

### Q26
#### Solution
Le polynôme caractéristique de $A$ est scindé sur $\mathbb C$. Il existe donc $P$ inversible et $T$ triangulaire supérieure telles que $A=PTP^{-1}$. Les coefficients diagonaux $\lambda_1,\ldots,\lambda_n$ de $T$ sont les valeurs propres de $A$ comptées avec leurs multiplicités algébriques. Ainsi **$A^k$ est semblable à $T^k$, triangulaire de diagonale $(\lambda_1^k,\ldots,\lambda_n^k)$**.

### Q27
#### Solution
Par invariance de la trace par similitude, $\operatorname{tr}(A^k)=\sum_i\lambda_i^k$. Si $d$ est la multiplicité algébrique de $\rho$, la dominance donne
$$
\frac{\operatorname{tr}(A^k)}{\rho^k}
=d+\sum_{\lambda_i\ne\rho}\left(\frac{\lambda_i}{\rho}\right)^k
\longrightarrow d>0.
$$
Les traces sont strictement positives par Q12. En prenant le quotient des expressions normalisées aux rangs $k+1$ et $k$, on obtient
$$\boxed{\lim_{k\to\infty}\frac{\operatorname{tr}(A^{k+1})}{\operatorname{tr}(A^k)}=\rho(A)}$$

## Partie III — Une inégalité pour les chaînes de Markov

**III.A — Justification de l'existence des lois $(\Pi_n)_{n\ge1}$**

### Q28
#### Solution
À état de départ $i$ fixé, les $q_{i,j}$ sont les probabilités d'une loi conditionnelle sur l'ensemble des états $0,\ldots,N$. Par conséquent,
$$\boxed{\forall i\in\{0,\ldots,N\},\quad\sum_{j=0}^N q_{i,j}=1}$$

### Q29
#### Solution
La formule des probabilités totales donne
$$
\mathbb P(X_{n+1}=j)=\sum_{i=0}^N q_{i,j}\,\mathbb P(X_n=i).
$$
Le membre de droite est la composante $j$ de $Q^\top\Pi_n$. Ainsi
$$\boxed{\Pi_{n+1}=Q^\top\Pi_n}$$

### Q30
#### Solution
Par itération de Q29,
$$\boxed{\Pi_n=(Q^\top)^{n-1}\Pi_1\qquad(n\ge1)}$$
À matrice de transition fixée, **la loi de $X_1$ détermine donc toutes les lois de $X_n$**.

**III.B — Définition de la fonction de taux $\lambda$**

### Q31
#### Solution
Pour tout réel $t$, chaque $q_{i,j}e^{jt}$ est strictement positif. La proposition 1 appliquée à $A(t)$ fournit la valeur propre dominante
$$\boxed{\gamma(t)=\rho(A(t))>0}$$

### Q32
#### Solution
Notons $\mathbf1$ le vecteur colonne dont toutes les composantes valent $1$. L'identité admise dans le texte écrit l'espérance sous la forme $\mathbf1^\top M^{n-1}Z(t)$ avec $M=A(t)$. Avec les lois en colonnes de Q29, la formule exacte de la chaîne prend $M=A(t)^\top$ : pour arriver en $j$, on somme sur $i$ les poids précédents multipliés par $q_{i,j}e^{jt}$. Dans les deux écritures, $M>0$ et $\rho(M)=\gamma(t)$, une transposition ne changeant pas le spectre.

Le vecteur $Z(t)$ est positif non nul. Ainsi $MZ(t)/\gamma(t)>0$. Pour $n\ge2$,
$$
\frac{M^{n-1}Z(t)}{\gamma(t)^{n-1}}
=\left(\frac{M}{\gamma(t)}\right)^{n-2}\frac{MZ(t)}{\gamma(t)}.
$$
La généralisation admise après Q25 assure une limite strictement positive. En sommant les composantes, on obtient $\mathbb E(e^{tS_n})/\gamma(t)^{n-1}\to c(t)>0$. Le logarithme de ce quotient, divisé par $n$, tend vers $0$, d'où
$$\boxed{\lim_{n\to\infty}\frac1n\ln\mathbb E(e^{tS_n})=\ln\gamma(t)=\lambda(t)}$$

**III.C — Programmes Python**

### Q33
#### Solution
```python
def puiss2k(M, k):
    B = M
    for _ in range(k):
        B = np.dot(B, B)
    return B
```

Après $r$ passages dans la boucle, `B` vaut $M^{2^r}$, par élévations successives au carré à partir de $M$. La fonction renvoie **$M^{2^k}$ en exactement $k$ produits matriciels**, y compris pour $k=0$.

### Q34
#### Solution
`n` vaut $N+1$ et `E[j]` vaut $e^{jt}$. En NumPy, le tableau unidimensionnel `E` multiplie la colonne $j$ de `Q` par `E[j]` : `A` représente donc $A(t)$. Ensuite, `B` représente $A(t)^{2^k}$ et `C` représente $A(t)^{2^k+1}$. La fonction renvoie
$$\boxed{\frac{\operatorname{tr}(A(t)^{2^k+1})}{\operatorname{tr}(A(t)^{2^k})}}$$
Par Q27, c'est **une approximation de $\gamma(t)$** lorsque $k$ est grand, en arithmétique exacte.

**III.D — Une majoration théorique et son interprétation**

### Q35
#### Solution
Posons $f_n(t)=n^{-1}\ln\mathbb E(e^{tS_n})$. Par convergence uniforme admise sur $\mathbb R_+$, il existe $n_0\ge1$ tel que, pour tout $n\ge n_0$, on ait $|f_n(t)-\lambda(t)|\le\varepsilon$ pour tout $t\ge0$. En multipliant la majoration de $f_n$ par $n$, on obtient
$$\boxed{\ln\mathbb E(e^{tS_n})\le n\bigl(\lambda(t)+\varepsilon\bigr)}$$

### Q36
#### Solution
Pour $t\ge0$, l'événement $\{S_n\ge nam\}$ est inclus dans $\{e^{tS_n}\ge e^{tnam}\}$. L'inégalité de Markov donne donc $\mathbb P(S_n\ge nam)\le e^{-tnam}\mathbb E(e^{tS_n})$. Par Q35, pour $n\ge n_0$,
$$\boxed{\mathbb P(S_n\ge nam)\le e^{-ntam}e^{n(\lambda(t)+\varepsilon)}}$$

### Q37
#### Solution
Le rang $n_0$ étant indépendant de $t$, on peut, pour $n\ge n_0$, prendre l'infimum en $t\ge0$ du membre de droite de Q36. La fonction $u\mapsto e^{-nu}$ étant continue et décroissante, cet infimum vaut $\exp[-n(\sup_{t\ge0}(tam-\lambda(t))-\varepsilon)]$. Par définition de $\lambda^*$,
$$\boxed{\mathbb P(S_n\ge nam)\le e^{-n(\lambda^*(am)-\varepsilon)}}$$

### Q38
#### Solution
Par linéarité de l'espérance, $m$ est la limite de $n^{-1}\sum_{k=1}^n\mathbb E(X_k)$ : c'est **le nombre moyen d'erreurs par instant sur une longue durée**. Il est strictement positif : pour $k\ge2$, $\mathbb P(X_k=1)\ge\min_i q_{i,1}>0$ par Q29, et $\mathbb E(X_k)\ge\mathbb P(X_k=1)$.

Comme $a>1$, on a $am>m$, donc $\lambda^*(am)>0$. Pour tout $h$ strictement compris entre $0$ et $\lambda^*(am)$, Q37 donne, en choisissant $\varepsilon$ assez petit, **$\mathbb P(S_n/n\ge am)\le e^{-nh}$ pour $n$ assez grand**. La moyenne observée a donc peu de chances de dépasser durablement son niveau moyen d'une proportion fixée : dans cette déviation supérieure, la borne précise la vitesse de décroissance que ne donnerait pas à elle seule une loi des grands nombres.

**III.E — Application numérique**

### Q39
#### Solution
Fixons $i$ et posons $F_i(t)=tx_i-\lambda(t)$. Le maximum des $F_i(t_j)$ est inférieur ou égal au supremum sur $\mathbb R_+$. Il l'approche si la grille contient un point où $F_i$ est proche de ce supremum : $\lambda$ est continue, comme limite uniforme des fonctions continues $f_n$, et on peut donc approcher une telle valeur par un maillage assez fin et assez étendu.

Si $\delta=\max_j|\widehat\lambda(t_j)-\lambda(t_j)|$, remplacer $\lambda$ par $\widehat\lambda$ déplace le maximum sur la grille d'au plus $\delta$. Ainsi
$$\boxed{\widehat\lambda^*(x_i)=\max_{1\le j\le K}\bigl(t_jx_i-\widehat\lambda(t_j)\bigr)}$$
est **une approximation sous réserve du choix de la grille et de la précision des valeurs**. Il n'y a pas de garantie pour une grille arbitraire ; en particulier, si $x_i>N$, la borne supérieure est infinie car $\lambda(t)\le Nt$ pour $t\ge0$.

### Q40
#### Solution
Le tableau donne un taux numériquement nul jusqu'à $4{,}70$ ($4{,}1\times10^{-12}$), puis nettement positif en $4{,}75$ ($5{,}1\times10^{-4}$). La transition théorique se produisant en $m$, l'encadrement approximatif est
$$\boxed{4{,}70\lesssim m\lesssim4{,}75}$$

La fonction $\lambda^*$ est croissante au sens large, comme supremum de fonctions affines de pentes $t\ge0$. La borne basse estimée donne $1{,}1\times4{,}70=5{,}17$. On lit donc le taux au point de grille inférieur $5{,}15$ : $\widehat\lambda^*(5{,}15)=4{,}1\times10^{-2}$. Un choix numérique ménageant une marge est
$$\boxed{h=3{,}0\times10^{-2}}$$

En effet, dès que $h<\lambda^*(1{,}1m)$, on choisit $\varepsilon>0$ de sorte que $\lambda^*(1{,}1m)-\varepsilon\ge h$. Q37 et l'inclusion de l'événement strict dans l'événement large donnent alors
$$\boxed{\forall n\ge n_0,\quad\mathbb P(S_n>1{,}1nm)\le e^{-nh}}$$
Le choix numérique repose sur la lecture approximative du tableau : sans contrôle des erreurs, celui-ci ne certifie pas à lui seul que $h<\lambda^*(1{,}1m)$.

## Bilan

Dans le modèle de Poisson, la probabilité de dépassement est équivalente à $(\sqrt e/2)^n/\sqrt{2\pi n}$. Dans le modèle markovien, c'est le rayon spectral de la matrice pondérée $A(t)$ qui détermine la croissance du moment exponentiel. L'optimisation en $t\ge0$ donne une majoration de la probabilité de dépassement, de taux exponentiel aussi proche de $\lambda^*(am)$ qu'on le souhaite par valeurs inférieures.
