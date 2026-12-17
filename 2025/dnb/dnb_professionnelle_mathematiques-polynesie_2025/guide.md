# DNB Professionnelle — Mathématiques — Polynésie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fa2c8e9a61ec8b62f971a618225ad143ba749f83#diff-63a9ce959c38fb17ef18373cc0e876888d20ebcd48ad322973040856164a5aee) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série professionnelle, session 2025 — sujet de Polynésie (code 25PROMATPO1) : durée 2 h 00, 100 points, 8 pages, deux annexes (pages 7/8 et 8/8) à rendre avec la copie. Calculatrice autorisée avec mode examen activé (ou sans mémoire « type collège »). Dans tout le sujet, F désigne le franc CFP. Consigne générale : si le travail n'est pas terminé, laisser une trace de la recherche, elle sera prise en compte dans la notation.

**Découpage et notions mobilisées** — cinq exercices indépendants, à traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — QCM (3 propositions, une seule exacte, 4 points par bonne réponse, sans justification) : image par une fonction affine, volume d'un cube, somme de deux fractions de même dénominateur, équation du premier degré, moyenne d'une série statistique ;
- **Exercice 2 (20 points)** — tableur et gestion d'une facture : produit quantité × prix unitaire, formule de cellule, total HT, TVA, total TTC, somme d'une plage, quantité totale, revente à 1 400 F l'unité, bénéfice ;
- **Exercice 3 (16 points)** — algorithmique par blocs (type Scratch) : avancer, s'orienter, répéter ; tracé sur quadrillage ; conversion pas → cm ;
- **Exercice 4 (33 points)** — géométrie du plan : aire d'un triangle rectangle, théorème de Thalès, théorème de Pythagore, périmètre, aires et seuils, deux tarifs de clôture (fonction linéaire et fonction affine) et lecture graphique ;
- **Exercice 5 (11 points)** — probabilités : expérience équiprobable (sondage auprès de 800 élèves), probabilité d'un événement, événement contraire.

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 24 minutes par exercice en moyenne. L'exercice 1 (QCM) se traite en quelques minutes et rapporte des points sûrs. Pour la partie A de l'exercice 4, repérer les deux angles droits sur la figure de la page 5. **Questions abordables à ne pas laisser passer** : tout l'exercice 1, tout l'exercice 5, les questions 1.1 à 2.4 de l'exercice 4 (partie A), les formules de l'exercice 2 (Q2 en particulier).

## Exercice 1 (20 points) — questionnaire à choix multiples

Pour chaque question, trois réponses sont proposées et une seule est exacte ; on recopie la lettre choisie, sans justifier.

**Rappel de cours**

- L'image de $a$ par une fonction $f$ est $f(a)$ (on remplace $x$ par $a$).
- Le volume d'un cube de côté $c$ vaut $c^3$.
- Deux fractions de même dénominateur s'additionnent en gardant le dénominateur.
- Pour résoudre $ax + b = c$ avec $a \ne 0$, on isole $x$ par des opérations identiques des deux côtés.
- La moyenne d'une série vaut la somme des valeurs divisée par l'effectif.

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
> En additionnant aussi les dénominateurs, on obtiendrait à tort $\frac{9}{10}$ (réponse A). La fraction $\frac{14}{25}$ (réponse C) est le produit des deux fractions.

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
> Pour résoudre $ax + b = c$ avec $a \ne 0$, soustraire $b$ aux deux membres, puis les diviser par $a$.
>
> Ici, soustraire $-5$ revient à ajouter 5. On vérifie la solution en remplaçant $x$ dans l'équation initiale ($8 \times 3 - 5 = 19$).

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

Une association achète des gâteaux à un commerçant (facture donnée dans le sujet, certaines données manquent) et les revend tous à 1 400 F l'unité. La colonne B donne le prix unitaire en F, la colonne C la quantité et la colonne D le montant de chaque ligne.

**Rappel de cours**

