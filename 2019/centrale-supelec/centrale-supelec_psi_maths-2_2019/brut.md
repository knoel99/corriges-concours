# Centrale-Supélec PSI — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. La partie I étudie la nilpotence d’indice 2, les caractérisations polynomiales de la nilpotence et quelques équations de la forme $R^2=A$. La partie II construit une décomposition en sous-espaces cycliques, classe les matrices nilpotentes à similitude près et dénombre les classes au moyen d’un algorithme sur les partitions d’entiers.

On prend $\chi_A(X)=\det(XI_n-A)$. Dans le bloc $J_\alpha$ du sujet, les $1$ sont **sous** la diagonale.

## Partie I — Premiers résultats

### Q1
#### Solution
L’indice vaut $1$ si et seulement si $u^1=0$. Il s’agit donc exactement de **l’endomorphisme nul**.

## I.A — Réduction d’une matrice de $\mathcal M_2(\mathbb C)$ nilpotente d’indice 2

### Q2
#### Solution
Comme $p\ge 2$ est le plus petit exposant annulateur, $u^{p-1}$ n’est pas l’endomorphisme nul. Il existe donc **un vecteur $x$ tel que $u^{p-1}(x)\ne 0$**.

### Q3
#### Solution
Supposons qu’une relation $\sum_{k=0}^{p-1}a_k u^k(x)=0$ ait au moins un coefficient non nul, et notons $h$ le plus petit indice d’un tel coefficient. Appliquons $u^{p-1-h}$ à la relation. Tous les termes d’indice supérieur à $h$ sont annulés ; il reste $a_hu^{p-1}(x)=0$, contradiction.

La famille est donc **libre**. Elle contient $p$ vecteurs dans un espace de dimension 2. Puisque $p\ge 2$, on obtient $\boxed{p=2}$.

### Q4
#### Solution
L’égalité $u^2=0$ donne $\operatorname{Im}u\subseteq\ker u$. Or $u(x)$ est un vecteur non nul de l’image, donc aussi du noyau. Le théorème du rang en dimension 2 impose que ces deux espaces soient de dimension 1. Ainsi
$$\boxed{\ker u=\operatorname{Im}u}$$

### Q5
#### Solution
Par Q3, $\mathcal B=(x,u(x))$ est une base. Le premier vecteur a pour image le second, et le second a pour image zéro. Ainsi
$$\operatorname{Mat}_{\mathcal B}(u)=\begin{pmatrix}0&0\\1&0\end{pmatrix}=J_2.$$

### Q6
#### Solution
Une matrice nilpotente d’ordre 2 est nulle ou, par Q3 et Q5, semblable à $J_2$. Sa trace et son déterminant sont donc nuls.

Réciproquement, pour $A\in\mathcal M_2(\mathbb C)$,
$$\chi_A(X)=X^2-\operatorname{tr}(A)X+\det A.$$
Si la trace et le déterminant sont nuls, Cayley-Hamilton donne $A^2=0$. **Les deux conditions sont nécessaires et suffisantes.**

## I.B — Réduction d’une matrice de $\mathcal M_n(\mathbb C)$ nilpotente d’indice 2

### Q7
#### Solution
Pour tout $y=u(x)$, on a $u(y)=u^2(x)=0$. Ainsi **l’image est incluse dans le noyau**. En notant $r$ le rang, on obtient $r\le n-r$ par le théorème du rang, soit $\boxed{2r\le n}$.

### Q8
#### Solution
Soit $(f_1,\ldots,f_r)$ une base de l’image, qui est aussi le noyau. Choisissons $e_i$ tel que $u(e_i)=f_i$. Dans une relation $\sum_{i=1}^r(a_i e_i+b_i f_i)=0$, l’application de $u$ donne $\sum_{i=1}^r a_i f_i=0$. Tous les $a_i$ sont nuls, puis tous les $b_i$.

Comme l’image et le noyau ont la même dimension, $n=2r$. La famille libre **$(e_1,f_1,\ldots,e_r,f_r)$ est donc une base de $E$**.

### Q9
#### Solution
Sur chaque paire, $u(e_i)=f_i$ et $u(f_i)=0$. La matrice cherchée est
$$\boxed{\operatorname{diag}(\underbrace{J_2,\ldots,J_2}_{r\text{ blocs}})}$$

