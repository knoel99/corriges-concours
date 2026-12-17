# DNB Générale — Mathématiques — Amérique du Nord 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d7ae70d5cc0fc1e46fbae82bbcc4c534e5a5857e#diff-bca727c681ea7e831d953d708d3f05faec5c177acc7ed9547079f461dab00fbc) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet, série générale, session 2022, Amérique du Nord (sujet 22GENMATAN1, durée 2 h, 100 points). La calculatrice avec mode examen activé est autorisée, la calculatrice sans mémoire « type collège » également ; le dictionnaire est interdit. Le sujet comporte **cinq exercices indépendants** que le candidat peut traiter dans l'ordre qu'il préfère ; toutes les réponses doivent être justifiées, sauf indication contraire, et une trace de recherche est prise en compte si le travail n'est pas terminé.

**Découpage et notions mobilisées** :

- **Exercice 1 — Géométrie (22 points)** : triangle rectangle et théorème de Pythagore, droites parallèles et théorème de Thalès en configuration « papillon », cosinus d'un angle aigu, transformations du plan et effet d'une homothétie sur les aires ;
- **Exercice 2 — QCM (15 points)** : probabilité sur un dé à 20 faces, proportionnalité (ratio), fonction linéaire, décomposition en produit de facteurs premiers, volume d'un prisme droit ;
- **Exercice 3 — Statistiques (20 points)** : pourcentage d'un effectif, étendue, médiane d'une série à effectif pair, moyenne et gestion d'un objectif ;
- **Exercice 4 — Scratch et probabilités (21 points)** : lecture d'un programme (boucle « répéter », instruction conditionnelle, nombre aléatoire), échelle, dénombrement d'affichages et probabilités ;
- **Exercice 5 — Calcul littéral (22 points)** : programme de calcul, formule de tableur, expression littérale, factorisation, parité d'un produit de deux entiers consécutifs.

**Difficulté et gestion du temps** : l'épreuve dure 2 h pour 100 points, soit environ 20 à 25 minutes par exercice. Les exercices 2 et 4 sont **sans justification** : ce sont des points rapides à ne pas laisser filer. L'exercice 1 demande de la rédaction géométrique soignée (théorèmes cités), l'exercice 3 de la méthode (tout convertir en minutes, ranger les valeurs), l'exercice 5 de la rigueur algébrique (factorisation et disjonction de cas). Les questions les plus rentables : Q1–Q3 (calculs directs), tout l'exercice 2, Q11–Q15 (méthodes connues), Q16–Q21 (lecture de programme), Q22–Q27 (calcul littéral classique).

## Exercice 1 — Géométrie (22 points)

Cet exercice enchaîne une étude de deux triangles rectangles qui se croisent en M : calcul de longueurs (Pythagore, Thalès), d'un angle (trigonométrie), puis reconnaissance d'une transformation et comparaison d'aires.

**Rappel de cours.** Dans un triangle rectangle, le théorème de **Pythagore** s'écrit : carré de l'hypoténuse = somme des carrés des deux autres côtés. Deux droites perpendiculaires à une même troisième sont **parallèles**. Le théorème de **Thalès** s'applique lorsque deux droites sécantes sont coupées par deux droites parallèles ; dans la configuration « papillon », les points sont de part et d'autre du point d'intersection. Pour un angle aigu d'un triangle rectangle : $\cos = \frac{\text{adjacent}}{\text{hypoténuse}}$, $\sin = \frac{\text{opposé}}{\text{hypoténuse}}$, $\tan = \frac{\text{opposé}}{\text{adjacent}}$. Enfin, une **homothétie** de rapport $k$ multiplie les longueurs par $|k|$ et les aires par $k^2$.

### Q1

> [!INDICATION]
> Repérer le triangle MHS et l'angle droit codé en H. Quel théorème relie les trois côtés d'un triangle rectangle ?

> [!INDICATION]
> L'hypoténuse est le côté opposé à l'angle droit : ici, c'est [MS].

