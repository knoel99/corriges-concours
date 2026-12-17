# CCINP MP — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0daaa171fe5d438cdff1157f2d05aae2e57bafa7#diff-a512b9eb6f081d82ccae61b52bb32542458f3b7c066375ac543ef29753f911c7) |

## Présentation du sujet

Épreuve de Mathématiques 1 du concours CCINP, filière MP, session 2021 (durée 4 h, calculatrices interdites). Le sujet comporte deux exercices et un problème, soit 20 questions :

- **Exercice I (Q1–Q2)** : calcul de $I_k=\int_0^1 t^{2k}\ln t\,\mathrm{d}t$ par intégration par parties, puis de $\int_0^1 f(t)\,\mathrm{d}t$ avec $f(t)=\frac{\ln t}{t^2-1}$, par série géométrique et convergence dominée, sachant que $\sum_{n=1}^{+\infty}\frac{1}{n^2}=\frac{\pi^2}{6}$ ;
- **Exercice II (Q3–Q4)** : concavité de $\ln$ et inégalité arithmético-géométrique, puis extremum global de $f(x,y)=x+y+\frac{1}{xy}$ sur $]0,+\infty[^2$ ;
- **Problème (Q5–Q20) — « Un peu d'arithmétique avec la fonction $\zeta$ de Riemann »** : Partie I, calcul en Python des nombres de Bernoulli ; Partie II, classe $C^1$, monotonie, limite en $+\infty$ et équivalent en $1^+$ de $\zeta$, lien avec la fonction « nombre de diviseurs » ; Partie III, produit eulérien obtenu par une variable aléatoire à valeurs dans $\mathbb{N}^*$, et divergence de la série $\sum 1/p$ des inverses des nombres premiers.

**Notions mobilisées** : intégration par parties et théorème de convergence dominée ; concavité, inégalité de Jensen ; dérivées partielles, points critiques, extremums globaux ; séries de Riemann, comparaison, comparaison logarithme/puissance ; convergence normale et dérivation terme à terme des séries de fonctions ; familles sommables (Tonelli discret, regroupement par paquets) ; probabilités discrètes, indépendance mutuelle, continuité décroissante ; récurrence et lemme de Gauss.

**Gestion du temps** : 4 h pour 20 questions ; les questions courtes et classiques (Q1, Q3, Q5, Q6, Q9, Q12, Q15) doivent être enchaînées sans s'arrêter.

**Source** : extraction texte de l'énoncé ; toutes les formules utiles y sont lisibles (quelques notations ont été restituées à partir du contexte, voir la revue) ; l'énoncé ne comporte aucune figure.

## Exercice I

On note $f$ la fonction définie sur $]0,1[$ par $f(t)=\frac{\ln t}{t^2-1}$.

### Q1
#### Solution
Pour $t\in\,]0,1[$, on a $t^{2k}\le 1$ et $-\ln t>0$, donc

$$0\le -t^{2k}\ln t\le -\ln t$$

Or $\int_0^1(-\ln t)\,\mathrm{d}t=1<+\infty$ (primitive $t\mapsto t(1-\ln t)$) : par comparaison de fonctions positives, $t\mapsto t^{2k}\ln t$ est intégrable sur $]0,1[$ et $I_k$ existe.

Calcul par intégration par parties sur $[\varepsilon,1]$, avec $u=\ln t$ et $\mathrm{d}v=t^{2k}\mathrm{d}t$ :

$$\int_\varepsilon^1 t^{2k}\ln t\,\mathrm{d}t=\left[\frac{t^{2k+1}\ln t}{2k+1}\right]_\varepsilon^1-\frac{1}{2k+1}\int_\varepsilon^1 t^{2k}\,\mathrm{d}t$$

$$\int_\varepsilon^1 t^{2k}\ln t\,\mathrm{d}t=-\frac{\varepsilon^{2k+1}\ln\varepsilon}{2k+1}-\frac{1-\varepsilon^{2k+1}}{(2k+1)^2}$$

Comme $2k+1\ge 1>0$, $\lim_{\varepsilon\to 0^+}\varepsilon^{2k+1}\ln\varepsilon=0$ (croissances comparées), donc à la limite $\varepsilon\to 0^+$ :

$$\boxed{I_k=\int_0^1 t^{2k}\ln t\,\mathrm{d}t=-\frac{1}{(2k+1)^2}}$$

### Q2
#### Solution
**Intégrabilité.** Au voisinage de $0$ : pour $t\in\,]0,\frac12]$, $1-t^2\ge\frac34$, donc