### Q10
#### Solution
Complétons une base $(f_1,\ldots,f_r)$ de l’image en une base du noyau par des vecteurs $v_1,\ldots,v_{n-2r}$, puisque $\dim\ker u=n-r$. Prenons $e_i$ tel que $u(e_i)=f_i$.

Dans une relation entre les $e_i,f_i,v_j$, l’application de $u$ donne une relation entre les $f_i$ dont les coefficients sont ceux des $e_i$. Ces coefficients sont donc nuls. La relation restante porte sur une base du noyau : tous ses coefficients sont nuls. La famille
$$(e_1,f_1,\ldots,e_r,f_r,v_1,\ldots,v_{n-2r})$$
est libre et compte $n$ vecteurs : **c’est une base de $E$**.

### Q11
#### Solution
Chaque paire donne un bloc $J_2$ et chaque $v_j$ un bloc $J_1$, car $u(v_j)=0$. La matrice est
$$\boxed{\operatorname{diag}(\underbrace{J_2,\ldots,J_2}_{r},\underbrace{J_1,\ldots,J_1}_{n-2r})}$$

## I.C — Valeurs propres, polynôme caractéristique, polynômes annulateurs d’une matrice nilpotente

### Q12
#### Solution
Si $Av=\lambda v$ avec $v\ne 0$ et si $A^p=0$, alors $\lambda^pv=A^pv=0$. Ainsi $\lambda=0$. De plus, $A$ ne peut être inversible puisque $A^p$ ne l’est pas. Donc $0$ est bien valeur propre :
$$\boxed{\operatorname{Sp}(A)=\{0\}}$$

### Q13
#### Solution
Si $A$ est de plus diagonalisable, elle est semblable à une diagonale dont toutes les entrées sont nulles, donc $A=0$. Réciproquement la matrice nulle est diagonale et nilpotente. **Elle est la seule solution.**

### Q14
#### Solution
Sur $\mathbb C$, le polynôme caractéristique est scindé. Si $A$ est nilpotente, sa seule racine est $0$ par Q12 ; comme il est unitaire de degré $n$, il vaut $X^n$. Inversement, si $\chi_A=X^n$, Cayley-Hamilton donne $A^n=0$. D’où
$$\boxed{A\text{ nilpotente}\ \Longleftrightarrow\ \chi_A=X^n}$$

### Q15
#### Solution
Si $0$ est l’unique valeur propre, toutes les racines du polynôme caractéristique scindé sont nulles. Ainsi $\chi_A=X^n$ et, par Q14, **$A$ est nilpotente**.

### Q16
#### Solution
Pour une matrice triangulaire à diagonale nulle, le produit des termes diagonaux de $XI_n-A$ vaut $X^n$ ; Q14 donne la nilpotence.

Réciproquement, une matrice nilpotente a un polynôme caractéristique scindé, donc est trigonalisable. La diagonale d’une forme triangulaire ne contient que des valeurs propres, donc uniquement des zéros. **La similitude demandée est établie.**

### Q17
#### Solution
Si $P=X^pH$, l’évaluation en $A$ donne $P(A)=A^pH(A)=0$. Ainsi **tout multiple de $X^p$ annule $A$**.

### Q18
#### Solution
Prenons $v\ne 0$ dans $\ker A$, ce qui est possible par Q12. Les termes de degré positif de $P(A)$ annulent $v$, donc $P(A)v=P(0)v$. Le membre de gauche étant nul, on obtient $\boxed{P(0)=0}$.

### Q19
#### Solution
Pour $P\ne 0$, écrivons $P=X^mQ$ avec $Q(0)\ne 0$. D’après Q16, $A$ est semblable à une matrice triangulaire $T$ à diagonale nulle. Alors $Q(A)$ est semblable à $Q(T)$, triangulaire de diagonale constante $Q(0)$. Ainsi $\det Q(A)=Q(0)^n\ne 0$ : **$Q(A)$ est inversible**.

L’égalité $A^mQ(A)=0$ entraîne $A^m=0$. Par minimalité de $p$, on a $m\ge p$, donc $\boxed{X^p\mid P}$. Le polynôme nul est lui aussi multiple de $X^p$.

