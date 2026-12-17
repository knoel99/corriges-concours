# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cab9d33dea126062212e71c2fb02d08955813404#diff-a214f5688beb1591803054cb2b4f6355f038e02ded661b675a7a56657aae91cf) |

## Présentation du sujet

Épreuve « Mathématiques 2 S (ESCP-HEC) » de la Banque commune d'épreuves (BCE), filière ECS, session 2020. Le sujet 283 comporte 14 questions à traiter en quatre heures, sans calculatrice.

Que reste-t-il à apprendre sur un paramètre quand on connaît déjà la somme des observations ? Pour un échantillon de Bernoulli, on peut répondre en comptant les façons de placer les succès. Pour un échantillon de Poisson, la même question conduit à comparer la précision de tous les estimateurs sans biais.

La première partie donne deux outils d’analyse. Le premier sert au calcul d’un biais en partie II et le second à la preuve d’unicité en fin de partie IV. La partie III relie le conditionnement à une simulation Scilab. Les questions 3, 8 et 10 permettent de retrouver le sens des calculs à partir de lois usuelles. Réserver du temps à la dernière partie, où il faut enchaîner trois arguments distincts pour prouver l’optimalité.

On abrège le vecteur des observations aléatoires en $\mathbf X=(X_1,\ldots,X_n)$ et sa réalisation en $\mathbf x=(x_1,\ldots,x_n)$. Le paramètre $\theta$ est fixé pour chaque calcul de probabilité. Une statistique doit pouvoir se calculer à partir du seul échantillon.

## Partie 1 — Développements en série

En question 1, on peut intégrer une somme finie puis contrôler le reste. La question 2 utilise la même idée de majoration pour isoler les premiers coefficients d’une série.

### Q1

> [!INDICATION]
> Pour la convergence, chercher une série géométrique majorante. Pour la somme, partir de l’identité finie de la question b).

> [!INDICATION]
> Sur le segment d’intégration, majorer le facteur $1/(1-t)$ par une constante indépendante de $m$.

#### Solution

**a)** Pour $0<x<1$ et $k\ge 1$, on a $0\le x^k/k\le x^k$. La série géométrique de raison $x$ converge. Par comparaison, **la série proposée converge**.

**b)** Pour $m\ge 1$ et $0<t<1$, la somme géométrique finie donne

$$
(1-t)\sum_{k=0}^{m-1}t^k=1-t^m.
$$

En divisant par $1-t$ et en réordonnant, on obtient

$$
\boxed{\frac{1}{1-t}=\frac{t^m}{1-t}+\sum_{k=0}^{m-1}t^k}.
$$

**c)** Sur $[0,x]$, on a $1-t\ge 1-x>0$. L’intégrande est donc positif ou nul et l’on obtient

$$
\begin{aligned}
I_m&=\int_0^x\frac{t^m}{1-t}\,dt\\
&\le \frac{1}{1-x}\int_0^x t^m\,dt\\
&=\frac{x^{m+1}}{(m+1)(1-x)}.
\end{aligned}
$$

Le majorant tend vers zéro, donc $\boxed{I_m\to 0}$.

**d)** L’identité de b) reste vraie en $0$. En l’intégrant sur $[0,x]$ et en décalant l’indice, on trouve

$$
-\ln(1-x)=I_m+\sum_{k=1}^{m}\frac{x^k}{k}.
$$

Le passage à la limite, justifié par a) et c), donne

$$
\boxed{\sum_{k=1}^{+\infty}\frac{x^k}{k}=-\ln(1-x)}.
$$

> [!PIEGE]
> La limite nulle du terme général ne suffit pas à prouver la convergence d’une série. La comparaison de a) utilise à la fois la positivité et la convergence de la majorante.

### Q2

> [!INDICATION]
> Comparer chaque terme en valeur absolue au terme correspondant en $c$, y compris aux deux extrémités du segment.

> [!INDICATION]
> Dans la somme à partir du rang $m+1$, conserver les $m+1$ premiers facteurs $|x|$ avant de majorer les autres.

> [!INDICATION]
> S’il existe un coefficient non nul, choisir le premier et examiner le quotient de $f(x)$ par la puissance correspondante quand $x$ tend vers zéro par valeurs positives.

#### Solution

**a)** Pour $|x|\le c$, on a $|a_kx^k|\le |a_k|c^k$. Par hypothèse, la série des majorants converge. La série définissant $f$ converge donc absolument **sur tout le segment $[-c,c]$**, extrémités comprises.

**b)** Comme $c>0$, le nombre $M_m$ est fini pour tout entier $m\ge 0$. C’est le reste de la série de terme général $|a_k|c^k$ multiplié par $c^{-m-1}$.

Pour $k\ge m+1$ et $|x|\le c$, on a $|x|^k\le |x|^{m+1}c^{k-m-1}$. L’inégalité triangulaire donne ainsi

