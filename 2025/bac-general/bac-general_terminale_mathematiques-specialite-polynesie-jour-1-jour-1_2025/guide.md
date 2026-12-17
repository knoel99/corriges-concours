# Bac général Terminale — Mathématiques (spécialité) — Polynésie 2025, jour 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9b8042f3d8b99edca4cc730bfdddb0a81f273bd6#diff-ce305a1afec4bc10f8ca7088f56de16896f9d588deb346a33086b3d699f7f0f6) |

## Présentation du sujet

L’épreuve dure 4 heures et compte quatre exercices de 5 points. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée. Chaque réponse doit être justifiée, sauf indication contraire.

- **Exercice 1.** Un arbre décrit les allergies alimentaires selon le lieu de résidence. Deux échantillons servent ensuite à étudier un effectif par la loi binomiale et un âge moyen par l’inégalité de concentration.
- **Exercice 2.** On modélise les trajectoires de deux avions par des droites dans l’espace. Les représentations paramétriques permettent de tester des intersections et le repère orthonormé sert à mesurer la séparation des avions.
- **Exercice 3.** La partie A étudie les variations d’une famille de fonctions. La partie B, indépendante, interprète leurs intégrales comme des aires et établit leur limite à l’aide d’une récurrence obtenue par intégration par parties.
- **Exercice 4.** Cinq affirmations indépendantes mobilisent les équations différentielles, le dénombrement, les limites, le produit scalaire et la convexité.

On peut prévoir environ 55 minutes par exercice et garder 20 minutes de relecture. L’arbre, la mise en équation des droites et la dérivée du produit offrent des débuts accessibles. Les preuves de concentration et de convergence demandent davantage de rédaction. Chercher d’abord seul, puis lire une indication et reprendre le calcul avant d’ouvrir la solution.

## Exercice 1 — Partie A

L’arbre organise les données en deux étapes, le lieu de résidence puis la présence d’une allergie. **Rappel de cours.** On multiplie les probabilités le long d’un chemin et on additionne les probabilités des chemins disjoints qui réalisent un même événement.

### Q1

> [!INDICATION]
> Faire d’abord un embranchement selon le lieu de résidence. À chaque nœud, les deux branches qui en sortent doivent totaliser une probabilité de 1.

#### Solution

On suppose, comme le suggère l’énoncé, que la répartition géographique des enfants est celle de la population totale. Les poids du premier niveau sont alors $0{,}17$ et $0{,}83$. La zone urbaine correspond à $\overline R$. En posant $p=P(A\mid\overline R)$, on obtient l’arbre suivant.

```text
Départ
├─ 0,17 → R
│  ├─ 0,062 → A
│  └─ 0,938 → non A
└─ 0,83 → non R
   ├─ p → A
   └─ 1 − p → non A
```

On connaît le taux d’allergie en zone rurale. Son complément donne le poids de la branche rurale qui mène à $\overline A$. Les deux poids du groupe urbain se déduiront de la fréquence globale.

### Q2.a

> [!INDICATION]
> Repérer l’unique chemin qui réalise à la fois l’événement lié au lieu de résidence et celui lié à l’allergie.

#### Solution

$$
P(R\cap A)=P(R)\,P(A\mid R)
$$

$$
P(R\cap A)=0{,}17\times 0{,}062
$$

$$
\boxed{P(R\cap A)=0{,}01054}
$$

### Q2.b

> [!INDICATION]
> Chercher dans la suite de l’énoncé la fréquence de l’allergie calculée sur l’ensemble des enfants.

> [!INDICATION]
> Repérer les chemins qui arrivent à l’événement $A$ et utiliser les probabilités totales.

#### Solution

D’après la partie B, $P(A)=0{,}09$. Comme $R$ et $\overline R$ forment une partition, la formule des probabilités totales donne

$$
P(A)=P(R\cap A)+P(\overline R\cap A)
$$

$$
P(\overline R\cap A)=0{,}09-0{,}01054
$$

$$
\boxed{P(\overline R\cap A)=0{,}07946}
$$

