# DNB Professionnelle — Mathématiques (décembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e80f51aab41af8f8fe7f41e0e241cfb54d225b65#diff-588923790da3dca74ecf0b378a0f3ba300de67b2c2c47f5209ce870f9477c2b1) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session 2025 — sujet de décembre 2025 (code 25PROMATNC1, durée 2 h 00, 100 points, 12 pages). Les candidats répondent directement sur le sujet. L'usage de la calculatrice avec mode examen activé est autorisé (calculatrice « type collège » également autorisée) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **sept exercices indépendants**, réunis autour du thème de l'apiculture (David, producteur de miel) :

- **Exercice 1 — QCM (15 points)** : cinq questions à choix multiples (une seule réponse exacte) : puissance, écriture scientifique, calcul littéral avec substitution, montant d'une réduction en pourcentage, somme des angles d'un triangle ;
- **Exercice 2 — Devis et facture (13 points)** : lecture d'un devis, nombre de cartons de cire à commander, complétion d'une facture (prix, total, remise de 5 %, net à payer) ;
- **Exercice 3 — Peinture des ruches (11 points)** : ruche en pavé droit, aire des faces en bois à peindre, nombre de pots de peinture nécessaires pour 6 ruches en 4 couches ;
- **Exercice 4 — Géométrie (15 points)** : rectangle ABDE, triangle BCD isocèle en C, F milieu de [BD] ; théorème de Pythagore et cosinus dans un triangle rectangle ;
- **Exercice 5 — Masse et volume de miel (20 points)** : proportionnalité masse/volume, fonction linéaire $f(x) = 1{,}4x$, formule de tableur, moyenne sur 5 ruches puis sur 6 ruches ;
- **Exercice 6 — Statistiques (16 points)** : effectifs, fréquences en pourcentage, lecture de phrases à compléter, histogramme des effectifs ;
- **Exercice 7 — Logo en alvéole (10 points)**. Choix du programme qui trace un hexagone régulier parmi trois scripts Scratch, probabilité de se tromper et correction du script de David.

## Exercice 1 — Questionnaire à choix multiples (15 points)

Pour chaque question, une seule des trois réponses proposées est exacte.

### Q1a
#### Solution

$$4^3 = 4 \times 4 \times 4 = 64$$

**Réponse : $4 \times 4 \times 4$.**

### Q1b
#### Solution

$$650\,000 = 6{,}5 \times 100\,000 = 6{,}5 \times 10^5$$

**Réponse : $6{,}5 \times 10^5$.**

### Q1c
#### Solution

Pour $a = 6$ et $b = 2$ :

$$
\begin{aligned}
5a - 3b &= 5 \times 6 - 3 \times 2 \\
        &= 30 - 6 \\
        &= 24
\end{aligned}
$$

**Réponse : 24.**

### Q1d
#### Solution

Le montant de la réduction vaut 20 % du prix de l'article :

$$\frac{20}{100} \times 520 = 0{,}20 \times 520 = 104$$

**Réponse : 104 F.**

### Q1e
#### Solution

La somme des angles d'un triangle vaut 180°. Le triangle comporte un angle droit (90°) et un angle de 36°, donc :

$$\widehat{ABC} = 180° - 90° - 36° = 54°$$

**Réponse : 54°.**

## Exercice 2 — Devis et facture (13 points)

David produit du miel et installe six nouvelles ruches sur son terrain.

### Q2a
#### Solution

Sur le devis, la ligne « Toit en métal » indique directement le prix unitaire :

$$\boxed{990\ \text{F}}$$

### Q2b
#### Solution

Les feuilles de cire sont vendues uniquement par cartons de 60 feuilles. Pour obtenir 180 feuilles :

$$\frac{180}{60} = 3$$

**David doit commander 3 cartons de feuilles de cire.**

### Q2c
#### Solution

Facture complétée :

