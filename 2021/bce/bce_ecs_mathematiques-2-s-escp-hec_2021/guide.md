# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2a7baa85fbd7a94a401e43c97c614328532489c3#diff-05a8ee870a65c93b6c60ce3789e6e3a288cf00d67310a0d7fc63b9a99ac5eee4) |

## Présentation du sujet

Épreuve « Mathématiques 2 S (ESCP-HEC) » de la Banque commune d'épreuves (BCE), filière ECS, session 2021. Le sujet 283, à traiter en quatre heures sans calculatrice, porte sur les **polynômes factoriels** et sur l'**estimation d'une fonction du paramètre d'une loi de Poisson**.

La partie 1 compare la base canonique des polynômes à celle des puissances descendantes $x^{\underline r}$ ; les coefficients de passage $\sigma(r,k)$ et $s(r,k)$ sont les nombres de Stirling. La partie 2 en déduit les moments de la loi de Poisson. La partie 3 minore la variance des estimateurs dits réguliers par $\varphi'(\theta)^2/I(\theta)$. La partie 4 montre que la moyenne empirique est, presque sûrement, le seul estimateur efficace de $\theta$, puis la compare à la variance empirique.

Le sujet mobilise l'algèbre linéaire sur les polynômes (familles de degrés échelonnés, coordonnées dans une base), les séries et le théorème de transfert, la covariance et l'inégalité de Cauchy-Schwarz, puis le cours d'estimation : biais, suite convergente d'estimateurs, loi faible des grands nombres. Trois questions relèvent de l'informatique : un programme Scilab à écrire (3.e), un code à compléter et des histogrammes de simulation à interpréter (11 et 16).

L'épreuve est longue : seize questions et quarante-six sous-questions. Les parties s'enchaînent, mais l'énoncé donne tous les résultats utiles : on peut admettre une formule et poursuivre. Les questions 2.a, 3.a, 4.a, 5.a, 5.b, 7.a, 8, 9.a, 12.a, 13 et 15.a sont à ne pas laisser passer. Garder du temps pour 12.d, 14 et 15.d, plus délicates, et pour les deux lectures d'histogrammes (11.b et 16), qui se traitent sans calcul lourd.

L'énoncé rappelle que la présentation et la précision des raisonnements comptent pour une part importante de la note, et il invite à encadrer les résultats.

## Partie 1 — Polynômes factoriels

Toute la partie repose sur un fait d'algèbre linéaire : une famille de polynômes de degrés $0,1,\dots,r$ est une base de $F_r$. Les questions 3 et 4 calculent ensuite les coordonnées de chaque base dans l'autre.

### Q1

> [!INDICATION]
> Dans la relation de liaison, isoler le terme d'indice $m$ et comparer les degrés des deux membres.

> [!INDICATION]
> Pour 1.b), comparer le nombre de vecteurs de la famille à la dimension de $F_r$. Il reste à savoir quand tous les $Q_k$ sont dans $F_r$.

#### Solution

**1.a)** Les degrés $d_0<d_1<\dots<d_r$ sont des entiers naturels : aucun $Q_k$ n'est nul. Les $\lambda_k$ ne sont pas tous nuls, donc l'entier $m$ est bien défini.

La relation de l'énoncé s'écrit alors

$$
\lambda_mQ_m=-\sum_{k=0}^{m-1}\lambda_kQ_k.
$$

Comme $\lambda_m\neq0$, le membre de gauche est de degré $d_m$. Le membre de droite est nul si $m=0$. Sinon, c'est une combinaison linéaire de polynômes de degrés au plus $d_{m-1}$ : son degré est strictement inférieur à $d_m$. Dans les deux cas, les deux membres n'ont pas le même degré : c'est absurde.

On a démontré que toute combinaison linéaire nulle des $Q_k$ a tous ses coefficients nuls : **la famille $(Q_0,\dots,Q_r)$ est libre**. Plus généralement, des polynômes non nuls de degrés deux à deux distincts forment une famille libre.

**1.b)** La famille est libre et compte $r+1$ vecteurs, et $F_r$ est de dimension $r+1$. Elle en est donc une base si, et seulement si, tous ses vecteurs lui appartiennent. Comme $d_r$ est le plus grand des degrés, cela équivaut à $d_r\le r$.

Or des entiers naturels strictement croissants vérifient $d_k\ge k$ pour tout indice (récurrence immédiate). La condition $d_r\le r$ impose donc $d_r=r$, puis $d_k=k$ pour tout indice, car $d_k\le d_r-(r-k)$.

**La famille $(Q_0,\dots,Q_r)$ est une base de $F_r$ si, et seulement si, $d_k=k$ pour tout $k\in\llbracket0,r\rrbracket$, ce qui équivaut à $d_r\le r$. C'est une condition nécessaire et suffisante.**

> [!METHODE]
> Une famille libre qui compte autant de vecteurs que la dimension de l'espace en est une base, à condition que ses vecteurs soient bien dans cet espace. C'est ce dernier point qui fournit la condition sur les degrés.

> [!PIEGE]
> Le cas $m=0$ doit être traité : le membre de droite est alors une somme vide, donc le polynôme nul, qui n'a pas le degré $d_0$.

### Q2

> [!INDICATION]
> Un produit de facteurs du premier degré s'annule quand l'un des facteurs s'annule. Traiter à part le cas $r=0$.

> [!INDICATION]
> Pour 2.b), calculer le degré de chaque $V_k$ et utiliser la question 1.

> [!INDICATION]
> Pour 2.c), écrire $x^{\underline{r+1}}=(x-r)\,x^{\underline r}$ et ne suivre que les termes en $x^{r+1}$ et $x^r$.

#### Solution

**2.a)** La fonction $V_0=1$ n'a pas de racine. Pour $r\ge1$, un produit est nul si, et seulement si, l'un de ses facteurs l'est : **les racines de $V_r$ sont les entiers $0,1,\dots,r-1$**. Elles sont simples, puisque $V_r$ est de degré $r$.

**2.b)** Pour tout $k\in\llbracket0,r\rrbracket$, $V_k$ est un produit de $k$ facteurs unitaires du premier degré : il est unitaire et de degré $k$.

Les degrés sont donc $0<1<\dots<r$ et la condition de 1.b) est remplie : **$(V_0,\dots,V_r)$ est une base de $F_r$**.

**2.c)** On raisonne par récurrence sur $r\ge2$. Pour $r=2$, $x^{\underline2}=x^2-x$ et $\frac{2\times1}2=1$ : la formule est vraie, avec un reste nul.

Supposons la formule vraie au rang $r$. Comme $x^{\underline{r+1}}=(x-r)\,x^{\underline r}$ et $(x-r)\,o(x^{r-1})=o(x^r)$,

$$
\begin{aligned}
x^{\underline{r+1}}&=(x-r)\left(x^r-\frac{r(r-1)}2x^{r-1}+o(x^{r-1})\right)\\
&=x^{r+1}-\left(r+\frac{r(r-1)}2\right)x^r+\frac{r^2(r-1)}2x^{r-1}+o(x^r).
\end{aligned}
$$

Le terme en $x^{r-1}$ est négligeable devant $x^r$, et $r+\frac{r(r-1)}2=\frac{(r+1)r}2$. Donc

$$
x^{\underline{r+1}}\underset{x\to+\infty}{=}x^{r+1}-\frac{(r+1)r}2x^r+o(x^r).
$$

C'est la formule au rang $r+1$ : **elle est vraie pour tout entier $r\ge2$**.

En particulier, le coefficient de $x^{r-1}$ dans le polynôme $V_r$ vaut $-\frac{r(r-1)}2$. En effet, si ce coefficient est noté $a$, la différence des deux écritures de $V_r$ donne $\big(a+\frac{r(r-1)}2\big)x^{r-1}=o(x^{r-1})$, ce qui impose la valeur annoncée.