$$
\begin{aligned}
\left|\sum_{k=m+1}^{+\infty}a_kx^k\right|
&\le\sum_{k=m+1}^{+\infty}|a_k|\,|x|^k\\
&\le M_m|x|^{m+1}.
\end{aligned}
$$

**c)** Pour $x\ne 0$, la valeur absolue du reste divisée par $|x|^m$ est majorée par $M_m|x|$, qui tend vers zéro. Pour tout $m\ge 1$, il vient donc, au voisinage de zéro,

$$
\boxed{f(x)=a_0+\sum_{k=1}^{m}a_kx^k+o(x^m)}.
$$

**d)** Supposons $f$ nulle sur $]0,c]$. Si un coefficient est non nul, soit $p$ le plus petit indice correspondant. En appliquant b) avec $m=p$ et en divisant par $x^p$ pour $0<x\le c$, on obtient

$$
\left|\frac{f(x)}{x^p}-a_p\right|\le M_p x.
$$

Ainsi $|a_p|\le M_p x$ pour tout $x$ de cet intervalle. En faisant tendre $x$ vers zéro à droite, on obtient $a_p=0$, contradiction. **Tous les coefficients sont donc nuls.**

> [!METHODE]
> La majoration de b) fonctionne aussi pour $p=0$. Elle évite de supposer que $f(0)$ est nul. En 14.d, on appliquera cette unicité à la différence de deux séries.

## Partie II — Estimateur du maximum de vraisemblance, un exemple

La moyenne des inverses et l’inverse de la moyenne se ressemblent. Pour les départager, on étudie d’abord leurs espérances, puis leurs limites en probabilité. La question 5 explique le choix du second estimateur.

On fixe $\theta\in]0,1[$ et on note $\overline X=\frac1n\sum_{i=1}^n X_i$.

### Q3

> [!INDICATION]
> Repérer la première valeur possible de $X$. Calculer séparément l’espérance et la variance de la moyenne en précisant où intervient l’indépendance.

#### Solution

**a)** Pour tout entier $k\ge 1$, la probabilité $P^\theta(X=k)=\theta(1-\theta)^{k-1}$ est celle d’un premier succès au rang $k$. Ainsi **$X$ suit la loi géométrique de paramètre $\theta$ sur $\mathbb N^*$**.

**b)** Chaque $X_i$ a pour espérance $1/\theta$. Par linéarité,

$$
\begin{aligned}
E^\theta(\overline X)&=\frac{1}{n}\sum_{i=1}^n E^\theta(X_i)\\
&=\frac1\theta.
\end{aligned}
$$

Ainsi $\overline X$ est **sans biais pour $1/\theta$**.

**c)** Le risque quadratique est donc la variance. Par indépendance et d’après la variance de la loi géométrique,

$$
\begin{aligned}
r_\theta(\overline X)&=V^\theta(\overline X)\\
&=\frac{1}{n^2}\sum_{i=1}^n V^\theta(X_i)\\
&=\boxed{\frac{1-\theta}{n\theta^2}}.
\end{aligned}
$$

### Q4

> [!INDICATION]
> Écrire l’espérance d’un seul terme de la moyenne à l’aide de la loi obtenue en 3.a. Adapter l’exposant pour utiliser 1.d.

> [!INDICATION]
> Pour le signe du biais, comparer le logarithme à sa tangente en $1$ et vérifier le signe du dénominateur.

#### Solution

**a)** Dans la moyenne $T=\frac1n\sum_{i=1}^n\frac1{X_i}$, les variables $1/X_i$ sont bornées par $1$ et de même loi. Par linéarité, puis par la formule de transfert et la question 1.d appliquée à $1-\theta\in]0,1[$,

$$
\begin{aligned}
E^\theta(T)&=E^\theta(1/X_1)\\
&=\sum_{k=1}^{+\infty}\frac{\theta(1-\theta)^{k-1}}{k}\\
&=\frac{\theta}{1-\theta}\sum_{k=1}^{+\infty}\frac{(1-\theta)^k}{k}\\
&=\boxed{\frac{\theta\ln\theta}{\theta-1}}.
\end{aligned}
$$

**b)** La statistique $T$ ne dépend que de l’échantillon. Son biais pour l’estimation de $\theta$ est

$$
b_\theta(T)=\frac{\theta}{1-\theta}\bigl(\theta-1-\ln\theta\bigr).
$$

La stricte concavité du logarithme donne $\ln\theta<\theta-1$ pour $0<\theta<1$. Le facteur $\theta/(1-\theta)$ est positif, donc $\boxed{b_\theta(T)>0}$.

> [!METHODE]
> Le calcul ne fait plus intervenir $n$. Augmenter la taille de l’échantillon réduit la dispersion de cette moyenne, mais laisse son biais inchangé.

### Q5

> [!INDICATION]
> Regrouper les puissances de $\theta$ et de $1-\theta$ dans le produit des probabilités individuelles.

