# DNB Générale — Mathématiques — Métropole Antilles-Guyane 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/308c76de88f5fef6217ccb36668c77f9de859a9d#diff-f9524c2477aa7f55169f2c05c9a1d24f27d49a5a6b1ff3e2d5458f8faa9652d8) |

## Présentation du sujet

Les cinq exercices indépendants valent **20 points chacun**. Sur les **2 h** de l’épreuve, on peut réserver 10 minutes à la relecture et répartir le reste ainsi.

| Exercice | Notions | Temps conseillé |
|---|---|---:|
| 1 | Tableur et moyenne pondérée | 20 min |
| 2 | Aires, Pythagore et Thalès | 25 min |
| 3 | QCM de calcul et de géométrie | 15 min |
| 4 | Trigonométrie et Scratch | 25 min |
| 5 | Programmes de calcul, fonctions affines et équation | 25 min |

Les premières questions sur les ventes et les marches sont rapides. Garder du temps pour repérer les triangles emboîtés en Q10 et distinguer les deux coordonnées de l’intersection en Q25.

Les numéros en gras reprennent ceux du sujet. Seul le QCM dispense de justifier les réponses. Même en cas de blocage, laisser une trace de la recherche.

## Exercice 1 (20 points)

Le tableau de l’opticien associe les quantités vendues en 2022 aux prix des cinq modèles.

| Ligne du tableur | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|
| 1 — Modèle | 1 | 2 | 3 | 4 | 5 |
| 2 — Paires vendues | 1 200 | 950 | 875 | 250 | 300 |
| 3 — Prix unitaire en € | 75 | 100 | 110 | 140 | 160 |

**Rappel de cours.** L’étendue est la différence entre la plus grande et la plus petite valeur. Pour la moyenne pondérée, chaque prix compte autant de fois que l’indique son effectif.

### Q1

**1.** Étendue des prix

> [!INDICATION]
> Sur quelle ligne du tableur faut-il chercher les deux valeurs extrêmes ?

#### Solution

Les prix figurent à la ligne 3. On retranche le prix minimal du prix maximal.

$$160-75=85$$

**L’étendue est de 85 €.**

### Q2

**2. a.** Formule en G2

> [!INDICATION]
> Repérer les cellules du premier et du dernier modèle sur la ligne des quantités.

#### Solution

La plage `B2:F2` comprend les cinq cellules de B2 à F2, bornes incluses. On saisit en **G2** la formule `=SOMME(B2:F2)`.

> [!PIEGE]
> Inclure G2 dans la somme obligerait le tableur à utiliser le total pour calculer ce même total.

### Q3

**2. b.** Nombre de paires vendues

> [!INDICATION]
> Additionner les effectifs en comptant chaque colonne une fois.

#### Solution

On additionne les cinq quantités de la ligne 2.

$$1\,200+950+875+250+300=3\,575$$

L’opticien a vendu **3 575 paires** en 2022.

### Q4

**3. a.** Montant total des ventes

> [!INDICATION]
> Combien rapportent toutes les paires du premier modèle ? Reprendre ce calcul pour les autres colonnes.

#### Solution

On multiplie chaque effectif par le prix unitaire de la même colonne.

| Modèle | Calcul | Montant en € |
|---|---:|---:|
| 1 | $1\,200\times 75$ | 90 000 |
| 2 | $950\times 100$ | 95 000 |
| 3 | $875\times 110$ | 96 250 |
| 4 | $250\times 140$ | 35 000 |
| 5 | $300\times 160$ | 48 000 |

On additionne les montants en euros.

$$\begin{aligned}
M&=90\,000+95\,000+96\,250+35\,000+48\,000\\
&=364\,250.
\end{aligned}$$

La recette est de **364 250 €**.

### Q5

**3. b.** Prix moyen au centime près

> [!INDICATION]
> Si chaque paire était vendue au même prix, par quel nombre faudrait-il multiplier ce prix pour retrouver la recette ?

#### Solution

Le prix de 75 € intervient 1 200 fois, celui de 160 € seulement 300 fois. En divisant la recette par le nombre de paires, on trouve la moyenne pondérée en euros.