> [!METHODE]
> Quand un événement peut se produire dans chacun de deux groupes complémentaires, écrire la probabilité totale comme somme des probabilités d’intersection avec les groupes.

### Q2.c

> [!INDICATION]
> Identifier le groupe sur lequel porte le taux demandé, puis utiliser la formule d’une probabilité conditionnelle.

#### Solution

Puisque $P(\overline R)>0$, on a

$$
P(A\mid\overline R)=\frac{P(A\cap\overline R)}{P(\overline R)}
$$

$$
P(A\mid\overline R)=\frac{0{,}07946}{0{,}83}
$$

$$
\boxed{P(A\mid\overline R)\approx 0{,}0957}
$$

Le quotient indiqué avant l’arrondi donne le poids exact $p$ dans l’arbre. La branche urbaine vers $\overline A$ a pour poids $1-p$.

> [!PIEGE]
> L’intersection est rapportée à tous les enfants. Le taux conditionnel est rapporté aux seuls enfants de la zone indiquée et se calcule avec la probabilité de cette zone au dénominateur.

## Exercice 1 — Partie B

On compte des succès dans une suite de tirages. **Rappel de cours.** Le nombre de succès de $n$ épreuves de Bernoulli indépendantes et de même probabilité de succès $p$ suit la loi binomiale $\mathcal B(n\,;p)$.

### Q1

> [!INDICATION]
> Identifier un succès, puis vérifier que sa probabilité est la même à chaque tirage et que les tirages sont indépendants.

#### Solution

Chaque tirage est une épreuve de Bernoulli dont le succès est « l’enfant interrogé est atteint d’allergie alimentaire », de probabilité $0{,}09$. Les 100 épreuves sont indépendantes et $X$ compte les succès.

$$
\boxed{X\sim\mathcal B(100\,;0{,}09)}
$$

### Q2

> [!INDICATION]
> Traduire « au moins » par une inégalité sur la variable aléatoire.

> [!INDICATION]
> Passer par l’événement contraire et repérer le plus grand entier que cet événement autorise.

#### Solution

L’événement contraire de $\{X\geqslant 10\}$ est $\{X\leqslant 9\}$.

$$
P(X\geqslant 10)=1-P(X\leqslant 9)
$$

$$
P(X\geqslant 10)=1-\sum_{k=0}^{9}\binom{100}{k}(0{,}09)^k(0{,}91)^{100-k}
$$

La calculatrice donne environ $0{,}4124940794$. On arrondit à quatre décimales.

$$
\boxed{P(X\geqslant 10)\approx 0{,}4125}
$$

> [!PIEGE]
> Dans une loi discrète, le seuil appartient à l’un des deux événements complémentaires. Vérifier de quel côté il se trouve avant de saisir une probabilité cumulée.

## Exercice 1 — Partie C

La moyenne des âges change d’un échantillon à l’autre. **Rappel de cours.** L’espérance est linéaire et la variance d’une somme de variables indépendantes est la somme des variances. Pour une variable $Y$ d’espérance $\mu$ et de variance finie, l’inégalité de Bienaymé-Tchebychev donne, pour tout $a>0$,

$$
P\bigl(|Y-\mu|\geqslant a\bigr)\leqslant \frac{\operatorname{Var}(Y)}{a^2}
$$

En l’appliquant à la moyenne $M_n$ de $n$ variables indépendantes de même loi, d’espérance $\mu$ et de variance $\sigma^2$, on obtient l’inégalité de concentration.

$$
P\bigl(|M_n-\mu|\geqslant a\bigr)\leqslant \frac{\sigma^2}{na^2}
$$

### Q1

> [!INDICATION]
> Relire ce que mesure chaque variable $A_i$, puis interpréter la somme suivie de la division par le nombre d’enfants.

#### Solution

**$M_{20}$ représente la moyenne des âges d’apparition des premiers symptômes allergiques chez les 20 enfants de l’échantillon.**

### Q2

> [!INDICATION]
> Calculer d’abord les caractéristiques de la somme des âges. Repérer dans quel calcul on utilise l’indépendance.

