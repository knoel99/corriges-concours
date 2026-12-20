# DNB Générale — Mathématiques (septembre) — Métropole — La Réunion 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8283ef8723e4f82d553a8872983b4506c374eb36#diff-7cf7a101c3f8c46201ea3571b38d34d69b68547cb6ce24af7ee1aae7ebee92d9) |

## Présentation du sujet

L’épreuve dure deux heures et vaut 100 points. Elle comporte cinq exercices indépendants. La calculatrice en mode examen et la calculatrice de type collège sans mémoire sont autorisées.

Le QCM mobilise les statistiques, les probabilités, les facteurs premiers, les volumes et les homothéties. Le deuxième exercice transforme un programme de calcul en expression algébrique. Les deux exercices suivants enchaînent des calculs de géométrie et de coût, puis comparent des tarifs à l’aide d’un tableau, de fonctions et d’un graphique. Le dernier exercice relie les angles d’un triangle aux rotations d’un lutin dans Scratch.

Le QCM et les essais numériques du programme de calcul peuvent se traiter rapidement. Prévoir davantage de temps pour le portique, où la géométrie sert à choisir le bois, et pour l’exercice sur les tarifs. La feuille contenant le tableau à compléter et le graphique à tracer est à rendre avec la copie.

## Exercice 1 (20 points)

Une seule réponse est exacte par question. Sur la copie, il suffit de recopier la réponse choisie.

### Q1

> [!INDICATION]
> Ranger les valeurs dans l’ordre croissant. Repérer le rang de celle qui laisse autant de valeurs avant elle qu’après elle.

#### Solution

La série ordonnée est $2,\,6,\,10,\,12,\,14,\,22,\,25$. Elle contient sept valeurs. La quatrième a trois valeurs de chaque côté. **La médiane vaut 12. C’est la réponse A.**

> [!METHODE]
> Pour un effectif impair, la médiane est une valeur de la série ordonnée. Pour un effectif pair, on prend la moyenne des deux valeurs centrales.

### Q2

> [!INDICATION]
> Compter toutes les billes du sac, puis repérer l’effectif de la couleur recherchée.

#### Solution

Les billes sont indiscernables au toucher et le tirage est au hasard. Chaque bille a la même chance d’être tirée. On compte 60 cas favorables sur un total de 200 billes.

$$p(\text{jaune})=\frac{60}{50+45+45+60}$$

$$p(\text{jaune})=\boxed{0{,}3}$$

**Réponse B.**

### Q3

> [!INDICATION]
> Diviser 2020 par 2 autant de fois que possible. Chercher ensuite par quel nombre premier diviser le quotient impair.

#### Solution

Les deux premières divisions par 2 donnent 1010 puis 505. Le quotient 505 se divise par 5 et donne 101. Ce dernier nombre est premier. Il suffit de tester 2, 3, 5 et 7, car deux facteurs entiers tous deux supérieurs ou égaux à 11 auraient un produit d’au moins 121. Aucun de ces quatre nombres premiers ne divise 101.

$$2020=\boxed{2\times 2\times 5\times 101}$$

**Réponse C.**

> [!PIEGE]
> Le produit qui contient le facteur 10 donne bien 2020. Pour obtenir une décomposition en facteurs premiers, il faut aussi décomposer 10.

### Q4

> [!INDICATION]
> Le rayon est une longueur. Chercher quelle puissance du rayon donne une grandeur exprimée en unités de volume.

#### Solution

Le volume d’une boule de rayon $R$ est donné par

$$V=\boxed{\frac{4}{3}\pi R^3}$$

**Réponse C.** Les deux autres formules donnent le périmètre d’un cercle et l’aire d’un disque.

### Q5

> [!INDICATION]
> Quel nombre sert de coefficient multiplicateur pour les distances dans une homothétie de rapport négatif ?

#### Solution

Une homothétie de rapport $k$ multiplie les longueurs par $|k|$. Ici, $|-2|=2$, donc toutes les longueurs sont doublées. Le signe négatif place un point et son image de part et d’autre du centre lorsque le point est distinct du centre.

**L’homothétie agrandit les longueurs. C’est la réponse A.**

## Exercice 2 (20 points)

