# Bac général Terminale — Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 2, jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/06644a341990617f8fc95b90b87c25904e136380#diff-49ac0a3b353266db3543ce655ba4b5d430f52d7dc52c860a76e4bee135218106) |

## Présentation du sujet

L’épreuve dure quatre heures. Le candidat choisit trois exercices sur quatre. Chacun vaut sept points et le total est ramené sur vingt. L’énoncé autorise la calculatrice en mode examen actif ainsi que les modèles sans mémoire de type collège. Les quatre exercices sont corrigés ici.

- L’exercice 1 passe d’un arbre pondéré à la loi binomiale, puis à un seuil de probabilité.
- L’exercice 2 relie la dérivée et les variations à la recherche d’un zéro. Une boucle affine son encadrement.
- L’exercice 3 combine les coordonnées dans un pavé, le volume d’une pyramide et l’intersection de droites.
- Le QCM aborde la convergence et la monotonie des suites, les asymptotes et les primitives.

L’arbre pondéré et les coordonnées du pavé sont des questions directes. Dans l’étude de fonction, bien établir les variations aide à répondre aux dernières questions. Après avoir choisi les trois exercices, garder quelques minutes pour vérifier bornes et arrondis. L’énoncé prend en compte les traces de recherche.

## Exercice 1 — Probabilités

L’exercice passe d’un tir de type quelconque à des séries de tirs à trois points. Dans chaque série, les tirs sont indépendants.

**Rappel de cours.** Dans un arbre pondéré, les branches issues d’un même nœud ont des probabilités dont la somme vaut $1$. La probabilité d’un chemin est le produit de ses poids. Pour obtenir la probabilité d’un événement, on additionne les probabilités des chemins qui y mènent.

### Q1

> [!INDICATION]
> Pour a) et b), séparer d’abord les deux types de tir. À partir de chacun, distinguer réussite et échec. Calculer ensuite le poids du chemin correspondant à l’intersection demandée.

> [!INDICATION]
> Pour c), relever tous les chemins qui se terminent par une réussite et utiliser la formule des probabilités totales.

> [!INDICATION]
> Pour d), identifier l’information déjà acquise. Dans la formule d’une probabilité conditionnelle, c’est la probabilité de cette information qui figure au dénominateur.

#### Solution

**a)** On sépare d’abord les types de tir, $D$ et $\overline D$. Les branches suivantes portent les issues $R$ et $\overline R$. Les taux d’échec sont les compléments à $1$ des taux de réussite.

```text
Départ
├── 0,25 → D
│   ├── 0,60 → R
│   └── 0,40 → non R
└── 0,75 → non D
    ├── 0,35 → R
    └── 0,65 → non R
```

**b)** Le chemin qui passe par $\overline D$ puis par $R$ correspond à un tir à trois points réussi.

$$
\begin{aligned}
P(\overline D\cap R)&=P(\overline D)\,P_{\overline D}(R)\\
&=0{,}75\times0{,}35\\
&=\boxed{0{,}2625}
\end{aligned}
$$

**c)** Un tir réussi est soit à deux points, soit à trois points. Les deux cas sont disjoints, d’où

$$
\begin{aligned}
P(R)&=P(D)\,P_D(R)+P(\overline D)\,P_{\overline D}(R)\\
&=0{,}25\times0{,}60+0{,}75\times0{,}35\\
&=0{,}15+0{,}2625\\
&=\boxed{0{,}4125}
\end{aligned}
$$

**d)** Le tir étant réussi, on cherche la part des tirs à trois points parmi tous les tirs réussis.

$$
\begin{aligned}
P_R(\overline D)&=\frac{P(\overline D\cap R)}{P(R)}\\
&=\frac{0{,}2625}{0{,}4125}\\
&=\frac{7}{11}\\
&\approx\boxed{0{,}64}
\end{aligned}
$$

### Q2

> [!INDICATION]
> Pour a) et b), identifier l’épreuve répétée, son succès et le nombre de répétitions. Reprendre ensuite les paramètres obtenus pour calculer l’espérance.

> [!INDICATION]
> Pour c) et d), exprimer le nombre de ratés en fonction de $X$. Traduire les deux seuils par des inégalités en gardant le cas où exactement quatre tirs sont ratés.

#### Solution

**a)** Les dix tirs sont des épreuves de Bernoulli indépendantes, toutes de même probabilité de réussite $0{,}35$. La variable $X$ compte les tirs réussis, donc