$$|f(t)|=\frac{-\ln t}{1-t^2}\le\frac{4}{3}(-\ln t)$$

et $-\ln t$ est intégrable sur $]0,1]$ (Q1 avec $k=0$) : $f$ est intégrable au voisinage de $0$. Au voisinage de $1$ : $\frac{\ln t}{t-1}\to 1$, donc

$$f(t)=\frac{\ln t}{t-1}\cdot\frac{1}{t+1}\xrightarrow[t\to 1^-]{}\frac{1}{2}$$

Ainsi, $f$ est prolongeable par continuité en $1$ (par $\frac12$), donc intégrable sur $]0,1[$.

**Calcul.** Pour $t\in\,]0,1[$ : $\frac{1}{t^2-1}=-\frac{1}{1-t^2}=-\sum_{k=0}^{+\infty}t^{2k}$ (série géométrique), donc

$$f(t)=\sum_{k=0}^{+\infty}(-\ln t)\,t^{2k}$$

avec des termes tous positifs sur $]0,1[$. Les sommes partielles $S_N(t)=\sum_{k=0}^N(-\ln t)\,t^{2k}$ sont continues et convergent simplement vers $f$. Comme $0\le S_N\le f$ et que $f$ est continue et intégrable, le théorème de convergence dominée donne

$$
\begin{aligned}
\int_0^1 f(t)\,\mathrm{d}t
&=\lim_{N\to+\infty}\int_0^1 S_N(t)\,\mathrm{d}t\\
&=\sum_{k=0}^{+\infty}\int_0^1(-\ln t)\,t^{2k}\,\mathrm{d}t\\
&=\sum_{k=0}^{+\infty}\frac{1}{(2k+1)^2}
\end{aligned}
$$

d'après Q1. Enfin

$$\sum_{k=0}^{+\infty}\frac{1}{(2k+1)^2}=\sum_{n=1}^{+\infty}\frac{1}{n^2}-\sum_{k=1}^{+\infty}\frac{1}{(2k)^2}=\frac{\pi^2}{6}-\frac{1}{4}\cdot\frac{\pi^2}{6}$$

$$\boxed{\int_0^1\frac{\ln t}{t^2-1}\,\mathrm{d}t=\frac{\pi^2}{8}}$$

## Exercice II

### Q3
#### Solution
$\ln$ est de classe $C^2$ sur $]0,+\infty[$ et $\ln''(x)=-\frac{1}{x^2}<0$ : $\ln$ est **concave** sur $]0,+\infty[$. Par concavité (Jensen à trois points de même poids), pour $a,b,c>0$ :

$$\ln\left(\frac{a+b+c}{3}\right)\ge\frac{\ln a+\ln b+\ln c}{3}=\ln\sqrt[3]{abc}$$

Comme $\exp$ est croissante :

$$\boxed{\sqrt[3]{abc}\le\frac{a+b+c}{3}}$$

### Q4
#### Solution
$f$ est $C^1$ sur l'ouvert $]0,+\infty[^2$ et

$$\frac{\partial f}{\partial x}(x,y)=1-\frac{1}{x^2y}$$

$$\frac{\partial f}{\partial y}(x,y)=1-\frac{1}{xy^2}$$

Les points critiques vérifient $x^2y=1$ et $xy^2=1$ ; en divisant membre à membre (licite car $x,y>0$) : $\frac{x}{y}=1$, puis $x^3=1$, soit $x=y=1$. **Unique point critique : $(1,1)$.**

D'après Q3 (AM-GM) appliquée aux trois réels strictement positifs $x$, $y$ et $\frac{1}{xy}$ :

$$f(x,y)=x+y+\frac{1}{xy}\ge 3\sqrt[3]{x\cdot y\cdot\frac{1}{xy}}=3=f(1,1)$$

Ainsi $f$ admet un **minimum global** en $(1,1)$. Tout point où ce minimum est atteint est critique puisque $f$ est différentiable sur un ouvert. Le minimum est donc atteint uniquement en $(1,1)$.

$$\boxed{\min_{]0,+\infty[^2}f=f(1,1)=3}$$

Il n'y a pas de maximum : $f(x,1)=x+1+\frac{1}{x}\to+\infty$ quand $x\to+\infty$.

## Problème — Partie I : algorithmique (nombres de Bernoulli, calcul de ζ aux entiers pairs)

On rappelle que $\zeta(x)=\sum_{n=1}^{+\infty}\frac{1}{n^x}$ sur $]1,+\infty[$, que la suite des nombres de Bernoulli $(b_n)_{n\in\mathbb{N}}$ est définie par $b_0=1$ et, pour $n\ge 1$, $b_n=-\frac{1}{n+1}\sum_{k=0}^{n-1}\binom{n+1}{k}b_k$, et la formule d'Euler : pour $k\ge 1$,

$$\zeta(2k)=\frac{(-1)^{k+1}\,2^{2k-1}\,\pi^{2k}\,b_{2k}}{(2k)!}$$

Les algorithmes sont écrits en Python.

### Q5
#### Solution
```python
def factorielle(n):
    resultat = 1
    for k in range(1, n + 1):
        resultat = resultat * k
    return resultat
```

La boucle étant vide pour $n=0$, on a bien `factorielle(0) == 1`. La fonction renvoie l'entier $n!$ (type `int`, valeur exacte).

### Q6
#### Solution
`factorielle(m)` effectue $m$ multiplications (une par tour de boucle). L'appel `binom(30, 10)` exécute `factorielle(30)`, `factorielle(10)` et `factorielle(20)`, soit $30+10+20=60$ multiplications, plus une multiplication pour `factorielle(p)*factorielle(n-p)` dans la dernière ligne (la division `//` n'est pas une multiplication) :