$$\begin{aligned}
\text{prix moyen}&=\frac{364\,250}{3\,575}\\
&\approx 101{,}8881.
\end{aligned}$$

Le troisième chiffre après la virgule est 8. On arrondit donc à **101,89 €**.

> [!PIEGE]
> Diviser la somme des cinq prix par cinq donnerait la moyenne des prix du catalogue. Ici, chaque paire vendue compte.

## Exercice 2 (20 points)

Le côté $[BE]$ appartient au rectangle $BCDE$ et au triangle $BAE$.

**Rappel de cours.** Dans un triangle rectangle, l’hypoténuse est opposée à l’angle droit. Le carré de sa longueur est la somme des carrés des longueurs des deux autres côtés.

### Q6

**1.** Aire du rectangle

> [!INDICATION]
> Repérer les deux côtés du rectangle qui partent de $B$.

#### Solution

On multiplie les longueurs des côtés consécutifs $[BC]$ et $[BE]$.

$$\begin{aligned}
\mathcal{A}_{BCDE}&=BC\times BE\\
&=4{,}2\times 7\,\mathrm{cm}^2\\
&=\boxed{29{,}4\,\mathrm{cm}^2}.
\end{aligned}$$

### Q7

**2. a.** Longueur $AE$

> [!INDICATION]
> Dans le triangle $BAE$, quel côté fait face à l’angle droit ?

> [!INDICATION]
> Écrire l’égalité de Pythagore puis isoler le carré de la longueur cherchée.

#### Solution

Le triangle $BAE$ est rectangle en $A$, d’hypoténuse $[BE]$. D’après le théorème de Pythagore,

$$BE^2=AB^2+AE^2.$$

Avec les longueurs en centimètres, on obtient

$$\begin{aligned}
AE^2&=BE^2-AB^2\\
&=7^2-4{,}2^2\\
&=49-17{,}64\\
&=31{,}36.
\end{aligned}$$

On prend la racine carrée positive, car on cherche une longueur.

$$\boxed{AE=5{,}6\,\mathrm{cm}}$$

> [!METHODE]
> Vérifier que le côté obtenu est plus court que l’hypoténuse de 7 cm.

### Q8

**2. b.** Aire du triangle $ABE$

> [!INDICATION]
> Si l’on prend $[AB]$ comme base, quel côté sert de hauteur ?

#### Solution

L’angle droit en $A$ permet de prendre $AE$ pour hauteur. L’aire vaut la moitié du produit de la base par la hauteur.

$$\begin{aligned}
\mathcal{A}_{ABE}&=\frac{AB\times AE}{2}\\
&=\frac{4{,}2\times 5{,}6}{2}\,\mathrm{cm}^2\\
&=\boxed{11{,}76\,\mathrm{cm}^2}.
\end{aligned}$$

### Q9

**3. a.** Parallélisme de $(ED)$ et $(HA)$

> [!INDICATION]
> Chercher une perpendiculaire commune en utilisant le rectangle et la construction de $H$.

#### Solution

Comme $BCDE$ est un rectangle, $(ED)$ est perpendiculaire à $(CD)$. Par construction, $(HA)$ est aussi perpendiculaire à $(CD)$.

Dans le plan, deux droites perpendiculaires à une même droite sont parallèles. Ainsi,

$$\boxed{(ED)\parallel(HA)}$$

### Q10

**3. b.** Longueur $AH$

> [!INDICATION]
> Partir de $F$ et suivre les demi-droites passant par $E$ et par $D$. Quels triangles retrouve-t-on ?

> [!INDICATION]
> Utiliser les parallèles de Q9. Sur le côté oblique, repérer la longueur totale du grand triangle.

#### Solution

Dans le triangle $FAH$, on a $E\in[FA]$ et $D\in[FH]$. Les droites $(ED)$ et $(AH)$ sont parallèles. On applique le théorème de Thalès en plaçant les longueurs du petit triangle $FED$ au numérateur.

$$\frac{FE}{FA}=\frac{ED}{AH}.$$

Le point $E$ est entre $F$ et $A$. On additionne donc les deux longueurs.