> [!INDICATION]
> Le logarithme préserve l’ordre. Réduire la dérivée au même dénominateur et chercher où son signe change sur l’intervalle autorisé.

#### Solution

**a)** Posons $a=\sum_{i=1}^n x_i$. Par indépendance,

$$
\begin{aligned}
L(\mathbf x,\theta)&=\prod_{i=1}^n\bigl[\theta(1-\theta)^{x_i-1}\bigr]\\
&=\theta^n(1-\theta)^{a-n}.
\end{aligned}
$$

La vraisemblance est strictement positive, d’où

$$
\boxed{\ln L(\mathbf x,\theta)=n\ln\theta-(n-a)\ln(1-\theta)}.
$$

**b)** Si les $x_i$ ne valent pas tous $1$, on a $a>n$. La dérivée de $\ell(\theta)=\ln L(\mathbf x,\theta)$ vérifie

$$
\begin{aligned}
\ell'(\theta)&=\frac{n}{\theta}-\frac{a-n}{1-\theta}\\
&=\frac{n-a\theta}{\theta(1-\theta)}.
\end{aligned}
$$

Elle est strictement positive avant $n/a$ et strictement négative après. Comme $0<n/a<1$ et que le logarithme est strictement croissant, la vraisemblance atteint son **unique maximum** en

$$
\boxed{\widehat\theta=\frac{n}{\sum_{i=1}^n x_i}}.
$$

> [!PIEGE]
> Si toutes les observations valent $1$, la vraisemblance vaut $\theta^n$. Elle est strictement croissante sur $]0,1[$ et n’y atteint aucun maximum. La statistique $U$ de la question suivante reste définie sur cet échantillon.

### Q6

> [!INDICATION]
> Reconnaître le reste intégral de la formule de Taylor pour la fonction inverse. Identifier le point où la dérivée vaut $-\theta^2$.

> [!INDICATION]
> Remplacer $k$ par la somme des observations. La question 3.b permet de traiter le terme du premier degré.

> [!INDICATION]
> Pour la stricte positivité, étudier les deux ordres possibles des bornes puis choisir une valeur de la somme qui a une probabilité positive.

#### Solution

**a)** La fonction $f(t)=1/t$ est de classe $\mathcal C^2$ sur $]0,+\infty[$. Ses dérivées sont $f'(t)=-1/t^2$ et $f''(t)=2/t^3$.

Pour $k\ge n$, la formule de Taylor avec reste intégral à l’ordre un, de $1/\theta$ à $k/n$, donne

$$
\boxed{\frac nk=\theta-\theta^2\left(\frac kn-\frac1\theta\right)
+\int_{1/\theta}^{k/n}\left(\frac kn-t\right)\frac{2}{t^3}\,dt}.
$$

**b)** Posons $Z=\sum_{i=1}^n X_i$. Pour $y>0$, notons

$$
D_\theta(y)=\int_{1/\theta}^{y}(y-t)\frac{2}{t^3}\,dt.
$$

La statistique $U=n/Z$ est comprise entre $0$ et $1$. En remplaçant $k$ par $Z$ dans a), on obtient

$$
D_\theta(\overline X)=U-\theta+\theta^2\left(\overline X-\frac1\theta\right).
$$

Les termes de droite sont intégrables et la parenthèse est d’espérance nulle par 3.b. En prenant l’espérance, puis en appliquant la formule de transfert à $Z$, on obtient

$$
\begin{aligned}
b_\theta(U)&=E^\theta\bigl(D_\theta(\overline X)\bigr)\\
&=\boxed{\sum_{k=n}^{+\infty}P^\theta(Z=k)
\int_{1/\theta}^{k/n}\left(\frac kn-t\right)\frac{2}{t^3}\,dt}.
\end{aligned}
$$

**c)** Pour $y>1/\theta$, l’intégrande est positif à l’intérieur de l’intervalle. Pour $0<y<1/\theta$, il est négatif, mais les bornes sont inversées. Ainsi $D_\theta(y)\ge 0$, avec égalité seulement en $1/\theta$.

L’événement $[Z=n]$ signifie que toutes les observations valent $1$. Par indépendance, sa probabilité est $\theta^n>0$. Comme $1<1/\theta$, le terme d’indice $n$ est strictement positif. Donc $\boxed{b_\theta(U)>0}$.

> [!METHODE]
> On peut contrôler le signe par un calcul algébrique. En isolant le reste dans a) et en réduisant au même dénominateur, on trouve $D_\theta(y)=(1-\theta y)^2/y$.

### Q7

> [!INDICATION]
> Écrire les deux suites à partir des moyennes empiriques de $1/X_i$ et de $X_i$. Vérifier les hypothèses de la loi faible des grands nombres pour chacune.

> [!INDICATION]
> Comparer chaque limite à la cible. Pour l’inverse de la moyenne, exploiter la borne inférieure des $X_i$ pour majorer l’erreur.

#### Solution

