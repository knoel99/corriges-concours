# DNB Générale — Mathématiques (septembre) — Centres étrangers 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6aefa7f2bd911feb64a30a20a24775016065a824#diff-92f6852778004effff082710157dfdabc4731d456c2c0a46e80cac2784647d70) |

## Présentation du sujet

L’épreuve dure deux heures et les cinq exercices sont indépendants. La calculatrice est autorisée
avec le mode examen actif ou, pour une calculatrice de type collège, sans mémoire. Une justification
est attendue sauf indication contraire. Si une démarche reste inachevée, écrire les étapes déjà
établies permet de montrer le travail effectué.

- L’exercice 1 rassemble des questions courtes de calcul, d’arithmétique, de géométrie et de
  probabilités.
- L’exercice 2 exploite un tableau d’effectifs pour calculer des indicateurs statistiques et
  vérifier que les boules de pétanque respectent des seuils.
- L’exercice 3 utilise plusieurs formes d’une même expression pour calculer des images, résoudre
  des équations et déterminer des antécédents.
- L’exercice 4 réunit trigonométrie, vitesse constante, théorème de Thalès et mise en équation
  à partir d’un tableau de tarifs.
- L’exercice 5 demande de suivre deux boucles Scratch et de relier une multiplication des
  longueurs à une homothétie.

Les calculs directs de l’exercice 1 et les premières questions des exercices 3 et 5 permettent
d’avancer rapidement. Garder un temps de relecture pour les arrondis de l’exercice 4.

## Exercice 1 — 22 points

En situation d’équiprobabilité, la probabilité d’un événement est le quotient du nombre
d’issues favorables par le nombre total d’issues.

### Q1

> [!INDICATION]
> Repérez l’opération prioritaire. Cherchez ensuite un dénominateur commun aux deux fractions
> de la soustraction.

#### Solution

On effectue d’abord la multiplication en multipliant entre eux les numérateurs puis les
dénominateurs.

$$\frac{5}{8}\times\frac{1}{3}=\frac{5}{24}$$

Comme 24 est un multiple de 8, on peut remplacer $\frac78$ par $\frac{21}{24}$ en
multipliant son numérateur et son dénominateur par 3.

$$\frac{7}{8}-\frac{5}{24}=\frac{21-5}{24}$$

$$\frac{21-5}{24}=\frac{16}{24}$$

En divisant les deux termes de la fraction par 8, on obtient

$$\boxed{\frac{16}{24}=\frac{2}{3}}$$

Deux et trois n’ont que 1 comme diviseur commun. La fraction obtenue est irréductible.

### Q2

> [!INDICATION]
> Entourez les facteurs premiers présents dans les deux décompositions.

> [!INDICATION]
> Pour chaque facteur commun, prenez le plus petit des deux exposants avec lequel il figure
> dans les deux décompositions.

#### Solution

Les seuls facteurs premiers communs sont 2 et 19. Le facteur 2 apparaît une seule
fois dans 342 et le facteur 19 une seule fois dans les deux nombres.

$$\operatorname{PGCD}(342,380)=2\times19$$

$$\boxed{\operatorname{PGCD}(342,380)=38}$$

> [!METHODE]
> Pour construire le PGCD à partir des décompositions en facteurs premiers, on conserve
> chaque facteur commun avec le plus petit de ses deux exposants.

### Q3

> [!INDICATION]
> Réécrivez la deuxième longueur en utilisant, comme pour la première, la puissance $10^{-8}$.

#### Solution

L’exposant $-5$ s’obtient en ajoutant 3 à $-8$, donc

$$10^{-5}=10^3\times10^{-8}$$

On peut donc écrire

$$0{,}9\times10^{-5}\,\mathrm{m}=900\times10^{-8}\,\mathrm{m}$$

Le facteur $10^{-8}$ étant positif et commun aux deux écritures, il suffit de comparer
les coefficients 11 et 900.

