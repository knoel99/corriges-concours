# Bac général Terminale — Mathématiques (spécialité) — Métropole jour 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb7f3406f7b78bcdc9583e90a7703f796618c644#diff-3adf6401221b4602318251c8d10956986d1f29d0552609b0d151507729d60389) |

## Présentation du sujet

L’épreuve du 17 juin 2025 dure 4 heures. Il faut traiter les quatre exercices. La calculatrice en mode examen ou la calculatrice sans mémoire de type collège est autorisée. L’énoncé valorise la qualité des justifications et les traces de recherche.

- **Exercice 1 (5 points).** L’arbre des groupes sanguins fournit la probabilité de succès d’une loi binomiale. La dernière question exploite la variance d’une moyenne pour garantir une probabilité minimale.
- **Exercice 2 (6 points).** La partie A lit des informations sur une courbe. La partie B justifie les variations de pente et la position par rapport à une tangente. La partie C reprend cette position relative pour calculer une aire par intégration.
- **Exercice 3 (4 points).** Les quatre affirmations portent sur les vecteurs directeurs et normaux, l’intersection de deux droites et la projection orthogonale sur un plan.
- **Exercice 4 (5 points).** La première partie étudie une suite pour des relevés annuels. La seconde transforme une équation différentielle pour calculer la superficie à tout instant.

Les premières questions des exercices 1 et 2 et les deux premières affirmations de géométrie se traitent avec des calculs courts. Réserver un peu plus de temps à l’exercice 2, où le calcul d’aire mobilise les trois parties. À la relecture, contrôler en priorité les arrondis, le sens des inégalités et les bornes ouvertes des deux questions de seuil.

## Exercice 1

Dans un arbre, le produit des probabilités le long d’un chemin donne la probabilité de l’intersection. Les probabilités des chemins disjoints qui conduisent au même événement s’additionnent. À partir de la question 6, la variable étudiée est une moyenne de plusieurs comptages.

### Q1

> [!INDICATION]
> Au premier niveau de l’arbre, les quatre groupes couvrent toute la population. Quelle doit être la somme des probabilités qui leur correspondent ?

> [!INDICATION]
> Pour chaque groupe dont le rhésus positif est renseigné, compléter la paire de branches avec la probabilité conditionnelle de l’événement contraire.

#### Solution

Chaque personne appartient à un seul des quatre groupes. Le groupe O représente donc la part restante après les groupes A, B et AB.

$$
\begin{aligned}
P(O)&=1-\bigl(P(A)+P(B)+P(AB)\bigr)\\
&=1-(0{,}45+0{,}10+0{,}03)\\
&=0{,}42
\end{aligned}
$$

Au nœud $A$, par exemple, $0{,}85$ est la probabilité de rhésus positif parmi les personnes du groupe A. Pour le rhésus négatif, on obtient

$$
P_A(\overline R)=1-0{,}85
$$

Le même calcul aux nœuds $B$ et $AB$ donne le tableau. Les deux branches du nœud $O$ seront chiffrées ensuite. Sur l’arbre, elles sont tracées sans pointillés.

$$
\begin{array}{c|c|cc}
\text{Groupe }G & P(G) & P_G(R) & P_G(\overline R)\\
\hline
A & 0{,}45 & 0{,}85 & 0{,}15\\
B & 0{,}10 & 0{,}84 & 0{,}16\\
AB & 0{,}03 & 0{,}82 & 0{,}18\\
O & 0{,}42 & \text{—} & \text{—}
\end{array}
$$

### Q2

> [!INDICATION]
> Suivre le chemin qui passe d’abord par $B$, puis par $R$. À quelle population rapporte-t-on la proportion obtenue ?

#### Solution

On multiplie les deux poids du chemin.

$$
\begin{aligned}
P(B\cap R)&=P(B)P_B(R)\\
&=0{,}10\times0{,}84\\
&=\boxed{0{,}084}
\end{aligned}
$$

**8,4 % de la population française est de groupe B et de rhésus positif.** Le chiffre de 84 % donné dans l’énoncé se rapporte à la seule population du groupe B.

### Q3

> [!INDICATION]
> Décomposer l’événement $R$ en chemins qui y aboutissent, un pour chaque groupe sanguin.

> [!INDICATION]
> Dans l’expression de $P(R)$, laisser $P_O(R)$ comme inconnue. Les trois autres produits sont connus.

#### Solution

Les groupes forment une partition, donc la formule des probabilités totales s’écrit

$$
P(R)=P(A\cap R)+P(B\cap R)+P(AB\cap R)+P(O\cap R)
$$

On retranche à $P(R)$ les contributions des groupes A, B et AB. La contribution du groupe O vaut

$$
\begin{aligned}
P(O\cap R)&=0{,}8397-\bigl(0{,}45\times0{,}85+0{,}084+0{,}03\times0{,}82\bigr)\\
&=0{,}3486
\end{aligned}
$$

Cette probabilité est rapportée à la population entière. Pour calculer la proportion de rhésus positifs au sein du groupe O, on la divise par $P(O)$.

