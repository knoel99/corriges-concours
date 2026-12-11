# DNB Professionnelle — Mathématiques — Polynésie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session 2025 — sujet de Polynésie (code 25PROMATPO1, durée 2 h 00, 100 points, 8 pages, deux annexes pages 7/8 et 8/8 à rendre avec la copie). L'usage de la calculatrice avec mode examen actif (ou sans mémoire « type collège ») est autorisé. Dans tout le sujet, le symbole F représente l'unité franc CFP. Les cinq exercices sont indépendants :

- **Exercice 1 (20 points)** — questionnaire à choix multiples (3 propositions, une seule exacte, 4 points par bonne réponse) : image par une fonction affine, volume d'un cube, addition de fractions de même dénominateur, équation du premier degré, moyenne d'une série statistique ;
- **Exercice 2 (20 points)** — tableur et facture : montant d'une ligne, formule de cellule, total HT, TVA et TTC, quantité totale, revente à 1 400 F l'unité, bénéfice ;
- **Exercice 3 (16 points)** — programme de dessin par blocs (type Scratch) : tracé d'une figure, programme à compléter, longueur totale convertie de pas en cm ;
- **Exercice 4 (33 points)** — géométrie du plan : aire d'un triangle rectangle, théorème de Thalès, théorème de Pythagore, périmètre, deux tarifs de clôture et lecture graphique ;
- **Exercice 5 (11 points)** — probabilités : sondage sur le port de l'uniforme dans un collège de 800 élèves.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs documents sont des images non lisibles (la facture de l'exercice 2, le script principal, le bloc « Motif », la figure 2 et le quadrillage de l'exercice 3, le graphique des deux tarifs de clôture de l'exercice 4 partie B, les annexes 1 et 2). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — questionnaire à choix multiples

Pour chaque question, trois réponses sont proposées et une seule est exacte ; on recopie la lettre choisie, sans justifier.

### Q1
#### Solution

L'image de 1 par la fonction $f$ est $f(1)$ :

$$
\begin{aligned}
f(1) &= 5 \times 1 + 3\\
&= 8
\end{aligned}
$$

$$\boxed{\text{Réponse B : } 8}$$

### Q2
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

### Q3
#### Solution

Les deux fractions ont le même dénominateur 5, on additionne les numérateurs :

$$
\begin{aligned}
\frac{7}{5} + \frac{2}{5} &= \frac{7 + 2}{5}\\
&= \frac{9}{5}
\end{aligned}
$$

$$\boxed{\text{Réponse B : } \frac{9}{5}}$$

### Q4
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

### Q5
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

Une association achète des gâteaux à un commerçant (facture donnée dans le sujet, certaines données manquent) et les revend à 1 400 F l'unité. D'après la question 2, la ligne 5 de la facture est celle des gâteaux à la banane, de quantité en cellule B5 et de prix unitaire en cellule C5.

**Limite de la source** : le tableau de la facture et l'annexe 1 sont des images non lisibles dans l'extraction textuelle ; les valeurs numériques n'y figurent pas. La méthode et les formules sont données ; aucune valeur d'image n'est inventée.

### Q1
#### Solution

Le montant total d'une ligne vaut quantité × prix unitaire. Pour les gâteaux à la banane (ligne 5) :

$$\text{montant total} = B5 \times C5$$