$$\boxed{11\times10^{-8}\,\mathrm{m}<0{,}9\times10^{-5}\,\mathrm{m}}$$

### Q4

> [!INDICATION]
> Identifiez la grandeur désignée par $r$ dans la formule, puis exprimez-la à partir du diamètre.

#### Solution

Le rayon $r$ est la moitié du diamètre $d$.

$$r=\frac{d}{2}$$

Un diamètre de 6 cm donne un rayon de 3 cm. On applique la formule du volume de la boule.

$$V=\frac{4}{3}\pi r^3$$

$$V=\frac{4}{3}\pi\times 3^3\,\mathrm{cm}^3$$

$$V=36\pi\,\mathrm{cm}^3$$

La valeur approchée est de 113,097 cm³. Le volume arrondi à l’unité est **113 cm³**.

### Q5

> [!INDICATION]
> Quel serait le rôle du plus grand côté si le triangle était rectangle ?

> [!INDICATION]
> Calculez séparément le carré du plus grand côté et la somme des carrés des deux autres.

#### Solution

Dans un triangle rectangle, l’hypoténuse est le plus long côté. Ici, seul le côté
de 6,4 cm pourrait être l’hypoténuse. On compare les deux valeurs en cm².

$$6{,}4^2=40{,}96$$

$$3{,}9^2+5{,}2^2=42{,}25$$

L’égalité de Pythagore échoue. **Le triangle n’est donc pas rectangle.**

> [!METHODE]
> Si le triangle est rectangle, l’égalité de Pythagore est nécessaire. Lorsque les carrés
> vérifient l’égalité, c’est la réciproque du théorème qui permet d’établir que le triangle
> est rectangle.

### Q6

> [!INDICATION]
> Écrivez la probabilité en fonction d’un nombre inconnu de boules jaunes. Combien y a-t-il
> d’issues au total ?

#### Solution

Chaque boule a la même chance d’être tirée. Si $n$ est le nombre de boules jaunes, la
probabilité de tirer une boule jaune vaut $\frac{n}{20}$. L’énoncé donne donc

$$\frac{n}{20}=\frac15$$

On multiplie les deux membres par 20.

$$n=20\times\frac15$$

L’urne contient **4 boules jaunes**.

### Q7

> [!INDICATION]
> Dénombrez tous les secteurs pour fixer le dénominateur. Pour le numérateur, examinez les
> nombres premiers parmi les seuls secteurs gris.

#### Solution

La roue est divisée en 12 secteurs équiprobables. La roue du sujet compte six secteurs
gris. Parmi leurs nombres, 2, 5, 13 et 23 sont premiers. Le nombre 8 est divisible par 2
et 15 est divisible par 3, ce qui laisse quatre secteurs favorables sur toute la roue.

$$\boxed{\frac{4}{12}=\frac{1}{3}}$$

> [!PIEGE]
> La flèche peut s’arrêter sur un secteur de chaque couleur. Le dénominateur compte
> tous les secteurs de la roue.

## Exercice 2 — 13 points

L’effectif d’une colonne indique le nombre de boules qu’elle représente. L’étendue
d’une série est le maximum moins le minimum.

### Q1

> [!INDICATION]
> Repérez dans le tableau un diamètre égal à la borne maximale donnée, puis mettez l’étendue
> et les diamètres dans la même unité.

> [!INDICATION]
> Calculez le minimum et cherchez la colonne qui peut correspondre à cette valeur.

#### Solution

On sait que tous les diamètres sont inférieurs ou égaux à 8,2 cm. Deux colonnes
contiennent effectivement 8,2 cm. Le diamètre maximal vaut donc 8,2 cm.
En notant $E$ l’étendue, on a

$$d_{\min}=d_{\max}-E$$

Comme 12 mm valent 1,2 cm, il vient

$$d_{\min}=8{,}2\,\mathrm{cm}-1{,}2\,\mathrm{cm}$$

$$d_{\min}=7\,\mathrm{cm}$$

