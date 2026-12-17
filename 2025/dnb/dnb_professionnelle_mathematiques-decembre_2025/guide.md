# DNB Professionnelle — Mathématiques (décembre) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e80f51aab41af8f8fe7f41e0e241cfb54d225b65#diff-789466223c7fdebfba1b94980b4140d41183e49b35e7651cb4da79b51a16aaa8) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session 2025 — sujet de décembre 2025 (code 25PROMATNC1, durée 2 h 00, 100 points, 12 pages). Les candidats répondent directement sur le sujet. L'usage de la calculatrice avec mode examen activé est autorisé (calculatrice « type collège » également autorisée) ; l'utilisation du dictionnaire est interdite. Le sujet comporte **sept exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix, tous réunis autour du thème de l'apiculture (David, producteur de miel, installe six nouvelles ruches) :

- **Exercice 1 — QCM (15 points)** : cinq questions à choix multiples, une seule réponse exacte, sans justification demandée : puissance, écriture scientifique, calcul littéral avec substitution, montant d'une réduction en pourcentage, somme des angles d'un triangle ;
- **Exercice 2 — Devis et facture (13 points)** : lecture d'un devis (prix unitaires en francs), nombre de cartons de cire nécessaires, complétion d'une facture (prix de chaque ligne, total, remise de 5 %, net à payer) ;
- **Exercice 3 — Peinture des ruches (11 points)** : ruche en pavé droit (bois, plancher plastique, toit métal), forme d'une face latérale, aire des faces en bois à peindre, nombre de pots de peinture (8 m² par pot, 4 couches, 6 ruches) ;
- **Exercice 4 — Géométrie (15 points)** : rectangle ABDE, triangle BCD isocèle en C, F milieu de [BD] ; longueur BF, théorème de Pythagore, cosinus de l'angle $\widehat{CDF}$ ;
- **Exercice 5 — Masse et volume de miel (20 points)** : tableau de 5 ruches (volume en L, masse en kg), test de proportionnalité, fonction linéaire $f(x) = 1{,}4x$, formule de tableur à recopier, moyenne sur 5 puis 6 ruches ;
- **Exercice 6 — Statistiques (16 points)** : effectifs et fréquences en % d'un tableau de montants de commandes, phrases à compléter, histogramme des effectifs ;
- **Exercice 7 — Logo en alvéole (10 points)**. Choix du programme qui trace un hexagone régulier parmi trois scripts Scratch, probabilité de se tromper et correction du script de David.

**Notions du programme mobilisées** : puissances et écriture scientifique ; calcul littéral et substitution ; pourcentage ; somme des angles d'un triangle ; lecture de tableau et facture (prix = quantité × prix unitaire, remise, net à payer) ; pavé droit et aires (aire latérale) ; proportionnalité (quotient constant) ; fonction linéaire et image ; tableur (référence relative) ; moyenne ; statistiques (effectif, fréquence, classe modale, histogramme) ; rectangle, triangle isocèle, milieu, théorème de Pythagore, cosinus dans le triangle rectangle ; polygone régulier et angle extérieur ; boucle « répéter » de type Scratch ; probabilité (cas favorables / cas possibles).

**Difficulté et gestion du temps** : 2 h pour 100 points répartis sur 7 exercices, soit environ 15 à 20 minutes par exercice en moyenne. L'exercice 1 (QCM) se traite sans rédaction : on enchaîne. Les exercices 2, 5 et 6 rapportent des points sûrs et rapides (calculs courts, formules directes). L'exercice 4 demande du soin pour justifier (rectangle, isocèle, Pythagore, cosinus). **Questions abordables à ne pas laisser passer** : tout le QCM, les trois questions de l'exercice 2, les questions a) et c) de l'exercice 3, la Q4a et la Q4b de l'exercice 4, tout l'exercice 5, les Q6a à Q6c de l'exercice 6, la Q7b de l'exercice 7.

