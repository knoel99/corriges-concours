# DNB Générale — Mathématiques — Polynésie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c42157b6940b49da033952fc26b1055236f6c8ec#diff-3e85b5b99cac9971e90f43087076ad02becc1eec7af7fd8eeec0c2b0465b04e1) |

## Présentation du sujet

Cette épreuve de 2 h comporte cinq exercices indépendants sur 100 points. La calculatrice est autorisée dans les conditions précisées par le sujet. Dans ce corrigé, chaque repère Q correspond à une question ou à une sous-question, dont le numéro d’origine figure dans la solution.

| Exercice | Repères | Notions mobilisées |
| --- | --- | --- |
| 1 | Q1 à Q4 | Priorités de calcul, fractions, réciproque de Thalès, nombres premiers et ratios |
| 2 | Q5 à Q9 | Lecture de graphique, image et antécédent, proportionnalité |
| 3 | Q10 à Q15 | Médiane, étendue, probabilité, pourcentage, aire et volume |
| 4 | Q16 à Q20 | Programme de calcul, double distributivité et calcul littéral |
| 5 | Q21 à Q25 | Projections, théorème de Pythagore, tangente et boucle Scratch |

Les calculs courts des exercices 1, 3 et 4 permettent d’avancer rapidement. Pour les exercices 2 et 5, prendre le temps de repérer les axes, les segments et les angles avant de calculer. On peut prévoir environ 20 minutes pour chacun des exercices 1, 2 et 4, et 25 minutes pour chacun des deux autres. Les 10 dernières minutes permettent de relire les justifications et de vérifier les quatre valeurs à reporter sur l’annexe à rendre.

Chercher chaque question avant d’ouvrir l’indication. Reprendre ensuite le calcul ou le raisonnement au brouillon avant de lire la solution.

## Exercice 1 (20 points)

Sans parenthèses, une multiplication est prioritaire sur une addition. Pour additionner deux fractions, on les écrit avec un même dénominateur. Chaque affirmation demande une justification qui s’appuie sur une règle ou sur des données précises.

### Q1

> [!INDICATION]
> Repérer les deux fractions reliées par le signe de multiplication. Après ce produit, choisir un dénominateur commun pour les deux termes de la somme.

#### Solution

**1)** On commence par la multiplication.

$$
\frac{6}{5}\times\frac{4}{7}=\frac{24}{35}
$$

Dans le premier terme, on multiplie le numérateur et le dénominateur par 7. Cela donne $-\frac{49}{35}$. On peut alors additionner les numérateurs.

$$
-\frac{49}{35}+\frac{24}{35}=-\frac{25}{35}
$$

On divise le numérateur et le dénominateur par 5. Les nombres 5 et 7 sont premiers entre eux, donc $-\frac{5}{7}$ est irréductible. **L’affirmation 1 est fausse.**

### Q2

> [!INDICATION]
> Repérer le point d’intersection des deux droites qui portent les longueurs. Quel résultat du cours permet de prouver un parallélisme à partir de rapports de longueurs ?

> [!INDICATION]
> Comparer $\frac{AG}{AR}$ et $\frac{AE}{AM}$ avec les longueurs portées sur la figure. Vérifier également la position des points de part et d’autre de $A$.

#### Solution

**2)** Les points $G, A, R$ sont alignés dans cet ordre, de même que les points $E, A, M$. On compare le rapport des deux distances à $A$ sur chaque droite, en prenant au numérateur les distances du côté de $G$ et de $E$.

$$
\frac{AG}{AR}=\frac{9{,}8}{7}
$$

$$
\frac{AE}{AM}=\frac{4{,}2}{3}
$$

Chaque quotient vaut $1{,}4$. Les rapports sont égaux et les alignements sont dans le même ordre. La réciproque du théorème de Thalès donne $(GE)\parallel(MR)$. **L’affirmation 2 est vraie.**

> [!METHODE]
> Sur une figure annoncée sans échelle, vérifier les alignements et l’ordre des points, puis utiliser les longueurs inscrites pour comparer les rapports.

### Q3

> [!INDICATION]
> Examiner chacun des trois facteurs de la décomposition proposée. Chercher si l’un a un diviseur autre que 1 et lui-même.

#### Solution

**3)** Un nombre premier possède exactement deux diviseurs positifs, 1 et lui-même. Or 3 divise 9. On remplace donc le facteur 9 par $3^2$. Les trois nombres 2, 3 et 7 sont premiers.

$$
\boxed{126=2\times 3^2\times 7}
$$

**L’affirmation 3 est fausse.**

### Q4

> [!INDICATION]
> Additionner les nombres du ratio pour obtenir le nombre total de parts. Chercher ensuite le volume d’une part et compter les parts d’huile.

#### Solution

**4)** Les trois ingrédients représentent respectivement 1, 3 et 7 parts de même volume. Les 330 mL correspondent donc à 11 parts.

