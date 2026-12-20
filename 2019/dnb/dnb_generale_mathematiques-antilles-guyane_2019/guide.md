# DNB Générale — Mathématiques — Antilles-Guyane 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/891944a22b77e04d58632ebbf8644a3e72bbacd0#diff-c3b18a05600940e6caf1e7deb6377400102ef9d21a0d22cc144d71efd845055f) |

## Présentation du sujet

L’épreuve dure deux heures, vaut 100 points et autorise la calculatrice. Les six exercices sont indépendants.

- Le partage d’un trésor mobilise les facteurs premiers et les diviseurs communs.
- La découpe de la plaque associe trigonométrie, calcul d’aire et triangles semblables.
- Le sablier donne lieu à un calcul de volume, puis à l’étude d’une série de mesures.
- Les scripts à blocs demandent de suivre le stylo, puis d’analyser et de modifier un tirage aléatoire.
- Les transformations d’un tableau relient translation, rotation, homothétie, aire et ratio.
- Les programmes de calcul se comparent à l’aide d’expressions littérales.

Les premières questions des exercices 1, 3 et 6 permettent de commencer par des calculs directs. Réserver du temps à la preuve de similitude et à la vérification des trois critères du sablier. En cas de blocage, lire une indication, reprendre la recherche, puis consulter la solution.

## Exercice 1 (10 points)

Un **nombre premier** a exactement deux diviseurs positifs, 1 et lui-même. La décomposition en facteurs premiers permet de repérer les diviseurs d’un nombre, puis les diviseurs communs à plusieurs nombres.

### Q1

> [!INDICATION]
> Pour chaque quantité, chercher un premier diviseur parmi les petits nombres premiers, en utilisant les critères de divisibilité.

> [!INDICATION]
> Pour les deux nombres qui se terminent par zéro, isoler le facteur 10 et poursuivre avec le quotient.

#### Solution

La somme des chiffres de 69 vaut 15. On peut donc diviser 69 par 3 et obtenir 23. Pour les deux autres nombres, on commence par

$$1\,150=10\times115$$

$$4\,140=10\times414$$

Le nombre 115 est le produit de 5 par 23. Le nombre 414 est le double de 207, lui-même produit de 9 par 23. Les nombres 2, 3 et 5 sont premiers. Pour 23, il suffit de tester 2 et 3 parmi les nombres premiers, car $5^2>23$. Comme 23 est impair et que la somme de ses chiffres vaut 5, ces deux tests confirment que 23 est premier.

$$\boxed{69=3\times23}$$

$$\boxed{1\,150=2\times5^2\times23}$$

$$\boxed{4\,140=2^2\times3^2\times5\times23}$$

### Q2

> [!INDICATION]
> Traduire « partager équitablement » et « tout distribuer » par une condition de divisibilité sur chacune des trois quantités.

> [!INDICATION]
> Repérer les facteurs premiers présents dans les trois décompositions. Parmi les diviseurs communs, retenir celui qui correspond à un partage entre plusieurs marins.

#### Solution

Dans chaque catégorie, on doit pouvoir former autant de parts égales qu’il y a de marins, avec un reste nul. Le nombre de marins est donc un diviseur commun de 69, 1 150 et 4 140.

Le facteur 23 figure une seule fois dans chacune des trois décompositions. Tous les autres facteurs premiers sont absents d’au moins une des trois. Les seuls diviseurs communs sont donc 1 et 23. Le partage a lieu entre plusieurs marins, donc **il y a 23 marins**. En divisant chaque quantité par 23, on trouve pour chacun 3 diamants, 50 perles et 180 pièces d’or.

## Exercice 2 (19 points)

Dans un triangle rectangle, la tangente d’un angle aigu donne le rapport du côté opposé au côté adjacent. Le cosinus donne le rapport du côté adjacent à l’hypoténuse. Deux triangles dont les angles sont égaux deux à deux sont **semblables**. Leurs côtés homologues sont proportionnels.

### Q1

> [!INDICATION]
> Relativement à l’angle en $D$, repérer le côté opposé et le côté adjacent. Choisir la relation trigonométrique qui fait intervenir ces deux côtés.

#### Solution

Le triangle $ADM$ est rectangle en $A$. Pour l’angle en $D$, le côté opposé est $[AM]$ et le côté adjacent est $[AD]$.

$$\tan(\widehat{ADM})=\frac{AM}{AD}$$

En multipliant par $AD$, on obtient

