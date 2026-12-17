# Centrale-Supélec PSI — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/47126befede8d94c75edfafef06fdfc0c7deeb5a#diff-92cd37de8d0a3f150b93863b757c54ef65a198149650525ca783a9cd2f9af7e3) |

## Présentation du sujet

« Quelques applications de la formule de Stirling » est un problème de 4 heures, calculatrice autorisée. Les 46 questions relient quatre résultats : la valeur de l’intégrale de Gauss, le développement de Stirling à l’ordre $1/n$, la probabilité de retour à l’origine d’une marche sur $\mathbb Z$ et la loi limite de sa dernière visite à l’origine dans le cas symétrique.

## Partie I — Intégrale de Gauss

### Q1
#### Solution
La fonction $t\mapsto e^{-t^2}$ est continue et positive sur $[0,+\infty[$. Pour $t\ge 1$, elle est majorée par $e^{-t}$, intégrable sur $[1,+\infty[$. **L’intégrale est donc absolument convergente.**

### Q2
#### Solution
Pour tout réel $x$, la fonction
$$t\longmapsto \frac{e^{-(1+t^2)x^2}}{1+t^2}$$
est continue sur $[0,1]$. Son intégrale $f(x)$ existe et ne dépend de $x$ que par $x^2$ : **$f$ est définie sur $\mathbb R$ et paire**. En $0$, on intègre la dérivée de l’arctangente :
$$\boxed{f(0)=\frac{\pi}{4}}$$

### Q3
#### Solution
L’intégrande et sa dérivée partielle en $x$ sont continues sur $\mathbb R\times[0,1]$. Sur $[-M,M]\times[0,1]$, cette dérivée, égale à $-2x e^{-(1+t^2)x^2}$, est majorée en valeur absolue par la constante intégrable $2M$. Par dérivation sous l’intégrale, **$f$ est de classe $C^1$ sur $\mathbb R$** et
$$\boxed{f'(x)=-2x e^{-x^2}\int_0^1 e^{-x^2t^2}\,dt}$$

### Q4
#### Solution
La fonction $t\mapsto e^{-t^2}$ est continue sur $\mathbb R$. Le théorème fondamental de l’analyse assure que son intégrale de $0$ à $x$ définit sur $\mathbb R$ une primitive $g$, **de classe $C^1$**, avec
$$\boxed{g'(x)=e^{-x^2}}$$

### Q5
#### Solution
Pour $x\ne 0$, le changement de variable $u=xt$, avec bornes orientées de $0$ à $x$, donne
$$g(x)=x\int_0^1 e^{-x^2t^2}\,dt.$$
La formule reste vraie en $0$, où ses deux membres sont nuls. Par Q3 et Q4,
$$\boxed{f'(x)=-2g'(x)g(x)\qquad(x\in\mathbb R)}$$

### Q6
#### Solution
La dérivée de $f+g^2$ est nulle sur l’intervalle $\mathbb R$. Cette fonction est constante, de valeur $f(0)+g(0)^2=\pi/4$. Ainsi,
$$\boxed{f(x)=\frac{\pi}{4}-g(x)^2}$$

### Q7
#### Solution
En majorant l’exponentielle de l’intégrande de $f$ par $e^{-x^2}$, on obtient
$$0\le f(x)\le \frac{\pi}{4}e^{-x^2}.$$
Ainsi $f(x)\to 0$ quand $x\to+\infty$. Par Q6, $g(x)^2\to\pi/4$. Comme $g$ est positive ou nulle sur $\mathbb R_+$,
$$\boxed{\lim_{x\to+\infty}g(x)=\frac{\sqrt{\pi}}{2}}$$
Cette limite est par définition l’intégrale impropre :
$$\boxed{\int_0^{+\infty}e^{-t^2}\,dt=\frac{\sqrt{\pi}}{2}}$$

## Partie II — Formule de Stirling

### II.A — L’intégrale $I_n$

### Q8
#### Solution
Pour tout $n\in\mathbb N$, $t\mapsto t^n e^{-t}$ est continue sur $[0,+\infty[$. À l’infini, $t^n e^{-t/2}\to 0$, donc $t^n e^{-t}=O(e^{-t/2})$. Par comparaison, **$I_n$ est finie pour tout $n$**.

### Q9
#### Solution
Une intégration par parties sur $[0,M]$ donne
$$\int_0^M t^{n+1}e^{-t}\,dt=-M^{n+1}e^{-M}+(n+1)\int_0^M t^n e^{-t}\,dt.$$
Le terme de bord tend vers zéro. D’où $\boxed{I_{n+1}=(n+1)I_n}$. Comme $I_0=1$, la récurrence donne
$$\boxed{I_n=n!\qquad(n\in\mathbb N)}$$

### II.B — Formule de Stirling classique

### Q10
#### Solution
Pour $n\ge 1$, posons $t=n+\sqrt n\,y$ dans $I_n$. La borne $0$ devient $-\sqrt n$ et $dt=\sqrt n\,dy$. En extrayant $n^n$ de $t^n$ et $e^{-n}$ de $e^{-t}$, on trouve
$$\boxed{n!=\sqrt n\left(\frac ne\right)^n\int_{-\sqrt n}^{+\infty}\left(1+\frac{y}{\sqrt n}\right)^n e^{-y\sqrt n}\,dy}$$

### Q11
#### Solution
Fixons $y\in\mathbb R$. Pour $n$ assez grand, $y>-\sqrt n$. Le développement de $\ln(1+h)$ à l’ordre deux donne alors
$$\ln f_n(y)=n\left(\ln\left(1+\frac y{\sqrt n}\right)-\frac y{\sqrt n}\right)=-\frac{y^2}{2}+o(1).$$
En $y=0$, on a directement $f_n(0)=1$. Par exponentiation, **la convergence est simple sur $\mathbb R$** et
$$\boxed{\lim_{n\to\infty}f_n(y)=e^{-y^2/2}}$$

### Q12
#### Solution
Comme $x-\ln(1+x)=x^2/2+o(x^2)$ en $0$, le quotient $q(x)$ tend vers $1/2$. Il est continu ailleurs sur $]-1,+\infty[$. Le prolongement continu est donné par
$$\boxed{q(0)=\frac12}$$

### Q13
#### Solution
Pour $x>-1$ non nul, on intègre la dérivée de $s-\ln(1+s)$, puis on pose $s=ux$ :
$$\begin{aligned}
x-\ln(1+x)&=\int_0^x\frac{s}{1+s}\,ds\\
&=x^2\int_0^1\frac{u}{1+ux}\,du.
\end{aligned}$$
En divisant par $x^2$, puis en vérifiant en $0$ à l’aide de Q12, on obtient
$$\boxed{q(x)=\int_0^1\frac{u}{1+ux}\,du\qquad(x>-1)}$$

### Q14
#### Solution
Pour $0<u\le 1$, le dénominateur $1+ux$ est positif et strictement croissant en $x>-1$. Par intégration, **$q$ est décroissante**. Pour $y>-\sqrt n$,
$$f_n(y)=\exp\left(-y^2q\left(\frac y{\sqrt n}\right)\right).$$
Si $y\ge 0$, on a $y/\sqrt n\le y$, donc $q(y/\sqrt n)\ge q(y)$. Il vient
$$\boxed{f_n(y)\le (1+y)e^{-y}\qquad(y\ge 0)}$$
car $-y^2q(y)=\ln(1+y)-y$, y compris en $0$. Si $-\sqrt n<y<0$, on a $q(y/\sqrt n)\ge q(0)=1/2$. Enfin $f_n(y)=0$ pour $y\le-\sqrt n$, y compris à la borne puisque $n\ge 1$. Ainsi
$$\boxed{f_n(y)\le e^{-y^2/2}\qquad(y<0)}$$

### Q15
#### Solution
Les fonctions $f_n$ sont continues et positives ou nulles. Leurs deux majorants de Q14 définissent une fonction intégrable sur $\mathbb R$ : gaussienne à gauche, produit d’un polynôme par $e^{-y}$ à droite. Par Q11 et le théorème de convergence dominée,
$$\lim_{n\to\infty}\int_{\mathbb R}f_n(y)\,dy=\int_{\mathbb R}e^{-y^2/2}\,dy.$$
Par parité et substitution $y=\sqrt 2\,t$, la dernière intégrale vaut $\sqrt{2\pi}$ d’après Q7. La formule de Q10 donne donc
$$\boxed{n!\underset{n\to\infty}{\sim}\sqrt{2\pi n}\left(\frac ne\right)^n}$$

### II.C — Raffinement de la formule

### Q16
#### Solution
On a $v_n=(n+1/2)\ln n-n-\ln(n!)$. En utilisant $(n+1)!=(n+1)n!$, on en déduit
$$w_n=\left(n+\frac12\right)\ln\left(1+\frac1n\right)-1.$$
Dans cette expression, on remplace le logarithme par $1/n-1/(2n^2)+1/(3n^3)+O(n^{-4})$. Les termes constants et d’ordre $1/n$ s’annulent :
$$\boxed{w_n=\frac{1}{12n^2}+O(n^{-3})}$$
La série $\sum w_n$ **converge absolument**, par comparaison à $\sum 1/n^2$.

### II.C.1 — Équivalence des restes de séries positives

### Q17
#### Solution
La relation $a_n\sim b_n$ signifie que $a_n/b_n\to 1$. Pour tout $\varepsilon>0$, ce rapport est donc entre $1-\varepsilon$ et $1+\varepsilon$ à partir d’un rang $n_0\ge 1$. En multipliant par $b_n>0$,
$$\boxed{(1-\varepsilon)b_n\le a_n\le (1+\varepsilon)b_n\qquad(n\ge n_0)}$$

### Q18
#### Solution
Avec $\varepsilon=1$, Q17 donne $0\le a_n\le 2b_n$ à partir d’un certain rang. Ainsi **$\sum a_n$ converge**. Pour tout $\varepsilon>0$ et $n\ge n_0(\varepsilon)$, on peut maintenant sommer l’encadrement de Q17 de $n$ à l’infini :
$$1-\varepsilon\le\frac{\sum_{k=n}^{+\infty}a_k}{\sum_{k=n}^{+\infty}b_k}\le 1+\varepsilon.$$
Le dénominateur est strictement positif, et $\varepsilon$ est arbitraire. Ainsi
$$\boxed{\sum_{k=n}^{+\infty}a_k\sim\sum_{k=n}^{+\infty}b_k}$$

### II.C.2 — Le reste $R_n$

### Q19
#### Solution
Sur $[n,n+1]$, $t\mapsto 1/t^2$ est décroissante. En intégrant ses bornes sur cet intervalle de longueur $1$, on trouve
$$\boxed{\frac{1}{(n+1)^2}\le\int_n^{n+1}\frac{dt}{t^2}\le\frac{1}{n^2}}$$

### Q20
#### Solution
Par sommation de Q19 sur les intervalles successifs à partir de $n$, on obtient $R_{n+1}\le 1/n\le R_n$, car $\int_n^{+\infty}dt/t^2=1/n$. Comme $R_n=1/n^2+R_{n+1}$, on en tire
$$\frac1n\le R_n\le\frac1n+\frac1{n^2}.$$
Ainsi $\boxed{R_n\sim 1/n}$.

### II.C.3 — Terme correctif de Stirling

### Q21
#### Solution
D’après Q16, $w_k\sim 1/(12k^2)$ ; en particulier $w_k$ est positif à partir d’un certain rang. Q18 s’applique sur cette queue de série. Par Q20,
$$\boxed{\sum_{k=n}^{+\infty}w_k\sim\frac{1}{12n}}$$

### Q22
#### Solution
Q15 donne $u_n\to 1/\sqrt{2\pi}$. Notons $v_\infty=-\tfrac12\ln(2\pi)$ la limite de $v_n$. Par télescopage, puis Q21,
$$v_\infty-v_n=\sum_{k=n}^{+\infty}w_k=\frac1{12n}+o(1/n).$$
Posons $D_n=n!/\bigl(\sqrt{2\pi n}(n/e)^n\bigr)$. On a $D_n=\exp(v_\infty-v_n)$, donc $D_n=1+1/(12n)+o(1/n)$. La suite $q_n=n(D_n-1)-1/12$ tend ainsi vers zéro et vérifie exactement
$$\boxed{n!=\sqrt{2\pi n}\left(\frac ne\right)^n\left(1+\frac{1}{12n}+\frac{q_n}{n}\right)\qquad(n\ge 1)}$$

## Partie III — Étude de deux séries entières et application à une marche aléatoire

### III.A — Loi des pas et série des retours

### Q23
#### Solution
$Y_i=(X_i+1)/2$ vaut $1$ avec probabilité $p$, et $0$ avec probabilité $q=1-p$ : **$Y_1$ suit la loi de Bernoulli de paramètre $p$**. Par indépendance, $H_n=\sum_{i=1}^nY_i$ suit la loi binomiale $\mathcal B(n,p)$. Comme $S_n=2H_n-n$, on obtient
$$\boxed{\mathbb E(S_n)=n(p-q)}$$
$$\boxed{\operatorname{Var}(S_n)=4npq}$$

### Q24
#### Solution
On fixe au préalable la variable `p` du module au paramètre de la pièce. La fonction `retours(n)` simule alors les $n$ pas.

```python
import random

def retours(n):
    position = 0
    nombre = 0
    for _ in range(0, n):
        if random.random() < p:
            position = position + 1
        else:
            position = position - 1
        if position == 0:
            nombre = nombre + 1
    return nombre
```

Le test est effectué **après** le déplacement : la position initiale n’est pas comptée.

### Q25
#### Solution
$S_{2n}=0$ si et seulement si $H_{2n}=n$. La loi $\mathcal B(2n,p)$ donne
$$\boxed{a_n=\binom{2n}{n}p^n q^n}$$
La formule donne aussi $a_0=1$.

### Q26
#### Solution
Le quotient $a_{n+1}/a_n$ vaut $pq(2n+2)(2n+1)/(n+1)^2$ et tend vers $4pq$. Pour $x\ne 0$, le quotient des termes successifs non nuls de la série en $x^{2n}$ tend donc vers $4pqx^2$. Par le critère de d’Alembert pour les séries numériques, la série converge absolument si $4pqx^2<1$ et diverge si $4pqx^2>1$. Elle converge aussi en $x=0$. Son rayon vaut donc
$$\boxed{R=\frac{1}{2\sqrt{pq}}}$$

### Q27
#### Solution
On a $4pq=1-(p-q)^2$. Si $p\ne 1/2$, alors $R>1$ et la série converge en $1$. Si $p=1/2$, la formule de Stirling classique, appliquée à $(2n)!/(n!)^2$, donne $a_n\sim 1/\sqrt{\pi n}$ : la série diverge. Ainsi **$A(1)$ est définie exactement pour $p\in ]0,1[\setminus\{1/2\}$**.

### Q28
#### Solution
Pour $|z|<1$, le développement binomial s’écrit
$$(1-z)^{-1/2}=\sum_{n=0}^{+\infty}\binom{2n}{n}\frac{z^n}{4^n}.$$
En prenant $z=4pqx^2$,
$$\boxed{A(x)=\frac{1}{\sqrt{1-4pqx^2}}\qquad(|x|<R)}$$
Aux bornes $\pm R$, le terme de la série vaut $\binom{2n}{n}4^{-n}\sim 1/\sqrt{\pi n}$. L’intervalle ouvert est donc le domaine réel exact de convergence.

### III.B — Série du premier retour

### Q29
#### Solution
Notons $F_k$ l’événement « premier retour à l’instant $2k$ », pour $k\ge 1$. Sur $F_k$, revenir en $0$ à l’instant $2n$ équivaut à ce que la somme des pas de $2k+1$ à $2n$ soit nulle. Cette somme est indépendante de $F_k$ et a la loi de $S_{2(n-k)}$ ; pour $k=n$ elle est nulle. Partitionnant $\{S_{2n}=0\}$ selon $F_1,\ldots,F_n$ et tenant compte de $b_0=0$, on obtient
$$\boxed{a_n=\sum_{k=0}^n b_k a_{n-k}\qquad(n\ge 1)}$$

### Q30
#### Solution
On a $0\le b_n\le a_n$. Pour $|x|<R$, les deux séries convergent absolument et leur produit de Cauchy est licite. Son coefficient d’indice $2n$ vaut $a_n$ pour $n\ge 1$ par Q29, mais son terme constant est nul. Comme $a_0=1$,
$$\boxed{A(x)B(x)=A(x)-1\qquad(|x|<R)}$$
La relation entre les sommes n’a pas de sens pour $|x|\ge R$, où $A$ n’est pas définie.

### Q31
#### Solution
Sur $]-R,R[$, $A$ est strictement positive. En divisant la relation de Q30 par $A$, puis en utilisant Q28, on trouve $B(x)=1-\sqrt{1-4pqx^2}$.

La formule s’étend aux bornes. Pour $0\le r<R$, toute somme partielle de $B(r)$ est majorée par $1$. En faisant tendre $r$ vers $R$ à somme partielle fixée, on obtient la même borne en $R$. Ainsi $\sum b_nR^{2n}$ converge, d’où la convergence normale de $B$ sur $[-R,R]$. Par continuité,
$$\boxed{B(x)=1-\sqrt{1-4pqx^2}\qquad(-R\le x\le R)}$$

### Q32
#### Solution
Le radicand en $x=1$ est $(p-q)^2\ge 0$ : **l’expression est définie pour tout $p\in ]0,1[$**.

Le rayon de la série de $B$ vaut au moins $R$ par Q30. Il vaut exactement $R$, car un rayon plus grand rendrait $B$ dérivable en $R$. Or, d’après Q31, pour $0<r<R$,
$$\frac{B(R)-B(r)}{R-r}=\frac{\sqrt{R+r}}{R\sqrt{R-r}},$$
ce qui tend vers $+\infty$ quand $r$ tend vers $R$ par valeurs inférieures.

Si $p\ne q$, la série converge en $1$ car $R>1$. Si $p=q$, on a $R=1$ et Q31 a établi la convergence au bord. On peut aussi établir la convergence en $1$ pour tout $p$ directement par disjonction des événements de premier retour $F_n$, qui donne $\sum_{n\ge 1} b_n\le 1$. Dans les deux cas, Q31 donne
$$\boxed{B(1)=1-|p-q|}$$

### III.C — Probabilité de ne jamais revenir

### Q33
#### Solution
L’événement « revenir au moins une fois » est la réunion disjointe des $F_n$ pour $n\ge 1$, car les retours ne peuvent avoir lieu qu’aux instants pairs. Sa probabilité est $B(1)$. Par complémentation,
$$\boxed{\mathbb P(\text{ne jamais revenir en }0)=|p-q|}$$

## Partie IV — Loi de l’arcsinus

On suppose désormais $p=q=1/2$.

### IV.A.1 — Dénombrement des chemins

### Q34
#### Solution
Si $a$ pas sur $n$ sont montants, le déplacement est $2a-n$. Il faut donc $a=(n+x)/2$, entier entre $0$ et $n$. Cela équivaut à $|x|\le n$ et $n-x$ pair. On choisit alors les $a$ instants de montée :
$$N_{n,x}=
\begin{cases}
\displaystyle\binom{n}{(n+x)/2},& |x|\le n\ \text{et }n-x\text{ pair},\\
0,&\text{sinon}.
\end{cases}$$
Pour une longueur nulle, on convient que $N_{0,0}=1$ et que $N_{0,x}=0$ si $x\ne 0$.

### Q35
#### Solution
Les chemins de longueur $n$ ont chacun probabilité $2^{-n}$ et sont incompatibles deux à deux. Ainsi
$$\boxed{\mathbb P(S_n=x)=2^{-n}N_{n,x}}$$
C’est $2^{-n}\binom{n}{(n+x)/2}$ sous les deux conditions de Q34, et zéro sinon.

### Q36
#### Solution
Le nombre $H_n$ de pas montants suit $\mathcal B(n,1/2)$. Comme $S_n=2H_n-n$, on a
$$\mathbb P(S_n=x)=\mathbb P\left(H_n=\frac{n+x}{2}\right).$$
On retrouve **$2^{-n}\binom{n}{(n+x)/2}$ si $(n+x)/2$ est un entier de $[0,n]$, et $0$ sinon**.

### IV.A.2 — Principe de réflexion

### Q37
#### Solution
Sur un chemin issu de $(0,x)$ qui atteint l’axe puis termine en $(n,y)$, changeons le signe des ordonnées jusqu’au premier passage en $0$ inclus. Les pas restent de hauteur $\pm 1$ et le raccord s’effectue en $0$. On obtient un chemin de $(0,-x)$ à $(n,y)$.

Réciproquement, puisque $-x<0<y$, tout chemin entre ces deux derniers points passe par $0$. La même réflexion jusqu’à son premier zéro restitue le chemin initial. **Cette bijection établit l’égalité des deux nombres de chemins.**

### IV.A.3 — Chemins restant d’un même côté de l’axe

### Q38
#### Solution
Pour $n=1$, le chemin vide de $(1,1)$ est le seul possible si $x=1$. Il évite l’axe. Comme $x\ge 1$, la différence $N_{0,x-1}-N_{0,x+1}$ vaut bien $1$ si $x=1$ et $0$ sinon.

Pour $n\ge 2$, par translation, le nombre total de chemins de $(1,1)$ à $(n,x)$ vaut $N_{n-1,x-1}$. D’après Q37, ceux qui touchent l’axe sont aussi nombreux que les chemins de $(1,-1)$ à $(n,x)$, soit $N_{n-1,x+1}$. Le nombre demandé est donc
$$\boxed{N_{n-1,x-1}-N_{n-1,x+1}}$$

### Q39
#### Solution
Notons $E_{n,k}$ l’événement où $S_j>0$ pour $1\le j<2n$ et $S_{2n}=2k$, avec $k\ge 1$. Le premier pas est imposé, puis le chemin de $(1,1)$ à $(2n,2k)$ doit éviter l’axe. D’après Q38, il y a $N_{2n-1,2k-1}-N_{2n-1,2k+1}$ possibilités. Chaque chemin complet a probabilité $2^{-2n}$. Par Q35,
$$\boxed{\mathbb P(E_{n,k})=\frac12\bigl(\mathbb P(S_{2n-1}=2k-1)-\mathbb P(S_{2n-1}=2k+1)\bigr)}$$

### Q40
#### Solution
Les $E_{n,k}$ sont disjoints. En sommant sur $k\ge 1$, la différence de Q39 se télescope ; les probabilités sont nulles au-delà du support. Il reste $\tfrac12\mathbb P(S_{2n-1}=1)$. Le dernier pas $X_{2n}$ est indépendant de $S_{2n-1}$, qui dépend seulement des pas précédents. En distinguant les deux valeurs du dernier pas et en utilisant la symétrie,
$$\begin{aligned}
\mathbb P(S_{2n}=0)
&=\tfrac12\mathbb P(S_{2n-1}=1)+\tfrac12\mathbb P(S_{2n-1}=-1)\\
&=\mathbb P(S_{2n-1}=1).
\end{aligned}$$
Ainsi
$$\boxed{\mathbb P\left(\bigcap_{j=1}^{2n}\{S_j>0\}\right)=\tfrac12\mathbb P(S_{2n}=0)}$$
Sans retour en zéro, les ordonnées sont toutes positives ou toutes négatives : un pas unitaire ne peut franchir $0$ sans l’atteindre. Par symétrie ces deux cas ont la même probabilité, d’où
$$\boxed{\mathbb P\left(\bigcap_{j=1}^{2n}\{S_j\ne 0\}\right)=\mathbb P(S_{2n}=0)}$$

### IV.B — Loi de la dernière visite

### Q41
#### Solution
Notons $L_m=\max\{0\le j\le m:S_j=0\}$. **L’horizon des formules de Q41, Q42 et Q46 est $2n$** : la variable y est écrite $T_{2n}$, alors que la définition introductive donne $T_n=L_{2n}$. Nous écrivons $L_{2n}$ pour lever cette incompatibilité.

Avoir $L_{2n}=2k$ équivaut à avoir $S_{2k}=0$ et tous les déplacements $S_{2k+j}-S_{2k}$ non nuls pour $1\le j\le 2n-2k$. Les pas après $2k$ sont indépendants des précédents et ont même loi que des pas issus de l’origine. Pour $0\le k\le n$,
$$\boxed{\mathbb P(L_{2n}=2k)=\mathbb P(S_{2k}=0)\,\mathbb P\left(\bigcap_{j=1}^{2n-2k}\{S_j\ne 0\}\right)}$$
Pour $k=n$, l’intersection vide est l’événement certain. Avec la définition littérale de $T_{2n}$, il faudrait aller jusqu’à $4n-2k$ dans le second facteur.

### Q42
#### Solution
Par Q40, le second facteur de Q41 vaut $a_{n-k}$, également pour $k=n$ avec $a_0=1$. Le premier vaut $a_k$. Comme $a_j=4^{-j}\binom{2j}{j}$,
$$\boxed{\mathbb P(L_{2n}=2k)=\frac{1}{4^n}\binom{2k}{k}\binom{2n-2k}{n-k}\qquad(0\le k\le n)}$$
Pour le $T_{2n}=L_{4n}$ de la définition littérale, on remplace $n$ par $2n$ dans cette loi.

### IV.C — Passage à la loi limite

### Q43
#### Solution
Posons $\ell_n=\lfloor n\alpha\rfloor$, $h_n=\lfloor n\beta\rfloor$ et $K_n=\{k\in\mathbb Z:\ell_n<k\le h_n\}$. La fonction $f$ prolongée par des constantes est continue sur $[0,1]$. Sa somme de Riemann aux extrémités droites se décompose en
$$\frac1n\sum_{k=1}^nf(k/n)=\frac{\ell_n}{n}f(\alpha)+\sum_{k\in K_n}\frac1{\sqrt{k(n-k)}}+\frac{n-h_n}{n}f(\beta).$$
Le membre de gauche tend vers $\int_0^1 f(t)\,dt$. Les termes extrêmes tendent vers les intégrales de $f$ sur $[0,\alpha]$ et $[\beta,1]$. Par différence,
$$\boxed{\lim_{n\to\infty}\sum_{k\in K_n}\frac1{\sqrt{k(n-k)}}=\int_\alpha^\beta\frac{dt}{\sqrt{t(1-t)}}}$$

### Q44
#### Solution
Appliquons Q22 au numérateur et au dénominateur de $\binom{2n}{n}$. Après simplification des facteurs principaux,
$$\begin{aligned}
\frac{\sqrt{\pi n}}{4^n}\binom{2n}{n}
&=\frac{1+1/(24n)+o(1/n)}{\bigl(1+1/(12n)+o(1/n)\bigr)^2}\\
&=1+\frac{1}{24n}-\frac{1}{6n}+o(1/n)\\
&=1-\frac{1}{8n}+o(1/n).
\end{aligned}$$
Pour $n\ge 1$, posons $\varepsilon_n=8n\bigl(1-4^{-n}\sqrt{\pi n}\binom{2n}{n}\bigr)$. Alors $\varepsilon_n\to 1$ et
$$\boxed{\binom{2n}{n}=\frac{4^n}{\sqrt{\pi n}}\left(1-\frac{\varepsilon_n}{8n}\right)\qquad(n\ge 1)}$$
On peut fixer $\varepsilon_0$ arbitrairement.

### Q45
#### Solution
Notons $d_m=1-\varepsilon_m/(8m)$ pour $m\ge 1$. La suite $(\varepsilon_m)$ est bornée. Pour $k\in K_n$, on a $k\ge n\alpha$ et $n-k\ge n(1-\beta)$ ; ainsi $d_kd_{n-k}=1+O(1/n)$ **uniformément** en $k$. Par Q44,
$$\frac1{4^n}\binom{2k}{k}\binom{2n-2k}{n-k}=\frac{d_kd_{n-k}}{\pi\sqrt{k(n-k)}}.$$
Or $\sqrt{k(n-k)}\ge n\sqrt{\alpha(1-\beta)}$. Chaque différence entre les termes comparés est donc $O(n^{-2})$ uniformément. Il y en a au plus $n$, d’où
$$\boxed{\lim_{n\to\infty}\left(\sum_{k\in K_n}\frac{\binom{2k}{k}\binom{2n-2k}{n-k}}{4^n}-\frac1\pi\sum_{k\in K_n}\frac1{\sqrt{k(n-k)}}\right)=0}$$

### Q46
#### Solution
Par Q42, la première somme de Q45 est $\mathbb P\bigl(L_{2n}/(2n)\in ]\alpha,\beta]\bigr)$. Passer à $[\alpha,\beta]$ ajoute au plus la masse de $k=n\alpha$ si c’est un entier. Cette masse est $O(1/n)$ par Q44, car $k$ et $n-k$ sont alors proportionnels à $n$.

Par Q43 et Q45, la limite est donc l’intégrale de $1/(\pi\sqrt{t(1-t)})$ sur $[\alpha,\beta]$. Le changement $t=\sin^2\theta$, pour $0<\theta<\pi/2$, donne
$$\boxed{\lim_{n\to\infty}\mathbb P\left(\frac{L_{2n}}{2n}\in[\alpha,\beta]\right)=\frac2\pi\left(\arcsin\sqrt\beta-\arcsin\sqrt\alpha\right)}$$
C’est la formule demandée pour la dernière visite au cours des $2n$ pas. Si l’on conserve littéralement $T_{2n}=L_{4n}$, alors $T_{2n}/(2n)=2L_{4n}/(4n)$ : la limite s’obtient en remplaçant $\alpha,\beta$ par $\alpha/2,\beta/2$ dans le membre de droite.

## Bilan

L’intégrale de Gauss fixe la constante $\sqrt{2\pi}$ de Stirling ; le reste d’une série télescopique donne le facteur correctif $1+1/(12n)+o(1/n)$. Pour la marche, la décomposition au **premier retour** donne la probabilité $|p-q|$ de ne jamais revenir. Dans le cas symétrique, la décomposition à la **dernière visite** donne le produit $a_k a_{n-k}$, dont la limite après sommation est la loi de densité $t\mapsto 1/(\pi\sqrt{t(1-t)})$ sur $]0,1[$.
