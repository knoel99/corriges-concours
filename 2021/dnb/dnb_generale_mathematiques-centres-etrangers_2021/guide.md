# DNB Générale — Mathématiques — Centres étrangers 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dcceb1630acdedfdafefcff959eb799abb375e17#diff-b9887f659854e14b75951ee2f35424541becfd4fbc8665685538171bd0757581) |

## Présentation du sujet

Épreuve du diplôme national du brevet, série générale, session 2021, centres étrangers (sujet 21GENMATG11) : mathématiques, durée 2 h, 100 points, **calculatrice autorisée** (mode examen actif ou « type collège »). Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix ; l'annexe page 8 est à rendre avec la copie. La qualité de la rédaction et les démarches engagées, même non abouties, sont prises en compte. Justifier les réponses sauf mention contraire. À l'exercice 1, la question 3 demande de détailler les étapes du calcul.

**Découpage et notions mobilisées** :

- **Exercice 1 (24 points)** — questions indépendantes, aucune justification demandée : arithmétique (facteurs premiers), transformations du plan dans un pavage (symétrie axiale, translation, homothétie), calcul fractionnaire (priorités, fraction irréductible), volume de la boule et écriture scientifique, trigonométrie du triangle rectangle et formules de périmètre et d'aire. Les points se ramassent vite : ne pas laisser passer ces questions ;
- **Exercice 2 (21 points)** — probabilités sur un dé (partie 1) puis sur deux dés lancés simultanément (partie 2) : équiprobabilité, événement impossible, tableau à double entrée (annexe), dénombrement d'événements (score 10, multiples de 4, nombres premiers, scores > 7) ;
- **Exercice 3 (16 points)** — programmes de calcul : deux programmes Scratch (captures) et un programme décrit pas à pas ; traduire un programme en expression littérale, la réduire, résoudre une équation produit et une équation du premier degré ;
- **Exercice 4 (19 points)** — géométrie en situation réelle (montée du col de Hardknott à vélo) : dénivelé, perpendicularité et parallélisme, théorème de Thalès, vitesse moyenne et conversion d'unités, notion de pente en pourcentage ;
- **Exercice 5 (20 points)** — fonctions et tarifs de ski : tableau de valeurs (annexe), reconnaissance d'une situation de proportionnalité, association formules ↔ fonctions, équation $h(x) = f(x)$, lecture graphique, comparaison de formules pour un budget et seuil de bascule vers la formule C.

**Difficulté et gestion du temps** : 2 h pour cinq exercices, soit environ 24 minutes par exercice. Les exercices 1 et 2 sont les plus abordables et rapportent 45 points : les traiter en premier est un bon plan. L'exercice 4 demande de la rigueur dans la rédaction (Thalès avec les bons points) et une conversion d'unités sans erreur. L'exercice 5 se termine par des lectures graphiques ; les critères d'identification des droites sont donnés plus bas. **Questions à ne pas manquer** : exercice 1 (toutes, 24 points sans justification), exercice 2 partie 1 (3 questions immédiates), exercice 3 questions 2 et 4a, exercice 4 question 1, exercice 5 questions 1, 2a et 2b.

## Exercice 1 (24 points)

Cinq questions indépendantes qui couvrent les incontournables du programme de troisième. Pour décomposer un entier supérieur à 1, on le divise par un facteur premier et on recommence avec le quotient jusqu'à obtenir 1. Une fraction irréductible est une fraction dont le numérateur et le dénominateur n'ont pas de diviseur commun autre que 1. Le volume d'une boule de rayon $R$ est $V = \dfrac{4}{3}\pi R^3$. Dans un triangle rectangle, $\tan(\text{angle}) = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$, le périmètre est la somme des côtés et l'aire d'un triangle rectangle vaut $\dfrac{\text{produit des côtés de l'angle droit}}{2}$.

### Q1
> [!INDICATION]
> Diviser 360 successivement par les nombres premiers, en commençant par le plus petit (2), tant que la division tombe juste.

#### Solution
$360 = 2 \times 180 = 2^2 \times 90 = 2^3 \times 45$ ; puis 45 n'est plus divisible par 2 : $45 = 5 \times 9 = 5 \times 3^2$. En regroupant :

$$\boxed{360 = 2^3 \times 3^2 \times 5}$$

> [!METHODE]
> Pour vérifier une décomposition, on s'assure que tous les facteurs sont premiers et que leur produit redonne le nombre de départ. Ici, $8 \times 9 \times 5 = 360$.

### Q2
> [!INDICATION]
> Pour a), repérer les sommets qui appartiennent à l'axe (BD). Pour b), reproduire à partir de chaque sommet le déplacement de E vers B.

> [!INDICATION]
> Pour c), comparer les longueurs AI et AM, puis AH et AD. Que devient la taille du triangle ?

