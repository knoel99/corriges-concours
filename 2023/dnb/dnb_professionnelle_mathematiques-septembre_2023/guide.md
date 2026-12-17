# DNB Professionnelle — Mathématiques (septembre) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2b043075010210a0b211de4c0ccd50359292cad4#diff-ed4e1d87a7bbc085e2e7b038416c2ddc7c44e6de2377f2cddf24c226c534cb71) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série professionnelle, session septembre 2023 : **2 heures, 100 points, calculatrice autorisée** (avec mode examen actif, ou sans mémoire « type collège »), dictionnaire interdit. Les annexes 1, 2 et 3 (pages 6 à 8) sont **à rendre avec la copie** : c'est le cas de tout le QCM (annexe 1), du graphique et du tableau de valeurs de l'exercice 3 (annexe 2) et de la capture d'écran du jeu Scratch de l'exercice 4 (annexe 3). Une consigne générale invite à laisser une trace de toute recherche même inachevée : elle est prise en compte dans la notation.

Le sujet (8 pages) est entièrement construit sur un **contexte de rugby** et couvre les grandes entrées du programme de troisième, en cinq exercices indépendants :

- **Exercice 1 (20 points)** — QCM de cinq questions, sans justification, 4 points par bonne réponse : probabilité d'un tirage équiprobable, produit en croix, fraction d'une quantité, application numérique d'une formule, remise en pourcentage ;
- **Exercice 2 (20 points)** — lecture d'un diagramme en barres (nombre de licenciés des sept principales fédérations sportives en juin 2021 : football 1 900 000, tennis 950 000, équitation 664 000, basket 515 000, judo 512 000, handball 335 000, rugby 286 000), somme, moyenne, pourcentage et problème de part ;
- **Exercice 3 (25 points)** — comparaison de deux tarifs de maillots imprimés : calcul direct, lecture graphique, expression d'une fonction linéaire, tableau de valeurs, tracé d'une droite, puis comparaison des tarifs affines $A(x) = 80x$ et $B(x) = 900 + 50x$ ;
- **Exercice 4 (16 points)** — programmation Scratch : exécuter « sur papier » un programme de déplacement (coordonnées, orientations, rotations de 90°) et choisir le programme qui mène l'avatar dans la zone grisée sans toucher les autres joueurs ;
- **Exercice 5 (19 points)** — géométrie dans un rectangle de 50 m sur 35 m : lire des longueurs, justifier $OC = 18$ m par un calcul, puis reconnaître et exploiter une égalité de rapports du théorème de Thalès pour calculer la longueur de [AC].

**Gestion du temps** : 120 minutes pour 100 points, soit un peu plus d'une minute par point. Le QCM (20 points) doit être bouclé en 20 à 25 minutes ; l'exercice 2 est du calcul direct et rapide ; réserver environ 30 minutes à l'exercice 3 (le plus lourd) et 15 minutes à chaque exercice 4 et 5, tracés compris. **Questions à ne pas manquer** : tout le QCM, Q6 à Q10 (lecture et calculs sur le diagramme), Q11 et Q14 à Q16 (tarif de l'entreprise A, calculs et tracé simples), Q20 à Q23 (soustractions et Thalès guidé).

Pour les **tracés sur les annexes**, les coordonnées indiquées dans les solutions permettent de reproduire les traits de lecture et la droite du tarif A sur l'annexe 2, puis les chemins des programmes Scratch sur l'annexe 3.

## Exercice 1 — QCM (20 points)

Sur l'annexe 1, cocher une seule case par question, sans justification. **Rappel de cours** : quand toutes les issues sont équiprobables, une probabilité s'écrit $\dfrac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$ ; une équation de la forme $\dfrac{a}{b} = \dfrac{c}{x}$ se résout par le produit en croix $a \times x = b \times c$ ; prendre une fraction d'une quantité revient à multiplier ; appliquer une remise de $t$ % revient à multiplier par $\dfrac{100-t}{100}$.

### Q1
> [!INDICATION]
> Compter d'abord les dossards bleus et le nombre total de dossards ; la probabilité d'un tirage équiprobable est le quotient des deux.

