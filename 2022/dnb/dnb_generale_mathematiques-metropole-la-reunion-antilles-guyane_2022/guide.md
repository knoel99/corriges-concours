# DNB Générale — Mathématiques — Métropole — La Réunion — Antilles — Guyane 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ac2388a7da90dc18b9cff4905955b580a331b38c#diff-4cf2ff9b3089b6d56cda614f517e30d68de19449998e8bfad54c3193f2dbec3e) |

## Présentation du sujet

Épreuve de mathématiques du **diplôme national du brevet**, série générale, session 2022 (centres Métropole, La Réunion, Antilles, Guyane ; code 22GENMATMEAG1). **Durée 2 h, 100 points** répartis en cinq exercices de 20 points chacun ; calculatrice autorisée (avec mode examen actif ou « type collège »). Consigne transversale importante : **toutes les réponses doivent être justifiées** sauf indication contraire, et les traces de recherche sont prises en compte même si le travail n'est pas terminé.

**Découpage et notions mobilisées** — cinq exercices indépendants :

- **Exercice 1 — La largeur de la rivière** : géométrie plane en situation (droites perpendiculaires à une même droite, théorème de Thalès, théorème de Pythagore), changement d'unités (pas → mètres), calcul d'une vitesse moyenne et conversions m/s ↔ km/h ;
- **Exercice 2 — QCM (5 questions)** : transformations (translation, homothétie, symétrie axiale), lecture graphique d'un antécédent, calcul d'une image, médiane d'une série statistique, aires de triangles semblables ;
- **Exercice 3 — Cartes Pokémon** — décomposition en produit de facteurs premiers, recherche de diviseurs communs pour un partage équitable, calcul d'une probabilité en situation d'équiprobabilité.
- **Exercice 4 — Rectangle, carré et Scratch** : expressions littérales (double distributivité, réduction), lecture et complétion d'un script Scratch, mise en équation simple ;
- **Exercice 5 — La fuite d'eau** : proportionnalité et grandeurs (durées, volumes, unités), volume d'un cylindre, comparaison de volumes, pourcentage de diminution.

**Difficulté et gestion du temps** : sujet de difficulté standard, très progressif, sans grande rédaction théorique. À raison de 24 minutes par exercice, il faut cibler d'abord les questions de calcul direct : Q3 et Q4 du QCM, Q1 de l'exercice 3, Q1 et Q2 de l'exercice 4, toutes les questions de l'exercice 5. Pour les démonstrations de l'exercice 1, préciser les propriétés utilisées et vérifier leurs hypothèses. À la Q2 de l'exercice 4, détailler les produits de la double distributivité. **Questions abordables à ne pas manquer** : exercice 3 en entier, exercice 5 en entier, exercice 4 Q1, Q2 et Q4, QCM Q3 et Q4.

## Exercice 1 — La largeur de la rivière

Cet exercice enchaîne une démonstration de parallélisme (Q1), un calcul de longueur par Thalès (Q2), un calcul de longueur par Pythagore combiné à Thalès (Q3) et un calcul de vitesse avec conversion (Q4). **Rappel de cours** : deux droites perpendiculaires à une même droite sont parallèles ; le théorème de Thalès, dans une configuration où deux droites parallèles coupent deux droites sécantes en E, donne l'égalité des rapports $\dfrac{AE}{BE} = \dfrac{AC}{BD} = \dfrac{CE}{DE}$. Dans un triangle rectangle, le carré de la longueur de l'hypoténuse est la somme des carrés des longueurs des deux autres côtés.

Une vitesse moyenne vaut $v = \dfrac{d}{t}$, avec $1\ \text{m/s} = 3{,}6\ \text{km/h}$.

### Q1
> [!INDICATION]
> Regarder sur le schéma quels angles sont marqués droits, et à quelles droites ils appartiennent.

> [!INDICATION]
> Deux droites perpendiculaires à une même troisième sont parallèles : c'est la propriété à citer.

#### Solution

Le schéma comporte les angles droits entre (AC) et (AB) en A, et entre (BD) et (AB) en B : les droites (AC) et (BD) sont donc toutes deux perpendiculaires à la droite (AB). Or deux droites perpendiculaires à une même troisième sont parallèles entre elles, donc :

