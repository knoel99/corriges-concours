# DNB Professionnelle — Mathématiques — Antilles, Guyane 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f523298d50bc3570f6da7e94cdfd9b8feed426ae#diff-59670c31bd27e4b36d4e05e094f1b25490f8ab45b43dbd549e3f5b160e0b37b0) |

## Présentation du sujet

Diplôme national du brevet (DNB), série professionnelle, épreuve de mathématiques, session 2026 Antilles, Guyane (code 26PROMATAG1). Durée 2 h, coefficient 2, sujet de 10 pages ; les pages 9 et 10 (annexes 1 et 2) sont à rendre avec la copie. Thème général : le basket.

**Découpage et notions mobilisées** — deux parties, 27 questions au total (Q1 à Q27) :

- **Partie 1 — Automatismes** (6 points, 20 min, calculatrice interdite) : Q1 à Q9, réponses directes sans justification. Notions : puissance (Q1), notation scientifique (Q2), moyenne (Q3), médiane (Q4), fraction d'une quantité (Q5), vitesse moyenne (Q6), proportionnalité et aires (Q7), conversion d'unités et soustraction (Q8), pourcentage d'augmentation et coefficient multiplicateur (Q9).
- **Partie 2 — Raisonnement et résolution de problèmes** (14 points, 1 h 40, calculatrice autorisée, rédaction notée sur 2 points) : quatre exercices. **Exercice 1** (3 points, Q10–Q12) : théorème de Pythagore, triangle rectangle, angles complémentaires, trigonométrie (sinus), lecture d'angle et comparaison à un intervalle. **Exercice 2** (2,5 points, Q13–Q16) : effectifs, fréquences en pourcentage, tableau à compléter, diagramme circulaire, comparaison d'une proportion à un quart. **Exercice 3** (4 points, Q17–Q25) : fonction linéaire et fonction affine (tarifs), tableau de valeurs, représentation graphique, lecture d'intersection, équation du type $ax = bx + c$, comparaison de deux expressions. **Exercice 4** (2,5 points, Q26–Q27) : probabilité (effectif favorable / effectif total), calcul de recette, de dépenses et de bénéfice.

**Difficulté et gestion du temps** : la partie 1 impose environ 2 minutes par question, sans calculatrice — aller vite, ne pas justifier. En partie 2, compter environ 25 minutes par exercice ; les questions graphiques (Q21, Q22) se préparent au brouillon (points et traits de lecture). **Questions abordables à ne pas laisser passer** : Q2, Q4, Q5, Q6, Q8 (calculs immédiats), Q13, Q17, Q18, Q23, Q26 (formules directes), Q10 (géométrie évidente). **Questions plus délicates** : Q12 (bien distinguer angle au sol et angle au sommet), Q15 (légende du diagramme circulaire), Q22 (lecture graphique), Q25 (trois cas à discuter).

**Mode d'emploi de ce corrigé** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement ouvrir la solution.

## Partie 1 — Automatismes (6 points · 20 min · calculatrice interdite)

**Rappel de cours.**

- Pour un entier $n \geq 1$, on a $a^n = \underbrace{a \times a \times \cdots \times a}_{n \text{ facteurs}}$. Pour $a \neq 0$, on a aussi $a^0 = 1$.
- La notation scientifique d'un nombre positif non nul est $x = a \times 10^n$ avec $1 \leq a < 10$ et $n$ entier relatif.
- La moyenne est $\bar{x} = \frac{\text{somme des valeurs}}{\text{effectif total}}$. Pour la médiane d'une série ordonnée, on prend la valeur centrale (effectif impair) ou la demi-somme des deux valeurs centrales (effectif pair).
- La vitesse moyenne est $v = \frac{d}{t}$. L'aire d'un rectangle vaut $L \times \ell$.
- Augmenter une quantité de $t\ \%$ revient à la multiplier par $1 + \frac{t}{100}$.