#### Solution
Le codage de la figure place l'angle droit en H : le triangle MHS est rectangle en H, son hypoténuse est [MS]. D'après le théorème de Pythagore :

$$MS^2 = MH^2 + HS^2$$

On remplace par les données $MS = 13$ cm et $MH = 5$ cm :

$$13^2 = 5^2 + HS^2$$

donc $HS^2 = 169 - 25 = 144$. Une longueur est positive, donc :

$$\boxed{HS = 12\ \text{cm}}$$

> [!METHODE]
> Dans un triangle rectangle, écrire Pythagore avec l'hypoténuse seule d'un côté, puis isoler le carré cherché avant de prendre la racine carrée.

> [!PIEGE]
> Ne pas prendre [MH] pour l'hypoténuse : l'hypoténuse est toujours le côté opposé à l'angle droit, donc le plus long.

### Q2

> [!INDICATION]
> Que peut-on dire de deux droites perpendiculaires à une même troisième ? Regarder les angles droits codés en H et en T.

> [!INDICATION]
> Une fois le parallélisme établi, appliquer le théorème de Thalès aux deux triangles qui se croisent en M.

#### Solution
Les droites (HS) et (AT) sont toutes deux perpendiculaires à la droite (HT) (angles droits codés en H et en T). Deux droites perpendiculaires à une même droite sont parallèles, donc **(HS) // (AT)**.

Les droites (SA) et (HT) se coupent en M, avec M entre S et A et M entre H et T : c'est la configuration de Thalès dite « papillon ». Les triangles MHS et MAT sont en position de Thalès, d'où :

$$\frac{MA}{MS} = \frac{MT}{MH} = \frac{AT}{HS}$$

On connaît $MS = 13$ cm, $MT = 7$ cm, $MH = 5$ cm et $HS = 12$ cm. On utilise l'égalité suivante.

$$\frac{AT}{12} = \frac{7}{5}$$

$$\boxed{AT = 12 \times \frac{7}{5} = 16{,}8\ \text{cm}}$$

> [!METHODE]
> Deux perpendiculaires à une même droite sont parallèles : c'est le pont qui ouvre la configuration de Thalès. Toujours citer les droites parallèles avant d'écrire les rapports.

> [!PIEGE]
> Les rapports de Thalès doivent associer les côtés **homologues** : [AT] correspond à [HS], [MT] à [MH], [MA] à [MS]. Inverser un rapport donne un résultat faux.

### Q3

> [!INDICATION]
> Dans le triangle rectangle MHS, quel rapport trigonométrique relie l'angle en M, le côté adjacent [MH] et l'hypoténuse [MS] ?

#### Solution
Dans le triangle MHS rectangle en H, pour l'angle $\widehat{HMS}$ :

- le côté adjacent est [MH] ;
- l'hypoténuse est [MS].

On utilise donc le cosinus :

$$\cos\left(\widehat{HMS}\right) = \frac{MH}{MS} = \frac{5}{13}$$

La calculatrice donne $\widehat{HMS} \approx 67{,}38°$. Au degré près :

$$\boxed{\widehat{HMS} \approx 67°}$$

On retrouve le même résultat avec le sinus : $\sin\left(\widehat{HMS}\right) = \dfrac{HS}{MS} = \dfrac{12}{13}$.

> [!METHODE]
> SOH-CAH-TOA : choisir le rapport qui fait intervenir les deux longueurs connues et l'angle cherché, puis utiliser la touche inverse ($\arccos$, $\arcsin$ ou $\arctan$) de la calculatrice.

> [!PIEGE]
> Vérifier que la calculatrice est en **degrés** (et non en radians) avant de lire l'angle.

### Q4

> [!INDICATION]
> Comparer la position des points sur les deux droites (S, M, A alignés ; H, M, T alignés) et le rapport d'agrandissement entre les deux triangles.

#### Solution
Le triangle MAT est l'image du triangle MHS par **une homothétie** de centre M. Le rapport vaut $1{,}4$ en valeur absolue (puisque $MT = 1{,}4 \times MH$) et il est négatif avec l'orientation de la figure, car A et S sont de part et d'autre de M, tout comme T et H.

