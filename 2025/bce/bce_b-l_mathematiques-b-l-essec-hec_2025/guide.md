# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/04e2f8df292e8d1886006cddbd04bbc4865e8ff3#diff-273584f49653c9abb7384d907fc45fb887810d20fc1d5eb830562f60241e57b2) |

## Présentation du sujet

Épreuve de Mathématiques B/L (programme ENS B/L) du concours BCE, filière B/L, session 2025 : mardi 29 avril 2025, de 8 h à 12 h (4 h), **sans calculatrice ni aucun document** (code sujet 284). L'énoncé comporte **un exercice et un problème**, soit 26 questions numérotées.

- **Exercice (Q1 à Q11, deux parties)** — analyse. Partie I : la suite $u_n = \frac{n!\,e^n}{n^{n+1/2}}$ converge vers un réel strictement positif. Partie II : les intégrales $I_n = \int_0^1 (1-t^2)^n\,\mathrm{d}t$ (limite, récurrence, formule close), puis une densité construite sur $I_n$.
- **Problème (Q1 à Q15, quatre parties)** — algèbre linéaire et probabilités. Partie I : cours et matrice d'ordre 2. Partie II : l'endomorphisme $F_n : P \mapsto P + \frac{1-x}{n}P'$ de $\mathbb{R}_{n-1}[x]$. Partie III : $n$ sites marchands choisis au hasard, nombre $X_j$ de sites ayant reçu une commande après $j$ commandes. Partie IV : temps d'attente $T$ du moment où tous les sites ont été choisis.

**Notions du programme mobilisées** : développements limités, séries de Riemann et comparaison des séries à termes positifs, intégration par parties, changement de variable, variables à densité ; valeurs propres et diagonalisation, matrices triangulaires, polynômes, formule du binôme ; formule des probabilités totales, variables discrètes, série géométrique dérivée.

**Difficulté et gestion du temps** : le sujet est long mais très guidé, et presque chaque résultat utile est donné par l'énoncé : on peut l'admettre pour continuer. Compter environ 1 h 15 pour l'exercice et 2 h 30 pour le problème. À ne pas laisser passer : Q1, Q2, Q6, Q7 et Q9 de l'exercice ; la Partie I du problème, Q3 à Q6, puis Q10, Q11 et Q13 a) b). Les passages les plus délicats sont Q3 b) de l'exercice, Q7 du problème et Q15 a).

## Exercice

## Partie I — Convergence de la suite $(u_n)$

On étudie $v_n = \ln(u_n)$ grâce à la série de terme général $v_n - v_{n+1}$ : un développement limité en donne l'ordre de grandeur, donc la convergence.

### Q1
> [!INDICATION]
> Une puissance d'exposant non entier se définit par l'exponentielle : écrire $n^{n+\frac12}$ sous cette forme et regarder son signe.

> [!INDICATION]
> Pour $v_n$, il faut connaître le signe de $u_n$.

#### Solution
Soit $n \in \mathbb{N}^*$. Le réel $n^{n+\frac12} = e^{(n+\frac12)\ln n}$ est strictement positif, donc non nul : le quotient $u_n$ est bien défini. De plus $n! > 0$ et $e^n > 0$, donc $u_n > 0$ et $v_n = \ln(u_n)$ est bien défini.

**Les suites $(u_n)$ et $(v_n)$ sont bien définies, et $u_n > 0$ pour tout $n \in \mathbb{N}^*$.**

### Q2
> [!INDICATION]
> Écrire $v_n$ comme somme de trois termes grâce aux propriétés du logarithme.

> [!INDICATION]
> Dans la différence, simplifier $\ln((n+1)!) - \ln(n!)$, puis regrouper les termes en $\ln(n+1)$ et en $\ln n$.

#### Solution
Soit $n \in \mathbb{N}^*$. Par les propriétés du logarithme :

$$v_n = \ln(n!) + n - \left(n+\tfrac12\right)\ln n$$

Comme $\ln((n+1)!) = \ln(n!) + \ln(n+1)$ :

$$\begin{aligned} v_n - v_{n+1} &= n - \left(n+\tfrac12\right)\ln n - \ln(n+1) - (n+1) + \left(n+\tfrac32\right)\ln(n+1) \\ &= \left(n+\tfrac12\right)\ln(n+1) - \left(n+\tfrac12\right)\ln n - 1 \end{aligned}$$

$$\boxed{v_n - v_{n+1} = \left(n+\frac12\right)\ln\left(1+\frac1n\right) - 1}$$

### Q3
> [!INDICATION]
> a) Question de cours. b) Poser $x = \frac1n$, de sorte que $n + \frac12 = \frac1x + \frac12$, et développer le produit en ne gardant que les termes d'ordre au plus $2$ en $x$.

> [!INDICATION]
> b) Le plus simple est de définir $\varepsilon$ par la formule que l'on veut obtenir, puis de montrer que sa limite en $0$ est nulle.

> [!INDICATION]
> c) Encadrer $v_n - v_{n+1}$ par deux multiples de $\frac{1}{n^2}$ à partir d'un certain rang, puis comparer à une série de Riemann.

#### Solution
**a)** Au voisinage de $0$ :

$$\boxed{\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3)}$$

**b)** Pour $x \in\, ]0,1[$, on pose :

$$\varepsilon(x) = \frac{1}{x^2}\left[\left(\frac1x+\frac12\right)\ln(1+x) - 1\right] - \frac{1}{12}$$

Pour tout entier $n \geqslant 2$, on a $\frac1n \in\, ]0,1[$ et, d'après Q2, $\frac{1}{n^2}\,\varepsilon\!\left(\frac1n\right) = v_n - v_{n+1} - \frac{1}{12n^2}$, c'est-à-dire :

$$\boxed{v_n - v_{n+1} = \frac{1}{12n^2} + \frac{1}{n^2}\,\varepsilon\!\left(\frac1n\right)}$$

Il reste à vérifier que $\varepsilon$ tend vers $0$ en $0$. D'après **a)** :

$$\begin{aligned} \left(\frac1x+\frac12\right)\ln(1+x) &= \left(\frac1x+\frac12\right)\left(x - \frac{x^2}{2} + \frac{x^3}{3} + o(x^3)\right) \\ &= 1 - \frac{x}{2} + \frac{x^2}{3} + \frac{x}{2} - \frac{x^2}{4} + o(x^2) \\ &= 1 + \frac{x^2}{12} + o(x^2) \end{aligned}$$

Donc $\varepsilon(x) = \frac{1}{x^2}\left(\frac{x^2}{12} + o(x^2)\right) - \frac1{12}$ tend vers $0$ quand $x$ tend vers $0$.

Remarque : pour $n = 1$, $\frac1n = 1$ n'appartient pas à $]0,1[$ ; la relation est donc écrite pour $n \geqslant 2$, ce qui suffit pour la suite.

**c)** Comme $\varepsilon\!\left(\frac1n\right)$ tend vers $0$, il existe un rang $N \geqslant 2$ tel que $\left|\varepsilon\!\left(\frac1n\right)\right| \leqslant \frac{1}{24}$ pour tout $n \geqslant N$. Pour ces entiers :

$$0 \leqslant \frac{1}{24n^2} \leqslant v_n - v_{n+1} \leqslant \frac{1}{8n^2}$$

