# DNB Générale — Mathématiques — Centres étrangers 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/13d950694d96efcae15773b31f806ab4cfcb6e3f#diff-2e566c3d3003b9b16c8c9963bc63b5fde141a728c3cdc7e6129f533e1910acdf) |

## Présentation du sujet

Cette épreuve de 2 heures, notée sur 100 points, comprend cinq exercices indépendants. Les repères en italique reprennent la numérotation de l’énoncé dans chaque exercice.

- L’exercice 1 associe un QCM sur une fonction affine, un développement et un test d’angle droit.
- L’exercice 2 fait exploiter le tableau du Paris-Nice 2021 pour calculer des indicateurs statistiques, une durée et une vitesse.
- L’exercice 3 fait enchaîner trigonométrie, réciproque de Thalès et calcul d’aire sur une même figure.
- L’exercice 4 demande de compléter un motif Scratch puis de suivre deux programmes qui le répètent.
- L’exercice 5 mobilise la divisibilité pour répartir des truffes, puis des calculs de volume pour choisir un emballage.

Le QCM, les statistiques et la décomposition en facteurs premiers permettent d’avancer vite. Garder du temps pour la démonstration de géométrie et la comparaison des volumes. L’énoncé dispense de justification dans le QCM et pour les deux choix de figure de l’exercice 4. En cas de blocage, lire une indication et reprendre la question avant d’ouvrir la solution.

## Exercice 1 (19 points)

La représentation d’une fonction affine $x\mapsto ax+b$ est une droite. Son ordonnée à l’origine est $b$. Quand l’abscisse augmente d’une unité, l’ordonnée varie de $a$. La partie B est indépendante de ce QCM.

### Q1

*Partie A, question 1*

> [!INDICATION]
> Lire le coefficient directeur et l’ordonnée à l’origine dans l’expression de la fonction.

> [!INDICATION]
> Calculer aussi l’image de 1 afin de disposer de deux points précis à repérer sur les graphiques.

#### Solution

On calcule $f(0)=3$ et $f(1)=5$. Le graphique A passe par les deux points de coordonnées $(0\,;\,3)$ et $(1\,;\,5)$. **Réponse A.**

### Q2

*Partie A, question 2*

> [!INDICATION]
> Remplacer $x$ par $-2$ dans l’expression de $f(x)$. Effectuer la multiplication en premier.

#### Solution

$$
f(-2) = 2\times(-2)+3
$$

$$
f(-2) = -1
$$

**Réponse B.**

### Q3

*Partie A, question 3*

> [!INDICATION]
> Repérer la cellule qui contient $x$ dans la colonne B. Suivre sa référence lorsqu’on recopie la formule vers la droite.

#### Solution

B2 doit donner l’image du nombre contenu dans B1. La formule **`=2*B1+3` (réponse B)** utilise une référence relative. En l’étirant jusqu’à C2, elle devient `=2*C1+3` et calcule l’image de la valeur contenue dans C1.

### Q4

*Partie B, question 1*

> [!INDICATION]
> Utiliser la double distributivité. Chacun des deux termes de la première parenthèse multiplie chacun des deux termes de la seconde.

> [!INDICATION]
> Conserver le terme extérieur $-2x$ et le regrouper avec les autres termes en $x$ après le développement.

#### Solution

En développant le produit, on obtient

$$
(2x-1)(3x+4) = 6x^2+8x-3x-4
$$

Il faut ensuite soustraire $2x$. Le coefficient de $x$ est donc $8-3-2$, soit $3$.

$$
\boxed{(2x-1)(3x+4)-2x = 6x^2+3x-4}
$$

> [!PIEGE]
> Le terme $-1$ se distribue sur les deux termes de la seconde parenthèse. On obtient $-3x$ et $-4$.

### Q5

*Partie B, question 2*

> [!INDICATION]
> Repérer le plus long côté. Quel rôle aurait-il si le triangle était rectangle ?

> [!INDICATION]
> Comparer le carré de sa longueur à la somme des carrés des deux autres longueurs.

#### Solution

Si $CDE$ était rectangle, $[DE]$, son plus long côté, serait l’hypoténuse. Les longueurs sont prises en centimètres.

