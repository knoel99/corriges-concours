# DNB Générale — Mathématiques — Amérique du Nord 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7e495f9701156005f029c2ac64323fa5d45b1412#diff-863ea24ef331607a750b28d6d344313db11d3390ab2355a7f7acbff97bd8a0b7) |

## Présentation du sujet

L’épreuve dure deux heures et propose huit exercices sur 100 points, avec calculatrice autorisée. Les deux premiers portent sur la géométrie, le calcul et les probabilités. Les exercices 3 à 6 mobilisent diagramme, tableur, Scratch, transformations du plan et lecture de courbe. Les deux derniers portent sur le dénombrement, les volumes et les statistiques.

Les lectures directes et les images de figures de l’exercice 5 se traitent rapidement. Réservez du temps au labyrinthe, où la longueur d’un trajet doit être accompagnée d’une preuve de minimalité. Quand une recherche reste inachevée, écrivez les étapes obtenues, comme le prévoit la consigne. L’exercice 5 demande uniquement les réponses.

Les repères Q1 à Q27 suivent l’ordre du sujet. Les solutions indiquent la numérotation d’origine.

## Exercice 1 (14 points)

La réciproque du théorème de Pythagore permet de prouver qu’un triangle est rectangle à partir de ses côtés. Dans un triangle rectangle, les rapports trigonométriques relient ensuite les angles aigus aux longueurs. Le théorème de Thalès fournit une condition que doivent vérifier les longueurs en cas de parallélisme.

### Q1

> [!INDICATION]
> Repérez le côté le plus long. Comparez son carré à la somme des carrés des deux autres côtés.

#### Solution

**1)** Le segment $[AF]$ est le plus long côté du triangle $AEF$. Pour appliquer la réciproque de Pythagore, on compare le carré de sa longueur à la somme des deux autres carrés. En centimètres, $8^2+6^2$ et $10^2$ valent tous deux 100, donc

$$
AE^2+EF^2=AF^2
$$

L’angle opposé à $[AF]$ est donc droit. **Le triangle $AEF$ est rectangle en $E$.**

### Q2

> [!INDICATION]
> Identifiez l’hypoténuse et le côté adjacent à l’angle demandé. Quel rapport trigonométrique utilise ces deux côtés ?

#### Solution

**2)** Pour l’angle $\widehat{EAF}$, le côté adjacent est $[AE]$ et l’hypoténuse est $[AF]$. Le cosinus est le quotient de leurs longueurs.

$$
\cos\widehat{EAF}=\frac{AE}{AF}
$$

Le quotient vaut $8/10$. La touche inverse du cosinus de la calculatrice, réglée en degrés, donne environ $36{,}87^\circ$. On arrondit à l’entier le plus proche.

$$
\boxed{\widehat{EAF}\approx 37^\circ}
$$

### Q3

> [!INDICATION]
> Si les droites étaient parallèles, quels rapports le théorème de Thalès rendrait-il égaux ?

> [!INDICATION]
> Comparez les rapports des longueurs mesurées à partir de $A$, en plaçant le même triangle au numérateur dans les deux rapports.

#### Solution

**3)** Les points E et F appartiennent respectivement aux segments $[AR]$ et $[AT]$. En supposant $(EF)$ et $(RT)$ parallèles, le théorème de Thalès donnerait

$$
\frac{AE}{AR}=\frac{AF}{AT}
$$

La première fraction, $8/12$, se simplifie en $2/3$. La seconde, $10/14$, se simplifie en $5/7$.

Les produits en croix valent 14 pour $2\times7$ et 15 pour $3\times5$. Les rapports sont différents, donc **les droites $(EF)$ et $(RT)$ ne sont pas parallèles**.

> [!METHODE]
> Un dessin à main levée sert à repérer les alignements. Pour décider d’un parallélisme, vérifiez la condition de Thalès avec les longueurs données.

## Exercice 2 (17 points)

Une identité annoncée pour tout nombre se prouve par un calcul littéral. Un seul contre-exemple suffit à la réfuter.

### Q4

> [!INDICATION]
> Cherchez un dénominateur commun à 5 et 2. Calculez séparément le membre de gauche et le quotient proposé à droite.

#### Solution

**1)** Pour passer au dénominateur 10, on multiplie le numérateur et le dénominateur de $3/5$ par 2, et ceux de $1/2$ par 5. On additionne les deux nouveaux numérateurs en gardant le dénominateur commun.

$$
\frac{3}{5}+\frac{1}{2}=\frac{6+5}{10}
$$

La somme vaut $11/10$. Le quotient proposé, $\frac{3+1}{5+2}$, vaut $4/7$. La somme dépasse 1 et le quotient est inférieur à 1. **L’affirmation 1 est fausse.**