La série de Riemann $\sum \frac{1}{n^2}$ converge ($2 > 1$). Par comparaison de séries à termes positifs (à partir du rang $N$), **la série de terme général $v_n - v_{n+1}$ converge**. On retient $v_n - v_{n+1} \sim \frac{1}{12n^2}$.

> [!PIEGE]
> Le théorème de comparaison ne vaut que pour des séries à termes positifs : il faut justifier le signe de $v_n - v_{n+1}$, au moins à partir d'un certain rang.

### Q4
> [!INDICATION]
> Calculer la somme partielle $\sum_{n=1}^{N}(v_n - v_{n+1})$ : presque tous les termes se simplifient.

> [!INDICATION]
> Exprimer $v_{N+1}$ à l'aide de cette somme partielle et utiliser Q3 c).

#### Solution
Pour tout $N \in \mathbb{N}^*$, la somme est télescopique :

$$\sum_{n=1}^{N} (v_n - v_{n+1}) = v_1 - v_{N+1}$$

D'après Q3 c), cette somme partielle admet une limite finie $S$ quand $N$ tend vers $+\infty$. Comme $v_1 = \ln(u_1) = \ln(e) = 1$, on a $v_{N+1} = 1 - \sum_{n=1}^{N}(v_n - v_{n+1})$, donc :

**La suite $(v_n)$ converge, vers $\ell = 1 - S$.**

> [!METHODE]
> Lien suite-série : la suite $(v_n)$ converge si et seulement si la série télescopique de terme général $v_n - v_{n+1}$ converge.

### Q5
> [!INDICATION]
> Exprimer $u_n$ en fonction de $v_n$ et utiliser la continuité d'une fonction usuelle.

#### Solution
Pour tout $n \in \mathbb{N}^*$, $u_n = e^{v_n}$. La fonction exponentielle est continue en $\ell$, donc :

$$\boxed{\lim_{n\to+\infty} u_n = e^{\ell} > 0}$$

## Partie II — Les intégrales $I_n$

Étude classique d'une suite d'intégrales : encadrement, changement de variable, intégration par parties, récurrence. La Partie I ne sert qu'en Q10 ; Q11 est une application aux variables à densité.

### Q6
> [!INDICATION]
> a) Quel est le signe de la fonction intégrée sur $[0,1]$ ? Pour obtenir une inégalité stricte, la minorer par une constante strictement positive sur une partie du segment, par exemple $\left[0,\frac12\right]$.

> [!INDICATION]
> b) Développer $(1-t^2)^n$ pour $n = 1$ et $n = 2$, puis intégrer terme à terme.

#### Solution
**a)** La fonction $t \mapsto (1-t^2)^n$ est continue sur le segment $[0,1]$ (polynomiale), donc $I_n$ est un réel bien défini. Elle est positive sur $[0,1]$ et, pour $t \in \left[0,\frac12\right]$, $1 - t^2 \geqslant \frac34$. Par la relation de Chasles et la positivité de l'intégrale :

$$I_n \geqslant \int_0^{1/2} (1-t^2)^n\,\mathrm{d}t \geqslant \frac12\left(\frac34\right)^n > 0$$

**Pour tout $n \in \mathbb{N}$, $I_n$ est un réel strictement positif.**

**b)** On développe et on intègre terme à terme :

$$\boxed{I_0 = \int_0^1 1\,\mathrm{d}t = 1}$$

$$\boxed{I_1 = \int_0^1 (1-t^2)\,\mathrm{d}t = 1 - \frac13 = \frac23}$$

$$\boxed{I_2 = \int_0^1 (1-2t^2+t^4)\,\mathrm{d}t = 1 - \frac23 + \frac15 = \frac{8}{15}}$$

### Q7
> [!INDICATION]
> a) Étudier les variations de la différence des deux membres.

> [!INDICATION]
> b) Appliquer a) en un réel bien choisi dépendant de $t$, puis élever à la puissance $n$ : de quelle information de signe a-t-on besoin ?

#### Solution
**a)** Soit $g : x \mapsto e^{-x} - 1 + x$, dérivable sur $\mathbb{R}$, avec $g'(x) = 1 - e^{-x}$. On a $g'(x) \leqslant 0$ si $x \leqslant 0$ et $g'(x) \geqslant 0$ si $x \geqslant 0$ : $g$ décroît sur $]-\infty,0]$, croît sur $[0,+\infty[$ et admet en $0$ un minimum, égal à $g(0) = 0$. Donc $g \geqslant 0$ sur $\mathbb{R}$ :

$$\boxed{\forall x \in \mathbb{R},\quad 1 - x \leqslant e^{-x}}$$

**b)** Soient $n \in \mathbb{N}$ et $t \in [0,1]$. D'après **a)** en $x = t^2$, et comme $1 - t^2 \geqslant 0$ :

$$0 \leqslant 1 - t^2 \leqslant e^{-t^2}$$

La fonction $y \mapsto y^n$ est croissante sur $\mathbb{R}_+$, donc $0 \leqslant (1-t^2)^n \leqslant e^{-nt^2}$. Par croissance de l'intégrale sur $[0,1]$ :

$$\boxed{0 \leqslant I_n \leqslant \int_0^1 e^{-nt^2}\,\mathrm{d}t}$$

> [!PIEGE]
> On n'élève une inégalité à la puissance $n$ que si ses membres sont positifs : c'est le rôle de $1 - t^2 \geqslant 0$ sur $[0,1]$.

### Q8
> [!INDICATION]
> a) Chercher le changement de variable affine qui transforme $nt^2$ en $u^2$, sans oublier les bornes.

> [!INDICATION]
> b) Il suffit de majorer $\int_0^{\sqrt{n}} e^{-u^2}\,\mathrm{d}u$ par une constante indépendante de $n$ : comparer $e^{-u^2}$ à $e^{-u}$ pour $u \geqslant 1$. Conclure par encadrement.

#### Solution
**a)** Soit $n \in \mathbb{N}^*$. Le changement de variable affine $u = \sqrt{n}\,t$ (de classe $C^1$) donne $\mathrm{d}u = \sqrt{n}\,\mathrm{d}t$ et $nt^2 = u^2$ ; quand $t$ va de $0$ à $1$, $u$ va de $0$ à $\sqrt{n}$. Donc :

$$\boxed{\int_0^1 e^{-nt^2}\,\mathrm{d}t = \frac{1}{\sqrt{n}}\int_0^{\sqrt{n}} e^{-u^2}\,\mathrm{d}u}$$

**b)** Pour $u \in [0,1]$, $e^{-u^2} \leqslant 1$ ; pour $u \geqslant 1$, $u^2 \geqslant u$ donc $e^{-u^2} \leqslant e^{-u}$. Pour $n \geqslant 1$ (donc $\sqrt{n} \geqslant 1$) :

$$\int_0^{\sqrt{n}} e^{-u^2}\,\mathrm{d}u \leqslant \int_0^1 1\,\mathrm{d}u + \int_1^{\sqrt{n}} e^{-u}\,\mathrm{d}u = 1 + e^{-1} - e^{-\sqrt{n}} \leqslant 2$$

Avec Q7 b) et **a)**, pour tout $n \geqslant 1$ :

$$0 \leqslant I_n \leqslant \frac{2}{\sqrt{n}}$$

Par le théorème d'encadrement, **la suite $(I_n)$ converge et $\lim\limits_{n\to+\infty} I_n = 0$.**