$$\boxed{X\sim\mathcal B(10\,;\,0{,}35)}$$

Pour $k$ réussites, les $\binom{10}{k}$ façons de les placer dans la série ont chacune la même probabilité. Pour tout entier $k$ entre zéro et dix,

$$P(X=k)=\binom{10}{k}(0{,}35)^k(0{,}65)^{10-k}$$

**b)** L’espérance d’une loi binomiale de paramètres $n$ et $p$ vaut $np$. Ici,

$$
\begin{aligned}
\mathbb E(X)&=10\times0{,}35\\
&=\boxed{3{,}5}
\end{aligned}
$$

Sur de nombreuses séries, la moyenne des nombres de réussites par série se rapproche de $3{,}5$.

**c)** Posons $Y=10-X$, le nombre de tirs ratés. La condition $Y\ge 4$ donne $X\le 6$. On additionne les probabilités de zéro à six réussites.

$$
\begin{aligned}
P(Y\ge 4)&=P(X\le 6)\\
&=\sum_{k=0}^6\binom{10}{k}(0{,}35)^k(0{,}65)^{10-k}\\
&\approx 0{,}973976\\
&\approx \boxed{0{,}97}
\end{aligned}
$$

**d)** La condition $Y\le 4$ donne $X\ge 6$. À la calculatrice, on peut passer par le complément de la probabilité cumulée jusqu’à cinq réussites.

$$
\begin{aligned}
P(Y\le 4)&=P(X\ge 6)\\
&=1-P(X\le 5)\\
&\approx 0{,}094934\\
&\approx\boxed{0{,}09}
\end{aligned}
$$

> [!PIEGE]
> Les deux événements contiennent le cas de quatre ratés. Garder la précision jusqu’au dernier arrondi. Arrondir d’abord $0{,}094934\ldots$ à $0{,}095$ conduirait ensuite à $0{,}10$.

### Q3

> [!INDICATION]
> Décrire l’événement contraire d’« au moins un tir réussi ». L’indépendance des tirs donne directement sa probabilité.

> [!INDICATION]
> Après avoir isolé la puissance, prendre le logarithme des deux membres. Examiner le signe du coefficient de $n$ avant de diviser.

#### Solution

Soit $A_n$ l’événement « au moins un tir réussi ». Son contraire se produit si tous les tirs sont ratés. Chaque échec a une probabilité de $0{,}65$. Par indépendance,

$$P(\overline{A_n})=(0{,}65)^n$$

On en déduit

$$P(A_n)=1-(0{,}65)^n$$

La condition $P(A_n)\ge 0{,}99$ équivaut à

$$(0{,}65)^n\le 0{,}01$$

Le logarithme préserve l’ordre, donc

$$n\ln(0{,}65)\le \ln(0{,}01)$$

La division par $\ln(0{,}65)$, qui est strictement négatif, inverse le sens de l’inégalité.

$$n\ge \frac{\ln(0{,}01)}{\ln(0{,}65)}$$

Le membre de droite vaut environ $10{,}69$. Le plus petit entier qui vérifie la condition est donc **$11$ tirs**. Pour contrôler le seuil, on peut comparer les deux entiers qui encadrent le quotient.

$$P(A_{10})\approx 0{,}98654$$

$$P(A_{11})\approx 0{,}99125$$

## Exercice 2 — Fonctions et logarithme

**Rappel de cours.** Sur $]0\,;\,+\infty[$, la dérivée de $\ln x$ est $1/x$. Une dérivée de signe strict sur un intervalle donne le sens de variation sur cet intervalle. Une dérivée seconde positive sur un intervalle assure la convexité sur cet intervalle.

### Q1

> [!INDICATION]
> Pour a), appliquer la règle de dérivation d’un produit au terme $x\ln x$ et dériver séparément le terme affine.

> [!INDICATION]
> Pour b), calculer l’ordonnée du point de tangence et la pente de la tangente.

> [!INDICATION]
> Pour c) et d), étudier le signe de la dérivée seconde, puis utiliser la propriété qui relie convexité et tangentes.

#### Solution

**a)** La règle du produit s’applique aux deux fonctions $x\mapsto x$ et $x\mapsto \ln x$. Pour tout $x>0$,

