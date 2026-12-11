# DNB Générale — Mathématiques — Métropole — La Réunion Antilles — Guyane 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de mathématiques du **diplôme national du brevet**, série générale, session 2022 (centres Métropole, La Réunion, Antilles, Guyane ; code 22GENMATMEAG1). **Durée 2 h, 100 points** répartis en cinq exercices de 20 points chacun ; calculatrice autorisée (avec mode examen actif ou « type collège »). Consigne transversale importante : **toutes les réponses doivent être justifiées** sauf indication contraire, et toute trace de recherche, même non aboutie, rapporte des points — il ne faut donc jamais laisser une question blanche.

**Découpage et notions mobilisées** — cinq exercices indépendants :

- **Exercice 1 — La largeur de la rivière** : géométrie plane en situation (droites perpendiculaires à une même droite, théorème de Thalès, théorème de Pythagore), changement d'unités (pas → mètres), calcul d'une vitesse moyenne et conversions m/s ↔ km/h ;
- **Exercice 2 — QCM (5 questions)** : transformations (translation, homothétie, symétrie axiale), lecture graphique d'un antécédent, image par une fonction du second degré, médiane d'une série statistique, aires de triangles semblables ;
- **Exercice 3 — Cartes Pokémon** : décomposition en produit de facteurs premiers, PGCD et algorithme d'Euclide (partage équitable), probabilité d'un événement sur un équiprobable ;
- **Exercice 4 — Rectangle, carré et Scratch** : expressions littérales (double distributivité, réduction), lecture et complétion d'un script Scratch, mise en équation simple ;
- **Exercice 5 — La fuite d'eau** : proportionnalité et grandeurs (durées, volumes, unités), volume d'un cylindre, comparaison de volumes, pourcentage de diminution.

**Difficulté et gestion du temps** : sujet de difficulté standard, très progressif, sans grande rédaction théorique. À raison de 24 minutes par exercice, il faut cibler d'abord les questions de calcul direct qui rapportent vite : Q3 et Q4 du QCM, Q1 de l'exercice 3, Q1 et Q2 de l'exercice 4, toutes les questions de l'exercice 5. Les questions « à démontrer » (exercice 1 Q1 et Q3, exercice 4 Q2) demandent de citer précisément le théorème utilisé : c'est là que se gagnent les points de rédaction. **Questions abordables à ne pas manquer** : exercice 3 en entier, exercice 5 en entier, exercice 4 Q1, Q2 et Q4, QCM Q3 et Q4.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; le schéma de l'exercice 1, les figures du QCM et le script Scratch de l'exercice 4 sont des images non reproduites. Pour ces questions, la méthode et les critères de choix sont donnés, et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Exercice 1 — La largeur de la rivière

Cet exercice enchaîne une démonstration de parallélisme (Q1), un calcul de longueur par Thalès (Q2), un calcul de longueur par Pythagore combiné à Thalès (Q3) et un calcul de vitesse avec conversion (Q4). **Rappel de cours** : deux droites perpendiculaires à une même droite sont parallèles ; le théorème de Thalès, dans une configuration où deux droites parallèles coupent deux sécantes de sommet commun E, donne l'égalité des rapports $\dfrac{AE}{BE} = \dfrac{AC}{BD} = \dfrac{CE}{DE}$ ; dans un triangle rectangle, $a^2 + b^2 = c^2$ ; une vitesse moyenne vaut $v = \dfrac{d}{t}$, avec $1\ \text{m/s} = 3{,}6\ \text{km/h}$.

### Q1
> [!INDICATION]
> Regarder sur le schéma quels angles sont marqués droits, et à quelles droites ils appartiennent.

> [!INDICATION]
> Deux droites perpendiculaires à une même troisième sont parallèles : c'est la propriété à citer.

#### Solution

Le schéma comporte les angles droits entre (AC) et (AB) en A, et entre (BD) et (AB) en B : les droites (AC) et (BD) sont donc toutes deux perpendiculaires à la droite (AB). Or deux droites perpendiculaires à une même troisième sont parallèles entre elles, donc :

$$\boxed{(AC) \parallel (BD)}$$