$$AM=AD\times\tan(60^\circ)$$

$$AM=2\tan(60^\circ)\,\mathrm{m}$$

La calculatrice réglée en degrés donne, au centième près,

$$\boxed{AM\approx3{,}46\,\mathrm{m}}$$

### Q2

> [!INDICATION]
> Repérer le rectangle quadrillé de la figure 2. Déterminer sa largeur à l’aide du résultat de Q1.

> [!INDICATION]
> Écrire le quotient des aires. Chercher le facteur commun au numérateur et au dénominateur.

#### Solution

La plaque et le quadrillage ont la même hauteur, 2 m. Leurs largeurs respectives sont $AB$ et $MB$. Comme $M$ appartient à $[AB]$,

$$MB=AB-AM$$

En notant $\mathcal A_{MBCN}$ l’aire du quadrillage et $\mathcal A_{ABCD}$ celle de la plaque, la proportion cherchée vaut

$$p=\frac{\mathcal A_{MBCN}}{\mathcal A_{ABCD}}$$

$$p=\frac{MB\times AD}{AB\times AD}$$

Après simplification par $AD$ et remplacement de $MB$, on trouve

$$p=\frac{4-2\tan(60^\circ)}{4}$$

$$\boxed{p\approx0{,}13}$$

Environ **13 % de la plaque** ne sont pas utilisés. La proportion est sans unité, car c’est le quotient de deux aires.

> [!METHODE]
> Conserver la valeur exacte de $AM$ dans le calcul, ou garder le résultat en mémoire sur la calculatrice. Arrondir la proportion une fois le quotient calculé.

### Q3

> [!INDICATION]
> Repérer dans chaque triangle le sommet de l’angle droit. Observer le codage en $P$ sur la figure 2.

> [!INDICATION]
> Utiliser le parallélisme de $(AD)$ et $(MN)$ pour comparer deux angles. En $D$, repérer comment le segment $[DM]$ partage l’angle droit de la plaque.

#### Solution

Le triangle $AMD$ est rectangle en $A$ et l’angle en $D$ vaut 60°. La somme des angles d’un triangle vaut 180°, d’où

$$\widehat{AMD}=30^\circ$$

Sur la figure, $P$ appartient à $[DM]$. La droite $(PN)$ est perpendiculaire à $(DM)$. Les deux petits triangles sont donc rectangles en $P$.

Les angles droits en A et en M montrent que $(AD)$ et $(MN)$ sont perpendiculaires à $(AM)$, donc parallèles. La droite $(DM)$ coupe ces parallèles et forme les angles alternes-internes $\widehat{ADM}$ et $\widehat{PMN}$.

$$\widehat{PMN}=60^\circ$$

Le triangle $PNM$ a donc un angle de 30° en $N$. Comme $D$ est un sommet du rectangle, $\widehat{PDN}$ complète $\widehat{ADM}$ à 90°.

$$\widehat{PDN}=90^\circ-60^\circ$$

| Triangle | Sommet de l’angle de 90° | Sommet de l’angle de 60° | Sommet de l’angle de 30° |
| --- | --- | --- | --- |
| $AMD$ | $A$ | $D$ | $M$ |
| $PNM$ | $P$ | $M$ | $N$ |
| $PDN$ | $P$ | $N$ | $D$ |

**Les trois triangles sont semblables** car ils ont les mêmes angles.

### Q4

> [!INDICATION]
> Identifier les hypoténuses des deux triangles. Mettre la longueur du côté d’arrivée au numérateur du rapport.

> [!INDICATION]
> Calculer l’hypoténuse de $AMD$ à l’aide du cosinus. Chercher sur la figure un segment de même longueur que l’hypoténuse de $PDN$.

#### Solution

Les hypoténuses sont les côtés opposés aux angles droits. Dans $AMD$, c’est $[DM]$. Dans $PDN$, c’est $[DN]$. Ces côtés sont homologues. Le coefficient d’agrandissement vaut

$$k=\frac{DM}{DN}$$

Dans $AMD$, le côté $[AD]$ est adjacent à l’angle de $60^\circ$, donc

$$\cos(60^\circ)=\frac{AD}{DM}$$

$$DM=\frac{2}{\cos(60^\circ)}\,\mathrm{m}$$

$$DM=4\,\mathrm{m}$$

Les segments $[DN]$ et $[AM]$ sont des côtés opposés du rectangle $AMND$. Ils ont la même longueur, que l’on a calculée en Q1.