Fixons $\theta\in]0,1[$. Les variables $1/X_i$ sont indépendantes, de même loi et bornées, donc de variance finie. Par la loi faible des grands nombres, leur moyenne $T_n$ converge en probabilité vers leur espérance $\mu_\theta$. D’après 4.a et 4.b,

$$
\begin{aligned}
\mu_\theta&=\frac{\theta\ln\theta}{\theta-1}\\
&>\theta.
\end{aligned}
$$

Pour $\varepsilon=(\mu_\theta-\theta)/3$, l’événement $|T_n-\mu_\theta|\le\varepsilon$ entraîne $|T_n-\theta|>\varepsilon$. Sa probabilité tend vers $1$. Ainsi **$(T_n)$ ne converge pas en probabilité vers $\theta$**.

Les $X_i$ sont indépendantes et de même loi, de variance finie d’après 3. Leur moyenne $\overline X_n$ converge donc en probabilité vers $1/\theta$. Comme $U_n=1/\overline X_n$ et $\overline X_n\ge 1$,

$$
\begin{aligned}
|U_n-\theta|&=\frac{\theta}{\overline X_n}\left|\overline X_n-\frac1\theta\right|\\
&\le\theta\left|\overline X_n-\frac1\theta\right|.
\end{aligned}
$$

On en déduit $\boxed{U_n\xrightarrow{P^\theta}\theta}$. **La suite $(U_n)$ est convergente pour l’estimation de $\theta$.**

> [!PIEGE]
> Les deux biais sont strictement positifs à taille fixée. Cette propriété seule ne permet pas de décider de la convergence. La question décisive est la limite de la statistique quand la taille de l’échantillon augmente.

## Partie III — Statistique exhaustive, un exemple

Pour une suite de zéros et de uns, la somme indique combien de succès ont eu lieu. La loi conditionnelle décrit les positions de ces succès. C’est cette loi que le script des questions 10 et 11 permet d’observer.

Les $X_i$ suivent désormais une loi de Bernoulli de paramètre $\theta\in]0,1[$. On pose $S=\sum_{i=1}^n X_i$ et $s(\mathbf x)=\sum_{i=1}^n x_i$.

On note $P^\theta(A\mid S=k)$ la probabilité de $A$ sachant $[S=k]$.

### Q8

> [!INDICATION]
> Écrire la probabilité de chacune des deux valeurs possibles avec une même formule en $x_i$. Après multiplication, repérer dans quels termes les observations interviennent.

#### Solution

**a)** Pour $x_i\in\{0,1\}$, la probabilité de $[X_i=x_i]$ est $\theta^{x_i}(1-\theta)^{1-x_i}$. L’indépendance donne

$$
\begin{aligned}
L(\mathbf x,\theta)&=\prod_{i=1}^n\bigl[\theta^{x_i}(1-\theta)^{1-x_i}\bigr]\\
&=\boxed{\theta^{\sum_{i=1}^n x_i}(1-\theta)^{\sum_{i=1}^n(1-x_i)}}.
\end{aligned}
$$

**b)** Le second exposant vaut $n-s(\mathbf x)$. Pour tout entier $0\le u\le n$, prenons $g(u,\theta)=\theta^u(1-\theta)^{n-u}$ et posons $h(\mathbf x)=1$. Ces deux fonctions positives donnent bien

$$
L(\mathbf x,\theta)=g(s(\mathbf x),\theta)h(\mathbf x).
$$

Par la définition (5), **$S$ est exhaustive**.

> [!METHODE]
> Pour vérifier (5), contrôler les deux facteurs. Le premier ne peut utiliser les données qu’à travers la statistique et le second doit être calculable sans connaître $\theta$.

### Q9

> [!INDICATION]
> Distinguer les vecteurs compatibles avec la valeur imposée de $S$ des autres. Compter ensuite les choix des positions occupées par les uns.

> [!INDICATION]
> Pour la première coordonnée, on peut compter les choix restants après avoir fixé sa valeur, ou exploiter la symétrie des positions.

#### Solution

**a)** Comme somme de $n$ variables de Bernoulli indépendantes de même paramètre, $S$ suit la loi binomiale $\mathcal B(n,\theta)$. Pour tout entier $k$ entre $0$ et $n$,

$$
P^\theta(S=k)=\binom nk\theta^k(1-\theta)^{n-k}>0.
$$

Si $s(\mathbf x)\ne k$, les événements $[\mathbf X=\mathbf x]$ et $[S=k]$ sont incompatibles. Sinon le premier entraîne le second. En divisant alors la probabilité de 8.a par celle de $[S=k]$, on obtient

$$
\boxed{
P^\theta(\mathbf X=\mathbf x\mid S=k)=
\begin{cases}
\displaystyle\frac{1}{\binom nk} & \text{si }s(\mathbf x)=k,\\
0 & \text{sinon}.
\end{cases}}
$$