### Q9
> [!INDICATION]
> a) Intégrer $I_{n+1}$ par parties en dérivant $(1-t^2)^{n+1}$ et en intégrant la fonction constante $1$.

> [!INDICATION]
> a) Dans l'intégrale obtenue, écrire $t^2 = 1 - (1-t^2)$ pour faire réapparaître $I_n$ et $I_{n+1}$.

> [!INDICATION]
> b) Raisonner par récurrence ; dans l'hérédité, multiplier numérateur et dénominateur par $2n+2$ pour faire apparaître $(2n+3)!$.

#### Solution
**a)** Soit $n \in \mathbb{N}$. On intègre par parties avec $a(t) = (1-t^2)^{n+1}$ et $b(t) = t$, de classe $C^1$ sur $[0,1]$, où $a'(t) = -2(n+1)\,t\,(1-t^2)^n$ :

$$\begin{aligned} I_{n+1} &= \Bigl[t(1-t^2)^{n+1}\Bigr]_0^1 + 2(n+1)\int_0^1 t^2(1-t^2)^n\,\mathrm{d}t \\ &= 2(n+1)\int_0^1 \bigl(1-(1-t^2)\bigr)(1-t^2)^n\,\mathrm{d}t \\ &= 2(n+1)\,(I_n - I_{n+1}) \end{aligned}$$

Donc $(2n+3)\,I_{n+1} = (2n+2)\,I_n$ :

$$\boxed{I_{n+1} = \frac{2n+2}{2n+3}\,I_n}$$

**b)** Par récurrence sur $n$. Pour $n = 0$ : $\frac{(2^0\,0!)^2}{1!} = 1 = I_0$. Si la formule est vraie au rang $n$, alors d'après **a)** :

$$\begin{aligned} I_{n+1} &= \frac{2n+2}{2n+3}\cdot\frac{(2^n n!)^2}{(2n+1)!} \\ &= \frac{(2n+2)^2\,(2^n n!)^2}{(2n+3)(2n+2)\,(2n+1)!} \\ &= \frac{\bigl(2^{n+1}(n+1)!\bigr)^2}{(2n+3)!} \end{aligned}$$

car $(2n+2)\,2^n\,n! = 2^{n+1}(n+1)!$. La formule est vraie au rang $n+1$, donc pour tout $n$ :

$$\boxed{\forall n \in \mathbb{N},\quad I_n = \frac{(2^n n!)^2}{(2n+1)!}}$$

> [!METHODE]
> Pour une suite d'intégrales dépendant d'un entier, l'intégration par parties fournit en général la relation de récurrence ; on contrôle ensuite la formule sur les premières valeurs (ici $I_1$ et $I_2$ de Q6).

### Q10
> [!INDICATION]
> a) Les limites de $(I_n)$ et de $(u_n)$ sont connues (Q8 et Q5) : que faut-il vérifier avant de passer au quotient ?

> [!INDICATION]
> b) Calculer $\frac{I_n}{u_n^2}$ à l'aide de Q9 b) et de la définition de $u_n$, et comparer à l'expression de l'énoncé.

#### Solution
**a)** D'après Q8 b), $I_n \to 0$. D'après Q5, $u_n \to L$ avec $L > 0$, donc $u_n^2 \to L^2 \neq 0$. Par quotient de limites :

$$\boxed{\lim_{n\to+\infty} \frac{I_n}{u_n^2} = 0}$$

**b)** Pour $n \in \mathbb{N}^*$, d'après Q9 b) et la définition de $u_n$ :

$$\frac{I_n}{u_n^2} = \frac{4^n (n!)^2}{(2n+1)!}\times\frac{n^{2n+1}}{(n!)^2\,e^{2n}} = \frac{4^n\,n^{2n+1}\,e^{-2n}}{(2n+1)!}$$

D'après **a)** :

$$\boxed{\lim_{n\to+\infty} \frac{4^n\,n^{2n+1}\,e^{-2n}}{(2n+1)!} = 0}$$

### Q11
> [!INDICATION]
> a) Trois points à vérifier : positivité, continuité sauf en un nombre fini de points, intégrale sur $\mathbb{R}$ égale à $1$.

> [!INDICATION]
> b) La fonction $t \mapsto t(1-t^2)^n$ est, à une constante près, de la forme $w'w^n$ : elle a une primitive immédiate.

> [!INDICATION]
> c) Écrire encore $t^2 = 1 - (1-t^2)$ et utiliser Q9 a) ; la variance s'obtient par la formule de Koenig-Huygens.

#### Solution
**a)** Comme $I_n > 0$ (Q6 a)), $f_n$ est positive sur $\mathbb{R}$. Elle est continue sur $\mathbb{R}$ sauf éventuellement en $0$ et en $1$. Enfin, $f_n$ étant nulle hors de $[0,1]$ :

$$\int_{-\infty}^{+\infty} f_n(t)\,\mathrm{d}t = \frac{1}{I_n}\int_0^1 (1-t^2)^n\,\mathrm{d}t = 1$$

**Donc $f_n$ est une densité de probabilité.**

**b)** La fonction $t \mapsto t\,f_n(t)$ est nulle hors de $[0,1]$ et continue sur ce segment : l'intégrale $\int_{-\infty}^{+\infty} |t|\,f_n(t)\,\mathrm{d}t$ converge, donc $X_n$ admet une espérance. De plus :

$$\int_0^1 t(1-t^2)^n\,\mathrm{d}t = \left[-\frac{(1-t^2)^{n+1}}{2(n+1)}\right]_0^1 = \frac{1}{2(n+1)}$$

Avec Q9 b) :

$$\boxed{\mathbb{E}(X_n) = \frac{1}{2(n+1)\,I_n} = \frac{(2n+1)!}{2^{2n+1}\,n!\,(n+1)!}}$$

**c)** De même, $t \mapsto t^2 f_n(t)$ est nulle hors de $[0,1]$ et continue sur ce segment : par le théorème de transfert, $X_n^2$ admet une espérance. En écrivant $t^2 = 1 - (1-t^2)$, puis avec Q9 a) :

$$\begin{aligned} \mathbb{E}(X_n^2) &= \frac{1}{I_n}\int_0^1 t^2(1-t^2)^n\,\mathrm{d}t \\ &= \frac{I_n - I_{n+1}}{I_n} \\ &= 1 - \frac{2n+2}{2n+3} \end{aligned}$$

$$\boxed{\mathbb{E}(X_n^2) = \frac{1}{2n+3}}$$

Par la formule de Koenig-Huygens, $\mathbb{V}(X_n) = \mathbb{E}(X_n^2) - \mathbb{E}(X_n)^2$ :

$$\boxed{\mathbb{V}(X_n) = \frac{1}{2n+3} - \left(\frac{(2n+1)!}{2^{2n+1}\,n!\,(n+1)!}\right)^2}$$

Contrôle pour $n = 0$ (loi uniforme sur $[0,1]$) : $\mathbb{E}(X_0) = \frac12$ et $\mathbb{V}(X_0) = \frac13 - \frac14 = \frac1{12}$.

> [!PIEGE]
> L'existence de l'espérance se justifie avant le calcul : ici l'intégrale porte en réalité sur un segment, où la fonction est continue.

## Problème

## Partie I — Questions de cours et exemple d'ordre 2

Questions de cours, puis réduction d'une matrice d'ordre 2 qui resservira en Q5 : des points à prendre sans faute.

