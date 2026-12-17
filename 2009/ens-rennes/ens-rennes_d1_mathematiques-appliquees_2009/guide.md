# ENS Rennes D1 — Mathématiques appliquées 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’option « Mathématiques appliquées et statistiques » du concours Droit, économie et gestion de l’ENS de Cachan dure **quatre heures**. Aucun document n’est autorisé. Une calculatrice de poche autonome, non imprimante et sans document d’accompagnement est autorisée, à raison d’une seule sur la table. L’énoncé demande de justifier tous les résultats.

- **Exercice 1 — Probabilités.** Trois parties indépendantes sur la loi binomiale et le conditionnement. Dans les deux dernières, le choix de l’événement de référence est déterminant.
- **Exercice 2 — Statistiques.** L’étude d’une exponentielle précède la représentation des taux d’intérêt et leur ajustement. Le seuil se lit sur la courbe donnée, puis se calcule avec le modèle ajusté.
- **Exercice 3 — Algèbre et analyse.** Points fixes et extrema, dérivées à plusieurs variables, intégrales et matrices. La classification des points critiques et la différentielle d’ordre deux demandent davantage de rédaction que les calculs directs.

Une répartition possible est de consacrer 45 minutes aux probabilités, une heure aux statistiques, 1 h 55 à l’algèbre et à l’analyse, puis 20 minutes à la relecture. La loi du nombre de réponses exactes, les variations de l’exponentielle et la compatibilité des produits matriciels sont des points d’entrée courts. On reprend les numéros à chaque partie. Les deux questions sans numéro de l’exercice 1 reçoivent chacune le repère Q1 sous leur partie.

## Exercice 1 — Probabilités · Partie 1

**Rappel de cours.** Une épreuve de Bernoulli a deux issues, succès et échec. Le nombre de succès de $n$ épreuves indépendantes de même probabilité de succès $p$ suit la loi $\mathcal B(n,p)$. Son espérance est $np$ et sa variance est $np(1-p)$. Le coefficient $\binom nk$ compte les choix de $k$ places parmi $n$.

### Q1

> [!INDICATION]
> Identifier un succès et la probabilité de succès pour un seul item. Préciser comment les choix se répètent d’un item à l’autre.

> [!INDICATION]
> Pour une valeur donnée de $X$, choisir d’abord les places des bonnes réponses, puis calculer la probabilité d’un placement fixé.

#### Solution

Chaque réponse est choisie uniformément parmi les trois proposées. En modélisant les cinq choix par des tirages indépendants, le nombre $X$ de réponses exactes compte les succès de cinq épreuves de Bernoulli de paramètre $1/3$.

$$
\boxed{X\sim\mathcal B(5,1/3)}
$$

Pour tout entier $k$ de $0$ à $5$, les $\binom{5}{k}$ placements des $k$ succès donnent

$$
\mathbb P(X=k)=\binom{5}{k}\left(\frac13\right)^k\left(\frac23\right)^{5-k}
$$

> [!METHODE]
> Pour justifier une loi binomiale, préciser le succès, le nombre d’essais, l’indépendance et la probabilité commune du succès.

### Q2

> [!INDICATION]
> Lister les valeurs entières de $X$ admises par « au moins trois ». Additionner les probabilités des événements disjoints correspondants.

#### Solution

Les cas de trois, quatre et cinq réponses exactes sont disjoints. On applique la loi précédente aux trois valeurs correspondantes.

$$
\mathbb P(X\ge 3)=\frac{40+10+1}{243}
$$

$$
\boxed{\mathbb P(X\ge 3)=\frac{17}{81}}
$$

Le numérateur $40$ provient de dix placements des trois succès et du facteur $2^2$ pour les deux échecs. Le même dénominateur $3^5$ convient aux trois termes.

### Q3

> [!INDICATION]
> Écrire le nombre de réponses exactes comme une somme d’indicatrices et utiliser la linéarité de l’espérance.

#### Solution

L’espérance de la loi binomiale donne le nombre moyen de réponses exactes.

$$
\boxed{\mathbb E(X)=\frac53}
$$

Chaque indicatrice de réponse exacte a une espérance de $1/3$. La somme des cinq espérances fournit le même résultat.

> [!METHODE]
> Pour calculer l’espérance d’un nombre de succès, l’écriture comme somme d’indicatrices permet d’utiliser la linéarité. L’indépendance intervient dans l’identification de la loi binomiale.

### Q4

> [!INDICATION]
> Calculer d’abord la variance binomiale. Faire ensuite le lien entre variance et écart type.

#### Solution

La variance vaut $5\times(1/3)\times(2/3)$, soit $10/9$. En prenant sa racine carrée, on obtient

$$
\boxed{\sigma(X)=\frac{\sqrt{10}}{3}}
$$

La variance se lit en carrés d’unités. L’écart type est sur la même échelle que $X$, ici le nombre de réponses exactes.

## Exercice 1 — Probabilités · Partie 2

**Rappel de cours.** Dans $\mathbb P(E\mid F)$, on se restreint à la population où $F$ est réalisé. Pour obtenir la proportion de la population totale qui vérifie à la fois $E$ et $F$, on multiplie par $\mathbb P(F)$.

### Q1