$$
5{,}5^2 = 30{,}25
$$

$$
3{,}6^2+4{,}2^2 = 30{,}60
$$

Le carré de $DE$ diffère de la somme des deux autres carrés. Par contraposée du théorème de Pythagore, **le triangle $CDE$ n’est pas rectangle**.

## Exercice 2 (20 points)

La moyenne utilise toutes les valeurs. La médiane partage la série ordonnée en deux moitiés. L’étendue mesure l’écart entre les valeurs extrêmes.

### Q6

*Question 1 a)*

> [!INDICATION]
> Additionner les distances de toutes les étapes, puis diviser par le nombre d’étapes. Faire l’arrondi sur le quotient.

#### Solution

Si $D$ désigne la distance totale, la distance moyenne $\overline d$ d’une étape est

$$
\overline d = \frac{D}{7}
$$

La somme des sept distances est

$$
D = (166+188+187{,}5+200+202{,}5+119{,}5+93)\,\mathrm{km}
$$

$$
D = 1\,156{,}5\,\mathrm{km}
$$

Le quotient vaut environ $165{,}214$. Son chiffre des centièmes est $1$.

$$
\boxed{\overline d \approx 165{,}2\,\mathrm{km}}
$$

### Q7

*Question 1 b)*

> [!INDICATION]
> Classer les sept distances de la plus courte à la plus longue. Chercher la position qui laisse le même nombre de données de chaque côté.

#### Solution

Les distances ordonnées sont $(93\,;\,119{,}5\,;\,166\,;\,187{,}5\,;\,188\,;\,200\,;\,202{,}5)$ en kilomètres. Avec sept termes, le rang central est $\frac{7+1}{2}$, soit le quatrième. Il y a trois valeurs de chaque côté.

**La médiane est de 187,5 km.**

### Q8

*Question 1 c)*

> [!INDICATION]
> Relever les deux extrémités de la série ordonnée et calculer l’écart entre elles.

#### Solution

On soustrait la longueur de l’étape 7, la plus courte, à celle de l’étape 5, la plus longue.

$$
e = (202{,}5-93)\,\mathrm{km}
$$

$$
\boxed{e = 109{,}5\,\mathrm{km}}
$$

### Q9

*Question 2*

> [!INDICATION]
> Compter les lignes dont le profil est « Accidenté ». Exprimer ce nombre en proportion du nombre total d’étapes.

#### Solution

Les étapes 1, 3, 5 et 7 ont un profil accidenté, soit quatre étapes sur sept.

$$
\frac{4}{7} \approx 57{,}14\,\%
$$

Arrondi à l’unité, le pourcentage vaut $57\,\%$. **L’affirmation du journaliste est vraie.**

### Q10

*Question 3*

> [!INDICATION]
> Convertir les deux chronos en minutes avant de les soustraire. Exprimer ensuite l’écart en heures et minutes.

#### Solution

Une heure contient $60$ minutes. En minutes, le dernier a mis

$$
30\times60+12 = 1\,812
$$

Pour le vainqueur, la conversion donne

$$
28\times60+50 = 1\,730
$$

Le retard vaut donc

$$
1\,812-1\,730 = 82
$$

Ces $82$ minutes correspondent à une heure et $22$ minutes. **Le dernier a accumulé 1 h 22 min de retard.**

### Q11

*Question 4*

> [!INDICATION]
> La vitesse moyenne s’obtient en divisant la distance parcourue par la durée du trajet.

> [!INDICATION]
> La réponse est demandée en km/h. Pour obtenir la durée en heures, convertir les minutes en fraction d’heure et ajouter les heures entières.

#### Solution

La première étape mesure $166\,\mathrm{km}$. On convertit les $51$ minutes en heures.

$$
t = \left(3+\frac{51}{60}\right)\,\mathrm{h}
$$

$$
t = 3{,}85\,\mathrm{h}
$$

Avec $d$ en kilomètres et $t$ en heures, on calcule

$$
v = \frac{d}{t}
$$

$$
v = \frac{166}{3{,}85}\,\mathrm{km/h}
$$