Le plus petit diamètre inscrit est 7,05 cm. Le minimum trouvé correspond à la seule case
vide, au-dessus de la masse 620 g. **Le diamètre de cette boule est de 7 cm.**

### Q2a

> [!INDICATION]
> Calculez la contribution de chaque colonne à la masse totale. Par combien faut-il
> diviser cette masse pour obtenir la moyenne ?

#### Solution

Il y a 30 boules puisque les 10 joueurs en apportent chacun 3. En multipliant chaque
masse par son effectif, on obtient les sous-totaux suivants.

| Masses considérées (g) | Calcul en grammes | Sous-total (g) |
|---|---|---:|
| De 620 à 678 | $620+2\times626+4\times633+5\times655+2\times678$ | 9 035 |
| De 725 à 775 | $3\times725+4\times758+767+775$ | 6 749 |
| De 790 à 813 | $2\times790+2\times800+2\times805+813$ | 5 603 |

La moyenne pondérée est le quotient de la masse totale par l’effectif total.

$$\overline m=\frac{21\,387}{30}\,\mathrm g$$

$$\boxed{\overline m=712{,}9\,\mathrm g}$$

On a bien **une masse moyenne supérieure à 626 g**.

> [!METHODE]
> Pour justifier seulement la borne, on peut associer l’unique boule qui pèse moins de
> 626 g à une boule de 633 g. Leur masse totale dépasse celle de deux boules de 626 g,
> et chacune des 28 autres boules pèse au moins 626 g.

### Q2b

> [!INDICATION]
> Déterminez les deux rangs centraux. Additionnez ensuite les effectifs de gauche à droite
> jusqu’à atteindre ces rangs.

#### Solution

La série ordonnée comporte 30 valeurs. Les rangs centraux sont les rangs 15 et 16.
Un effectif cumulé indique combien de boules ont une masse inférieure ou égale
à la masse de la colonne.

| Masse atteinte (g) | 620 | 626 | 633 | 655 | 678 | 725 |
|---|---:|---:|---:|---:|---:|---:|
| Effectif cumulé | 1 | 3 | 7 | 12 | 14 | 17 |

Les trois boules de 725 g occupent les rangs 15 à 17. La moyenne des valeurs des
rangs 15 et 16 donne **une masse médiane de 725 g**.

### Q3

> [!INDICATION]
> Pour chaque colonne, vérifiez le diamètre et la masse à l’aide des bornes du document.
> Additionnez une seule fois l’effectif d’une colonne refusée.

> [!INDICATION]
> Traduisez « au moins un tiers » par un seuil en nombre de boules.

#### Solution

Le critère du matériau est satisfait pour les 30 boules, puisqu’elles sont toutes en acier.
Les critères de masse et de diamètre imposent respectivement les intervalles de 650 à 800 g
et de 7,05 à 8 cm, bornes comprises.

- Les masses 620 g, 626 g et 633 g sont trop faibles. Ces colonnes regroupent
  $1+2+4$ boules, soit 7 boules. La première colonne contient déjà la boule de 7 cm.
- Les diamètres 8,1 cm et 8,2 cm sont trop grands. Ces colonnes regroupent $2+2+1$
  boules, soit 5 autres boules. Ce groupe comprend les deux boules de 800 g, les deux de 805 g
  et la boule de 813 g. Les boules de 805 g et de 813 g dépassent aussi la masse maximale de 800 g.

Les 12 boules ainsi comptées sont toutes celles qui échouent à au moins un critère.
Le tiers de 30 vaut 10. Comme 12 est supérieur à 10, **au moins un tiers des boules
seraient refusées en compétition officielle**.

> [!PIEGE]
> La masse de 800 g est autorisée par le document. Les deux boules de cette masse
> sont refusées à cause de leur diamètre de 8,1 cm.

## Exercice 3 — 25 points

Les consignes donnent une expression que l’on peut factoriser ou développer en
conservant la même valeur pour tout nombre de départ.

### Q1a