> [!INDICATION]
> Appliquer ensuite les règles de changement d’échelle lorsqu’on divise la somme par 20.

#### Solution

Par linéarité de l’espérance,

$$
\mathbb E(M_{20})=\frac{20\times 4}{20}
$$

$$
\boxed{\mathbb E(M_{20})=4}
$$

L’indépendance des $A_i$ permet d’additionner leurs variances. Le facteur $1/20$ est mis au carré dans le calcul de la variance.

$$
\operatorname{Var}(M_{20})=\frac{20\times 2{,}25}{20^2}
$$

$$
\boxed{\operatorname{Var}(M_{20})=0{,}1125}
$$

> [!METHODE]
> Pour $m$ variables indépendantes de même variance $\sigma^2$, leur moyenne a pour variance $\sigma^2/m$. La somme apporte un facteur $m$ et la mise à l’échelle un facteur $1/m^2$.

### Q3

> [!INDICATION]
> Écrire l’intervalle demandé en termes de distance à son milieu.

> [!INDICATION]
> Appliquer l’inégalité de concentration à l’événement extérieur à l’intervalle ouvert, puis passer au complément.

#### Solution

L’événement $\{2<M_{20}<6\}$ est $\{|M_{20}-4|<2\}$. L’inégalité de concentration donne

$$
P\bigl(|M_{20}-4|\geqslant 2\bigr)\leqslant \frac{0{,}1125}{2^2}
$$

$$
P\bigl(|M_{20}-4|\geqslant 2\bigr)\leqslant 0{,}028125
$$

Les valeurs aux bornes sont dans l’événement dont on vient de majorer la probabilité. En soustrayant le majorant à $1$, on obtient donc un minorant pour l’intervalle ouvert.

$$
P(2<M_{20}<6)\geqslant 0{,}971875
$$

$$
\boxed{P(2<M_{20}<6)>0{,}97}
$$

**La probabilité que l’âge moyen d’apparition des symptômes dans cet échantillon soit strictement compris entre 2 et 6 ans dépasse 97 %.**

> [!METHODE]
> Le passage au complément inverse le sens de l’inégalité. Si $P(E)\leqslant b$, alors $P(\overline E)\geqslant 1-b$. Comparer ensuite ce minorant au seuil demandé.

## Exercice 2

Les représentations paramétriques décrivent les positions possibles sur chaque droite. **Rappel de cours.** Une droite est déterminée par un point $A$ et un vecteur directeur $\vec u$. Tout point $M$ de cette droite vérifie $\overrightarrow{AM}=s\vec u$ pour un réel $s$.

Un plan passant par $E$ et de vecteur normal $\vec n$ est formé des points $M$ tels que

$$
\overrightarrow{EM}\cdot\vec n=0
$$

### Q1

> [!INDICATION]
> Traduire l’appartenance au sol en une équation sur une seule coordonnée. Réutiliser le paramètre trouvé pour les autres coordonnées.

#### Solution

Au point $S$, la cote est nulle. L’équation $11-4t=0$ donne $t=11/4$. On le reporte dans la représentation de $d_B$.

$$
x_S=-11+5\times\frac{11}{4}
$$

$$
y_S=-5+\frac{11}{4}
$$

$$
\boxed{S\left(\frac{11}{4}\,;\,-\frac94\,;\,0\right)}
$$

### Q2.a

> [!INDICATION]
> Partir du point transmis par Alpha et lui ajouter un multiple du vecteur directeur. Écrire cette construction coordonnée par coordonnée.

#### Solution

La droite $d_A$ passe par $A(-7\,;1\,;7)$. Son vecteur directeur $\vec u$ a pour coordonnées $(2\,;-1\,;-3)$.

L’égalité $\overrightarrow{AM}=s\vec u$ donne les trois équations de la représentation paramétrique, avec $s\in\mathbb R$.

$$
\boxed{
\begin{cases}
x=-7+2s\\
y=1-s\\
z=7-3s
\end{cases}
}
$$

### Q2.b

> [!INDICATION]
> Une collision nécessite un point commun aux deux trajectoires. Pour chercher ce point, garder un paramètre propre à chaque droite.

