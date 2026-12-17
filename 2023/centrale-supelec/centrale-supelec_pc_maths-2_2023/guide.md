# Centrale-Supélec PC — Maths 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d5e62c0344f6460ff1da9d02684ed8ab8b9d12e6#diff-90ffadaf5e65fc34a665421e57018d0438bca313a7d3842c9ee2fbe6aed5a417) |

## Présentation du sujet

Comment calculer une somme dont le terme général contient une puissance $n^k$, deux coefficients binomiaux, ou la probabilité d'un *premier* équilibre ? Ce sujet de quatre heures, calculatrice autorisée, fait travailler trois façons de réorganiser un calcul.

- **I — Utilisation de séries entières (Q1–Q19).** On change de base dans un espace de polynômes pour sommer $\sum n^kx^n$. On utilise ensuite un produit de séries pour obtenir une identité binomiale. Deux questions demandent de traduire des formules en Python.
- **II — Étude de sommes doubles (Q20–Q29).** Sommer par lignes ou par colonnes peut simplifier le calcul, mais il faut justifier le changement d'ordre. Deux contre-exemples montrent précisément ce que l'on perd sans sommabilité.
- **III — Probabilités (Q30–Q41).** Une loi de Poisson dont le paramètre est aléatoire fait réapparaître les fonctions de I.B. Dans le jeu de pile ou face, la décomposition selon le premier équilibre donne une convolution, que résout l'identité de I.C.

**Organisation possible.** Consacrer 1 h 40 à la partie I, 45 min à la partie II, 1 h 15 à la partie III et garder 20 min de relecture. Les Q1–Q8, les sommes géométriques de Q24–Q27 et la loi conjointe de Q30 sont des points d'entrée accessibles. La symétrie de Q14 n'est pas nécessaire à I.C : en cas de blocage, on peut avancer. En revanche, il est utile de garder à portée de main les formules (I.2) et (I.3) pour les dernières questions.

## Partie I — Utilisation de séries entières

À l'intérieur de l'intervalle de convergence, on peut dériver ou intégrer une série entière terme à terme. La difficulté est de choisir l'opération qui produit le bon coefficient **sans perdre le bon exposant**.

**I.A – Une première formule**

### Q1
> [!INDICATION]
> Reconnaître la série à raison constante. Distinguer son rayon de convergence de l'intervalle sur lequel on écrit sa somme.

#### Solution

C'est la série géométrique. Son **rayon est $1$** et, pour $-1<x<1$,

$$\boxed{\sum_{n=0}^{\infty}x^n=\frac{1}{1-x}}.$$

### Q2
> [!INDICATION]
> Quelle opération sur $x^n$ fait apparaître le facteur $n$ ? Corriger ensuite le décalage du degré.

#### Solution

La dérivation de la série géométrique donne, pour $|x|<1$,

$$\sum_{n=1}^{\infty}nx^{n-1}=\frac{1}{(1-x)^2}.$$

La série dérivée a le même rayon que la série initiale. La multiplier par $x$ décale seulement les puissances et ne change pas ce rayon ; le terme d'indice zéro de la série demandée est nul. Ainsi **$R=1$** et

$$\boxed{\sum_{n=0}^{\infty}nx^n=\frac{x}{(1-x)^2}}.$$

> [!METHODE]
> L'opération $f\mapsto xf'$ multiplie le coefficient de rang $n$ par $n$ en conservant la puissance $x^n$. Elle servira de nouveau en Q11.

### Q3
> [!INDICATION]
> Écrire le coefficient binomial comme un produit de $k$ entiers consécutifs divisé par une factorielle.

> [!INDICATION]
> Examiner l'effet de $k$ dérivations sur un monôme de la série géométrique, y compris lorsque son degré est inférieur à $k$.

#### Solution

Pour $n\ge k$, la dérivée d'ordre $k$ de $x^n$ a pour coefficient $n!/(n-k)!$ et pour exposant $n-k$. Pour $n<k$, elle est nulle. En dérivant la somme de Q1 autant de fois, il vient

$$\sum_{n=k}^{\infty}\frac{n!}{(n-k)!}x^{n-k}
=\frac{k!}{(1-x)^{k+1}}.$$

La multiplication par $x^k/k!$ fait apparaître les coefficients binomiaux et restaure les puissances. Comme $\binom nk=0$ pour $n<k$, on peut repartir de $n=0$ :

$$\boxed{\sum_{n=0}^{\infty}\binom nk x^n=\frac{x^k}{(1-x)^{k+1}}\qquad(|x|<1)}.$$

Le **rayon vaut exactement $1$** : les dérivations successives le conservent et le décalage fixe des puissances aussi. Pour $k=0$, le calcul se réduit à Q1. On désignera cette identité par (I.1).

**I.B – Utilisation d'une famille de polynômes**

### Q4
> [!INDICATION]
> Fixer $k$ avant de faire tendre $n$ vers l'infini. Comparer deux coefficients de rangs consécutifs non nuls.

#### Solution

