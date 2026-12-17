# DNB Générale — Mathématiques — Centres étrangers Groupe I 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0cee8bf1c39f826555a14f91d8ba4076b44aea15#diff-19a5d6f7a297cb3780377a01a29506ab70c3ab8cf4795e926c8abf758758633e) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2023 — centres étrangers groupe I (code 23GENMATG11) : 8 pages, durée 2 h 00, barème sur 100 points, une annexe en page 8 à rendre avec la copie. L'usage de la calculatrice avec mode examen actif est autorisé (la calculatrice sans mémoire « type collège » l'est aussi). Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix. Toutes les réponses doivent être justifiées, sauf mention contraire (les QCM de l'exercice 1 exceptés), et toute trace de recherche compte.

**Thèmes et notions du programme mobilisées** :

- **Exercice 1** (18 points) — QCM en deux parties : algorithmique visuelle type Scratch (bloc personnalisé, boucle « répéter », angle extérieur d'un polygone régulier), calcul fractionnaire (priorités, division par une fraction), écriture scientifique d'un nombre, médiane d'une série statistique de 8 valeurs ;
- **Exercice 2** (24 points) — géométrie plane autour d'une cabane : trigonométrie dans un triangle rectangle (tangente), théorème de Pythagore, droites perpendiculaires/parallèles, théorème de Thalès, volume d'un pavé droit, partage proportionnel (ratio 3:2), division avec arrondi à l'entier supérieur (sacs entiers) ;
- **Exercice 3** (15 points) — programmes de calcul : traduction en expression littérale, formule de tableur (références relatives, étirement), lecture d'une feuille de calcul, équation produit nul ;
- **Exercice 4** (22 points) — probabilités à un puis deux tirages avec remise (équiprobabilité, dénombrement des couples), puis arithmétique : divisibilité, décomposition en produit de facteurs premiers, PGCD, partage en lots identiques ;
- **Exercice 5** (21 points) — fonctions et proportionnalité : lecture graphique d'une droite passant par l'origine (société A), fonction affine $f(x) = 15x + 60$ (société B), tracé de courbe, comparaison de tarifs et équation du premier degré.

**Difficulté et gestion du temps** : 2 h pour 5 exercices, soit environ 20 à 24 minutes par exercice. Aucun exercice n'est bloquant ; l'exercice 1 (QCM, sans justification) et les premières questions de chaque exercice rapportent des points rapidement. **Questions abordables à ne pas laisser passer** : tout l'exercice 1, l'exercice 2 Q1–Q4, l'exercice 3 Q1 et Q3, l'exercice 4 en entier, l'exercice 5 Q1a–Q1d et Q2a. L'exercice 5 s'appuie sur le graphique de l'annexe (page 8, à rendre avec la copie) : le tracé de la question 2b se fait sur cette annexe.

## Exercice 1 (18 points) — Questionnaire à choix multiples

**Rappel de cours.** Dans un bloc de type Scratch, « s'orienter à 90 » dirige le stylo vers la droite ; « tourner à gauche de $a$ degrés » fait tourner le stylo de $a$ degrés dans le sens inverse des aiguilles d'une montre ; « répéter n fois » exécute n fois les instructions placées à l'intérieur.
Pour tracer un polygone régulier à $n$ côtés, on avance d'une longueur fixe puis on tourne de l'angle extérieur $\frac{360°}{n}$ ; ces $n$ rotations forment un tour complet de 360°.

En calcul, la multiplication est prioritaire sur l'addition et la soustraction, et diviser par une fraction non nulle, c'est multiplier par son inverse. L'écriture scientifique d'un nombre strictement positif est $a \times 10^p$ avec $1 \leq a < 10$ et $p$ entier. La médiane d'une série de 8 valeurs ordonnées est la moyenne des 4e et 5e valeurs.

### Q1 — Partie A, question 1 : valeur à compléter dans le bloc « triangle équilatéral »
> [!INDICATION]
> Un triangle équilatéral a trois angles intérieurs de 60°. Quel est l'angle entre deux côtés consécutifs « au tracé », c'est-à-dire l'angle dont le stylo doit tourner à chaque sommet ?

> [!INDICATION]
> La somme des angles extérieurs d'un triangle est 360° : répartissez-la entre les 3 sommets.

#### Solution
L'angle extérieur vaut $\frac{360°}{3}$ :

$$\frac{360°}{3} = 120°$$

$$\boxed{\text{Réponse C : } 120°}$$

> [!METHODE]
> Pour tracer un polygone régulier à $n$ côtés avec un stylo : avancer d'un côté, puis tourner de $\frac{360°}{n}$, et répéter $n$ fois.

> [!PIEGE]
> 60° est la valeur de chaque angle **intérieur** du triangle équilatéral, pas l'angle de rotation du stylo : à chaque sommet, le stylo tourne de 180° − 60° = 120°.

### Q2 — Partie A, question 2 : figure obtenue avec le script principal
> [!INDICATION]
> Exécutez le script principal instruction par instruction : que trace le bloc « triangle équilatéral » ? Combien de fois le script principal le répète-t-il ?

> [!INDICATION]
> Après le premier triangle, où se trouve le stylo et dans quelle direction pointe-t-il ? Après le virage de 60°, sur quel segment va-t-il repasser ?

#### Solution
Le bloc « triangle équilatéral » répète 3 fois les instructions « avancer de 50 pas » et « tourner à gauche de 120° ». Le triangle se ferme au point de départ. Les trois rotations totalisent $3 \times 120° = 360°$, donc le stylo est de nouveau orienté vers la droite.

Entre les deux tracés, le script principal fait tourner le stylo de 60° vers la gauche. Le premier côté du deuxième triangle retrace en sens inverse le dernier côté du premier. Les deux triangles ont donc un côté commun.

$$\boxed{\text{Réponse C : un losange avec une diagonale}}$$

> [!METHODE]
> Pour prévoir le tracé, suivez séparément la position et l'orientation du stylo. Un tour complet rétablit la direction initiale. Pour vérifier que le stylo revient au point de départ, suivez aussi ses déplacements.

### Q3 — Partie A, question 3 : polygone obtenu avec « répéter 6 fois »
> [!INDICATION]
> Si la boucle passe à 6 répétitions, combien de triangles sont tracés, et de quel angle total le stylo tourne-t-il entre deux blocs successifs ?

> [!INDICATION]
> 6 virages de 60° font un tour complet : comment s'assemblent les 6 triangles autour du point de départ, et quel est leur contour extérieur ?

#### Solution
Avec « répéter 6 fois », le script trace 6 triangles équilatéraux, avec un virage de 60° après chaque triangle : $6 \times 60° = 360°$. Les six triangles se juxtaposent autour du point de départ et leur contour extérieur est un hexagone régulier.

$$\boxed{\text{Réponse B : un hexagone}}$$

> [!PIEGE]
> « Répéter 6 fois » ne trace pas un polygone à 6 côtés directement : il trace 6 triangles ; c'est l'assemblage qui forme l'hexagone (un parallélogramme ou un losange aurait 4 côtés).

### Q4 — Partie B, question 1 : calcul de $\left(\frac{2}{3} - \frac{1}{3} \times \frac{7}{5}\right) \div \frac{4}{3}$
> [!INDICATION]
> Quelles opérations sont prioritaires dans la parenthèse ? Écrivez le calcul étape par étape.

> [!INDICATION]
> Pour diviser par $\frac{4}{3}$, par quelle fraction multiplie-t-on ? Comparez chaque proposition à votre résultat.

#### Solution
Multiplication prioritaire ; on réduit $\frac{2}{3}$ au dénominateur 15 :

$$\frac{2}{3} = \frac{10}{15}$$

$$\frac{1}{3} \times \frac{7}{5} = \frac{7}{15}$$

$$
\begin{aligned}
\frac{2}{3} - \frac{1}{3} \times \frac{7}{5} &= \frac{10}{15} - \frac{7}{15} \\
&= \frac{3}{15}
\end{aligned}
$$

$$
\begin{aligned}
\frac{3}{15} \div \frac{4}{3} &= \frac{3}{15} \times \frac{3}{4} \\
&= \frac{9}{60} \\
&= \frac{3}{20}
\end{aligned}
$$

$$\boxed{\text{Réponse C : la proposition } \frac{3}{15} \times \frac{3}{4} = \frac{3}{20}}$$

> [!PIEGE]
> Deux erreurs classiques : oublier la priorité (soustraire $\frac{1}{3}$ avant de multiplier par $\frac{7}{5}$) et diviser par $\frac{4}{3}$ en multipliant par $\frac{4}{3}$ au lieu de $\frac{3}{4}$.

### Q5 — Partie B, question 2 : écriture scientifique de $302{,}4 \times 10^{18}$
> [!INDICATION]
> Dans une écriture scientifique $a \times 10^p$, quelles sont les valeurs autorisées pour $a$ ?

> [!INDICATION]
> Écrivez 302,4 sous la forme $a \times 10^2$, puis regroupez les puissances de 10.

#### Solution
$$302{,}4 = 3{,}024 \times 10^{2}$$

$$
\begin{aligned}
302{,}4 \times 10^{18} &= 3{,}024 \times 10^{2} \times 10^{18} \\
&= 3{,}024 \times 10^{20}
\end{aligned}
$$

$$\boxed{\text{Réponse B : } 3{,}024 \times 10^{20}}$$

> [!PIEGE]
> $0{,}3024 \times 10^{21}$ représente le même nombre, mais la mantisse $0{,}3024$ est inférieure à 1 : ce n'est pas l'écriture scientifique.

### Q6 — Partie B, question 3 : médiane après correction de l'erreur de mesure
> [!INDICATION]
> Ordonnez les 8 masses dans l'ordre croissant : quelles sont les 4e et 5e valeurs ?

> [!INDICATION]
> La correction remplace 18 par 16 : après réordonnancement, les 4e et 5e valeurs changent-elles ?

#### Solution
Série ordonnée initiale : 8 ; 10 ; 11 ; 12 ; 12 ; 13 ; 15 ; 18. Médiane :

$$\frac{12 + 12}{2} = 12\ \text{g}$$

Après correction : 8 ; 10 ; 11 ; 12 ; 12 ; 13 ; 15 ; 16. Les 4e et 5e valeurs sont encore 12 et 12 :

$$\frac{12 + 12}{2} = 12\ \text{g}$$

$$\boxed{\text{Réponse B : la médiane est la même (12 g)}}$$

> [!METHODE]
> Médiane d'une série de $2n$ valeurs : moyenne des valeurs de rangs $n$ et $n+1$ **après avoir ordonné la série** ; la médiane ne dépend que des valeurs centrales, pas des valeurs extrêmes.

## Exercice 2 (24 points) — Cabane de jardin : toboggan, échelle, bac à sable

**Rappel de cours.** Dans un triangle rectangle, le théorème de Pythagore s'écrit (hypoténuse)² = somme des carrés des deux autres côtés ; pour un angle aigu $\theta$, $\tan \theta = \frac{\text{côté opposé}}{\text{côté adjacent}}$.

Deux droites perpendiculaires à une même droite sont parallèles.
Théorème de Thalès : si $M \in [AB]$, $N \in [BC]$ et $(MN) \parallel (AC)$, alors $\frac{MN}{AC} = \frac{BN}{BC} = \frac{BM}{BA}$.

Volume d'un pavé droit : $V = L \times l \times h$. Un ratio $3:2$ partage une quantité en 5 parts égales. Pour acheter assez de sable en sacs entiers, on arrondit le quotient à l'entier supérieur si nécessaire.

Données : $AB = 1{,}3$ m ; $AC = 0{,}5$ m ; $BC = DF = 1{,}2$ m.
La longueur $DE$ est de $2{,}04$ m.

Sur le schéma, les angles droits de $ABC$, $FDE$ et $BMN$ sont marqués respectivement en C, D et N.
Les points $M$ et $N$ appartiennent respectivement aux segments $[AB]$ et $[BC]$.
On vérifie que $0{,}5^2 + 1{,}2^2 = 1{,}69 = 1{,}3^2$.

Sur le schéma, $(BC)$ est verticale et les droites $(AC)$ et $(DE)$ sont horizontales.

### Q1 — Partie A, question 1 : le toboggan est-il sécurisé ?
> [!INDICATION]
> Dans le triangle $FDE$ rectangle en $D$, quel rapport trigonométrique fait intervenir l'angle $\widehat{DEF}$, le côté opposé $[DF]$ et le côté adjacent $[DE]$ ?

> [!INDICATION]
> Calculez l'angle au degré près (calculatrice en mode degré) et comparez à 30°.

#### Solution
$$
\begin{aligned}
\tan\left(\widehat{DEF}\right) &= \frac{DF}{DE} \\
&= \frac{1{,}2}{2{,}04} \\
&\approx 0{,}588
\end{aligned}
$$

Avec le quotient non arrondi et la calculatrice en mode degré, on obtient $\widehat{DEF} \approx 30{,}47°$.

Au degré près, l'angle mesure 30° : la condition de sécurité est remplie.

$$\boxed{\text{Oui, le toboggan est sécurisé.}}$$

> [!PIEGE]
> Ne pas confondre les côtés : $DF$ est opposé à $\widehat{DEF}$, $DE$ est adjacent, $EF$ est l'hypoténuse (on n'utilise pas le sinus ici, qui ferait intervenir $EF$ inconnue).