Le programme demande deux calculs à partir du même nombre initial. La multiplication rassemble ensuite leurs résultats. Les premiers essais préparent l’écriture d’une formule valable pour tout nombre de départ.

### Q1

> [!INDICATION]
> Écrire d’abord les deux calculs qui partent de 2. Attendre de les avoir effectués avant de multiplier.

#### Solution

L’addition donne $2+7=9$. En repartant de 2, la soustraction donne $2-7=-5$. Le produit est négatif, car ses deux facteurs sont de signes contraires. Après l’ajout de 50, on obtient

$$9\times(-5)+50=\boxed{5}$$

### Q2

> [!INDICATION]
> Repartir de $-10$ pour la soustraction. Déterminer le signe du produit des deux résultats intermédiaires.

#### Solution

En ajoutant 7 à $-10$, on obtient $-3$. En retranchant 7 à $-10$, on obtient $-17$. Le produit de deux nombres négatifs est positif.

$$(-3)\times(-17)=51$$

$$51+50=\boxed{101}$$

### Q3

> [!INDICATION]
> Tester la règle de l’élève avec un autre nombre de départ. On peut reprendre un nombre pour lequel le résultat du programme est déjà connu.

#### Solution

La règle de l’élève donne le même résultat que le programme pour le nombre 2. Vérifions ce qu’elle donne pour $-10$.

$$2\times(-10)+1=-19$$

Avec ce nombre de départ, le programme donne 101. **L’élève a tort. Le nombre $-10$ est un contre-exemple.**

> [!METHODE]
> Un seul contre-exemple suffit pour réfuter une règle annoncée comme valable pour tous les nombres.

### Q4

> [!INDICATION]
> Écrire les résultats de l’addition et de la soustraction en utilisant $x$ pour le nombre de départ.

> [!INDICATION]
> Chercher une identité remarquable pour le produit d’une somme et d’une différence qui contiennent les mêmes termes.

#### Solution

Les deux résultats intermédiaires sont $x+7$ et $x-7$. Leur produit vaut $x^2-7^2$ d’après l’identité remarquable

$$(a+b)(a-b)=a^2-b^2$$

En développant directement, les termes $-7x$ et $7x$ s’annulent. On ajoute alors 50 au produit.

$$(x+7)(x-7)+50=x^2-49+50$$

**L’expression obtenue est $x^2+1$.**

### Q5

> [!INDICATION]
> Utiliser l’expression trouvée à la question précédente pour écrire une équation.

> [!INDICATION]
> Isoler le carré et examiner quels signes peuvent avoir les nombres cherchés.

#### Solution

Les nombres cherchés vérifient

$$x^2+1=17$$

$$x^2=16$$

Le nombre 16 est le carré de 4. En soustrayant 16 et en factorisant la différence des deux carrés, on obtient

$$(x-4)(x+4)=0$$

Un produit est nul si et seulement si l’un au moins de ses facteurs est nul. **Les solutions sont donc $-4$ et $4$.** Chacun a pour carré 16 et donne bien 17 après l’ajout de 1.

## Exercice 3 (23 points)

La vue de côté sert à calculer les longueurs et les angles d’un appui. La vue d’ensemble sert à compter les pièces de bois. Les mesures du croquis sont en centimètres et les pièces vendues sont indiquées en mètres.

### Q1

> [!INDICATION]
> Quel rôle joue le segment qui relie le sommet d’un triangle isocèle au milieu de sa base ?

> [!INDICATION]
> Calculer une demi-base et appliquer le théorème de Pythagore dans l’un des triangles rectangles.

#### Solution

Le triangle $ABC$ est isocèle en $A$. Comme $H$ est le milieu de $[BC]$, la médiane $[AH]$ est perpendiculaire à la base.

Le triangle $AHC$ est donc rectangle en $H$. La longueur $HC$ est la moitié des 290 cm de la base, soit 145 cm. Le côté $AC$ de 342 cm est l’hypoténuse.

D’après le théorème de Pythagore,

$$AC^2=AH^2+HC^2$$

On isole $AH^2$ et on prend la racine carrée, puisque $AH$ est une longueur.

$$AH=\sqrt{AC^2-HC^2}$$