### Q5

> [!INDICATION]
> Remplacez $x$ par le nombre demandé. Écrivez-le entre parenthèses pour effectuer correctement le produit.

#### Solution

**2)** Calculer une image revient à substituer le nombre donné à la variable. Pour $f(x)=5-3x$, on obtient

$$
f(-1)=5-3\times(-1)
$$

$$
f(-1)=5+3
$$

L’image de $-1$ est **8**, et non $-2$ comme l’annonce l’affirmation. **L’affirmation 2 est fausse.**

### Q6

> [!INDICATION]
> Dans chacune des expériences, listez les issues favorables et comptez toutes les issues possibles.

> [!INDICATION]
> Comparez les deux probabilités une fois les fractions ramenées à un dénominateur commun.

#### Solution

**3)** Un nombre premier a exactement deux diviseurs positifs, 1 et lui-même. Les nombres premiers proposés sont 2, 3, 5, 7 et 11. Comme les 11 nombres sont équiprobables, la probabilité de choisir un nombre premier est

$$
P_1=\frac{5}{11}
$$

Le dé équilibré a six faces équiprobables, dont trois paires (2, 4 et 6). La probabilité correspondante est

$$
P_2=\frac{3}{6}
$$

Au dénominateur 22, on obtient $P_1=10/22$ et $P_2=11/22$. Choisir un nombre premier est donc moins probable qu’obtenir une face paire. **L’affirmation 3 est fausse.**

> [!PIEGE]
> Les deux expériences ont des nombres d’issues différents. La comparaison porte sur les probabilités calculées à partir de chaque effectif total.

### Q7

> [!INDICATION]
> Cherchez une identité remarquable qui transforme une soustraction en produit.

> [!INDICATION]
> Repérez les deux carrés dans le membre de gauche.

#### Solution

**4)** On utilise l’identité de la différence de deux carrés.

$$
a^2-b^2=(a-b)(a+b)
$$

On choisit $a=2x+1$ et $b=2$. Pour tout nombre $x$, on obtient

$$
(2x+1)^2-4=\bigl((2x+1)-2\bigr)\bigl((2x+1)+2\bigr)
$$

$$
(2x+1)^2-4=(2x-1)(2x+3)
$$

On retrouve le produit de l’énoncé en changeant l’ordre des facteurs. **L’affirmation 4 est vraie.**

## Exercice 3 (12 points)

Le diagramme donne des quantités par habitant. Dans le tableur, le passage à la quantité totale demande de multiplier par le nombre d’habitants et de convertir le résultat dans l’unité de la colonne D.

### Q8

> [!INDICATION]
> Déterminez ce que vaut une petite graduation verticale, puis repérez le haut de la barre du pays D.

#### Solution

**1)** Deux graduations principales distantes de 100 kg délimitent cinq intervalles de 20 kg. La barre du pays D monte un peu sous 140 kg, soit **environ 135 kg par habitant**.

### Q9

> [!INDICATION]
> Quel pays sert de référence dans l’expression « un cinquième du gaspillage » ? Calculez un cinquième de la valeur lue pour ce pays.

#### Solution

**2)** Pour le pays A, on lit environ 540 kg par habitant. Pour le pays F, on lit environ 110 kg par habitant. On calcule le cinquième de la valeur du pays A.

$$
\frac{540\ \mathrm{kg}}{5}=108\ \mathrm{kg}
$$

Le résultat est proche de 110 kg à la précision du diagramme. **Le gaspillage par habitant du pays F représente bien environ un cinquième de celui du pays A.**

### Q10

> [!INDICATION]
> Repérez la ligne du pays X et la colonne qui indique le total. Lisez aussi l’unité dans l’en-tête de la colonne.

#### Solution

**3 a)** Dans la ligne du pays X, le total est renseigné en D2. Les habitants de ce pays ont gaspillé **3 760 500 tonnes** de nourriture en 2010.

### Q11

> [!INDICATION]
> Écrivez les unités de B2 et C2, puis déterminez comment obtenir un total en kilogrammes.

> [!INDICATION]
> Convertissez ensuite ce total en tonnes. Quel facteur reste-t-il lorsqu’on combine les deux conversions ?

#### Solution

**3 b)** B2 donne les kilogrammes gaspillés par personne et C2 le nombre de millions d’habitants. On multiplie C2 par 1 000 000 pour obtenir le nombre d’habitants, puis par B2 pour obtenir le total en kilogrammes. La conversion en tonnes divise le résultat par 1 000. Le facteur associé aux deux conversions se simplifie.

