# DNB Professionnelle — Mathématiques — Polynésie voie professionnelle 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d535fdbae91c7c6e2d89fa4b0946d89936aa773#diff-10b07a9a0108bc11ddb5b79f3e4c98367ef76edcdb64ff98e0a8e15d45bde530) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série professionnelle, session 2024 (Polynésie, sujet 24PROMATPO1) : durée 2 h, 100 points, deux annexes (pages 7/8 et 8/8) à rendre avec la copie. Le sujet autorise une calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège. L'unité monétaire est le franc CFP (F). Les exercices sont indépendants et, pour chaque question, toute trace de recherche laissée sur la copie est prise en compte dans la notation.

Le sujet compte cinq exercices et vingt questions :

- **Exercice 1 (20 points)** — questionnaire à choix multiples de cinq questions : calcul numérique, moyenne, probabilité, volume d'un pavé droit, représentation graphique d'une fonction affine ;
- **Exercice 2 (26 points)** — facture sur tableur d'achats au marché de Papeete : complétion de la facture, formule de calcul, remise de 15 % et prix payé ;
- **Exercice 3 (20 points)** — tyrolienne entre deux arbres : schéma à compléter, théorème de Pythagore, hauteur de la plateforme d'arrivée, pente et norme de sécurité ;
- **Exercice 4 (16 points)** — aller-retour Papeete–Moorea : lecture d'un tableau de tarifs, additions et comparaison de deux formules ;
- **Exercice 5 (18 points)** — circuit d'un catamaran autour de Moorea : lecture d'un plan et complétion d'un programme Scratch.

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

$$
\begin{aligned}
\frac{8 + 18 + 14 + 16 + 12 + 16}{6} &= \frac{84}{6} \\
&= 14
\end{aligned}
$$

**Réponse B : 14.** (Les propositions 84 et 6 sont les distracteurs : 84 est la somme des notes et 6 leur nombre.)

### Q3
#### Solution
Il y a 3 boules rouges parmi 15 boules au total, et chaque boule a la même chance d'être tirée :

$$p(\text{boule rouge}) = \frac{3}{15}$$

**Réponse B : 3/15.**

### Q4
#### Solution
Le volume d'un pavé droit est le produit de ses trois dimensions :

$$
\begin{aligned}
V &= L \times l \times h \\
&= 12 \times 6 \times 2{,}20 \\
&= 158{,}4\ \text{m}^3
\end{aligned}
$$

**Réponse C : 158,4 m³.**

### Q5
#### Solution
La fonction $f$ définie par $f(x) = -2x + 10$ est une fonction affine. Sa représentation graphique est donc une **droite** de coefficient directeur $-2$ (droite descendante).

On obtient $f(0) = 10$ et $f(5) = 0$.

**Réponse A.** Seule la droite du graphique A passe par les deux points $(0\,;\,10)$ et $(5\,;\,0)$.

## Exercice 2 — La facture du marché

### Q6
#### Solution
Chaque montant de la colonne D s'obtient en multipliant la quantité (colonne B) par le prix unitaire (colonne C). Voici la facture complétée de l'annexe 1.

```text
          A               B              C            D
1  Aliment             Quantité  Prix unitaire en F  Prix en F
2  Pua'a roti              1            1 760          1 760
3  Firi-firi               2              500          1 000
4  Poisson perroquet       2            1 200          2 400
5  Taro                    1              800            800
6  Fe'i                    1              400            400
7  Miti haari              1              500            500
8                                  Prix total en F     6 860
```

Le total est la somme des montants :

$$1760 + 1000 + 2400 + 800 + 400 + 500 = 6860\ \text{F}$$

