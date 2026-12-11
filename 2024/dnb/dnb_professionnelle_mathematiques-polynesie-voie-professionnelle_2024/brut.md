# DNB Professionnelle — Mathématiques — Polynésie voie professionnelle 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série professionnelle, session 2024 (Polynésie, sujet 24PROMATPO1) : durée 2 h, 100 points, calculatrice avec mode examen autorisée, deux annexes (pages 7/8 et 8/8) à rendre avec la copie. L'unité monétaire est le franc CFP (F). Les exercices sont indépendants et, pour chaque question, toute trace de recherche laissée sur la copie est prise en compte dans la notation.

Le sujet compte cinq exercices et vingt questions :

- **Exercice 1 (20 points)** — questionnaire à choix multiples de cinq questions : calcul numérique, moyenne, probabilité, volume d'un pavé droit, représentation graphique d'une fonction affine ;
- **Exercice 2 (26 points)** — facture sur tableur d'achats au marché de Papeete : complétion de la facture, formule de calcul, remise de 15 % et prix payé ;
- **Exercice 3 (20 points)** — tyrolienne entre deux arbres : schéma à compléter, théorème de Pythagore, hauteur de la plateforme d'arrivée, pente et norme de sécurité ;
- **Exercice 4 (16 points)** — aller-retour Papeete–Moorea : lecture d'un tableau de tarifs, additions et comparaison de deux formules ;
- **Exercice 5 (18 points)** — circuit d'un catamaran autour de Moorea : lecture d'un plan et complétion d'un programme Scratch.

**Limite de la source** : le sujet a été extrait en texte sans OCR. Les trois graphiques du QCM (question 5), la facture tableur, le schéma de la tyrolienne, le plan du circuit et le programme Scratch de l'annexe 2 sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée, notamment pour l'exercice 5, dont le plan ne porte aucune donnée dans le texte source.

## Exercice 1 — Questionnaire à choix multiples

Consigne du sujet : une seule réponse exacte par question, à recopier sur la copie sans justifier. Les vérifications ci-dessous servent à contrôler le choix.

### Q1
#### Solution
Rai possède le double de Pauro, soit $2 \times 50 = 100$ F. Il dépense $2 \times 15 = 30$ F. Il lui reste donc :

$$100 - 30 = 70\ \text{F}$$

**Réponse A : 70 F.**

### Q2
#### Solution
La moyenne est la somme des notes divisée par leur nombre :

$$\frac{8 + 18 + 14 + 16 + 12 + 16}{6} = \frac{84}{6} = 14$$

**Réponse B : 14.** (Les propositions 84 et 6 sont les distracteurs : 84 est la somme des notes et 6 leur nombre.)

### Q3
#### Solution
Il y a 3 boules rouges parmi 15 boules au total, et chaque boule a la même chance d'être tirée :

$$p(\text{boule rouge}) = \frac{3}{15}$$

**Réponse B : 3/15.**

### Q4
#### Solution
Le volume d'un pavé droit est le produit de ses trois dimensions :

$$V = L \times l \times h$$

$$V = 12 \times 6 \times 2{,}20 = 158{,}4\ \text{m}^3$$

**Réponse C : 158,4 m³.**

### Q5
#### Solution
La fonction $f$ définie par $f(x) = -2x + 10$ est une fonction affine : sa représentation graphique est donc une **droite**, d'ordonnée à l'origine $f(0) = 10$ et de coefficient directeur $-2$ (droite descendante). Elle passe par les points de coordonnées $(0\,;\,10)$ et $(5\,;\,0)$, car $f(5) = 0$.

**La bonne réponse est la droite passant par les points (0 ; 10) et (5 ; 0).** Les trois graphiques proposés sont des images absentes de la source texte : la lettre (A, B ou C) n'est pas déductible, mais la description ci-dessus identifie la bonne représentation sans ambiguïté.

## Exercice 2 — La facture du marché

### Q6
#### Solution
Chaque montant de la colonne D s'obtient en multipliant la quantité par le prix unitaire (rôle des colonnes confirmé par la formule demandée à la question suivante). La facture complétée de l'annexe 1 est :