$$\boxed{\text{61 multiplications}}$$

Pour réduire à $20$ : utiliser $\binom{n}{p}=\frac{n(n-1)\cdots(n-p+1)}{p!}$ (car $\frac{n!}{(n-p)!}=\prod_{k=0}^{p-1}(n-k)$). Le produit décroissant au numérateur se calcule en $p$ multiplications (boucle de $p$ tours à partir de $1$) et $p!$ en $p$ multiplications, soit $2p$ multiplications au total, la division finale `//` étant exacte : pour $(n,p)=(30,10)$, on obtient $2\times 10=20$ multiplications. (On peut de plus remplacer $p$ par $n-p$ grâce à $\binom{n}{p}=\binom{n}{n-p}$, ce qui ramène à $2\min(p,n-p)$.)

Si la dernière ligne est remplacée par `return factorielle(n)/(factorielle(p)*factorielle(n-p))`, l'opérateur `/` appliqué à deux `int` renvoie un **`float`** en Python 3. Ici, `30045015.0` représente exactement $\binom{30}{10}$. Pour des coefficients supérieurs à $2^{53}$, un arrondi est possible.

### Q7
#### Solution
Pour $n\ge p\ge 1$, la définition factorielle donne

$$
\begin{aligned}
\frac{n}{p}\binom{n-1}{p-1}
&=\frac{n}{p}\frac{(n-1)!}{(p-1)!\,(n-p)!}\\
&=\frac{n!}{p!\,(n-p)!}\\
&=\binom{n}{p}.
\end{aligned}
$$

$$\boxed{\binom{n}{p}=\frac{n}{p}\binom{n-1}{p-1}}$$

Fonction récursive :

```python
def binom_rec(n, p):
    if not (0 <= p <= n):
        return 0
    if p == 0:
        return 1
    return n * binom_rec(n - 1, p - 1) // p
```

