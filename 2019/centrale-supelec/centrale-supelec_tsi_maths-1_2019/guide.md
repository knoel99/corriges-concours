# Centrale-Supélec TSI — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Nombres de Fibonacci** est un problème de 4 heures, calculatrice autorisée. Une même récurrence y intervient dans trois rôles : calculer un terme de suite, compter des configurations de lancers, puis choisir les poids d’un codage. Les 40 questions se répartissent ainsi :

| Partie | Questions | Travail à mener |
|---|---|---|
| I | Q1–Q6 | Passer de la récurrence à une expression de $F_n$ à l’aide du nombre d’or. |
| II | Q7–Q15 | Construire les génératrices ordinaire et exponentielle ; en extraire des coefficients. |
| III | Q16–Q20 | Exploiter la période et la parité d’une fonction, puis sa série de Fourier pour calculer une intégrale. |
| IV | Q21–Q29 | Décrire sans double compte la première paire de Pile, établir sa loi, puis calculer une espérance. |
| V | Q30–Q40 | Prouver l’unicité et l’existence d’une décomposition, puis en tirer des fonctions Python. |

**Organisation possible.** Consacrer 25 minutes à I, 45 à II, 30 à III, 50 à IV et 70 à V laisse 20 minutes pour les vérifications. Les difficultés se concentrent sur quelques passages : le décalage d’indices en IV, la borne stricte sur le reste en V. La partie III peut se traiter à part. Même si une preuve résiste, les symétries de Q16–Q17, les listes de Q21 et les boucles de Q35–Q36 restent abordables.

## Partie I — Préliminaires

On commence par distinguer les propriétés visibles dans une table de celles qu’il faut établir pour tout rang. Pour obtenir une formule explicite, on cherchera ensuite des suites géométriques qui vérifient la même récurrence.

### I.A

### Q1
> [!INDICATION]
> Faire afficher le rang en même temps que le terme. À chaque étape, conserver les deux dernières valeurs, pas seulement la dernière.

#### Solution

On initialise la table par $F_0=0$ et $F_1=1$. À chaque colonne, la nouvelle valeur est la somme des deux précédentes :

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $F_k$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 |

| $k$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| $F_k$ | 21 | 34 | 55 | 89 | 144 | 233 | 377 | 610 |

Les deux occurrences de 1 sont à conserver : elles correspondent à deux rangs distincts.

### Q2
> [!INDICATION]
> Quelles propriétés des deux termes précédents se transmettent à leur somme ?

> [!INDICATION]
> Pour la croissance stricte, chercher une expression de la différence de deux termes successifs.

#### Solution

Les valeurs initiales sont entières et chaque nouveau terme est une somme d’entiers : une récurrence donne l’intégralité de tous les $F_n$. Partant cette fois de $F_1=F_2=1$, la même récurrence montre que tous les termes d’indice au moins 1 sont strictement positifs.

Soit $n\geq 2$. Dans $F_{n+1}=F_n+F_{n-1}$, le terme ajouté est un entier strictement positif. Ainsi,

$$F_{n+1}-F_n\geq 1.$$

**La suite d’entiers $(F_n)_{n\geq 2}$ est strictement croissante.** Commencer un rang plus tôt ne conviendrait pas, car $F_1=F_2$.

### Q3
> [!INDICATION]
> Une suite réelle strictement croissante peut être majorée. Quelle information supplémentaire Q2 donne-t-elle sur chaque accroissement ?

#### Solution

De $F_2$ à $F_n$, il y a $n-2$ accroissements, chacun d’au moins une unité. Pour $n\geq 2$,

$$F_n\geq F_2+(n-2)=n-1.$$

Le minorant tend vers $+\infty$. **La suite diverge vers $+\infty$.**

### I.B

### Q4
> [!INDICATION]
> Calculer le discriminant. Une fois une racine reconnue, utiliser le produit des racines pour mettre l’autre sous la forme demandée.

#### Solution

Le discriminant du trinôme est $(-1)^2-4(1)(-1)=5$. Ses racines réelles distinctes sont $(1+\sqrt{5})/2$ et $(1-\sqrt{5})/2$. La première est $\varphi$. Le produit des racines est le quotient du terme constant par le coefficient dominant, soit $-1$. La seconde racine vaut donc $-1/\varphi$ :

$$\boxed{\mathcal S=\{\varphi,-\varphi^{-1}\}}$$

> [!PIEGE]
> La lettre $\psi$ du sujet ne désigne pas la racine négative du trinôme : $\psi$ est défini comme un quotient positif.

### Q5
> [!INDICATION]
> Diviser l’équation satisfaite par $\varphi$ par une puissance de $\varphi$. Pour $\psi$, écrire son numérateur et son dénominateur en utilisant les deux racines.

#### Solution

De $\varphi^2=\varphi+1$ on tire, après division par $\varphi$,

$$\boxed{\varphi-\varphi^{-1}=1}$$

On peut donc remplacer $\varphi^{-1}$ par $\varphi-1$ dans la somme. Il vient

$$\boxed{\varphi+\varphi^{-1}=2\varphi-1=\sqrt{5}}$$

Enfin, Q4 donne $(\sqrt{5}-1)/2=\varphi^{-1}$. En divisant cette quantité par $(\sqrt{5}+1)/2=\varphi$, on reconnaît $\psi$ :

$$\boxed{\psi=\frac{1}{\varphi^2}=\frac{1}{\varphi+1}}$$

En particulier, $\psi$ est strictement compris entre 0 et 1, ce qui servira pour les séries géométriques.

### Q6
> [!INDICATION]
> Tester une suite géométrique de terme général $r^n$ dans la relation de Fibonacci.

> [!INDICATION]
> Combiner deux suites qui conviennent. De combien de valeurs initiales a-t-on besoin pour identifier la suite obtenue à $(F_n)$ ?

#### Solution