$$
\begin{aligned}
f'(x)&=1\cdot\ln x+x\cdot\frac1x-1\\
&=\boxed{\ln x}
\end{aligned}
$$

**b)** Au point d’abscisse $a$, la tangente a pour équation $y=f'(a)(x-a)+f(a)$. Comme $\ln(\mathrm e)=1$, on trouve

$$f'(\mathrm e)=1$$

$$
\begin{aligned}
f(\mathrm e)&=\mathrm e\ln(\mathrm e)-\mathrm e-2\\
&=-2
\end{aligned}
$$

On obtient donc pour $T$ l’équation

$$\boxed{y=x-\mathrm e-2}$$

**c)** Pour tout $x>0$,

$$f''(x)=\frac{1}{x}$$

La dérivée seconde est strictement positive sur tout le domaine. **La fonction est convexe sur $]0\,;\,+\infty[$.**

**d)** La courbe d’une fonction convexe est au-dessus de chacune de ses tangentes. Ainsi, **$\mathcal C_f$ est au-dessus de $T$**.

Pour vérifier que l’égalité n’a lieu qu’au point de tangence $(\mathrm e\,;\,-2)$, étudions l’écart vertical $h$.

$$h(x)=f(x)-(x-\mathrm e-2)$$

$$h'(x)=\ln x-1$$

La dérivée est strictement négative avant $\mathrm e$ et strictement positive après. L’écart atteint donc son minimum $h(\mathrm e)=0$ uniquement en $\mathrm e$.

### Q2

> [!INDICATION]
> Pour a), isoler le produit qui contient $\ln x$ et utiliser une limite de croissance comparée au voisinage de zéro.

> [!INDICATION]
> Pour b), factoriser la partie variable par $x$ et examiner la limite des facteurs.

#### Solution

**a)** La croissance comparée donne

$$\lim_{x\to0^+}x\ln x=0$$

Pour la retrouver, on peut poser $t=-\ln x$, qui tend vers $+\infty$. Alors

$$x\ln x=-\frac{t}{\mathrm e^t}$$

Ce quotient tend vers zéro par croissance comparée de l’exponentielle et de la fonction linéaire. Le terme $-x$ tend également vers zéro, d’où

$$\boxed{\lim_{x\to0^+}f(x)=-2}$$

**b)** La factorisation donne

$$f(x)=x(\ln x-1)-2$$

Les deux facteurs tendent vers $+\infty$. Retrancher la constante $2$ conserve la limite de leur produit.

$$\boxed{\lim_{x\to+\infty}f(x)=+\infty}$$

### Q3

> [!INDICATION]
> Rechercher l’abscisse où la dérivée s’annule, puis utiliser la croissance de $\ln$ pour obtenir son signe de part et d’autre. Ajouter les limites et la valeur de $f$ à cette abscisse.

#### Solution

Puisque $\ln$ est strictement croissante et s’annule en $1$, la dérivée passe du signe négatif au signe positif en cette abscisse. La fonction est strictement décroissante sur $]0\,;\,1]$ puis strictement croissante sur $[1\,;\,+\infty[$. Sa valeur minimale est

$$
\begin{aligned}
f(1)&=1\cdot\ln 1-1-2\\
&=-3
\end{aligned}
$$

Avec les limites de la question 2, on obtient le tableau suivant.

| $x$ | $0$ à droite | $]0\,;\,1[$ | $1$ | $]1\,;\,+\infty[$ | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $f'(x)$ |  | $-$ | $0$ | $+$ |  |
| Variations de $f$ | $-2$ | $\searrow$ | $-3$ | $\nearrow$ | $+\infty$ |

La valeur $-2$ à gauche du tableau est une limite. L’intervalle de définition est ouvert en $0$.

### Q4

> [!INDICATION]
> Pour a), exploiter séparément les deux branches du tableau. Sur celle qui franchit le niveau zéro, justifier à la fois l’existence de la solution et son unicité.

> [!INDICATION]
> Pour b), comparer les signes des images des deux bornes proposées. Pour c), comparer les images des points à gauche et à droite de $\alpha$ avec $f(\alpha)$.

#### Solution

**a)** Sur $]0\,;\,1]$, $f$ décroît depuis la limite $-2$. Toutes ses valeurs y sont négatives.