$$
\begin{array}{lrrr}
\text{Désignation} & \text{Quantité} & \text{Prix unitaire (F)} & \text{Prix (F)} \\
\hline
\text{Kit ruche} & 6 & 12\,500 & 75\,000 \\
\text{Plancher plastique} & 6 & 1\,190 & 7\,140 \\
\text{Cadres filés} & 40 & 290 & 11\,600 \\
\text{Carton de cire} & 3 & 4\,000 & 12\,000 \\
\hline
\text{Total} & & & \mathbf{105\,740} \\
\text{Remise (5 \%)} & & & \mathbf{5\,287} \\
\text{Net à payer} & & & \mathbf{100\,453}
\end{array}
$$

Calculs intermédiaires :

$$6 \times 12\,500 = 75\,000$$

$$40 \times 290 = 11\,600$$

$$3 \times 4\,000 = 12\,000$$

$$75\,000 + 7\,140 + 11\,600 + 12\,000 = 105\,740$$

$$0{,}05 \times 105\,740 = 5\,287$$

$$105\,740 - 5\,287 = 100\,453$$

**Net à payer : $\boxed{100\,453\ \text{F}}$** (total 105 740 F, remise de 5 % = 5 287 F).

## Exercice 3 — Peinture des ruches (11 points)

Les ruches ont la forme d'un pavé droit, en bois avec un plancher en plastique et un toit en métal.

### Q3a
#### Solution

Une ruche étant un pavé droit, chaque face latérale est un **rectangle**.

### Q3b
#### Solution

Seules les faces en bois sont à peindre : le plancher est en plastique et le toit en métal, donc seules les **4 faces latérales** sont concernées. On lit sur le schéma les dimensions de la base, $L = 46\ \text{cm}$ et $\ell = 37\ \text{cm}$, ainsi que la hauteur $h = 24\ \text{cm}$.

L'aire latérale est le produit du périmètre de la base par la hauteur.

$$
\begin{aligned}
A &= 2(L + \ell) \times h \\
  &= 2 \times (46 + 37) \times 24 \\
  &= 2 \times 83 \times 24 \\
  &= 166 \times 24 \\
  &= 3\,984\ \text{cm}^2
\end{aligned}
$$

Comme $1\ \text{m}^2 = 10\,000\ \text{cm}^2$, on divise $3\,984$ par $10\,000$ pour convertir l'aire en mètres carrés.

**Pour une ruche, l'aire de bois à peindre est de $3\,984\ \text{cm}^2$, soit $0{,}3984\ \text{m}^2$.** La question Q3c retient la valeur arrondie de 0,4 m².

### Q3c
#### Solution

Surface totale à peindre : 6 ruches, 4 couches de peinture, 0,4 m² par ruche et par couche :

$$6 \times 0{,}4 \times 4 = 9{,}6\ \text{m}^2$$

Un pot de peinture permet de peindre 8 m² :

$$\frac{9{,}6}{8} = 1{,}2$$

On ne peut pas acheter une fraction de pot, et un seul pot ne suffit pas (8 m² < 9,6 m²) : il faut arrondir à l'entier supérieur.

**Il faut $\boxed{2\ \text{pots de peinture}}$.**

## Exercice 4 — Géométrie (15 points)

ABDE est un rectangle, le triangle BCD est isocèle en C et F est le milieu de [BD]. Le schéma n'est pas à l'échelle.

### Q4a
#### Solution

Dans un rectangle, les côtés opposés sont égaux, donc :

$$BD = AE = 37\ \text{cm}$$

F étant le milieu de [BD] :

$$
\begin{aligned}
BF &= \frac{BD}{2} \\
   &= \frac{37}{2} \\
   &= 18{,}5\ \text{cm}
\end{aligned}
$$

$$\boxed{BF = 18{,}5\ \text{cm}}$$

### Q4b
#### Solution

Le triangle BCF est rectangle en F ; le plus grand côté est l'hypoténuse [BC]. Le théorème de Pythagore s'écrit donc :

$$\boxed{BF^2 + CF^2 = BC^2}$$