| Produit | Quantité | Prix unitaire | Montant |
|---|---:|---:|---:|
| Pua'a roti | 1 | 1 760 F | 1 760 F |
| Firi-firi | 2 | 500 F | 1 000 F |
| Poisson perroquet | 2 | 1 200 F | 2 400 F |
| Taro | 1 | 800 F | 800 F |
| Fe'i | 1 | 400 F | 400 F |
| Miti haari | 1 | 500 F | 500 F |

Le total est la somme des montants :

$$1760 + 1000 + 2400 + 800 + 400 + 500 = 6860\ \text{F}$$

**Total de la facture : 6 860 F** (valeur cohérente avec celle admise par la suite de l'énoncé).

### Q7
#### Solution
La cellule D3 doit contenir le produit de la quantité, saisie en B3, par le prix unitaire, saisi en C3 :

**=B3*C3**

(Les deux autres propositions sont fausses : `=1*500` fige une valeur au lieu de recalculer, et `=B3+C3` additionne au lieu de multiplier.)

### Q8
#### Solution
La remise est 15 % du montant total de la facture :

$$6860 \times \frac{15}{100} = 1029\ \text{F}$$

**Montant de la remise : 1 029 F.**

### Q9
#### Solution
Le prix payé est le total diminué de la remise :

$$6860 - 1029 = 5831\ \text{F}$$

**Prix payé par Maui : 5 831 F.**

## Exercice 3 — La tyrolienne

### Q10
#### Solution
Sur le schéma de l'annexe 1, on porte les données de l'énoncé : la hauteur 8 m de la plateforme K au-dessus du sol, la distance 40 m entre les deux arbres (qui est la longueur OL), la longueur 40,3 m du câble (de K à L), et on code l'angle droit en O du triangle KOL. Le point O se situe sur le premier arbre, à la même hauteur que la plateforme L ; S est le pied du second arbre et LS la hauteur cherchée de la plateforme d'arrivée :

```text
   K (plateforme de départ, 8 m au-dessus du sol)
   |\
   | \
KO |  \  KL = 40,3 m (câble)
   |   \
   O----L   (L : plateforme d'arrivée, à la hauteur LS)
   |    |
   |    | LS
   |    |
   |    S
___|____|___  SOL    (distance entre les arbres : OL = 40 m)
```

### Q11
#### Solution
Le triangle KOL est rectangle en O et KL en est l'hypoténuse (c'est le côté le plus long). Le théorème de Pythagore donne :

$$KL^2 = KO^2 + OL^2$$

$$KO^2 = KL^2 - OL^2$$

$$KO^2 = 40{,}3^2 - 40^2$$

$$KO^2 = 1624{,}09 - 1600 = 24{,}09$$

$$KO = \sqrt{24{,}09} \approx 4{,}9\ \text{m}$$

**KO ≈ 4,9 m** (valeur confirmée par l'énoncé, qui l'admet pour la suite).

### Q12
#### Solution
La plateforme K se trouve à 8 m au-dessus du sol et le dénivelé entre les deux plateformes vaut KO = 4,9 m. La hauteur de la plateforme d'arrivée est donc :

$$LS = 8 - 4{,}9 = 3{,}1\ \text{m}$$

**La plateforme d'arrivée se trouve à 3,1 m au-dessus du sol.**

### Q13
#### Solution
On applique la formule de l'énoncé avec KO = 4,9 m et OL = 40 m :

$$\frac{KO}{OL} \times 100 = \frac{4{,}9}{40} \times 100 = 12{,}25$$

**La pente de la tyrolienne est de 12,25 %.**

### Q14
#### Solution
La norme de sécurité exige une pente qui ne dépasse pas 8 %. Or la pente calculée vaut 12,25 %, et $12{,}25 > 8$. **Les normes de sécurité ne sont pas respectées : la tyrolienne est trop pentue pour être utilisée.**

## Exercice 4 — L'aller-retour à Moorea

### Q15
#### Solution
Maeva a 20 ans : elle relève du tarif « Étudiant (− 26 ans) », soit 1 180 F l'aller-retour pour la personne. Son vélo coûte 480 F l'aller-retour :

$$1180 + 480 = 1660\ \text{F}$$

