# DNB Générale — Mathématiques — Asie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centre Asie (code 24GENMATAA1) : durée 2 h 00, 100 points, 8 pages, **cinq exercices indépendants** que le candidat peut traiter dans l'ordre de son choix (20 + 18 + 20 + 26 + 16 points). L'usage de la calculatrice avec le mode examen activé est autorisé (la calculatrice « type collège » l'est aussi) ; le dictionnaire est interdit. Toutes les réponses doivent être justifiées, sauf indication contraire — c'est le cas de tout le QCM de l'exercice 1 et de tout l'exercice 5 (programmation).

**Thèmes et notions mobilisées**, exercice par exercice :

- **Exercice 1 (20 points, QCM, 5 questions)** : arithmétique (nombre premier), géométrie dans l'espace (patron et aire totale d'un cube), calcul littéral (identité remarquable $a^2 - b^2$), proportionnalité (format d'écran 16:9), statistiques (médiane d'une série de 5 valeurs) ;
- **Exercice 2 (18 points, 3 affirmations lisibles)** : géométrie dans le plan (théorème de Thalès et sa réciproque), probabilités (équiprobabilité, comparaison de deux probabilités), lecture de vues d'un assemblage de cubes ;
- **Exercice 3 (20 points, 5 questions)** : théorème de Pythagore, aire d'un triangle, cosinus dans le triangle rectangle, triangles isométriques, angle au centre et secteur circulaire, pavage d'un disque par trois secteurs identiques ;
- **Exercice 4 (26 points, 8 questions en deux parties)** : lecture d'un tableau de distances, calcul de coûts (part fixe + part proportionnelle), budget (consommation de carburant, péages), fonctions affine et constante, équation du premier degré, lecture graphique et comparaison de courbes ;
- **Exercice 5 (16 points, 4 questions)** : programmation par blocs avec un lutin (position initiale, tracé d'une figure, variantes de script, boucle et variable « côté »).

**Difficulté et gestion du temps** : 2 h pour 5 exercices et 25 questions, soit environ 4 à 5 minutes par question en moyenne. Commencer par l'exercice 1 (QCM rapide, 20 points sans justification) et par l'exercice 4 partie A (calculs directs) ; garder l'exercice 3 (géométrie) pour le milieu de l'épreuve, il rapporte 20 points bien balisés (Pythagore, puis angles, puis disque). L'exercice 5 se traite vite si l'on exécute les scripts posément. **Questions à ne pas manquer** : tout le QCM de l'exercice 1, l'affirmation n°3 de l'exercice 2 (probabilités), les questions 1 à 3 de l'exercice 3 (Pythagore, aire, 60°), les questions 1 à 4 de l'exercice 4 partie A.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (les dessins de l'exercice 2 — assemblage de cubes, vue de droite proposée, schéma de l'affirmation n°2 —, le graphique de la question 6 de l'exercice 4, et l'ensemble des scripts, blocs, rappels et figures de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (voir la revue). L'énoncé de l'exercice 2 annonce quatre affirmations ; l'extraction textuelle n'en contient que trois.

## Exercice 1 (20 points) — questionnaire à choix multiple

**Rappel de cours.** Un entier naturel est premier s'il admet exactement deux diviseurs positifs distincts (1 et lui-même) ; pour savoir si $n$ est premier, il suffit de tester les diviseurs premiers inférieurs ou égaux à $\sqrt{n}$. Le patron d'un cube d'arête $a$ est formé de 6 carrés de côté $a$. L'identité remarquable $a^2 - b^2 = (a-b)(a+b)$ factorise une différence de deux carrés. Un ratio 16:9 signifie $\frac{\text{longueur}}{\text{largeur}} = \frac{16}{9}$. Pour une série de 5 valeurs, la médiane est la 3e valeur de la série ordonnée par ordre croissant.

### Q1
> [!INDICATION]
> Combien de diviseurs positifs distincts admet un nombre premier ? Lequel des quatre nombres proposés en a moins (ou plus) ?

> [!INDICATION]
> Pour chaque candidat restant, tester la divisibilité par 2, 3, 5 — cela suffit car $\sqrt{37} < 7$.

#### Solution
Un nombre premier est un entier naturel supérieur ou égal à 2 qui admet exactement deux diviseurs positifs distincts (1 et lui-même).

- 1 n'est pas premier (un seul diviseur positif) ;
- $21 = 3 \times 7$ : non premier ;
- $54 = 2 \times 27$ : non premier ;
- 37 : non divisible par 2, ni par 3 ($3 + 7 = 10$), ni par 5 ; comme $\sqrt{37} < 7$, il suffit de tester 2, 3 et 5.

$$\boxed{37 \text{ est le seul nombre premier proposé}}$$

**Réponse C.**

> [!METHODE]
> Pour tester si $n$ est premier : chercher un diviseur premier de $n$ inférieur ou égal à $\sqrt{n}$ ; s'il n'y en a pas, $n$ est premier. Ne jamais oublier que 1 n'est pas premier.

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
> 125 cm² (proposition A) est le **volume** du cube ($5^3$), pas l'aire du patron : ne pas confondre aire et volume. 100 cm² oublierait une face.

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
> La proposition A, $(4x-3)(4x+3)$, développerait en $16x^2 - 9$ : c'est $4x^2$ qu'il faut écrire comme un carré, soit $(2x)^2$, pas $(4x)^2$. La proposition C, $(2x-3)^2$, développerait en $4x^2 - 12x + 9$.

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

**Rappel de cours.** Théorème de Thalès (configuration « triangle » de sommet S, avec N sur [SO] et U sur [SD]) : si $(NU) \parallel (OD)$, alors $\frac{SN}{SO} = \frac{SU}{SD} = \frac{NU}{OD}$ ; réciproquement, si $\frac{SN}{SO} = \frac{SU}{SD}$, alors $(NU) \parallel (OD)$. En situation d'équiprobabilité (boules indiscernables au toucher, dé non truqué), la probabilité d'un événement vaut $\frac{\text{effectif favorable}}{\text{effectif total}}$. La vue de droite d'un assemblage de cubes s'obtient en regardant l'assemblage depuis la droite, perpendiculairement à la face avant.

L'énoncé annonce quatre affirmations ; l'extraction textuelle du sujet n'en contient que trois (affirmations n°1 à n°3 ci-dessous). Si une quatrième affirmation figure sur le sujet original, elle n'est pas lisible dans le texte extrait (limite signalée dans la revue).

### Q1 (affirmation n°1)
> [!INDICATION]
> Comment obtient-on la vue de droite d'un assemblage de cubes ? Quelles faces deviennent visibles, et que devient chaque « colonne » de cubes vue de côté ?

> [!INDICATION]
> Comparer case par case le dessin proposé avec la vue de droite attendue : hauteur de chaque colonne = nombre maximal de cubes empilés à cette position.

#### Solution
**Limite de la source** : l'assemblage de quatre cubes en perspective cavalière et le dessin proposé comme « vue de droite » sont des images non lisibles dans l'extraction textuelle ; le verdict (affirmation vraie ou fausse) ne se déduit pas du texte seul et n'est pas inventé ici.

**Méthode** : la vue de droite s'obtient en regardant l'assemblage depuis la droite, perpendiculairement à la « face avant » indiquée sur le dessin. Chaque position vue de droite donne une colonne de carrés dont la hauteur est le nombre maximal de cubes empilés à cette position. On compare le dessin proposé case par case avec cette vue de droite attendue : l'affirmation est vraie si et seulement si les carrés coïncident exactement (mêmes positions, mêmes hauteurs).

### Q2 (affirmation n°2)
> [!INDICATION]
> Sur le schéma, quels points sont alignés avec S de chaque côté ? La réciproque de Thalès ramène le parallélisme de (NU) et (OD) à une égalité de deux rapports : lesquels ?

> [!INDICATION]
> Calculer $\frac{SU}{SD}$ à partir de $SU = 5$ cm et $UD = 6$ cm ($SD = SU + UD = 11$ cm), puis comparer à $\frac{SN}{SO}$ avec $ON = 6$ cm.

#### Solution
Données lisibles dans le texte : $ON = 6$ cm, $SU = 5$ cm, $UD = 6$ cm. La position des points S, N, U, E, O, D sur le schéma est une image non lisible.

**Méthode** : dans la configuration de Thalès de sommet S (points S, N, O alignés d'une part, S, U, D alignés d'autre part), la réciproque du théorème de Thalès s'écrit :

$$(NU) \parallel (OD) \iff \frac{SN}{SO} = \frac{SU}{SD}$$

On calcule d'abord, d'après le texte :

$$SD = SU + UD = 5 + 6 = 11 \text{ cm}$$

$$\frac{SU}{SD} = \frac{5}{11}$$

La comparaison de $\frac{SN}{SO}$ (avec $SO = SN + ON = SN + 6$) à $\frac{5}{11}$ décide du parallélisme : si $\frac{SN}{SN + 6} = \frac{5}{11}$, alors $(NU) \parallel (OD)$ et l'affirmation est vraie ; sinon les deux droites sont sécantes et l'affirmation est fausse. Si le schéma montre les droites $(NU)$ et $(OD)$ sécantes, l'affirmation est fausse.

**Limite de la source** : la longueur $SN$ figure sur l'image du schéma, non lisible dans l'extraction textuelle ; le verdict définitif se lit sur le sujet original (limite signalée dans la revue).

> [!METHODE]
> Dès qu'une figure comporte deux droites sécantes en S portant des points alignés de part et d'autre (S, N, O et S, U, D), penser Thalès — et réciproquement pour démontrer un parallélisme : on montre l'égalité des rapports, pas l'inverse.

### Q3 (affirmation n°3)
> [!INDICATION]
> Quelle est la probabilité de tirer une boule bleue dans une urne de 4 boules rouges et 6 boules bleues indiscernables ?

> [!INDICATION]
> Quelle est la probabilité d'obtenir un nombre pair avec un dé non truqué à 6 faces ? Comparer les deux nombres décimaux.

#### Solution
Urne : 4 boules rouges + 6 boules bleues = 10 boules, indiscernables au toucher donc équiprobables :

$$P(\text{« boule bleue »}) = \frac{6}{10} = \frac{3}{5} = 0{,}6$$

Dé non truqué à 6 faces : les issues « nombre pair » sont 2, 4 et 6 :

$$P(\text{« nombre pair »}) = \frac{3}{6} = \frac{1}{2} = 0{,}5$$

$$0{,}6 > 0{,}5$$

L'affirmation est **vraie**.

> [!PIEGE]
> Ne pas comparer $\frac{6}{10}$ à $\frac{3}{6}$ « en croix » sans rapporter au même dénominateur : $\frac{3}{6} = \frac{5}{10}$, et $\frac{6}{10} > \frac{5}{10}$. Comparer les effectifs (6 contre 3) sans rapporter aux totaux (10 et 6) serait l'erreur classique.

## Exercice 3 (20 points) — géométrie

**Rappel de cours.** Théorème de Pythagore : dans un triangle rectangle, le carré de l'hypoténuse égale la somme des carrés des deux autres côtés. Aire d'un triangle = $\frac{\text{base} \times \text{hauteur}}{2}$. Dans un triangle rectangle, $\cos(\text{angle}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$, et $\cos 60° = \frac{1}{2}$. Deux triangles sont isométriques si deux côtés et l'angle compris sont respectivement égaux (critère SAS). Un secteur de disque de rayon $R$ et d'angle au centre $\theta$ (en degrés) a pour aire $\frac{\theta}{360} \times \pi R^2$. Autour d'un point, la somme des angles vaut 360°.

### Q1
> [!INDICATION]
> Où est l'angle droit dans la figure ? Quel segment est l'hypoténuse du triangle concerné ?

> [!INDICATION]
> Appliquer le théorème de Pythagore pour exprimer $BC^2$ en fonction de $BG$ et $CG$, puis calculer avec $BG = 20$ et $CG = 10$. Que vaut $\sqrt{300}$ environ ?

#### Solution
Les droites (AB) et (CG) sont perpendiculaires et C appartient à (AB) : le triangle BCG est rectangle en C, d'hypoténuse [BG].

D'après le théorème de Pythagore :

$$BC^2 + CG^2 = BG^2$$

$$BC^2 = BG^2 - CG^2 = 20^2 - 10^2 = 400 - 100$$

$$BC^2 = 300$$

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

$$\cos(\widehat{CGB}) = \frac{CG}{BG} = \frac{10}{20} = \frac{1}{2}$$

$$\widehat{CGB} = \boxed{60°}$$

b. Les triangles ACG et BCG ont $AC = CB$, le côté $CG$ en commun et un angle droit en C : ils sont isométriques (critère SAS), donc $\widehat{AGC} = \widehat{CGB} = 60°$. Les points A, C, B étant alignés avec C entre A et B, la demi-droite [GC) est intérieure à l'angle $\widehat{AGB}$ :

$$\widehat{AGB} = \widehat{AGC} + \widehat{CGB} = 60° + 60°$$

$$\widehat{AGB} = \boxed{120°}$$

> [!METHODE]
> Dans un triangle rectangle, $\cos 60° = \frac{1}{2}$, $\sin 60° = \frac{\sqrt{3}}{2}$, $\tan 60° = \sqrt{3}$ : reconnaître ces valeurs fait gagner du temps. Ici, le triangle BCG est « moitié de triangle équilatéral » (hypoténuse 20, petit côté 10), d'où directement $\widehat{CGB} = 60°$.

### Q4
> [!INDICATION]
> Quelle est la forme d'une pièce : un secteur de disque de centre G. Quel est son rayon ? Son angle au centre ?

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

**Rappel de cours.** Lecture d'un tableau à double entrée : la distance entre deux villes se lit à l'intersection de la ligne et de la colonne correspondantes (tableau symétrique). Coût d'une formule = part fixe + part proportionnelle au kilométrage. Volume de carburant consommé = distance $\times \frac{\text{consommation (L/100 km)}}{100}$ ; prix du carburant = volume $\times$ prix au litre. Une fonction affine $f(x) = ax + b$ a pour courbe une droite de pente $a$ et d'ordonnée à l'origine $b$ ; une fonction constante a une courbe horizontale. Sur un graphique de coûts, la courbe la plus basse est la moins chère ; les changements de formule la moins chère se lisent aux points de croisement des courbes.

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

$$= \boxed{701{,}50 \text{ €}}$$

### Q3
> [!INDICATION]
> Calculer le coût des trois formules pour 1 606 km : A à 0,50 €/km ; B (question 2) ; C forfait de 900 €. Comparer.

#### Solution
Pour 1 606 km, les trois formules coûtent :

- formule A : $0{,}50 \times 1606 = 803{,}00$ € ;
- formule B : $701{,}50$ € ;
- formule C : $900{,}00$ € (forfait, kilométrage illimité).

$$\boxed{\text{La formule B est la plus avantageuse : } 701{,}50 \text{ €}}$$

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

$$89{,}936 \times 1{,}87 \approx 168{,}18 \text{ €}$$

- péages : 115,80 €.

Total :

$$701{,}50 + 168{,}18 + 115{,}80$$

$$= \boxed{985{,}48 \text{ €}}$$

Comme $985{,}48 \leq 1000$, **le budget de 1 000 € est suffisant** (il reste environ 14,52 €).

> [!PIEGE]
> Ne pas oublier un poste de dépense : le budget concerne le **voyage entier** (location + carburant + péages), pas seulement la location. Ne pas confondre consommation (5,6 L pour 100 km) et volume total : il faut multiplier par la distance parcourue (aller-retour, 1 606 km).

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
> Quelle courbe passe par l'origine ? Laquelle a une ordonnée à l'origine non nulle ? Laquelle est horizontale ?

> [!INDICATION]
> Associer : pente 0,50 (la plus forte, droite passant par l'origine) → formule A ; pente 0,25 avec ordonnée à l'origine 300 → formule B ; constante 900 → formule C.

#### Solution
- **Courbe 1 = formule A** : droite passant par l'origine, de coefficient directeur 0,50 (la plus pentue) ;
- **Courbe 2 = formule B** : droite de coefficient directeur 0,25 et d'ordonnée à l'origine 300 ;
- **Courbe 3 = formule C** : droite horizontale d'ordonnée 900.

(Le graphique est une image, mais les étiquettes « Courbe 1 », « Courbe 2 », « Courbe 3 » figurent dans le texte extrait et l'association découle des allures déduites de la question 5.)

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
> b. Toute distance inférieure à 1 200 km rend A la moins chère : en choisir une et vérifier que A < B et A < C.

> [!INDICATION]
> c. Repérer les croisements : A = B en $x = 1200$ (question 7) ; B = C lorsque $0{,}25x + 300 = 900$. Sur chaque intervalle entre croisements, quelle courbe est la plus basse ?

#### Solution
a. Pour 2 500 km : A = $0{,}50 \times 2500 = 1250$ € ; B = $0{,}25 \times 2500 + 300 = 925$ € ; C = 900 €. **La formule C est la moins chère.**

b. Par exemple pour 1 000 km : A = 500 € ; B = 550 € ; C = 900 €. **La formule A est la plus intéressante** (toute distance inférieure à 1 200 km convient).

c. Les courbes se croisent : A et B en $x = 1200$ (question 7) ; B et C lorsque $0{,}25x + 300 = 900$, soit $x = 2400$. Par lecture graphique, pour une distance inférieure à 2 600 km, la formule la moins chère est :

- **formule A** pour $0 < x < 1200$ km ;
- **formule B** pour $1200 < x < 2400$ km ;
- **formule C** pour $2400 < x < 2600$ km.

(À $x = 1200$, A et B coûtent pareil ; à $x = 2400$, B et C coûtent pareil.)

> [!PIEGE]
> Attention à l'intervalle : A et C se croisent aussi, en $x = 1800$ ($0{,}50x = 900$), mais à ce point B est encore moins chère que toutes les deux — le croisement A/C ne change pas la formule la moins chère. Ne pas oublier la borne 2 600 km de l'énoncé.

## Exercice 5 (16 points) — programmation par blocs

**Rappel de cours.** Au clic sur le drapeau vert, le script principal s'exécute de haut en bas. « aller à x: a y: b » place le lutin au point de coordonnées $(a\,;\,b)$ ; « avancer de n pas » le déplace de n pas dans sa direction courante (au départ, vers la droite) ; « tourner de a° » change sa direction de a° ; « répéter k fois {…} » exécute k fois les blocs contenus ; « mettre côté à v » initialise la variable « côté », « ajouter c à côté » l'incrémente de c ; un bloc défini « motif » est un sous-programme exécuté à chaque appel. Échelle de l'énoncé : 1 cm pour 20 pas.

**Limite de la source** : le script principal, le bloc « motif », le contenu du rappel et les trois scripts et trois figures de la question 3 sont des images non lisibles dans l'extraction textuelle ; seul le rappel « On s'oriente vers la droite » figure en texte. Aucune valeur lisible seulement sur une image n'est inventée ; la méthode de chaque question est donnée ci-dessous (limites détaillées dans la revue).

### Q1
> [!INDICATION]
> Quel est le premier bloc exécuté juste après le clic sur le drapeau vert ? Quelles coordonnées donne-t-il au lutin ?

#### Solution
**Méthode** : juste après le clic sur le drapeau vert, le lutin exécute le premier bloc du script principal, du type « aller à x: a y: b » (ou « mettre x à a » puis « mettre y à b ») ; il se positionne alors au point de coordonnées $(a\,;\,b)$.

**Limite** : les valeurs de $a$ et $b$ sont écrites sur l'image du script, non lisible dans le texte extrait ; la réponse n'est pas inventée ici.

### Q2
> [!INDICATION]
> Exécuter le script pas à pas en notant chaque déplacement (« avancer de n pas ») et chaque changement de direction (« tourner de a° »), en partant de la position de la question 1 et de la direction initiale (vers la droite).

> [!INDICATION]
> Convertir en vraie grandeur : 20 pas = 1 cm. Tracer la figure obtenue.

#### Solution
**Méthode** : exécuter le script principal instruction par instruction — « avancer de n pas » déplace le lutin de n pas dans sa direction courante (au départ, vers la droite, d'après le rappel) ; « tourner de a° » change sa direction de a° ; « répéter k fois {…} » exécute k fois les blocs contenus ; un appel au bloc « motif » exécute ce sous-programme. Avec l'échelle 1 cm pour 20 pas, un déplacement de 20 pas correspond à 1 cm en vraie grandeur ; on trace la figure ainsi obtenue.

**Limite** : le script étant une image non lisible, la figure tracée n'est pas décrite ici (à reproduire sur le sujet original).

> [!METHODE]
> Pour exécuter un script sans erreur : maintenir à jour la position (x ; y) et la direction du lutin après chaque bloc, et dérouler les boucles « répéter » une à une.

### Q3
> [!INDICATION]
> Pour chaque script modifié (n°1, n°2, n°3), repérer la différence avec le script principal : nombre de répétitions, angle de rotation, incrément de la variable « côté ».

> [!INDICATION]
> Prévoir la figure tracée par chaque script (exécution pas à pas comme en question 2), puis associer chaque script à la figure (A, B, C) correspondante.

#### Solution
**Méthode** : comparer chaque script modifié (n°1, n°2, n°3) au script principal : mêmes blocs, mais quelle différence (nombre de répétitions, angle de rotation, incrément de la variable « côté ») ? Prévoir la figure tracée par chaque script, puis associer chaque script à la figure (A, B, C) qui correspond.

**Limite** : les scripts et les figures sont des images non lisibles dans le texte extrait ; les associations ne sont pas inventées ici.

### Q4
> [!INDICATION]
> a. Dans le script n°2, combien de fois la boucle « répéter k fois » contenant l'appel au bloc « motif » est-elle exécutée ?

> [!INDICATION]
> b. Quelles sont la valeur initiale de « côté » (bloc « mettre côté à v ») et son incrément à chaque exécution du motif ? La valeur finale vaut $v + k \times c$.

#### Solution
a. **Méthode** : dans le script n°2, le bloc « motif » est exécuté autant de fois que la boucle « répéter k fois » qui contient l'appel à « motif » est répétée (ou que d'appels successifs à « motif » figurent dans le script) ; il suffit de compter ces exécutions.

**Limite** : la valeur de k est écrite sur l'image du script n°2, non lisible dans le texte extrait.

b. **Méthode** : suivre la variable « côté » — le script commence par « mettre côté à v » (valeur initiale v), puis chaque exécution du motif la modifie (par exemple « ajouter c à côté » ou « mettre côté à côté + c ») ; la valeur finale vaut $v + k \times c$.

**Limite** : v, k et c sont lus sur l'image du script n°2, non lisible dans le texte extrait ; la valeur finale n'est pas inventée ici.

> [!METHODE]
> Pour suivre une variable dans un script : faire un tableau d'avancement (valeur initiale, modification à chaque tour de boucle, valeur après chaque exécution du bloc « motif »).

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : un nombre premier a exactement deux diviseurs (1 exclu), on teste jusqu'à $\sqrt{n}$ ; patron d'un cube = 6 carrés ; $a^2 - b^2 = (a-b)(a+b)$ ; ratio 16:9 → largeur = longueur $\times \frac{9}{16}$ ; médiane de 5 valeurs = 3e valeur ordonnée.
- **Vrai/faux (exercice 2)** : Thalès et sa réciproque ($(NU) \parallel (OD) \iff \frac{SN}{SO} = \frac{SU}{SD}$) ; probabilité = effectif favorable / effectif total en équiprobabilité, comparer en réduisant au même dénominateur ; vue de droite d'un assemblage de cubes (colonnes de carrés).
- **Géométrie (exercice 3)** : repérer le triangle rectangle (ici BCG, rectangle en C) et appliquer Pythagore ($BC = \sqrt{BG^2 - CG^2} = \sqrt{300} \approx 17{,}3$ cm) ; aire d'un triangle = $\frac{\text{base} \times \text{hauteur}}{2}$ avec la bonne hauteur (ici CG) ; $\cos(\widehat{CGB}) = \frac{CG}{BG} = \frac{1}{2}$ donc $\widehat{CGB} = 60°$ ; isométrie (SAS) des triangles ACG et BCG donc $\widehat{AGB} = 120°$ ; trois secteurs de 120° pavent un disque ($3 \times 120° = 360°$) ; aire d'une pièce = $\frac{1}{3} \times \pi \times 20^2 = \frac{400\pi}{3} \approx 419$ cm².
- **Problème concret (exercice 4)** : lire un tableau de distances (Strasbourg–Marseille : 803 km, aller-retour 1 606 km) ; formules de coût $f_A(x) = 0{,}50x$, $f_B(x) = 0{,}25x + 300$, $f_C(x) = 900$ ; budget = location (B : 701,50 €) + gazole (89,936 L × 1,87 € ≈ 168,18 €) + péages (115,80 €) = 985,48 € ≤ 1 000 € ; équation A = B → $x = 1200$ ; B = C → $x = 2400$ ; moins chère : A avant 1 200 km, B entre 1 200 et 2 400 km, C au-delà (pour x < 2 600 km).
- **Programmation (exercice 5)** : exécution pas à pas d'un script (position, direction, boucles, variables, sous-programme « motif ») ; échelle 1 cm pour 20 pas.

**Pré-requis à revoir** : diviseurs et nombres premiers ; aires (carré, cube, triangle) ; calcul littéral et identités remarquables ; proportionnalité ; médiane ; théorème de Thalès ; probabilités ; Pythagore et cosinus ; isométrie de triangles ; secteur circulaire ; fonctions affine et constante, équations du premier degré, lecture graphique ; algorithmique par blocs (lutin).

**Questions classiques transposables à d'autres sujets** : QCM entier de l'exercice 1 (premier, patron de cube, $a^2-b^2$, ratio 16:9, médiane) ; comparaison de probabilités (affirmation n°3) ; Thalès réciproque (affirmation n°2) ; Pythagore + aire + angles + secteur (exercice 3, très classique au DNB) ; formules de location, budget, croisements de courbes (exercice 4) ; exécution de script avec boucle et variable (exercice 5).

**Limites** : les questions appuyées sur des images non lisibles (exercice 2, affirmations n°1 et n°2 — dessins et schéma ; exercice 4, graphique de la question 6 ; exercice 5 en entier — scripts, blocs et figures) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur lue seulement sur une image n'a été inventée, et l'affirmation n°4 annoncée par l'énoncé de l'exercice 2 n'est pas présente dans l'extraction textuelle. La revue détaille ces limites.