## Exercice 1 — Questionnaire à choix multiples (15 points)

**Rappel de cours** : pour tout nombre $a$ et tout entier $n \geq 1$, $a^n$ est le produit de $n$ facteurs égaux à $a$ (exemple : $a^3 = a \times a \times a$).

L'écriture scientifique d'un nombre strictement positif est $a \times 10^n$ avec $1 \leq a < 10$ et $n$ entier. Pour calculer une expression littérale, on remplace chaque lettre par sa valeur. Un pourcentage se traduit par une multiplication par $\frac{t}{100}$ : « 20 % de 520 » vaut $\frac{20}{100} \times 520$. La somme des trois angles d'un triangle vaut 180°.

### Q1a
> [!INDICATION]
> Appliquer la définition de la puissance : combien de facteurs 4 contient $4^3$ ?

#### Solution

$$4^3 = 4 \times 4 \times 4 = 64$$

**Réponse : $4 \times 4 \times 4$.**

> [!METHODE]
> $a^n$ = produit de $n$ facteurs égaux à $a$ : compter les facteurs avant de se lancer dans un calcul.

### Q1b
> [!INDICATION]
> Mettre 650 000 sous la forme $a \times 10^n$ avec un seul chiffre (non nul) avant la virgule : de combien de rangs faut-il déplacer la virgule ?

#### Solution

$$650\,000 = 6{,}5 \times 100\,000 = 6{,}5 \times 10^5$$

**Réponse : $6{,}5 \times 10^5$.**

> [!PIEGE]
> $65 \times 10^5 = 6{,}5 \times 10^6 = 6\,500\,000 \neq 650\,000$ ; de plus, dans l'écriture scientifique d'un nombre strictement positif, le nombre $a$ de $a \times 10^n$ doit vérifier $1 \leq a < 10$.

### Q1c
> [!INDICATION]
> Remplacer $a$ par 6 et $b$ par 2 dans l'expression $5a - 3b$, puis calculer en respectant les priorités opératoires.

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
> [!INDICATION]
> « Réduit de 20 % » : le montant de la réduction est 20 % du prix de départ. Quelle opération traduit « 20 % de 520 » ?

#### Solution

Le montant de la réduction vaut 20 % du prix de l'article :

$$\frac{20}{100} \times 520 = 0{,}20 \times 520 = 104$$

**Réponse : 104 F.**

> [!PIEGE]
> Ne pas confondre le montant de la réduction (104 F) et le prix soldé, qui serait $520 - 104 = 416$ F. La question demande la réduction, pas le nouveau prix.

### Q1e
> [!INDICATION]
> Quelle est la somme des trois angles d'un triangle ? Quels sont les deux angles déjà connus sur la figure ?

#### Solution

La somme des angles d'un triangle vaut 180°. Le triangle comporte un angle droit (90°) et un angle de 36°, donc :

$$\widehat{ABC} = 180° - 90° - 36° = 54°$$

**Réponse : 54°.**

> [!PIEGE]
> Un angle de triangle est toujours strictement inférieur à 180° : la proposition 234° est impossible.

## Exercice 2 — Devis et facture (13 points)

**Rappel de cours** : dans un devis ou une facture, le prix d'une ligne vaut quantité × prix unitaire. Une remise de $t$ % s'applique au total : elle vaut $\frac{t}{100} \times \text{total}$, et le net à payer vaut total − remise. Pour des objets vendus par lots (cartons de 60 feuilles), le nombre de lots nécessaires s'obtient en divisant la quantité voulue par la contenance d'un lot, en arrondissant à l'entier supérieur si le quotient n'est pas entier.

### Q2a
> [!INDICATION]
> Lire directement, dans le devis, la ligne « Toit en métal » : le prix unitaire y figure dans la colonne « Prix ».

#### Solution

Sur le devis, la ligne « Toit en métal » indique directement le prix unitaire :

