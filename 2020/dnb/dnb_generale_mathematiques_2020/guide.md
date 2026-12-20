# DNB Générale — Mathématiques 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cdbdb3d09702f8c0405de93fee47362a335f8b14#diff-58c33b3cada17767e0eb808045244738b1369a7ddf73463b99c6e2142a5324c5) |

## Présentation du sujet

Cette épreuve de deux heures, notée sur 100 points, comporte huit exercices indépendants. Le QCM et la facture font travailler les calculs courts, la lecture de données et les pourcentages. Les programmes de calcul conduisent à une équation. La régate et la corde mobilisent les propriétés des triangles et les conversions d’unités. Les étiquettes font intervenir les diviseurs, puis l’habitation et Scratch demandent de passer d’un calcul à un graphique ou d’un script à un tracé.

Le QCM, les substitutions numériques dans les programmes et les premiers calculs de volumes sont des points d’entrée rapides. Garder du temps pour les justifications et pour reporter les tracés et les réponses sur les annexes des pages 7 et 8. Pour chaque question ci-dessous, essayer d’abord de la résoudre, puis ouvrir l’indication en cas de blocage.

## Exercice 1 — QCM

Sur la copie, il faut indiquer le numéro de la question et la lettre A, B ou C de la réponse choisie. Aucune justification n’est demandée.

### Q1

> [!INDICATION]
> Effectuer d’abord le produit de fractions, puis mettre les deux termes de la différence au même dénominateur.

#### Solution

La multiplication est prioritaire sur la soustraction.

$$
\frac13\times\frac32=\frac12
$$

On soustrait alors trois sixièmes à dix sixièmes.

$$
\frac53-\frac12=\frac76
$$

**Réponse C.**

### Q2

> [!INDICATION]
> Écrire 245 comme le produit d’un nombre compris entre 1 et 10 par une puissance de 10.

#### Solution

En notation scientifique, le coefficient est au moins égal à 1 et strictement inférieur à 10. On décompose

$$
245=2{,}45\times10^2.
$$

Les exposants s’additionnent dans le produit des deux puissances de 10.

$$
245\times10^{-5}=2{,}45\times10^{-3}
$$

**Réponse B.**

### Q3

> [!INDICATION]
> Additionner les durées, puis compter le nombre de valeurs de la série en conservant les répétitions.

#### Solution

La moyenne est la somme des valeurs divisée par l’effectif.

$$
\frac{3+2+4+3+7+9+7}{7}=5
$$

**Réponse C, 5 minutes.**

### Q4

> [!INDICATION]
> Une fois les durées rangées, chercher la valeur qui a autant de valeurs avant elle qu’après elle dans la liste.

#### Solution

Les durées ordonnées sont 2, 3, 3, 4, 7, 7 et 9 minutes. La quatrième, qui laisse trois valeurs de chaque côté, est la médiane. **Réponse B, 4 minutes.**

### Q5

> [!INDICATION]
> Compter les cartes donnant un succès, puis toutes les cartes qui peuvent être tirées.

#### Solution

En situation d’équiprobabilité, on divise le nombre d’issues favorables par le nombre total d’issues. Ici, quatre des 32 cartes sont des rois.

$$
\frac4{32}=\frac18
$$

**Réponse A.**

### Q6

> [!INDICATION]
> Repérer la coordonnée qui mesure l’écart angulaire vers le nord ou vers le sud à partir de l’équateur.

#### Solution

La latitude mesure l’écart angulaire au nord ou au sud de l’équateur. Elle vaut donc $0^\circ$ sur l’équateur. **Réponse C**, avec une longitude de $78^\circ$ ouest.

## Exercice 2 — La facture

Le prix TTC est la somme du prix HT et du montant de la TGC. Les colonnes B, C, D et E donnent respectivement le prix HT, le taux, la taxe et le prix TTC.

### Q1

> [!INDICATION]
> Sur la ligne du pare-choc, utiliser le prix HT et le taux indiqué. Le prix TTC permet une vérification.