#### Solution
Le sac contient $12 + 28 + 6 + 18 = 64$ dossards, dont 28 bleus. Comme on tire un dossard au hasard, chacun des 64 dossards a la même probabilité d'être choisi.

$$P(\text{bleu}) = \frac{28}{64}$$

**La bonne réponse est $\dfrac{28}{64}$** (troisième case cochée sur l'annexe 1).

> [!PIEGE]
> Le rapport $\dfrac{28}{36}$ compare le nombre de dossards bleus au nombre de dossards d'autres couleurs. Pour calculer la probabilité demandée, on divise 28 par le nombre total de dossards, soit 64.

### Q2
> [!INDICATION]
> Partir de l'égalité $\dfrac{17}{8} = \dfrac{5}{x}$ et écrire les produits en croix sous la forme $17 \times x = \ldots$, puis isoler $x$.

#### Solution
Le produit en croix donne :

$$17 \times x = 8 \times 5$$

En divisant les deux membres par 17, on obtient :

$$x = \frac{8 \times 5}{17}$$

**La bonne opération est $8 \times 5 \div 17$** (deuxième case).

> [!METHODE]
> Pour quatre nombres non nuls, l'égalité $\dfrac{a}{b} = \dfrac{c}{x}$ donne $a \times x = b \times c$. On divise par $a$ pour obtenir $x = \dfrac{b \times c}{a}$. Ici, on divise donc par 17.

### Q3
> [!INDICATION]
> Pour trouver le nombre de joueurs écossais, prendre un cinquième de l'effectif total, donc le diviser par 5.

#### Solution
L'effectif total est de 40 joueurs et un cinquième d'entre eux sont écossais :

$$\frac{40}{5} = 8$$

**Le nombre de joueurs écossais est 8** (troisième case).

> [!PIEGE]
> Les 7 Argentins, les 6 Sud-Africains et les 10 % d'Anglais (soit 4 joueurs) permettent de vérifier la cohérence du résultat ($7 + 6 + 4 + 8 = 25$ joueurs, le reste étant français). Seul le nombre de joueurs écossais est demandé.

### Q4
> [!INDICATION]
> Remplacer $a$ et $b$ par leurs valeurs dans la formule donnée, en commençant par calculer $b^2$.

#### Solution
Avec $a = 15$ cm et $b = 9{,}3$ cm, la formule $V = 4{,}2 \times a \times b^2$ donne :

$$V = 4{,}2 \times 15 \times 9{,}3^2$$

$$V = 63 \times 86{,}49 = 5\,448{,}87$$

Le volume arrondi à l'unité est **5 449 cm³** (quatrième case).

> [!PIEGE]
> Élever $b$ au carré avant de multiplier, et arrondir seulement à la fin : $9{,}3^2 = 86{,}49$, pas $9{,}3 \times 2 = 18{,}6$.

### Q5
> [!INDICATION]
> Calculer d'abord le prix des deux places plein tarif, puis lui appliquer la remise : payer 20 % de moins, c'est payer 80 % du prix.

#### Solution
Deux places plein tarif coûtent $2 \times 38 = 76$ €. Avec une remise de 20 %, il reste à payer 80 % du prix :

$$76 \times \frac{80}{100} = 60{,}80$$

**Le prix à payer est 60,80 €** (troisième case).

> [!PIEGE]
> Le premier choix proposé, 15,20 €, est le montant de la remise ($76 \times 20\,\%$), pas le prix à payer. Toujours se demander si l'énoncé demande le montant de la baisse ou le prix final.

## Exercice 2 — Diagramme en barres (20 points)

L'exercice se fait entièrement par lecture du diagramme et calculs sur les sept valeurs étiquetées : football 1 900 000, tennis 950 000, équitation 664 000, basket 515 000, judo 512 000, handball 335 000, rugby 286 000. **Rappel de cours** : la moyenne d'une série est $\dfrac{\text{somme des valeurs}}{\text{effectif total}}$ ; un pourcentage est $\dfrac{\text{partie}}{\text{total}} \times 100$ ; pour atteindre une part visée d'un total fixé, on calcule la part visée puis on la compare à la valeur actuelle.

### Q6 (question 1)
> [!INDICATION]
> C'est une lecture directe de l'étiquette portée sous la barre « Équitation ».

#### Solution
La barre « Équitation » porte l'étiquette 664 000 : **la fédération d'équitation compte 664 000 licenciés**.

### Q7 (question 2)
> [!INDICATION]
> « Vérifier par un calcul » : additionner les sept valeurs du diagramme et comparer au total annoncé.

#### Solution
On additionne les sept valeurs lues sur le diagramme :

$$1\,900\,000 + 950\,000 + 664\,000 + 515\,000 + 512\,000 + 335\,000 + 286\,000 = 5\,162\,000$$

**Le nombre total de licenciés des sept fédérations est bien 5 162 000.**

> [!METHODE]
> Pour additionner de grands nombres sans erreur, poser l'addition par tranches de trois chiffres ou regrouper les compléments ($950\,000 + 335\,000 + 515\,000 = 1\,800\,000$ par exemple).

### Q8 (question 3)
> [!INDICATION]
> Diviser le nombre total de licenciés par le nombre de fédérations, puis comparer au nombre annoncé — sans oublier la question de l'arrondi.

#### Solution
Le nombre moyen de licenciés par fédération est :

$$\frac{5\,162\,000}{7} \approx 737\,428{,}57$$

**L'affirmation n'est pas exacte au sens strict.** La moyenne arrondie à l'unité est bien de **737 429 licenciés**.

> [!PIEGE]
> Pour vérifier l'affirmation sans arrondir, on peut multiplier le nombre annoncé par 7. On obtient $737\,429 \times 7 = 5\,162\,003$, soit trois licenciés de plus que le total du diagramme.

### Q9 (question 4)
> [!INDICATION]
> Le pourcentage demandé rapporte les licenciés de rugby (286 000) au total des sept fédérations (5 162 000), multiplié par 100.

#### Solution
$$\frac{286\,000}{5\,162\,000} \times 100 \approx 5{,}54$$

**Les licenciés de rugby représentent environ 5,5 % de l'ensemble des licenciés des sept fédérations.**

> [!METHODE]
> Simplifier le quotient avant d'appliquer les 100 : $\dfrac{286\,000}{5\,162\,000} = \dfrac{286}{5\,162}$, ce qui limite les risques d'erreur de virgule à la calculatrice.

### Q10 (question 5)
> [!INDICATION]
> Traduire d'abord l'objectif : 8 % du total fixé à 5 162 000 licenciés. Le nombre de nouveaux licenciés est l'écart entre cet objectif et l'effectif actuel de la fédération de rugby.

#### Solution
On calcule l'effectif correspondant à 8 % du total.

$$\frac{8}{100} \times 5\,162\,000 = 412\,960$$

En juin 2021, la fédération de rugby comptait 286 000 licenciés (Q9). On soustrait cet effectif de l'objectif.

$$412\,960 - 286\,000 = 126\,960$$

**La fédération de rugby doit accueillir 126 960 nouveaux licenciés pour atteindre son objectif.**

> [!PIEGE]
> Le total est supposé constant : on ne peut donc pas se contenter d'ajouter 8 % de 286 000. C'est la part du rugby dans le total de 5 162 000 qui doit valoir 8 %, d'où le calcul de 412 960 puis la soustraction.

## Exercice 3 — Deux tarifs de maillots (25 points)

L'exercice confronte deux tarifs : l'entreprise A facture 80 € par maillot sans frais, l'entreprise B facture 50 € par maillot avec 900 € de frais d'impression pour toute la commande. **Rappel de cours** : un tarif proportionnel au nombre d'articles s'écrit $p \times x$ et sa représentation graphique est une droite qui passe par l'origine ; un tarif avec forfait s'écrit $p \times x + f$ et sa droite coupe l'axe des ordonnées à $f$. Au point d'intersection des deux droites, les tarifs sont égaux. Pour une même quantité, le tarif le plus avantageux se lit sur la droite la plus basse.

### Q11 (question 1)
> [!INDICATION]
> L'entreprise A n'a aucun frais d'impression : le prix est le produit du prix unitaire par le nombre de maillots.

#### Solution
L'entreprise A facture 80 € par maillot, sans frais d'impression :

$$20 \times 80 = 1\,600$$

**Le prix de 20 maillots imprimés fournis par l'entreprise A est 1 600 €.**

### Q12 (question 2)
> [!INDICATION]
> Lecture graphique sur l'annexe 2 : partir de 20 sur l'axe horizontal, monter verticalement jusqu'à la droite « Tarif de l'entreprise B », puis rejoindre horizontalement l'axe des prix. Laisser les deux traits de lecture.

#### Solution
Sur l'annexe 2, on trace la verticale de (20 ; 0) jusqu'au point (20 ; 1 900) de la droite du tarif B, puis l'horizontale jusqu'au point (0 ; 1 900) de l'axe des prix.

**Le prix de 20 maillots fournis par l'entreprise B, lu graphiquement, est 1 900 €** (traits de lecture à laisser apparents sur l'annexe).