$$\boxed{(AC) \parallel (BD)}$$

> [!PIEGE]
> Le schéma n'est pas à l'échelle. S'appuyer sur les angles droits marqués en A et en B pour démontrer le parallélisme.

> [!METHODE]
> Quand une démonstration de parallélisme est demandée dans une situation concrète, la première propriété à tester est « perpendiculaires à une même droite » : elle ne demande aucun calcul, seulement la lecture des angles droits du schéma.

### Q2
> [!INDICATION]
> Les points A, E, B d'une part, C, E, D d'autre part sont alignés, E est le sommet commun, et la Q1 vient de prouver le parallélisme : reconnaître une configuration de Thalès « en papillon ».

> [!INDICATION]
> Écrire la chaîne d'égalité des rapports, y remplacer les longueurs connues (20, 5, 1) et isoler AC.

#### Solution

Les points A, E, B sont alignés, les points C, E, D sont alignés, E est commun aux deux droites, et (AC) ∥ (BD) d'après la Q1 : le théorème de Thalès s'applique aux triangles AEC et EBD et donne :

$$\frac{AE}{BE} = \frac{AC}{BD} = \frac{CE}{DE}$$

Avec AE = 20 pas, BE = 5 pas et BD = 1 pas :

$$\frac{20}{5} = \frac{AC}{1}$$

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

$$
\begin{aligned}
DE^2 &= EB^2 + BD^2 \\
&= 5^2 + 1^2 \\
&= 26
\end{aligned}
$$

$$DE = \sqrt{26} \approx 5{,}099 \text{ pas}$$

D'après Thalès (Q2), $\dfrac{CE}{DE} = \dfrac{AE}{BE} = \dfrac{20}{5} = 4$, donc :

$$CE = 4 \times \sqrt{26} \approx 20{,}396 \text{ pas}$$

Un pas valant 65 cm = 0,65 m :

$$CE = 4\sqrt{26} \times 0{,}65 \text{ m} \approx 13{,}26 \text{ m}$$

$$\boxed{CE \approx 13{,}3 \text{ m (arrondi au décimètre)}}$$

> [!PIEGE]
> Garder la valeur exacte $4\sqrt{26}$ jusqu'au bout et n'arrondir qu'à la dernière ligne : un arrondi prématuré de DE peut modifier le résultat final. L'énoncé demande l'arrondi **au décimètre** (un chiffre après la virgule), d'où 13,3 m et non 13,26 m.

### Q4
> [!INDICATION]
> a. La formule de la vitesse moyenne est v = d/t : identifier la distance parcourue (le résultat de la Q3) et la durée (5 s).

> [!INDICATION]
> b. Comparer deux grandeurs exige la même unité : convertir soit en km/h (× 3,6), soit en m/s (÷ 3,6), puis conclure par une phrase.

#### Solution

**a.** Le bâton parcourt la distance CE en 5 s. Avec la longueur non arrondie de la Q3, sa vitesse moyenne vaut

$$
\begin{aligned}
v &= \frac{CE}{t} \\
&= \frac{4\sqrt{26} \times 0{,}65}{5}\ \text{m/s}
\end{aligned}
$$

$$\boxed{v = 0{,}52\sqrt{26}\ \text{m/s} \approx 2{,}65\ \text{m/s}}$$

En reprenant la distance arrondie à 13,3 m, on obtient $\dfrac{13{,}3}{5} = 2{,}66$ m/s.

**b.** On convertit en km/h (1 h = 3 600 s, 1 km = 1 000 m) en gardant la valeur non arrondie de la vitesse.

$$v = 0{,}52\sqrt{26} \times \frac{3\,600}{1\,000}\ \text{km/h} \approx 9{,}55\ \text{km/h}$$

**L'affirmation est vraie.** La vitesse moyenne est inférieure à 10 km/h. Avec la distance arrondie, on arrive à la même conclusion puisque $2{,}66 \times 3{,}6 = 9{,}576 < 10$.