### Q1
> [!INDICATION]
> Dans $4^5$, quel nombre est la base et que compte l'exposant ?

> [!INDICATION]
> Multiplier ensuite par 3, puis calculer la valeur de chacune des quatre propositions pour repérer l'égalité.

#### Solution
$$4^5 = 4 \times 4 \times 4 \times 4 \times 4$$
$$3 \times 4^5 = 3 \times 4 \times 4 \times 4 \times 4 \times 4$$
$$3 \times 4^5 = 3\,072$$
Valeur des propositions : A : $3 \times 4 \times 5 = 60$ ; B : $3 \times 4 \times 4 \times 4 \times 4 \times 4 = 3\,072$ ; C : $3 \times (4+4+4+4+4) = 3 \times 20 = 60$ ; D : $3 \times 5 \times 5 \times 5 \times 5 = 3 \times 5^4 = 1\,875$.
$$\boxed{\text{Réponse B}\quad 3 \times 4 \times 4 \times 4 \times 4 \times 4}$$

> [!METHODE]
> Puissance contre somme : $4^5$ (produit de cinq 4) n'est pas $4+4+4+4+4 = 20$ ni $4 \times 5 = 20$.

### Q2
> [!INDICATION]
> En notation scientifique, un seul chiffre non nul figure avant la virgule.

> [!INDICATION]
> Décaler la virgule de 1 200 000 pour faire apparaître 1,2, et compter le nombre de rangs de décalage.

#### Solution
$$1\,200\,000 = 1{,}2 \times 10^{6}$$
$$\boxed{1{,}2 \times 10^{6}}$$

### Q3
> [!INDICATION]
> La moyenne d'une série est le quotient de la somme des valeurs par l'effectif total (ici 5 notes).

#### Solution
$$\frac{11 + 10 + 16 + 9 + 20}{5}$$
$$\frac{11 + 10 + 16 + 9 + 20}{5} = \frac{66}{5}$$
$$\frac{66}{5} = 13{,}2$$
La moyenne des notes est $\boxed{13{,}2}$.