Le quotient vaut environ $43{,}12$. À l’unité, la vitesse moyenne est

$$
\boxed{v \approx 43\,\mathrm{km/h}}
$$

> [!PIEGE]
> Dans une durée exprimée en heures décimales, les chiffres après la virgule représentent une fraction d’heure. Par exemple, $0{,}5\,\mathrm{h}$ correspond à $30$ minutes.

## Exercice 3 (21 points)

Les codages du schéma donnent accès à la trigonométrie dans $ABC$. Les longueurs ainsi obtenues permettent d’utiliser la réciproque de Thalès, puis de calculer l’aire de $ADE$.

### Q12

*Question 1*

> [!INDICATION]
> Repérer le triangle rectangle qui contient le segment $[AB]$ et l’angle de $60^\circ$.

> [!INDICATION]
> Repérer l’hypoténuse et le côté adjacent à l’angle de $60^\circ$. Choisir le rapport trigonométrique correspondant.

#### Solution

Le triangle ABC est rectangle en B. Le cosinus de l’angle $\widehat{CAB}$ est le quotient de la longueur du côté adjacent $[AB]$ par celle de l’hypoténuse $[AC]$.

$$
\cos(\widehat{CAB}) = \frac{AB}{AC}
$$

$$
AB = AC\cos(\widehat{CAB})
$$

$$
AB = 8\cos(60^\circ)\,\mathrm{cm}
$$

Le cosinus de $60^\circ$ vaut $\frac12$.

$$
\boxed{AB = 4\,\mathrm{cm}}
$$

### Q13

*Question 2*

> [!INDICATION]
> Pour démontrer un parallélisme à partir de longueurs, penser à la réciproque du théorème de Thalès. Repérer le point d’intersection des deux droites.

> [!INDICATION]
> Sur chaque droite, former le quotient de la distance entre $A$ et le point du grand triangle par la distance entre $A$ et le point du petit triangle.

#### Solution

Les points B, A et D d’une part, et C, A et E d’autre part, sont alignés dans le même ordre. Sur $(BD)$, le rapport $AD/AB$ vaut

$$
\frac{9{,}6}{4} = 2{,}4
$$

Sur $(CE)$, le rapport $AE/AC$ vaut

$$
\frac{19{,}2}{8} = 2{,}4
$$

Par égalité des rapports et d’après la réciproque du théorème de Thalès, **$(BC)$ et $(DE)$ sont parallèles**.

> [!METHODE]
> Vérifier que $A$ se trouve entre les deux points sur chacune des droites. Garder le même ordre dans les deux rapports, ici grand triangle sur petit triangle.

### Q14

*Question 3*

> [!INDICATION]
> Repérer une droite perpendiculaire à $(DB)$ grâce au codage de l’angle droit. Utiliser ensuite le parallélisme démontré à la question précédente.

#### Solution

Le codage en B donne $(DB)\perp(BC)$, puisque A est sur $(DB)$. Une droite perpendiculaire à l’une de deux parallèles est perpendiculaire à l’autre.

D’après la question précédente, $(BC)$ et $(DE)$ sont parallèles. On en déduit que **$(DB)$ est perpendiculaire à $(DE)$**.

### Q15

*Question 4*

> [!INDICATION]
> Identifier les deux côtés perpendiculaires du triangle $ADE$. L’un peut servir de base et l’autre de hauteur.

> [!INDICATION]
> Appliquer le théorème de Pythagore pour obtenir la longueur manquante. Conserver sa valeur exacte jusqu’au calcul de l’aire.

#### Solution

Comme $(AD)$ est perpendiculaire à $(DE)$, le triangle ADE est rectangle en D. On applique le théorème de Pythagore avec $[AE]$ pour hypoténuse.

$$
AE^2 = AD^2+DE^2
$$

On isole $DE^2$ puis on prend la racine carrée.

$$
DE = \sqrt{AE^2-AD^2}
$$

$$
DE = \sqrt{19{,}2^2-9{,}6^2}\,\mathrm{cm}
$$

On prend $AD$ pour longueur de la base et $DE$ pour hauteur.

$$
\mathcal A_{ADE} = \frac{AD\times DE}{2}
$$