$$AH=\sqrt{342^2-145^2}\,\mathrm{cm}$$

La calculatrice donne environ 309,74 cm. **La hauteur du portique au centimètre près est de 310 cm.**

### Q2

> [!INDICATION]
> Repérer le petit triangle de sommet $A$, puis le grand triangle de même sommet. Quelle propriété relie leurs bases ?

> [!INDICATION]
> Dans les rapports de Thalès, associer $AN$ à la longueur du côté correspondant du grand triangle.

#### Solution

Les points M et N sont respectivement sur $[AB]$ et $[AC]$. Les droites $(MN)$ et $(BC)$ sont parallèles. Le théorème de Thalès donne

$$\frac{MN}{BC}=\frac{AN}{AC}$$

$$MN=BC\times\frac{AN}{AC}$$

$$MN=290\times\frac{165}{342}\,\mathrm{cm}$$

On trouve environ 139,91 cm. **Chaque barre de maintien mesure donc environ 140 cm.**

> [!METHODE]
> Écrire les deux fractions dans le même sens. Si le numérateur est une longueur du petit triangle, le dénominateur est la longueur correspondante du grand triangle.

### Q3

> [!INDICATION]
> Compter les pièces de chaque type sur la vue d’ensemble avant de comparer les tarifs du bois.

> [!INDICATION]
> Pour les renforts, comparer le prix de deux barres achetées séparément avec celui d’une seule barre assez longue pour les deux découpes.

#### Solution

La traverse de 384 cm tient dans une poutre de 4 m à 12,99 €. Chacun des quatre pieds de 342 cm tient dans une poutre de 3,5 m à 11,75 €. Toute poutre vendue mesure au plus 4 m. Or deux quelconques des cinq pièces (la traverse et les quatre pieds) mesurent chacune au moins 3,42 m, donc au total au moins 6,84 m : aucune poutre ne peut en porter deux. Il faut donc cinq poutres, choisies aux plus petits prix qui conviennent.

Les deux renforts demandent ensemble environ 2,80 m. Une barre de 3 m à 6,99 € suffit. Si l’on achète deux barres, même le choix de deux barres de 1,5 m revient à 7,78 €. Les barres de 1,5 m et de 2 m permettent chacune une seule découpe d’environ 140 cm. Le prix d’une barre de 3 m est donc le plus bas pour les deux renforts.

Les fixations coûtent 80 € et l’ensemble des deux balançoires coûte 50 €.

$$C_{\min}=(12{,}99+4\times 11{,}75+6{,}99+80+50)\,\text{€}$$

$$C_{\min}=\boxed{196{,}98\,\text{€}}$$

### Q4

> [!INDICATION]
> Quel pourcentage du prix de départ représente le nouveau prix après une hausse de 20 % ?

#### Solution

Une hausse de $t\,\%$ multiplie le montant initial par $1+\dfrac{t}{100}$. Ici le prix de vente représente 120 % du coût minimal.

$$P_{\text{vente}}=C_{\min}\times\left(1+\frac{20}{100}\right)$$

$$P_{\text{vente}}=236{,}376\,\text{€}$$

**Le prix de vente arrondi au centime près est de 236,38 €.**

### Q5

> [!INDICATION]
> La hauteur issue du sommet partage l’angle du triangle isocèle en deux angles égaux. Commencer par calculer l’un d’eux.

> [!INDICATION]
> Repérer le côté opposé à l’angle $\widehat{HAC}$ et l’hypoténuse dans le triangle $AHC$. Quel rapport trigonométrique utilise ces deux côtés ?

#### Solution

Le triangle $AHC$ est rectangle en $H$. Pour l’angle $\widehat{HAC}$, le côté opposé est $[HC]$ et l’hypoténuse est $[AC]$. Le sinus d’un angle aigu est le quotient de la longueur du côté opposé par celle de l’hypoténuse.

$$\sin(\widehat{HAC})=\frac{HC}{AC}$$

$$\sin(\widehat{HAC})=\frac{145}{342}$$

La calculatrice, en mode degrés, donne environ $25{,}1^\circ$ pour $\widehat{HAC}$. Comme $ABC$ est isocèle en $A$, la hauteur issue de $A$ est aussi la bissectrice de l’angle au sommet.

