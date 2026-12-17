# CCINP MP — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0daaa171fe5d438cdff1157f2d05aae2e57bafa7#diff-69701a11968f6e371923ab7edd344f9b0a42dbaf3c49b37906deab296631cc4c) |

## Présentation du sujet

Épreuve de Mathématiques 1 du concours CCINP, filière MP, session 2021 (durée 4 h, **calculatrices interdites**). Le sujet comporte deux exercices et un problème, soit **20 questions** :

- **Exercice I (Q1–Q2)** : analyse « classique » — une intégrale avec logarithme par intégration par parties ($I_k=\int_0^1 t^{2k}\ln t\,\mathrm{d}t$), puis $\int_0^1\frac{\ln t}{t^2-1}\,\mathrm{d}t=\frac{\pi^2}{8}$ par série géométrique et convergence dominée, sachant que $\sum_{n\ge1}\frac{1}{n^2}=\frac{\pi^2}{6}$ ;
- **Exercice II (Q3–Q4)** : concavité de $\ln$, inégalité arithmético-géométrique, puis extremum global de $f(x,y)=x+y+\frac{1}{xy}$ sur $]0,+\infty[^2$ ;
- **Problème (Q5–Q20) — « Un peu d'arithmétique avec la fonction $\zeta$ de Riemann »**, en trois parties largement indépendantes : **Partie I** calcul en Python des nombres de Bernoulli (Q5–Q8) ; **Partie II** étude de $\zeta$ sur $]1,+\infty[$ : régularité $C^1$, monotonie, non-uniformité, limite en $+\infty$, équivalent en $1^+$, lien avec le nombre de diviseurs (Q9–Q14) ; **Partie III** produit eulérien via une variable aléatoire sur $\mathbb{N}^*$, puis divergence de $\sum 1/p$ (Q15–Q20).

**Notions mobilisées** : intégration par parties et convergence dominée ; concavité et Jensen ; dérivées partielles, points critiques, extremums ; séries de Riemann, comparaison, comparaison logarithme/puissance ; convergence normale, dérivation terme à terme ; familles sommables (Tonelli discret, regroupement) ; probabilités discrètes, indépendance mutuelle, continuité décroissante ; récurrence, lemme de Gauss ; bases de Python (boucles, récursivité, `int`/`float`, `//` vs `/`).

**Difficulté et gestion du temps** : 4 h pour 20 questions, donc environ 12 min par question en moyenne. **Questions abordables à ne pas manquer** : Q1, Q3, Q5, Q6 (décompte), Q9, Q12, Q15. **Questions de réflexion** : Q2 (justifier proprement la sommation terme à terme), Q11 (convergence uniforme ou non), Q13 (encadrement série/intégrale), Q16 (récurrence + contre-exemple), Q19–Q20 (produit eulérien et argument de divergence). Le code Python (Q5–Q8) se rédige au brouillon avec une attention particulière à l'indentation.

**Mode d'emploi de ce corrigé guidé** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement ensuite lire la solution.

**Source** : extraction texte de l'énoncé ; toutes les formules utiles y sont lisibles (quelques notations restituées par le contexte, voir la revue) ; l'énoncé ne comporte aucune figure.

## Exercice I

Deux questions d'analyse : l'une manipule une intégrale impropre avec un $\ln$ (intégration par parties), l'autre évalue une intégrale dont le dénominateur s'annule en $1$ (série géométrique + théorème de convergence dominée).

**Rappel de cours** : intégration par parties $\int u\,\mathrm{d}v=[uv]-\int v\,\mathrm{d}u$, ici sur $[\varepsilon,1]$ puis passage à la limite ; pour une fonction $g\ge 0$ décroissante, $\sum_{n\ge 2}g(n)\le\int_1^{+\infty}g\le\sum_{n\ge 1}g(n)$ ; série géométrique $\sum_{k\ge0}q^k=\frac{1}{1-q}$ pour $|q|<1$.

Le théorème de convergence dominée permet de passer à la limite sous l'intégrale si les fonctions sont continues par morceaux, convergent simplement vers une fonction continue par morceaux et admettent en valeur absolue un majorant intégrable commun.

Croissances comparées : $x^{\alpha}\ln x\to 0$ en $0^+$ pour tout $\alpha>0$.

### Q1
> [!INDICATION]
> Commencer par l'existence de l'intégrale impropre : sur $]0,1[$, majorer $|t^{2k}\ln t|$ par une fonction intégrable indépendante de $k$ (penser à $-\ln t$, dont on connaît une primitive).

> [!INDICATION]
> Pour le calcul, intégrer par parties sur $[\varepsilon,1]$ en posant $u=\ln t$ et $\mathrm{d}v=t^{2k}\mathrm{d}t$, évaluer, puis faire tendre $\varepsilon\to 0^+$ (le bord en $0$ tend vers $0$ par croissances comparées).

#### Solution
Pour $t\in\,]0,1[$, on a $t^{2k}\le 1$ et $-\ln t>0$, donc

$$0\le -t^{2k}\ln t\le -\ln t$$

Or $\int_0^1(-\ln t)\,\mathrm{d}t=1<+\infty$ (primitive $t\mapsto t(1-\ln t)$) : par comparaison de fonctions positives, $t\mapsto t^{2k}\ln t$ est intégrable sur $]0,1[$ et $I_k$ existe.

Calcul par intégration par parties sur $[\varepsilon,1]$, avec $u=\ln t$ et $\mathrm{d}v=t^{2k}\mathrm{d}t$ :

$$\int_\varepsilon^1 t^{2k}\ln t\,\mathrm{d}t=\left[\frac{t^{2k+1}\ln t}{2k+1}\right]_\varepsilon^1-\frac{1}{2k+1}\int_\varepsilon^1 t^{2k}\,\mathrm{d}t$$

$$\int_\varepsilon^1 t^{2k}\ln t\,\mathrm{d}t=-\frac{\varepsilon^{2k+1}\ln\varepsilon}{2k+1}-\frac{1-\varepsilon^{2k+1}}{(2k+1)^2}$$

Comme $2k+1\ge 1>0$, $\lim_{\varepsilon\to 0^+}\varepsilon^{2k+1}\ln\varepsilon=0$, donc à la limite $\varepsilon\to 0^+$ :

$$\boxed{I_k=\int_0^1 t^{2k}\ln t\,\mathrm{d}t=-\frac{1}{(2k+1)^2}}$$

> [!METHODE]
> Intégrale impropre avec un $\ln$ en $0^+$ : intégrer par parties sur $[\varepsilon,1]$ et passer à la limite ; le terme de bord $\varepsilon^{m}\ln\varepsilon$ tend toujours vers $0$ dès que $m>0$.

### Q2
> [!INDICATION]
> Intégrabilité : traiter séparément le voisinage de $0$ (comparer $|f|$ à $-\ln t$) et celui de $1$ (donner un équivalent simple de $\frac{\ln t}{t^2-1}$).

> [!INDICATION]
> Calcul : écrire $\frac{1}{t^2-1}$ comme série géométrique en $t^2$, majorer les sommes partielles de la série obtenue pour $f$ et appliquer la convergence dominée. Utiliser Q1 puis la valeur de $\sum 1/n^2$ fournie par l'énoncé.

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

> [!METHODE]
> Pour une série de fonctions positives, chaque somme partielle est majorée par la somme de la série. Une fois l'intégrabilité de cette somme établie, on dispose du majorant nécessaire à la convergence dominée.

> [!PIEGE]
> La convergence normale échoue même au voisinage de $1$. En effet, pour $k\ge 1$, le terme d'indice $k$ vaut $\frac{1}{2ek}$ en $t_k=e^{-1/(2k)}$. Comme $t_k\to1^-$, la série des normes uniformes diverge par comparaison avec la série harmonique.

#### Compléments de cours — Exercice I (intégrales impropres, séries)

**Intégrales de la forme $\int_0^1 t^{\alpha}\ln t\,\mathrm{d}t$.** Pour $\alpha>-1$, l'intégration par parties donne $\int_0^1 t^{\alpha}\ln t\,\mathrm{d}t=-\frac{1}{(\alpha+1)^2}$ (Q1, $\alpha=2k$). En effet, le terme de bord $t^{\alpha+1}\ln t$ tend vers $0$ en $0^+$ et l'intégrale restante $\int_0^1 t^\alpha\,\mathrm{d}t$ converge pour $\alpha>-1$.

**Série géométrique et positivité.** Sur $]0,1[$, $\frac{1}{1-t^2}=\sum_{k\ge0}t^{2k}$ ; après multiplication par $-\ln t$, les sommes partielles sont comprises entre $0$ et la fonction intégrable $f$ (Q2). La convergence dominée ramène le calcul à la somme sur les impairs $\sum_{k\ge0}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$, en accord avec $\sum\frac{1}{n^2}=\frac{\pi^2}{6}$ puisque $\sum_{k\ge1}\frac{1}{(2k)^2}=\frac14\cdot\frac{\pi^2}{6}$.

## Exercice II

Deux questions qui se répondent avec le même outil : la concavité de $\ln$. **Rappel de cours** : $f$ concave sur un intervalle $I$ signifie $f''\le 0$ (si $f$ est $C^2$), et se traduit pour tous $x,y\in I$ et $\lambda\in[0,1]$ par $f(\lambda x+(1-\lambda)y)\ge\lambda f(x)+(1-\lambda)f(y)$ ; pour une fonction $C^1$ sur un ouvert de $\mathbb{R}^2$, les points critiques annulent les deux dérivées partielles.

### Q3
> [!INDICATION]
> Justifier la concavité de $\ln$ par le signe de sa dérivée seconde.

> [!INDICATION]
> Appliquer l'inégalité de Jensen à la fonction $\ln$ aux points $a,b,c$ avec des poids égaux, puis passer à l'exponentielle.

#### Solution
$\ln$ est de classe $C^2$ sur $]0,+\infty[$ et $\ln''(x)=-\frac{1}{x^2}<0$ : $\ln$ est **concave** sur $]0,+\infty[$. Par concavité (Jensen à trois points de même poids), pour $a,b,c>0$ :

$$\ln\left(\frac{a+b+c}{3}\right)\ge\frac{\ln a+\ln b+\ln c}{3}=\ln\sqrt[3]{abc}$$

Comme $\exp$ est croissante :

$$\boxed{\sqrt[3]{abc}\le\frac{a+b+c}{3}}$$

> [!METHODE]
> La concavité de $\ln$ permet d'obtenir de la même façon l'inégalité arithmético-géométrique pour $n$ réels strictement positifs, avec les poids $1/n$.

### Q4
> [!INDICATION]
> Écrire les deux dérivées partielles de $f$, résoudre le système « gradient nul » sur l'ouvert $]0,+\infty[^2$ (diviser les deux équations membre à membre).

> [!INDICATION]
> Pour l'extremum global, ne pas conclure par la seule étude du point critique : appliquer l'inégalité de Q3 aux trois réels positifs $x$, $y$ et $\frac{1}{xy}$, et discuter le cas d'égalité.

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

> [!PIEGE]
> « Point critique unique » n'entraîne pas « extremum global » en général (penser à $x^3$ en dimension 1, ou à la selle $x^2-y^2$) : ici, c'est l'inégalité AM-GM qui fournit le caractère global, pas le gradient.

#### Compléments de cours — Exercice II (concavité, extremums)

**Concavité et Jensen.** $f$ concave sur $I$ équivaut, pour $C^2$, à $f''\le 0$ ; Jensen : $f\bigl(\sum\lambda_i x_i\bigr)\ge\sum\lambda_i f(x_i)$ pour des poids $\lambda_i\ge 0$ de somme $1$. Avec $f=\ln$, on retrouve AM-GM : $\ln\frac{a+b+c}{3}\ge\frac{\ln a+\ln b+\ln c}{3}$ (Q3).

**Extremums d'une fonction de deux variables.** Sur un ouvert, les extremums locaux d'une fonction différentiable sont à chercher parmi les points critiques (gradient nul). Pour un extremum **global**, une inégalité valable partout (ici AM-GM) est plus sûre que l'étude locale : $f(x,y)\ge 3$ sur tout l'ouvert, avec égalité en $(1,1)$ (Q4). L'absence de maximum se voit sur une direction tendant vers l'infini.

## Problème — Partie I : algorithmique (nombres de Bernoulli, calcul de ζ aux entiers pairs)

Cette partie est « informatique pour tous » : on programme le calcul approché des nombres de Bernoulli $b_n$ définis par $b_0=1$ et, pour $n\ge1$, $b_n=-\frac{1}{n+1}\sum_{k=0}^{n-1}\binom{n+1}{k}b_k$, sachant la formule d'Euler $\zeta(2k)=\frac{(-1)^{k+1}2^{2k-1}\pi^{2k}b_{2k}}{(2k)!}$ ($k\ge1$).

**Rappel de cours Python** : `range(1, n+1)` itère sur $1,\dots,n$ ; `//` est la division entière (exacte ici), `/` renvoie un `float` ; une boucle de $n$ tours effectue $n$ multiplications si le corps contient une multiplication ; récursivité avec cas de base.

### Q5
> [!INDICATION]
> Écrire une boucle `for` qui multiplie un accumulateur initialisé à 1 par chaque entier de 1 à n ; vérifier le cas n = 0 (0! = 1).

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
> [!INDICATION]
> Compter : combien de multiplications fait un appel `factorielle(m)` ? Appliquer à m = 30, 10, 20, sans oublier la multiplication du dénominateur.

> [!INDICATION]
> Pour réduire ce coût, écrire $\binom{n}{p}$ comme un produit de $p$ termes divisé par $p!$. Combien de facteurs reste-t-il dans $n!/(n-p)!$ après simplification ? Quel type renvoie `/` entre deux `int` en Python 3, au contraire de `//` ?

#### Solution
`factorielle(m)` effectue $m$ multiplications (une par tour de boucle). L'appel `binom(30, 10)` exécute `factorielle(30)`, `factorielle(10)` et `factorielle(20)`, soit $30+10+20=60$ multiplications, plus une multiplication pour `factorielle(p)*factorielle(n-p)` dans la dernière ligne (la division `//` n'est pas une multiplication) :

