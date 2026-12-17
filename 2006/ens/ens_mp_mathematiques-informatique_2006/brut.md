# ENS MP — Mathématiques-informatique 2006 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la recherche d’une primitive logarithmique de $h/\sqrt D$. Les parties 1 et 2 construisent indépendamment le corps des séries de Laurent formelles et les convergents d’une fraction continue. La partie 3 les réunit pour approcher une racine carrée par des fractions rationnelles. La partie 4 en déduit un algorithme de calcul des intégrales pseudo-hyperelliptiques.

## Partie 1 — Séries de Laurent formelles

On écrit $v$ pour la valuation, avec $v(0)=+\infty$. Le corps $K$ est de caractéristique différente de $2$.

### Q1.1

#### Solution

**1.** Si les deux séries sont non nulles, posons $r=v(a)$ et $s=v(b)$. Pour tout indice inférieur à $\min(r,s)$, les deux coefficients sont nuls. La somme est donc une série de Laurent et

$$
\boxed{v(a+b)\geq \min(v(a),v(b))}
$$

Si $r<s$, le coefficient d’indice $r$ vaut $a_r\ne 0$. L’autre cas s’en déduit par symétrie. **Il y a égalité lorsque les valuations diffèrent.** Ces conclusions restent vraies si l’une des séries est nulle.

**2.** Pour deux séries non nulles, le produit $a_jb_{i-j}$ ne peut contribuer à $c_i$ que pour $r\leq j\leq i-s$. Le nombre maximal de termes non nuls est donc

$$
\boxed{N_i=\max(0,i-r-s+1)}
$$

Ce maximum est atteint si tous les coefficients à partir des valuations respectives valent $1$. Le produit est nul en dessous de l’indice $r+s$ et son coefficient à cet indice vaut $a_rb_s\ne 0$. Ainsi le produit est une série de Laurent et

$$
\boxed{v(ab)=v(a)+v(b)}
$$

Si un facteur est nul, toutes les sommes ont zéro terme non nul et la formule subsiste.

**3.** Pour $a$ non nulle, on a

$$
a=z^r\sum_{j\geq 0}a_{r+j}z^j
$$

Le second facteur est de **valuation nulle**, puisque son terme constant est $a_r$.

### Q1.2

#### Solution

L’addition coefficient par coefficient fait des séries de Laurent un groupe abélien, de neutre la série nulle et d’opposé de $a$ la série de coefficients $-a_i$. L’échange des indices dans la convolution donne la commutativité du produit. La distributivité résulte de celle de $K$ dans chaque somme finie.

Soient $a,b,c$ trois séries. Le coefficient d’indice $i$ de chacun des produits $(ab)c$ et $a(bc)$ vaut

$$
\sum_{j+\ell+t=i}a_jb_\ell c_t
$$

Chaque indice a une borne inférieure sur les termes non nuls, donc aussi une borne supérieure puisque la somme des indices est fixée. Le regroupement est licite. Enfin la série réduite à $1$ en degré zéro est neutre pour le produit. **Les séries forment un anneau commutatif unitaire.**

### Q1.3

#### Solution

Soit $u$ de valuation nulle. L’égalité $uw=1$ détermine successivement les coefficients de $w$ d’indices positifs ou nuls, ceux d’indices négatifs étant pris nuls. Pour $n\geq 1$, après initialisation, on obtient

$$
\begin{aligned}
w_0&=u_0^{-1}\\
w_n&=-u_0^{-1}\sum_{i=1}^{n}u_iw_{n-i}.
\end{aligned}
$$

Ces coefficients existent puisque $u_0\ne 0$, et le produit vaut bien $1$ à tous les ordres. Pour $a=z^r u$, l’inverse est $z^{-r}w$. Comme $w_0\ne 0$,

$$
\boxed{v(a^{-1})=-v(a)}
$$

**L’anneau est donc un corps**, noté $K((z))$.

### Q1.4

#### Solution

Les tableaux sont indexés à partir de zéro. On applique la récurrence précédente, qui ne fait intervenir à l’étape $n$ que les coefficients de $a$ d’indices au plus $n$.

