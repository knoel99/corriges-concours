# DNB Générale — Mathématiques — Amérique du Nord 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1b9f8b798a7b83a5380107aeb8584ec9004d5d6f#diff-fbe27ef7607e0c47f9ea4577f796bac2ec46382aa1d8f9794b06f0b09a9f5aa3) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet d'Amérique du Nord (code 24GENMATAN1, durée 2 h 00, 100 points, 8 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix : 20 + 20 + 20 + 21 + 19 points.

**Découpage et notions mobilisées** :

- **Exercice 1 (20 points)** — cinq affirmations vrai/faux : statistiques (moyenne, médiane d'une série), vitesse moyenne et conversion d'unités, probabilité dans un tirage équiprobable, homothétie (effet du rapport sur les longueurs et les aires) ;
- **Exercice 2 (20 points)** — un programme de calcul à deux branches : vérification sur un exemple, évaluation avec un nombre négatif, expression littérale du résultat, zéros (règle du produit nul), développement et réduction (double distributivité) ;
- **Exercice 3 (20 points)** — trois tarifs de cinéma modélisés par trois fonctions (linéaire, affine, constante) : proportionnalité, lecture graphique, comparaison de tarifs et budgets ;
- **Exercice 4 (21 points)** — une terrasse en béton de hauteur 15 cm : théorème de Pythagore, périmètre, volume d'un prisme, partage proportionnel (ratio), achat optimal de pots de peinture (coût minimum, offre promotionnelle) ;
- **Exercice 5 (19 points)** — partie A : géométrie sur une figure codée (caractérisation du triangle équilatéral, angles opposés par le sommet, angles alternes-internes) ; partie B : lecture d'un programme de tracé par blocs (type Scratch), variable, pas, grille.

**Difficulté et gestion du temps** : 2 h pour cinq exercices indépendants, soit environ 20 à 25 minutes par exercice (un peu plus pour les exercices 4 et 5). Toutes les questions rapportent des points et beaucoup sont très rapides : ne pas rester bloqué. **Questions abordables à ne pas laisser passer** : les cinq affirmations de l'exercice 1 (justifications courtes), les questions 1 à 3 de l'exercice 2, les questions 1 à 4 de l'exercice 3, les questions 3b et 3c de l'exercice 4, la question 4 de la partie B de l'exercice 5.

## Exercice 1 (20 points) — cinq affirmations

**Rappel de cours** : la moyenne d'une série est la somme des valeurs divisée par l'effectif total ; la médiane d'une série de $n$ valeurs est, après tri par ordre croissant, la valeur du milieu (moyenne des deux valeurs centrales si $n$ est pair).

La vitesse moyenne est $v = \frac{d}{t}$, et $1\ \text{m/s} = 3{,}6\ \text{km/h}$. Dans une expérience aléatoire équiprobable, la probabilité d'un événement est $\frac{\text{effectif favorable}}{\text{effectif total}}$.

Une homothétie de rapport $k$ multiplie les longueurs par $\lvert k \rvert$ (le rapport pris sans son signe) et les aires par $k^2$.

### Q1a — Affirmation A
> [!INDICATION]
> La moyenne se calcule sur les cinq prix relevés : quelle est la somme des cinq valeurs, et quel est l'effectif ?

> [!INDICATION]
> Diviser la somme obtenue par 5 et comparer le quotient à 11,40 €.

#### Solution

Somme des cinq prix : $12 + 15 + 10 + 7 + 13 = 57$. Effectif : $5$.

$$
\bar{x} = \frac{57}{5}
$$

$$
\boxed{\bar{x} = 11{,}40}
$$

**L'affirmation A est vraie** : la moyenne des prix est bien 11,40 €.

> [!METHODE]
> Moyenne = somme des valeurs / effectif total : toujours commencer par faire la somme, puis diviser.

### Q1b — Affirmation B
> [!INDICATION]
> Avant de chercher la médiane, trier les cinq prix par ordre croissant.

> [!INDICATION]
> L'effectif est 5 (impair) : quelle est la position de la médiane dans la série triée ?

#### Solution

Série triée : $7\,; 10\,; 12\,; 13\,; 15$. L'effectif 5 est impair : la médiane est la 3e valeur.

$$
\boxed{\text{Médiane} = 12}
$$

**L'affirmation B est fausse** : la médiane est 12 €, pas 10 €.

> [!PIEGE]
> Ne pas confondre médiane et moyenne : ici la moyenne vaut 11,40 € et la médiane 12 € ; et ne pas lire la médiane sans trier la série au préalable (10 € est la 2e valeur triée, pas la médiane).

### Q2 — Affirmation C
> [!INDICATION]
> La vitesse moyenne se calcule avec $v = \frac{d}{t}$ : quelles sont la distance et la durée de la course ?

> [!INDICATION]
> Le résultat est en m/s ; pour le comparer à 14 km/h, convertir en km/h (penser à la relation entre m/s et km/h).

#### Solution

$v = \frac{20}{6} = \frac{10}{3}\ \text{m/s}$. Comme $1\ \text{m/s} = 3{,}6\ \text{km/h}$ :

$$
v = \frac{10}{3} \times 3{,}6 = 12\ \text{km/h}
$$

$$
\boxed{v = 12\ \text{km/h}}
$$

**L'affirmation C est fausse** : la vitesse moyenne est 12 km/h, pas 14 km/h.

> [!METHODE]
> Conversion d'unités de vitesse : 1 m/s = 3,6 km/h (car 1 m en 1 s = 3600 m en 3600 s = 3,6 km en 1 h). Toujours préciser l'unité du résultat.

### Q3 — Affirmation D
> [!INDICATION]
> Lister les nombres premiers compris entre 1 et 15 (attention : 1 n'est pas premier).

> [!INDICATION]
> La probabilité d'obtenir un nombre premier est le quotient du nombre de cas favorables par 15 ; comparer à $\frac{7}{15}$.

#### Solution

Les nombres premiers entre 1 et 15 sont $2\,; 3\,; 5\,; 7\,; 11\,; 13$ : il y en a 6. Le tirage étant équiprobable :

$$
P(\text{nombre premier}) = \frac{6}{15} = \frac{2}{5}
$$

$$
\boxed{P(\text{nombre premier}) = \frac{2}{5} = 0{,}4}
$$

**L'affirmation D est fausse** : la probabilité est $\frac{2}{5}$, pas $\frac{7}{15}$.

> [!PIEGE]
> Inclure 1 donnerait à tort sept nombres premiers. Un nombre premier a exactement deux diviseurs positifs distincts, alors que 1 en a un seul.

### Q4 — Affirmation E
> [!INDICATION]
> Une homothétie de rapport $k$ agit sur les longueurs et sur les aires : quel est l'effet de $k$ sur une aire ?

> [!INDICATION]
> Ici $k = -3$. Les aires sont multipliées par $k^2$ : calculer $(-3)^2$ et conclure.

#### Solution

L'homothétie de centre O et de rapport $k = -3$ multiplie les longueurs par $\lvert k \rvert = 3$ (les longueurs de la figure le confirment : 5 cm → 15 cm, 6 cm → 18 cm, 9 cm → 27 cm) et les aires par $k^2$ :

$$
\mathcal{A}_{A'B'C'} = (-3)^2 \times \mathcal{A}_{ABC} = 9 \times \mathcal{A}_{ABC}
$$

$$
\boxed{\mathcal{A}_{A'B'C'} = 9 \times \mathcal{A}_{ABC}}
$$

**L'affirmation E est fausse** : l'aire de A'B'C' est 9 fois l'aire de ABC, pas 3 fois.

> [!PIEGE]
> L'erreur classique est d'appliquer le rapport $k$ (ou $\lvert k \rvert = 3$) aux aires au lieu de $k^2$ : les aires varient comme le carré du rapport, et le signe du rapport ne change rien aux aires.

## Exercice 2 (20 points) — programme de calcul

**Rappel de cours** : un programme de calcul se traduit par une expression littérale en suivant l'ordre des opérations de chaque branche. Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul (règle du produit nul). Pour développer $(a+b)(c+d)$, on applique la double distributivité : chaque terme du premier facteur multiplie chaque terme du second.

### Q1
> [!INDICATION]
> Appliquer le programme au nombre 2 dans chaque branche, séparément, puis multiplier les deux résultats.

> [!INDICATION]
> Branche de gauche : « ajouter 2 » puis « multiplier par 4 ». Branche de droite : « multiplier par 5 » puis « soustraire 3 ».

#### Solution

Pour $x = 2$ : branche de gauche $4 \times (2+2) = 16$ ; branche de droite $5 \times 2 - 3 = 7$.

$$
R(2) = 16 \times 7 = 112
$$

$$
\boxed{R(2) = 112}
$$

Le résultat à l'arrivée est bien 112.

### Q2
> [!INDICATION]
> Même démarche que la Q1, avec le nombre de départ $-3$ : évaluer chaque branche, puis multiplier.

#### Solution

Pour $x = -3$ : branche de gauche $4 \times (-3+2) = -4$ ; branche de droite $5 \times (-3) - 3 = -18$.

$$
R(-3) = (-4) \times (-18) = 72
$$

$$
\boxed{R(-3) = 72}
$$

> [!PIEGE]
> Attention aux signes avec un nombre négatif : $5 \times (-3) - 3 = -18$ (et non $-12$), et le produit de deux nombres négatifs est positif.

### Q3
> [!INDICATION]
> Écrire, en fonction de $x$, le résultat de chaque branche du programme.

> [!INDICATION]
> Comparer le produit des deux branches aux quatre expressions proposées, l'une après l'autre.

#### Solution

Le résultat est $4(x+2)(5x-3)$. L'expression C, $(4x+8)(5x-3)$, convient car $4x+8 = 4(x+2)$. L'expression D, $(x+2) \times 4 \times (5x-3)$, est exactement le produit des deux branches : elle convient aussi.

Dans A, la priorité de la multiplication donne $x + 2 \times 4 = x + 8$ car seul 2 est multiplié par 4. Dans B, $4x+2$ inverse les deux opérations de la branche de gauche.

$$
\boxed{\text{Les expressions C et D conviennent.}}
$$

### Q4
> [!INDICATION]
> « Obtenir 0 à l'arrivée » se traduit par une équation : résultat = 0.

> [!INDICATION]
> Le résultat est un produit de facteurs : quelle règle permet de résoudre « un produit est nul » ?

#### Solution

On résout $4(x+2)(5x-3) = 0$. D'après la règle du produit nul, un produit est nul si et seulement si l'un de ses facteurs est nul :

$$
x + 2 = 0
$$

$$
5x - 3 = 0
$$

D'où les deux solutions :

$$
\boxed{x = -2}
$$

$$
\boxed{x = \frac{3}{5}}
$$

**Les deux nombres de départ qui donnent 0 à l'arrivée sont $-2$ et $\frac{3}{5}$.**

> [!METHODE]
> Règle du produit nul : $A \times B = 0 \iff A = 0$ ou $B = 0$. C'est la règle qui fait les « zéros » d'un programme de calcul factorisé.

### Q5
> [!INDICATION]
> Développer $(4x+2)(5x-3)$ par double distributivité : chaque terme de $(4x+2)$ multiplie chaque terme de $(5x-3)$.

> [!INDICATION]
> Réduire ensuite en regroupant les termes en $x$.

#### Solution

$$
(4x+2)(5x-3) = 20x^2 - 12x + 10x - 6
$$

$$
\boxed{(4x+2)(5x-3) = 20x^2 - 2x - 6}
$$

## Exercice 3 (20 points) — les tarifs du cinéma

**Rappel de cours** : une fonction linéaire $x \mapsto ax$ est représentée par une droite passant par l'origine (prix proportionnel à $x$) ; une fonction affine $x \mapsto ax + b$ est représentée par une droite qui coupe l'axe des ordonnées en $b$ ; une fonction constante est représentée par une droite horizontale.

Pour trouver le nombre maximal d'entrées, on peut lire sur le graphique le nombre d'entrées correspondant au budget et vérifier si le prix total dépasserait le budget avec une entrée de plus.

### Q1
> [!INDICATION]
> Tarif « Classique » : chaque entrée coûte 11 €. Combien coûtent trois entrées ?

#### Solution

$$
3 \times 11 = 33
$$

$$
\boxed{33\ \text{euros}}
$$

### Q2
> [!INDICATION]
> Tarif « Essentiel » : un abonnement annuel de 50 €, puis 5 € par entrée. Calculer le prix pour 8 entrées.

#### Solution

$$
50 + 8 \times 5 = 50 + 40 = 90
$$

$$
\boxed{90\ \text{euros}}
$$

### Q3
> [!INDICATION]
> Repérer la forme de chaque fonction : constante, linéaire (proportionnelle), ou affine (avec un « fixe » de 50 €).

> [!INDICATION]
> Associer chaque forme au tarif correspondant (abonnement + prix par entrée, prix par entrée seul, abonnement à entrées illimitées).

#### Solution

- $f : x \mapsto 50 + 5x$ → tarif **« Essentiel »** (droite (d2)) ;
- $g : x \mapsto 240$ → tarif **« Liberté »** (droite (d3)) ;
- $h : x \mapsto 11x$ → tarif **« Classique »** (droite (d1)).

### Q4
> [!INDICATION]
> Un prix proportionnel au nombre d'entrées est de la forme $p = a \times x$ : laquelle des trois droites passe par l'origine du graphique ?

#### Solution

C'est la fonction linéaire $h : x \mapsto 11x$, représentée par la droite (d1), qui passe par l'origine.

$$
\boxed{\text{Le tarif Classique propose un prix proportionnel au nombre d'entrées.}}
$$

> [!METHODE]
> Proportionnalité : prix = coefficient × nombre d'entrées, sans terme constant. Graphiquement, c'est toujours une droite passant par l'origine.

### Q5a
> [!INDICATION]
> Dans le budget de 150 €, quelle somme reste-t-il après paiement de l'abonnement « Essentiel » ?

> [!INDICATION]
> Diviser la somme restante par le prix d'une entrée.

#### Solution

Une fois l'abonnement « Essentiel » payé, il reste $150 - 50 = 100$ € pour les entrées à 5 € chacune.

$$
\boxed{100 \div 5 = 20}
$$

**20 entrées au maximum.**

### Q5b
> [!INDICATION]
> À quel nombre d'entrées les tarifs « Liberté » et « Essentiel » sont-ils à égalité ?

> [!INDICATION]
> Chercher l'intersection des droites (d2) et (d3) (résoudre $50 + 5x = 240$), puis regarder de quel côté (d3) est en dessous. Ne pas oublier de vérifier aussi le tarif « Classique ».

#### Solution

Pour 38 entrées, « Essentiel » et « Liberté » coûtent tous deux 240 €. C'est le point d'intersection des droites (d2) et (d3). Pour 39 entrées, « Essentiel » coûte $50 + 5 \times 39 = 245$ € et « Classique » coûte $11 \times 39 = 429$ €. Ces deux prix continuent d'augmenter alors que « Liberté » reste à 240 €.

$$
\boxed{\text{Dès 39 entrées, le tarif Liberté est strictement le moins cher.}}
$$

> [!PIEGE]
> Distinguer l'égalité de prix à 38 entrées de l'avantage strict de « Liberté » à partir de 39 entrées.

### Q5c
> [!INDICATION]
> Pour chaque tarif accessible avec 200 €, calculer le nombre d'entrées en pensant à déduire le coût éventuel de l'abonnement.

> [!INDICATION]
> Une entrée s'achète en entier. Vérifier que l'entrée supplémentaire ferait dépasser le budget.

#### Solution

- « Classique » permet d'acheter **18 entrées** car $18 \times 11 = 198$ € et $19 \times 11 = 209$ €.
- « Essentiel » permet d'acheter **30 entrées** car $(200 - 50) \div 5 = 30$.
- « Liberté » dépasse le budget avec son abonnement à 240 €.

$$
\boxed{\text{Tarif Essentiel : 30 entrées, le plus grand nombre possible.}}
$$

## Exercice 4 (21 points) — la terrasse en béton

**Rappel de cours** : dans un triangle rectangle, le théorème de Pythagore relie l'hypoténuse $c$ aux cathètes $a$ et $b$ par $c^2 = a^2 + b^2$. Le périmètre d'un polygone est la somme de ses côtés. Le volume d'un prisme est $V = \mathcal{A}_{\text{base}} \times h$.

Le ratio $2:7:5$ répartit les $2+7+5 = 14$ parts égales entre les trois ingrédients à raison de 2, 7 et 5 parts respectivement. Pour minimiser le coût, comparer les prix totaux des achats qui fournissent assez de peinture, réduction comprise.

### Q1
> [!INDICATION]
> Dans le rectangle EFGH, quel côté a la même longueur que [EF] ?

> [!INDICATION]
> Repérer F sur [EJ]. Quelle longueur faut-il soustraire de EJ pour obtenir FJ ?

#### Solution

Les côtés opposés du rectangle EFGH ont la même longueur, donc $EF = HG = 6$ m. Comme F appartient au segment [EJ] et que $EJ = 10$ m, on obtient

$$
\begin{aligned}
FJ &= EJ - EF \\
   &= 10 - 6 \\
   &= \boxed{4\ \text{m}}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> Les planches délimitent la terrasse « tout autour » : à quelle grandeur géométrique correspond la longueur totale de planches ?

> [!INDICATION]
> Calculer la longueur du côté oblique [GJ] avec le théorème de Pythagore. Suivre ensuite le contour extérieur de la terrasse.

#### Solution

Le rectangle EFGH donne $GF = EH = 3$ m. Dans le triangle GFJ rectangle en F, le théorème de Pythagore donne

$$
\begin{aligned}
GJ^2 &= GF^2 + FJ^2 \\
     &= 3^2 + 4^2 \\
     &= 25.
\end{aligned}
$$

Ainsi, $GJ = 5$ m. La longueur minimale de planches est le **périmètre** de la terrasse. Le segment [GF] est à l'intérieur de la terrasse.

$$
\begin{aligned}
P &= EH + HG + GJ + JE \\
  &= 3 + 6 + 5 + 10 \\
  &= \boxed{24\ \text{m}}.
\end{aligned}
$$

### Q3a
> [!INDICATION]
> La terrasse est un prisme de hauteur 15 cm : quel est le volume d'un prisme ?

> [!INDICATION]
> Calculer l'aire de la base sur la vue de dessus (découper en rectangle et triangle rectangle, utiliser FJ = 4 m), convertir 15 cm en mètres, puis comparer à 4 m³.

#### Solution

La base se compose du rectangle EFGH et du triangle GFJ rectangle en F. Son aire vaut

$$
\begin{aligned}
\mathcal{A} &= EF \times EH + \frac{GF \times FJ}{2} \\
            &= 6 \times 3 + \frac{3 \times 4}{2} \\
            &= 24\ \text{m}^2.
\end{aligned}
$$

La hauteur du prisme est $h = 15$ cm, soit 0,15 m. On obtient donc

$$
\begin{aligned}
V &= \mathcal{A} \times h \\
  &= 24 \times 0{,}15\ \text{m}^3 \\
  &= \boxed{3{,}6\ \text{m}^3}.
\end{aligned}
$$

Le volume de la terrasse est bien inférieur à 4 m³.

> [!PIEGE]
> Convertir la hauteur en mètres avant le calcul (15 cm = 0,15 m), sinon le volume est faux d'un facteur 100.

### Q3b
> [!INDICATION]
> 250 kg de ciment pour 1 m³ : combien pour 4 m³ ? (proportionnalité)

#### Solution

$$
250 \times 4 = 1\,000
$$

$$
\boxed{1\,000\ \text{kg de ciment}}
$$

### Q3c
> [!INDICATION]
> Le ratio 2:7:5 donne des parts égales : combien de parts au total ?

> [!INDICATION]
> Les 1 000 kg de ciment de la Q3b représentent les 2 parts du ciment : en déduire la valeur d'une part, puis les masses de gravier (7 parts) et de sable (5 parts).

#### Solution

Total des parts : $2 + 7 + 5 = 14$. Les 1 000 kg de ciment représentent 2 parts :

$$
1\ \text{part} = \frac{1\,000}{2} = 500\ \text{kg}
$$

Gravier :

$$
7 \times 500 = 3\,500
$$

$$
\boxed{\text{Gravier : } 3\,500\ \text{kg}}
$$

Sable :

$$
5 \times 500 = 2\,500
$$

$$
\boxed{\text{Sable : } 2\,500\ \text{kg}}
$$

### Q4
> [!INDICATION]
> Surface à peindre = surface supérieure de la terrasse (aire de la vue de dessus). Deux couches sont nécessaires et 1 L réalise une couche de 5 m² : quel volume de peinture faut-il au total ?

> [!INDICATION]
> Pour chaque type de pot, déterminer le nombre minimal de pots qui suffit pour les deux couches.

> [!INDICATION]
> Comparer les montants à payer en appliquant la remise de 50 % sur le deuxième pot identique.

#### Solution

**Volume de peinture** : deux couches, 1 L pour 5 m² par couche, donc 1 L couvre 2,5 m² en deux couches. La surface de 24 m² trouvée à la Q3a nécessite donc le volume suivant.

$$
\begin{aligned}
V_{\text{peinture}} &= \frac{2 \times 24}{5}\ \text{L} \\
                    &= 9{,}6\ \text{L}.
\end{aligned}
$$

Un seul pot A de 5 L est insuffisant. Deux pots A fournissent 10 L et le second est à moitié prix. Leur coût total est de

$$
79{,}90 + \frac{79{,}90}{2} = 119{,}85\ \text{euros}.
$$

Un seul pot B de 10 L coûte déjà 129,90 €. Tout achat comprenant un pot B revient donc plus cher. **Le coût minimal est de 119,85 € pour deux pots A.**

> [!METHODE]
> Le prix au litre ne suffit pas pour choisir des pots vendus entiers. Ici, deux pots B coûteraient 194,85 € pour 20 L. Même avec un prix au litre avantageux, on paierait davantage pour une quantité de peinture inutile.

## Exercice 5 (19 points) — figure codée et programme de tracé

**Rappel de cours (partie A)** : un triangle isocèle possédant un angle de 60° est équilatéral. Deux angles opposés par le sommet (formés par deux droites sécantes) sont égaux. Deux droites coupées par une sécante qui forment des angles alternes-internes égaux sont parallèles.

**Rappel de cours (partie B)** : dans un programme par blocs (type Scratch), on exécute les instructions dans l'ordre ; « avancer de $n$ pas » déplace le lutin de $n$ pas dans sa direction ; une variable mémorise une valeur réutilisable ; un bloc personnalisé regroupe plusieurs instructions.

**Partie A — géométrie.** Données du texte : A, C, E alignés ; B, C, D alignés ; $AB = 240$ mm ; $CE = 80$ mm.

### Q1
> [!INDICATION]
> Quels angles portent le même codage dans le triangle ABC ?

> [!INDICATION]
> Calculer le troisième angle à l'aide de la somme des angles d'un triangle. Quelle propriété permet alors de conclure ?

#### Solution

Les angles $\widehat{CAB}$ et $\widehat{ABC}$ portent le même codage. Comme le premier mesure $60^\circ$, le second mesure aussi $60^\circ$. La somme des angles d'un triangle vaut $180^\circ$, donc

$$
\begin{aligned}
\widehat{ACB} &= 180^\circ - 60^\circ - 60^\circ \\
             &= 60^\circ.
\end{aligned}
$$

Les trois angles du triangle ABC sont égaux. Sachant que $AB = 240$ mm, on en déduit

$$
\boxed{\text{Le triangle ABC est équilatéral, de côté } 240\ \text{mm}.}
$$

### Q2
> [!INDICATION]
> Quel est l'angle $\widehat{ACB}$ dans le triangle équilatéral ABC ? Et que valent les angles opposés par le sommet formés par les droites (AE) et (BD) en C ?

> [!INDICATION]
> Avec le codage ($CD = CE$) et l'angle $\widehat{DCE} = 60°$, que dire du triangle CDE ? Quels angles faut-il ensuite mettre en évidence pour conclure au parallélisme ?

#### Solution

Le point C est situé entre A et E et entre B et D. Les angles $\widehat{ACB}$ et $\widehat{DCE}$ sont donc **opposés par le sommet**. D'après la question 1, on obtient

$$
\widehat{DCE} = \widehat{ACB} = 60°
$$

Le codage donne $CD = CE = 80$ mm : le triangle CDE est isocèle en C avec un angle de 60° au sommet, donc équilatéral, et $\widehat{CED} = 60°$. Les angles $\widehat{CAB}$ et $\widehat{CED}$, égaux à 60°, sont des angles alternes-internes formés par la sécante (AE) avec (AB) et (DE) ; ils sont égaux, donc :

$$
\boxed{\text{Les droites (DE) et (AB) sont parallèles.}}
$$

> [!METHODE]
> Pour montrer que deux droites sont parallèles : chercher des angles alternes-internes (ou correspondants) égaux, souvent obtenus via des angles opposés par le sommet et des triangles équilatéraux.

**Partie B — programme de tracé.** Le programme utilise la variable « côté ». Un pas représente 1 mm. À la ligne 3, l'instruction « s'orienter à 90 » dirige le lutin horizontalement vers la droite.

### Q1
> [!INDICATION]
> Repérer l'instruction « aller à » du programme et relever l'abscisse puis l'ordonnée.

#### Solution

La ligne 2 du programme donne les coordonnées du point de départ du lutin.

$$
\boxed{(-180\,;\,-150)}
$$

### Q2
> [!INDICATION]
> La variable « côté » sert à tracer le triangle ABC : quelle longueur, en pas, représente le côté AB = 240 mm ?

#### Solution

Comme 1 pas = 1 mm, le côté $AB = 240$ mm vaut 240 pas. La ligne 4 initialise donc la variable « côté » :

$$
\text{côté} = 240\ \text{pas}
$$

$$
\boxed{\text{La valeur saisie à la ligne 4 est } 240.}
$$

### Q3
> [!INDICATION]
> Exécuter le programme pas à pas à partir de la case D8 : quelle case atteint-on juste après la ligne 7 ?

#### Solution

Après le tracé du triangle ABC à la ligne 5, le lutin est revenu au point A, en D8, orienté vers la droite. Les trois rotations de $120^\circ$ du bloc « triangle » lui ont fait faire un tour complet.

À la ligne 6, il tourne de $60^\circ$ vers la gauche et s'oriente alors vers C. Comme $AC = 240$ mm, les 240 pas de la ligne 7 l'amènent au point C, dans la **case G3**.

> [!PIEGE]
> Un pas représente 1 mm. Pour trouver la case, repérer sur la grille le sommet atteint après la rotation et le déplacement.

### Q4
> [!INDICATION]
> Quelle est la valeur de la variable « côté » (Q2) ? Que vaut alors « côté / 3 » ?

> [!INDICATION]
> À quelle longueur connue de la figure ce nombre correspond-il (penser à la partie A et à CE) ?

#### Solution

D'après la partie A, le triangle CDE est équilatéral de côté $CE = 80$ mm, soit 80 pas. Or :

$$
\frac{\text{côté}}{3} = \frac{240}{3} = 80\ \text{pas}
$$

L'instruction « côté / 3 » de la ligne 8 calcule donc le côté du petit triangle équilatéral CDE, égal au tiers du côté de ABC, ce qui permet de tracer CDE avec le même bloc « triangle » après ABC.

$$
\boxed{\frac{\text{côté}}{3} = 80\ \text{pas} = CE\ \text{: c'est le côté du triangle CDE.}}
$$

## Bilan

**Méthodes à retenir** :

- **Statistiques et vitesse** : moyenne = somme / effectif ; médiane après tri (valeur centrale) ; vitesse moyenne $v = d/t$ avec conversion $1\ \text{m/s} = 3{,}6\ \text{km/h}$ ; probabilité = cas favorables / cas possibles (exercice 1).
- **Homothétie** : rapport $k$ → longueurs × $\lvert k \rvert$, aires × $k^2$ (le signe ne compte pas pour les aires).
- **Programme de calcul** : traduire chaque branche en expression de $x$, multiplier ; zéros par la règle du produit nul ; développement par double distributivité (exercice 2).
- **Fonctions et tarifs** : linéaire = droite passant par l'origine (proportionnalité), affine = droite avec ordonnée à l'origine, constante = droite horizontale ; déduire l'abonnement du budget avant de calculer le nombre d'entrées ; comparer les tarifs via les intersections des droites (exercice 3).
- **Géométrie et solides** : Pythagore dans un triangle rectangle ; périmètre = somme des côtés ; volume du prisme $V = \mathcal{A}_{\text{base}} \times h$ (attention aux unités) ; ratio = partage proportionnel ; comparer les coûts totaux après réduction (exercice 4).
- **Démonstration en géométrie** : triangle isocèle + angle de 60° → équilatéral ; angles opposés par le sommet ; angles alternes-internes égaux → droites parallèles (exercice 5, partie A).
- **Programmation par blocs** : exécution pas à pas, rôle d'une variable, conversion d'unités (1 pas = 1 mm), lecture de grille (exercice 5, partie B).

**Pré-requis à revoir** : moyenne et médiane, conversion m/s ↔ km/h, probabilité simple, effet d'une homothétie sur longueurs et aires, double distributivité et règle du produit nul, lecture graphique de fonctions affine/linéaire/constante, théorème de Pythagore, volume du prisme, partage proportionnel, caractérisation du triangle équilatéral, angles alternes-internes, bases de Scratch.

**Questions classiques transposables à d'autres sujets** : les cinq affirmations de l'exercice 1 (moyenne/médiane, vitesse, probabilité, aires et homothétie) ; le programme de calcul de l'exercice 2 (vérification, expression, zéros, développement) ; la comparaison de tarifs de l'exercice 3 (budgets et intersections de droites) ; le volume de prisme et le ratio de l'exercice 4 ; la démonstration de parallélisme de l'exercice 5.