$$\boxed{990\ \text{F}}$$

### Q2b
> [!INDICATION]
> Combien de fois 60 « rentre » dans 180 ? Vérifier que 2 cartons ne suffiraient pas (2 × 60 = 120 < 180).

#### Solution

Les feuilles de cire sont vendues uniquement par cartons de 60 feuilles. Pour obtenir 180 feuilles :

$$\frac{180}{60} = 3$$

**David doit commander 3 cartons de feuilles de cire.**

### Q2c
> [!INDICATION]
> Prix d'une ligne = quantité × prix unitaire. Où trouver le nombre de cadres filés commandés et le nombre de cartons de cire nécessaires ?

> [!INDICATION]
> La remise de 5 % s'applique au total de la facture ; le net à payer vaut total − remise. Le total 105 740 F est donné : le vérifier en faisant la somme des prix des quatre lignes.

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

> [!METHODE]
> Facture : prix d'une ligne = quantité × prix unitaire ; total = somme des lignes ; remise = pourcentage du total ; net à payer = total − remise.

## Exercice 3 — Peinture des ruches (11 points)

**Rappel de cours** : un pavé droit a 6 faces, toutes des rectangles. L'aire latérale (les 4 faces « verticales ») vaut périmètre de la base × hauteur : $A = 2(L + \ell) \times h$. Conversions : $1\ \text{m}^2 = 10\,000\ \text{cm}^2$. Pour connaître le nombre de pots, on divise la surface à peindre par la surface que couvre un pot, puis on arrondit à l'entier supérieur (on ne peut pas acheter une fraction de pot).

### Q3a
> [!INDICATION]
> Quelles sont les faces d'un pavé droit ? Quelle est la forme de chacune d'elles ?

#### Solution

Une ruche étant un pavé droit, chaque face latérale est un **rectangle**.

### Q3b
> [!INDICATION]
> Quelles faces de la ruche sont en bois (le plancher est en plastique, le toit en métal) ? Combien de faces latérales cela fait-il ?

> [!INDICATION]
> L'aire cherchée est l'aire latérale du pavé droit : périmètre de la base × hauteur. Quelles dimensions lire sur le schéma ?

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

> [!PIEGE]
> Ne pas repeindre le plancher ni le toit (ils ne sont pas en bois), et ne pas confondre aire latérale (4 faces) et aire totale des 6 faces du pavé.

### Q3c
> [!INDICATION]
> Surface totale à peindre = nombre de ruches × surface par ruche × nombre de couches. Combien de pots de 8 m² faut-il pour cette surface ?

> [!INDICATION]
> Après la division, quel arrondi faut-il prendre pour un nombre de pots (on ne peut pas acheter une fraction de pot) ?

#### Solution

Surface totale à peindre : 6 ruches, 4 couches de peinture, 0,4 m² par ruche et par couche :

$$6 \times 0{,}4 \times 4 = 9{,}6\ \text{m}^2$$

Un pot de peinture permet de peindre 8 m² :

$$\frac{9{,}6}{8} = 1{,}2$$

On ne peut pas acheter une fraction de pot, et un seul pot ne suffit pas (8 m² < 9,6 m²) : il faut arrondir à l'entier supérieur.

**Il faut $\boxed{2\ \text{pots de peinture}}$.**

> [!METHODE]
> Pour calculer le nombre de pots, diviser la surface totale à peindre par la surface couverte par un pot, puis arrondir à l'entier supérieur.

## Exercice 4 — Géométrie (15 points)

**Rappel de cours** : dans un rectangle, les côtés opposés sont de même longueur. Si F est le milieu d'un segment [BD], alors $BF = DF = \frac{BD}{2}$. Dans un triangle isocèle en C (où $BC = CD$), la médiane issue de C est aussi la hauteur : elle est perpendiculaire à [BD]. Théorème de Pythagore : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. Dans un triangle rectangle, $\cos(\text{angle}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$.