$$
\begin{aligned}
P_O(R)&=\frac{P(O\cap R)}{P(O)}\\
&=\frac{0{,}3486}{0{,}42}\\
&=\boxed{0{,}83}
\end{aligned}
$$

### Q4

> [!INDICATION]
> Repérer le chemin correspondant à un donneur universel. Pour calculer le poids manquant, utiliser la question précédente au nœud $O$.

#### Solution

Dans le cadre du sujet, l’événement « être donneur universel » est $O\cap\overline R$. La probabilité de rhésus négatif parmi les personnes de groupe O est

$$
\begin{aligned}
P_O(\overline R)&=1-P_O(R)\\
&=0{,}17
\end{aligned}
$$

En pondérant cette proportion par la fréquence du groupe O, on obtient

$$
\begin{aligned}
P(O\cap\overline R)&=P(O)P_O(\overline R)\\
&=0{,}42\times0{,}17\\
&=\boxed{0{,}0714}
\end{aligned}
$$

La probabilité cherchée est de 7,14 %.

### Q5.a

> [!INDICATION]
> Dans le choix d’une personne, nommer le succès. Examiner ensuite le nombre de répétitions, la probabilité du succès et l’indépendance des tirages.

#### Solution

Le succès est de tirer une personne donneuse universelle, avec la probabilité $0{,}0714$ retenue dans le modèle. Les 100 tirages assimilés à des tirages avec remise sont des épreuves de Bernoulli indépendantes de même probabilité de succès. La variable $X$ comptant les succès,

$$
\boxed{X\sim\mathcal B(100\,;0{,}0714)}
$$

### Q5.b

> [!INDICATION]
> Traduire « au plus 7 » par une inégalité sur $X$. Quelles valeurs entières entrent dans la somme ?

#### Solution

« Au plus 7 » inclut toutes les valeurs de $0$ à $7$, bornes comprises. Pour chaque valeur de $k$, le coefficient binomial compte les façons de placer ces succès parmi les 100 tirages. En sommant les probabilités correspondantes, avec $p=0{,}0714$, on trouve

$$
P(X\le 7)=\sum_{k\in\{0,\ldots,7\}}\binom{100}{k}p^k(1-p)^{100-k}
$$

Avec la fonction de probabilité cumulée de la loi binomiale à la calculatrice, la valeur obtenue commence par $0{,}5771438$. **À $10^{-3}$ près, la réponse est $0{,}577$.**

### Q5.c

> [!INDICATION]
> Retrouver les formules de l’espérance et de la variance en fonction des deux paramètres de la loi binomiale.

#### Solution

Pour une loi binomiale de paramètres $n$ et $p$, l’espérance vaut $np$. La variance vaut $np(1-p)$. On applique ces formules avec $n=100$ et $p=0{,}0714$.

$$
\begin{aligned}
E(X)&=100\times0{,}0714\\
&=\boxed{7{,}14}
\end{aligned}
$$

$$
\begin{aligned}
V(X)&=100\times0{,}0714\times(1-0{,}0714)\\
&=6{,}630204
\end{aligned}
$$

**À $10^{-2}$ près, $V(X)\approx 6{,}63$.** L’espérance correspond au nombre moyen de donneurs universels sur un grand nombre d’échantillons de 100 personnes. Elle peut donc prendre une valeur non entière.

### Q6.a

> [!INDICATION]
> Identifier ce que compte le numérateur de $M_N$, puis ce que change la division par $N$.

#### Solution

Le numérateur compte tous les donneurs universels des $N$ échantillons. La division par le nombre de villes donne **le nombre moyen de donneurs universels par échantillon de 100 personnes, sur les $N$ villes**.

### Q6.b

> [!INDICATION]
> Appliquer la linéarité de l’espérance à la somme puis au facteur $1/N$.

#### Solution

La linéarité de l’espérance permet de distribuer le calcul sur les termes de la moyenne.

$$
\begin{aligned}
E(M_N)&=\frac{1}{N}\bigl(E(X_1)+\cdots+E(X_N)\bigr)\\
&=\frac{N\times7{,}14}{N}\\
&=\boxed{7{,}14}
\end{aligned}
$$

L’espérance de la moyenne est ici égale à l’espérance commune des comptages.

### Q6.c

> [!INDICATION]
> Pour traiter la variance, faire intervenir l’indépendance dans la somme et examiner l’effet de la constante $1/N$.

#### Solution

Pour une variable $Y$ et une constante $a$, la règle est

$$
V(aY)=a^2V(Y)
$$

Comme les $X_i$ sont indépendantes, la variance de leur somme est la somme de leurs variances. On utilise la valeur commune $6{,}63$ fixée dans cette partie.

$$
\begin{aligned}
V(M_N)&=\frac{1}{N^2}V(X_1+\cdots+X_N)\\
&=\frac{1}{N^2}\sum_{i=1}^{N}V(X_i)\\
&=\frac{N\times 6{,}63}{N^2}\\
&=\boxed{\frac{6{,}63}{N}}
\end{aligned}
$$