> [!PIEGE]
> Dans l'hérédité, le produit de $x$ par $o(x^{r-1})$ est un $o(x^r)$, et le terme en $x^{r-1}$ rejoint ce reste. La formule ne donne que les deux termes dominants : on ne peut rien en tirer sur le coefficient suivant.

### Q3

> [!INDICATION]
> Pour 3.a), il s'agit de coordonnées dans une base.

> [!INDICATION]
> Pour 3.b), évaluer l'égalité en des racines bien choisies des $V_k$, ou identifier les coefficients de plus haut degré.

> [!INDICATION]
> Pour 3.c), multiplier par $x$ la décomposition de $x^r$ et écrire $x=(x-k)+k$ devant $x^{\underline k}$. Pour 3.e), ranger les coefficients dans une matrice.

#### Solution

**3.a)** La fonction $U_r$ appartient à $F_r$, dont $(V_0,\dots,V_r)$ est une base d'après 2.b). Les réels $\sigma(r,k)$ sont les coordonnées de $U_r$ dans cette base : **ils existent et sont uniques**.

**3.b)** Pour tout réel $x$,

$$
x^r=\sum_{k=0}^{r}\sigma(r,k)\,x^{\underline k}.
$$

*Relation (1).* En $x=0$, le membre de gauche est nul car $r\ge1$. D'après 2.a), $0^{\underline k}=0$ pour $k\ge1$, et $0^{\underline0}=1$. Il reste $\sigma(r,0)=0$.

*Relation (2).* En $x=1$, $1^{\underline0}=1^{\underline1}=1$ et $1^{\underline k}=0$ pour $k\ge2$. Donc $1=\sigma(r,0)+\sigma(r,1)$, d'où $\sigma(r,1)=1$.

Par ailleurs, seul $V_r$ est de degré $r$, et il est unitaire. L'identification des coefficients de $x^r$ donne $\sigma(r,r)=1$.

*Relation (3).* Pour $r=1$, elle s'écrit $\sigma(1,0)=0$ : c'est la relation (1).

Pour $r\ge2$, on identifie les coefficients de $x^{r-1}$. Celui de $U_r$ est nul. À droite, seuls $V_r$ et $V_{r-1}$ contribuent, et la remarque finale de 2.c) donne

$$
0=-\frac{r(r-1)}2\,\sigma(r,r)+\sigma(r,r-1).
$$

Comme $\sigma(r,r)=1$, on obtient $\sigma(r,r-1)=\frac{r(r-1)}2$.

*Relation (4).* Pour $r\ge2$, en $x=2$ : $2^{\underline1}=2^{\underline2}=2$ et $2^{\underline k}=0$ pour $k\ge3$. Avec (1) et (2),

$$
2^r=2\,\sigma(r,1)+2\,\sigma(r,2)=2+2\,\sigma(r,2),
$$

d'où $\sigma(r,2)=2^{r-1}-1$.

**3.c)** Pour tout réel $x$ et tout entier naturel $k$, on écrit $x=(x-k)+k$ :

$$
x\,x^{\underline k}=x^{\underline{k+1}}+k\,x^{\underline k}.
$$

On multiplie par $x$ la décomposition de $x^r$ :

$$
\begin{aligned}
x^{r+1}&=\sum_{k=0}^{r}\sigma(r,k)\,x^{\underline{k+1}}+\sum_{k=0}^{r}k\,\sigma(r,k)\,x^{\underline k}\\
&=\sum_{k=1}^{r+1}\sigma(r,k-1)\,x^{\underline k}+\sum_{k=0}^{r}k\,\sigma(r,k)\,x^{\underline k}.
\end{aligned}
$$

Les coordonnées de $U_{r+1}$ dans la base $(V_0,\dots,V_{r+1})$ de $F_{r+1}$ sont uniques. En lisant celle de $V_k$ pour $k\in\llbracket1,r\rrbracket$, on obtient

$$
\boxed{\sigma(r+1,k)=\sigma(r,k-1)+k\,\sigma(r,k)}.
$$

**3.d)** On démontre par récurrence sur $r\ge1$ la propriété $\mathcal P(r)$ : « $\sigma(r,k)\in\mathbb N^*$ pour tout $k\in\llbracket1,r\rrbracket$ ». Elle est vraie pour $r=1$, car $\sigma(1,1)=1$.

Supposons $\mathcal P(r)$ et soit $k\in\llbracket1,r\rrbracket$. Dans la relation 3.c), $k\,\sigma(r,k)$ est un entier naturel non nul. Le terme $\sigma(r,k-1)$ est un entier naturel : il est nul si $k=1$ d'après (1), non nul sinon. Leur somme $\sigma(r+1,k)$ est donc un entier naturel non nul.

Enfin $\sigma(r+1,r+1)=1$ d'après (2). Donc $\mathcal P(r+1)$ est vraie, et **$\sigma(r,k)$ est un entier naturel non nul pour tout $r\ge1$ et tout $k\in\llbracket1,r\rrbracket$**.

**3.e)** On range $\sigma(r,k)$ dans le coefficient $(r,k)$ d'une matrice remplie de $1$ : les valeurs $\sigma(r,1)=\sigma(r,r)=1$ sont ainsi en place. La relation 3.c), écrite au rang $r-1$, donne les coefficients d'indice $k\in\llbracket2,r-1\rrbracket$.

```scilab
S = ones(5,5);
for r = 2:5
    for k = 2:r-1
        S(r,k) = S(r-1,k-1) + k*S(r-1,k);
    end
    disp(S(r,1:r))
end
```

Le programme affiche successivement $(1,1)$, puis $(1,3,1)$, puis $(1,7,6,1)$, puis $(1,15,25,10,1)$.

> [!METHODE]
> Pour lire une coordonnée dans la base des $V_k$, on évalue en de petits entiers : la valeur en un entier $j$ annule tous les $V_k$ d'indice $k>j$. Les coefficients de plus haut degré s'obtiennent au contraire par identification.

> [!PIEGE]
> En Scilab, les indices commencent à $1$ : la colonne $k$ contient $\sigma(r,k)$ et la valeur $\sigma(r,0)=0$ n'est pas stockée. Pour $r=2$, la boucle intérieure `for k = 2:1` ne s'exécute pas.

### Q4

> [!INDICATION]
> Pour 4.a), reprendre l'argument de 3.a) avec l'autre base.

> [!INDICATION]
> Pour 4.b), partir de $x^{\underline{r+1}}=(x-r)\,x^{\underline r}$ et identifier les coefficients. Pour $s(r,1)$, chercher d'abord la valeur de $s(r,0)$.

> [!INDICATION]
> Pour 4.c), multiplier la relation de récurrence par le signe attendu. Pour 4.d), reporter une décomposition dans l'autre et permuter deux sommes finies.

#### Solution

**4.a)** La fonction $V_r$ appartient à $F_r$, dont $(U_0,\dots,U_r)$ est la base canonique. Les réels $s(r,k)$ sont les coordonnées de $V_r$ dans cette base : **ils existent et sont uniques**.

**4.b)** Pour tout réel $x$, $x^{\underline{r+1}}=(x-r)\,x^{\underline r}$, donc

$$
\begin{aligned}
x^{\underline{r+1}}&=\sum_{k=0}^{r}s(r,k)\,x^{k+1}-r\sum_{k=0}^{r}s(r,k)\,x^k\\
&=\sum_{k=1}^{r+1}s(r,k-1)\,x^k-r\sum_{k=0}^{r}s(r,k)\,x^k.
\end{aligned}
$$

Par unicité des coefficients d'un polynôme, on lit celui de $x^k$ pour $k\in\llbracket1,r\rrbracket$ :