$$k=\frac{4}{2\tan(60^\circ)}$$

$$\boxed{k\approx1{,}15}$$

**La condition de Joanna est satisfaite**, car le coefficient est inférieur à $1{,}5$.

## Exercice 3 (17 points)

Pour un cylindre, le volume est le produit de l’aire du disque de base par la hauteur. Un débit constant donne le volume écoulé par unité de temps. Dans la série de mesures, l’**étendue** utilise les deux valeurs extrêmes, la **médiane** utilise le milieu de la série ordonnée et la **moyenne pondérée** fait intervenir tous les effectifs.

### Q1a

> [!INDICATION]
> Partir du diamètre pour calculer l’aire de la base. Appliquer ensuite la fraction de remplissage au volume du cylindre $C_2$.

#### Solution

Le rayon vaut la moitié du diamètre.

$$r=\frac{1{,}5}{2}\,\mathrm{cm}$$

$$r=0{,}75\,\mathrm{cm}$$

La base est un disque d’aire $\pi r^2$. Avec $h$ la hauteur de $C_2$, le volume de sable est

$$V_{\text{sable}}=\frac23\pi r^2h$$

$$V_{\text{sable}}=\frac23\pi\times0{,}75^2\times4{,}2\,\mathrm{cm}^3$$

$$\boxed{V_{\text{sable}}\approx4{,}95\,\mathrm{cm}^3}$$

### Q1b

> [!INDICATION]
> Écrire la relation entre le volume écoulé, le débit et la durée. Puis convertir en secondes la partie décimale de la durée obtenue.

#### Solution

Si $d$ est le débit et $t$ la durée, le volume écoulé s’écrit

$$V_{\text{sable}}=d\times t$$

Ainsi,

$$t=\frac{V_{\text{sable}}}{d}$$

$$t\approx\frac{4{,}95}{1{,}98}\,\mathrm{min}$$

$$t\approx2{,}50\,\mathrm{min}$$

Le quotient est en minutes car on divise des centimètres cubes par des centimètres cubes par minute. La partie décimale représente une demi-minute.

$$0{,}50\,\mathrm{min}=30\,\mathrm{s}$$

Le temps d’écoulement est d’environ **2 min 30 s**.

### Q2a

> [!INDICATION]
> Dans chaque partie du tableau, additionner les entrées de la ligne « Nombre de tests ».

#### Solution

Chaque effectif dénombre les essais qui ont donné le temps associé. Les deux parties du tableau donnent respectivement

$$N_1=1+1+2+6+3+7+6$$

$$N_1=26$$

$$N_2=3+1+2+3+2+3$$

$$N_2=14$$

En additionnant les deux effectifs, on trouve **40 tests**.

### Q2b

> [!INDICATION]
> Identifier les temps extrêmes pour l’étendue. Pour la médiane, repérer les deux rangs du milieu dans la liste des 40 tests.

> [!INDICATION]
> Cumuler les effectifs pour retrouver ces rangs. Pour la moyenne, multiplier chaque temps par son effectif avant de diviser leur somme par 40. On peut travailler avec les secondes au-delà des deux premières minutes, communes à tous les temps.

#### Solution

**Étendue.** Le temps minimal est 2 min 22 s et le temps maximal 2 min 38 s. Leur différence vaut

$$E=158\,\mathrm{s}-142\,\mathrm{s}$$

$$E=16\,\mathrm{s}$$

L’étendue est bien inférieure à 20 s.

**Médiane.** Comme l’effectif est pair, on prend la moyenne des mesures de rangs 20 et 21. Le cumul des effectifs permet de retrouver ces deux mesures dans la série ordonnée.

| Temps | Effectif cumulé jusqu’à ce temps | Rangs des mesures à ce temps |
| --- | ---: | --- |
| 2 min 28 s | 13 | 11 à 13 |
| 2 min 29 s | 20 | 14 à 20 |
| 2 min 30 s | 26 | 21 à 26 |

Les 20e et 21e mesures durent donc 149 s et 150 s.

$$m=\frac{149+150}{2}\,\mathrm{s}$$

$$m=149{,}5\,\mathrm{s}$$

La médiane vaut **2 min 29,5 s**. Elle appartient à l’intervalle de 2 min 29 s à 2 min 31 s.

**Moyenne.** Tous les temps mesurés comprennent 120 s. On additionne les secondes au-delà de 120, chacune comptée autant de fois que l’indique son effectif. La première partie du tableau donne le total $S_1$ et la seconde donne le total $S_2$.