> [!INDICATION]
> Suivez l’ordre des consignes. Quelle expression complète est mise au carré ?

#### Solution

L’ajout de 2 au nombre de départ donne

$$3+2=5$$

La mise au carré donne

$$5^2=25$$

On retranche ensuite 9.

$$\boxed{25-9=16}$$

### Q1b

> [!INDICATION]
> Gardez les parenthèses autour du nombre intermédiaire s’il est négatif.

#### Solution

On ajoute 2 au nombre de départ.

$$-6+2=-4$$

Le carré de $-4$ est positif.

$$(-4)^2=16$$

La dernière consigne donne

$$\boxed{16-9=7}$$

### Q2

> [!INDICATION]
> Écrivez une expression pour chaque étape en partant de $x$. Conservez les parenthèses
> lorsque vous élevez une somme au carré.

#### Solution

On ajoute 2 à $x$, puis on élève la somme au carré et l’on soustrait 9. Le résultat
$R(x)$ s’écrit

$$\boxed{R(x)=(x+2)^2-9}$$

### Q3a

> [!INDICATION]
> Réécrivez 9 comme un carré et cherchez l’identité remarquable qui transforme
> une différence de carrés en produit.

#### Solution

On écrit

$$R(x)=(x+2)^2-3^2$$

Dans l’identité $a^2-b^2=(a+b)(a-b)$, on prend $a=x+2$ et $b=3$.

$$R(x)=\bigl((x+2)+3\bigr)\bigl((x+2)-3\bigr)$$

Après simplification de chaque facteur, on trouve

$$\boxed{R(x)=(x+5)(x-1)}$$

### Q3b

> [!INDICATION]
> Reprenez la forme factorisée et appliquez la règle du produit nul.

#### Solution

On cherche les nombres $x$ qui vérifient

$$(x+5)(x-1)=0$$

Un produit est nul si et seulement si au moins un facteur est nul. L’équation $x+5=0$
donne $x=-5$. L’équation $x-1=0$ donne $x=1$. Les nombres de départ recherchés
sont **−5 et 1**.

### Q3c

> [!INDICATION]
> Dans la forme $(x+2)^2-9$, cherchez un départ qui rend le carré aussi petit que possible.

#### Solution

Un carré est toujours positif ou nul. Pour $x=-2$, le nombre obtenu après l’ajout de 2
est zéro, ce qui annule le carré.

$$R(-2)=(-2+2)^2-9$$

$$R(-2)=-9$$

**Le choix $x=-2$ donne un résultat négatif.**

### Q4

> [!INDICATION]
> Développez $(x+2)^2$ avec l’identité du carré d’une somme ou en écrivant
> $(x+2)(x+2)$. Retranchez ensuite 9.

#### Solution

L’identité à utiliser est

$$(a+b)^2=a^2+2ab+b^2$$

Elle donne

$$R(x)=x^2+2\times x\times2+2^2-9$$

Le terme du milieu vaut $4x$ et la partie constante vaut $4-9$.

$$\boxed{R(x)=x^2+4x-5}$$

> [!PIEGE]
> Le développement du carré d’une somme comporte le double produit $2ab$.

### Q5a

> [!INDICATION]
> Rappelez la forme d’une fonction affine. Que se passe-t-il si elle s’annule en deux
> nombres distincts ? Utilisez les résultats des questions 3b et 3c.

#### Solution

Si $f$ était affine, il existerait des nombres $a$ et $b$ tels que $f(x)=ax+b$.
Les deux zéros trouvés à la Q3b donneraient

$$-5a+b=0$$

$$a+b=0$$

En soustrayant la première égalité à la seconde, on obtiendrait $6a=0$, d’où $a=0$.
La deuxième égalité donnerait alors $b=0$. Cela ferait de $f$ la fonction constamment
nulle, alors que $f(-2)=-9$. **La fonction $f$ n’est donc pas affine.**

### Q5b

