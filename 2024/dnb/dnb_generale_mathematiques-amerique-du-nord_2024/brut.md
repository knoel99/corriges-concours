# DNB Générale — Mathématiques — Amérique du Nord 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1b9f8b798a7b83a5380107aeb8584ec9004d5d6f#diff-5ad4dc726300d7fe0a03e36640a2d3a918684c080b67d3df4d48196b180a0f30) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — sujet d'Amérique du Nord (code 24GENMATAN1, durée 2 h 00, 100 points, 8 pages). L'usage de la calculatrice avec le mode examen activé est autorisé (calculatrice « type collège » également) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — cinq affirmations à dire vraies ou fausses, chaque réponse justifiée : statistiques (moyenne, médiane), vitesse moyenne, probabilité, homothétie et aires ;
- **Exercice 2 (20 points)** — un programme de calcul à deux branches : vérification sur un exemple, calcul avec un nombre négatif, expression littérale, zéros du résultat, développement ;
- **Exercice 3 (20 points)** — trois tarifs de cinéma : association fonctions/tarifs, proportionnalité, lecture graphique et calculs de budgets ;
- **Exercice 4 (21 points)** — construction d'une terrasse en béton de hauteur 15 cm : théorème de Pythagore, périmètre, volume de prisme, ratio de masses, achat de pots de peinture au coût minimum ;
- **Exercice 5 (19 points)** — une figure codée (triangle équilatéral, parallélisme) puis un programme de tracé par blocs (type Scratch) : lecture de script et de grille.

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
P(\text{nombre premier}) = \frac{6}{15} = \frac{2}{5}
$$

$$
\boxed{P(\text{nombre premier}) = \frac{2}{5} = 0{,}4}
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

Le résultat s'exprime par $4(x+2)(5x-3)$. L'expression C, $(4x+8)(5x-3)$, convient car $4x + 8 = 4(x+2)$. L'expression D, $(x+2) \times 4 \times (5x-3)$, est exactement le produit des deux branches, elle convient aussi.

Dans A, la priorité de la multiplication donne $x + 2 \times 4 = x + 8$ car seul 2 est multiplié par 4. Dans B, $4x+2$ inverse les deux opérations de la branche de gauche.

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
\boxed{33\ \text{euros}}
$$

### Q2
#### Solution

Avec le tarif « Essentiel », on paie l'abonnement de 50 € puis 5 € par entrée. Pour huit entrées :

$$
50 + 8 \times 5 = 50 + 40 = 90
$$