$$
\boxed{s(r+1,k)=s(r,k-1)-r\,s(r,k)}.
$$

*Valeur de $s(r,1)$.* Pour $r\ge1$, $s(r,0)=V_r(0)=0$ d'après 2.a). La relation précédente, pour $k=1$, devient $s(r+1,1)=-r\,s(r,1)$.

Comme $x^{\underline1}=x$, on a $s(1,1)=1$. Par récurrence immédiate, pour tout $r\ge1$,

$$
\boxed{s(r,1)=(-1)^{r-1}(r-1)!}.
$$

**4.c)** On démontre par récurrence sur $r\ge1$ la propriété $\mathcal H(r)$ : « $(-1)^{r+k}s(r,k)>0$ pour tout $k\in\llbracket1,r\rrbracket$ ». Elle est vraie pour $r=1$, car $s(1,1)=1$.

Supposons $\mathcal H(r)$ et soit $k\in\llbracket1,r\rrbracket$. On multiplie la relation 4.b) par $(-1)^{r+1+k}$ :

$$
(-1)^{r+1+k}s(r+1,k)=(-1)^{r+k-1}s(r,k-1)+r\,(-1)^{r+k}s(r,k).
$$

Le dernier terme est strictement positif d'après $\mathcal H(r)$. Le premier l'est aussi si $k\ge2$ ; il est nul si $k=1$, car $s(r,0)=0$. Le membre de gauche est donc strictement positif.

Enfin $s(r+1,r+1)=1$, car $V_{r+1}$ est unitaire, et $(-1)^{2r+2}=1$. Donc $\mathcal H(r+1)$ est vraie : **$s(r,k)$ est non nul et a le signe de $(-1)^{r+k}$**.

**4.d)** Soit $r\ge1$. On reporte les décompositions de 4.a) dans celle de $x^r$, puis on permute les deux sommes finies, indexées par $0\le\ell\le k\le r$ :

$$
\begin{aligned}
x^r&=\sum_{k=0}^{r}\sigma(r,k)\sum_{\ell=0}^{k}s(k,\ell)\,x^\ell\\
&=\sum_{\ell=0}^{r}\left(\sum_{k=\ell}^{r}\sigma(r,k)\,s(k,\ell)\right)x^\ell.
\end{aligned}
$$

Par unicité des coefficients du polynôme $U_r$, le coefficient de $x^\ell$ vaut un si $\ell=r$ et zéro si $\ell\le r-1$. Pour $\ell=r$, la somme intérieure se réduit à un terme :

$$
\boxed{\sigma(r,r)\,s(r,r)=1}.
$$

Pour tout $\ell\in\llbracket0,r-1\rrbracket$,

$$
\boxed{\sum_{k=\ell}^{r}\sigma(r,k)\,s(k,\ell)=0}.
$$

**4.e)** Comme $\sigma(r,r)=1$, la première relation de 4.d) donne, pour tout $r\ge1$,

$$
\boxed{s(r,r)=1}.
$$

Pour $r\ge2$ et $\ell=r-1$, la seconde relation s'écrit

$$
\sigma(r,r-1)\,s(r-1,r-1)+\sigma(r,r)\,s(r,r-1)=0.
$$

Avec $s(r-1,r-1)=1$, $\sigma(r,r)=1$ et la relation (3), on obtient

$$
\boxed{s(r,r-1)=-\frac{r(r-1)}2}.
$$

On retrouve le coefficient de $x^{r-1}$ obtenu en 2.c).

> [!METHODE]
> La question 4.d) exprime que les deux changements de base sont inverses l'un de l'autre : les tableaux triangulaires des $\sigma(r,k)$ et des $s(r,k)$ sont les matrices de passage entre les $U_k$ et les $V_k$.

> [!PIEGE]
> Dans l'interversion des sommes, l'indice $k$ va de $\ell$ à $r$, et non de $0$ à $r$ : le domaine de sommation est le triangle $0\le\ell\le k\le r$.

## Partie 2 — Quelques propriétés de la loi de Poisson

Les puissances descendantes sont adaptées à la loi de Poisson : leur espérance se calcule en une ligne. Les nombres $\sigma(r,k)$ ramènent ensuite les moments ordinaires à ces moments factoriels.

### Q5

> [!INDICATION]
> Pour 5.b), les coefficients cherchés sont des $\sigma(r,k)$ : les relations (1) à (4) suffisent jusqu'à $r=4$.

> [!INDICATION]
> Pour 5.c), utiliser le théorème de transfert, puis comparer le terme général à celui d'une série de Riemann.

#### Solution

**5.a)** **$\mathbb E(X)=\theta$, $\mathbb V(X)=\theta$ et $\mathbb E(X^2)=\mathbb V(X)+\mathbb E(X)^2=\theta+\theta^2$.**

**5.b)** D'après 3.b), $\sigma(r,0)=0$ et $\sigma(r,1)=\sigma(r,r)=1$ ; de plus $\sigma(3,2)=3$, $\sigma(4,2)=7$ et $\sigma(4,3)=6$. Les formules admises donnent

$$
\begin{aligned}
X&=X^{\underline1},\\
X^2&=X^{\underline2}+X^{\underline1},\\
X^3&=X^{\underline3}+3X^{\underline2}+X^{\underline1},\\
X^4&=X^{\underline4}+6X^{\underline3}+7X^{\underline2}+X^{\underline1}.
\end{aligned}
$$

**5.c)** Soit $r\in\mathbb N^*$. D'après le théorème de transfert, $X$ admet un moment d'ordre $r$ si, et seulement si, la série de terme général positif $k^r\frac{\theta^k}{k!}e^{-\theta}$ converge.

Par croissances comparées, $\frac{k^{r+2}}{2^k}$ et $\frac{(2\theta)^k}{k!}$ tendent vers $0$ quand $k$ tend vers $+\infty$. Leur produit aussi :

$$
k^2\times k^r\frac{\theta^k}{k!}=\frac{k^{r+2}}{2^k}\times\frac{(2\theta)^k}{k!}\xrightarrow[k\to+\infty]{}0.
$$

Donc $k^r\frac{\theta^k}{k!}=o\big(\frac1{k^2}\big)$. Par comparaison à une série de Riemann convergente, la série converge : **$X$ admet des moments de tous ordres**.

> [!METHODE]
> Pour la convergence d'une série à termes positifs, on reste dans les outils du programme : croissances comparées, puis comparaison à une série de Riemann.

### Q6

> [!INDICATION]
> Pour 6.a), une puissance de $X^{\underline r}$ est un polynôme en $X$.

> [!INDICATION]
> Pour 6.b), simplifier $k^{\underline r}/k!$, puis changer d'indice pour reconnaître une série exponentielle.

#### Solution

**6.a)** Soit $m\in\mathbb N^*$. D'après la formule admise, $X^{\underline r}$ est une combinaison linéaire de $1,X,\dots,X^r$. Donc $(X^{\underline r})^m$ est une combinaison linéaire de $1,X,\dots,X^{rm}$.

Chacune de ces variables admet une espérance d'après 5.c), donc $(X^{\underline r})^m$ aussi : **$X^{\underline r}$ admet des moments de tous ordres**.

**6.b)** La série ci-dessous converge absolument d'après 6.a). Le théorème de transfert donne

$$
\mathbb E(X^{\underline r})=\sum_{k=0}^{+\infty}k^{\underline r}\,\frac{\theta^k}{k!}\,e^{-\theta}.
$$

D'après 2.a), $k^{\underline r}=0$ pour $k\le r-1$. Pour $k\ge r$, $\frac{k^{\underline r}}{k!}=\frac1{(k-r)!}$. Avec le changement d'indice $j=k-r$,