La division `//` est exacte car $n\binom{n-1}{p-1}=p\binom{n}{p}$. À chaque appel récursif, $p$ diminue d'une unité jusqu'au cas de base $\binom{n-p}{0}=1$.

### Q8
#### Solution
La définition équivaut, pour $m\ge 1$, à $\sum_{k=0}^{m}\binom{m+1}{k}b_k=0$ (le terme $k=m$ vaut $\binom{m+1}{m}b_m=(m+1)b_m$), d'où

$$b_m=-\frac{1}{m+1}\sum_{k=0}^{m-1}\binom{m+1}{k}b_k$$

On calcule ainsi les $b_m$ de proche en proche, en stockant des flottants :

```python
def bernoulli(n):
    b = [1.0]                    # b[0] = 1
    for m in range(1, n + 1):
        s = 0.0
        for k in range(m):       # k = 0, ..., m-1
            s = s + binomial(m + 1, k) * b[k]
        b.append(-s / (m + 1))
    return b[n]
```

Avec la fonction `binomial` de l'énoncé, ce code renvoie `0.07575757575757645` pour `bernoulli(10)`. Les arrondis intermédiaires expliquent l'écart avec `0.07575757575757576`, valeur flottante de $b_{10}=\frac{5}{66}$ donnée dans l'énoncé.

## Problème — Partie II : généralités sur la fonction ζ

