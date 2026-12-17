# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane sujet 1, jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1e5e74d655971196c351e7f3f9eb222f158cbdcc#diff-7f39af9a58e3381d4a7955510389cc99ae776335abf1e6938b5a2e4c63ebe4b9) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices parmi les quatre proposés. Chaque exercice choisi vaut sept points, puis le total est ramené sur 20. Les calculatrices en mode examen actif et les modèles sans mémoire sont autorisés. Les quatre exercices sont traités ici.

- **Exercice 1.** Six questions à choix multiples mobilisent les limites, la convexité, les suites et la vérification d’une primitive. Les calculs sont courts et les questions indépendantes. Le sujet demande le numéro de chaque question et la lettre de la réponse choisie. Le guide fournit aussi les justifications.
- **Exercice 2.** L’arbre des visites sert à déterminer des probabilités conditionnelles, puis la loi de la dépense et son espérance. La dernière question introduit de nouveaux tirages auxquels on applique la loi binomiale.
- **Exercice 3.** La partie A étudie les variations de $\ln x/x$ et l’existence de solutions d’une équation. La partie B montre par récurrence qu’une suite est croissante et majorée, puis en déduit sa convergence. Les deux parties se rejoignent au moment d’approcher la limite.
- **Exercice 4.** Les coordonnées et les produits scalaires permettent de déterminer la position relative d’une droite et d’un plan, puis de calculer une distance et le volume d’un tétraèdre.

Pour choisir vos trois exercices, repérez les premiers calculs que vous savez engager et les raisonnements que vous pouvez mener jusqu’au bout. Gardez du temps pour vérifier les seuils de probabilité, les valeurs approchées et le paramètre commun aux trois coordonnées d’un point.

## Exercice 1 — Fonctions, suites

Pour le QCM, justifiez d’abord le choix au brouillon. Pour la convexité, le signe de la dérivée seconde indique le sens de variation de la dérivée première.

### Q1

> [!INDICATION]
> Simplifier la fraction en divisant ses deux termes par $e^x$. Étudier ensuite la limite du terme en $e^{-x}$.

#### Solution

En divisant le numérateur et le dénominateur par $e^x$, on obtient

$$g(x)=\frac{2}{1+e^{-x}}.$$

Comme $e^{-x}$ tend vers $0$ en $+\infty$, $g(x)$ tend vers $2$. **Réponse b.** L’asymptote est la droite $y=2$.

> [!METHODE]
> Si $g(x)$ tend vers un réel $L$ en $+\infty$, alors l’écart vertical $g(x)-L$ tend vers zéro. L’asymptote correspondante a pour équation $y=L$.

### Q2

> [!INDICATION]
> Lire les intervalles où la courbe de $f''$ est au-dessus de l’axe horizontal. Relier ce signe à la convexité de $f$.

#### Solution