> [!METHODE]
> Pour lire le prix correspondant à une quantité donnée, on trace d'abord une verticale jusqu'à la droite du tarif, puis une horizontale vers l'axe des prix. Ces deux traits font partie de la réponse demandée.

### Q13 (question 3)
> [!INDICATION]
> Comparer les deux prix obtenus pour 20 maillots : 1 600 € chez A (Q11) et 1 900 € chez B (Q12).

#### Solution
Pour une commande de 20 maillots, l'entreprise A coûte 1 600 € et l'entreprise B coûte 1 900 €. Comme $1\,600 < 1\,900$, **l'entreprise A propose le tarif le plus avantageux pour 20 maillots**.

### Q14 (question 4.a)
> [!INDICATION]
> L'entreprise A ne comporte aucun forfait : son tarif est proportionnel au nombre $x$ de maillots. Tester les trois expressions proposées pour une petite valeur de $x$ peut aider à écarter les fausses.

#### Solution
Chaque maillot coûte 80 € et il n'y a aucun frais fixe : pour $x$ maillots commandés, le tarif de l'entreprise A est le produit du prix unitaire par le nombre de maillots.

**L'expression correspondante est l'Expression 3 : $80 \times x$.**

> [!PIEGE]
> L'Expression 1 (3 200) est un nombre fixe : elle ne dépend pas de $x$ et donnerait le même prix pour 10 ou pour 60 maillots. L'Expression 2 ($80 + x$) additionne un prix et une quantité, ce qui n'a pas de sens. Seul le produit $80 \times x$ traduit une facturation proportionnelle.

