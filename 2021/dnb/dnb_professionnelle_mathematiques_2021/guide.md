# DNB Professionnelle — Mathématiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6e9174124d409814f5fd95817a57e29827554f84#diff-93b5b6ee63de5558da2f1e92543fc70bbd24fdfa32388723d0c8e1162703f8da) |

## Présentation du sujet

Cette épreuve de deux heures est notée sur 100 points. La calculatrice en mode examen actif ou sans mémoire de type collège est autorisée. Les deux annexes sont à rendre avec la copie. Le sujet invite à laisser une trace de la recherche lorsque la réponse reste incomplète.

Le QCM mobilise les aires, les équations, la lecture d’un diagramme en bâtons et les vues de solides. L’exercice de géométrie demande d’enchaîner trois calculs. Les tarifs d’escalade et les licenciés de surf font travailler le passage d’un graphique à un calcul. Le dernier exercice fait lire puis modifier les blocs d’un programme Scratch.

L’équation du QCM, le prix de dix séances et la lecture d’un pourcentage offrent des points d’entrée rapides. Pour la géométrie, reporter au brouillon les longueurs et les codages utiles avant d’écrire les égalités. Garder quelques minutes pour tracer les traits de construction et compléter les cases des annexes.

## Exercice 1 (20 points)

L’aire d’un triangle est la moitié du produit d’une base par la hauteur correspondante. Pour résoudre une équation, on peut effectuer la même opération sur ses deux membres. Un diagramme en bâtons associe chaque catégorie à un effectif lu sur l’axe vertical.

### Q1

> [!INDICATION]
> Repérer l’angle droit et les longueurs des deux côtés qui le forment.

#### Solution

Le triangle est rectangle en $A$. Avec $[AB]$ comme base, $[AC]$ est la hauteur, car les deux segments sont perpendiculaires. On applique la formule de l’aire d’un triangle.

$$
\mathcal A_{ABC} = \frac{AB \times AC}{2}
$$

$$
\boxed{\frac{4 \times 3}{2} = 6}
$$

> [!PIEGE]
> Sur la figure, la longueur 5 est celle de l’hypoténuse. Si on la prenait comme base, il faudrait connaître la hauteur perpendiculaire à cette base.

### Q2

> [!INDICATION]
> Chercher quelle opération permet d’isoler $x$ tout en conservant l’égalité.

#### Solution

L’inconnue $x$ est divisée par 25. On multiplie donc les deux membres par 25 pour isoler $x$.

$$
\begin{aligned}
25 \times \frac{x}{25} &= 25 \times 5 \\
x &= 125
\end{aligned}
$$

**Cocher 125.**

### Q3

> [!INDICATION]
> Partir de la pointure demandée sur l’axe horizontal, puis suivre la barre correspondante jusqu’à son sommet.

#### Solution

La barre placée au-dessus de la pointure 40 atteint le milieu de l’intervalle compris entre les graduations 16 et 18. On lit donc **17 personnes** sur l’axe vertical.

### Q4

> [!INDICATION]
> Isoler d’abord le carré du rayon, puis utiliser l’opération qui permet de retrouver une longueur à partir de son carré.

#### Solution

Dans la formule $A = \pi R^2$, le carré du rayon est multiplié par $\pi$. Après division par $\pi$, il reste

$$
R^2 = \frac{A}{\pi}
$$

Le rayon est positif ou nul. Il est donc égal à la racine carrée du quotient.

$$
\boxed{R = \sqrt{\frac{A}{\pi}}}
$$

> [!PIEGE]
> La barre du radical couvre tout le quotient. Dans le deuxième choix du QCM, elle couvre seulement $A$.

### Q5

> [!INDICATION]
> Imaginer chaque solide vu droit devant. Comparer son contour à chacune des vues du tableau.

#### Solution

La face avant du solide 3 est triangulaire. Le cylindre 5 vu de face donne un rectangle dont la largeur est le diamètre du cylindre et dont la hauteur est celle du cylindre. Le solide 6 montre une face carrée. Le profil du solide 4 a un petit côté supérieur parallèle à sa base et un côté oblique.