$$\begin{aligned}
FA&=FE+EA\\
&=(7+5{,}6)\,\mathrm{cm}\\
&=12{,}6\,\mathrm{cm}.
\end{aligned}$$

Le côté $[ED]$ mesure 4,2 cm, comme le côté opposé $[BC]$. Par produit en croix,

$$\begin{aligned}
FE\times AH&=FA\times ED\\
AH&=\frac{12{,}6\times 4{,}2}{7}\,\mathrm{cm}\\
&=\boxed{7{,}56\,\mathrm{cm}}.
\end{aligned}$$

> [!METHODE]
> On peut contrôler ce résultat avec l’aire de Q8. En la doublant puis en divisant par la base $BE$ de 7 cm, on obtient la hauteur de 3,36 cm au-dessus du rectangle. Les 4,2 cm du rectangle s’y ajoutent pour retrouver $AH$.

## Exercice 3 (20 points)

Pour le QCM, seuls le numéro et la réponse choisie sont demandés sur la copie.

**Rappel de cours.** Quand toutes les issues ont la même probabilité, on divise le nombre d’issues favorables par le nombre total d’issues.

### Q11

**1.** Nombre de filles dans la classe

> [!INDICATION]
> Écrire 60 % sous forme d’une fraction de dénominateur 100.

#### Solution

On calcule 60 % de l’effectif de 25 élèves.

$$\frac{60}{100}\times 25=15$$

**Réponse B — 15 filles.**

### Q12

**2.** Décomposition de 126 en facteurs premiers

> [!INDICATION]
> Chercher le plus petit diviseur premier, puis recommencer avec le quotient.

#### Solution

126 est pair. Son quotient par 2 vaut 63, qui est divisible par 3.

$$\begin{aligned}
126&=2\times 63\\
&=2\times 3\times 21\\
&=2\times 3\times 3\times 7\\
&=2\times 3^2\times 7.
\end{aligned}$$

Les facteurs 2, 3 et 7 sont premiers. **Réponse C** — $2\times 3^2\times 7$.

> [!PIEGE]
> Les trois propositions valent 126. Dans A, 9 est encore décomposable. Dans B, le signe $+$ sépare deux produits.

### Q13

**3.** Tirage d’un jeton rouge ou jaune

> [!INDICATION]
> Compter tous les jetons du sac, puis ceux des deux couleurs demandées.

#### Solution

Les jetons sont indiscernables au toucher et le tirage se fait au hasard. Chaque jeton a donc la même chance d’être tiré. Le sac contient

$$17+23+20=60\ \text{jetons}.$$

Les 17 rouges et les 23 jaunes donnent 40 issues favorables.

$$\frac{40}{60}=\frac{2}{3}$$

**Réponse A** — $\dfrac{2}{3}$.

### Q14

**4.** Image du segment $[DC]$ par la rotation de centre $O$

> [!INDICATION]
> Compter les passages d’un sommet au suivant pour aller de $A$ à $D$.

> [!INDICATION]
> Refaire le même déplacement, dans le même sens, à partir de chaque extrémité.

#### Solution

Dans l’octogone régulier, les huit angles au centre sont égaux.

$$\frac{360^\circ}{8}=45^\circ$$

Pour passer de $A$ à $D$ dans le sens inverse des aiguilles d’une montre, on parcourt trois intervalles, soit 135°. On applique cette même rotation aux deux extrémités.

| Départ | Un intervalle | Deux | Trois |
|---|---|---|---|
| D | E | F | G |
| C | D | E | F |

On relie les images des extrémités. **Réponse B** — $[GF]$.

### Q15

**5.** Volume du pavé droit

> [!INDICATION]
> Partir de l’aire de la base puis utiliser la hauteur. Comparer les unités des propositions.

#### Solution

Les trois dimensions sont en mètres.

$$\begin{aligned}
V&=\text{longueur}\times\text{largeur}\times\text{hauteur}\\
&=2\times 1{,}3\times 1{,}5\,\mathrm{m}^3\\
&=3{,}9\,\mathrm{m}^3.
\end{aligned}$$

Un mètre cube contient 1 000 litres. **Réponse B — 3 900 L.**