$$\boxed{\text{61 multiplications}}$$

Pour réduire à $20$ : utiliser $\binom{n}{p}=\frac{n(n-1)\cdots(n-p+1)}{p!}$ (car $\frac{n!}{(n-p)!}=\prod_{k=0}^{p-1}(n-k)$). Le produit décroissant au numérateur se calcule en $p$ multiplications (boucle de $p$ tours à partir de $1$) et $p!$ en $p$ multiplications, soit $2p$ multiplications au total, la division finale `//` étant exacte : pour $(n,p)=(30,10)$, on obtient $2\times 10=20$ multiplications. (On peut de plus remplacer $p$ par $n-p$ grâce à $\binom{n}{p}=\binom{n}{n-p}$, ce qui ramène à $2\min(p,n-p)$.)

Si la dernière ligne est remplacée par `return factorielle(n)/(factorielle(p)*factorielle(n-p))`, l'opérateur `/` appliqué à deux `int` renvoie un **`float`** en Python 3. Ici, `30045015.0` représente exactement $\binom{30}{10}$. Pour des coefficients supérieurs à $2^{53}$, un arrondi est possible.

> [!PIEGE]
> Ne pas confondre `//` (division entière, renvoie un `int` exact) et `/` (division flottante, renvoie un `float` même entre deux entiers) : c'est la question-piège classique de Python 3.