## I.D — Racines carrées de matrices nilpotentes

### I.D.1) Étude de la matrice $A$ d’ordre 3

### Q20
#### Solution
Écrivons $A=wL$ avec $w=(1,2,1)^\top$ et $L=\begin{pmatrix}1&3&-7\end{pmatrix}$. Ses colonnes sont proportionnelles à la première, non nulle, donc **son rang vaut 1**. Sa trace $1+6-7$ est **nulle**.

Le noyau est de dimension 2 ; dans une base commençant par une base du noyau, les deux premières colonnes sont nulles. La matrice est triangulaire et son dernier terme diagonal est sa trace, donc zéro. On lit $\boxed{\chi_A=X^3}$, d’où la nilpotence. Enfin $Lw=0$, donc $A^2=w(Lw)L=0$. Comme $A\ne 0$, **son indice vaut 2**.

### Q21
#### Solution
Prenons $e=(1,0,0)^\top$, $f=u(e)=w$ et $v=(-3,1,0)^\top$. Les vecteurs $f$ et $v$ sont annulés par $u$. La matrice de colonnes $e,f,v$ est
$$P=\begin{pmatrix}1&1&-3\\0&2&1\\0&1&0\end{pmatrix}.$$
Son déterminant vaut $-1$. Dans la base $(e,f,v)$, la matrice de $u$ est $D=\operatorname{diag}(J_2,J_1)$, d’où $\boxed{A=PDP^{-1}}$.

### Q22
#### Solution
Puisque $\rho^2=u$, les endomorphismes $\rho$ et $u$ commutent. Pour $y=u(x)$, le vecteur $\rho(y)=u(\rho(x))$ appartient à l’image de $u$. Si $u(y)=0$, alors $u(\rho(y))=\rho(u(y))=0$. **L’image et le noyau sont donc stables par $\rho$.** Enfin $\rho^4=u^2=0$, donc **$\rho$ est nilpotent**.

### Q23
#### Solution
Avec les notations de Q21, l’image de $u$ est $\mathbb C f$ et son noyau est $\operatorname{Vect}(f,v)$. Par Q22, la matrice de $\rho$ dans l’ordre $(f,v,e)$ est triangulaire supérieure ; sa diagonale est nulle par nilpotence. Par conséquent
$$\begin{aligned}
\rho(f)&=0,\\
\rho(v)&=c f,\\
\rho(e)&=b f+t v.
\end{aligned}$$
Le carré annule $f$ et $v$, et envoie $e$ sur $tc f$. La condition $\rho^2=u$ équivaut donc à $tc=1$.

Dans l’ordre $(e,f,v)$ de Q21, posons
$$S(b,t)=\begin{pmatrix}0&0&0\\ b&0&t^{-1}\\ t&0&0\end{pmatrix}.$$
Cette matrice a bien pour carré $D$. L’ensemble des racines carrées de $A$ est exactement
$$\boxed{\{P S(b,t)P^{-1}: b\in\mathbb C,\ t\in\mathbb C^\ast\}}$$

### I.D.2) Équation $R^2=J_3$

### Q24
#### Solution
Une solution vérifierait
$$R^4=J_3^2=\begin{pmatrix}0&0&0\\0&0&0\\1&0&0\end{pmatrix}$$
et $R^6=J_3^3=0$. Elle serait donc nilpotente d’ordre matriciel 3, ce qui impose $R^3=0$ par Q14 et Cayley-Hamilton. Cela contredit $R^4\ne 0$. **L’ensemble des solutions est vide.**

### I.D.3) Équation $R^2=V$ en dimension $n$

### Q25
#### Solution
Si $R^2=V$, alors $R^{2p}=0$, tandis que $R^{2p-2}=V^{p-1}\ne 0$. L’indice de $R$ est donc au moins $2p-1$. Or une matrice nilpotente de taille $n$ vérifie $R^n=0$. L’existence d’une racine impose $2p-1\le n$ : **il n’y a pas de solution lorsque $2p-1>n$**.