Dans le tableur, `*` indique une multiplication et `SOMME` additionne les valeurs d'une plage. Le total hors taxe (HT) est la somme des montants des quatre lignes. On y ajoute la TVA pour obtenir le total toutes taxes comprises (TTC). Le bénéfice est la différence entre la recette et les dépenses.

### Q1
> [!INDICATION]
> Dans la facture, quelles colonnes faut-il mobiliser pour le montant total d'une ligne ?

> [!INDICATION]
> Le montant total d'une ligne est le produit de quelles deux grandeurs ? Écrire le calcul pour la ligne des gâteaux à la banane.

#### Solution

La ligne 3 indique 22 gâteaux à la banane à 900 F l'unité. Le montant en D3 vaut donc

$$22 \times 900 = \boxed{19\,800\ \text{F}}$$

### Q2
> [!INDICATION]
> Le montant total d'une ligne est-il une somme ou un produit de la quantité et du prix unitaire ?

> [!INDICATION]
> Parmi `=B5*C5`, `=B5+C5` et `=C5+1 000`, quelle formule calcule un produit de deux cellules ?

#### Solution

Pour les gâteaux au chocolat, on multiplie le prix unitaire (B5) par la quantité (C5). La formule à saisir en D5 est **`=B5*C5`**.

### Q3.1
> [!INDICATION]
> Quel montant peut-on calculer immédiatement pour les gâteaux au chocolat ? Comment retrouver ensuite le montant des gâteaux au beurre à partir du total HT déjà indiqué ?

> [!INDICATION]
> Une fois le montant des 35 gâteaux au beurre connu, comment retrouver le prix d'un seul gâteau ? Compléter ensuite les deux lignes sous le total HT.

#### Solution

Pour les gâteaux au chocolat, on obtient en D5 le montant $1\,200 \times 28 = 33\,600$ F. Pour trouver le montant des gâteaux au beurre (D2), on retire du total HT les montants des gâteaux à la banane, à la vanille et au chocolat. On divise ensuite le résultat par 35 pour obtenir le prix d'un gâteau au beurre (B2).

$$
\begin{aligned}
\text{D2} &= 104\,900 - (19\,800 + 16\,500 + 33\,600)\\
&= 35\,000\ \text{F}\\
\text{B2} &= \frac{35\,000}{35}\\
&= 1\,000\ \text{F}
\end{aligned}
$$

On ajoute au total HT la TVA de 5 245 F (D8, calcul en Q3.2). Le total TTC en D9 vaut $104\,900 + 5\,245 = 110\,145$ F.

**Annexe 1 complétée** — les cinq valeurs à inscrire sont en gras.

$$
\begin{array}{c|lrrr}
 & \text{A} & \text{B} & \text{C} & \text{D}\\
1 & \text{Gâteau} & \text{Prix unitaire (F)} & \text{Quantité} & \text{Total (F)}\\
\hline
2 & \text{Au beurre} & \mathbf{1\,000} & 35 & \mathbf{35\,000}\\
3 & \text{À la banane} & 900 & 22 & 19\,800\\
4 & \text{À la vanille} & 1\,100 & 15 & 16\,500\\
5 & \text{Au chocolat} & 1\,200 & 28 & \mathbf{33\,600}\\
\hline
7 & & \text{Total HT} & & 104\,900\\
8 & & \text{TVA } (5\,\%) & & \mathbf{5\,245}\\
9 & & \text{Total TTC} & & \mathbf{110\,145}
\end{array}
$$

### Q3.2
> [!INDICATION]
> La TVA se calcule à partir de quel montant (HT ou TTC) ?

> [!INDICATION]
> Un taux de $t$ % s'écrit $\frac{t}{100}$ : écrire le produit donnant le montant de la TVA.

#### Solution

Le taux de TVA est de 5 % et le montant total HT est de 104 900 F. On calcule donc

$$
\begin{aligned}
\text{TVA} &= 104\,900 \times \frac{5}{100}\\
&= \boxed{5\,245\ \text{F}}
\end{aligned}
$$

