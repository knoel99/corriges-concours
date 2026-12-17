# DNB Générale — Mathématiques (décembre) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b15e8dd1e44cb1ee02d1d324e0130c6d2788d11a#diff-6ad08bf2384f3b3f2f56e8e312c105b54e6e315c9b897b6775da396e6c9019df) |

## Présentation du sujet

Cette épreuve de deux heures est notée sur 100 points. Le QCM balaie cinq notions du collège. Les paniers mobilisent la divisibilité, l’isolation combine géométrie et conversions, et la randonnée associe le théorème de Thalès à des calculs de vitesse. Le cinquième exercice passe du graphique au tableur et au calcul littéral. Le dernier relie les angles d’un polygone aux instructions d’un script Scratch.

Le QCM et les premiers calculs des exercices 2 et 5 sont de bons points de départ. Pour les problèmes de géométrie, prends le temps de relever les codages et d’écrire les conditions du théorème avant le calcul. Garde quelques minutes pour vérifier les unités et compléter les annexes des pages 9 et 10, qui sont à rendre avec la copie.

## Exercice 1 — QCM (15 points)

Sur la copie, il suffit d’inscrire le numéro de chaque question et la lettre choisie (A, B ou C). Les explications qui suivent permettent de vérifier tes choix. Une réponse fausse ne retire aucun point.

### Q1

> [!INDICATION]
> Dans quel intervalle se trouve toujours une probabilité ? Compare chaque proposition aux bornes de cet intervalle.

#### Solution

Une probabilité est comprise entre $0$ et $1$. La proposition B vaut $2{,}7$ car $10^0=1$. La proposition C est encore plus grande. Seul $2{,}7\times 10^{-7}$ convient. **Réponse A.**

### Q2

> [!INDICATION]
> Dans quel ordre faut-il effectuer la multiplication et la soustraction ? Choisis ensuite un dénominateur commun pour les deux fractions à soustraire.

#### Solution

On commence par le produit.

$$
\frac{2}{5}\times\frac{7}{4}=\frac{14}{20}
$$

$$
\frac{3}{5}=\frac{12}{20}
$$

$$
\frac{12}{20}-\frac{14}{20}=-\frac{2}{20}
$$

La fraction se simplifie en $-\frac{1}{10}$. **Réponse A.**

### Q3

> [!INDICATION]
> Calcule d’abord la baisse en euros. Demande-toi ensuite quel prix représente les $100\,\%$ de départ.

#### Solution

Le pantalon a baissé de $20$ euros. Le taux de réduction se rapporte au prix initial de $80$ euros.

$$
\frac{80-60}{80}=0{,}25
$$

Le taux de réduction est **$25\,\%$**. **Réponse B.**

> [!PIEGE]
> Pour exprimer une baisse en pourcentage, divise par le prix avant la baisse.

### Q4

> [!INDICATION]
> Regarde les marques sur $[AB]$ pour déterminer le rapport de l’homothétie. Sur la diagonale issue de $A$, repère ensuite le point qui occupe la même position relative que $F$.

#### Solution

Le dessin code $F$ comme milieu de $[AB]$. Le rapport de l’homothétie est donc $\frac12$. L’homothétie envoie chaque point sur le milieu du segment qui le relie à $A$.

Dans le parallélogramme $ABCD$, les diagonales se coupent en leur milieu. Ainsi, $E$ est le milieu de $[AC]$, donc l’image de $C$. **Réponse C.**

> [!METHODE]
> Pour une homothétie de centre $A$ et de rapport $\frac12$, trace mentalement le segment joignant $A$ au point de départ et prends son milieu.

### Q5

> [!INDICATION]
> Range la série dans l’ordre croissant. Il y a neuf valeurs. Quel rang laisse autant de valeurs de chaque côté ?

#### Solution

La série ordonnée est 3, 5, 8, 10, **11**, 12, 14, 17, 20. La cinquième valeur laisse quatre valeurs de chaque côté. La médiane est donc $11$. **Réponse C.**

## Exercice 2 — Paniers de légumes (18 points)

**Rappel de cours.** Une division euclidienne donne un quotient entier et un reste inférieur au diviseur. Lorsque le reste est nul, le diviseur partage le total en parts entières égales. Pour partager plusieurs totaux avec le même nombre de parts, on cherche un diviseur commun.