$$
\begin{aligned}
\mathbb E(X^{\underline r})&=e^{-\theta}\sum_{k=r}^{+\infty}\frac{\theta^k}{(k-r)!}\\
&=\theta^r\,e^{-\theta}\sum_{j=0}^{+\infty}\frac{\theta^j}{j!}\\
&=\theta^r.
\end{aligned}
$$

$$
\boxed{\mathbb E(X^{\underline r})=\theta^r}.
$$

**6.c)** Par linéarité de l'espérance, 5.b) et 6.b) donnent

$$
\boxed{\mathbb E(X^3)=\theta^3+3\theta^2+\theta}
$$

et

$$
\boxed{\mathbb E(X^4)=\theta^4+6\theta^3+7\theta^2+\theta}.
$$

> [!METHODE]
> Pour la loi de Poisson, on calcule d'abord les moments factoriels $\mathbb E(X^{\underline r})$, puis on revient aux moments ordinaires grâce aux $\sigma(r,k)$. La même idée sert en 12.c) et 12.d).

### Q7

> [!INDICATION]
> Pour 7.a), écrire $g$ comme une somme avant de dériver par rapport à $\theta$.

> [!INDICATION]
> Pour 7.b), relier $X^{\underline{r+1}}$ à $X^{\underline r}$, puis utiliser $\operatorname{Cov}(A,B)=\mathbb E(AB)-\mathbb E(A)\,\mathbb E(B)$.

> [!INDICATION]
> Pour 7.c), penser à une inégalité classique entre une covariance et deux variances.

#### Solution

**7.a)** Pour $\theta>0$, $g(\theta,k)=k\ln\theta-\ln(k!)-\theta$. Cette fonction de $\theta$ est dérivable sur $\mathbb R_+^*$ et

$$
\boxed{\partial_1(g)(\theta,k)=\frac k\theta-1}.
$$

Par conséquent, **$\partial_1(g)(\theta,X)=\frac X\theta-1=\frac{X-\theta}\theta$**.

**7.b)** Comme $X^{\underline{r+1}}=X^{\underline r}\,(X-r)$, on a bien $X\,X^{\underline r}=X^{\underline{r+1}}+r\,X^{\underline r}$.

Les variables $X$ et $X^{\underline r}$ admettent un moment d'ordre $2$ (5.c et 6.a), donc leur covariance existe. Avec 6.b),

$$
\begin{aligned}
\operatorname{Cov}(X,X^{\underline r})&=\mathbb E(X\,X^{\underline r})-\mathbb E(X)\,\mathbb E(X^{\underline r})\\
&=\theta^{r+1}+r\,\theta^r-\theta\times\theta^r\\
&=r\,\theta^r.
\end{aligned}
$$

$$
\boxed{\operatorname{Cov}(X,X^{\underline r})=r\,\theta^r}.
$$

**7.c)** Une constante additive ne change pas la covariance. Par linéarité à gauche,

$$
\operatorname{Cov}\big(\partial_1(g)(\theta,X),X^{\underline r}\big)=\frac1\theta\operatorname{Cov}(X,X^{\underline r})=r\,\theta^{r-1}.
$$

L'inégalité de Cauchy-Schwarz s'écrit $\operatorname{Cov}(A,B)^2\le\mathbb V(A)\,\mathbb V(B)$ pour deux variables admettant une variance. Ici $\mathbb V\big(\frac X\theta-1\big)=\frac{\mathbb V(X)}{\theta^2}=\frac1\theta$. Donc

$$
r^2\theta^{2r-2}\le\frac1\theta\,\mathbb V(X^{\underline r}),
$$

c'est-à-dire, pour tout $\theta>0$ et tout $r\in\mathbb N^*$,

$$
\boxed{\mathbb V(X^{\underline r})\ge r^2\theta^{2r-1}}.
$$

> [!PIEGE]
> Retrancher la constante $1$ ne change ni la covariance ni la variance. Diviser par $\theta$ divise la covariance par $\theta$, mais la variance par $\theta^2$.

## Partie 3 — Estimation ponctuelle de fonctions du paramètre θ

On dérive par rapport à $\theta$ le logarithme de la loi de l'échantillon. La variable obtenue, $Z_\theta$, est centrée, et l'inégalité de Cauchy-Schwarz appliquée à $T$ et $Z_\theta$ minore la variance de tout estimateur régulier.

### Q8

> [!INDICATION]
> Pour 8.a), regrouper les puissances de $\theta$ et les exponentielles. Dériver $G$ d'abord, puis utiliser $F=e^G$.

> [!INDICATION]
> Pour 8.b), écrire $Z_\theta$ à l'aide de la somme des $X_i$ : linéarité pour l'espérance, indépendance pour la variance.

#### Solution

**8.a)** On note $K=k_1+\dots+k_n$. Par produit,

$$
F(\theta,k_1,\dots,k_n)=\frac{\theta^K\,e^{-n\theta}}{k_1!\cdots k_n!}.
$$

Cette fonction de $\theta$ est dérivable et strictement positive sur $\mathbb R_+^*$. Par composition avec le logarithme, $G$ l'est aussi, et

$$
G(\theta,k_1,\dots,k_n)=K\ln\theta-n\theta-\sum_{i=1}^{n}\ln(k_i!).
$$

En dérivant par rapport à $\theta$ :

$$
\boxed{\partial_1(G)(\theta,k_1,\dots,k_n)=\frac{k_1+\dots+k_n}\theta-n}.
$$

Comme $F=e^G$, on a $\partial_1(F)=\partial_1(G)\times F$, soit

$$
\boxed{\partial_1(F)(\theta,k_1,\dots,k_n)=\left(\frac{k_1+\dots+k_n}\theta-n\right)F(\theta,k_1,\dots,k_n)}.
$$

**8.b)** D'après 8.a), $Z_\theta=\frac1\theta\sum_{i=1}^nX_i-n$. Par linéarité de l'espérance, $\mathbb E(Z_\theta)=\frac{n\theta}\theta-n=0$ : **$Z_\theta$ est centrée**.

Les $X_i$ sont indépendantes et admettent une variance, donc $Z_\theta$ aussi et

$$
\begin{aligned}
\mathbb V(Z_\theta)&=\frac1{\theta^2}\sum_{i=1}^{n}\mathbb V(X_i)\\
&=\frac n\theta.
\end{aligned}
$$

Cette variance est strictement positive :

$$
\boxed{I(\theta)=\frac n\theta}.
$$

> [!METHODE]
> L'égalité $\partial_1(F)=\partial_1(G)\times F$, dérivée d'un logarithme, est la clef de la partie 3 : elle transforme une somme pondérée par $\partial_1(F)$ en une espérance.

### Q9

> [!INDICATION]
> Pour 9.a), revenir à la définition du biais.

> [!INDICATION]
> Pour 9.b), écrire $(R_1)$ avec la formule de transfert et se demander quelle opération ferait passer de $(R_1)$ à $(R_3)$.

#### Solution

**9.a)** Oui. La variable $T$ est une fonction de l'échantillon qui ne dépend pas de $\theta$, et la condition $(R_1)$ donne $\mathbb E(T)=\varphi(\theta)$ pour tout $\theta>0$.

Son biais est nul : **$T$ est un estimateur sans biais de $\varphi(\theta)$**.

**9.b)** Lorsque la formule de transfert s'applique, la condition $(R_1)$ s'écrit

$$
\varphi(\theta)=\sum_{(k_1,\dots,k_n)\in\mathbb N^n}t(k_1,\dots,k_n)\,F(\theta,k_1,\dots,k_n).
$$