$$\widehat{BAC}=2\,\widehat{HAC}$$

**L’angle $\widehat{BAC}$ mesure environ $50{,}2^\circ$. Le portique respecte la condition, car cette valeur est comprise entre $45^\circ$ et $55^\circ$.**

## Exercice 4 (23 points)

Le tableau, les formules et le graphique représentent les mêmes coûts. L’abscisse compte les demi-journées et l’ordonnée donne le montant total en euros. Les questions 1 et 4 se traitent sur les annexes. L’énoncé dispense de justification pour les questions 1, 2, 4 et 5.

### Q1

> [!INDICATION]
> Dans chaque colonne, utiliser le nombre de demi-journées de la première ligne. Repérer le tarif qui comprend une adhésion à payer une seule fois.

#### Solution

Pour trois demi-journées, le tarif A donne $8\times 3=24$ € et le tarif B donne $30+5\times 3=45$ €. Quand on ajoute une demi-journée, le coût augmente de 8 € avec le tarif A et de 5 € avec le tarif B.

| Nombre de demi-journées | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tarif A (€) | 8 | 16 | **24** | **32** | **40** |
| Tarif B (€) | 35 | 40 | **45** | **50** | **55** |

### Q2

> [!INDICATION]
> B1 contient le nombre de demi-journées. Identifier le montant fixe et le prix unitaire qui intervient dans la formule de B3.

#### Solution

On multiplie le prix unitaire de 5 € par la valeur de B1, puis on ajoute 30 € pour l’adhésion. **La réponse D est la formule** `=30+5*B1`.

> [!METHODE]
> En étirant une formule vers la droite, le tableur décale les références relatives. B1 devient C1 dans la colonne suivante, tandis que le nombre 30 reste le même.

### Q3

> [!INDICATION]
> Reconnaître la fonction dont les valeurs sont obtenues en multipliant chaque nombre de demi-journées par un même coefficient.

#### Solution

Une relation de proportionnalité s’écrit sous la forme $y=kx$, où $k$ est le coefficient de proportionnalité. Le tarif A, donné par $f(x)=8x$, est de cette forme avec $k=8$. Pour le tarif B, le coût à zéro demi-journée est déjà de 30 € à cause de l’adhésion.

**La fonction $f$ traduit une situation de proportionnalité.**

### Q4

> [!INDICATION]
> Deux points suffisent à tracer la droite. Calculer le tarif A en zéro et pour une autre abscisse qui donne un coût facile à placer sur le quadrillage.

#### Solution

La fonction $f$ est linéaire. Sa représentation est une droite passant par l’origine, puisque $f(0)=0$. On calcule $f(10)=80$ pour obtenir un deuxième point éloigné de l’origine.

Sur l’annexe 2, **placer le point d’abscisse 10 et d’ordonnée 80, puis tracer la droite passant par ce point et l’origine.** Le quadrillage comporte une graduation par demi-journée en abscisse et une ligne tous les 10 € en ordonnée.

### Q5

> [!INDICATION]
> Sur le graphique, chercher une abscisse pour laquelle les deux droites ont la même ordonnée. On peut aussi la calculer en égalant les deux expressions du coût.

#### Solution

Le croisement des deux droites donne le même prix pour une même durée. L’équation correspondante est

$$8x=30+5x$$

$$3x=30$$

$$x=\boxed{10}$$

**Les tarifs sont égaux pour 10 demi-journées**, au prix commun de 80 €.

### Q6

> [!INDICATION]
> Écrire pour chaque tarif la condition qui permet de dépenser au plus 100 €.

> [!INDICATION]
> Une demi-journée est l’unité comptée. Chercher le plus grand nombre entier qui vérifie chaque condition.

#### Solution

Pour le tarif A, $x$ doit vérifier

$$8x\le 100$$

$$x\le 12{,}5$$

On peut participer à 12 demi-journées pour 96 €. Avec 13 demi-journées, on paierait 104 €.

Pour le tarif B, on réserve d’abord 30 € à l’adhésion. L’inégalité se simplifie en retranchant 30, puis en divisant par 5.

$$30+5x\le 100$$

$$5x\le 70$$

$$x\le 14$$