### Q15 (question 4.b)
> [!INDICATION]
> Multiplier chaque valeur de $x$ du tableau par 80 ; la dernière colonne (4 800 pour 60 maillots) est déjà remplie et sert de vérification.

#### Solution
On calcule $80 \times 0 = 0$, puis $80 \times 20 = 1\,600$ et $80 \times 30 = 2\,400$ ; la valeur 4 800 pour 60 maillots est donnée ($80 \times 60 = 4\,800$, cohérent). Tableau complété de l'annexe 2 :

$$
\begin{array}{l|c|c|c|c}
\text{Nombre de maillots } x & 0 & 20 & 30 & 60 \\
\hline
\text{Prix en euros} & 0 & 1\,600 & 2\,400 & 4\,800 \\
\hline
\text{Coordonnées des points} & K(0\,;0) & L(20\,;1\,600) & M(30\,;2\,400) & N(60\,;4\,800)
\end{array}
$$

### Q16 (question 4.c)
> [!INDICATION]
> Placer les quatre points du tableau dans le repère de l'annexe 2, puis tracer la droite qui les porte. Vérifier qu'elle passe par l'origine du repère.

#### Solution
On place dans le repère de l'annexe 2 les points K(0 ; 0), L(20 ; 1 600), M(30 ; 2 400) et N(60 ; 4 800), puis on trace la droite passant par ces quatre points : les quatre points sont alignés et la droite passe par l'origine du repère (point K). Cette droite représente le tarif de l'entreprise A en fonction du nombre de maillots commandés.