### Q1
> [!INDICATION]
> Questions de cours. Dans la définition d'un vecteur propre, un mot est indispensable : lequel ? Pour c), penser aux dimensions des sous-espaces propres.

#### Solution
**a)** Un réel $\lambda$ est une **valeur propre** de $A$ s'il existe une matrice colonne $X \in \mathcal{M}_{n,1}(\mathbb{R})$ **non nulle** telle que $AX = \lambda X$. Une telle colonne non nulle $X$ est un **vecteur propre** de $A$ associé à la valeur propre $\lambda$.

**b)** **$A$ est inversible si et seulement si $0$ n'est pas valeur propre de $A$.**

**c)** **$A$ est diagonalisable si et seulement si la somme des dimensions de ses sous-espaces propres est égale à $n$**, autrement dit si et seulement s'il existe une base de $\mathcal{M}_{n,1}(\mathbb{R})$ formée de vecteurs propres de $A$.

### Q2
> [!INDICATION]
> a) La matrice est triangulaire : où lit-on ses valeurs propres ? Résoudre ensuite $AX = \lambda X$ pour chacune.

> [!INDICATION]
> b) Utiliser le critère de Q1 b), puis résoudre le système $AX = Y$. c) Ranger en colonnes de $P$ des vecteurs propres, dans le même ordre que les valeurs propres sur la diagonale de $D$.

#### Solution
**a)** $A$ est triangulaire inférieure : ses valeurs propres sont ses coefficients diagonaux, **$\frac12$ et $1$**. Pour $X = \begin{pmatrix} x \\ y \end{pmatrix}$ :

$$AX = \tfrac12 X \iff \tfrac12 x + y = \tfrac12 y \iff y = -x$$

$$AX = X \iff \begin{cases} \tfrac12 x = x \\ \tfrac12 x + y = y \end{cases} \iff x = 0$$

$$\boxed{E_{1/2}(A) = \operatorname{Vect}\begin{pmatrix} 1 \\ -1 \end{pmatrix}}$$

$$\boxed{E_{1}(A) = \operatorname{Vect}\begin{pmatrix} 0 \\ 1 \end{pmatrix}}$$

**b)** $0$ n'est pas valeur propre de $A$, donc **$A$ est inversible**. Pour $Y = \begin{pmatrix} a \\ b \end{pmatrix}$, le système $AX = Y$ s'écrit $\frac12 x = a$ et $\frac12 x + y = b$, soit $x = 2a$ et $y = b - a$. Donc :

$$\boxed{A^{-1} = \begin{pmatrix} 2 & 0 \\ -1 & 1 \end{pmatrix}}$$

**c)** $A$ est d'ordre 2 et possède deux valeurs propres distinctes, donc **$A$ est diagonalisable**. En rangeant en colonnes les vecteurs propres trouvés en **a)** :

$$\boxed{D = \begin{pmatrix} \frac12 & 0 \\ 0 & 1 \end{pmatrix}, \qquad P = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}, \qquad A = PDP^{-1}}$$

Vérification : $AP$ et $PD$ valent toutes deux $\begin{pmatrix} \frac12 & 0 \\ -\frac12 & 1 \end{pmatrix}$.

## Partie II — L'endomorphisme $F_n$

On réduit l'endomorphisme $F_n$ : sa matrice dans la base des monômes est triangulaire, et ses vecteurs propres sont les polynômes $(x-1)^k$. La fin de la partie (Q8, Q9) prépare la Partie III.

### Q3
> [!INDICATION]
> Deux points à prouver : la linéarité de $F_n$, et le fait que $F_n(P)$ reste de degré au plus $n-1$ (comparer le degré de $(1-x)P'$ à celui de $P$).

#### Solution
*Linéarité.* Pour $P, R \in \mathbb{R}_{n-1}[x]$ et $\lambda \in \mathbb{R}$, la dérivation étant linéaire :

$$F_n(\lambda P + R) = \lambda P + R + \frac{1-x}{n}(\lambda P' + R') = \lambda F_n(P) + F_n(R)$$

*Stabilité.* Si $P$ est de degré au plus $n-1$, alors $P'$ est de degré au plus $n-2$ et $(1-x)P'$ de degré au plus $n-1$. Donc $F_n(P)$ est une fonction polynomiale de degré au plus $n-1$.

**$F_n$ est un endomorphisme de $\mathbb{R}_{n-1}[x]$.**

> [!PIEGE]
> « Endomorphisme » demande deux vérifications ; oublier que $F_n(P)$ reste dans $\mathbb{R}_{n-1}[x]$ est l'erreur la plus fréquente.

### Q4
> [!INDICATION]
> a) Reconnaître une base connue, écrite dans un autre ordre. c) Dériver $x^{n-k}$, développer, puis regrouper les termes de même degré.

> [!INDICATION]
> d) La colonne $k$ de $M_n$ contient les coordonnées de $Q_k$ dans $\mathcal{B}$ : elles se lisent dans b) et c).

#### Solution
**a)** $(P_1, P_2, \dots, P_n) = (x^{n-1}, x^{n-2}, \dots, x, 1)$ est la base canonique de $\mathbb{R}_{n-1}[x]$ écrite dans l'ordre des degrés décroissants. **C'est donc une base de $\mathbb{R}_{n-1}[x]$.**

**b)** $P_n$ est la fonction constante égale à $1$, de dérivée nulle :

$$\boxed{Q_n = F_n(P_n) = P_n = 1}$$

**c)** Soit $k \in [\![1,n-1]\!]$. On a $P_k'(x) = (n-k)\,x^{n-k-1}$, donc pour tout réel $x$ :

$$\begin{aligned} Q_k(x) &= x^{n-k} + \frac{1-x}{n}(n-k)\,x^{n-k-1} \\ &= \left(1 - \frac{n-k}{n}\right)x^{n-k} + \frac{n-k}{n}\,x^{n-k-1} \end{aligned}$$

$$\boxed{Q_k(x) = \frac{k}{n}P_k(x) + \frac{n-k}{n}P_{k+1}(x)}$$

**d)** La colonne $k$ de $M_n$ contient les coordonnées de $Q_k = F_n(P_k)$ dans $\mathcal{B}$. D'après **b)** et **c)**, elle porte $\frac{k}{n}$ en ligne $k$, $\frac{n-k}{n}$ en ligne $k+1$ (si $k \leqslant n-1$) et $0$ ailleurs :

$$M_n = \begin{pmatrix} \frac1n & 0 & \cdots & \cdots & 0 \\ \frac{n-1}{n} & \frac2n & \ddots & & \vdots \\ 0 & \frac{n-2}{n} & \ddots & \ddots & \vdots \\ \vdots & \ddots & \ddots & \frac{n-1}{n} & 0 \\ 0 & \cdots & 0 & \frac1n & 1 \end{pmatrix}$$

**$M_n$ est triangulaire inférieure, de coefficients diagonaux $\frac1n, \frac2n, \dots, \frac{n-1}{n}, 1$** (le $k$-ième vaut $\frac{k}{n}$).

### Q5
> [!INDICATION]
> a) Écrire $M_2$ : c'est une matrice déjà étudiée. Traduire ensuite les colonnes propres en polynômes à l'aide de la base $\mathcal{B} = (x, 1)$.