L’équation $r^2=r+1$ entraîne $r^{n+2}=r^{n+1}+r^n$ pour tout $n\geq 0$. Avec $s=-1/\varphi$, les suites $(\varphi^n)$ et $(s^n)$ vérifient donc la récurrence. Celle-ci étant linéaire, la suite de terme général $u_n=\alpha\varphi^n+\beta s^n$ la vérifie également.

Imposons les conditions initiales. De $u_0=0$ vient $\beta=-\alpha$. Il reste à imposer $u_1=\alpha(\varphi-s)=1$. Or $\varphi-s=\sqrt{5}$ par Q5, d’où $\alpha=1/\sqrt{5}$. Les deux premiers termes de $u$ sont maintenant ceux de $F$ et, de proche en proche, tous les suivants coïncident :

$$\boxed{F_n=\frac{\varphi^n-(-1)^n\varphi^{-n}}{\sqrt{5}}}$$

> [!METHODE]
> Pour identifier une suite donnée par une récurrence d’ordre deux, vérifier la récurrence ne suffit pas. Vérifier aussi deux termes initiaux consécutifs permet de conclure sans avoir à décrire toutes les solutions de la récurrence.

## Partie II — Séries génératrices de Fibonacci

La série ordinaire $A$ transforme un décalage d’indice en multiplication par $x$. La série exponentielle $B$, avec un facteur $1/n!$, a un autre avantage : sa dérivée d’ordre $n$ en 0 redonne directement $F_n$.

### II.A

### Q7
> [!INDICATION]
> Factoriser la puissance associée à la racine de plus grand module dans la formule de Q6.

#### Solution

Comme $\varphi>1$, les deux puissances de Q6 n’ont pas le même ordre de grandeur. Précisément,

$$F_n=\frac{\varphi^n}{\sqrt{5}}\left(1-(-\varphi^{-2})^n\right).$$

Le facteur entre parenthèses tend vers 1, car $|\!-\!\varphi^{-2}|<1$. Par définition de l’équivalence,

$$\boxed{F_n\sim\frac{\varphi^n}{\sqrt{5}}}$$

### Q8
> [!INDICATION]
> Comparer les coefficients de deux rangs consécutifs. Quel facteur supplémentaire apparaît avec les factorielles ?

#### Solution

L’équivalent de Q7 donne $F_{n+1}/F_n\to\varphi$. Pour $x\neq 0$, le rapport des valeurs absolues des termes successifs de la première série tend donc vers $\varphi|x|$. La série converge absolument si cette limite est inférieure à 1 et diverge si elle est supérieure à 1. Ainsi,

$$\boxed{R_A=1/\varphi}$$

Pour la seconde série, le rapport des valeurs absolues est

$$\frac{|x|}{n+1}\frac{F_{n+1}}{F_n}.$$

À $x$ fixé, il tend vers 0. La série converge absolument en tout point, y compris bien sûr en 0 :

$$\boxed{R_B=+\infty}$$

> [!METHODE]
> Il n’est pas nécessaire d’étudier les extrémités pour donner le rayon. Ici, si on souhaite les vérifier pour $A$, la valeur absolue du terme général en $x=\pm1/\varphi$ tend vers $1/\sqrt{5}$ et non vers 0.

### II.B

### Q9
> [!INDICATION]
> Multiplier la récurrence par une puissance de $x$ choisie pour que $F_{n+2}$ soit accompagné de $x^{n+2}$.

> [!INDICATION]
> Dans chaque somme décalée, repérer le premier rang effectivement présent avant de faire apparaître $A(x)$.

#### Solution

Fixons $|x|<1/\varphi$. On peut sommer la récurrence et décaler les indices, par convergence absolue. Le membre de gauche donne

$$\sum_{n=0}^{\infty}F_{n+2}x^{n+2}=A(x)-F_0-F_1x.$$

Dans le premier terme du membre de droite, on met $x$ en facteur pour obtenir $x(A(x)-F_0)$. Dans le second, on met $x^2$ en facteur pour obtenir $x^2A(x)$. Avec les valeurs initiales, l’égalité devient

$$A(x)-x=xA(x)+x^2A(x).$$

En regroupant les multiples de $A(x)$, on obtient

$$\boxed{(1-x-x^2)A(x)=x}$$

> [!PIEGE]
> Les facteurs $x$ et $x^2$ proviennent du décalage ; le terme isolé $x$ provient de la condition initiale $F_1=1$. Oublier celle-ci donnerait une équation homogène erronée pour $A$.

### Q10
> [!INDICATION]
> Réduire les deux fractions au même dénominateur et utiliser séparément la somme et la différence de $\varphi$ et de son inverse.

#### Solution

Pour $x$ distinct de $1/\varphi$ et de $-\varphi$, les deux fractions existent. Le produit des dénominateurs se développe en

$$
\begin{aligned}
(1-\varphi x)(1+x/\varphi)
&=1-(\varphi-\varphi^{-1})x-x^2\\
&=1-x-x^2.
\end{aligned}
$$

Au numérateur, les termes constants s’annulent ; il reste $(\varphi+\varphi^{-1})x$, soit $\sqrt{5}\,x$. Le facteur extérieur $1/\sqrt{5}$ donne donc

$$\boxed{\frac{1}{\sqrt{5}}\left(\frac{1}{1-\varphi x}-\frac{1}{1+x/\varphi}\right)=\frac{x}{1-x-x^2}}$$

Il s’agit ici d’une identité de fractions rationnelles ; pour cette seule vérification, aucune hypothèse de convergence n’est nécessaire.

### Q11
> [!INDICATION]
> Reconnaître la forme $1/(1-u)$ ; exprimer la condition $|u|<1$ en fonction de $x$ pour chaque fraction.

#### Solution

Le développement géométrique $1/(1-u)=\sum_{n\geq 0}u^n$ vaut exactement pour $|u|<1$. Avec $u=\varphi x$, il donne

$$\frac{1}{1-\varphi x}=\sum_{n=0}^{\infty}\varphi^n x^n.$$

La condition est $|x|<1/\varphi$ : le premier rayon vaut **$1/\varphi$**.