```text
fonction inverse_tronque(a)
    k ← longueur(a)
    si k = 0 alors retourner []
    w ← tableau de taille k
    w[0] ← inverse(a[0])
    pour n de 1 à k − 1
        somme ← 0
        pour i de 1 à n
            somme ← somme + a[i] × w[n − i]
        w[n] ← −w[0] × somme
    retourner w
```

**Le tableau renvoyé donne les $k$ premiers coefficients de l’inverse.** Le calcul utilise une seule inversion si $k>0$ et un nombre quadratique d’opérations dans $K$.

### Q1.5

#### Solution

Posons $U=z^{-2k}a$. Le terme constant de $U$ vaut $1$. Au départ $B_0=1$ et $v(E_0)\geq 1$. Supposons $B_j$ de terme constant $1$, sans puissance négative, et $v(E_j)\geq 2^j$. La division par $2B_j$ est possible et la correction est de valuation au moins $2^j$. Ainsi $B_{j+1}$ garde le même terme constant et reste de valuation nulle. En développant son carré,

$$
\begin{aligned}
E_{j+1}&=B_j^2-E_j+\frac{E_j^2}{4B_j^2}-U\\
&=\frac{E_j^2}{4B_j^2}.
\end{aligned}
$$

La valuation de l’erreur double, y compris avec la convention pour l’erreur nulle. Les deux suites sont donc bien définies à tout rang et

$$
\begin{aligned}
\boxed{v(B_j)=0}\\
\boxed{v(E_j)\geq 2^j}
\end{aligned}
$$

### Q1.6

#### Solution

Fixons $n\geq 1$ et choisissons $J$ tel que $2^J\geq n$. Pour $j\geq J$, la différence $B_{j+1}-B_j$ est de valuation au moins $n$. Les coefficients d’indices $0$ à $n-1$ sont donc **constants à partir du rang $J$**.

Soit $B$ la série des coefficients stabilisés, à puissances positives ou nulles. Pour $j\geq J$, la différence $B-B_j$ est de valuation au moins $n$. Il en va de même de son produit par $B+B_j$ et de l’erreur $E_j$. Leur somme $B^2-U$ l’est aussi, pour tout $n$. Elle est donc nulle. Comme $B$ a pour terme constant $1$,

$$
\boxed{\sqrt a=z^kB}
$$

Cette série a pour carré $a$ et pour premier coefficient non nul $1$. L’autre racine est son opposée, par factorisation de la différence de deux carrés dans un corps.

## Partie 2 — Fractions continues

### Q2.1

#### Solution

Sur un corps quelconque, il faut que les inversions successives aient un sens. Par exemple, dans $\mathbb Q$, l’expression $[a_0,1,-1]$ demande d’inverser $1+1/(-1)$, qui est nul. La formule de quotient vaut pour les convergents définis.

Posons $p_{-1}=1$ et $q_{-1}=0$. Pour $t\in L$, introduisons

$$
M(t)=\begin{pmatrix}t&1\\1&0\end{pmatrix}
$$

La multiplication à droite par $M(a_k)$ remplace la première colonne par $a_k$ fois celle-ci plus la seconde, et la seconde par l’ancienne première. Par récurrence,

$$
M(a_0)\cdots M(a_k)=\begin{pmatrix}p_k&p_{k-1}\\q_k&q_{k-1}\end{pmatrix}
$$

On retrouve $p_0=a_0$ et $q_0=1$. Au rang suivant, $p_1=a_0a_1+1$ et $q_1=a_1$. Pour les rangs suivants,

$$
\begin{aligned}
p_k&=a_kp_{k-1}+p_{k-2}\\
q_k&=a_kq_{k-1}+q_{k-2}.
\end{aligned}
$$

La première colonne se calcule aussi en partant de la colonne de composantes $a_k$ et $1$ et en appliquant les matrices précédentes de droite à gauche. Chaque $M(t)$ change le rapport $y$ des composantes en $t+1/y$. D’où

$$
\boxed{C_k=\frac{p_k}{q_k}}
$$

### Q2.2

#### Solution

On conserve séparément le numérateur et le dénominateur du suffixe déjà évalué. L’affectation du couple est simultanée.