> [!INDICATION]
> b) $F_2$ est-il bijectif ? Traduire $F_2(S) = T$ sur les coordonnées dans $\mathcal{B}$.

#### Solution
**a)** Pour $n = 2$, $\mathcal{B} = (x, 1)$ et $M_2 = \begin{pmatrix} \frac12 & 0 \\ \frac12 & 1 \end{pmatrix}$ est la matrice $A$ de la Partie I. Les valeurs propres de $F_2$ sont donc **$\frac12$ et $1$**, et les colonnes propres de Q2 a) sont les coordonnées dans $\mathcal{B}$ des polynômes $x - 1$ et $1$ :

$$\boxed{E_{1/2}(F_2) = \operatorname{Vect}(x-1), \qquad E_1(F_2) = \operatorname{Vect}(1)}$$

Vérification : $F_2(x-1) = x - 1 + \frac{1-x}{2} = \frac12(x-1)$ et $F_2(1) = 1$.

**b)** La matrice $A$ de $F_2$ est inversible (Q2 b)), donc $F_2$ est bijectif : il existe un unique $S \in \mathbb{R}_1[x]$ tel que $F_2(S) = T$. Les coordonnées de $T$ dans $\mathcal{B}$ sont $\begin{pmatrix} 2 \\ 1 \end{pmatrix}$, celles de $S$ sont :

$$A^{-1}\begin{pmatrix} 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 & 0 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 4 \\ -1 \end{pmatrix}$$

$$\boxed{S(x) = 4x - 1}$$

Vérification : $F_2(S)(x) = 4x - 1 + \frac{1-x}{2}\times 4 = 2x + 1$.

> [!PIEGE]
> Dans la base $\mathcal{B} = (P_1, P_2) = (x, 1)$, la première coordonnée est le coefficient de $x$, non le terme constant.

### Q6
> [!INDICATION]
> a), b), c) Tout se lit sur la diagonale de la matrice triangulaire $M_n$.

> [!INDICATION]
> d) Résoudre directement $F_n(P) = P$ : que dit cette équation de $P'$ ?

#### Solution
**a)** $M_n$ est triangulaire et ses coefficients diagonaux $\frac{k}{n}$ ($1 \leqslant k \leqslant n$) sont tous non nuls : **$M_n$ est inversible**.

**b)** Les valeurs propres d'une matrice triangulaire sont ses coefficients diagonaux :

$$\boxed{\text{l'ensemble des valeurs propres de } M_n \text{ est } \left\{\frac1n, \frac2n, \dots, \frac{n-1}{n}, 1\right\}}$$

**c)** $M_n$ est d'ordre $n$ et possède $n$ valeurs propres deux à deux distinctes : **$M_n$ est diagonalisable**.

**d)** Soit $P \in \mathbb{R}_{n-1}[x]$. On a $F_n(P) = P$ si et seulement si $(1-x)P'(x) = 0$ pour tout réel $x$, c'est-à-dire $P'(x) = 0$ pour tout $x \neq 1$. Le polynôme $P'$ a alors une infinité de racines : il est nul, et $P$ est constant. Réciproquement, tout polynôme constant convient.

$$\boxed{E_1(F_n) = \operatorname{Vect}(1) \quad \text{(polynômes constants)}}$$

### Q7
> [!INDICATION]
> a) Reconnaître en $\frac{n-k}{n}$ une valeur propre de $F_n$.

> [!INDICATION]
> b) Évaluer l'égalité $F_n(P) = \frac{n-k}{n}P$ en $x = 1$, puis mettre $(x-1)$ en facteur dans $P$ autant de fois que possible.

> [!INDICATION]
> c), d) Reporter $P = (x-1)^r R$ dans l'égalité, simplifier par $(x-1)^r$, puis évaluer en $x = 1$.

#### Solution
**a)** Comme $n - k \in [\![1,n-1]\!]$, le réel $\frac{n-k}{n}$ est une valeur propre de $M_n$ (Q6 b)), donc de $F_n$ : il existe un polynôme $P$ non nul de $\mathbb{R}_{n-1}[x]$ tel que $F_n(P) = \frac{n-k}{n}P$.

**b)** En $x = 1$, $F_n(P)(1) = P(1)$. L'égalité $F_n(P) = \frac{n-k}{n}P$ donne donc $\frac{k}{n}\,P(1) = 0$, et comme $k \neq 0$ :

$$\boxed{P(1) = 0}$$

$P$ est non nul et admet $1$ pour racine. Soit $r$ le plus grand entier tel que $(x-1)^r$ divise $P$ : on a $r \geqslant 1$, $r \leqslant \deg P \leqslant n-1$, et $P(x) = (x-1)^r R(x)$ avec $R$ polynôme de degré $\deg P - r \leqslant n-2$. Enfin $R(1) \neq 0$, sinon $(x-1)^{r+1}$ diviserait $P$. Ainsi $r \in [\![1,n-1]\!]$, $R \in \mathbb{R}_{n-2}[x]$ et $R(1) \neq 0$.

**c)** On dérive : $P'(x) = r(x-1)^{r-1}R(x) + (x-1)^r R'(x)$. Donc :

$$F_n(P)(x) = \frac{n-r}{n}(x-1)^r R(x) - \frac1n (x-1)^{r+1}R'(x)$$

L'égalité $F_n(P) = \frac{n-k}{n}P$ s'écrit alors, pour tout réel $x$ :

$$(x-1)^r\Bigl[(k-r)\,R(x) - (x-1)\,R'(x)\Bigr] = 0$$

Le polynôme entre crochets s'annule pour tout $x \neq 1$ : il a une infinité de racines, il est nul. Pour tout réel $x$ :

$$(k-r)\,R(x) = (x-1)\,R'(x)$$

En $x = 1$ : $(k-r)\,R(1) = 0$ avec $R(1) \neq 0$, donc :

$$\boxed{r = k}$$

**d)** La relation précédente devient $(x-1)R'(x) = 0$ pour tout $x$. Donc $R'$ s'annule en tout $x \neq 1$ : $R'$ est nul et **$R$ est constant** (non nul).

**e)** D'après **b)**, **c)**, **d)**, tout vecteur propre associé à $\frac{n-k}{n}$ est de la forme $c\,(x-1)^k$ avec $c \neq 0$ ; avec Q6 d), c'est vrai aussi pour $k = 0$. La famille $\bigl((x-1)^k\bigr)_{0 \leqslant k \leqslant n-1}$ est formée de $n$ vecteurs propres associés à $n$ valeurs propres deux à deux distinctes : elle est libre, de cardinal $n = \dim \mathbb{R}_{n-1}[x]$.

$$\boxed{\bigl(1,\ x-1,\ (x-1)^2,\ \dots,\ (x-1)^{n-1}\bigr) \text{ est une base de vecteurs propres de } F_n}$$

avec $F_n\bigl((x-1)^k\bigr) = \frac{n-k}{n}(x-1)^k$ pour tout $k \in [\![0,n-1]\!]$.

> [!METHODE]
> Une égalité entre fonctions polynomiales vraie pour tout $x \neq 1$ est vraie partout : un polynôme qui a une infinité de racines est nul.

### Q8
> [!INDICATION]
> a) Regarder les degrés des $V_k$, ou utiliser Q7 e).

> [!INDICATION]
> b) $V_k$ est un vecteur propre de $F_n$ : que devient-il quand on applique $F_n$ plusieurs fois ? Rédiger une récurrence sur $i$.