#### Solution

Pour le pare-choc, on multiplie le prix HT de 18 000 francs par le taux de 22 %, écrit sous forme de fraction.

$$
18\,000\times\frac{22}{100}=3\,960
$$

La taxe est de **3 960 francs**. On retrouve ce montant en soustrayant le prix HT du prix TTC de 21 960 francs.

### Q2

> [!INDICATION]
> Revenir à la valeur pour un franc hors taxes, puis exprimer ce quotient en pourcentage.

#### Solution

On divise la taxe de 1 440 francs par le prix HT de la main-d’œuvre, 24 000 francs.

$$
\frac{1\,440}{24\,000}=0{,}06
$$

Cela représente 6 francs de taxe pour 100 francs hors taxes, soit **6 %**.

### Q3

> [!INDICATION]
> Repérer les cellules qui contiennent les prix à additionner. Elles forment une plage dans une seule colonne.

#### Solution

La formule **`=SOMME(E2:E5)`** additionne les quatre prix TTC, de E2 à E5, bornes incluses. La formule `=E2+E3+E4+E5` est équivalente.

$$
78\,080+21\,960+12\,987+25\,440=138\,467
$$

Le total à régler est de **138 467 francs**.

## Exercice 3 — Programmes de calcul

Dans un programme de calcul, chaque étape agit sur le dernier résultat, sauf si le texte désigne une autre valeur. On peut suivre les mêmes opérations avec un nombre ou avec une lettre.

### Q1

> [!INDICATION]
> Garder en mémoire le nombre choisi pour s’en servir dans la multiplication finale.

#### Solution

La soustraction donne $4-5$, soit $-1$. Le programme multiplie ensuite cette valeur par le nombre de départ.

$$
(-1)\times4=-4
$$

Alice obtient bien **$-4$**.

### Q2

> [!INDICATION]
> Encadrer le nombre négatif de parenthèses quand on l’élève au carré.

#### Solution

Le carré de $-3$ est le produit de $-3$ par lui-même, qui vaut 9. Lucie soustrait ensuite 4.

$$
(-3)^2-4=5
$$

Lucie obtient **5**.

### Q3

> [!INDICATION]
> Écrire la différence demandée, la multiplier par le nombre de départ, puis appliquer la distributivité.

#### Solution

Le programme multiplie la différence $x-5$ par le nombre choisi $x$. On distribue le facteur $x$ à chacun des deux termes.

$$
x(x-5)=x^2-5x
$$

Le résultat est **$x^2-5x$**.

### Q4

> [!INDICATION]
> Écrire le résultat de la mise au carré avant d’appliquer la soustraction.

#### Solution

La mise au carré donne $x^2$. En retranchant 4, on obtient **$x^2-4$**.

### Q5

> [!INDICATION]
> Traduire « les deux programmes donnent le même résultat » par une équation.

> [!INDICATION]
> Soustraire le terme commun aux deux membres pour obtenir une équation du premier degré.

#### Solution

Les deux sorties coïncident quand

$$
x^2-5x=x^2-4.
$$

Soustraire $x^2$ à chacun des deux membres conserve les mêmes solutions.

$$
-5x=-4
$$

En divisant les deux membres par $-5$, on obtient

$$
x=\frac45.
$$

Pour $x$ égal à $0{,}8$, le carré vaut $0{,}64$. Dans le programme A, on en retire $5$ fois $0{,}8$, soit 4. Dans le programme B, on en retire aussi 4. Le nombre cherché par Tom est donc **$0{,}8$**.

## Exercice 4 — La régate

La configuration de deux droites sécantes coupées par deux parallèles permet d’utiliser le théorème de Thalès. Pour la suite, la réciproque de Pythagore établit l’angle droit, puis la trigonométrie donne un autre angle du triangle.

### Q1

> [!INDICATION]
> Identifier le sommet commun et les deux côtés parallèles.