### Q7
> [!INDICATION]
> Écrire le quotient $\binom{n}{p}/\binom{n-1}{p-1}$ avec les factorielles. Quels facteurs restent après simplification ?

> [!INDICATION]
> Pour `binom_rec`, écrire un cas de base (p = 0, et le cas hors bornes), puis l'appel récursif ; justifier que le `//` final tombe juste.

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

> [!METHODE]
> Multiplier le résultat de l'appel récursif par `n` avant de diviser par `p`. Le quotient `n // p` calculé seul peut perdre le reste de la division.

### Q8
> [!INDICATION]
> Réécrire la définition de $b_m$ sous la forme d'une somme complète nulle $\sum_{k=0}^{m}\binom{m+1}{k}b_k=0$ (identifier le terme $k=m$), puis isoler $b_m$.

> [!INDICATION]
> Programmer une boucle qui construit la liste des $b_m$ de proche en proche en flottants, en appelant `binomial(m+1, k)` ; renvoyer le dernier élément. Tester mentalement avec b₁.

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

> [!PIEGE]
> Au rang $m=1$, la récurrence de l'énoncé donne $1+2b_1=0$, donc $b_1=-\frac12$. La formule d'Euler ne fait intervenir que les indices pairs et ne permet pas à elle seule de fixer le signe de $b_1$.

#### Compléments de cours — Partie I (Python et nombres de Bernoulli)