La loi conditionnelle est **uniforme sur les vecteurs ayant exactement $k$ composantes égales à $1$** et indépendante du paramètre.

**b)** Pour $k\ge 1$, si la première position est occupée par un succès, il reste à en placer $k-1$ parmi $n-1$ positions. D’où

$$
\begin{aligned}
P^\theta(X_1=1\mid S=k)&=\frac{\binom{n-1}{k-1}}{\binom nk}\\
&=\boxed{\frac kn}.
\end{aligned}
$$

Pour $k=0$, tous les $X_i$ sont nuls sous ce conditionnement et la formule reste vraie.

> [!METHODE]
> Autre preuve de b) pour tous les $k$ à la fois. Par symétrie, chaque position a la même probabilité conditionnelle $p$ de contenir un succès. La somme des espérances conditionnelles vaut alors $np$, et la somme des variables vaut toujours $k$.

### Q10

> [!INDICATION]
> Identifier l’unité de simulation en examinant les dimensions de `U` et le paramètre de la loi binomiale dans `grand`.

> [!INDICATION]
> Suivre une colonne de `U` jusqu’à `Y`. Quel événement doit-elle réaliser pour que son indice appartienne à `K` ?

> [!INDICATION]
> Compter les composantes affichées de `M`. Distinguer la moyenne à position fixée de la moyenne des coordonnées d’une seule réalisation.

#### Solution

**a)** L’instruction `grand(n,N,'bin',1,theta)` produit $N=100\,000$ colonnes indépendantes. Chacune simule **une réalisation du vecteur $\mathbf X$** formé de $n=10$ variables de Bernoulli indépendantes de paramètre $0{,}3$.

**b)** L’instruction `sum(U,'r')` donne la somme de chaque colonne. La commande `find(S==k)` renvoie les indices des colonnes de somme $k=4$. La matrice `Y=U(1:n,K)` conserve exactement ces colonnes.

Pour une colonne donnée, la probabilité d’obtenir $\mathbf x$ et de la conserver, divisée par la probabilité de la conserver, est précisément $P^\theta(\mathbf X=\mathbf x\mid S=4)$. D’après 9.a, les $\binom{10}{4}=210$ vecteurs possibles ont donc **la même probabilité conditionnelle**. À liste d’indices retenus fixée, les colonnes sélectionnées restent indépendantes car chaque critère de sélection ne dépend que de la colonne correspondante.

**c)** Notons $m$ le nombre de colonnes retenues, donné par `length(K)`. Dans l’exécution affichée, $m>0$. La commande `mean(Y,'c')` calcule une **moyenne par ligne**, contrairement à ce que suggère la phrase introductive de la question. Pour $1\le i\le 10$,

$$
M_i=\frac1m\sum_{j=1}^m Y_{ij}.
$$

C’est la fréquence d’un succès en position $i$ parmi les colonnes retenues. Par symétrie et d’après 9.b, elle estime

$$
\begin{aligned}
P^\theta(X_i=1\mid S=4)&=\frac4{10}\\
&=\boxed{0{,}4}.
\end{aligned}
$$

Les dix valeurs affichées sont proches de $0{,}4$. Les écarts viennent des fluctuations d’échantillonnage.

> [!PIEGE]
> La moyenne de chaque colonne retenue vaut exactement $4/10$, puisqu’elle contient quatre uns. Les moyennes des lignes fluctuent, mais leur somme vaut exactement $4$ avant arrondi.

### Q11

> [!INDICATION]
> Écrire un coefficient de `Y*Y'` comme le produit scalaire de deux lignes de `Y`. Sur la diagonale, utiliser les valeurs possibles d’un coefficient.

> [!INDICATION]
> Pour deux lignes distinctes, compter les vecteurs qui ont un succès aux deux positions imposées.

> [!INDICATION]
> Pour additionner tous les coefficients, regrouper les produits provenant d’une même colonne de `Y`.

#### Solution

**a)** La matrice $Y$ est de format $10\times m$. La matrice $C=YY^{\mathsf T}/m$ est donc de **format $10\times 10$**. Ses coefficients sont

$$
C_{ij}=\frac1m\sum_{\ell=1}^m Y_{i\ell}Y_{j\ell}.
$$

Comme $Y_{1\ell}^2=Y_{1\ell}$, on a exactement $C_{11}=M_1$. La valeur affichée pour cette moyenne est $\boxed{0{,}4019917}$.

**b)** Pour $i\ne j$, le produit vaut $1$ si les deux positions sont occupées par des succès et $0$ sinon. Pour obtenir deux succès aux positions imposées, on doit placer les deux autres parmi les huit positions restantes. Par 9.a, la fréquence $C_{ij}$ estime

$$
\begin{aligned}
P^\theta(X_i=1,X_j=1\mid S=4)
&=\frac{\binom82}{\binom{10}4}\\
&=\frac{28}{210}\\
&=\boxed{\frac{2}{15}}.
\end{aligned}
$$