#### Solution
**a)** C'est la famille de Q7 e), qui est une base. Autre argument : $V_0, \dots, V_{n-1}$ sont $n$ polynômes de degrés deux à deux distincts ($\deg V_k = k$), donc forment une famille libre de $n$ vecteurs de $\mathbb{R}_{n-1}[x]$, de dimension $n$.

**b)** D'après Q7 e), $F_n(V_k) = \frac{n-k}{n}V_k$. Par récurrence sur $i$ : si $F_n^i(V_k) = \left(\frac{n-k}{n}\right)^i V_k$, alors par linéarité de $F_n^i$ :

$$F_n^{i+1}(V_k) = F_n^i\bigl(F_n(V_k)\bigr) = \frac{n-k}{n}\,F_n^i(V_k) = \left(\frac{n-k}{n}\right)^{i+1}V_k$$

$$\boxed{\forall i \in \mathbb{N}^*,\quad F_n^i(V_k) = \left(\frac{n-k}{n}\right)^i V_k}$$

### Q9
> [!INDICATION]
> a) Écrire $x = (x-1) + 1$ et appliquer la formule du binôme.

> [!INDICATION]
> b) Appliquer $F_n$ à la décomposition de $U_1$, par linéarité, et raisonner par récurrence sur $j$. c) Évaluer en $0$.

#### Solution
**a)** Par la formule du binôme appliquée à $x = (x-1) + 1$ :

$$\boxed{U_1(x) = \bigl((x-1)+1\bigr)^{n-1} = \sum_{k=0}^{n-1}\binom{n-1}{k}(x-1)^k = \sum_{k=0}^{n-1}\binom{n-1}{k}V_k(x)}$$

**b)** La relation $U_{j+1} = F_n(U_j)$ sert pour $j \geqslant 1$ ($U_0$ n'est pas défini). Montrons par récurrence sur $j \in \mathbb{N}^*$ :

$$\boxed{U_j = \sum_{k=0}^{n-1}\binom{n-1}{k}\left(\frac{n-k}{n}\right)^{j-1}V_k}$$

Pour $j = 1$, c'est **a)**. Si c'est vrai au rang $j$, alors par linéarité de $F_n$ et comme $F_n(V_k) = \frac{n-k}{n}V_k$ :

$$U_{j+1} = F_n(U_j) = \sum_{k=0}^{n-1}\binom{n-1}{k}\left(\frac{n-k}{n}\right)^{j}V_k$$

ce qui est la formule au rang $j+1$.

**c)** On évalue en $0$, avec $V_k(0) = (-1)^k$ :

$$\boxed{\forall j \in \mathbb{N}^*,\quad U_j(0) = \sum_{k=0}^{n-1}\binom{n-1}{k}\left(\frac{n-k}{n}\right)^{j-1}(-1)^k}$$

> [!METHODE]
> Pour calculer les itérés d'un endomorphisme diagonalisable, on décompose le vecteur de départ sur une base de vecteurs propres : chaque coordonnée est multipliée par la valeur propre à chaque étape.

## Partie III — Nombre de sites ayant reçu une commande

La formule des probabilités totales donne une relation de récurrence sur la loi de $X_j$, que le polynôme $G_j$ traduit par $G_{j+1} = F_n(G_j)$. Les résultats de la Partie II peuvent être admis pour traiter cette partie.

### Q10
> [!INDICATION]
> Question de cours : préciser l'hypothèse (système complet d'événements) et les deux écritures de la formule.

#### Solution
Soit $(A_i)_{i \in I}$ un système complet d'événements ($I$ fini ou dénombrable). Pour tout événement $B$ :

$$\boxed{\mathbb{P}(B) = \sum_{i \in I} \mathbb{P}(B \cap A_i)}$$

et, si $\mathbb{P}(A_i) \neq 0$ pour tout $i$ :

$$\boxed{\mathbb{P}(B) = \sum_{i \in I} \mathbb{P}(A_i)\,\mathbb{P}(B \mid A_i)}$$

### Q11
> [!INDICATION]
> a), b) Sachant le nombre de sites déjà choisis, à quelle condition sur le choix du client $j+1$ a-t-on $X_{j+1} = k$ ?

> [!INDICATION]
> c) De combien $X_{j+1}$ peut-il différer de $X_j$ ?

> [!INDICATION]
> d) Formule des probabilités totales avec le système complet $([X_j = i])_{1 \leqslant i \leqslant n}$ : seuls deux termes de la somme sont non nuls.

#### Solution
Une nouvelle commande ajoute au plus un site à ceux déjà choisis : $X_{j+1} = X_j$ si le client $j+1$ choisit un site déjà choisi, $X_{j+1} = X_j + 1$ sinon. Ce client choisit son site au hasard parmi les $n$, indépendamment des choix précédents.

**a)** Comme $1 \leqslant k \leqslant \min(j,n)$, l'événement $[X_j = k]$ est de probabilité non nulle. S'il est réalisé, $[X_{j+1} = k]$ signifie que le client $j+1$ choisit l'un des $k$ sites déjà choisis :

$$\boxed{\mathbb{P}(X_{j+1} = k \mid X_j = k) = \frac{k}{n}}$$

**b)** Si $[X_j = k-1]$ est réalisé, $[X_{j+1} = k]$ signifie que le client $j+1$ choisit l'un des $n-(k-1)$ sites non encore choisis :

$$\boxed{\mathbb{P}(X_{j+1} = k \mid X_j = k-1) = \frac{n-k+1}{n}}$$

**c)** Si $[X_j = i]$ est réalisé, $X_{j+1}$ vaut $i$ ou $i+1$. Comme $i \neq k$ et $i \neq k-1$, on a $k \notin \{i, i+1\}$ (la probabilité conditionnelle a un sens dès que $\mathbb{P}(X_j = i) \neq 0$) :

$$\boxed{\mathbb{P}(X_{j+1} = k \mid X_j = i) = 0}$$

**d)** $X_j$ prend ses valeurs dans $[\![1,n]\!]$, donc $([X_j = i])_{1 \leqslant i \leqslant n}$ est un système complet d'événements. Soit $k \in [\![1,n]\!]$. Par la formule des probabilités totales :

$$\mathbb{P}(X_{j+1} = k) = \sum_{i=1}^{n} \mathbb{P}\bigl([X_{j+1} = k] \cap [X_j = i]\bigr)$$

Pour $i \notin \{k, k-1\}$, l'événement $[X_{j+1} = k] \cap [X_j = i]$ est impossible. Si $\mathbb{P}(X_j = k) \neq 0$, **a)** donne $\mathbb{P}([X_{j+1} = k] \cap [X_j = k]) = \frac{k}{n}\,\mathbb{P}(X_j = k)$ ; cette égalité reste vraie (elle s'écrit $0 = 0$) si $\mathbb{P}(X_j = k) = 0$. De même avec **b)** pour $i = k-1$ ; pour $k = 1$, $[X_j = 0]$ est impossible et le terme est nul. Donc :

$$\boxed{\forall k \in [\![1,n]\!],\quad \mathbb{P}(X_{j+1} = k) = \frac{k}{n}\,\mathbb{P}(X_j = k) + \frac{n-k+1}{n}\,\mathbb{P}(X_j = k-1)}$$

