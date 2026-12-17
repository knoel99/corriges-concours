# DNB Professionnelle — Mathématiques — Polynésie voie professionnelle 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8d535fdbae91c7c6e2d89fa4b0946d89936aa773#diff-f859cf0b62e3bffd63920b5c9ad0f31135f6a7e8d8408c50b444e2d9c8acbb31) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série professionnelle, session 2024 (Polynésie, sujet 24PROMATPO1) : durée **2 h** pour **100 points**, deux annexes (pages 7/8 et 8/8) **à rendre avec la copie**. Le sujet autorise une calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège. L'unité monétaire est le franc CFP (F). Les exercices sont **indépendants**. Pour une question inachevée, laisser une trace de la recherche sur la copie. Le correcteur en tiendra compte.

**Découpage et notions mobilisées** — cinq exercices, vingt questions :

- **Exercice 1, QCM (20 points)** : calcul numérique (double, dépenses), moyenne d'une série, probabilité en situation d'équiprobabilité, volume d'un pavé droit, lecture de la représentation graphique d'une fonction affine ;
- **Exercice 2, facture tableur (26 points)** : multiplication quantité × prix unitaire, références de cellules et formule de tableur, calcul d'un pourcentage (remise), soustraction de la remise pour obtenir le prix payé ;
- **Exercice 3, tyrolienne (20 points)** : report de données sur un schéma, théorème de Pythagore, complément de hauteurs, calcul de pente et comparaison à une norme ;
- **Exercice 4, tarifs de transport (16 points)** : lecture d'un tableau de tarifs à double entrée, additions, comparaison de deux formules ;
- **Exercice 5, Scratch (18 points)** : lecture d'un plan, longueur d'un segment en « pas », complétion d'un programme de déplacement (blocs « avancer » et « tourner »).

**Difficulté et gestion du temps** : épreuve entièrement dans le programme du collège, très accessible. Les 120 minutes pour 100 points donnent en moyenne 1,2 minute par point. En réservant vingt minutes pour la relecture, on peut consacrer une demi-heure à l'exercice 2, vingt minutes à chacun des exercices 1 et 3 et un quart d'heure à chacun des exercices 4 et 5. **Questions abordables à ne pas manquer** : tout l'exercice 2 (opérations simples, gros barème), les questions 3 à 5 de l'exercice 3 (les valeurs utiles y sont données ou admises), tout l'exercice 4 (simple lecture de tableau). Le QCM se traite d'abord sans justifier : éliminer les réponses visiblement fausses suffit souvent à trancher.

## Exercice 1 — Questionnaire à choix multiples (Q1 à Q5)

**Rappel de cours** : la moyenne d'une série statistique est la somme des valeurs divisée par leur nombre. Dans une situation d'équiprobabilité, la probabilité d'un événement est le nombre de cas favorables divisé par le nombre de cas possibles. Le volume d'un pavé droit est le produit de ses trois dimensions ($V = L \times l \times h$), et s'exprime en unités cubes. Une fonction affine $f(x) = ax + b$ est représentée par une droite de coefficient directeur $a$ et d'ordonnée à l'origine $b$ : elle passe par le point $(0\,;\,b)$.

Consigne du sujet : une seule réponse exacte par question, à recopier sans justifier. Les vérifications servent à contrôler le choix.

### Q1
> [!INDICATION]
> Traduire chaque phrase de l'énoncé par une opération : « le double de » puis « 2 fois 15 F », et enfin « combien reste-t-il ».

#### Solution
Rai possède le double de Pauro, soit $2 \times 50 = 100$ F. Il dépense $2 \times 15 = 30$ F. Il lui reste donc :

$$100 - 30 = 70\ \text{F}$$

**Réponse A : 70 F.**

### Q2
> [!INDICATION]
> Calculer d'abord la somme des six notes, puis diviser par leur nombre.

#### Solution
$$
\begin{aligned}
\frac{8 + 18 + 14 + 16 + 12 + 16}{6} &= \frac{84}{6} \\
&= 14
\end{aligned}
$$

**Réponse B : 14.**

> [!PIEGE]
> Les deux autres propositions sont les pièges classiques : 84 est la somme des notes et 6 est leur nombre ; ni l'un ni l'autre n'est la moyenne.

### Q3
> [!INDICATION]
> Compter les boules qui réalisent l'événement, puis toutes les boules de l'urne : le quotient des deux est la probabilité cherchée.

#### Solution
Il y a 3 boules rouges parmi 15 boules au total, et chaque boule a la même chance d'être tirée :

$$p(\text{boule rouge}) = \frac{3}{15}$$

**Réponse B : 3/15.**