> [!PIEGE]
> Ne pas calculer la TVA sur le montant TTC : la TVA s'applique au montant HT.

### Q4
> [!INDICATION]
> La quantité totale de gâteaux est la somme de quelles valeurs du tableau ?

> [!INDICATION]
> Quelle colonne du tableur contient les quantités ? Repérer les quatre cellules à additionner avec la fonction `SOMME`.

#### Solution

On additionne les quantités de la colonne C, de C2 à C5 (formule `=SOMME(C2:C5)`).

$$35 + 22 + 15 + 28 = \boxed{100\ \text{gâteaux}}$$

### Q5
> [!INDICATION]
> À quel prix unitaire chaque gâteau est-il revendu ?

> [!INDICATION]
> Le montant total de la revente est le prix unitaire multiplié par quelle quantité ?

#### Solution

Tous les gâteaux sont revendus à 1 400 F l'unité, donc :

$$1\,400 \times 100 = \boxed{140\,000\ \text{F}}$$

### Q6
> [!INDICATION]
> L'énoncé donne la formule du bénéfice : laquelle ?

> [!INDICATION]
> Remplacer la recette par le montant de la Q5 et le coût par le TTC de la Q3.1.

#### Solution

D'après la donnée de l'énoncé, bénéfice = montant total de la revente − montant total TTC de la facture :

$$140\,000 - 110\,145 = \boxed{29\,855\ \text{F}}$$

### Q7
> [!INDICATION]
> L'objectif de 30 000 F est atteint à quelle condition sur le bénéfice ?

> [!INDICATION]
> Comparer le bénéfice de la Q6 au nombre 30 000 F et conclure par « atteint » ou « non atteint ».

#### Solution

**Non, l'objectif n'est pas atteint.** Le bénéfice de 29 855 F est inférieur à 30 000 F. Il manque $30\,000 - 29\,855 = 145$ F.

## Exercice 3 (16 points) — programme de dessin

Heimana a conçu un programme constitué d'un script principal et d'un bloc « Motif ». **Rappel de cours** : dans un programme par blocs (type Scratch), si le stylo est en position d'écriture, « avancer de n pas » trace un segment de n pas dans la direction courante ; « s'orienter vers la droite / le haut / la gauche / le bas » change la direction courante ; un bloc « répéter » exécute plusieurs fois la même séquence.

### Q1
> [!INDICATION]
> Comment exécute-t-on un programme par blocs, instruction par instruction ?

> [!INDICATION]
> Combien de carreaux représentent 120 pas ? Relever la direction et la longueur de chaque déplacement avant la boucle, puis repérer la suite à répéter.

#### Solution

Sur l'annexe 1, un carreau représente 10 pas. Depuis la croix de départ, on monte de 12 carreaux, on va de 2 carreaux vers la droite, puis on descend de 4 carreaux. Le stylo est alors orienté vers la droite.

On trace **deux fois** la même suite de déplacements en carreaux, sans lever le stylo.

**3 à droite, 2 vers le bas, 3 à gauche, 2 vers le bas.**

Le bloc remet le stylo vers la droite à la fin de chaque tour. Voici la figure 1, graduée en carreaux à partir du départ.

```text
12  ┌───┐ · · ·
11  │ · │ · · ·
10  │ · │ · · ·
 9  │ · │ · · ·
 8  │ · └─────┐
 7  │ · · · · │
 6  │ · ┌─────┘
 5  │ · │ · · ·
 4  │ · └─────┐
 3  │ · · · · │
 2  │ · ┌─────┘
 1  │ · │ · · ·
 0  × · ● · · ·
    0 1 2 3 4 5
```

Le point d'arrivée (●) est deux carreaux à droite du départ (×).

> [!METHODE]
> Pour tracer une figure donnée par un programme : dérouler les répétitions et exécuter les instructions dans l'ordre, en notant la direction courante après chaque bloc d'orientation.