La réponse attendue est : **une homothétie**.

> [!PIEGE]
> Ne pas confondre avec une symétrie centrale : une symétrie centrale conserverait les longueurs, alors qu'ici les longueurs sont multipliées par 1,4.

### Q5

> [!INDICATION]
> Une homothétie de rapport $k$ multiplie les longueurs par $|k|$. Par quoi multiplie-t-elle les aires ?

> [!INDICATION]
> Pour trancher, calculer les deux aires et comparer leur quotient.

#### Solution
L'affirmation est **fausse**.

Le triangle MAT est l'image du triangle MHS par l'homothétie de centre M et de rapport $k = -1{,}4$. Les longueurs sont multipliées par $|k| = 1{,}4$ et les aires par $k^2$.

$$k^2 = (-1{,}4)^2 = 1{,}96$$

Vérification numérique. Le triangle MHS est rectangle en H, donc :

$$
\begin{aligned}
\mathcal{A}_{MHS} &= \frac{MH \times HS}{2} \\
&= \frac{5 \times 12}{2} \\
&= 30\ \text{cm}^2
\end{aligned}
$$

Le triangle MAT est rectangle en T, donc :

$$
\begin{aligned}
\mathcal{A}_{MAT} &= \frac{MT \times AT}{2} \\
&= \frac{7 \times 16{,}8}{2} \\
&= 58{,}8\ \text{cm}^2
\end{aligned}
$$

Or $58{,}8 = 1{,}96 \times 30$ : l'aire du triangle MAT est **1,96 fois** plus grande que celle du triangle MHS, et non 1,4 fois. L'affirmation de l'élève est fausse.

> [!METHODE]
> Si un agrandissement ou une réduction multiplie les longueurs par un coefficient positif $c$, les aires sont multipliées par $c^2$ et les volumes par $c^3$.

> [!PIEGE]
> L'erreur classique est d'appliquer le rapport des longueurs aux aires. Un agrandissement de 1,4 multiplie l'aire par 1,96, presque le double.

## Exercice 2 — Questionnaire à choix multiple (15 points)

Les questions 1 à 5 du sujet sont numérotées ici Q6 à Q10. Sur la copie, indiquer le numéro de la question dans le sujet et la réponse choisie.

Aucune justification n'est attendue : il faut répondre vite et juste. Chaque réponse est tout de même vérifiée ici, pour l'entraînement.

**Rappel de cours.** Probabilité = nombre d'issues favorables divisé par nombre d'issues possibles (équiprobables). Dans un ratio $a : b$, la part totale compte $a + b$ volumes. Une fonction linéaire s'écrit $f(x) = ax$ et vérifie $f(0) = 0$. Un nombre premier n'a que deux diviseurs : 1 et lui-même. Le volume d'un prisme droit vaut aire de la base × hauteur.

### Q6

> [!INDICATION]
> Compter les numéros favorables parmi 1, 2, …, 20, puis diviser par le nombre total d'issues.

#### Solution
Les numéros inférieurs ou égaux à 5 sont 1, 2, 3, 4, 5 : 5 issues favorables sur 20 issues équiprobables.

$$P = \frac{5}{20} = \frac{1}{4}$$

**Réponse B.**

> [!PIEGE]
> « Inférieur ou égal à 5 » inclut 5. S'arrêter à 4 ferait oublier une issue favorable.

### Q7

> [!INDICATION]
> Le mélange compte 1 volume de sirop pour 7 volumes d'eau, donc 8 volumes au total. Quelle fraction représente l'eau ?

#### Solution
La boisson compte $1 + 7 = 8$ volumes, dont 7 d'eau. Pour 560 mL :

$$\text{eau} = 560 \times \frac{7}{8} = 490\ \text{mL}$$

**Réponse D.**

> [!PIEGE]
> Diviser 560 par 7 reviendrait à oublier le sirop. Les 560 mL correspondent aux 8 parts du mélange.