#### Solution
a) B et J appartiennent à l'axe (BD) et restent fixes. Le symétrique de E est F. L'image du triangle BEJ est donc le **triangle BFJ**.

b) Pour aller de E à B, on se déplace d’un carreau vers la gauche et d’un carreau vers le bas. Ce même déplacement envoie A sur E, M sur F et H sur M. L'image du triangle AMH est donc le **triangle EFM**.

c) I est le milieu de [AM] et H celui de [AD]. Les distances à A sont donc doublées sur les demi-droites [AI) et [AH). L'**homothétie de centre A et de rapport 2** laisse A fixe, envoie I sur M et H sur D. Elle transforme donc le triangle AIH en AMD.

> [!PIEGE]
> Dans une symétrie d'axe (BD), les points de l'axe ne bougent pas : ne pas « refléter » aussi le point B. Et pour une translation, tous les sommets subissent le même déplacement.

### Q3
> [!INDICATION]
> La multiplication est prioritaire sur l'addition. Simplifier d'abord $\frac{15}{6}$, puis chercher un facteur commun entre le nouveau numérateur et 25.

#### Solution
On calcule d'abord le produit :

$$\begin{aligned}
\frac{15}{6} \times \frac{7}{25} &= \frac{15 \times 7}{6 \times 25}\\
&= \frac{105}{150}\\
&= \frac{7}{10}
\end{aligned}$$

(on simplifie par 15 : $105 = 15 \times 7$ et $150 = 15 \times 10$).

Puis la somme, en mettant les deux fractions au dénominateur 10 :

$$\begin{aligned}
\frac{7}{2} + \frac{7}{10} &= \frac{35}{10} + \frac{7}{10}\\
&= \frac{42}{10}\\
&= \frac{21}{5}
\end{aligned}$$

$$\boxed{\frac{7}{2} + \frac{15}{6} \times \frac{7}{25} = \frac{21}{5}}$$

> [!METHODE]
> Dans un produit de fractions, on peut simplifier un numérateur avec le dénominateur de l'autre fraction. Ici, $\frac{15}{6} = \frac{5}{2}$. On simplifie ensuite 5 avec 25 dans $\frac{5 \times 7}{2 \times 25}$, ce qui donne $\frac{7}{10}$.

### Q4
> [!INDICATION]
> L'énoncé donne un diamètre : commencer par le rayon. On assimile la Lune à une boule. Quelle formule du programme relie rayon et volume ? Comparer ensuite les ordres de grandeur des quatre réponses proposées.

#### Solution
Le rayon de la Lune vaut environ $R = \dfrac{3474}{2} = 1737$ km. Le volume d'une boule de rayon $R$ se calcule ainsi.

$$\begin{aligned}
V &= \frac{4}{3} \times \pi \times R^3\\
&= \frac{4}{3} \times \pi \times 1737^3\\
&\approx 2{,}195 \times 10^{10}\ \text{km}^3
\end{aligned}$$

$$\boxed{\text{Réponse D} : 2{,}2 \times 10^{10}\ \text{km}^3}$$

> [!PIEGE]
> Utiliser le diamètre à la place du rayon multiplie le volume par $2^3 = 8$. On trouverait alors environ $1{,}76 \times 10^{11}$ km³, ce qui correspond à la réponse C. La réponse A vaut $1{,}23 \times 10^{18}$ km³, soit environ 56 millions de fois le volume recherché.

### Q5
> [!INDICATION]
> Vérifier d'abord avec la réciproque de Pythagore que le triangle est bien rectangle en S. Les angles aigus s'obtiennent avec la tangente : identifier, pour chaque angle, le côté opposé et le côté adjacent dans le triangle rectangle en S.

#### Solution
Le triangle RST est rectangle en S avec RS = 10 mm, ST = 24 mm, RT = 26 mm. Vérification par la réciproque du théorème de Pythagore :

$$\begin{aligned}
10^2 + 24^2 &= 100 + 576\\
&= 676\\
&= 26^2
\end{aligned}$$

Angle $\widehat{STR}$ (en T) : côté opposé RS = 10, côté adjacent ST = 24 :

$$\begin{aligned}
\tan \widehat{STR} &= \frac{RS}{ST}\\
&= \frac{10}{24}\\
&\approx 0{,}4167
\end{aligned}$$

$$\widehat{STR} \approx 22{,}6^\circ \approx 23^\circ$$

Angle $\widehat{SRT}$ (en R) : côté opposé ST = 24, côté adjacent RS = 10 :

$$\begin{aligned}
\tan \widehat{SRT} &= \frac{ST}{RS}\\
&= \frac{24}{10}\\
&= 2{,}4
\end{aligned}$$

$$\widehat{SRT} \approx 67{,}4^\circ \approx 67^\circ$$

Somme des angles : $90^\circ + 23^\circ + 67^\circ = 180^\circ$ — cohérent. Périmètre et aire :