> [!PIEGE]
> La propriété s'appelle « droites perpendiculaires à une même droite » : ne pas l'invoquer avec des angles égaux quelconques (ce serait la configuration des angles alternes-internes, qui exige de lire ces angles sur la figure). Ici ce sont les angles droits marqués en A et en B qui portent la démonstration.

> [!METHODE]
> Quand une démonstration de parallélisme est demandée dans une situation concrète, la première propriété à tester est « perpendiculaires à une même droite » : elle ne demande aucun calcul, seulement la lecture des angles droits du schéma.

### Q2
> [!INDICATION]
> Les points A, E, B d'une part, C, E, D d'autre part sont alignés, E est le sommet commun, et la Q1 vient de prouver le parallélisme : reconnaître une configuration de Thalès « en fleur ».

> [!INDICATION]
> Écrire la chaîne d'égalité des rapports, y remplacer les longueurs connues (20, 5, 1) et isoler AC.

#### Solution

Les points A, E, B sont alignés, les points C, E, D sont alignés, E est commun aux deux droites, et (AC) ∥ (BD) d'après la Q1 : le théorème de Thalès s'applique aux triangles AEC et EBD et donne :

$$\frac{AE}{BE} = \frac{AC}{BD} = \frac{CE}{DE}$$

Avec AE = 20 pas, BE = 5 pas et BD = 1 pas :

$$\frac{20}{5} = \frac{AC}{1} \quad \text{soit} \quad AC = 4$$

$$\boxed{AC = 4 \text{ pas}}$$

> [!METHODE]
> Dans une configuration de Thalès, toujours écrire la chaîne complète des trois rapports avant de remplacer : on choisit ensuite les deux rapports utiles et l'inconnue se calcule par produit en croix.

### Q3
> [!INDICATION]
> CE ne se lit pas directement sur le schéma : exprimer CE à partir de DE grâce au troisième rapport de Thalès, puis chercher DE.