> [!INDICATION]
> Associer les côtés portés par la même droite, puis écrire le rapport qui contient la longueur cherchée.

#### Solution

Les droites $(AE)$ et $(BD)$ se coupent en $C$. Les droites $(AB)$ et $(DE)$ sont parallèles.

On compare les triangles $CAB$ et $CED$. Le côté $[CB]$ correspond à $[CD]$. La longueur recherchée $DE$ correspond à $AB$. Le théorème de Thalès donne

$$
\frac{DE}{AB}=\frac{CD}{CB}.
$$

On multiplie le rapport $\frac{CD}{CB}$ par $AB$. En mètres, cela donne

$$
DE=400\times\frac{700}{500}.
$$

On trouve **$DE=560\ \mathrm{m}$**.

### Q2

> [!INDICATION]
> Comparer le carré du côté le plus long à la somme des carrés des deux autres côtés.

#### Solution

$[BC]$ est le côté le plus long. En utilisant les longueurs en mètres, on trouve

$$
BC^2=250\,000
$$

et

$$
AB^2+AC^2=160\,000+90\,000.
$$

Cette somme vaut aussi $250\,000$. La réciproque du théorème de Pythagore permet de conclure que le triangle est rectangle. L’hypoténuse est $[BC]$, donc **l’angle droit est en $A$**.

### Q3

> [!INDICATION]
> Dans le triangle rectangle, choisir un rapport trigonométrique pour l’angle de sommet $B$. Le côté adjacent et l’hypoténuse suffisent.

#### Solution

Pour l’angle $\widehat{ABC}$, le côté adjacent est $[BA]$ et l’hypoténuse est $[BC]$. Le cosinus est le quotient de ces deux longueurs.

$$
\cos(\widehat{ABC})=\frac{AB}{BC}
$$

Avec la calculatrice réglée en degrés, on utilise la touche $\cos^{-1}$.

$$
\widehat{ABC}=\arccos\left(\frac{400}{500}\right)
$$

On obtient environ $36{,}87^\circ$. **L’angle mesure $37^\circ$ au degré près.**

### Q4

> [!INDICATION]
> La longueur donnée correspond à un tour complet. Multiplier cette longueur par le nombre de tours.

#### Solution

Mattéo effectue cinq fois le parcours complet de 2 880 m. La distance totale en mètres est

$$
5\times2\,880=14\,400.
$$

Il a parcouru **14 400 m**, soit **14,4 km**.

### Q5

> [!INDICATION]
> Pour une réponse en kilomètres par heure, exprimer la distance en kilomètres et transformer les 48 minutes en fraction d’heure.

#### Solution

La vitesse moyenne sur le parcours est le quotient de la distance totale $d$ par la durée totale $t$.

$$
v=\frac{d}{t}
$$

Comme une heure dure 60 minutes, la durée de 1 h 48 min s’exprime en heures par

$$
t=1+\frac{48}{60}.
$$

Cela fait $1{,}8$ h. Avec la distance de $14{,}4$ km, on obtient

$$
v=\frac{14{,}4\ \mathrm{km}}{1{,}8\ \mathrm{h}}.
$$

La vitesse moyenne est de **8 km/h**. La valeur est exacte et reste la même à l’unité près.

## Exercice 5 — La corde

L’hypoténuse est le côté opposé à l’angle droit. Pour revenir du carré d’une longueur à la longueur elle-même, on prend la racine carrée.

### Q1

> [!INDICATION]
> Repérer l’hypoténuse, isoler le carré de la longueur cherchée, puis prendre la racine carrée.

#### Solution

L’angle droit est en $B$, donc $[AC]$ est l’hypoténuse. Le théorème de Pythagore donne

$$
AC^2=AB^2+BC^2.
$$

Avec les longueurs en mètres, on en déduit

$$
BC^2=5{,}25^2-5^2.
$$

La différence vaut $2{,}5625$. Puisque $BC$ est une longueur, on prend la racine carrée positive. On obtient environ $1{,}6008\ \mathrm{m}$, soit **$1{,}6\ \mathrm{m}$ au dixième**.

