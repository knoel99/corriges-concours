# Centrale-Supélec MP — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/361296dcbcbe833e61b5ba746a43319e4cfd09dd#diff-f6b2cdf6425a0ed4d58b6aae124ee22aa97aaf8be6630d48e1dbc72bb5bc416d) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures, porte sur la répartition des valeurs propres de $M_n/\sqrt n$. Les coefficients de $M_n$ sont centrés, de variance $1$, de même loi et indépendants dans le triangle supérieur, diagonale comprise. Le triangle inférieur est déterminé par symétrie.

Pour une fonction $h$ et lorsque l'espérance existe, notons
$$L_n(h)=\frac1n\mathbb E\left[\sum_{i=1}^n h(\Lambda_{i,n})\right].$$
La fonctionnelle limite visée est
$$L(h)=\frac1{2\pi}\int_{-2}^2 h(x)\sqrt{4-x^2}\,dx.$$
On note $e_k:x\mapsto x^k$, avec $e_0=1$, et $[n]=\{1,\ldots,n\}$. La partie I établit une inégalité de comparaison des spectres ; la partie II calcule les nombres de Catalan. La partie III identifie les limites des moments dans le cas borné, puis la partie IV supprime la borne sur les coefficients.

## Partie I — Inégalité de Hoffman-Wielandt

### I.A

### Q1
#### Solution
Comme $QQ^\top=I_n$, la cyclicité de la trace donne
$$\begin{aligned}
\|PMQ\|_F^2&=\operatorname{tr}(PMM^\top P^\top)\\
&=\operatorname{tr}(P^\top P MM^\top)\\
&=\operatorname{tr}(MM^\top).
\end{aligned}$$
En prenant les racines carrées, $\boxed{\|PMQ\|_F=\|M\|_F}$.

### Q2
#### Solution
Le théorème spectral fournit $U,V$ orthogonales telles que $A=UD_AU^\top$ et $B=VD_BV^\top$. Alors $P=U^\top V$ est orthogonale et
$$U^\top(A-B)V=D_AP-PD_B.$$
Par Q1,
$$\boxed{\|A-B\|_F^2=\|D_AP-PD_B\|_F^2}$$

### Q3
#### Solution
Notons $a_i=\lambda_i(A)$ et $b_j=\lambda_j(B)$. Le coefficient $(i,j)$ de $D_AP-PD_B$ vaut $(a_i-b_j)p_{ij}$. Le carré de la norme de Frobenius étant la somme des carrés des coefficients, Q2 donne
$$\boxed{\|A-B\|_F^2=\sum_{i,j=1}^n p_{ij}^2(a_i-b_j)^2}$$

### I.B

### Q4
#### Solution
L'ensemble $\mathcal B_n(\mathbb R)$ contient $I_n$. Il est fermé, car défini par des inégalités larges et des égalités portant sur des fonctions linéaires continues. Il est borné, car chaque coefficient appartient à $[0,1]$. C'est donc un compact de l'espace de dimension finie $\mathcal M_n(\mathbb R)$. La forme linéaire $f$, continue, **y atteint son minimum**.

### Q5
#### Solution
Notons $\Delta=x(E_{ii}+E_{jk}-E_{ik}-E_{ji})$. Par linéarité,
$$\begin{aligned}
f(M+\Delta)-f(M)
&=x\bigl((a_i-b_i)^2+(a_j-b_k)^2-(a_i-b_k)^2-(a_j-b_i)^2\bigr)\\
&=2x(a_i-a_j)(b_k-b_i).
\end{aligned}$$
Le classement décroissant donne $a_i\ge a_j$ et $b_k\le b_i$. Comme $x\ge0$, **la variation est négative ou nulle**.

### Q6
#### Solution
Pour $h<i$, la ligne et la colonne $h$ sont nulles hors de la diagonale puisque $m_{hh}=1$. Comme $m_{ii}<1$, il existe $j,k>i$ tels que $m_{ji}>0$ et $m_{ik}>0$. Posons $x=\min(m_{ji},m_{ik})$ et effectuons le transfert de Q5. Les sommes de lignes et de colonnes sont inchangées, les coefficients restent positifs ou nuls et $f$ n'augmente pas.