Sur $[1\,;\,+\infty[$, $f$ est continue et strictement croissante. La limite $+\infty$ assure qu’elle prend une valeur positive en un certain $b>1$.

Comme $f(1)=-3$, le théorème des valeurs intermédiaires appliqué à $[1\,;\,b]$ donne une solution de $f(x)=0$. La stricte croissance sur la deuxième branche assure l’unicité. **L’équation admet une unique solution $\alpha$ sur $]0\,;\,+\infty[$.**

**b)** On évalue $f$ aux deux bornes.

$$f(4{,}3)\approx -0{,}02796$$

$$f(4{,}4)\approx 0{,}11906$$

Sur $[4{,}3\,;\,4{,}4]$, la fonction est continue. Les valeurs aux bornes sont de signes opposés, donc son unique zéro satisfait

$$\boxed{\alpha\in]4{,}3\,;\,4{,}4[}$$

**c)** Sur $]0\,;\,1]$, le signe négatif est déjà établi. Sur la branche croissante, les images passent de négatives à positives en franchissant le zéro d’abscisse $\alpha$.

| $x$ | $]0\,;\,\alpha[$ | $\alpha$ | $]\alpha\,;\,+\infty[$ |
| --- | --- | --- | --- |
| Signe de $f(x)$ | $-$ | $0$ | $+$ |

> [!METHODE]
> Pour résoudre $f(x)=c$, examiner chaque branche du tableau. L’existence repose sur la continuité et l’encadrement de $c$ par deux images. La stricte monotonie donne l’unicité sur la branche.

### Q5

> [!INDICATION]
> Suivre les valeurs de $x$ à partir de l’initialisation. À chaque passage, évaluer la condition du `while` et relever la première valeur qui la rend fausse.

> [!INDICATION]
> Interpréter le dernier incrément à l’aide du tableau de signes de $f$.

#### Solution

Le `while` ajoute un pas tant que $f(x)<0$. Voici les tests, avec $x$ exprimé au centième.

| $x$ | $f(x)$, valeur approchée | Action |
| --- | --- | --- |
| $4{,}30$ | $-0{,}02796$ | Ajouter un pas. |
| $4{,}31$ | $-0{,}01336$ | Ajouter un pas. |
| $4{,}32$ | $0{,}00126$ | Sortir de la boucle et renvoyer $x$. |

**L’appel `seuil(0.01)` renvoie $4{,}32$ au centième.** La représentation Python du flottant est `4.319999999999999`, à cause des arrondis binaires.

Le changement de signe se produit entre deux valeurs consécutives du parcours. Par continuité et unicité,

$$\boxed{\alpha\in]4{,}31\,;\,4{,}32[}$$

La valeur $4{,}32$ fournit une approximation par excès de $\alpha$, avec une erreur inférieure à $0{,}01$.

> [!PIEGE]
> Pour déduire l’arrondi de la racine au centième de cet encadrement, il faut encore situer la racine par rapport au milieu des deux valeurs testées.

## Exercice 3 — Géométrie dans l’espace

Les axes suivent les arêtes issues de $D$. On déduit les coordonnées des longueurs données et de la disposition des sommets.

**Rappel de cours.** Un vecteur non nul est normal à un plan s’il est orthogonal à deux vecteurs non colinéaires de ce plan. Pour intersecter une droite et un plan, on remplace les coordonnées du point courant de la droite dans l’équation du plan.

### Q1

> [!INDICATION]
> Partir de l’origine et décomposer chaque déplacement selon les directions $\overrightarrow{DC}$, $\overrightarrow{DA}$ et $\overrightarrow{DH}$. Pour passer d’un sommet du sol à son correspondant au-dessus, examiner la coordonnée qui change.

#### Solution

Le point $B$ s’obtient depuis $D$ par un déplacement de six unités selon le premier axe, puis de quatre selon le deuxième. Il est dans le plan de base, de cote nulle.

Les vecteurs $\overrightarrow{AE}$, $\overrightarrow{BF}$ et $\overrightarrow{CG}$ décrivent le même déplacement vertical. Chacun augmente la cote de $4$.

$$\boxed{B(6\,;\,4\,;\,0)}$$

$$\boxed{E(0\,;\,4\,;\,4)}$$

$$\boxed{F(6\,;\,4\,;\,4)}$$

$$\boxed{G(6\,;\,0\,;\,4)}$$

### Q2

> [!INDICATION]
> Identifier la face du pavé qui sert de base à la pyramide. Comparer la cote de cette face et celle du sommet $S$ pour obtenir la hauteur.

> [!INDICATION]
> Pour former la proportion demandée, préciser quels solides composent le volume total de la maison.

#### Solution

Le pavé a pour base $ABCD$, un rectangle de six unités sur quatre. Sa hauteur est de quatre unités. La pyramide a pour base $EFGH$, de même aire, située dans le plan $z=4$. Le sommet $S$ a pour cote $6$, d’où une hauteur de $2$ unités.

Le plan passant par $S$ et la diagonale $[EG]$ de $EFGH$ partage la pyramide en deux tétraèdres de même hauteur. En additionnant leurs volumes, on retrouve pour la pyramide le tiers du produit de l’aire de la base par la hauteur.

Les deux volumes, en unités de volume, valent

$$
\begin{aligned}
V_{\text{pavé}}&=(6\times4)\times4\\
&=96
\end{aligned}
$$

$$
\begin{aligned}
V_{\text{pyramide}}&=\frac13(6\times4)(6-4)\\
&=16
\end{aligned}
$$

Le volume total est la somme des deux volumes.

$$
\begin{aligned}
V_{\text{maison}}&=V_{\text{pavé}}+V_{\text{pyramide}}\\
&=112
\end{aligned}
$$

La part de la pyramide est donc

$$
\begin{aligned}
\frac{V_{\text{pyramide}}}{V_{\text{maison}}}&=\frac{16}{112}\\
&=\boxed{\frac{1}{7}}
\end{aligned}
$$

### Q3

> [!INDICATION]
> Pour a), construire deux vecteurs non colinéaires à partir des côtés du triangle $EFS$, puis calculer leurs produits scalaires avec $\vec n$.

