# DNB Professionnelle — Mathématiques — Polynésie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session 2025 — sujet de Polynésie (code 25PROMATPO1) : durée 2 h 00, 100 points, 8 pages, deux annexes (pages 7/8 et 8/8) à rendre avec la copie. Calculatrice autorisée avec mode examen activé (ou sans mémoire « type collège »). Dans tout le sujet, F désigne le franc CFP. Consigne générale : si le travail n'est pas terminé, laisser une trace de la recherche, elle sera prise en compte dans la notation.

**Découpage et notions mobilisées** — cinq exercices indépendants, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — QCM (3 propositions, une seule exacte, 4 points par bonne réponse, sans justification) : image par une fonction affine, volume d'un cube, somme de deux fractions de même dénominateur, équation du premier degré, moyenne d'une série statistique ;
- **Exercice 2 (20 points)** — tableur et gestion d'une facture : produit quantité × prix unitaire, formule de cellule, total HT, TVA, total TTC, somme d'une plage, quantité totale, revente à 1 400 F l'unité, bénéfice ;
- **Exercice 3 (16 points)** — algorithmique par blocs (type Scratch) : avancer, s'orienter, répéter ; tracé sur quadrillage ; conversion pas → cm ;
- **Exercice 4 (33 points)** — géométrie du plan : aire d'un triangle rectangle, théorème de Thalès, théorème de Pythagore, périmètre, aires et seuils, deux tarifs de clôture (fonction linéaire et fonction affine) et lecture graphique ;
- **Exercice 5 (11 points)** — probabilités : expérience équiprobable (sondage auprès de 800 élèves), probabilité d'un événement, événement contraire.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 24 minutes par exercice en moyenne. L'exercice 1 (QCM) se traite en quelques minutes et rapporte des points sûrs. L'exercice 5 et la partie A de l'exercice 4 sont entièrement calculables à partir du texte. **Questions abordables à ne pas laisser passer** : tout l'exercice 1, tout l'exercice 5, les questions 1.1 à 2.4 de l'exercice 4 (partie A), les formules de l'exercice 2 (Q2 en particulier).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; la facture (exercice 2), le script principal, le bloc « Motif », la figure 2 et le quadrillage (exercice 3), le graphique des deux tarifs (exercice 4, partie B, questions 3 à 5) et les annexes 1 et 2 sont des images non lisibles. Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; rien n'est inventé (limite détaillée dans la revue).

## Exercice 1 (20 points) — questionnaire à choix multiples

Pour chaque question, trois réponses sont proposées et une seule est exacte ; on recopie la lettre choisie, sans justifier. **Rappel de cours** : l'image de $a$ par une fonction $f$ est $f(a)$ (on remplace $x$ par $a$) ; le volume d'un cube de côté $c$ vaut $c^3$ ; deux fractions de même dénominateur s'additionnent en gardant le dénominateur ; pour résoudre $ax + b = c$, on isole $x$ par des opérations identiques des deux côtés ; la moyenne d'une série vaut la somme des valeurs divisée par l'effectif.

### Q1
> [!INDICATION]
> Que signifie « l'image de 1 par la fonction $f$ » ?

> [!INDICATION]
> Remplacer $x$ par 1 dans l'expression $f(x) = 5x + 3$, puis calculer.

#### Solution

L'image de 1 par la fonction $f$ est $f(1)$ :

$$
\begin{aligned}
f(1) &= 5 \times 1 + 3\\
&= 8
\end{aligned}
$$

$$\boxed{\text{Réponse B : } 8}$$

> [!PIEGE]
> Ne pas confondre image et antécédent : « l'image de 1 » ne signifie pas « résoudre $f(x) = 1$ ».

### Q2
> [!INDICATION]
> Quelle est la formule du volume d'un cube de côté $c$ ?