> [!INDICATION]
> Noter séparément l’événement « être vacciné » et l’événement « tomber malade ». Pour chaque proportion, identifier la population à laquelle elle se rapporte.

> [!INDICATION]
> Calculer la proportion de vaccinés malades dans la population totale. Le rapport donné parmi les malades permet alors de trouver la proportion de non-vaccinés malades.

#### Solution

Soient $V$ l’événement « être vacciné » et $M$ l’événement « tomber malade ». La proportion de malades parmi les vaccinés donne

$$
\mathbb P(V\cap M)=\frac14\cdot\frac1{12}
$$

Parmi les malades, il y a quatre fois plus de non-vaccinés que de vaccinés. On en déduit

$$
\mathbb P(\overline V\cap M)=\frac1{12}
$$

On rapporte cette proportion à celle des non-vaccinés, qui vaut $3/4$.

$$
\boxed{\mathbb P(M\mid\overline V)=\frac19}
$$

On peut vérifier le calcul sur un effectif fictif de $48$ personnes. Il y a alors $12$ vaccinés, dont un malade, et $36$ non-vaccinés, dont quatre malades. La proportion cherchée est celle des quatre malades dans ce dernier groupe.

> [!PIEGE]
> Le rapport annoncé parmi les malades sert à comparer deux effectifs de malades. Pour calculer le risque chez les non-vaccinés, le dénominateur doit compter tous les non-vaccinés.

## Exercice 1 — Probabilités · Partie 3

**Rappel de cours.** Pour calculer la probabilité d’une information observée, on peut traiter chaque configuration familiale comme une branche d’un arbre. Le poids d’une branche après observation est proportionnel au produit de sa probabilité initiale par la probabilité d’y obtenir cette information.

### Q1

> [!INDICATION]
> Distinguer les configurations en ordonnant les enfants par âge. Dans lesquelles la question sur le garçon serait-elle une erreur ?

> [!INDICATION]
> Dans chaque configuration, calculer la probabilité de rencontrer le couple avec une fille pour le protocole que vous retenez. Repondérer les configurations par ces probabilités.

#### Solution

Supposons les sexes des deux enfants indépendants et la rencontre avec un seul enfant aussi probable dans chaque configuration familiale. Avant d’identifier l’enfant présent, les configurations ordonnées $\mathrm{FF},\mathrm{FG},\mathrm{GF},\mathrm{GG}$ ont donc chacune la probabilité $1/4$.

Si chacun des deux enfants a la même chance d’accompagner le couple dans chaque configuration, l’événement $A$ est certain dans le premier cas, de probabilité $1/2$ dans chacun des deux cas mixtes et impossible dans le dernier. Ainsi,

$$
\mathbb P(A)=\frac14+\frac18+\frac18
$$

Se tromper après avoir vu une fille revient à être dans la configuration $FF$, qui entraîne $A$. On divise la probabilité de cette configuration par celle de $A$.

$$
\boxed{\mathbb P(\mathrm{FF}\mid A)=\frac12}
$$

Si l’information reçue est seulement « le couple a au moins une fille », les configurations $FF$, $FG$ et $GF$ restent équiprobables après conditionnement et la probabilité vaut $1/3$. La valeur pour la rencontre dépend du protocole d’observation, que l’énoncé laisse implicite.

Notons $p_{FG}$ et $p_{GF}$ les probabilités d’observer une fille dans les configurations mixtes. En conservant les quatre configurations équiprobables avant d’identifier l’enfant, leurs poids après observation sont proportionnels à $1$, $p_{FG}$, $p_{GF}$ et $0$. On aurait donc

$$
\mathbb P(\mathrm{FF}\mid A)=\frac{1}{1+p_{FG}+p_{GF}}
$$

Si les deux enfants étaient toujours du même sexe, les probabilités données pour chaque naissance pourraient encore valoir $1/2$. Voir une fille impliquerait alors que l’autre enfant est une fille.

> [!METHODE]
> Lorsque l’information vient d’une rencontre ou d’une procédure de sélection, calculer dans chaque configuration la probabilité que cette procédure révèle l’information observée.

## Exercice 2 — Statistiques · Partie 1

**Rappel de cours.** La dérivée de $e^{u(x)}$ est $u'(x)e^{u(x)}$. Comme l’exponentielle est positive, le signe de cette dérivée est celui de $u'(x)$. Pour résoudre graphiquement une inéquation de la forme $f(x)<c$, on compare la hauteur de la courbe à celle de l’horizontale d’équation $y=c$.

### Q1

> [!INDICATION]
> Regarder la limite de l’exposant, puis celle de l’exponentielle. Traduire une limite finie en droite asymptote.

#### Solution

Lorsque $x$ tend vers $+\infty$, l’exposant $-0{,}225x$ tend vers $-\infty$. D’où

$$
\boxed{\lim_{x\to+\infty} f(x)=0}
$$

**La droite d’équation $y=0$ est une asymptote horizontale en $+\infty$.**

La positivité de $f$ indique que la courbe s’approche de l’asymptote par au-dessus.

### Q2

> [!INDICATION]
> Dériver l’exponentielle composée et isoler le facteur qui donne le signe. Compléter le tableau par la valeur au bord gauche et la limite.