> [!PIEGE]
> Une probabilité conditionnelle n'a de sens que si l'on conditionne par un événement de probabilité non nulle : d'où les hypothèses $k \leqslant j$ de l'énoncé, et l'intérêt d'écrire en d) la formule des probabilités totales avec des intersections.

### Q12
> [!INDICATION]
> a) Combien de sites ont reçu une commande après une seule commande ?

> [!INDICATION]
> b) Écrire $G_j$ comme combinaison linéaire des $P_k$, appliquer $F_n$ par linéarité avec Q4, puis changer d'indice pour reconnaître Q11 d).

> [!INDICATION]
> c), d), e) Deux suites de même premier terme et de même relation de récurrence sont égales. Évaluer ensuite en $0$. Pour e), que vaut $\mathbb{P}(X_j = n)$ quand $j < n$ ?

#### Solution
**a)** Après une seule commande, exactement un site a reçu une commande : $X_1$ est la variable certaine égale à $1$.

$$\boxed{\mathbb{P}(X_1 = 1) = 1 \quad \text{et} \quad G_1(x) = x^{n-1}}$$

**b)** Avec les notations de la Partie II, $G_j = \sum_{k=1}^{n} \mathbb{P}(X_j = k)\,P_k$. Par linéarité de $F_n$, puis Q4 b) et c) (où $Q_n = P_n = \frac{n}{n}P_n$) :

$$\begin{aligned} F_n(G_j) &= \sum_{k=1}^{n} \mathbb{P}(X_j = k)\,Q_k \\ &= \sum_{k=1}^{n} \frac{k}{n}\,\mathbb{P}(X_j = k)\,P_k + \sum_{k=1}^{n-1} \frac{n-k}{n}\,\mathbb{P}(X_j = k)\,P_{k+1} \\ &= \sum_{k=1}^{n} \frac{k}{n}\,\mathbb{P}(X_j = k)\,P_k + \sum_{k=2}^{n} \frac{n-k+1}{n}\,\mathbb{P}(X_j = k-1)\,P_k \end{aligned}$$

Comme $\mathbb{P}(X_j = 0) = 0$, la seconde somme peut commencer à $k = 1$. D'après Q11 d) :

$$F_n(G_j) = \sum_{k=1}^{n} \mathbb{P}(X_{j+1} = k)\,P_k$$

$$\boxed{\forall j \in \mathbb{N}^*,\quad G_{j+1} = F_n(G_j)}$$

**c)** $G_1 = U_1$ (tous deux égaux à $x^{n-1}$) et, si $G_j = U_j$, alors $G_{j+1} = F_n(G_j) = F_n(U_j) = U_{j+1}$. Par récurrence : **$G_j = U_j$ pour tout $j \in \mathbb{N}^*$.**

**d)** Dans $G_j(0)$, seul le terme $k = n$ (terme constant) subsiste : $G_j(0) = \mathbb{P}(X_j = n)$. Avec **c)** et Q9 c) :

$$\boxed{\mathbb{P}(X_j = n) = U_j(0) = \sum_{k=0}^{n-1}\binom{n-1}{k}\left(\frac{n-k}{n}\right)^{j-1}(-1)^k}$$

**e)** Si $1 \leqslant j < n$, les $j$ commandes concernent au plus $j$ sites, donc $\mathbb{P}(X_j = n) = 0$. Comme $1 - \frac{k}{n} = \frac{n-k}{n}$, **d)** donne :

$$\boxed{\sum_{k=0}^{n-1}\binom{n-1}{k}\left(1 - \frac{k}{n}\right)^{j-1}(-1)^k = 0}$$

### Q13
> [!INDICATION]
> a) Combien de valeurs $X_j$ prend-elle ? c) Dériver $G_j$ terme à terme, évaluer en $1$, puis séparer $n - k$ en deux sommes.

> [!INDICATION]
> d), e) Dériver la relation $G_{j+1}(x) = G_j(x) + \frac{1-x}{n}G_j'(x)$ et l'évaluer en $1$ ; le premier terme vient de $G_1$.

#### Solution
**a)** $X_j$ ne prend qu'un nombre fini de valeurs (dans $[\![1,n]\!]$) : **elle admet une espérance**.

**b)** La somme des probabilités de la loi de $X_j$ vaut $1$ :

$$\boxed{G_j(1) = \sum_{k=1}^{n} \mathbb{P}(X_j = k) = 1}$$

**c)** Pour tout réel $x$, $G_j'(x) = \sum_{k=1}^{n-1} (n-k)\,\mathbb{P}(X_j = k)\,x^{n-k-1}$. En $x = 1$ (le terme $k = n$ est nul) :

$$G_j'(1) = \sum_{k=1}^{n} (n-k)\,\mathbb{P}(X_j = k) = n\sum_{k=1}^{n}\mathbb{P}(X_j = k) - \sum_{k=1}^{n} k\,\mathbb{P}(X_j = k)$$

$$\boxed{G_j'(1) = n - \mathbb{E}(X_j)}$$

**d)** D'après Q12 b), $G_{j+1}(x) = G_j(x) + \frac{1-x}{n}G_j'(x)$ pour tout réel $x$. En dérivant :

$$G_{j+1}'(x) = G_j'(x) - \frac1n G_j'(x) + \frac{1-x}{n}G_j''(x)$$

En $x = 1$ :

$$\boxed{G_{j+1}'(1) = \left(1 - \frac1n\right)G_j'(1)}$$

**La suite $(G_j'(1))_{j \in \mathbb{N}^*}$ est géométrique, de raison $1 - \frac1n$.**

**e)** $G_1(x) = x^{n-1}$ donne $G_1'(1) = n - 1$, donc $G_j'(1) = (n-1)\left(1 - \frac1n\right)^{j-1} = n\left(1 - \frac1n\right)^{j}$. Avec **c)** :

$$\boxed{\mathbb{E}(X_j) = n\left[1 - \left(1 - \frac1n\right)^{j}\right]}$$

**f)** Comme $0 < 1 - \frac1n < 1$, $\left(1 - \frac1n\right)^j$ tend vers $0$ :

$$\boxed{\lim_{j\to+\infty} \mathbb{E}(X_j) = n}$$

C'est conforme à l'intuition : quand le nombre de commandes devient très grand, chaque site finit par être choisi, et le nombre de sites ayant reçu une commande s'approche du nombre total $n$ de sites. La formule se lit aussi directement : $\left(1 - \frac1n\right)^j$ est la probabilité qu'un site donné n'ait reçu aucune des $j$ commandes.

> [!METHODE]
> Un polynôme générateur se lit en $1$ : sa valeur donne la somme des probabilités, sa dérivée donne l'espérance (ici à un changement d'indice près, car l'exposant est $n-k$).

## Partie IV — Temps d'attente du dernier site

Loi et espérance du temps d'attente $T$. Les formules à établir sont données par l'énoncé, ce qui permet d'avancer même sans avoir tout démontré.

### Q14
> [!INDICATION]
> a) Traduire en français l'événement $[T \leqslant j]$.

> [!INDICATION]
> b) Exprimer $[T = j+1]$ à l'aide de $[T \leqslant j+1]$ et $[T \leqslant j]$, utiliser Q12 d) à deux rangs consécutifs, puis mettre $\left(1-\frac{k}{n}\right)^{j-1}$ en facteur.

#### Solution
**a)** $[T \leqslant j]$ est réalisé si et seulement si les $n$ sites ont tous été choisis au cours des $j$ premières commandes, c'est-à-dire si et seulement si $X_j = n$ :