> [!INDICATION]
> Calculer $4^3$ (c'est-à-dire $4 \times 4 \times 4$), et conclure avec l'unité cm³.

#### Solution

Le volume d'un cube de côté $c$ vaut $V = c^3$ ; ici $c = 4$ cm :

$$
\begin{aligned}
V &= 4^3\\
&= 4 \times 4 \times 4\\
&= 64
\end{aligned}
$$

$$\boxed{\text{Réponse C : } 64 \text{ cm}^3}$$

> [!PIEGE]
> $4^2 = 16$ est l'aire d'une face, pas le volume ; le volume est $4^3 = 64$.

### Q3
> [!INDICATION]
> Les deux fractions ont-elles le même dénominateur ? Comment additionne-t-on deux fractions de même dénominateur ?

> [!INDICATION]
> Additionner les numérateurs, garder le dénominateur, puis identifier la bonne lettre parmi A, B, C.

#### Solution

Les deux fractions ont le même dénominateur 5, on additionne les numérateurs :

$$
\begin{aligned}
\frac{7}{5} + \frac{2}{5} &= \frac{7 + 2}{5}\\
&= \frac{9}{5}
\end{aligned}
$$

$$\boxed{\text{Réponse B : } \frac{9}{5}}$$

> [!PIEGE]
> On n'additionne pas les dénominateurs : $\frac{14}{25}$ (réponse C) est faux.

### Q4
> [!INDICATION]
> Pour isoler $x$ dans $8x - 5 = 19$, quelle opération fait-on des deux côtés en premier ?

> [!INDICATION]
> Après avoir isolé $8x$, diviser les deux côtés par 8, puis conclure avec la lettre.

#### Solution

On isole $x$ :

$$
\begin{aligned}
8x - 5 &= 19\\
8x &= 19 + 5\\
8x &= 24\\
x &= \frac{24}{8}\\
&= 3
\end{aligned}
$$

$$\boxed{\text{Réponse C : } x = 3}$$

> [!METHODE]
> Résoudre $ax + b = c$ : ajouter (ou soustraire) $b$ des deux côtés, puis diviser par $a$ ; vérifier en remplaçant dans l'équation initiale ($8 \times 3 - 5 = 19$).

### Q5
> [!INDICATION]
> Quelle est la formule de la moyenne d'une série statistique ?

> [!INDICATION]
> Additionner les 6 notes, diviser par 6, puis identifier la lettre.

#### Solution

La moyenne vaut la somme des notes divisée par l'effectif (6 notes) :

$$
\begin{aligned}
\bar{x} &= \frac{12 + 9 + 14 + 15 + 19 + 15}{6}\\
&= \frac{84}{6}\\
&= 14
\end{aligned}
$$

$$\boxed{\text{Réponse B : } 14}$$

## Exercice 2 (20 points) — facture et revente de gâteaux

Une association achète des gâteaux à un commerçant (facture donnée dans le sujet, certaines données manquent) et les revend tous à 1 400 F l'unité. D'après la question 2, la ligne 5 de la facture est celle des gâteaux à la banane, de quantité en cellule B5 et de prix unitaire en cellule C5. **Rappel de cours** : dans un tableur, `=B5*C5` calcule le produit de deux cellules, `=SOMME(plage)` additionne une plage ; montant HT = somme des montants des lignes ; TVA = (taux/100) × HT ; TTC = HT + TVA ; bénéfice = recette − dépenses. **Limite de la source** : le tableau de la facture et l'annexe 1 sont des images non lisibles dans l'extraction textuelle ; la méthode et les formules sont données, aucune valeur d'image n'est inventée.

### Q1
> [!INDICATION]
> Dans la facture, quelles colonnes faut-il mobiliser pour le montant total d'une ligne ?

> [!INDICATION]
> Le montant total d'une ligne est le produit de quelles deux grandeurs ? Écrire le calcul pour la ligne des gâteaux à la banane.

#### Solution

Le montant total d'une ligne vaut quantité × prix unitaire. Pour les gâteaux à la banane (ligne 5) :

$$\text{montant total} = B5 \times C5$$

**Calcul** : montant total = (quantité de gâteaux à la banane) × (prix unitaire d'un gâteau à la banane), valeurs lues sur la facture (image — limite de la source, valeur non inventée).

### Q2
> [!INDICATION]
> Le montant total d'une ligne est-il une somme ou un produit de la quantité et du prix unitaire ?

> [!INDICATION]
> Parmi `=B5*C5`, `=B5+C5` et `=C5+1 000`, quelle formule calcule un produit de deux cellules ?

#### Solution

La cellule D5 doit contenir le montant total de la ligne 5, c'est-à-dire le produit de la quantité B5 par le prix unitaire C5 :

$$\boxed{=B5*C5}$$

### Q3.1
> [!INDICATION]
> Pour compléter le tableau de l'annexe 1 : que met-on dans chaque cellule de la colonne « montant total » ?

> [!INDICATION]
> Ensuite, quelles formules pour le total HT, la TVA et le total TTC (somme d'une plage, produit par le taux, addition) ?

#### Solution

On complète le tableau de l'annexe 1 ligne par ligne : chaque cellule de la colonne « montant total » reçoit le produit de la quantité par le prix unitaire de la ligne (formule de la Q2 recopiée). Puis :

$$\text{total HT} = \text{somme des montants de toutes les lignes}$$

$$\text{montant TVA} = \text{taux de TVA} \times \text{total HT}$$

$$\text{total TTC} = \text{total HT} + \text{montant TVA}$$

En formules de tableur : `=SOMME(D5:D...)` pour le total HT (plage des cellules « montant »), puis TVA = taux × cellule du total HT, puis TTC = HT + TVA. (Plage exacte et taux lus sur la facture et l'annexe 1, images — limite de la source.)

### Q3.2
> [!INDICATION]
> La TVA se calcule à partir de quel montant (HT ou TTC) ?

> [!INDICATION]
> Un taux de $t$ % s'écrit $\frac{t}{100}$ : écrire le produit donnant le montant de la TVA.

#### Solution

Si le taux de TVA indiqué sur la facture vaut $t$ (en %), le montant de la TVA se détaille ainsi :

$$\text{montant TVA} = \frac{t}{100} \times \text{montant total HT}$$

(le taux $t$ est lu sur la facture, image — limite de la source ; le calcul demandé est ce produit.)

> [!PIEGE]
> Ne pas calculer la TVA sur le montant TTC : la TVA s'applique au montant HT.

### Q4
> [!INDICATION]
> La quantité totale de gâteaux est la somme de quelles valeurs du tableau ?

> [!INDICATION]
> Quelle colonne du tableur contient les quantités ? Écrire la formule `=SOMME(...)` ou l'addition des cellules.

#### Solution

La quantité totale de gâteaux achetés est la somme des quantités de toutes les lignes (colonne B) :

$$Q_{\text{tot}} = \text{somme des quantités de la colonne B}$$

(en tableur : `=SOMME(B5:B...)` ; valeur numérique lue sur la facture, image — limite de la source.)

### Q5
> [!INDICATION]
> À quel prix unitaire chaque gâteau est-il revendu ?

> [!INDICATION]
> Le montant total de la revente est le prix unitaire multiplié par quelle quantité ?

#### Solution

Tous les gâteaux sont revendus à 1 400 F l'unité, donc :

$$
\begin{aligned}
\text{montant de la revente} &= 1\,400 \times Q_{\text{tot}}
\end{aligned}
$$

(en francs CFP ; $Q_{\text{tot}}$ est la quantité totale de la Q4 — valeur image, limite de la source.)

### Q6
> [!INDICATION]
> L'énoncé donne la formule du bénéfice : laquelle ?

> [!INDICATION]
> Remplacer la recette par le montant de la Q5 et le coût par le TTC de la Q3.1.

#### Solution

D'après la donnée de l'énoncé, bénéfice = montant total de la revente − montant total TTC de la facture :

$$\text{bénéfice} = 1\,400 \times Q_{\text{tot}} - \text{TTC}$$

(valeur numérique dépendant des données de la facture, image — limite de la source.)

### Q7
> [!INDICATION]
> L'objectif de 30 000 F est atteint à quelle condition sur le bénéfice ?

> [!INDICATION]
> Comparer le bénéfice de la Q6 au nombre 30 000 F et conclure par « atteint » ou « non atteint ».

#### Solution

L'objectif de 30 000 F est atteint si et seulement si :

$$\text{bénéfice} \geq 30\,000 \text{ F}$$

On compare le bénéfice calculé en Q6 à 30 000 F : si bénéfice ≥ 30 000 F, l'objectif est atteint ; sinon, il ne l'est pas. (Conclusion numérique à établir avec les valeurs de la facture, image — limite de la source.)

## Exercice 3 (16 points) — programme de dessin

Heimana a conçu un programme constitué d'un script principal et d'un bloc « Motif ». **Rappel de cours** : dans un programme par blocs (type Scratch), « avancer de n pas » trace un segment de n pas dans la direction courante ; « s'orienter vers la droite / le haut / la gauche / le bas » change la direction courante ; un bloc « répéter » exécute plusieurs fois la même séquence. **Limite de la source** : le script principal, le bloc « Motif », la figure 2 et le quadrillage de l'annexe 1 sont des images non lisibles dans l'extraction textuelle ; la méthode est donnée, les tracés exacts se lisent sur le sujet original.

### Q1
> [!INDICATION]
> Comment exécute-t-on un programme par blocs, instruction par instruction ?

> [!INDICATION]
> Que fait le bloc « Motif » lorsqu'on le déroule ? Et que trace « avancer » sur le quadrillage ?

#### Solution

**Méthode** : exécuter le script principal instruction par instruction, en déroulant le bloc « Motif » ; à chaque instruction « avancer », tracer un segment sur le quadrillage de l'annexe 1 dans la direction courante (droite, haut, gauche ou bas, selon le dernier bloc d'orientation exécuté). La figure 1 est le tracé obtenu. (Tracé à reproduire sur l'annexe 1 ; script en image — limite de la source.)

> [!METHODE]
> Pour tracer une figure donnée par un programme : dérouler les répétitions et exécuter les instructions dans l'ordre, en notant la direction courante après chaque bloc d'orientation.

### Q2
> [!INDICATION]
> Chaque segment de la figure 2 fait 40 pas : quelle instruction fait avancer de 40 pas ?

> [!INDICATION]
> Avant chaque segment, quelle orientation choisir d'après la figure 2 ? Peut-on regrouper des motifs identiques dans un bloc « répéter » ?

#### Solution

**Méthode** : pour obtenir la figure 2, chaque segment fait 40 pas : le programme complété enchaîne, pour chaque segment de la figure 2, un bloc d'orientation (s'orienter vers la droite / le haut / la gauche / le bas selon le dessin) suivi de « avancer de 40 pas », les motifs répétés pouvant être regroupés dans un bloc « répéter ». (Séquence exacte lue sur la figure 2, image — limite de la source.)

### Q3
> [!INDICATION]
> Si la figure 2 comporte $n$ segments de 40 pas, quelle est la longueur totale en pas ?

> [!INDICATION]
> Sachant que 1 cm = 10 pas, combien vaut 40 pas en cm ? En déduire la longueur totale en cm.

#### Solution

Chaque segment de la figure 2 mesure 40 pas. Si la figure 2 comporte $n$ segments, la longueur totale en pas vaut :

$$L_{\text{pas}} = n \times 40 \text{ pas}$$

Sachant que 1 cm vaut 10 pas, la longueur en cm vaut :

$$
\begin{aligned}
L_{\text{cm}} &= \frac{n \times 40}{10}\\
&= 4n \text{ cm}
\end{aligned}
$$

**La longueur totale de la figure 2 vaut $4n$ cm, où $n$ est le nombre de segments de la figure 2** (lu sur la figure, image — limite de la source).

> [!PIEGE]
> Ne pas oublier la conversion : 40 pas ne valent pas 40 cm, mais $40/10 = 4$ cm.

## Exercice 4 (33 points) — Partie A : aires des deux parcelles

Données de l'énoncé : $DC = 10$ m, $AC = 25$ m, $DE = 22$ m, $(AB) \parallel (DE)$. Le terrain est le triangle ABC, constitué des parcelles 1 et 2 ; la parcelle 1 est le triangle CDE (D appartient à [AC], E appartient à [BC]). D'après la figure, le triangle CDE est rectangle en D — cohérent avec l'aire 110 m² demandée en Q1.1, puisque $\frac{10 \times 22}{2} = 110$. **Rappel de cours** : l'aire d'un triangle rectangle vaut la moitié du produit des deux côtés de l'angle droit ; théorème de Thalès : si D ∈ [CA], E ∈ [CB] et $(DE) \parallel (AB)$, alors $\frac{CD}{CA} = \frac{CE}{CB} = \frac{DE}{AB}$ ; l'aire d'un triangle quelconque vaut $\frac{\text{base} \times \text{hauteur}}{2}$.

### Q1.1
> [!INDICATION]
> La parcelle 1 est le triangle CDE : dans quel triangle rectangle peut-on calculer son aire ?

> [!INDICATION]
> Aire d'un triangle rectangle = moitié du produit de quels côtés ? Appliquer avec DC et DE.

#### Solution

Le triangle CDE est rectangle en D : son aire vaut la moitié du produit des deux côtés de l'angle droit :

$$
\begin{aligned}
\mathcal{A}_{CDE} &= \frac{DC \times DE}{2}\\
&= \frac{10 \times 22}{2}\\
&= 110
\end{aligned}
$$

$$\boxed{\mathcal{A}_{\text{parcelle 1}} = 110 \text{ m}^2}$$

### Q1.2
> [!INDICATION]
> De combien de m² Teiki a-t-il besoin pour planter ses arbres ?

> [!INDICATION]
> Comparer cette valeur à l'aire de la parcelle 1 (110 m²) et conclure.

#### Solution

Teiki a besoin de 90 m² pour planter ses arbres. Or :

$$110 > 90$$

**Oui, Teiki peut planter ses arbres sur la parcelle 1** (il reste $110 - 90 = 20$ m²).

### Q2.1
> [!INDICATION]
> Quels points sont alignés de part et d'autre de C ? Quelles droites sont parallèles ?

> [!INDICATION]
> Appliquer le théorème de Thalès : quel rapport fait intervenir DE et AB ? Isoler AB.

#### Solution

Les points C, D, A sont alignés, les points C, E, B sont alignés, et $(DE) \parallel (AB)$ : d'après le **théorème de Thalès** dans le triangle ABC :

$$
\begin{aligned}
\frac{CD}{CA} &= \frac{DE}{AB}\\
\frac{10}{25} &= \frac{22}{AB}\\
AB &= 22 \times \frac{25}{10}\\
&= 55
\end{aligned}
$$

$$\boxed{AB = 55 \text{ m}}$$

> [!METHODE]
> Thalès « petit triangle / grand triangle » : $\frac{\text{côté du petit}}{\text{côté du grand}} = \frac{CD}{CA} = \frac{DE}{AB}$ ; isoler l'inconnue en « passant de l'autre côté ».

### Q2.2
> [!INDICATION]
> Le triangle ABC est-il rectangle ? En quel sommet, et pourquoi (utiliser $(AB) \parallel (DE)$) ?

> [!INDICATION]
> Calculer alors l'aire de ABC avec la formule du triangle rectangle.

#### Solution

Le triangle CDE est rectangle en D, donc $(DE) \perp (AC)$ ; comme $(AB) \parallel (DE)$, on a $(AB) \perp (AC)$ : le triangle ABC est rectangle en A. Son aire vaut :

$$
\begin{aligned}
\mathcal{A}_{ABC} &= \frac{AB \times AC}{2}\\
&= \frac{55 \times 25}{2}\\
&= 687{,}5
\end{aligned}
$$

$$\boxed{\mathcal{A}_{ABC} = 687{,}5 \text{ m}^2}$$

### Q2.3
> [!INDICATION]
> Le triangle ABC est constitué des parcelles 1 et 2 : comment obtient-on l'aire de la parcelle 2 ?

> [!INDICATION]
> Soustraire l'aire de la parcelle 1 (Q1.1) de l'aire de ABC (Q2.2).

#### Solution

La parcelle 2 est la partie du triangle ABC située hors du triangle CDE :

$$
\begin{aligned}
\mathcal{A}_{\text{parcelle 2}} &= \mathcal{A}_{ABC} - \mathcal{A}_{CDE}\\
&= 687{,}5 - 110\\
&= 577{,}5
\end{aligned}
$$

$$\boxed{\mathcal{A}_{\text{parcelle 2}} = 577{,}5 \text{ m}^2}$$

### Q2.4
> [!INDICATION]
> Pour construire une maison, il faut au minimum quelle aire ?

> [!INDICATION]
> Comparer 550 m² à l'aire de la parcelle 2 (Q2.3) et conclure.

#### Solution

Construire une maison exige au minimum 550 m². Or :

$$577{,}5 \geq 550$$

**Oui, Teiki peut construire sa maison sur la parcelle 2** (avec une marge de $577{,}5 - 550 = 27{,}5$ m²).

> [!PIEGE]
> Ne pas confondre aire et périmètre : la condition porte sur l'aire (en m²), pas sur une longueur.

## Exercice 4 (33 points) — Partie B : la clôture du terrain

Teiki hésite entre deux clôtures : type A à 2 200 F le mètre avec livraison gratuite ; type B à 1 920 F le mètre avec un forfait livraison. Le graphique de l'annexe 2 représente le prix en F des deux types en fonction de la longueur en m. **Rappel de cours** : théorème de Pythagore dans un triangle rectangle ($hypoténuse^2 = \text{somme des carrés des deux autres côtés}$) ; périmètre = somme des longueurs des côtés ; prix du type A : $p_A(x) = 2\,200x$ (fonction linéaire, droite passant par l'origine) ; prix du type B : $p_B(x) = 1\,920x + f$ (fonction affine, ordonnée à l'origine $f$ = forfait) ; lecture graphique : pour une abscisse donnée, la droite la plus basse est la moins chère.

### Q1
> [!INDICATION]
> Dans quel triangle rectangle applique-t-on le théorème de Pythagore, et quelle est l'hypoténuse ?

> [!INDICATION]
> Calculer $BC^2 = AB^2 + AC^2$, puis $BC = \sqrt{BC^2}$ et arrondir à l'unité.

#### Solution

Le triangle ABC est rectangle en A : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [BC] égale la somme des carrés des deux autres côtés :

$$
\begin{aligned}
BC^2 &= AB^2 + AC^2\\
&= 55^2 + 25^2\\
&= 3025 + 625\\
&= 3650
\end{aligned}
$$

$$
\begin{aligned}
BC &= \sqrt{3650}\\
&\approx 60{,}4
\end{aligned}
$$

$$\boxed{BC \approx 60 \text{ m (arrondi à l'unité)}}$$

### Q2
> [!INDICATION]
> Le périmètre du triangle ABC est la somme de quelles longueurs ?

> [!INDICATION]
> Remplacer BC par sa valeur exacte $\sqrt{3650}$, calculer, puis arrondir à l'unité.

#### Solution

Le périmètre du terrain ABC vaut la somme des trois côtés :

$$
\begin{aligned}
P &= AB + AC + BC\\
&= 55 + 25 + \sqrt{3650}\\
&\approx 140{,}4
\end{aligned}
$$

$$\boxed{P \approx 140 \text{ m (arrondi à l'unité)}}$$

> [!PIEGE]
> Garder la valeur exacte de BC ($\sqrt{3650}$) dans le calcul du périmètre, et n'arrondir qu'à la fin : $55 + 25 + 60 = 140$ m.

### Q3
> [!INDICATION]
> Type A : livraison gratuite, donc prix nul pour 0 m : quelle droite cela décrit-il (origine, pente) ?

> [!INDICATION]
> Type B : forfait livraison, donc prix non nul pour 0 m : quelle est l'autre droite ? Quelle pente est la plus forte ?

#### Solution

**Méthode** : le type A coûte $2\,200 \times$ longueur avec livraison gratuite, donc son prix est nul pour 0 m : sa représentation est **la droite passant par l'origine**, de pente 2 200. Le type B coûte $1\,920 \times$ longueur + forfait : sa représentation est **l'autre droite** (pente 1 920, ordonnée à l'origine = forfait). Sur le graphique de l'annexe 2, on écrit « type A » sur la droite passant par l'origine et « type B » sur l'autre droite.

> [!METHODE]
> Pour distinguer deux droites de tarifs : repérer celle qui passe par l'origine (coût fixe nul) et comparer les pentes (prix au mètre).

### Q4
> [!INDICATION]
> Le forfait livraison est le prix du type B pour quelle longueur ?

> [!INDICATION]
> Sur le graphique, où lit-on ce prix (axe des ordonnées, prolongement de quelle droite) ?

#### Solution

Le forfait livraison est le prix du type B pour une longueur nulle : c'est **l'ordonnée à l'origine de la droite du type B**, lue sur l'axe des ordonnées du graphique de l'annexe 2 (prolonger la droite (B) jusqu'à l'axe des ordonnées et y lire la valeur en F).

**Limite de la source** : la valeur numérique du forfait ne se lit que sur le graphique (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q5
> [!INDICATION]
> Pour 140 m, calculer le prix du type A : $2\,200 \times 140$.

> [!INDICATION]
> Le prix du type B vaut $1\,920 \times 140 + f$ ; sur le graphique, pour l'abscisse 140 m, quelle droite est la plus basse ? (Laisser les traits de lecture.) Quand le type B est-il moins cher que le type A ?

#### Solution

Pour une longueur de 140 m, le type A coûte :

$$
\begin{aligned}
p_A(140) &= 2\,200 \times 140\\
&= 308\,000 \text{ F}
\end{aligned}
$$

et le type B coûte :

$$
\begin{aligned}
p_B(140) &= 1\,920 \times 140 + f\\
&= 268\,800 + f \text{ F}
\end{aligned}
$$

où $f$ est le forfait livraison (Q4). **Méthode graphique** : sur l'annexe 2, tracer la verticale d'abscisse 140 m ; la clôture la moins chère est celle dont la droite est la plus basse en ce point (lire les deux ordonnées et laisser les traits de lecture apparents). Analytiquement, le type B est moins cher que le type A si et seulement si :

$$268\,800 + f < 308\,000$$

c'est-à-dire si $f < 39\,200$ F. **Limite de la source** : la réponse (type A ou type B) se lit sur le graphique (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

## Exercice 5 (11 points) — sondage sur le port de l'uniforme

Sur 800 élèves du collège : 540 sont d'accord pour le port de l'uniforme, 180 ne sont pas d'accord, le reste n'a donné aucune réponse. On interroge un élève au hasard. **Rappel de cours** : dans une expérience équiprobable, $P(\text{événement}) = \frac{\text{nombre d'issues favorables}}{\text{nombre total d'issues}}$ ; deux événements contraires ont des probabilités qui somment à 1.

### Q1
> [!INDICATION]
> Combien d'élèves au total ont été interrogés ? Combien sont favorables à l'événement « être d'accord » ?

> [!INDICATION]
> Appliquer la formule des probabilités, simplifier la fraction et donner aussi la valeur décimale.

#### Solution

Les 800 élèves sont les issues possibles, équiprobables. La probabilité que l'élève soit d'accord vaut :

$$
\begin{aligned}
P(\text{« d'accord »}) &= \frac{540}{800}\\
&= \frac{27}{40}\\
&= 0{,}675
\end{aligned}
$$

$$\boxed{P(\text{« d'accord »}) = 0{,}675}$$

### Q2
> [!INDICATION]
> « Avis positif ou négatif » = quels élèves ? Combien sont-ils en tout ?

> [!INDICATION]
> Calculer $\frac{540 + 180}{800}$ et vérifier que l'on retrouve 0,9.

#### Solution

Les élèves donnant un avis positif ou négatif sont les 540 « d'accord » plus les 180 « pas d'accord », soit 720 élèves :

$$
\begin{aligned}
P(\text{« avis positif ou négatif »}) &= \frac{540 + 180}{800}\\
&= \frac{720}{800}\\
&= 0{,}9
\end{aligned}
$$

$$\boxed{P(\text{« avis positif ou négatif »}) = 0{,}9 \text{ : la valeur annoncée est justifiée.}}$$

### Q3
> [!INDICATION]
> Combien d'élèves n'ont donné aucune réponse (le « reste ») ?

> [!INDICATION]
> En déduire $P(\text{« sans avis »}) = \frac{\text{reste}}{800}$, ou utiliser l'événement contraire de la Q2 : $1 - 0{,}9$.

#### Solution

Le nombre d'élèves n'ayant donné aucune réponse est le reste :

$$
\begin{aligned}
800 - 540 - 180 &= 80
\end{aligned}
$$

Donc :

$$
\begin{aligned}
P(\text{« sans avis »}) &= \frac{80}{800}\\
&= \frac{1}{10}\\
&= 0{,}1
\end{aligned}
$$

$$\boxed{P(\text{« sans avis »}) = 0{,}1}$$

(Vérification : $1 - 0{,}9 = 0{,}1$.)

> [!METHODE]
> « Le reste » d'un sondage se calcule par soustraction ; la probabilité de l'événement contraire se retrouve par $1 - P$.

## Bilan

**Méthodes à retenir** :

- **Calcul numérique et QCM (exercice 1)** : image $f(a)$ = remplacer $x$ par $a$ ; volume du cube = $c^3$ ; fractions de même dénominateur ; isoler $x$ dans $ax + b = c$ ; moyenne = somme / effectif. Réponses : B, C, B, C, B.
- **Tableur et gestion (exercice 2)** : montant d'une ligne `=B*C` ; total HT = `=SOMME(...)` des montants ; TVA = (taux/100) × HT ; TTC = HT + TVA ; quantité totale = somme de la colonne des quantités ; revente = 1 400 × quantité totale ; bénéfice = revente − TTC ; objectif atteint si bénéfice ≥ 30 000 F. Données de la facture en image : méthode donnée, rien d'inventé (revue).
- **Programmation par blocs (exercice 3)** : dérouler le script et le bloc « Motif », tracer segment par segment sur le quadrillage ; figure 2 : « avancer de 40 pas » par segment avec les blocs d'orientation ; longueur totale = $4n$ cm pour $n$ segments (1 cm = 10 pas). Script et figures en images : méthode donnée (revue).
- **Géométrie (exercice 4)** : aire du triangle rectangle CDE = $\frac{10 \times 22}{2} = 110$ m² ; Thalès $\frac{CD}{CA} = \frac{DE}{AB}$ → AB = 55 m ; ABC rectangle en A, aire 687,5 m² ; parcelle 2 = 577,5 m² ≥ 550 m² (maison possible) ; Pythagore : $BC = \sqrt{3650} \approx 60$ m ; périmètre ≈ 140 m ; tarif A = droite par l'origine de pente 2 200, tarif B = pente 1 920 + forfait $f$ ; à 140 m : A = 308 000 F, B = 268 800 + $f$ (moins chère = droite la plus basse sur le graphique, image).
- **Probabilités (exercice 5)** : $P = \frac{\text{favorables}}{\text{total}}$ ; $\frac{540}{800} = 0{,}675$ ; $\frac{720}{800} = 0{,}9$ ; $\frac{80}{800} = 0{,}1 = 1 - 0{,}9$.

**Pré-requis à revoir** : calcul littéral et équations du premier degré ; tableur (produit de cellules, SOMME, pourcentage) ; théorème de Thalès et théorème de Pythagore ; aires et périmètres ; fonctions linéaire et affine (pente, ordonnée à l'origine, lecture graphique) ; probabilités sur une expérience équiprobable.

**Questions classiques transposables à d'autres sujets** : Q4 de l'exercice 1 (équation du premier degré) ; Q2 de l'exercice 2 (formule `=B*C`) ; Q3 de l'exercice 3 (conversion d'unités de longueur) ; Q2.1 de l'exercice 4 (Thalès) ; Q1 de la partie B de l'exercice 4 (Pythagore « direct ») ; Q3 de l'exercice 5 (probabilité de l'événement contraire).

**Limites** : la facture (exercice 2), le script, le bloc « Motif », la figure 2 et le quadrillage (exercice 3), le graphique des tarifs et le forfait livraison (exercice 4, partie B, Q3 à Q5) sont des images non OCRisées → méthode + réponses déductibles du texte ; aucune valeur lisible seulement sur une image n'a été inventée (voir la revue).
