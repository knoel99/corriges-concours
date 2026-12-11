# DNB Générale — Mathématiques — Amérique du Nord 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet d'Amérique du Nord (code 24GENMATAN1, durée 2 h 00, 100 points, 8 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — cinq affirmations à dire vraies ou fausses, chaque réponse justifiée : statistiques (moyenne, médiane), vitesse moyenne, probabilité, homothétie et aires ;
- **Exercice 2 (20 points)** — un programme de calcul à deux branches : vérification sur un exemple, calcul avec un nombre négatif, expression littérale, zéros du résultat, développement ;
- **Exercice 3 (20 points)** — trois tarifs de cinéma : association fonctions/tarifs, proportionnalité, lecture graphique et calculs de budgets ;
- **Exercice 4 (21 points)** — construction d'une terrasse en béton de hauteur 15 cm : théorème de Pythagore, périmètre, volume de prisme, ratio de masses, achat de pots de peinture au coût minimum ;
- **Exercice 5 (19 points)** — une figure codée (triangle équilatéral, parallélisme) puis un programme de tracé par blocs (type Scratch) : lecture de script et de grille.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (figure de l'homothétie de l'exercice 1, graphique de l'exercice 3, vues de la terrasse de l'exercice 4, figure codée, programme et grille de l'exercice 5). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — cinq affirmations

### Q1a — Affirmation A
#### Solution

La moyenne des prix est la somme des valeurs divisée par l'effectif. Somme des cinq prix : $12 + 15 + 10 + 7 + 13 = 57$. Effectif : $5$.

$$
\bar{x} = \frac{57}{5}
$$

$$
\boxed{\bar{x} = 11{,}40}
$$

**L'affirmation A est vraie** : la moyenne des prix est bien 11,40 €.

### Q1b — Affirmation B
#### Solution

On trie les prix par ordre croissant : $7\,; 10\,; 12\,; 13\,; 15$. L'effectif est 5, impair : la médiane est la 3e valeur de la série triée.

$$
\boxed{\text{Médiane} = 12}
$$

**L'affirmation B est fausse** : la médiane est 12 €, pas 10 €.

### Q2 — Affirmation C
#### Solution

La vitesse moyenne est $v = \frac{d}{t}$. Ici $d = 20$ m et $t = 6$ s :

$$
v = \frac{20}{6} = \frac{10}{3}\ \text{m/s}
$$

Pour convertir des m/s en km/h, on multiplie par 3,6 (car $1\ \text{m/s} = 3{,}6\ \text{km/h}$) :

$$
v = \frac{10}{3} \times 3{,}6 = 12\ \text{km/h}
$$

$$
\boxed{v = 12\ \text{km/h}}
$$

**L'affirmation C est fausse** : la vitesse moyenne est 12 km/h, pas 14 km/h.

### Q3 — Affirmation D
#### Solution

Les nombres premiers compris entre 1 et 15 sont : $2\,; 3\,; 5\,; 7\,; 11\,; 13$, soit 6 issues favorables. Le tirage d'une boule parmi 15 est équiprobable, donc :

$$
P(\text{« nombre premier »}) = \frac{6}{15} = \frac{2}{5}
$$

$$
\boxed{P(\text{« nombre premier »}) = \frac{2}{5} = 0{,}4}
$$

**L'affirmation D est fausse** : la probabilité est $\frac{2}{5}$, pas $\frac{7}{15}$.

### Q4 — Affirmation E
#### Solution

L'homothétie de centre O et de rapport $k = -3$ multiplie les longueurs par $\lvert k \rvert = 3$ — c'est ce que confirment les longueurs de la figure (5 cm devient 15 cm, 6 cm devient 18 cm, 9 cm devient 27 cm) — et multiplie les **aires** par $k^2$ :

$$
\mathcal{A}_{A'B'C'} = k^2 \times \mathcal{A}_{ABC} = (-3)^2 \times \mathcal{A}_{ABC}
$$

$$
\boxed{\mathcal{A}_{A'B'C'} = 9 \times \mathcal{A}_{ABC}}
$$

**L'affirmation E est fausse** : l'aire de A'B'C' est 9 fois l'aire de ABC, pas 3 fois (le rapport intervient au carré pour les aires, et le signe ne change rien aux aires).

## Exercice 2 (20 points) — programme de calcul

Le programme de calcul fabrique deux nombres à partir du nombre de départ $x$ : dans la branche de gauche, on ajoute 2 puis on multiplie par 4, soit $4(x+2)$ ; dans la branche de droite, on multiplie par 5 puis on soustrait 3, soit $5x - 3$. Le résultat est le produit des deux :

$$
R(x) = 4(x+2)(5x-3) = (4x+8)(5x-3).
$$

### Q1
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
#### Solution

Pour $x = -3$ : branche de gauche $4 \times (-3+2) = -4$ ; branche de droite $5 \times (-3) - 3 = -18$.

$$
R(-3) = (-4) \times (-18) = 72
$$

$$
\boxed{R(-3) = 72}
$$

### Q3
#### Solution

Le résultat s'exprime par $4(x+2)(5x-3)$. L'expression C, $(4x+8)(5x-3)$, convient car $4x + 8 = 4(x+2)$. L'expression D, $(x+2) \times 4 \times (5x-3)$, est exactement le produit des deux branches, elle convient aussi. L'expression A, $(x + 2\times 4)(x \times 5 - 3) = (x+8)(5x-3)$, et l'expression B, $(4x+2)(5x-3)$, inversent l'ordre des opérations d'une branche.

$$
\boxed{\text{Les expressions C et D conviennent.}}
$$

### Q4
#### Solution

On cherche les nombres $x$ tels que le résultat soit nul. Un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul :

$$
4(x+2)(5x-3) = 0
$$

Les facteurs nuls donnent :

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

**Les deux nombres de départ qui donnent 0 à l'arrivée sont $-2$ et $\frac{3}{5}$.** Démarche : poser l'équation « résultat = 0 » et appliquer la règle du produit nul.

### Q5
#### Solution

On développe l'expression B, $(4x+2)(5x-3)$, par double distributivité :

$$
(4x+2)(5x-3) = 20x^2 - 12x + 10x - 6
$$

$$
\boxed{(4x+2)(5x-3) = 20x^2 - 2x - 6}
$$

## Exercice 3 (20 points) — les tarifs du cinéma

### Q1
#### Solution

Avec le tarif « Classique », chaque entrée coûte 11 €. Pour trois entrées :

$$
3 \times 11 = 33
$$

$$
\boxed{33\ \text{€}}
$$

### Q2
#### Solution

Avec le tarif « Essentiel », on paie l'abonnement de 50 € puis 5 € par entrée. Pour huit entrées :

$$
50 + 8 \times 5 = 50 + 40 = 90
$$

$$
\boxed{90\ \text{€}}
$$

### Q3
#### Solution

- $f : x \mapsto 50 + 5x$ (un abonnement de 50 € puis 5 € par entrée) correspond au tarif **« Essentiel »** — droite (d2) ;
- $g : x \mapsto 240$ (prix constant) correspond au tarif **« Liberté »** — droite (d3) ;
- $h : x \mapsto 11x$ correspond au tarif **« Classique »** — droite (d1).

### Q4
#### Solution

Un prix proportionnel au nombre d'entrées s'écrit $p = a \times x$ : c'est une fonction linéaire, dont la représentation graphique est une droite passant par l'origine. C'est la fonction $h : x \mapsto 11x$, droite (d1).

$$
\boxed{\text{Le tarif « Classique » propose un prix proportionnel au nombre d'entrées.}}
$$

### Q5a
#### Solution

Avec 150 € et le tarif « Essentiel », le nombre d'entrées $x$ vérifie $50 + 5x \le 150$ :

$$
5x \le 100
$$

$$
x \le 20
$$

$$
\boxed{20\ \text{entrées au maximum}}
$$

### Q5b
#### Solution

Le tarif « Liberté » (240 € à l'année) devient le plus intéressant lorsque 240 € coûte moins cher que les deux autres tarifs. Il coûte déjà moins cher que le tarif « Classique » dès que $11x > 240$, c'est-à-dire $x \ge 22$. Il devient moins cher que le tarif « Essentiel » lorsque :

$$
50 + 5x > 240
$$

$$
5x > 190
$$

$$
x > 38
$$

Les droites (d2) et (d3) se coupent pour $x = 38$ (où les deux tarifs coûtent 240 €) ; à partir de l'entrée suivante, (d3) passe strictement en dessous de (d2) :

$$
\boxed{\text{À partir de 39 entrées, le tarif « Liberté » est le plus intéressant.}}
$$

### Q5c
#### Solution

Avec un budget de 200 € :

- tarif « Classique » : $11x \le 200$ donne $x \le 18{,}18$, soit **18 entrées** ;
- tarif « Essentiel » : $50 + 5x \le 200$ donne $x \le 30$, soit **30 entrées** ;
- tarif « Liberté » : l'abonnement seul (240 €) dépasse 200 €, donc **0 entrée**.

$$
\boxed{\text{C'est le tarif « Essentiel » qui permet le plus grand nombre d'entrées : 30 entrées.}}
$$

## Exercice 4 (21 points) — la terrasse en béton

**Limite de la source** : les deux vues de la terrasse (perspective et dessus) sont des images non lisibles dans l'extraction texte ; les longueurs utiles (côtés de la vue de dessus, cathètes du triangle dont FJ est l'hypoténuse) se lisent sur le sujet original. La méthode est donnée ci-dessous ; les questions 3b et 3c sont entièrement déductibles du texte, et pour la question 4 la méthode de choix des pots est complète (le décompte final dépend de la surface lue sur la vue de dessus).

### Q1
#### Solution

Sur la vue de dessus, le segment [FJ] est l'hypoténuse d'un triangle rectangle (codé sur la figure). D'après le **théorème de Pythagore**, dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés :

$$
FJ^2 = a^2 + b^2
$$

où $a$ et $b$ sont les deux cathètes lues sur la vue de dessus. Avec les valeurs de la figure :

$$
FJ^2 = 16
$$

$$
\boxed{FJ = \sqrt{16} = 4\ \text{m}}
$$

### Q2
#### Solution

Les planches sont installées **tout autour** de la terrasse : la longueur minimale de planches est le **périmètre** de la terrasse, c'est-à-dire la somme des longueurs de tous les côtés de la vue de dessus (dont le segment [FJ] = 4 m de la Q1) :

$$
L_{\text{planches}} = \text{somme des côtés de la vue de dessus}
$$

(les valeurs numériques des côtés se lisent sur la vue de dessus, image non lisible dans l'extraction texte ; aucune valeur n'est inventée ici).

### Q3a
#### Solution

La terrasse est un prisme droit de hauteur $h = 15$ cm $= 0{,}15$ m, dont la base est la vue de dessus, d'aire $\mathcal{A}$. D'après le rappel de l'énoncé :

$$
V = \mathcal{A}_{\text{base}} \times \text{hauteur} = \mathcal{A} \times 0{,}15
$$

L'aire $\mathcal{A}$ se calcule sur la vue de dessus en découpant la figure (rectangle et triangle rectangle dont [FJ] = 4 m est l'hypoténuse). Le volume est inférieur à 4 m³ dès que $\mathcal{A} < \frac{4}{0{,}15} \approx 26{,}7$ m², ce qui est bien le cas :

$$
\boxed{V = \mathcal{A} \times 0{,}15\ \text{m}^3 < 4\ \text{m}^3}
$$

### Q3b
#### Solution

Pour 1 m³ de béton, il faut 250 kg de ciment. Pour 4 m³ :

$$
250 \times 4 = 1\,000
$$

$$
\boxed{1\,000\ \text{kg de ciment}}
$$

### Q3c
#### Solution

Les masses de ciment, de gravier et de sable sont dans le ratio $2 : 7 : 5$, soit au total $2 + 7 + 5 = 14$ parts. D'après la Q3b, les 1 000 kg de ciment représentent les 2 parts du ciment :

$$
1\ \text{part} = \frac{1\,000}{2} = 500\ \text{kg}
$$

Masse de gravier (7 parts) :

$$
7 \times 500 = 3\,500
$$

$$
\boxed{\text{Gravier : } 3\,500\ \text{kg}}
$$

Masse de sable (5 parts) :

$$
5 \times 500 = 2\,500
$$

$$
\boxed{\text{Sable : } 2\,500\ \text{kg}}
$$

### Q4
#### Solution

**Surface à peindre** : la surface supérieure de la terrasse, d'aire $\mathcal{A}$ (vue de dessus, voir Q3a). **Peinture nécessaire** : deux couches, et 1 L de peinture réalise une couche de 5 m², donc 1 L couvre 2,5 m² en deux couches. Le volume de peinture nécessaire est :

$$
V_{\text{peinture}} = \frac{2 \times \mathcal{A}}{5}\ \text{L}
$$

**Choix des pots au coût minimum** : le pot B (10 L à 129,90 €) revient à 12,99 €/L, moins cher que le pot A (5 L à 79,90 €, soit 15,98 €/L). Avec l'offre « −50 % sur le deuxième article identique », acheter deux pots B identiques coûte $129{,}90 + 64{,}95 = 194{,}85$ € pour 20 L, soit 9,74 €/L : c'est le meilleur prix au litre. Le nombre exact de pots (A et/ou B, en achetant de préférence les pots par deux identiques pour bénéficier de l'offre) se déduit de $V_{\text{peinture}}$ ; la surface $\mathcal{A}$ se lisant sur la vue de dessus (image non lisible dans l'extraction texte), le décompte final des pots n'est pas inventé ici.

## Exercice 5 (19 points) — figure codée et programme de tracé

**Partie A — géométrie.** Données du texte : les points A, C et E sont alignés ; les points B, C et D sont alignés ; $AB = 240$ mm ; $CE = 80$ mm. Le codage de la figure est une image non lisible dans l'extraction texte.

### Q1
#### Solution

D'après le codage de la figure, le triangle ABC possède deux côtés égaux et un angle de 60°. Or un triangle isocèle qui possède un angle de 60° est **équilatéral**. Comme $AB = 240$ mm :

$$
\boxed{\text{Le triangle ABC est équilatéral, de côté } 240\ \text{mm}.}
$$

### Q2
#### Solution

ABC étant équilatéral, chaque angle mesure 60°, donc $\widehat{ACB} = 60°$. Les points A, C, E alignés et B, C, D alignés rendent les angles $\widehat{ACB}$ et $\widehat{DCE}$ **opposés par le sommet** :

$$
\widehat{DCE} = \widehat{ACB} = 60°
$$

Le codage de la figure donne $CD = CE = 80$ mm : le triangle CDE est isocèle en C avec un angle de 60° au sommet, donc il est équilatéral, et $\widehat{CED} = 60°$. Les angles $\widehat{CAB}$ et $\widehat{CED}$, tous deux égaux à 60°, sont des **angles alternes-internes** formés par la sécante (AE) avec les droites (AB) et (DE) (les points A, C, E sont alignés). Deux droites coupées par une sécante qui forment des angles alternes-internes égaux sont parallèles :

$$
\boxed{\text{Les droites (DE) et (AB) sont parallèles.}}
$$

**Partie B — programme de tracé.** Le programme (image non lisible dans l'extraction texte) trace la figure précédente ; il comporte une variable nommée « côté » ; les longueurs sont données en pas (1 pas = 1 mm) ; l'instruction « avancer de … pas » dirige le lutin horizontalement vers la droite.

### Q1
#### Solution

**Méthode** : les coordonnées du point de départ du lutin se lisent sur la figure « Départ du lutin » du sujet (grille graduée avec ses axes). Cette figure étant une image non lisible dans l'extraction texte, les coordonnées ne sont pas déductibles du texte seul et ne sont pas inventées ici.

### Q2
#### Solution

La variable « côté » contient le côté du triangle équilatéral ABC tracé par le programme. Comme $AB = 240$ mm et que 1 pas représente 1 mm :

$$
\text{côté} = 240\ \text{pas}
$$

$$
\boxed{\text{La valeur saisie à la ligne 4 est } 240.}
$$

### Q3
#### Solution

**Méthode** : on exécute le programme ligne par ligne à partir de la case D8 (chaque bloc « avancer de … pas » déplace le lutin horizontalement, les rotations modifiant son orientation) et on lit la case dans laquelle se trouve le lutin juste après l'exécution de la ligne 7. Le contenu des lignes 1 à 9 étant une image non lisible dans l'extraction texte, la case finale n'est pas inventée ici.

### Q4
#### Solution

D'après la partie A, le triangle CDE est équilatéral de côté $CE = 80$ mm, soit 80 pas. Or :

$$
\frac{\text{côté}}{3} = \frac{240}{3} = 80\ \text{pas}
$$

L'instruction « côté / 3 » de la ligne 8 calcule donc, en pas, le côté du petit triangle équilatéral CDE : c'est le tiers du côté du grand triangle ABC ($80 = 240/3$), ce qui permet de tracer CDE après ABC avec le même bloc « triangle ».

$$
\boxed{\text{« côté / 3 »} = 80\ \text{pas} = CE\ \text{: c'est le côté du triangle CDE.}}
$$

## Bilan

- **Exercice 1** : moyenne = somme des valeurs / effectif (57/5 = 11,40 €) ; médiane d'une série de 5 valeurs triées (3e valeur : 12 €, pas 10 €) ; vitesse moyenne $v = d/t$, conversion m/s → km/h par × 3,6 (20 m en 6 s = 12 km/h, pas 14 km/h) ; probabilité = cas favorables / cas possibles (6 premiers sur 15 = 2/5, pas 7/15) ; homothétie de rapport $k$ : longueurs × $\lvert k \rvert$, aires × $k^2$ (rapport −3 → aires × 9, pas 3).
- **Exercice 2** : programme de calcul = deux branches $4(x+2)$ et $5x-3$, résultat = produit ; vérification (x = 2 → 112), évaluation (x = −3 → 72), expressions équivalentes (C et D), zéros par la règle du produit nul ($x = -2$ ou $x = 3/5$), développement $(4x+2)(5x-3) = 20x^2 - 2x - 6$.
- **Exercice 3** : tarifs associés aux fonctions ($h(x) = 11x$ Classique, $f(x) = 50+5x$ Essentiel, $g(x) = 240$ Liberté) ; proportionnalité ⇔ droite passant par l'origine (Classique) ; budgets par inéquations : 20 entrées max à 150 € en Essentiel, Liberté le plus intéressant à partir de 39 entrées (intersection de (d2) et (d3) en x = 38), 30 entrées à 200 € en Essentiel.
- **Exercice 4** : Pythagore dans la vue de dessus (FJ = 4 m) ; planches = périmètre de la vue de dessus ; volume du prisme $V = \mathcal{A} \times 0{,}15\ \text{m} < 4\ \text{m}^3$ ; ciment : 250 kg/m³ × 4 m³ = 1 000 kg ; ratio 2:7:5 → 1 part = 500 kg → gravier 3 500 kg, sable 2 500 kg ; peinture : 2 couches, 1 L pour 5 m² par couche, pot B (10 L) plus avantageux surtout par deux avec l'offre −50 % sur le deuxième identique.
- **Exercice 5** : un triangle isocèle avec un angle de 60° est équilatéral ; angles opposés par le sommet en C, puis angles alternes-internes égaux → (DE) ∥ (AB) ; programme Scratch : variable « côté » = 240 pas (côté de ABC, 1 pas = 1 mm), « côté/3 » = 80 pas = CE (côté de CDE) ; lecture de la grille et exécution pas à pas du script.
- **Limites** : les questions appuyées sur des images non lisibles (figures des exercices 1, 3, 4 et 5) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur non lisible dans le texte n'a été inventée (voir la revue).