La condition $(R_3)$ affirme que la dérivée de cette somme s'obtient en dérivant chaque terme par rapport à $\theta$. Or la somme porte sur une infinité de termes. La linéarité de la dérivation ne vaut que pour une somme finie, et aucun théorème du programme n'autorise à dériver terme à terme la somme d'une série.

Dériver revient à passer à la limite dans un taux d'accroissement : il faudrait permuter cette limite et une somme infinie, ce qui n'est pas toujours licite. **La condition $(R_3)$ est donc une hypothèse supplémentaire.**

> [!PIEGE]
> Répondre seulement « on ne peut pas dériver » ne suffit pas. Il faut dire ce qui manque : la somme est infinie, et la dérivation terme à terme n'est justifiée que pour une somme finie.

### Q10

> [!INDICATION]
> Remplacer $\partial_1(F)$ grâce à 8.a) et reconnaître la formule de transfert rappelée par l'énoncé.

> [!INDICATION]
> Pour 10.b), l'inégalité est celle qui a servi en 7.c).

#### Solution

**10.a)** D'après 8.a), $\partial_1(F)=\partial_1(G)\times F$. La condition $(R_3)$ s'écrit donc

$$
\varphi'(\theta)=\sum_{(k_1,\dots,k_n)\in\mathbb N^n}t(k_1,\dots,k_n)\,\partial_1(G)(\theta,k_1,\dots,k_n)\,F(\theta,k_1,\dots,k_n),
$$

où la série est absolument convergente. La formule de transfert s'applique à la fonction $u_\theta=t\times\partial_1(G)(\theta,\cdot)$. La variable $u_\theta(X_1,\dots,X_n)=T\times Z_\theta$ est d'espérance finie et

$$
\boxed{\varphi'(\theta)=\mathbb E(T\times Z_\theta)}.
$$

Les variables $T$ et $Z_\theta$ admettent une variance, d'après $(R_2)$ et 8.b) : leur covariance existe. Comme $Z_\theta$ est centrée,

$$
\operatorname{Cov}(T,Z_\theta)=\mathbb E(TZ_\theta)-\mathbb E(T)\,\mathbb E(Z_\theta)=\mathbb E(TZ_\theta).
$$

Donc **$\varphi'(\theta)=\mathbb E(T\times Z_\theta)=\operatorname{Cov}(T,Z_\theta)$ pour tout $\theta>0$**.

**10.b)** Par l'inégalité de Cauchy-Schwarz et 10.a),

$$
\begin{aligned}
\big(\varphi'(\theta)\big)^2&=\operatorname{Cov}(T,Z_\theta)^2\\
&\le\mathbb V(T)\,\mathbb V(Z_\theta)\\
&=\mathbb V(T)\,I(\theta).
\end{aligned}
$$

Comme $I(\theta)>0$, on en déduit, pour tout $\theta>0$,

$$
\boxed{\mathbb V(T)\ge\frac{\big(\varphi'(\theta)\big)^2}{I(\theta)}}.
$$

> [!METHODE]
> Le schéma est celui de 7.c) : une variable centrée $Z_\theta$, une covariance égale à $\varphi'(\theta)$, puis l'inégalité de Cauchy-Schwarz. La question 7.c) est le cas $n=1$ et $T=X^{\underline r}$.

### Q11

> [!INDICATION]
> Pour 11.a), que représente une colonne de la matrice `X` ? Quelle somme donne une réalisation de $Z_\theta$ ?

> [!INDICATION]
> Pour 11.b), comparer les variances $I(\theta)$ des quatre couples. Pour deux couples de même variance, chercher les valeurs que peut prendre $Z_\theta$.

#### Solution

**11.a)** La matrice `X` a $n$ lignes et $N$ colonnes. Ses coefficients sont des réalisations indépendantes de la loi de Poisson de paramètre $\theta$ : chaque colonne est une réalisation de l'échantillon $(X_1,\dots,X_n)$.

Il faut donc additionner les $n$ coefficients de chaque colonne. D'après le rappel de l'énoncé, c'est ce que fait `sum(X,'r')`, qui renvoie une ligne de taille $(1,N)$.

```scilab
function ech=Z_th(n, theta)
    X=grand(n,N,'poi',theta);
    ech = (sum(X,'r') - n*theta)/theta
endfunction
```

Le coefficient d'indice $j$ de `ech` vaut $\frac1\theta\big(x_{1,j}+\dots+x_{n,j}\big)-n$ : c'est une réalisation de $Z_\theta$. Les colonnes étant indépendantes, `ech` contient $N$ réalisations indépendantes de $Z_\theta$.

Avec `'c'`, on obtiendrait $n$ sommes de $N$ termes, sans rapport avec $Z_\theta$. La variable `N` doit être définie avant l'appel.

**11.b)** La variable $Z_\theta$ est centrée, de variance $I(\theta)=n/\theta$.

| Couple $(n,\theta)$ | $(10,4)$ | $(20,4)$ | $(40,4)$ | $(50,5)$ |
|---|---|---|---|---|
| Variance $I(\theta)$ | $2{,}5$ | $5$ | $10$ | $10$ |
| Écart-type | $\approx1{,}6$ | $\approx2{,}2$ | $\approx3{,}2$ | $\approx3{,}2$ |

Plus la variance est grande, plus l'histogramme est étalé, et plus il est bas puisque l'aire totale vaut $1$. La figure C, la plus resserrée, correspond à $(10,4)$ et la figure B à $(20,4)$. Les figures A et D, également étalées, correspondent aux deux couples de variance $10$.

Pour les départager, on écrit $Z_\theta=(S-n\theta)/\theta$, où $S=X_1+\dots+X_n$ est à valeurs entières. Les valeurs possibles de $Z_\theta$ sont donc espacées de $1/\theta$.

Ce pas vaut $0{,}25$ si $\theta=4$ et $0{,}2$ si $\theta=5$. Les figures B et C, tracées avec $\theta=4$, ont un profil régulier : chaque classe contient le même nombre de valeurs possibles (trois, pour une largeur de classe lue sur le graphique d'environ $0{,}75$). La figure A a le même profil régulier.

La figure D est en dents de scie : ses classes contiennent tantôt trois, tantôt quatre valeurs possibles. C'est ce qui se produit avec le pas $0{,}2$.

**Figure C : $(10,4)$. Figure B : $(20,4)$. Figure A : $(40,4)$. Figure D : $(50,5)$.**

Contrôle : par le théorème central limite, la loi de $Z_\theta$ est proche d'une loi normale centrée de variance $I(\theta)$, dont la densité culmine à $1/\sqrt{2\pi I(\theta)}$. Pour les trois variances du tableau, ce maximum vaut environ $0{,}25$, puis $0{,}18$, puis $0{,}13$ : ce sont les hauteurs maximales lues sur C, B et A.

> [!PIEGE]
> Dans `sum(X,'r')`, la lettre `r` désigne la forme du résultat, une ligne : les sommes sont faites colonne par colonne. Vérifier la taille obtenue : il faut $N$ valeurs, et non $n$.

### Q12

> [!INDICATION]
> La variable $S_n$ suit une loi de Poisson : toute la partie 2 s'applique, avec un autre paramètre.

> [!INDICATION]
> Pour $(R_3)$, transformer la somme en espérance comme en 10.a), puis faire apparaître la covariance de 7.b).

> [!INDICATION]
> Pour 12.c), décomposer $(x^{\underline2})^2$ sur les puissances descendantes. Pour 12.d), montrer que la variance tend vers $0$ en ne gardant que le terme dominant de chaque moment.

#### Solution

**12.a)** Les $X_i$ sont indépendantes et suivent la loi de Poisson de paramètre $\theta$. Par stabilité, **$S_n$ suit la loi de Poisson de paramètre $n\theta$**, et $\mathbb E(S_n)=\mathbb V(S_n)=n\theta$.