$$S_1=22+24+2\times26+6\times27+3\times28+7\times29+6\times30$$

$$S_1=727$$

$$S_2=3\times31+32+2\times33+3\times34+2\times35+3\times38$$

$$S_2=477$$

On divise la somme de ces deux totaux par 40 puis on ajoute les 120 s communes.

$$\overline t=120\,\mathrm{s}+\frac{727+477}{40}\,\mathrm{s}$$

$$\overline t=150{,}1\,\mathrm{s}$$

La moyenne vaut **2 min 30,1 s**, dans l’intervalle de 2 min 28 s à 2 min 32 s. Les trois conditions sont vérifiées, donc **le sablier sera mis en vente**.

> [!METHODE]
> Pour calculer la médiane, une durée répétée occupe plusieurs rangs. Pour calculer la moyenne, son effectif sert de multiplicateur. Dans les deux cas, la série compte ici 40 mesures.

## Exercice 4 (19 points)

Pour simuler un script à blocs, suivre la position du stylo, son orientation et son état, levé ou baissé. Une boucle répète les instructions dans l’ordre. Un appel à « nombre aléatoire entre 1 et 2 » fournit deux issues équiprobables. Deux appels successifs donnent des tirages indépendants.

### Q1

> [!INDICATION]
> Suivre le premier quart de tour, puis noter la direction et le déplacement après chaque instruction dans la boucle.

> [!INDICATION]
> À la fin d’un tour de boucle et au début du suivant, observer les deux avances successives. Suivre ensuite le déplacement effectué lorsque le stylo est levé.

#### Solution

Le stylo est en position d’écriture au départ, comme dans les scripts complets. Le bloc l’oriente d’abord vers la droite. Le quart de tour à gauche le place vers le haut. La boucle comporte quatre itérations. Pour suivre la position, on prend le départ pour origine, l’axe horizontal vers la droite et l’axe vertical vers le haut. Les coordonnées sont en pixels.

| Itération | Après la première avance | Après le quart de tour à droite et la seconde avance |
| ---: | --- | --- |
| 1 | $(0\,;\,5)$ | $(5\,;\,5)$ |
| 2 | $(10\,;\,5)$ | $(10\,;\,0)$ |
| 3 | $(10\,;\,-5)$ | $(5\,;\,-5)$ |
| 4 | $(0\,;\,-5)$ | $(0\,;\,0)$ |

Le stylo a tracé un carré de 10 pixels de côté et revient à son point de départ, au milieu du côté gauche. À l’échelle demandée, les côtés de 10 pixels mesurent **5 cm**. Ensuite, le stylo levé avance de 10 pixels vers la droite. Il arrive au milieu du côté droit.

Tracer un carré de 5 cm de côté. Placer les points de départ et d’arrivée comme sur ce schéma, chacun à 2,5 cm des deux sommets de son côté.

```text
       +-----------+
       |           |
Départ *           * Arrivée
       |           |
       +-----------+
```

### Q2

> [!INDICATION]
> Comparer le motif répété par le script 1 et les possibilités de succession du script 2. Repérer dans les dessins les endroits où deux carrés se touchent.

#### Solution

Le script 1 répète 23 fois le même couple, un carré puis un tiret. Le dessin A contient des carrés consécutifs. Seul le script 2, qui choisit la forme à chaque passage dans sa boucle, permet cette succession. Le dessin B présente sur toute sa longueur l’alternance du script 1. L’attribution est donc **script 1 → dessin B et script 2 → dessin A**.

### Q3a

> [!INDICATION]
> Compter les issues possibles au premier passage dans la boucle et repérer celles qui déclenchent le bloc Carré.

#### Solution

Les deux issues, 1 et 2, ont la même probabilité. Si le tirage donne 1, le script exécute Carré. Si le tirage donne 2, il exécute Tiret. Il y a une issue favorable sur deux issues possibles.

$$\boxed{P(\text{premier élément carré})=\frac12}$$

### Q3b

> [!INDICATION]
> Pour chacun des deux choix, noter les formes possibles. Former les couples de formes et repérer celui demandé.

#### Solution

Les quatre couples possibles sont carré puis carré, carré puis tiret, tiret puis carré et tiret puis tiret. Le script fait un nouveau tirage à chaque passage dans la boucle. Tous ces couples ont donc la même probabilité. Le couple demandé nécessite un 1 au premier tirage et un 1 au second.