> [!INDICATION]
> Résoudre les équations données par les deux premières coordonnées, puis tester l’égalité des cotes avec le couple obtenu.

#### Solution

Pour un point commun, l’égalité des abscisses et des ordonnées impose

$$
\begin{cases}
2s-5t=-4\\
s+t=6
\end{cases}
$$

En substituant $s=6-t$ dans la première équation, on obtient $7t=16$. Il vient $t=16/7$ et $s=26/7$.

Notons $M$ et $N$ les points correspondants de $d_A$ et $d_B$ respectivement. Leurs cotes valent

$$
z_M=7-3\times\frac{26}{7}
$$

$$
z_M=-\frac{29}{7}
$$

$$
z_N=11-4\times\frac{16}{7}
$$

$$
z_N=\frac{13}{7}
$$

Les cotes diffèrent. **Les droites n’ont aucun point commun, donc les avions ne peuvent pas entrer en collision sur ces trajectoires.**

> [!PIEGE]
> Le dessin représente l’espace projeté sur la feuille. En calcul, l’égalité de deux coordonnées laisse encore la troisième à vérifier. Les paramètres des droites servent à situer des points.

### Q3.a

> [!INDICATION]
> Déduire une valeur possible du paramètre à partir de l’ordonnée de $E$, puis contrôler les deux autres coordonnées.

#### Solution

L’ordonnée de $E$ impose l’équation $1-s=-1$, qui donne $s=2$.

Pour cette valeur, le point de $d_A$ a pour coordonnées $(-7+4\,;1-2\,;7-6)$, soit celles de $E(-3\,;-1\,;1)$. **L’avion Alpha passe donc par $E$.**

### Q3.b

> [!INDICATION]
> Identifier un vecteur normal au plan à partir de la direction de la droite.

> [!INDICATION]
> Pour un point quelconque $M$ du plan, écrire la condition sur le produit scalaire de $\overrightarrow{EM}$ et de ce vecteur.

#### Solution

Le vecteur directeur $\vec u$ de $d_A$ est normal à $P_E$. Un point $M(x\,;y\,;z)$ appartient à $P_E$ si et seulement si

$$
\overrightarrow{EM}\cdot\vec u=0
$$

Les coordonnées de $\overrightarrow{EM}$ sont $(x+3\,;y+1\,;z-1)$. On multiplie les coordonnées de même rang et on additionne les trois produits.

$$
2(x+3)-(y+1)-3(z-1)=0
$$

D’où l’équation cartésienne

$$
\boxed{2x-y-3z+8=0}
$$

### Q3.c

> [!INDICATION]
> Écrire les coordonnées d’un point quelconque de la droite, puis imposer l’équation du plan.

> [!INDICATION]
> Regarder combien de valeurs du paramètre vérifient cette équation pour justifier l’unicité.

#### Solution

On substitue les coordonnées du point de paramètre $t$ de $d_B$ dans l’équation de $P_E$.

$$
2(-11+5t)-(-5+t)-3(11-4t)+8=0
$$

$$
21t-42=0
$$

L’unique solution est $t=2$. Le point correspondant sur $d_B$ est **$F(-1\,;-3\,;3)$**, l’unique point d’intersection.

> [!METHODE]
> Pour une intersection droite-plan, la substitution ramène les deux conditions d’appartenance à une équation en un seul paramètre. Un coefficient non nul devant ce paramètre garantit une solution unique.

### Q3.d

> [!INDICATION]
> Calculer les coordonnées de $\overrightarrow{EF}$ à partir des deux points, puis sa norme. Relever l’unité des axes avant de convertir.

#### Solution

Le vecteur $\overrightarrow{EF}$ a pour coordonnées $(2\,;-2\,;2)$. Le repère est orthonormé et l’unité est le kilomètre.

$$
EF=\sqrt{2^2+(-2)^2+2^2}\ \mathrm{km}
$$

$$
\boxed{EF=2\sqrt 3\ \mathrm{km}}
$$