$$
\frac{330}{11}=30
$$

L’huile représente sept de ces parts de 30 mL.

$$
7\times 30=210
$$

Il faut **210 mL d’huile**. **L’affirmation 4 est vraie.**

## Exercice 2 (16 points)

Sur ce graphique, l’abscisse est la durée en heures et l’ordonnée est le prix en euros. L’image d’une durée est un prix. Un antécédent d’un prix est une durée qui conduit à payer ce prix.

### Q5

> [!INDICATION]
> Observer la forme de $(d_1)$ et sa position par rapport au point de coordonnées $(0\,;0)$.

#### Solution

**1)** Une situation de proportionnalité est représentée par une droite qui passe par l’origine du repère, et réciproquement. Le tarif « liberté » est représenté par $(d_1)$, qui passe par cette origine. **Le prix payé est proportionnel au nombre d’heures.**

### Q6

> [!INDICATION]
> Partir de la valeur 5 sur l’axe des durées. Monter jusqu’à la droite qui représente $f$.

#### Solution

**2 a)** Depuis l’abscisse 5, on suit la verticale jusqu’à $(d_1)$. On lit ensuite l’ordonnée du point atteint en rejoignant horizontalement l’axe des prix.

$$
\boxed{f(5)=25}
$$

Cela signifie que le tarif « liberté » coûte **25 € pour 5 h**.

### Q7

> [!INDICATION]
> Partir de la valeur 10 sur l’axe des prix. Repérer à quelle durée correspond le point de $(d_2)$ situé à cette hauteur.

#### Solution

**2 b)** On suit l’horizontale d’ordonnée 10 jusqu’à $(d_2)$, puis on descend à la verticale jusqu’à l’axe des durées. On lit l’abscisse 1.

**L’antécédent de 10 par $g$ est 1.** Une heure au tarif « abonné » coûte 10 €.

### Q8

> [!INDICATION]
> Pour une durée fixée, comparer les deux ordonnées sur une même verticale. Le meilleur prix correspond au point le plus bas.

> [!INDICATION]
> Repérer l’intersection des droites. Lire sa durée, puis regarder quelle droite est la plus basse de chaque côté de ce point.

#### Solution

**3)** Les deux droites se coupent au point $(3\,;15)$. À gauche de ce point, $(d_1)$ est plus basse. À droite, $(d_2)$ est plus basse.

| Durée | Tarif le plus avantageux |
| --- | --- |
| Moins de 3 h | **« liberté »** |
| 3 h | **Même prix pour les deux tarifs, 15 €** |
| Plus de 3 h | **« abonné »** |

### Q9

> [!INDICATION]
> La durée de 15 h se trouve au-delà des graduations. Utiliser la propriété du tarif « liberté » établie à la question 1 et une durée dont le prix est connu.

#### Solution

**4)** Avec le tarif « liberté », 5 h coûtent 25 €. Le coefficient de proportionnalité vaut donc 5 € par heure, puisque $\frac{25}{5}=5$. Il suffit de multiplier la nouvelle durée par ce prix horaire.

$$
f(15)=5\times 15
$$

**Le prix pour 15 h est de 75 €.**

> [!METHODE]
> On peut aussi multiplier directement le prix de 5 h par trois, puisque la nouvelle durée est triple de la durée connue.

## Exercice 3 (23 points) — Partie A — Briques de jus de pomme

Dans une série à effectifs, chaque volume apparaît autant de fois qu’il y a de briques de ce volume. Pour retrouver une valeur à un rang donné, on cumule les effectifs des plus petits volumes vers les plus grands.

### Q10

> [!INDICATION]
> L’effectif est pair. Repérer les deux rangs centraux de la série, puis situer ces rangs en cumulant les effectifs.

#### Solution

**1)** Dans une série ordonnée de 24 valeurs, les rangs centraux sont le 12e et le 13e. Les volumes inférieurs à 350 mL occupent les onze premiers rangs.

$$
1+2+4+4=11
$$

Le tableau indique ensuite deux briques à 350 mL. Celles-ci occupent les rangs 12 et 13. La demi-somme de ces deux valeurs donne la médiane.

$$
\frac{350+350}{2}=350
$$

**La médiane est de 350 mL.** Au moins la moitié des briques ont un volume inférieur ou égal à 350 mL, et au moins la moitié ont un volume supérieur ou égal à 350 mL.

### Q11

> [!INDICATION]
> Lire le plus petit et le plus grand volume dans le tableau. L’étendue mesure l’écart entre ces deux valeurs.

#### Solution

**2)** Le minimum est 344 mL et le maximum est 357 mL. On soustrait le minimum au maximum.

$$
357-344=13
$$

**L’étendue est de 13 mL.**

### Q12