> [!PIEGE]
> Le nombre 2,6 correspond à l’aire de la base en mètres carrés.

## Exercice 4 (20 points)

L’escalier monte de 272 cm. Chaque marche a une hauteur de 17 cm et une profondeur de 27 cm.

**Rappel de cours.** Dans un triangle rectangle, la tangente d’un angle aigu est le rapport du côté opposé au côté adjacent, hors hypoténuse.

### Q16

**1. a.** Nombre de marches

> [!INDICATION]
> Combien de fois la hauteur d’une marche tient-elle dans la hauteur totale ?

#### Solution

Pour $n$ marches, la hauteur en centimètres vaut $17n$. Ainsi,

$$\begin{aligned}
17n&=272\\
n&=\frac{272}{17}\\
n&=16.
\end{aligned}$$

Il faut **16 marches**.

### Q17

**1. b.** Longueur $AB$

> [!INDICATION]
> Quelle dimension de la marche correspond à un déplacement horizontal ?

#### Solution

Même la dernière marche se termine par un segment horizontal jusqu’à $C$. On compte donc 16 profondeurs.

$$\begin{aligned}
AB&=16\times 27\,\mathrm{cm}\\
&=\boxed{432\,\mathrm{cm}}.
\end{aligned}$$

### Q18

**2. a.** Angle de montée au degré près

> [!INDICATION]
> Se placer en $A$. Quels côtés du triangle rectangle connaît-on ?

> [!INDICATION]
> Choisir le rapport trigonométrique qui n’utilise pas l’hypoténuse.

#### Solution

Le triangle $ABC$ est rectangle en $B$. Pour l’angle en $A$, le côté opposé est $[BC]$ et le côté adjacent est $[AB]$.

$$\begin{aligned}
\tan(\widehat{BAC})&=\frac{BC}{AB}\\
&=\frac{272}{432}.
\end{aligned}$$

La touche $\tan^{-1}$ de la calculatrice en mode degrés donne

$$\widehat{BAC}\approx 32{,}2^\circ.$$

L’angle mesure **32° au degré près**.

> [!METHODE]
> Diviser le numérateur et le dénominateur par 16 redonne le rapport $\frac{17}{27}$, soit la hauteur d’une marche divisée par sa profondeur.

### Q19

**2. b.** Confort de la montée

> [!INDICATION]
> Comparer la mesure de l’angle aux deux limites fixées dans le sujet.

#### Solution

L’angle d’environ 32,2° dépasse 25° et reste inférieur à 40°. **Oui, la montée est agréable** selon ce critère.

### Q20

**3.** Lignes 5, 6, 7 et 9 du script Scratch

> [!INDICATION]
> L’orientation 90° fait regarder le lutin vers la droite. Dans quelle direction part le premier trait depuis $A$ ?

> [!INDICATION]
> Suivre une seule marche. La ligne 8 effectue déjà un quart de tour à droite.

#### Solution

Le lutin tourne à gauche pour monter, puis reprend sa direction initiale à la ligne 8. Chaque centimètre vaut un pas. On trace donc la hauteur avant la profondeur, une fois par marche.

```text
5  répéter 16 fois
6      tourner à gauche de 90 degrés
7      avancer de 17 pas
9      avancer de 27 pas
```

> [!METHODE]
> Les deux quarts de tour en sens contraires ramènent le lutin à sa direction initiale. La boucle peut recommencer pour la marche suivante.

## Exercice 5 (20 points)

On traduit deux programmes de calcul en expressions littérales, puis on compare leurs résultats.

**Rappel de cours.** La représentation d’une fonction affine $x\mapsto ax+b$ est une droite. Son ordonnée à l’origine est $b$, l’image de zéro. Quand $x$ augmente de 1, l’image varie de $a$.

### Q21

**1. a.** Programme A avec $-3$

> [!INDICATION]
> Déterminer le signe du produit avant d’ajouter 5.

#### Solution

Le produit des deux nombres négatifs est positif.

$$\begin{aligned}
(-3)\times(-2)&=6\\
6+5&=11.
\end{aligned}$$

Le programme A donne **11**.

### Q22

**1. b.** Programme B avec $5{,}5$