> [!INDICATION]
> Le triangle EBD a un angle droit en B (la Q1 l'a établi) : Pythagore donne DE à partir de EB = 5 et BD = 1.

#### Solution

Dans le triangle EBD, l'angle en B est droit (la droite (BD) est perpendiculaire à (AB) qui porte (EB)), donc, d'après le théorème de Pythagore :

$$DE^2 = EB^2 + BD^2 = 5^2 + 1^2 = 26$$

$$DE = \sqrt{26} \approx 5{,}099 \text{ pas}$$

D'après Thalès (Q2), $\dfrac{CE}{DE} = \dfrac{AE}{BE} = \dfrac{20}{5} = 4$, donc :

$$CE = 4 \times \sqrt{26} \approx 20{,}396 \text{ pas}$$

Un pas valant 65 cm = 0,65 m :

$$CE \approx 20{,}396 \times 0{,}65 \approx 13{,}26 \text{ m}$$

$$\boxed{CE \approx 13{,}3 \text{ m (arrondi au décimètre)}}$$

> [!PIEGE]
> Garder la valeur exacte $4\sqrt{26}$ jusqu'au bout et n'arrondir qu'à la dernière ligne : arrondir DE avant de multiplier fausse le résultat final. L'énoncé demande l'arrondi **au décimètre** (un chiffre après la virgule), d'où 13,3 m et non 13,26 m.

### Q4
> [!INDICATION]
> a. La formule de la vitesse moyenne est v = d/t : identifier la distance parcourue (le résultat de la Q3) et la durée (5 s).

> [!INDICATION]
> b. Comparer deux grandeurs exige la même unité : convertir soit en km/h (× 3,6), soit en m/s (÷ 3,6), puis conclure par une phrase.

#### Solution

**a.** Le bâton parcourt la distance CE = 13,3 m en 5 s, à vitesse constante ; sa vitesse moyenne vaut :

$$v = \frac{d}{t} = \frac{13{,}3}{5}$$

$$\boxed{v = 2{,}66 \text{ m/s}}$$

**b.** On convertit en km/h (1 h = 3 600 s, 1 km = 1 000 m) :

$$v = 2{,}66 \times \frac{3600}{1000} = 9{,}576 \text{ km/h}$$

Comme $9{,}576 < 10$, **l'affirmation est vraie** : le bâton se déplace à une vitesse moyenne d'environ 9,6 km/h, inférieure à 10 km/h.

> [!METHODE]
> Conversion m/s → km/h : multiplier par 3,6 (et diviser dans l'autre sens). Justifier la comparaison par une inégalité écrite, jamais par un simple « c'est plus petit » : le correcteur attend l'unité et la conclusion en phrase.

## Exercice 2 — QCM

Questionnaire à choix multiples : **aucune justification demandée**, une seule bonne réponse par ligne ; recopier le numéro de la question et la réponse. Les justifications ci-dessous servent à comprendre et à vérifier, elles ne sont pas à rédiger le jour J. **Rappel de cours** : translation, homothétie et symétrie axiale se distinguent par ce qu'elles font de la taille et de l'orientation ; l'antécédent de $a$ par $f$ est la solution de $f(x) = a$ ; la médiane d'une série rangée de $n$ valeurs est la valeur centrale ($n$ impair) ou la moyenne des deux centrales ($n$ pair) ; des triangles semblables de rapport de longueurs $k$ ont des aires dans le rapport $k^2$.

### Q1
> [!INDICATION]
> Comparer taille et orientation des deux figures : chaque proposition agit différemment sur l'une ou l'autre.

#### Solution

Critère de choix entre les trois propositions :

- une **translation** conserve la forme, la taille et l'orientation : la figure 2 est la figure 1 déplacée sans être retournée ni redimensionnée ;
- une **homothétie** change la taille (agrandissement ou réduction) ;
- une **symétrie axiale** donne l'effet miroir (orientation inversée par rapport à l'axe).

Les deux figures du sujet ne sont pas reproduites dans l'extraction texte : on lit la réponse sur la figure imprimée avec ce critère (même taille et même orientation que la figure 1 → translation ; taille modifiée → homothétie ; effet miroir → symétrie axiale).

> [!PIEGE]
> La symétrie axiale conserve les tailles comme la translation : c'est l'**orientation** qui les distingue. Retourner la figure sur sa feuille (ou le cahier et regarder par transparence) montre immédiatement s'il y a effet miroir.

### Q2
> [!INDICATION]
> « Antécédent de 2 » : chercher l'abscisse des points de la courbe situés à la hauteur 2, pas l'ordonnée du point d'abscisse 2.

#### Solution

L'**antécédent** de 2 est l'abscisse du point de la courbe dont l'ordonnée vaut 2 : on lit graphiquement l'abscisse $x$ telle que $g(x) = 2$ (ne pas confondre avec l'image de 2, qui est l'ordonnée du point d'abscisse 2).

La représentation graphique n'est pas reproduite dans l'extraction texte : la réponse se lit sur la courbe imprimée avec ce critère (on part de 2 sur l'axe des ordonnées, on rejoint la courbe horizontalement puis on descend vers l'axe des abscisses).

> [!METHODE]
> Au QCM, le piège classique oppose l'image et l'antécédent : image de 2 = pointillés **verticaux** depuis x = 2 jusqu'à la courbe ; antécédent de 2 = pointillés **horizontaux** depuis y = 2 jusqu'à la courbe.

### Q3
> [!INDICATION]
> Testez chaque affirmation par le calcul : remplacer x par 2 puis par 3 dans $3x^2 - 7$, et se demander si $3x^2 - 7$ peut s'écrire $ax + b$.

#### Solution

Avec $f(x) = 3x^2 - 7$ :

$$f(3) = 3 \times 3^2 - 7 = 3 \times 9 - 7 = 27 - 7 = 20$$

donc l'affirmation B est correcte. Vérification des autres : $f(2) = 3 \times 4 - 7 = 5 \neq 29$ (A fausse) ; $f$ est de degré 2, ce n'est pas une fonction affine (C fausse).

$$\boxed{\text{Réponse B : } f(3) = 20}$$

> [!PIEGE]
> La priorité des opérations : $3x^2$ signifie $3 \times x^2$ (carré d'abord, multiplication ensuite). Calculer $(3x)^2$ ou $3x \times 2$ au lieu de $3 \times 2^2$ conduit aux mauvaises réponses A et C.

### Q4
> [!INDICATION]
> La médiane se définit sur la série **rangée** : ordonner d'abord les 13 valeurs, puis prendre la valeur du milieu.

#### Solution

On range les 13 valeurs dans l'ordre croissant :

3,41 ; 3,7 ; 4,01 ; 4,28 ; 4,3 ; 4,62 ; **4,91** ; 5,15 ; 5,25 ; 5,42 ; 5,82 ; 6,07 ; 6,11

La série compte 13 valeurs, nombre impair : la médiane est la 7ᵉ valeur de la liste ordonnée, c'est-à-dire 4,91 (la proposition A, 7, est le **rang** de la médiane, pas sa valeur).

$$\boxed{\text{Réponse B : la médiane vaut } 4{,}91 \text{ m}}$$

> [!PIEGE]
> Ne pas oublier d'ordonner : dans la série donnée, la 7ᵉ valeur de la liste **non triée** est 5,15 (proposition C), qui n'est pas la médiane. De même, 7 est le rang et non la valeur : les deux distracteurs A et C sont exactement ces deux erreurs.

### Q5
> [!INDICATION]
> La question porte sur des **aires** de triangles semblables : le rapport des aires est le carré du rapport des longueurs, jamais le rapport des longueurs lui-même.

#### Solution

Les triangles LAC et BUT sont semblables : leurs côtés correspondants sont proportionnels avec un rapport $k$, et leurs aires sont dans le rapport $k^2$. Un rapport d'aires est donc le **carré** d'un rapport de longueurs ; parmi les propositions, seule 9 est un carré parfait ($9 = 3^2$) : les longueurs du triangle BUT valent 3 fois celles du triangle LAC, et son aire vaut $3^2 = 9$ fois celle de LAC.

$$\boxed{\text{Réponse C : l'aire de LAC est multipliée par } 9}$$

> [!METHODE]
> Aire et longueur ne suivent pas la même proportionnalité : longueurs ×k, aires ×k², volumes ×k³. Ici la lecture des longueurs sur la figure (triplement) donne $k = 3$, d'où $k^2 = 9$ ; on reconnaît aussi le résultat au fait que seul un carré parfait peut être un rapport d'aires de rapport de longueurs entier.

## Exercice 3 — Cartes Pokémon

Trois volets : décomposition en facteurs premiers (Q1), partage équitable par le PGCD (Q2), probabilité sur un équiprobable (Q3). **Rappel de cours** : une décomposition en produit de facteurs premiers n'écrit que des nombres premiers (2, 3, 5, 7, 11, 13, …) ; des paquets identiques utilisant toutes les cartes imposent que le nombre de paquets divise les deux effectifs, et le maximum est leur PGCD (algorithme d'Euclide : on divise jusqu'au reste nul, le PGCD est le dernier reste non nul) ; la probabilité d'un événement sur des cas équiprobables est $\dfrac{\text{cas favorables}}{\text{cas possibles}}$.

### Q1.a
> [!INDICATION]
> Une décomposition en produit de facteurs **premiers** ne contient que des nombres premiers : vérifier chaque facteur des trois propositions.

#### Solution

Vérifions les trois propositions :

- Proposition 1 : $2^2 \times 9 \times 7 = 4 \times 9 \times 7 = 252$, mais 9 = 3 × 3 n'est **pas premier** ;
- Proposition 2 : $2 \times 2 \times 3 \times 21 = 252$, mais 21 = 3 × 7 n'est **pas premier** ;
- Proposition 3 : $2^2 \times 3^2 \times 7 = 4 \times 9 \times 7 = 252$, avec 2, 3 et 7 premiers.

$$\boxed{\text{Proposition 3 : } 252 = 2^2 \times 3^2 \times 7}$$

> [!PIEGE]
> Les trois propositions valent toutes 252 : ce n'est pas la valeur qui départage, c'est la **premièreté de chaque facteur**. 9 et 21 sont composés, donc hors jeu.

### Q1.b
> [!INDICATION]
> Diviser 156 par les premiers successifs (2, puis 3, puis 5, puis 7…) tant que c'est possible, jusqu'à obtenir 1.

#### Solution

$$156 = 2 \times 78 = 2 \times 2 \times 39 = 2 \times 2 \times 3 \times 13$$

$$\boxed{156 = 2^2 \times 3 \times 13}$$

> [!METHODE]
> Diviser toujours par les premiers dans l'ordre croissant (2, 3, 5, 7, 11, 13) : quand le quotient n'est plus divisible par un premier, passer au suivant. On s'arrête quand le quotient vaut 1.

### Q2.a
> [!INDICATION]
> « Paquets identiques utilisant toutes les cartes » : le nombre de paquets doit diviser 252 et 156. Tester 36 sur chaque effectif.

#### Solution

Des paquets identiques utilisant toutes les cartes exigent que le nombre de paquets divise à la fois 252 et 156. Or :

$$252 = 36 \times 7 \quad \text{mais} \quad 156 = 36 \times 4 + 12$$

36 ne divise pas 156 (la division laisse un reste de 12). **Elle ne peut donc pas faire 36 paquets** : il resterait 12 cartes « terre » sans paquet complet.

> [!PIEGE]
> 36 divise 252 (7 paquets « feu » possibles) : le piège est de s'arrêter là. Le nombre de paquets doit marcher pour **les deux types de cartes à la fois**.

### Q2.b
> [!INDICATION]
> Le maximum de paquets est le plus grand nombre divisant les deux effectifs : c'est la définition du PGCD. L'algorithme d'Euclide l'obtient par divisions successives.

#### Solution

Le nombre maximum de paquets est le plus grand diviseur commun de 252 et 156. Par l'algorithme d'Euclide :

$$252 = 1 \times 156 + 96$$
$$156 = 1 \times 96 + 60$$
$$96 = 1 \times 60 + 36$$
$$60 = 1 \times 36 + 24$$
$$36 = 1 \times 24 + 12$$
$$24 = 2 \times 12 + 0$$

Le dernier reste non nul est 12, donc $\mathrm{PGCD}(252 ; 156) = 12$.

$$\boxed{\text{Nombre maximum de paquets : } 12}$$

> [!METHODE]
> Algorithme d'Euclide : on divise le plus grand par le plus petit, puis chaque diviseur par le reste, jusqu'au reste nul ; le PGCD est le **dernier reste non nul**. Alternative : décomposer 252 et 156 en facteurs premiers (Q1) et prendre les facteurs communs aux plus petits exposants, soit $2^2 \times 3 = 12$.

### Q2.c
> [!INDICATION]
> Avec 12 paquets, diviser chaque effectif par 12 : le quotient donne le contenu d'un paquet.

#### Solution

Avec 12 paquets :

$$\frac{252}{12} = 21 \qquad \frac{156}{12} = 13$$

$$\boxed{\text{Chaque paquet contient 21 cartes « feu » et 13 cartes « terre ».}}$$

### Q3
> [!INDICATION]
> Toutes les cartes sont indiscernables au toucher : cas équiprobables. Compter le total, puis le nombre de cartes « terre ».

#### Solution

Il y a 156 cartes « terre » parmi $252 + 156 = 408$ cartes au total, toutes indiscernables au toucher (équiprobabilité) :

$$P(\text{« terre »}) = \frac{156}{408} = \frac{13}{34}$$

(en simplifiant par 12, le PGCD calculé en Q2.b).

$$\boxed{P(\text{« terre »}) = \frac{13}{34} \approx 0{,}38}$$

> [!PIEGE]
> Ne pas oublier de **sommer les deux effectifs** au dénominateur : la probabilité porte sur l'ensemble des 408 cartes, pas sur les seules cartes « terre ».

## Exercice 4 — Rectangle, carré et Scratch

Calcul littéral autour de deux figures paramétrées par $x > 3$ : aire du carré, aire du rectangle développée, traduction en script Scratch, calcul pour une valeur, puis mise en équation. **Rappel de cours** : l'aire d'un carré de côté $x$ est $x^2$ ; le double distributif donne $(a+b)(c+d) = ac + ad + bc + bd$ ; en Scratch, « demander et attendre » range la saisie dans la variable `réponse`, « mettre [variable] à » affecte une expression, et les opérateurs s'imbriquent dans des blocs ronds ; deux expressions d'aires égales se traduisent par une équation que l'on résout.

### Q1
> [!INDICATION]
> Aire du carré = côté × côté, sans justification demandée.

#### Solution

L'aire d'un carré de côté $x$ est le carré du côté :

$$\boxed{\text{Aire du carré} = x^2 \quad \text{(troisième proposition)}}$$

> [!PIEGE]
> Ne pas confondre avec $4x$ (périmètre du carré) : les distracteurs $4x$, $4+x$ et $2x$ jouent tous sur cette confusion.

### Q2
> [!INDICATION]
> « Montrer que » une expression littérale : partir de la formule d'aire du rectangle, développer par double distributivité et réduire.

#### Solution

L'aire du rectangle vaut le produit de ses dimensions, développé par double distributivité :

$$\mathcal{A}_{\text{rect}} = (x - 3)(x + 7) = x^2 + 7x - 3x - 21$$

$$\boxed{\mathcal{A}_{\text{rect}} = x^2 + 4x - 21}$$

> [!PIEGE]
> Quatre termes avant réduction : oublier l'un des produits croisés ($7x$ ou $-3x$) est l'erreur la plus fréquente du double distributif. Attention aussi au signe : $(x-3)$ apporte des termes négatifs.

### Q3
> [!INDICATION]
> Que doit calculer le programme ? L'aire du rectangle, c'est-à-dire le produit des deux dimensions exprimées à partir de la valeur saisie : les trois cases contiennent les deux dimensions et leur produit.

#### Solution

Le programme doit renvoyer l'aire du rectangle, c'est-à-dire calculer $(x-3)(x+7)$ à partir de la valeur de $x$ saisie par l'utilisateur. Les trois cases vides contiennent donc les éléments de ce calcul :

- **ligne 5** : l'expression $x - 3$ ;
- **ligne 6** : l'expression $x + 7$ ;
- **ligne 7** : le produit des deux, c'est-à-dire $(x-3) \times (x+7)$.

(le script imprimé n'est pas reproduit dans l'extraction texte ; la mise en forme exacte des blocs Scratch — variables intermédiaires, opérateurs — doit être recopiée sur la copie d'après le script du sujet, les contenus mathématiques des cases restant ceux indiqués ci-dessus.)

> [!METHODE]
> Pour compléter un script Scratch, suivre le **flux du programme** dans l'ordre : saisie (demander → réponse), calculs intermédiaires (mettre à…), sortie (dire/renvoyer). Chaque case vide se déduit de ce que la ligne suivante attend, et la dernière ligne doit produire la grandeur demandée par l'énoncé.

### Q4
> [!INDICATION]
> Remplacer x par 8 dans l'aire du rectangle, soit directement dans $(x-3)(x+7)$, soit dans la forme développée $x^2 + 4x - 21$.

#### Solution

Pour $x = 8$ :

$$\mathcal{A}_{\text{rect}} = (8 - 3)(8 + 7) = 5 \times 15 = 75$$

(le script Scratch évalue de même $(8-3) \times (8+7)$.)

$$\boxed{\text{Le programme renvoie } 75}$$

> [!METHODE]
> Vérification rapide avec la forme développée : $8^2 + 4 \times 8 - 21 = 64 + 32 - 21 = 75$. Les deux écritures de l'aire donnent le même résultat — c'est précisément ce que la Q2 a démontré.

### Q5
> [!INDICATION]
> « Aire du rectangle égale aire du carré » : écrire l'égalité entre les deux expressions, puis observer que $x^2$ figure des deux côtés et se simplifie.

#### Solution

On cherche $x > 3$ tel que l'aire du rectangle égale l'aire du carré :

$$x^2 + 4x - 21 = x^2$$

Les $x^2$ se simplifient :

$$4x - 21 = 0 \quad \text{d'où} \quad 4x = 21 \quad \text{soit} \quad x = \frac{21}{4}$$

$$\boxed{x = \frac{21}{4} = 5{,}25}$$

Ce nombre est bien strictement supérieur à 3 : pour $x = 5{,}25$, le rectangle a pour dimensions 2,25 et 12,25, d'aire $27{,}5625 = 5{,}25^2$, celle du carré.

> [!PIEGE]
> L'équation n'est **pas du second degré** : le $x^2$ se simplifie et il reste une équation du premier degré. Chercher à factoriser ou à « prendre la racine » des deux côtés est un détour ; la simplification est immédiate. N'oubliez pas de vérifier la contrainte $x > 3$ posée par l'énoncé.

## Exercice 5 — La fuite d'eau

Exercice de proportionnalité et de grandeurs : comptage d'un phénomène périodique (Q1), passage gouttes → mL → L (Q2), volume d'un cylindre (Q3), comparaison de volumes (Q4), pourcentage de diminution (Q5). **Rappel de cours** : $1$ jour $= 24 \times 60 \times 60 = 86\,400$ s ; $1\ \text{dm}^3 = 1$ L et $1$ mL $= 1\ \text{cm}^3$ ; volume du cylindre $V = \pi r^2 h$ (rayon = diamètre ÷ 2) ; un pourcentage de variation vaut $\dfrac{\text{valeur finale} - \text{valeur initiale}}{\text{valeur initiale}} \times 100$, signe négatif pour une baisse.

### Q1
> [!INDICATION]
> Une goutte par seconde : compter les secondes dans une journée, par la chaîne jours → heures → minutes → secondes.

#### Solution

Une journée complète compte :

$$24 \times 60 \times 60 = 86\,400 \text{ s}$$

À raison d'une goutte par seconde, il tombe donc une goutte à chaque seconde de la journée :

$$\boxed{86\,400 \text{ gouttes en une journée}}$$

### Q2
> [!INDICATION]
> Convertir les gouttes en mL avec le rappel « 20 gouttes = 1 mL », passer à la semaine (×7), puis en litres (1 000 mL = 1 L).

#### Solution

Volume quotidien : 20 gouttes correspondent à 1 mL, donc :

$$\frac{86\,400}{20} = 4\,320 \text{ mL par jour}$$

Sur une semaine (7 jours) :

$$4\,320 \times 7 = 30\,240 \text{ mL} = 30{,}24 \text{ L}$$

$$\boxed{30{,}24 \text{ litres en une semaine}}$$

> [!PIEGE]
> L'énoncé demande le volume **en litres** : finir la conversion (30 240 mL = 30,24 L) ; rendre 30 240 mL coûte des points de présentation même si le calcul est juste.

### Q3
> [!INDICATION]
> Appliquer V = πr²h avec le rayon (diamètre ÷ 2) ; travailler en décimètres pour obtenir des litres directement (1 dm³ = 1 L).

#### Solution

Le diamètre intérieur est 40 cm, donc le rayon vaut $r = 20$ cm $= 2$ dm ; la hauteur intérieure vaut $h = 15$ cm $= 1{,}5$ dm. Le volume du cylindre est :

$$V = \pi \times r^2 \times h = \pi \times 2^2 \times 1{,}5 = 6\pi \text{ dm}^3$$

Comme $1\ \text{dm}^3 = 1$ litre :

$$V = 6\pi \text{ L} \approx 18{,}8496 \text{ L}$$

$$\boxed{V \approx 18{,}85 \text{ litres (arrondi au centilitre)}}$$

> [!PIEGE]
> Deux erreurs classiques : utiliser le **diamètre** 40 cm au lieu du **rayon** 20 cm dans la formule, et oublier d'élever le rayon au carré. L'arrondi « au centilitre près » (18,85 L = 1 885 cL) correspond à deux décimales en litres.

### Q4
> [!INDICATION]
> Comparer le volume déversé en une semaine (Q2) au volume de la vasque (Q3) : la conclusion doit être une phrase, avec la comparaison explicite.

#### Solution

En une semaine, la fuite déverse 30,24 L dans la vasque (Q2), dont le volume est 18,85 L (Q3). Comme :

$$30{,}24 > 18{,}85$$

**l'eau débordera de la vasque** : la vasque est pleine au bout d'environ $\dfrac{18{,}85}{4{,}32} \approx 4{,}4$ jours, le reste de la semaine se déverse autour.

> [!METHODE]
> Une question « va-t-il… ? Justifier » attend : les deux valeurs comparées avec leur source (question d'origine), une inégalité écrite, puis la réponse en phrase. Le calcul du délai de remplissage (≈ 4,4 jours) renforce la justification sans être exigé.

### Q5
> [!INDICATION]
> Pourcentage de diminution = (valeur de départ − valeur d'arrivée) ÷ valeur de départ, multiplié par 100. Identifier les deux valeurs : 165 L (2004) et 148 L (2018).

#### Solution

La consommation passe de 165 L/jour (2004) à 148 L/jour (2018), soit une diminution de $165 - 148 = 17$ L/jour. Le pourcentage de diminution se calcule par rapport à la valeur de départ :

$$\frac{17}{165} \times 100 \approx 10{,}3 \%$$

$$\boxed{\text{Diminution d'environ } 10 \% \text{ entre 2004 et 2018}}$$

> [!PIEGE]
> Le dénominateur est la valeur **de départ** (165, en 2004), pas la valeur d'arrivée : diviser par 148 donnerait ≈ 11,5 %, faux. L'énoncé demande l'arrondi **à l'unité** : ≈ 10 %.

## Bilan

**Méthodes à retenir** :

- **Thalès en configuration « en fleur »** (exercice 1) : deux sécantes de sommet commun E, deux parallèles — écrire la chaîne complète $\dfrac{AE}{BE} = \dfrac{AC}{BD} = \dfrac{CE}{DE}$, remplacer, isoler l'inconnue. Quand une longueur n'est pas directe (DE ici), Pythagore dans le triangle rectangle la fournit ; garder les valeurs exactes jusqu'à l'arrondi final demandé.
- **Vitesse et conversions** (exercice 1 Q4) : $v = d/t$, et le facteur 3,6 entre m/s et km/h ; toute comparaison se conclut par une phrase, avec l'unité.
- **QCM** (exercice 2) : distinguer image et antécédent (pointillés verticaux vs horizontaux), ordonner une série avant d'en chercher la médiane (13 valeurs → 7ᵉ), et retenir que les aires de figures semblables vont comme les **carrés** des rapports de longueurs ($k^2 = 9$ pour $k = 3$).
- **Arithmétique** (exercice 3) : une décomposition en facteurs premiers n'écrit que des premiers ; « paquets identiques » = PGCD, obtenu par Euclide (dernier reste non nul : 12) ou par les décompositions de la Q1 ; probabilité sur équiprobable = favorables/possibles, avec le **total** au dénominateur.
- **Calcul littéral et Scratch** (exercice 4) : le double distributif donne $(x-3)(x+7) = x^2 + 4x - 21$ ; compléter un script en suivant son flux (saisir → calculer → afficher) ; une égalité d'aires où $x^2$ se simplifie ramène au premier degré ($4x = 21$, $x = 5{,}25$), à vérifier contre la contrainte $x > 3$.
- **Grandeurs et pourcentages** (exercice 5) : conversions de durées (86 400 s/jour) et de volumes (1 dm³ = 1 L, 1 mL = 1 cm³) ; cylindre $V = \pi r^2 h$ avec le **rayon** ; pourcentage de diminution rapporté à la valeur **de départ** ($17/165 \approx 10\ \%$).

**Prérequis à revoir si besoin** : théorème de Thalès et de Pythagore (configurations et rédaction), priorité des opérations et double distributivité, médiane d'une série ordonnée, algorithme d'Euclide, volume du cylindre et conversions d'unités de volume, pourcentages de variation.

**Questions classiques transposables** : la rivière de Thalès (exercice 1) est un grand classique du DNB, sous toutes ses variantes (mesure d'une largeur inaccessible) ; le partage en paquets identiques par le PGCD et la probabilité associée (exercice 3) reviennent presque chaque session ; l'aire exprimée en fonction de $x$ avec comparaison à un carré (exercice 4) est un moule récurrent du calcul littéral ; le cylindre qui déborde (exercice 5) combine volume et proportionnalité dans le même esprit que les sujets de fuites ou de remplissage des autres sessions.

**Limites** : les questions appuyées sur des images non reproduites dans l'extraction texte (schéma de l'exercice 1 avec ses angles droits, figures du QCM Q1, Q2 et Q5, script Scratch de l'exercice 4) ont été traitées par la méthode et les critères de lecture ; les réponses correspondantes sont à confronter aux figures imprimées du sujet, et la revue détaille ces limites.