Le transfert annule au moins un coefficient strictement positif hors diagonale de la ligne ou de la colonne $i$, sans en créer dans cette ligne ou cette colonne. Il laisse intactes les lignes et colonnes d'indices $h<i$. On peut recommencer tant que le coefficient diagonal $i$ est inférieur à $1$ ; le nombre de coefficients positifs considéré décroissant strictement, le processus est fini. **La matrice finale $M'$ est bistochastique, satisfait $f(M')\le f(M)$ et a ses $i$ premiers coefficients diagonaux égaux à $1$.**

### Q7
#### Solution
En répétant Q6, la longueur du préfixe de la diagonale égal à $1$ augmente strictement jusqu'à $n$. La matrice obtenue est alors $I_n$. Ainsi $f(I_n)\le f(M)$ pour toute matrice bistochastique $M$. Comme $I_n$ est admissible, et que le cas $n=1$ est immédiat,
$$\boxed{\min_{\mathcal B_n(\mathbb R)}f=f(I_n)}$$

### I.C

### Q8
#### Solution
Les lignes et les colonnes de $P$ étant unitaires, $S=(p_{ij}^2)_{i,j}$ est bistochastique. D'après Q3, $f(S)=\|A-B\|_F^2$. Comme seuls les coefficients diagonaux de $I_n$ sont non nuls et valent $1$,
$$f(I_n)=\sum_{i=1}^n(a_i-b_i)^2.$$
En appliquant Q7 à $S$, on obtient
$$\boxed{\sum_{i=1}^n\bigl(\lambda_i(A)-\lambda_i(B)\bigr)^2\le\|A-B\|_F^2}$$

## Partie II — Dénombrement des mots bien parenthésés

### II.A

### Q9
#### Solution
Un mot est bien parenthésé si et seulement si les deux signes sont aussi nombreux et qu'aucun préfixe ne contient plus de fermetures que d'ouvertures. Ces conditions sont nécessaires puisque chaque fermeture est appariée à une ouverture antérieure. Elles suffisent en associant chaque fermeture à la dernière ouverture encore libre. On obtient la liste suivante.

| Longueur | Mots bien parenthésés |
|---|---|
| 2 | `()` |
| 4 | `(())`, `()()` |
| 6 | `((()))`, `(()())`, `(())()`, `()(())`, `()()()` |

Ainsi **$C_1=1$, $C_2=2$ et $C_3=5$**.

### Q10
#### Solution
Il y a deux choix pour chacun des $2n$ caractères d'un mot quelconque, donc $C_n\le 2^{2n}$. Par comparaison avec la série géométrique de raison $4|x|$, la série entière converge absolument si $|x|<1/4$. **Son rayon est au moins égal à $1/4$.**

### Q11
#### Solution
Dans un mot non vide, la fermeture associée à la première ouverture termine le premier préfixe non vide équilibré. Cette coupure détermine uniquement la décomposition $(m)m'$. L'excès d'ouvertures sur les fermetures reste positif avant la coupure. Dans $m$, cet excès est donc positif ou nul après retrait de l'ouverture initiale et revient à zéro. Le suffixe $m'$ repart d'un excès nul et conserve les mêmes propriétés. Ainsi $m$ et $m'$ sont bien parenthésés, éventuellement vides.

Si $m$ a longueur $2i$, alors $m'$ a longueur $2(k-i-1)$. Réciproquement, tout couple de tels mots convient. En sommant les nombres de couples,
$$\boxed{C_k=\sum_{i=0}^{k-1}C_iC_{k-1-i}\qquad(k\ge1)}$$

### II.B

### Q12
#### Solution
Pour $|x|<1/4$, le produit de Cauchy est justifié par convergence absolue. D'après Q11,
$$\begin{aligned}
xF(x)^2&=\sum_{k\ge1}\left(\sum_{i=0}^{k-1}C_iC_{k-1-i}\right)x^k\\
&=F(x)-1.
\end{aligned}$$
Ainsi $\boxed{F(x)=1+xF(x)^2}$.

### Q13
#### Solution
Q12 donne
$$\bigl(2xF(x)-1\bigr)^2=1-4x.$$
Le membre de droite est strictement positif sur $]-1/4,1/4[$. **La fonction $x\mapsto 2xF(x)-1$ ne s'y annule pas.**

### Q14
#### Solution
Cette fonction est continue, ne s'annule pas et vaut $-1$ en $0$. Elle est donc négative sur tout l'intervalle. On a $2xF(x)-1=-\sqrt{1-4x}$. Pour $x\ne0$, on isole $F(x)$ puis on rationalise le numérateur ; la formule obtenue vaut aussi en $0$ puisque $F(0)=1$ :
$$\boxed{F(x)=\frac{2}{1+\sqrt{1-4x}}\qquad(|x|<1/4)}$$

### Q15
#### Solution
Dans la série binomiale de $(1-u)^{1/2}$, le coefficient de $u^j$ pour $j\ge1$ est négatif, car le facteur $(-1)^j$ se combine aux $j-1$ facteurs négatifs du coefficient binomial. Son calcul donne
$$\begin{aligned}
(-1)^j\binom{1/2}{j}
&=-\frac{\prod_{s=1}^{j-1}(2s-1)}{2^j\,j!}\\
&=-\frac{(2j-2)!}{2^{2j-1}(j-1)!\,j!}.
\end{aligned}$$
Le produit est vide pour $j=1$. La dernière égalité s'obtient en divisant $(2j-2)!$ par le produit de ses facteurs pairs, qui vaut $2^{j-1}(j-1)!$. D'où
$$\boxed{\sqrt{1-u}=1-\sum_{j=1}^\infty\frac{(2j-2)!}{2^{2j-1}(j-1)!\,j!}\,u^j\qquad(|u|<1)}$$
Le quotient des valeurs absolues de deux coefficients consécutifs tend vers $1$ : le rayon est $1$.

### Q16
#### Solution
Pour $0<|x|<1/4$, on a $F(x)=(1-\sqrt{1-4x})/(2x)$. En appliquant Q15 avec $u=4x$, le terme d'indice $j=n+1$ fournit le coefficient de $x^n$. Par unicité du développement,
$$\begin{aligned}
C_n&=\frac{4^{n+1}}{2}\frac{(2n)!}{2^{2n+1}n!\,(n+1)!}\\
&=\boxed{\frac{(2n)!}{(n+1)!\,n!}} .
\end{aligned}$$

## Partie III — Loi du demi-cercle, cas uniformément borné

### III.A

### Q17
#### Solution
L'intégrande $x^{2k+1}\sqrt{4-x^2}$ est impair et l'intervalle est symétrique. Ainsi $\boxed{m_{2k+1}=0}$.

### Q18
#### Solution
Avec $x=2\sin t$ et $t\in[-\pi/2,\pi/2]$, on a $\sqrt{4-x^2}=2\cos t$. Par conséquent,
$$\begin{aligned}
m_0&=\frac{4}{2\pi}\int_{-\pi/2}^{\pi/2}\cos^2t\,dt\\
&=\boxed{1}.
\end{aligned}$$

### Q19
#### Solution
Une primitive de $x\sqrt{4-x^2}$ est $-(4-x^2)^{3/2}/3$, nulle aux deux bornes. En intégrant par parties,
$$\begin{aligned}
m_{2k+2}&=\frac{2k+1}{6\pi}\int_{-2}^2 x^{2k}(4-x^2)^{3/2}\,dx\\
&=\frac{2k+1}{3}\bigl(4m_{2k}-m_{2k+2}\bigr).
\end{aligned}$$
En isolant le terme de gauche,
$$\boxed{m_{2k+2}=\frac{2(2k+1)}{k+2}\,m_{2k}}$$

### Q20
#### Solution
Q16 donne $C_{r+1}/C_r=2(2r+1)/(r+2)$. C'est le coefficient de la récurrence de Q19, avec la même valeur initiale $C_0=m_0=1$. Par récurrence et par Q17,
$$m_k=\begin{cases}C_{k/2}&\text{si }k\text{ est pair},\\0&\text{si }k\text{ est impair}.\end{cases}$$

### III.B

### Q21
#### Solution
Par le théorème spectral, $|\Lambda_{i,n}|\le\|M_n\|_F/\sqrt n\le K\sqrt n$. À $n$ fixé, la somme des puissances est donc intégrable. Pour $k\ge1$ et $\mathbf i=(i_1,\ldots,i_k)\in[n]^k$, posons $i_{k+1}=i_1$ et $X_{\mathbf i}=\prod_{s=1}^k X_{i_si_{s+1}}$. La trace d'une puissance est la somme des puissances des valeurs propres. Son développement par produit matriciel donne
$$\begin{aligned}
L_n(e_k)&=\frac{1}{n^{1+k/2}}\mathbb E[\operatorname{tr}(M_n^k)]\\
&=\frac{1}{n^{1+k/2}}\sum_{\mathbf i\in[n]^k}\mathbb E[X_{\mathbf i}].
\end{aligned}$$
Pour $k=0$, on utilise directement $\operatorname{tr}(M_n^0)=n$ : **$L_n(e_0)=1$**. Le développement en arêtes concerne désormais $k\ge1$.

### Q22
#### Solution
On choisit les $\ell$ sommets parmi $n$, puis les $k$ termes dans cet ensemble, le sommet de retour étant imposé. Autoriser des suites qui n'utilisent pas tous les sommets choisis majore le décompte. Il y a donc **au plus $\binom n\ell\ell^k\le n^\ell\ell^k$ cycles**, et aucun si $\ell>n$.

### Q23
#### Solution
Posons $d=\lfloor(k+1)/2\rfloor$. Comme $|X_{\mathbf i}|\le K^k$, Q22 donne
$$\begin{aligned}
\frac1{n^{1+k/2}}\sum_{|\mathbf i|\le d}|\mathbb E[X_{\mathbf i}]|
&\le K^k\sum_{\ell=1}^d\ell^k n^{\ell-1-k/2}\\
&\le\frac{K^k}{\sqrt n}\sum_{\ell=1}^d\ell^k .
\end{aligned}$$
À $k$ fixé, **la limite est nulle**.

### Q24
#### Solution
À chaque arête non ordonnée $\{u,v\}$ correspond la variable $X_{uv}=X_{vu}$. Si une arête ne paraît qu'une fois, sa variable, centrée, est indépendante du produit des autres facteurs par indépendance dans le triangle supérieur. En factorisant l'espérance, on obtient $\boxed{\mathbb E[X_{\mathbf i}]=0}$.

### Q25
#### Solution
Notons $a$ le nombre d'arêtes distinctes et $v=|\mathbf i|$. Chaque nouveau sommet après le premier est atteint par une arête distincte encore jamais parcourue, d'où $v\le a+1$. Pour un cycle de $\mathcal C_k$, les multiplicités donnent $k\ge2a+1$. Par conséquent,
$$\boxed{|\mathbf i|\le\frac{k+1}{2}}$$

### Q26
#### Solution
Dans $\mathcal B_k$, la longueur est le double du nombre d'arêtes distinctes ; **$\mathcal B_k$ est donc vide pour $k$ impair**. Les cycles de $\mathcal A_k$ contribuent pour zéro par Q24 et ceux de $\mathcal C_k$ ont une contribution totale normalisée tendant vers zéro par Q23 et Q25. Ainsi $\boxed{\lim_{n\to\infty}L_n(e_k)=0}$ pour $k$ impair.

### Q27
#### Solution
Écrivons $k=2r$. Il y a $r$ arêtes distinctes, donc $r$ ouvertures et $r$ fermetures. Dans tout préfixe du parcours, chaque fermeture correspond à une première traversée antérieure, distincte de celles des autres fermetures. Le nombre de fermetures n'excède donc jamais celui des ouvertures. **Le mot est bien parenthésé, de longueur $2r$.**

### Q28
#### Solution
Le cycle passe par $r+1$ sommets. Les $r$ découvertes de sommets après le départ nécessitent chacune une première traversée d'arête ; il n'y a que $r$ telles traversées. Toute ouverture mène donc à un sommet neuf.

Les arêtes traversées une seule fois jusqu'à l'instant courant forment un chemin simple du sommet initial au sommet courant. C'est vrai au départ ; une ouverture prolonge ce chemin et, lors d'une fermeture, la seule arête en attente incidente à l'extrémité est la dernière du chemin. Elle est alors parcourue en sens inverse et retirée.

Pour un mot fixé, le cycle est ainsi déterminé par la liste ordonnée des $r+1$ sommets dans l'ordre de découverte. Réciproquement, toute liste de sommets distincts convient : on avance au sommet neuf suivant à chaque ouverture et on revient au précédent du chemin à chaque fermeture. Les conditions sur les préfixes et sur la longueur garantissent un parcours bien défini, fermé, parcourant chaque arête deux fois. **Le nombre cherché est nul si $n<r+1$ ; sinon, il vaut**
$$\boxed{n(n-1)\cdots(n-r)}$$

### Q29
#### Solution
Dans $\mathcal B_{2r}$, on a $|\mathbf i|\le r+1$ et $\mathbb E[X_{\mathbf i}]=1$ : les $r$ variables d'arêtes distinctes sont indépendantes et leurs moments d'ordre deux valent $1$. Les cycles à au plus $r$ sommets sont négligeables par Q23. Il en est de même des cycles de $\mathcal C_{2r}$ par Q25, tandis que ceux de $\mathcal A_{2r}$ ont un poids nul. Pour $n\ge r+1$, Q27–Q28 donnent donc
$$L_n(e_{2r})=C_r\frac{n(n-1)\cdots(n-r)}{n^{r+1}}+o(1).$$
À $r$ fixé, le quotient tend vers $1$. Ainsi $\boxed{\lim_{n\to\infty}L_n(e_{2r})=C_r}$, résultat également vrai pour $r=0$ par Q21.

### III.C

### Q30
#### Solution
Pour $P=\sum_{k=0}^d c_k e_k$, la linéarité et les limites de Q26 et Q29, identifiées aux moments par Q20, donnent
$$\lim_{n\to\infty}L_n(P)=\sum_{k=0}^d c_k m_k.$$
Par définition des $m_k$, le membre de droite est $L(P)$. Ainsi **$L_n(P)\to L(P)$ pour tout polynôme $P$**.

### III.D

### Q31
#### Solution
Pour $|x|\ge A$, on a $|x|^{p+2q}\ge A^{p+2q}$. On multiplie par $|x|^p$, puis on somme l'inégalité obtenue pour les valeurs propres de module au moins $A$. En étendant la somme de droite à tous les indices et en prenant l'espérance,
$$\boxed{\mathbb E\left[\sum_{|\Lambda_{i,n}|\ge A}|\Lambda_{i,n}|^p\right]\le\frac1{A^{p+2q}}\mathbb E\left[\sum_{i=1}^n|\Lambda_{i,n}|^{2(p+q)}\right]}$$

### Q32
#### Solution
Notons $T_{n,p}(A)$ le membre de gauche de Q31 divisé par $n$. Par Q31, on a
$$0\le T_{n,p}(A)\le A^{-p-2q}L_n(e_{2(p+q)}).$$
Pour $q$ fixé, le majorant tend, par Q30, vers $A^{-p-2q}m_{2(p+q)}$. Comme $|x|\le2$ sur le domaine de $L$ et $m_0=1$, on a
$$A^{-p-2q}m_{2(p+q)}\le\frac{4^p}{A^p}\left(\frac4{A^2}\right)^q.$$
Soit $\varepsilon>0$. Comme $A>2$, on peut fixer $q$ de sorte que cette dernière borne soit inférieure à $\varepsilon/2$. Pour $n$ assez grand, le majorant de $T_{n,p}(A)$ est alors inférieur à $\varepsilon$. Ainsi $\boxed{T_{n,p}(A)\to0}$.

### Q33
#### Solution
Écrivons $P(x)=\sum_{j=0}^p c_jx^j$, avec $p=0$ et $c_0=0$ si $P=0$. Si $|x|\ge A>2$, toutes les puissances $|x|^j$ pour $0\le j\le p$ sont majorées par $|x|^p$. Ainsi
$$\boxed{|f(x)-P(x)|\le\left(\|f\|_\infty+\sum_{j=0}^p|c_j|\right)|x|^p}$$

### Q34
#### Solution
Avec la constante $D$ de Q33, l'espérance normalisée de la somme de $|f-P|(\Lambda_{i,n})$ sur $|\Lambda_{i,n}|\ge A$ est positive ou nulle et majorée par $D T_{n,p}(A)$. **Elle tend vers zéro** par Q32.

### III.E

### Q35
#### Solution
Fixons $A>2$ et $\varepsilon>0$. Par le théorème de Weierstrass, il existe $P$ tel que $\sup_{[-A,A]}|f-P|\le\varepsilon$. Les termes de module spectral inférieur à $A$ contribuent à $L_n(|f-P|)$ pour au plus $\varepsilon$. La contribution des autres termes tend vers zéro d'après Q34. Par ailleurs, $|L(P)-L(f)|\le\varepsilon$ car $[-2,2]\subset[-A,A]$ et $L(1)=1$.

Par Q30, $|L_n(P)-L(P)|$ tend aussi vers zéro. Pour $n$ assez grand, la somme de cet écart et de la contribution extérieure est au plus $\varepsilon$. En insérant $L_n(P)$ et $L(P)$ dans la différence à estimer, il vient
$$|L_n(f)-L(f)|\le3\varepsilon.$$
Comme $\varepsilon$ est arbitraire, **$L_n(f)\to L(f)$ dans le cas uniformément borné**.

## Partie IV — Loi du demi-cercle, cas général

### IV.A

### Q36
#### Solution
Puisque $X$ est discrète d'espérance finie, la série de termes $|t|\mathbb P(X=t)$ sur ses valeurs possibles est sommable. Ainsi
$$\left|\mathbb E[X\mathbf{1}_{|X|\le C}]-\mathbb E[X]\right|\le\sum_{|t|>C}|t|\mathbb P(X=t).$$
Le membre de droite tend vers zéro par sommabilité. **L'espérance tronquée tend vers $\mathbb E[X]$.**

### Q37
#### Solution
Posons $X=X_{ij}$, $Y_C=X\mathbf{1}_{|X|\le C}$ et $\mu_C=\mathbb E[Y_C]$. Par Q36, $\mu_C\to0$. En appliquant Q36 à $X^2$ avec le seuil $C^2$, on obtient $\mathbb E[Y_C^2]\to\mathbb E[X^2]=1$. Ainsi $\sigma_{ij}(C)^2=\mathbb E[Y_C^2]-\mu_C^2\to1$. Par continuité de la racine carrée, $\boxed{\sigma_{ij}(C)\to1}$.

### Q38
#### Solution
La loi étant commune, $\mu_C$ et $\sigma_C=\sigma_{ij}(C)$ ne dépendent pas de $(i,j)$. Par Q37, $\sigma_C>1/2$ pour tout $C$ assez grand. La variable $\widehat X_{ij}(C)=(Y_C-\mu_C)/\sigma_C$ est alors définie, centrée, de variance $1$ et de module au plus $2C/\sigma_C$. Les nouvelles variables sont obtenues en appliquant la même fonction déterministe à chaque coefficient : **elles sont de même loi, symétriques en leurs indices et mutuellement indépendantes dans le triangle supérieur**.

### Q39
#### Solution
Notons $T_C=X\mathbf{1}_{|X|>C}$. On a $Y_C=X-T_C$ et $\mu_C=-\mathbb E[T_C]$ puisque $X$ est centrée. En remplaçant dans la définition de $\widehat X_{ij}(C)$,
$$\boxed{X_{ij}-\widehat X_{ij}(C)=(1-\sigma_C^{-1})X_{ij}+\sigma_C^{-1}(T_C-\mathbb E[T_C])}$$

### Q40
#### Solution
Par Q39, l'inégalité $(a+b)^2\le2a^2+2b^2$ et $\mathbb E[X_{ij}^2]=1$ donnent
$$\mathbb E[(X_{ij}-\widehat X_{ij}(C))^2]\le 2(1-\sigma_C^{-1})^2+2\sigma_C^{-2}\mathbb E[T_C^2].$$
En effet, $\operatorname{Var}(T_C)\le\mathbb E[T_C^2]$. Par Q36 appliquée à $X^2$, $\mathbb E[T_C^2]\to0$, et $\sigma_C\to1$. **L'écart quadratique moyen tend vers zéro.**

### IV.B

### Q41
#### Solution
Notons $\widehat L_{n,C}$ l'analogue de $L_n$ pour les valeurs propres tronquées et renormalisées. Par symétrie des matrices et par le théorème spectral,
$$L_n(e_2)=\frac{1}{n^2}\mathbb E\bigl[\|M_n\|_F^2\bigr]=1,$$
car chacun des $n^2$ coefficients a pour moment d'ordre deux $1$. Il en est de même pour $\widehat L_{n,C}(e_2)$. Comme $|f(x)|\le|f(0)|+K|x|$, les espérances en jeu existent.

Point par point, par le caractère lipschitzien, Cauchy-Schwarz puis Q8 sur les matrices normalisées,
$$\begin{aligned}
\frac1n\sum_{i=1}^n|f(\Lambda_{i,n})-f(\widehat\Lambda_{i,n})|
&\le\frac K{\sqrt n}\left(\sum_{i=1}^n|\Lambda_{i,n}-\widehat\Lambda_{i,n}|^2\right)^{1/2}\\
&\le\frac K n\|M_n-\widehat M_n(C)\|_F.
\end{aligned}$$
L'inégalité triangulaire et le passage à l'espérance donnent
$$\boxed{|L_n(f)-\widehat L_{n,C}(f)|\le\frac K n\,\mathbb E\bigl[\|M_n-\widehat M_n(C)\|_F\bigr]}$$

### Q42
#### Solution
Posons $\delta_C^2=\mathbb E[(X_{11}-\widehat X_{11}(C))^2]$ avec $\delta_C\ge0$. Les différences ayant même loi,
$$\mathbb E\bigl[\|M_n-\widehat M_n(C)\|_F^2\bigr]=n^2\delta_C^2.$$
Par Cauchy-Schwarz, Q41 donne $|L_n(f)-\widehat L_{n,C}(f)|\le K\delta_C$. Soit $\varepsilon>0$. D'après Q40, on peut fixer $C$ assez grand pour que $K\delta_C\le\varepsilon/2$ et que les hypothèses de Q38 soient satisfaites.

Q35 appliquée aux coefficients transformés donne $\widehat L_{n,C}(f)\to L(f)$. Pour $n$ assez grand, on a donc $|\widehat L_{n,C}(f)-L(f)|\le\varepsilon/2$. Par l'inégalité triangulaire, $|L_n(f)-L(f)|\le\varepsilon$, ce qui donne **la loi pour toute fonction lipschitzienne bornée**.

### IV.C

### Q43
#### Solution
Soit $f$ continue bornée et soit $\varepsilon>0$. Choisissons $R>2$ tel que $2\|f\|_\infty/R^2\le\varepsilon/4$. Par le moment d'ordre deux calculé en Q41,
$$L_n(\mathbf{1}_{\{|x|>R\}})\le R^{-2}L_n(e_2)=R^{-2}.$$
L'uniforme continuité de $f$ sur $[-R,R]$ permet d'y construire, par interpolation affine sur une subdivision assez fine, une fonction $g$ telle que $\sup_{[-R,R]}|f-g|\le\varepsilon/4$. Prolongée par des constantes aux deux extrémités, $g$ est lipschitzienne bornée et $\|g\|_\infty\le\|f\|_\infty$.

Ainsi $L_n(|f-g|)\le\varepsilon/2$ et $L(|f-g|)\le\varepsilon/4$. Comme $L_n(g)\to L(g)$ par Q42, on a $|L_n(g)-L(g)|\le\varepsilon/4$ pour $n$ assez grand. En additionnant ces trois erreurs, on obtient $|L_n(f)-L(f)|\le\varepsilon$. D'où, dans le cas général,
$$\boxed{\lim_{n\to\infty}\mathbb E\left[\frac1n\sum_{i=1}^n f(\Lambda_{i,n})\right]=\frac1{2\pi}\int_{-2}^2 f(x)\sqrt{4-x^2}\,dx}$$

## Bilan

Les cycles de longueur $2r$ qui subsistent dans le calcul du moment limite visitent $r+1$ sommets et parcourent chaque arête deux fois. Leurs mots de parenthèses expliquent la valeur $C_r$ du moment pair. La comparaison des spectres permet ensuite de retirer la troncature en ne demandant qu'un moment d'ordre deux aux coefficients. La convergence démontrée porte sur **l'espérance de la moyenne spectrale**.