### Q1.a

> [!INDICATION]
> Commence par chercher un petit diviseur premier de chaque nombre. Pour $51$, la somme de ses chiffres donne un critère de divisibilité.

#### Solution

$78$ est pair. En divisant par $2$, on retrouve $39$, dont la décomposition est fournie.

$$
\boxed{78=2\times 3\times 13}
$$

Pour 51, la somme des chiffres vaut 6, donc 51 est divisible par 3. Le quotient est $17$, qui est premier.

$$
\boxed{51=3\times 17}
$$

### Q1.b

> [!INDICATION]
> Le nombre de paniers doit fonctionner séparément pour les salades, les carottes et les aubergines. Compare les trois décompositions en facteurs premiers.

#### Solution

Pour utiliser toutes les salades, le nombre de paniers doit diviser $39$. Pour utiliser toutes les carottes et toutes les aubergines, il doit aussi diviser $78$ et $51$. Dans les décompositions de ces trois nombres, le seul facteur premier présent partout est $3$, avec un seul exemplaire à chaque fois. Le plus grand diviseur commun est donc $3$. **José peut préparer au maximum trois paniers.**

### Q1.c

> [!INDICATION]
> Partage séparément chaque quantité entre les paniers trouvés à la question précédente.

#### Solution

$$
39\div 3=13
$$

$$
78\div 3=26
$$

$$
51\div 3=17
$$

Chaque panier contient **13 salades, 26 carottes et 17 aubergines**.

### Q2.a

> [!INDICATION]
> Effectue la division euclidienne de $51$ par $13$. Repère ce que représentent le quotient et le reste.

#### Solution

$$
51=13\times 3+12
$$

Le quotient $3$ est le nombre maximal d’aubergines que José peut mettre dans chaque panier. Le reste correspond aux aubergines qui ne peuvent pas être distribuées également. **Il reste 12 aubergines.**

### Q2.b

> [!INDICATION]
> Cherche combien d’aubergines permettraient d’en mettre une de plus dans chacun des paniers.

#### Solution

En mettant quatre aubergines dans chacun des treize paniers, on utilise

$$
13\times 4=52
$$

$52$ est le plus petit multiple de $13$ supérieur à $51$. Il manque donc **une seule aubergine**. Les douze aubergines restantes et la nouvelle permettent d’en ajouter une dans chacun des treize paniers.

### Q3

> [!INDICATION]
> Écris quelques multiples de $13$ de part et d’autre de l’intervalle donné. Choisis le plus grand qui respecte la borne haute.

#### Solution

$$
13\times 8=104
$$

$$
13\times 9=117
$$

$$
13\times 10=130
$$

Les multiples de $13$ se suivent par pas de $13$. Parmi ceux-ci, seul $117$ tombe entre $110$ et $125$. **La récolte maximale compatible avec l’estimation est de 117 tomates**, ce qui donne **9 tomates par panier**.

## Exercice 3 — Isolation (18 points)

Le plan est une vue de profil. Les angles droits et les longueurs égales se lisent sur les codages. Les calculs d’isolant utilisent ensuite les dimensions rectangulaires données dans le texte.

### Q1

> [!INDICATION]
> Sur le plan, repère le segment issu de $B$ qui porte la même marque que $[AC]$. Observe ensuite où se trouve $E$ sur $[BD]$.

#### Solution

Les marques indiquent que $BE$ et $AC$ ont la même longueur, soit $2{,}5\,\mathrm{m}$.

Le point $E$ appartient à $[BD]$. On retire donc $BE$ de la longueur totale.

$$
DE=BD-BE
$$

$$
DE=4{,}3\,\mathrm{m}-2{,}5\,\mathrm{m}
$$

$$
\boxed{DE=1{,}8\,\mathrm{m}}
$$

### Q2

> [!INDICATION]
> Repère l’angle droit du triangle $DEF$ et place-toi au sommet $F$. Comment s’appellent les côtés $DE$ et $DF$ par rapport à l’angle de $30^\circ$ ?

> [!INDICATION]
> Choisis le rapport trigonométrique qui relie ces deux côtés, puis isole la longueur cherchée.

#### Solution