> [!METHODE]
> La droite représentant $80 \times x$ passe par l'origine et par N(60 ; 4 800). Si les points ne sont pas alignés, vérifier les valeurs du tableau et le placement de chaque point dans le repère.

### Q17 (question 5)
> [!INDICATION]
> Écrire les deux tarifs en fonction de $x$, chercher pour quel nombre de maillots ils sont égaux, puis comparer les deux droites de part et d'autre de ce point d'intersection.

#### Solution
Les deux tarifs sont $A(x) = 80x$ et $B(x) = 900 + 50x$. Les tarifs sont égaux lorsque :

$$80x = 50x + 900$$

$$30x = 900$$

$$x = 30$$

Pour 30 maillots, les deux entreprises coûtent $2\,400$ € ; au-delà de 30 maillots, le tarif de l'entreprise B (droite moins pentue, coefficient 50 contre 80) devient inférieur à celui de l'entreprise A. Par exemple pour 35 maillots : $A = 2\,800$ € et $B = 2\,650$ € ; pour 50 maillots : $A = 4\,000$ € et $B = 3\,400$ €.

**Pour une commande de 35 à 50 maillots, l'entreprise B propose le tarif le plus avantageux.**

> [!METHODE]
> Comparer deux tarifs affines : résoudre l'égalité des deux expressions pour trouver le point de bascule, puis conclure sur un intervalle — ici, B est plus avantageux dès que $x > 30$, ce qui couvre toute la plage 35 à 50 demandée.

> [!PIEGE]
> Un seul exemple ne suffit pas pour justifier la réponse sur tout l'intervalle. On peut aussi le faire graphiquement en observant que la droite de B reste sous celle de A pour toutes les abscisses de 35 à 50.

## Exercice 4 — Chemins Scratch (16 points)

L'exercice demande d'exécuter mentalement des programmes Scratch de déplacement sur la capture d'écran de l'annexe 3, repérée en nombre de pas sur les deux axes : l'avatar part de la mêlée au point (20 ; 20) et la zone grisée est la bande du haut, au-dessus de la droite $y = 180$. **Rappel de cours** : la commande « aller à x : … y : … » place le lutin au point de coordonnées données ; « s'orienter à 90 » l'oriente vers la droite sans le déplacer (sens des $x$ croissants) ; « avancer de $n$ pas » le déplace de $n$ dans la direction où il est orienté ; « tourner de 90° » change son orientation d'un quart de tour dans le sens indiqué par la flèche du bloc, ce qui alterne ici les déplacements horizontaux et verticaux.

### Q18 (question 1)
> [!INDICATION]
> Exécuter le programme 3 ligne à ligne en tenant à jour la position : chaque « avancer de … pas » déplace l'avatar dans la direction courante, chaque « tourner de 90° » la change d'un quart de tour.

> [!INDICATION]
> Repérer les quatre valeurs d'avancement du programme 3 (80, 80, 100, 20) et noter les coordonnées du point d'arrivée après chaque déplacement, pour pouvoir tracer la ligne en escalier à main levée.

#### Solution
L'avatar part du point de coordonnées (20 ; 20), orienté vers la droite. Les flèches du programme 3 indiquent un quart de tour à gauche, puis à droite, puis à gauche. On obtient quatre déplacements successifs.

- 80 pas vers la droite, jusqu'au point (100 ; 20) ;
- 80 pas vers le haut, jusqu'au point (100 ; 100) ;
- 100 pas vers la droite, jusqu'au point (200 ; 100) ;
- 20 pas vers le haut, jusqu'au point (200 ; 120).

Le chemin tracé à main levée sur l'annexe 3 est la ligne en escalier joignant (20 ; 20) → (100 ; 20) → (100 ; 100) → (200 ; 100) → (200 ; 120). Il s'arrête sur la croix située au point (200 ; 120) : l'avatar du programme 3 finit sur un autre joueur.