### Q26
#### Solution
Prenons $\boxed{V=J_n^2}$, de racine carrée $J_n$. Le bloc $J_n$ décale chaque vecteur canonique d’un rang et annule le dernier ; sa puissance d’exposant $k$ est donc nulle exactement quand $k\ge n$. Comme $V^k=J_n^{2k}$, l’indice de $V$ vaut $\lceil n/2\rceil$, qui est au moins 2 pour $n\ge 3$.

## Partie II — Deuxième partie

## II.A — Réduction des matrices nilpotentes

### Q27
#### Solution
Pour $F=\operatorname{Im}u$, on a $u(F)\subseteq F$. Soit $w$ l’endomorphisme induit sur $F$. Pour tout $k\ge 0$ et tout $z\in E$,
$$w^k(u(z))=u^{k+1}(z).$$
Il en résulte que $w^{p-1}=0$. En prenant $z$ tel que $u^{p-1}(z)\ne 0$, on obtient $w^{p-2}(u(z))\ne 0$. **L’indice de $w$ est $p-1$.**

### Q28
#### Solution
L’image par $u$ de chaque générateur $u^k(x)$ est le générateur suivant. Par linéarité, **$C_u(x)$ est stable par $u$**. L’ensemble des entiers $k\ge 1$ tels que $u^k(x)=0$ contient $p$, donc admet un minimum $s(x)$. On a $1\le s(x)\le p$ et $u^{s(x)-1}(x)\ne 0$ puisque $x\ne 0$.

### Q29
#### Solution
Posons $s=s(x)$. Les itérés de rang au moins $s$ sont nuls : **$(x,u(x),\ldots,u^{s-1}(x))$ engendre $C_u(x)$**. La famille est libre par l’argument de Q3 : si $h$ est le premier indice de coefficient non nul dans une relation, l’application de $u^{s-1-h}$ contredit $u^{s-1}(x)\ne 0$. C’est donc une base. Chaque vecteur est envoyé sur le suivant, sauf le dernier qui est annulé : **la matrice est $J_s$**.

### Q30
#### Solution
Raisonnons sur l’indice $p$, en toute dimension. Pour $p=1$, l’endomorphisme est nul et les droites engendrées par les vecteurs d’une base conviennent.

Pour $p\ge 2$, appliquons l’hypothèse de récurrence à $w=u|_{\operatorname{Im}u}$, d’indice $p-1$ par Q27. L’image possède ainsi une base formée de chaînes
$$(y_i,u(y_i),\ldots,u^{s_i-1}(y_i)),\qquad 1\le i\le h.$$
Notons $z_i=u^{s_i-1}(y_i)$ leurs derniers vecteurs. Prenons $x_i$ tel que $u(x_i)=y_i$ et plaçons-le au début de la chaîne correspondante. Les $z_i$ sont libres et appartiennent au noyau ; complétons-les en une base du noyau par des vecteurs $v_j$. Adjoignons ces derniers comme chaînes de longueur 1.

Dans la famille obtenue, les images des vecteurs non terminaux forment exactement la base choisie de $\operatorname{Im}u$. En appliquant $u$ à une relation, on annule donc tous les coefficients des vecteurs non terminaux. Les coefficients restants sont nuls aussi, car les vecteurs terminaux forment une base de $\ker u$. La famille est libre, de cardinal $\dim\operatorname{Im}u+\dim\ker u=n$. C’est une base.

En groupant ses vecteurs par chaînes, on obtient **$E$ comme somme directe des $C_u(x_i)$ et des $C_u(v_j)$**, ce qui achève la récurrence.

### Q31
#### Solution
Concaténons les bases de chaînes données par Q29. Comme chaque sous-espace de la somme directe est stable, tous les blocs hors diagonale sont nuls. La matrice est
$$\boxed{\operatorname{diag}\bigl(J_{s(x_1)},\ldots,J_{s(x_t)}\bigr)}$$

## II.B — Partitions d’entiers

### Q32
#### Solution
Les longueurs des chaînes sont des entiers positifs dont la somme est $n$, puisqu’elles fournissent une base. En rangeant les chaînes par longueurs décroissantes au sens large, on obtient une partition $\sigma=(\alpha_1,\ldots,\alpha_k)$ de $n$. Par Q31, dans la base ainsi ordonnée,
$$\boxed{\operatorname{Mat}_{\mathcal B}(u)=N_\sigma=\operatorname{diag}(J_{\alpha_1},\ldots,J_{\alpha_k})}$$
Le cas $u=0$ correspond à des blocs tous de taille 1.