> [!INDICATION]
> Cherchez les entrées qui ont pour image $-5$. Écrivez l’équation, puis faites apparaître
> un produit en mettant $x$ en facteur.

#### Solution

Un antécédent de $-5$ est un nombre $x$ tel que $f(x)=-5$. On utilise la forme
développée.

$$x^2+4x-5=-5$$

Après avoir ajouté 5 aux deux membres, on obtient

$$x^2+4x=0$$

On met $x$ en facteur.

$$x(x+4)=0$$

Le produit s’annule si $x=0$ ou si $x=-4$. **Les antécédents de $-5$ par $f$ sont
0 et −4.**

> [!METHODE]
> L’image se calcule à partir d’une entrée connue. Pour trouver les antécédents,
> on fixe la valeur de sortie et on résout une équation.

## Exercice 4 — 20 points

Le schéma du sujet représente le trajet par le segment $[DA]$. Le point $H$ est le
pied de la verticale issue de $A$ sur l’horizontale passant par $D$. Le triangle
$ADH$ permet donc de distinguer la longueur du câble, le dénivelé et la distance
horizontale.

### Q1

> [!INDICATION]
> Relevez les altitudes de départ et d’arrivée sur le schéma. À quelle altitude se trouve $H$ ?

#### Solution

Le schéma donne 213 m au départ, au point $D$, et 475 m à l’arrivée, au point $A$.
Le segment $[DH]$ étant horizontal, le point $H$ est à la même altitude que $D$.
La longueur verticale $AH$ est donc la différence des altitudes d’arrivée et de départ.

$$AH=475\,\mathrm m-213\,\mathrm m$$

$$\boxed{AH=262\,\mathrm m}$$

### Q2

> [!INDICATION]
> Repérez le côté opposé à l’angle et l’hypoténuse du triangle rectangle. Quelle fonction
> trigonométrique relie ces deux longueurs ?

#### Solution

Dans le triangle rectangle, $[AH]$ est opposé à l’angle $\widehat{ADH}$ et $[AD]$ est
l’hypoténuse. On emploie le sinus.

$$\sin\bigl(\widehat{ADH}\bigr)=\frac{AH}{AD}$$

$$\sin\bigl(\widehat{ADH}\bigr)=\frac{262}{673}$$

Le sinus inverse, calculé en mode degrés, donne au dixième près

$$\boxed{\widehat{ADH}\approx22{,}9^\circ}$$

### Q3

> [!INDICATION]
> La formule de la pente fait intervenir la longueur horizontale. Calculez cette longueur
> en utilisant le triangle rectangle.

#### Solution

La longueur $DH$ est le côté horizontal du triangle rectangle en $H$. D’après le théorème
de Pythagore,

$$AD^2=AH^2+DH^2$$

On isole $DH$, qui est positif.

$$DH=\sqrt{AD^2-AH^2}$$

$$DH=\sqrt{673^2-262^2}\,\mathrm m$$

La longueur horizontale est donc d’environ 619,9 m. On conserve sa valeur exacte pour
calculer la pente $p$.

$$p=\frac{AH}{DH}$$

$$p=\frac{262}{\sqrt{673^2-262^2}}$$

$$p\approx42{,}3\,\%$$

**La pente est inférieure à 50 %.**

> [!PIEGE]
> Le quotient qui définit la pente a pour dénominateur la distance horizontale $DH$.
> La longueur $AD$ intervient comme hypoténuse dans les calculs précédents.

### Q4a

> [!INDICATION]
> Convertissez la durée en secondes avant d’utiliser le quotient qui donne la vitesse.

#### Solution

La distance parcourue le long du câble vaut 673 m. La durée $t$ du trajet est de
4 minutes, soit $4\times60$ secondes. On applique la formule de la vitesse.

$$v=\frac{AD}{t}$$

$$v=\frac{673}{240}\,\mathrm{m/s}$$

En arrondissant au dixième, on trouve

$$\boxed{v\approx2{,}8\,\mathrm{m/s}}$$