### Q19 (question 2)
> [!INDICATION]
> Les trois chemins se superposent au départ. Relever les quatre distances propres à chaque programme. Vérifier que le chemin entre dans la zone grisée et qu'aucun de ses segments ne passe par une croix.

#### Solution
**Le programme qui permet à l'avatar de gagner est le programme 2.**

Son chemin, tracé sur la capture d'écran de l'annexe 3, est la ligne en escalier joignant (20 ; 20) → (60 ; 20) → (60 ; 100) → (100 ; 100) → (100 ; 190) : les déplacements sont 40 pas vers la droite, 80 pas vers le haut, 40 pas vers la droite, 90 pas vers le haut. La dernière montée franchit le bord bas de la zone grisée (droite $y = 180$), donc l'avatar entre dans la zone, et le chemin ne passe par aucune croix : il évite tous les autres joueurs.

Les programmes 1 et 3 ne permettent pas de gagner : leurs chemins s'arrêtent respectivement sur les croix situées aux points (160 ; 80) et (200 ; 120), c'est-à-dire sur d'autres joueurs, sans atteindre la zone grisée.

> [!METHODE]
> Pour un programme de déplacement, tenir un tableau des positions successives. Relier les points dans l'ordre et vérifier chaque segment du trajet, car un obstacle peut se trouver entre deux points.

> [!JURY]
> La question demande de justifier le choix en traçant le chemin sur l'annexe : la trace graphique fait partie de la réponse attendue, au même titre que l'indication du programme choisi sur la copie.

## Exercice 5 — Thalès dans un rectangle (19 points)

La figure est un rectangle de 50 m sur 35 m : B est le coin supérieur gauche, D est sur le côté gauche à 15 m du coin inférieur gauche, les points O, C, D sont alignés horizontalement, A est sur le segment [OB] et le segment [AC] est vertical. **Rappel de cours** : dans un triangle, si un point d'un côté et un point d'un autre côté sont reliés par une droite parallèle au troisième côté (configuration de Thalès), les rapports des longueurs correspondants sont égaux — avec les notations du sujet, $\dfrac{OC}{OD} = \dfrac{OA}{OB} = \dfrac{AC}{BD}$.

### Q20 (question 1)
> [!INDICATION]
> Les longueurs verticales se lisent sur le côté gauche du rectangle. La hauteur totale est de 35 m et D se trouve à 15 m du bas. La longueur BD est l'écart entre les deux niveaux.

#### Solution
D'après la figure, le point D est situé sur le côté gauche du rectangle, à 15 m du coin inférieur gauche, et la hauteur totale du terrain est de 35 m :

$$BD = 35 - 15 = 20$$

**La longueur du segment [BD] est 20 m.**

### Q21 (question 2)
> [!INDICATION]
> Les longueurs horizontales se lisent sur le bord bas du rectangle : la verticale issue de C est à 22 m du coin gauche, celle issue de O à 10 m du bord droit, sur une largeur totale de 50 m.

#### Solution
Le pied de la verticale issue de C est à 22 m du coin inférieur gauche et le pied de la verticale issue de O est à 10 m du coin inférieur droit, sur une largeur totale de 50 m :

$$OC = 50 - 22 - 10 = 18$$

**La longueur du segment [OC] est bien 18 mètres.**

> [!PIEGE]
> Le « 10 mètres » de la figure est mesuré depuis la verticale issue de O jusqu'au bord droit du rectangle, pas depuis C : il faut retrancher les deux écartements au bord bas, d'où la soustraction $50 - 22 - 10$.

### Q22 (question 3.a)
> [!INDICATION]
> Dans le triangle ODB, A est sur [OB], C sur [OD] et (AC) est parallèle à (BD). Associer les côtés correspondants des triangles OAC et OBD et garder le même ordre dans chaque rapport.

#### Solution
Dans le triangle ODB, le point A est sur le côté [OB], le point C est sur le côté [OD] et les droites (AC) et (BD) sont parallèles. Le théorème de Thalès donne l'égalité des rapports des longueurs des côtés correspondants :