$$\mathcal{P} = 10 + 24 + 26 = 60\ \text{mm}$$

$$\begin{aligned}
\mathcal{A} &= \frac{RS \times ST}{2}\\
&= \frac{10 \times 24}{2}\\
&= 120\ \text{mm}^2
\end{aligned}$$

Tableau complété :

$$\begin{array}{c|c|c|c}
\text{Longueurs} & \text{Angles} & \text{Périmètre} & \text{Aire}\\ \hline
RS = 10\ \text{mm} & \widehat{RST} = 90^\circ &  & \\
ST = 24\ \text{mm} & \widehat{STR} \approx 23^\circ & 60\ \text{mm} & 120\ \text{mm}^2\\
RT = 26\ \text{mm} & \widehat{SRT} \approx 67^\circ &  &
\end{array}$$

> [!METHODE]
> Avant toute trigonométrie, identifier l'angle droit et nommer pour chaque angle demandé « opposé / adjacent / hypoténuse ». Pour retrouver un angle à partir de sa tangente, utiliser la touche $\tan^{-1}$ de la calculatrice en mode degrés. Les deux angles aigus sont complémentaires.

## Exercice 2 (21 points) — Partie 1

Un seul dé équilibré à six faces : situation d'équiprobabilité parfaite, la base de tout l'exercice. **Rappel de cours** : lorsque toutes les issues ont la même probabilité, la probabilité d'un événement est $\dfrac{\text{nombre d'issues favorables}}{\text{nombre d'issues possibles}}$.

### Q1
> [!INDICATION]
> Lister simplement les numéros des faces : ce sont les issues de l'expérience.

#### Solution
Les issues possibles sont les numéros des six faces : **1, 2, 3, 4, 5 et 6**.

### Q2
> [!INDICATION]
> Le dé est équilibré : combien d'issues donnent 2, sur combien d'issues possibles ?

#### Solution
Une seule issue (la face 2) sur six possibles :

$$\boxed{P(A) = \frac{1}{6}}$$

### Q3
> [!INDICATION]
> Compter les nombres impairs entre 1 et 6, puis appliquer la formule de l'équiprobabilité.

#### Solution
Les issues favorables sont 1, 3 et 5, soit 3 issues sur 6 :

$$\boxed{P(B) = \frac{3}{6} = \frac{1}{2}}$$

## Exercice 2 (21 points) — Partie 2

Deux dés (rouge et vert) lancés simultanément ; le score est la somme des deux numéros. Le tableau à double entrée de l'annexe est l'outil central : il liste les 36 issues équiprobables. **Rappels de cours** : un événement impossible a pour probabilité 0, un événement certain a pour probabilité 1 ; la probabilité d'un événement est comprise entre 0 et 1 ; sur un tableau à double entrée, chaque case correspond à une issue (couple du numéro du dé rouge et du numéro du dé vert).

### Q1
> [!INDICATION]
> Quelle est la plus grande somme obtenable avec deux dés numérotés de 1 à 6 ? En déduire la nature de l'événement « le score est 13 ».

#### Solution
Le score est la somme de deux entiers compris entre 1 et 6 : il est au plus égal à $6 + 6 = 12$. L'événement C « le score est 13 » ne peut pas se réaliser :

$$\boxed{P(C) = 0}$$

Un tel événement s'appelle un **événement impossible**.

> [!METHODE]
> Relier le nom de l'événement à sa probabilité. Ici, aucune des 36 cases du tableau ne peut contenir le score 13.

### Q2 a)
> [!INDICATION]
> Chaque case du tableau porte la somme du numéro du dé rouge (ligne) et du numéro du dé vert (colonne). Remplir ligne par ligne : les valeurs d'une ligne augmentent de 1 d'une colonne à la suivante.

#### Solution
Tableau complété :

$$\begin{array}{c|cccccc}
\text{Dé rouge}\backslash\text{Dé vert} & 1 & 2 & 3 & 4 & 5 & 6\\ \hline
1 & 2 & 3 & 4 & 5 & 6 & 7\\
2 & 3 & 4 & 5 & 6 & 7 & 8\\
3 & 4 & 5 & 6 & 7 & 8 & 9\\
4 & 5 & 6 & 7 & 8 & 9 & 10\\
5 & 6 & 7 & 8 & 9 & 10 & 11\\
6 & 7 & 8 & 9 & 10 & 11 & 12
\end{array}$$

### Q2 b)
> [!INDICATION]
> Lire le tableau : plus petite case, plus grande case, et vérifier qu'aucun entier intermédiaire ne manque.

#### Solution
Les scores vont de 2 (case (1 ; 1)) à 12 (case (6 ; 6)), et chaque entier intermédiaire apparaît dans le tableau : **les scores possibles sont tous les entiers de 2 à 12**.

### Q3 a)
> [!INDICATION]
> Combien d'issues au total (taille du tableau) ? Combien de cases portent la valeur 10 ? Les repérer systématiquement, sans en oublier (attention aux doublons du type (5 ; 5)).

#### Solution
Il y a $6 \times 6 = 36$ issues équiprobables. Les cases portant 10 sont (4 ; 6), (5 ; 5) et (6 ; 4) : 3 issues favorables.

$$\boxed{P(D) = \frac{3}{36} = \frac{1}{12}}$$

### Q3 b)
> [!INDICATION]
> Les multiples de 4 parmi les scores possibles (2 à 12) sont trois valeurs. Compter les cases de chacune dans le tableau, puis additionner.

#### Solution
Les multiples de 4 parmi les scores 2 à 12 sont 4, 8 et 12. Le tableau donne 3 issues pour le score 4, 5 issues pour le score 8 et 1 issue pour le score 12 :

$$\begin{aligned}
P(E) &= \frac{3 + 5 + 1}{36}\\
&= \frac{9}{36}\\
&= \frac{1}{4}
\end{aligned}$$

$$\boxed{P(E) = \frac{1}{4}}$$

> [!PIEGE]
> Ne pas oublier le score 12 ($6 + 6$) : c'est le seul cas du multiple le plus grand, et il manque souvent dans les dénombrements rapides. De même, ne pas compter deux fois (5 ; 5) pour le score 10 : une seule case porte ce couple.

### Q3 c)
> [!INDICATION]
> Deux dénombrements à faire dans le tableau : d'une part les scores premiers (les lister d'abord), d'autre part les scores strictement supérieurs à 7. Comparer ensuite les deux nombres d'issues favorables.

#### Solution
**Scores premiers** : parmi les entiers de 2 à 12, les nombres premiers sont 2, 3, 5, 7 et 11. Le tableau donne respectivement 1, 2, 4, 6 et 2 issues :

$$1 + 2 + 4 + 6 + 2 = 15\ \text{issues}$$

La probabilité d'obtenir un score premier vaut donc $\dfrac{15}{36} = \dfrac{5}{12}$.

**Scores strictement supérieurs à 7** : 8, 9, 10, 11 et 12, avec respectivement 5, 4, 3, 2 et 1 issues :

$$5 + 4 + 3 + 2 + 1 = 15\ \text{issues}$$

La probabilité d'obtenir un score strictement supérieur à 7 vaut aussi $\dfrac{15}{36} = \dfrac{5}{12}$.

**Les deux probabilités sont égales : le score obtenu a autant de chances d'être un nombre premier que d'être strictement plus grand que 7.**

> [!METHODE]
> « Démontrer que deux probabilités sont égales » = dénombrer chaque événement séparément, puis comparer. Le tableau rend chaque dénombrement immédiat : c'est tout l'intérêt de l'avoir rempli à la question 2a. Un demi-tour du tableau des 36 cases remplace chaque numéro de dé par son complément à 7. Un score $s$ devient donc $14-s$. Cela explique pourquoi les scores 2 et 12 ont le même effectif, de même que 3 et 11, 4 et 10, 5 et 9, 6 et 8.

## Exercice 3 (16 points)

Trois programmes de calcul : deux en Scratch et un décrit pas à pas. **Rappels de cours** : un programme de calcul se traduit en expression littérale en appliquant chaque instruction au nombre de départ $x$ ; une expression se réduit en regroupant les termes en $x$ ; un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul ; pour résoudre une équation du premier degré, on isole $x$ par des opérations identiques des deux côtés.

### Q1 a)
> [!INDICATION]
> Suivre dans l'ordre les blocs qui fixent « Valeur 1 », « Valeur 2 » et « résultat », en prenant 1 pour nombre choisi.

#### Solution
Avec 1 comme nombre de départ, le programme A calcule les valeurs suivantes.

- « Valeur 1 » vaut $1 + 1 = 2$.
- « Valeur 2 » vaut $3 \times 2 = 6$.
- « résultat » vaut $6 - 3 = 3$.

Il affiche pendant 2 s « On obtient 3 ».

### Q1 b)
> [!INDICATION]
> Calculer séparément les deux valeurs obtenues en ajoutant 3 au nombre choisi et en lui soustrayant 5. Tenir compte des signes au moment de les multiplier.

#### Solution
Le programme B calcule le produit $(x+3)(x-5)$ pour le nombre de départ $x$. Avec 2 :

$$(2+3) \times (2-5) = 5 \times (-3) = -15$$

et il affiche pendant 2 s « On obtient −15 ».

> [!PIEGE]
> Le signe : $2 - 5 = -3$, et le produit d'un nombre positif par un nombre négatif est négatif.

### Q2
> [!INDICATION]
> Suivre le programme C instruction par instruction avec $x$ : multiplier par 7, ajouter 3, soustraire le nombre de départ, puis réduire l'expression obtenue.

#### Solution
On choisit $x$. Après « multiplier par 7 » : $7x$. Après « ajouter 3 » : $7x + 3$. Après « soustraire le nombre de départ » :

$$\boxed{7x + 3 - x = 6x + 3}$$

L'expression littérale obtenue à la fin du programme C est $6x + 3$.

### Q3
> [!INDICATION]
> Tester l'affirmation de l'élève programme par programme : lequel des trois donne, quel que soit $x$, une expression qui vaut exactement le triple de $x$ ? Un seul contre-exemple suffit pour éliminer un programme.

#### Solution
**Oui, l'élève a raison.** Pour un nombre de départ $x$, le programme A calcule d'abord $1 + x$, puis $3(1 + x)$. Il soustrait enfin 3.

$$\begin{aligned}
A(x) &= 3(1+x)-3\\
&= 3+3x-3\\
&= 3x
\end{aligned}$$

On obtient donc toujours le triple du nombre de départ.

Les deux autres programmes ne vérifient pas cette propriété : le programme B donne $B(2) = -15$ alors que le triple de 2 est 6, et le programme C donne $C(1) = 6 \times 1 + 3 = 9$ alors que le triple de 1 est 3. L'affirmation porte bien sur un des trois programmes : le programme A.

### Q4 a)
> [!INDICATION]
> Produit de deux facteurs égal à 0 : quelle est la seule façon d'annuler un produit ? Résoudre ensuite chacune des deux équations du premier degré.

#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul.

Pour que $(x+3)(x-5) = 0$, il faut et il suffit que $x+3 = 0$ ou que $x-5 = 0$.

Le premier facteur s'annule pour $x = -3$ et le second pour $x = 5$.

$$\boxed{S = \{-3\ ;\ 5\}}$$

> [!METHODE]
> La forme factorisée permet d'appliquer directement la règle du produit nul. En développant, on perdrait de vue les deux facteurs qui peuvent s'annuler.

### Q4 b)
> [!INDICATION]
> « Le programme B affiche 0 » signifie que l'expression qu'il calcule vaut 0 : quelle question déjà traitée donne les valeurs de départ correspondantes ?

#### Solution
Le programme B affiche « On obtient 0 » lorsque $B(x) = (x+3)(x-5) = 0$, c'est-à-dire, d'après la question 4a, pour :

$$\boxed{x = -3 \ \text{ou} \ x = 5}$$

### Q5
> [!INDICATION]
> « Même résultat » se traduit par une égalité entre les deux expressions littérales trouvées ($6x+3$ pour C, $3x$ pour A). Résoudre l'équation, puis vérifier avec les deux programmes.

#### Solution
On cherche $x$ tel que le programme C affiche le même résultat que le programme A, c'est-à-dire :

$$6x + 3 = 3x$$

On résout par transpositions successives :

$$\begin{aligned}
6x + 3 &= 3x\\
6x - 3x &= -3\\
3x &= -3\\
x &= -1
\end{aligned}$$

Vérification : $C(-1) = 7 \times (-1) + 3 - (-1) = -7 + 3 + 1 = -3$ et $A(-1) = 3 \times (-1) = -3$ — les deux programmes affichent bien le même résultat.

$$\boxed{\text{Le programme C affiche le même résultat que le programme A pour } x = -1}$$

> [!PIEGE]
> Soustraire $(-1)$, c'est ajouter 1 : dans la vérification, $3 - (-1) = 4$, pas $2$. Et l'équation n'a qu'une seule solution ici ($3x = -3$), ne pas en chercher une seconde.

## Exercice 4 (19 points)

Une situation réelle de cyclo-montagne découpée en questions enchaînées. **Rappels de cours** : deux droites perpendiculaires à une même droite sont parallèles entre elles ; dans le triangle ACE, si B appartient à [AC], D à [AE] et (BD) est parallèle à (CE), le théorème de Thalès donne $\dfrac{AD}{AE} = \dfrac{AB}{AC} = \dfrac{DB}{EC}$. Dans le triangle ADB rectangle en B, l'hypoténuse est [AD]. Le théorème de Pythagore donne $AB^2 = AD^2 - DB^2$.

La vitesse moyenne vérifie $v = \dfrac{d}{t}$, d'où $t = \dfrac{d}{v}$, avec une attention particulière aux conversions (m ↔ km, heures ↔ minutes) ; la pente d'une route est le rapport $\dfrac{\text{dénivelé}}{\text{longueur horizontale}}$, exprimé en pourcentage.

### Q1
> [!INDICATION]
> Le dénivelé parcouru est la différence entre l'altitude d'arrivée et l'altitude de départ : les deux valeurs sont dans l'énoncé.

#### Solution
Le dénivelé est la différence d'altitude entre le sommet E (393 m) et le départ A (251 m) :

$$\boxed{EC = 393 - 251 = 142\ \text{m}}$$

### Q2 a)
> [!INDICATION]
> Comparer (DB) et (EC) à une même troisième droite : que sait-on de (DB) par rapport à (AB), sachant que A, B et C sont alignés ? Citer la propriété du cours.

#### Solution
Les droites (DB) et (EC) sont toutes deux perpendiculaires à la droite (AC) :
- (DB) est perpendiculaire à (AB) et A, B, C sont alignés, donc (DB) est perpendiculaire à (AC) ;
- (CE) est perpendiculaire à (AC) d'après l'énoncé.

Or, si deux droites sont perpendiculaires à une même troisième, alors elles sont parallèles entre elles :

$$\boxed{(DB) \parallel (EC)}$$

### Q2 b)
> [!INDICATION]
> Le parallélisme vient d'être démontré : quelle configuration de triangle permet de relier AD, AE, DB et EC ? Écrire le théorème de Thalès avec les bons points, puis isoler AE. Enfin, ne pas oublier que DE = AE − AD.

#### Solution
Dans le triangle ACE, B est un point du côté [AC], D est un point du côté [AE] et les droites (BD) et (EC) sont parallèles (question 2a). D'après le théorème de Thalès :

$$\frac{AD}{AE} = \frac{DB}{EC}$$

d'où, en isolant AE :

$$\begin{aligned}
AE &= AD \times \frac{EC}{DB}\\
&= 51{,}25 \times \frac{142}{11{,}25}\\
&\approx 646{,}89\ \text{m}
\end{aligned}$$

Comme D appartient au segment [AE] :

$$\begin{aligned}
DE &= AE - AD\\
&\approx 646{,}89 - 51{,}25\\
&\approx 595{,}64\ \text{m}
\end{aligned}$$

$$\boxed{DE \approx 596\ \text{m}}$$

> [!PIEGE]
> Comparer les côtés correspondants du petit triangle ADB et du grand triangle AEC, toujours dans le même ordre. Une erreur classique est d'écrire $\frac{AD}{DE}$ au lieu de $\frac{AD}{AE}$ — la distance demandée (DE) s'obtient ensuite par soustraction, pas directement par Thalès.

### Q3
> [!INDICATION]
> Utiliser $t = \frac{d}{v}$ avec des unités cohérentes (km et heures, ou m et minutes). Convertir le temps obtenu en minutes, arrondir à la minute, puis ajouter à l'heure de départ.

#### Solution
Avec $d = 596\ \text{m} = 0{,}596\ \text{km}$ et $v = 8\ \text{km/h}$ :

$$\begin{aligned}
t &= \frac{d}{v}\\
&= \frac{0{,}596}{8}\\
&= 0{,}0745\ \text{h}
\end{aligned}$$

Conversion en minutes ($0{,}0745 \times 60$) :

$$t = 4{,}47\ \text{min}$$

Arrondi à la minute, le trajet dure 4 min. Aurélie part à 9 h 55 du point D :

**Elle arrivera au point E vers 9 h 59.**

> [!PIEGE]
> Conserver la valeur exacte jusqu'à l'arrondi final. La partie décimale de la durée vaut $0{,}47 \times 60 = 28{,}2$ secondes. Comme elle est inférieure à 30 secondes, on arrondit à 4 minutes. Arrondir d'abord à 4,5 minutes risquerait de faire conclure à tort à une arrivée à 10 h 00.

### Q4
> [!INDICATION]
> La pente demande le dénivelé (EC, connu) et la longueur horizontale (AC, inconnue). Par quel théorème obtenir AB d'abord, dans le triangle ADB ? Puis relier AC à AB par Thalès, comme à la question 2b — et constater que le rapport final ne dépend que de DB et AB.

#### Solution
La pente est le rapport du dénivelé à la longueur horizontale parcourue, c'est-à-dire ici $\dfrac{EC}{AC}$. Le théorème de Thalès permet de calculer ce rapport à partir du triangle ADB.

Le triangle ADB est rectangle en B : d'après le théorème de Pythagore,

$$\begin{aligned}
AB^2 &= AD^2 - DB^2\\
&= 51{,}25^2 - 11{,}25^2\\
&= 2626{,}5625 - 126{,}5625\\
&= 2500
\end{aligned}$$

$$AB = 50\ \text{m}$$

Comme à la question 2b, les droites (AC) et (AE) sont sécantes en A et les droites (BD) et (EC) sont parallèles. Le théorème de Thalès donne alors

$$\frac{EC}{AC} = \frac{DB}{AB}$$

La pente vaut donc :

$$\begin{aligned}
\text{pente} &= \frac{EC}{AC}\\
&= \frac{DB}{AB}\\
&= \frac{11{,}25}{50}\\
&= 0{,}225
\end{aligned}$$

$$\boxed{\text{pente} = 0{,}225 = 22{,}5\ \%}$$

> [!METHODE]
> Comme [AD] est l'hypoténuse, on soustrait $DB^2$ à $AD^2$ pour obtenir $AB^2$. Le parallélisme permet ensuite d'utiliser le petit triangle pour calculer la pente de toute la route.

## Exercice 5 (20 points)

Trois formules tarifaires modélisées par trois fonctions : linéaire, affine et constante. **Rappels de cours** : une fonction linéaire $x \mapsto ax$ traduit une situation de proportionnalité de coefficient $a$, sa représentation graphique est une droite passant par l'origine ; une fonction affine $x \mapsto ax + b$ a pour représentation une droite coupant l'axe des ordonnées au point de coordonnées $(0\,;\,b)$ ; une fonction constante $x \mapsto c$ a pour représentation une droite horizontale ; résoudre $h(x) = f(x)$ donne l'abscisse du point d'intersection des deux droites correspondantes. À nombre de journées égal, la formule la moins chère correspond à la droite la plus basse.

### Q1
> [!INDICATION]
> Appliquer chaque formule à 2, 6 et 10 journées : produit pour la formule A, somme d'un forfait et d'un produit pour la formule B, valeur fixe pour la formule C.

#### Solution
Formule A : $36{,}5 \times 2 = 73$ €, $36{,}5 \times 6 = 219$ €, $36{,}5 \times 10 = 365$ €. Formule B : $90 + 18{,}5 \times 2 = 127$ €, $90 + 18{,}5 \times 6 = 201$ €, $90 + 18{,}5 \times 10 = 275$ €. Formule C : 448,50 € dans les trois cas. Les montants du tableau sont en euros.

$$\begin{array}{l|ccc}
\text{Journées de ski} & 2 & 6 & 10\\ \hline
\text{Formule A} & 73 & 219 & 365\\
\text{Formule B} & 127 & 201 & 275\\
\text{Formule C} & 448{,}50 & 448{,}50 & 448{,}50
\end{array}$$

> [!PIEGE]
> Pour la formule B, ne pas oublier d'ajouter les 90 € d'abonnement à chaque colonne : la ligne B vérifie $127 - 90 = 37 = 18{,}5 \times 2$ — un rapide contrôle comme celui-ci évite les erreurs de calcul.

### Q2 a)
> [!INDICATION]
> Relire les définitions : quelle forme d'expression correspond à une situation de proportionnalité ? Examiner le terme constant de $f$ et la forme de $g$.

#### Solution
La fonction $h(x) = 36{,}5x$ est une fonction **linéaire** : le montant à payer est proportionnel au nombre de journées de ski, de coefficient 36,5 (chaque journée supplémentaire coûte exactement 36,50 €, et 0 journée coûte 0 €).

Les fonctions $f$ et $g$ ne représentent pas de situation de proportionnalité : $f(x) = 90 + 18{,}5x$ comporte un terme constant 90 (0 journée coûte 90 €), et $g$ est constante ($g(x) = 448{,}5$ quel que soit $x$).

### Q2 b)
> [!INDICATION]
> Relier chaque expression à sa description tarifaire : coefficient de $x$ = prix par journée, terme constant ou valeur fixe = abonnement.

#### Solution
- $h(x) = 36{,}5x$ correspond à la **formule A** (36,50 € par journée de ski, sans abonnement) ;
- $f(x) = 90 + 18{,}5x$ correspond à la **formule B** (90 € d'abonnement « SkiPlus », puis 18,50 € par journée) ;
- $g(x) = 448{,}5$ correspond à la **formule C** (abonnement « SkiTotal » unique de 448,50 €).

### Q2 c)
> [!INDICATION]
> « Montant identique » se traduit par une équation entre les expressions des formules A et B. Isoler les termes en $x$ d'un côté, résoudre, et interpréter le résultat en journées de ski.

#### Solution
On cherche $x$ tel que le montant de la formule A égale celui de la formule B, c'est-à-dire $h(x) = f(x)$ :

$$\begin{aligned}
36{,}5x &= 90 + 18{,}5x\\
36{,}5x - 18{,}5x &= 90\\
18x &= 90\\
x &= \frac{90}{18}\\
x &= 5
\end{aligned}$$

**Les formules A et B coûtent le même montant pour 5 journées de ski** (chaque formule coûte alors $36{,}5 \times 5 = 182{,}50$ €).

> [!METHODE]
> L'équation $h(x) = f(x)$ a une interprétation graphique : sa solution est l'abscisse du point d'intersection des deux droites. C'est le pont entre la question 2c (calcul) et la question 3 (lecture graphique).

### Q3 a)
> [!INDICATION]
> Repérer la droite horizontale et les points où les deux autres droites coupent l'axe des ordonnées. Comparer ces ordonnées aux prix pour zéro journée.

#### Solution
- La droite $(d_1)$, horizontale à 448,50 €, représente **$g$** (formule C).
- La droite $(d_2)$ passant par l'origine représente **$h$** (formule A).
- La droite $(d_3)$ coupant l'axe des ordonnées à 90 représente **$f$** (formule B).

> [!PIEGE]
> Les fonctions $f$ et $h$ sont toutes deux croissantes. Les prix sont égaux pour 5 journées. Au-delà, $h$ dépasse $f$ car chaque journée supplémentaire coûte 36,50 € avec la formule A et 18,50 € avec la formule B.

### Q3 b)
> [!INDICATION]
> Suivre l'horizontale d'ordonnée 320. Jusqu'à quelle abscisse entière peut-on aller en restant sur cette horizontale ou en dessous avec au moins une des trois formules ?

#### Solution
Sur le graphique, l'horizontale d'ordonnée 320 coupe $(d_2)$ entre 8 et 9 journées et $(d_3)$ entre 12 et 13 journées. La droite $(d_1)$ est au-dessus du budget.

On peut vérifier la lecture aux journées entières qui encadrent chaque intersection.

- Avec la formule A, 8 journées coûtent $8 \times 36{,}5 = 292$ € et 9 journées coûteraient 328,50 €.
- Avec la formule B, 12 journées coûtent $90 + 12 \times 18{,}5 = 312$ € et 13 journées coûteraient 330,50 €.
- L'abonnement C coûte 448,50 € et dépasse donc le budget.

$$\boxed{\text{Marin peut skier au maximum 12 journées, en choisissant la formule B}}$$

> [!METHODE]
> Pour un tarif à la journée, diviser le budget (diminué de l'abonnement éventuel) par le prix par journée, puis prendre l'**entier inférieur** : on ne paye pas une journée incomplète. Un contrôle par le coût exact de l'entier trouvé (et de l'entier suivant) sécurise la réponse.

### Q3 c)
> [!INDICATION]
> Repérer les deux intersections de la droite horizontale avec les autres droites. À partir de quelle abscisse entière est-elle en dessous des deux autres ?

#### Solution
La droite $(d_1)$ passe sous $(d_2)$ entre 12 et 13 journées, puis sous $(d_3)$ entre 19 et 20 journées. C'est donc la seconde intersection, d'abscisse voisine de 19,4, qui fixe le seuil. La première abscisse entière au-delà de ce point est 20.

**À partir de 20 journées de ski, la formule C est avantageuse.**

> [!PIEGE]
> Pour 19 journées, la formule B coûte encore $90 + 19 \times 18{,}5 = 441{,}50$ €, soit moins que les 448,50 € de la formule C. Pour 20 journées, la formule B passe à 460 €.

## Bilan

- **Exercice 1** : les questions sans justification du brevet sont des points rapides — connaître par cœur décomposition en facteurs premiers (divisions successives), priorités opératoires et réduction de fraction, volume de la boule $V = \frac{4}{3}\pi R^3$ avec conversion diamètre → rayon, contrôle d'ordre de grandeur en écriture scientifique, trigonométrie du triangle rectangle ($\tan = \frac{\text{opposé}}{\text{adjacent}}$) et vérification par la somme des angles ; pour les transformations, raisonner sur les sommets (points fixes, déplacement, agrandissement).
- **Exercice 2** : toute situation d'équiprobabilité se ramène à $\frac{\text{favorables}}{\text{possibles}}$ ; le tableau à double entrée des deux dés (36 issues) est l'outil qui rend immédiats tous les dénombrements (score 10, multiples de 4, premiers, scores > 7) ; un événement impossible a une probabilité nulle.
- **Exercice 3** : traduire un programme de calcul en expression littérale, la réduire ($7x + 3 - x = 6x + 3$), puis équations : l'équation produit $(x+3)(x-5) = 0$ se résout sans développer (produit nul ⇔ un facteur nul), l'équation $6x + 3 = 3x$ par transpositions ; toujours vérifier la solution en la réinjectant dans les programmes.
- **Exercice 4** : enchaînement type des problèmes de géométrie en situation : différence d'altitudes (dénivelé), « deux perpendiculaires à une même droite sont parallèles », théorème de Thalès bien écrit (rapports de longueurs de côtés correspondants), théorème de Pythagore pour calculer un côté de l'angle droit, $t = \frac{d}{v}$ avec conversion d'unités, pente $= \frac{\text{dénivelé}}{\text{longueur horizontale}}$ en pourcentage.
- **Exercice 5** : reconnaître linéaire (proportionnalité, droite par l'origine), affine (ordonnée à l'origine $b$) et constante (horizontale) ; « même montant » → équation $h(x) = f(x)$. Pour le budget de la question 3b, retenir la dernière journée entière accessible. Pour le seuil de la question 3c, retenir la première journée entière où la droite du forfait est sous les deux autres.
