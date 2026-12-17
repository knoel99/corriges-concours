# HEC Générale, économique et technologique — Mathématiques II 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème compare deux méthodes de localisation d’un zéro : dans la première, on fixe la largeur à atteindre et on compte les évaluations ; dans la seconde, on fixe le nombre d’évaluations et on mesure la largeur obtenue. Les parties I et II préparent la première comparaison. Le dernier feuillet reprend la partie III avec une précision exprimée à l’aide d’un entier $m$ ; il est traité après la partie IV.

Par continuité et stricte croissance de $\varphi$, les inégalités $\varphi(a)<0<\varphi(b)$ assurent l’existence et l’unicité de $w\in]a,b[$ tel que $\varphi(w)=0$. Pour tout $x\in[a,b]$, le test $\varphi(x)\ge 0$ équivaut à $w\le x$. On note $L_0=b-a$.

## Partie I — Étude d’une fonction

### Q1
#### Solution

**I.1.a.** Sur $]0,1[\cup]1,+\infty[$, la fonction
$$f(x)=\frac{(x+2)(x-1)}{x\ln x}$$
est continue comme quotient de fonctions continues à dénominateur non nul. En $1$, on a $\ln x\sim x-1$ et $(x+2)/x\to 3$. La limite de $f$ vaut donc $3=f(1)$. **La fonction est continue sur $]0,+\infty[$.**

### Q2
#### Solution

**I.1.b.** Lorsque $x\to 0^+$, le numérateur tend vers $-2$ et $x\ln x$ tend vers $0$ par valeurs négatives. Ainsi,
$$\boxed{\lim_{x\to 0^+}f(x)=+\infty}$$

### Q3
#### Solution

**I.1.c.** À l’infini, $(x+2)(x-1)\sim x^2$, donc $f(x)\sim x/\ln x$. Par croissance comparée,
$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q4
#### Solution

**I.2.** Posons $x=1+s$. Le développement du logarithme donne
$$(1+s)\ln(1+s)=s+\tfrac12s^2+o(s^2).$$
Pour $s\ne 0$, en simplifiant par $s$, il vient
$$f(1+s)=\frac{3+s}{1+s/2+o(s)}=3-\tfrac12s+o(s).$$
Ainsi $f$ est dérivable en $1$ et $\boxed{f'(1)=-1/2}$.

### Q5
#### Solution

**I.3.a.** Pour $x\ne 1$, on dérive $f(x)=(x+1-2/x)/\ln x$. Il vient
$$f'(x)=\frac{(x^2+2)\ln x-(x^2+x-2)}{x^2(\ln x)^2}.$$
En posant
$$g(x)=\ln x-\frac{x^2+x-2}{x^2+2},$$
on obtient $f'(x)=(x^2+2)g(x)/(x^2(\ln x)^2)$. **Pour $x\ne1$, $f'(x)$ a le signe de $g(x)$.**

### Q6
#### Solution

**I.3.b.** La dérivée de la fraction retranchée à $\ln x$ est $(-x^2+8x+2)/(x^2+2)^2$. Par réduction au même dénominateur,
$$g'(x)=\frac{x^4+x^3-4x^2-2x+4}{x(x^2+2)^2}.$$
Le dénominateur est strictement positif sur $]0,+\infty[$. **Le signe de $g'(x)$ est celui de $h(x)=x^4+x^3-4x^2-2x+4$.**

### Q7
#### Solution

**I.3.c.** Le polynôme $h$ est divisible par $(x-1)(x+2)=x^2+x-2$. Le quotient est $x^2-2$, d’où
$$\boxed{h(x)=(x-1)(x+2)(x-\sqrt{2})(x+\sqrt{2})}$$

### Q8
#### Solution

**I.4.a.** Sur $]0,+\infty[$, le signe de $h$ est celui de $(x-1)(x-\sqrt{2})$. La fraction intervenant dans $g$ tend vers $-1$ en $0^+$ et vers $1$ en $+\infty$. On obtient le tableau suivant :

| $x$ | $0^+$ | | $1$ | | $\sqrt{2}$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $g(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\searrow$ | $\frac12\ln 2-\frac{\sqrt{2}}4$ | $\nearrow$ | $+\infty$ |

### Q9
#### Solution

**I.4.b.** Le maximum local $g(1)$ est nul ; par stricte décroissance de $1$ à $\sqrt{2}$, on a $g(\sqrt{2})<0$. Sur $]\sqrt{2},+\infty[$, $g$ est continue, strictement croissante et tend vers $+\infty$. Elle y a donc un unique zéro $t$, et le tableau exclut tout zéro autre que $1$ et $t$.

Or $g(2)=\ln 2-2/3>0$ : en effet, $D(x)=\ln x-2(x-1)/(x+1)$ vérifie $D(1)=0$ et $D'(x)=(x-1)^2/[x(x+1)^2]>0$ pour $x>1$. Par conséquent,
$$\boxed{\sqrt{2}<t<2}$$

### Q10
#### Solution

**I.5.a.** En dehors de $1$, le signe de $f'$ se lit sur $g$ ; en $1$, on a $f'(1)=-1/2$. De plus, $g(t)=0$ donne $(t^2+2)\ln t=(t+2)(t-1)$, donc $f(t)=t+2/t$.

| $x$ | $0^+$ | | $1$ | | $t$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $-1/2$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $3$ | $\searrow$ | $t+2/t$ | $\nearrow$ | $+\infty$ |

### Q11
#### Solution

**I.5.b.** La droite $x=0$ est asymptote verticale. La courbe descend depuis $+\infty$, passe par $(1,3)$ avec pour tangente $y=3-(x-1)/2$, puis présente une tangente horizontale à son minimum $(t,t+2/t)$. Elle remonte ensuite vers $+\infty$. Comme $f(x)/x\to0$ en $+\infty$, la branche infinie a pour direction l’axe des abscisses.

### Q12
#### Solution

**I.6.** On a $c_p=f(p)$. Comme $2>t$ et que $f$ est strictement croissante sur $[t,+\infty[$, **la suite $(c_p)_{p\ge2}$ est strictement croissante**.

## Partie II — Étude d’une variable aléatoire

### Q13
#### Solution

**II.1.a.** La loi de $Z$ affecte le poids $1/p$ à chaque entier de $1$ à $p-1$, avec un poids supplémentaire de $1/p$ en $p-1$. Ainsi,
$$\mathbb E(Z)=\frac{1}{p}\left(\frac{p(p-1)}{2}+p-1\right).$$
On notera
$$\boxed{\mu_p=\mathbb E(Z)=\frac{(p-1)(p+2)}{2p}}$$

### Q14
#### Solution

**II.1.b.** La somme des carrés des $p-1$ premiers entiers donne
$$\mathbb E(Z^2)=\frac{1}{p}\left(\frac{(p-1)p(2p-1)}6+(p-1)^2\right).$$
En retranchant $\mu_p^2$ et en factorisant, on obtient
$$\boxed{\operatorname{Var}(Z)=\frac{(p-1)(p-2)(p^2+3p-6)}{12p^2}}$$
Pour $p=2$, cette variance est nulle, comme il convient puisque $Z=1$ avec certitude.

### Q15
#### Solution

**II.2.** Si $J$ désigne le numéro de la boîte contenant l’objet, alors $J$ est uniforme sur $\{1,\ldots,p\}$ et $Y=\min(J,p-1)$. En effet, la dernière boîte n’a jamais à être ouverte. Ainsi $\mathbb P(Y=j)=1/p$ pour $1\le j\le p-2$, tandis que $\mathbb P(Y=p-1)=2/p$, les deux derniers numéros donnant le même coût. **$Y$ a la loi de $Z$ et le nombre moyen de boîtes ouvertes vaut $\mu_p$.**

## Partie III — Étude d’un premier type d’algorithme

### Q16
#### Solution

**III.1 — Algorithme $A_p$.** Posons $x_j=u+j(v-u)/p$ pour $0\le j\le p$. Si le premier test positif ou nul est celui de $x_k$, alors $w\le x_k$ et $x_{k-1}\le w$ : pour $k>1$, le test précédent était négatif ; pour $k=1$, on utilise $u\le w$. On retient $[x_{k-1},x_k]$.

Si les $p-1$ tests sont négatifs, alors $x_{p-1}<w\le v$ et l’on retient $[x_{p-1},v]$. Dans les deux cas,
$$\boxed{u\le u'\le w\le v'\le v}$$
$$\boxed{v'-u'=\frac{v-u}{p}}$$
Si $u<w$ à l’entrée, alors $u'<w$ à la sortie.

### Q17
#### Solution

**III.2.a.** Chaque application divise la largeur par $p$. Par récurrence à partir de $b_0-a_0=L_0$,
$$\boxed{b_i-a_i=L_0p^{-i}}$$

### Q18
#### Solution

**III.2.b.** La condition stricte $p^{-i}<\varepsilon$ équivaut à $i>-\ln\varepsilon/\ln p$. Son premier indice entier est
$$\boxed{n=\left\lfloor 1-\frac{\ln\varepsilon}{\ln p}\right\rfloor}$$

### Q19
#### Solution

**III.3.a.** Conditionnellement aux sous-intervalles retenus avant l’étape $i$, $w$ est uniforme sur l’intervalle courant : l’événement considéré revient à y appartenir, aux bornes près, de probabilité nulle. Les $p$ morceaux de même largeur ont donc chacun probabilité $1/p$. Le nombre $Y_i$ de tests est le numéro du morceau, plafonné à $p-1$. Cette loi conditionnelle, indépendante du choix de l’intervalle, est la loi de $Y$ ; **$Y_i$ suit donc la loi de $Y$**.

### Q20
#### Solution

**III.3.b.** Notons $V_p(\varepsilon)=\sum_{i=1}^nY_i$ le coût total et $\overline V_p(\varepsilon)$ son espérance. Comme $n$ est déterministe, la linéarité de l’espérance donne
$$\boxed{\overline V_p(\varepsilon)=\frac{(p-1)(p+2)}{2p}\left\lfloor 1-\frac{\ln\varepsilon}{\ln p}\right\rfloor}$$

### Q21
#### Solution

**III.3.c.** Pour $p$ fixé et $\varepsilon\to0^+$, le nombre $n$ diffère de $(-\ln\varepsilon)/\ln p$ d’au plus $1$. Comme $\mu_p/\ln p=c_p/2$,
$$\boxed{\overline V_p(\varepsilon)\sim\frac{c_p}{2}(-\ln\varepsilon)}$$

### Q22
#### Solution

**III.3.d.** Le facteur $-\ln\varepsilon$ est positif et commun à tous les choix. D’après I.6, le coefficient $c_p$ est minimal pour $\boxed{p=2}$. **La dichotomie est optimale pour le coût moyen approché.**

## Partie IV — Étude d’un second type d’algorithme

### Q23
#### Solution

**IV.1 — Algorithme $B_q$.** Notons $L=\beta-\alpha$. Le point $\gamma=\alpha+qL$ est intérieur à l’intervalle.

- Si $\varphi(\gamma)\ge0$, alors $w\le\gamma$ ; on conserve $[\alpha,\gamma]$, de largeur $qL$.
- Si $\varphi(\gamma)<0$, alors $\gamma<w$ ; on conserve $[\gamma,\beta]$, de largeur $(1-q)L$.

Ainsi $\alpha\le\alpha'\le w\le\beta'\le\beta$ et
$$\boxed{\beta'-\alpha'\le \max(q,1-q)(\beta-\alpha)}$$
La borne gauche est strictement inférieure à $w$ si $\alpha<w$ à l’entrée, ce qui est le cas à partir de $a<w$. Si l’on autorise $\alpha=w$ à l’entrée, seule l’inégalité large est générale.

### Q24
#### Solution

**IV.2.a.** Avec $L=\beta-\alpha$, l’ensemble des valeurs de la largeur $R_q$ est $\{qL,(1-q)L\}$, les deux branches étant possibles. Pour $q=1/2$, cet ensemble se réduit à $\boxed{\{L/2\}}$.

### Q25
#### Solution

**IV.2.b.** Par uniformité de $w$ sur $[\alpha,\beta]$, la probabilité du morceau gauche est sa longueur relative $q$. Pour $q\ne1/2$,
$$\mathbb P(R_q=qL)=q,$$
$$\mathbb P(R_q=(1-q)L)=1-q.$$
Pour $q=1/2$, on a $\mathbb P(R_q=L/2)=1$.

### Q26
#### Solution

**IV.2.c.** En pondérant chaque largeur par la probabilité de la branche correspondante, on trouve, y compris pour $q=1/2$,
$$\boxed{\mathbb E(R_q)=(2q^2-2q+1)L}$$
En effet, $q^2+(1-q)^2=2q^2-2q+1$.

### Q27
#### Solution

**IV.2.d.** Pour $q\ne1/2$, la variance d’une variable à deux valeurs est le produit des deux probabilités par le carré de l’écart des valeurs. Par conséquent,
$$\boxed{\operatorname{Var}(R_q)=q(1-q)(2q-1)^2L^2}$$
Pour $q=1/2$, la largeur est constante et la variance est nulle, en accord avec la formule.

### Q28
#### Solution

**IV.3.a.** Fixons une suite de décisions jusqu’au rang $i-1$. Elle détermine un intervalle sur lequel $w$ est conditionnellement uniforme. L’événement $X_i=1$ équivaut à $w\le\gamma_i$ et occupe la fraction $q$ de cet intervalle. Sa probabilité conditionnelle vaut donc $q$ pour toute suite antérieure, et sa probabilité non conditionnelle vaut aussi $q$. Ainsi,
$$\boxed{X_i\sim\mathcal B(1,q)}$$

### Q29
#### Solution

**IV.3.b.** Par multiplication des probabilités conditionnelles de IV.3.a, toute suite fixée de $N$ décisions comportant $k$ fois la valeur $1$ a pour probabilité $q^k(1-q)^{N-k}$. En particulier, les $X_i$ sont indépendantes. Il existe $\binom Nk$ telles suites, d’où
$$\boxed{S_N=\sum_{i=1}^N X_i\sim\mathcal B(N,q)}$$

### Q30
#### Solution

**IV.3.c.** Chaque $1$ multiplie la largeur par $q$ et chaque $0$ par $1-q$. Sur l’événement $S_N=k$,
$$\boxed{T_q=\beta_N-\alpha_N=L_0q^k(1-q)^{N-k}}$$
Les valeurs possibles sont celles de cette expression pour $k=0,\ldots,N$. Si $q=1/2$, la seule valeur est $L_0/2^N$. Sinon, deux termes successifs sont dans le rapport $q/(1-q)\ne1$ : les $N+1$ valeurs sont distinctes. Par IV.3.b,
$$\boxed{\mathbb P\big(T_q=L_0q^k(1-q)^{N-k}\big)=\binom Nk q^k(1-q)^{N-k}}$$

### Q31
#### Solution

**IV.3.d.** Posons $A=q^2+(1-q)^2$ et $D=q^3+(1-q)^3$. Pour $q\ne1/2$ et $r\in\{1,2\}$, la loi précédente et le binôme de Newton donnent
$$\mathbb E(T_q^r)=L_0^r\big(q^{r+1}+(1-q)^{r+1}\big)^N.$$
Par conséquent,
$$\boxed{\mathbb E(T_q)=L_0 A^N}$$
$$\boxed{\operatorname{Var}(T_q)=L_0^2\big(D^N-A^{2N}\big)}$$
Pour $q=1/2$, on a $A=1/2$ et $D=1/4$ ; les formules donnent $L_0/2^N$ et $0$, qui sont bien l’espérance et la variance de la largeur certaine.

### Q32
#### Solution

**IV.4.** Comme $L_0>0$ et que l’élévation à la puissance $N$ est strictement croissante sur $]0,+\infty[$, il suffit de minimiser
$$A=\tfrac12+2(q-\tfrac12)^2.$$
L’unique minimum est atteint pour $\boxed{q=1/2}$. **À budget fixé de $N$ évaluations, la dichotomie minimise la largeur moyenne parmi les $B_q$ ; la largeur finale vaut alors $L_0/2^N$ pour toute position de $w$.**

## Feuillet 5/5 — Reprise de l’algorithme $A_p$ avec la précision $L_0/m$

### Q33
#### Solution

**2.a.** La règle de découpage est inchangée. Après $i$ divisions successives par $p$,
$$\boxed{b_i-a_i=L_0p^{-i}}$$

### Q34
#### Solution

**2.b.** La largeur est strictement inférieure à $L_0/m$ si et seulement si $p^i>m$. Le premier entier strictement supérieur à $\ln m/\ln p$ est
$$\boxed{n=\left\lfloor1+\frac{\ln m}{\ln p}\right\rfloor}$$

### Q35
#### Solution

**3.a.** Sachant l’intervalle retenu par les décisions précédentes, les $p$ morceaux ont même probabilité $1/p$. Un morceau de rang $j$ coûte $\min(j,p-1)$ tests ; ainsi **chaque $Y_i$ a la loi de $Y$ de II.2**.

### Q36
#### Solution

**3.b.** Pour $V_p(m)=\sum_{i=1}^nY_i$, la linéarité de l’espérance donne
$$\boxed{\overline V_p(m)=\mu_p\left\lfloor1+\frac{\ln m}{\ln p}\right\rfloor}$$

### Q37
#### Solution

**3.c.** Si $p\ge m+1$, alors $0<\ln m/\ln p<1$. Une seule étape suffit, donc
$$\boxed{\overline V_p(m)=\frac{p+1}{2}-\frac1p}$$
Sur cette plage,
$$\overline V_{p+1}(m)-\overline V_p(m)=\frac12+\frac{1}{p(p+1)}>0.$$
En particulier, $\overline V_p(m)\ge\overline V_{m+1}(m)$, avec égalité seulement pour $p=m+1$.

### Q38
#### Solution

**3.d.** Tout $p>m+1$ est strictement moins bon que $m+1$. Le minimum existe donc sur l’ensemble fini $\boxed{\{2,\ldots,m+1\}}$, qui contient tous les choix optimaux.

### Q39
#### Solution

**4.a — Comparaison des deux choix extrêmes.** Pour $p=2$, une étape coûte un test ; pour $p=m+1$, il n’y a qu’une étape. Ainsi,
$$\boxed{\overline V_2(m)=1+\left\lfloor\frac{\ln m}{\ln 2}\right\rfloor}$$
$$\boxed{\overline V_{m+1}(m)=\frac{m(m+3)}{2(m+1)}}$$

### Q40
#### Solution

**4.b.** En substituant les entiers demandés dans les expressions précédentes :

| $m$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|
| $\overline V_2(m)$ | $2$ | $2$ | $3$ | $3$ | $3$ |
| $\overline V_{m+1}(m)$ | $5/3$ | $9/4$ | $14/5$ | $10/3$ | $27/7$ |
| $\overline V_2(m)-\overline V_{m+1}(m)$ | $1/3$ | $-1/4$ | $1/5$ | $-1/3$ | $-6/7$ |

**Les signes sont respectivement $+,-,+,-,-$.**

### Q41
#### Solution

**4.c.** Lorsque $m\to+\infty$, $\overline V_2(m)\sim\ln m/\ln 2$, tandis que $\overline V_{m+1}(m)\sim m/2$. Leur rapport tend vers $0$. Ainsi, **pour $m$ suffisamment grand, $\overline V_2(m)<\overline V_{m+1}(m)$.**

### Q42
#### Solution

**5.a — Comparaison des algorithmes $A_p$.** Pour $x>0$, on a $1-1/x<\lfloor x\rfloor/x\le1$. Par encadrement,
$$\boxed{\lim_{x\to+\infty}\frac{\lfloor x\rfloor}{x}=1}$$

### Q43
#### Solution

**5.b.** Pour $p$ fixé, $\ln m/\ln p\to+\infty$. La partie entière en 3.b est donc équivalente à $\ln m/\ln p$. Par conséquent,
$$\boxed{\lim_{m\to+\infty}\frac{\overline V_p(m)}{\ln m}=\frac{\mu_p}{\ln p}=\frac{c_p}{2}}$$

### Q44
#### Solution

**5.c.** Pour tout $p\ge3$ fixé, la différence $\big(\overline V_p(m)-\overline V_2(m)\big)/\ln m$ tend vers $(c_p-c_2)/2>0$ d’après I.6. L’inégalité demandée en résulte.

On peut même choisir le seuil indépendamment de $p\ge3$. En effet, $1+\lfloor x\rfloor>x$ et $1+\lfloor x\rfloor\le x+1$ donnent
$$\overline V_p(m)>\frac{c_3}{2}\ln m \quad (p\ge3),$$
$$\overline V_2(m)\le\frac{c_2}{2}\ln m+1.$$
Comme $c_3>c_2$, **pour tout $m$ suffisamment grand, la dichotomie $A_2$ est l’unique choix de coût moyen minimal.**

## Bilan

Le coût moyen d’une subdivision en $p$ morceaux vaut $(p-1)(p+2)/(2p)$, pour un gain de $\ln p$ sur le logarithme de la largeur. Leur rapport, $c_p/2$, est minimal pour $p=2$. Dans l’autre modèle, la largeur moyenne après $N$ tests vaut $(b-a)[q^2+(1-q)^2]^N$, minimale pour $q=1/2$. Les deux critères désignent ainsi la coupe au milieu, sans imposer que $p=2$ soit le meilleur choix pour toute précision finie.