### Q4
> [!INDICATION]
> Ranger les valeurs par ordre croissant (c'est déjà le cas ici) et repérer la valeur du milieu.

> [!INDICATION]
> Avec 11 valeurs (effectif impair), la médiane est la 6e valeur.

#### Solution
Les 11 tailles étant rangées dans l'ordre croissant, la médiane est la 6e valeur :
$$\boxed{1{,}89 \text{ m}}$$

> [!PIEGE]
> Ne pas confondre médiane (valeur centrale) et moyenne (somme/effectif) : la moyenne de ces tailles serait $\frac{20{,}43}{11} \approx 1{,}86$ m, valeur proche mais distincte.

### Q5
> [!INDICATION]
> « Le quart » d'un nombre, c'est ce nombre divisé par 4.

#### Solution
$$\frac{20}{4} = 5$$
$$\boxed{5}$$

### Q6
> [!INDICATION]
> La vitesse moyenne est le quotient de la distance parcourue par la durée du parcours.

> [!INDICATION]
> Vérifier la cohérence des unités : des kilomètres et des heures donnent des km/h.

#### Solution
$$v = \frac{d}{t} = \frac{240 \text{ km}}{3 \text{ h}}$$
$$\boxed{v = 80 \text{ km/h}}$$

> [!METHODE]
> $v = \frac{d}{t}$, donc aussi $d = v \times t$ et $t = \frac{d}{v}$ : toujours préciser l'unité du résultat.

### Q7
> [!INDICATION]
> Un carreau a pour dimensions 10 cm et 10 cm ; la surface à carreler mesure 80 cm sur 90 cm (dimensions de l'énoncé).

> [!INDICATION]
> Le nombre de carreaux est le quotient de l'aire de la surface par l'aire d'un carreau ; on peut aussi compter les carreaux en longueur et en largeur.

#### Solution
Aire d'un carreau : $10 \times 10 = 100$ cm². Aire de la surface : $80 \times 90 = 7\,200$ cm².
$$\frac{80 \times 90}{10 \times 10} = \frac{7\,200}{100}$$
$$\frac{7\,200}{100} = 72$$
$$\boxed{72 \text{ carreaux}}$$

> [!METHODE]
> Le quotient des aires donne ici le nombre exact de carreaux, car 90 cm et 80 cm sont des multiples de 10 cm. On peut vérifier en comptant 8 rangées de 9 carreaux.

### Q8
> [!INDICATION]
> Convertir les deux hauteurs dans la même unité (par exemple en centimètres) avant de soustraire.

#### Solution
$$2{,}50 \text{ m} = 250 \text{ cm}$$
$$250 - 170 = 80$$
$$\boxed{80 \text{ cm} = 0{,}80 \text{ m}}$$

### Q9
> [!INDICATION]
> Augmenter un prix de 40 %, c'est le multiplier par le coefficient multiplicateur $1 + \frac{40}{100}$.

> [!INDICATION]
> Le calcul demandé est ce produit ; le nouveau prix s'en déduit directement.

#### Solution
$$1 + \frac{40}{100} = 1{,}4$$
$$20 \times 1{,}4 = 28$$
Le calcul est $20 \times 1{,}4$ (ou $20 + 20 \times 0{,}40$) ; le nouveau prix est $\boxed{28 \text{ euros}}$.

> [!PIEGE]
> $40\ \%$ de 20 € vaut 8 € : c'est l'augmentation, pas le nouveau prix. Ne pas confondre les deux.

## Partie 2 — Raisonnement et résolution de problèmes (14 points · 1 h 40)

**Exercice 1 — Panneau de basket (3 points).** Le segment [PO] représente la hauteur du point P au-dessus du sol. Le segment [PE] représente l'échelle dont le pied E est au sol. On donne PE = 3,30 m et PO = 3,05 m.

**Rappel de cours.** Théorème de Pythagore : dans un triangle rectangle en O, $PE^2 = PO^2 + OE^2$ (le plus grand côté est l'hypoténuse). Angles complémentaires : dans un triangle rectangle, les deux angles aigus ont pour somme 90°. Trigonométrie : $\sin(\widehat{E}) = \frac{\text{côté opposé}}{\text{hypoténuse}}$, $\cos(\widehat{E}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$, $\tan(\widehat{E}) = \frac{\text{opposé}}{\text{adjacent}}$.

### Q10 — Exercice 1, question 1
> [!INDICATION]
> Observer le codage de l'angle entre [PO] et [OE] au point O.

#### Solution
Le petit carré en O indique que les droites (PO) et (OE) sont perpendiculaires.
$$\boxed{\text{OPE est un triangle rectangle en O}}$$

### Q11 — Exercice 1, question 2
> [!INDICATION]
> Appliquer le théorème de Pythagore dans le triangle rectangle en O : [PE] est l'hypoténuse, exprimer $OE^2$ en fonction de $PE^2$ et $PO^2$.

> [!INDICATION]
> Calculer avec les valeurs de l'énoncé, puis arrondir au centième de mètre.

#### Solution
Dans le triangle OPE rectangle en O, [PE] est l'hypoténuse. D'après le théorème de Pythagore, $PE^2 = PO^2 + OE^2$. On en déduit
$$OE^2 = PE^2 - PO^2$$
$$OE^2 = 3{,}30^2 - 3{,}05^2$$
$$OE^2 = 10{,}89 - 9{,}3025$$
$$OE^2 = 1{,}5875$$
$$OE = \sqrt{1{,}5875} \approx 1{,}26$$
$$\boxed{OE \approx 1{,}26 \text{ m}}$$

> [!PIEGE]
> Ne pas écrire $OE = PE - PO$ : dans un triangle rectangle, on passe par les carrés des longueurs, pas par une différence de longueurs.

### Q12 — Exercice 1, question 3
> [!INDICATION]
> Dans un triangle rectangle, les deux angles aigus sont complémentaires : l'angle au sommet E se déduit de l'angle au sommet P donné (22,4°).

> [!INDICATION]
> L'angle formé par l'échelle et le sol est l'angle de sommet E ; le comparer à l'intervalle recommandé [73° ; 77°] et conclure.

#### Solution
$$\widehat{OEP} = 90° - \widehat{OPE}$$
$$\widehat{OEP} = 90° - 22{,}4°$$
$$\widehat{OEP} = 67{,}6°$$
Pour vérifier, on utilise $\sin(\widehat{OEP}) = \frac{PO}{PE}$. En gardant le quotient $\frac{3{,}05}{3{,}30}$ sans l'arrondir, on retrouve $\widehat{OEP} \approx 67{,}6^\circ$ au dixième de degré.
La condition exige $73° \leq \widehat{OEP} \leq 77°$ ; or $67{,}6° < 73°$ :
$$\boxed{\text{La condition de sécurité n'est pas respectée.}}$$

> [!PIEGE]
> L'angle entre l'échelle et le sol a pour sommet E. Plus l'échelle est proche de la verticale, plus cet angle est grand. Ici, 67,6° est inférieur au minimum de 73°. L'échelle n'est donc pas assez redressée.

**Exercice 2 — Euro de basket 2025 (2,5 points).** 4 groupes de 6 équipes de 12 joueurs. Annexe 1 (page 9, à rendre) : tableau des zones géographiques des clubs (France 12, Europe hors France 200, Amérique du Nord …, autres continents 44) et diagramme circulaire à légender.

**Rappel de cours.** Effectif total = somme des effectifs. La fréquence d'une catégorie est $f = \frac{\text{effectif de la catégorie}}{\text{effectif total}}$. Pour l'écrire sous la forme $p\,\%$, on calcule $p = 100 \times f$. Dans un diagramme circulaire, l'angle de chaque secteur est proportionnel à l'effectif (ou au pourcentage) de la catégorie. Un quart d'un effectif, c'est $25\ \%$ de cet effectif.

### Q13 — Exercice 2, question 1
> [!INDICATION]
> Multiplier les trois nombres : 4 groupes, 6 équipes par groupe, 12 joueurs par équipe.

#### Solution
$$4 \times 6 \times 12 = 288$$
$$\boxed{288 \text{ joueurs au total}}$$

### Q14 — Exercice 2, question 2
> [!INDICATION]
> Le total du tableau vaut 288 (Q13) ; retrancher la somme des trois zones déjà connues (12 + 200 + 44) pour trouver la zone manquante.

#### Solution
$$12 + 200 + 44 = 256$$
$$288 - 256 = 32$$
$$\boxed{\text{Amérique du Nord} = 32 \text{ joueurs}}$$
$$\boxed{\text{Total} = 288}$$

### Q15 — Exercice 2, question 3
> [!INDICATION]
> Convertir chaque effectif en pourcentage de l'effectif total 288.

> [!INDICATION]
> Apparier chaque secteur du diagramme circulaire à la zone de même pourcentage : le plus grand secteur correspond au plus grand pourcentage.

#### Solution
$$\frac{12}{288} \approx 4{,}2\ \%$$
$$\frac{200}{288} \approx 69{,}4\ \%$$
$$\frac{32}{288} \approx 11{,}1\ \%$$
$$\frac{44}{288} \approx 15{,}3\ \%$$
Les angles des secteurs sont proportionnels aux effectifs. Sur l'annexe 1, on part du rayon vertical dirigé vers le haut et on suit le sens des aiguilles d'une montre.

- En haut, pour le petit secteur bleu uni, **France** (12 joueurs).
- En bas à droite, pour le grand secteur à rayures obliques, **Pays européens excepté la France** (200 joueurs).
- À gauche, pour le secteur à points, **Amérique du Nord** (32 joueurs).
- En haut à gauche, pour le secteur à maillage fin, **Autres continents** (44 joueurs).

> [!METHODE]
> Dans un diagramme circulaire, ne jamais inventer l'angle d'un secteur : il vaut $\frac{\text{effectif}}{\text{total}} \times 360°$.

### Q16 — Exercice 2, question 4
> [!INDICATION]
> « Un quart » signifie 25 % : calculer un quart de 288 et comparer à l'effectif de la zone Amérique du Nord.

#### Solution
$$\frac{1}{4} \times 288 = 72$$
D'après la Q14, 32 joueurs viennent d'un club d'Amérique du Nord. Leur proportion est
$$\frac{32}{288} \approx 11{,}1\ \%$$
$32 \neq 72$ et $11{,}1\ \% \neq 25\ \%$ :
$$\boxed{\text{Le supporter a tort.}}$$

> [!PIEGE]
> Ne pas confondre « un quart des joueurs » (72 joueurs, 25 %) et la zone Amérique du Nord (32 joueurs, ≈ 11 %).

**Exercice 3 — Deux tarifs (4 points).** Tarif 1 : 20 € le match. Tarif 2 : carte annuelle de 80 € puis 12 € le match. On note $x$ le nombre de matchs. Annexe 2 (page 10, à rendre) : tableau des prix du tarif 1 (points A(3 ; …), B(5 ; …), C(12 ; …)) et repère graphique.

**Rappel de cours.** Fonction linéaire : $f(x) = ax$ (représentée par une droite passant par l'origine). La droite représentant une fonction affine $g(x) = ax + b$ a pour ordonnée à l'origine $b$. Elle passe par l'origine exactement lorsque $b = 0$.

Pour résoudre $ax = bx + c$, on regroupe les termes en $x$ d'un même côté. Pour vérifier les coordonnées de l'intersection, on résout $f(x) = g(x)$ pour trouver l'abscisse, puis on calcule le prix correspondant.

### Q17 — Exercice 3, question 1
> [!INDICATION]
> Tarif 1 : 20 € par match ; calculer le prix de 5 matchs.

#### Solution
$$5 \times 20 = 100$$
$$\boxed{100 \text{ euros}}$$

### Q18 — Exercice 3, question 2
> [!INDICATION]
> Tarif 2 : un coût fixe de 80 € (la carte) puis 12 € par match ; calculer pour 5 matchs et conclure.

#### Solution
$$80 + 5 \times 12 = 80 + 60$$
$$80 + 60 = 140$$
$$\boxed{140 \text{ euros}}$$

### Q19 — Exercice 3, question 3
> [!INDICATION]
> Dans le tarif 2, repérer le coût fixe (la carte) et le coût proportionnel au nombre de matchs ; l'expression cherchée est de la forme « coût fixe + coût par match × x ».

#### Solution
Pour $x$ matchs, on paie une seule fois la carte de 80 € et $12x$ euros pour les billets.
$$\boxed{\text{Réponse B : } 12x + 80}$$

> [!PIEGE]
> La réponse A, $80x + 12$, inverse la part fixe et le prix par match. La réponse C, $12 + x + 80$, additionne 12 et le nombre de matchs. La réponse D, $92x = (80 + 12)x$, ferait payer la carte à chaque match.

### Q20 — Exercice 3, question 4
> [!INDICATION]
> Le tarif 1 revient à payer 20 € par match : appliquer $20x$ aux trois abscisses 3, 5 et 12.

#### Solution

Pour chaque colonne de l'annexe 2, on multiplie le nombre de matchs par 20.

$$
\begin{array}{l|ccc}
\text{Point} & A & B & C \\
\hline
\text{Nombre de matchs} & 3 & 5 & 12 \\
\text{Prix en euros} & 60 & 100 & 240
\end{array}
$$

### Q21 — Exercice 3, question 5
> [!INDICATION]
> Sur le repère de l'annexe 2, placer chaque point d'abscisse le nombre de matchs et d'ordonnée le prix correspondant (Q20) ; la droite $D_1$ passe par l'origine et par ces points.

#### Solution
Sur l'annexe 2, deux graduations numérotées consécutives sont espacées de 1 match en abscisse et de 20 € en ordonnée. On place $B(5\,;100)$ et $C(12\,;240)$, puis on trace à la règle la droite $D_1$ passant par B et C. Elle passe aussi par l'origine et par le point $A(3\,;60)$ déjà placé, car son équation est $y = 20x$.

### Q22 — Exercice 3, question 6
> [!INDICATION]
> La droite $D_2$ (tarif 2) est déjà tracée ; repérer son intersection avec $D_1$ et lire les coordonnées de ce point avec des traits de lecture apparents.

#### Solution
Depuis l'intersection de $D_1$ et $D_2$, on trace en pointillés la verticale jusqu'à la graduation 10 de l'axe des abscisses et l'horizontale jusqu'à la graduation 200 de l'axe des ordonnées. On laisse ces deux traits visibles sur l'annexe 2. Les coordonnées lues sont
$$\boxed{(10; 200)}$$
(ce que confirmera le calcul exact de Q23).

> [!METHODE]
> Sur un graphique, toujours laisser apparents les traits de lecture (pointillés jusqu'aux axes) : ce sont eux qui justifient les coordonnées lues.

### Q23 — Exercice 3, question 7
> [!INDICATION]
> Résoudre $20x = 12x + 80$ : soustraire $12x$ aux deux membres, puis diviser par le coefficient de $x$.

#### Solution
$$20x = 12x + 80$$
$$20x - 12x = 80$$
$$8x = 80$$
$$x = 10$$
$$\boxed{x = 10}$$

### Q24 — Exercice 3, question 8
> [!INDICATION]
> Relire la solution de l'équation de Q23 et l'interpréter dans le contexte (nombre de billets).

#### Solution
L'égalité $20x = 12x + 80$ a lieu pour $x = 10$ :
$$\boxed{\text{Les deux tarifs sont égaux pour 10 matchs (10 billets).}}$$

### Q25 — Exercice 3, question 9
> [!INDICATION]
> Calculer l'économie réalisée sur chaque billet avec le tarif 2. La comparer, pour l'ensemble des billets achetés, au prix de la carte.

#### Solution
Avec le tarif 2, chaque billet coûte $20 - 12 = 8$ euros de moins. Il faut donc $80 \div 8 = 10$ billets pour compenser le prix de la carte. Avant ce seuil, l'économie sur les billets est inférieure à 80 €. Au-delà, elle dépasse 80 €.

- pour $x < 10$ matchs : le **tarif 1** est plus avantageux ;
- pour $x = 10$ matchs : les deux tarifs sont équivalents (200 €) ;
- pour $x > 10$ matchs : le **tarif 2** est plus avantageux.

> [!METHODE]
> Sur le graphique, la droite la plus basse indique le tarif le moins cher pour un nombre de matchs donné. Les deux droites se croisent une seule fois, au nombre de matchs pour lequel les prix sont égaux.

**Exercice 4 — Tombola (2,5 points).** 500 tickets à 4 € l'unité. Lots : 1 week-end au bord de la mer (200 €), 4 cartes d'abonnement (80 € l'unité), 10 maillots (25 € l'unité), 15 billets de match (20 € l'unité). 470 tickets sont perdants.

**Rappel de cours.** Probabilité d'un événement : $P = \frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$ (équiprobabilité). Bénéfice = recette totale − dépenses totales.

### Q26 — Exercice 4, question 1
> [!INDICATION]
> Compter les billets gagnants : soit les lots un par un (1 + 4 + 10 + 15), soit par différence avec les perdants (500 − 470).

> [!INDICATION]
> La probabilité de gagner est le quotient du nombre de billets gagnants par le nombre total de tickets.

#### Solution
$$1 + 4 + 10 + 15 = 30$$
$$500 - 470 = 30$$
Chaque ticket a la même probabilité d'être choisi parmi les 500 tickets.
$$P(\text{gagner un lot}) = \frac{30}{500}$$
$$\frac{30}{500} = \frac{3}{50}$$
$$\frac{3}{50} = 0{,}06$$
$$\boxed{P(\text{gagner un lot}) = 0{,}06 = 6\ \%}$$

### Q27 — Exercice 4, question 2
> [!INDICATION]
> Recette = nombre de tickets vendus × prix d'un ticket. Dépenses = valeur totale des lots (somme des valeurs de tous les lots).

> [!INDICATION]
> Bénéfice = recette − dépenses ; comparer ce bénéfice à 800 € et conclure.

#### Solution
Recette :
$$500 \times 4 = 2\,000 \text{ euros}$$
Valeur totale des lots :
$$4 \times 80 = 320$$
$$10 \times 25 = 250$$
$$15 \times 20 = 300$$
$$200 + 320 + 250 + 300 = 1\,070 \text{ euros}$$
Bénéfice :
$$2\,000 - 1\,070 = 930 \text{ euros}$$
Le bénéfice de 930 € dépasse les 800 € visés. **L'objectif est atteint.**

> [!PIEGE]
> Ne pas confondre recette (2 000 €) et bénéfice (930 €) : le bénéfice s'obtient en retirant la valeur des lots.

## Bilan

**Méthodes à retenir** :

- **Automatismes** : développer une puissance avant de calculer ; notation scientifique (un seul chiffre non nul avant la virgule) ; moyenne = somme/effectif, médiane = valeur centrale pour un effectif impair ; $v = \frac{d}{t}$ ; nombre de carreaux sans découpe = quotient d'aires de même unité ; coefficient multiplicateur d'une augmentation de $t\ \%$ : $1 + \frac{t}{100}$ (Q1–Q9).
- **Géométrie** : reconnaître un triangle rectangle (vertical/horizontal) ; Pythagore avec l'hypoténuse au carré ; angles aigus complémentaires ; l'angle « échelle/sol » est au sommet E, et la sécurité se lit en comparant cet angle à l'intervalle [73° ; 77°] (Q10–Q12).
- **Statistiques** : effectif total, fréquences en %, diagramme circulaire (secteur proportionnel à l'effectif), comparaison d'une proportion à un quart = 25 % (Q13–Q16).
- **Fonctions et équations** : tarif linéaire $20x$ contre tarif affine $12x + 80$ ; tableau de valeurs, droite passant par l'origine, lecture d'intersection $(10 ; 200)$, résolution de $20x = 12x + 80$ ($x = 10$), comparaison des économies sur les billets avec le prix de la carte (Q17–Q25).
- **Probabilités et gestion** : $P = \frac{\text{favorables}}{\text{total}}$ (30/500 = 6 %) ; bénéfice = recette − valeur des lots (2 000 − 1 070 = 930 € ≥ 800 €) (Q26–Q27).

**Prérequis à revoir** : puissances, notation scientifique, moyenne/médiane, vitesse moyenne, aires, pourcentage ; théorème de Pythagore et trigonométrie du triangle rectangle ; statistiques (effectifs, fréquences, diagramme circulaire) ; fonctions linéaire/affine, équations du premier degré, lecture graphique ; probabilité et calcul d'un bénéfice.

**Questions classiques transposables à d'autres sujets** : Q1 (puissance), Q2 (notation scientifique), Q4 (médiane), Q6 (vitesse), Q9 (coefficient multiplicateur), Q11 (Pythagore), Q12 (angles complémentaires et condition), Q15 (diagramme circulaire), Q19 (modéliser un tarif par une expression affine), Q22–Q25 (intersection graphique, équation, comparaison de tarifs), Q26 (probabilité), Q27 (bénéfice).