Pour $n\ge1$, le rapport $(n+1)^k/n^k$ tend vers $1$. Pour $x\ne0$, le rapport en valeur absolue des termes consécutifs de $\sum n^k x^n$ tend donc vers $|x|$. Il y a convergence absolue pour $|x|<1$ et divergence pour $|x|>1$. En $x=0$, la série se réduit à son terme constant. Ainsi **$f_k$ est définie sur $]-1,1[$**. Au rang $k=0$, on évalue le polynôme constant $X^0=1$ : le terme constant de $f_0$ vaut $1$.

### Q5
> [!INDICATION]
> Dans une combinaison linéaire des $H_j$, quel polynôme peut fournir le terme de plus haut degré ?

#### Solution

Le produit dans $H_j$ comporte $j$ facteurs unitaires de degré un. Son degré est donc $j$ et son coefficient dominant est $1/j!$, ce qui reste exact pour $H_0=1$. Dans une relation linéaire nulle, un coefficient non nul d'indice maximal donnerait un terme dominant non nul : c'est impossible. La famille est donc libre.

Il y a $k+1$ polynômes, autant que la dimension de $\mathbb R_k[X]$. **La famille est une base** ; en particulier, il existe un unique vecteur de coordonnées $(\alpha_{k,0},\ldots,\alpha_{k,k})$ tel que

$$X^k=\sum_{j=0}^k\alpha_{k,j}H_j.$$

### Q6
> [!INDICATION]
> Pour la première coordonnée, chercher une valeur commune d'annulation des $H_j$ non constants. Pour la dernière, revenir aux termes dominants.

#### Solution

Tous les $H_j$ d'indice strictement positif contiennent le facteur $X$. En évaluant la décomposition en zéro, il ne reste donc que $\alpha_{k,0}H_0(0)$. La valeur de $X^k$ en zéro est $0$ pour $k\ge1$, mais $1$ pour $k=0$. Ainsi **$\alpha_{k,0}=0$ pour $k\ge1$ et $\alpha_{0,0}=1$**.

Au degré $k$, seul $\alpha_{k,k}H_k$ contribue. Son coefficient dominant doit être celui de $X^k$, soit $1$, donc

$$\boxed{\alpha_{k,k}=k!}.$$

### Q7
> [!INDICATION]
> Évaluer l'identité polynomiale de Q5 en un entier. Repérer à partir de quel indice les termes s'annulent.

> [!INDICATION]
> Pour isoler la coordonnée d'indice $j$, choisir l'entier d'évaluation de sorte que le coefficient qui la multiplie soit $1$.

#### Solution

Pour $0\le i\le j$, la définition de $H_i$ donne $H_i(j)=j!/(i!(j-i)!)$. Pour $i>j$, un facteur du produit est $j-j$. On a donc $H_i(j)=\binom ji$ dans tous les cas. La décomposition évaluée en $j$, pour $1\le j\le k$, s'écrit

$$j^k=\sum_{i=0}^j\binom ji\alpha_{k,i}.$$

Le dernier coefficient binomial vaut $1$. On en déduit

$$\boxed{\alpha_{k,j}=j^k-\sum_{i=0}^{j-1}\binom ji\alpha_{k,i}}.$$

> [!METHODE]
> Ici, les évaluations successives en $0,1,\ldots,k$ donnent un système triangulaire : chaque nouvelle équation n'introduit qu'une seule inconnue.

### Q8
> [!INDICATION]
> Pour un $k$ fixé, mémoriser une ligne de coefficients. Avant de calculer l'entrée d'indice $h$, quelles entrées de cette ligne faut-il déjà connaître ?

#### Solution

On suppose $0\le j\le k$. On initialise la liste avec le terme obtenu en Q6. Au début du tour d'indice `h`, les entrées `a[0]` à `a[h-1]` sont connues ; la somme de Q7 peut donc être calculée sans appel récursif.

```python
def alpha(k, j):
    if k == 0:
        a = [1]
    else:
        a = [0]
    for h in range(1, j + 1):
        somme = 0
        for i in range(0, h):
            somme = somme + binome(h, i) * a[i]
        a.append(h**k - somme)
    return a[j]
```

Si `j == 0`, la boucle est vide et la fonction renvoie bien l'initialisation, y compris pour `alpha(0, 0)`.

### Q9
> [!INDICATION]
> La formule (I.1) sait sommer des coefficients $\binom nj$, pas directement des $n^k$. Que devient Q5 évaluée en $n$ ?

> [!INDICATION]
> Une fois les fractions obtenues, choisir un dénominateur commun. Pour l'unicité, comparer deux numérateurs possibles.

#### Solution

Pour chaque entier $n$, on dispose de $n^k=\sum_{j=0}^k\alpha_{k,j}\binom nj$. Dans la série de $f_k$, cette somme sur $j$ est **finie** ; chaque série à $j$ fixé converge pour $|x|<1$ par (I.1). Ainsi,

$$\begin{aligned}
f_k(x)&=\sum_{j=0}^k\alpha_{k,j}\sum_{n=0}^{\infty}\binom nj x^n\\
&=\sum_{j=0}^k\alpha_{k,j}\frac{x^j}{(1-x)^{j+1}}.
\end{aligned}$$

Pour passer du dénominateur d'indice $j$ à $(1-x)^{k+1}$, on multiplie le numérateur par $(1-x)^{k-j}$. Cela donne $f_k(x)=P_k(x)/(1-x)^{k+1}$ avec

$$\boxed{P_k=\sum_{j=0}^k\alpha_{k,j}X^j(1-X)^{k-j}}.$$

Si deux polynômes conviennent, on multiplie l'égalité des fractions par le dénominateur, non nul sur l'intervalle. Leur différence s'annule alors en une infinité de points, donc est le polynôme nul.

> [!METHODE]
> Un contrôle du numérateur consiste à l'évaluer en $1$ : dans la formule polynomiale, seul le terme $j=k$ subsiste et $P_k(1)=k!$. Ce contrôle n'utilise pas $f_k(1)$.

### Q10
> [!INDICATION]
> Développer seulement le facteur $(1-X)^{k-j}$. Pour un terme d'indice $h$ dans son développement, dans quelle case de la liste faut-il écrire ?

#### Solution

Par le binôme de Newton, le terme de degré $h$ dans $(1-X)^{k-j}$ a pour coefficient $(-1)^h\binom{k-j}{h}$. Dans $P_k$, il est multiplié par $\alpha_{k,j}X^j$. La case à mettre à jour est donc celle de degré $j+h$, et plusieurs valeurs de $j$ peuvent contribuer à la même case.

```python
def P(k):
    coeff = [0] * (k + 1)
    for j in range(0, k + 1):
        a = alpha(k, j)
        for h in range(0, k - j + 1):
            terme = a * binome(k - j, h)
            if h % 2 == 0:
                coeff[j + h] = coeff[j + h] + terme
            else:
                coeff[j + h] = coeff[j + h] - terme
    return coeff
```

La liste commence par le coefficient constant et se termine par celui de degré $k$. En particulier, `P(0)` renvoie `[1]`.

> [!PIEGE]
> Chaque mise à jour doit reprendre le coefficient déjà stocké. On ajoute la contribution si $h$ est pair et on la retranche si $h$ est impair.

### Q11
> [!INDICATION]
> Chercher une opération sur $f_k$ qui produise le nouveau facteur $n$ sans modifier l'exposant de $x$.

> [!INDICATION]
> Appliquer cette opération à la forme rationnelle de Q9 et réduire au dénominateur du rang suivant.

#### Solution

Dans l'intervalle de convergence, dériver $f_k$ puis multiplier par $x$ remplace $n^k$ par $n^{k+1}$. Ainsi $f_{k+1}(x)=xf_k'(x)$. Dérivons le produit de $P_k(x)$ par $(1-x)^{-k-1}$ :

$$f_k'(x)=\frac{P_k'(x)}{(1-x)^{k+1}}
+\frac{(k+1)P_k(x)}{(1-x)^{k+2}}.$$