### Q2 — Partie A, question 2 : longueur de la rampe EF
> [!INDICATION]
> Le triangle $FDE$ est rectangle en $D$ et on connaît $DE$ et $DF$.
> Quel théorème relie $EF$, $DE$ et $DF$ ?

#### Solution
D'après le théorème de Pythagore dans $FDE$ rectangle en $D$ :

$$
\begin{aligned}
EF^2 &= DE^2 + DF^2 \\
&= 2{,}04^2 + 1{,}2^2 \\
&= 5{,}6016
\end{aligned}
$$

$$EF = \sqrt{5{,}6016} \approx 2{,}3668\ \text{m}$$

$$\boxed{EF \approx 2{,}37\ \text{m}}$$

### Q3 — Partie B, question 1 : les droites (AC) et (MN) sont parallèles
> [!INDICATION]
> Quels sont les angles droits des triangles $ABC$ et $BMN$ ? Quelles droites sont perpendiculaires à $(BC)$ ?

> [!INDICATION]
> Que peut-on dire de deux droites perpendiculaires à une même troisième droite ?

#### Solution
$ABC$ rectangle en $C$ donne $(AC) \perp (BC)$.

$BMN$ rectangle en $N$ avec $N \in [BC]$ donne $(MN) \perp (BC)$.