> [!PIEGE]
> Ne pas utiliser le nombre de boules bleues (5) ou le nombre de boules non rouges (12) : seules les boules rouges réalisent l'événement.

### Q4
> [!INDICATION]
> Le volume d'un pavé droit est le produit de ses trois dimensions ; bien prendre les trois valeurs de l'énoncé, y compris la hauteur en mètres.

#### Solution
$$
\begin{aligned}
V &= L \times l \times h \\
&= 12 \times 6 \times 2{,}20 \\
&= 158{,}4\ \text{m}^3
\end{aligned}
$$

**Réponse C : 158,4 m³.**

> [!PIEGE]
> En additionnant les trois longueurs, on obtient $12 + 6 + 2{,}20 = 20{,}2$ m. La réponse A reprend ce nombre avec une unité de volume. Pour obtenir le volume en m³, il faut multiplier les trois dimensions.

### Q5
> [!INDICATION]
> Les trois graphiques représentent des droites. Utiliser le signe du coefficient directeur pour écarter celle qui monte de gauche à droite.

> [!INDICATION]
> Calculer les images de 0 et de 5, puis repérer les deux points correspondants sur les graphiques.

#### Solution
$f$ est affine : sa représentation graphique est une **droite**, d'ordonnée à l'origine $f(0) = 10$ et de coefficient directeur $-2$ (droite descendante). Comme $-2 \times 5 + 10 = 0$, elle passe par les points de coordonnées $(0\,;\,10)$ et $(5\,;\,0)$.

**Réponse A.** Seule la droite du graphique A passe par ces deux points.

> [!METHODE]
> Pour reconnaître la droite d'une fonction affine, choisir deux abscisses distinctes, calculer leurs images et vérifier que les deux points obtenus appartiennent à la droite.

## Exercice 2 — La facture du marché (Q6 à Q9)

**Rappel de cours** : dans un tableur, une cellule se désigne par sa colonne (lettre) et sa ligne (numéro) : B3 est la cellule de la colonne B, ligne 3. Une formule commence par le signe « = » et se recopie vers le bas en s'adaptant. Prendre t % d'une quantité, c'est la multiplier par $\frac{t}{100}$. Le prix payé après une remise est le total moins la remise.

### Q6
> [!INDICATION]
> Pour chaque ligne d'achat, le montant est « quantité × prix unitaire » ; le total de la facture est la somme des montants.

#### Solution
Dans l'annexe 1, on multiplie la quantité (colonne B) par le prix unitaire (colonne C) pour remplir la colonne D.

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

**Total de la facture : 6 860 F**, valeur cohérente avec celle admise par la suite de l'énoncé.

> [!PIEGE]
> Les achats « deux paquets de Firi-firi » et « deux poissons perroquet » demandent bien une multiplication (2 × 500 et 2 × 1 200) : recopier le prix unitaire tel quel fausse le total.

### Q7
> [!INDICATION]
> Le montant de la ligne 3 doit se recalculer si la quantité ou le prix change. Repérer les références des deux cellules à utiliser sur cette ligne.

#### Solution
La cellule D3 doit contenir le produit de la quantité saisie en B3 par le prix unitaire saisi en C3 :

**=B3*C3**

> [!PIEGE]
> `=1*500` donne 500 F alors que Maui achète deux paquets à 500 F, soit 1 000 F. La formule `=B3+C3` additionne la quantité et le prix unitaire au lieu de les multiplier.

### Q8
> [!INDICATION]
> Prendre 15 % d'un montant, c'est le multiplier par 15/100. Appliquer cela au total de la facture.

#### Solution
$$6860 \times \frac{15}{100} = 1029\ \text{F}$$

**Montant de la remise : 1 029 F.**

### Q9
> [!INDICATION]
> Le prix payé s'obtient à partir du total et de la remise calculée à la question précédente.

#### Solution
$$6860 - 1029 = 5831\ \text{F}$$

**Prix payé par Maui : 5 831 F.**

> [!METHODE]
> Remise puis prix payé : deux étapes séparées (t % du total, puis total moins remise). On peut vérifier son résultat en calculant directement $(100 - 15)\ \% = 85\ \%$ du total : $6860 \times 0{,}85 = 5831$ F, la même valeur.

## Exercice 3 — La tyrolienne (Q10 à Q14)

**Rappel de cours** : si un triangle est rectangle, le théorème de Pythagore relie le carré de l'hypoténuse (le côté opposé à l'angle droit, le plus long) aux carrés des deux autres côtés. Une pente en pourcentage compare un dénivelé vertical à une distance horizontale : $\text{pente} = \dfrac{\text{dénivelé}}{\text{distance horizontale}} \times 100$.

### Q10
> [!INDICATION]
> Repérer les deux longueurs à compléter. La flèche verticale part du sol et le segment incliné relie les deux plateformes.