La dérivée du second facteur porte un signe positif. Après multiplication par $x$ et réduction au même dénominateur, l'unicité de Q9 donne

$$\boxed{P_{k+1}=X(1-X)P_k'+(k+1)XP_k}.$$

### Q12
> [!INDICATION]
> Partir de $f_0$, puis calculer le numérateur au rang $1$ avant de passer aux deux rangs demandés.

#### Solution

La série $f_0$ est géométrique, d'où $P_0=1$. La relation de Q11 donne alors $P_1=X$. On en tire

$$\begin{aligned}
P_2&=X(1-X)\cdot1+2X\cdot X\\
&=\boxed{X+X^2}.
\end{aligned}$$

On a maintenant $P_2'=1+2X$, donc

$$\begin{aligned}
P_3&=X(1-X)(1+2X)+3X(X+X^2)\\
&=\boxed{X+4X^2+X^3}.
\end{aligned}$$

Par exemple, les coefficients de $P_3$ ont pour somme $6$, en accord avec $P_3(1)=3!$.

### Q13
> [!INDICATION]
> La relation de Q11 donne facilement un majorant du degré. Pour prouver que ce majorant est atteint, calculer le coefficient qui pourrait s'annuler.

#### Solution

Montrons par récurrence que $P_k$ est unitaire de degré $k$. C'est vrai pour $P_0=1$. Supposons-le au rang $k$. Dans Q11, aucun terme n'est de degré supérieur à $k+1$. Pour le coefficient de degré $k+1$ :

- $XP_k'$ ne contribue pas ;
- $-X^2P_k'$ contribue pour $-k$ ;
- $(k+1)XP_k$ contribue pour $k+1$.

Le coefficient recherché vaut donc $1$, y compris au passage de $k=0$ à $k=1$ où le terme dérivé est nul. **Le degré de $P_k$ est $k$ et son coefficient dominant est $1$.**

### Q14
> [!INDICATION]
> Introduire une fonction auxiliaire égale au membre de gauche. Plutôt que développer tous les coefficients, chercher la récurrence suivie par cette fonction.

> [!INDICATION]
> Utiliser Q11 en $1/x$ et faire apparaître la dérivée de la fonction auxiliaire. Choisir le premier rang en tenant compte de l'hypothèse $k\ge1$.

#### Solution

Posons $T_k(x)=x^{k+1}P_k(1/x)$ pour $x>0$. L'objectif est de montrer que cette transformation ne change pas $P_k$. Q11 est une identité **polynomiale** : on peut donc l'évaluer en $1/x$ même si $1/x>1$. Il vient

$$T_{k+1}(x)=x^k(x-1)P_k'(1/x)+(k+1)x^{k+1}P_k(1/x).$$

D'autre part, la dérivation du produit définissant $T_k$ donne

$$T_k'(x)=(k+1)x^kP_k(1/x)-x^{k-1}P_k'(1/x).$$

En multipliant cette dernière expression par $x(1-x)$, on retrouve exactement le terme en $P_k'(1/x)$ de $T_{k+1}$. Pour compléter le terme en $P_k(1/x)$, il faut ajouter $(k+1)xT_k(x)$. Ainsi

$$T_{k+1}(x)=x(1-x)T_k'(x)+(k+1)xT_k(x).$$

C'est la même relation que pour $P_{k+1}$. Au rang $1$, $T_1(x)=x^2(1/x)$ coïncide avec $P_1(x)=x$. La récurrence donne donc

$$\boxed{x^{k+1}P_k(1/x)=P_k(x)\qquad(k\ge1,\ 0<x<1)}.$$

> [!PIEGE]
> Il serait incorrect d'évaluer la **série** $f_k$ en $1/x$ pour $0<x<1$. C'est le passage préalable à une identité de polynômes qui autorise cette substitution.

### Q15
> [!INDICATION]
> Suivre un seul monôme de degré $j$ sous la substitution de Q14. Penser aussi au coefficient de degré $k+1$.

#### Solution

Écrivons $P_k(X)=\sum_{j=0}^k a_{k,j}X^j$. Dans le polynôme transformé, le terme $a_{k,j}X^j$ devient $a_{k,j}X^{k+1-j}$. Comme les deux polynômes coïncident sur $]0,1[$, ils ont les mêmes coefficients :

$$\boxed{a_{k,j}=a_{k,k+1-j}\qquad(0\le j\le k,\ k\ge1)}.$$

Pour $j=0$, le coefficient partenaire, de degré $k+1$, est nul puisque $\deg P_k=k$. Ce sont donc les coefficients des degrés **$1$ à $k$** qui se lisent indifféremment dans les deux sens ; pour $P_3$, on lit $1,4,1$.

**I.C – Une dernière formule**

### Q16
> [!INDICATION]
> Simplifier le quotient de deux coefficients binomiaux centraux consécutifs. Conserver la relation exacte autant que sa limite.

> [!INDICATION]
> Pour déterminer la somme, multiplier la relation entre coefficients par $x^n$ et sommer. Les facteurs linéaires en $n$ doivent faire apparaître une dérivée.

#### Solution

Notons $d_n=\binom{2n}{n}$. La formule factorielle donne

$$\frac{d_{n+1}}{d_n}=\frac{4n+2}{n+1}.$$

La limite du quotient étant $4$, le rayon est **$R=1/4$**. Posons $D(x)=\sum_{n\ge0}d_n x^n$ pour $|x|<R$. La série de terme $(n+1)d_{n+1}x^n$ a pour somme $D'(x)$ ; celle de terme $nd_nx^n$ a pour somme $xD'(x)$. En sommant la relation exacte, on a donc

$$(1-4x)D'(x)=2D(x).$$

Pour identifier $D$, on dérive le produit $\sqrt{1-4x}\,D(x)$. Sa dérivée a pour numérateur $(1-4x)D'(x)-2D(x)$ et est nulle. Le produit est constant, et vaut $d_0=1$ en zéro. Ainsi

$$\boxed{D(x)=\frac{1}{\sqrt{1-4x}}\qquad(|x|<1/4)}.$$

> [!METHODE]
> Un rapport de coefficients fournit parfois deux informations distinctes : sa limite donne le rayon, son expression exacte donne une équation pour la somme. La condition en zéro fixe la constante.

### Q17
> [!INDICATION]
> Quelle opération terme à terme introduit le diviseur $n+1$ ? Regarder quelle puissance de $x$ elle laisse.

#### Solution

L'intégration sur le segment d'extrémités $0$ et $x$ est permise pour $|x|<R$. Elle donne

$$\begin{aligned}
\sum_{n=0}^{\infty}\frac{d_n}{n+1}x^{n+1}
&=\int_0^x\frac{\mathrm dt}{\sqrt{1-4t}}\\
&=\frac{1-\sqrt{1-4x}}{2}.
\end{aligned}$$

La puissance obtenue est $x^{n+1}$ et non $x^n$. Pour $x\ne0$, on divise donc par $x$ :

$$\boxed{\sum_{n=0}^{\infty}\frac{d_n}{n+1}x^n=\frac{1-\sqrt{1-4x}}{2x}}.$$

C'est (I.2). La série elle-même est parfaitement définie en zéro : sa valeur y est $1$.

### Q18
> [!INDICATION]
> Dans la somme intérieure, les indices $k$ et $n-k$ s'additionnent en $n$. Reconnaître une opération sur deux séries.

#### Solution

Pour produire le terme demandé, on prend dans la série de Q17 le terme de degré $k$, et dans celle de Q16 le terme de degré $n-k$. Le coefficient de degré $n$ du produit est donc

$$\sum_{k=0}^n\frac{d_k}{k+1}d_{n-k}.$$

Les deux séries étant absolument convergentes pour $|x|<R$, le produit de Cauchy converge et sa somme est le produit des sommes. Pour $x\ne0$ dans cet intervalle,

$$\begin{aligned}
\sum_{n=0}^{\infty}\left(\sum_{k=0}^n\frac{d_kd_{n-k}}{k+1}\right)x^n
&=\frac{1-\sqrt{1-4x}}{2x}\frac{1}{\sqrt{1-4x}}\\
&=\boxed{\frac{1}{2x}\left(\frac{1}{\sqrt{1-4x}}-1\right)}.
\end{aligned}$$

### Q19
> [!INDICATION]
> Développer maintenant le membre de droite de Q18. Quel effet ont la soustraction de $1$ puis la division par $x$ sur les coefficients ?

#### Solution

La soustraction de $1$ élimine exactement le terme de degré zéro de $D$. Après division par $2x$, le terme qui était de degré $n+1$ devient celui de degré $n$ :

$$\frac{D(x)-1}{2x}=\frac12\sum_{n=0}^{\infty}d_{n+1}x^n.$$

Cette dernière série entière prolonge le quotient en zéro. Les deux développements donnés par Q18 sont donc égaux sur $]-R,R[$, en zéro par continuité. En identifiant leurs coefficients de même degré, on obtient, pour tout $n\ge0$,

$$\boxed{\sum_{k=0}^{n}\frac{1}{k+1}\binom{2k}{k}\binom{2n-2k}{n-k}
=\frac12\binom{2n+2}{n+1}}.$$

> [!METHODE]
> L'identité (I.3) ne dépend plus de $x$ : celui-ci a servi à coder tous les rangs dans une même fonction. Au rang $0$, les deux membres valent bien $1$, ce qui contrôle le décalage d'indice.

## Partie II — Étude de sommes doubles

**Rappel de cours.** Pour une famille positive, on peut changer l'ordre de sommation avant même de savoir si le résultat est fini. Pour une famille de signes quelconques, une somme itérée de **valeurs absolues** finie suffit à garantir la permutation. Les Q24–Q29 expliquent pourquoi l'existence de sommes par lignes ne remplace pas cette hypothèse.

**II.A – Applications**

**II.A.1) Une première application**