Pour $n\in\mathbb{N}^*$, $f_n$ est définie sur $]1,+\infty[$ par $f_n(x)=\frac{1}{n^x}=e^{-x\ln n}$.

### Q9
#### Solution
Soit $a>1$ et posons $\alpha=\frac{a+1}{2}$, de sorte que $1<\alpha<a$. Par croissances comparées, $\ln n=o\bigl(n^{a-\alpha}\bigr)$ en $+\infty$ : il existe $N$ tel que, pour $n\ge N$, $\ln n\le n^{a-\alpha}$, d'où

$$0\le\frac{\ln n}{n^a}\le\frac{1}{n^{\alpha}}$$

Comme $\alpha>1$, la série de Riemann $\sum\frac{1}{n^{\alpha}}$ converge : par comparaison de séries à termes positifs, $\sum_{n\ge 1}\frac{\ln n}{n^a}$ **converge**.

### Q10
#### Solution
Soit $a>1$. Sur $[a,+\infty[$ : $|f_n(x)|=n^{-x}\le n^{-a}$ et $\sum n^{-a}$ converge (Riemann, $a>1$), donc $\sum f_n$ **converge normalement** sur $[a,+\infty[$. Chaque $f_n$ est $C^1$, avec $f_n'(x)=-\ln(n)\,n^{-x}$, et sur $[a,+\infty[$ :

$$|f_n'(x)|\le\frac{\ln n}{n^a}$$

D'après Q9, $\sum\frac{\ln n}{n^a}$ converge : la série $\sum f_n'$ converge normalement sur $[a,+\infty[$. Par le théorème de dérivation terme à terme, $\zeta=\sum f_n$ est de classe $C^1$ sur $[a,+\infty[$ et

$$\zeta'(x)=\sum_{n=1}^{+\infty}f_n'(x)=-\sum_{n=1}^{+\infty}\frac{\ln n}{n^x}$$

Ceci valant pour tout $a>1$, $\zeta$ est $C^1$ sur $]1,+\infty[$. De plus, pour $x>1$, tous les termes de la série donnant $\zeta'(x)$ sont négatifs (nul pour $n=1$, strictement négatifs pour $n\ge 2$) :

$$\zeta'(x)<0$$

Ainsi, $\zeta$ est strictement décroissante (donc décroissante) sur $]1,+\infty[$.

### Q11
#### Solution
**Non.** Raisonnons par l'absurde : si $\sum f_n$ convergeait uniformément sur $]1,+\infty[$, il existerait un rang $N$ tel que $\sup_{x>1}\bigl|\zeta(x)-\sum_{n=1}^{N}n^{-x}\bigr|\le 1$. Or $t\mapsto t^{-x}$ étant décroissante, pour $x>1$ :

$$\zeta(x)=\sum_{n=1}^{+\infty}\frac{1}{n^x}\ge\int_1^{+\infty}\frac{\mathrm{d}t}{t^x}=\frac{1}{x-1}$$

tandis que $\sum_{n=1}^{N}n^{-x}\le N$ ; donc $\zeta(x)-\sum_{n=1}^{N}n^{-x}\ge\frac{1}{x-1}-N\to+\infty$ quand $x\to 1^+$, contradiction. La convergence n'est **pas uniforme** sur $]1,+\infty[$ (elle l'est sur tout $[a,+\infty[$ avec $a>1$, cf. Q10).

### Q12
#### Solution
Pour $x>1$, par décroissance de $t\mapsto t^{-x}$ : $\sum_{n=2}^{+\infty}n^{-x}\le\int_1^{+\infty}t^{-x}\,\mathrm{d}t=\frac{1}{x-1}$, donc

$$1\le\zeta(x)\le 1+\frac{1}{x-1}$$

Par encadrement, quand $x\to+\infty$ :

$$\boxed{\lim_{x\to+\infty}\zeta(x)=1}$$

### Q13
#### Solution
Pour $x>1$ :

$$I(x)=\int_1^{+\infty}\frac{\mathrm{d}t}{t^x}=\left[\frac{t^{1-x}}{1-x}\right]_1^{+\infty}=\frac{1}{x-1}$$

(car $1-x<0$). La fonction $t\mapsto t^{-x}$ étant décroissante, pour tout $n\ge 2$ :

$$\int_n^{n+1}\frac{\mathrm{d}t}{t^x}\le\frac{1}{n^x}\le\int_{n-1}^{n}\frac{\mathrm{d}t}{t^x}$$

En sommant sur $n\ge 2$ (séries et intégrales convergent) :

$$\int_2^{+\infty}\frac{\mathrm{d}t}{t^x}\le\sum_{n=2}^{+\infty}\frac{1}{n^x}\le\int_1^{+\infty}\frac{\mathrm{d}t}{t^x}$$

Comme $t^{-x}\le 1$ sur $[1,2]$, on a $\int_1^2 t^{-x}\,\mathrm{d}t\le 1$. Ainsi, $\int_2^{+\infty}t^{-x}\,\mathrm{d}t\ge I(x)-1$, d'où, en ajoutant $1$ à l'encadrement de la somme,

$$I(x)\le\zeta(x)\le I(x)+1$$

$$\frac{1}{x-1}\le\zeta(x)\le\frac{1}{x-1}+1$$

En multipliant par $x-1>0$ : $1\le(x-1)\zeta(x)\le 1+(x-1)\to 1$ quand $x\to 1^+$, donc

$$\boxed{\zeta(x)\underset{x\to 1^+}{\sim}\frac{1}{x-1}}$$

### Q14
#### Solution
Soit $x>1$. La famille $\bigl((ab)^{-x}\bigr)_{(a,b)\in A}$ est à termes positifs ; par le théorème de Tonelli pour les séries :

$$\sum_{(a,b)\in A}\frac{1}{(ab)^x}=\sum_{a=1}^{+\infty}\frac{1}{a^x}\sum_{b=1}^{+\infty}\frac{1}{b^x}=\zeta(x)^2<+\infty$$

La famille est donc **sommable, de somme $\zeta(x)^2$**. Les $A_n=\{(a,b)\in A:ab=n\}$ forment une partition de $A$ (réunion disjointe $\bigcup_{n\ge 1}A_n=A$) et $\mathrm{Card}(A_n)=d_n$ (à $a\mid n$ fixé, $b=n/a$ est déterminé). Par regroupement des termes d'une famille sommable :

$$\zeta(x)^2=\sum_{n=1}^{+\infty}\sum_{(a,b)\in A_n}\frac{1}{n^x}=\sum_{n=1}^{+\infty}\frac{d_n}{n^x}$$

$$\boxed{\zeta(x)^2=\sum_{n=1}^{+\infty}\frac{d_n}{n^x}}$$

## Problème — Partie III : produit eulérien

$s>1$ est fixé ; $X$ est une variable aléatoire à valeurs dans $\mathbb{N}^*$ telle que, pour tout $k\ge 1$,

$$P(X=k)=\frac{1}{\zeta(s)\,k^s}$$

(c'est bien une loi de probabilité car $\sum_{k\ge 1}k^{-s}=\zeta(s)$).

### Q15
#### Solution
L'application $m\mapsto am$ est une bijection de $\mathbb{N}^*$ sur $a\mathbb{N}^*$, donc (série à termes positifs) :

$$P(X\in a\mathbb{N}^*)=\sum_{m=1}^{+\infty}P(X=am)=\sum_{m=1}^{+\infty}\frac{1}{\zeta(s)\,a^s m^s}$$

$$P(X\in a\mathbb{N}^*)=\frac{1}{a^s}\cdot\frac{1}{\zeta(s)}\sum_{m=1}^{+\infty}\frac{1}{m^s}=\frac{1}{a^s}$$

$$\boxed{P(X\in a\mathbb{N}^*)=\frac{1}{a^s}}$$

### Q16
#### Solution
**Lemme.** Si $u\mid N$, $v\mid N$ et $\gcd(u,v)=1$, alors $uv\mid N$ : en effet $N=uk$ avec $v\mid uk$ et $\gcd(v,u)=1$, donc $v\mid k$ (lemme de Gauss), d'où $N=uv\ell$.

Montrons par récurrence sur $n$ que, pour $a_1,\dots,a_n$ deux à deux premiers entre eux et $N\in\mathbb{N}^*$ :

$$(a_1\mid N,\ \dots,\ a_n\mid N)\Longleftrightarrow a_1a_2\cdots a_n\mid N$$

- Initialisation ($n=1$) : évident.
- Hérédité : supposons la propriété vraie au rang $n-1$, avec $n\ge 2$. Si $a_1\cdots a_n\mid N$, alors chaque $a_i\mid N$ (car $a_i\mid a_1\cdots a_n$). Réciproquement, si $a_i\mid N$ pour tout $i$, l'hypothèse de récurrence appliquée à $a_1,\dots,a_{n-1}$ (toujours deux à deux premiers entre eux) donne $P:=a_1\cdots a_{n-1}\mid N$ ; de plus $\gcd(P,a_n)=1$ (un diviseur premier commun à $P$ et à $a_n$ diviserait l'un des $a_i$, $i\le n-1$, et $a_n$, ce qui contredit la coprimalité deux à deux) ; le lemme donne alors $P\,a_n\mid N$.

**Le résultat ne persiste pas** si les entiers sont seulement premiers dans leur ensemble : contre-exemple avec $a_1=6$, $a_2=10$, $a_3=15$ (on a bien $\gcd(6,10,15)=1$) et $N=30$ : $6\mid 30$, $10\mid 30$, $15\mid 30$, mais $6\cdot 10\cdot 15=900\nmid 30$.

### Q17
#### Solution
Soit $(b_1,\dots,b_r)$ une sous-famille de $(a_1,\dots,a_n)$ ; les $b_j$ sont encore deux à deux premiers entre eux. En appliquant Q16 à $N=X(\omega)$ :

$$\bigcap_{j=1}^{r}[X\in b_j\mathbb{N}^*]=\bigl[X\in(b_1b_2\cdots b_r)\,\mathbb{N}^*\bigr]$$

donc, avec Q15 :

$$P\Bigl(\bigcap_{j=1}^{r}[X\in b_j\mathbb{N}^*]\Bigr)=\frac{1}{(b_1\cdots b_r)^s}=\prod_{j=1}^{r}\frac{1}{b_j^s}=\prod_{j=1}^{r}P(X\in b_j\mathbb{N}^*)$$

Cette égalité valant pour toute sous-famille $(b_1,\dots,b_r)$, les événements $[X\in a_1\mathbb{N}^*],\dots,[X\in a_n\mathbb{N}^*]$ sont **mutuellement indépendants**.

### Q18
#### Solution
$B_n=\bigcap_{k=1}^{n}[X\notin p_k\mathbb{N}^*]$ (« $X$ n'est divisible par aucun des $p_1,\dots,p_n$ »). Les $p_k$ étant deux à deux premiers entre eux, les événements $[X\in p_k\mathbb{N}^*]$ sont mutuellement indépendants (Q17) ; leurs complémentaires $[X\notin p_k\mathbb{N}^*]$ le sont donc aussi, et :

$$P(B_n)=\prod_{k=1}^{n}\Bigl(1-P(X\in p_k\mathbb{N}^*)\Bigr)=\prod_{k=1}^{n}\Bigl(1-\frac{1}{p_k^s}\Bigr)$$

### Q19
#### Solution
Si $\omega\in\bigcap_{n\ge 1}B_n$, alors $X(\omega)$ n'est divisible par aucun nombre premier ; or tout entier $m\ge 2$ admet un diviseur premier, donc $X(\omega)=1$. Réciproquement, comme aucun nombre premier ne divise $1$, tout $\omega$ tel que $X(\omega)=1$ appartient à chaque $B_n$. Ainsi

$$\bigcap_{n\ge 1}B_n=[X=1]$$

La suite $(B_n)_{n\ge 1}$ est décroissante ($B_{n+1}\subset B_n$), donc par continuité décroissante de $P$ :

$$P\Bigl(\bigcap_{n\ge 1}B_n\Bigr)=\lim_{n\to+\infty}P(B_n)$$

c'est-à-dire, avec Q18 et $P(X=1)=\frac{1}{\zeta(s)}$ :

$$\frac{1}{\zeta(s)}=\lim_{n\to+\infty}\prod_{k=1}^{n}\Bigl(1-\frac{1}{p_k^s}\Bigr)$$

$$\boxed{\zeta(s)=\lim_{n\to+\infty}\prod_{k=1}^{n}\frac{1}{1-\frac{1}{p_k^s}}}$$

(produit eulérien de $\zeta(s)$).

### Q20
#### Solution
Raisonnons par l'absurde en supposant la série $\sum_p\frac{1}{p}$ convergente. Comme $\frac{1}{p_k}\to 0$, on a

$$-\ln\left(1-\frac{1}{p_k}\right)\underset{k\to+\infty}{\sim}\frac{1}{p_k}.$$

Par équivalence de termes positifs, la série $\sum_k\bigl[-\ln(1-1/p_k)\bigr]$ converge. Donc $\ln u_n=\sum_{k=1}^{n}\ln\frac{1}{1-1/p_k}$ admet une limite finie $L\in\mathbb{R}$, et

$$u_n=\prod_{k=1}^{n}\frac{1}{1-\frac{1}{p_k}}\xrightarrow[n\to+\infty]{}\ell:=e^{L}>0$$

Soit $s>1$. Pour tout $k$, $p_k^s\ge p_k$ donc $\frac{1}{p_k^s}\le\frac{1}{p_k}$, d'où $1-\frac{1}{p_k^s}\ge 1-\frac{1}{p_k}$ et, pour tout $n$ :

$$\prod_{k=1}^{n}\frac{1}{1-\frac{1}{p_k^s}}\le u_n$$

En passant à la limite ($n\to+\infty$) et avec Q19 : $\zeta(s)\le\ell$ pour tout $s>1$. Mais d'après Q13, $\zeta(s)\ge\frac{1}{s-1}\to+\infty$ quand $s\to 1^+$, ce qui contredit $\zeta(s)\le\ell$ pour tout $s>1$.

$$\boxed{\text{La série }\sum_{p\text{ premier}}\frac{1}{p}\text{ diverge.}}$$

## Bilan

- **Exercice I** : $I_k=\int_0^1 t^{2k}\ln t\,\mathrm{d}t=-\frac{1}{(2k+1)^2}$ (intégration par parties, terme de bord nul car $\varepsilon^{2k+1}\ln\varepsilon\to 0$) ; $f(t)=\frac{\ln t}{t^2-1}$ est intégrable sur $]0,1[$ (prolongeable en $1$ par $\frac12$, majorée par $\frac43(-\ln t)$ au voisinage de $0$) et $\int_0^1 f(t)\,\mathrm{d}t=\sum_{k\ge 0}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$ (convergence dominée + $\sum 1/n^2=\pi^2/6$).
- **Exercice II** : $\ln''<0$ donc $\ln$ concave, d'où AM-GM $\sqrt[3]{abc}\le\frac{a+b+c}{3}$ ; $f(x,y)=x+y+\frac{1}{xy}$ a pour unique point critique $(1,1)$ et y atteint son **minimum global** $3$ (AM-GM sur $x$, $y$, $\frac{1}{xy}$, égalité si et seulement si $x=y=1$) ; pas de maximum.
- **Partie I (Python)** : `factorielle` itérative ($n$ multiplications) ; `binom(30,10)` coûte $61$ multiplications, réductible à $20$ via $\binom{n}{p}=\frac{n(n-1)\cdots(n-p+1)}{p!}$ ($2p$ multiplications) ; `/` entre deux `int` renvoie un `float`, `//` un `int` exact ; relation $\binom{n}{p}=\frac{n}{p}\binom{n-1}{p-1}$ et `binom_rec` récursive ; `bernoulli(n)` par la relation $\sum_{k=0}^{m}\binom{m+1}{k}b_k=0$ en flottants (`bernoulli(10)` $\approx\frac{5}{66}$).
- **Partie II (fonction $\zeta$)** : $\sum\frac{\ln n}{n^a}$ converge pour $a>1$ ($\ln n=o\bigl(n^{(a-1)/2}\bigr)$) ; $\zeta$ est $C^1$ sur $]1,+\infty[$, $\zeta'(x)=-\sum\frac{\ln n}{n^x}<0$ (convergence normale sur tout $[a,+\infty[$) ; **pas** de convergence uniforme sur $]1,+\infty[$ ; $\zeta(x)\to 1$ en $+\infty$ ; $\frac{1}{x-1}\le\zeta(x)\le\frac{1}{x-1}+1$ donc $\zeta(x)\sim\frac{1}{x-1}$ en $1^+$ ; $\zeta(x)^2=\sum\frac{d_n}{n^x}$ (Tonelli discret + partition $A=\bigcup_n A_n$).
- **Partie III (produit eulérien)** : $P(X\in a\mathbb{N}^*)=a^{-s}$ ; divisibilité par un produit $\Longleftrightarrow$ par chaque facteur pour des entiers deux à deux premiers entre eux (lemme de Gauss + récurrence ; faux si seul le pgcd global vaut $1$ : $6,10,15\mid 30$ mais $900\nmid 30$) ; indépendance mutuelle des $[X\in a_i\mathbb{N}^*]$ ; $P(B_n)=\prod_{k=1}^{n}(1-p_k^{-s})$ et $\bigcap_n B_n=[X=1]$, d'où $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ ; divergence de $\sum\frac{1}{p}$ : si elle convergeait, $u_n\to\ell\ge\zeta(s)$ pour tout $s>1$, contredisant $\zeta(s)\ge\frac{1}{s-1}\to+\infty$ en $1^+$.
- **Méthodes à retenir** : intégration par parties avec passage à la limite sur le bord en $0^+$ ; convergence dominée pour sommer sous l'intégrale ; AM-GM par concavité de $\ln$ ; convergence normale sur les $[a,+\infty[$ mais pas sur $]1,+\infty[$ ; comparaison série/intégrale pour encadrer $\zeta$ ; Tonelli discret et regroupement par paquets ; indépendance via les produits de facteurs premiers et continuité décroissante d'une probabilité.
- **Limites** : aucune question ne dépend d'une figure (l'énoncé n'en comporte pas) ; quelques notations de la source extraite ont été restituées par le contexte (voir la revue) ; aucun résultat numérique non donné par l'énoncé n'a été inventé.