On attend donc **environ $0{,}1333$** pour $C_{12}$ et pour tous les autres coefficients hors diagonale.

**c)** Chaque colonne de $Y$ a pour somme $4$. Par conséquent,

$$
\begin{aligned}
\sum_{i=1}^{10}\sum_{j=1}^{10} C_{ij}
&=\frac1m\sum_{\ell=1}^m\left(\sum_{i=1}^{10}Y_{i\ell}\right)^2\\
&=\frac1m\sum_{\ell=1}^m 4^2\\
&=\boxed{16}.
\end{aligned}
$$

Cette somme est **exacte** pour toute simulation où $m>0$.

> [!PIEGE]
> Une fois un succès imposé en première position, il en reste trois pour neuf positions. Le produit $(4/10)(3/9)$ retrouve la valeur de b). Le calcul $(4/10)^2$ supposerait à tort l’indépendance des deux coordonnées après conditionnement.

## Partie IV — Inégalité de Rao-Blackwell

On regroupe les échantillons qui donnent la même valeur de la statistique exhaustive. Dans chaque groupe, on remplace l’estimateur initial par sa moyenne conditionnelle. Il faut vérifier qu’on peut calculer cette moyenne sans connaître le paramètre, puis comparer les variances.

On revient aux hypothèses du préambule. Soit $S=s(\mathbf X)$ une statistique exhaustive. Pour $u\in s(B^n)$, posons $A_u=[S=u]$ et $p_u=P^\theta(A_u)$.

On écrit $E^\theta(Y\mid A_u)$ pour l’espérance de $Y$ sous la probabilité conditionnelle sachant $A_u$.

### Q12

> [!INDICATION]
> Choisir une observation qui réalise la valeur $u$ et utiliser les trois hypothèses du préambule pour justifier le conditionnement.

> [!INDICATION]
> Écrire l’espérance conditionnelle comme une somme sur les observations compatibles avec $u$. Commencer par étudier la série des valeurs absolues.

#### Solution

**a)** Soit $T=t(\mathbf X)$ un estimateur sans biais de $\theta$. Pour tout $u\in s(B^n)$, il existe $\mathbf x\in B^n$ tel que $s(\mathbf x)=u$. Les hypothèses (1) à (3) donnent

$$
\begin{aligned}
p_u&\ge P^\theta(\mathbf X=\mathbf x)\\
&=\prod_{i=1}^n P^\theta(X=x_i)>0.
\end{aligned}
$$

Comme $T$ admet une espérance, $E^\theta(|T|)$ est finie. Notons $\mathbf 1_{A_u}$ l’indicatrice de $A_u$. Par définition de la probabilité conditionnelle,

$$
\begin{aligned}
\sum_{\mathbf x\in B^n}|t(\mathbf x)|P^\theta(\mathbf X=\mathbf x\mid A_u)
&=\frac{E^\theta(|T|\mathbf 1_{A_u})}{p_u}\\
&\le\frac{E^\theta(|T|)}{p_u}.
\end{aligned}
$$

L’espérance conditionnelle existe donc et vaut

$$
E^\theta(T\mid A_u)=\sum_{\mathbf x\in B^n}t(\mathbf x)P^\theta(\mathbf X=\mathbf x\mid A_u).
$$

La fonction $t$ est indépendante de $\theta$ et, par le résultat admis au début de la partie IV, chaque probabilité conditionnelle l’est aussi. **Cette espérance ne dépend donc pas de $\theta$.** Notons-la $\varphi(u)$.

**b)** L’ensemble $s(B^n)$ est fini ou dénombrable puisque $B\subset\mathbb N$. Les événements $A_u$ sont deux à deux disjoints et leur réunion est $\Omega$, car $S$ prend une et une seule valeur sur chaque issue. Ils sont de probabilité strictement positive d’après a). Ils forment donc **un système complet d’événements**.

> [!METHODE]
> Pour une valeur fixée de $u$, on peut diviser par $p_u>0$. On n’a besoin d’aucune borne inférieure commune à toutes ces probabilités.

### Q13

> [!INDICATION]
> Sur chaque événement $A_u$, quelle valeur constante prend $R$ ? Utiliser cette description pour calculer son espérance en contrôlant d’abord les valeurs absolues.

> [!INDICATION]
> Pour b), travailler avec le carré de l’écart à $\theta$. Multiplier chaque inégalité conditionnelle par la probabilité de l’événement correspondant avant de sommer.

#### Solution

**a)** Par définition, $R=\varphi(S)$ vaut $\varphi(u)$ sur $A_u$. D’après 12.a, c’est une statistique. Les événements de 12.b permettent d’appliquer la formule de l’espérance totale à $|T|$. En utilisant l’inégalité triangulaire puis en sommant sur $u\in s(B^n)$, on obtient

$$
\begin{aligned}
\sum_u p_u|\varphi(u)|
&\le\sum_u p_u E^\theta(|T|\mid A_u)\\
&=E^\theta(|T|)<+\infty.
\end{aligned}
$$

