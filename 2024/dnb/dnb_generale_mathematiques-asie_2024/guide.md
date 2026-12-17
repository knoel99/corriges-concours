# DNB Générale — Mathématiques — Asie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/46ece8d736ea3f79c8a7e238bf5ae1200a946d23#diff-bb750d7fbc18043163fb2f3e05e0f2a60cbb26385330e19a4fa3497a503cc98d) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centre Asie (code 24GENMATAA1) : durée 2 h 00, 100 points, 8 pages, **cinq exercices indépendants** que le candidat peut traiter dans l'ordre de son choix (20 + 18 + 20 + 26 + 16 points). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice sans mémoire « type collège » l'est aussi) ; le dictionnaire est interdit. Toutes les réponses doivent être justifiées, sauf indication contraire — c'est le cas du QCM de l'exercice 1, des questions 6, 8 a et 8 b de l'exercice 4 et de tout l'exercice 5 (programmation).

**Thèmes et notions mobilisées**, exercice par exercice :

- **Exercice 1 (20 points, QCM, 5 questions)** : arithmétique (nombre premier), géométrie dans l'espace (patron et aire totale d'un cube), calcul littéral (identité remarquable $a^2 - b^2$), proportionnalité (format d'écran 16:9), statistiques (médiane d'une série de 5 valeurs) ;
- **Exercice 2 (18 points, 3 affirmations)** : géométrie dans le plan (théorème de Thalès et sa contraposée), probabilités (équiprobabilité, comparaison de deux probabilités), lecture de vues d'un assemblage de cubes ;
- **Exercice 3 (20 points, 5 questions)** : théorème de Pythagore, aire d'un triangle, cosinus dans le triangle rectangle, triangles isométriques, angle au centre et secteur circulaire, pavage d'un disque par trois secteurs identiques ;
- **Exercice 4 (26 points, 8 questions en deux parties)** : lecture d'un tableau de distances, calcul de coûts (part fixe + part proportionnelle), budget (consommation de carburant, péages), fonctions affine et constante, équation du premier degré, lecture graphique et comparaison de courbes ;
- **Exercice 5 (16 points, 4 questions)** : programmation par blocs avec un lutin (position initiale, tracé d'une figure, variantes de script, boucle et variable « côté »).

**Difficulté et gestion du temps** : 2 h pour 5 exercices et 25 questions, soit environ 4 à 5 minutes par question en moyenne. Commencer par l'exercice 1 (QCM rapide, 20 points sans justification) et par l'exercice 4 partie A (calculs directs) ; garder l'exercice 3 (géométrie) pour le milieu de l'épreuve, il rapporte 20 points bien balisés (Pythagore, puis angles, puis disque). L'exercice 5 se traite vite si l'on exécute les scripts posément. **Questions à ne pas manquer** : tout le QCM de l'exercice 1, l'affirmation n°3 de l'exercice 2 (probabilités), les questions 1 à 3 de l'exercice 3 (Pythagore, aire, 60°), les questions 1 à 4 de l'exercice 4 partie A.

## Exercice 1 (20 points) — questionnaire à choix multiple

**Rappel de cours.** Un entier naturel est premier s'il admet exactement deux diviseurs positifs distincts (1 et lui-même) ; pour savoir si un entier $n \geq 2$ est premier, il suffit de tester les diviseurs premiers inférieurs ou égaux à $\sqrt{n}$. Le patron d'un cube d'arête $a$ est formé de 6 carrés de côté $a$. L'identité remarquable $a^2 - b^2 = (a-b)(a+b)$ factorise une différence de deux carrés. Un ratio 16:9 signifie $\frac{\text{longueur}}{\text{largeur}} = \frac{16}{9}$. Pour une série de 5 valeurs, la médiane est la 3e valeur de la série ordonnée par ordre croissant.

### Q1
> [!INDICATION]
> Combien de diviseurs positifs distincts admet un nombre premier ? Quels nombres peut-on éliminer d'emblée ?

> [!INDICATION]
> Pour chaque entier $n$ restant, tester les diviseurs premiers jusqu'à $\sqrt{n}$ inclus.

#### Solution
Un nombre premier est un entier naturel supérieur ou égal à 2 qui admet exactement deux diviseurs positifs distincts (1 et lui-même).

- 1 n'est pas premier (un seul diviseur positif) ;
- $21 = 3 \times 7$ : non premier ;
- $54 = 2 \times 27$ : non premier ;
- 37 : non divisible par 2, ni par 3 ($3 + 7 = 10$), ni par 5 ; comme $\sqrt{37} < 7$, il suffit de tester 2, 3 et 5.

$$\boxed{37 \text{ est le seul nombre premier proposé}}$$

**Réponse C.**

> [!METHODE]
> Pour un entier $n \geq 2$, on cherche un diviseur premier inférieur ou égal à $\sqrt{n}$. S'il n'y en a aucun, $n$ est premier. En effet, si $n$ était le produit de deux entiers supérieurs à 1, l'un des deux au moins serait inférieur ou égal à $\sqrt{n}$ et aurait un diviseur premier.

### Q2
> [!INDICATION]
> De combien de faces (carrés) le patron d'un cube est-il formé ? Quelle est l'aire d'un carré de côté 5 cm ?

> [!INDICATION]
> Multiplier l'aire d'une face par 6.

#### Solution
Le patron d'un cube d'arête 5 cm est formé de 6 carrés de côté 5 cm. L'aire totale du patron est :

$$6 \times 5^2$$

$$= 6 \times 25$$

$$= \boxed{150 \text{ cm}^2}$$

**Réponse B.**

> [!PIEGE]
> Le volume du cube est de $5^3 = 125$ cm³. Pour le patron, 125 cm² correspond à cinq faces et 100 cm² à quatre faces. Il en faut six.

### Q3
> [!INDICATION]
> $4x^2 - 9$ est-il une différence de deux carrés ? Lesquels (attention aux coefficients) ?

> [!INDICATION]
> Appliquer $a^2 - b^2 = (a-b)(a+b)$ avec $a = 2x$ et $b = 3$, puis confronter aux quatre propositions.

#### Solution
$$4x^2 - 9 = (2x)^2 - 3^2$$

C'est une différence de deux carrés : $a^2 - b^2 = (a-b)(a+b)$ avec $a = 2x$ et $b = 3$, donc :

$$4x^2 - 9 = \boxed{(2x - 3)(2x + 3)}$$

**Réponse B.**

> [!PIEGE]
> La proposition A, $(4x-3)(4x+3)$, se développe en $16x^2 - 9$. Le carré à reconnaître est $4x^2 = (2x)^2$.
>
> La proposition C, $(2x-3)^2$, se développe en $4x^2 - 12x + 9$.

### Q4
> [!INDICATION]
> « Format 16:9 » signifie $\frac{\text{longueur}}{\text{largeur}} = \frac{16}{9}$. Exprimer la largeur en fonction de la longueur.

> [!INDICATION]
> Largeur = longueur $\times \frac{9}{16}$ ; calculer avec 110 cm et arrondir à l'unité pour comparer aux propositions.

#### Solution
Le format 16:9 signifie que le ratio longueur : largeur vaut 16 : 9 :

$$\frac{\text{longueur}}{\text{largeur}} = \frac{16}{9}$$

Pour une longueur de 110 cm, la largeur vaut :

$$\text{largeur} = 110 \times \frac{9}{16}$$

$$= \frac{990}{16}$$

$$= 61{,}875 \approx \boxed{62 \text{ cm}}$$

**Réponse A.**

> [!METHODE]
> Ratio $a:b$ signifie $\frac{\text{grandeur 1}}{\text{grandeur 2}} = \frac{a}{b}$ ; ici la largeur est la plus petite des deux dimensions, donc on multiplie la longueur par $\frac{9}{16} < 1$. Les propositions 103, 196 et 94 cm sont toutes supérieures ou proches de 110 cm, ce qui est incohérent avec un format 16:9 (la largeur doit être nettement plus petite que la longueur).

### Q5
> [!INDICATION]
> Commencer par ordonner les 5 valeurs par ordre croissant.

> [!INDICATION]
> La médiane d'une série de 5 valeurs est la 3e valeur de la série ordonnée. Attention aux virgules décimales pour ordonner.

#### Solution
Série ordonnée par ordre croissant : 3,4 ; 3,67 ; 4,1 ; 4,23 ; 4,5.

La série comporte 5 valeurs : la médiane est la 3e valeur de la série ordonnée.

$$\boxed{\text{médiane} = 4{,}1}$$

**Réponse B.**

> [!PIEGE]
> Ne pas confondre médiane et moyenne (la moyenne ici vaudrait $\frac{3{,}4 + 3{,}67 + 4{,}1 + 4{,}23 + 4{,}5}{5} = \frac{19{,}9}{5} = 3{,}98$, proposition D) ; ne pas prendre la valeur du milieu de la série **non ordonnée**.

## Exercice 2 (18 points) — affirmations

**Rappel de cours.** Théorème de Thalès (configuration « triangle » de sommet S, avec N sur [SO] et U sur [SD]) : si $(NU) \parallel (OD)$, alors $\frac{SN}{SO} = \frac{SU}{SD} = \frac{NU}{OD}$ ; réciproquement, si $\frac{SN}{SO} = \frac{SU}{SD}$, alors $(NU) \parallel (OD)$. En situation d'équiprobabilité (boules indiscernables au toucher, dé non truqué), la probabilité d'un événement vaut $\frac{\text{effectif favorable}}{\text{effectif total}}$. La vue de droite d'un assemblage de cubes s'obtient en regardant l'assemblage depuis la droite, dans une direction parallèle à la face avant.

Le sujet annonce quatre affirmations, mais la page 3 n'en présente que trois.

### Q1 (affirmation n°1)
> [!INDICATION]
> Comment obtient-on la vue de droite d'un assemblage de cubes ? Quelles faces deviennent visibles, et que devient chaque « colonne » de cubes vue de côté ?

> [!INDICATION]
> Comparer case par case le dessin proposé avec la vue de droite attendue : hauteur de chaque colonne = nombre maximal de cubes empilés à cette position.

#### Solution
L'affirmation est **fausse**. Vue de droite, la rangée avant montre deux carrés superposés, car le cube du haut reste visible. À l'arrière, on ne voit qu'un carré au sol. La vue forme donc un L de trois carrés, alors que le dessin proposé ne montre que deux carrés côte à côte.

### Q2 (affirmation n°2)
> [!INDICATION]
> Quels points sont alignés avec S sur chacun des deux côtés du triangle SOD ? Que signifierait le parallélisme de $(NU)$ et $(OD)$ pour les rapports de longueurs ?

> [!INDICATION]
> Que signifient les deux marques identiques sur $[SN]$ et $[NO]$ ? Calculer $\frac{SN}{SO}$ et $\frac{SU}{SD}$, puis les comparer.

#### Solution
Dans le triangle SOD, N appartient à $[SO]$ et U à $[SD]$. Le codage indique que $SN = ON = 6$ cm. Ainsi, $SO = 12$ cm et $SD = 5 + 6 = 11$ cm.

Si $(NU)$ et $(OD)$ étaient parallèles, le théorème de Thalès donnerait $\frac{SN}{SO} = \frac{SU}{SD}$. Or les deux rapports sont différents.

$$
\begin{aligned}
\frac{SN}{SO} &= \frac{6}{12} \\
&= \frac{1}{2} \\
\frac{SU}{SD} &= \frac{5}{11}
\end{aligned}
$$

Les droites $(NU)$ et $(OD)$ ne sont donc pas parallèles. L'affirmation est **fausse**.

> [!METHODE]
> Pour exclure un parallélisme, il suffit de montrer qu'une égalité imposée par le théorème de Thalès est fausse. C'est la contraposée du théorème.

### Q3 (affirmation n°3)
> [!INDICATION]
> Quelle est la probabilité de tirer une boule bleue dans une urne de 4 boules rouges et 6 boules bleues indiscernables ?

> [!INDICATION]
> Quelle est la probabilité d'obtenir un nombre pair avec un dé non truqué à 6 faces ? Comparer les deux nombres décimaux.

#### Solution
Urne : 4 boules rouges + 6 boules bleues = 10 boules, indiscernables au toucher donc équiprobables :

$$
\begin{aligned}
P(\text{boule bleue}) &= \frac{6}{10} \\
&= \frac{3}{5} \\
&= 0{,}6
\end{aligned}
$$

Dé non truqué à 6 faces : les issues « nombre pair » sont 2, 4 et 6 :

$$
\begin{aligned}
P(\text{nombre pair}) &= \frac{3}{6} \\
&= \frac{1}{2} \\
&= 0{,}5
\end{aligned}
$$

$$0{,}6 > 0{,}5$$

L'affirmation est **vraie**.

> [!PIEGE]
> Comparer seulement les effectifs favorables (6 contre 3) ferait oublier que les totaux diffèrent. On peut mettre les fractions au même dénominateur, car $\frac{3}{6} = \frac{5}{10}$, ou comparer les produits en croix puisque les dénominateurs sont positifs. Ici, $6 \times 6 > 3 \times 10$.

## Exercice 3 (20 points) — géométrie

**Rappel de cours.** Théorème de Pythagore : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. Aire d'un triangle = $\frac{\text{base} \times \text{hauteur}}{2}$. Dans un triangle rectangle, $\cos(\text{angle}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$, et $\cos 60° = \frac{1}{2}$. Deux triangles sont isométriques si deux côtés et l'angle compris sont respectivement égaux (critère côté-angle-côté). Un secteur de disque de rayon $R$ et d'angle au centre $\theta$ (en degrés) a pour aire $\frac{\theta}{360} \times \pi R^2$. Autour d'un point, la somme des angles vaut 360°.

### Q1
> [!INDICATION]
> Où est l'angle droit dans la figure ? Quel segment est l'hypoténuse du triangle concerné ?

> [!INDICATION]
> Appliquer le théorème de Pythagore pour exprimer $BC^2$ en fonction de $BG$ et $CG$, puis calculer avec $BG = 20$ et $CG = 10$. Que vaut $\sqrt{300}$ environ ?

#### Solution
Les droites (AB) et (CG) sont perpendiculaires et C appartient à (AB) : le triangle BCG est rectangle en C, d'hypoténuse [BG].

D'après le théorème de Pythagore :

$$BC^2 + CG^2 = BG^2$$

$$
\begin{aligned}
BC^2 &= BG^2 - CG^2 \\
&= 20^2 - 10^2 \\
&= 400 - 100 \\
&= 300
\end{aligned}
$$

$$BC = \sqrt{300} = 10\sqrt{3} \approx \boxed{17{,}3 \text{ cm}}$$

> [!METHODE]
> $10\sqrt{3} \approx 17{,}32$ : pour arrondir « à environ 17,3 cm », garder une décimale. Le triangle rectangle est BCG (pas BAG), car (AB) ⊥ (CG) et C ∈ (AB).

### Q2
> [!INDICATION]
> La base du triangle BAG est le segment [AB] : combien vaut AB (AC = CB) ? Quelle est la hauteur issue de G relative à cette base ?

> [!INDICATION]
> Aire = $\frac{AB \times CG}{2}$ ; remplacer $AB = 20\sqrt{3}$ et $CG = 10$, puis arrondir à l'unité.

#### Solution
Comme $AC = CB$, on a $AB = 2 \times BC = 20\sqrt{3}$ cm. La hauteur du triangle BAG relative à la base (AB) est $CG = 10$ cm, puisque (CG) est perpendiculaire à (AB).

$$\mathcal{A}_{BAG} = \frac{AB \times CG}{2}$$

$$= \frac{20\sqrt{3} \times 10}{2}$$

$$= 100\sqrt{3}$$

$$\mathcal{A}_{BAG} \approx \boxed{173 \text{ cm}^2} \ \text{(valeur arrondie à l'unité)}$$

> [!PIEGE]
> Ne pas prendre BG = 20 cm comme hauteur : la hauteur issue de G relative à (AB) est la distance de G à la droite (AB), c'est-à-dire CG (C est le pied de la perpendiculaire).

### Q3
> [!INDICATION]
> a. Dans le triangle BCG rectangle en C, exprimer $\cos(\widehat{CGB}) = \frac{CG}{BG}$. Quel angle bien connu a un cosinus égal à $\frac{1}{2}$ ?

> [!INDICATION]
> b. Montrer que les triangles ACG et BCG sont isométriques (quel critère ?) ; en déduire $\widehat{AGC}$, puis $\widehat{AGB} = \widehat{AGC} + \widehat{CGB}$.

#### Solution
a. Dans le triangle BCG rectangle en C, le cosinus de l'angle $\widehat{CGB}$ vaut le rapport du côté adjacent sur l'hypoténuse :

$$
\begin{aligned}
\cos(\widehat{CGB}) &= \frac{CG}{BG} \\
&= \frac{10}{20} \\
&= \frac{1}{2}
\end{aligned}
$$

$$\widehat{CGB} = \boxed{60°}$$

b. Les triangles ACG et BCG ont $AC = CB$, le côté $CG$ en commun et un angle droit en C : ils sont isométriques (critère côté-angle-côté), donc $\widehat{AGC} = \widehat{CGB} = 60°$. Les points A, C, B étant alignés avec C entre A et B, la demi-droite [GC) est intérieure à l'angle $\widehat{AGB}$ :

$$\widehat{AGB} = \widehat{AGC} + \widehat{CGB} = 60° + 60°$$

$$\widehat{AGB} = \boxed{120°}$$

> [!METHODE]
> Dans un triangle rectangle, $\cos 60° = \frac{1}{2}$, $\sin 60° = \frac{\sqrt{3}}{2}$, $\tan 60° = \sqrt{3}$ : reconnaître ces valeurs fait gagner du temps. Ici, le triangle BCG est « moitié de triangle équilatéral » (hypoténuse 20, petit côté 10), d'où directement $\widehat{CGB} = 60°$.

### Q4
> [!INDICATION]
> Quelle est la forme d'une pièce ? Repérer le centre de l'arc, le rayon et l'angle au centre.

> [!INDICATION]
> Que vaut $3 \times \widehat{AGB}$ ? Que peut-on reconstituer avec trois secteurs identiques de même centre et de même rayon ?

#### Solution
Dans le triangle ACG rectangle en C : $GA^2 = AC^2 + CG^2 = 300 + 100 = 400$, donc $GA = 20$ cm $= GB$. Chaque pièce est donc un secteur de centre G, de rayon 20 cm et d'angle au centre $\widehat{AGB} = 120°$.

En assemblant les trois pièces identiques autour du point G, les angles au centre s'ajoutent :

$$3 \times 120° = 360°$$

Les trois secteurs recouvrent exactement un disque complet de centre G et de rayon 20 cm : **les élèves ont raison**.

> [!METHODE]
> Pour qu'un nombre entier de secteurs identiques pavent un disque, il faut et il suffit que l'angle au centre divise 360°. Ici $360° / 120° = 3$ : les trois pièces suffisent, et les rayons [GA] et [GB] se recollent deux à deux.

### Q5
> [!INDICATION]
> Si les 3 pièces forment un disque complet, de quel rayon est ce disque ? Quelle est l'aire de ce disque ?

> [!INDICATION]
> Une seule pièce en est le tiers : calculer $\frac{1}{3} \times \pi \times 20^2$ et arrondir à l'unité.

#### Solution
Le disque complet de rayon 20 cm a pour aire :

$$\mathcal{A}_{\text{disque}} = \pi \times 20^2 = 400\pi \text{ cm}^2$$

Les trois pièces identiques en sont chacune le tiers :

$$\mathcal{A}_{\text{pièce}} = \frac{400\pi}{3} \approx 418{,}88$$

$$\mathcal{A}_{\text{pièce}} \approx \boxed{419 \text{ cm}^2} \ \text{(valeur arrondie à l'unité)}$$

> [!PIEGE]
> L'aire de la pièce est celle du **secteur** (la part de disque), pas celle du seul segment entre la corde [AB] et l'arc : c'est la question 4 qui justifie que la pièce est un secteur de 120° (sinon trois pièces ne pourraient pas former un disque complet).

## Exercice 4 (26 points) — location de voiture

**Rappel de cours.** Lecture d'un tableau à double entrée : le tableau ne donne chaque distance qu'une fois. Repérer la ville située le plus bas sur la diagonale, puis suivre sa ligne jusqu'à la colonne de l'autre ville. Coût d'une formule = part fixe + part proportionnelle au kilométrage. Volume de carburant consommé = distance $\times \frac{\text{consommation (L/100 km)}}{100}$ ; prix du carburant = volume $\times$ prix au litre. Une fonction affine $f(x) = ax + b$ a pour courbe une droite de pente $a$ et d'ordonnée à l'origine $b$ ; une fonction constante a une courbe horizontale. Sur un graphique de coûts, la courbe la plus basse est la moins chère ; les changements de formule la moins chère se lisent aux points de croisement des courbes.

D'après le tableau des distances, la distance entre Strasbourg et Marseille est de 803 km.

**Partie A — Voyage à Marseille (budget de 1 000 €)**

### Q1
> [!INDICATION]
> Lire la distance Strasbourg–Marseille dans le tableau (dernière ligne). L'aller-retour est le double de l'aller simple.

#### Solution
Le trajet aller-retour Strasbourg–Marseille représente :

$$2 \times 803 = \boxed{1606 \text{ km}}$$

### Q2
> [!INDICATION]
> Formule B = forfait de 300 € + 0,25 € par kilomètre. Calculer avec 1 606 km.

#### Solution
Avec la formule B (forfait de 300 € puis 0,25 € par kilomètre parcouru) :

$$300 + 0{,}25 \times 1606$$

$$= 300 + 401{,}50$$

$$= \boxed{701{,}50 \text{ euros}}$$

### Q3
> [!INDICATION]
> Calculer le coût des trois formules pour 1 606 km : A à 0,50 €/km ; B (question 2) ; C forfait de 900 €. Comparer.

#### Solution
Pour 1 606 km, les trois formules coûtent :

- formule A : $0{,}50 \times 1606 = 803{,}00$ € ;
- formule B : $701{,}50$ € ;
- formule C : $900{,}00$ € (forfait, kilométrage illimité).

**La formule B est la plus avantageuse avec un coût de 701,50 €.**

### Q4
> [!INDICATION]
> Coût total = location + gazole + péages. Volume de gazole = $1606 \times \frac{5{,}6}{100}$ L ; prix = volume $\times 1{,}87$ €/L.

> [!INDICATION]
> Ajouter les péages (115,80 €) et comparer le total au budget de 1 000 €.

#### Solution
Coût total du voyage, avec la formule la plus avantageuse (B) :

- location : 701,50 € ;
- gazole : la voiture consomme 5,6 L pour 100 km, donc pour 1 606 km :

$$\frac{1606 \times 5{,}6}{100} = 89{,}936 \text{ L}$$

$$89{,}936 \times 1{,}87 \approx 168{,}18 \text{ euros}$$

- péages : 115,80 €.

Total :

$$701{,}50 + 168{,}18 + 115{,}80$$

$$= \boxed{985{,}48 \text{ euros}}$$

Comme $985{,}48 \leq 1000$, **le budget de 1 000 € est suffisant** (il reste environ 14,52 €).

> [!PIEGE]
> Ne pas oublier un poste de dépense : le budget concerne le **voyage entier** (location + carburant + péages), pas seulement la location. Ne pas confondre consommation (5,6 L pour 100 km) et volume total : on multiplie 5,6 L par le nombre de centaines de kilomètres parcourues, soit $\frac{1606}{100}$.

**Partie B — Étude des formules**

### Q5
> [!INDICATION]
> Traduire chaque formule en fonction de $x$ : la formule A est proportionnelle à $x$ ; la formule B a une part fixe de 300 € puis 0,25 €/km ; la formule C est un forfait constant.

#### Solution
Soit $x$ le nombre de kilomètres parcourus. Le prix payé vaut :

- formule A :

$$f_A(x) = 0{,}50x$$

- formule B :

$$f_B(x) = 0{,}25x + 300$$

- formule C :

$$f_C(x) = 900$$

### Q6
> [!INDICATION]
> Quelle courbe passe par l'origine ? Laquelle coupe l'axe des ordonnées à 300 € ? Laquelle est horizontale ?

> [!INDICATION]
> Associer : pente 0,50 (la plus forte, droite passant par l'origine) → formule A ; pente 0,25 avec ordonnée à l'origine 300 → formule B ; constante 900 → formule C.

#### Solution
- **Courbe 1 — formule C**
- **Courbe 2 — formule B**
- **Courbe 3 — formule A**

### Q7
> [!INDICATION]
> Isoler $x$ dans $0{,}25x + 300 = 0{,}50x$.

> [!INDICATION]
> Interpréter : à cette distance, quelles formules coûtent pareil ? De quel côté de cette distance chacune est-elle la moins chère (jusqu'où ?) ?

#### Solution
$$0{,}25x + 300 = 0{,}50x$$

$$300 = 0{,}25x$$

$$x = \boxed{1200}$$

Interprétation : pour 1 200 km parcourus, les formules A et B coûtent la même somme (600 € chacune) ; en dessous de 1 200 km, la formule A est la moins chère ; au-delà, c'est la formule B (jusqu'à 2 400 km, où B rejoint C).

> [!METHODE]
> L'intersection de deux courbes de coût se calcule toujours en égalant les deux expressions (ici A = B) : c'est le point de croisement du graphique.

### Q8
> [!INDICATION]
> a. Calculer les trois coûts pour $x = 2500$ km (A : 0,50x ; B : 0,25x + 300 ; C : 900) et conclure.

> [!INDICATION]
> b. Choisir une distance située à gauche du point de croisement des courbes de A et B, puis vérifier que la courbe de A est aussi sous celle de C.

> [!INDICATION]
> c. Suivre de gauche à droite la courbe la plus basse et lire l'abscisse de chaque point où une autre courbe prend le relais.

#### Solution
a. Pour 2 500 km, **la formule C**.

b. Par exemple, **1 000 km**.

c. On suit sur le graphique la courbe la plus basse. La courbe 3 rejoint la courbe 2 à 1 200 km, puis la courbe 2 rejoint la courbe 1 à 2 400 km. Pour une distance $x$ inférieure à 2 600 km, la formule la moins chère dépend donc de l'intervalle.

- **formule A** pour $0 \leq x < 1200$ km
- **formule B** pour $1200 < x < 2400$ km
- **formule C** pour $2400 < x < 2600$ km

(À $x = 1200$, A et B coûtent pareil ; à $x = 2400$, B et C coûtent pareil.)

> [!PIEGE]
> Attention à l'intervalle : A et C se croisent aussi, en $x = 1800$ ($0{,}50x = 900$), mais à ce point B est encore moins chère que toutes les deux — le croisement A/C ne change pas la formule la moins chère. Ne pas oublier la borne 2 600 km de l'énoncé.

## Exercice 5 (16 points) — programmation par blocs

**Rappel de cours.** Au clic sur le drapeau vert, le script principal s'exécute de haut en bas. « aller à x: a y: b » place le lutin au point de coordonnées $(a\,;\,b)$ ; « avancer de n pas » le déplace de n pas dans sa direction courante (au départ, vers la droite) ; « tourner de a° » change sa direction de a° ; « répéter k fois {…} » exécute k fois les blocs contenus ; « mettre côté à v » initialise la variable « côté », « mettre côté à côté × 1,2 » multiplie sa valeur par 1,2 ; un bloc défini « motif » est un sous-programme exécuté à chaque appel. Échelle de l'énoncé : 1 cm pour 20 pas.

### Q1
> [!INDICATION]
> Quel est le premier bloc exécuté juste après le clic sur le drapeau vert ? Quelles coordonnées donne-t-il au lutin ?

#### Solution
Le lutin se place au point de coordonnées $\boxed{(-100\,;\,0)}$.

### Q2
> [!INDICATION]
> Exécuter le script pas à pas en notant chaque déplacement (« avancer de n pas ») et chaque changement de direction (« tourner de a° »), en partant de la position de la question 1 et de la direction initiale (vers la droite).

> [!INDICATION]
> Convertir en vraie grandeur : 20 pas = 1 cm. Tracer la figure obtenue.

#### Solution
Chaque déplacement de 80 pas correspond à $80 \div 20 = 4$ cm. Après les trois premiers déplacements et les trois rotations de 120° vers la gauche, le lutin retrouve son point de départ et sa direction initiale. La seconde boucle le fait tourner vers la droite.

On obtient **deux triangles équilatéraux de côté 4 cm** de part et d'autre d'un même segment horizontal. Le schéma indique la disposition des sommets, sans respecter l’échelle.

```text
      C
     / \
    /   \
   /     \
  /       \
 /         \
A-----------B
 \         /
  \       /
   \     /
    \   /
     \ /
      D
```

Pour construire la figure en vraie grandeur, tracer un segment horizontal $[AB]$ de 4 cm. Au compas, marquer les deux intersections des cercles de centres A et B et de rayon 4 cm, C au-dessus de $[AB]$ et D au-dessous. Relier chacun des points C et D à A et à B. Conserver le segment $[AB]$.

> [!METHODE]
> Pour exécuter un script sans erreur : maintenir à jour la position (x ; y) et la direction du lutin après chaque bloc, et dérouler les boucles « répéter » une à une.

### Q3
> [!INDICATION]
> Dans chacun des trois scripts, quelle instruction suit l'appel au bloc « Motif » ? Modifie-t-elle la position du lutin, la longueur du côté ou la direction du lutin ?

> [!INDICATION]
> Prévoir la figure tracée par chaque script (exécution pas à pas comme en question 2), puis associer chaque script à la figure (A, B, C) correspondante.

#### Solution
- **Script n° 1 — figure B**
- **Script n° 2 — figure A**
- **Script n° 3 — figure C**

> [!METHODE]
> Le motif se termine au point de départ, dans la direction initiale, stylo levé. Dans le script n° 1, le lutin avance de 100 pas sans tracer de trait entre les motifs. Dans le script n° 2, les côtés grandissent à chaque tour et le point de départ reste fixe. Dans le script n° 3, les rotations de 120° répartissent les six triangles autour d'un même sommet et forment un hexagone régulier.

### Q4
> [!INDICATION]
> a. Combien d'appels au bloc « Motif » y a-t-il dans un tour de la boucle du script n° 2 ? Combien de tours sont prévus ?

> [!INDICATION]
> b. Relever la valeur initiale de « côté » et appliquer la multiplication après chaque appel au bloc « Motif », y compris le dernier.

#### Solution
a. Le bloc « Motif » est exécuté **3 fois**.

b. Après chaque tracé, le script multiplie « côté » par 1,2.

$$
\begin{aligned}
80 \times 1{,}2 &= 96 \\
96 \times 1{,}2 &= 115{,}2 \\
115{,}2 \times 1{,}2 &= 138{,}24
\end{aligned}
$$

Le troisième motif est donc tracé avec un côté de 115,2 pas. La valeur finale de « côté » est **138,24**.

> [!METHODE]
> Pour suivre une variable dans une boucle, noter sa valeur avant chaque tracé puis après chaque mise à jour.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : un nombre premier a exactement deux diviseurs positifs, 1 et lui-même. On teste jusqu'à $\sqrt{n}$ ; patron d'un cube = 6 carrés ; $a^2 - b^2 = (a-b)(a+b)$ ; ratio 16:9 → largeur = longueur $\times \frac{9}{16}$ ; médiane de 5 valeurs = 3e valeur ordonnée.
- **Exercice 2** — La vue de droite forme un L. Les rapports $\frac{1}{2}$ et $\frac{5}{11}$ sont différents, ce qui exclut le parallélisme par le théorème de Thalès. Enfin, la probabilité de tirer une boule bleue (0,6) dépasse celle d'obtenir un nombre pair (0,5). Les réponses sont **faux, faux, vrai**.
- **Géométrie (exercice 3)** : repérer le triangle rectangle (ici BCG, rectangle en C) et appliquer Pythagore ($BC = \sqrt{BG^2 - CG^2} = \sqrt{300} \approx 17{,}3$ cm) ; aire d'un triangle = $\frac{\text{base} \times \text{hauteur}}{2}$ avec la bonne hauteur (ici CG) ; $\cos(\widehat{CGB}) = \frac{CG}{BG} = \frac{1}{2}$ donc $\widehat{CGB} = 60°$ ; égalité des triangles ACG et BCG donc $\widehat{AGB} = 120°$.
  Les trois secteurs de 120° pavent un disque ($3 \times 120° = 360°$) ; aire d'une pièce = $\frac{1}{3} \times \pi \times 20^2 = \frac{400\pi}{3} \approx 419$ cm².
- **Problème concret (exercice 4)** : lire un tableau de distances (Strasbourg–Marseille : 803 km, aller-retour 1 606 km) ; formules de coût $f_A(x) = 0{,}50x$, $f_B(x) = 0{,}25x + 300$, $f_C(x) = 900$ ; budget = location (B : 701,50 €) + gazole (89,936 L × 1,87 €/L ≈ 168,18 €) + péages (115,80 €) = 985,48 € ≤ 1 000 € ; équation A = B → $x = 1200$ ; B = C → $x = 2400$ ; moins chère : A avant 1 200 km, B entre 1 200 et 2 400 km, C au-delà (pour x < 2 600 km).
- **Programmation (exercice 5)** : exécution pas à pas d'un script (position, direction, boucles, variables, sous-programme « motif ») ; échelle 1 cm pour 20 pas.

**Pré-requis à revoir** : diviseurs et nombres premiers ; aires (carré, cube, triangle) ; calcul littéral et identités remarquables ; proportionnalité ; médiane ; théorème de Thalès ; probabilités ; Pythagore et cosinus ; isométrie de triangles ; secteur circulaire ; fonctions affine et constante, équations du premier degré, lecture graphique ; algorithmique par blocs (lutin).

**Questions classiques transposables à d'autres sujets** : QCM entier de l'exercice 1 (premier, patron de cube, $a^2-b^2$, ratio 16:9, médiane) ; comparaison de probabilités (affirmation n°3) ; contraposée du théorème de Thalès (affirmation n°2) ; Pythagore + aire + angles + secteur (exercice 3, très classique au DNB) ; formules de location, budget, croisements de courbes (exercice 4) ; exécution de script avec boucle et variable (exercice 5).