#### Solution
Sur le schéma de l'annexe 1, inscrire **8 m** sur la flèche verticale qui va du sol au niveau de K et **40,3 m** le long du câble KL. La distance de 40 m entre les arbres et l'angle droit en O sont déjà indiqués.

Le point O est sur le premier arbre, à la même hauteur que la plateforme L. S est le pied du second arbre et LS la hauteur cherchée.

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
> [!INDICATION]
> Dans le triangle KOL rectangle en O, identifier l'hypoténuse : c'est le côté le plus long, celui qui s'étend de K à L. Écrire alors le théorème de Pythagore et isoler KO².

> [!INDICATION]
> Soustraire les **carrés** des longueurs connues avant de prendre la racine carrée.

#### Solution
KL est l'hypoténuse du triangle KOL rectangle en O :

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

> [!PIEGE]
> Ne pas calculer $40{,}3 - 40 = 0{,}3$ puis mettre au carré : c'est la différence des **carrés** qu'il faut prendre, pas le carré de la différence.

### Q12
> [!INDICATION]
> KO, calculé à la question précédente, est le dénivelé entre les deux plateformes ; or la hauteur de la plateforme de départ est donnée.

#### Solution
La plateforme K est à 8 m du sol ; en descendant le long du câble, on perd le dénivelé KO = 4,9 m :

$$
\begin{aligned}
LS &= 8 - 4{,}9 \\
&= 3{,}1\ \text{m}
\end{aligned}
$$

**La plateforme d'arrivée se trouve à 3,1 m au-dessus du sol.**

### Q13
> [!INDICATION]
> Appliquer la formule de l'énoncé avec les valeurs données (KO = 4,9 et OL = 40) : une pente en pourcentage rapporte le dénivelé à la distance horizontale.

#### Solution
$$
\begin{aligned}
\frac{KO}{OL} \times 100 &= \frac{4{,}9}{40} \times 100 \\
&= 12{,}25
\end{aligned}
$$

**La pente de la tyrolienne est de 12,25 %.**

> [!PIEGE]
> Diviser par OL = 40 m (distance **horizontale** entre les arbres), pas par la longueur du câble KL = 40,3 m : la formule de l'énoncé le précise.

### Q14
> [!INDICATION]
> La norme fixe une limite à ne pas dépasser : comparer la pente calculée à 8 % et conclure en une phrase.

#### Solution
La pente calculée vaut 12,25 %, or $12{,}25 > 8$ : la pente dépasse le maximum autorisé. **Les normes de sécurité ne sont pas respectées — la tyrolienne est trop pentue pour être utilisée.**

> [!METHODE]
> Pour justifier la réponse, comparer la pente calculée à la limite fixée dans l'énoncé, puis préciser si la norme est respectée.

## Exercice 4 — L'aller-retour à Moorea (Q15 à Q18)

**Rappel de cours** : dans un tableau de tarifs à double entrée, croiser la ligne (catégorie de personne ou de véhicule) et la colonne (aller simple ou aller-retour) avant tout calcul. Comparer deux formules revient à comparer deux totaux et à chiffrer leur différence.

### Q15
> [!INDICATION]
> Maeva est une étudiante de 20 ans. Repérer la ligne de tarif qui la concerne et la colonne « Aller-retour », pour elle puis pour son vélo, et additionner.

#### Solution
Étudiante de 20 ans, Maeva relève du tarif « Étudiant (− 26 ans) » : 1 180 F l'aller-retour. Le vélo coûte 480 F l'aller-retour :

$$1180 + 480 = 1660\ \text{F}$$

**Le voyage aller-retour coûte 1 660 F pour Maeva et son vélo.**

> [!PIEGE]
> Le tarif « Adulte » de 2 250 F ne tient pas compte du tarif réduit accordé aux étudiants de moins de 26 ans.

### Q16
> [!INDICATION]
> C'est une question « vérifier que » : poser l'addition du billet aller-retour (tarif étudiant) et de la location du vélo électrique pour la journée, et conclure que l'on retrouve le montant annoncé.

#### Solution
$$1180 + 4500 = 5680\ \text{F}$$

**Le billet aller-retour et la location du vélo électrique coûtent bien 5 680 F à Maeva.**

### Q17
> [!INDICATION]
> Dans la publicité des packages, repérer la durée « 1 journée, 8 heures » puis la ligne qui correspond à l'âge de Maeva.

#### Solution
Maeva a 20 ans : pour elle, le tarif du package 1 journée est celui de la ligne « Adulte » :

**Coût du package 1 journée : 5 500 F.**

### Q18
> [!INDICATION]
> Comparer les deux totaux obtenus aux questions précédentes et chiffrer l'écart pour justifier.