> [!INDICATION]
> Repérer la colonne de 350 mL. Le numérateur est le nombre de briques qui conviennent et le dénominateur est le nombre total de briques contrôlées.

#### Solution

**3)** Chaque brique contrôlée a la même probabilité d’être prélevée. La colonne de 350 mL a un effectif de 2. La probabilité est le quotient de 2 par 24, que l’on simplifie en divisant le numérateur et le dénominateur par 2.

$$
\boxed{\frac{2}{24}=\frac{1}{12}}
$$

### Q13

> [!INDICATION]
> Repérer les volumes en dehors de l’intervalle de vente et additionner leurs effectifs. En déduire l’effectif des briques vendables.

> [!INDICATION]
> Diviser l’effectif des briques vendables par l’effectif total, puis exprimer cette proportion en pourcentage.

#### Solution

**4)** Le volume 344 mL est inférieur à 345 mL. Les volumes 356 mL et 357 mL sont supérieurs à 355 mL. Chacune de ces colonnes a un effectif de 1. On retire donc trois briques du total.

$$
24-3=21
$$

La part vendable représente 21 briques sur 24.

$$
\boxed{\frac{21}{24}=87{,}5\,\%}
$$

## Exercice 3 (suite) — Partie B — Briques de jus de raisin

Pour un pavé droit, le volume est le produit de l’aire de la base par la hauteur. Avec des mesures en centimètres, l’aire de la base s’exprime en cm² et le volume en cm³.

### Q14

> [!INDICATION]
> Relever les deux dimensions de la base rectangulaire et appliquer la formule de l’aire d’un rectangle.

#### Solution

**1)** L’aire d’un rectangle est égale au produit de sa longueur par sa largeur. Ici, les deux longueurs sont 6,4 cm et 5 cm.

$$
6{,}4\times 5=32
$$

**L’aire de la base est de 32 cm².**

### Q15

> [!INDICATION]
> Écrire la relation entre le volume, l’aire de la base et la hauteur. Isoler ensuite la hauteur.

#### Solution

**2)** On note $V$ le volume, $A$ l’aire de la base et $h$ la hauteur.

$$
V=A\times h
$$

On divise le volume par l’aire de la base, ce qui donne une longueur exprimée en centimètres.

$$
h=\frac{400\,\mathrm{cm}^3}{32\,\mathrm{cm}^2}
$$

**La hauteur cherchée est de 12,5 cm.**

## Exercice 4 (18 points)

Les deux branches du programme repartent du même nombre. Elles se rejoignent au moment où leurs résultats sont multipliés. La dernière addition s’applique au produit.

### Q16

> [!INDICATION]
> Partir de 7 dans chacune des deux branches. Suivre ensuite les deux opérations communes dans l’ordre du schéma.

#### Solution

**1 a)** Ajouter 5 à 7 donne 12. Soustraire 5 à 7 donne 2. On multiplie ces deux résultats, puis on ajoute 25 au produit.

$$
\boxed{12\times 2+25=49}
$$

### Q17

> [!INDICATION]
> Poser séparément les calculs $-4+5$ et $-4-5$. Conserver le signe de chaque résultat dans le produit.

#### Solution

**1 b)** Dans la première branche, $-4+5$ donne 1. Dans la deuxième, $-4-5$ donne $-9$. Le produit vaut donc $-9$. En lui ajoutant 25, on obtient **16**.

### Q18

> [!INDICATION]
> Écrire les résultats des deux branches en fonction de $x$. Placer ces expressions entre parenthèses dans le produit avant d’effectuer la dernière étape.

#### Solution

**2 a)** La branche de gauche donne $x+5$ et la branche de droite donne $x-5$. On multiplie les expressions entières et on ajoute 25 au produit. Le résultat est **$(x+5)(x-5)+25$**.

### Q19

> [!INDICATION]
> Multiplier chaque terme d’une parenthèse par chaque terme de l’autre. Regrouper ensuite les termes en $x$.

#### Solution

**2 b)** La double distributivité fournit quatre produits.

$$
(x+5)(x-5)=x^2-5x+5x-25
$$

Les termes $-5x$ et $5x$ se compensent.

$$
\boxed{(x+5)(x-5)=x^2-25}
$$

> [!METHODE]
> On peut retrouver ce développement avec l’identité $(a+b)(a-b)=a^2-b^2$, en prenant $a=x$ et $b=5$.

### Q20

> [!INDICATION]
> Remplacer le produit du programme par son expression réduite. Examiner l’effet de la dernière addition.

#### Solution

**2 c)** Le développement de la question 2 b) vaut pour tout $x$. La dernière étape du programme ajoute 25 à l’expression développée.

$$
(x^2-25)+25=x^2
$$

**Sarah a raison pour tout nombre de départ.**

## Exercice 5 (23 points)