### Q2
> [!INDICATION]
> Chaque segment de la figure 2 fait 40 pas : quelle instruction fait avancer de 40 pas ?

> [!INDICATION]
> Avant chaque segment, quelle orientation choisir d'après la figure 2 ? Peut-on regrouper des motifs identiques dans un bloc « répéter » ?

#### Solution

La figure 2 comporte trois motifs identiques. Pour chacun, on monte, on avance vers la droite, on descend, puis on avance encore vers la droite. Chaque déplacement mesure 40 pas.

Dans les trois cases vides de l'annexe 1, on inscrit de haut en bas **3, 40 et 90**. On obtient la boucle suivante.

```text
répéter 3 fois
    s'orienter à 0°
    avancer de 40 pas
    s'orienter à 90°
    avancer de 40 pas
    s'orienter à 180°
    avancer de 40 pas
    s'orienter à 90°
    avancer de 40 pas
```

### Q3
> [!INDICATION]
> Si la figure 2 comporte $n$ segments de 40 pas, quelle est la longueur totale en pas ?

> [!INDICATION]
> Sachant que 1 cm = 10 pas, combien de centimètres représentent 40 pas ? En déduire la longueur totale en cm.

#### Solution

Chaque motif comporte 4 segments, y compris le dernier segment horizontal en bas. Les 3 répétitions donnent donc $3 \times 4 = 12$ segments de 40 pas.

$$12 \times 40 = 480\ \text{pas}$$

Comme 10 pas correspondent à 1 cm, la longueur totale de la figure 2 est

$$\frac{480}{10} = \boxed{48\ \text{cm}}$$

> [!PIEGE]
> Ne pas oublier la conversion : 40 pas ne valent pas 40 cm, mais $40/10 = 4$ cm.

## Exercice 4 (33 points) — Partie A : aires des deux parcelles

Données de l'énoncé : $DC = 10$ m, $AC = 25$ m, $DE = 22$ m, $(AB) \parallel (DE)$.

Le terrain est le triangle ABC, constitué des parcelles 1 et 2 ; la parcelle 1 est le triangle CDE (D appartient à [AC], E appartient à [BC]). D'après la figure, le triangle CDE est rectangle en D — cohérent avec l'aire 110 m² demandée en Q1.1, puisque $\frac{10 \times 22}{2} = 110$.

**Rappel de cours**

- L'aire d'un triangle rectangle vaut la moitié du produit des deux côtés de l'angle droit.
- D'après le théorème de Thalès, si $D \in [CA]$, $E \in [CB]$ et $(DE) \parallel (AB)$, alors $\frac{CD}{CA} = \frac{CE}{CB} = \frac{DE}{AB}$.
- L'aire d'un triangle quelconque vaut $\frac{\text{base} \times \text{hauteur}}{2}$.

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
> Quels points de la figure sont alignés sur la droite (CA) ? Et sur la droite (CB) ? Quelles droites sont parallèles ?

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
> Associer les côtés correspondants des deux triangles et garder le même ordre dans chaque rapport (petit triangle sur grand triangle). Le produit en croix donne $CD \times AB = CA \times DE$. Pour obtenir $AB$, on divise les deux membres par $CD$.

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

Teiki hésite entre deux clôtures : type A à 2 200 F le mètre avec livraison gratuite ; type B à 1 920 F le mètre avec un forfait livraison. Le graphique de l'annexe 2 représente le prix en F des deux types en fonction de la longueur en m.

**Rappel de cours**

- D'après le théorème de Pythagore, dans un triangle rectangle, le carré de la longueur de l'hypoténuse est égal à la somme des carrés des longueurs des deux autres côtés.
- Le périmètre est la somme des longueurs des côtés.
- Pour une longueur de $x$ mètres, le prix en F du type A est $p_A(x) = 2\,200x$ (fonction linéaire, droite passant par l'origine). Celui du type B est $p_B(x) = 1\,920x + f$ (fonction affine, ordonnée à l'origine $f$ = forfait).
- Pour une abscisse donnée, la droite la plus basse est la moins chère.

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
> Garder la valeur exacte de BC dans le calcul du périmètre et n'arrondir qu'à la fin. On obtient $55 + 25 + \sqrt{3650} \approx 140{,}4$ m, soit 140 m à l'unité.