$$
\frac{1\,000\,000}{1\,000}=1\,000
$$

La formule est **la proposition 3**, `=B2*C2*1000`. En l’étirant vers la ligne suivante, le tableur remplace B2 et C2 par B3 et C3.

## Exercice 4 (10 points)

Dans le repère, l’abscisse commande la position horizontale et l’ordonnée la position verticale. Un appui bref sur une flèche déplace le lutin d’un pas de 30 unités dans la direction correspondante.

### Q12

> [!INDICATION]
> Cherchez le bloc qui place le lutin au point de départ lorsque le drapeau est cliqué. Quelles valeurs faut-il réutiliser après un contact avec un mur ?

#### Solution

**1)** Le bloc qui suit le clic sur le drapeau donne l’abscisse et l’ordonnée du départ, respectivement $-180$ et $-120$. Le retour au départ reprend ces valeurs dans le même ordre.

```text
aller à x: (-180) y: (-120)
```

### Q13

> [!INDICATION]
> Tracez un trajet en comptant les pas horizontaux et verticaux. Repérez les murs qu’il faut contourner.

> [!INDICATION]
> Cherchez quelles ordonnées sont imposées successivement par ces passages. Additionnez les variations verticales nécessaires, puis calculez séparément le déplacement horizontal minimal.

#### Solution

**2)** La sortie est en $(210\,;\,-120)$. Pour aller vers la sortie depuis l’abscisse $-180$, il faut au moins 13 pas horizontaux. En effet, parcourir l’écart d’abscisses par pas de 30 donne

$$
\frac{210-(-180)}{30}=13
$$

Le dessin impose aussi trois passages à des hauteurs différentes.

- Depuis la zone de départ, on franchit la colonne d’abscisse $-150$ à l’ordonnée $-30$. Le mur vertical bloque le passage plus bas et le mur horizontal à l’ordonnée 0 empêche de le contourner par le haut depuis cette zone.
- On contourne ensuite le pied du mur d’abscisse $-90$ en passant à l’ordonnée $-120$.
- À l’abscisse $-30$, le passage entre les deux portions de mur se trouve à l’ordonnée 0.

Depuis l’ordonnée de départ $-120$, il faut donc monter d’au moins 3 pas, descendre d’au moins 3, puis remonter d’au moins 4. Pour atteindre enfin l’ordonnée $-120$ de la sortie, il faut redescendre d’au moins 4 pas. Cela impose au moins 14 pas verticaux.

Le trajet ci-dessous atteint les deux minima.

| Direction | Nombre de pas | Point atteint |
|---|---:|---|
| Haut | 3 | $(-180\,;\,-30)$ |
| Droite | 2 | $(-120\,;\,-30)$ |
| Bas | 3 | $(-120\,;\,-120)$ |
| Droite | 2 | $(-60\,;\,-120)$ |
| Haut | 4 | $(-60\,;\,0)$ |
| Droite | 8 | $(180\,;\,0)$ |
| Bas | 4 | $(180\,;\,-120)$ |
| Droite | 1 | $(210\,;\,-120)$ |

$$
d_{\min}=(13+14)\times30\ \text{unités}
$$

$$
\boxed{d_{\min}=810\ \text{unités}}
$$

### Q14

> [!INDICATION]
> Mettez à jour les coordonnées après chaque flèche et placez le point obtenu sur le plan. Suivez ensuite la branche du programme correspondant à la couleur sous le lutin.

#### Solution

**3)** Au clic sur le drapeau, le lutin rejoint le point $(-180\,;\,-120)$. L’appui sur la flèche haut ajoute 30 à l’ordonnée. Le lutin atteint $(-180\,;\,-90)$, un point libre. L’appui sur la flèche droite ajoute ensuite 30 à l’abscisse. Le point $(-150\,;\,-90)$ est sur le mur.

Chaque script de flèche comporte une attente de 0,1 s après le déplacement. La boucle principale détecte le noir au second emplacement. **Le lutin dit « perdu » pendant 2 secondes, puis retourne au point $(-180\,;\,-120)$.**

## Exercice 5 (10 points)

Une symétrie centrale est un demi-tour. Les points d’un axe de symétrie restent fixes. Une translation applique le même déplacement à chaque point.

### Q15

> [!INDICATION]
> Pour chaque sommet du quadrilatère, cherchez son point opposé de l’autre côté du centre. Quel est le point fixe ?

#### Solution

**1)** Les sommets opposés sont C et F, D et A, E et B. Le centre O est fixe. Dans l’ordre des sommets de $CDEO$, on obtient **le quadrilatère $FABO$, proposition 1**.

### Q16

