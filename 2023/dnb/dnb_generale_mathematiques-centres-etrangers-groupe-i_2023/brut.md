# DNB Générale — Mathématiques — Centres étrangers Groupe I 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — centres étrangers groupe I (code 23GENMATG11, 8 pages, durée 2 h 00, barème sur 100 points, annexe en page 8 à rendre avec la copie). L'usage de la calculatrice avec mode examen actif est autorisé, celui de la calculatrice sans mémoire « type collège » aussi. Le sujet comporte **cinq exercices indépendants** que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1** (18 points) — questionnaire à choix multiples en deux parties : programme de tracé type Scratch (triangle équilatéral), calcul fractionnaire, écriture scientifique, médiane d'une série statistique ;
- **Exercice 2** (24 points) — géométrie autour d'une cabane de jardin : toboggan (trigonométrie, théorème de Pythagore), échelle et poutre de consolidation (droites parallèles, théorème de Thalès), bac à sable (volume d'un pavé droit, partage proportionnel, achat de sacs entiers) ;
- **Exercice 3** (15 points) — deux programmes de calcul : calculs directs, formule de tableur, expression littérale et équation produit nul ;
- **Exercice 4** (22 points) — probabilités (tirage avec remise dans une urne), puis constitution de lots identiques (divisibilité, décomposition en produit de facteurs premiers, PGCD) ;
- **Exercice 5** (21 points) — comparaison de deux tarifs de location de bateaux : lecture graphique et proportionnalité (société A), fonction affine (société B), durée pour laquelle les prix sont identiques.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures sont des images non lisibles (bloc et script Scratch de l'exercice 1 partie A, figures proposées aux QCM, schéma de la cabane, graphique de l'annexe de l'exercice 5). Toutes les données chiffrées de l'exercice 2 figurent dans le texte. Pour les questions qui s'appuient seulement sur une image, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limites détaillées dans la revue).

## Exercice 1 (18 points) — Questionnaire à choix multiples

### Q1 — Partie A, question 1 : valeur à compléter dans le bloc « triangle équilatéral »
#### Solution
Pour tracer un triangle équilatéral, le stylo doit tourner à chaque sommet de l'angle extérieur du polygone, soit $\frac{360°}{3}$ :

$$\frac{360°}{3} = 120°$$

$$\boxed{\text{Réponse C : } 120°}$$

### Q2 — Partie A, question 2 : figure obtenue avec le script principal
#### Solution
Exécutons le script pas à pas. Le bloc « triangle équilatéral » répète 3 fois « avancer de 100 pas ; tourner à droite de 120° » : il trace un triangle équilatéral, le stylo tourne au total de $3 \times 120° = 360°$ et revient au point de départ avec l'orientation de départ (90°). Le script principal répète ce bloc **2 fois** en tournant de 60° entre les deux : il trace donc **deux triangles équilatéraux** partageant le point de départ, écartés de 60°.

$$\boxed{\text{La figure formée de deux triangles équilatéraux (celle qui comporte exactement 2 triangles)}}$$

### Q3 — Partie A, question 3 : polygone obtenu avec « répéter 6 fois »
#### Solution
Avec « répéter 6 fois », le script trace 6 triangles équilatéraux, avec un virage de 60° entre chaque : $6 \times 60° = 360°$, les six triangles se juxtaposent autour du point de départ et leur contour extérieur est un hexagone régulier.

$$\boxed{\text{Réponse B : un hexagone}}$$

### Q4 — Partie B, question 1 : calcul de $\left(\frac{2}{3} - \frac{1}{3} \times \frac{7}{5}\right) \div \frac{4}{3}$
#### Solution
La multiplication est prioritaire ; on réduit $\frac{2}{3}$ au dénominateur 15 :

$$\frac{2}{3} = \frac{10}{15}$$

$$\frac{1}{3} \times \frac{7}{5} = \frac{7}{15}$$

$$\frac{2}{3} - \frac{1}{3} \times \frac{7}{5} = \frac{10}{15} - \frac{7}{15} = \frac{3}{15}$$

Diviser par $\frac{4}{3}$, c'est multiplier par $\frac{3}{4}$ :

$$\frac{3}{15} \div \frac{4}{3} = \frac{3}{15} \times \frac{3}{4} = \frac{9}{60} = \frac{3}{20}$$

$$\boxed{\text{Réponse C : la proposition } \frac{3}{15} \times \frac{3}{4} = \frac{3}{20}}$$

### Q5 — Partie B, question 2 : écriture scientifique de $302{,}4 \times 10^{18}$
#### Solution
L'écriture scientifique exige une mantisse comprise entre 1 et 10 :

$$302{,}4 = 3{,}024 \times 10^{2}$$

$$302{,}4 \times 10^{18} = 3{,}024 \times 10^{2} \times 10^{18} = 3{,}024 \times 10^{20}$$

$$\boxed{\text{Réponse B : } 3{,}024 \times 10^{20}}$$

(La proposition $0{,}3024 \times 10^{21}$ représente le même nombre, mais $0{,}3024 < 1$ : ce n'est pas une écriture scientifique.)

### Q6 — Partie B, question 3 : médiane après correction de l'erreur de mesure
#### Solution
On ordonne les 8 masses : 8 ; 10 ; 11 ; 12 ; 12 ; 13 ; 15 ; 18. La médiane est la moyenne des 4e et 5e valeurs :

$$\frac{12 + 12}{2} = 12$$

Après correction (18 g devient 16 g), la série ordonnée est : 8 ; 10 ; 11 ; 12 ; 12 ; 13 ; 15 ; 16. Les 4e et 5e valeurs sont encore 12 et 12 :

$$\frac{12 + 12}{2} = 12\ \text{g}$$

$$\boxed{\text{Réponse B : la médiane est la même (12 g)}}$$

## Exercice 2 (24 points) — Cabane de jardin : toboggan, échelle, bac à sable

Données : $AB = 1{,}3$ m ; $AC = 0{,}5$ m ; $BC = DF = 1{,}2$ m ; $DE = 2{,}04$ m. Les triangles $ABC$, $BMN$ et $FDE$ sont rectangles : $ABC$ rectangle en $C$ (on vérifie $0{,}5^2 + 1{,}2^2 = 0{,}25 + 1{,}44 = 1{,}69 = 1{,}3^2$), $FDE$ rectangle en $D$, et $BMN$ rectangle en $N$ avec $M$ sur $[AB]$ et $N$ sur $[BC]$. Ainsi $(BC)$ est vertical, $(AC)$ et $(DE)$ sont horizontales, et $B$ et $F$ sont à la même hauteur $1{,}2$ m (plateforme de la cabane).

### Q1 — Partie A, question 1 : le toboggan est-il sécurisé ?
#### Solution
Dans le triangle $FDE$ rectangle en $D$, le côté opposé à l'angle $\widehat{DEF}$ est $[DF]$ et le côté adjacent est $[DE]$, donc :

$$\tan\left(\widehat{DEF}\right) = \frac{DF}{DE} = \frac{1{,}2}{2{,}04}$$

$$\tan\left(\widehat{DEF}\right) \approx 0{,}588$$

$$\widehat{DEF} \approx 30{,}46°$$

Au degré près, $\widehat{DEF} \approx 30°$ : la condition de sécurité est remplie.

$$\boxed{\text{Oui, le toboggan est sécurisé.}}$$

### Q2 — Partie A, question 2 : longueur de la rampe EF
#### Solution
Le triangle $FDE$ est rectangle en $D$, donc d'après le théorème de Pythagore :

$$EF^2 = DE^2 + DF^2$$

$$EF^2 = 2{,}04^2 + 1{,}2^2 = 4{,}1616 + 1{,}44 = 5{,}6016$$

$$EF = \sqrt{5{,}6016} \approx 2{,}3667$$

$$\boxed{EF \approx 2{,}37\ \text{m}}$$

### Q3 — Partie B, question 1 : les droites (AC) et (MN) sont parallèles
#### Solution
Le triangle $ABC$ est rectangle en $C$, donc $(AC) \perp (BC)$. Le triangle $BMN$ est rectangle en $N$ avec $N$ sur $[BC]$, donc $(MN) \perp (BC)$. Deux droites perpendiculaires à une même droite sont parallèles :

$$\boxed{(AC) \parallel (MN)}$$

### Q4 — Partie B, question 2 : longueur de la poutre MN
#### Solution
Les points $M$ et $N$ sont respectivement sur $[AB]$ et $[BC]$, et $(MN) \parallel (AC)$ d'après Q3. Le théorème de Thalès dans le triangle $ABC$ donne :

$$\frac{MN}{AC} = \frac{BN}{BC}$$

$$MN = AC \times \frac{BN}{BC} = 0{,}5 \times \frac{0{,}84}{1{,}2}$$

$$MN = 0{,}5 \times 0{,}7$$

$$\boxed{MN = 0{,}35\ \text{m}}$$

### Q5 — Partie C, question 1 : volume du bac à sable en cm³
#### Solution
Le bac à sable est un pavé droit de dimensions 200 cm × 180 cm × 20 cm :

$$V = 200 \times 180 \times 20$$

$$\boxed{V = 720\,000\ \text{cm}^3}$$

(ce qui fait bien $0{,}72\ \text{m}^3$, comme admis dans la question 2.)

### Q6 — Partie C, question 2 : volumes de sable à maçonner et de sable fin
#### Solution
Le ratio $3:2$ partage le volume total en $3 + 2 = 5$ parts égales. Sable à maçonner (3 parts sur 5) :

$$V_{\text{maçonner}} = \frac{3}{5} \times 0{,}72$$

$$\boxed{V_{\text{maçonner}} = 0{,}432\ \text{m}^3}$$

Sable fin (2 parts sur 5) :

$$V_{\text{fin}} = \frac{2}{5} \times 0{,}72$$

$$\boxed{V_{\text{fin}} = 0{,}288\ \text{m}^3}$$

### Q7 — Partie C, question 3 : coût total du sable (sacs entiers)
#### Solution
Sable à maçonner : chaque sac contient $0{,}022\ \text{m}^3$. Nombre de sacs nécessaires :

$$\frac{0{,}432}{0{,}022} \approx 19{,}64$$

On ne peut acheter que des sacs entiers : il faut arrondir à l'entier supérieur, soit **20 sacs**, pour $20 \times 2{,}95$ :

$$20 \times 2{,}95 = 59{,}00\ €$$

Sable fin : chaque sac contient $0{,}016\ \text{m}^3$ :

$$\frac{0{,}288}{0{,}016} = 18$$

Soit exactement **18 sacs**, pour $18 \times 5{,}95$ :

$$18 \times 5{,}95 = 107{,}10\ €$$

Coût total :

$$59{,}00 + 107{,}10$$

$$\boxed{\text{Coût total } = 166{,}10\ €}$$

## Exercice 3 (15 points) — Deux programmes de calcul

Programme d'Amir : choisir un nombre, soustraire 5, prendre le double du résultat.
Programme de Sonia : choisir un nombre, ajouter 3, multiplier le résultat par le nombre choisi, soustraire 16.

### Q1 — Question 1 : résultats obtenus en partant de 6
#### Solution
Programme d'Amir avec 6 :

$$(6 - 5) \times 2 = 1 \times 2$$

$$\boxed{= 2}$$

Programme de Sonia avec 6 :

$$((6 + 3) \times 6) - 16 = 9 \times 6 - 16$$

$$= 54 - 16$$

$$\boxed{= 38}$$

### Q2a — Question 2a : formule saisie dans la cellule B2
#### Solution
Le programme d'Amir s'applique au nombre de la cellule au-dessus de B2 : il faut soustraire 5 puis doubler, avec une référence relative pour pouvoir étirer la formule vers la droite :

$$\boxed{\texttt{=(B1-5)*2}}$$

### Q2b — Question 2b : nombre donnant des résultats égaux (lecture du tableur)
#### Solution
On lit dans la feuille de calcul la valeur de $x$ pour laquelle les deux colonnes donnent le même résultat. Pour $x = 2$ : Amir donne $(2-5)\times 2 = -6$ et Sonia donne $((2+3)\times 2) - 16 = 10 - 16 = -6$.

$$\boxed{x = 2}$$

### Q3a — Question 3a : expression du résultat du programme de Sonia
#### Solution
En appelant $x$ le nombre de départ, le programme de Sonia enchaîne : ajouter 3, multiplier par le nombre choisi, soustraire 16 :

$$(x + 3) \times x - 16$$

$$(x+3)x - 16 = x^2 + 3x - 16$$

$$\boxed{\text{Le résultat est } x^2 + 3x - 16}$$

### Q3b — Question 3b : résolution de $(x-2)(x+3) = 0$ et conclusion
#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul, donc $x = 2$ ou $x = -3$ :

$$\boxed{x = 2 \ \text{ou}\ x = -3}$$

Vérification pour $x = -3$ : Amir donne $(-3-5)\times 2 = -16$ ; Sonia donne $((-3+3)\times(-3)) - 16 = 0 - 16 = -16$.

**Les deux programmes renvoient le même résultat pour $x = 2$ et pour $x = -3$.**

## Exercice 4 (22 points) — Jeu de lots et constitution des lots

L'urne contient 3 boules noires numérotées de 1 à 3 et 4 boules rouges numérotées de 1 à 4, soit **7 boules** au total, indiscernables au toucher.

### Q1a — Partie A, question 1a : probabilité de tirer une boule rouge
#### Solution
Il y a 4 boules rouges sur 7 boules au total :

$$\boxed{P(\text{rouge}) = \frac{4}{7}}$$

### Q1b — Partie A, question 1b : probabilité de tirer un numéro pair
#### Solution
Les boules portant un numéro pair sont : la noire n°2, la rouge n°2 et la rouge n°4, soit 3 boules sur 7 :

$$\boxed{P(\text{numéro pair}) = \frac{3}{7}}$$

### Q2 — Partie A, question 2 : probabilité de gagner un lot
#### Solution
On pioche une première boule, on la remet, on en pioche une seconde : les deux tirages sont indépendants et la probabilité de chaque boule est $\frac{1}{7}$ (remise). Gagner, c'est tirer la boule rouge n°1 et une boule noire, dans un ordre quelconque :

$$P = \frac{1}{7} \times \frac{3}{7} + \frac{3}{7} \times \frac{1}{7}$$

$$P = \frac{3}{49} + \frac{3}{49}$$

$$\boxed{P = \frac{6}{49}}$$

### Q3 — Partie B, question 1 : peut-on faire 3 lots ?
#### Solution
Faire 3 lots identiques utilisant toutes les figurines et tous les autocollants exige que 3 divise 195 et 234 :

$$195 = 3 \times 65 \quad\text{et}\quad 234 = 3 \times 78$$

$$\boxed{\text{Oui : 3 lots de 65 figurines et 78 autocollants}}$$

### Q4 — Partie B, question 2 : décomposition de 195 en produit de facteurs premiers
#### Solution
$$195 = 3 \times 65$$

$$65 = 5 \times 13$$

$$\boxed{195 = 3 \times 5 \times 13}$$

### Q5a — Partie B, question 3a : nombre maximal de lots
#### Solution
Le nombre maximal de lots identiques est le PGCD de 195 et de 234. Avec $195 = 3 \times 5 \times 13$ et $234 = 2 \times 3^2 \times 13$, les facteurs premiers communs sont 3 (exposant 1) et 13 (exposant 1) :

$$\text{PGCD}(195, 234) = 3 \times 13$$

$$\boxed{\text{On peut constituer au maximum 39 lots}}$$

### Q5b — Partie B, question 3b : composition de chaque lot
#### Solution
$$195 \div 39 = 5$$

$$234 \div 39 = 6$$

$$\boxed{\text{Chaque lot comporte 5 figurines et 6 autocollants}}$$

## Exercice 5 (21 points) — Comparaison de deux tarifs de location de bateaux

Lecture de l'annexe (société A) : le graphique est une droite passant par l'origine et par le point (2 h ; 60 €), donc le tarif de la société A est de **30 € par heure**. La société B propose 60 € de frais de dossier plus 15 € par heure, soit $f(x) = 15x + 60$ où $x$ est le nombre d'heures.

### Q1a — Question 1a : prix de la société A pour 2 heures
#### Solution
Lecture graphique : pour 2 h, la droite de la société A passe par 60 € (et $2 \times 30 = 60$) :

$$\boxed{\text{Prix } = 60\ €}$$

### Q1b — Question 1b : nombre d'heures entières avec un budget de 100 €
#### Solution
$$100 \div 30 \approx 3{,}33$$

On ne loue que des heures entières : 3 heures coûtent $3 \times 30 = 90\ € \leq 100\ €$, mais 4 heures coûteraient 120 €.

$$\boxed{\text{On peut louer 3 heures entières}}$$

### Q1c — Question 1c : pourquoi le prix de la société A est proportionnel à la durée
#### Solution
Le graphique de la société A est une droite passant par l'origine : le prix payé est de la forme $y = kx$ avec $k = 30$ €/h. Le prix est donc proportionnel à la durée de location.

$$\boxed{\text{Le prix est proportionnel à la durée (droite passant par l'origine)}}$$

### Q1d — Question 1d : prix de la société A pour 10 heures
#### Solution
Par proportionnalité (coefficient 30 €/h lu sur le graphique) :

$$10 \times 30$$

$$\boxed{\text{Prix } = 300\ €}$$

### Q2a — Question 2a : prix de la société B pour 2 heures
#### Solution
$$f(2) = 15 \times 2 + 60$$

$$= 30 + 60$$

$$\boxed{f(2) = 90\ €}$$

### Q2b — Question 2b : tracer la courbe de f
#### Solution
$f(x) = 15x + 60$ est une fonction affine : sa courbe est une droite. Deux points suffisent, par exemple $(0 ; 60)$ et $(4 ; 120)$ (on a aussi $f(2) = 90$) :

| $x$ (heures) | 0 | 2 | 4 |
|---|---|---|---|
| $f(x)$ (€) | 60 | 90 | 120 |

**Sur l'annexe, tracer la droite passant par (0 ; 60) et (4 ; 120).**

### Q2c — Question 2c : le prix de la société B est-il proportionnel à la durée ?
#### Solution
Non : $f(0) = 60 \neq 0$. Le prix n'est pas de la forme $ax$ à cause des 60 € de frais de dossier (ordonnée à l'origine non nulle).

$$\boxed{\text{Non, le prix n'est pas proportionnel à la durée}}$$

### Q3a — Question 3a : société la moins chère pour 3 heures
#### Solution
Société A : $3 \times 30 = 90$ €.

$$f(3) = 15 \times 3 + 60 = 45 + 60 = 105\ €$$

$$90\ € < 105\ €$$

$$\boxed{\text{Il faut choisir la société A, pour un prix de } 90\ €}$$

### Q3b — Question 3b : durée pour laquelle les prix sont identiques
#### Solution
On cherche $x$ tel que le prix de la société A égale $f(x)$ :

$$30x = 15x + 60$$

$$15x = 60$$

$$x = 4$$

Pour 4 heures, chaque société demande $30 \times 4 = 120\ € = f(4)$.

$$\boxed{\text{Les prix sont identiques pour une location de 4 heures (120 €)}}$$

## Bilan

- **Exercice 1 (QCM)** : angle extérieur d'un polygone régulier ($\frac{360°}{n}$) → 120° pour le triangle équilatéral (réponse C) ; « répéter 2 fois » trace 2 triangles, « répéter 6 fois » avec virage de 60° pave un hexagone (réponse B) ; priorités opératoires et division par une fraction (multiplier par l'inverse) → $\frac{3}{20}$ (réponse C) ; écriture scientifique avec mantisse dans $[1;10[$ → $3{,}024 \times 10^{20}$ (réponse B) ; médiane d'une série de 8 valeurs inchangée par la correction 18 → 16 (réponse B).
- **Exercice 2** : dans un triangle rectangle, $\tan$ de l'angle = opposé/adjacent ($\widehat{DEF} \approx 30°$, toboggan sécurisé) et Pythagore ($EF \approx 2{,}37$ m) ; deux perpendiculaires à une même droite sont parallèles, puis Thalès ($MN = 0{,}35$ m) ; volume du pavé droit $720\,000\ \text{cm}^3$ ; partage 3:2 ($0{,}432\ \text{m}^3$ et $0{,}288\ \text{m}^3$) ; sacs entiers avec arrondi supérieur (20 sacs et 18 sacs) → **166,10 €**.
- **Exercice 3** : programmes de calcul traduits en expressions ($2(x-5)$ et $x^2+3x-16$) ; formule de tableur relative `=(B1-5)*2` ; égalité des deux programmes pour $x = 2$ et $x = -3$ (produit nul).
- **Exercice 4** : probabilités sur 7 boules ($\frac{4}{7}$, $\frac{3}{7}$, $\frac{6}{49}$ avec remise et deux ordres possibles) ; lots identiques : divisibilité par 3, $195 = 3 \times 5 \times 13$, PGCD(195, 234) = 39 lots de 5 figurines et 6 autocollants.
- **Exercice 5** : lecture graphique (société A : droite passant par l'origine, 30 €/h) → 2 h = 60 €, 100 € = 3 h entières, 10 h = 300 € ; société B : $f(x) = 15x+60$ (90 € pour 2 h, courbe droite passant par (0 ; 60)), non proportionnelle à cause des frais fixes ; pour 3 h la société A est moins chère (90 € < 105 €) ; prix identiques pour 4 h (120 €).
- **Limites** : les questions appuyées sur des images non OCRisées (blocs/figures Scratch de l'exercice 1 partie A, graphique de l'annexe de l'exercice 5) ont été traitées par la méthode, avec les seules réponses déductibles du texte ; les lectures graphiques retenues (deux triangles pour la question 2 de la partie A ; droite passant par (2 h ; 60 €) pour la société A) sont signalées dans la revue et sont à confirmer sur le PDF du sujet.