### Q2

> [!INDICATION]
> Dessiner la corde avec ses deux brins tendus et repérer la forme du triangle qu’elle forme avec le sol.

> [!INDICATION]
> Tracer la hauteur issue du point où Melvin soulève la corde. Comparer les dimensions du triangle rectangle ainsi obtenu à celles de la question 1.

#### Solution

Chaque brin tendu, entre le point soulevé et une attache, mesure la moitié de 10,5 m, soit 5,25 m. Le triangle formé avec le sol est isocèle. La hauteur issue du sommet coupe la base de 10 m en deux segments de 5 m. L’un des deux triangles rectangles est donc exactement celui de la question 1, avec la hauteur à la place de $BC$.

Pour la comparaison, on peut travailler sur les carrés, puisque les longueurs sont positives. Le carré de la taille de Melvin, en mètres carrés, est

$$
1{,}55^2=2{,}4025.
$$

Le carré de la hauteur disponible vaut $2{,}5625\ \mathrm{m}^2$. La hauteur dépasse donc la taille de Melvin. **En tendant la corde par le milieu, il peut passer sans se baisser.**

## Exercice 6 — Les étiquettes

Un entier divise un autre entier si la division du second par le premier a un reste nul. La décomposition en facteurs premiers aide à trouver les diviseurs.

### Q1

> [!INDICATION]
> Appliquer le critère de divisibilité par 3 aux chiffres de 102.

#### Solution

Un entier est divisible par 3 quand la somme de ses chiffres l’est.

$$
1+0+2=3
$$

La somme est un multiple de 3, donc **102 est divisible par 3**.

### Q2

> [!INDICATION]
> Commencer par diviser par 3, puis décomposer le quotient jusqu’à obtenir uniquement des facteurs premiers.

#### Solution

La division de 102 par 3 donne 34. Cet entier est pair et son quotient par 2 est 17. Les entiers 2, 3 et 17 sont premiers, d’où

$$
\boxed{102=2\times3\times17}.
$$

### Q3

> [!INDICATION]
> Former des produits de deux facteurs distincts de la décomposition de 102.

#### Solution

Les produits $2\times3$, $2\times17$ et $3\times17$ donnent respectivement **6, 34 et 51**. Chaque produit divise 102, car son quotient est le troisième facteur premier de la décomposition. Les trois produits sont composés, chacun ayant deux facteurs entiers supérieurs à 1.

### Q4

> [!INDICATION]
> Chercher combien de côtés de 34 cm on peut mettre bout à bout le long de chacun des deux bords de la feuille.

#### Solution

Le bord de 102 cm permet de placer trois côtés de 34 cm bout à bout. Pour le bord de 85 cm, la division euclidienne donne

$$
85=34\times2+17.
$$

Le reste de 17 cm empêche de couvrir le bord avec des côtés entiers de 34 cm. **Ce découpage est impossible.**

### Q5

> [!INDICATION]
> Déterminer le nombre de carrés qui tiennent dans une rangée et le nombre de rangées.

#### Solution

Les deux divisions sont exactes. Le quotient de 85 par 17 vaut 5 et celui de 102 par 17 vaut 6. On peut donc faire six rangées de cinq carrés.

$$
6\times5=30.
$$

Le libraire obtient **30 étiquettes** et utilise toute la feuille.

## Exercice 7 — L’habitation · Partie 1

Le cylindre et le cône ont un disque de base de même rayon. Pour un cylindre, on multiplie l’aire de base par la hauteur. Pour un cône, on prend le tiers du produit de son aire de base par sa propre hauteur.

### Q1

> [!INDICATION]
> Passer du diamètre au rayon, puis utiliser la hauteur de la partie cylindrique.

#### Solution

Le diamètre de 6 m donne un rayon de 3 m. Le disque de base a donc une aire de $9\pi\ \mathrm{m}^2$. La hauteur du cylindre est $OO'$, soit 2 m.