**12.b)** On a $M_{r,n}=t(X_1,\dots,X_n)$ avec $t(k_1,\dots,k_n)=\frac{(k_1+\dots+k_n)^{\underline r}}{n^r}$, qui ne dépend pas de $\theta$.

Comme $S_n$ suit une loi de Poisson, la partie 2 s'applique à $S_n$, avec le paramètre $n\theta$ à la place de $\theta$.

*Condition $(R_1)$.* D'après 6.b), $\mathbb E(S_n^{\underline r})=(n\theta)^r$, donc $\mathbb E(M_{r,n})=\theta^r$.

*Condition $(R_2)$.* D'après 6.a), $S_n^{\underline r}$ admet un moment d'ordre $2$, donc $\mathbb V(M_{r,n})$ existe.

*Condition $(R_3)$.* La série de terme général $t\times\partial_1(F)$ est admise absolument convergente. Comme en 10.a), l'égalité $\partial_1(F)=\partial_1(G)\times F$ et la formule de transfert donnent

$$
\sum_{(k_1,\dots,k_n)\in\mathbb N^n}t(k_1,\dots,k_n)\,\partial_1(F)(\theta,k_1,\dots,k_n)=\mathbb E(M_{r,n}\,Z_\theta).
$$

Or $Z_\theta=\frac{S_n-n\theta}\theta$ et $\mathbb E(S_n)=n\theta$. Avec 7.b) appliquée à $S_n$,

$$
\begin{aligned}
\mathbb E(M_{r,n}\,Z_\theta)&=\frac1{n^r\theta}\Big(\mathbb E(S_n\,S_n^{\underline r})-n\theta\,\mathbb E(S_n^{\underline r})\Big)\\
&=\frac1{n^r\theta}\operatorname{Cov}(S_n,S_n^{\underline r})\\
&=\frac{r\,(n\theta)^r}{n^r\theta}\\
&=r\,\theta^{r-1}.
\end{aligned}
$$

C'est $\varphi'(\theta)$ : la condition $(R_3)$ est vérifiée. **$M_{r,n}$ est un estimateur régulier de $\theta^r$.**

On applique alors 10.b) avec $\varphi'(\theta)=r\,\theta^{r-1}$ et $I(\theta)=n/\theta$. Pour tout $\theta>0$,

$$
\boxed{\mathbb V(M_{r,n})\ge\frac{r^2\theta^{2r-1}}n}.
$$

**12.c)** On pose $\lambda=n\theta$. On décompose d'abord $(x^{\underline2})^2$ sur les puissances descendantes :

$$
\begin{aligned}
x^{\underline4}+4x^{\underline3}+2x^{\underline2}&=x(x-1)\big[(x-2)(x-3)+4(x-2)+2\big]\\
&=x(x-1)\,(x^2-x)\\
&=\big(x^{\underline2}\big)^2.
\end{aligned}
$$

En appliquant 6.b) à $S_n$, de paramètre $\lambda$,

$$
\mathbb E\big((S_n^{\underline2})^2\big)=\lambda^4+4\lambda^3+2\lambda^2.
$$

Comme $\mathbb E(S_n^{\underline2})=\lambda^2$, on obtient $\mathbb V(S_n^{\underline2})=4\lambda^3+2\lambda^2$. En divisant par $n^4$,

$$
\boxed{\mathbb V(M_{2,n})=\frac{4\theta^3}n+\frac{2\theta^2}{n^2}}.
$$

L'estimateur $M_{2,n}$ est sans biais et sa variance tend vers $0$. Par l'inégalité de Bienaymé-Tchebychev, pour tout $\varepsilon>0$,

$$
\mathbb P\big(|M_{2,n}-\theta^2|\ge\varepsilon\big)\le\frac{\mathbb V(M_{2,n})}{\varepsilon^2}\xrightarrow[n\to+\infty]{}0.
$$

**La suite $(M_{2,n})_{n\ge1}$ converge en probabilité vers $\theta^2$ : c'est une suite convergente d'estimateurs de $\theta^2$.**

**12.d)** Oui. Soit $k\in\mathbb N^*$. La formule admise et 6.b), appliquées à $S_n$, donnent par linéarité

$$
\mathbb E(S_n^k)=\sum_{j=1}^{k}\sigma(k,j)\,(n\theta)^j.
$$

C'est un polynôme en $n$ de degré $k$, de coefficient dominant $\sigma(k,k)\,\theta^k=\theta^k$. Donc

$$
\boxed{\mathbb E(S_n^k)\underset{n\to+\infty}{\sim}(n\theta)^k}.
$$

Par ailleurs, $S_n^{\underline r}$ est un polynôme unitaire de degré $r$ en $S_n$, puisque $s(r,r)=1$.

Son carré est unitaire de degré $2r$ : il existe des réels $c_0,\dots,c_{2r-1}$, indépendants de $n$, tels que

$$
(S_n^{\underline r})^2=S_n^{2r}+\sum_{j=0}^{2r-1}c_j\,S_n^j.
$$

On divise par $n^{2r}$ et on prend l'espérance :

$$
\mathbb E(M_{r,n}^2)=\frac{\mathbb E(S_n^{2r})}{n^{2r}}+\sum_{j=0}^{2r-1}c_j\,\frac{\mathbb E(S_n^j)}{n^{2r}}.
$$

D'après l'équivalent précédent, le premier terme tend vers $\theta^{2r}$.

Chaque terme de la somme tend vers zéro. En effet, pour $j\ge1$, $\mathbb E(S_n^j)$ est équivalent à $(n\theta)^j$ avec $j<2r$ ; pour $j=0$, le terme vaut $c_0/n^{2r}$.

Donc $\mathbb E(M_{r,n}^2)$ tend vers $\theta^{2r}$, et comme $\mathbb E(M_{r,n})=\theta^r$,

$$
\mathbb V(M_{r,n})=\mathbb E(M_{r,n}^2)-\theta^{2r}\xrightarrow[n\to+\infty]{}0.
$$

L'estimateur $M_{r,n}$ est sans biais et sa variance tend vers $0$. L'inégalité de Bienaymé-Tchebychev conclut comme en 12.c) : **pour tout $r\ge1$, $(M_{r,n})_{n\ge1}$ est une suite convergente d'estimateurs de $\theta^r$**.

> [!METHODE]
> Un estimateur sans biais dont la variance tend vers $0$ définit une suite convergente : c'est l'inégalité de Bienaymé-Tchebychev. Pour 12.d), il suffit donc du terme dominant de chaque moment, pas de la valeur exacte de la variance.

> [!PIEGE]
> $\mathbb E\big((S_n^{\underline2})^2\big)$ n'est pas $\mathbb E(S_n^{\underline4})$ : le carré d'une puissance descendante n'est pas une puissance descendante. Il faut le décomposer avant d'appliquer 6.b).

## Partie 4 — Le cas φ(θ) = θ

La borne de la partie 3 vaut ici $\theta/n$ et elle est atteinte par la moyenne empirique. On en déduit l'unicité de l'estimateur efficace, puis on étudie un second estimateur sans biais, la variance empirique.

### Q13

> [!INDICATION]
> Reconnaître dans $\overline X_n$ un cas particulier de la question 12.

> [!INDICATION]
> Pour 13.b), calculer $\varphi'$ et comparer la borne obtenue à la variance de $\overline X_n$.

#### Solution

**13.a)** On a $\overline X_n=\frac{S_n}n=M_{1,n}$. D'après 12.b) avec $r=1$, **$\overline X_n$ est un estimateur régulier de $\theta$**. En particulier $\mathbb E(\overline X_n)=\theta$ et $\mathbb V(\overline X_n)=\frac{\mathbb V(S_n)}{n^2}=\frac\theta n$.