$$
EF=2000\sqrt 3\ \mathrm{m}
$$

Le résultat en mètres vaut environ $3464{,}1016$. Au mètre près,

$$
\boxed{EF\approx 3464\ \mathrm{m}}
$$

### Q4

> [!INDICATION]
> Convertir la distance réglementaire en mètres. Comparer les deux distances pour les positions simultanées indiquées.

#### Solution

La distance minimale imposée vaut

$$
d_{\min}=3\times 1852\ \mathrm{m}
$$

$$
d_{\min}=5556\ \mathrm{m}
$$

Comme $EF<d_{\min}$, **la séparation des avions est inférieure à la distance de sécurité exigée lorsqu’ils occupent simultanément $E$ et $F$.**

## Exercice 3 — Partie A — Étude des fonctions $f_n$ pour $n\geqslant 1$

On fixe l’indice $n$ et on fait varier $x$. **Rappel de cours.** On détermine les variations à partir du signe de la dérivée. La croissance comparée entre une puissance et une exponentielle s’applique à exposant de la puissance fixé.

### Q1.a

> [!INDICATION]
> Reconnaître un produit et tenir compte de la dérivation de $-x$ dans le facteur exponentiel.

> [!INDICATION]
> Mettre en facteur la puissance et l’exponentielle communes aux deux termes de la dérivée.

#### Solution

Pour $x\geqslant 0$, la dérivation du produit $x^n\mathrm{e}^{-x}$ donne

$$
f_n'(x)=nx^{n-1}\mathrm{e}^{-x}-x^n\mathrm{e}^{-x}
$$