$$\boxed{[T \leqslant j] = [X_j = n]}$$

**b)** Comme $[T \leqslant j] \subset [T \leqslant j+1]$ et $[T = j+1] = [T \leqslant j+1] \setminus [T \leqslant j]$ :

$$\mathbb{P}(T = j+1) = \mathbb{P}(X_{j+1} = n) - \mathbb{P}(X_j = n)$$

Avec Q12 d) aux rangs $j+1$ et $j$, et $\frac{n-k}{n} = 1 - \frac{k}{n}$ :

$$\begin{aligned} \mathbb{P}(T = j+1) &= \sum_{k=0}^{n-1}\binom{n-1}{k}(-1)^k\left(1-\frac{k}{n}\right)^{j-1}\left[\left(1-\frac{k}{n}\right) - 1\right] \\ &= \sum_{k=0}^{n-1}\binom{n-1}{k}(-1)^{k-1}\,\frac{k}{n}\left(1-\frac{k}{n}\right)^{j-1} \end{aligned}$$

Le terme $k = 0$ est nul :

$$\boxed{\mathbb{P}(T = j+1) = \sum_{k=1}^{n-1}(-1)^{k-1}\binom{n-1}{k}\frac{k}{n}\left(1-\frac{k}{n}\right)^{j-1}}$$

### Q15
> [!INDICATION]
> a) Écrire $\mathbb{E}(T-1)$ comme somme d'une série, remplacer $\mathbb{P}(T = j+1)$ par Q14 b) et reconnaître, pour chaque $k$, une série géométrique dérivée.

> [!INDICATION]
> b) Formule du binôme pour $\bigl((x-1)+1\bigr)^{n-1}$, puis somme géométrique ; le cas $x = 1$ se traite à part.

> [!INDICATION]
> c) Intégrer l'égalité de b) sur $[0,1]$.

#### Solution
**a)** Il faut au moins $n \geqslant 2$ commandes pour atteindre les $n$ sites, donc $T - 1$ prend ses valeurs dans $\mathbb{N}^*$. Sous réserve de convergence :

$$\mathbb{E}(T-1) = \sum_{j=1}^{+\infty} j\,\mathbb{P}(T = j+1)$$

Pour $k \in [\![1,n-1]\!]$, le réel $q_k = 1 - \frac{k}{n}$ appartient à $]0,1[$, donc la série géométrique dérivée converge :

$$\sum_{j=1}^{+\infty} j\,q_k^{\,j-1} = \frac{1}{(1-q_k)^2} = \frac{n^2}{k^2}$$

D'après Q14 b), la série de terme général $j\,\mathbb{P}(T = j+1)$, à termes positifs, est une combinaison linéaire de $n-1$ séries convergentes : elle converge, $T - 1$ admet une espérance et :

$$\mathbb{E}(T-1) = \sum_{k=1}^{n-1}(-1)^{k-1}\binom{n-1}{k}\frac{k}{n}\times\frac{n^2}{k^2}$$

$$\boxed{\mathbb{E}(T-1) = n\sum_{k=1}^{n-1}\binom{n-1}{k}\frac{(-1)^{k-1}}{k}}$$

**b)** Soit $x \in [0,1[$. Par la formule du binôme, $\sum_{k=0}^{n-1}\binom{n-1}{k}(x-1)^k = \bigl((x-1)+1\bigr)^{n-1} = x^{n-1}$, donc :

$$\sum_{k=1}^{n-1}\binom{n-1}{k}(x-1)^k = x^{n-1} - 1$$

En divisant par $x - 1 \neq 0$ et en reconnaissant une somme géométrique :

$$\sum_{k=1}^{n-1}\binom{n-1}{k}(x-1)^{k-1} = \frac{x^{n-1}-1}{x-1} = \sum_{k=1}^{n-1}x^{k-1}$$

Pour $x = 1$, seul le terme $k = 1$ du membre de gauche est non nul et vaut $\binom{n-1}{1} = n-1$ ; le membre de droite vaut aussi $n-1$. Donc :

$$\boxed{\forall x \in [0,1],\quad \sum_{k=1}^{n-1}\binom{n-1}{k}(x-1)^{k-1} = \sum_{k=1}^{n-1}x^{k-1}}$$

**c)** On intègre l'égalité de **b)** sur $[0,1]$. Pour $k \geqslant 1$ :

$$\int_0^1 (x-1)^{k-1}\,\mathrm{d}x = \left[\frac{(x-1)^k}{k}\right]_0^1 = \frac{(-1)^{k-1}}{k}$$

$$\int_0^1 x^{k-1}\,\mathrm{d}x = \frac1k$$

Par linéarité de l'intégrale :

$$\sum_{k=1}^{n-1}\binom{n-1}{k}\frac{(-1)^{k-1}}{k} = \sum_{k=1}^{n-1}\frac1k$$

Avec **a)**, $\mathbb{E}(T-1) = n\sum_{k=1}^{n-1}\frac1k$. Par linéarité de l'espérance, $\mathbb{E}(T) = \mathbb{E}(T-1) + 1$, et $1 = n \times \frac1n$ :

$$\boxed{\mathbb{E}(T) = n\sum_{k=1}^{n}\frac1k}$$

Contrôle pour $n = 2$ : $\mathbb{E}(T) = 2\left(1 + \frac12\right) = 3$, soit une première commande puis en moyenne deux commandes pour atteindre l'autre site.

> [!METHODE]
> Pour transformer une somme alternée de coefficients binomiaux divisés par $k$, on la fait apparaître comme l'intégrale d'une identité polynomiale : $\frac1k$ est l'intégrale de $x^{k-1}$ sur $[0,1]$.

## Bilan

- **Méthodes à retenir.** Étudier une suite par la série télescopique de terme général $v_n - v_{n+1}$ et un développement limité (exercice, Q2 à Q4). Obtenir une relation de récurrence sur une suite d'intégrales par intégration par parties, puis une formule close par récurrence (Q9). Lire les valeurs propres sur la diagonale d'une matrice triangulaire et conclure à la diagonalisabilité quand elles sont distinctes (problème, Q6). Calculer les itérés d'un endomorphisme sur une base de vecteurs propres (Q8, Q9). Traduire une récurrence sur une loi par une relation sur un polynôme générateur, lu en $0$ et en $1$ (Q12, Q13).
- **Prérequis à revoir.** Développement limité de $\ln(1+x)$, séries de Riemann, inégalité $1 - x \leqslant e^{-x}$, définition d'une densité, formule de Koenig-Huygens, formule du binôme, formule des probabilités totales, série géométrique dérivée.
- **Questions transposables.** La Partie I de l'exercice est le début de la preuve de la formule de Stirling ; les $I_n$ sont des intégrales de type Wallis. Les Parties III et IV du problème traitent le problème du collectionneur : $\mathbb{E}(X_j) = n\left[1 - \left(1-\frac1n\right)^j\right]$ et $\mathbb{E}(T) = n\sum_{k=1}^{n}\frac1k$ se retrouvent dans de nombreux sujets.
- **Contrôles rapides.** Vérifier une formule générale sur les petites valeurs : $I_1 = \frac23$ et $I_2 = \frac{8}{15}$ pour Q9, $n = 2$ pour $M_n$ et pour $\mathbb{E}(T) = 3$.