Avec 14 demi-journées, le prix atteint exactement 100 €. **Parmi les deux tarifs, le maximum est de 14 demi-journées avec le tarif B.**

> [!METHODE]
> Pour résoudre la même question graphiquement, tracer l’horizontale d’ordonnée 100. Pour chaque droite, prendre la plus grande abscisse entière qui laisse le point sur cette horizontale ou en dessous. Avec le tarif A, 12,5 est la borne et 12 est le maximum entier.

## Exercice 5 (14 points)

Le bloc `pale` réalise le tracé d’une pale. Le bloc `eolienne` reproduit ce tracé en changeant l’orientation du lutin à chaque passage dans la boucle.

### Q1a

> [!INDICATION]
> Dans le triangle isocèle, repérer les deux angles à la base. Utiliser ensuite la somme des angles du triangle.

#### Solution

Le triangle $DEC$ est isocèle en $D$. Les angles à la base, en $E$ et en $C$, sont donc égaux.

Puisque $\widehat{ECD}=85^\circ$, l’angle en $E$ mesure aussi $85^\circ$. La somme des angles d’un triangle est de $180^\circ$.

$$\widehat{CDE}=180^\circ-2\times 85^\circ$$

$$\widehat{CDE}=\boxed{10^\circ}$$

### Q1b

> [!INDICATION]
> Repérer la direction du lutin juste avant le bloc de la ligne 6, puis le segment qu’il doit tracer.

> [!INDICATION]
> Prolonger le segment parcouru dans le sens de la marche. Comparer l’angle du virage et l’angle intérieur au même sommet.

#### Solution

Le lutin vient de tracer $[BC]$ dans le sens de $B$ vers $C$. Il est orienté dans ce sens lorsqu’il arrive en $C$. Il doit ensuite se diriger vers $D$ pour tracer $[CD]$.

Comme B est sur $[EC]$, les demi-droites $[CB)$ et $[CE)$ coïncident. L’angle qu’elles forment avec $[CD)$ vaut donc $85^\circ$.

Le lutin arrive dans le sens opposé à celui de la demi-droite $[CB)$. Son virage et l’angle intérieur ont donc pour somme $180^\circ$.

$$180^\circ-85^\circ=\boxed{95^\circ}$$

**Le lutin doit tourner de $95^\circ$ à la ligne 6.**

### Q1c

> [!INDICATION]
> Reprendre le raisonnement sur l’angle du virage, cette fois pour les deux segments qui se rencontrent en $D$.

#### Solution

Le lutin arrive en $D$ en suivant $[CD]$ et continue sur $[DE]$. En arrivant, il est orienté dans le prolongement du segment qu’il vient de tracer.

L’angle du virage est donc le supplémentaire de $\widehat{CDE}$, qui mesure $10^\circ$.

$$180^\circ-10^\circ=\boxed{170^\circ}$$

**On complète la ligne 8 par 170.**

### Q2

> [!INDICATION]
> Compter combien de pales sont tracées à chaque passage dans la boucle. Vérifier aussi que les rotations cumulées correspondent à un tour complet.

#### Solution

Le bloc `pale` dessine une pale et son demi-tour final rétablit l’orientation initiale du lutin. Le bloc suivant de la boucle tourne le lutin de $120^\circ$ pour orienter la pale suivante. Pour un tour complet, le nombre $n$ de répétitions est donné par

$$n=\frac{360}{120}$$

**On complète le bloc « répéter » par 3.**

## Bilan

- Dans un programme de calcul, écrire les étapes à partir de la valeur initiale, puis reprendre les mêmes opérations avec une lettre. Pour trouver un nombre de départ, transformer le résultat imposé en équation.
- Dans un triangle isocèle, la médiane issue du sommet principal fournit deux triangles rectangles. Un segment parallèle à la base permet de retrouver les longueurs à l’aide du théorème de Thalès.
- Pour comparer des tarifs, repérer les frais fixes et les coûts unitaires. L’abscisse de l’intersection donne la quantité au même prix, tandis qu’un budget se traduit par une borne sur les quantités entières.
- Pour programmer un contour, prolonger le segment d’arrivée dans le sens du déplacement et mesurer le virage à partir de cette direction.