Deux droites perpendiculaires à une même droite sont parallèles :

$$\boxed{(AC) \parallel (MN)}$$

### Q4 — Partie B, question 2 : longueur de la poutre MN
> [!INDICATION]
> $M$ est sur $[AB]$, $N$ est sur $[BC]$, et $(MN) \parallel (AC)$ : quel théorème s'applique dans le triangle $ABC$ ?

> [!INDICATION]
> Écrivez le rapport des longueurs faisant intervenir $MN$, $AC$, $BN$ et $BC$, puis isolez $MN$.

#### Solution
Dans le triangle $ABC$, on a $M \in [AB]$ et $N \in [BC]$. D'après la question B1, $(MN) \parallel (AC)$. On peut donc appliquer le théorème de Thalès.

$$\frac{MN}{AC} = \frac{BN}{BC}$$

$$
\begin{aligned}
MN &= AC \times \frac{BN}{BC} \\
&= 0{,}5 \times \frac{0{,}84}{1{,}2} \\
&= 0{,}5 \times 0{,}7
\end{aligned}
$$

$$\boxed{MN = 0{,}35\ \text{m}}$$

> [!METHODE]
> Avec des droites parallèles, poser directement les rapports de Thalès « petit triangle / grand triangle » : $\frac{MN}{AC} = \frac{BN}{BC} = \frac{BM}{BA}$.