### Q20
> [!INDICATION]
> Traiter séparément la convergence de la série extérieure et le développement, à $n$ fixé, du facteur contenant le dénominateur.

> [!INDICATION]
> Chercher un minorant strictement positif du module du dénominateur, indépendant de $n$.

#### Solution

Soit $r=|x|<1$. Pour $n\ge1$, on a $|1-x^n|\ge1-r^n\ge1-r$. Ainsi,

$$\left|\frac{nx^n}{1-x^n}\right|\le\frac{nr^n}{1-r}.$$

Le membre de droite est le terme général d'une série convergente par Q2, car le facteur $1/(1-r)$ est constant par rapport à $n$. La série de départ converge absolument.

Fixons maintenant $n\ge1$. La raison $x^n$ a un module strictement inférieur à $1$ ; son développement géométrique donne

$$\frac{nx^n}{1-x^n}=\sum_{k=0}^{\infty}n x^{n(1+k)}.$$

En sommant sur $n$, on obtient bien

$$\boxed{\sum_{n=1}^{\infty}\frac{nx^n}{1-x^n}
=\sum_{n=1}^{\infty}\sum_{k=0}^{\infty}n x^{n(1+k)}}.$$

À ce stade on a développé chaque terme : **on n'a pas encore interverti les sommes**.