**Calcul** : montant total = (quantité de gâteaux à la banane) × (prix unitaire d'un gâteau à la banane), valeurs lues sur la facture (image — limite de la source, valeur non inventée).

### Q2
#### Solution

La cellule D5 doit contenir le montant total de la ligne 5, c'est-à-dire le produit de la quantité B5 par le prix unitaire C5 :

$$\boxed{=B5*C5}$$

### Q3.1
#### Solution

On complète le tableau de l'annexe 1 ligne par ligne : chaque cellule de la colonne « montant total » reçoit le produit de la quantité par le prix unitaire de la ligne (formule de la Q2 recopiée). Puis :

$$\text{total HT} = \text{somme des montants de toutes les lignes}$$

$$\text{montant TVA} = \text{taux de TVA} \times \text{total HT}$$

$$\text{total TTC} = \text{total HT} + \text{montant TVA}$$

En formules de tableur : `=SOMME(D5:D...)` pour le total HT (plage des cellules « montant »), puis TVA = taux × cellule du total HT, puis TTC = HT + TVA. (Plage exacte et taux lus sur la facture et l'annexe 1, images — limite de la source.)

### Q3.2
#### Solution

Si le taux de TVA indiqué sur la facture vaut $t$ (en %), le montant de la TVA se détaille ainsi :

$$\text{montant TVA} = \frac{t}{100} \times \text{montant total HT}$$

(le taux $t$ est lu sur la facture, image — limite de la source ; le calcul demandé est ce produit.)

### Q4
#### Solution

La quantité totale de gâteaux achetés est la somme des quantités de toutes les lignes (colonne B) :

$$Q_{\text{tot}} = \text{somme des quantités de la colonne B}$$

(en tableur : `=SOMME(B5:B...)` ; valeur numérique lue sur la facture, image — limite de la source.)

### Q5
#### Solution

Tous les gâteaux sont revendus à 1 400 F l'unité, donc :

$$\text{montant de la revente} = 1\,400 \times Q_{\text{tot}}$$

(en francs CFP ; $Q_{\text{tot}}$ est la quantité totale de la Q4 — valeur image, limite de la source.)

### Q6
#### Solution

D'après la donnée de l'énoncé, bénéfice = montant total de la revente − montant total TTC de la facture :

$$\text{bénéfice} = 1\,400 \times Q_{\text{tot}} - \text{TTC}$$

(valeur numérique dépendant des données de la facture, image — limite de la source.)

### Q7
#### Solution

L'objectif de 30 000 F est atteint si et seulement si :

$$\text{bénéfice} \geq 30\,000 \text{ F}$$

On compare le bénéfice calculé en Q6 à 30 000 F : si bénéfice ≥ 30 000 F, l'objectif est atteint ; sinon, il ne l'est pas. (Conclusion numérique à établir avec les valeurs de la facture, image — limite de la source.)

## Exercice 3 (16 points) — programme de dessin

Heimana a conçu un programme constitué d'un script principal et d'un bloc « Motif » (rappels : s'orienter vers la droite, le haut, la gauche, le bas).

**Limite de la source** : le script principal, le bloc « Motif », la figure 2 et le quadrillage de l'annexe 1 sont des images non lisibles dans l'extraction textuelle. La méthode est donnée pour chaque question ; les tracés et séquences exactes se lisent sur le sujet original.

### Q1
#### Solution

**Méthode** : exécuter le script principal instruction par instruction, en déroulant le bloc « Motif » ; à chaque instruction « avancer », tracer un segment sur le quadrillage de l'annexe 1 dans la direction courante (droite, haut, gauche ou bas, selon le dernier bloc d'orientation exécuté). La figure 1 est le tracé obtenu. (Tracé à reproduire sur l'annexe 1 ; script en image — limite de la source.)

### Q2
#### Solution

**Méthode** : pour obtenir la figure 2, chaque segment fait 40 pas : le programme complété enchaîne, pour chaque segment de la figure 2, un bloc d'orientation (s'orienter vers la droite / le haut / la gauche / le bas selon le dessin) suivi de « avancer de 40 pas », les motifs répétés pouvant être regroupés dans un bloc « répéter ». (Séquence exacte lue sur la figure 2, image — limite de la source.)

### Q3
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

## Exercice 4 (33 points) — Partie A : aires des deux parcelles

Données de l'énoncé : $DC = 10$ m, $AC = 25$ m, $DE = 22$ m, $(AB) \parallel (DE)$. Le terrain est le triangle ABC, constitué des parcelles 1 et 2 ; la parcelle 1 est le triangle CDE (D appartient à [AC], E appartient à [BC]). D'après la figure, le triangle CDE est rectangle en D — ce qui est cohérent avec l'aire 110 m² demandée en Q1.1, puisque $\frac{10 \times 22}{2} = 110$.

### Q1.1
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
#### Solution

Teiki a besoin de 90 m² pour planter ses arbres. Or :

$$110 > 90$$

**Oui, Teiki peut planter ses arbres sur la parcelle 1** (il reste $110 - 90 = 20$ m²).

### Q2.1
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

### Q2.2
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
#### Solution

Construire une maison exige au minimum 550 m². Or :

$$577{,}5 \geq 550$$

**Oui, Teiki peut construire sa maison sur la parcelle 2** (avec une marge de $577{,}5 - 550 = 27{,}5$ m²).

## Exercice 4 (33 points) — Partie B : la clôture du terrain

### Q1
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

### Q3
#### Solution

**Méthode** : le type A coûte $2\,200 \times$ longueur avec livraison gratuite, donc son prix est nul pour 0 m : sa représentation est **la droite passant par l'origine**, de pente 2 200. Le type B coûte $1\,920 \times$ longueur + forfait : sa représentation est **l'autre droite** (pente 1 920, ordonnée à l'origine = forfait). Sur le graphique de l'annexe 2, on écrit « type A » sur la droite passant par l'origine et « type B » sur l'autre droite.

### Q4
#### Solution

Le forfait livraison est le prix du type B pour une longueur nulle : c'est **l'ordonnée à l'origine de la droite du type B**, lue sur l'axe des ordonnées du graphique de l'annexe 2 (prolonger la droite (B) jusqu'à l'axe des ordonnées et y lire la valeur en F).

**Limite de la source** : la valeur numérique du forfait ne se lit que sur le graphique (image) ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q5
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

Sur 800 élèves du collège : 540 sont d'accord pour le port de l'uniforme, 180 ne sont pas d'accord, le reste n'a donné aucune réponse. On interroge un élève au hasard.

### Q1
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

## Bilan

- **Exercice 1 (QCM)** : $f(1) = 8$ (B) ; $V = 4^3 = 64$ cm³ (C) ; $\frac{7}{5} + \frac{2}{5} = \frac{9}{5}$ (B) ; $8x - 5 = 19 \Rightarrow x = 3$ (C) ; moyenne $\frac{84}{6} = 14$ (B).
- **Exercice 2 (tableur et facture)** : montant d'une ligne = `=B*C` (Q2 : `=B5*C5`) ; total HT = somme des montants ; TVA = taux × HT ; TTC = HT + TVA ; quantité totale = somme des quantités (colonne B) ; revente = 1 400 × quantité totale ; bénéfice = revente − TTC ; objectif de 30 000 F atteint si et seulement si bénéfice ≥ 30 000 F. Les valeurs numériques de la facture sont sur une image : méthode donnée, rien d'inventé (voir revue).
- **Exercice 3 (programme de dessin)** : figure 1 = exécution du script sur le quadrillage ; figure 2 : « avancer de 40 pas » par segment avec les blocs d'orientation ; longueur totale = $4n$ cm pour $n$ segments (1 cm = 10 pas). Script et figures en images : méthode donnée, rien d'inventé (voir revue).
- **Exercice 4 (géométrie)** : aire de CDE rectangle en D = $\frac{10 \times 22}{2} = 110$ m² ≥ 90 m² (oui) ; Thalès $\frac{CD}{CA} = \frac{DE}{AB}$ → AB = 55 m ; ABC rectangle en A, aire 687,5 m² ; parcelle 2 = 577,5 m² ≥ 550 m² (oui) ; Pythagore : $BC = \sqrt{55^2 + 25^2} = \sqrt{3650} \approx 60$ m ; périmètre ≈ 140 m ; tarifs : type A = droite passant par l'origine de pente 2 200, type B = pente 1 920 avec ordonnée à l'origine $f$ (forfait, lu sur le graphique) ; à 140 m : A = 308 000 F, B = 268 800 + $f$ F, la moins chère est la droite la plus basse sur le graphique (image).
- **Exercice 5 (probabilités)** : $P(\text{accord}) = \frac{540}{800} = 0{,}675$ ; $P(\text{avis positif ou négatif}) = \frac{720}{800} = 0{,}9$ ; $P(\text{sans avis}) = \frac{80}{800} = 0{,}1$.
- **Limites** : la facture (exercice 2), le script et les figures (exercice 3), le graphique des tarifs et le forfait livraison (exercice 4, partie B, Q3 à Q5) sont des images non OCRisées → méthode + réponses déductibles du texte ; aucune valeur lisible seulement sur une image n'a été inventée (revue).