> [!INDICATION]
> Pour b), utiliser les composantes de $\vec n$ comme coefficients des trois coordonnées. Substituer les coordonnées d’un point connu du plan pour trouver le terme constant.

#### Solution

**a)** En retranchant les coordonnées de $E$ à celles de $F$, puis à celles de $S$, on obtient

$$\overrightarrow{EF}=\begin{pmatrix}6\\0\\0\end{pmatrix}$$

$$\overrightarrow{ES}=\begin{pmatrix}3\\-2\\2\end{pmatrix}$$

Seul le second vecteur a une composante verticale non nulle. Les deux vecteurs sont donc non colinéaires et dirigent $(EFS)$. Dans le repère orthonormé, avec $\vec n$ de coordonnées $(0\,;\,1\,;\,1)$,

$$
\begin{aligned}
\vec n\cdot\overrightarrow{EF}&=0\times6+1\times0+1\times0\\
&=0
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{ES}&=0\times3+1\times(-2)+1\times2\\
&=0
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal aux deux directions indépendantes du plan, donc **il est normal à $(EFS)$**.

**b)** On utilise la forme $ax+by+cz+d=0$ d’un plan de vecteur normal de coordonnées $(a\,;\,b\,;\,c)$. Avec $\vec n$, cette forme devient $y+z+d=0$. Le point $E$ appartient au plan, donc ses coordonnées vérifient

$$4+4+d=0$$

Ainsi, $d=-8$ et le plan $(EFS)$ a pour équation cartésienne

$$\boxed{y+z-8=0}$$

### Q4

> [!INDICATION]
> Pour a), partir de $Q$ et ajouter un multiple du vecteur directeur. Traduire cette opération selon les trois coordonnées.

> [!INDICATION]
> Pour b), remplacer les coordonnées obtenues dans l’équation du plan. Pour c), repérer les coordonnées communes à $P$ et $Q$ et en déduire la distance.

#### Solution

**a)** On part de $Q(2\,;\,3\,;\,5{,}5)$ et on ajoute un multiple de $\vec k$. Pour un point courant $M$, cela s’écrit $\overrightarrow{QM}=t\vec k$.

Le vecteur $\vec k$ a pour coordonnées $(0\,;\,0\,;\,1)$. Le paramètre n’agit que sur la troisième coordonnée, d’où

$$
\begin{cases}
x=2\\
y=3\\
z=5{,}5+t
\end{cases}
$$

où $t\in\mathbb R$.

**b)** Le point $P$ vérifie à la fois cette représentation et l’équation du plan $(EFS)$. Après substitution, il reste une seule équation en $t$.

$$3+(5{,}5+t)-8=0$$