```text
fonction convergent(a, k)
    (N, T) ← (a[k], 1)
    pour i de k − 1 à 0 par pas de −1
        si N = 0 alors signaler « convergent non défini »
        (N, T) ← (a[i] × N + T, N)
    retourner N × inverse(T)
```

À chaque étape, le nouveau rapport est $a_i+T/N$. Le test garantit que le nouveau dénominateur est non nul. Pour un convergent défini, on effectue **$k$ additions, $k+1$ multiplications et une inversion**, retour compris.

### Q2.3

#### Solution

Chaque matrice de Q2.1 a pour déterminant $-1$. On en déduit, dès $k=0$,

$$
\Delta_k=p_kq_{k-1}-p_{k-1}q_k
$$

$$
\Delta_k=(-1)^{k+1}
$$

Pour $k\geq 1$, la réduction au même dénominateur donne, lorsque les deux convergents existent,

$$
\boxed{C_k-C_{k-1}=\frac{(-1)^{k-1}}{q_kq_{k-1}}}
$$

### Q2.4

#### Solution

Tous les quotients imbriqués sont strictement positifs. On a $q_0=1$ et $q_1\geq 1$. La récurrence donne $q_k\geq q_{k-1}+1$ dès le rang deux. Ainsi $q_k\geq k$ pour tout $k\geq 1$. La Q2.3 donne, pour $k\geq 2$,

$$
|C_k-C_{k-1}|\leq \frac{1}{k(k-1)}
$$

Le majorant est le terme général d’une série télescopique convergente, car il vaut $1/(k-1)-1/k$. La série des différences converge absolument. Ses sommes partielles étant $C_n-C_0$, **la suite des convergents a une limite réelle**.

## Partie 3 — Fractions continues de polynômes

Pour $U\in K(x)$, on note $\widehat U=\varphi(U)$. On prend $\deg 0=-\infty$.

### Q3.1

#### Solution

**Propriétés élémentaires de $\varphi$ et $\psi$.**

**1.** Soit $U$ un polynôme de degré $d$. Le terme dominant devient $u_dz^{-d}$ dans $U(1/z)$. Sa valuation est donc $-d$. Par Q1.3,

$$
\boxed{v(\widehat{1/U})=d}
$$

**2.** L’opérateur $\psi$ extrait les coefficients d’indices négatifs ou nuls. Pour $i\geq 0$, il remplace $z^{-i}$ par $x^i$. Cette opération est linéaire, donc

$$
\boxed{\psi(a+b)=\psi(a)+\psi(b)}
$$

Or $\psi(z)=0$ et $\psi(z^{-1})=x$, tandis que $\psi(zz^{-1})=1$. **L’opérateur n’est pas multiplicatif.**

**3.** L’opérateur $\varphi\circ\psi$ supprime exactement les puissances strictement positives de $z$. Il fixe donc $f$ **si et seulement si $f$ est un polynôme en $z^{-1}$**, série nulle comprise.

### Q3.2

#### Solution

Chaque suffixe fini commençant à un indice positif est une fraction rationnelle dont le degré du numérateur dépasse celui du dénominateur. En effet c’est vrai du dernier terme, puis l’inverse du suffixe a un degré strictement négatif et son addition au polynôme précédent conserve le terme dominant de celui-ci. Tous les convergents existent.

Posons $d_k=\deg q_k$. On a $d_0=0$ et $d_1=\deg a_1$. Si $d_{k-1}>d_{k-2}$, le terme $a_kq_{k-1}$ domine strictement $q_{k-2}$. Ainsi

$$
d_k=\sum_{i=1}^k\deg a_i
$$

Cette suite croît strictement vers l’infini. Par Q2.3,

$$
v(\widehat C_k-\widehat C_{k-1})=d_k+d_{k-1}
$$

Les valuations des accroissements sont strictement croissantes. Dans toute somme d’accroissements successifs, la première valuation est donc celle de la somme. Les coefficients se stabilisent à tout ordre et les exposants sont uniformément minorés puisque les accroissements sont de valuation positive. La série $F$ des coefficients stabilisés est une série de Laurent. Le premier accroissement après le rang $k$ donne le premier terme de l’erreur, d’où

$$
\boxed{v(F-\widehat C_k)=d_{k+1}+d_k}
$$