**Coût d'un algorithme naïf.** `factorielle(n)` par boucle coûte $n$ multiplications ; `binom(n,p)` par trois factorielles coûte $n+p+(n-p)+1=2n+1$ multiplications (Q6 : 61 pour (30,10)). En écrivant $\binom{n}{p}=\frac{n(n-1)\cdots(n-p+1)}{p!}$, on tombe à $2p$ multiplications (20 pour (30,10)), et même $2\min(p,n-p)$ par symétrie (Q6).

**Division de deux entiers.** En Python 3, entre deux `int`, `//` renvoie un `int` (exact, taille arbitraire), `/` renvoie un `float` (53 bits de précision, donc certains entiers au-delà de $2^{53}$ sont arrondis) : d'où `//` dans `binom` et le type `float` du résultat de `bernoulli` (Q6, Q8).

**Nombres de Bernoulli.** Définis par $\sum_{k=0}^{m}\binom{m+1}{k}b_k=0$ pour $m\ge1$ avec $b_0=1$ : $b_1=-\frac12$, $b_2=\frac16$, $b_4=-\frac{1}{30}$, $b_6=\frac{1}{42}$, $b_8=-\frac{1}{30}$, $b_{10}=\frac{5}{66}$ ; les $b_{2k+1}$ sont nuls pour $k\ge1$. La formule d'Euler de l'énoncé donne alors les valeurs exactes de $\zeta(2k)$, par exemple $\zeta(2)=\frac{\pi^2}{6}$, $\zeta(4)=\frac{\pi^4}{90}$.

## Problème — Partie II : généralités sur la fonction ζ