**Réponse : la proposition $BF^2 + CF^2 = BC^2$.**

### Q4c
#### Solution

On lit $BC = 23{,}2\ \text{cm}$ sur le schéma et on a trouvé $BF = 18{,}5\ \text{cm}$ en Q4a. D'après la relation de Pythagore de la Q4b, avec les longueurs en centimètres,

$$
\begin{aligned}
CF^2 &= BC^2 - BF^2 \\
     &= 23{,}2^2 - 18{,}5^2 \\
     &= 538{,}24 - 342{,}25 \\
     &= 195{,}99
\end{aligned}
$$

Comme $CF$ est une longueur, $CF = \sqrt{195{,}99}\ \text{cm} \approx 13{,}9996\ \text{cm}$.

$$\boxed{CF \approx 14\ \text{cm}}$$

### Q4d
#### Solution

Dans le triangle CDF rectangle en F, par rapport à l'angle $\widehat{CDF}$ : le côté adjacent est [DF] et l'hypoténuse est [CD]. La formule utilisable est donc :

$$\cos(\widehat{CDF}) = \frac{\text{côté adjacent à } \widehat{CDF}}{\text{hypoténuse du triangle CDF}} = \frac{DF}{CD}$$

**Réponse : la proposition « cos $\widehat{CDF}$ = côté adjacent à l'angle $\widehat{CDF}$ / hypoténuse du triangle CDF ».**

### Q4e
#### Solution

Le schéma donne $DF = 18{,}5\ \text{cm}$ et $CD = 23{,}2\ \text{cm}$. D'après la Q4d,

$$
\begin{aligned}
\cos(\widehat{CDF}) &= \frac{DF}{CD} \\
                    &= \frac{18{,}5}{23{,}2} \\
                    &\approx 0{,}7974
\end{aligned}
$$

Avec la calculatrice en mode degrés, on utilise le quotient sans l'arrondir.

$$\widehat{CDF} = \cos^{-1}\left(\frac{18{,}5}{23{,}2}\right) \approx 37{,}1^\circ$$

**La mesure de l'angle $\widehat{CDF}$, arrondie à l'unité, est bien $\boxed{37^\circ}$.**

## Exercice 5 — Masse et volume de miel (20 points)

Masse et volume de miel récolté dans 5 ruches : volumes (L) 18 ; 5 ; 8 ; 26 ; 20 et masses (kg) 25,2 ; 7 ; 11,2 ; 36,4 ; 28.

### Q5a
#### Solution

Vérifions si le quotient masse/volume est constant :

$$\frac{25{,}2}{18} = 1{,}4$$

$$\frac{7}{5} = 1{,}4$$

$$\frac{11{,}2}{8} = 1{,}4$$

$$\frac{36{,}4}{26} = 1{,}4$$

$$\frac{28}{20} = 1{,}4$$

Tous les quotients sont égaux à 1,4 : **la masse de miel est proportionnelle au volume**, avec un coefficient de proportionnalité de 1,4 kg/L. **David a raison.**

### Q5b
#### Solution

Pour 1 L de miel, on multiplie le volume par le coefficient de proportionnalité de 1,4 kg/L trouvé en Q5a.

$$1\ \text{L} \times 1{,}4\ \text{kg/L} = \boxed{1{,}4\ \text{kg}}$$

### Q5c
#### Solution

$$f(12) = 1{,}4 \times 12 = 16{,}8$$

$$\boxed{f(12) = 16{,}8}$$

### Q5d
#### Solution

$f(12) = 16{,}8$ kg est **la masse de miel correspondant à un volume de 12 L** : 12 litres de miel pèsent 16,8 kg.

### Q5e
#### Solution

La cellule B2 doit calculer la masse à partir du volume de la cellule B1, et la formule doit pouvoir être recopiée vers la droite (référence relative) :

**`=1,4*B1`**

**Réponse : la troisième proposition.**

### Q5f
#### Solution