### Q21
> [!INDICATION]
> Quel calcul de Q20 peut-on reprendre en remplaçant $x$ par son module ? Une fois la permutation justifiée, fixer le nouvel indice extérieur.

#### Solution

Pour pouvoir permuter même si $x<0$, on vérifie la sommabilité de la famille double :

$$\begin{aligned}
\sum_{n=1}^{\infty}\sum_{k=0}^{\infty}n r^{n(1+k)}
&=\sum_{n=1}^{\infty}\frac{nr^n}{1-r^n}\\
&\le\frac{1}{1-r}\sum_{n=1}^{\infty}nr^n<\infty.
\end{aligned}$$

On somme donc d'abord sur $n$. Posons $p=k+1$ : le nouveau paramètre de la série de Q2 est $x^p$, qui appartient encore à $]-1,1[$. La somme intérieure devient

$$\sum_{n=1}^{\infty}n(x^p)^n=\frac{x^p}{(1-x^p)^2}.$$

Le regroupement d'une famille absolument sommable fournit une série convergente, même absolument. Sa somme est

$$\boxed{\sum_{p=1}^{\infty}\frac{x^p}{(1-x^p)^2}
=\sum_{n=1}^{\infty}\frac{nx^n}{1-x^n}}.$$

> [!PIEGE]
> La convergence absolue d'une série de **sommes de lignes** n'est pas, en général, la sommabilité absolue de toute la famille. Ici on a bien estimé la somme des modules des termes individuels.

**II.A.2) Une seconde application**

### Q22
> [!INDICATION]
> Dans cette question, $n$ est fixé. Comparer la série en $k$ à une série de Riemann.

#### Solution

Pour $k\ge n\ge1$, le produit $k^3(k+1)$ est au moins $k^4$. Le terme positif est donc majoré par $1/k^4$, dont la série converge. Son reste à partir de $k=n$ est fini. La multiplication par l'entier fixé $n$ conserve la finitude : **$u_n$ existe pour tout $n\ge1$.**

### Q23
> [!INDICATION]
> Décrire la zone des couples d'indices autorisés. À $k$ fixé, quelles sont les valeurs possibles de $n$ ?

> [!INDICATION]
> Examiner le signe des termes avant de chercher un équivalent de $u_n$.

#### Solution

Dans l'ordre initial, $n$ va de $1$ à l'infini et $k$ part de $n$. C'est la même zone que celle donnée par $k\ge1$ et $1\le n\le k$. Tous les termes sont positifs : le théorème rappelé dans l'énoncé permet d'écrire, éventuellement d'abord dans $[0,+\infty]$,

$$\sum_{n=1}^{\infty}u_n
=\sum_{k=1}^{\infty}\frac{\sum_{n=1}^k n}{k^3(k+1)}.$$

La somme du numérateur vaut $k(k+1)/2$. Le facteur $k+1$ se simplifie et l'on reconnaît la série fournie :

$$\begin{aligned}
\sum_{n=1}^{\infty}u_n&=\frac12\sum_{k=1}^{\infty}\frac1{k^2}\\
&=\boxed{\frac{\pi^2}{12}}.
\end{aligned}$$

L'évaluation donne en même temps la convergence : aucune estimation préalable de la série des $u_n$ n'était nécessaire.

**II.B – Contre-exemples**

**II.B.1) Un premier contre-exemple**

### Q24
> [!INDICATION]
> Lire la somme intérieure comme la somme d'une ligne. Séparer la diagonale de la queue géométrique.

#### Solution

Fixons $i$. Pour $j<i$, il n'y a aucune contribution ; pour $j=i$, on compte $-1$ ; pour $j>i$, on pose $h=j-i$. La somme de la ligne existe et vaut

$$-1+\sum_{h=1}^{\infty}2^{-h}=0.$$

La somme extérieure porte donc sur une suite identiquement nulle :

$$\boxed{\sum_{i=0}^{\infty}\sum_{j=0}^{\infty}b_{i,j}=0}.$$

### Q25
> [!INDICATION]
> Lire cette fois une colonne. La partie géométrique est-elle encore infinie ?

#### Solution

Fixons $j$. Les seuls indices susceptibles de contribuer sont $0\le i\le j$, ce qui assure l'existence de la somme intérieure. Pour $i<j$, la différence $h=j-i$ parcourt les entiers de $1$ à $j$. Il manque donc la queue infinie présente dans la ligne de Q24 :

$$\begin{aligned}
\sum_{i=0}^{\infty}b_{i,j}
&=-1+\sum_{h=1}^j2^{-h}\\
&=-2^{-j}.
\end{aligned}$$

Cette expression vaut bien $-1$ pour la colonne $j=0$. En sommant la série géométrique, on obtient

$$\boxed{\sum_{j=0}^{\infty}\sum_{i=0}^{\infty}b_{i,j}=-2}.$$

### Q26
> [!INDICATION]
> Comparer les deux calculs dans leur ordre effectif, puis vérifier si la diagonale satisfait à l'hypothèse de sommabilité absolue.

#### Solution

**Non.** La somme par lignes vaut $0$, celle par colonnes vaut $-2$. Il n'y a pas de contradiction avec le théorème : pour chaque $i$, le terme $|b_{i,i}|$ vaut $1$, donc la somme des valeurs absolues est infinie. La compensation exacte à l'intérieur de chaque ligne masque cette absence de sommabilité.

**II.B.2) Un second contre-exemple**

### Q27
> [!INDICATION]
> Fixer $i$ et utiliser comme nouvel indice la distance à la diagonale. Ne pas oublier le terme diagonal, traité séparément.

#### Solution

La ligne d'indice $i$ a pour terme diagonal $i$. En posant $h=j-i$, les termes qui suivent sont $-2i\,3^{-h}$ pour $h\ge1$. La série géométrique $\sum_{h\ge1}3^{-h}$ vaut $1/2$, d'où

$$\sum_{j=0}^{\infty}c_{i,j}=i-2i\cdot\frac12=0.$$

Ceci vaut aussi pour $i=0$. La série des sommes de lignes est donc convergente, de somme

$$\boxed{\sum_{i=0}^{\infty}\sum_{j=0}^{\infty}c_{i,j}=0}.$$