On étudie $\zeta(x)=\sum_{n=1}^{+\infty}\frac{1}{n^x}=\sum f_n(x)$ sur $]1,+\infty[$, avec $f_n(x)=n^{-x}$.

**Rappel de cours** : convergence normale de $\sum u_n$ sur $I$ = convergence de $\sum\sup_I|u_n|$ (entraîne la convergence uniforme et la continuité de la somme si les $u_n$ sont continues).

Pour appliquer le théorème de dérivation terme à terme, il suffit que les $u_n$ soient de classe $C^1$ sur un intervalle, que $\sum u_n$ y converge simplement et que $\sum u_n'$ y converge normalement. La somme est alors $C^1$ et $(\sum u_n)'=\sum u_n'$.

La série de Riemann $\sum n^{-a}$ converge ssi $a>1$ ; comparaison : $\ln n=o(n^{\alpha})$ pour tout $\alpha>0$ ; pour $g\ge0$ décroissante, $\sum_{n\ge2}g(n)\le\int_1^{+\infty}g(t)\,\mathrm{d}t\le\sum_{n\ge1}g(n)$.

### Q9
> [!INDICATION]
> C'est une série de Bertrand : choisir un exposant intermédiaire $\alpha$ strictement entre 1 et a, et utiliser que $\ln n$ est négligeable devant toute puissance positive de n.

#### Solution
Soit $a>1$ et posons $\alpha=\frac{a+1}{2}$, de sorte que $1<\alpha<a$. Par croissances comparées, $\ln n=o\bigl(n^{a-\alpha}\bigr)$ en $+\infty$ : il existe $N$ tel que, pour $n\ge N$, $\ln n\le n^{a-\alpha}$, d'où

$$0\le\frac{\ln n}{n^a}\le\frac{1}{n^{\alpha}}$$

Comme $\alpha>1$, la série de Riemann $\sum\frac{1}{n^{\alpha}}$ converge : par comparaison de séries à termes positifs, $\sum_{n\ge 1}\frac{\ln n}{n^a}$ **converge**.

### Q10
> [!INDICATION]
> Se placer sur une demi-droite $[a,+\infty[$ avec $a>1$. Les séries $\sum f_n$ et $\sum f_n'$ y convergent-elles normalement ? Utiliser Q9.

> [!INDICATION]
> Conclure par le théorème de dérivation terme à terme sur chaque $[a,+\infty[$, puis sur $]1,+\infty[$ ; le signe de $\zeta'$ donne la monotonie.

#### Solution
Soit $a>1$. Sur $[a,+\infty[$ : $|f_n(x)|=n^{-x}\le n^{-a}$ et $\sum n^{-a}$ converge (Riemann, $a>1$), donc $\sum f_n$ **converge normalement** sur $[a,+\infty[$. Chaque $f_n$ est $C^1$, avec $f_n'(x)=-\ln(n)\,n^{-x}$, et sur $[a,+\infty[$ :

$$|f_n'(x)|\le\frac{\ln n}{n^a}$$

D'après Q9, $\sum\frac{\ln n}{n^a}$ converge : la série $\sum f_n'$ converge normalement sur $[a,+\infty[$. Par le théorème de dérivation terme à terme, $\zeta=\sum f_n$ est de classe $C^1$ sur $[a,+\infty[$ et

$$\zeta'(x)=\sum_{n=1}^{+\infty}f_n'(x)=-\sum_{n=1}^{+\infty}\frac{\ln n}{n^x}$$

Ceci valant pour tout $a>1$, $\zeta$ est $C^1$ sur $]1,+\infty[$. De plus, pour $x>1$, tous les termes de la série donnant $\zeta'(x)$ sont négatifs (nul pour $n=1$, strictement négatifs pour $n\ge 2$) :

$$\zeta'(x)<0$$

Ainsi, $\zeta$ est strictement décroissante (donc décroissante) sur $]1,+\infty[$.

> [!METHODE]
> Pour établir que $\zeta$ est de classe $C^1$, on applique le théorème de dérivation terme à terme sur chaque demi-droite $[a,+\infty[$ avec $a>1$. Tout $x>1$ est intérieur à l'une d'elles, car on peut choisir $1<a<x$.

### Q11
> [!INDICATION]
> Chaque somme partielle est bornée sur $]1,+\infty[$. Si la convergence était uniforme, que pourrait-on en déduire pour $\zeta$ ?

> [!INDICATION]
> Minorer $\zeta(x)$ par une intégrale (comparer la série à $\int_1^{+\infty}t^{-x}\,\mathrm{d}t$) pour voir que $\zeta(x)\to+\infty$ quand $x\to1^+$.

#### Solution
**Non.** Raisonnons par l'absurde : si $\sum f_n$ convergeait uniformément sur $]1,+\infty[$, il existerait un rang $N$ tel que $\sup_{x>1}\bigl|\zeta(x)-\sum_{n=1}^{N}n^{-x}\bigr|\le 1$. Or $t\mapsto t^{-x}$ étant décroissante, pour $x>1$ :

$$\zeta(x)=\sum_{n=1}^{+\infty}\frac{1}{n^x}\ge\int_1^{+\infty}\frac{\mathrm{d}t}{t^x}=\frac{1}{x-1}$$

tandis que $\sum_{n=1}^{N}n^{-x}\le N$ ; donc $\zeta(x)-\sum_{n=1}^{N}n^{-x}\ge\frac{1}{x-1}-N\to+\infty$ quand $x\to 1^+$, contradiction. La convergence n'est **pas uniforme** sur $]1,+\infty[$ (elle l'est sur tout $[a,+\infty[$ avec $a>1$, cf. Q10).

> [!PIEGE]
> Ne pas confondre : convergence normale sur chaque $[a,+\infty[$ (vraie, Q10) et convergence uniforme sur $]1,+\infty[$ (fausse, Q11). La borne $\sup_{x>1}n^{-x}=\frac1n\to0$ ne suffit pas (condition nécessaire seulement).

### Q12
> [!INDICATION]
> Encadrer $\zeta(x)$ par $1$ et $1+$ une intégrale, par comparaison série/intégrale ; conclure par encadrement quand $x\to+\infty$.

#### Solution
Pour $x>1$, par décroissance de $t\mapsto t^{-x}$ : $\sum_{n=2}^{+\infty}n^{-x}\le\int_1^{+\infty}t^{-x}\,\mathrm{d}t=\frac{1}{x-1}$, donc

$$1\le\zeta(x)\le 1+\frac{1}{x-1}$$

Par encadrement, quand $x\to+\infty$ :

$$\boxed{\lim_{x\to+\infty}\zeta(x)=1}$$

> [!METHODE]
> Limite en $+\infty$ d'une série de fonctions : encadrer la queue $\sum_{n\ge2}n^{-x}$ par l'intégrale $\int_1^{+\infty}t^{-x}\,\mathrm{d}t=\frac{1}{x-1}$, qui tend vers $0$.

### Q13
> [!INDICATION]
> Calculer $I(x)$ explicitement, puis encadrer chaque $n^{-x}$ ($n\ge2$) par les intégrales sur $[n-1,n]$ et $[n,n+1]$ ; sommer.

> [!INDICATION]
> De $I(x)\le\zeta(x)\le I(x)+1$ avec $I(x)=\frac{1}{x-1}$, déduire l'équivalent en $1^+$ en multipliant par $x-1$.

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

> [!METHODE]
> Comparaison série/intégrale pour une fonction positive décroissante : $\int_{n}^{n+1}g\le g(n)\le\int_{n-1}^{n}g$ ; c'est l'outil standard pour encadrer $\zeta$ (Q11, Q12, Q13) et obtenir l'équivalent en $1^+$.

### Q14
> [!INDICATION]
> Montrer d'abord la sommabilité de la famille double par le théorème de Tonelli pour les séries à termes positifs (la sommer « par lignes puis par colonnes »).

> [!INDICATION]
> Pour la somme, utiliser la partition $A=\bigcup_{n\ge1}A_n$ avec $A_n=\{(a,b)\in A:ab=n\}$ (regroupement licite car la famille est sommable) et compter $\mathrm{Card}(A_n)$.

#### Solution
Soit $x>1$. La famille $\bigl((ab)^{-x}\bigr)_{(a,b)\in A}$ est à termes positifs ; par le théorème de Tonelli pour les séries :

$$\sum_{(a,b)\in A}\frac{1}{(ab)^x}=\sum_{a=1}^{+\infty}\frac{1}{a^x}\sum_{b=1}^{+\infty}\frac{1}{b^x}=\zeta(x)^2<+\infty$$

La famille est donc **sommable, de somme $\zeta(x)^2$**. Les $A_n=\{(a,b)\in A:ab=n\}$ forment une partition de $A$ (réunion disjointe $\bigcup_{n\ge 1}A_n=A$) et $\mathrm{Card}(A_n)=d_n$ (à $a\mid n$ fixé, $b=n/a$ est déterminé). Par regroupement des termes d'une famille sommable :

$$\zeta(x)^2=\sum_{n=1}^{+\infty}\sum_{(a,b)\in A_n}\frac{1}{n^x}=\sum_{n=1}^{+\infty}\frac{d_n}{n^x}$$

$$\boxed{\zeta(x)^2=\sum_{n=1}^{+\infty}\frac{d_n}{n^x}}$$

> [!METHODE]
> Pour cette famille positive, établir d'abord la sommabilité en sommant par lignes, puis regrouper les termes par paquets $ab=n$. Dans le produit de Cauchy, les paquets sont définis par $a+b=n$.

#### Compléments de cours — Partie II (séries de fonctions, familles sommables)

**Convergence normale et uniforme.** $\sum u_n$ converge normalement sur $I$ si $\sum\|u_n\|_{\infty,I}$ converge ; cela entraîne la convergence uniforme. Si les $u_n$ sont continues, la somme est alors continue. Si les $u_n$ sont de classe $C^1$ sur l'intervalle $I$ et que la série des dérivées converge aussi normalement, on peut dériver terme à terme (Q10).

En Q11, la convergence sur $]1,+\infty[$ n'est même pas uniforme. Pour tout $N$ fixé, le reste $\sum_{n>N}n^{-x}$ est minoré par $\frac{1}{x-1}-N$, qui tend vers $+\infty$ en $1^+$.

**Comportement de $\zeta$.** Décroissante, $C^1$, $\zeta'(x)=-\sum\frac{\ln n}{n^x}$ (Q10) ; $\zeta(x)\to 1$ en $+\infty$ (Q12) ; $\zeta(x)\sim\frac{1}{x-1}$ en $1^+$ (Q13), par l'encadrement série/intégrale $\frac{1}{x-1}\le\zeta(x)\le\frac{1}{x-1}+1$.

**Familles sommables (rappels).** Une famille $(u_i)_{i\in I}$ de réels positifs est sommable ssi les sommes sur les parties finies sont majorées ; alors toute sommation par paquets (partition de $I$) donne la même somme (Tonelli discret, Q14). Ici $\sum_{(a,b)}(ab)^{-x}=\zeta(x)^2$, et le paquet $ab=n$ compte $d_n$ fois le terme $n^{-x}$.

## Problème — Partie III : produit eulérien

$s>1$ fixé ; $X$ variable aléatoire à valeurs dans $\mathbb{N}^*$ telle que $P(X=k)=\frac{1}{\zeta(s)\,k^s}$ pour tout $k\ge 1$ (loi licite car $\sum_k k^{-s}=\zeta(s)$). **Rappel de cours** : $a\mid b$ signifie $b=ac$ avec $c\in\mathbb{Z}$ ; lemme de Gauss : si $u\mid vk$ et $\gcd(u,v)=1$ alors $u\mid k$ ; deux événements sont indépendants si $P(A\cap B)=P(A)P(B)$, et des événements sont mutuellement indépendants si cette égalité vaut pour l'intersection de toute sous-famille ; continuité décroissante : si $B_{n+1}\subset B_n$ alors $P(\bigcap_n B_n)=\lim_n P(B_n)$.

### Q15
> [!INDICATION]
> L'événement $\{X\in a\mathbb{N}^*\}$ est la réunion disjointe des $\{X=am\}$, $m\ge1$ ; sommer les probabilités (série à termes positifs).

> [!INDICATION]
> Faire sortir $a^{-s}$ et reconnaître la somme $\sum m^{-s}=\zeta(s)$.

#### Solution
L'application $m\mapsto am$ est une bijection de $\mathbb{N}^*$ sur $a\mathbb{N}^*$, donc (série à termes positifs) :

$$P(X\in a\mathbb{N}^*)=\sum_{m=1}^{+\infty}P(X=am)=\sum_{m=1}^{+\infty}\frac{1}{\zeta(s)\,a^s m^s}$$

$$P(X\in a\mathbb{N}^*)=\frac{1}{a^s}\cdot\frac{1}{\zeta(s)}\sum_{m=1}^{+\infty}\frac{1}{m^s}=\frac{1}{a^s}$$

$$\boxed{P(X\in a\mathbb{N}^*)=\frac{1}{a^s}}$$

### Q16
> [!INDICATION]
> Commencer par le lemme : si $u\mid N$, $v\mid N$ et $\gcd(u,v)=1$, alors $uv\mid N$ (utiliser le lemme de Gauss).

> [!INDICATION]
> Appliquer l'hypothèse de récurrence à $a_1,\dots,a_{n-1}$. Vérifier que $P=a_1\cdots a_{n-1}$ est premier avec $a_n$, puis conclure avec le lemme. Pour tester si un PGCD global égal à $1$ suffit, chercher un multiple commun de $6$, $10$ et $15$ inférieur à leur produit.

#### Solution
**Lemme.** Si $u\mid N$, $v\mid N$ et $\gcd(u,v)=1$, alors $uv\mid N$ : en effet $N=uk$ avec $v\mid uk$ et $\gcd(v,u)=1$, donc $v\mid k$ (lemme de Gauss), d'où $N=uv\ell$.

Montrons par récurrence sur $n$ que, pour $a_1,\dots,a_n$ deux à deux premiers entre eux et $N\in\mathbb{N}^*$ :

$$(a_1\mid N,\ \dots,\ a_n\mid N)\Longleftrightarrow a_1a_2\cdots a_n\mid N$$

- Initialisation ($n=1$) : évident.
- Hérédité : supposons la propriété vraie au rang $n-1$, avec $n\ge 2$. Si $a_1\cdots a_n\mid N$, alors chaque $a_i\mid N$ (car $a_i\mid a_1\cdots a_n$). Réciproquement, si $a_i\mid N$ pour tout $i$, l'hypothèse de récurrence appliquée à $a_1,\dots,a_{n-1}$ (toujours deux à deux premiers entre eux) donne $P:=a_1\cdots a_{n-1}\mid N$ ; de plus $\gcd(P,a_n)=1$ (un diviseur premier commun à $P$ et à $a_n$ diviserait l'un des $a_i$, $i\le n-1$, et $a_n$, ce qui contredit la coprimalité deux à deux) ; le lemme donne alors $P\,a_n\mid N$.

**Le résultat ne persiste pas** si les entiers sont seulement premiers dans leur ensemble : contre-exemple avec $a_1=6$, $a_2=10$, $a_3=15$ (on a bien $\gcd(6,10,15)=1$) et $N=30$ : $6\mid 30$, $10\mid 30$, $15\mid 30$, mais $6\cdot 10\cdot 15=900\nmid 30$.

> [!PIEGE]
> « Premiers entre eux deux à deux » est strictement plus fort que « pgcd de la famille égal à 1 » dès qu'il y a au moins 3 entiers : c'est exactement ce que montre le contre-exemple 6, 10, 15.

### Q17
> [!INDICATION]
> Pour une sous-famille $(b_1,\dots,b_r)$, réécrire $\bigcap_j\{X\in b_j\mathbb{N}^*\}$ comme un seul événement de divisibilité grâce à Q16 appliqué à $N=X(\omega)$.

> [!INDICATION]
> Conclure avec Q15 : la probabilité de l'intersection se factorise, ce qui est exactement la définition de l'indépendance mutuelle.

#### Solution
Soit $(b_1,\dots,b_r)$ une sous-famille de $(a_1,\dots,a_n)$ ; les $b_j$ sont encore deux à deux premiers entre eux. En appliquant Q16 à $N=X(\omega)$ :

$$\bigcap_{j=1}^{r}[X\in b_j\mathbb{N}^*]=\bigl[X\in(b_1b_2\cdots b_r)\,\mathbb{N}^*\bigr]$$

donc, avec Q15 :

$$P\Bigl(\bigcap_{j=1}^{r}[X\in b_j\mathbb{N}^*]\Bigr)=\frac{1}{(b_1\cdots b_r)^s}=\prod_{j=1}^{r}\frac{1}{b_j^s}=\prod_{j=1}^{r}P(X\in b_j\mathbb{N}^*)$$

Cette égalité valant pour toute sous-famille $(b_1,\dots,b_r)$, les événements $[X\in a_1\mathbb{N}^*],\dots,[X\in a_n\mathbb{N}^*]$ sont **mutuellement indépendants**.

### Q18
> [!INDICATION]
> $B_n$ est l'intersection des complémentaires des $[X\in p_k\mathbb{N}^*]$ ; les $p_k$ sont deux à deux premiers entre eux : appliquer Q17, puis la stabilité de l'indépendance par passage aux complémentaires.

#### Solution
$B_n=\bigcap_{k=1}^{n}[X\notin p_k\mathbb{N}^*]$ (« $X$ n'est divisible par aucun des $p_1,\dots,p_n$ »). Les $p_k$ étant deux à deux premiers entre eux, les événements $[X\in p_k\mathbb{N}^*]$ sont mutuellement indépendants (Q17) ; leurs complémentaires $[X\notin p_k\mathbb{N}^*]$ le sont donc aussi, et :

$$P(B_n)=\prod_{k=1}^{n}\Bigl(1-P(X\in p_k\mathbb{N}^*)\Bigr)=\prod_{k=1}^{n}\Bigl(1-\frac{1}{p_k^s}\Bigr)$$

> [!METHODE]
> Indépendance mutuelle : elle se teste sur toutes les sous-familles ; ici elle vient « gratuitement » de Q16 + Q17, et elle passe aux complémentaires, d'où le produit de Q18.

### Q19
> [!INDICATION]
> Que vaut $X(\omega)$ si $\omega$ est dans tous les $B_n$ ? (un entier sans aucun diviseur premier) ; identifier alors $\bigcap_n B_n$ à un événement simple.

> [!INDICATION]
> $(B_n)$ est décroissante : appliquer la continuité décroissante de $P$, puis Q18 et $P(X=1)=\frac{1}{\zeta(s)}$ ; inverser pour obtenir le produit eulérien.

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
> [!INDICATION]
> Pour étudier la convergence de $(u_n)$, passer au logarithme et utiliser $-\ln(1-x)\sim x$ quand $x\to 0^+$ avec l'hypothèse de convergence de $\sum 1/p_k$.

> [!INDICATION]
> Comparer, pour $s>1$, chaque facteur $\frac{1}{1-p_k^{-s}}$ à $\frac{1}{1-1/p_k}$ (penser que $p_k^{-s}\le p_k^{-1}$) : on obtient $\zeta(s)\le\ell$ pour tout $s>1$ grâce à Q19. Conclure par l'absurde avec l'équivalent de Q13 en $1^+$.

#### Solution
Raisonnons par l'absurde en supposant la série $\sum_p\frac{1}{p}$ convergente. Comme $\frac{1}{p_k}\to 0$, on a

$$-\ln\left(1-\frac{1}{p_k}\right)\underset{k\to+\infty}{\sim}\frac{1}{p_k}.$$

Par équivalence de termes positifs, la série $\sum_k\bigl[-\ln(1-1/p_k)\bigr]$ converge. Donc $\ln u_n=\sum_{k=1}^{n}\ln\frac{1}{1-1/p_k}$ admet une limite finie $L\in\mathbb{R}$, et

$$u_n=\prod_{k=1}^{n}\frac{1}{1-\frac{1}{p_k}}\xrightarrow[n\to+\infty]{}\ell:=e^{L}>0$$

Soit $s>1$. Pour tout $k$, $p_k^s\ge p_k$ donc $\frac{1}{p_k^s}\le\frac{1}{p_k}$, d'où $1-\frac{1}{p_k^s}\ge 1-\frac{1}{p_k}$ et, pour tout $n$ :

$$\prod_{k=1}^{n}\frac{1}{1-\frac{1}{p_k^s}}\le u_n$$

En passant à la limite ($n\to+\infty$) et avec Q19 : $\zeta(s)\le\ell$ pour tout $s>1$. Mais d'après Q13, $\zeta(s)\ge\frac{1}{s-1}\to+\infty$ quand $s\to 1^+$, ce qui contredit $\zeta(s)\le\ell$ pour tout $s>1$.

$$\boxed{\text{La série }\sum_{p\text{ premier}}\frac{1}{p}\text{ diverge.}}$$

> [!METHODE]
> Divergence de $\sum 1/p$ (Euler, version probabiliste) : si la série convergeait, le produit $\prod(1-1/p)^{-1}$ convergerait vers un réel $\ell$ qui majore $\zeta(s)$ pour **tout** $s>1$ ; mais $\zeta(s)\sim\frac{1}{s-1}\to+\infty$ en $1^+$ (Q13), contradiction. L'argument clé est l'inégalité de sens $p_k^{-s}\le p_k^{-1}$.

#### Compléments de cours — Partie III (probabilités et produit eulérien)

**La loi de X.** $P(X=k)=\frac{1}{\zeta(s)k^s}$ définit une loi sur $\mathbb{N}^*$. L'événement $\{X\in a\mathbb{N}^*\}$ (« $X$ est un multiple de $a$ ») a pour probabilité $a^{-s}$ (Q15) : X « tombe » sur les multiples de $a$ avec probabilité $a^{-s}$, ce qui mime la répartition des entiers selon leurs diviseurs premiers.

**Divisibilité et indépendance.** Pour des entiers deux à deux premiers entre eux, « divisible par chacun » équivaut à « divisible par le produit » (lemme de Gauss + récurrence, Q16) ; appliqué à $N=X(\omega)$, cela transforme une intersection d'événements de divisibilité en un seul, et donne l'indépendance mutuelle des $[X\in a_i\mathbb{N}^*]$ (Q17). D'où $P(B_n)=\prod_{k=1}^n(1-p_k^{-s})$ (Q18) et, par continuité décroissante sur $\bigcap_n B_n=[X=1]$, le produit eulérien $\zeta(s)=\prod_p(1-p^{-s})^{-1}$ (Q19).

**Divergence de $\sum 1/p$.** Par l'absurde (Q20) : convergence de $\sum 1/p$ $\Rightarrow$ $u_n=\prod_{k\le n}(1-1/p_k)^{-1}\to\ell\in\mathbb{R}$ (car $-\ln(1-1/p_k)\sim 1/p_k$) et $\zeta(s)\le\ell$ pour tout $s>1$ ; contredit par $\zeta(s)\ge\frac{1}{s-1}\to+\infty$ en $1^+$.

## Bilan

**Méthodes à retenir** :

- **Intégrales impropres** : intégration par parties sur $[\varepsilon,1]$ puis limite (bord $\varepsilon^{m}\ln\varepsilon\to0$ pour $m>0$) ; sommation sous l'intégrale par **convergence dominée** en majorant les sommes partielles positives par la somme intégrable (Q1–Q2) ; $I_k=-\frac{1}{(2k+1)^2}$ et $\int_0^1\frac{\ln t}{t^2-1}\,\mathrm{d}t=\frac{\pi^2}{8}$.
- **Concavité et AM-GM** : $\ln''<0$ puis Jensen ; extremum global de $f(x,y)=x+y+\frac{1}{xy}$ : point critique unique $(1,1)$, minimum global $3$ par AM-GM, pas de maximum (Q3–Q4).
- **Python** : coût en multiplications d'une boucle ; `//` entier exact contre `/` flottant ; $\binom{n}{p}=\frac{n(n-1)\cdots(n-p+1)}{p!}$ (coût $2p$) et relation $\binom{n}{p}=\frac{n}{p}\binom{n-1}{p-1}$ pour `binom_rec` ; calcul des $b_m$ par $\sum_{k=0}^{m}\binom{m+1}{k}b_k=0$ en flottants (Q5–Q8).
- **Séries de fonctions** : convergence normale sur chaque $[a,+\infty[$, $C^1$ de $\zeta$ avec $\zeta'(x)=-\sum\frac{\ln n}{n^x}<0$ ; **pas** de convergence uniforme sur $]1,+\infty[$ ; $\zeta(x)\to1$ en $+\infty$ ; encadrement série/intégrale $\frac{1}{x-1}\le\zeta(x)\le\frac{1}{x-1}+1$ d'où $\zeta(x)\sim\frac{1}{x-1}$ en $1^+$ (Q9–Q13) ; $\zeta(x)^2=\sum\frac{d_n}{n^x}$ par Tonelli discret et paquets $ab=n$ (Q14).
- **Probabilités et arithmétique** : $P(X\in a\mathbb{N}^*)=a^{-s}$ ; lemme de Gauss + récurrence pour la divisibilité par un produit (contre-exemple 6, 10, 15 si pgcd global seul = 1) ; indépendance mutuelle ; $P(B_n)=\prod_{k=1}^n(1-p_k^{-s})$ ; continuité décroissante sur $\bigcap B_n=[X=1]$ donnant le produit eulérien ; divergence de $\sum 1/p$ par l'absurde avec $\zeta(s)\ge\frac{1}{s-1}$ (Q15–Q20).

**Pré-requis à revoir** : intégration par parties et convergence dominée ; Jensen et extremums de fonctions de deux variables ; convergence normale et théorèmes de régularité des séries de fonctions ; comparaison série/intégrale ; familles sommables et Tonelli discret ; indépendance d'événements, continuité de la probabilité ; lemme de Gauss ; bases de Python (`int`/`float`, récursivité).

**Questions classiques transposables** : Q1 (intégrales de la forme $\int_0^1 t^\alpha\ln t\,\mathrm{d}t$ pour $\alpha>-1$), Q2 ($\int_0^1\frac{\ln t}{t^2-1}\,\mathrm{d}t$), Q3–Q4 (AM-GM et extremum de $x+y+1/(xy)$), Q6–Q8 (coût d'algorithmes, `//` vs `/`, Bernoulli en Python), Q10–Q13 (régularité et équivalents de $\zeta$ — grands classiques), Q14 ($\zeta^2$ et les diviseurs), Q16 (lemme de Gauss), Q19–Q20 (produit eulérien et divergence de $\sum 1/p$).

**Limites** : l'énoncé ne comporte aucune figure, donc aucune question ne dépend d'une image illisible ; quelques notations de la source extraite ont été restituées par le contexte (voir la revue) ; aucun résultat numérique non donné par l'énoncé n'a été inventé.