### Q33
#### Solution
Sur les vecteurs canoniques, $J_\alpha^j e_i=e_{i+j}$ si $i+j\le\alpha$, et l’image est nulle sinon. En comptant les vecteurs distincts ainsi atteints,
$$\boxed{\operatorname{rg}(J_\alpha^j)=\max(\alpha-j,0)}$$
La première puissance de rang nul a pour exposant $\alpha$ : **l’indice est $\alpha$**, y compris pour $\alpha=1$.

### Q34
#### Solution
Une puissance de $N_\sigma$ est nulle si et seulement si chaque bloc à cette puissance est nul. L’indice de $u$ est donc la plus grande taille de bloc, soit $\boxed{\alpha_1=p}$.

### Q35
#### Solution
Les images des blocs de $N_\sigma^j$ sont en somme directe. En additionnant leurs rangs donnés par Q33, on obtient
$$\boxed{\operatorname{rg}(N_\sigma^j)=\sum_{i\in\Lambda_j}(\alpha_i-j)}$$
Les blocs de taille inférieure à $j$ sont nuls et ceux de taille $j$ contribuent pour zéro.

### Q36
#### Solution
Notons $r_j=\operatorname{rg}(u^j)$. Dans $d_j=r_{j-1}-r_j$, un bloc de taille $\alpha_i$ contribue pour
$$\max(\alpha_i-j+1,0)-\max(\alpha_i-j,0).$$
Cette différence vaut 1 si $\alpha_i\ge j$, et 0 sinon. Par additivité des rangs des blocs,
$$\boxed{d_j=\#\{i:\alpha_i\ge j\}}$$

### Q37
#### Solution
Tous les blocs sont de taille au moins 1. Leur nombre vaut $d_1$, avec $r_0=n$ et $r_1=r$. Ainsi $\boxed{k=n-r}$.

### Q38
#### Solution
Pour dénombrer les blocs de taille exactement $j$, on retranche des blocs de taille au moins $j$ ceux de taille au moins $j+1$. Leur nombre est
$$\boxed{m_j=d_j-d_{j+1}=r_{j-1}-2r_j+r_{j+1}}$$
Cela vaut aussi pour $j=n$, avec $d_{n+1}=0$.

### Q39
#### Solution
Les rangs des puissances ne dépendent pas de la base. Par Q38, les multiplicités de toutes les tailles sont donc les mêmes dans $N_\sigma$ et $N_{\sigma'}$. Les parts étant rangées dans le même ordre décroissant, $\boxed{\sigma=\sigma'}$.

### Q40
#### Solution
Par Q32 et Q39, il existe exactement une classe de similitude de matrices nilpotentes par partition de $n$. Un ensemble de matrices deux à deux non semblables en contient au plus une par classe ; l’ensemble des $N_\sigma$, pour $\sigma\in\Gamma_n$, atteint la borne. Le cardinal maximal est $\boxed{|\Gamma_n|}$.

## II.C — Applications

### Q41
#### Solution
Dans la base canonique, posons $w=-e_1+e_3+e_4+e_5$ et $z=2e_1-e_5$. Les colonnes de $A$ sont respectivement $0,w,z,-z,-e_1$. Les vecteurs $w,z,e_1$ sont libres, donc le rang vaut 3. On a
$$\begin{aligned}
u(w)&=-e_1,\\
u(z)&=e_1,\\
u(e_1)&=0.
\end{aligned}$$
Par suite, $\operatorname{Im}u^2=\mathbb C e_1$ et $u^3=0$. La suite des rangs, en partant de $u^0$, commence par $(5,3,1,0)$. Les différences sont $2,2,1$ : il y a deux blocs, tous deux de taille au moins 2, dont un de taille 3. Donc $\boxed{\sigma=(3,2)}$ et
$$N_\sigma=\operatorname{diag}(J_3,J_2)=\begin{pmatrix}
0&0&0&0&0\\
1&0&0&0&0\\
0&1&0&0&0\\
0&0&0&0&0\\
0&0&0&1&0
\end{pmatrix}.$$

### Q42
#### Solution
Par Q31, $M$ est semblable à une diagonale de blocs $J_\alpha$. Pour chaque bloc, soit $D_\alpha$ la diagonale de termes $1,2,\ldots,2^{\alpha-1}$, et soit $H_\alpha$ la matrice qui renverse l’ordre des vecteurs canoniques. On a
$$\begin{aligned}
D_\alpha J_\alpha D_\alpha^{-1}&=2J_\alpha,\\
H_\alpha J_\alpha H_\alpha^{-1}&=J_\alpha^\top.
\end{aligned}$$
En effet, le premier changement multiplie chaque coefficient sous-diagonal par 2 ; le second échange sous-diagonale et surdiagonale. En assemblant ces conjugaisons bloc par bloc, la forme de Q31 est semblable à son double et à sa transposée. Comme la multiplication par 2 et la transposition préservent les relations de similitude, **$M$, $2M$ et $M^\top$ sont semblables**.

### Q43
#### Solution
Si $M$ et $2M$ sont semblables, le spectre de $M$ est égal à son double. S’il contenait $\lambda\ne 0$, il contiendrait les $2^k\lambda$ pour tout $k\ge 0$, en infinité distincte. C’est impossible pour une matrice de taille finie. Le spectre complexe étant non vide, il est réduit à $\{0\}$. Par Q15, **$M$ est nilpotente**.

## II.D — Un algorithme de calcul du nombre de partitions de $n$

### Q44
#### Solution
La seule partition dont toutes les parts sont au plus 1 est celle constituée de $n$ fois 1. Donc $\boxed{y_{n,1}=1}$.

### Q45
#### Solution
Pour $n\ge 2$, la seule partition de $n$ dont le premier terme vaut $n$ est $(n)$. Toutes les autres sont dans $Y_{n,n-1}$. Comme $y_{0,0}=1$, on a bien
$$\boxed{y_{n,n}=y_{n,n-1}+y_{0,0}}$$

### Q46
#### Solution
Pour $2\le j<n$, les partitions de $Y_{n,j}$ qui ne sont pas dans $Y_{n,j-1}$ commencent par $j$. Enlever leur premier terme les met en bijection avec $Y_{n-j,j}$ : l’inverse consiste à remettre $j$ en tête. Ainsi $y_{n,j}=y_{n,j-1}+y_{n-j,j}$.

Aucune part d’une partition de $n-j$ ne dépasse $n-j$. On peut donc remplacer la borne $j$ du second terme par $\min(j,n-j)$. Avec Q45, on obtient, pour $2\le j\le n$,
$$\boxed{y_{n,j}=y_{n,j-1}+y_{n-j,\min(j,n-j)}}$$

### Q47
#### Solution
En initialisant la première colonne par Q44 puis en appliquant la récurrence ligne par ligne, on trouve :

| $n$ / $j$ | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | — | — | — | — |
| 2 | 1 | 2 | — | — | — |
| 3 | 1 | 2 | 3 | — | — |
| 4 | 1 | 3 | 4 | 5 | — |
| 5 | 1 | 3 | 5 | 6 | 7 |

### Q48
#### Solution
```python
def nombre_partitions(n):
    y = [[0] * (m + 1) for m in range(n + 1)]
    y[0][0] = 1
    for m in range(1, n + 1):
        y[m][1] = 1
        for j in range(2, m + 1):
            s = m - j
            y[m][j] = y[m][j - 1] + y[s][min(j, s)]
    return y[n][n]
```

Pour $n\ge 1$, les deux termes de chaque somme sont déjà calculés : l’un est à gauche sur la même ligne, l’autre sur une ligne antérieure. La fonction renvoie donc **$y_{n,n}$**.

### Q49
#### Solution
Toute partition de $n$ a une première part au plus égale à $n$. Ainsi $Y_{n,n}=\Gamma_n$ : **le résultat renvoyé est exactement le cardinal maximal de Q40**.

## Bilan

Chaque matrice nilpotente est semblable à un unique $N_\sigma$. L’indice est la plus grande part de $\sigma$, le nombre de blocs est la dimension du noyau et les rangs successifs déterminent toutes les tailles. Le nombre de classes en dimension $n$ est le nombre de partitions de $n$, calculé en Q48.