Elle admet pour unique solution $t=-0{,}5$. La cote de $P$ vaut donc $5{,}5-0{,}5$, soit $5$. Ainsi, **$P(2\,;\,3\,;\,5)$**.

**c)** Les deux premières coordonnées coïncident. La distance est donc la valeur absolue de la différence des cotes.

$$
\begin{aligned}
PQ&=\lvert z_Q-z_P\rvert\\
&=\lvert5{,}5-5\rvert\\
&=\boxed{0{,}5}
\end{aligned}
$$

La longueur de l’antenne est de $0{,}5$ unité de longueur.

### Q5

> [!INDICATION]
> Sur $(PQ)$, deux coordonnées sont fixées. Vérifier s’il existe une même valeur du paramètre de $\Delta$ qui donne ces deux coordonnées.

> [!INDICATION]
> Si les droites se rencontrent, comparer la cote du point commun à celles des extrémités de l’antenne.

#### Solution

Un point de $\Delta$ appartient à $(PQ)$ si son abscisse et son ordonnée valent respectivement deux et trois. La condition sur l’abscisse donne

$$-4+6s=2$$

Elle impose $s=1$. Pour cette valeur, l’ordonnée du point de $\Delta$ est

$$7-4s=3$$

Les deux conditions sont satisfaites. Avec le même paramètre, la cote est

$$2+4s=6$$

Comme $s=1$ était imposé, le point commun est unique. **Les droites $(PQ)$ et $\Delta$ sont sécantes en $M(2\,;\,3\,;\,6)$.**

Sur $[PQ]$, la cote appartient à $[5\,;\,5{,}5]$. Le point $M$ est donc au-dessus de l’extrémité haute. **L’oiseau passe au-dessus de l’antenne sans la percuter.**

> [!METHODE]
> Pour tester l’appartenance au segment, écrire $\overrightarrow{PM}=t\overrightarrow{PQ}$. Un point de la droite appartient au segment lorsque $t\in[0\,;\,1]$.

## Exercice 4 — QCM sur les suites, les limites et les primitives

Pour chaque question, indiquer sur la copie son numéro et la lettre choisie. Aucune justification n’est demandée.

**Rappel de cours.** Le terme de rang $n$ d’une suite géométrique de raison $q$ est son terme de rang zéro multiplié par $q^n$. Pour étudier la monotonie d’une suite, on peut chercher le signe de la différence de deux termes consécutifs ou utiliser la monotonie d’une fonction qui relie les termes.

### Q1

> [!INDICATION]
> Examiner la valeur absolue de $u_n$ et utiliser une limite de référence ou le théorème des gendarmes.

#### Solution

La valeur absolue du numérateur vaut $1$, donc

$$|u_n|=\frac{1}{n+1}$$

Cette valeur absolue tend vers $0$ lorsque $n$ tend vers $+\infty$. Le théorème des gendarmes appliqué à $-|u_n|$, $u_n$ et $|u_n|$ donne

$$\boxed{\lim_{n\to+\infty}u_n=0}$$

**Réponse d.**

### Q2

> [!INDICATION]
> Remplacer $v_0$ par $\ln a$ et faire apparaître $\mathrm e^{\ln a}$ à l’aide des règles de calcul sur les puissances.

#### Solution

On utilise la propriété $\mathrm e^{\ln a}=a$ et on transforme le coefficient $-2$ en puissance.

$$
\begin{aligned}
w_0&=\mathrm e^{-2\ln a}+2\\
&=(\mathrm e^{\ln a})^{-2}+2\\
&=a^{-2}+2\\
&=\boxed{\frac1{a^2}+2}
\end{aligned}
$$

**Réponse a.**

### Q3

> [!INDICATION]
> Suivre l’effet de la multiplication par un nombre négatif, puis celui de l’exponentielle sur l’ordre. Pour la borne, utiliser le signe de l’exponentielle.

#### Solution

Comme $(v_n)$ est croissante, pour tout $n$ on a

$$v_{n+1}\ge v_n$$

La multiplication par $-2$ inverse l’ordre.

$$-2v_{n+1}\le -2v_n$$

L’exponentielle préserve ensuite l’ordre, tout comme l’addition de la constante $2$. Cela donne

$$w_{n+1}\le w_n$$