Le triangle $DEF$ est rectangle en $E$. Vu depuis l’angle $\widehat{EFD}$, le côté $DE$ est le côté opposé. Le côté $DF$, en face de l’angle droit, est l’hypoténuse. Le sinus est le quotient du côté opposé par l’hypoténuse.

$$
\sin(\widehat{EFD})=\frac{DE}{DF}
$$

$$
DF=\frac{DE}{\sin(30^\circ)}
$$

Comme $\sin(30^\circ)=0{,}5$, on obtient

$$
DF=\frac{1{,}8\,\mathrm{m}}{0{,}5}
$$

$$
\boxed{DF=3{,}6\,\mathrm{m}}
$$

### Q3

> [!INDICATION]
> Calcule l’aire du rectangle, puis divise-la par l’aire couverte par un rouleau. Vérifie que le nombre entier choisi couvre toute la surface.

#### Solution

L’aire se calcule en multipliant les deux dimensions du toit.

$$
\mathcal A_{\mathrm{terrasse}}=12\,\mathrm{m}\times 3{,}6\,\mathrm{m}
$$

$$
\mathcal A_{\mathrm{terrasse}}=43{,}2\,\mathrm{m}^2
$$

Chaque rouleau couvre $6\,\mathrm{m}^2$.

$$
43{,}2\div 6=7{,}2
$$

Sept rouleaux couvriraient $42\,\mathrm{m}^2$. Huit rouleaux couvrent $48\,\mathrm{m}^2$. **Il faut donc huit rouleaux.**

> [!METHODE]
> Pour un achat en rouleaux entiers, prends le plus petit entier qui permet d’atteindre la surface totale.

### Q4

> [!INDICATION]
> Ajoute le segment $[CE]$ au profil. Quelle est la nature du quadrilatère $ABEC$ ?

> [!INDICATION]
> Utilise les côtés opposés de cette figure pour obtenir $CE$. Cherche ensuite un triangle rectangle dont $CD$ est l’hypoténuse.

#### Solution

Les angles droits en A et B montrent que $(AC)$ et $(BE)$ sont perpendiculaires à $(AB)$. Ces deux droites sont donc parallèles.

Comme le codage donne aussi $AC=BE$, le quadrilatère $ABEC$ est un parallélogramme. Son angle droit en $A$ en fait un rectangle.

$$
CE=AB
$$

$$
CE=8\,\mathrm{m}
$$

Le rectangle donne aussi $(CE)\perp(BE)$. Les points D, E et B étant alignés, le triangle $CED$ est rectangle en $E$. Le théorème de Pythagore donne

$$
CD^2=CE^2+DE^2
$$

$$
CD^2=(8\,\mathrm{m})^2+(1{,}8\,\mathrm{m})^2
$$

$$
CD^2=67{,}24\,\mathrm{m}^2
$$

La longueur $CD$ est la racine carrée positive.

$$
\boxed{CD=8{,}2\,\mathrm{m}}
$$

> [!METHODE]
> Pour trouver la longueur d’une pente, fais apparaître un triangle rectangle en traçant un segment horizontal. Ici la hauteur du triangle est la différence entre les deux niveaux du toit.

### Q5

> [!INDICATION]
> La donnée $40\,\mathrm{kg}/\mathrm{m}^3$ permet de passer d’un volume à une masse. Calcule d’abord le volume de la couche en exprimant ses trois dimensions en mètres.

#### Solution

On convertit l’épaisseur.

$$
10\,\mathrm{cm}=0{,}10\,\mathrm{m}
$$

La couche a la forme d’un pavé droit. On multiplie l’aire du toit par l’épaisseur.

$$
V=(12\,\mathrm{m}\times 8{,}2\,\mathrm{m})\times 0{,}10\,\mathrm{m}
$$

$$
V=9{,}84\,\mathrm{m}^3
$$

Chaque mètre cube de ouate de cellulose a une masse de $40\,\mathrm{kg}$.

$$
m=40\,\mathrm{kg}/\mathrm{m}^3\times 9{,}84\,\mathrm{m}^3
$$

Matthieu doit acheter **$393{,}6\,\mathrm{kg}$ de ouate de cellulose**.

## Exercice 4 — Les roches de la Ouaïème (13 points)

**Rappel de cours.** Pour appliquer le théorème de Thalès, repère la configuration d’alignement et justifie le parallélisme. Pour un trajet à vitesse moyenne connue, la durée se calcule en divisant la distance par la vitesse moyenne.