> [!METHODE]
> Avec des variables indépendantes de même variance, la variance de leur moyenne diminue en $1/N$ et leur moyenne a un écart type qui diminue en $1/\sqrt N$.

### Q6.d

> [!INDICATION]
> Écrire la condition d’appartenance à l’intervalle à l’aide de la distance à son centre. Appliquer l’inégalité de Bienaymé–Tchebychev à l’événement contraire.

> [!INDICATION]
> Une fois obtenue une borne inférieure de la probabilité demandée, chercher pour quels entiers $N$ cette borne atteint le niveau fixé.

#### Solution

La moyenne est dans $]7\,;7{,}28[$ exactement lorsque sa distance à $7{,}14$ est strictement inférieure à $0{,}14$. L’événement contraire comprend les deux bornes. Pour tout réel $a>0$, l’inégalité de Bienaymé–Tchebychev donne

$$
P\bigl(|M_N-E(M_N)|\ge a\bigr)\le\frac{V(M_N)}{a^2}
$$

Ici on prend $a=0{,}14$. En passant à l’événement contraire, on obtient

$$
P(7<M_N<7{,}28)\ge 1-\frac{6{,}63}{N(0{,}14)^2}
$$

Pour que le membre de droite soit au moins $0{,}95$, il faut que la fraction soit au plus $0{,}05$. Comme $N$ est positif,

$$
N\ge \frac{6{,}63}{0{,}05(0{,}14)^2}
$$

Le seuil vaut exactement $331\,500/49$, soit environ $6\,765{,}306$. La borne augmente avec $N$. Elle est donc suffisante pour la première fois à **$N=6\,766$ villes**.

> [!PIEGE]
> L’arrondi doit se faire à l’entier supérieur pour respecter la condition sur $N$. La question porte sur la garantie fournie par cette borne.

## Exercice 2 — Partie A — Lectures graphiques

La pente de la tangente donne le nombre dérivé. L’évolution des pentes renseigne sur la convexité. Les expressions de la partie B permettent de contrôler les lectures du tracé.

### Q1

> [!INDICATION]
> Utiliser les deux points dont l’énoncé donne les coordonnées sur la tangente en $A$. Calculer la variation d’ordonnée par unité de variation d’abscisse.

#### Solution

Le nombre dérivé $f'(1)$ est le coefficient directeur de $T_A$. Cette droite passe par $A(1\,;2)$ et $C(3\,;0)$.

$$
\begin{aligned}
f'(1)&=\frac{y_C-y_A}{x_C-x_A}\\
&=\frac{0-2}{3-1}\\
&=\boxed{-1}
\end{aligned}
$$

### Q2

> [!INDICATION]
> Chercher sur la courbe les points où la tangente a un coefficient directeur nul. Examiner tout l’intervalle indiqué.

#### Solution

Une tangente de pente nulle est horizontale. Sur $]0\,;3]$, la courbe monte, redescend, puis remonte. Le tracé présente une tangente horizontale au maximum local et une au minimum local. **L’équation $f'(x)=0$ a deux solutions dans $]0\,;3]$.**

Pour contrôler ce compte, on factorise l’expression de la partie B.

$$
f'(x)=(2\ln x-1)(\ln x+1)
$$

Le produit est nul lorsque $\ln x$ vaut $1/2$ ou $-1$. On obtient $\mathrm e^{1/2}$ et $\mathrm e^{-1}$. Ces deux abscisses appartiennent à l’intervalle demandé.

### Q3

> [!INDICATION]
> Près de l’abscisse $0{,}2$, observer comment les pentes des tangentes évoluent quand on avance vers la droite.

#### Solution

Le tracé se courbe vers le bas au voisinage de $0{,}2$. Les pentes des tangentes y diminuent, ce qui indique une dérivée seconde négative. L’expression obtenue en partie B permet de vérifier le signe strict.

$$
f''(0{,}2)=5\bigl(4\ln(0{,}2)+1\bigr)
$$

Comme $0{,}2<\mathrm e^{-1/4}$, on a $\ln(0{,}2)<-1/4$. L’expression est donc strictement négative.

$$
\boxed{f''(0{,}2)<0}
$$

> [!METHODE]
> Pour interpréter $f'$ sur un graphique, considérer la pente à l’abscisse donnée. Pour interpréter $f''$, comparer les pentes aux abscisses voisines.

## Exercice 2 — Partie B — Étude de la fonction $f$

La substitution $X=\ln x$ ramène plusieurs questions à l’étude d’un trinôme. Pour étudier la convexité, on regarde le signe de la dérivée seconde et ses changements de signe.

### Q1

> [!INDICATION]
> Calculer le discriminant du trinôme. Relier ensuite un éventuel zéro de $f$ à une racine de ce trinôme.

#### Solution

Le discriminant est

$$
\begin{aligned}
\Delta&=(-3)^2-4\times2\times2\\
&=-7
\end{aligned}
$$