$$P(\text{deux premiers éléments carrés})=\frac12\times\frac12$$

$$\boxed{P(\text{deux premiers éléments carrés})=\frac14}$$

### Q4

> [!INDICATION]
> Ajouter un nouveau tirage à deux issues équiprobables. À quel endroit faut-il fixer la couleur pour qu’elle soit choisie à chaque élément, quelle que soit sa forme ?

#### Solution

La couleur se choisit **dans la boucle « répéter 46 fois », juste avant le test de la ligne 7**. La même instruction de couleur sert ensuite au bloc Carré ou au bloc Tiret. Voici la boucle modifiée en écriture textuelle des blocs.

```text
répéter 46 fois
    si <(nombre aléatoire entre 1 et 2) = 1> alors
        mettre la couleur du stylo à noir
    sinon
        mettre la couleur du stylo à rouge
    fin
    si <(nombre aléatoire entre 1 et 2) = 1> alors
        Carré
    sinon
        Tiret
    fin
fin
```

Le premier tirage de chaque itération donne 50 % de chance à chaque couleur. Le second choisit la forme. Les deux tirages sont indépendants, donc les couleurs restent équiprobables aussi bien pour les carrés que pour les tirets.

## Exercice 5 (18 points)

Une **translation** fait subir le même déplacement à tous les points. Une **rotation** conserve les distances au centre et impose le même angle de rotation. Une **homothétie** de rapport positif $k$ multiplie les longueurs par $k$ et les aires par $k^2$.

### Q1a

> [!INDICATION]
> Suivre le déplacement de $C$ vers $E$. Chercher quel rectangle peut subir ce même déplacement pour coïncider avec un autre rectangle du tableau.

#### Solution

Le rectangle **③** est l’image du rectangle **④** par la translation qui transforme $C$ en $E$.

### Q1b

> [!INDICATION]
> Faire mentalement un quart de tour du rectangle ③ dans le sens inverse autour de $F$ pour retrouver le rectangle de départ.

#### Solution

Le rectangle ③ est l’image du rectangle **①** par la rotation de centre $F$ et d’angle $90^\circ$ dans le sens des aiguilles d’une montre.

### Q1c

> [!INDICATION]
> Chercher un sommet commun à un petit rectangle et à $ABCD$. À partir de ce sommet, comparer la longueur des côtés qui se superposent en partie.

#### Solution

Le rectangle $ABCD$ est l’image du rectangle **④** par l’homothétie de centre **$C$** et de rapport 3.

### Q2

> [!INDICATION]
> Reprendre le rapport de la transformation de Q1c. Penser au produit de la longueur par la largeur pour passer des dimensions à l’aire.

#### Solution

L’homothétie de Q1c multiplie par 3 chacune des dimensions du petit rectangle ④. Le produit de ces dimensions est donc multiplié par $3^2$. Tous les petits rectangles sont identiques, donc ils ont la même aire.

$$A_{ABCD}=3^2\times A_{\text{petit}}$$

$$A_{\text{petit}}=\frac{1{,}215}{3^2}\,\mathrm{m}^2$$

$$\boxed{A_{\text{petit}}=0{,}135\,\mathrm{m}^2}$$

### Q3

> [!INDICATION]
> Le ratio $3:2$ signifie que la longueur représente trois parts et la largeur deux parts de même taille.

> [!INDICATION]
> Appeler $u$ la taille d’une part en mètres. Écrire le produit des dimensions en fonction de $u$, puis utiliser l’aire donnée.

#### Solution

En mètres, la longueur mesure $3u$ et la largeur $2u$, où $u$ est strictement positif. L’aire en mètres carrés vaut le produit des deux mesures.

$$(3u)(2u)=1{,}215$$

$$6u^2=1{,}215$$

$$u^2=\frac{1{,}215}{6}$$

$$u^2=0{,}2025$$

On prend la racine carrée positive, ce qui donne $u=0{,}45$. En multipliant cette valeur par 3 et par 2, on obtient **une longueur de 1,35 m et une largeur de 0,90 m**.

> [!METHODE]
> Pour vérifier les deux dimensions, calculer leur produit et retrouver l’aire donnée, puis contrôler leur ratio.

## Exercice 6 (17 points)

Un programme de calcul transforme un nombre de départ en un résultat. Pour décrire ce résultat en fonction de $x$, traduire chaque instruction dans l’ordre où elle s’exécute. La double distributivité permet de développer un produit de deux parenthèses. La forme factorisée permet de repérer les valeurs qui annulent un produit.