### Q1

> [!INDICATION]
> À partir des angles droits codés, identifie une droite à laquelle $(PN)$ et $(VM)$ sont toutes deux perpendiculaires.

#### Solution

Les angles droits en $N$ et $M$ s’appuient sur la même droite $(DM)$. On lit donc $(PN)\perp(DM)$ et $(VM)\perp(DM)$.

Deux droites perpendiculaires à une même droite sont parallèles. Donc **$(PN)$ et $(VM)$ sont parallèles**.

### Q2

> [!INDICATION]
> Compare les triangles $DNP$ et $DMV$. Repère à quelle longueur du grand triangle correspond l’altitude cherchée dans le petit triangle.

#### Solution

Le point $P$ appartient à $[DV]$. Le point $N$ appartient à $[DM]$. Le parallélisme démontré à la question 1 permet d’appliquer le théorème de Thalès.

$$
\frac{PN}{VM}=\frac{DP}{DV}
$$

$DP$ et $DV$ sont tous deux exprimés en kilomètres, donc leur quotient est sans unité. Comme le départ est au niveau de la mer, la hauteur $VM$ vaut $741\,\mathrm{m}$. En utilisant $VM$ en mètres, on calcule directement $PN$ en mètres.

$$
PN=VM\times\frac{DP}{DV}
$$

$$
PN=741\,\mathrm{m}\times\frac{3}{3{,}8}
$$

$$
\boxed{PN=585\,\mathrm{m}}
$$

Fabienne est à **585 mètres d’altitude** au panneau.

### Q3

> [!INDICATION]
> Utilise seulement la distance de $D$ au panneau et le temps de marche écoulé jusqu’à ce panneau.

#### Solution

Fabienne parcourt $3\,\mathrm{km}$ en $2\,\mathrm{h}$.

$$
v_{DP}=\frac{3\,\mathrm{km}}{2\,\mathrm{h}}
$$

$$
\boxed{v_{DP}=1{,}5\,\mathrm{km/h}}
$$

### Q4

> [!INDICATION]
> Calcule la distance qu’il reste à parcourir depuis le panneau. Utilise la vitesse du dernier tronçon pour calculer sa durée.

> [!INDICATION]
> Convertis la durée du dernier tronçon en minutes avant de l’ajouter au temps déjà écoulé.

#### Solution

Le panneau est à $3\,\mathrm{km}$ du départ, sur un parcours de $3{,}8\,\mathrm{km}$.

$$
PV=3{,}8\,\mathrm{km}-3\,\mathrm{km}
$$

$$
PV=0{,}8\,\mathrm{km}
$$

La vitesse moyenne sur $[PV]$ vaut $1{,}2\,\mathrm{km/h}$.

$$
t_{PV}=\frac{0{,}8\,\mathrm{km}}{1{,}2\,\mathrm{km/h}}
$$

$$
t_{PV}=\frac{2}{3}\,\mathrm{h}
$$

Une heure contient 60 minutes. Les deux tiers d’une heure font donc 40 minutes. Fabienne a marché **2 h 40 min**, ce qui **dépasse de 10 minutes** la durée estimée de 2 h 30 min.

## Exercice 5 — Fonctions (20 points)

**Rappel de cours.** Dans un repère, le point de la courbe d’abscisse $x$ a pour ordonnée $f(x)$. Une image se lit à partir d’une abscisse. Chercher un antécédent, c’est partir d’une ordonnée et rechercher une abscisse qui convient.

### Q1.a

> [!INDICATION]
> Quelle forme doit avoir le graphe d’une fonction affine ? Compare avec la courbe de la page 9.

#### Solution

Une fonction affine s’écrit sous la forme $x\mapsto ax+b$ et son graphe est une droite. Dans l’annexe, la courbe de $f$ change de direction. **La fonction $f$ n’est donc pas affine.**

### Q1.b

> [!INDICATION]
> Pour chaque abscisse demandée, pars de l’axe horizontal jusqu’à la courbe, puis lis l’ordonnée sur l’axe vertical.

#### Solution

En partant par exemple de l’abscisse $-1$, on atteint le point le plus bas de la courbe, à l’ordonnée $-4$. On procède de même pour les autres colonnes.