$$(25{,}2 + 7 + 11{,}2 + 36{,}4 + 28) \div 5 = 107{,}8 \div 5 = 21{,}56$$

**La masse moyenne de miel récolté par ruche est $\boxed{21{,}56\ \text{kg}}$.**

### Q5g
#### Solution

Avec les 5 ruches, la moyenne était 21,56 kg ; avec la 6ème ruche, elle passe à 21 kg :

$$21 < 21{,}56$$

**La moyenne a baissé avec la 6ème ruche.**

### Q5h
#### Solution

Masse totale récoltée avec les 6 ruches :

$$6 \times 21 = 126\ \text{kg}$$

Masse produite par les 5 premières ruches :

$$25{,}2 + 7 + 11{,}2 + 36{,}4 + 28 = 107{,}8\ \text{kg}$$

Masse produite par la 6ème ruche :

$$126 - 107{,}8 = 18{,}2$$

**La 6ème ruche a produit $\boxed{18{,}2\ \text{kg}}$ de miel.**

## Exercice 6 — Statistiques (16 points)

Montants des commandes des clients de David, regroupés en classes ; effectif total 60.

### Q6a
#### Solution

L'effectif total étant 60 :

$$60 - 14 - 21 - 9 = 16$$

**L'effectif de la classe « de 4 001 à 6 000 » est $\boxed{16}$** (cohérent avec la fréquence donnée : $\frac{16}{60} \approx 26{,}7\ \% \approx 27\ \%$).

### Q6b
#### Solution

On calcule le nombre à inscrire dans la colonne « Fréquences (en %) » en multipliant chaque fréquence par 100, puis on arrondit à l'unité.

$$\frac{14}{60} \times 100 \approx 23$$

$$\frac{21}{60} \times 100 = 35$$

$$\frac{16}{60} \times 100 \approx 27$$

$$\frac{9}{60} \times 100 = 15$$

**Colonne « Fréquences » complétée : 23 % ; 35 % ; 27 % ; 15 % ; total 100 %** ($23 + 35 + 27 + 15 = 100$).

### Q6c
#### Solution

- David a comptabilisé **9** commandes d'un montant supérieur ou égal à 6 001 francs ;
- les commandes les plus fréquentes (effectif 21, le plus grand) sont comprises entre **2 001 francs et 4 000 francs** ;
- le pourcentage des commandes dont le montant est inférieur ou égal à 4 000 francs est :

$$
\begin{aligned}
\frac{14 + 21}{60} &= \frac{35}{60} \\
                   &\approx 58{,}3\ \% \\
                   &\approx \boxed{58\ \%}
\end{aligned}
$$

### Q6d
#### Solution

Sur la grille du sujet, le dernier rectangle est déjà tracé. On complète l'histogramme avec trois rectangles accolés de même largeur, chacun sur deux graduations de 1 000 F.

```text
Effectif
24 │
   │
22 │
21 │       ┌───────┐
20 │       │       │
   │       │       │
18 │       │       │
   │       │       │
16 │       │       ├───────┐
   │       │       │       │
14 ├───────┤       │       │
   │       │       │       │
12 │       │       │       │
   │       │       │       │
10 │       │       │       │
 9 │       │       │       ├───────┐
 8 │       │       │       │       │
   │       │       │       │       │
 6 │       │       │       │       │
   │       │       │       │       │
 4 │       │       │       │       │
   │       │       │       │       │
 2 │       │       │       │       │
   │       │       │       │       │
 0 └───────┴───────┴───────┴───────┴─→ Montant (F)
   0     2 000   4 000   6 000   8 000
```

Les quatre hauteurs sont **14, 21, 16 et 9**. Sur la grille du sujet, chaque graduation verticale vaut 2 commandes. Le deuxième rectangle s'arrête donc à mi-chemin entre 20 et 22.

## Exercice 7 — Logo en alvéole (10 points)

Pour les étiquettes des pots de miel, David souhaite un logo en forme d'alvéole (hexagone régulier). Trois programmes lui sont proposés.