### Q8

> [!INDICATION]
> Une fonction linéaire s'écrit $f(x) = ax$. Utiliser $f\left(\frac{4}{5}\right) = 1$ pour trouver $a$.

#### Solution
$f$ est linéaire, donc $f(x) = ax$. La condition $f\left(\frac{4}{5}\right) = 1$ donne :

$$a \times \frac{4}{5} = 1$$

soit $a = \frac{5}{4}$. Donc :

$$f(x) = \frac{5}{4}x$$

**Réponse C.**

> [!PIEGE]
> Vérifier le sens du quotient : c'est $1 \div \frac{4}{5} = \frac{5}{4}$, et non $\frac{4}{5}$. Tester la réponse trouvée en remplaçant $x$ par $\frac{4}{5}$.

### Q9

> [!INDICATION]
> Décomposer 195 en produit de nombres premiers : commencer par les petits diviseurs (3, 5, …).

#### Solution
$195 = 3 \times 65 = 3 \times 5 \times 13$, et 3, 5, 13 sont premiers.

Les produits $5 \times 39$ et $3 \times 65$ ne conviennent pas (39 et 65 ne sont pas premiers), et $1 \times 100 + 9 \times 10 + 5$ n'est pas un produit.

**Réponse B.**

> [!METHODE]
> Chercher le plus petit nombre premier qui divise le nombre sans reste. Recommencer avec le quotient, éventuellement avec le même diviseur, jusqu'à obtenir 1.

### Q10

> [!INDICATION]
> Identifier la base du prisme (un triangle rectangle) et la hauteur, puis appliquer volume = aire de la base × hauteur.

#### Solution
La base du prisme droit est un triangle rectangle dont les côtés de l'angle droit mesurent 3 cm et 5 cm. Son aire vaut :

$$\mathcal{A}_{\text{base}} = \frac{3 \times 5}{2} = 7{,}5\ \text{cm}^2$$

La hauteur du prisme mesure 8 cm, donc :

$$V = 7{,}5 \times 8 = 60\ \text{cm}^3$$

**Réponse B.**

> [!PIEGE]
> Le volume d'un prisme est le produit de l'aire de la base par la hauteur : ne pas multiplier directement 3 × 5 × 8 = 120, qui est le volume du pavé droit et non celui du prisme triangulaire.

## Exercice 3 — Statistiques (20 points)

Q11 à Q15 correspondent respectivement aux questions 1, 2.a, 2.b, 3.a et 3.b du sujet.

Cet exercice travaille une série de 14 durées quotidiennes : il faut convertir toutes les durées dans la même unité (les minutes), puis mobiliser étendue, médiane et moyenne.

**Rappel de cours.** L'**étendue** est la différence entre la valeur maximale et la valeur minimale. La **médiane** partage la série ordonnée en deux moitiés : pour un effectif impair, c'est la valeur du milieu. Pour un effectif pair, on choisit généralement la moyenne des deux valeurs centrales. La **moyenne** est la somme des valeurs divisée par l'effectif. Les durées du calendrier, en minutes : 50 ; 15 ; 60 ; 100 ; 30 ; 90 ; 40 ; 15 ; 60 ; 90 ; 30 ; 60 ; 60 ; 0.

### Q11

> [!INDICATION]
> Prendre 81 % de 1,6 million, c'est-à-dire multiplier 1 600 000 par $\frac{81}{100}$.

#### Solution
$$1\,600\,000 \times \frac{81}{100} = 1\,296\,000$$

**1 296 000 adolescents** ne respectent pas cette recommandation.

> [!METHODE]
> Calculer un pourcentage d'un effectif : effectif × pourcentage ÷ 100. Ici, 1,6 million = 1 600 000.

### Q12

> [!INDICATION]
> Repérer la plus grande et la plus petite des 14 durées (après conversion en minutes), puis faire la différence.

#### Solution
On convertit les durées en minutes : 50 ; 15 ; 60 ; 100 ; 30 ; 90 ; 40 ; 15 ; 60 ; 90 ; 30 ; 60 ; 60 ; 0.