**Les images des convergents tendent donc vers $F$.**

### Q3.3

#### Solution

Supposons $\alpha_k$ hors du sous-corps $\varphi(K(x))$, ce qui est vrai pour $\alpha_0=F$. Après soustraction de $\widehat a_k$, le reste est encore hors de ce sous-corps, donc non nul, et de valuation strictement positive par définition de $\psi$. Son inverse $\alpha_{k+1}$ est encore hors du sous-corps et de valuation strictement négative. La construction se poursuit indéfiniment et, pour $i\geq 1$,

$$
\deg a_i=-v(\alpha_i)
$$

Ainsi **tous les quotients partiels d’indice positif sont de degré au moins un**.

On substitue successivement $\alpha_i=\widehat a_i+1/\alpha_{i+1}$. Le produit de matrices de Q2.1, après application de $\varphi$ à ses coefficients, agit sur la colonne de composantes $\alpha_{k+1}$ et $1$. Le rapport des composantes obtenues donne, dès $k=0$,

$$
F=\frac{\alpha_{k+1}\widehat p_k+\widehat p_{k-1}}{\alpha_{k+1}\widehat q_k+\widehat q_{k-1}}
$$

Notons $T_k$ le dénominateur. Son premier terme vérifie

$$
\begin{aligned}
v(\alpha_{k+1}\widehat q_k)&=-\deg a_{k+1}-d_k\\
&=-d_{k+1}.
\end{aligned}
$$

Le second terme a une valuation strictement supérieure, égale à $-d_{k-1}$ si $k\geq 1$ et infinie au rang zéro. Ainsi $v(T_k)=-d_{k+1}$. En réduisant au même dénominateur, on obtient

$$
\widehat C_k-F=\frac{\Delta_k}{\widehat q_k T_k}
$$

La valuation du membre de droite vaut $d_k+d_{k+1}$, puisque $\Delta_k$ est une constante non nulle. **La fraction continue construite converge bien vers $F$ après application de $\varphi$.**

### Q3.4

#### Solution

**Lemme de meilleure approximation.**

**1.** Posons $R_k=\widehat p_k-F\widehat q_k$. Par Q3.3, $R_k=\Delta_k/T_k$. On obtient, même pour $k=0$,

$$
\boxed{v(R_k)=d_{k+1}}
$$

Cette valuation est strictement supérieure à $d_k$.

**2.** Le système demandé s’écrit

$$
\begin{pmatrix}q\\p\end{pmatrix}=\begin{pmatrix}q_{k-1}&q_k\\p_{k-1}&p_k\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}
$$

Le déterminant $\Delta_k$ est inversible dans $K[x]$. La formule d’inversion d’une matrice d’ordre deux fournit donc **un unique couple de polynômes**.

$$
\begin{aligned}
a&=\frac{p_kq-q_kp}{\Delta_k}\\
b&=\frac{q_{k-1}p-p_{k-1}q}{\Delta_k}.
\end{aligned}
$$

**3.** Supposons $p,q$ premiers entre eux et $d_{k-1}\leq\deg q<d_k$. On exclut ici que $q$ soit proportionnel à $q_{k-1}$. Si $a$ était nul, $q$ serait un multiple non nul de $q_k$, ce qui contredirait son degré. Si $b$ était nul, $a$ serait un diviseur commun aux deux polynômes premiers entre eux. Ce serait donc un scalaire non nul, en contradiction avec la non-proportionnalité de $q$ et $q_{k-1}$.

Dès que $b\ne 0$, le terme dominant de $bq_k$ doit s’annuler dans $q$. Ainsi

$$
\deg a+d_{k-1}=\deg b+d_k
$$

Dans $\widehat p-F\widehat q=\widehat aR_{k-1}+\widehat bR_k$, les deux valuations sont

$$
\begin{aligned}
v(\widehat aR_{k-1})&=d_k-\deg a\\
&=d_{k-1}-\deg b\\
v(\widehat bR_k)&=d_{k+1}-\deg b.
\end{aligned}
$$

La première est strictement plus petite. Par Q1.1,

$$
\boxed{v(\widehat p-F\widehat q)=d_k-\deg a}
$$