$$
\mathcal A_{ADE} = \frac{9{,}6\sqrt{276{,}48}}{2}\,\mathrm{cm}^2
$$

Cette aire vaut environ $79{,}81\,\mathrm{cm}^2$. À l’unité, on obtient

$$
\boxed{\mathcal A_{ADE} \approx 80\,\mathrm{cm}^2}
$$

## Exercice 4 (15 points)

Dans un tracé Scratch, suivre la position, la direction et l’état du stylo. Le lutin tourne sur place et trace un segment en avançant avec le stylo baissé.

### Q16

*Partie A*

> [!INDICATION]
> Dessiner une flèche sur le premier côté parcouru. Au premier sommet atteint, prolonger cette flèche pour lire l’angle dont le lutin doit tourner.

> [!INDICATION]
> L’angle de rotation et l’angle intérieur sont supplémentaires. Refaire le raisonnement au sommet suivant et placer le déplacement entre les deux virages.

#### Solution

Le lutin avance d’abord de $40$ pixels vers la droite. Le premier virage à gauche vaut $180^\circ-140^\circ$, soit $40^\circ$. Après les $30$ pixels du côté oblique, le second vaut $180^\circ-40^\circ$, soit $140^\circ$.

L’ordre est **tourner à gauche de 40 degrés, avancer de 30, tourner à gauche de 140 degrés**. Ces trois blocs terminent la boucle.

```text
définir Motif
répéter 2 fois
    avancer de 40
    tourner à gauche de 40 degrés
    avancer de 30
    tourner à gauche de 140 degrés
```

La somme des deux rotations au premier passage vaut $180^\circ$. Le second trace les côtés opposés et rétablit la position et l’orientation initiales.

### Q17

*Partie B, question 1*

> [!INDICATION]
> Lire la touche indiquée dans le bloc événement placé tout en haut du programme de l’élève B.

#### Solution

Le premier bloc du programme B est « quand espace est pressé ». **Il faut appuyer sur la touche Espace.**

### Q18

*Partie B, question 2 a)*

> [!INDICATION]
> Suivre le programme A à partir de la fin du premier motif. Lire le bloc qui déplace le lutin avant le motif suivant.

> [!INDICATION]
> Comparer ce déplacement à la longueur du côté horizontal du parallélogramme. Tenir compte de l’état du stylo.

#### Solution

Chaque motif se termine à son point de départ, lutin orienté vers la droite. Entre deux motifs, le lutin avance de $50$ pixels avec le stylo relevé. Les bases de $40$ pixels sont donc alignées avec un écart de $10$ pixels.

**Le programme A donne la figure 1.**

### Q19

*Partie B, question 2 b)*

> [!INDICATION]
> Repérer ce que le programme B change entre deux appels à « Motif ». Suivre le point de départ et la direction séparément.

#### Solution

Le lutin part de $(0\,;\,0)$ et chaque motif le ramène à ce point. Il tourne de $40^\circ$ sur place entre deux motifs. Les neuf motifs ont donc un sommet commun et les neuf rotations totalisent un tour complet.

$$
9\times40^\circ = 360^\circ
$$

**Le programme B donne la figure 4.**

## Exercice 5 (25 points)

Un partage sans reste en lots identiques se traduit par des divisibilités. Les décompositions en facteurs premiers permettent de lister les diviseurs communs.

### Q20

*Question 1 a)*

> [!INDICATION]
> Les deux nombres se terminent par 5. Diviser plusieurs fois par 5 tant que le quotient est encore divisible par 5.

#### Solution

On divise chacun des nombres deux fois par 5. Les quotients obtenus sont 5 pour 125 et 7 pour 175. Ces deux nombres sont premiers.

$$
\boxed{125 = 5^3}
$$

$$
\boxed{175 = 5^2\times7}
$$

### Q21

*Question 1 b)*

> [!INDICATION]
> Garder les facteurs premiers présents dans les deux décompositions. Pour chacun, relever le plus petit exposant.

#### Solution

Le seul facteur premier présent dans les deux décompositions est $5$. On peut le prendre zéro, une ou deux fois, car son plus petit exposant est $2$. Zéro occurrence donne le diviseur $1$.