> [!INDICATION]
> Imaginez un pli suivant la droite $(CF)$ et superposez les deux moitiés de l’hexagone. Transformez les deux extrémités du segment.

#### Solution

**2)** L’axe $(CF)$ passe par O, qui reste fixe. Le sommet A se superpose à E de l’autre côté de l’axe. L’image de $[AO]$ est **le segment $[EO]$**.

### Q17

> [!INDICATION]
> Déterminez le sens et le nombre de sommets franchis en passant du secteur $OAB$ au secteur $OCD$. Gardez le même déplacement angulaire pour le triangle demandé.

#### Solution

**3)** Pour amener le secteur $OAB$ sur le secteur $OCD$, on décale les sommets de deux positions dans le sens horaire. B a pour image D, C a pour image E et O reste fixe. L’image de $BOC$ est **le triangle $DOE$**.

### Q18

> [!INDICATION]
> Comparez les centres des hexagones 2 et 12. Décomposez le déplacement en passages d’un hexagone au suivant, puis reproduisez-le à partir de 14.

#### Solution

**4)** Du centre de 2 au centre de 12, on peut descendre vers 7, puis rejoindre le centre de 12 en diagonale vers le bas à gauche. Depuis 14, les mêmes déplacements conduisent à 20 puis à 19. L’image de l’hexagone 14 est **l’hexagone 19**.

## Exercice 6 (12 points)

Les deux parties sont indépendantes.

### Partie A — Absorption du principe actif d’un médicament

Le temps se lit sur l’axe horizontal, en heures. La quantité de principe actif par litre se lit sur l’axe vertical, en mg/L.

### Q19

> [!INDICATION]
> Convertissez trente minutes en heures. À partir de cette abscisse, rejoignez la courbe verticalement, puis l’axe des ordonnées horizontalement.

#### Solution

**a)** Une heure compte 60 minutes. Trente minutes correspondent à une demi-heure.

$$
30\ \mathrm{min}=0{,}5\ \mathrm{h}
$$

La verticale d’abscisse $0{,}5$ coupe la courbe près de l’horizontale de 10 mg/L. **La quantité demandée est d’environ 10 mg/L.**

### Q20

> [!INDICATION]
> Repérez le point le plus haut de la courbe. Quel axe donne le temps correspondant ?

#### Solution

**b)** La courbe monte jusqu’à un sommet, puis redescend. En projetant ce sommet sur l’axe horizontal, on lit une abscisse proche de 2. La quantité est donc la plus élevée **environ 2 h après la prise**.

### Partie B — Comparaison de masses d’alcool dans deux boissons

### Q21

> [!INDICATION]
> Vérifiez dans la formule l’unité du volume $V$. Convertissez chacune des données qui en a besoin.

> [!INDICATION]
> Pour obtenir $d$, divisez le nombre exprimé en pourcentage par 100. Calculez ensuite les deux masses en grammes.

#### Solution

Le volume doit être en centilitres. Comme un centilitre correspond à 10 millilitres, on a

$$
125\ \mathrm{mL}=12{,}5\ \mathrm{cL}
$$

Les degrés de 5 % et 12 % correspondent respectivement à $d_1=0{,}05$ et $d_2=0{,}12$. On applique la formule de l’énoncé.

$$
m=V\times d\times7{,}9
$$

Pour la boisson ①, le calcul donne

$$
m_1=33\times0{,}05\times7{,}9\ \mathrm{g}
$$

$$
m_1=13{,}035\ \mathrm{g}
$$

Pour la boisson ②, on obtient

$$
m_2=12{,}5\times0{,}12\times7{,}9\ \mathrm{g}
$$

$$
m_2=11{,}85\ \mathrm{g}
$$

**La boisson ① contient davantage d’alcool en masse** puisque $13{,}035>11{,}85$.

> [!METHODE]
> Pour comparer les deux masses, on peut aussi comparer les produits $V\times d$ après conversion des volumes. La multiplication de chacun par le même facteur positif, 7,9, conserve leur ordre.

## Exercice 7 (15 points)

Une couche carrée de $n$ rangées de $n$ boulets contient $n^2$ boulets. Ce comptage inclut ceux qui sont cachés sur le dessin en perspective.

### Q22

> [!INDICATION]
> Comptez les rangées de la couche du bas et les boulets de chaque rangée. Ajoutez la couche du sommet.

#### Solution

**1)** La base a deux rangées de deux boulets, soit quatre boulets. Le sommet compte un boulet, d’où **5 boulets** au total.

### Q23

> [!INDICATION]
> Identifiez la taille du côté de chaque couche carrée, puis additionnez les effectifs des couches.

#### Solution