> [!METHODE]
> Conversion m/s → km/h : multiplier par 3,6 (et diviser dans l'autre sens). Justifier la comparaison par une inégalité écrite, jamais par un simple « c'est plus petit » : le correcteur attend l'unité et la conclusion en phrase.

## Exercice 2 — QCM

Questionnaire à choix multiples : **aucune justification demandée**, une seule bonne réponse par ligne ; recopier le numéro de la question et la réponse. Les justifications ci-dessous servent à comprendre et à vérifier, elles ne sont pas à rédiger le jour J.

**Rappel de cours** — Un antécédent de $a$ par $f$ est une solution de $f(x) = a$. La médiane d'une série rangée de $n$ valeurs est la valeur centrale ($n$ impair) ou la moyenne des deux centrales ($n$ pair).

Des triangles semblables de rapport de longueurs $k$ ont des aires dans le rapport $k^2$.

### Q1
> [!INDICATION]
> Sur le quadrillage, comparer les déplacements qui font passer de A à A′, de B à B′ et de E à E′.

#### Solution

Pour passer de A à A′, de B à B′ et de E à E′, on se déplace chaque fois de trois carreaux vers la droite et d'un carreau vers le bas. Ce même déplacement superpose la figure 1 à la figure 2.

$$\boxed{\text{Réponse A : une translation}}$$

> [!PIEGE]
> La symétrie axiale conserve les tailles comme la translation : c'est l'**orientation** qui les distingue. Retourner la figure sur sa feuille (ou le cahier et regarder par transparence) montre immédiatement s'il y a effet miroir.

### Q2
> [!INDICATION]
> « Antécédent de 2 » : chercher l'abscisse des points de la courbe situés à la hauteur 2, pas l'ordonnée du point d'abscisse 2.

#### Solution

L'**antécédent** de 2 est l'abscisse du point de la courbe dont l'ordonnée vaut 2 : on lit graphiquement l'abscisse $x$ telle que $g(x) = 2$ (ne pas confondre avec l'image de 2, qui est l'ordonnée du point d'abscisse 2).

La droite horizontale d'ordonnée 2 coupe la courbe au point $(1\,; 2)$. On lit donc $g(1) = 2$.

$$\boxed{\text{Réponse B : } 1}$$

> [!METHODE]
> Au QCM, le piège classique oppose l'image et l'antécédent : image de 2 = pointillés **verticaux** depuis x = 2 jusqu'à la courbe ; antécédent de 2 = pointillés **horizontaux** depuis y = 2 jusqu'à la courbe.

### Q3
> [!INDICATION]
> Testez chaque affirmation par le calcul : remplacer x par 2 puis par 3 dans $3x^2 - 7$, et se demander si $3x^2 - 7$ peut s'écrire $ax + b$.

#### Solution

Avec $f(x) = 3x^2 - 7$ :

$$
\begin{aligned}
f(3) &= 3 \times 3^2 - 7 \\
&= 3 \times 9 - 7 \\
&= 27 - 7 \\
&= 20
\end{aligned}
$$

L'affirmation B est donc correcte. L'affirmation A est fausse car $f(2) = 3 \times 4 - 7 = 5 \neq 29$.

Enfin, $f(0) = -7$, $f(1) = -4$ et $f(2) = 5$. Quand $x$ augmente de 1, l'image augmente d'abord de 3, puis de 9. Pour une fonction affine $x \mapsto ax+b$, elle varierait chaque fois de $a$. L'affirmation C est donc fausse.

$$\boxed{\text{Réponse B : } f(3) = 20}$$

> [!PIEGE]
> La priorité des opérations : $3x^2$ signifie $3 \times x^2$ (carré d'abord, multiplication ensuite). L'erreur $(3 \times 2)^2 - 7 = 29$ conduit à la réponse A. Remplacer $x^2$ par $2x$ donnerait à tort une fonction affine.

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
> Repérer deux côtés correspondants et calculer le rapport des longueurs du grand triangle à celles du petit. Que devient ce rapport pour les aires ?

#### Solution

Les triangles LAC et BUT sont semblables. Les côtés correspondants LA et BU mesurent respectivement 2,1 cm et 6,3 cm. Le coefficient d'agrandissement de LAC à BUT vaut

$$
\begin{aligned}
k &= \frac{BU}{LA} \\
&= \frac{6{,}3}{2{,}1} \\
&= 3
\end{aligned}
$$

Les aires sont donc multipliées par $k^2 = 3^2 = 9$.

$$\boxed{\text{Réponse C : l'aire de LAC est multipliée par } 9}$$

> [!METHODE]
> Quand les longueurs sont multipliées par $k$, les aires sont multipliées par $k^2$ et les volumes par $k^3$. On peut vérifier le rapport de longueurs sur les bases des triangles avec $\dfrac{BT}{LC} = \dfrac{7{,}5}{2{,}5} = 3$.

## Exercice 3 — Cartes Pokémon

Les trois questions portent sur la décomposition en facteurs premiers (Q1), le partage équitable des cartes (Q2) et la probabilité d'un tirage (Q3).

**Rappel de cours** — Pour former des paquets identiques avec toutes les cartes, le nombre de paquets doit diviser chacun des deux effectifs. Si chaque carte a la même chance d'être tirée, la probabilité d'un événement est $\dfrac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$.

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
> Les trois propositions valent toutes 252 : ce n'est pas la valeur qui départage, c'est la **primalité de chaque facteur**. 9 et 21 sont composés, donc hors jeu.

### Q1.b
> [!INDICATION]
> Diviser 156 par les premiers successifs (2, puis 3, puis 5, puis 7…) tant que c'est possible, jusqu'à obtenir 1.

#### Solution

$$
\begin{aligned}
156 &= 2 \times 78 \\
&= 2 \times 2 \times 39 \\
&= 2 \times 2 \times 3 \times 13
\end{aligned}
$$

$$\boxed{156 = 2^2 \times 3 \times 13}$$

> [!METHODE]
> Diviser toujours par les premiers dans l'ordre croissant (2, 3, 5, 7, 11, 13) : quand le quotient n'est plus divisible par un premier, passer au suivant. On s'arrête quand le quotient vaut 1.

### Q2.a
> [!INDICATION]
> « Paquets identiques utilisant toutes les cartes » : le nombre de paquets doit diviser 252 et 156. Tester 36 sur chaque effectif.

#### Solution

Des paquets identiques utilisant toutes les cartes exigent que le nombre de paquets divise à la fois 252 et 156. Or :

$$
\begin{aligned}
252 &= 36 \times 7 \\
156 &= 36 \times 4 + 12
\end{aligned}
$$

36 ne divise pas 156 (la division laisse un reste de 12). **Elle ne peut donc pas faire 36 paquets** : il resterait 12 cartes « terre » sans paquet complet.

> [!PIEGE]
> On pourrait répartir les 252 cartes « feu » à raison de 7 cartes par paquet dans 36 paquets. Il faut aussi pouvoir répartir toutes les cartes « terre » dans ces mêmes paquets.

### Q2.b
> [!INDICATION]
> Reprendre les deux décompositions de la Q1. Quels facteurs premiers peut-on garder, et combien de fois, pour obtenir le plus grand diviseur commun ?

#### Solution

Le nombre maximum de paquets est le plus grand diviseur commun de 252 et 156. D'après les décompositions de la Q1, seuls les facteurs premiers 2 et 3 sont communs. On peut prendre au plus deux facteurs 2 et un facteur 3.

$$2^2 \times 3 = 12$$

Comme 12 divise bien 252 et 156, c'est le plus grand nombre de paquets possible.

$$\boxed{\text{Nombre maximum de paquets : } 12}$$

> [!METHODE]
> Pour former le plus grand nombre de paquets identiques, retenir chaque facteur premier commun autant de fois qu'il apparaît dans la décomposition où il est le moins fréquent.

### Q2.c
> [!INDICATION]
> Avec 12 paquets, diviser chaque effectif par 12 : le quotient donne le contenu d'un paquet.

#### Solution

Avec 12 paquets :

$$
\begin{aligned}
\frac{252}{12} &= 21 \\
\frac{156}{12} &= 13
\end{aligned}
$$

**Chaque paquet contient 21 cartes « feu » et 13 cartes « terre ».**

### Q3
> [!INDICATION]
> Toutes les cartes sont indiscernables au toucher : cas équiprobables. Compter le total, puis le nombre de cartes « terre ».

#### Solution

Il y a 156 cartes « terre » parmi $252 + 156 = 408$ cartes au total, toutes indiscernables au toucher (équiprobabilité) :

$$P(\text{terre}) = \frac{156}{408}$$

En simplifiant par 12, le diviseur commun trouvé en Q2.b, on obtient

$$\boxed{P(\text{terre}) = \frac{13}{34} \approx 0{,}38}$$

> [!PIEGE]
> Ne pas oublier de **sommer les deux effectifs** au dénominateur : la probabilité porte sur l'ensemble des 408 cartes, pas sur les seules cartes « terre ».

## Exercice 4 — Rectangle, carré et Scratch

Calcul littéral autour de deux figures paramétrées par $x > 3$ : aire du carré, aire du rectangle développée, traduction en script Scratch, calcul pour une valeur, puis mise en équation. **Rappel de cours** : l'aire d'un carré de côté $x$ est $x^2$ ; la double distributivité donne $(a+b)(c+d) = ac + ad + bc + bd$ ; en Scratch, « demander et attendre » range la saisie dans la variable `réponse`, « mettre [variable] à » affecte une expression, et les opérateurs s'imbriquent dans des blocs ronds ; deux expressions d'aires égales se traduisent par une équation que l'on résout.

### Q1
> [!INDICATION]
> Aire du carré = côté × côté, sans justification demandée.

#### Solution

L'aire d'un carré de côté $x$ est le carré du côté :

$$\boxed{\text{Aire du carré} = x^2 \quad \text{(troisième proposition)}}$$

> [!PIEGE]
> Le périmètre du carré est $4x$. Pour l'aire, on multiplie les longueurs de deux côtés consécutifs.

### Q2
> [!INDICATION]
> Partir de la formule de l'aire du rectangle, développer par double distributivité et réduire.

#### Solution

L'aire du rectangle vaut le produit de ses dimensions, développé par double distributivité :

$$\mathcal{A}_{\text{rect}} = (x - 3)(x + 7) = x^2 + 7x - 3x - 21$$

$$\boxed{\mathcal{A}_{\text{rect}} = x^2 + 4x - 21}$$

> [!PIEGE]
> Avant de réduire, vérifier qu'on a bien écrit les quatre produits, en particulier $7x$ et $-3x$. Attention aussi au signe du produit de $-3$ par $7$.

### Q3
> [!INDICATION]
> Repérer ce que contient $R$ après la ligne 4, puis comparer avec la forme développée de la Q2. À la ligne 5, la multiplication par $x$ est déjà prévue.

#### Solution

La ligne 4 met $x \times x$ dans la variable $R$. Pour obtenir $x^2 + 4x - 21$, il reste à ajouter $4x$, puis à soustraire 21.

- **Ligne 5** — inscrire $4$ dans la case qui précède la multiplication par $x$.
- **Ligne 6** — inscrire $-21$ dans le bloc « ajouter ».
- **Ligne 7** — insérer la variable $R$ dans le bloc « regrouper » pour afficher le résultat.

> [!METHODE]
> Pour compléter un script Scratch, suivre le **flux du programme** dans l'ordre : saisie (demander → réponse), calculs intermédiaires (mettre à…), sortie (dire/renvoyer). Chaque case vide se déduit de ce que la ligne suivante attend, et la dernière ligne doit produire la grandeur demandée par l'énoncé.

### Q4
> [!INDICATION]
> Remplacer x par 8 dans l'aire du rectangle, soit directement dans $(x-3)(x+7)$, soit dans la forme développée $x^2 + 4x - 21$.

#### Solution

Pour $x = 8$ :

$$
\begin{aligned}
\mathcal{A}_{\text{rect}} &= (8 - 3)(8 + 7) \\
&= 5 \times 15 \\
&= 75
\end{aligned}
$$

Dans le script, $R$ vaut successivement 64 à la ligne 4, 96 à la ligne 5 et 75 à la ligne 6.

Le programme affiche pendant deux secondes **« L'aire du rectangle est 75 »**.

> [!METHODE]
> Vérification rapide avec la forme développée : $8^2 + 4 \times 8 - 21 = 64 + 32 - 21 = 75$. Les deux écritures de l'aire donnent le même résultat — c'est précisément ce que la Q2 a démontré.

### Q5
> [!INDICATION]
> « Aire du rectangle égale aire du carré » : écrire l'égalité entre les deux expressions, puis observer que $x^2$ figure des deux côtés et se simplifie.

#### Solution

On cherche $x > 3$ tel que l'aire du rectangle égale l'aire du carré :

$$x^2 + 4x - 21 = x^2$$

Les $x^2$ se simplifient :

$$
\begin{aligned}
4x - 21 &= 0 \\
4x &= 21 \\
x &= \frac{21}{4}
\end{aligned}
$$

$$\boxed{x = \frac{21}{4} = 5{,}25}$$

Ce nombre est bien strictement supérieur à 3 : pour $x = 5{,}25$, le rectangle a pour dimensions 2,25 et 12,25, d'aire $27{,}5625 = 5{,}25^2$, celle du carré.

> [!PIEGE]
> L'équation n'est **pas du second degré** : le $x^2$ se simplifie et il reste une équation du premier degré. Chercher à factoriser ou à « prendre la racine » des deux côtés est un détour ; la simplification est immédiate. N'oubliez pas de vérifier la contrainte $x > 3$ posée par l'énoncé.

## Exercice 5 — La fuite d'eau

Exercice de proportionnalité et de grandeurs : comptage d'un phénomène périodique (Q1), passage gouttes → mL → L (Q2), volume d'un cylindre (Q3), comparaison de volumes (Q4), pourcentage de diminution (Q5). **Rappel de cours** : $1$ jour $= 24 \times 60 \times 60 = 86\,400$ s ; $1\ \text{dm}^3 = 1$ L et $1$ mL $= 1\ \text{cm}^3$.

Le volume du cylindre est $V = \pi r^2 h$ (rayon = diamètre ÷ 2). Un pourcentage de variation vaut $\dfrac{\text{valeur finale} - \text{valeur initiale}}{\text{valeur initiale}} \times 100$, signe négatif pour une baisse.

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
> L'énoncé demande le volume **en litres**. Après le calcul en millilitres, diviser par 1 000 pour obtenir le résultat dans l'unité demandée.

### Q3
> [!INDICATION]
> Appliquer V = πr²h avec le rayon (diamètre ÷ 2) ; travailler en décimètres pour obtenir des litres directement (1 dm³ = 1 L).

#### Solution

Le diamètre intérieur est 40 cm, donc le rayon vaut $r = 20$ cm $= 2$ dm ; la hauteur intérieure vaut $h = 15$ cm $= 1{,}5$ dm. Le volume du cylindre est :

$$
\begin{aligned}
V &= \pi \times r^2 \times h \\
&= \pi \times 2^2 \times 1{,}5 \\
&= 6\pi \text{ dm}^3
\end{aligned}
$$

Comme $1\ \text{dm}^3 = 1$ litre :

$$V = 6\pi \text{ L} \approx 18{,}8496 \text{ L}$$

$$\boxed{V \approx 18{,}85 \text{ litres (arrondi au centilitre)}}$$

> [!PIEGE]
> Deux erreurs classiques : utiliser le **diamètre** 40 cm au lieu du **rayon** 20 cm dans la formule, et oublier d'élever le rayon au carré. L'arrondi « au centilitre près » (18,85 L = 1 885 cL) correspond à deux décimales en litres.

### Q4
> [!INDICATION]
> Comparer le volume déversé en une semaine (Q2) au volume de la vasque (Q3) : la conclusion doit être une phrase, avec la comparaison explicite.

#### Solution

En une semaine, la fuite déverse 30,24 L dans la vasque (Q2), dont la capacité est d'environ 18,85 L (Q3).

$$30{,}24 > 18{,}85$$

L'évacuation étant fermée, **l'eau débordera de la vasque**. Même si la vasque est vide au départ, elle sera pleine au bout de $\dfrac{18{,}85}{4{,}32} \approx 4{,}4$ jours.

> [!METHODE]
> Une question « va-t-il… ? Justifier » attend : les deux valeurs comparées avec leur source (question d'origine), une inégalité écrite, puis la réponse en phrase. Le calcul du délai de remplissage (≈ 4,4 jours) renforce la justification sans être exigé.

### Q5
> [!INDICATION]
> Pourcentage de diminution = (valeur de départ − valeur d'arrivée) ÷ valeur de départ, multiplié par 100. Identifier les deux valeurs : 165 L (2004) et 148 L (2018).

#### Solution

La consommation passe de 165 L/jour (2004) à 148 L/jour (2018), soit une diminution de $165 - 148 = 17$ L/jour. Le pourcentage de diminution se calcule par rapport à la valeur de départ :

$$\frac{17}{165} \times 100 \approx 10{,}3$$

$$\boxed{\text{Diminution d'environ } 10 \% \text{ entre 2004 et 2018}}$$

> [!PIEGE]
> Le dénominateur est la valeur **de départ** (165, en 2004), pas la valeur d'arrivée : diviser par 148 donnerait ≈ 11,5 %, faux. L'énoncé demande l'arrondi **à l'unité** : ≈ 10 %.

## Bilan

**Méthodes à retenir** :

- **Thalès en configuration papillon** (exercice 1) : deux droites sécantes en E, deux parallèles — écrire la chaîne complète $\dfrac{AE}{BE} = \dfrac{AC}{BD} = \dfrac{CE}{DE}$, remplacer, isoler l'inconnue. Quand une longueur n'est pas directe (DE ici), Pythagore dans le triangle rectangle la fournit ; garder les valeurs exactes jusqu'à l'arrondi final demandé.
- **Vitesse et conversions** (exercice 1 Q4) : $v = d/t$, et le facteur 3,6 entre m/s et km/h ; toute comparaison se conclut par une phrase, avec l'unité.
- **QCM** (exercice 2) : distinguer image et antécédent (lecture à partir des abscisses pour une image, des ordonnées pour un antécédent), ordonner une série avant d'en chercher la médiane (13 valeurs → 7ᵉ), et retenir que les aires de figures semblables vont comme les **carrés** des rapports de longueurs ($k^2 = 9$ pour $k = 3$).
- **Arithmétique** (exercice 3) — Le nombre maximal de paquets identiques est le plus grand diviseur commun des deux effectifs. Les facteurs communs donnent $2^2 \times 3 = 12$. Pour le tirage, diviser le nombre de cartes du type demandé par le nombre **total** de cartes.
- **Calcul littéral et Scratch** (exercice 4) : la double distributivité donne $(x-3)(x+7) = x^2 + 4x - 21$ ; compléter un script en suivant son flux (saisir → calculer → afficher) ; une égalité d'aires où $x^2$ se simplifie ramène au premier degré ($4x = 21$, $x = 5{,}25$), à vérifier contre la contrainte $x > 3$.
- **Grandeurs et pourcentages** (exercice 5) : conversions de durées (86 400 s/jour) et de volumes (1 dm³ = 1 L, 1 mL = 1 cm³) ; cylindre $V = \pi r^2 h$ avec le **rayon** ; pourcentage de diminution rapporté à la valeur **de départ** ($17/165 \approx 10\ \%$).

**Prérequis à revoir si besoin** : théorèmes de Thalès et de Pythagore (configurations et rédaction), priorité des opérations et double distributivité, médiane d'une série ordonnée, décomposition en facteurs premiers, volume du cylindre et conversions d'unités de volume, pourcentages de variation.

**Questions classiques transposables** : la rivière de Thalès (exercice 1) est un grand classique du DNB, sous toutes ses variantes (mesure d'une largeur inaccessible) ; la recherche du plus grand diviseur commun (exercice 3) sert aussi à constituer des lots identiques avec plusieurs types d'objets ; l'aire exprimée en fonction de $x$ avec comparaison à un carré (exercice 4) est un moule récurrent du calcul littéral ; le cylindre qui déborde (exercice 5) combine volume et proportionnalité dans le même esprit que les sujets de fuites ou de remplissage des autres sessions.