| Vue de face, de gauche à droite | Triangle | Rectangle | Carré | Trapèze |
| --- | --- | --- | --- | --- |
| Numéro du solide | **3** | **5** | **6** | **4** |

## Exercice 2 (22 points)

Dans un triangle isocèle, la hauteur issue du sommet principal coupe la base en son milieu. Dans un triangle rectangle, l’hypoténuse est le côté opposé à l’angle droit. Avant de choisir un théorème, relever les angles droits, les égalités de longueurs et les parallèles indiqués par le schéma.

### Q1

> [!INDICATION]
> Dans le triangle $ABC$, repérer les deux côtés portant le même codage.

> [!INDICATION]
> Utiliser la propriété de la hauteur issue du sommet principal d’un triangle isocèle. Quel rôle joue $[BO]$ ici ?

#### Solution

Les deux traits sur $[AB]$ et $[BC]$ indiquent que ces segments ont la même longueur. Le triangle $ABC$ est donc isocèle en $B$. L’angle droit en $O$ montre que $[BO]$ est la hauteur issue de $B$. Elle coupe $[AC]$ en son milieu. On prend donc la moitié de $1{,}96$.

$$
AO = \frac{AC}{2}
$$

$$
\boxed{AO = 0{,}98}
$$

### Q2

> [!INDICATION]
> Choisir le triangle rectangle qui contient $[AB]$ et repérer son hypoténuse. Quelles longueurs connaît-on dans ce triangle ?

#### Solution

Le triangle $AOB$ est rectangle en $O$ et a pour hypoténuse $[AB]$. On connaît $AO$ par la Q1 et $OB$ par le schéma. Le théorème de Pythagore permet de calculer le carré de $AB$.

$$
\begin{aligned}
AB^2 &= AO^2 + OB^2 \\
AB^2 &= 0{,}98^2 + 0{,}40^2 \\
AB^2 &= 1{,}1204
\end{aligned}
$$

La longueur $AB$ vaut $\sqrt{1{,}1204}$. Dans $1{,}058489\ldots$, le chiffre des millièmes est 8. On augmente donc d’une unité le chiffre des centièmes.

$$
\boxed{AB \approx 1{,}06\ \text{au centième}}
$$

### Q3

> [!INDICATION]
> Repérer les deux triangles qui ont pour sommet commun $O$ et dont deux côtés sont parallèles.

> [!INDICATION]
> Faire correspondre $[AB]$ à $[EF]$. Quel autre couple de côtés correspondants permet de calculer le rapport d’agrandissement ?

#### Solution

Les points $O$, $A$, $E$ sont alignés dans cet ordre. Il en va de même pour $O$, $B$, $F$. De plus, les droites $(AB)$ et $(EF)$ sont parallèles. On applique le théorème de Thalès aux triangles $OAB$ et $OEF$.

$$
\frac{EF}{AB} = \frac{OF}{OB}
$$

Le rapport d’agrandissement du petit triangle au grand est donné par les deux longueurs portées sur la verticale.

$$
\frac{OF}{OB} = \frac{0{,}60}{0{,}40}
$$

Ce rapport vaut $1{,}5$. On le multiplie par la valeur exacte de $AB$.

$$
EF = 1{,}5 \times \sqrt{1{,}1204}
$$

$$
\boxed{EF \approx 1{,}59}
$$

> [!METHODE]
> Garder l’expression exacte de la longueur intermédiaire jusqu’à la fin du calcul. Vérifier le sens du rapport en lisant la figure. Un agrandissement a un rapport supérieur à 1 ; une réduction, un rapport inférieur à 1.

## Exercice 3 (24 points)

Avec une part fixe de $b$ euros et un prix de $a$ euros par séance, le prix de $x$ séances s’écrit $ax+b$. Sur le graphique, $b$ se lit à l’ordonnée correspondant à zéro séance. Un tarif constant est représenté par une droite horizontale.