### Q3
> [!INDICATION]
> Type A : livraison gratuite, donc prix nul pour 0 m : quelle droite cela décrit-il (origine, pente) ?

> [!INDICATION]
> Type B : forfait livraison, donc prix non nul pour 0 m : quelle est l'autre droite ? Quelle pente est la plus forte ?

#### Solution

Sur l'annexe 2, on inscrit **« type A » dans le cadre rouge**. La droite rouge passe par l'origine puisque la livraison est gratuite. Le prix augmente de 2 200 F par mètre.

On inscrit **« type B » dans le cadre bleu**. La droite bleue coupe l'axe des prix au-dessus de l'origine à cause du forfait de livraison. Le prix augmente de 1 920 F par mètre.

> [!METHODE]
> Pour distinguer deux droites de tarifs : repérer celle qui passe par l'origine (coût fixe nul) et comparer les pentes (prix au mètre).

### Q4
> [!INDICATION]
> Le forfait livraison est le prix du type B pour quelle longueur ?

> [!INDICATION]
> Repérer le point où la droite du type B coupe l'axe des ordonnées. Quelle valeur lit-on sur cet axe ?

#### Solution

Le forfait de livraison est le prix du type B pour une longueur nulle. À 0 m, la droite bleue coupe l'axe des prix à la première grande graduation au-dessus de 0. **Le forfait est de 20 000 F.**

### Q5
> [!INDICATION]
> Une fois l'axe des longueurs placé à l'horizontale, tracer la verticale passant par la graduation 140 m. Quelle droite rencontre-t-on en premier en montant ?

> [!INDICATION]
> Depuis les deux points d'intersection, tracer les horizontales jusqu'à l'axe des prix. Comparer les deux montants et laisser les traits de lecture apparents.

#### Solution

Sur l'annexe 2, on place l'axe des longueurs à l'horizontale. On trace la verticale passant par 140 m, puis les horizontales reliant ses points d'intersection avec les deux droites à l'axe des prix. On laisse les traits de lecture apparents, comme sur ce schéma sans échelle.

```text
 Prix (F)
        ↑
308 000 ├··············●  type A
        │              ┊
289 000 ├··············●  type B
        │              ┊
        ⋮              ⋮
      0 └──────────────┴────→ Longueur (m)
                      140
```

À 140 m, la droite bleue est sous la droite rouge. On lit environ 289 000 F pour le type B contre 308 000 F pour le type A. **La clôture de type B est la moins chère.**

Le calcul confirme la lecture pour le type A.

$$
\begin{aligned}
p_A(140) &= 2\,200 \times 140\\
&= 308\,000 \text{ F}
\end{aligned}
$$

Pour le type B, on ajoute le forfait de la Q4.

$$
\begin{aligned}
p_B(140) &= 1\,920 \times 140 + 20\,000\\
&= 288\,800 \text{ F}
\end{aligned}
$$