$$
\begin{array}{c|c|cccccc}
  & \mathrm{A} & \mathrm{B} & \mathrm{C} & \mathrm{D} & \mathrm{E} & \mathrm{F} & \mathrm{G} \\
\hline
1 & x & -3 & -2 & -1 & 0 & 1 & 2 \\
2 & f(x) & 0 & -3 & \mathbf{-4} & \mathbf{-3} & \mathbf{0} & \mathbf{5}
\end{array}
$$

Les cases D2 à G2 reçoivent donc, dans l’ordre, **−4, −3, 0 et 5**.

### Q1.c

> [!INDICATION]
> Teste les formules sur les deux premières colonnes, dont les résultats sont imprimés dans le tableau. Une référence comme B1 se décale d’une colonne quand on étend la formule vers la droite.

#### Solution

La première formule donne $0$ en B2, puis $1$ en C2, alors que C2 contient $-3$. La troisième additionne les abscisses de B1 à G1 et donne $-3$ en B2, alors que le tableau indique $0$.

Avec la deuxième formule, pour $x=-3$, le premier facteur est nul et le résultat vaut $0$. En C2, la référence devient C1, qui contient $-2$.

$$
(-2+3)(-2-1)=-3
$$

La bonne formule en B2 est donc **`=(B1+3)*(B1-1)`**.

### Q2.a

> [!INDICATION]
> Remplace $x$ par $-2$ dans l’expression de $g$. Garde des parenthèses autour du nombre négatif.

#### Solution

$$
g(-2)=2\times(-2)+1
$$

$$
g(-2)=-4+1
$$

L’image de $-2$ est **$-3$**.

### Q2.b

> [!INDICATION]
> L’écriture $g(3)$ désigne le résultat de la formule pour l’entrée $3$.

#### Solution

$$
g(3)=2\times 3+1
$$

$$
\boxed{g(3)=7}
$$

### Q2.c

> [!INDICATION]
> L’image est connue cette fois. Écris une équation dont l’inconnue est l’abscisse.

#### Solution

On cherche $x$ tel que $g(x)=2$.

$$
2x+1=2
$$

En soustrayant $1$ des deux membres, puis en les divisant par $2$, on trouve

$$
2x=1
$$

$$
\boxed{x=0{,}5}
$$

L’antécédent de $2$ par $g$ est **$0{,}5$**.

### Q2.d

> [!INDICATION]
> Une fonction affine se représente par une droite. Réutilise deux images déjà calculées pour placer deux points du tracé.

#### Solution

La question 2.a donne le point $(-2\,;-3)$. La question 2.b donne le point $(3\,;7)$. Place ces deux points dans le repère de la page 9, trace à la règle la droite qui les joint et prolonge-la dans le repère.

On peut contrôler le tracé en vérifiant son passage par $(0\,;1)$, qui se lit directement dans la formule, puisque $g(0)=1$.

### Q3.a

> [!INDICATION]
> Multiplie chacun des deux termes de la première parenthèse par chacun des deux termes de la seconde. Regroupe ensuite les termes du premier degré.

#### Solution

La double distributivité donne quatre termes.

$$
(x+3)(x-1)=x^2-x+3x-3
$$

Les termes en $x$ se regroupent en $2x$.

$$
\boxed{f(x)=x^2+2x-3}
$$

### Q3.b

> [!INDICATION]
> Écris l’égalité entre les deux expressions, puis regroupe tout dans un seul membre. Quels termes disparaissent ?

> [!INDICATION]
> Reconnais une différence de deux carrés pour pouvoir utiliser la règle du produit nul.

#### Solution

L’égalité $f(x)=g(x)$ revient à chercher quand la différence $f(x)-g(x)$ est nulle.

$$
f(x)-g(x)=(x^2+2x-3)-(2x+1)
$$

$$
f(x)-g(x)=x^2-4
$$

Comme $4$ est le carré de $2$, on peut factoriser.

$$
x^2-4=(x-2)(x+2)
$$

Un produit est nul si et seulement si l’un de ses facteurs est nul. Ici, cela donne **$x=2$ ou $x=-2$**. Sur le graphique, ce sont les abscisses des deux points d’intersection, $(2\,;5)$ et $(-2\,;-3)$.

## Exercice 6 — Hexagone régulier (16 points)