### Q1

> [!INDICATION]
> Partir de 5 dans chaque programme. Dans le second, suivre chacune des deux branches à partir de 5 avant de multiplier.

#### Solution

Dans le programme 1, le triple de 5 est 15, puis on ajoute 1.

$$\boxed{A(5)=16}$$

Dans le programme 2, soustraire 1 donne 4 et ajouter 2 donne 7. On multiplie les deux résultats.

$$B(5)=4\times7$$

$$\boxed{B(5)=28}$$

### Q2a

> [!INDICATION]
> Appliquer à $x$ la multiplication puis l’addition indiquées dans le programme 1.

#### Solution

Après la multiplication par 3, la valeur intermédiaire est $3x$. L’ajout de 1 donne

$$\boxed{A(x)=3x+1}$$

### Q2b

> [!INDICATION]
> Poser une équation en fixant le résultat du programme à 0. Isoler $x$ en effectuant les mêmes opérations sur les deux membres.

#### Solution

On cherche $x$ tel que le résultat $A(x)$ soit nul.

$$3x+1=0$$

On soustrait 1 aux deux membres.

$$3x=-1$$

En divisant par 3, on trouve le nombre à choisir.

$$\boxed{x=-\frac13}$$

Son triple vaut $-1$, ce qui donne bien 0 après l’ajout de 1.

### Q3

> [!INDICATION]
> Multiplier chacun des deux termes de la première parenthèse par chacun des termes de la seconde. Regrouper ensuite les termes en $x$.

#### Solution

On distribue d’abord $x$, puis $-1$, sur la seconde parenthèse.

$$B(x)=x(x+2)-(x+2)$$

$$B(x)=x^2+2x-x-2$$

On réduit les termes en $x$.

$$\boxed{B(x)=x^2+x-2}$$

### Q4a

> [!INDICATION]
> Calculer la différence à partir des expressions développées de $B(x)$ et de $A(x)$. Garder les parenthèses autour de $A(x)$ au moment de la soustraire.

> [!INDICATION]
> Développer le produit proposé de son côté. Comparer les termes des deux expressions réduites.

#### Solution

En remplaçant $A(x)$ et $B(x)$ par les expressions obtenues, on trouve

$$B(x)-A(x)=x^2+x-2-(3x+1)$$

La soustraction change le signe de chacun des termes entre parenthèses.

$$B(x)-A(x)=x^2+x-2-3x-1$$

$$B(x)-A(x)=x^2-2x-3$$

La double distributivité donne, pour le produit proposé,

$$(x+1)(x-3)=x^2-3x+x-3$$

$$(x+1)(x-3)=x^2-2x-3$$

Les deux expressions réduites sont identiques.

$$\boxed{B(x)-A(x)=(x+1)(x-3)}$$

### Q4b

> [!INDICATION]
> Exprimer l’égalité des résultats en termes de différence, puis utiliser la forme factorisée trouvée en Q4a.

#### Solution

Les programmes donnent le même résultat si et seulement si leur différence est nulle.

$$(x+1)(x-3)=0$$

Un produit de deux nombres est nul si et seulement si l’un au moins de ses facteurs est nul. Le premier facteur s’annule pour $x=-1$. Le second facteur s’annule pour $x=3$.

**Les nombres de départ possibles sont $-1$ et $3$.** Pour vérifier, les deux programmes donnent $-2$ avec le premier nombre et $10$ avec le second.

## Bilan

- Pour un partage exact en parts égales, chercher l’ensemble des diviseurs communs et utiliser les conditions de l’énoncé pour choisir parmi eux.
- Pour choisir entre tangente et cosinus, nommer les côtés par rapport à l’angle donné. Dans des triangles semblables, apparier les angles avant de diviser les longueurs.
- Pour exploiter un tableau de mesures, traduire chaque question en opération sur les valeurs ou les effectifs. Les effectifs cumulés localisent la médiane et les produits par les effectifs donnent la somme utile à la moyenne.
- Pour étudier une boucle à blocs, suivre une ou deux itérations à la main en relevant le déplacement, l’état du stylo et les nouveaux tirages.
- Pour retrouver les dimensions à partir d’un ratio et d’une aire, poser une même unité de part pour les deux dimensions.
- Pour comparer deux programmes de calcul, étudier leur différence. Une fois la différence factorisée, chercher les zéros de chacun des facteurs.