$$
\boxed{90\ \text{euros}}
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
\boxed{\text{Le tarif Classique propose un prix proportionnel au nombre d'entrées.}}
$$

### Q5a
#### Solution

Une fois l'abonnement « Essentiel » payé, il reste $150 - 50 = 100$ € pour les entrées à 5 € chacune. On peut donc acheter $100 \div 5 = 20$ entrées.

$$
\boxed{20\ \text{entrées au maximum}}
$$

### Q5b
#### Solution

Pour 38 entrées, « Essentiel » et « Liberté » coûtent tous deux 240 €. C'est le point d'intersection des droites (d2) et (d3). Pour 39 entrées, « Essentiel » coûte $50 + 5 \times 39 = 245$ € et « Classique » coûte $11 \times 39 = 429$ €. Ces deux prix continuent d'augmenter alors que « Liberté » reste à 240 €.

$$
\boxed{\text{Dès 39 entrées, le tarif Liberté est strictement le moins cher.}}
$$

### Q5c
#### Solution

Avec un budget de 200 € :

- « Classique » permet d'acheter **18 entrées** car $18 \times 11 = 198$ € et $19 \times 11 = 209$ €.
- « Essentiel » permet d'acheter **30 entrées** car $(200 - 50) \div 5 = 30$.
- « Liberté » dépasse le budget avec son abonnement à 240 €.

$$
\boxed{\text{C'est le tarif Essentiel qui permet le plus grand nombre d'entrées : 30 entrées.}}
$$

## Exercice 4 (21 points) — la terrasse en béton

### Q1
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

## Exercice 5 (19 points) — figure codée et programme de tracé

**Partie A — géométrie.** Données du texte : les points A, C et E sont alignés ; les points B, C et D sont alignés ; $AB = 240$ mm ; $CE = 80$ mm.

### Q1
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
#### Solution

Le point C est situé entre A et E et entre B et D. Les angles $\widehat{ACB}$ et $\widehat{DCE}$ sont donc **opposés par le sommet**. D'après la question 1, on obtient

$$
\widehat{DCE} = \widehat{ACB} = 60°
$$

Le codage de la figure donne $CD = CE = 80$ mm : le triangle CDE est isocèle en C avec un angle de 60° au sommet, donc il est équilatéral, et $\widehat{CED} = 60°$. Les angles $\widehat{CAB}$ et $\widehat{CED}$, tous deux égaux à 60°, sont des **angles alternes-internes** formés par la sécante (AE) avec les droites (AB) et (DE) (les points A, C, E sont alignés). Deux droites coupées par une sécante qui forment des angles alternes-internes égaux sont parallèles :

$$
\boxed{\text{Les droites (DE) et (AB) sont parallèles.}}
$$

**Partie B — programme de tracé.** Le programme utilise la variable « côté ». Un pas représente 1 mm. À la ligne 3, l'instruction « s'orienter à 90 » dirige le lutin horizontalement vers la droite.

### Q1
#### Solution

La ligne 2 du programme donne les coordonnées du point de départ du lutin.

$$
\boxed{(-180\,;\,-150)}
$$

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

Après le tracé du triangle ABC à la ligne 5, le lutin est revenu au point A, en D8, orienté vers la droite. À la ligne 6, il tourne de $60^\circ$ vers la gauche et s'oriente alors vers C. Comme $AC = 240$ mm, les 240 pas de la ligne 7 l'amènent au point C, dans la **case G3**.

### Q4
#### Solution

D'après la partie A, le triangle CDE est équilatéral de côté $CE = 80$ mm, soit 80 pas. Or :

$$
\frac{\text{côté}}{3} = \frac{240}{3} = 80\ \text{pas}
$$

L'instruction « côté / 3 » de la ligne 8 calcule donc, en pas, le côté du petit triangle équilatéral CDE : c'est le tiers du côté du grand triangle ABC ($80 = 240/3$), ce qui permet de tracer CDE après ABC avec le même bloc « triangle ».

$$
\boxed{\frac{\text{côté}}{3} = 80\ \text{pas} = CE\ \text{: c'est le côté du triangle CDE.}}
$$

## Bilan

- **Exercice 1** : moyenne = somme des valeurs / effectif (57/5 = 11,40 €) ; médiane d'une série de 5 valeurs triées (3e valeur : 12 €, pas 10 €) ; vitesse moyenne $v = d/t$, conversion m/s → km/h par × 3,6 (20 m en 6 s = 12 km/h, pas 14 km/h) ; probabilité = cas favorables / cas possibles (6 premiers sur 15 = 2/5, pas 7/15) ; homothétie de rapport $k$ : longueurs × $\lvert k \rvert$, aires × $k^2$ (rapport −3 → aires × 9, pas 3).
- **Exercice 2** : programme de calcul = deux branches $4(x+2)$ et $5x-3$, résultat = produit ; vérification (x = 2 → 112), évaluation (x = −3 → 72), expressions équivalentes (C et D), zéros par la règle du produit nul ($x = -2$ ou $x = 3/5$), développement $(4x+2)(5x-3) = 20x^2 - 2x - 6$.
- **Exercice 3** : tarifs associés aux fonctions ($h(x) = 11x$ Classique, $f(x) = 50+5x$ Essentiel, $g(x) = 240$ Liberté) ; proportionnalité ⇔ droite passant par l'origine (Classique) ; budgets : 20 entrées max à 150 € en Essentiel, Liberté strictement le moins cher à partir de 39 entrées (intersection de (d2) et (d3) en x = 38), 30 entrées à 200 € en Essentiel.
- **Exercice 4** — Par différence, FJ vaut 4 m. Par le théorème de Pythagore, GJ vaut 5 m. Il faut 24 m de planches. La terrasse de 24 m² a un volume de 3,6 m³. Pour 4 m³ de béton, le ratio 2:7:5 donne 1 000 kg de ciment, 3 500 kg de gravier et 2 500 kg de sable. Les deux couches nécessitent 9,6 L de peinture. Deux pots A coûtent 119,85 € après réduction.
- **Exercice 5** : un triangle isocèle avec un angle de 60° est équilatéral ; angles opposés par le sommet en C, puis angles alternes-internes égaux → (DE) ∥ (AB) ; programme Scratch : variable « côté » = 240 pas (côté de ABC, 1 pas = 1 mm), « côté/3 » = 80 pas = CE (côté de CDE) ; lecture de la grille et exécution pas à pas du script.