La plus grande durée est 100 min (1 h 40), la plus petite est 0 min. L'étendue vaut :

$$\text{étendue} = 100 - 0 = 100\ \text{min}$$

$$\boxed{\text{étendue} = 1\ \text{h}\ 40\ \text{min}}$$

> [!PIEGE]
> Comparer des durées écrites dans des unités différentes est une erreur : convertir d'abord toutes les durées en minutes.

### Q13

> [!INDICATION]
> Ranger les 14 durées dans l'ordre croissant. L'effectif est pair : quelle position occupent les deux valeurs centrales ?

#### Solution
On range les 14 durées dans l'ordre croissant :

0 ; 15 ; 15 ; 30 ; 30 ; 40 ; 50 ; 60 ; 60 ; 60 ; 60 ; 90 ; 90 ; 100.

L'effectif 14 est pair. Les 7e et 8e valeurs sont 50 et 60 min. On choisit leur moyenne comme médiane.

$$\boxed{\text{médiane} = \frac{50 + 60}{2} = 55\ \text{min}}$$

> [!METHODE]
> Toute durée comprise entre 50 et 60 min, bornes incluses, convient ici. Au moins 7 des 14 durées lui sont inférieures ou égales et au moins 7 lui sont supérieures ou égales.

> [!PIEGE]
> Ne pas oublier de ranger les valeurs : une médiane calculée sur la série dans l'ordre du calendrier n'a aucun sens.

### Q14

> [!INDICATION]
> Calculer la durée totale des 14 jours, puis la comparer à ce qu'imposerait l'objectif : une heure par jour sur 14 jours.

#### Solution
La durée totale des 14 premiers jours est :

$$50 + 15 + 60 + 100 + 30 + 90 + 40 + 15 + 60 + 90 + 30 + 60 + 60 + 0 = 700\ \text{min}$$

L'objectif est d'au moins une heure de pratique par jour en moyenne, soit :

$$14 \times 60 = 840\ \text{min}$$

Or $700 < 840$ : **il n'a pas atteint son objectif** (700 min au lieu de 840 min, soit 50 min par jour en moyenne).

> [!METHODE]
> « Une heure par jour en moyenne » se traduit par un total minimal : effectif × 60 minutes. Comparer les totaux est plus sûr que de calculer la moyenne, et cela évite les erreurs d'arrondi.

### Q15

> [!INDICATION]
> Calculer le total minimal exigé sur 21 jours, puis retrancher ce qui a déjà été pratiqué sur les 14 premiers jours.

#### Solution
Sur l'ensemble des 21 jours, l'objectif impose au moins :

$$21 \times 60 = 1\,260\ \text{min}$$

Il a déjà pratiqué 700 min sur les 14 premiers jours. La durée minimale à prévoir sur les 7 derniers jours est donc :

$$1\,260 - 700 = 560\ \text{min}$$

$$\boxed{560\ \text{min} = 9\ \text{h}\ 20\ \text{min sur les 7 derniers jours}}$$

> [!PIEGE]
> La question porte sur le total des 7 derniers jours, pas sur une moyenne par jour. Ne pas diviser 560 par 7 : le minimum demandé est un total.

## Exercice 4 — Programme Scratch et probabilités (21 points)

Les questions 1 à 6 du sujet sont numérotées ici Q16 à Q21.

Aucune justification n'est attendue, mais il faut lire précisément le programme : le lutin dessine trois motifs côte à côte, chacun tiré au hasard (croix ou rectangle), et avance de 100 pas après chaque motif.

**Rappel de cours.** Dans Scratch, « répéter $n$ fois » exécute $n$ fois le bloc intérieur. « Si … alors … sinon … » choisit un bloc selon une condition. « Nombre aléatoire entre 1 et $n$ » renvoie un entier de 1 à $n$, chacun avec la même probabilité. Le bloc « rectangle » répète deux fois les déplacements de 60 et 80 pas, chacun suivi d'un quart de tour. Lorsque les cas sont équiprobables, la probabilité d'un événement est le nombre de cas favorables divisé par le nombre de cas possibles.