**Les diviseurs communs sont 1, 5 et 25.**

### Q22

*Question 1 c)*

> [!INDICATION]
> Traduire « toutes les truffes sont utilisées » et « même nombre dans chaque boîte » par une condition de divisibilité pour chaque sorte de truffes.

#### Solution

Pour $n$ boîtes, les quotients $125/n$ et $175/n$ donnent les nombres de truffes de chaque sorte dans une boîte. Ces quotients doivent être entiers. Tout diviseur commun permet ce partage, d’où le choix du plus grand.

**Le chocolatier peut préparer au maximum 25 boîtes.**

### Q23

*Question 1 d)*

> [!INDICATION]
> Répartir séparément les truffes au café et les truffes à la noix de coco entre les boîtes.

#### Solution

On divise chaque effectif par le nombre maximal de boîtes.

$$
\frac{125}{25} = 5
$$

$$
\frac{175}{25} = 7
$$

**Chaque boîte contient 5 truffes au café et 7 truffes à la noix de coco.**

### Q24

*Question 2*

> [!INDICATION]
> Calculer le volume des 12 boules. Pour utiliser la formule du sujet, commencer par obtenir le rayon à partir du diamètre.

> [!INDICATION]
> Pour la pyramide, calculer l’aire de la base carrée. Pour le pavé droit, multiplier ses trois dimensions.

> [!INDICATION]
> Écrire le volume libre comme une différence. Transformer la condition pour comparer le volume des truffes à une fraction du volume de chaque boîte.

#### Solution

Le rayon $r$ vaut $0{,}75\,\mathrm{cm}$, la moitié de $1{,}5\,\mathrm{cm}$. On multiplie le volume d’une boule par $12$.

$$
V_{\mathrm{truffes}} = 12\times\frac{4}{3}\pi r^3
$$

$$
V_{\mathrm{truffes}} = 6{,}75\pi\,\mathrm{cm}^3
$$

Ce volume vaut environ $21{,}21\,\mathrm{cm}^3$. Pour la pyramide de hauteur $h$, l’aire de la base est $c^2$, où $c$ désigne le côté du carré.

$$
V_A = \frac{c^2h}{3}
$$

$$
V_A = \frac{4{,}8^2\times5}{3}\,\mathrm{cm}^3
$$

$$
V_A = 38{,}4\,\mathrm{cm}^3
$$

Pour le pavé droit, on multiplie la longueur $L$, la largeur $\ell$ et la hauteur $h$.

$$
V_B = L\ell h
$$

$$
V_B = 5\times3{,}5\times3{,}5\,\mathrm{cm}^3
$$

$$
V_B = 61{,}25\,\mathrm{cm}^3
$$

Le volume libre vaut $V_{\text{boîte}}-V_{\mathrm{truffes}}$. En comparant le volume des truffes à cette différence puis en regroupant les termes, on obtient la condition suivante.

$$
V_{\mathrm{truffes}} > \frac{V_{\text{boîte}}}{2}
$$

| Boîte | Moitié du volume | Comparaison avec le volume des truffes |
| --- | ---: | --- |
| A | $19{,}2\,\mathrm{cm}^3$ | Le volume occupé dépasse la moitié. |
| B | $30{,}625\,\mathrm{cm}^3$ | Le volume occupé reste en dessous de la moitié. |

**Seule la boîte de type A respecte la condition.**

> [!PIEGE]
> Dans le volume d’une boule, la longueur élevée au cube est le rayon. Utiliser une longueur deux fois trop grande multiplierait le volume calculé par huit.

## Bilan

- Trier les données pour lire la médiane. Convertir les unités avant le calcul et arrondir le résultat final.
- Relever les angles droits et les alignements avant de choisir un théorème. Comparer des côtés correspondants pour appliquer la réciproque de Thalès.
- Dans Scratch, repérer la position et l’orientation après un motif entier pour prévoir ce que donnera la répétition.
- Pour former des lots identiques, chercher ce qui divise tous les stocks. Pour choisir un solide, traduire la condition en une comparaison de volumes.