### Q7a
#### Solution

Le logo est un hexagone régulier. Ses six côtés ont la même longueur et les six virages identiques forment un tour complet.

$$\frac{360^\circ}{6} = 60^\circ$$

**Le programme B** s'oriente vers la droite, puis répète six fois « avancer de 100 » et « tourner à droite de 60° ». Il trace donc le logo demandé.

### Q7b
#### Solution

Les trois programmes ont la même chance d'être choisis. Deux d'entre eux, A et C, ne tracent pas le logo. La probabilité de choisir l'un de ces deux programmes vaut

$$P = \frac{2}{3} \approx 0{,}667$$

$$\boxed{P = \frac{2}{3}}$$

### Q7c
#### Solution

Après la commande n° 1, le script doit alterner six fois une avancée de 100 pas et un virage à droite de 60°.

- **N° 7** — Remplacer « tourner à gauche de 90° » par **« tourner à droite de 60° »**.
- **N° 12** — Remplacer « ajouter 10 à x » par **« avancer de 100 »** pour tracer le dernier côté.

## Bilan

- **Exercice 1 (QCM)** : $4^3 = 4 \times 4 \times 4 = 64$ ; $650\,000 = 6{,}5 \times 10^5$ ; $5a - 3b = 24$ pour $a = 6$ et $b = 2$ ; réduction de 20 % de 520 F = 104 F ; troisième angle d'un triangle = $180° - 90° - 36° = 54°$.
- **Exercice 2 (devis, facture)** : 180 feuilles / 60 = **3 cartons** ; facture : $75\,000 + 7\,140 + 11\,600 + 12\,000 = 105\,740$ F, remise de 5 % = 5 287 F, **net à payer 100 453 F**.
- **Exercice 3 (aires)** : une face latérale d'un pavé droit est un rectangle ; aire latérale $A = 2(L + \ell)h = 0{,}3984\ \text{m}^2$ par ruche ; avec la valeur arrondie, 6 × 0,4 × 4 = 9,6 m² à peindre ; pots de 8 m² → $\frac{9{,}6}{8} = 1{,}2$ → **2 pots** (arrondi à l'entier supérieur).
- **Exercice 4 (géométrie)** : rectangle → côtés opposés égaux, $BD = AE = 37$ cm et $BF = 18{,}5$ cm ; Pythagore dans BCF rectangle en F : $BF^2 + CF^2 = BC^2$ ; cosinus : $\cos(\widehat{CDF}) = \frac{DF}{CD} \approx 0{,}7974$ donc $\widehat{CDF} \approx 37°$ ; $CF = \sqrt{23{,}2^2 - 18{,}5^2} \approx 14$ cm.
- **Exercice 5 (proportionnalité, fonction, moyenne)** : quotient masse/volume constant = 1,4 kg/L ; $f(12) = 16{,}8$ (masse de 12 L de miel) ; formule de tableur `=1,4*B1` ; moyenne sur 5 ruches = 107,8/5 = 21,56 kg ; avec 6 ruches la moyenne **baisse** à 21 kg ; 6ème ruche = $6 \times 21 - 107{,}8 = 18{,}2$ kg.
- **Exercice 6 (statistiques)** : effectif manquant = 60 − 44 = **16** ; fréquences 23 %, 35 %, 27 %, 15 % (total 100 %) ; 9 commandes ≥ 6 001 F ; classe la plus fréquente : 2 001–4 000 F ; commandes ≤ 4 000 F : 35/60 ≈ **58 %** ; histogramme à 4 rectangles de hauteurs 14, 21, 16, 9.
- **Exercice 7 (Scratch, probabilité)** — Le **programme B** trace les six côtés de l'hexagone avec un virage de $60^\circ$ à chaque sommet. La probabilité de choisir un mauvais programme est de $\frac{2}{3}$. David doit tourner à droite de 60° au n° 7 et avancer de 100 pas au n° 12.