> [!INDICATION]
> Utiliser le résultat de la soustraction pour la multiplication suivante.

#### Solution

On soustrait 5, on multiplie par 3 puis on ajoute 11.

$$\begin{aligned}
5{,}5-5&=0{,}5\\
0{,}5\times 3&=1{,}5\\
1{,}5+11&=12{,}5.
\end{aligned}$$

Le programme B donne **12,5**.

### Q23

**2.** Programme B avec $x$

> [!INDICATION]
> Reprendre Q22 avec une lettre. Mettre entre parenthèses tout ce qu’il faut multiplier par 3.

#### Solution

On triple la différence $x-5$, puis on ajoute 11. La distributivité donne

$$\begin{aligned}
3(x-5)+11&=3\times x-3\times 5+11\\
&=3x-15+11\\
&=\boxed{3x-4}.
\end{aligned}$$

> [!PIEGE]
> Dans le triple de la différence, le facteur 3 multiplie aussi le 5. Écrire $3x-5$ à cette étape changerait le programme.

### Q24

**3. a.** Fonctions et droites

> [!INDICATION]
> Choisir une abscisse facile à lire sur les deux droites. Que vaut-elle sur l’axe vertical ?

#### Solution

Le programme A définit la fonction $f(x)=-2x+5$ et le programme B la fonction $g(x)=3x-4$. Calculons les images de zéro.

$$\begin{aligned}
f(0)&=-2\times 0+5\\
&=5\\
g(0)&=3\times 0-4\\
&=-4.
\end{aligned}$$

- La droite qui coupe l’axe des ordonnées en 5 est $(D_2)$. **Elle représente $f$.**
- Celle qui coupe cet axe en $-4$ est $(D_1)$. **Elle représente $g$.**

> [!METHODE]
> Vérifier le sens de variation. Quand l’abscisse augmente de 1, l’image par $f$ diminue de 2 et celle par $g$ augmente de 3.

### Q25

**3. b.** Lecture graphique du nombre qui a la même image par les deux fonctions

> [!INDICATION]
> Repérer le croisement des droites. Sur quel axe lit-on le nombre fourni au programme ?

#### Solution

Les images coïncident à l’intersection des droites. En descendant verticalement vers l’axe des abscisses, on arrive environ deux dixièmes d’unité à gauche de 2. On lit donc **environ 1,8**.

> [!PIEGE]
> En lisant sur l’axe vertical, on trouve environ 1,4. C’est l’image commune, donc le résultat affiché.

### Q26

**4.** Nombre pour lequel les deux programmes donnent le même résultat

> [!INDICATION]
> Traduire l’égalité des résultats par une équation.

> [!INDICATION]
> Regrouper les termes en $x$ d’un côté en ajoutant le même terme aux deux membres.

#### Solution

On cherche $x$ tel que $f(x)=g(x)$. On ajoute $2x$ à chaque membre, puis 4.

$$\begin{aligned}
-2x+5&=3x-4\\
5&=5x-4\\
9&=5x.
\end{aligned}$$

On divise les deux membres par 5.

$$\begin{aligned}
x&=\frac{9}{5}\\
&=1{,}8.
\end{aligned}$$

Le nombre cherché est **exactement 1,8**. Les deux programmes donnent bien la même image.

$$\begin{aligned}
f(1{,}8)&=-2\times 1{,}8+5\\
&=1{,}4\\
g(1{,}8)&=3(1{,}8-5)+11\\
&=1{,}4.
\end{aligned}$$

## Bilan

- **Statistiques.** Pour choisir le diviseur d’une moyenne, identifier ce que l’on compte. Ici, chaque paire vendue contribue à la recette.
- **Géométrie.** Repérer l’hypoténuse avant d’utiliser Pythagore. Pour Thalès, partir du sommet commun et garder le même ordre dans les rapports.
- **QCM.** Contrôler la forme et l’unité demandées avant de choisir.
- **Scratch.** Simuler un passage de la boucle et vérifier la position et la direction finales du lutin.
- **Fonctions.** Pour comparer deux tarifs ou deux programmes, lire l’abscisse de l’intersection, résoudre l’équation puis tester la valeur trouvée.