### Q28
> [!INDICATION]
> La somme de colonne est finie. Plutôt que de calculer directement une somme d'indices pondérés, comparer deux colonnes successives.

> [!INDICATION]
> Pour $i<j$, le passage de $j$ à $j+1$ modifie seulement une puissance de $3$. Traiter à part les indices $i=j$ et $i=j+1$.

#### Solution

Posons $s_j=\sum_{i=0}^{\infty}c_{i,j}$. C'est une somme finie car tous les termes d'indice $i>j$ sont nuls. Dans la colonne $j$, la partie d'indice $i<j$ a pour somme $s_j-j$, puisque le terme diagonal vaut $j$.

Pour la colonne $j+1$, cette même partie est divisée par $3$. Il s'y ajoute le terme $-2j/3$ à l'indice $i=j$, puis le terme diagonal $j+1$. Par conséquent,

$$\begin{aligned}
s_{j+1}&=\frac{s_j-j}{3}-\frac{2j}{3}+j+1\\
&=\frac{s_j}{3}+1.
\end{aligned}$$

Le point fixe de cette récurrence est $3/2$. On soustrait cette constante : $s_{j+1}-3/2=(s_j-3/2)/3$. Comme $s_0=0$, il vient

$$\begin{aligned}
s_j&=\frac32(1-3^{-j})\\
&=\boxed{\frac{3^j-1}{2\,3^{j-1}}}.
\end{aligned}$$

### Q29
> [!INDICATION]
> Avant tout critère de comparaison, vérifier la condition nécessaire de convergence d'une série.

#### Solution

Le terme général de la série extérieure est $s_j$, pas $c_{i,j}$ pour un $i$ fixé. Q28 montre que $s_j$ tend vers $3/2$ : il ne tend pas vers zéro. La série diverge ; comme ses termes sont minorés par $1$ à partir d'un certain rang, **ses sommes partielles tendent vers $+\infty$**.

> [!METHODE]
> Les deux contre-exemples ne disent pas la même chose : dans le premier, les deux ordres donnent des résultats finis distincts ; dans le second, un seul ordre donne une somme finie.

## Partie III — Probabilités

On note $q=1-p$. Dans le premier modèle, la somme sur $n$ mélange des lois de Poisson ; dans le second, l'indice à distinguer est le rang du premier équilibre. Dans les deux cas, le choix de l'indice sur lequel conditionner ou décomposer est décisif.

**III.A – Un conditionnement**

### Q30
> [!INDICATION]
> On connaît une loi marginale et une loi conditionnelle. Revenir à la définition de la probabilité conditionnelle.

#### Solution

Pour chaque $n\ge1$, la probabilité de $[X=n]$ est strictement positive. La probabilité de l'intersection se calcule en multipliant celle de $[X=n]$ par celle de $[Y=k]$ sachant $[X=n]$. Pour $(n,k)\in\mathbb N^*\times\mathbb N$,

$$\boxed{\mathbb P(X=n,Y=k)=p q^{n-1} e^{-n}\frac{n^k}{k!}}.$$

Tous les autres couples ont une probabilité nulle. Aucune hypothèse d'indépendance n'intervient ; au contraire, le paramètre de la loi conditionnelle dépend de $n$.

### Q31
> [!INDICATION]
> Pour obtenir la loi de $Y$, sommer la loi conjointe sur le support de $X$. Pour $k=0$, reconnaître une série géométrique.

> [!INDICATION]
> Pour $k>0$, regrouper dans une même puissance les facteurs exponentiels qui dépendent de $n$.

#### Solution

Au rang $k=0$, la probabilité conditionnelle vaut $e^{-n}$. En multipliant par la probabilité de $[X=n]$ et en sommant, on obtient

$$\begin{aligned}
\mathbb P(Y=0)&=p e^{-1}\sum_{n=1}^{\infty}(q/e)^{n-1}\\
&=\frac{p}{e-q}\\
&=\boxed{\frac{p}{e-1+p}}.
\end{aligned}$$

Pour $k\ge1$, on extrait les facteurs qui ne dépendent pas de $n$ :

$$\mathbb P(Y=k)=\frac{p}{qk!}\sum_{n=1}^{\infty}n^k(q/e)^n.$$

Comme $q/e<1$ et que $0^k=0$ dans ce cas, la dernière somme est précisément $f_k(q/e)$. Ainsi

$$\boxed{\mathbb P(Y=k)=\frac{p}{(1-p)k!}f_k\!\left(\frac{1-p}{e}\right)\qquad(k\ge1)}.$$

> [!PIEGE]
> Pour $k=0$, $f_0$ contient un terme constant égal à $1$, alors que la loi de $X$ commence à $n=1$. C'est la raison du traitement séparé de $\mathbb P(Y=0)$.

### Q32
> [!INDICATION]
> Repartir de la loi conjointe plutôt que des fractions rationnelles $f_k$. Dans quel ordre la série exponentielle apparaît-elle ?

#### Solution

La somme de la loi marginale sur $k$ est une somme double de termes positifs. On peut donc la calculer en sommant d'abord sur $k$ à $n$ fixé. On retrouve la masse totale d'une loi de Poisson :

$$\begin{aligned}
\sum_{k=0}^{\infty}\mathbb P(Y=k)
&=\sum_{n=1}^{\infty}p q^{n-1}e^{-n}\sum_{k=0}^{\infty}\frac{n^k}{k!}\\
&=\sum_{n=1}^{\infty}p q^{n-1}\\
&=\frac{p}{1-q}\\
&=\boxed{1}.
\end{aligned}$$

### Q33
> [!INDICATION]
> Multiplier la loi conjointe par la valeur prise par $Y$. Quel moment connu apparaît dans la somme sur $k$ ?

#### Solution

Comme $Y$ est à valeurs positives ou nulles, on peut d'abord calculer son espérance dans $[0,+\infty]$. Après permutation des sommes positives,

$$\mathbb E(Y)=\sum_{n=1}^{\infty}p q^{n-1}
\left(\sum_{k=0}^{\infty}k e^{-n}\frac{n^k}{k!}\right).$$