Ainsi $R$ est intégrable. La formule de l’espérance totale appliquée à $T$ donne alors

$$
\begin{aligned}
E^\theta(R)&=\sum_u p_u\varphi(u)\\
&=E^\theta(T)\\
&=\boxed{\theta}.
\end{aligned}
$$

**L’estimateur $R$ est sans biais.**

**b)** Si $T$ admet une variance, $(T-\theta)^2$ est intégrable, y compris sous chaque probabilité conditionnelle puisque $p_u>0$. L’inégalité de l’énoncé donne

$$
\begin{aligned}
(\varphi(u)-\theta)^2
&=\bigl(E^\theta(T-\theta\mid A_u)\bigr)^2\\
&\le E^\theta\bigl((T-\theta)^2\mid A_u\bigr).
\end{aligned}
$$

En multipliant par $p_u$ et en sommant ces termes positifs ou nuls, il vient

$$
\begin{aligned}
\sum_u p_u(\varphi(u)-\theta)^2
&\le\sum_u p_u E^\theta\bigl((T-\theta)^2\mid A_u\bigr)\\
&=E^\theta\bigl((T-\theta)^2\bigr)\\
&=V^\theta(T)<+\infty.
\end{aligned}
$$

La somme de gauche est donc finie. Comme $E^\theta(R)=\theta$, elle définit la variance de $R$. On a prouvé l’inégalité de Rao-Blackwell

$$
\boxed{V^\theta(R)\le V^\theta(T)}.
$$

> [!PIEGE]
> L’estimateur $T$ peut prendre de grandes valeurs. Il faut d’abord établir la convergence de la somme des carrés pondérés pour pouvoir l’identifier à une variance finie.

### Q14 — Un exemple d’estimateur sans biais optimal

> [!INDICATION]
> Pour a) et b), écrire la loi jointe de l’échantillon puis celle de sa somme. Pour c), isoler $X_i$ et la somme des autres observations.

> [!INDICATION]
> Pour d), poser $z=n\theta$ et décaler l’indice de la série exponentielle. Pour utiliser la question 2, examiner ce que la convergence en $2c$ dit des termes en $c$.

> [!INDICATION]
> Pour e), partir d’un estimateur sans biais quelconque. Après la question 13, écrire la condition d’absence de biais comme une série et la comparer à celle de d).

#### Solution

**a)** Pour des observations indépendantes de loi de Poisson de paramètre $\theta>0$, posons $s(\mathbf x)=\sum_{i=1}^n x_i$. On a

$$
\begin{aligned}
L(\mathbf x,\theta)
&=\prod_{i=1}^n\left(e^{-\theta}\frac{\theta^{x_i}}{x_i!}\right)\\
&=e^{-n\theta}\theta^{s(\mathbf x)}\frac{1}{\prod_{i=1}^n x_i!}.
\end{aligned}
$$

La définition (5) s’applique avec $g(u,\theta)=e^{-n\theta}\theta^u$ et $h(\mathbf x)=1/\prod_{i=1}^n x_i!$. Donc **$S=\sum_{i=1}^n X_i$ est exhaustive**.

**b)** Par stabilité de la loi de Poisson pour les sommes indépendantes, $S$ suit la loi de Poisson de paramètre $n\theta$. Ainsi, pour tout $u\in\mathbb N$,

$$
P^\theta(S=u)=e^{-n\theta}\frac{(n\theta)^u}{u!}>0.
$$

Si $s(\mathbf x)=u$, on divise la vraisemblance de a) par cette probabilité. Dans le cas contraire, l’intersection est vide. On obtient

$$
\boxed{P^\theta(\mathbf X=\mathbf x\mid S=u)=
\begin{cases}
\displaystyle\frac{u!}{n^u\prod_{i=1}^n x_i!} & \text{si }s(\mathbf x)=u,\\
0 & \text{sinon}.
\end{cases}}
$$

Cette expression est bien **indépendante de $\theta$**.

**c)** Supposons $n\ge 2$. Pour chaque $i$, la somme $Z_i=\sum_{\ell\ne i}X_\ell$ est indépendante de $X_i$. Elle suit la loi de Poisson de paramètre $(n-1)\theta$.

Pour tout entier $j$ compris entre $0$ et $u$,

$$
\begin{aligned}
P^\theta(X_i=j\mid S=u)
&=\frac{P^\theta(X_i=j)P^\theta(Z_i=u-j)}{P^\theta(S=u)}\\
&=\frac{e^{-\theta}\frac{\theta^j}{j!}\,e^{-(n-1)\theta}
\frac{((n-1)\theta)^{u-j}}{(u-j)!}}
{e^{-n\theta}\frac{(n\theta)^u}{u!}}\\
&=\binom uj\left(\frac1n\right)^j
\left(1-\frac1n\right)^{u-j}.
\end{aligned}
$$