Comme $\Delta<0$, l’équation $2X^2-3X+2=0$ **n’a aucune solution réelle**.

Sur $]0\,;+\infty[$, le facteur $x$ de $f(x)$ est strictement positif. Pour que $f(x)$ s’annule, il faudrait donc que $X=\ln x$ soit une racine réelle du trinôme. **Il n’y a aucun point d’intersection de $\mathcal C_f$ avec l’axe des abscisses.**

### Q2

> [!INDICATION]
> Quand $x$ tend vers $+\infty$, quel terme domine dans l’expression entre parenthèses ? On peut factoriser par ce terme ou utiliser la limite d’un trinôme.

#### Solution

Pour $x>1$, on peut mettre $(\ln x)^2$ en facteur dans la parenthèse.

$$
f(x)=x(\ln x)^2\left(2-\frac{3}{\ln x}+\frac{2}{(\ln x)^2}\right)
$$

Quand $x$ tend vers l’infini, $\ln x$ tend vers $+\infty$. La parenthèse tend donc vers $2$. Les deux autres facteurs tendent vers $+\infty$, ce qui donne

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q3.a

> [!INDICATION]
> Dériver le carré du logarithme en utilisant la règle de dérivation d’une composée. Factoriser par le facteur issu de la dérivée de $\ln x$.

#### Solution

On part de $f'(x)=2(\ln x)^2+\ln x-1$. Dans la dérivée de $(\ln x)^2$, le facteur $2\ln x$ vient du carré et le facteur $1/x$ de la dérivée du logarithme. Le terme constant disparaît. Pour tout $x>0$,

$$
\begin{aligned}
f''(x)&=2\cdot 2\ln x\cdot\frac{1}{x}+\frac{1}{x}\\
&=\boxed{\frac{4\ln x+1}{x}}
\end{aligned}
$$

### Q3.b

> [!INDICATION]
> Le dénominateur a le même signe sur tout le domaine. Résoudre l’équation qui annule le numérateur, puis déterminer son signe de part et d’autre.

#### Solution

Le dénominateur $x$ est strictement positif. Le numérateur $4\ln x+1$ est strictement croissant et s’annule lorsque $\ln x=-1/4$. L’unique abscisse où $f''$ s’annule est donc $x_0=\mathrm e^{-1/4}$.

$$
\begin{array}{c|c|c}
\text{Abscisses} & \text{Signe de }f'' & \text{Convexité de }f\\
\hline
0<x<x_0 & \text{Négatif} & \text{Concave}\\
x_0 & \text{Nul} & \text{Changement de convexité}\\
x>x_0 & \text{Positif} & \text{Convexe}
\end{array}
$$

**$f$ est concave sur $]0\,;x_0]$ et convexe sur $[x_0\,;+\infty[$.**

Comme la dérivée seconde change de signe à cette abscisse, **la courbe possède un point d’inflexion d’abscisse $\mathrm e^{-1/4}$**.

### Q3.c

> [!INDICATION]
> Situer $[1\,;+\infty[$ et le point de tangence dans les intervalles étudiés. Utiliser la propriété d’une tangente à une courbe convexe.

#### Solution

L’intervalle $[1\,;+\infty[$ est inclus dans l’intervalle de convexité puisque $1>\mathrm e^{-1/4}$. La tangente $T_B$ est tracée au point d’abscisse $\mathrm e$, qui est dans cet intervalle.

La courbe d’une fonction dérivable convexe reste au-dessus de chacune de ses tangentes sur l’intervalle de convexité. **Ainsi, $\mathcal C_f$ est au-dessus de $T_B$ sur $[1\,;+\infty[$.**

Cette propriété se retrouve en étudiant l’écart entre la fonction et sa tangente. La dérivée de cet écart vaut $f'(x)-f'(\mathrm e)$. Puisque $f'$ est croissante sur l’intervalle, l’écart décroît jusqu’à $\mathrm e$ puis croît. Son minimum vaut zéro au point de tangence.

## Exercice 2 — Partie C — Calcul d’aire

On détermine l’équation de la tangente pour écrire la hauteur du domaine à chaque abscisse. La partie B identifie la courbe supérieure sur tout l’intervalle d’intégration.

### Q1

> [!INDICATION]
> Utiliser l’équation d’une tangente en un point d’abscisse donnée, puis calculer la pente en utilisant $\ln(\mathrm e)$.

#### Solution

Pour une tangente au point d’abscisse $a$, l’ordonnée s’écrit

$$
y=f(a)+f'(a)(x-a)
$$

Ici $a=\mathrm e$ et l’ordonnée de $B$ vaut $\mathrm e$. En utilisant $\ln\mathrm e=1$, on trouve

$$
\begin{aligned}
f'(\mathrm e)&=2(1)^2+1-1\\
&=2
\end{aligned}
$$

D’où l’équation $y=\mathrm e+2(x-\mathrm e)$, qui s’écrit

$$
\boxed{y=2x-\mathrm e}
$$

### Q2

> [!INDICATION]
> Dans le produit $x\ln x$, choisir de dériver le facteur dont la dérivée simplifiera l’intégrande.

> [!INDICATION]
> Prendre une primitive de l’autre facteur, puis simplifier le produit dans l’intégrale restante.

#### Solution

On choisit $u(x)=\ln x$ et $v'(x)=x$. Alors $u'(x)=1/x$ et on peut prendre $v(x)=x^2/2$. Les deux dérivées sont continues sur $[1\,;\mathrm e]$.

Le produit $u'v$ est simplement $x/2$. L’intégration par parties donne

$$
\begin{aligned}
\int_1^{\mathrm e}x\ln x\,\mathrm dx
&=\left[\frac{x^2}{2}\ln x\right]_1^{\mathrm e}-\int_1^{\mathrm e}\frac{x}{2}\,\mathrm dx\\
&=\frac{\mathrm e^2}{2}-\left[\frac{x^2}{4}\right]_1^{\mathrm e}\\
&=\frac{\mathrm e^2}{2}-\frac{\mathrm e^2-1}{4}\\
&=\boxed{\frac{\mathrm e^2+1}{4}}
\end{aligned}
$$

Le terme évalué en $1$ dans le premier crochet s’annule grâce à $\ln 1=0$.

### Q3

> [!INDICATION]
> La partie B permet d’identifier la courbe supérieure. Écrire l’aire comme une intégrale d’une différence d’ordonnées.

> [!INDICATION]
> Après avoir développé $f(x)$, simplifier avec l’expression de la tangente. Repérer l’intégrale calculée à la question précédente, celle fournie dans l’énoncé et le terme constant.

#### Solution

Sur $[1\,;\mathrm e]$, la hauteur du domaine vaut $f(x)-(2x-\mathrm e)$ et reste positive ou nulle. En développant, les termes en $2x$ s’annulent.

$$
\begin{aligned}
\mathcal A&=\int_1^{\mathrm e}\bigl(f(x)-(2x-\mathrm e)\bigr)\,\mathrm dx\\
&=2\int_1^{\mathrm e}x(\ln x)^2\,\mathrm dx
-3\int_1^{\mathrm e}x\ln x\,\mathrm dx
+\int_1^{\mathrm e}\mathrm e\,\mathrm dx
\end{aligned}
$$

Le premier terme utilise l’intégrale admise, le second l’intégrale calculée en C.2. Le dernier intègre une constante sur un intervalle de longueur $\mathrm e-1$.

$$
\begin{aligned}
\mathcal A&=2\frac{\mathrm e^2-1}{4}-3\frac{\mathrm e^2+1}{4}+\mathrm e(\mathrm e-1)\\
&=\frac{-\mathrm e^2-5}{4}+\mathrm e^2-\mathrm e\\
&=\boxed{\frac{3\mathrm e^2-4\mathrm e-5}{4}}
\end{aligned}
$$

L’aire vaut environ $1{,}574$ en unités d’aire.

> [!METHODE]
> Pour calculer l’aire entre deux courbes, établir leur ordre sur l’intervalle, puis intégrer l’ordonnée supérieure diminuée de l’ordonnée inférieure. Ici la tangente passe sous l’axe des abscisses sur une partie de l’intervalle et reste le bord inférieur du domaine.

## Exercice 3

Une droite est déterminée par un point et un vecteur directeur non nul. Un vecteur normal à un plan est orthogonal à tout vecteur directeur du plan.

### Q1 — Affirmation 1

> [!INDICATION]
> Lire un point et un vecteur directeur dans la représentation proposée. Comparer ce vecteur à celui obtenu en soustrayant les coordonnées de $A$ à celles de $B$.

#### Solution

En prenant $t=0$, on obtient $B(3\,;2\,;-1)$. Les coefficients de $t$ donnent un vecteur directeur $\vec u$ de la droite proposée.

$$
\vec u=\begin{pmatrix}-2\\-1\\3\end{pmatrix}
$$

$$
\overrightarrow{AB}=\begin{pmatrix}3-(-1)\\2-0\\-1-5\end{pmatrix}
$$

En calculant les composantes, on trouve

$$
\vec u=-\frac12\overrightarrow{AB}
$$

La droite proposée passe par $B$ et a une direction parallèle à celle de $(AB)$. Elle coïncide donc avec $(AB)$. **L’affirmation 1 est vraie.**

### Q1 — Affirmation 2

> [!INDICATION]
> Tester l’orthogonalité de $\vec n$ avec des vecteurs du plan. Prendre ceux qui joignent l’origine à $A$ et $B$.

#### Solution

On calcule les produits scalaires de $\vec n$ avec $\overrightarrow{OA}$ et $\overrightarrow{OB}$, qui sont tous deux des vecteurs du plan.

$$
\begin{aligned}
\vec n\cdot\overrightarrow{OA}&=5\times(-1)-2\times0+1\times5\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{OB}&=5\times3-2\times2+1\times(-1)\\
&=10
\end{aligned}
$$

Le second produit scalaire est non nul, donc $\vec n$ ne peut pas être un vecteur normal du plan. **L’affirmation 2 est fausse.**

### Q2 — Affirmation 3

> [!INDICATION]
> Deux droites qui se coupent sont coplanaires. Chercher des paramètres $k$ et $s$ qui donnent le même point.

> [!INDICATION]
> Additionner les égalités obtenues avec les coordonnées $x$ et $y$ élimine $k$. Vérifier ensuite la coordonnée $z$ pour le couple de paramètres trouvé.

#### Solution

Un point commun doit avoir la même somme $x+y$ dans les deux représentations paramétriques. Sur $d$, cette somme vaut $23$. Sur $d'$, elle vaut $3+8s$. On obtient

$$
23=3+8s
$$

Donc $s=5/2$. L’abscisse correspondante sur $d'$ vaut $11$. Sur $d$, elle donne $k=-4$. Avec ces valeurs, les deux ordonnées valent $12$. Les dernières coordonnées vérifient

$$
-6+2(-4)=-14
$$

$$
1-6(5/2)=-14
$$

Ainsi $I(11\,;12\,;-14)$ est un point commun. Les vecteurs directeurs $(1\,;-1\,;2)$ et $(4\,;4\,;-6)$ sont non colinéaires, comme le montrent les deux premières composantes. Les droites sont sécantes en $I$. Elles appartiennent au plan passant par $I$ et dirigé par ces deux vecteurs. **L’affirmation 3 est fausse.**

### Q3 — Affirmation 4

> [!INDICATION]
> Pour calculer la distance, chercher le projeté orthogonal $H$ de $C$ sur le plan. Les coefficients de l’équation cartésienne donnent la direction de $(CH)$.

> [!INDICATION]
> Paramétrer la droite issue de $C$ dans cette direction. Substituer les coordonnées du point courant dans l’équation du plan.

#### Solution

Un vecteur normal à $\mathcal P$ est $\vec n_{\mathcal P}(1\,;-1\,;1)$. La droite issue de $C$ perpendiculaire à $\mathcal P$ se paramètre ainsi, avec $t$ réel.

$$
\begin{cases}
x=2+t\\
y=-1-t\\
z=2+t
\end{cases}
$$

À l’intersection $H$ avec le plan, on doit avoir

$$
(2+t)-(-1-t)+(2+t)+1=0
$$

Le premier membre se réduit à $6+3t$, ce qui donne $t=-2$. Ainsi $H(0\,;1\,;0)$ est le projeté orthogonal de $C$. La distance du point au plan est la norme de $\overrightarrow{CH}$.

$$
\begin{aligned}
CH&=\sqrt{(0-2)^2+(1-(-1))^2+(0-2)^2}\\
&=\sqrt{12}\\
&=2\sqrt 3
\end{aligned}
$$

**L’affirmation 4 est vraie.**

## Exercice 4 — Partie A — Étude d’un modèle discret

Le rang $n$ compte les années entières écoulées depuis le 1er juillet 2024. La croissance de $h$ sert à contrôler la suite par récurrence. La continuité de $h$ servira ensuite à déterminer la limite, une fois la convergence établie.

### Q1

> [!INDICATION]
> Traduire l’année 2025 par un rang, puis appliquer la relation de récurrence une fois.

#### Solution

Le relevé du 1er juillet 2025 vient un an après le relevé initial. On calcule donc $u_1$.

$$
\begin{aligned}
u_1&=-0{,}02u_0^2+1{,}3u_0\\
&=-0{,}02\times 1^2+1{,}3\times1\\
&=1{,}28
\end{aligned}
$$

**Le modèle prévoit 1,28 ha le 1er juillet 2025.**

### Q2.a

> [!INDICATION]
> Faire porter la récurrence sur tout l’encadrement. À l’initialisation, utiliser le terme calculé à la question précédente.

> [!INDICATION]
> À l’étape d’hérédité, appliquer la fonction croissante aux quatre termes. Calculer ses valeurs aux deux extrémités de l’encadrement pour revenir aux bornes demandées.

#### Solution

La propriété au rang $n$ est $1\le u_n\le u_{n+1}\le20$.

**Initialisation.** Comme $u_0=1$ et $u_1=1{,}28$, elle est vraie au rang $0$.

**Hérédité.** Supposons-la vraie au rang $n$. Alors $u_n$ et $u_{n+1}$ sont rangés dans cet ordre, entre 1 et 20. Tous les termes de l’encadrement appartiennent à $[0\,;20]$, intervalle sur lequel $h$ est croissante. Les comparaisons sont donc conservées après application de $h$.

$$
\begin{aligned}
h(1)&\le h(u_n)\\
h(u_n)&\le h(u_{n+1})\\
h(u_{n+1})&\le h(20)
\end{aligned}
$$

Les valeurs aux extrémités sont

$$
h(1)=1{,}28
$$

$$
h(20)=-0{,}02\times20^2+1{,}3\times20
$$

$$
h(20)=18
$$

Ainsi $h(1)\ge1$ et $h(20)\le20$. Comme $h(u_n)=u_{n+1}$ et $h(u_{n+1})=u_{n+2}$, on obtient $1\le u_{n+1}\le u_{n+2}\le20$. La propriété est héréditaire.

**Par récurrence, pour tout entier naturel $n$, on a $1\le u_n\le u_{n+1}\le20$.**

> [!METHODE]
> Pour une suite définie par itération d’une fonction croissante, un même encadrement peut prouver à la fois la croissance de la suite et la stabilité de l’intervalle où l’on applique cette fonction.

### Q2.b

> [!INDICATION]
> Quelles deux informations de l’encadrement permettent d’appliquer le théorème de convergence monotone ?

#### Solution

L’encadrement montre que $(u_n)$ est croissante et majorée par $20$. Par le théorème de convergence des suites croissantes et majorées, **$(u_n)$ converge**. Comme tous ses termes sont dans $[1\,;20]$, sa limite $L$ appartient aussi à cet intervalle.

### Q2.c

> [!INDICATION]
> Passer à la limite dans $u_{n+1}=h(u_n)$ en justifiant le passage par $h$. Après résolution, exploiter l’encadrement de $L$.

#### Solution

Les suites $(u_n)$ et $(u_{n+1})$ ont la même limite $L$.

La fonction $h$ est polynomiale et donc continue en $L$. Par conséquent, $h(u_n)$ tend vers $h(L)$. La relation de récurrence donne

$$
L=h(L)
$$

Cela revient à résoudre

$$
L=-0{,}02L^2+1{,}3L
$$

$$
0{,}02L(15-L)=0
$$

Les deux solutions possibles sont $0$ et $15$. L’encadrement $L\in[1\,;20]$ sélectionne **$L=15$**, soit une superficie limite de 15 ha.

### Q3.a

> [!INDICATION]
> Situer le seuil par rapport à la limite. Utiliser le fait que les termes d’une suite convergente finissent par appartenir à tout intervalle ouvert qui contient sa limite.

#### Solution

La limite $15$ appartient à l’intervalle ouvert $]14\,;+\infty[$. Par convergence, les termes de la suite appartiennent à cet intervalle à partir d’un certain rang. **La superficie dépassera donc 14 ha** d’après le modèle.

### Q3.b

> [!INDICATION]
> Garder le sens de « dépasser » pour choisir la condition de la boucle. Tant que le terme courant ne franchit pas le seuil, passer au relevé de l’année suivante.

> [!INDICATION]
> Incrémenter le rang d’une unité et calculer le terme suivant avec la relation de récurrence.

#### Solution

```python
def seuil():
    n = 0
    u = 1
    while u <= 14:
        n = n + 1
        u = -0.02 * u**2 + 1.3 * u
    return n

print(seuil())
```

À chaque test, `u` vaut $u_n$. La boucle parcourt les relevés dans l’ordre. La convergence vers $15$ garantit qu’elle s’arrête et la condition d’arrêt assure que le rang renvoyé est celui du premier dépassement strict.

L’appel `print(seuil())` affiche **18**. Les valeurs au dix-septième et au dix-huitième anniversaire du relevé initial confirment le franchissement.

$$
u_{17}\approx13{,}791
$$

$$
u_{18}\approx14{,}124
$$

Dans le modèle discret, le premier relevé au-dessus de 14 ha est celui du 1er juillet 2042.

> [!PIEGE]
> Si le terme vaut exactement $14$, le programme doit poursuivre la boucle. C’est le sens du test `u <= 14`.

## Exercice 4 — Partie B — Étude d’un modèle continu

L’équation différentielle de départ contient un terme quadratique. La dérivée de l’inverse fait apparaître un dénominateur carré, ce qui permet de ramener le problème à une équation de la forme $y'=ay+b$. Le temps $t$ peut prendre toute valeur réelle positive ou nulle.

### Q1

> [!INDICATION]
> Dériver $g=1/f$. Utiliser l’hypothèse sur les zéros de $f$ pour justifier que cette règle s’applique sur tout l’intervalle.

> [!INDICATION]
> Substituer l’expression de $f'$ donnée par $(E_1)$, simplifier, puis repérer $1/f$ dans le résultat.

#### Solution

La fonction $f$ est dérivable et ne s’annule pas sur l’intervalle considéré. La fonction $g=1/f$ y est donc dérivable. L’équation $(E_1)$ donne

$$
f'(t)=0{,}02f(t)(15-f(t))
$$

Pour tout $t\ge0$,

$$
\begin{aligned}
g'(t)&=-\frac{f'(t)}{f(t)^2}\\
&=-\frac{0{,}02f(t)(15-f(t))}{f(t)^2}\\
&=-0{,}02\left(\frac{15}{f(t)}-1\right)\\
&=-0{,}3g(t)+0{,}02
\end{aligned}
$$

**La fonction $g$ vérifie $(E_2)$ sur $[0\,;+\infty[$.**

### Q2

> [!INDICATION]
> Chercher d’abord une solution constante, puis utiliser les solutions de l’équation homogène associée.

#### Solution

Pour qu’une fonction constante de valeur $c$ vérifie $(E_2)$, sa dérivée doit être nulle. On résout donc

$$
-0{,}3c+0{,}02=0
$$

On trouve $c=1/15$. Si $y$ est une solution, la fonction $z=y-c$ vérifie $z'=-0{,}3z$. Réciproquement, ajouter $c$ à toute solution de cette équation homogène donne une solution de $(E_2)$.

L’équation homogène a pour solutions les fonctions $t\mapsto K\mathrm e^{-0{,}3t}$. En ajoutant la constante, on obtient **toutes les solutions de $(E_2)$**, avec $K$ réel.

$$
\boxed{y(t)=K\mathrm e^{-0{,}3t}+\frac{1}{15}}
$$

### Q3

> [!INDICATION]
> Convertir la condition $f(0)=1$ en une condition sur $g$. L’utiliser pour fixer la constante dans la famille des solutions, puis revenir à $f$.

#### Solution

Comme $f(0)=1$, on a $g(0)=1$. À l’instant initial, l’exponentielle vaut $1$. La condition sur $g$ donne

$$
K+\frac{1}{15}=1
$$

On trouve $K=14/15$. En réduisant au même dénominateur,

$$
g(t)=\frac{14\mathrm e^{-0{,}3t}+1}{15}
$$

La relation $f=1/g$ donne, pour tout $t\ge0$,

$$
\boxed{f(t)=\frac{15}{14\mathrm e^{-0{,}3t}+1}}
$$

Cette expression redonne bien $f(0)=1$ puisque le dénominateur vaut $15$ en $0$.

### Q4

> [!INDICATION]
> Suivre la limite de l’exponentielle, puis celle du dénominateur.

#### Solution

Comme $-0{,}3t$ tend vers $-\infty$, on a

$$
\lim_{t\to+\infty}\mathrm e^{-0{,}3t}=0
$$

Le dénominateur de $f(t)$ tend donc vers $1$, une valeur non nulle, tandis que le numérateur est constant.

$$
\boxed{\lim_{t\to+\infty}f(t)=15}
$$

La superficie couverte tend vers 15 ha, valeur limite commune aux deux modèles.

### Q5

> [!INDICATION]
> Déterminer le signe du dénominateur, puis multiplier l’inéquation par ce dénominateur et isoler l’exponentielle.

> [!INDICATION]
> Appliquer le logarithme, qui est croissant. Observer le signe du coefficient de $t$ avant de diviser.

#### Solution

L’expression $14\mathrm e^{-0{,}3t}+1$ est strictement positive. On conserve donc le sens de l’inégalité en la multipliant par ce dénominateur. La condition $f(t)>14$ devient

$$
15>14\bigl(14\mathrm e^{-0{,}3t}+1\bigr)
$$

En développant et en soustrayant $14$, on trouve

$$
1>196\mathrm e^{-0{,}3t}
$$

$$
\mathrm e^{-0{,}3t}<\frac{1}{196}
$$

Comme le logarithme est strictement croissant, cette dernière inégalité équivaut à

$$
-0{,}3t<-\ln(196)
$$

On divise par $-0{,}3$, ce qui inverse le sens de l’inégalité.

$$
t>\frac{\ln(196)}{0{,}3}
$$

Le seuil de temps est positif. L’ensemble des solutions sur $[0\,;+\infty[$ est donc

$$
\boxed{\left]\frac{\ln(196)}{0{,}3}\,;+\infty\right[}
$$

La surface **atteint 14 ha après $\ln(196)/0{,}3$ années**, soit environ 17,6 ans après le 1er juillet 2024. **Elle dépasse 14 ha à tout instant ultérieur.**

## Bilan

- **Probabilités.** Une partition permet de remonter du total à une branche inconnue. Pour une moyenne de variables indépendantes, le facteur $1/N$ intervient au carré dans le calcul de la variance. L’inégalité de Bienaymé–Tchebychev s’applique ensuite à l’écart à l’espérance.
- **Analyse.** La pente d’une tangente se lit avec $f'$. Le signe de $f''$ donne les intervalles de convexité, puis la position par rapport à une tangente. Ce dernier résultat permet d’écrire l’intégrale d’aire avec la bonne différence.
- **Géométrie.** Pour une intersection de droites, contrôler les trois coordonnées avec les mêmes paramètres. Pour une distance à un plan, prendre la normale au plan comme direction de la droite de projection.
- **Modèles d’évolution.** Encadrer une suite, établir sa convergence et déterminer sa limite sont trois étapes distinctes. Pour un modèle continu, un changement de fonction peut ramener à une équation différentielle du premier ordre à coefficients constants. Comparer les deux modèles en tenant compte des dates auxquelles chacun est défini.