### Q5 — Partie C, question 1 : volume du bac à sable en cm³
> [!INDICATION]
> Le bac est un pavé droit : quelle formule donne son volume ? Quelles unités utiliser pour obtenir des cm³ ?

#### Solution
$$V = 200 \times 180 \times 20$$

$$\boxed{V = 720\,000\ \text{cm}^3}$$

> [!PIEGE]
> $720\,000\ \text{cm}^3 = 0{,}72\ \text{m}^3$ (1 m³ = 10⁶ cm³) : la question 2 donne d'ailleurs cette valeur, ce qui sert de vérification de cohérence.

### Q6 — Partie C, question 2 : volumes de sable à maçonner et de sable fin
> [!INDICATION]
> Le ratio 3:2 signifie 3 parts de sable à maçonner pour 2 parts de sable fin : en combien de parts égales le volume total est-il partagé ?

> [!INDICATION]
> Multipliez le volume total par $\frac{3}{5}$ puis par $\frac{2}{5}$.

#### Solution
Le volume total $0{,}72\ \text{m}^3$ est partagé en $3+2 = 5$ parts. Sable à maçonner :

$$V_{\text{maçonner}} = \frac{3}{5} \times 0{,}72$$

$$\boxed{V_{\text{maçonner}} = 0{,}432\ \text{m}^3}$$

Sable fin :

$$V_{\text{fin}} = \frac{2}{5} \times 0{,}72$$

$$\boxed{V_{\text{fin}} = 0{,}288\ \text{m}^3}$$

(On vérifie : $0{,}432 + 0{,}288 = 0{,}72$.)

### Q7 — Partie C, question 3 : coût total du sable (sacs entiers)
> [!INDICATION]
> Pour chaque type de sable, divisez le volume nécessaire par le volume d'un sac : combien de sacs faut-il ? Peut-on acheter une fraction de sac ?

> [!INDICATION]
> Si le quotient n'est pas entier, quel arrondi convient (on ne peut acheter que des sacs entiers) ? Multipliez ensuite par le prix du sac, puis additionnez.

#### Solution
Sable à maçonner ($0{,}022\ \text{m}^3$ par sac à 2,95 €) :