**4.** Pour $q\ne 0$, il existe un unique $k\geq 1$ tel que $d_{k-1}\leq\deg q<d_k$. Si $b\ne 0$, le calcul des deux valuations ci-dessus reste valable même si $q$ est proportionnel à $q_{k-1}$. Il donne

$$
v(\widehat p-F\widehat q)\leq d_{k-1}
$$

L’hypothèse d’une valuation strictement supérieure à $\deg q$ impose donc $b=0$. Par conséquent

$$
\boxed{\frac pq=\frac{p_{k-1}}{q_{k-1}}}
$$

### Q3.5

#### Solution

Écrivons $\deg D=2m$ et $S=\sqrt{\widehat D}$, de premier terme $z^{-m}$. On construit un polynôme unitaire $A$ de degré $m$. On annule les coefficients de $D-A^2$ des degrés $2m-1$ à $m$.

```text
fonction partie_racine(D)
    m ← degré(D) div 2
    A ← x^m
    pour j de m − 1 à 0 par pas de −1
        c ← coefficient(D − A × A, m + j) / 2
        A ← A + c × x^j
    retourner A
```

Lorsqu’on ajoute $cx^j$ à $A$, la variation du carré est

$$
(A+cx^j)^2-A^2=2cx^jA+c^2x^{2j}
$$

Puisque $j<m$, son coefficient de degré $m+j$ vaut $2c$ et ses coefficients supérieurs sont nuls. À la sortie, $\deg(D-A^2)<m$. Comme $S+\widehat A$ a pour premier terme $2z^{-m}$, on déduit de la différence des carrés

$$
\begin{aligned}
v(S-\widehat A)&=m-\deg(D-A^2)\\
&>0.
\end{aligned}
$$

Ainsi

$$
\boxed{A=\psi(S)}
$$

**Le degré maximal manipulé est $2m$**, atteint par $D$ et par $A^2$.

### Q3.6

#### Solution

La série $S$ est irrationnelle. Supposons qu’elle s’écrive $\widehat{U/V}$ avec $U,V$ premiers entre eux. L’injectivité de $\varphi$ donnerait $U^2=DV^2$. Tout facteur irréductible de $V$ diviserait $U$. Ainsi le dénominateur serait constant et $D$ serait un carré, ce qui est exclu.

**1.** Au rang zéro, $P_0=0$ et $Q_0=1$. Supposons $P_k,Q_k$ polynomiaux, $Q_k$ non nul et divisant $D-P_k^2$. Le quotient euclidien $a'_k$ existe et $P_{k+1}=a'_kQ_k-P_k$ est polynomial. On a

$$
D-P_{k+1}^2\equiv D-P_k^2\pmod{Q_k}
$$

Le quotient $Q_{k+1}$ est donc polynomial et non nul puisque $D$ n’est pas un carré. Il divise $D-P_{k+1}^2$, ce qui établit la récurrence.

**2.** Écrivons $F=\widehat{\psi(F)}+H$ avec $v(H)>0$. La division euclidienne s’écrit $\psi(F)=UQ+V$ avec $\deg V<\deg Q$. Alors

$$
\frac{F}{\widehat Q}=\widehat U+\frac{\widehat V}{\widehat Q}+\frac H{\widehat Q}
$$

Si $V$ est non nul, le premier quotient de droite a pour valuation $\deg Q-\deg V$, strictement positive. Si $V$ est nul, cette valuation est infinie. Celle du dernier terme vaut $v(H)+\deg Q$, encore strictement positive. Ainsi $\psi(F/\widehat Q)$ est le quotient euclidien $U$. En prenant $F=\widehat P_k+S$, on obtient