La courbe de $f''$, à la page 2 du sujet, coupe l’axe des abscisses en $-1$ et en $2$. Elle est au-dessus de cet axe sur $]-\infty\,;-1[$ et sur $]2\,;+\infty[$. Elle est en dessous sur $]-1\,;2[$.

**Réponse c.** La fonction $f$ est convexe sur $]-\infty\,;-1]$ et sur $[2\,;+\infty[$.

Les deux changements de signe de $f''$ donnent deux points d’inflexion de la courbe de $f$.

### Q3

> [!INDICATION]
> Chercher une relation entre $v_{n+1}$ et $v_n$ en utilisant la formule de récurrence de $(u_n)$.

> [!INDICATION]
> Exprimer $u_{n+1}-2$ en fonction de $u_n$. Mettre le coefficient de $u_n$ en facteur pour retrouver l’expression de $v_n$.

#### Solution

Pour tout entier naturel $n$,

$$\begin{aligned}
v_{n+1}&=\frac12u_n+1-2\\
&=\frac12(u_n-2)\\
&=\frac12v_n.
\end{aligned}$$

**Réponse d.** La suite $(v_n)$ est géométrique de raison $\frac12$ et de premier terme $v_0=-2$.

> [!METHODE]
> Pour une récurrence de la forme $u_{n+1}=q\,u_n+b$ avec $q\ne 1$, on peut chercher le point fixe $a$. Il vérifie $a=qa+b$. Soustraire cette égalité à la récurrence donne une relation géométrique sur $u_n-a$.

### Q4

> [!INDICATION]
> Calculer la limite de chacune des deux expressions qui encadrent $u_n$.

> [!INDICATION]
> Réécrire le numérateur $n$ sous la forme $(n+1)-1$ afin de simplifier le quotient de la borne supérieure.

#### Solution

La suite $(1/4)^n$ tend vers $0$. Pour la borne supérieure, on écrit

$$2-\frac{n}{n+1}=1+\frac{1}{n+1}.$$

Les deux bornes de l’encadrement tendent vers $1$. Le théorème des gendarmes donne **la réponse b**.

$$\boxed{\lim_{n\to+\infty}u_n=1}$$

> [!METHODE]
> Pour appliquer le théorème des gendarmes, on vérifie l’encadrement à partir d’un certain rang et on établit que les deux suites qui encadrent ont la même limite.

### Q5

> [!INDICATION]
> Pour vérifier une primitive proposée, dériver son expression. Appliquer la règle du produit aux propositions qui contiennent un logarithme.

#### Solution

Soit $F(x)=\frac{x^3}{3}\left(\ln x-\frac13\right)$ pour $x>0$. La dérivée du produit donne

$$\begin{aligned}
F'(x)&=x^2\left(\ln x-\frac13\right)+\frac{x^3}{3}\cdot\frac1x\\
&=x^2\ln x.
\end{aligned}$$

**Réponse a.** Cette fonction $F$ est une primitive de $f$ sur $]0\,;+\infty[$.

Les deux contributions en $x^2/3$ et $-x^2/3$ se compensent.

### Q6

> [!INDICATION]
> Commencer par mettre les deux termes au même dénominateur. Utiliser ensuite $e^{-x}=1/e^x$ pour retrouver la forme des réponses proposées.

#### Solution

Pour tout réel $x$, on met au même dénominateur, puis on multiplie le numérateur et le dénominateur par $e^x$.

$$\begin{aligned}
2+\frac{3e^{-x}-5}{e^{-x}+1}&=\frac{5e^{-x}-3}{e^{-x}+1}\\
&=\frac{5-3e^x}{1+e^x}.
\end{aligned}$$

**Réponse a.**

## Exercice 2 — Probabilités

**Rappel de cours.** Si $p(A)>0$, la probabilité de $B$ sachant $A$ est $p_A(B)=p(A\cap B)/p(A)$. Sur un arbre, les branches issues d’un même nœud totalisent 1. Le produit des poids d’un chemin donne la probabilité de l’intersection correspondante.

### Q1.a

> [!INDICATION]
> Dans « sachant qu’il ne visite pas le musée », identifier l’événement sur lequel on conditionne. Retrouver sa probabilité avec l’événement contraire.

#### Solution

Comme $p(M)=0{,}70$, son complément vaut $p(\overline M)=0{,}30$. Par définition de la probabilité conditionnelle,

$$\begin{aligned}
p_{\overline M}(\overline G)&=\frac{p(\overline M\cap\overline G)}{p(\overline M)}\\
&=\frac{0{,}06}{0{,}30}\\
&=\boxed{0{,}20}.
\end{aligned}$$

Sur une base de 100 clients, le quotient compare les 6 clients sans visite aux 30 qui ne visitent pas le musée.

### Q1.b

> [!INDICATION]
> Placer les probabilités connues au bon niveau de l’arbre. À chaque nœud, trouver le poids manquant en utilisant le total des poids des branches qui en partent.

#### Solution

La phrase « parmi les clients visitant le musée » donne $p_M(G)=0{,}60$. La Q1.a donne $p_{\overline M}(\overline G)=0{,}20$. À chaque nœud, on complète le poids connu à $1$.

```text
Départ
├─ 0,70 → M
│  ├─ 0,60 → G
│  └─ 0,40 → non G
└─ 0,30 → non M
   ├─ 0,80 → G
   └─ 0,20 → non G
```

### Q1.c

> [!INDICATION]
> Repérer le chemin qui passe par l’absence de visite du musée et se termine par une visite de la grotte. Combiner les deux poids de ce chemin.

#### Solution

Le chemin passant par $\overline M$, puis par $G$, donne

$$\begin{aligned}
p(\overline M\cap G)&=p(\overline M)\,p_{\overline M}(G)\\
&=0{,}30\times0{,}80\\
&=\boxed{0{,}24}.
\end{aligned}$$

### Q1.d

> [!INDICATION]
> Recenser les chemins qui se terminent en $G$. Chaque client qui visite la grotte emprunte exactement l’un de ces chemins.

#### Solution

Les événements $M$ et $\overline M$ forment une partition. Par la formule des probabilités totales,

$$\begin{aligned}
p(G)&=p(M\cap G)+p(\overline M\cap G)\\
&=0{,}70\times0{,}60+0{,}24\\
&=\boxed{0{,}66}.
\end{aligned}$$

### Q2

> [!INDICATION]
> Identifier le groupe de référence dans la phrase du responsable. Écrire la probabilité conditionnelle correspondante avant de comparer à une moitié.

#### Solution

On conditionne par la visite de la grotte.

$$\begin{aligned}
p_G(M)&=\frac{p(M\cap G)}{p(G)}\\
&=\frac{0{,}42}{0{,}66}\\
&=\frac7{11}.
\end{aligned}$$

Cette proportion vaut environ $63{,}6\,\%$. Comme $\frac7{11}>\frac12$, **l’affirmation est exacte**.

### Q3.a

> [!INDICATION]
> Pour chaque chemin complet de l’arbre, calculer la somme payée par le client et associer à ce montant la probabilité du chemin.

#### Solution

Les montants possibles sont $0$, $5$, $12$ et $17$ euros. La probabilité de visiter uniquement le musée vaut $0{,}70\times0{,}40=0{,}28$. Celle de visiter les deux sites vaut $0{,}70\times0{,}60=0{,}42$.

$$\begin{array}{l|c|c}
\text{Visites} & \text{Montant }t\text{ en euros} & p(T=t) \\ \hline
\text{Aucune} & 0 & 0{,}06 \\
\text{Grotte seule} & 5 & 0{,}24 \\
\text{Musée seul} & 12 & 0{,}28 \\
\text{Les deux} & 17 & 0{,}42
\end{array}$$

La somme des quatre probabilités vaut $1$.

### Q3.b

> [!INDICATION]
> Appliquer la formule de l’espérance à la loi obtenue. Chaque montant contribue proportionnellement à la probabilité de l’obtenir.

#### Solution

On pondère chaque montant par sa probabilité.

$$\begin{aligned}
\mathbb{E}(T)&=0\times0{,}06+5\times0{,}24+12\times0{,}28+17\times0{,}42\\
&=\boxed{11{,}70\ \text{euros}}.
\end{aligned}$$

### Q3.c

> [!INDICATION]
> Exprimer la recette moyenne en fonction de l’effectif quotidien moyen. Utiliser le mot « supérieur » pour choisir le sens et la nature de l’inégalité.

#### Solution

Pour une moyenne de $N$ clients par jour, le modèle donne une recette moyenne quotidienne de $11{,}70N$ euros. L’objectif impose

$$11{,}70N>700.$$

Le seuil est donc $N>\frac{700}{11{,}70}$, avec $\frac{700}{11{,}70}\approx59{,}829$. **Le plus petit effectif quotidien entier qui atteint l’objectif est de 60 clients.**

La recette moyenne passe de 690,30 euros à 702 euros entre 59 et 60 clients par jour.

### Q4

> [!INDICATION]
> Introduire une inconnue pour le tarif de la grotte. Exprimer les recettes moyennes du musée et de la grotte par client, puis utiliser la cible de 15 euros.

#### Solution

Soit $x$ le prix, en euros, de la visite de la grotte et $T_x$ la dépense correspondante. Les probabilités de visite restent celles de l’énoncé.

$$\begin{aligned}
\mathbb{E}(T_x)&=12\,p(M)+x\,p(G)\\
&=8{,}40+0{,}66x.
\end{aligned}$$

Pour obtenir une espérance de 15 euros, il faut $0{,}66x=15-8{,}40$.

$$\boxed{x=\frac{15-8{,}40}{0{,}66}}$$

**Le prix de la visite de la grotte doit être de 10 euros.**

La linéarité de l’espérance permet d’additionner les recettes moyennes des deux sites. Les clients qui visitent les deux paient chacun des deux tarifs.

### Q5

> [!INDICATION]
> Choisir un événement qui jouera le rôle de succès à chaque tirage. Vérifier les conditions d’un schéma de Bernoulli.

> [!INDICATION]
> Traduire « au moins les trois quarts » en un seuil entier, puis trouver le cumul binomial dont il faut prendre le complément.

#### Solution

Soit $X$ le nombre de clients qui ont visité la grotte parmi les 100 clients tirés. Le tirage avec remise modélise 100 épreuves de Bernoulli indépendantes de probabilité de succès $0{,}66$. Donc $X$ suit la loi binomiale $\mathcal{B}(100;0{,}66)$.

Le seuil « au moins les trois quarts » correspond à $X\geq 75$. La probabilité cherchée, notée $q$, est la somme $\sum_{k=75}^{100}\binom{100}{k}(0{,}66)^k(0{,}34)^{100-k}$. On peut aussi calculer $q=1-p(X\leq74)$ à l’aide de la fonction de probabilités cumulées de la loi binomiale. À $10^{-3}$ près, la calculatrice donne

$$\boxed{q\approx0{,}034}.$$

> [!PIEGE]
> « Au moins » inclut le seuil. Le cumul à soustraire s’arrête au dernier entier strictement inférieur à ce seuil.

## Exercice 3 — Partie A

**Rappel de cours.** Sur un intervalle, le signe de la dérivée donne le sens de variation de la fonction. Sur un segment, la continuité assure que les valeurs intermédiaires sont atteintes. La stricte monotonie permet ensuite de compter les solutions.

### Q1

> [!INDICATION]
> Reconnaître la forme d’une limite du cours sur la croissance comparée de $\ln x$ et de $x$ en $+\infty$.

#### Solution

Par croissance comparée du logarithme et de la fonction identité,

$$\boxed{\lim_{x\to+\infty}f(x)=0}.$$

### Q2.a

> [!INDICATION]
> Appliquer la règle de dérivation d’un quotient, avec $\ln x$ au numérateur et $x$ au dénominateur. Simplifier le produit de la dérivée de $\ln x$ par $x$.

#### Solution

Pour $x\geq1$, la dérivation du quotient donne

$$\begin{aligned}
f'(x)&=\frac{(1/x)\cdot x-\ln x}{x^2}\\
&=\boxed{\frac{1-\ln x}{x^2}}.
\end{aligned}$$

### Q2.b

> [!INDICATION]
> Commencer par le signe du dénominateur. Pour le numérateur, comparer $\ln x$ à $\ln e$ en utilisant la croissance de la fonction logarithme.

#### Solution

Le dénominateur $x^2$ est strictement positif. Comme le logarithme est strictement croissant et que $\ln e=1$, le numérateur est positif pour $1\leq x<e$, nul en $e$ et négatif pour $x>e$. **Le tableau de signes de l’énoncé est donc vérifié.**

### Q2.c

> [!INDICATION]
> Reporter le signe de la dérivée dans le tableau. Calculer les images des deux abscisses finies et utiliser la limite déjà obtenue pour la dernière colonne.

#### Solution

On a $f(1)=0$ et $f(e)=1/e$. Le signe de la dérivée et la limite de la Q1 donnent le tableau complet.

$$\begin{array}{c|ccccc}
x & 1 & & e & & +\infty \\ \hline
f'(x) & & + & 0 & - & \\ \hline
f(x) & 0 & \nearrow & \frac1e & \searrow & 0
\end{array}$$

La dernière colonne donne la limite en $+\infty$. Le maximum est atteint en $e$.

### Q3.a

> [!INDICATION]
> Se placer sur le segment demandé. Repérer les images de ses extrémités, puis utiliser la continuité pour l’existence et la stricte monotonie pour l’unicité.

#### Solution

La fonction $f$ est continue sur $[1\,;e]$. Ses valeurs aux bornes sont $f(1)=0$ et $f(e)=1/e$.

Pour tout $k\in[0\,;1/e]$, le théorème des valeurs intermédiaires assure l’existence d’une solution de $f(x)=k$ sur $[1\,;e]$. La stricte croissance de $f$ sur ce segment assure **l’unicité de cette solution**.

Pour $k=0$, la solution est $x=1$. Pour $k=1/e$, elle est $x=e$.

### Q3.b

> [!INDICATION]
> Repérer la plus grande valeur prise par $f$ sur l’ensemble du domaine, à partir des deux flèches du tableau.

#### Solution

D’après le tableau de variations, le maximum de $f$ sur $[1\,;+\infty[$ vaut $1/e$. Pour $k>1/e$, l’équation $f(x)=k$ admet donc **zéro solution** sur cet intervalle.

## Exercice 3 — Partie B

Pour une suite définie par $u_{n+1}=g(u_n)$, la croissance de $g$ permet de transmettre une inégalité entre deux termes au rang suivant. Pour transmettre une borne supérieure $b$, on compare aussi $g(b)$ à $b$.

### Q1

> [!INDICATION]
> Dériver l’exponentielle composée et utiliser sa stricte positivité.

#### Solution

Sur $\mathbb{R}$,

$$g'(x)=\frac14 e^{x/4}.$$

Cette dérivée est strictement positive. **La fonction $g$ est strictement croissante sur $\mathbb{R}$.**

On peut aussi lire la monotonie directement. La fonction $x\mapsto x/4$ et la fonction exponentielle sont strictement croissantes, donc leur composée l’est aussi.

### Q2

> [!INDICATION]
> Réunir, dans la même propriété de récurrence, la comparaison de deux termes successifs et la majoration. Vérifier la propriété en calculant le terme de rang 1.

> [!INDICATION]
> Appliquer $g$ aux trois membres de l’hypothèse de récurrence. Il reste à comparer $g(e)$ à $e$.

#### Solution

Au rang $0$, $u_0=1$ et $u_1=e^{1/4}$. Comme $0\leq1/4\leq1$, la croissance de l’exponentielle donne $u_0\leq u_1\leq e$.

Supposons $u_n\leq u_{n+1}\leq e$ pour un entier $n$. Par croissance de $g$, on a $g(u_n)\leq g(u_{n+1})\leq g(e)$.

Puisque $e<4$, on a $g(e)=e^{e/4}<e$. Par la définition de la suite, on obtient $u_{n+1}\leq u_{n+2}\leq e$.

Par récurrence, **$u_n\leq u_{n+1}\leq e$ pour tout entier naturel $n$**.

### Q3

> [!INDICATION]
> Reconnaître les deux hypothèses du théorème de convergence des suites monotones dans le résultat précédent.

#### Solution

La suite $(u_n)$ est croissante et majorée par $e$. **Elle est donc convergente.** Par croissance et parce que $u_0=1$, tous ses termes restent dans $[1\,;e]$. En passant à la limite dans l’encadrement, on obtient $\ell\in[1\,;e]$.

### Q4

> [!INDICATION]
> Prendre le logarithme des deux membres de l’équation admise, puis faire apparaître le quotient étudié en partie A.

#### Solution

Par l’équation admise dans l’énoncé, $e^{\ell/4}=\ell$. Comme $\ell\geq1$, on peut prendre le logarithme et obtenir $\ln \ell=\ell/4$. En divisant par $\ell$,

$$\boxed{f(\ell)=\frac14}.$$

### Q5

> [!INDICATION]
> Restreindre la résolution de l’équation à l’intervalle connu pour $\ell$. Se servir de la stricte croissance de $f$ pour encadrer la solution par des essais de calculatrice.

> [!INDICATION]
> Choisir un encadrement assez resserré pour que tous les nombres qu’il contient aient le même arrondi au centième.

#### Solution

La limite $\ell$ est l’unique solution de $f(x)=1/4$ sur $[1\,;e]$, d’après la partie A et l’inégalité $1/4<1/e$.

À la calculatrice, $f(1{,}425)\approx0{,}24854$ et $f(1{,}43)\approx0{,}25012$. La croissance de $f$ donne $1{,}425<\ell<1{,}43$. Au centième,

$$\boxed{\ell\approx 1{,}43}.$$

L’encadrement est inclus dans $[1{,}425\,;1{,}435[$, l’intervalle des nombres qui s’arrondissent à $1{,}43$.

## Exercice 4 — Géométrie dans l’espace

**Rappels de cours.** Une droite est déterminée par un point et un vecteur directeur. Un vecteur non nul orthogonal à deux directions non colinéaires d’un plan est normal à ce plan. Dans le repère orthonormé du sujet, le produit scalaire se calcule en additionnant les produits des coordonnées correspondantes.

### Q1.a

> [!INDICATION]
> Calculer le vecteur $\overrightarrow{DE}$. Le comparer au vecteur formé par les trois coefficients du paramètre dans la représentation proposée.

#### Solution

On a $\overrightarrow{DE}=(12\,;-15\,;-6)$. Ce vecteur est le triple de $\vec d=(4\,;-5\,;-2)$, qui dirige donc $\Delta$. En prenant $D$ comme point de passage, on obtient la représentation attendue, avec $t\in\mathbb{R}$.

$$\boxed{\begin{cases}
x=-1+4t\\
y=6-5t\\
z=8-2t
\end{cases}}$$

On retrouve $D$ avec $t=0$ et $E$ avec $t=3$.

### Q1.b

> [!INDICATION]
> Garder la direction de $\Delta$. Utiliser les coordonnées du nouveau point de passage pour fixer les trois termes constants.

#### Solution

La droite $\Delta'$ a le même vecteur directeur $\vec d$ et passe par $O$. Une représentation paramétrique, avec $t\in\mathbb{R}$, est

$$\boxed{\begin{cases}
x=4t\\
y=-5t\\
z=-2t
\end{cases}}$$

### Q1.c

> [!INDICATION]
> Déduire la valeur du paramètre de la première coordonnée de $F$. Avec cette valeur, contrôler les deux autres coordonnées.

#### Solution

La première coordonnée de $F$ impose $t=1{,}36/4=0{,}34$. L’ordonnée obtenue est $-5t=-1{,}70$. La cote correspondante vaut $-2t=-0{,}68$ et diffère de la cote de $F$, qui vaut $-0{,}70$.

$$\boxed{F\notin\Delta'}$$

> [!PIEGE]
> Un point appartient à une droite paramétrée si une même valeur du paramètre donne ses trois coordonnées exactement.

### Q2.a

> [!INDICATION]
> Former deux vecteurs issus de $A$. Tester leur proportionnalité en commençant par leurs premières coordonnées.

#### Solution

On calcule $\overrightarrow{AB}=(2\,;2\,;-1)$ et $\overrightarrow{AC}=(2\,;0\,;4)$. La première coordonnée, égale à $2$ dans les deux cas, impose $1$ comme coefficient de proportionnalité éventuel. Les deuxièmes coordonnées excluent ce coefficient. Les vecteurs sont donc non colinéaires. **Les trois points définissent un plan.**

### Q2.b

> [!INDICATION]
> Tester l’orthogonalité du vecteur directeur de $\Delta$ aux deux vecteurs calculés à la question précédente.

#### Solution

Dans le repère orthonormé, les produits scalaires avec le vecteur directeur de $\Delta$ s’écrivent

$$\begin{aligned}
\vec d\cdot\overrightarrow{AB}&=8-10+2\\
&=0\\
\vec d\cdot\overrightarrow{AC}&=8-8\\
&=0.
\end{aligned}$$

Comme $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires, $\vec d$ est normal au plan $(ABC)$. **La droite $\Delta$ est perpendiculaire au plan $(ABC)$.**

Par distributivité du produit scalaire, $\vec d$ est aussi orthogonal à toute combinaison de $\overrightarrow{AB}$ et $\overrightarrow{AC}$, donc à toute direction du plan.

### Q2.c

> [!INDICATION]
> Utiliser les coordonnées du vecteur normal comme coefficients de $x$, $y$ et $z$. Déterminer ensuite le terme constant en imposant le passage du plan par $A$.

#### Solution

Le vecteur normal $\vec d$ donne une équation de la forme $4x-5y-2z+c=0$. Comme $A$ appartient au plan, $-4+5-6+c=0$, d’où $c=5$.

$$\boxed{4x-5y-2z+5=0}$$

> [!METHODE]
> Pour un plan de vecteur normal $\vec n=(a\,;b\,;c)$ passant par $P(x_P\,;y_P\,;z_P)$, on peut aussi écrire directement $\overrightarrow{PX}\cdot\vec n=0$ pour le point courant $X(x\,;y\,;z)$.

### Q3.a

> [!INDICATION]
> La première coordonnée de $G$ peut servir à déterminer $t$. Tester ensuite ce même paramètre sur les deux coordonnées restantes.

#### Solution

L’abscisse de $G$ impose $-1+4t=7$, donc $t=2$.

À ce paramètre, on obtient $6-5\times2=-4$ pour l’ordonnée et $8-2\times2=4$ pour la cote. Les trois coordonnées coïncident. **Le point $G$ appartient à $\Delta$.**

### Q3.b

> [!INDICATION]
> Chercher la droite qui passe par $G$ et qui est perpendiculaire au plan $(ABC)$. Quels résultats précédents permettent de l’identifier ?

> [!INDICATION]
> Insérer ses coordonnées paramétriques dans l’équation cartésienne du plan. Résoudre l’équation en $t$, puis revenir aux coordonnées du point.

#### Solution

La droite $\Delta$ passe par $G$ et est perpendiculaire au plan $(ABC)$. Le projeté $H$ est donc leur point d’intersection. On remplace les coordonnées du point de paramètre $t$ dans l’équation du plan.

$$4(-1+4t)-5(6-5t)-2(8-2t)+5=0$$

On obtient $45t-45=0$, donc $t=1$. **Le projeté orthogonal est $H(3\,;1\,;6)$.**

On vérifie l’appartenance au plan avec $4\times3-5\times1-2\times6+5=0$. Le point $H$ remplit donc les deux conditions du projeté orthogonal.

### Q3.c

> [!INDICATION]
> La distance cherchée est la longueur du segment perpendiculaire qui joint $G$ au plan. Calculer sa longueur dans le repère orthonormé.

#### Solution

La distance de $G$ au plan est $GH$. Comme $\overrightarrow{GH}=(-4\,;5\,;2)$,

$$\begin{aligned}
GH&=\sqrt{(-4)^2+5^2+2^2}\\
&=\boxed{3\sqrt5}.
\end{aligned}$$

### Q4.a

> [!INDICATION]
> Pour tester si l’angle en $A$ est droit, choisir les deux vecteurs qui partent de $A$ le long des côtés du triangle.

#### Solution

Les vecteurs issus de $A$ vérifient

$$\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC}&=2\times2+2\times0+(-1)\times4\\
&=0.
\end{aligned}$$

**Le triangle $ABC$ est rectangle en $A$.**

### Q4.b

> [!INDICATION]
> Choisir comme base la face dont on connaît déjà la hauteur issue de $G$.

> [!INDICATION]
> Exploiter l’angle droit pour écrire l’aire de la base à partir des deux longueurs adjacentes à cet angle.

#### Solution

On a $AB=\sqrt{2^2+2^2+(-1)^2}=3$ et $AC=\sqrt{2^2+0^2+4^2}=2\sqrt5$. L’aire $\mathcal{B}$ de la base $ABC$ vaut donc

$$\begin{aligned}
\mathcal{B}&=\frac{AB\times AC}{2}\\
&=3\sqrt5.
\end{aligned}$$

La hauteur issue de $G$ vaut $GH=3\sqrt5$.

$$\begin{aligned}
V&=\frac13\mathcal{B}\,GH\\
&=\frac13(3\sqrt5)^2\\
&=\boxed{15\ \text{unités de volume}}.
\end{aligned}$$

## Bilan

- **Fonctions et suites.** Pour une asymptote horizontale, ramener le quotient à des termes dont on connaît la limite. Pour la convexité, lire le signe de $f''$. Pour une primitive proposée, la dériver et vérifier le résultat sur l’intervalle demandé.
- **Probabilités.** Identifier d’abord l’événement de référence dans une question conditionnelle. Sur l’arbre, calculer chaque chemin, puis regrouper les chemins suivant l’événement ou le montant étudié. Pour une loi binomiale, traduire le seuil en nombres entiers avant de choisir le cumul.
- **Analyse.** Pour résoudre $f(x)=k$ sur un segment, vérifier que $k$ est compris entre les images des bornes. La continuité de $f$ assure alors l’existence d’une solution et sa stricte monotonie en garantit l’unicité. Pour la suite de la partie B, démontrer qu’elle est croissante et majorée avant de chercher une approximation de sa limite.
- **Géométrie.** Vérifier une appartenance à une droite avec un paramètre commun. Pour un projeté sur un plan, écrire l’intersection avec la perpendiculaire issue du point. La distance ainsi obtenue sert de hauteur dans un calcul de volume.