La probabilité est nulle pour les autres entiers. Sous le conditionnement $[S=u]$, chaque $X_i$ suit donc **la loi binomiale $\mathcal B(u,1/n)$**.

Pour $u>0$, les événements $[X_1=u]$ et $[X_2=u]$ sont incompatibles sous le conditionnement. Comme chacun a pour probabilité conditionnelle $(1/n)^u>0$, **les variables ne sont pas indépendantes**.

Pour $u=0$, elles sont toutes constantes égales à zéro et donc indépendantes. Si $n=1$, la seule variable vaut $u$ sous le conditionnement, ce qui correspond à $\mathcal B(u,1)$. L’indépendance d’une famille réduite à une variable est automatique.

**d)** Posons $z=n\theta$. Pour tout $z>0$, le développement de l’exponentielle donne

$$
\begin{aligned}
\theta e^{n\theta}
&=\frac{z}{n}\sum_{j=0}^{+\infty}\frac{z^j}{j!}\\
&=\sum_{k=1}^{+\infty}\frac{k}{n}\frac{z^k}{k!}.
\end{aligned}
$$

Le terme constant est nul. Ainsi une solution, indépendante de $\theta$, est

$$
\boxed{\varphi_k=\frac{k}{n}\quad(k\in\mathbb N)}.
$$

Si $(\psi_k)$ est une autre solution, posons $a_k=(\psi_k-\varphi_k)/k!$. Par différence, $\sum_{k\ge 0}a_k z^k$ converge vers zéro pour tout $z>0$.

Fixons $c>0$. La convergence en $2c$ entraîne que la suite de terme général $a_k(2c)^k$ tend vers zéro, donc est bornée en valeur absolue par une constante $D$. Il vient

$$
|a_k|c^k\le D\,2^{-k}.
$$

La série converge donc absolument en $c$ et sa somme est nulle sur $]0,c]$. D’après 2.d, tous les $a_k$ sont nuls, ce qui prouve **l’unicité**.

**e)** La loi de Poisson de paramètre $n\theta$ donne $E^\theta(S)=V^\theta(S)=n\theta$. Ainsi $S/n$ a pour espérance $\theta$ et pour variance $\theta/n$. La moyenne est donc sans biais.

Soit $T$ un estimateur sans biais de $\theta$. D’après 12 et 13.a, les nombres $\psi_k=E^\theta(T\mid S=k)$ sont indépendants de $\theta$ et l’estimateur $R=\psi_S$ est sans biais. Pour tout $\theta>0$,

$$
\begin{aligned}
\theta&=E^\theta(R)\\
&=e^{-n\theta}\sum_{k=0}^{+\infty}\psi_k\frac{(n\theta)^k}{k!}.
\end{aligned}
$$

Après multiplication par $e^{n\theta}$, on retrouve l’identité de d). L’unicité de la suite impose $\psi_k=k/n$ pour tout $k$. Ainsi **$R=S/n$**, quel que soit l’estimateur sans biais initial.

Pour tout $T$ admettant une variance, l’inégalité de 13.b et l’absence de biais donnent

$$
\begin{aligned}
r_\theta(S/n)&=V^\theta(R)\\
&\le V^\theta(T)\\
&=r_\theta(T).
\end{aligned}
$$

Si l’erreur quadratique moyenne de $T$ est infinie, elle ne peut être plus petite. Ainsi **la moyenne empirique est optimale parmi les estimateurs sans biais**, avec

$$
\boxed{r_\theta(\overline X)=\frac{\theta}{n}}.
$$

> [!PIEGE]
> L’égalité de d) doit être vérifiée par une même suite pour toutes les valeurs du paramètre. C’est précisément l’exhaustivité qui garantit en e) que les espérances conditionnelles fournissent une telle suite.

> [!METHODE]
> Prendre $T=X_1$ permet de vérifier le résultat sur un exemple. D’après c), son espérance sachant $S=u$ vaut $u/n$. Le conditionnement transforme donc la première observation en moyenne de tout l’échantillon. L’unicité prouvée en d) explique pourquoi on retrouve cette même moyenne en partant de tout estimateur sans biais.

## Bilan

- **Estimation.** Préciser la cible avant de calculer le biais. Pour la loi géométrique, la moyenne estime $1/\theta$. Inverser la moyenne et moyenner les inverses conduisent à deux limites différentes.
- **Conditionnement.** Déterminer les configurations possibles avant de calculer leurs probabilités. Dans la simulation de Bernoulli, fixer le nombre de succès rend les positions dépendantes, ce qui explique la valeur des coefficients hors diagonale.
- **Optimalité.** L’exhaustivité permet de calculer la moyenne conditionnelle sans connaître $\theta$. L’inégalité de Rao-Blackwell garantit que la variance n’augmente pas. Dans le modèle de Poisson, l’unicité des coefficients montre que tous les estimateurs sans biais conduisent à la même moyenne après conditionnement.