**Le voyage aller-retour coûte 1 660 F pour Maeva et son vélo.**

### Q16
#### Solution
Maeva renonce à son vélo et loue un vélo électrique sur place. Le coût est la somme du billet aller-retour (tarif étudiant, 1 180 F) et de la location pour la journée (4 500 F) :

$$1180 + 4500 = 5680\ \text{F}$$

**Le billet aller-retour et la location du vélo électrique coûtent bien 5 680 F à Maeva.**

### Q17
#### Solution
Maeva a 20 ans : pour elle, le tarif du package 1 journée (8 heures) est celui de la ligne « Adulte » :

**Coût du package 1 journée : 5 500 F.**

### Q18
#### Solution
Comparaison des deux solutions :
- billet aller-retour + location d'un vélo électrique à Moorea : 5 680 F (question 2) ;
- package 1 journée : 5 500 F (question 3).

$$5680 - 5500 = 180\ \text{F}$$

**La solution la moins chère pour Maeva est le package 1 journée, qui coûte 5 500 F et lui fait économiser 180 F.**

## Exercice 5 — Le circuit du catamaran

### Q19
#### Solution
Méthode : relever sur le plan du circuit (page 6 du sujet) les longueurs déjà portées, exprimées en pas. Si la longueur AB y figure, elle se lit directement ; sinon, on la déduit du reste du circuit — soit par différence entre la longueur totale du tour et la somme des autres tronçons, soit par le théorème de Pythagore si le trajet de A à B et les longueurs portées forment un triangle rectangle.

**Limite** : le plan du circuit et l'annexe 2 sont des images sans texte dans la source, et aucune longueur n'apparaît dans le texte de l'énoncé. La valeur numérique de AB n'est donc pas déductible ; elle n'est pas donnée ici pour ne pas être inventée.

### Q20
#### Solution
Le programme Scratch de l'annexe 2 doit faire décrire au bateau un tour complet du circuit, dans le sens indiqué sur le plan, en partant du point « départ » et en y revenant. Méthode de complétion :

- pour chaque tronçon droit du circuit, un bloc « avancer de N pas », N étant la longueur du tronçon lue sur le plan (en pas) ;
- à chaque changement de direction, un bloc « tourner ⟨à droite / à gauche⟩ de X degrés », X étant l'angle du changement de cap (angle supplémentaire de l'angle intérieur du circuit au sommet considéré) ;
- les blocs s'enchaînent dans l'ordre du circuit jusqu'au retour au point de départ ; une boucle « répéter » peut remplacer la répétition si le circuit est régulier.

**Limite** : l'annexe 2 (programme à compléter) et le plan sont des images sans texte dans la source. Les valeurs exactes (nombres de pas et angles) ne sont pas déductibles et ne sont pas données ici pour ne pas être inventées.

## Bilan

- **Exercice 1 (QCM)** : réponses A (70 F), B (14), B (3/15), C (158,4 m³) ; question 5 : la droite passant par (0 ; 10) et (5 ; 0), la lettre n'étant pas déductible de la source (graphiques en images).
- **Exercice 2** : montants 1 760, 1 000, 2 400, 800, 400 et 500 F, total 6 860 F ; formule **=B3*C3** ; remise **1 029 F** ; prix payé **5 831 F**.
- **Exercice 3** : KO ≈ **4,9 m** (théorème de Pythagore), plateforme d'arrivée à **3,1 m** du sol, pente **12,25 %** > 8 % : **normes de sécurité non respectées**.
- **Exercice 4** : **1 660 F** (billet étudiant + vélo) ; **5 680 F** vérifiés (billet + location vélo électrique) ; package 1 journée **5 500 F**, moins cher de **180 F**.
- **Exercice 5** : méthodes données (lecture du plan et déduction de AB, enchaînement des blocs « avancer » et « tourner ») ; valeurs numériques non déductibles de la source texte, aucune inventée.
- **Points à ne pas laisser passer** : l'exercice 2 entier (26 points d'opérations simples), les questions 3 à 5 de l'exercice 3 une fois KO admis, et l'exercice 4 entier (lecture de tableau) : aucune n'exige plus d'une ou deux opérations.