Pour la seconde fonction, on prend $u=-x/\varphi$. Le signe est à conserver dans la puissance :

$$\frac{1}{1+x/\varphi}=\sum_{n=0}^{\infty}(-1)^n\varphi^{-n}x^n.$$

Ici $|x|<\varphi$ : le second rayon vaut **$\varphi$**.

### Q12
> [!INDICATION]
> Travailler sur un intervalle ouvert où les deux développements précédents sont valables. Quelle propriété assure que leurs coefficients déterminent ceux de $A$ ?

#### Solution

Sur $]-1/\varphi,1/\varphi[$, Q9 donne $A(x)=x/(1-x-x^2)$. Les deux séries de Q11 y convergent puisque $1/\varphi<\varphi$. La décomposition de Q10 entraîne donc

$$A(x)=\sum_{n=0}^{\infty}\frac{\varphi^n-(-1)^n\varphi^{-n}}{\sqrt{5}}\,x^n.$$

Or $A$ est, sur cet intervalle, la somme de la série de coefficients $F_n$. L’unicité du développement en série entière au voisinage de 0 impose l’égalité des coefficients de même ordre :

$$\boxed{F_n=\frac{\varphi^n-(-1)^n\varphi^{-n}}{\sqrt{5}}}$$

### II.C

### Q13
> [!INDICATION]
> Substituer la formule de Q6 dans la série définissant $B$. À quelle fonction correspond une série de puissances divisées par $n!$ ?

#### Solution

Dans $F_n x^n/n!$, les deux puissances en jeu sont $(\varphi x)^n$ et $(-x/\varphi)^n$. Les séries exponentielles correspondantes convergent absolument pour tout $x\in\mathbb R$. On peut ainsi les séparer :

$$
\begin{aligned}
B(x)
&=\frac{1}{\sqrt{5}}\left(\sum_{n=0}^{\infty}\frac{(\varphi x)^n}{n!}
-\sum_{n=0}^{\infty}\frac{(-x/\varphi)^n}{n!}\right)\\
&=\frac{e^{\varphi x}-e^{-x/\varphi}}{\sqrt{5}}.
\end{aligned}
$$

### Q14
> [!INDICATION]
> Multiplier d’abord l’expression fermée de $B$ par $e^x$, avant tout développement en série.

> [!INDICATION]
> Dans les deux nouveaux exposants, chercher des puissances de $\varphi$ à l’aide de son équation du second degré.

#### Solution

En multipliant par $e^x$, les coefficients de $x$ dans les exposants deviennent $1+\varphi$ et $1-1/\varphi$. Le premier vaut $\varphi^2$. Pour le second, la division de $\varphi^2-\varphi=1$ par $\varphi^2$ donne $1-1/\varphi=\varphi^{-2}$. Ainsi,

$$e^x B(x)=\frac{e^{\varphi^2 x}-e^{\varphi^{-2} x}}{\sqrt{5}}.$$

En développant les deux exponentielles, le coefficient de $x^n/n!$ est $(\varphi^{2n}-\varphi^{-2n})/\sqrt{5}$. C’est $F_{2n}$ par Q6, puisque $2n$ est pair. La validité est globale :

$$\boxed{e^x B(x)=\sum_{n=0}^{\infty}F_{2n}\frac{x^n}{n!}\qquad(x\in\mathbb R)}$$

### Q15
> [!INDICATION]
> Rappeler la formule de dérivation à l’ordre $n$ d’un produit. Que vaut en 0 la dérivée d’ordre $k$ d’une série exponentielle de coefficients donnés ?

#### Solution

Si une série entière de rayon non nul s’écrit $\sum_{j\geq 0}c_j x^j/j!$, la dérivée d’ordre $n$ de sa somme en 0 vaut $c_n$. En effet, dans la série dérivée évaluée en 0, seul subsiste le terme initialement d’ordre $n$. À droite de l’égalité de Q14, on obtient ainsi $F_{2n}$.

À gauche, notons $E(x)=e^x$. La formule de Leibniz donne

$$
\begin{aligned}
(BE)^{(n)}(0)
&=\sum_{k=0}^n\binom{n}{k}B^{(k)}(0)E^{(n-k)}(0)\\
&=\sum_{k=0}^n\binom{n}{k}F_k,
\end{aligned}
$$

car toute dérivée de $E$ prend la valeur 1 en 0. On a donc bien, y compris pour $n=0$,

$$\boxed{\sum_{k=0}^n\binom{n}{k}F_k=F_{2n}}$$

> [!METHODE]
> La série ordinaire convenait pour décaler des indices en Q9. Une somme pondérée par des coefficients binomiaux invite plutôt à chercher un produit de séries exponentielles : les coefficients binomiaux y apparaissent par dérivation.

## Partie III — Représentation intégrale de la suite de Fibonacci

La période est $\pi$, d’où les harmoniques $\cos(2kx)$ et $\sin(2kx)$. La convention du sujet compte $a_0$ comme la **moyenne** de $f$ : c’est directement le terme constant de la série de Fourier.

### III.A

### Q16
> [!INDICATION]
> L’intervalle proposé a-t-il la même longueur qu’une période de l’intégrande ? Examiner ensuite la parité du produit.

#### Solution

Pour $k$ entier, $\sin(2k(x+\pi))=\sin(2kx)$. Comme $f$ a aussi pour période $\pi$, le produit $h(x)=f(x)\sin(2kx)$ est $\pi$-périodique. L’intégrale d’une fonction continue périodique sur une période est invariante par déplacement de l’intervalle ; en particulier,

$$b_k=\frac{2}{\pi}\int_{-\pi/2}^{\pi/2}f(x)\sin(2kx)\,dx.$$

Le carré du sinus étant pair, $f$ est paire. Le produit d’une fonction paire par le sinus, impair, est impair. Les intégrales sur les deux moitiés de l’intervalle sont opposées, d’où $\boxed{b_k=0}$.

### Q17
> [!INDICATION]
> Dans l’intégrale définissant $a_0$, déplacer d’une période la partie de l’intervalle située à droite de $\pi/2$.

#### Solution

Dans l’intégrale de $\pi/2$ à $\pi$, on pose $u=x-\pi$. Comme $f(u+\pi)=f(u)$, on obtient

$$\int_{\pi/2}^{\pi}f(x)\,dx=\int_{-\pi/2}^{0}f(u)\,du.$$

En ajoutant l’intégrale sur $[0,\pi/2]$ et en divisant par $\pi$, il vient

$$\boxed{a_0=\frac{1}{\pi}\int_{-\pi/2}^{\pi/2}f(x)\,dx}$$

Ce déplacement permet d’utiliser une seule branche de la tangente à la question suivante.

### Q18
> [!INDICATION]
> Exprimer à la fois $\sin^2 x$ et $dx$ en fonction de $\tan x$. Traiter les bornes par passage à la limite.

#### Solution

Sur $]-\pi/2,\pi/2[$, la tangente est une bijection croissante vers $\mathbb R$. Pour $t=\tan x$, on a $dt=(1+t^2)\,dx$ et $\sin^2 x=t^2/(1+t^2)$. Les deux facteurs $1+t^2$ se simplifient :

$$\frac{dx}{1+4\sin^2x}=\frac{dt}{1+5t^2}.$$

On effectue d’abord le changement de variable entre deux bornes intérieures, puis on les fait tendre vers les extrémités. L’intégrale transformée converge et

$$
\begin{aligned}
a_0
&=\frac{1}{\pi}\int_{-\infty}^{+\infty}\frac{dt}{1+5t^2}\\
&=\frac{1}{\pi\sqrt{5}}\left[\arctan(\sqrt{5}\,t)\right]_{-\infty}^{+\infty}\\
&=\frac{1}{\sqrt{5}}.
\end{aligned}
$$

### III.B

### Q19
> [!INDICATION]
> Connaître les coefficients de Fourier ne suffit pas à affirmer une égalité en tout point. Vérifier une hypothèse de régularité de $f$.

#### Solution

Le dénominateur $1+4\sin^2x$ est au moins égal à 1. La fonction $f$ est donc de classe $C^1$ sur $\mathbb R$ et périodique. Par le théorème de Dirichlet, sa série de Fourier converge en chaque point vers la moyenne des limites à gauche et à droite, ici égale à $f(x)$ par continuité.

Avec la convention du sujet, le terme constant est $a_0=1/\sqrt{5}$. Les coefficients de sinus sont nuls par Q16 et les coefficients de cosinus, admis, valent $2\psi^k/\sqrt{5}$. On obtient pour tout $x\in\mathbb R$ :

$$\boxed{f(x)=\frac{1}{\sqrt{5}}+\frac{2}{\sqrt{5}}\sum_{k=1}^{\infty}\psi^k\cos(2kx)}$$

### Q20
> [!INDICATION]
> Dans l’intégrale de $f^2$, remplacer un seul des deux facteurs $f$ par sa série. Que représentent alors les intégrales qui apparaissent ?

> [!INDICATION]
> Contrôler le passage de la somme finie à la somme infinie à l’aide de $|\cos(2kx)|\leq 1$.

#### Solution

Soit $S_N(x)=a_0+\sum_{k=1}^N a_k\cos(2kx)$. D’après Q19, $S_N$ tend vers $f$, et la convergence est uniforme : les termes de la série sont majorés en valeur absolue par $2\psi^k/\sqrt{5}$, dont la somme converge. Comme $|f|\leq 1$, on peut prendre la limite dans l’intégrale de $f S_N$ sur $[0,\pi]$.

Pour la somme finie, la définition même de $a_k$ donne

$$\frac{1}{\pi}\int_0^\pi f(x)S_N(x)\,dx=a_0^2+\frac12\sum_{k=1}^N a_k^2.$$

En passant à la limite et en substituant les coefficients, il vient

$$
\begin{aligned}
\int_0^\pi f(x)^2\,dx
&=\frac{\pi}{5}\left(1+2\sum_{k=1}^{\infty}\psi^{2k}\right)\\
&=\frac{\pi}{5}\frac{1+\psi^2}{1-\psi^2}.
\end{aligned}
$$

La série géométrique a pour raison $\psi^2$, et non $\psi$. Pour simplifier le quotient, on multiplie numérateur et dénominateur par $(\sqrt{5}+1)^2$. On obtient au numérateur la somme des carrés $(\sqrt{5}+1)^2$ et $(\sqrt{5}-1)^2$, soit 12 ; leur différence au dénominateur vaut $4\sqrt{5}$. Finalement,

$$\boxed{\int_0^\pi\frac{dx}{(1+4\sin^2x)^2}=\frac{3\pi}{5\sqrt{5}}}$$

> [!METHODE]
> Ce calcul retrouve ici l’identité de Parseval. Repartir de l’intégrale de $f S_N$ permet de retrouver les facteurs de normalisation sans hésiter entre $a_0$ et $a_0/2$.

## Partie IV — Temps d’attente de (Pile, Pile) dans un jeu de pile ou face infini

On écrira les suites de lancers comme des mots binaires, Pile étant représenté par 1. Il faut distinguer le rang $Y$ où **commence** la première paire et le rang où l’on sait, après observation de son second lancer, qu’elle a eu lieu.

### IV.A

### Q21
> [!INDICATION]
> Pour $Y=n$, combien de lancers faut-il écrire ? Fixer la paire finale puis éliminer toute paire plus ancienne, même si elle chevauche celle que l’on vise.

#### Solution

Notons $p_n=\mathbb P(Y=n)$. Pour $n=1$, les deux premiers lancers doivent former le mot `11`. Pour $n\geq 2$, le lancer précédant la paire doit être 0, sinon une paire aurait déjà commencé un rang plus tôt. Ainsi, le mot de longueur $n+1$ doit se terminer par `011`, et ce qui précède ce triplet ne doit pas contenir `11`.

Par indépendance et équiprobabilité, un mot fixé de longueur $n+1$ a pour probabilité $2^{-(n+1)}$ :

| $n$ | Mots favorables de longueur $n+1$ | Probabilité |
|---|---|---|
| 1 | `11` | $p_1=1/4$ |
| 2 | `011` | $p_2=1/8$ |
| 3 | `0011`, `1011` | $p_3=2/16=1/8$ |
| 4 | `00011`, `01011`, `10011` | $p_4=3/32$ |

Les lancers ultérieurs sont libres : la première paire a déjà été observée.

### IV.B

### Q22
> [!INDICATION]
> Pour une paire commençant en $n+2$, séparer les $n$ premiers lancers des trois lancers qui les suivent. À quoi sert le lancer de jonction ?

#### Solution

Les lancers $n+2$ et $n+3$ doivent valoir 1. Il faut $X_{n+1}=0$, sans quoi il y aurait déjà une paire en $n+1$. Reste la possibilité d’une ancienne paire parmi les $n$ premiers lancers : elle est exclue exactement par $C_n$. Réciproquement, avec ces conditions, le zéro sépare le préfixe de la paire finale ; aucune paire antérieure ne peut subsister. Ainsi,

$$\{Y=n+2\}=C_n\cap\{X_{n+1}=0\}\cap\{X_{n+2}=1\}\cap\{X_{n+3}=1\}.$$

Les événements portent sur des groupes indépendants de lancers. Le triplet fixé a pour probabilité $(1/2)^3$, d’où

$$\boxed{p_{n+2}=\tfrac18\mathbb P(C_n)\qquad(n\geq 0)}$$

Pour $n=0$, la convention $C_0=\Omega$ laisse seulement la condition sur le triplet.

### Q23
> [!INDICATION]
> Sur $C_n$, examiner ce qui arriverait si les deux premiers lancers valaient tous deux 1.

#### Solution

Soit $n\geq 2$. Si $X_1=1$ et si $C_n$ est réalisé, le deuxième lancer existe dans la liste considérée et ne peut pas valoir 1. Il vaut donc 0. Cela donne l’inclusion de l’événement de gauche dans celui de droite. L’inclusion inverse s’obtient en oubliant la condition sur $X_2$. D’où

$$\boxed{\{X_1=1\}\cap C_n=\{X_1=1\}\cap\{X_2=0\}\cap C_n}$$

### Q24
> [!INDICATION]
> Partitionner $C_n$ suivant le premier lancer.

> [!INDICATION]
> Dans chacun des deux cas, isoler un préfixe qui se termine par 0. Quelle longueur de liste reste-t-il à contrôler ?

#### Solution

Notons $c_n=\mathbb P(C_n)$. Deux commencements de mot sont possibles :

- Si $X_1=0$, aucun couple formé avec le premier lancer ne pose problème. Il faut et il suffit que la liste des lancers 2 à $n$ n’ait pas deux 1 consécutifs. La contribution est $\tfrac12 c_{n-1}$.
- Si $X_1=1$, alors $X_2=0$ est imposé par Q23. Le préfixe `10` a pour probabilité $1/4$. Les lancers 3 à $n$ doivent former une liste sans deux 1 consécutifs : la contribution est $\tfrac14 c_{n-2}$.

Dans chaque produit, l’indépendance justifie la multiplication et l’identité des lois permet de reconnaître la probabilité du suffixe. En ajoutant les deux cas disjoints,

$$\boxed{c_n=\tfrac12 c_{n-1}+\tfrac14 c_{n-2}\qquad(n\geq 2)}$$

Pour $n=2$, le suffixe qui suit `10` est vide, ce qui convient puisque $c_0=1$.

> [!PIEGE]
> « Les lancers 2 à $n$ ne comportent pas de paire » n’est pas l’événement $C_{n-1}$, qui porte sur les lancers 1 à $n-1$. Ces deux événements ont la **même probabilité**, ce qui est suffisant.

### Q25
> [!INDICATION]
> Transférer la récurrence de $(c_n)$ à $(p_n)$ avec Q22. Vérifier si le premier rang demandé est couvert par cette opération.

#### Solution

Pour $n\geq 2$, on utilise Q22 successivement aux indices $n$, $n-1$ et $n-2$ :

$$
\begin{aligned}
p_{n+2}
&=\tfrac18\left(\tfrac12c_{n-1}+\tfrac14c_{n-2}\right)\\
&=\tfrac12p_{n+1}+\tfrac14p_n.
\end{aligned}
$$

Cette démonstration ne couvre pas $n=1$. À ce rang, la combinaison $\tfrac12p_2+\tfrac14p_1$ vaut $1/16+1/16$, soit $1/8$, qui est bien $p_3$ d’après Q21. Finalement,

$$\boxed{p_{n+2}=\tfrac12p_{n+1}+\tfrac14p_n\qquad(n\geq 1)}$$

### Q26
> [!INDICATION]
> Les coefficients $1/2$ et $1/4$ sont des puissances successives de $1/2$. Chercher à les faire disparaître en changeant l’échelle de $p_n$ à chaque rang.

#### Solution

Posons $u_n=2^{n+1}p_n$ pour $n\geq 1$. En multipliant Q25 par $2^{n+3}$, on obtient

$$
\begin{aligned}
2^{n+3}p_{n+2}&=2^{n+2}p_{n+1}+2^{n+1}p_n,\\
u_{n+2}&=u_{n+1}+u_n.
\end{aligned}
$$

De plus $u_1=4p_1=1$ et $u_2=8p_2=1$. La suite $(u_n)_{n\geq 1}$ a donc la même récurrence et les mêmes valeurs de départ que $(F_n)_{n\geq 1}$. On conclut par récurrence :

$$\boxed{\mathbb P(Y=n)=\frac{F_n}{2^{n+1}}\qquad(n\geq 1)}$$

La formule ne prétend rien, à ce stade, sur l’éventuelle masse en 0.

### IV.C

### Q27
> [!INDICATION]
> Additionner les probabilités des valeurs strictement positives de $Y$. Reconnaître une valeur de la série $A$ et contrôler qu’on est à l’intérieur de son intervalle de convergence.

#### Solution

Les événements $\{Y=n\}$, pour $n\geq 1$, sont deux à deux disjoints. Comme $F_0=0$, Q26 donne

$$\mathbb P(Y\geq 1)=\frac12\sum_{n=0}^{\infty}F_n(1/2)^n.$$

Or $\varphi=(1+\sqrt{5})/2<2$, donc $1/2<1/\varphi$. On peut utiliser la somme calculée en Q9 :

$$A(1/2)=\frac{1/2}{1-1/2-1/4}=2.$$

Les masses aux rangs positifs totalisent donc 1. Comme la seule autre valeur possible est 0, on en déduit $\boxed{\mathbb P(Y=0)=0}$.

### Q28
> [!INDICATION]
> Revenir à la définition spéciale de la valeur 0 : que signifie-t-elle pour la suite entière des lancers ?

#### Solution

La valeur 0 ne représente pas une paire commençant avant le premier lancer ; elle a été réservée au cas où aucune paire ne se produit jamais. Q27 signifie donc que **la suite des lancers présente presque sûrement une première paire de Pile consécutifs à un rang fini**.

> [!PIEGE]
> « Presque sûrement » n’est pas « pour toute suite imaginable de résultats ». Par exemple, une suite entièrement composée de Face ne contient aucune paire de Pile ; l’ensemble des suites sans paire a probabilité nulle.

### Q29
> [!INDICATION]
> Dans la somme de l’espérance, quel opérateur sur une série entière fait apparaître le facteur $n$ ?

> [!INDICATION]
> Après dérivation de $x^n$, contrôler la puissance de $x$ avant de remplacer $x$ par $1/2$.

#### Solution

Comme $Y\geq 0$, l’existence d’une espérance finie revient à la convergence de $\sum_{n\geq 1}np_n$. À l’intérieur de l’intervalle de convergence de $A$, la dérivation terme à terme donne

$$xA'(x)=\sum_{n=1}^{\infty}nF_nx^n.$$

Le point $1/2$ est intérieur à cet intervalle. Avec le facteur $1/2$ supplémentaire de Q26, il vient

$$
\begin{aligned}
\mathbb E(Y)&=\tfrac12\left[xA'(x)\right]_{x=1/2}\\
&=\tfrac14 A'(1/2).
\end{aligned}
$$

La dérivation de la fraction de Q9 donne

$$
\begin{aligned}
A'(x)&=\frac{(1-x-x^2)+x(1+2x)}{(1-x-x^2)^2}\\
&=\frac{1+x^2}{(1-x-x^2)^2}.
\end{aligned}
$$

En $1/2$, le numérateur vaut $5/4$ et le dénominateur $1/16$. On trouve $A'(1/2)=20$, puis

$$\boxed{\mathbb E(Y)=5}$$

> [!PIEGE]
> Si l’on compte les lancers **effectués pour observer** la paire, il faut aller jusqu’à son second Pile. Ce nombre vaut presque sûrement $Y+1$ et son espérance est 6. La variable demandée ici est $Y$.

## Partie V — Décomposition d’un entier

Une F-décomposition utilise des termes distincts, d’indices au moins égaux à 2, sans deux indices consécutifs. Les deux preuves centrales ont des objectifs différents : imposer un choix dans toute décomposition éventuelle, puis montrer que ce choix permet effectivement de construire une décomposition.

### V.A

### Q30
> [!INDICATION]
> Remplacer chaque valeur par son indice dans la table de Q1, en respectant l’indice minimal autorisé.

#### Solution

Les trois sommes valent bien 100. Il reste à examiner les indices, et non les écarts entre valeurs :

| Somme | Indices | Conclusion |
|---|---|---|
| $3+8+89$ | $4,6,11$ | **Oui** : chaque écart est supérieur à 1. |
| $1+2+8+89$ | $2,3,6,11$ | **Non** : les indices 2 et 3 sont consécutifs. |
| $3+8+34+55$ | $4,6,9,10$ | **Non** : les indices 9 et 10 sont consécutifs. |

Dans la deuxième ligne, on ne peut pas remplacer $F_2$ par $F_1$ pour déplacer l’indice du 1 : $F_1$ n’est pas autorisé.

### Q31
> [!INDICATION]
> Dans la table, repérer le plus grand terme qui ne dépasse pas la cible, le soustraire, puis examiner le reste. Vérifier les indices de la somme trouvée.

#### Solution

Pour 32, on prend 21, ce qui laisse 11. Le terme 8 laisse ensuite un reste de 3, lui-même terme de Fibonacci. En remettant les valeurs dans l’ordre croissant,

$$\boxed{32=3+8+21}$$

Les indices $4,6,8$ ne sont pas consécutifs deux à deux dans la liste choisie.

Pour 272, le plus grand poids possible est 233. Il reste 39. Le plus grand poids qui tient dans 39 est 34 et le reste est 5. Cela donne

$$\boxed{272=5+34+233}$$

Les indices sont $5,9,13$. À ce stade, la vérification des sommes et des indices suffit : il n’est pas encore nécessaire de savoir que le procédé réussit pour tout entier.

### V.B

### Q32
> [!INDICATION]
> Le paramètre de récurrence est le nombre de termes $r$. Enlever le plus grand terme laisse-t-il une décomposition admissible ?

> [!INDICATION]
> Comparer l’indice qui suit $k_{r-1}$ à celui qui précède $k_r$. C’est là que l’interdiction de deux indices voisins intervient.

#### Solution

Pour $r=1$, l’entier est $F_{k_1}$. Comme $k_1\geq 2$, le terme suivant est strictement plus grand : l’encadrement est acquis.

Supposons la propriété vraie pour toute décomposition à $r-1$ termes et considérons-en une à $r\geq 2$ termes. En ôtant $F_{k_r}$, on conserve une F-décomposition de somme $m$, dont le plus grand indice est $k_{r-1}$. L’hypothèse de récurrence donne

$$m<F_{k_{r-1}+1}.$$

Les indices $k_{r-1}$ et $k_r$ diffèrent d’au moins 2. Donc $k_{r-1}+1\leq k_r-1$ et, par croissance, $m<F_{k_r-1}$. Par suite,

$$
\begin{aligned}
n&=F_{k_r}+m\\
&<F_{k_r}+F_{k_r-1}\\
&=F_{k_r+1}.
\end{aligned}
$$

La borne inférieure résulte du fait que $F_{k_r}$ est un terme de la somme et que tous les termes sont positifs. La récurrence établit

$$\boxed{F_{k_r}\leq n<F_{k_r+1}}$$

> [!METHODE]
> L’inégalité décisive porte sur **la somme de tous les termes plus petits**, pas seulement sur l’avant-dernier. C’est pourquoi on applique l’hypothèse de récurrence à la décomposition privée de son dernier terme.

### Q33
> [!INDICATION]
> Si deux décompositions avaient des plus grands indices différents, dans quels intervalles de la forme $[F_k,F_{k+1}[$ l’entier $n$ devrait-il appartenir ?

#### Solution

Les intervalles $[F_k,F_{k+1}[$ pour $k\geq 2$ sont disjoints par croissance stricte. D’après Q32, le plus grand indice d’une F-décomposition de $n$ est donc imposé : c’est l’unique $k$ tel que $F_k\leq n<F_{k+1}$.

Considérons deux F-décompositions de $n$. Elles ont le même dernier terme $F_k$, qu’on enlève de part et d’autre. Si le reste est positif, les listes restantes sont deux F-décompositions de ce reste : leur dernier terme est encore le même. Chaque soustraction diminue strictement l’entier. Le procédé finit donc ; au reste nul, aucune des deux listes ne peut encore contenir de terme positif. Les listes initiales coïncident entièrement.

**Il y a au plus une F-décomposition de $n$.** Cette conclusion ne présuppose pas qu’il en existe une.

### Q34
> [!INDICATION]
> Pour construire une décomposition, choisir le terme que Q33 imposerait. Faire une récurrence forte sur l’entier à décomposer.

> [!INDICATION]
> Il ne suffit pas que le reste soit plus petit que $n$ : vérifier qu’il est trop petit pour faire intervenir le voisin immédiat du terme choisi.

#### Solution

L’initialisation est $1=F_2$. Soit $n>1$ ; supposons que tout entier compris entre 1 et $n-1$ possède une F-décomposition. Comme $F_2=1$ et que les termes tendent vers $+\infty$, il existe un plus grand indice $k\geq 2$ tel que $F_k\leq n$.

Posons $m=n-F_k$. Puisque $n<F_{k+1}$, la récurrence de Fibonacci fournit la borne

$$0\leq m<F_{k+1}-F_k=F_{k-1}.$$

- Si $m=0$, la décomposition à un terme convient.
- Si $m>0$, la récurrence forte fournit une décomposition de $m$, car $m<n$. Chacun de ses termes est au plus égal à $m$ et donc strictement inférieur à $F_{k-1}$. Tous ses indices sont au plus égaux à $k-2$. Adjoindre $F_k$ préserve ainsi la condition d’espacement et donne une somme égale à $n$.

L’existence est prouvée pour tout $n\geq 1$. Combinée à Q33, elle donne **l’existence et l’unicité de la F-décomposition**.

> [!METHODE]
> C’est la justification d’un algorithme glouton : le plus grand poids possible est imposé par Q32, et la borne sur le reste garantit que ce choix ne bloque pas la suite de la construction.

### V.C

### Q35
> [!INDICATION]
> La liste doit être indexée comme la suite. Traiter le cas où le seul indice demandé est 0, puis ajouter chaque nouveau terme en fin de liste.

#### Solution

On place d’abord $F_0$ dans la liste, puis $F_1$ seulement s’il est demandé. Lorsque la boucle arrive au rang $k$, les deux dernières cases contiennent $F_{k-2}$ et $F_{k-1}$.

```python
def fibonacci(p):
    termes = [0]
    if p >= 1:
        termes.append(1)
    for k in range(2, p + 1):
        termes.append(termes[-1] + termes[-2])
    return termes
```

La borne supérieure `p + 1` de `range` est exclue : le dernier terme calculé est bien $F_p$. Ainsi `fibonacci(0)` renvoie `[0]` et `fibonacci(5)` renvoie `[0, 1, 1, 2, 3, 5]`.

### Q36
> [!INDICATION]
> Suivre deux termes consécutifs et l’indice du premier. Le test de boucle doit porter sur le terme **suivant**, y compris dans le cas d’égalité à $n$.

#### Solution

On maintient l’invariant suivant : `a` vaut $F_p$, `b` vaut $F_{p+1}$ et `a <= n`. Tant que `b <= n`, on peut augmenter le rang sans perdre cette dernière inégalité.

```python
def recherche(n):
    p = 0
    a, b = 0, 1
    while b <= n:
        a, b = b, a + b
        p += 1
    return p
```

L’affectation simultanée calcule les deux nouvelles valeurs à partir des anciennes. La croissance vers l’infini garantit l’arrêt, qui a lieu lorsque $F_p\leq n<F_{p+1}$. Pour 7, l’encadrement est $5\leq 7<8$ : le rang renvoyé est 5.

> [!PIEGE]
> Tester `n = 0` et `n = 1`. Le premier cas doit renvoyer 0 ; le second doit renvoyer 2, et non 1, car il faut le **plus grand** indice dont le terme vaut au plus 1.

### Q37
> [!INDICATION]
> Calculer une fois la liste des poids utiles, puis la parcourir en sens inverse. Distinguer ce que l’on stocke, une valeur ou un indice, et l’ordre dans lequel on le renvoie.

#### Solution

Au début, la cible restante est $n$. Lorsqu’on rencontre en descendant un poids qui tient dans le reste, c’est le plus grand poids encore utilisable : on l’adopte et on le soustrait. La preuve de Q34 garantit que cette opération laisse un reste décomposable sans utiliser le poids voisin.

```python
def Fdecomposition(n):
    p = recherche(n)
    poids = fibonacci(p)
    reste = n
    choix = []
    for k in range(p, 1, -1):
        if poids[k] <= reste:
            choix.append(poids[k])
            reste -= poids[k]
    return choix[::-1]
```

La boucle examine $F_p$ jusqu’à $F_2$ inclus. Les valeurs retenues sont rangées par ordre décroissant, d’où l’inversion finale. Par exemple, pour 100, la sélection rencontre successivement 89, 8 et 3 ; la fonction renvoie bien `[3, 8, 89]`.

### V.D

### Q38
> [!INDICATION]
> Aligner deux lignes : une pour les poids croissants à partir de $F_2$, l’autre pour leur présence ou absence. Ajouter le marqueur seulement après ce travail.

#### Solution

Le plus grand poids inférieur ou égal à 100 est $F_{11}=89$ ; le suivant est 144. La décomposition de Q30 donne le tableau suivant :

| Poids | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 | 89 |
|---|---|---|---|---|---|---|---|---|---|---|
| Présence | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |

La ligne de présence comporte dix bits. On ajoute un onzième bit égal à 1, qui ne représente aucun poids. **Le code est `[0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1]`.**

> [!PIEGE]
> Les poids se lisent ici du plus petit au plus grand. Il ne faut ni retourner la ligne du tableau, ni placer le marqueur à gauche.

### Q39
> [!INDICATION]
> Adapter le parcours de Q37 : au lieu d’empiler les valeurs choisies, marquer leurs positions dans une liste déjà initialisée à zéro.

> [!INDICATION]
> Quel indice Python doit représenter $F_2$ ? En déduire celui de $F_k$ et le nombre de cases nécessaires avant le marqueur.

#### Solution

Si $p$ est fourni par `recherche`, il y a $p-1$ poids de $F_2$ à $F_p$ inclus. La case d’indice 0 représente $F_2$, celle d’indice 1 représente $F_3$ et, en général, celle d’indice `k - 2` représente $F_k$. On peut donc chercher les poids en sens décroissant tout en construisant la liste dans le sens demandé.

```python
def codage(n):
    p = recherche(n)
    poids = fibonacci(p)
    bits = [0] * (p - 1)
    reste = n
    for k in range(p, 1, -1):
        if poids[k] <= reste:
            bits[k - 2] = 1
            reste -= poids[k]
    return bits + [1]
```

La sélection est celle de l’unique F-décomposition d’après Q34. Pour $n=1$, un seul poids est examiné et choisi : la fonction renvoie `[1, 1]`, le plus court des codes.

### Q40
> [!INDICATION]
> Séparer les bits de données du marqueur. Parcourir les données en faisant avancer simultanément un couple de poids consécutifs.

> [!INDICATION]
> Pour contrôler la validité d’un mot binaire, distinguer la paire de 1 terminale d’une paire de 1 située dans les données.

#### Solution

Le premier bit de données a pour poids $F_2=1$, le second $F_3=2$. À chaque tour, si `a` est le poids courant, `bit * a` est exactement sa contribution à l’entier. On avance ensuite le couple de Fibonacci, même lorsque le bit est nul.

Une liste binaire arbitraire n’est pas nécessairement un code : dans un code valide, le plus grand poids est choisi, donc le marqueur final suit un 1. Avant le marqueur, deux 1 consécutifs sont interdits. La fonction ci-dessous vérifie ces conditions.

```python
def decodage(bits):
    if bits[-2:] != [1, 1]:
        raise ValueError("fin de code invalide")
    total = 0
    a, b = 1, 2
    precedent = 0
    for bit in bits[:-1]:
        if precedent == 1 and bit == 1:
            raise ValueError("deux poids voisins")
        total += bit * a
        a, b = b, a + b
        precedent = bit
    return total
```

La tranche `bits[:-1]` exclut le seul marqueur, pas le bit du plus grand poids. Sur le code de Q38, les contributions non nulles au total sont donc $3$, $8$ et $89$, ce qui restitue **100**.

> [!METHODE]
> Pour vérifier un couple codeur–décodeur, suivre un poids jusqu’au bout : $F_k$ est écrit en case `k - 2` par le codeur et relu avec ce même poids par le décodeur. Comme le marqueur n’est jamais additionné, `decodage(codage(n))` restitue $n$ pour tout $n\geq 1$.

## Bilan

- **Récurrences.** Deux suites vérifiant la même récurrence d’ordre deux sont identiques dès que deux valeurs initiales consécutives coïncident. Ce principe sert aussi bien à établir la formule explicite de Q6 qu’à identifier la loi de Q26.
- **Séries.** Avec la génératrice ordinaire, les décalages d’indice conduisent à une fraction rationnelle ; une dérivation fait apparaître le facteur $n$ nécessaire à l’espérance. Avec la génératrice exponentielle, la dérivation d’un produit fait apparaître les coefficients binomiaux.
- **Fourier.** Choisir un intervalle de longueur égale à une période peut rendre la parité exploitable ou un changement de variable licite sur tout l’intervalle ouvert. Pour intégrer une série, vérifier séparément le passage à la limite et la normalisation des coefficients.
- **Probabilités.** Une description exacte de l’événement précède le calcul. Le zéro placé juste avant `11` en Q22 élimine les chevauchements ; l’indépendance ne s’utilise qu’une fois les groupes de lancers identifiés.
- **Algorithmes.** Pour justifier un choix glouton, prouver ce qui impose le choix, puis ce qui garantit la validité du reste. Dans le programme, distinguer l’indice de Fibonacci, la valeur du poids et l’indice Python évite les décalages au codage comme au décodage.