#### Solution
- billet aller-retour + location d'un vélo électrique à Moorea : 5 680 F ;
- package 1 journée : 5 500 F.

$$5680 - 5500 = 180\ \text{F}$$

**La solution la moins chère pour Maeva est le package 1 journée (5 500 F), qui lui fait économiser 180 F.**

> [!METHODE]
> Question « indiquer la solution la moins chère, justifier » : donner les deux totaux, leur différence, puis une phrase de conclusion qui nomme la solution retenue. Une comparaison sans chiffre n'est pas une justification.

> [!PIEGE]
> La question compare uniquement les deux solutions citées ; on peut noter en passant que le package ½ journée (4 800 F) serait encore moins cher si trois heures suffisaient, mais la réponse attendue reste le package 1 journée face au billet + location.

## Exercice 5 — Le circuit du catamaran (Q19 et Q20)

**Rappel de cours** — Dans Scratch, le bloc « avancer » déplace le bateau dans la direction où il regarde. Le sens d'un virage se détermine en se plaçant dans le sens de la marche.

### Q19
> [!INDICATION]
> Repérer un segment dont la longueur est indiquée en pas et compter les grands carreaux qu'il couvre.

> [!INDICATION]
> En déduire le nombre de pas par grand carreau, puis compter les grands carreaux entre A et B.

#### Solution
Sur le quadrillage, le segment vertical de 20 pas à droite du circuit mesure deux grands carreaux. Un grand carreau représente donc $20 \div 2 = 10$ pas. Entre A et B, on compte six grands carreaux.

$$6 \times 10 = 60$$

**AB mesure 60 pas.**

### Q20
> [!INDICATION]
> Décomposer le circuit en tronçons droits : chacun se programme par un bloc « avancer », chaque changement de direction par un bloc « tourner », dans l'ordre du sens du circuit.

> [!INDICATION]
> Compter les grands carreaux du bas du circuit. En B, regarder dans quelle direction arrive le bateau et repérer le virage à prendre pour rejoindre A.

#### Solution
Le bateau part vers la droite. Après les 20 premiers pas, il tourne à droite et descend de 80 pas.

Les trois blocs à compléter dans l'annexe 2 se lisent de haut en bas.

1. **Avancer de 80 pas** vers la gauche. Le côté inférieur du circuit mesure huit grands carreaux de 10 pas.
2. **Tourner à gauche de 90°** en B. Le bateau arrive de la gauche et doit se diriger vers le haut.
3. **Avancer de 60 pas** pour aller de B à A.

En A, le dernier quart de tour à droite et les 20 pas déjà inscrits ramènent le bateau au point de départ.

> [!METHODE]
> Pour vérifier le retour au départ, comparer les distances parcourues dans les deux sens sur chaque axe. Vers la droite, on parcourt $20 + 40 + 20 = 80$ pas, autant que vers la gauche. Vers le haut, on parcourt $20 + 60 = 80$ pas, autant que vers le bas.

## Bilan

**Méthodes à retenir** :

- QCM : traduire chaque phrase par une opération avant de regarder les propositions, puis vérifier le choix retenu (moyenne = somme ÷ effectif ; probabilité = favorables ÷ possibles ; volume du pavé droit = produit des trois dimensions ; fonction affine = droite passant par $(0\,;\,b)$).
- Pourcentages : t % d'un montant = montant × t/100 ; prix payé = total − remise (contrôle : total × (100 − t)/100).
- Tableur — La formule commence par « = ». Les références de cellules (lettre de colonne et numéro de ligne) permettent de recalculer le montant si les données changent.
- Géométrie : théorème de Pythagore dans un triangle rectangle (hypoténuse = côté le plus long, différence des carrés avant la racine pour trouver un côté de l’angle droit) ; pente = dénivelé ÷ distance horizontale × 100.
- Comparaison de tarifs : croiser ligne et colonne du tableau, additionner, chiffrer la différence, conclure par une phrase.

**Pré-requis à revoir** : doubles et multiples, moyenne et effectif, probabilités équiprobables, volumes usuels (pavé droit), lecture de la droite représentant une fonction affine (coefficient directeur, ordonnée à l'origine), calcul de pourcentages, théorème de Pythagore et sa réciproque de reconnaissance du triangle rectangle, blocs de déplacement Scratch.

**Questions classiques transposables** : Q2 (moyenne avec distracteurs somme/effectif), Q4 (volume avec distracteur « somme des dimensions »), Q8–Q9 (remise puis prix payé), Q11–Q13 (Pythagore puis pente d'un câble, d'une route ou d'une rampe), Q18 (choix de la formule la moins chère entre deux options chiffrées), Q19–Q20 (lecture d'un plan et programme de déplacement).