Le bloc personnalisé trace une figure à partir de la valeur courante de la variable `longueur`. Le script principal décide combien de fois il appelle ce bloc et comment la longueur change entre deux appels.

### Q1.a

> [!INDICATION]
> Que forment les demi-droites $[BA)$ et $[BX)$ ? Relie l’angle intérieur de l’hexagone au virage extérieur.

#### Solution

Le point $B$ est sur le segment $[AX]$. Les demi-droites $[BA)$ et $[BX)$ sont donc opposées.

Les angles $\widehat{ABC}$ et $\widehat{XBC}$ sont adjacents et supplémentaires. L’angle intérieur de l’hexagone mesure $120^\circ$.

$$
\widehat{XBC}=180^\circ-120^\circ
$$

$$
\boxed{\widehat{XBC}=60^\circ}
$$

### Q1.b

> [!INDICATION]
> Un tour de la boucle trace un seul côté. Utilise le nombre de côtés pour le compteur, puis l’angle extérieur de la question précédente pour le virage.

#### Solution

Dans l’annexe de la page 10, les deux cases reçoivent **6** et **60**. La flèche du bloc de rotation indique un virage à gauche. Le bloc complété se lit ainsi.

```text
définir Hexagone
stylo en position d’écriture
répéter 6 fois
    avancer de longueur
    tourner à gauche de 60 degrés
relever le stylo
```

Les six déplacements ont la même longueur et les six virages ont le même angle. Le lutin ferme l’hexagone et retrouve sa direction de départ, puisque six virages de $60^\circ$ font un tour complet.

### Q2.a

> [!INDICATION]
> Cherche combien de fois le script principal appelle le bloc personnalisé. Un appel de ce bloc trace un hexagone entier.

#### Solution

La boucle du script principal est « répéter 5 fois ». Son corps exécute le bloc `Hexagone` une fois. Le script trace donc **cinq hexagones réguliers**.

### Q2.b

> [!INDICATION]
> Lis la valeur attribuée à la variable avant l’entrée dans la boucle. L’ordre des deux instructions à l’intérieur de la boucle est important.

#### Solution

Le script initialise `longueur` à $32$. La première instruction dans la boucle trace l’hexagone avec cette valeur. Les côtés du premier hexagone mesurent **32 pas**.

### Q2.c

> [!INDICATION]
> Suis la variable pendant la fin du premier tour de boucle. Avec quelle valeur commence le deuxième tour ?

#### Solution

Après le premier appel de `Hexagone`, le script affecte à `longueur` le produit de sa valeur actuelle par $1{,}5$.

$$
32\times 1{,}5=48
$$

La nouvelle valeur sert pour le deuxième appel. Les côtés du deuxième hexagone mesurent **48 pas**.

### Q2.d

> [!INDICATION]
> À la fin d’un appel, repère la position et l’orientation du lutin. Lis ensuite l’unique instruction exécutée avant le tracé suivant.

#### Solution

Le lutin s’oriente vers la droite au début du script. Chaque appel du bloc ferme l’hexagone, ramène le lutin au sommet de départ et lui redonne son orientation initiale. Entre deux appels, le script modifie seulement `longueur`, qu’il multiplie par $1{,}5$. Les hexagones grandissent à partir d’un même sommet, avec des premiers côtés superposés vers la droite. **Le dessin 3 correspond au script.**

## Bilan

- **Répartir des objets.** Pour maximiser le nombre de paniers sans reste, cherche le plus grand diviseur commun. Pour un nombre de paniers fixé, repère les multiples successifs de ce nombre.
- **Exploiter un schéma.** Appuie chaque égalité, parallélisme ou angle droit sur un codage, une donnée ou un théorème. Une ligne auxiliaire peut faire apparaître le triangle rectangle nécessaire au calcul.
- **Contrôler les unités.** Convertis les longueurs avant de calculer un volume. Pour convertir une fraction d’heure en minutes, multiplie-la par $60$.
- **Passer du graphique au calcul.** Repère le rôle de l’abscisse et de l’ordonnée. Une intersection traduit une égalité entre images. Une double distributivité ou une factorisation permet de vérifier les valeurs trouvées.
- **Lire un script.** Suis la position du lutin, son orientation et la valeur des variables avant le premier tour, puis après un tour complet.
