# BEL BL — Mathématiques (oral, tronc commun) — 18 juin, planche 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/af5291afdd365dae4102000cffdd21ada86ceb1a#diff-da4ac3e15ba8d59b0a5253a04fdb94474b573204b5ff919da4b8f1183c85f4e1) |

## Présentation du sujet

Les deux exercices de cette planche sont indépendants. Le premier mobilise la récurrence, les théorèmes de convergence des suites et les comparaisons. Le second utilise les noyaux, les sommes directes et les bases de vecteurs propres pour démontrer une diagonalisabilité.

La préparation dure 90 minutes et l’interrogation environ 30 minutes. Les deux exercices doivent être présentés, dans l’ordre de son choix. L’énoncé recommande 10 à 15 minutes pour l’exposé initial et fixe un maximum de 15 minutes pour ce temps de présentation.

Commencez par la récurrence et la factorisation. Gardez du temps pour les deux arguments à détailler au tableau, la convergence de l’écart et la décomposition en somme directe.

## Exercice 1

La suite auxiliaire $(v_n)$ mesure l’écart entre le cas général et le cas explicite de la question (1).

**Rappel de cours.** Une suite décroissante et minorée converge vers une limite finie. Pour démontrer qu’une suite tend vers $+\infty$, on peut la minorer à partir d’un certain rang par une suite qui tend vers $+\infty$.

### Q1

**(1) Cas où $u_1=1$**

> [!INDICATION]
> Calculez les deux termes qui suivent $u_1$. Pour tester la formule suggérée par ces premiers termes, injectez-la dans le quotient $n/u_n$.

#### Solution

Avec $u_1=1$, les premiers calculs donnent $u_2=2$ puis $u_3=3$.

L’égalité $u_n=n$ est vraie au rang $1$. Supposons-la vraie à un rang $n\ge 1$. Le quotient $n/u_n$ vaut alors $1$, si bien que

$$u_{n+1}=n+1.$$

Par récurrence, pour tout $n\ge 1$,

$$\boxed{u_n=n}.$$

### Q2

**(2) Croissance et divergence de $(u_n)$**

> [!INDICATION]
> Justifiez le signe des termes à partir de la condition initiale. Pour la croissance, étudiez la différence de deux termes consécutifs.

> [!INDICATION]
> Pour la divergence, mettez $u_n+n/u_n$ au même dénominateur. Complétez un carré à partir des termes $u_n^2$ et $n$ du numérateur.

#### Solution

Si $u_n\ge 1$, l’accroissement $n/u_n$ est défini et strictement positif. On obtient $u_{n+1}>u_n$ et le terme suivant est encore au moins égal à $1$. La condition initiale $u_1\ge 1$ garantit par récurrence que tous les termes sont définis et au moins égaux à $1$. **La suite $(u_n)$ est strictement croissante.**

En mettant la récurrence au même dénominateur, on obtient le numérateur $u_n^2+n$. Le carré $(u_n-\sqrt n)^2$ contient en plus le terme $-2u_n\sqrt n$. En compensant ce terme puis en divisant par $u_n$, on obtient

$$u_{n+1}=2\sqrt n+\frac{(u_n-\sqrt n)^2}{u_n}.$$

Le quotient est positif ou nul, donc

$$u_{n+1}\ge 2\sqrt n.$$

Comme $2\sqrt n$ tend vers $+\infty$, cette minoration au rang suivant donne

$$\boxed{\lim_{n\to\infty}u_n=+\infty}.$$

> [!PIEGE]
> Une suite strictement croissante peut avoir une limite finie, comme la suite de terme général $1-1/n$. Ici, la minoration par $2\sqrt n$ établit la divergence.

### Q3

**(3a) Récurrence vérifiée par $(v_n)$**

> [!INDICATION]
> Calculez $v_{n+1}-v_n$ à partir de la récurrence. Mettez l’expression au même dénominateur et reconnaissez l’écart demandé.

#### Solution

On suppose désormais $u_1>1$. Le changement de rang contribue pour $-1$ à l’accroissement de $v_n$, d’où

$$v_{n+1}-v_n=\frac{n}{u_n}-1.$$

Puisque $n-u_n=-v_n$, on en déduit

$$v_{n+1}-v_n=-\frac{v_n}{u_n}.$$

Pour tout $n\ge 1$, cette égalité donne