Le terme entre parenthèses est la moyenne d'une loi de Poisson de paramètre $n$, donc vaut $n$. Il reste à moyenner $n$ suivant la loi géométrique de $X$. Par dérivation de la série géométrique,

$$\begin{aligned}
\mathbb E(Y)&=p\sum_{n=1}^{\infty}nq^{n-1}\\
&=\frac{p}{(1-q)^2}\\
&=\boxed{\frac1p}.
\end{aligned}$$

La valeur étant finie, l'existence de l'espérance est établie.

### Q34
> [!INDICATION]
> Reprendre le calcul précédent pour le moment d'ordre deux. Pour une loi de Poisson, relier ce moment à la variance et à la moyenne.

> [!INDICATION]
> Vérifier la finitude du moment obtenu avant de retrancher le carré de la moyenne.

#### Solution

Pour une variable de Poisson de paramètre $n$, la moyenne et la variance valent $n$, donc le moment d'ordre deux vaut $n+n^2$. Par sommation des termes positifs $k^2\mathbb P(X=n,Y=k)$,

$$\mathbb E(Y^2)=\sum_{n=1}^{\infty}p q^{n-1}(n+n^2).$$

La contribution du terme linéaire vaut $1/p$ par Q33. Pour la contribution quadratique, Q9 et la valeur de $P_2$ en Q12 donnent

$$\begin{aligned}
\sum_{n=1}^{\infty}p q^{n-1}n^2
&=\frac{p}{q}\frac{q+q^2}{(1-q)^3}\\
&=\frac{1+q}{p^2}.
\end{aligned}$$

Comme $p+q=1$, on trouve $\mathbb E(Y^2)=2/p^2$, qui est fini. En retranchant $(\mathbb E(Y))^2$, on obtient

$$\boxed{\operatorname{Var}(Y)=\frac{1}{p^2}}.$$

> [!PIEGE]
> Moyenner uniquement les variances des lois de Poisson oublierait que leurs moyennes, elles aussi, varient avec $n$. Le calcul du moment d'ordre deux tient compte des deux contributions.

**III.B – Pile ou face infini**

### Q35
> [!INDICATION]
> Lire attentivement l'instant d'observation dans la définition de $A_n$. Combien de variables de Bernoulli faut-il additionner pour obtenir le nombre de piles ?

#### Solution

Écrivons $S_m=X_1+\cdots+X_m$. Après $2n$ lancers, le nombre de piles est $S_{2n}$ et le nombre de faces est $2n-S_{2n}$. L'égalité des deux est donc l'événement

$$A_n=\{S_{2n}=n\}.$$

L'indice $n$ dans la mention de $X_1+\cdots+X_n$ ne peut pas être celui du dernier lancer observé. Si l'on veut faire intervenir cette première demi-somme, la formule exacte est $A_n=\{S_n+\sum_{i=n+1}^{2n}X_i=n\}$. Par exemple, si les $n$ premiers lancers donnent tous pile, l'équilibre exige que les $n$ suivants donnent tous face. La variable $S_n$ seule ne détermine donc pas $A_n$.

Les $2n$ variables sont indépendantes et de même loi de Bernoulli, donc $S_{2n}$ est binomiale de paramètres $2n$ et $p$. Ainsi

$$\boxed{\mathbb P(A_n)=\binom{2n}{n}p^nq^n}.$$

### Q36
> [!INDICATION]
> Si un équilibre est le premier, que sait-on de chacun des équilibres d'indice inférieur ?

#### Solution

On peut écrire $B_n=A_n\cap\bigcap_{\ell=1}^{n-1}A_\ell^{\,c}$. Il n'y a pas à exclure les instants impairs, puisqu'un nombre impair de lancers ne peut pas se répartir en deux effectifs égaux. Pour $k<n$, la réalisation de $B_k$ implique $A_k$, que $B_n$ exclut. Donc **$B_k\cap B_n=\varnothing$ pour tous $k\ne n$.**

### Q37
> [!INDICATION]
> Pour une suite de lancers qui connaît au moins un équilibre non initial, considérer le plus petit indice d'un tel équilibre.

#### Solution

Toute réalisation de $B_n$ donne un équilibre et appartient à $C$. Réciproquement, sur $C$, l'ensemble des entiers $n\ge1$ pour lesquels $A_n$ se réalise est non vide. Il a un plus petit élément $k$, et $B_k$ est alors réalisé. On a donc

$$C=\bigsqcup_{n=1}^{\infty}B_n.$$

C'est une réunion dénombrable d'événements, donc un événement. Le caractère disjoint, établi en Q36, permet d'appliquer l'additivité dénombrable :

$$\boxed{\mathbb P(C)=\sum_{n=1}^{\infty}\mathbb P(B_n)}.$$

> [!PIEGE]
> On a également $C=\bigcup_{n\ge1}A_n$, mais cette réunion n'est pas disjointe. Une même suite de lancers peut revenir plusieurs fois à l'équilibre.

### Q38
> [!INDICATION]
> Sur $A_n$, classer les suites de lancers suivant le rang de leur premier équilibre.

> [!INDICATION]
> Une fois fixé un équilibre à l'instant $2k$, quelle condition doivent remplir les lancers **postérieurs** pour que l'équilibre soit retrouvé à l'instant $2n$ ?

#### Solution

Pour $1\le k\le n$, soit $D_{k,n}$ l'événement « le bloc des $2(n-k)$ lancers après l'instant $2k$, jusqu'à $2n$, est équilibré ». Si $k=n$, le bloc est vide et la condition est toujours vérifiée.

Sur $B_k$, on part d'un bilan nul à l'instant $2k$. Le bilan est donc nul à l'instant $2n$ exactement lorsque le bloc restant est équilibré. En séparant les premiers équilibres possibles, on obtient la partition

$$A_n=\bigsqcup_{k=1}^n(B_k\cap D_{k,n}).$$