### Q4b

> [!INDICATION]
> À vitesse constante, exprimez la fraction de la longueur totale du câble parcourue
> en fonction de la fraction de temps écoulée.

> [!INDICATION]
> Tracez la verticale du point d’attache jusqu’à l’horizontale du départ. Utilisez Thalès
> pour calculer la hauteur gagnée avant de revenir à l’altitude demandée.

#### Solution

Soit $P$ le point d’attache après 3 minutes et $K$ le pied de la perpendiculaire menée
de $P$ à $(DH)$. Les durées depuis le départ sont proportionnelles aux distances parcourues
sur le câble. Ainsi

$$\frac{DP}{DA}=\frac{3}{4}$$

Les droites $(PK)$ et $(AH)$ sont perpendiculaires à $(DH)$, donc parallèles. Comme $P$
est sur $[DA]$ et $K$ sur $[DH]$, le théorème de Thalès donne

$$\frac{PK}{AH}=\frac{DP}{DA}$$

Le gain d’altitude au bout de trois minutes vaut

$$PK=\frac{3}{4}\times262\,\mathrm m$$

$$PK=196{,}5\,\mathrm m$$

Le point $K$ est à l’altitude du départ, soit 213 m. Le point d’attache est donc à
213 m plus 196,5 m, soit **409,5 m d’altitude**.

> [!METHODE]
> Avec une vitesse constante, la fraction exacte issue des durées évite de réutiliser
> la vitesse arrondie dans la question précédente.

### Q5

> [!INDICATION]
> Relevez les prix des allers simples selon les trois catégories du tableau.

> [!INDICATION]
> Appelez $x$ le nombre d’enfants de moins de 15 ans et exprimez le nombre d’enfants
> de l’autre catégorie en fonction de $x$.

#### Solution

Le tableau du sujet donne les prix suivants pour un aller simple.

| Catégorie dans la famille | Prix du billet | Nombre de billets |
|---|---:|---:|
| Adultes | 5,60 € | 2 |
| Enfants de moins de 15 ans | 3,20 € | $x$ |
| Enfants de 15 ans à moins de 18 ans | 4,20 € | $5-x$ |

En additionnant les coûts en euros, on obtient l’équation

$$2\times5{,}60+3{,}20x+4{,}20(5-x)=30{,}20$$

On développe les parenthèses puis on regroupe les termes.

$$11{,}20+3{,}20x+21-4{,}20x=30{,}20$$

$$32{,}20-x=30{,}20$$

On isole $x$.

$$x=2$$

Le nombre trouvé correspond à deux billets à 3,20 € et trois billets à 4,20 € pour
les enfants. Avec les deux adultes, la vérification donne

$$11{,}20+6{,}40+12{,}60=30{,}20$$

**Deux enfants ont moins de 15 ans.**

## Exercice 5 — 20 points

Le script principal fixe une longueur de côté et appelle un bloc qui trace un triangle
complet. À chaque passage, la longueur est mise à jour après le tracé. Le sens initial
du lutin est horizontal, vers la droite.

### Q1a

> [!INDICATION]
> Suivez les côtés descendants sur la figure. Combien de triangles complets le bloc
> « Triangle équilatéral » trace-t-il à chaque tour de la boucle principale ?

#### Solution

Les triangles partagent le sommet situé en bas à gauche. Sur la figure 1, on distingue
cinq côtés obliques descendant vers la droite, un par triangle. Un appel au bloc trace
un triangle.

La boucle du script principal doit donc répéter le bloc **5 fois**.

### Q1b

> [!INDICATION]
> À un sommet, imaginez que le lutin prolonge tout droit son déplacement.
> De quel angle doit-il s’écarter de ce prolongement pour suivre le côté suivant ?

#### Solution

Les trois angles intérieurs d’un triangle équilatéral sont égaux. Comme leur somme est
$180^\circ$, chacun mesure $60^\circ$. Le virage est l’angle extérieur, supplémentaire
de l’angle intérieur.