$$\boxed{v_{n+1}=v_n f(u_n)},$$

avec $f$ définie sur $]0,+\infty[$ par

$$\boxed{f(t)=1-\frac1t}.$$

### Q4

**(3b) Convergence de $(v_n)$**

> [!INDICATION]
> Situez $f(u_n)$ par rapport à $0$ et à $1$. Quel intérêt présente cet encadrement si l’on connaît le signe du terme initial $v_1$ ?

#### Solution

Chaque terme $u_n$ est au moins égal à $u_1$, lui-même strictement supérieur à $1$. L’inverse $1/u_n$ appartient donc à $]0,1[$, d’où

$$f(u_n)\in]0,1[.$$

Le terme initial $v_1=u_1-1$ est strictement positif. Si $v_n>0$, alors le produit $v_n f(u_n)$ est positif et strictement inférieur à $v_n$. Ainsi, par récurrence, pour tout $n\ge 1$,

$$v_{n+1}\in]0,v_n[.$$

**La suite $(v_n)$ est décroissante et minorée par zéro. Elle converge par le théorème de convergence monotone.**

> [!METHODE]
> Pour une récurrence multiplicative, vérifiez le signe initial et situez le facteur par rapport à $0$ et à $1$. Ces deux informations permettent ici d’obtenir ensemble la positivité et la monotonie.

### Q5

**(3c) Limite de $u_n/n$**

> [!INDICATION]
> Réécrivez le quotient à l’aide de $v_n$. Quelle conséquence de la convergence d’une suite permet de contrôler cette contribution après division par $n$ ?

#### Solution

En divisant $u_n=n+v_n$ par $n$, on trouve

$$\frac{u_n}{n}=1+\frac{v_n}{n}.$$

Comme $(v_n)$ converge, elle est bornée. Par sa positivité et sa décroissance, le quotient $v_n/n$ est positif et vérifie

$$\frac{v_n}{n}\le\frac{u_1-1}{n}.$$

Le majorant tend vers zéro. Par le théorème des gendarmes,

$$\lim_{n\to\infty}\frac{v_n}{n}=0.$$

On en déduit

$$\boxed{\lim_{n\to\infty}\frac{u_n}{n}=1}.$$

## Exercice 2

L’équation vérifiée par $f$ se factorise en une composition nulle. L’objectif est d’en déduire que les deux noyaux correspondants fournissent une base de vecteurs propres.

**Rappel de cours.** Un endomorphisme est diagonalisable si et seulement si l’espace admet une base de vecteurs propres. Les vecteurs non nuls de $\ker(f-\lambda\,\mathrm{Id})$ sont des vecteurs propres associés à $\lambda$.

### Q6

**(1) Factorisation**

> [!INDICATION]
> Factorisez d’abord le polynôme $X^2-8X+15$. Vous pouvez chercher deux nombres dont vous connaissez la somme et le produit.

#### Solution

Le polynôme se factorise sous la forme

$$X^2-8X+15=(X-3)(X-5).$$

Pour passer à l’endomorphisme $f$, les produits deviennent des compositions et le terme constant est multiplié par $\mathrm{Id}$. En effet, l’identité commute avec $f$, ce qui donne

$$(f-a\,\mathrm{Id})\circ(f-b\,\mathrm{Id})=f\circ f-(a+b)f+ab\,\mathrm{Id}.$$

Une somme de $8$ et un produit de $15$ redonnent les coefficients demandés. On peut prendre

$$\boxed{(a,b)=(3,5)}.$$

### Q7

**(2) Diagonalisabilité sous l’hypothèse de somme directe**

> [!INDICATION]
> Choisissez une base de chacun des deux noyaux. Utilisez l’hypothèse de somme directe pour comprendre ce que donne leur réunion, puis calculez l’action de $f$ sur les vecteurs choisis.

#### Solution

Soient $a$ et $b$ deux réels distincts vérifiant la factorisation de (1). Posons $E_a=\ker(f-a\,\mathrm{Id})$ et $E_b=\ker(f-b\,\mathrm{Id})$. On suppose dans cette question

$$\mathbb R^n=E_a\oplus E_b.$$

Prenons une base de chaque noyau. Leur réunion engendre $\mathbb R^n$ par l’hypothèse de somme directe. Une relation entre les deux bases ferait apparaître deux combinaisons linéaires opposées, chacune dans l’intersection des noyaux. Ces combinaisons sont donc nulles, et la liberté des bases annule leurs coefficients. La famille obtenue est une base $\mathcal B$.

Pour un vecteur $x$ du premier noyau, la relation $(f-a\,\mathrm{Id})(x)=0$ donne $f(x)=ax$. Sur le second noyau, $f$ agit par multiplication par $b$. Si $p$ et $q$ désignent les dimensions respectives de $E_a$ et de $E_b$, on obtient

$$\operatorname{Mat}_{\mathcal B}(f)=\begin{pmatrix}a I_p&0\\0&b I_q\end{pmatrix}.$$

Si l’un des noyaux est réduit à zéro, seul le bloc de l’autre noyau figure dans la matrice. **Dans tous les cas, $f$ est diagonalisable.**

### Q8

**(3a) Intersection des noyaux**

> [!INDICATION]
> Pour un vecteur dans les deux noyaux, écrivez son image par $f$ de deux façons. Soustrayez les deux relations et exploitez le fait que $a$ et $b$ sont distincts.

#### Solution

Soit $x\in E_a\cap E_b$. La première appartenance donne $f(x)=ax$ et la deuxième donne $f(x)=bx$. On obtient donc

$$(a-b)x=0.$$

Comme $a$ et $b$ sont distincts, on obtient $x=0$. Le vecteur nul appartient aux deux noyaux, donc

$$\boxed{E_a\cap E_b=\{0\}}.$$

### Q9

**(3b) Décomposition en somme directe**

> [!INDICATION]
> Pour un vecteur arbitraire $x$, utilisez la composition nulle pour fabriquer des vecteurs qui appartiennent aux noyaux cherchés. Examinez aussi la composition dans l’ordre inverse.

> [!INDICATION]
> Calculez la différence des deux facteurs. Appliquez-la à $x$ pour chercher comment recombiner les vecteurs construits.

#### Solution

Notons $A=f-a\,\mathrm{Id}$ et $B=f-b\,\mathrm{Id}$. L’équation donnée et la factorisation de (1) impliquent

$$A\circ B=0.$$

La différence des deux facteurs vaut

$$B-A=(a-b)\,\mathrm{Id}.$$

Comme $B$ est la somme de $A$ et d’un multiple de l’identité, les facteurs commutent et $B\circ A$ est également nul.

Fixons $x\in\mathbb R^n$. L’égalité $A(B(x))=0$ place $B(x)$ dans $E_a$. L’égalité $B(A(x))=0$ place $A(x)$ dans $E_b$. Comme $a\ne b$, on peut définir

$$x_a=\frac{B(x)}{a-b}$$

et

$$x_b=\frac{A(x)}{b-a}.$$

Ces multiples de $B(x)$ et de $A(x)$ appartiennent donc aux noyaux respectifs. En appliquant l’égalité $B-A=(a-b)\,\mathrm{Id}$ à $x$, on trouve

$$x_a+x_b=x.$$

Tout vecteur de $\mathbb R^n$ se décompose ainsi en une somme d’un vecteur de $E_a$ et d’un vecteur de $E_b$. L’intersection est réduite à zéro d’après (3a), ce qui donne

$$\boxed{\mathbb R^n=\ker(f-a\,\mathrm{Id})\oplus\ker(f-b\,\mathrm{Id})}.$$

L’hypothèse de (2) est établie, donc $f$ est diagonalisable.

> [!METHODE]
> Pour retrouver la formule de $x_a$, partez de la décomposition cherchée et appliquez $f-b\,\mathrm{Id}$ aux deux composantes. Le terme de $E_b$ est annulé et celui de $E_a$ est multiplié par $a-b$. La composition nulle permet ensuite de vérifier l’appartenance de la composante ainsi obtenue.

## Bilan

Pour une suite récurrente, vérifiez le domaine de définition et étudiez les accroissements. Lorsqu’un cas particulier donne une formule explicite, cherchez une récurrence pour l’écart à cette formule.

Pour une somme directe, vérifiez que l’intersection est réduite à zéro et décomposez un vecteur quelconque. À l’oral, entraînez-vous à retrouver les composantes en soustrayant les deux facteurs, puis à expliquer comment la décomposition donne une base de vecteurs propres.