### Q4a
> [!INDICATION]
> ABDE est un rectangle : que valent deux côtés opposés comme [AE] et [BD] ? Que vaut BF lorsque F est le milieu de [BD] ?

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
> [!INDICATION]
> Dans le triangle BCF rectangle en F, quel est le plus grand côté (l'hypoténuse) ? Dans quelle proposition le carré de ce côté est-il seul d'un côté de l'égalité ?

#### Solution

Le triangle BCF est rectangle en F ; le plus grand côté est l'hypoténuse [BC]. Le théorème de Pythagore s'écrit donc :

$$\boxed{BF^2 + CF^2 = BC^2}$$

**Réponse : la proposition $BF^2 + CF^2 = BC^2$.**

### Q4c
> [!INDICATION]
> Reprendre l'égalité de la Q4b. Comment isoler $CF^2$ à partir de la longueur $BC$ indiquée sur la figure et de la longueur $BF$ obtenue en Q4a ?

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

> [!METHODE]
> Garder la valeur affichée par la calculatrice jusqu'au dernier calcul, puis arrondir la longueur au centimètre près.

### Q4d
> [!INDICATION]
> Dans le triangle CDF rectangle en F, quel côté est adjacent à l'angle $\widehat{CDF}$ ? Quelle est l'hypoténuse ? Quel rapport donne le cosinus ?

#### Solution

Dans le triangle CDF rectangle en F, par rapport à l'angle $\widehat{CDF}$ : le côté adjacent est [DF] et l'hypoténuse est [CD]. La formule utilisable est donc :

$$\cos(\widehat{CDF}) = \frac{\text{côté adjacent à } \widehat{CDF}}{\text{hypoténuse du triangle CDF}} = \frac{DF}{CD}$$

**Réponse : la proposition « cos $\widehat{CDF}$ = côté adjacent à l'angle $\widehat{CDF}$ / hypoténuse du triangle CDF ».**

> [!PIEGE]
> Ne pas confondre cosinus (adjacent/hypoténuse) et sinus (opposé/hypoténuse) : ici le côté opposé à $\widehat{CDF}$ est [CF], pas [DF].

### Q4e
> [!INDICATION]
> Calculer $\cos(\widehat{CDF}) = \frac{DF}{CD}$ avec les valeurs du sujet, puis utiliser la touche $\cos^{-1}$ (ou arccos) de la calculatrice pour retrouver l'angle. Quel arrondi est demandé ?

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

**Rappel de cours** : deux grandeurs sont proportionnelles si le quotient de l'une par l'autre est constant ; ce quotient est le coefficient de proportionnalité. Une fonction linéaire est de la forme $f(x) = ax$ ; $f(12)$ est l'image de 12 (on remplace $x$ par 12). Dans ce tableur, la référence relative `B1` devient `C1` lors de la recopie vers la droite. La référence absolue `$B$1` resterait fixe. La moyenne d'une série vaut $\frac{\text{somme des valeurs}}{\text{effectif total}}$.

### Q5a
> [!INDICATION]
> Calculer chaque quotient $\frac{\text{masse}}{\text{volume}}$. Sont-ils tous égaux ? Que conclure si oui ?

#### Solution

Vérifions si le quotient masse/volume est constant :

$$\frac{25{,}2}{18} = 1{,}4$$

$$\frac{7}{5} = 1{,}4$$

$$\frac{11{,}2}{8} = 1{,}4$$

$$\frac{36{,}4}{26} = 1{,}4$$

$$\frac{28}{20} = 1{,}4$$

Tous les quotients sont égaux à 1,4 : **la masse de miel est proportionnelle au volume**, avec un coefficient de proportionnalité de 1,4 kg/L. **David a raison.**

> [!METHODE]
> Pour vérifier la proportionnalité, calculer le quotient masse/volume dans chaque colonne et comparer les résultats. Si l'on utilise les produits en croix, on vérifie leur égalité pour chaque paire de colonnes comparées.

### Q5b
> [!INDICATION]
> Le coefficient de proportionnalité masse/volume s'interprète comme la masse d'une unité de volume : celle d'un litre.

#### Solution

Pour 1 L de miel, on multiplie le volume par le coefficient de proportionnalité de 1,4 kg/L trouvé en Q5a.

$$1\ \text{L} \times 1{,}4\ \text{kg/L} = \boxed{1{,}4\ \text{kg}}$$

### Q5c
> [!INDICATION]
> $f(12)$ est l'image de 12 par $f$ : remplacer $x$ par 12 dans $f(x) = 1{,}4x$.

#### Solution

$$f(12) = 1{,}4 \times 12 = 16{,}8$$

$$\boxed{f(12) = 16{,}8}$$

### Q5d
> [!INDICATION]
> Relire l'énoncé : $f$ calcule la masse en kg à partir du volume en litres. Que représente $f(12)$ concrètement ?

#### Solution

$f(12) = 16{,}8$ kg est **la masse de miel correspondant à un volume de 12 L** : 12 litres de miel pèsent 16,8 kg.

### Q5e
> [!INDICATION]
> Où se trouve le volume à utiliser en B2 ? Quelle formule utilisera automatiquement le volume de la colonne suivante lors de la recopie vers la droite ?

#### Solution

La cellule B2 doit calculer la masse à partir du volume de la cellule B1, et la formule doit pouvoir être recopiée vers la droite (référence relative) :

**`=1,4*B1`**

**Réponse : la troisième proposition.**

> [!PIEGE]
> `18*1,4` n'est pas une formule (pas de « = ») et contient une valeur en dur ; `=SOMME(B1:C1)` additionne deux cellules au lieu de multiplier par 1,4.

### Q5f
> [!INDICATION]
> Moyenne = somme des 5 masses divisée par 5. Poser la somme avant de diviser.

#### Solution

$$(25{,}2 + 7 + 11{,}2 + 36{,}4 + 28) \div 5 = 107{,}8 \div 5 = 21{,}56$$

**La masse moyenne de miel récolté par ruche est $\boxed{21{,}56\ \text{kg}}$.**

### Q5g
> [!INDICATION]
> Comparer la nouvelle moyenne (21 kg) à l'ancienne (question Q5f) : laquelle est la plus grande ?

#### Solution

Avec les 5 ruches, la moyenne était 21,56 kg ; avec la 6ème ruche, elle passe à 21 kg :

$$21 < 21{,}56$$

**La moyenne a baissé avec la 6ème ruche.**

### Q5h
> [!INDICATION]
> Multiplier la masse moyenne de miel par 6 pour obtenir la récolte totale. Quelle masse de miel faut-il ensuite soustraire pour retrouver la récolte de la sixième ruche ?

#### Solution

Masse totale récoltée avec les 6 ruches :

$$6 \times 21 = 126\ \text{kg}$$

Masse produite par les 5 premières ruches :

$$25{,}2 + 7 + 11{,}2 + 36{,}4 + 28 = 107{,}8\ \text{kg}$$

Masse produite par la 6ème ruche :

$$126 - 107{,}8 = 18{,}2$$

**La 6ème ruche a produit $\boxed{18{,}2\ \text{kg}}$ de miel.**

> [!METHODE]
> « Nouvelle valeur qui fait passer la moyenne à m » : somme totale = nouvel effectif × m, puis soustraire l'ancienne somme.

## Exercice 6 — Statistiques (16 points)

**Rappel de cours** : l'effectif d'une classe est le nombre de valeurs dans cette classe ; la fréquence (en %) vaut $\frac{\text{effectif de la classe}}{\text{effectif total}} \times 100$. La classe modale est celle de plus grand effectif. Dans un histogramme, l'aire de chaque rectangle est proportionnelle à l'effectif de la classe. Ici, les rectangles ont tous la même largeur et on lit directement les effectifs sur l'axe vertical.

### Q6a
> [!INDICATION]
> L'effectif total est 60 : soustraire les trois effectifs connus (14, 21, 9). Vérifier avec la fréquence donnée (27 %) : 27 % de 60 ≈ quel effectif ?

#### Solution

L'effectif total étant 60 :

$$60 - 14 - 21 - 9 = 16$$

**L'effectif de la classe « de 4 001 à 6 000 » est $\boxed{16}$** (cohérent avec la fréquence donnée : $\frac{16}{60} \approx 26{,}7\ \% \approx 27\ \%$).

### Q6b
> [!INDICATION]
> Calculer $\frac{\text{effectif}}{60} \times 100$ pour chaque classe et arrondir à l'unité. Quel pourcentage représente l'ensemble des commandes ?

#### Solution

On calcule le nombre à inscrire dans la colonne « Fréquences (en %) » en multipliant chaque fréquence par 100, puis on arrondit à l'unité.

$$\frac{14}{60} \times 100 \approx 23$$

$$\frac{21}{60} \times 100 = 35$$

$$\frac{16}{60} \times 100 \approx 27$$

$$\frac{9}{60} \times 100 = 15$$

**Colonne « Fréquences » complétée : 23 % ; 35 % ; 27 % ; 15 % ; total 100 %** ($23 + 35 + 27 + 15 = 100$).

> [!PIEGE]
> Ici, les fréquences arrondies ont pour somme 100 %. Pour d'autres séries, les arrondis peuvent donner une somme légèrement différente de 100 %.

### Q6c
> [!INDICATION]
> Relire le tableau complété : effectif de la dernière classe ; classe de plus grand effectif ; pour le pourcentage demandé, cumuler les effectifs (ou les fréquences) des classes jusqu'à 4 000 F inclus.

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
> [!INDICATION]
> Observer la largeur du rectangle déjà tracé et la valeur d'une graduation verticale. Où placer le sommet d'un rectangle quand l'effectif est impair ?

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

**Rappel de cours** : un polygone régulier à $n$ côtés a des côtés de même longueur et des angles tous égaux ; à chaque sommet, la direction change de l'angle extérieur $\frac{360°}{n}$. Un hexagone régulier a donc 6 côtés et un virage de $\frac{360°}{6} = 60°$ à chaque sommet. Dans un script de type Scratch, la boucle « répéter $n$ fois » exécute $n$ fois les commandes qu'elle contient. Lorsque toutes les issues ont la même chance de se produire, la probabilité d'un événement vaut $\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$.

### Q7a
> [!INDICATION]
> Un alvéole est un hexagone régulier : combien de côtés ? Quel virage à chaque sommet ($360°$ divisé par le nombre de côtés) ? Le bon programme est celui dont la boucle répète ce virage autant de fois qu'il y a de côtés.

#### Solution

Le logo est un hexagone régulier. Ses six côtés ont la même longueur et les six virages identiques forment un tour complet.

$$\frac{360^\circ}{6} = 60^\circ$$

**Le programme B** s'oriente vers la droite, puis répète six fois « avancer de 100 » et « tourner à droite de 60° ». Il trace donc le logo demandé.

### Q7b
> [!INDICATION]
> 3 programmes sont proposés, un seul est correct. Probabilité de ne pas choisir le bon = $\frac{\text{nombre de mauvais programmes}}{3}$.

#### Solution

Les trois programmes ont la même chance d'être choisis. Deux d'entre eux, A et C, ne tracent pas le logo. La probabilité de choisir l'un de ces deux programmes vaut

$$P = \frac{2}{3} \approx 0{,}667$$

$$\boxed{P = \frac{2}{3}}$$

### Q7c
> [!INDICATION]
> À partir de la commande n° 2, comparer les instructions deux par deux avec celles de la boucle du programme choisi en Q7a.

> [!INDICATION]
> Vérifier la longueur de chaque déplacement ainsi que le sens et l'angle de chaque virage.

#### Solution

Après la commande n° 1, le script doit alterner six fois une avancée de 100 pas et un virage à droite de 60°.

- **N° 7** — Remplacer « tourner à gauche de 90° » par **« tourner à droite de 60° »**.
- **N° 12** — Remplacer « ajouter 10 à x » par **« avancer de 100 »** pour tracer le dernier côté.

> [!METHODE]
> Pour tracer un polygone régulier à $n$ côtés avec une boucle : répéter $n$ fois { avancer de la longueur d'un côté ; tourner de $\frac{360°}{n}$ }.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : définition de la puissance ($a^n$ = $n$ facteurs égaux à $a$) ; écriture scientifique d'un nombre strictement positif sous la forme $a \times 10^n$ avec $1 \leq a < 10$ ; substitution dans une expression littérale ; pourcentage = $\frac{t}{100} \times$ valeur (attention : réduction ≠ prix soldé) ; somme des angles d'un triangle = 180°.
- **Facture (exercice 2)** : prix d'une ligne = quantité × prix unitaire ; nombre de lots = division avec arrondi à l'entier supérieur ; remise = $t$ % du total ; net à payer = total − remise.
- **Aires (exercice 3)** : pavé droit → faces rectangulaires ; seules les faces en bois sont peintes (4 faces latérales) ; aire latérale $= 2(L + \ell)h$ ; nombre de pots = surface totale à peindre / surface couverte par un pot, arrondi à l'entier supérieur.
- **Géométrie (exercice 4)** : rectangle → côtés opposés égaux ; milieu → moitié ; triangle isocèle → médiane-hauteur ; Pythagore : $BF^2 + CF^2 = BC^2$ (carré de l'hypoténuse au second membre) ; cosinus = adjacent/hypoténuse, ici $\cos(\widehat{CDF}) = \frac{DF}{CD}$, et $\cos^{-1}$ pour retrouver l'angle.
- **Proportionnalité et fonction (exercice 5)** : quotient masse/volume constant = 1,4 kg/L ; fonction linéaire $f(x) = 1{,}4x$, image $f(12) = 16{,}8$ ; formule de tableur relative `=1,4*B1` ; moyenne = somme/effectif ; une 6ème valeur fait baisser la moyenne si elle est inférieure à l'ancienne moyenne, et sa valeur se retrouve par différence des sommes.
- **Statistiques (exercice 6)** : fréquence (%) = $\frac{\text{effectif}}{\text{total}} \times 100$ arrondie à l'entier ; classe modale = plus grand effectif ; sur la grille du sujet, les rectangles de même largeur ont pour hauteurs les effectifs.
- **Scratch et probabilité (exercice 7)** : hexagone régulier = répéter 6 fois { avancer ; tourner de $\frac{360°}{6} = 60°$ } ; en cas d'équiprobabilité, probabilité = cas favorables / cas possibles ($\frac{2}{3}$ ici).

**Pré-requis à revoir** : puissances et écriture scientifique, calcul littéral, pourcentages, géométrie du triangle et du rectangle, Pythagore et cosinus, pavé droit et aires, proportionnalité et fonction linéaire, tableur, statistiques de base, lecture de boucle Scratch.

**Questions classiques transposables à d'autres sujets** : Q1a–Q1e (QCM de calcul rapide) ; Q2c (compléter une facture avec remise) ; Q3c (nombre de pots, arrondi supérieur) ; Q4a–Q4e (Pythagore + cosinus dans une configuration rectangle/triangle isocèle) ; Q5a, Q5f–Q5h (proportionnalité, moyenne, valeur ajoutée) ; Q6a–Q6d (effectifs, fréquences, histogramme) ; Q7a, Q7c (lecture et correction de scripts Scratch).