$$
V_{\text{cylindre}}=9\pi\times2\ \mathrm{m}^3
$$

On obtient le volume exact **$18\pi\ \mathrm{m}^3$**.

### Q2

> [!INDICATION]
> Réutiliser l’aire du disque, puis repérer sur le dessin la hauteur de la partie conique.

#### Solution

La hauteur du cône est $O'S$, soit 1 m. L’aire de sa base vaut $9\pi\ \mathrm{m}^2$.

$$
V_{\text{cône}}=\frac{9\pi\times1}{3}\ \mathrm{m}^3
$$

Cela donne $3\pi\ \mathrm{m}^3$, soit environ $9{,}42\ \mathrm{m}^3$. À l’unité près, le volume est de **9 m³**.

### Q3

> [!INDICATION]
> Ajouter les volumes du cylindre et du cône en conservant les expressions avec $\pi$ jusqu’à la fin.

#### Solution

Les deux parties s’assemblent par leur disque commun. Le volume total, en mètres cubes, est la somme

$$
18\pi+3\pi=21\pi.
$$

La valeur décimale est proche de $65{,}97$. Le volume total est donc **d’environ 66 m³**.

> [!METHODE]
> Arrondir après avoir effectué le calcul final évite d’accumuler les erreurs d’arrondi sur les résultats intermédiaires.

## Exercice 7 — L’habitation · Partie 2

L’annexe donne déjà la courbe de la case. On y ajoutera le graphique du volume du prisme, avec les longueurs en abscisse et les volumes en ordonnée.

### Q1

> [!INDICATION]
> Partir du diamètre demandé sur l’axe horizontal et rejoindre la courbe, puis projeter le point sur l’autre axe.

#### Solution

Sur l’annexe page 7, partir de l’abscisse 7 et tracer une verticale en pointillés jusqu’à la courbe de la case. Depuis l’intersection, tracer une horizontale en pointillés vers l’axe des ordonnées. Elle arrive environ à mi-chemin entre 80 et 100. Le volume lu est **d’environ 90 m³**.

Pour vérifier la lecture, on peut calculer le volume de la case $C(x)$ en mètres cubes avec un rayon de $x/2$ en mètres.

$$
C(x)=2\pi\left(\frac{x}{2}\right)^2+\frac{\pi}{3}\left(\frac{x}{2}\right)^2
$$

Pour $x$ égal à 7, on obtient $343\pi/12$, soit environ $89{,}8\ \mathrm{m}^3$.

### Q2

> [!INDICATION]
> Remplacer $x$ par 8 dans l’expression du volume du prisme.

#### Solution

L’image d’un nombre est la valeur que la fonction lui associe. Pour une longueur de 8 m,

$$
V(8)=12{,}5\times8.
$$

**L’image de 8 est 100**, soit un volume de **100 m³**.

### Q3

> [!INDICATION]
> Examiner si le volume est obtenu en multipliant chaque valeur de $x$ par un coefficient fixe.

#### Solution

La fonction $V$ est de la forme $x\mapsto ax$, avec $a$ égal à $12{,}5$. C’est une **fonction linéaire**, qui modélise la proportionnalité entre la longueur du prisme et son volume.

### Q4

> [!INDICATION]
> Utiliser la nature de $V$ pour choisir un premier point, puis réutiliser l’image calculée à la question 2 pour obtenir un second point.

#### Solution

Le graphique d’une fonction linéaire est une droite passant par l’origine. Placer $O(0\,;0)$ et $P(8\,;100)$, puis **tracer la droite qui passe par ces deux points** sur l’annexe de la page 7.

### Q5

> [!INDICATION]
> Pour chacune des deux constructions, examiner ce qui arrive au volume quand $x$ augmente.

> [!INDICATION]
> Utiliser la plus grande valeur autorisée de $x$ dans le calcul de $V$ et reprendre le volume de la case obtenu en partie 1.

#### Solution