$$\frac{0{,}432}{0{,}022} \approx 19{,}64 \Rightarrow 20\ \text{sacs (arrondi à l'entier supérieur)}$$

$$20 \times 2{,}95 = 59{,}00\,\text{euros}$$

Sable fin ($0{,}016\ \text{m}^3$ par sac à 5,95 €) :

$$\frac{0{,}288}{0{,}016} = 18\ \text{sacs}$$

$$18 \times 5{,}95 = 107{,}10\,\text{euros}$$

Coût total :

$$59{,}00 + 107{,}10$$

$$\boxed{\text{Coût total } = 166{,}10\,\text{euros}}$$

> [!PIEGE]
> 19,64 sacs → on ne peut pas acheter 19,64 sacs ni tronquer à 19 sacs (il manquerait du sable) : il faut **20 sacs**, soit l'arrondi à l'entier supérieur (plafond) du quotient.

## Exercice 3 (15 points) — Deux programmes de calcul

**Rappel de cours.** Un programme de calcul se traduit en une expression littérale en appelant $x$ le nombre de départ et en appliquant les instructions dans l'ordre. Dans un tableur, une référence relative comme B1 s'adapte quand on étire la formule vers la droite ; la priorité des opérations s'applique aussi dans les formules. Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul.

### Q1 — Question 1 : résultats obtenus en partant de 6
> [!INDICATION]
> Appliquez chaque programme dans l'ordre de ses instructions, en partant du nombre 6.

#### Solution
Programme d'Amir :

$$
\begin{aligned}
(6 - 5) \times 2 &= 1 \times 2 \\
&= \boxed{2}
\end{aligned}
$$

Programme de Sonia :

$$
\begin{aligned}
(6 + 3) \times 6 - 16 &= 9 \times 6 - 16 \\
&= 54 - 16 \\
&= \boxed{38}
\end{aligned}
$$

### Q2a — Question 2a : formule saisie dans la cellule B2
> [!INDICATION]
> Quand on étire la formule de B2 vers C2, quelle cellule doit fournir le nouveau nombre de départ ?

> [!INDICATION]
> Traduisez le programme d'Amir en formule de tableur appliquée à la cellule située au-dessus de B2.

#### Solution
$$\boxed{\texttt{=(B1-5)*2}}$$

> [!PIEGE]
> `=(−2−5)*2` contient une valeur fixe (−2) : étirée vers la droite, elle ne changerait pas de nombre de départ. `=B1−5*2` oublie les parenthèses et appliquerait la priorité de la multiplication avant la soustraction.

### Q2b — Question 2b : nombre donnant des résultats égaux (lecture du tableur)
> [!INDICATION]
> Comparez les lignes 2 et 3 dans chaque colonne. Dans quelle colonne les deux résultats sont-ils égaux ? Quel nombre figure alors sur la première ligne ?

#### Solution
Dans la colonne F, les cellules F2 et F3 affichent toutes deux $-6$. Le nombre choisi en F1 est $2$.

Pour $x = 2$, Amir donne $(2-5)\times 2 = -6$ et Sonia donne $((2+3)\times 2) - 16 = -6$. Les deux programmes donnent le même résultat.

$$\boxed{x = 2}$$

### Q3a — Question 3a : expression du résultat du programme de Sonia
> [!INDICATION]
> Traduisez le programme de Sonia étape par étape : $x$, puis $x+3$, puis le produit par $x$, puis on soustrait 16.

> [!INDICATION]
> Développez le produit pour obtenir une expression du type $ax^2 + bx + c$.

#### Solution
$$(x + 3) \times x - 16 = x^2 + 3x - 16$$

$$\boxed{\text{Le résultat est } x^2 + 3x - 16}$$

### Q3b — Question 3b : résolution de $(x-2)(x+3) = 0$ et conclusion
> [!INDICATION]
> Quelle propriété des produits de facteurs permet de résoudre cette équation ?

> [!INDICATION]
> Concluez en donnant les deux valeurs de $x$ pour lesquelles les programmes renvoient le même résultat, et vérifiez l'une d'elles.

#### Solution
Un produit est nul si et seulement si l'un au moins de ses facteurs est nul, donc $x = 2$ ou $x = -3$ :

$$\boxed{x = 2 \ \text{ou}\ x = -3}$$

Vérification pour $x = -3$ : Amir donne $(-3-5)\times 2 = -16$ ; Sonia donne $((-3+3)\times(-3)) - 16 = -16$.

**Les deux programmes renvoient le même résultat pour $x = 2$ et pour $x = -3$.**

## Exercice 4 (22 points) — Jeu de lots et constitution des lots

**Rappel de cours.** Dans une situation d'équiprobabilité, $P(\text{événement}) = \frac{\text{effectif favorable}}{\text{effectif total}}$. Pour deux tirages au hasard avec remise, on peut compter les couples de boules en tenant compte de l'ordre des tirages. Pour constituer $n$ lots identiques utilisant tous les objets, $n$ doit diviser chaque effectif ; le nombre maximal de lots est le plus grand diviseur commun (PGCD) des effectifs, que l'on calcule à partir des décompositions en produit de facteurs premiers (produit des facteurs communs, chacun avec le plus petit exposant).

### Q1a — Partie A, question 1a : probabilité de tirer une boule rouge
> [!INDICATION]
> Dénombrez les boules de l'urne (effectif total) et comptez les boules rouges (effectif favorable).

#### Solution
4 boules rouges sur 7 boules au total :

$$\boxed{P(\text{rouge}) = \frac{4}{7}}$$

### Q1b — Partie A, question 1b : probabilité de tirer un numéro pair
> [!INDICATION]
> Quelles boules de l'urne portent un numéro pair ? Comptez-les.

#### Solution
Les boules de numéro pair sont la noire n°2, la rouge n°2 et la rouge n°4, soit 3 boules sur 7 :

$$\boxed{P(\text{numéro pair}) = \frac{3}{7}}$$

> [!PIEGE]
> Ne pas confondre « boule rouge » et « numéro pair » : les boules noires comptent aussi, et seules les boules de numéro 2 ou 4 sont favorables.

### Q2 — Partie A, question 2 : probabilité de gagner un lot
> [!INDICATION]
> Après la remise de la première boule, combien de choix reste-t-il pour le second tirage ? Combien de couples de boules peut-on obtenir en tenant compte de l'ordre ?

> [!INDICATION]
> Gagner, c'est tirer la rouge n°1 et une noire : dénombrez les ordres possibles (rouge n°1 puis noire, ou noire puis rouge n°1).

#### Solution
La première boule est remise dans l'urne. Pour chacune des 7 boules possibles au premier tirage, on peut donc tirer chacune des 7 boules au second. Les $7 \times 7 = 49$ couples sont équiprobables.

Il y a 3 couples gagnants avec la rouge n°1 suivie d'une noire, et 3 autres avec une noire suivie de la rouge n°1. On compte donc $3 + 3 = 6$ couples favorables.

$$\boxed{P = \frac{6}{49}}$$

> [!METHODE]
> Pour compter les cas favorables dans les deux ordres, vérifiez qu'aucun couple n'est compté deux fois. Ici, les deux ordres correspondent à des couleurs différentes au premier tirage.

### Q3 — Partie B, question 1 : peut-on faire 3 lots ?
> [!INDICATION]
> Faire 3 lots identiques qui utilisent toutes les figurines et tous les autocollants : quelles conditions de divisibilité sur 195 et 234 ?

#### Solution
$$
\begin{aligned}
195 &= 3 \times 65 \\
234 &= 3 \times 78
\end{aligned}
$$

3 divise 195 et 234 : chaque lot contiendrait 65 figurines et 78 autocollants.

$$\boxed{\text{Oui, on peut faire 3 lots}}$$

### Q4 — Partie B, question 2 : décomposition de 195 en produit de facteurs premiers
> [!INDICATION]
> Cherchez le plus petit nombre premier qui divise 195. Répétez l'opération sur chaque quotient jusqu'à atteindre 1.

#### Solution
$$195 = 3 \times 65$$

$$65 = 5 \times 13$$

$$\boxed{195 = 3 \times 5 \times 13}$$

### Q5a — Partie B, question 3a : nombre maximal de lots
> [!INDICATION]
> Le nombre maximal de lots identiques est le plus grand diviseur commun de 195 et de 234 : comment le lit-on sur les décompositions en facteurs premiers ?

#### Solution
Avec $195 = 3 \times 5 \times 13$ et $234 = 2 \times 3^2 \times 13$, les facteurs premiers communs sont 3 (exposant minimal 1) et 13 (exposant minimal 1) :

$$\text{PGCD}(195, 234) = 3 \times 13$$

$$\boxed{\text{Au maximum 39 lots}}$$

> [!METHODE]
> PGCD via les décompositions : produit des facteurs premiers communs, chacun pris avec le **plus petit** de ses exposants.

### Q5b — Partie B, question 3b : composition de chaque lot
> [!INDICATION]
> Divisez chaque effectif total par le nombre de lots trouvé en 3a.

#### Solution
$$195 \div 39 = 5$$

$$234 \div 39 = 6$$

$$\boxed{\text{Chaque lot comporte 5 figurines et 6 autocollants}}$$

## Exercice 5 (21 points) — Comparaison de deux tarifs de location de bateaux

**Rappel de cours.** Une situation de proportionnalité a pour graphique une droite passant par l'origine : $y = kx$ (le prix pour 0 h est 0). Une fonction affine $f(x) = ax + b$ a pour courbe une droite ; $b$ est l'ordonnée à l'origine (ici les frais fixes), et la fonction est proportionnelle seulement si $b = 0$. Pour comparer deux tarifs, on calcule chaque prix pour la durée voulue, ou on résout l'équation « prix A = prix B ».

### Q1a — Question 1a : prix de la société A pour 2 heures
> [!INDICATION]
> Lisez sur le graphique de l'annexe l'ordonnée du point de la droite « Société A » d'abscisse 2 h.

#### Solution
La droite de la société A passe par le point (2 h ; 60 €) :

$$\boxed{\text{Prix } = 60\,\text{euros}}$$

### Q1b — Question 1b : nombre d'heures entières avec un budget de 100 €
> [!INDICATION]
> Quel est le prix de l'heure pour la société A (lu sur le graphique) ? Combien de fois ce prix tient-il dans 100 € ?

> [!INDICATION]
> On ne loue que des nombres entiers d'heures : quel est le plus grand entier $n$ tel que $n \times 30 \leq 100$ ?

#### Solution
$$100 \div 30 \approx 3{,}33$$

3 heures coûtent $3 \times 30 = 90\,\text{euros} \leq 100\,\text{euros}$, mais 4 heures coûteraient 120 €.

$$\boxed{\text{On peut louer 3 heures entières}}$$

> [!PIEGE]
> « Heures entières » : on ne retient pas la partie décimale de 3,33 — on prend la partie entière (3), après avoir vérifié que le budget suffit.

### Q1c — Question 1c : pourquoi le prix de la société A est proportionnel à la durée
> [!INDICATION]
> Quelle est la forme du graphique de la société A ? Le point de coordonnées (0 ; 0) appartient-il à cette courbe ?

#### Solution
Le graphique de la société A est une droite passant par l'origine : le prix est de la forme $y = kx$ avec $k = 30$ €/h. Le prix est proportionnel à la durée de location.

$$\boxed{\text{Le prix est proportionnel à la durée (droite passant par l'origine)}}$$

> [!METHODE]
> Proportionnalité graphique : droite passant par l'origine ⇔ $y = kx$ ⇔ les grandeurs sont proportionnelles (le rapport $\frac{y}{x}$ est constant pour $x \ne 0$).

### Q1d — Question 1d : prix de la société A pour 10 heures
> [!INDICATION]
> Utilisez la proportionnalité établie en 1c, avec le coefficient lu sur le graphique.

#### Solution
$$10 \times 30$$

$$\boxed{\text{Prix } = 300\,\text{euros}}$$

### Q2a — Question 2a : prix de la société B pour 2 heures
> [!INDICATION]
> La société B facture 60 € de frais de dossier plus 15 € par heure : calculez $f(2)$ avec $f(x) = 15x + 60$.

#### Solution
$$
\begin{aligned}
f(2) &= 15 \times 2 + 60 \\
&= 30 + 60
\end{aligned}
$$

$$\boxed{f(2) = 90\,\text{euros}}$$

### Q2b — Question 2b : tracer la courbe de f sur l'annexe
> [!INDICATION]
> $f(x) = 15x + 60$ est affine : sa courbe est une droite. Quels points de cette droite connaissez-vous déjà (frais de dossier, valeur en 2 h) ?

#### Solution
La courbe est la droite passant par $(0 ; 60)$ et $(4 ; 120)$ (et $(2 ; 90)$) :

$$
\begin{array}{c|ccc}
x\ \text{(heures)} & 0 & 2 & 4 \\
\hline
f(x)\ \text{(euros)} & 60 & 90 & 120
\end{array}
$$

**Sur l'annexe, tracer la droite passant par (0 ; 60) et (4 ; 120).**

### Q2c — Question 2c : le prix de la société B est-il proportionnel à la durée ?
> [!INDICATION]
> Le prix est-il de la forme $ax$ ? Que vaut le prix pour une durée de 0 heure (frais de dossier seuls) ?

#### Solution
Non : $f(0) = 60 \neq 0$. Avec les 60 € de frais fixes, le prix n'est pas de la forme $ax$.

$$\boxed{\text{Non, le prix n'est pas proportionnel à la durée}}$$

> [!PIEGE]
> La courbe de $f$ est une droite, mais **pas** une droite passant par l'origine : « courbe droite » ne suffit pas pour conclure à la proportionnalité.

### Q3a — Question 3a : société la moins chère pour 3 heures
> [!INDICATION]
> Calculez le prix des deux sociétés pour une durée de 3 heures, puis comparez.

#### Solution
Société A : $3 \times 30 = 90$ €.

$$
\begin{aligned}
f(3) &= 15 \times 3 + 60 \\
&= 105\,\text{euros}
\end{aligned}
$$

$$90\,\text{euros} < 105\,\text{euros}$$

$$\boxed{\text{Société A, pour } 90\,\text{euros}}$$

### Q3b — Question 3b : durée pour laquelle les prix sont identiques
> [!INDICATION]
> Écrivez le prix de la société A en fonction de $x$ (proportionnalité, coefficient lu sur le graphique), égalez-le à $f(x) = 15x + 60$, et résolvez l'équation en $x$.

#### Solution
$$30x = 15x + 60$$

$$15x = 60$$

$$x = 4$$

Pour 4 heures, chaque société demande $30 \times 4 = 120\,\text{euros} = f(4)$.

$$\boxed{\text{Prix identiques pour 4 heures (120 euros)}}$$

> [!METHODE]
> Pour déterminer la durée à laquelle les tarifs sont égaux, on résout l'équation « prix A = prix B ». Graphiquement, cette durée est l'abscisse du point d'intersection des deux droites (sur l'annexe, la droite de la société B coupe celle de la société A en (4 ; 120)).

## Bilan

**Méthodes à retenir** :

- **Algorithmique visuelle (Scratch)** : un bloc « répéter n fois (avancer ; tourner de a°) » trace un polygone régulier à n côtés si $n \times a = 360°$ ; l'angle de rotation est l'angle **extérieur** $\frac{360°}{n}$ (triangle équilatéral : 120°). Compter les répétitions du script principal donne le nombre de figures tracées (2 triangles ayant un côté commun ici, réponse C, hexagone pour 6 répétitions à 60°).
- **Calcul fractionnaire et notations** : priorités opératoires, diviser par une fraction non nulle = multiplier par l'inverse ; écriture scientifique d'un nombre strictement positif $a \times 10^p$ avec $1 \leq a < 10$ et $p$ entier ; médiane = moyenne des deux valeurs centrales d'une série ordonnée d'effectif pair (Q4–Q6).
- **Géométrie** : dans un triangle rectangle, $\tan$ (angle) = opposé/adjacent et Pythagore pour la longueur manquante ($\widehat{DEF} \approx 30°$, $EF \approx 2{,}37$ m) ; deux perpendiculaires à une même droite sont parallèles, puis Thalès pour la réduction ($MN = 0{,}35$ m = 0,7 × 0,5 m).
- **Volumes et proportions** : pavé droit ($720\,000\ \text{cm}^3$), partage 3:2 en 5 parts ; sacs entiers = arrondi du quotient à l'entier **supérieur** (20 sacs de sable à maçonner, 18 sacs de sable fin → 166,10 €).
- **Programmes de calcul et tableur** : traduire un programme en expression ($2(x-5)$ ; $x^2+3x-16$), formule relative `=(B1-5)*2` pour l'étirement, égalité des programmes résolue par produit nul ($x = 2$ ou $x = -3$).
- **Probabilités et arithmétique** : équiprobabilité ($\frac{4}{7}$, $\frac{3}{7}$), dénombrement des couples avec remise ($\frac{6}{49}$, deux ordres favorables), PGCD par facteurs premiers (39 lots de 5 figurines + 6 autocollants).
- **Fonctions et tarifs** : droite passant par l'origine ⇔ proportionnalité (société A : 30 €/h → 60 € pour 2 h, 3 h max pour 100 €, 300 € pour 10 h) ; fonction affine $f(x) = 15x+60$ non proportionnelle (frais fixes $f(0)=60$) ; comparaison par le calcul (3 h : société A à 90 €) ou par l'équation $30x = 15x+60$ (égalité à 4 h, 120 €), lisible aussi au point d'intersection des deux courbes sur l'annexe.

**Prérequis à revoir** : angle extérieur d'un polygone régulier et boucles de tracé ; priorités opératoires et écriture scientifique ; médiane ; Pythagore et trigonométrie du triangle rectangle ; théorème de Thalès ; volume du pavé droit et partage proportionnel ; expressions littérales, formules de tableur et produit nul ; probabilités avec remise et PGCD ; lecture graphique, proportionnalité et fonction affine.

**Questions classiques transposables à d'autres sujets** : exercice 1 (polygone régulier tracé par un script, QCM de calcul) ; exercice 2 Q1–Q2 (angle et longueur dans un triangle rectangle) et Q3–Q4 (parallèles et Thalès) ; exercice 2 Q5–Q7 (volume, ratio, achat en lots entiers) ; exercice 3 (programmes de calcul et équation produit nul) ; exercice 4 (probabilités à deux tirages, PGCD et lots) ; exercice 5 (comparaison d'un tarif proportionnel et d'un tarif avec frais fixes).