Or $B_k$ ne dépend que des $2k$ premiers lancers et $D_{k,n}$ ne dépend que des suivants. Ils sont indépendants. De plus, le bloc suivant a la même loi qu'une suite initiale de $2(n-k)$ lancers ; la probabilité de $D_{k,n}$ est donc $\mathbb P(A_{n-k})$. Cela reste vrai pour $k=n$ grâce à $A_0=\Omega$. On en déduit

$$\boxed{\mathbb P(A_n)=\sum_{k=1}^n\mathbb P(B_k)\mathbb P(A_{n-k})}.$$

> [!PIEGE]
> Le facteur $\mathbb P(A_{n-k})$ vient d'une **égalité de lois**. L'événement indépendant de $B_k$ est celui portant sur le bloc suivant, pas l'événement $A_{n-k}$ portant littéralement sur les premiers lancers.

### Q39
> [!INDICATION]
> Dans la formule de Q38, repérer le coefficient de l'inconnue de rang $n$. Est-il nécessaire de deviner une formule si l'énoncé en propose déjà une ?

> [!INDICATION]
> Tester l'expression proposée dans la convolution. Pour reconnaître (I.3), décaler l'indice qui intervient dans le premier coefficient binomial.

#### Solution

Posons $u=pq$ et conservons $d_j=\binom{2j}{j}$. Notons $a_n=\mathbb P(A_n)$ et $b_n=\mathbb P(B_n)$. Q35 donne $a_n=d_nu^n$, formule exacte aussi pour $a_0=1$. La relation de Q38 peut s'écrire

$$b_n=a_n-\sum_{k=1}^{n-1}b_k a_{n-k}.$$

Elle détermine $b_1$, puis $b_2$, et ainsi de suite. Il suffit donc de vérifier que la suite candidate $\beta_k=2d_{k-1}u^k/k$ satisfait à la convolution initiale.

Dans chaque produit $\beta_k a_{n-k}$, la puissance de $u$ est la même, à savoir $u^n$. En posant $j=k-1$, il reste

$$\begin{aligned}
\sum_{k=1}^n\beta_k a_{n-k}
&=2u^n\sum_{j=0}^{n-1}\frac{d_j}{j+1}d_{n-1-j}\\
&=2u^n\cdot\frac{d_n}{2}\\
&=a_n.
\end{aligned}$$

La deuxième ligne est (I.3) **au rang $n-1$**. Par l'unicité précédente, $\beta_n=b_n$ pour tout $n\ge1$. Ainsi

$$\boxed{\mathbb P(B_n)=\frac2n\binom{2n-2}{n-1}(pq)^n}.$$

Au premier rang, on retrouve $2pq$, probabilité des deux séquences pile-face et face-pile.

### Q40
> [!INDICATION]
> Utiliser le caractère disjoint des premiers retours et isoler une puissance de $pq$ pour ajuster l'indice de (I.2).

> [!INDICATION]
> Avant de remplacer la variable de la série entière, situer $p(1-p)$ par rapport à son rayon.

#### Solution

On a $u=p(1-p)=1/4-(p-1/2)^2$. Si $p\ne1/2$, alors $0<u<1/4$ : on peut appliquer (I.2) à $x=u$. En sommant les probabilités de Q39 suivant Q37,

$$\begin{aligned}
\mathbb P(C)&=\sum_{n=1}^{\infty}\frac{2}{n}d_{n-1}u^n\\
&=2u\sum_{j=0}^{\infty}\frac{d_j}{j+1}u^j\\
&=\boxed{1-\sqrt{1-4p(1-p)}}.
\end{aligned}$$

Comme $1-4p(1-p)=(1-2p)^2$, cette probabilité vaut aussi $1-|1-2p|$. L'expression est ainsi inchangée si l'on échange pile et face.

### Q41
> [!INDICATION]
> Pour la pièce équilibrée, on est au bord de l'intervalle ouvert où (I.2) a été démontrée. De quel côté peut-on approcher ce bord ?

> [!INDICATION]
> Utiliser la positivité des coefficients pour comparer la probabilité cherchée aux sommes déjà calculées à l'intérieur de l'intervalle.

#### Solution

Avec $p=1/2$, on a $u=1/4$. Q37 et Q39 restent valables : la probabilité cherchée est la somme de la série positive

$$\mathbb P(C)=\sum_{n=1}^{\infty}\frac{2d_{n-1}}{n}(1/4)^n.$$

Pour $0<t<1/4$, chaque terme diminue ou reste inchangé si l'on remplace $1/4$ par $t$. Or, pour ce $t$ intérieur, on connaît la somme par (I.2). Ainsi

$$1-\sqrt{1-4t}\le\mathbb P(C)\le1.$$

Le membre de gauche tend vers $1$ lorsque $t$ croît vers $1/4$. Par encadrement,

$$\boxed{\mathbb P(C)=1}.$$

> [!METHODE]
> On n'a ni substitué la borne dans une identité prouvée sur un intervalle ouvert, ni supposé la probabilité continue par rapport à $p$. La majoration par $1$ et une comparaison terme à terme suffisent.

## Bilan

- **Choisir l'opération à partir du coefficient.** Un facteur $n$ suggère $xf'$, un diviseur $n+1$ suggère une primitive, et deux indices complémentaires $k,n-k$ suggèrent un produit de Cauchy. Le suivi des exposants permet de retrouver les décalages sans mémoriser les formules.
- **Chercher une structure triangulaire.** En Q7, l'évaluation en $j$ élimine les coordonnées suivantes. En Q39, le facteur $a_0=1$ isole la probabilité inconnue. Dans les deux cas, une solution candidate se vérifie grâce à l'unicité de la construction de proche en proche.
- **Avant d'échanger des sommes, identifier l'hypothèse exacte.** La positivité permet de calculer d'abord et de constater ensuite la finitude. Avec des signes quelconques, il faut un argument comme la sommabilité absolue de Q21 ; l'existence de chaque ligne et de chaque colonne ne suffit pas.
- **Distinguer retour et premier retour.** Un équilibre peut se reproduire, un premier équilibre ne peut avoir qu'un seul rang. Cette distinction permet à la fois de construire une réunion disjointe et de séparer deux blocs de lancers indépendants.