### Q1

> [!INDICATION]
> Déterminer comment le prix du tarif B évolue quand on ajoute une séance, puis chercher la droite qui se comporte de la même façon.

#### Solution

Chaque nouvelle entrée augmente le prix de 8 €. La droite du tarif B monte donc quand le nombre de séances augmente. Sur l’annexe 2, c’est **la droite 1**. Elle part de 16 € sur l’axe des ordonnées, ce qui correspond à la location du matériel.

### Q2

> [!INDICATION]
> Calculer le prix des entrées, puis ajouter le prix de la location annuelle.

#### Solution

Les dix entrées représentent dix fois le prix d’une entrée. On ajoute une seule fois les 16 € de location pour l’année.

$$
\boxed{10 \times 8 + 16 = 96\ \text{euros}}
$$

### Q3

> [!INDICATION]
> Dans les trois relations proposées, identifier le coefficient du nombre d’entrées et le terme qui représente le coût fixe.

#### Solution

Les $x$ entrées coûtent $8x$ euros. En ajoutant la part fixe de 16 €, on obtient **la relation b)**.

$$
\boxed{y = 8x + 16}
$$

### Q4

> [!INDICATION]
> Repérer l’endroit où les deux droites donnent la même ordonnée pour une même abscisse.

> [!INDICATION]
> À partir du croisement, quel trait faut-il tracer pour lire le nombre de séances sur l’axe horizontal ?

#### Solution

Sur l’annexe 2, suivre l’horizontale de prix 320 € jusqu’au croisement avec la droite 1. Marquer ce point et tracer à la règle la verticale qui le relie à l’axe du nombre de séances. Elle atteint l’axe au troisième petit carreau après 35. Laisser ce trait apparent.

**Les deux tarifs sont égaux pour 38 séances.**

On peut vérifier la lecture en égalant le prix du tarif B au prix annuel du tarif A.

$$
\begin{aligned}
8x + 16 &= 320 \\
8x &= 304 \\
x &= 38
\end{aligned}
$$

### Q5

> [!INDICATION]
> Pour un même nombre de séances, la droite la plus basse donne le prix le plus faible. Faire la comparaison de chaque côté de l’intersection.

#### Solution

Avant le croisement, la droite 1 du tarif B se trouve sous la droite 2 du tarif A. Après le croisement, la droite 2 se trouve sous la droite 1. Les séances se comptent en nombres entiers.

| Nombre de séances | Tarif le plus avantageux |
| --- | --- |
| Jusqu’à 37 | **Tarif B** |
| 38 | **Tarifs égaux, à 320 €** |
| À partir de 39 | **Tarif A** |

On peut contrôler le changement avec les deux nombres entiers voisins de 38. Le tarif B coûte 312 € à 37 séances, puis 328 € à 39 séances. Le tarif A vaut 320 € dans les deux cas.

## Exercice 4 (20 points)

Dans un diagramme circulaire, la taille d’un secteur est proportionnelle à la part qu’il représente. Le disque entier représente 100 % de l’effectif et un demi-disque en représente 50 %. Prendre $p\,\%$ d’un effectif revient à multiplier cet effectif par $\frac{p}{100}$.

### Q1

> [!INDICATION]
> Repérer la légende qui correspond à la fois au sexe et à la tranche d’âge demandés.

#### Solution

Le secteur des garçons de moins de 12 ans, en haut à droite du diagramme, est légendé **13 %**. Ce pourcentage porte sur l’ensemble des licenciés.

### Q2

> [!INDICATION]
> Écrire le pourcentage trouvé à la Q1 sous forme de fraction de dénominateur 100. Sur quel effectif faut-il l’appliquer ?

#### Solution

L’effectif des garçons licenciés de moins de 12 ans s’obtient en prenant 13 centièmes du total de 17 700 licenciés.

$$
\boxed{17\,700 \times \frac{13}{100} = 2\,301}
$$