### Q16

> [!INDICATION]
> Lire les déplacements du bloc « rectangle » (60 pas, puis 80 pas, répétés deux fois). Convertir ensuite les pas en centimètres avec l'échelle donnée.

#### Solution
Le bloc « rectangle » exécute deux fois la même suite d'instructions. Le lutin avance de 60 pas, tourne de 90°, avance de 80 pas et tourne de 90°. Il trace donc un rectangle de **60 pas sur 80 pas**.

À l'échelle de 1 cm pour 20 pas, la largeur vaut $60 \div 20 = 3$ cm et la hauteur vaut $80 \div 20 = 4$ cm. On trace donc un rectangle de **3 cm de large sur 4 cm de haut**.

```text
┌────────┐
│        │
│        │
│        │ 4 cm
│        │
│        │
└────────┘
   3 cm
```

> [!METHODE]
> Échelle : diviser chaque longueur en pas par le nombre de pas qui correspondent à 1 cm (ici 20).

> [!PIEGE]
> Ne pas oublier que le bloc est répété deux fois : un seul passage ne trace que deux côtés, pas le rectangle complet.

### Q17

> [!INDICATION]
> Le lutin avance de 100 pas après chaque motif ; chaque rectangle occupe 60 pas de large. Que reste-t-il entre deux rectangles ?

#### Solution
Après chaque motif, le lutin avance de 100 pas. Chaque rectangle mesure 60 pas de large. Entre le bord droit d'un rectangle et le bord gauche du suivant :

$$d = 100 - 60 = 40\ \text{pas}$$

$$\boxed{d = 40\ \text{pas}}$$

> [!PIEGE]
> La distance entre les rectangles n'est pas 100 pas : 100 pas séparent les points de départ des motifs, et chaque rectangle occupe 60 pas de large.

### Q18

> [!INDICATION]
> Lire la condition de la ligne 5 : combien de valeurs peut prendre le nombre aléatoire, et combien donnent la croix ?

#### Solution
La ligne 5 est « si nombre aléatoire entre 1 et 2 = 1 alors croix ». Les nombres 1 et 2 sont équiprobables, et un seul des deux donne la croix :

$$\boxed{P(\text{croix}) = \frac{1}{2}}$$

> [!METHODE]
> Pour une instruction « nombre aléatoire entre 1 et $n$ », chaque valeur a une probabilité $\frac{1}{n}$ ; il suffit de compter les valeurs qui déclenchent le motif.

### Q19

> [!INDICATION]
> Chaque motif a 2 possibilités et il y a 3 motifs : combien de combinaisons au total ? Les lister méthodiquement.

#### Solution
Chaque motif a 2 possibilités (croix ou rectangle) et il y a 3 motifs, soit $2^3 = 8$ affichages. En notant C une croix et R un rectangle :

```text
C-C-C    ×  ×  ×
C-C-R    ×  ×  ▯
C-R-C    ×  ▯  ×
C-R-R    ×  ▯  ▯
R-C-C    ▯  ×  ×
R-C-R    ▯  ×  ▯
R-R-C    ▯  ▯  ×
R-R-R    ▯  ▯  ▯
```

> [!METHODE]
> Pour énumérer sans oublier de cas, fixer le premier motif, puis le deuxième, puis faire varier le troisième.

### Q20

> [!INDICATION]
> Combien des 8 affichages comportent trois motifs identiques ? Diviser par 8.

#### Solution
Le joueur gagne lorsque les trois motifs sont identiques : C-C-C ou R-R-R, soit 2 affichages favorables sur 8 équiprobables :

$$\boxed{P(\text{gagner}) = \frac{2}{8} = \frac{1}{4}}$$

> [!PIEGE]
> Ne pas s'arrêter aux trois croix. L'affichage avec trois rectangles est lui aussi gagnant.

### Q21