Dans la vue de profil, la profondeur d’un escalator est sa projection à l’horizontale. Sa hauteur est le dénivelé qu’il fait franchir. Ces deux mesures forment les côtés de l’angle droit dans le triangle qui représente un escalator.

### Q21

> [!INDICATION]
> Repérer les éléments qui contribuent à la longueur totale mesurée horizontalement. Soustraire la contribution des passerelles.

#### Solution

**1 a)** La longueur de 12,5 m portée sur la figure est celle d’une passerelle. On calcule la part de la profondeur totale occupée par les six passerelles.

$$
6\times 12{,}5=75
$$

La profondeur totale de la chenille est de 135 m. Les cinq escalators occupent ensemble la profondeur qui reste.

$$
135-75=60
$$

On partage ces 60 m entre les cinq escalators identiques. **La profondeur $p$ d’un escalator est de 12 m.**

### Q22

> [!INDICATION]
> Repérer les portions du parcours où l’altitude change. Répartir le dénivelé total entre ces portions identiques.

#### Solution

**1 b)** Les passerelles sont horizontales. Les 32 m de dénivelé total se répartissent donc entre les cinq montées identiques.

$$
\frac{32}{5}=6{,}4
$$

**La hauteur $h$ de chaque escalator est de 6,4 m.**

### Q23

> [!INDICATION]
> Repérer le sommet de l’angle droit et le côté qui lui fait face. Utiliser les deux longueurs connues pour calculer le carré de ce côté.

#### Solution

**2 a)** Le codage indique que $RST$ est rectangle en $R$. Le segment $ST$, opposé à l’angle droit, est l’hypoténuse. Le théorème de Pythagore relie le carré de $ST$ aux carrés des deux autres côtés.

$$
ST^2=RS^2+RT^2
$$

Avec $RS=12\,\mathrm{m}$ et $RT=6{,}4\,\mathrm{m}$, la somme des carrés vaut $184{,}96\,\mathrm{m}^2$. On prend la racine carrée positive.

$$
\boxed{ST=13{,}6\,\mathrm{m}}
$$

### Q24

> [!INDICATION]
> Dans $\widehat{RST}$, la lettre centrale désigne le sommet. Identifier le côté opposé à cet angle et le côté adjacent qui forme l’horizontale.

> [!INDICATION]
> Utiliser la tangente, puis la touche de la calculatrice qui retrouve l’angle à partir de sa tangente. Vérifier le mode degrés avant d’arrondir.

#### Solution

**2 b)** L’angle cherché est au sommet $S$. Sa tangente est le rapport entre la longueur du côté opposé $RT$ et celle du côté adjacent $RS$.

$$
\tan\bigl(\widehat{RST}\bigr)=\frac{6{,}4}{12}
$$

En mode degrés, la touche $\tan^{-1}$ de la calculatrice donne un angle d’environ $28{,}07^\circ$. **L’angle entre l’escalator et l’horizontale s’arrondit à 28°.**

### Q25

> [!INDICATION]
> Regarder quel déplacement est déjà prévu après la boucle. Dans une répétition, associer chacun des deux blocs « avancer » à une portion du parcours.

> [!INDICATION]
> Comparer l’orientation du lutin avant le premier déplacement et après la montée. Choisir une rotation qui rétablit la direction nécessaire à la passerelle suivante.

#### Solution

**3)** À la ligne 3, le réglage à 90° oriente le lutin vers la droite. Chaque itération commence par la passerelle horizontale, puis le bloc de la ligne 8 fait tourner le lutin de 28° vers la gauche. Dans cette direction inclinée, il avance de la longueur d’un escalator. La rotation suivante se fait du même angle dans le sens horaire, ce qui rend au lutin son orientation initiale.

Les déplacements en pas reprennent les longueurs en mètres. Cinq itérations tracent cinq couples passerelle-escalator. La ligne 12 ajoute ensuite une passerelle de 12,5 pas, pour obtenir les six passerelles demandées.

| Ligne de l’annexe | Bloc complété |
| --- | --- |
| 6 | Répéter **5** fois |
| 7 | Avancer de **12,5** pas |
| 9 | Avancer de **13,6** pas |
| 10 | Tourner de **28°** dans le sens horaire |

## Bilan

- Pour contrôler une lecture graphique, relier la valeur lue à son unité et au point correspondant. Pour une comparaison de tarifs, lire les deux prix à la même durée.
- Dans un tableau d’effectifs, garder l’effectif total comme référence pour les proportions et utiliser les effectifs cumulés pour repérer un rang.
- Pour vérifier un raisonnement en géométrie, préciser les hypothèses du théorème et associer chaque mesure au bon segment. Garder la précision du calcul jusqu’à l’arrondi demandé.
- Pour relire un programme de tracé, suivre la position et la direction du lutin pendant un tour de boucle, puis repérer ce que dessinent les instructions suivantes.