$$\frac{OC}{OD} = \frac{AC}{BD}$$

**La bonne égalité est la première des quatre propositions : $\dfrac{OC}{OD} = \dfrac{AC}{BD}$.**

> [!PIEGE]
> Dans la quatrième proposition, $\dfrac{OD}{OC} = \dfrac{OA}{OB}$, seul le premier rapport est inversé. Pour garder le même ordre des deux côtés, il faut écrire $\dfrac{OC}{OD} = \dfrac{OA}{OB}$.

### Q23 (question 3.b)
> [!INDICATION]
> Il manque la longueur OD pour exploiter l'égalité. La déduire de la largeur du rectangle et de la distance de O au bord droit. Puis remplacer les trois longueurs connues dans l'égalité de Thalès et isoler AC par le produit en croix.

#### Solution
Le rectangle mesure 50 m de large. Comme D est sur le bord gauche et O à 10 m du bord droit, $OD = 50 - 10 = 40$ m.

D'après le théorème de Thalès (égalité de la question 3.a) :

$$\frac{OC}{OD} = \frac{AC}{BD}$$

On effectue le produit en croix, puis on divise les deux membres par $OD$.

$$
\begin{aligned}
OD \times AC &= OC \times BD \\
AC &= \frac{OC \times BD}{OD} \\
   &= \frac{18 \times 20}{40} \\
   &= \frac{360}{40} \\
   &= 9.
\end{aligned}
$$

**La longueur du segment [AC] est 9 m.**

> [!METHODE]
> Multiplier le numérateur de chaque fraction par le dénominateur de l'autre. Ici, $AC$ est multiplié par $OD$. Pour isoler $AC$, on divise donc le produit $OC \times BD$ par $OD$.

> [!JURY]
> La consigne « en donnant toutes les étapes du calcul » demande de détailler le calcul à partir de l'égalité de Thalès. Penser à préciser l'unité dans la réponse.

## Bilan

**Méthodes à retenir** :

- **QCM** : probabilité d'un tirage équiprobable = cas favorables / cas possibles ; produit en croix pour $\dfrac{a}{b} = \dfrac{c}{x}$ ; fraction d'une quantité ; remise de $t$ % = multiplier par $\dfrac{100-t}{100}$. Aucune justification demandée, mais chaque réponse doit être vérifiée par un calcul au brouillon.
- **Statistiques** : moyenne = total / effectif ; pourcentage = partie / total × 100 ; une part visée d'un total fixé se calcule avant d'être comparée à la valeur actuelle (Q10 : 8 % de 5 162 000, puis soustraction).
- **Tarifs et graphiques** : tarif proportionnel $p \times x$ (droite par l'origine) contre tarif avec forfait $p \times x + f$ (ordonnée à l'origine $f$) ; repérer l'intersection des deux droites ($x = 30$ ici), puis regarder laquelle est la plus basse de chaque côté.
- **Scratch** : exécuter un programme en tenant un tableau des positions successives ; les blocs « tourner de 90° » alternent les déplacements horizontaux et verticaux ; vérifier que le chemin entre dans la zone grisée en évitant les obstacles sur tout le trajet.
- Pour appliquer le **théorème de Thalès**, repérer les deux triangles et les côtés parallèles. Écrire les rapports des côtés correspondants dans le même ordre, ici du petit triangle OAC au grand triangle OBD. Utiliser le produit en croix, puis donner la longueur avec son unité.

**Prérequis à revoir** si une question a résisté : calcul de probabilité simple, opérations sur les grands nombres et arrondis, représentation graphique d'une fonction linéaire et d'une fonction affine, exécution de programmes Scratch (coordonnées, orientations), théorème de Thalès en configuration « triangle ».

**Questions classiques transposables** : Q8 (moyenne avec arrondi à justifier), Q15 à Q17 (tableau de valeurs, droite passant par l'origine, point de bascule entre deux tarifs), Q22 à Q23 (reconnaître la bonne égalité de Thalès parmi quatre propositions, puis calculer la longueur manquante) — ce couple « reconnaître puis exploiter » est un grand classique des sujets de brevet.