> [!INDICATION]
> Pour que le rectangle ait deux fois plus de chances que la croix, quelle proportion du tirage faut-il donner à chaque motif ? Adapter les bornes du nombre aléatoire et la valeur testée.

#### Solution
Pour que le rectangle ait deux fois plus de chances que la croix, la croix doit correspondre à 1 issue sur 3 et le rectangle à 2 issues sur 3. L'instruction complétée est :

**« nombre aléatoire entre 1 et 3 = 1 »**

(cases complétées : 1, 3, 1). Le nombre 1 donne la croix, de probabilité $\frac{1}{3}$ ; les nombres 2 et 3 donnent le rectangle, de probabilité $\frac{2}{3}$.

> [!METHODE]
> « Deux fois plus de chances » se traduit par un rapport 2 pour 1, soit deux issues sur trois pour le rectangle et une sur trois pour la croix.

> [!PIEGE]
> Avec un tirage de 1 à 4 et le test « = 1 », trois valeurs donneraient un rectangle pour une seule donnant une croix. Il suffit de porter la borne supérieure à 3 en gardant le test « = 1 ».

## Exercice 5 — Programme de calcul (22 points)

Q22 à Q24 correspondent aux questions 1 à 3 de la partie A et Q25 à Q27 aux questions 4 à 6 de la partie B.

Ce programme ajoute au carré du nombre de départ ce même nombre. La partie A fait calculer, observer un tableur et écrire l'expression ; la partie B démontre une propriété générale (produit de deux entiers consécutifs) et la parité du résultat.

**Rappel de cours.** Le carré d'un nombre $x$ est $x \times x$. Une expression littérale décrit un calcul pour n'importe quelle valeur. Factoriser, c'est transformer une somme en produit : $x^2 + x = x(x + 1)$. Un nombre pair s'écrit $2k$ ; le produit de deux entiers consécutifs est toujours pair, car l'un des deux est pair. Dans un tableur, une formule recopiée vers le bas utilise des références relatives (A2 devient A3, etc.).

### Q22

> [!INDICATION]
> Appliquer le programme pas à pas : carré de 15, puis ajout de 15.

#### Solution
Pour 15, le carré vaut $15^2 = 225$, puis on ajoute le nombre de départ :

$$225 + 15 = 240$$

Le nombre obtenu à l'arrivée est bien 240.

> [!PIEGE]
> Ne pas confondre « ajouter le nombre de départ » avec « ajouter 1 » : c'est bien 15 qu'on ajoute, pas 1.

### Q23

> [!INDICATION]
> Regarder ce que contiennent les colonnes A et B, puis écrire le calcul du programme en remplaçant le nombre de départ par la cellule A2.

#### Solution
La colonne A contient le nombre choisi au départ et la colonne B le nombre obtenu. La formule saisie en B2, étirée vers le bas avec des références relatives, est :

**=A2^2+A2**

Elle s'écrit aussi `=A2*A2+A2` ou `=A2*(A2+1)`. La première formule `=A2^2+A2` devient `=A3^2+A3` en B3.

> [!METHODE]
> Dans un tableur, la formule ne contient pas la valeur mais la **référence** de la cellule : c'est ce qui permet de l'étirer vers le bas.

> [!PIEGE]
> Écrire =0^2+0 (avec la valeur au lieu de la référence) donnerait le bon résultat en B2 mais ne s'étirerait pas correctement.

### Q24

> [!INDICATION]
> Traduire chaque étape du programme avec la lettre $x$ : carré, puis ajout du nombre de départ.

#### Solution
Le carré du nombre de départ est $x^2$ ; on ajoute le nombre de départ :

$$\boxed{x^2 + x}$$

### Q25

> [!INDICATION]
> Calculer le résultat du programme pour 9, puis le produit de 9 par l'entier qui le suit, et comparer.

#### Solution
Pour 9, le programme donne :

$$9^2 + 9 = 81 + 9 = 90$$

L'entier qui suit 9 est 10, et :

$$9 \times 10 = 90$$

Les deux résultats sont égaux : l'affirmation est vraie pour 9.