**13.b)** Ici $\varphi(\theta)=\theta$, donc $\varphi'(\theta)=1$, et $I(\theta)=n/\theta$. L'inégalité de 10.b) devient : pour tout estimateur régulier $T$ de $\theta$ et tout $\theta>0$,

$$
\boxed{\mathbb V(T)\ge\frac\theta n}.
$$

D'après 13.a), $\overline X_n$ atteint cette borne : sa variance est minimale parmi celles des estimateurs réguliers de $\theta$.

### Q14

> [!INDICATION]
> Pour 14.a), écrire $\psi(\alpha)$ comme une combinaison linéaire de $\overline X_n$ et de $Y$, puis vérifier les trois conditions par linéarité.

> [!INDICATION]
> Pour 14.b), la variance de $\psi(\alpha)$ est un trinôme en $\alpha$ qui ne descend jamais sous sa valeur en $\alpha=0$.

> [!INDICATION]
> Pour 14.c), développer la variance d'une différence. Que dire d'une variable de variance nulle ?

#### Solution

**14.a)** On écrit $\psi(\alpha)=(1-\alpha)\,\overline X_n+\alpha\,Y$. On note $\bar x$ et $y$ les applications, indépendantes de $\theta$, qui définissent $\overline X_n$ et $Y$ à partir de l'échantillon.

Alors $\psi(\alpha)$ est définie par l'application $(1-\alpha)\,\bar x+\alpha\,y$, qui ne dépend pas de $\theta$.

*Condition $(R_1)$.* Par linéarité, $\mathbb E(\psi(\alpha))=(1-\alpha)\,\theta+\alpha\,\theta=\theta$.

*Condition $(R_2)$.* Les variables $\overline X_n$ et $Y$ admettent un moment d'ordre $2$. Leur combinaison linéaire $\psi(\alpha)$ aussi, donc $\mathbb V(\psi(\alpha))$ existe.

*Condition $(R_3)$.* Les séries de termes généraux $\bar x\times\partial_1(F)$ et $y\times\partial_1(F)$ sont absolument convergentes, de somme $\varphi'(\theta)=1$.

Leur combinaison linéaire est encore absolument convergente. En effet, si les termes des deux séries sont majorés en valeur absolue par $\prod_i a_{i,k_i}$ et $\prod_i b_{i,k_i}$, ceux de la combinaison le sont par $\prod_i c\,(a_{i,k_i}+b_{i,k_i})$, où $c=\max(1,|1-\alpha|,|\alpha|)$.

Par linéarité de la somme, la série associée à $(1-\alpha)\,\bar x+\alpha\,y$ a pour somme $(1-\alpha)+\alpha=1$, c'est-à-dire $\varphi'(\theta)$.

**Donc $\psi(\alpha)$ est un estimateur régulier de $\theta$ pour tout réel $\alpha$.**

**14.b)** On pose $D=Y-\overline X_n$, de sorte que $\psi(\alpha)=\overline X_n+\alpha D$. D'après 14.a) et 13.b), $\mathbb V(\psi(\alpha))\ge\frac\theta n=\mathbb V(\overline X_n)$ pour tout réel $\alpha$. Or

$$
\mathbb V(\psi(\alpha))=\mathbb V(\overline X_n)+2\alpha\operatorname{Cov}(\overline X_n,D)+\alpha^2\,\mathbb V(D).
$$

Donc, pour tout réel $\alpha$,

$$
2\alpha\operatorname{Cov}(\overline X_n,D)+\alpha^2\,\mathbb V(D)\ge0.
$$

Pour $\alpha>0$, on divise par $\alpha$ puis on fait tendre ce réel vers zéro : $\operatorname{Cov}(\overline X_n,D)\ge0$. Pour $\alpha<0$, la division change le sens de l'inégalité et l'on obtient $\operatorname{Cov}(\overline X_n,D)\le0$.

Ainsi $\operatorname{Cov}(\overline X_n,Y-\overline X_n)=0$, c'est-à-dire $\operatorname{Cov}(\overline X_n,Y)=\mathbb V(\overline X_n)$ :

$$
\boxed{\operatorname{Cov}(\overline X_n,Y)=\frac\theta n}.
$$

**14.c)** D'après 14.b), $\operatorname{Cov}(\overline X_n,Y)=\mathbb V(\overline X_n)$. Donc

$$
\begin{aligned}
\mathbb V(Y-\overline X_n)&=\mathbb V(Y)-2\operatorname{Cov}(\overline X_n,Y)+\mathbb V(\overline X_n)\\
&=\mathbb V(Y)-\mathbb V(\overline X_n).
\end{aligned}
$$

$$
\boxed{\mathbb V(Y-\overline X_n)=\mathbb V(Y)-\mathbb V(\overline X_n)}.
$$

D'après 13.b), la variance d'un estimateur régulier de $\theta$ est au moins $\theta/n$, et $\overline X_n$ atteint cette valeur : $\overline X_n$ est efficace et la variance minimale vaut $\theta/n$.

Soit $Y$ un estimateur efficace de $\theta$. Alors $\mathbb V(Y)=\frac\theta n=\mathbb V(\overline X_n)$, donc $\mathbb V(Y-\overline X_n)=0$. Une variable de variance nulle est presque sûrement égale à son espérance, qui vaut ici $\theta-\theta=0$. Donc

$$
\boxed{\mathbb P(Y=\overline X_n)=1}.
$$

**Tout estimateur efficace de $\theta$ est presque sûrement égal à $\overline X_n$ : l'estimateur efficace est presque sûrement unique.**

> [!METHODE]
> C'est un argument de perturbation. Quand une quantité est minimale en un point, on s'en écarte dans une direction, ici $\alpha\mapsto\psi(\alpha)$, et on écrit que le terme du premier ordre s'annule. On obtient une covariance nulle.

> [!PIEGE]
> L'unicité n'est que presque sûre : on démontre $\mathbb P(Y=\overline X_n)=1$, et non l'égalité des deux variables en tout point de $\Omega$.

### Q15

> [!INDICATION]
> Pour 15.a), développer le carré et utiliser $\sum_i X_i=n\,\overline X_n$.

> [!INDICATION]
> Pour 15.b), obtenir $\mathbb E(\overline X_n^{\,2})$ à partir de la variance de $\overline X_n$. Pour 15.c), majorer $W_n^2$ par une variable qui admet une espérance.

> [!INDICATION]
> Pour 15.d), appliquer la loi faible des grands nombres aux $X_i$, puis aux $X_i^2$. Pour le résultat suggéré, découper $a_n(Y_n-Z_n)-a(y-z)$ en trois termes.

#### Solution

**15.a)** Comme $\sum_{i=1}^nX_i=n\,\overline X_n$,

$$
\begin{aligned}
\sum_{i=1}^{n}(X_i-\overline X_n)^2&=\sum_{i=1}^{n}X_i^2-2\,\overline X_n\sum_{i=1}^{n}X_i+n\,\overline X_n^{\,2}\\
&=\sum_{i=1}^{n}X_i^2-n\,\overline X_n^{\,2}.
\end{aligned}
$$

Donc

$$
\boxed{W_n=\frac1{n-1}\left(\sum_{i=1}^{n}X_i^2-n\,\overline X_n^{\,2}\right)}.
$$

**15.b)** La variable $W_n$ est une fonction de l'échantillon qui ne dépend pas de $\theta$. D'après 5.a), $\mathbb E(X_i^2)=\theta+\theta^2$. De plus $\mathbb E(\overline X_n^{\,2})=\mathbb V(\overline X_n)+\mathbb E(\overline X_n)^2=\frac\theta n+\theta^2$. Par linéarité et 15.a),