De plus, pour tout réel argument, l’exponentielle est strictement positive. Ainsi, $w_n>2$ pour tout $n$. La suite est **décroissante et minorée par $2$**. **Réponse b.**

Une suite croissante peut commencer avec $v_0<0$, auquel cas $w_0>3$.

### Q4

> [!INDICATION]
> Chercher une valeur constante qui vérifie la récurrence. Étudier la suite des écarts à cette valeur et déterminer le premier écart.

#### Solution

Cherchons un réel $\ell$ tel que la récurrence envoie $\ell$ sur lui-même.

$$\ell=\frac13\ell+\frac83$$

On trouve $\ell=4$. En retranchant cette valeur au terme de rang suivant, on obtient

$$
\begin{aligned}
a_{n+1}-4&=\frac13a_n+\frac83-4\\
&=\frac13(a_n-4)
\end{aligned}
$$

La suite $(a_n-4)$ est donc géométrique de raison $1/3$ et son premier terme vaut $-2$.

$$a_n-4=-2\left(\frac13\right)^n$$

On retrouve

$$\boxed{a_n=4-\frac2{3^n}}$$

**Réponse b.**

> [!METHODE]
> Avec une récurrence de la forme $a_{n+1}=qa_n+r$, chercher un point fixe revient à résoudre $\ell=q\ell+r$. Quand il existe, la différence $a_n-\ell$ suit une récurrence géométrique.

### Q5

> [!INDICATION]
> Comparer à $1$ l’argument du logarithme à l’aide de la positivité du carré. En déduire le signe de la différence entre deux termes consécutifs.

#### Solution

On étudie

$$b_{n+1}-b_n=\ln\left(\frac{2}{b_n^2+3}\right)$$

Le dénominateur est au moins égal à $3$. Sa positivité assure que le logarithme est défini. Plus précisément,

$$\frac{2}{b_n^2+3}\in]0\,;\,1[$$

Comme $\ln$ est croissante et $\ln 1=0$, le logarithme de ce quotient est strictement négatif. Ainsi, pour tout entier naturel $n$,

$$b_{n+1}<b_n$$

**Réponse b.** La suite est strictement décroissante quelle que soit sa valeur initiale.

### Q6

> [!INDICATION]
> Étudier les limites aux deux extrémités du domaine. En $0$, examiner séparément le numérateur et le dénominateur. En $+\infty$, utiliser une croissance comparée.

#### Solution

Au voisinage de zéro par la droite, $\mathrm e^x$ tend vers $1$. Le facteur $1/x$ tend vers $+\infty$.

$$\lim_{x\to0^+}g(x)=+\infty$$

La droite $x=0$ est donc une asymptote verticale. La fonction est continue sur tout son domaine.

Une asymptote horizontale correspond à une limite finie à l’infini. À l’autre extrémité du domaine, la croissance comparée donne

$$\lim_{x\to+\infty}\frac{\mathrm e^x}{x}=+\infty$$

**Réponse b.** La courbe admet une asymptote verticale et aucune asymptote horizontale.

### Q7

> [!INDICATION]
> Dériver une exponentielle de la forme $\mathrm e^{x^2+1}$. Chercher le facteur multiplicatif qui donnera précisément la fonction $f$.

#### Solution

En dérivant $\mathrm e^{x^2+1}$, la règle de la composée fait apparaître le facteur $2x$. Pour retrouver le facteur $x$ de $f$, on choisit

$$\boxed{F_0(x)=\frac12\mathrm e^{x^2+1}}$$

Sa dérivée vaut

$$
\begin{aligned}
F_0'(x)&=\frac12\cdot2x\,\mathrm e^{x^2+1}\\
&=x\,\mathrm e^{x^2+1}\\
&=f(x)
\end{aligned}
$$

**Réponse d.** Sur $\mathbb R$, les primitives sont les fonctions $F_0+C$, où $C$ est une constante réelle. La proposition d correspond au choix $C=0$.

## Bilan

- En probabilités, nommer le succès compté et l’événement qui sert de condition. Pour un seuil du type « au moins un », passer par le complément.
- Dans une étude de fonction, s’appuyer sur les variations pour établir l’unicité. Deux images de signes opposés donnent un encadrement du zéro par continuité.
- Dans l’espace, contrôler toutes les coordonnées d’un point commun, puis son appartenance au segment.
- Pour les suites et les primitives, vérifier respectivement la récurrence et la dérivée.