**Total de la facture : 6 860 F** (valeur cohérente avec celle admise par la suite de l'énoncé).

### Q7
#### Solution
La cellule D3 doit contenir le produit de la quantité, saisie en B3, par le prix unitaire, saisi en C3 :

**=B3*C3**

(`=1*500` donne 500 F alors que Maui achète deux paquets à 500 F, soit 1 000 F. La formule `=B3+C3` additionne la quantité et le prix unitaire au lieu de les multiplier.)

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
Sur le schéma de l'annexe 1, inscrire **8 m** sur la flèche verticale qui va du sol au niveau de K et **40,3 m** le long du câble KL. La distance de 40 m entre les arbres et l'angle droit en O sont déjà indiqués.

Le point O se situe sur le premier arbre, à la même hauteur que la plateforme L. S est le pied du second arbre et LS la hauteur cherchée de la plateforme d'arrivée.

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
   |    |
___|____S___  SOL    (distance entre les arbres : OL = 40 m)
```

### Q11
#### Solution
Le triangle KOL est rectangle en O et KL en est l'hypoténuse (c'est le côté le plus long). Le théorème de Pythagore donne :

$$
\begin{aligned}
KL^2 &= KO^2 + OL^2 \\
KO^2 &= KL^2 - OL^2 \\
&= 40{,}3^2 - 40^2 \\
&= 1624{,}09 - 1600 \\
&= 24{,}09 \\
KO &= \sqrt{24{,}09} \\
&\approx 4{,}9\ \text{m}
\end{aligned}
$$

**KO ≈ 4,9 m** (valeur confirmée par l'énoncé, qui l'admet pour la suite).

### Q12
#### Solution
La plateforme K se trouve à 8 m au-dessus du sol et le dénivelé entre les deux plateformes vaut KO = 4,9 m. La hauteur de la plateforme d'arrivée est donc :

$$
\begin{aligned}
LS &= 8 - 4{,}9 \\
&= 3{,}1\ \text{m}
\end{aligned}
$$

**La plateforme d'arrivée se trouve à 3,1 m au-dessus du sol.**

### Q13
#### Solution
On applique la formule de l'énoncé avec KO = 4,9 m et OL = 40 m :

$$
\begin{aligned}
\frac{KO}{OL} \times 100 &= \frac{4{,}9}{40} \times 100 \\
&= 12{,}25
\end{aligned}
$$

**La pente de la tyrolienne est de 12,25 %.**

### Q14
#### Solution
La norme de sécurité exige une pente qui ne dépasse pas 8 %. Or la pente calculée vaut 12,25 %, et $12{,}25 > 8$. **Les normes de sécurité ne sont pas respectées : la tyrolienne est trop pentue pour être utilisée.**

## Exercice 4 — L'aller-retour à Moorea

### Q15
#### Solution
Maeva est étudiante et a 20 ans. Elle relève du tarif « Étudiant (− 26 ans) », soit 1 180 F l'aller-retour pour la personne. Son vélo coûte 480 F l'aller-retour :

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
Sur le quadrillage, le segment vertical de 20 pas à droite du circuit mesure deux grands carreaux. Un grand carreau représente donc $20 \div 2 = 10$ pas. Entre A et B, on compte six grands carreaux.

$$6 \times 10 = 60$$

**AB mesure 60 pas.**

### Q20
#### Solution
Les trois blocs à compléter dans l'annexe 2 se lisent de haut en bas.

1. **Avancer de 80 pas** vers la gauche. Le côté inférieur du circuit mesure huit grands carreaux de 10 pas.
2. **Tourner à gauche de 90°** en B. Le bateau arrive de la gauche et doit se diriger vers le haut.
3. **Avancer de 60 pas** pour aller de B à A.

En A, le dernier quart de tour à droite et les 20 pas déjà inscrits ramènent le bateau au point de départ.

## Bilan

- **Exercice 1 (QCM)** — A (70 F), B (14), B (3/15), C (158,4 m³) et A (droite passant par les points (0 ; 10) et (5 ; 0)).
- **Exercice 2** : montants 1 760, 1 000, 2 400, 800, 400 et 500 F, total 6 860 F ; formule **=B3*C3** ; remise **1 029 F** ; prix payé **5 831 F**.
- **Exercice 3** : KO ≈ **4,9 m** (théorème de Pythagore), plateforme d'arrivée à **3,1 m** du sol, pente **12,25 %** > 8 % : **normes de sécurité non respectées**.
- **Exercice 4** : **1 660 F** (billet étudiant + vélo) ; **5 680 F** vérifiés (billet + location vélo électrique) ; package 1 journée **5 500 F**, moins cher de **180 F**.
- **Exercice 5** — AB mesure **60 pas**. Les trois blocs à compléter sont « avancer de 80 pas », « tourner à gauche de 90° » et « avancer de 60 pas ».
- **Points à ne pas laisser passer** : l'exercice 2 entier (26 points d'opérations simples), les questions 3 à 5 de l'exercice 3 une fois KO admis, et l'exercice 4 entier (lecture de tableau).