L'économie est de $308\,000 - 288\,800 = 19\,200$ F.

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
P(\text{d'accord}) &= \frac{540}{800}\\
&= \frac{27}{40}\\
&= 0{,}675
\end{aligned}
$$

$$\boxed{P(\text{d'accord}) = 0{,}675}$$

### Q2
> [!INDICATION]
> « Avis positif ou négatif » = quels élèves ? Combien sont-ils en tout ?

> [!INDICATION]
> Calculer $\frac{540 + 180}{800}$ et vérifier que l'on retrouve 0,9.

#### Solution

Les élèves donnant un avis positif ou négatif sont les 540 « d'accord » plus les 180 « pas d'accord », soit 720 élèves :

$$
\begin{aligned}
P(\text{avis positif ou négatif}) &= \frac{540 + 180}{800}\\
&= \frac{720}{800}\\
&= 0{,}9
\end{aligned}
$$

$$\boxed{P(\text{avis positif ou négatif}) = 0{,}9 \text{ : la valeur annoncée est justifiée.}}$$

### Q3
> [!INDICATION]
> Combien d'élèves n'ont donné aucune réponse (le « reste ») ?

> [!INDICATION]
> En déduire $P(\text{sans avis}) = \frac{\text{reste}}{800}$, ou utiliser l'événement contraire de la Q2 : $1 - 0{,}9$.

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
P(\text{sans avis}) &= \frac{80}{800}\\
&= \frac{1}{10}\\
&= 0{,}1
\end{aligned}
$$

$$\boxed{P(\text{sans avis}) = 0{,}1}$$

(Vérification : $1 - 0{,}9 = 0{,}1$.)

> [!METHODE]
> « Le reste » d'un sondage se calcule par soustraction ; la probabilité de l'événement contraire se retrouve par $1 - P$.

## Bilan

**Méthodes à retenir** :

- **Calcul numérique et QCM (exercice 1)** : image $f(a)$ = remplacer $x$ par $a$ ; volume du cube = $c^3$ ; fractions de même dénominateur ; isoler $x$ dans $ax + b = c$ ; moyenne = somme / effectif. Réponses : B, C, B, C, B.
- **Tableur et gestion (exercice 2)** — Multiplier le prix unitaire par la quantité (`=B5*C5`), puis vérifier le total HT avec `=SOMME(D2:D5)`. Ajouter les 5 % de TVA au total HT. Pour les 100 gâteaux (`=SOMME(C2:C5)`), on soustrait le coût TTC de 110 145 F à la recette de 140 000 F. Le bénéfice de 29 855 F est inférieur de 145 F à l'objectif.
- **Programmation par blocs (exercice 3)** — Pour la figure 1, dérouler le bloc « Motif » en comptant 10 pas par carreau. Pour la figure 2, répéter 3 fois les 4 déplacements de 40 pas, puis convertir les 480 pas en 48 cm.
- **Géométrie (exercice 4)** : aire du triangle rectangle CDE = $\frac{10 \times 22}{2} = 110$ m² ; Thalès $\frac{CD}{CA} = \frac{DE}{AB}$ → AB = 55 m ; ABC rectangle en A, aire 687,5 m² ; parcelle 2 = 577,5 m² ≥ 550 m² (maison possible) ; Pythagore : $BC = \sqrt{3650} \approx 60$ m ; périmètre ≈ 140 m. La droite rouge représente le type A et la bleue le type B (forfait de 20 000 F). Pour 140 m, le type B coûte 288 800 F contre 308 000 F pour le type A.
- **Probabilités (exercice 5)** : $P = \frac{\text{favorables}}{\text{total}}$ ; $\frac{540}{800} = 0{,}675$ ; $\frac{720}{800} = 0{,}9$ ; $\frac{80}{800} = 0{,}1 = 1 - 0{,}9$.

**Pré-requis à revoir** : calcul littéral et équations du premier degré ; tableur (produit de cellules, SOMME, pourcentage) ; théorème de Thalès et théorème de Pythagore ; aires et périmètres ; fonctions linéaire et affine (pente, ordonnée à l'origine, lecture graphique) ; probabilités sur une expérience équiprobable.

**Questions classiques transposables à d'autres sujets** : Q4 de l'exercice 1 (équation du premier degré) ; Q2 de l'exercice 2 (formule `=B5*C5`) ; Q3 de l'exercice 3 (conversion d'unités de longueur) ; Q2.1 de l'exercice 4 (Thalès) ; Q1 de la partie B de l'exercice 4 (Pythagore « direct ») ; Q3 de l'exercice 5 (probabilité de l'événement contraire).