$$
\boxed{f_n'(x)=(n-x)x^{n-1}\mathrm{e}^{-x}}
$$

Pour $n=1$, $x^{n-1}$ désigne le polynôme constant $1$.

### Q1.b

> [!INDICATION]
> Séparer les facteurs de signe connu de celui qui peut changer de signe.

> [!INDICATION]
> Calculer les valeurs aux abscisses remarquables. Pour la limite, écrire la fonction comme quotient d’une puissance par une exponentielle.

#### Solution

Pour $x>0$, le produit $x^{n-1}\mathrm{e}^{-x}$ est strictement positif. Le signe de $f_n'(x)$ est donc celui de $n-x$. On a $f_n(0)=0$ et

$$
f_n(n)=\left(\frac{n}{\mathrm{e}}\right)^n
$$

Pour $n$ fixé, la croissance comparée d’une puissance et de l’exponentielle donne

$$
\lim_{x\to+\infty}\frac{x^n}{\mathrm{e}^x}=0
$$

La fonction est strictement croissante sur $[0\,;n]$ puis strictement décroissante sur $[n\,;+\infty[$. Son maximum est atteint en $n$.

$$
\begin{array}{c|ccccc}
x & 0 & & n & & +\infty \\
\hline
f_n'(x) & & + & 0 & - & \\
\hline
f_n(x) & 0 & \nearrow & \left(\dfrac{n}{\mathrm{e}}\right)^n & \searrow & 0
\end{array}
$$

Le tableau donne les signes sur les intervalles ouverts. À l’origine, la formule de la Q1.a donne $f_1'(0)=1$. Pour $n\geqslant 2$, elle donne $f_n'(0)=0$.

### Q2

> [!INDICATION]
> Appliquer le critère d’appartenance à une courbe. Calculer l’image de l’abscisse donnée et la comparer à l’ordonnée du point.

#### Solution

$$
f_n(1)=1^n\mathrm{e}^{-1}
$$

$$
f_n(1)=\mathrm{e}^{-1}
$$

Ainsi, **le point $A(1\,;\mathrm{e}^{-1})$ appartient à $\mathcal C_n$.**

## Exercice 3 — Partie B — Étude des intégrales $\int_0^1 f_n(x)\,\mathrm{d}x$ pour $n\geqslant 0$

Les intégrales sont prises sur le même intervalle, quel que soit l’indice. **Rappel de cours.** Une inégalité entre deux fonctions continues se conserve en intégrant avec les mêmes bornes dans l’ordre croissant. Une suite décroissante et minorée admet une limite finie.

### Q1.a

> [!INDICATION]
> Vérifier le signe de la fonction sur l’intervalle d’intégration, puis repérer les frontières du domaine dans le plan.

#### Solution

La fonction $f_n$ est continue et positive ou nulle sur $[0\,;1]$. **$I_n$ est l’aire, en unités d’aire, comprise entre $\mathcal C_n$ et l’axe des abscisses, de $x=0$ à $x=1$.**

### Q1.b

> [!INDICATION]
> Comparer les surfaces sous les courbes lorsque leur indice augmente. Observer l’étendue de la zone où la dernière courbe est nettement au-dessus de l’axe.

#### Solution

Les aires sous les courbes représentées diminuent lorsque l’indice augmente. La courbe $\mathcal C_{100}$ longe l’axe des abscisses sur la majeure partie de $[0\,;1]$ et remonte près de $x=1$. **On conjecture que $I_n$ tend vers $0$.**

Les courbes ont la même hauteur en $x=1$. L’aire peut tendre vers zéro parce que la région où les courbes ont une hauteur notable se resserre. Les questions suivantes établissent la limite par le calcul.

### Q2

> [!INDICATION]
> Dériver l’exponentielle de $-x$ pour trouver le signe à donner à la primitive, puis évaluer celle-ci aux deux bornes.

#### Solution

Une primitive de $f_0$ est $x\mapsto-\mathrm{e}^{-x}$. Ainsi,

$$
I_0=\bigl[-\mathrm{e}^{-x}\bigr]_0^1
$$

$$
\boxed{I_0=1-\frac1{\mathrm{e}}}
$$

### Q3.a

> [!INDICATION]
> Interpréter le passage de la puissance $n$ à la puissance $n+1$ comme une multiplication. Utiliser les bornes de l’intervalle pour encadrer l’effet de ce facteur.

#### Solution

Pour $x\in[0\,;1]$, la quantité $x^n$ est positive ou nulle, avec $x^0$ pris comme le polynôme constant $1$. En multipliant $0\leqslant x\leqslant 1$ par $x^n$, on obtient

$$
\boxed{x^{n+1}\geqslant 0}
$$

$$
\boxed{x^{n+1}\leqslant x^n}
$$

### Q3.b

> [!INDICATION]
> Retrouver les intégrandes à partir des puissances en multipliant par un facteur de signe connu. Appliquer ensuite la comparaison des intégrales.

#### Solution

On multiplie les inégalités précédentes par $\mathrm{e}^{-x}$, qui est strictement positif. La multiplication conserve l’ordre. On obtient $f_{n+1}(x)\geqslant 0$ et $f_{n+1}(x)\leqslant f_n(x)$ sur $[0\,;1]$. Par positivité et comparaison des intégrales sur $[0\,;1]$,

$$
\boxed{I_{n+1}\geqslant 0}
$$

$$
\boxed{I_{n+1}\leqslant I_n}
$$

### Q4

> [!INDICATION]
> Repérer dans les inégalités précédentes le sens de variation et une borne valable pour tous les termes.

#### Solution

La suite $(I_n)$ est décroissante et minorée par $0$, y compris au rang $0$ puisque $I_0$ est l’intégrale d’une fonction positive. D’après le théorème de convergence des suites monotones, **$(I_n)$ converge vers une limite $\ell\geqslant 0$.**

> [!METHODE]
> Le théorème des suites monotones donne l’existence d’une limite. Pour calculer sa valeur, chercher ensuite un encadrement ou une relation entre les termes.

### Q5

> [!INDICATION]
> Dans le produit à intégrer, choisir de dériver le facteur dont le degré doit diminuer.

> [!INDICATION]
> Prendre une primitive du second facteur et évaluer le produit obtenu à chacune des deux bornes.

#### Solution

On utilise la formule d’intégration par parties pour deux fonctions dérivables dont les dérivées sont continues.

$$
\int_0^1 u(x)v'(x)\,\mathrm{d}x=[uv]_0^1-\int_0^1 u'(x)v(x)\,\mathrm{d}x
$$

On l’applique sur $[0\,;1]$ avec $u(x)=x^{n+1}$ et $v(x)=-\mathrm{e}^{-x}$. Leurs dérivées $u'(x)=(n+1)x^n$ et $v'(x)=\mathrm{e}^{-x}$ sont continues.

$$
I_{n+1}=\bigl[-x^{n+1}\mathrm{e}^{-x}\bigr]_0^1+(n+1)\int_0^1 x^n\mathrm{e}^{-x}\,\mathrm{d}x
$$

Le terme aux bornes vaut $-1/\mathrm{e}$ car $n+1\geqslant 1$. On obtient

$$
\boxed{I_{n+1}=(n+1)I_n-\frac1{\mathrm{e}}}
$$

### Q6.a

> [!INDICATION]
> Sous l’hypothèse d’une limite strictement positive, utiliser la convergence pour minorer les termes par une constante strictement positive à partir d’un certain rang.

> [!INDICATION]
> Injecter ce minorant dans la récurrence et étudier l’effet du coefficient qui dépend de $n$.

#### Solution

Supposons $\ell>0$. La convergence assure que $|I_n-\ell|<\ell/2$ à partir d’un certain rang. On en déduit $I_n\geqslant \ell/2$ pour ces indices. La relation de la Q5 entraîne alors

$$
I_{n+1}\geqslant(n+1)\frac{\ell}{2}-\frac1{\mathrm{e}}
$$

Le minorant tend vers $+\infty$. **Le terme $I_{n+1}$ tendrait donc vers $+\infty$, ce qui contredit sa convergence vers $\ell$.**

### Q6.b

> [!INDICATION]
> Réunir la contrainte sur le signe de la limite trouvée en Q4 et la conclusion logique de la Q6.a.

#### Solution

La Q4 donne $\ell\geqslant 0$ et la Q6.a exclut $\ell>0$. Donc

$$
\boxed{\ell=0}
$$

### Q7

> [!INDICATION]
> Repérer le premier élément de `L` et déterminer le terme calculé par une itération d’indice `i`.

> [!INDICATION]
> Compter les ajouts effectués par `range(100)` en tenant compte de l’élément présent avant la boucle.

#### Solution

La liste contient d’abord $I_0$. À l’itération d’indice $i$, la variable `I` contient $I_i$ avant la mise à jour. La récurrence donne $I_{i+1}$, que `append` ajoute à la liste. La dernière itération correspond à $i=99$.

**En calcul exact, `mystere(100)` renvoie la liste $[I_0,I_1,\ldots,I_{100}]$, qui contient 101 termes.** En virgule flottante, le calcul peut perdre sa précision pour les grands indices. La mise à jour multiplie notamment l’erreur du terme déjà calculé par le facteur $i+1$.

## Exercice 4

Chaque affirmation se traite avec ses propres données. Lorsqu’une affirmation contient deux propriétés reliées par « et », il faut vérifier chacune pour déclarer l’ensemble vrai.

### Q1

> [!INDICATION]
> Chercher d’abord la solution constante de l’équation. Écrire ensuite l’équation vérifiée par la différence entre une solution quelconque et cette solution constante.

#### Solution

Pour une solution constante $c$, la dérivée est nulle. On doit donc résoudre

$$
0=\frac12c+4
$$

On trouve $c=-8$. En posant $g=y+8$, on a $g'=y'$. L’équation initiale équivaut alors à $g'=\frac12g$.

Les solutions de cette équation sont les fonctions $x\mapsto k\mathrm{e}^{x/2}$, avec $k\in\mathbb R$. Par retour à $y$,

$$
y(x)=k\mathrm{e}^{x/2}-8
$$

L’équivalence entre les deux équations garantit que cette expression donne toutes les solutions. **L’affirmation 1 est vraie.**

### Q2

> [!INDICATION]
> Découper la formation d’une équipe en un choix dans chaque groupe. Employer la formule de dénombrement adaptée à un choix sans ordre.

#### Solution

L’ordre des personnes choisies n’intervient pas. Il y a $\binom{18}{3}$ choix pour les filles et, pour chacun, $\binom{14}{3}$ choix pour les garçons. Le nombre total d’équipes est

$$
N=\binom{18}{3}\binom{14}{3}
$$

$$
N=816\times 364
$$

$$
N=297\,024
$$

**L’affirmation 2 est vraie.**

### Q3

> [!INDICATION]
> Utiliser les bornes usuelles du cosinus. Déterminer quelle borne du dénominateur produit un minorant du quotient.

#### Solution

Pour tout $n$, le dénominateur $2+\cos(n)$ appartient à $[1\,;3]$. Le dénominateur est strictement positif. Prendre son inverse renverse l’ordre et donne un minorant égal à $1/3$ pour l’inverse. En multipliant par $n\geqslant 0$, on obtient

$$
v_n\geqslant\frac n3
$$

Le minorant tend vers $+\infty$. Par comparaison, $v_n$ tend vers $+\infty$. **L’affirmation 3 est vraie.**

### Q4

> [!INDICATION]
> Former les deux vecteurs issus de $A$ et calculer leur produit scalaire à partir de leurs coordonnées.

> [!INDICATION]
> Écrire aussi ce produit scalaire en fonction des deux normes et du cosinus de l’angle.

#### Solution

On a $\overrightarrow{AB}=(4\,;-2\,;6)$ et $\overrightarrow{AC}=(1\,;0\,;1)$. Dans le repère orthonormé,

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=4\times 1+(-2)\times 0+6\times 1
$$

$$
\overrightarrow{AB}\cdot\overrightarrow{AC}=10
$$

Pour contrôler l’angle, calculons les normes.

$$
\|\overrightarrow{AB}\|=\sqrt{4^2+(-2)^2+6^2}
$$

$$
\|\overrightarrow{AC}\|=\sqrt{1^2+0^2+1^2}
$$

Elles valent $\sqrt{56}$ et $\sqrt{2}$. En divisant le produit scalaire par leur produit, on obtient le cosinus de $\theta=\widehat{BAC}$.

$$
\cos\theta=\frac{10}{\sqrt{56}\sqrt 2}
$$

$$
\cos^2\theta=\frac{25}{28}
$$

Or $\cos^2(30^\circ)=3/4$, qui diffère de $25/28$. L’angle est donc différent de $30^\circ$. **L’affirmation 4 est fausse.**

### Q5

> [!INDICATION]
> Factoriser la dérivée seconde. Combiner le signe de $x$ et la croissance du logarithme, puis appliquer le critère de convexité.

#### Solution

$$
h''(x)=x(\ln x-3)
$$

Pour $x\geqslant\mathrm{e}^3$, on a $x>0$ et $\ln x\geqslant 3$ par croissance du logarithme. Ainsi $h''(x)\geqslant 0$ sur $[\mathrm{e}^3\,;+\infty[$. **La fonction $h$ y est convexe. L’affirmation 5 est vraie.**

> [!METHODE]
> Pour établir la convexité à l’aide de la dérivée seconde, étudier son signe sur tout l’intervalle demandé. Elle peut s’annuler tout en restant positive ou nulle.

## Bilan

- **Probabilités.** Pour distinguer taux conditionnel et intersection, commencer par nommer la population de référence. Revoir la loi binomiale pour compter des succès et les règles de calcul de variance pour une moyenne.
- **Géométrie.** Traduire chaque appartenance en équations puis contrôler toutes les coordonnées. Dans une mesure de distance, garder la forme exacte jusqu’à la conversion et à l’arrondi final.
- **Analyse.** Lire une aire, comparer les intégrandes sur un même intervalle et en déduire une propriété de la suite. Pour l’intégration par parties, repérer le facteur dont la dérivation simplifie l’expression. Dans une boucle, repérer le terme initial et celui que chaque tour ajoute à la liste.
- **Affirmations.** Pour une égalité numérique ou un angle, une comparaison exacte suffit souvent. Pour la divergence et la convexité, identifier le minorant ou le signe dont le théorème a besoin.