$$\boxed{180^\circ-60^\circ=120^\circ}$$

Il faut inscrire **120**. Après les trois rotations, le lutin a effectué un tour complet
et retrouve sa direction de départ.

### Q2

> [!INDICATION]
> Relevez la valeur initiale de « côté » et suivez une fois la mise à jour placée à la fin
> de la boucle.

#### Solution

Le premier appel au bloc utilise la longueur initiale de 125 pixels. La boucle met ensuite
« côté » à jour en le multipliant par $k$. Dans le script, $k$ vaut $0{,}8$.

$$\boxed{125\,\mathrm{pixels}\times0{,}8=100\,\mathrm{pixels}}$$

Le second appel au bloc se fait donc avec un côté de 100 pixels.

### Q3

> [!INDICATION]
> Pour le côté, traduisez le coefficient de multiplication en pourcentage de la longueur
> précédente. Pour l’aire, utilisez la formule qui fait intervenir la base et la hauteur.

#### Solution

Le multiplicateur $0{,}8$ donne une longueur égale à 80 % de la précédente.

$$100\,\%-80\,\%=20\,\%$$

La longueur du côté diminue de 20 %. **L’affirmation 1 est vraie.**

Si $b$ est la base et $h$ la hauteur correspondante, l’aire $\mathcal A$ d’un triangle vaut

$$\mathcal A=\frac{bh}{2}$$

Les triangles équilatéraux ont les mêmes angles. Quand leur taille change, la base et la
hauteur sont réduites dans la même proportion. Ici, elles sont toutes deux multipliées par $k$.
L’aire $\mathcal A'$ du triangle suivant vaut

$$\mathcal A'=\frac{(kb)(kh)}{2}$$

$$\mathcal A'=k^2\mathcal A$$

$$0{,}8^2=0{,}64$$

L’aire est multipliée par $0{,}64$. **L’affirmation 2 est vraie.**

### Q4a

> [!INDICATION]
> Cherchez le point qui reste fixe et observez dans quelles directions se trouvent
> les deux autres sommets d’un triangle au suivant.

#### Solution

Le lutin trace un triangle fermé en commençant au point $O$ de coordonnées $(0\,;0)$.
À la fin du bloc, le lutin est revenu en $O$ et a retrouvé son orientation initiale
après un tour complet. Le triangle suivant a donc aussi pour sommet $O$ et ses autres
sommets se trouvent sur les mêmes demi-droites issues de $O$ que les sommets du triangle
précédent. Leurs distances à $O$ sont multipliées par $0{,}8$.

Ces propriétés caractérisent **l’homothétie de centre $O$ et de rapport 0,8**.

### Q4b

> [!INDICATION]
> Quel type de coefficient multiplicateur fait augmenter une longueur positive ?

#### Solution

Pour agrandir chaque triangle, le nouveau côté doit être strictement plus long que le
précédent. Comme « côté » est positif et que le programme le multiplie par $k$, on peut
choisir n’importe quel $k>1$.

Par exemple, avec **$k=1{,}2$**, un premier côté de 125 pixels donne un deuxième
côté de 150 pixels.

## Bilan

- Avec un tableau d’effectifs, multiplier chaque valeur par son effectif pour une
  moyenne et cumuler les effectifs pour une médiane.
- En calcul littéral, choisir la forme factorisée pour chercher des zéros et la forme
  développée pour isoler des termes. Savoir passer d’une forme à l’autre avec les
  identités remarquables.
- Dans un triangle rectangle, repérer l’angle étudié et nommer les côtés avant de
  choisir le rapport trigonométrique. Sur un trajet en pente, distinguer distance
  parcourue, distance horizontale, dénivelé et altitude.
- En lisant un programme Scratch, suivre une itération complète et relever quand
  la variable de longueur est modifiée. Un coefficient $k$ sur les longueurs induit
  un coefficient $k^2$ sur les aires.