#### Solution

$$
f'(x)=-2{,}925\,e^{-0{,}225x}
$$

L’exponentielle est strictement positive. Ainsi, **$f$ décroît strictement de $13$ vers $0$** sur $[0,+\infty[$.

| $x$ | $0$ | | $+\infty$ |
|---|---:|:---:|---:|
| Signe de $f'(x)$ | | $-$ | |
| $f(x)$ | $13$ | $\searrow$ | $0$ (limite) |

### Q3

> [!INDICATION]
> Calculer des ordonnées à abscisses entières. Prendre la même longueur pour une unité horizontale et pour une unité verticale.

> [!INDICATION]
> Utiliser les variations et la position par rapport à l’asymptote entre les points repères. La dérivée seconde peut préciser l’allure.

#### Solution

Sur papier, prendre **2 cm pour une unité sur chacun des axes**. Placer les points du tableau, puis tracer une courbe lisse et décroissante qui s’aplatit au-dessus de l’axe des abscisses. En effet, la dérivée seconde vaut $(0{,}225)^2f(x)$ et est positive.

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $12$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $f(x)$ arrondi | $13{,}000$ | $10{,}381$ | $8{,}289$ | $6{,}619$ | $5{,}285$ | $4{,}220$ | $3{,}370$ | $2{,}691$ | $2{,}149$ | $1{,}716$ | $1{,}370$ | $0{,}874$ |

Le schéma représente la courbe $\mathcal C$ par des étoiles et l’horizontale $y=2$ par des tirets.

```text
 y
13 *
   **
12 |**
   | **
11 |  *
   |  **
10 |   **
   |    **
 9 |     **
   |      **
 8 |       **
   |        **
 7 |         ***
   |           **
 6 |            **
   |              **
 5 |               ***
   |                 ***
 4 |                   ***
   |                     ****
 3 |                        ****
   |                           ****
 2 | - - - - - - - - - - - - - - -****** - - - - - -
   |                                   *******
 1 |                                         *******
   |
 0 +---+---+---+---+---+---+---+---+---+---+---+---+-> x
   0       2       4       6       8       10      12
```

Pour remplir le tableau, on peut utiliser le rapport constant $f(x+1)/f(x)$, qui vaut $e^{-0{,}225}$. Le point d’abscisse $4$ se place à $8$ cm vers la droite et à environ $10{,}57$ cm au-dessus de l’origine.

### Q4

> [!INDICATION]
> Tracer l’horizontale au niveau du seuil demandé. Lire l’abscisse du croisement puis relever les abscisses où la courbe est en dessous.

#### Solution

La droite d’équation $y=2$ coupe $\mathcal C$ une seule fois, entre les abscisses $8$ et $9$, vers $8{,}3$. Notons $x_\star$ l’abscisse de l’intersection. La courbe est strictement en dessous de la droite à droite de ce point.

Le calcul à partir de $13e^{-0{,}225x_\star}=2$ confirme la lecture.

$$
x_\star=\frac{\ln(13/2)}{0{,}225}
$$

$$
x_\star\approx 8{,}319
$$

**L’ensemble des solutions est $]x_\star,+\infty[$.**

> [!PIEGE]
> Au croisement, la courbe est à la hauteur du seuil. Le point d’intersection est exclu par l’inégalité stricte. L’abscisse lue sur le dessin peut être arrondie, tandis que l’intervalle s’écrit avec le seuil exact.

## Exercice 2 — Statistiques · Partie 2

**Rappel de cours.** La variance est la moyenne des carrés des écarts à la moyenne. La covariance est la moyenne des produits des écarts correspondants. Une fois normalisée par les deux écarts types, elle donne le coefficient de corrélation linéaire. Un modèle à taux positif de la forme $y=ke^{ax}$ se transforme en modèle affine par le logarithme, avec l’ordonnée à l’origine $\ln k$.

### Q1

> [!INDICATION]
> Mettre le rang de l’année en abscisse et le taux d’origine en ordonnée. Conserver le repère dans lequel la courbe a été tracée.

#### Solution

Dans le même repère, on place les six points sans les relier.

| $x_i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|---:|
| $y_i$ | $10{,}400$ | $8{,}400$ | $5{,}820$ | $6{,}650$ | $3{,}870$ | $3{,}360$ |

Le schéma superpose le nuage, indiqué par des ronds, et la courbe $\mathcal C$, indiquée par des étoiles. Une arobase signale qu’un point et la courbe occupent la même case du schéma.

```text
 y
13 *
   **
12 |**
   | **
11 |  *
   |  *@
10 |   **
   |    **
 9 |     **
   |      *@
 8 |       **
   |        **
 7 |         ***
   |           **  o
 6 |           o**
   |              **
 5 |               ***
   |                 ***
 4 |                   @**
   |                     **@*
 3 |                        ****
   |                           ****
 2 |                              ******
   |                                   *******
 1 |                                         *******
   |
 0 +---+---+---+---+---+---+---+---+---+---+---+---+-> x
   0       2       4       6       8       10      12
```

La remontée des taux entre les rangs $3$ et $4$ apparaît avec un point sous la courbe puis un point au-dessus.

### Q2

> [!INDICATION]
> Pour a et b, prendre les logarithmes des taux, puis centrer les deux séries sur leurs moyennes. Les variances font intervenir des carrés et la covariance des produits appariés.

> [!INDICATION]
> Pour c et le premier d, prendre les écarts types pour la corrélation. Pour la pente, identifier la variable explicative et utiliser sa variance. Le point moyen fournit l’ordonnée à l’origine.

> [!INDICATION]
> Pour le second d, appliquer la transformation inverse du logarithme à la droite ajustée. Utiliser la propriété de l’exponentielle d’une somme.

#### Solution

**a. Série transformée.** On applique le logarithme népérien à chaque taux positif.

| $x_i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|---:|---:|---:|
| $Y_i=\ln y_i$ | $2{,}342$ | $2{,}128$ | $1{,}761$ | $1{,}895$ | $1{,}353$ | $1{,}212$ |

**b. Moyennes, variances et covariance.** On donne le même poids $1/6$ aux six observations. On conserve les valeurs des logarithmes sans arrondi intermédiaire.

$$
\overline x=\frac16\sum_{i=1}^6 x_i
$$

$$
\overline Y=\frac16\sum_{i=1}^6 Y_i
$$

$$
V_x=\frac16\sum_{i=1}^6(x_i-\overline x)^2
$$

$$
V_Y=\frac16\sum_{i=1}^6(Y_i-\overline Y)^2
$$

$$
C_{xY}=\frac16\sum_{i=1}^6(x_i-\overline x)(Y_i-\overline Y)
$$

| Moyenne de $x$ | Moyenne de $Y$ | Variance de $x$ | Variance de $Y$ | Covariance |
|---:|---:|---:|---:|---:|
| **3,500** | **1,782** | **2,917** | **0,159** | **−0,653** |

**c. Corrélation.** Les deux variances sont strictement positives. Le coefficient de corrélation vaut

$$
r=\frac{C_{xY}}{\sqrt{V_xV_Y}}
$$

$$
\boxed{r\approx -0{,}959}
$$

**d. Régression de $Y$ en $x$.** Pour la droite $\widehat Y=ax+b$, la pente est le quotient de la covariance par la variance de $x$ et la droite passe par $(\overline x,\overline Y)$.

$$
a=\frac{C_{xY}}{V_x}
$$

$$
b=\overline Y-a\overline x
$$

$$
\boxed{\widehat Y\approx -0{,}224x+2{,}566}
$$

La valeur de $r$ est proche de $-1$. **L’ajustement affine de la série logarithmique est bon et la liaison est décroissante.**

**d. Retour à l’échelle des taux.** En prenant l’exponentielle de $ax+b$, on obtient

$$
\widehat y=e^b e^{ax}
$$

$$
\boxed{\widehat y\approx 13{,}013\,e^{-0{,}224x}}
$$

Un contrôle du calcul consiste à soustraire $\overline x\,\overline Y$ à la moyenne des produits $x_iY_i$. Le développement des écarts centrés redonne ainsi la covariance.

Les valeurs ajustées ont pour variance $a^2V_x$. Le résidu $Y-\widehat Y$ est de covariance nulle avec $x$, puisque $aV_x=C_{xY}$. La part de la variance de $Y$ expliquée par la droite vaut $r^2$, soit environ $0{,}920$.

> [!METHODE]
> La covariance est symétrique. Pour choisir la variance qui sert à calculer la pente, identifier la variable explicative.

### Q3

> [!INDICATION]
> Appliquer le seuil au modèle exponentiel issu de la régression et revenir à une inéquation affine par le logarithme.

> [!INDICATION]
> Tenir compte du signe de la pente avant de choisir le premier rang entier qui convient. Utiliser la correspondance entre rangs et années.

#### Solution

La condition $\widehat y<2$ équivaut à $ax+b<\ln 2$. En divisant par $a<0$, elle équivaut à

$$
x>\frac{\ln 2-b}{a}
$$

$$
\frac{\ln 2-b}{a}\approx 8{,}360
$$

Le premier rang entier admissible est $9$. Le rang $x$ correspond à l’année $2002+x$. Selon le modèle, le taux est donc **inférieur à $2$ à partir de 2011**.

Avec les coefficients de régression avant arrondi, le taux ajusté vaut environ $2{,}168$ au rang $8$, en 2010, et $1{,}733$ au rang $9$, en 2011. La décroissance du modèle garantit que les rangs suivants satisfont aussi la condition. La conclusion est une extrapolation de la série des années 2003 à 2008.

## Exercice 3 — Algèbre et analyse · Partie 1

**Rappel de cours.** Un point fixe est un élément du domaine qui vérifie $f(x)=x$. En un point critique, une dérivée seconde strictement positive assure un minimum local strict. Si elle est nulle, l’étude du signe de la dérivée première peut permettre de conclure.

### Q1

> [!INDICATION]
> Établir les domaines avant de simplifier la fraction et d’élever une équation au carré.

> [!INDICATION]
> Pour la seconde fonction, mettre la racine seule d’un côté. Vérifier le signe de l’autre membre sur le domaine.

#### Solution

La fonction $f$ est définie pour $x\ne -2$. En factorisant $x^2-4$, on obtient sur ce domaine

$$
f(x)=\frac{x-2}{2}
$$

Résoudre $f(x)=x$ impose $x=-2$, qui est exclu. **La fonction $f$ n’a aucun point fixe.**

Pour $g$, le domaine est $[-1/2,+\infty[$. On y a $x+1>0$. L’équation $\sqrt{2x+1}=x+1$ équivaut donc, en élevant au carré, à $x^2=0$. **Le seul point fixe de $g$ est $0$.**

> [!METHODE]
> Après annulation d’un facteur commun, garder le domaine de l’expression de départ. Avant de mettre une équation au carré, établir que les deux membres ont le même signe ou vérifier les candidats dans l’équation de départ.

### Q2

> [!INDICATION]
> Mettre les deux termes sur le même dénominateur, puis multiplier par la quantité conjuguée du numérateur.

> [!INDICATION]
> Chercher une seule expression pour le prolongement, valable aussi en zéro. Dériver cette expression et repérer où son dénominateur pourrait s’annuler.

#### Solution

**a. Prolongement.** Pour $x\ne 0$, on regroupe les termes de $h$ et on multiplie le numérateur et le dénominateur par $\sqrt{1+x^2}+1$. Il vient

$$
h(x)=\frac{x}{1+\sqrt{1+x^2}}
$$

Le quotient tend vers $0$ en $0$. Le prolongement continu est donc donné sur $\mathbb R$ par

$$
\boxed{k(x)=\frac{x}{1+\sqrt{1+x^2}}}
$$

**b. Dérivée.** Posons $s(x)=\sqrt{1+x^2}$. Les fonctions du quotient sont dérivables sur $\mathbb R$ et le dénominateur est strictement positif partout. La règle du quotient donne

$$
k'(x)=\frac{1+s(x)-x^2/s(x)}{(1+s(x))^2}
$$

Comme $s(x)^2-x^2=1$, on obtient

$$
\boxed{k'(x)=\frac{1}{\sqrt{1+x^2}\bigl(1+\sqrt{1+x^2}\bigr)}}
$$

En particulier, $k'(0)=1/2$.

**c. Régularité.** La formule de $k'$ est un quotient de fonctions continues dont le dénominateur est strictement positif. **La fonction $k$ est de classe $\mathcal C^1$ sur $\mathbb R$.**

Le taux d’accroissement en zéro fournit une vérification directe de la dérivée au point de raccordement. Pour $x\ne0$,

$$
\frac{k(x)-k(0)}{x}=\frac{1}{1+\sqrt{1+x^2}}
$$

Son passage à la limite donne $1/2$, comme la formule globale pour $k'$. La même rationalisation a servi à traiter la limite de $h$ et à obtenir un quotient régulier.

### Q3

> [!INDICATION]
> Factoriser $w'$ pour lire les points critiques, puis évaluer $w''$ en chacun de ces points.

> [!INDICATION]
> Si le test de la dérivée seconde est muet, étudier le signe de $w'$ immédiatement à gauche et à droite.

#### Solution

Pour $w(x)=x^3+x^4$, on trouve

$$
w'(x)=x^2(3+4x)
$$

$$
w''(x)=6x+12x^2
$$

Les points critiques sont $-3/4$ et $0$. La dérivée seconde y vaut respectivement $9/4$ et $0$.

Au voisinage de $-3/4$, le signe de $w'$ passe de négatif à positif. Le signe reste positif de part et d’autre de $0$ au voisinage de ce point. **Le seul extremum local est le minimum strict en $-3/4$, de valeur $-27/256$.**

On peut récapituler la lecture de $w'$ par le tableau de signes suivant.

| $x$ | $]-\infty,-3/4[$ | $-3/4$ | $]-3/4,0[$ | $0$ | $]0,+\infty[$ |
|---|:---:|:---:|:---:|:---:|:---:|
| Signe de $w'(x)$ | $-$ | $0$ | $+$ | $0$ | $+$ |

> [!PIEGE]
> Si la dérivée seconde s’annule en un point critique, étudier les variations de la fonction de part et d’autre du point.

## Exercice 3 — Algèbre et analyse · Partie 2

**Rappel de cours.** Pour dériver une fonction composée le long d’une courbe paramétrée, chaque dérivée partielle de la fonction se multiplie par la vitesse de la coordonnée correspondante. La même règle s’applique le long d’un rayon et lors d’un déplacement à angle variable. Pour un extremum intérieur d’une fonction différentiable, chaque dérivée partielle première doit s’annuler.

### Q1

> [!INDICATION]
> Pour l’identité générale, fixer $(x,y)$ et dériver les deux expressions de $f(\lambda x,\lambda y)$ par rapport à $\lambda$ au voisinage de $1$.

> [!INDICATION]
> Pour l’exemple, faire entrer $\lambda$ dans chacun des deux facteurs de $xy$. Comparer ensuite les puissances qui se dégagent des deux termes.

#### Solution

**a. Identité d’Euler.** Supposons $f$ différentiable au point $(x,y)$ et homogène de degré $\alpha$. On dérive en $\lambda=1$ la fonction $\lambda\mapsto f(\lambda x,\lambda y)$. Par la règle de la chaîne, sa dérivée en $1$ vaut $x f_x(x,y)+y f_y(x,y)$. Par homogénéité, la fonction est $\lambda\mapsto\lambda^\alpha f(x,y)$, dont la dérivée en $1$ vaut $\alpha f(x,y)$. D’où

$$
\boxed{x f_x(x,y)+y f_y(x,y)=\alpha f(x,y)}
$$

**b. Application.** Le domaine réel est $xy\ge 0$. Pour $\lambda>0$, chacun des termes de $f(\lambda x,\lambda y)$ acquiert un facteur $\lambda^3$. Ainsi,

$$
f(\lambda x,\lambda y)=\lambda^3\bigl(x^2y+(xy)^{3/2}\bigr)
$$

**La fonction est homogène de degré $3$.** Sur $xy>0$, on calcule

$$
f_x(x,y)=2xy+\frac32 y\sqrt{xy}
$$

$$
f_y(x,y)=x^2+\frac32 x\sqrt{xy}
$$

En substituant, les termes en $x^2y$ se regroupent avec le coefficient $3$ et ceux en $(xy)^{3/2}$ aussi. Par conséquent,

$$
\boxed{x f_x(x,y)+y f_y(x,y)=3f(x,y)}
$$

Sur les axes, la même identité s’obtient avec le prolongement $\mathcal C^1$ défini par $x^2y+|xy|^{3/2}$. La dérivée de $u\mapsto |u|^{3/2}$ vaut $0$ en $0$, ce qui prolonge les formules des dérivées au bord.

L’homogénéité seule autorise des exemples comme $(x,y)\mapsto |x|$, de degré $1$, dont la dérivée partielle en $x$ est indéfinie quand $x=0$. Dans b, la dérivabilité du prolongement sur les axes vient de la limite nulle de $|u|^{3/2}/u$ en $0$.

### Q2

> [!INDICATION]
> Pour la première dérivation par rapport à $x$, tenir $z$ constant. Faire l’inverse pour l’autre dérivée première.

> [!INDICATION]
> Dériver de nouveau les expressions simplifiées. Dans la différentielle d’ordre deux, repérer les deux contributions qui contiennent le produit des accroissements.

#### Solution

La fonction $y(x,z)=xz/(x+z)$ est de classe $\mathcal C^2$ sur le domaine ouvert $x+z\ne 0$. En dérivant le quotient par rapport à chaque variable, on obtient

$$
\frac{\partial y}{\partial x}=\frac{z^2}{(x+z)^2}
$$

$$
\frac{\partial y}{\partial z}=\frac{x^2}{(x+z)^2}
$$

Une seconde dérivation donne

$$
\frac{\partial^2 y}{\partial x^2}=-\frac{2z^2}{(x+z)^3}
$$

$$
\frac{\partial^2 y}{\partial z^2}=-\frac{2x^2}{(x+z)^3}
$$

$$
\frac{\partial^2 y}{\partial x\,\partial z}=\frac{2xz}{(x+z)^3}
$$

Les deux dérivées mixtes sont égales. La différentielle totale d’ordre deux s’écrit

$$
\mathrm d^2y=\frac{-2z^2(\mathrm dx)^2+4xz\,\mathrm dx\,\mathrm dz-2x^2(\mathrm dz)^2}{(x+z)^3}
$$

$$
\boxed{\mathrm d^2y=-\frac{2(z\,\mathrm dx-x\,\mathrm dz)^2}{(x+z)^3}}
$$

Pour la dérivée mixte, on peut dériver la première expression par rapport à $z$. Le numérateur provient des deux termes de la règle du produit.

$$
\frac{\partial}{\partial z}\left(\frac{z^2}{(x+z)^2}\right)=\frac{2z(x+z)-2z^2}{(x+z)^3}
$$

Dans la différentielle seconde, le produit $\mathrm dx\,\mathrm dz$ apparaît deux fois, une fois pour chaque ordre de dérivation.

### Q3

> [!INDICATION]
> Pour chacune des dérivées demandées, écrire les deux termes de la règle de la chaîne. Repérer dans quel cas $\theta$ est tenu constant.

> [!INDICATION]
> Comparer les carrés après avoir mis en évidence le facteur $r$ dans la dérivée angulaire. Observer les termes croisés.

#### Solution

**a. Dérivées en coordonnées polaires.** Dans les formules suivantes, $f_x$ et $f_y$ sont évaluées au point $(r\cos\theta,r\sin\theta)$. La règle de la chaîne donne

$$
\boxed{\frac{\partial z}{\partial r}=f_x\cos\theta+f_y\sin\theta}
$$

$$
\boxed{\frac{\partial z}{\partial\theta}=r(-f_x\sin\theta+f_y\cos\theta)}
$$

**b. Identité.** Pour $r\ne 0$, on élève au carré la première expression et la seconde divisée par $r$. En additionnant, les termes croisés s’annulent et $\cos^2\theta+\sin^2\theta=1$. On obtient

$$
\boxed{f_x^2+f_y^2=\left(\frac{\partial z}{\partial r}\right)^2+\frac1{r^2}\left(\frac{\partial z}{\partial\theta}\right)^2}
$$

Dans la base orthonormée formée par $(\cos\theta,\sin\theta)$ et $(-\sin\theta,\cos\theta)$, les composantes du gradient sont la dérivée radiale et la dérivée angulaire divisée par $r$. La somme de leurs carrés donne sa norme au carré.

### Q4

> [!INDICATION]
> Résoudre d’abord le système obtenu en annulant les deux dérivées partielles. Substituer une équation dans l’autre.

> [!INDICATION]
> Pour le point critique à l’origine, comparer les valeurs sur l’axe des abscisses et sur la diagonale.

> [!INDICATION]
> Pour prouver un minimum global, regrouper les termes du quatrième degré afin de faire apparaître une expression en $xy$.

#### Solution

Tout extremum local est un point critique puisque $f$ est différentiable sur $\mathbb R^2$. L’annulation des dérivées partielles impose $y=x^3$ et $x=y^3$. On obtient $x^9=x$, donc $x$ vaut $-1$, $0$ ou $1$. Les points critiques sont $(-1,-1)$, $(0,0)$ et $(1,1)$.

L’identité suivante se vérifie par développement.

$$
f(x,y)+1=(x^2-y^2)^2+2(xy-1)^2
$$

L’expression de droite s’annule exactement lorsque $x^2=y^2$ et $xy=1$. **Le minimum global vaut $-1$ et est atteint exactement en $(1,1)$ et $(-1,-1)$.**

Au voisinage de l’origine, $f(t,0)-f(0,0)$ vaut $t^4$ et est positif pour $t\ne 0$. Sur la diagonale, $f(t,t)-f(0,0)$ vaut $2t^4-4t^2$ et est négatif pour $0<|t|<1$. L’origine est donc un point selle. **La fonction n’a aucun maximum local.** En outre, $f(t,0)$ tend vers $+\infty$ quand $t$ tend vers $+\infty$.

Après avoir retiré $(x^2-y^2)^2$, il reste le trinôme $2x^2y^2-4xy+1$, dont on complète le carré en regroupant les puissances de $xy$.

> [!METHODE]
> Pour établir un minimum global, chercher une borne et ses cas d’égalité. Pour écarter un extremum local, deux trajectoires donnant des variations de signes opposés suffisent.

## Exercice 3 — Algèbre et analyse · Partie 3

**Rappel de cours.** Une somme de fractions simples s’intègre terme à terme sur un intervalle où toutes sont continues. Dans un changement de variable, les deux bornes et l’élément différentiel se transforment. L’intégration par parties est utile lorsqu’un facteur devient plus simple après dérivation.

### Q1

> [!INDICATION]
> Pour a, écrire les trois fractions avec le dénominateur indiqué, puis développer le numérateur.

> [!INDICATION]
> Pour b, intégrer séparément les trois termes. Regrouper les logarithmes après avoir évalué la primitive aux deux bornes.

#### Solution

**a. Décomposition.** Pour $t\notin\{-1,0\}$, le membre de gauche mis au même dénominateur donne

$$
\frac{1}{(1+t)^2}+\frac{2}{1+t}-\frac1t=\frac{t+2t(1+t)-(1+t)^2}{t(1+t)^2}
$$

Le numérateur se réduit à $t^2+t-1$. On retrouve l’intégrande demandé.

**b. Intégration.** Sur $[1,2]$, les arguments des logarithmes sont positifs. On intègre la décomposition terme à terme.

$$
I_1=\left[-\frac1{1+t}+2\ln(1+t)-\ln t\right]_1^2
$$

$$
\boxed{I_1=\frac16+\ln\left(\frac98\right)}
$$

La contribution rationnelle vaut $-1/3+1/2$. Pour les logarithmes,

$$
\left[2\ln(1+t)-\ln t\right]_1^2=\ln\left(\frac{(3/2)^2}{2}\right)
$$

> [!METHODE]
> La décomposition en fractions simples permet de reconnaître les primitives. Vérifier le signe des arguments du logarithme sur l’intervalle d’intégration avant de supprimer les valeurs absolues.

### Q2

> [!INDICATION]
> Choisir comme nouvelle variable la quantité dont la dérivée apparaît au numérateur. Calculer les images de $-\ln 3$ et de $-\ln 2$.

> [!INDICATION]
> Factoriser le nouveau dénominateur et chercher une décomposition en fractions simples.

#### Solution

On pose $u=e^z$, d’où $\mathrm du=e^z\,\mathrm dz$. Les bornes $-\ln 3$ et $-\ln 2$ deviennent $1/3$ et $1/2$. Ainsi,

$$
I_2=\int_{1/3}^{1/2}\frac{\mathrm du}{1-u^2}
$$

Sur cet intervalle,

$$
\frac1{1-u^2}=\frac12\left(\frac1{1-u}+\frac1{1+u}\right)
$$

$$
I_2=\frac12\left[\ln\left(\frac{1+u}{1-u}\right)\right]_{1/3}^{1/2}
$$

$$
\boxed{I_2=\frac12\ln\left(\frac32\right)}
$$

Le quotient $(1+u)/(1-u)$ vaut $2$ à la borne inférieure et $3$ à la borne supérieure. La soustraction des logarithmes donne le logarithme de leur rapport.

### Q3

> [!INDICATION]
> Intégrer par parties avec le logarithme comme facteur à dériver. Simplifier les logarithmes des deux bornes avant d’évaluer.

#### Solution

On intègre par parties en dérivant $\ln t$ et en prenant $t$ pour primitive de $1$. Le produit de $t$ et de $1/t$ vaut $1$.

$$
I_3=\left[t\ln t\right]_{e^2}^{e^3}-\int_{e^2}^{e^3}1\,\mathrm dt
$$

On obtient alors

$$
I_3=\left[t\ln t-t\right]_{e^2}^{e^3}
$$

La primitive vaut $2e^3$ en $e^3$ et $e^2$ en $e^2$. On en déduit

$$
\boxed{I_3=e^2(2e-1)}
$$

## Exercice 3 — Algèbre et analyse · Partie 4

**Rappel de cours.** Le produit d’une matrice de taille $m\times n$ par une matrice de taille $n\times p$ est de taille $m\times p$. Pour une matrice carrée $M$, si le système de matrice $M$ admet une solution unique pour tout second membre, les coefficients qui expriment cette solution en fonction du second membre forment $M^{-1}$.

### Q1

> [!INDICATION]
> Comparer, pour chaque couple ordonné, le nombre de colonnes de la première matrice et le nombre de lignes de la seconde.

> [!INDICATION]
> Pour un produit autorisé, vérifier le format du résultat avant le calcul. Inclure le cas où les deux facteurs sont identiques.

#### Solution

Les formats de $A$, $B$ et $C$ sont respectivement $3\times 3$, $3\times 2$ et $2\times 2$. Un produit est défini si le nombre de colonnes du facteur de gauche égale le nombre de lignes de celui de droite. Les seuls produits possibles sont donc $A^2$, $AB$, $BC$ et $C^2$.

On calcule chaque coefficient par produit de la ligne du premier facteur et de la colonne du second. Par exemple, le coefficient de la deuxième ligne et de la première colonne de $AB$ vaut $-2\cdot3+4\cdot0+1\cdot(-1)$, soit $-7$.

$$
\boxed{A^2=\begin{pmatrix}3&6&0\\-9&19&-1\\-6&9&6\end{pmatrix}}
$$

$$
\boxed{AB=\begin{pmatrix}1&5\\-7&0\\4&-1\end{pmatrix}}
$$

$$
\boxed{BC=\begin{pmatrix}-3&9\\0&0\\1&4\end{pmatrix}}
$$

$$
\boxed{C^2=\begin{pmatrix}1&4\\0&9\end{pmatrix}}
$$

Le tableau donne le format de chaque produit défini.

| Facteur de gauche | $A$ à droite | $B$ à droite | $C$ à droite |
|---|:---:|:---:|:---:|
| $A$ | $3\times 3$ | $3\times 2$ | — |
| $B$ | — | — | $3\times 2$ |
| $C$ | — | — | $2\times 2$ |

> [!PIEGE]
> Dans $AB$, la taille intérieure commune vaut $3$. Vérifier à nouveau les dimensions si l’on inverse l’ordre des facteurs.

### Q2

> [!INDICATION]
> Résoudre le système associé à la matrice avec un second membre arbitraire. Commencer par les deux équations où la troisième inconnue est absente.

> [!INDICATION]
> Lire, pour chaque inconnue, les coefficients des trois composantes du second membre.

#### Solution

Notons $M$ la matrice à inverser. Prenons un second membre arbitraire $(a,b,c)$ et notons $(u,v,w)$ les coordonnées de l’inconnue du système de matrice $M$. Les première et troisième équations, $4u+2v=a$ et $2u+4v=c$, déterminent $u$ et $v$.

$$
u=\frac{2a-c}{6}
$$

$$
v=\frac{-a+2c}{6}
$$

La deuxième équation, $3u+5v+w=b$, donne alors

$$
w=b-\frac{a+7c}{6}
$$

Ces expressions donnent une unique solution pour tout second membre, donc $M$ est inversible. Les coefficients de $a$, $b$ et $c$ dans les trois expressions donnent

$$
\boxed{M^{-1}=\frac16\begin{pmatrix}2&0&-1\\-1&0&2\\-1&6&-7\end{pmatrix}}
$$

Dans le système, doubler la première équation et soustraire la troisième isole $6u$. Doubler la troisième et soustraire la première isole $6v$. Pour contrôler l’inverse, on peut multiplier $M$ par la matrice entière $6M^{-1}$. Si l’on note cette dernière $N$, on obtient

$$
MN=6I_3
$$

> [!METHODE]
> Quand une colonne contient plusieurs zéros, commencer par les équations qui ne font pas intervenir cette inconnue. La résolution pour un second membre arbitraire donne en une fois les trois colonnes de l’inverse.

## Bilan

- **Probabilités.** Revoir les indicatrices, la loi binomiale et la formule des probabilités totales. Associer chaque proportion à sa population de référence.
- **Statistiques.** Revenir à l’échelle des taux après la régression et vérifier le premier rang entier admis par le seuil.
- **Analyse.** Contrôler les domaines et les bornes, puis choisir un test adapté aux points critiques.
- **Matrices.** Vérifier les formats avant le calcul et contrôler un inverse par multiplication.