### Q3

> [!INDICATION]
> Utiliser les cinq pourcentages indiqués et la part que représente le disque entier.

#### Solution

On calcule la somme des pourcentages écrits sur le diagramme.

$$
9\,\% + 13\,\% + 15\,\% + 23\,\% + 29\,\% = 89\,\%
$$

Le secteur des femmes adultes représente le complément à 100 %.

$$
\boxed{100\,\% - 89\,\% = 11\,\%}
$$

### Q4

> [!INDICATION]
> Suivre les quatre secteurs des jeunes autour du disque. Imaginer un diamètre pour comparer leur étendue à celle d’un demi-disque.

#### Solution

Les quatre secteurs des jeunes se suivent. Si on prolonge en diamètre le rayon séparant les femmes adultes des filles de 12 à 18 ans, l’autre extrémité du diamètre tombe dans le secteur des garçons de 12 à 18 ans. Le groupe des jeunes occupe donc plus d’un demi-disque.

**L’affirmation est exacte.**

### Q5

> [!INDICATION]
> Additionner les parts des quatre groupes de moins de 18 ans et comparer la somme à la part d’un demi-disque.

#### Solution

On réunit les deux tranches d’âge des filles et les deux tranches d’âge des garçons.

$$
9\,\% + 15\,\% + 13\,\% + 23\,\% = 60\,\%
$$

Ce total dépasse 50 %. **Les moins de 18 ans sont donc majoritaires parmi les licenciés.**

## Exercice 5 (14 points)

Dans Scratch, une boucle « répéter » exécute les blocs qu’elle contient autant de fois que le nombre indiqué. Lorsque les deux bornes d’un tirage aléatoire sont des entiers, le bloc peut renvoyer chacun des entiers compris entre ces bornes, extrémités incluses.

### Q1

> [!INDICATION]
> Dans le script initial, chercher la ligne qui donne une valeur à la variable « vitesse » et lire les deux bornes du tirage.

#### Solution

Le bloc « vitesse » tire un entier à chaque passage dans la boucle. D’après ses bornes et l’unité donnée dans l’énoncé, **la vitesse de lancement est comprise entre 32 et 170 km/h, bornes incluses.**

### Q2

> [!INDICATION]
> Repérer le bloc qui fixe le nombre de passages dans la boucle et celui qui marque la pause après un lancer.

> [!INDICATION]
> Pour régler l’intervalle demandé, chercher le tirage associé à « anglehorizontal ». Placer la borne inférieure en premier.

#### Solution

On inscrit **5** dans le bloc de répétition, **−5** et **20** dans le tirage de l’angle horizontal, puis **4** dans le bloc d’attente. Les blocs de l’annexe 2 se lisent ainsi.

```text
quand le drapeau vert est cliqué
répéter 5 fois
    mettre vitesse à (nombre aléatoire entre 32 et 170)
    mettre anglehorizontal à (nombre aléatoire entre -5 et 20)
    mettre anglevertical à (nombre aléatoire entre 0 et 20)
    lancer la balle
    attendre 4 secondes
```

Chaque passage dans la boucle tire les trois paramètres, lance une balle et marque une pause de quatre secondes. Les cinq passages produisent donc cinq lancers.

## Bilan

- **Longueurs.** À l’exercice 2, identifier les triangles à partir des codages de la figure. Écrire les noms des côtés dans les formules avant de remplacer leurs longueurs par des nombres.
- **Tarifs.** Dans une comparaison de prix, distinguer le seuil où les deux coûts sont égaux et la première séance pour laquelle l’abonnement devient moins cher.
- **Pourcentages.** Un secteur se lit comme une part du total. Pour retrouver un effectif, appliquer la fraction à l’effectif total. Pour remplacer un pourcentage absent de la légende, raisonner sur les 100 % du disque.
- **Programmation.** Pour vérifier une boucle, suivre un passage du début à la fin et repérer à quel moment chaque variable est fixée. Compter ensuite le nombre de passages.