### Q26

> [!INDICATION]
> Partir de l'expression $x^2 + x$ et factoriser par $x$. Que représente alors le second facteur ?

#### Solution
Pour tout nombre entier $x$, le résultat du programme est $x^2 + x$. On factorise par $x$ :

$$x^2 + x = x(x + 1)$$

Or $x + 1$ est l'entier qui suit $x$. Le résultat est donc le produit du nombre de départ par l'entier qui le suit : **l'affirmation est vraie quel que soit l'entier choisi au départ**.

> [!METHODE]
> Pour démontrer une affirmation « pour tout nombre », écrire l'expression littérale, puis la mettre sous la forme annoncée (ici un produit) par factorisation.

### Q27

> [!INDICATION]
> Utiliser la forme factorisée $x(x+1)$ et réfléchir à la parité de deux entiers consécutifs.

> [!INDICATION]
> Distinguer deux cas : $x$ pair, puis $x$ impair.

#### Solution
D'après la question précédente, le résultat s'écrit $x(x + 1)$ : c'est le produit de deux entiers consécutifs, qui ont des parités contraires. L'un des deux facteurs est donc pair.

- Si $x$ est pair, le produit d'un nombre pair par un entier est pair.
- Si $x$ est impair, alors $x + 1$ est pair, et le produit est encore pair.

Dans tous les cas, **le nombre obtenu à l'arrivée est pair**.

> [!METHODE]
> Pour une démonstration de parité, écrire $x = 2k$ (pair) ou $x = 2k + 1$ (impair), ou raisonner sur la forme factorisée en produit.

> [!PIEGE]
> Traiter un seul cas ne suffit pas. La démonstration doit couvrir $x$ pair **et** $x$ impair. On peut aussi utiliser directement le fait que deux entiers consécutifs ont des parités différentes.

## Bilan

**Méthodes à retenir** :

- **Pythagore et Thalès** : identifier l'hypoténuse, écrire le carré, isoler ; deux perpendiculaires à une même droite sont parallèles, ce qui ouvre la configuration papillon de Thalès (Q1–Q2).
- **Trigonométrie** : SOH-CAH-TOA, choisir le rapport des deux longueurs connues, calculatrice en degrés (Q3).
- **Transformations** : une homothétie de rapport $k$ multiplie les longueurs par $|k|$ et les aires par $k^2$ — un agrandissement de 1,4 multiplie l'aire par 1,96 (Q4–Q5).
- **QCM** : en cas d’équiprobabilité, probabilité = nombre de cas favorables / nombre de cas possibles ; ratio $a : b$ = $a + b$ parts ; fonction linéaire $f(x) = ax$ ; facteurs premiers ; volume du prisme = aire de la base × hauteur (Q6–Q10).
- **Statistiques** : convertir toutes les durées dans la même unité ; étendue = max − min ; pour un effectif pair, on peut prendre comme médiane la moyenne des deux valeurs centrales ; objectif « une heure par jour en moyenne » = total minimal (Q11–Q15).
- **Scratch et probabilités** : lire une boucle et une condition, convertir une échelle, énumérer $2^n$ affichages, compter les cas favorables (Q16–Q21).
- **Calcul littéral** : expression littérale, formule de tableur avec référence relative, factorisation $x^2 + x = x(x+1)$, parité d'un produit de deux entiers consécutifs (Q22–Q27).

**Pré-requis à revoir** : théorèmes de Pythagore et de Thalès (et leurs configurations), rapports trigonométriques, effet d'un agrandissement-réduction sur les aires, statistiques de position, lecture d'algorithmes par blocs, distributivité et factorisation, parité.

**Questions classiques transposables** : Q1 (Pythagore direct), Q2 (Thalès papillon), Q3 (cosinus), Q5 (aires et agrandissement), Q12–Q13 (étendue et médiane), Q14–Q15 (objectif et moyenne), Q16–Q21 (programme Scratch et probabilités), Q23 (formule de tableur), Q26–Q27 (factorisation et parité).