$$
\begin{aligned}
\mathbb E(W_n)&=\frac1{n-1}\left(n\,(\theta+\theta^2)-n\Big(\frac\theta n+\theta^2\Big)\right)\\
&=\frac{(n-1)\,\theta}{n-1}\\
&=\theta.
\end{aligned}
$$

**$W_n$ est un estimateur sans biais de $\theta$.**

**15.c)** D'après 15.a), $0\le W_n\le\frac1{n-1}\sum_{i=1}^nX_i^2$. Or $(a_1+\dots+a_n)^2\le n\,(a_1^2+\dots+a_n^2)$ pour tous réels $a_1,\dots,a_n$ (inégalité de Cauchy-Schwarz dans $\mathbb R^n$). Donc

$$
W_n^2\le\frac n{(n-1)^2}\sum_{i=1}^{n}X_i^4.
$$

Le majorant admet une espérance, car $X$ admet un moment d'ordre $4$ d'après 5.c). Comme $W_n^2$ est positive, elle admet une espérance par domination : **$W_n$ admet un moment d'ordre 2, donc une variance**.

**15.d)** *Résultat préliminaire.* Soit $\varepsilon>0$. La suite $(a_n)$ converge, donc elle est bornée : il existe $A>0$ tel que $|a_n|\le A$ pour tout $n$. On écrit

$$
a_n(Y_n-Z_n)-a(y-z)=a_n(Y_n-y)-a_n(Z_n-z)+(a_n-a)(y-z).
$$

Le dernier terme tend vers $0$ : il existe un rang $n_0$ à partir duquel $|(a_n-a)(y-z)|\le\frac\varepsilon3$.

Soit $n\ge n_0$. Si $|Y_n-y|<\frac\varepsilon{3A}$ et $|Z_n-z|<\frac\varepsilon{3A}$, alors $|a_n(Y_n-Z_n)-a(y-z)|<\varepsilon$. Par contraposée, puis en majorant la probabilité d'une réunion par la somme des probabilités,

$$
\begin{aligned}
\mathbb P\big(|a_n(Y_n-Z_n)-a(y-z)|\ge\varepsilon\big)\le{}&\mathbb P\Big(|Y_n-y|\ge\frac\varepsilon{3A}\Big)\\
&+\mathbb P\Big(|Z_n-z|\ge\frac\varepsilon{3A}\Big).
\end{aligned}
$$

Les deux probabilités de droite tendent vers $0$ par hypothèse. Donc $(a_n(Y_n-Z_n))$ converge en probabilité vers $a(y-z)$.

*Suite $(\overline X_n)$.* Les $X_i$ sont indépendantes, de même loi, d'espérance $\theta$, et admettent une variance. D'après la loi faible des grands nombres, la moyenne empirique converge en probabilité vers $\theta$.

**$(\overline X_n)_{n\ge1}$ est une suite convergente d'estimateurs de $\theta$.**

*Suite $(W_n)$.* D'après 15.a),

$$
W_n=\frac n{n-1}\left(\frac1n\sum_{i=1}^{n}X_i^2-\overline X_n^{\,2}\right).
$$

On applique le résultat préliminaire avec les trois suites suivantes.

- $a_n=\frac n{n-1}$, qui tend vers $1$.
- $Y_n=\frac1n\sum_{i=1}^nX_i^2$. Les $X_i^2$ sont indépendantes, de même loi, d'espérance $\theta+\theta^2$, et admettent une variance car $X$ a un moment d'ordre quatre. Par la loi faible des grands nombres, $(Y_n)$ converge en probabilité vers cette espérance.
- $Z_n=\overline X_n^{\,2}$. La fonction carré est continue sur $\mathbb R$ et $(\overline X_n)$ converge en probabilité vers $\theta$, donc $(Z_n)$ converge en probabilité vers $\theta^2$.

Par conséquent, $(W_n)$ converge en probabilité vers $1\times(\theta+\theta^2-\theta^2)=\theta$.

**$(W_n)_{n\ge2}$ est une suite convergente d'estimateurs de $\theta$.**

> [!PIEGE]
> La loi faible des grands nombres appliquée aux $X_i^2$ demande que ces variables aient une variance, donc que $X$ ait un moment d'ordre quatre. C'est le rôle de la question 5.c).

### Q16

> [!INDICATION]
> Calculer l'espérance et la variance de $\overline X_n$ : quel histogramme est le plus concentré ?

> [!INDICATION]
> Chercher une relation simple entre $W_n'$ et $W_n$.

#### Solution

Les trois histogrammes sont centrés près de $3$ : la simulation semble faite avec $\theta=3$, valeur que l'énoncé ne précise pas.

*Figure G.* L'estimateur $\overline X_n$ est sans biais, de variance $\theta/n$. Avec $\theta=3$ et $n=50$, son écart-type vaut $\sqrt{0{,}06}\approx0{,}24$.

Presque toutes ses réalisations sont donc comprises entre $2{,}3$ et $3{,}7$ : c'est l'histogramme le plus resserré. **La figure G correspond à $\overline X_n$**, dont la variance est la plus petite possible pour un estimateur régulier (13.b).

*Figures E et F.* Comme $W_n'=\frac{n-1}n\,W_n=0{,}98\,W_n$, les deux histogrammes restants ont la même forme. Celui de $W_n'$ est légèrement décalé vers la gauche : son espérance vaut $\frac{n-1}n\,\theta<\theta$, alors que $W_n$ est sans biais.

Le sommet de la figure F est à gauche de celui de la figure E. **La figure E correspond à $W_n$ et la figure F à $W_n'$.**

Ces deux estimateurs sont nettement plus dispersés que $\overline X_n$, ce qui illustre l'efficacité de la moyenne empirique.

> [!METHODE]
> Pour associer un histogramme à une variable, on compare d'abord le centre (l'espérance), puis l'étalement (l'écart-type), enfin les détails : décalage dû à un biais, valeurs possibles régulièrement espacées.

## Bilan

**Méthodes à retenir.**

- Des polynômes de degrés échelonnés forment une famille libre. On lit une coordonnée par évaluation en une racine ou par identification des coefficients dominants.
- Pour la loi de Poisson, on calcule les moments factoriels $\mathbb E(X^{\underline r})=\theta^r$, puis on revient aux moments ordinaires par les $\sigma(r,k)$.
- La dérivée du logarithme de la loi de l'échantillon donne une variable centrée $Z_\theta$. L'inégalité de Cauchy-Schwarz appliquée à $T$ et $Z_\theta$ minore la variance de $T$.
- Un estimateur sans biais dont la variance tend vers $0$ donne une suite convergente, par l'inégalité de Bienaymé-Tchebychev.
- L'unicité de l'estimateur efficace vient d'un argument de perturbation, suivi d'une variance nulle.

**Prérequis à revoir.** Coordonnées dans une base de polynômes, croissances comparées et séries de Riemann, stabilité de la loi de Poisson, variance et covariance d'une combinaison linéaire, loi faible des grands nombres, définitions du cours d'estimation.

**Résultats du problème.** Pour un estimateur régulier $T$ de $\varphi(\theta)$, construit sur un échantillon de taille $n$,

$$
\mathbb V(T)\ge\frac{\theta\,\big(\varphi'(\theta)\big)^2}n.
$$

Pour $\varphi(\theta)=\theta$, la moyenne empirique $\overline X_n$ atteint cette borne et c'est, presque sûrement, le seul estimateur efficace. La variance empirique $W_n$ est elle aussi sans biais et convergente, mais plus dispersée.

**Questions transposables.** Le schéma des questions 8 à 10 s'applique à d'autres lois usuelles (Bernoulli, géométrique, exponentielle). La lecture d'histogrammes par le centre, l'étalement et le pas des valeurs possibles revient souvent dans les questions de simulation.