Le volume du prisme augmente avec $x$ puisque le coefficient $12{,}5$ est positif. Pour la case, les deux hauteurs sont fixes et le rayon $x/2$ augmente avec $x$. L’aire du disque de base et les deux volumes augmentent donc aussi.

Sur l’intervalle des longueurs autorisées, chaque volume atteint son maximum pour $x$ égal à 6 m. La partie 1 donne $21\pi\ \mathrm{m}^3$ pour la case, soit environ $66\ \mathrm{m}^3$. Pour la maison, on calcule

$$
V(6)=12{,}5\times6.
$$

Son volume vaut $75\ \mathrm{m}^3$, ce qui est supérieur au maximum de la case. **Nolan doit choisir la maison en forme de prisme droit.**

## Exercice 8 — Scratch

Dans un tracé Scratch, le bloc « avancer » dessine un segment si le stylo est en position d’écriture. Le bloc « tourner » change la direction du lutin pour l’avancée suivante.

### Q1

> [!INDICATION]
> Compter les côtés à tracer, puis prolonger le côté qu’on vient de parcourir pour repérer l’angle de rotation vers le côté suivant.

#### Solution

Un triangle équilatéral a trois côtés de même longueur et trois angles intérieurs de $60^\circ$. Quand le lutin arrive à un sommet, il est orienté dans le sens du prolongement du segment qu’il vient de tracer. La rotation qui l’oriente vers le prochain côté complète l’angle intérieur jusqu’à un angle plat.

$$
180^\circ-60^\circ=120^\circ
$$

Les cases de l’annexe sont **3**, **80** et **120**, dans cet ordre.

```text
Quand le drapeau vert est cliqué
S’orienter à 90
Stylo en position d’écriture
Répéter 3 fois
  Avancer de 80
  Tourner à gauche de 120 degrés
```

### Q2

> [!INDICATION]
> Suivre le lutin pendant les premiers passages dans la boucle. Noter la longueur utilisée pour avancer et la direction prise après chaque rotation.

> [!INDICATION]
> Compter les segments du tracé parmi les figures dont tous les virages sont des angles droits.

#### Solution

Le lutin part vers la droite, car il est orienté à $90^\circ$ dans Scratch. Il avance de la valeur courante de la variable `longueur`, fait un quart de tour à gauche et augmente cette variable de 10. Les quatre premières itérations donnent les segments suivants.

| Segment | Sens du déplacement | Longueur en unités |
|---:|---|---:|
| 1 | Vers la droite | 40 |
| 2 | Vers le haut | 50 |
| 3 | Vers la gauche | 60 |
| 4 | Vers le bas | 70 |

Le cycle de directions se poursuit jusqu’au douzième segment, long de 150 unités. La figure 1 est une spirale carrée à quatre niveaux emboîtés : elle correspond au même script avec seize répétitions, et non douze. La figure 3 est une spirale triangulaire, qui tourne de 120° à chaque sommet : elle ne peut pas venir d’un script qui tourne de 90°. Le tracé à douze segments est **la figure 2**.

> [!METHODE]
> Pour suivre une boucle avec une variable, relever sa valeur au moment où le bloc qui dessine l’utilise. Ici, l’ajout de 10 se fait après chaque avancée et prépare la suivante.

## Bilan

- Pour un taux de taxe, repérer la valeur de référence dans l’énoncé et l’utiliser comme dénominateur si le taux est inconnu.
- Pour choisir un résultat de géométrie, regarder d’abord les hypothèses. Alignements et parallélisme permettent de comparer des longueurs. Un angle droit connu permet de calculer un côté. L’égalité des carrés permet d’établir l’angle droit.
- Pour comparer des résultats, garder les valeurs exactes ou assez de décimales jusqu’à la décision. Vérifier les unités avant de calculer une vitesse.
- Pour une fonction, relier la formule au graphique en identifiant l’abscisse de départ, l’ordonnée lue et l’échelle des axes. Pour un script, suivre plusieurs itérations avant de reconnaître le tracé.