**2)** Le sommet est formé d’un boulet. Sous lui, la couche intermédiaire est un carré de deux boulets de côté. La base est un carré de trois boulets de côté, soit trois rangées de trois boulets.

$$
1^2+2^2+3^2=14
$$

L’empilement contient **14 boulets**.

### Q24

> [!INDICATION]
> Partez des couches déjà comptées et ajoutez les couches suivantes une à une. Arrêtez-vous lorsque vous atteignez le total demandé.

#### Solution

**3)** Ajouter une couche sous l’empilement à trois niveaux revient à ajouter un carré de quatre boulets de côté.

$$
14+4^2=30
$$

Avec une couche de cinq boulets de côté, le total devient

$$
30+5^2=55
$$

Les 55 boulets remplissent donc exactement **5 niveaux**.

### Q25

> [!INDICATION]
> Repérez l’unité de volume associée à la masse volumique. Exprimez le rayon dans l’unité de longueur correspondante.

> [!INDICATION]
> Calculez le volume d’un boulet, puis utilisez la masse volumique et le nombre de boulets pour obtenir la masse totale. Arrondissez à la fin.

#### Solution

**4)** Une masse volumique exprimée en kilogrammes par mètre cube s’applique à un volume exprimé en mètres cubes pour donner une masse en kilogrammes. On convertit d’abord le rayon.

$$
6\ \mathrm{cm}=0{,}06\ \mathrm{m}
$$

Le volume $V$ d’un boulet de rayon $r$ est

$$
V=\frac{4}{3}\pi r^3
$$

La masse volumique est $\rho=7\,300\ \mathrm{kg}/\mathrm{m^3}$. La masse $M$ de l’empilement à trois niveaux, qui contient 14 boulets, vérifie

$$
M=14\rho V
$$

En conservant la valeur exacte du volume pendant le calcul, on obtient

$$
M=14\times7\,300\times\frac{4}{3}\pi(0{,}06)^3\ \mathrm{kg}
$$

$$
M\approx 92{,}47\ \mathrm{kg}
$$

**L’empilement pèse 92 kg au kilogramme près.**

## Exercice 8 (10 points)

L’étendue est la différence entre la plus grande et la plus petite note. Pour un effectif de huit, la médiane peut se calculer en faisant la moyenne des notes de rangs 4 et 5 après rangement dans l’ordre croissant.

### Q26

> [!INDICATION]
> Cherchez une note connue qui, associée à 16, permet de donner une borne inférieure de l’étendue.

#### Solution

**1)** La série contient déjà une note de 6. Si elle contenait aussi 16, sa plus petite note serait inférieure ou égale à 6 et sa plus grande note serait supérieure ou égale à 16. Son étendue serait donc au moins de 10.

$$
16-6=10
$$

Ce minimum dépasse l’étendue annoncée de 9. **La note 16 est impossible.**

### Q27

> [!INDICATION]
> Les notes proposées doivent respecter toutes les informations de l’énoncé. Cherchez une condition qu’elles pourraient contredire.

> [!INDICATION]
> Insérez les deux notes proposées dans la liste rangée, puis calculez la médiane à partir des deux notes centrales.

#### Solution

**2)** On range les huit notes obtenues avec la proposition.

| Rang | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Note | 6 | 7,5 | 10 | 12,5 | 13 | 13,5 | 14,5 | 15 |

Les notes de rangs 4 et 5 valent 12,5 et 13. Leur moyenne serait la médiane.

$$
\frac{12{,}5+13}{2}=12{,}75
$$

Comme l’énoncé donne une médiane de 12, **les deux notes proposées ensemble sont impossibles**.

> [!METHODE]
> Avec la proposition, l’étendue vaut bien 9 et la somme des notes vaut 92, ce qui donne une moyenne de 11,5. Six notes sur huit sont au moins égales à 10, soit 75 %. Une seule condition contredite, ici la médiane, suffit à écarter la proposition.

## Bilan

- En géométrie, séparez la preuve de l’angle droit du calcul d’un angle. Pour tester un parallélisme, associez les côtés homologues avant de comparer les quotients.
- Dans une lecture graphique, repérez l’unité et la valeur d’un intervalle entre deux graduations. Dans un tableur, vérifiez l’unité du résultat en suivant les conversions à partir de chaque colonne.
- Une preuve de minimum combine un trajet réalisable et une borne valable pour tous les trajets autorisés. Dans un quadrillage, on peut compter séparément les pas horizontaux et les pas verticaux.
- Pour une médiane, commencez par ranger les valeurs. Si une proposition doit respecter plusieurs contraintes, testez la plus discriminante dès qu’elle est identifiable.