$$
\boxed{a'_k=\psi\left(\frac{\widehat P_k+S}{\widehat Q_k}\right)}
$$

**3.** Au rang zéro, l’expression $(\widehat P_0+S)/\widehat Q_0$ vaut $S$, donc $\alpha_0$. Si la formule est vraie au rang $k$, le point 2 donne $a_k=a'_k$. Par définition de $P_{k+1}$, il reste

$$
\alpha_k-\widehat a_k=\frac{S-\widehat P_{k+1}}{\widehat Q_k}
$$

En inversant et en multipliant par le conjugué,

$$
\begin{aligned}
\alpha_{k+1}&=\frac{\widehat Q_k}{S-\widehat P_{k+1}}\\
&=\frac{\widehat Q_k(S+\widehat P_{k+1})}{\widehat D-\widehat P_{k+1}^{\,2}}\\
&=\frac{S+\widehat P_{k+1}}{\widehat Q_{k+1}}.
\end{aligned}
$$

Ainsi, à tout rang,

$$
\begin{aligned}
\boxed{\alpha_k=\frac{\widehat P_k+S}{\widehat Q_k}}\\
\boxed{a_k=a'_k}
\end{aligned}
$$

## Partie 4 — Application aux intégrales pseudo-hyperelliptiques

Ici $K=\mathbb R$ et $h$ est non nul. Le polynôme $D$ de Q3.5 est de degré $2m$ au moins égal à quatre et strictement positif sur l’intervalle d’intégration. On distingue la fonction réelle $s(x)=\sqrt{D(x)}$ sur cet intervalle et la série formelle $S$ de Q3.5. Dans les calculs formels, on identifie désormais les polynômes à leurs images par $\varphi$.

### Q4.1

#### Solution

Dérivons l’égalité sur l’intérieur de l’intervalle, puis multiplions par $s(a+bs)$. Puisque $2ss'=D'$, il vient

$$
a's+Db'+\tfrac12 D'b=ha+hbs
$$

Une relation non triviale entre $1$ et $s$ à coefficients polynomiaux rendrait $s$ rationnelle sur un sous-intervalle. En élevant au carré, on obtiendrait une identité polynomiale contraire au caractère non carré de $D$, comme en Q3.6. On peut donc séparer les termes et obtenir les identités polynomiales

$$
\begin{aligned}
a'&=hb\\
2Db'+D'b&=2ha.
\end{aligned}
$$

Il s’ensuit que $2aa'-b(2Db'+D'b)$ est nul. C’est la dérivée de $a^2-Db^2$. De plus, $b$ ne peut être nul, car la seconde identité imposerait alors $a=0$ puisque $h\ne 0$, et le logarithme serait indéfini. Une constante nulle donnerait $D=(a/b)^2$, impossible. Ainsi, pour un réel $\mu$ non nul,

$$
\boxed{a^2-Db^2=\mu}
$$

### Q4.2

#### Solution

Tout diviseur commun à $a$ et $b$ divise $\mu$, donc ils sont premiers entre eux. Posons $r=\deg b$. Les termes dominants de $a^2$ et $Db^2$ coïncident, donc $\deg a=m+r$. Puisque le polynôme sous la racine est unitaire, il existe $\varepsilon\in\{-1,1\}$ tel que $\varepsilon a$ et $b$ aient le même coefficient dominant.

La série $\varepsilon a+bS$ a alors pour valuation $-(m+r)$. Par Q4.1,

$$
(\varepsilon a-bS)(\varepsilon a+bS)=\mu
$$

Ainsi $v(\varepsilon a-bS)=m+r$, valeur strictement supérieure à $\deg b$. Le lemme de Q3.4 donne un indice $j\geq 0$ tel que

$$
\boxed{\frac ab=\varepsilon\frac{p_j}{q_j}}
$$

### Q4.3

#### Solution

**Identité.** Fixons $k\geq 1$. Notons $(p,q)$ le couple numérateur et dénominateur d’indice $k-1$. Le couple précédent est noté $(u,w)$, avec $(1,0)$ au rang $-1$. Les formules de Q3.3 et Q3.6 donnent

$$
\begin{aligned}
S&=\frac{\alpha_kp+u}{\alpha_kq+w}\\
\alpha_k&=\frac{P_k+S}{Q_k}.
\end{aligned}
$$

Après substitution et multiplication en croix,

$$
Dq+S(P_kq+Q_kw)=P_kp+Q_ku+Sp
$$

On sépare les termes en $1$ et en $S$, car $S$ est irrationnelle. On obtient

$$
\begin{aligned}
p&=P_kq+Q_kw\\
Dq&=P_kp+Q_ku.
\end{aligned}
$$

En multipliant la première égalité par $p$ et la seconde par $q$, puis en soustrayant, on trouve $p^2-Dq^2=Q_k(pw-uq)$. Le déterminant de Q2.3 vaut ici $(-1)^k$. Ainsi

$$
\boxed{p_{k-1}^2-Dq_{k-1}^2=(-1)^kQ_k}
$$

**Retour à un dénominateur constant.** Sous l’hypothèse de Q4.1, prenons $k=j+1$ avec $j$ donné par Q4.2. Les deux fractions $\varepsilon a/b$ et $p_j/q_j$ sont réduites, la seconde par l’identité de déterminant. Leurs couples sont donc proportionnels par un scalaire non nul $\lambda$, avec $(\varepsilon a,b)=\lambda(p_j,q_j)$. On en tire $\mu=\lambda^2(-1)^kQ_k$. Ainsi **$Q_k$ est une constante non nulle** $c$.

**Quasi-périodicité.** Puisque $Q_k=c$, la division de $P_k+A$ par $Q_k$ est exacte. On a donc $\alpha_k-a_k=(S-A)/c$, puis $\alpha_{k+1}=c\alpha_1$. La multiplication d’un quotient complet par un scalaire multiplie sa partie polynomiale et son reste par ce scalaire. Le quotient complet suivant est multiplié par l’inverse. Par récurrence, pour $i\geq 1$,

$$
\boxed{a_{k+i}=c^{(-1)^{i-1}}a_i}
$$

La suite est donc **périodique à un facteur scalaire près dès le rang 1**.

### Q4.4

#### Solution

On considère $x_0$ fixé. On calcule $A$ par Q3.5 puis on produit successivement les quotients partiels par Q3.6 et les convergents par Q2.1. Voici l’algorithme, avec des affectations simultanées pour les couples.

```text
fonction integrale(D, h)
    A ← partie_racine(D)
    (P, Q) ← (0, 1)
    (u, p) ← (0, 1)
    (w, q) ← (1, 0)
    répéter indéfiniment
        t ← quotient_euclidien(P + A, Q)
        (u, p) ← (p, t × p + u)
        (w, q) ← (q, t × q + w)
        P ← t × Q − P
        Q ← quotient_exact(D − P × P, Q)
        si degré(Q) = 0 alors
            pour ε dans [1, −1]
                (U, V) ← (ε × p, q)
                si U' ≠ h × V alors passer au signe suivant
                si 2 × D × V' + D' × V = 2 × h × U alors
                    L ← U(x₀) + V(x₀) × racine(D(x₀))
                    retourner (U / L, V / L)
```

Au premier passage, les mises à jour donnent $p=A$ et $q=1$. Par les récurrences, le test du passage numéro $k$ porte sur $Q_k$ et sur le convergent d’indice $k-1$. Si $Q_k$ est constant, Q4.3 montre que $U^2-DV^2$ est une constante non nulle. La fonction $U+Vs$ est donc continue, sans zéro et de signe constant. Son quotient par sa valeur $L$ en $x_0$ est strictement positif.

Les deux tests de dérivées donnent $(U+Vs)'=(h/s)(U+Vs)$. Le logarithme du quotient a donc pour dérivée $h/s$ et vaut zéro en $x_0$. Le couple renvoyé vérifie exactement

$$
\boxed{\int_{x_0}^x\frac{h(t)}{\sqrt{D(t)}}\,dt=\log\bigl(a(x)+b(x)\sqrt{D(x)}\bigr)}
$$

Si une solution existe, Q4.2 et Q4.3 assurent qu’un couple proportionnel au sien sera testé. Les deux identités de Q4.1 sont homogènes, donc le test réussira au plus tard à ce rang. Sinon, aucun retour n’est possible et Q3.6 assure que **la boucle se poursuit indéfiniment**.

## Bilan

Les degrés des dénominateurs des convergents déterminent la précision de l’approximation formelle. L’identité $a^2-Db^2=\mu$ force une précision suffisante pour que $a/b$ soit, au signe près, l’un de ces convergents. Le calcul polynomial de $Q_k$ repère les candidats, les identités différentielles sélectionnent ceux qui conviennent à $h$ et la normalisation en $x_0$ fixe la constante d’intégration.
