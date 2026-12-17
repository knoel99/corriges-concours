# DNB Générale — Mathématiques — Centres étrangers 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/be2933b9bebef4402edf3ed06baa892ae829053b#diff-b46b448507062dca632d097c068361a95e2f0515a60e0fb07e2d67db23526c54) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centres étrangers (code 24GENMATG11, durée 2 h 00, 100 points, 8 pages, annexe page 8 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire, « type collège ») est autorisée. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiple de cinq questions : écriture scientifique, vitesse moyenne, probabilité sur une roue à secteurs, statistiques (médiane, moyenne, étendue), fraction d'un paiement échelonné ;
- **Exercice 2 (20 points)** — deux circuits d'entraînement : durée d'un tour, décompositions en produit de facteurs premiers, multiples communs et PPCM ;
- **Exercice 3 (20 points)** — un programme de calcul (partie A, script à compléter en annexe) et la fonction $g(x) = x^2 - x - 2$ (partie B : factorisation, équation produit nul, antécédents, représentation graphique) ;
- **Exercice 4 (16 points)** — géométrie dans le plan : réciproque de Pythagore, trigonométrie, théorème de Thalès, homothétie ;
- **Exercice 5 (24 points)** — un cône (chapeau de sorcier) : théorème de Pythagore, circonférence de la base, proportionnalité arc/angle pour le patron, volume du cône, réduction au milieu de la hauteur.

**Notions du programme mobilisées** : écriture scientifique et vitesse moyenne (cycle 4) ; statistiques et probabilités simples ; arithmétique (facteurs premiers, multiples communs) ; calcul littéral et équations produit nul ; fonctions (programme de calcul, images, antécédents et lecture graphique) ; théorème de Pythagore et sa réciproque, cosinus, théorème de Thalès, homothétie ; grandeurs et mesures (circonférence, volume du cône, proportionnalité).

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 20 à 25 minutes par exercice. L'exercice 1 est un QCM rapide (environ 2 minutes par question, aucune justification demandée) : on l'enchaîne sans s'y attarder. L'exercice 2 enchaîne des calculs directs et une recherche de multiples communs. Dans l'exercice 3, suivre les deux branches du programme avant de faire le lien avec la fonction $g$. Dans l'exercice 4, la Q1 sert au calcul du cosinus en Q2. On peut appliquer le théorème de Thalès en Q3 indépendamment du calcul de l'angle. L'exercice 5 mélange géométrie du cône et proportionnalité. **Questions abordables à ne pas laisser passer** : tout l'exercice 1, les Q1 et Q2 de l'exercice 2, la Q3b de l'exercice 2 en listant les multiples, les Q1–Q2 de la partie A et la Q1 de la partie B de l'exercice 3, la Q1 de l'exercice 4, la Q1 et la Q3a de la partie A de l'exercice 5.

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, quatre réponses sont proposées, une seule est exacte ; aucune justification n'est demandée sur la copie. **Rappel de cours** : l'écriture scientifique d'un nombre strictement positif s'écrit $a \times 10^n$ avec $1 \le a < 10$ et $n$ entier ; la vitesse moyenne vaut $v = \frac{d}{t}$ (attention aux unités) ; dans une situation d'équiprobabilité, la probabilité d'un événement est $\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$ ; la médiane d'une série triée d'effectif impair est sa valeur centrale, la moyenne est la somme divisée par l'effectif, l'étendue est la différence entre les valeurs extrêmes ; une fraction d'un reste se calcule en multipliant les fractions.

### Q1
> [!INDICATION]
> Pour un nombre positif non nul, l'écriture scientifique $a \times 10^n$ vérifie $1 \le a < 10$.

> [!INDICATION]
> Transformer 0,193 en un nombre entre 1 et 10 : par quelle puissance de 10 faut-il le multiplier, et que devient alors la puissance de 10 globale ?

#### Solution

$$
0{,}193 \times 10^{-100} = 1{,}93 \times 10^{-1} \times 10^{-100}
$$

$$\boxed{0{,}193 \times 10^{-100} = 1{,}93 \times 10^{-101}}$$

**Réponse : $1{,}93 \times 10^{-101}$** (deuxième proposition).

### Q2
> [!INDICATION]
> Pour obtenir $v = \frac{d}{t}$ en km/h avec une distance en kilomètres, exprimer la durée en heures. Quelle fraction d'heure représentent 42 min ?

> [!INDICATION]
> Effectuer le quotient et arrondir au dixième de km/h.

#### Solution

$5$ h $42$ min $= 5 + \frac{42}{60}$ h $= 5{,}7$ h. La vitesse moyenne est :

$$
\begin{aligned}
v &= \frac{d}{t}\\
&= \frac{480}{5{,}7}\\
&\approx 84{,}21\ \text{km/h}
\end{aligned}
$$

arrondie au dixième :

$$\boxed{v \approx 84{,}2\ \text{km/h}}$$

**Réponse : 84,2.**

> [!PIEGE]
> 5 h 42 min n'est pas égal à 5,42 h : 42 min = 42/60 h = 0,7 h, pas 0,42 h.

### Q3
> [!INDICATION]
> Noter $n$ le nombre total de secteurs de la roue et $k$ le nombre de secteurs portant déjà le nombre 2. Quelle est la probabilité que la flèche désigne un secteur donné ?

> [!INDICATION]
> Si l'on écrit 2 dans le secteur effacé, combien de secteurs portent 2 ? Et si l'on écrit 1, ou si l'on laisse le secteur vide ? Comparer chaque probabilité obtenue à $\frac{3}{5}$.

#### Solution

La roue compte 15 secteurs équiprobables, dont 8 portent déjà le nombre 2. En écrivant 2 dans le secteur effacé, on obtient 9 secteurs favorables. La probabilité cherchée vaut alors

$$
\frac{9}{15} = \frac{3}{5}.
$$

**Oui, en écrivant le nombre 2** (deuxième proposition).

### Q4
> [!INDICATION]
> Trier la liste par ordre croissant. Combien de valeurs contient-elle ? Quelle est la valeur centrale (médiane) ?

> [!INDICATION]
> Calculer aussi la moyenne (somme des valeurs divisée par l'effectif) et l'étendue (valeur max − valeur min), puis conclure pour le nombre 5.

#### Solution

Liste triée par ordre croissant : $1\ ;\ 3\ ;\ 5\ ;\ 10\ ;\ 10\ ;\ 11\ ;\ 17$ (7 valeurs).

$$
\begin{aligned}
\text{moyenne} &= \frac{5+1+3+10+17+11+10}{7}\\
&= \frac{57}{7}\\
&\approx 8{,}14
\end{aligned}
$$

La médiane est la 4e valeur : $10$. L'étendue est $17 - 1 = 16$.

Le nombre 5 n'est ni la médiane (10), ni la moyenne ($\frac{57}{7}$), ni l'étendue (16) :

$$\boxed{\text{Le nombre 5 ne représente rien de particulier.}}$$

**Réponse : « Rien de particulier ».**

> [!PIEGE]
> Ne pas confondre médiane et moyenne : ici la médiane vaut 10 (et 10 apparaît deux fois, ce qui n'en fait pas la moyenne). Le nombre 5, 3e valeur de la liste triée, n'a aucun statut particulier.

### Q5
> [!INDICATION]
> Quelle fraction du prix reste-t-il à payer après le versement de $\frac{1}{5}$ ?

> [!INDICATION]
> Ce reste est partagé en 3 paiements égaux : quelle fraction du prix total vaut un seul paiement ?

#### Solution

Léa paie $\frac{1}{5}$ du prix à la réservation. Le reste vaut :

$$
1 - \frac{1}{5} = \frac{4}{5}
$$

Ce reste est payé en trois paiements d'un même montant, donc chacun vaut :

$$
\frac{1}{3} \times \frac{4}{5} = \boxed{\frac{4}{15}}
$$

**Réponse : $\frac{4}{15}$ du prix du vélo.**

## Exercice 2 (20 points) — deux circuits d'entraînement

**Rappel de cours** : un circuit « commence à l'exercice 1 et se termine en revenant à l'exercice 1 », donc chaque exercice est suivi d'un repos, y compris le dernier. Pour décomposer un entier en produit de facteurs premiers, on le divise successivement par les nombres premiers (2, 3, 5, 7…) jusqu'à obtenir 1. Le plus petit multiple commun strictement positif de deux entiers positifs non nuls est appelé leur PPCM.

### Q1
> [!INDICATION]
> Un tour du circuit 1 comporte 5 exercices de 40 s et 5 repos de 16 s (le dernier repos ramène à l'exercice 1). Faire la somme.

> [!INDICATION]
> Même démarche pour le circuit 2 : 10 exercices de 30 s et 10 repos de 5 s.

#### Solution

Circuit 1 (5 exercices de 40 s, suivis chacun de 16 s de repos) :

$$
\begin{aligned}
5 \times 40 + 5 \times 16 &= 200 + 80\\
&= 280
\end{aligned}
$$

$$\boxed{\text{Le circuit 1 s'effectue en } 280 \text{ secondes.}}$$

Circuit 2 (10 exercices de 30 s, suivis chacun de 5 s de repos) :

$$
\begin{aligned}
10 \times 30 + 10 \times 5 &= 300 + 50\\
&= 350
\end{aligned}
$$

$$\boxed{\text{Le circuit 2 s'effectue en } 350 \text{ secondes.}}$$

### Q2
> [!INDICATION]
> Décomposer 280 par divisions successives par 2, puis par 5, puis par 7.

> [!INDICATION]
> Faire de même pour 350. Vérifier en développant chaque produit.

#### Solution

$$
\begin{aligned}
280 &= 2 \times 140\\
&= 2^2 \times 70\\
&= 2^3 \times 35\\
&= 2^3 \times 5 \times 7
\end{aligned}
$$

$$
\boxed{280 = 2^3 \times 5 \times 7}
$$

$$
\begin{aligned}
350 &= 2 \times 175\\
&= 2 \times 5 \times 35\\
&= 2 \times 5^2 \times 7
\end{aligned}
$$

$$
\boxed{350 = 2 \times 5^2 \times 7}
$$

### Q3a
> [!INDICATION]
> Camille est au départ de son circuit aux instants multiples de la durée d'un tour. 2 800 est-il un multiple de 280 ? Combien de tours a-t-elle accomplis ?

> [!INDICATION]
> Même question pour Dominique avec 350 : 2 800 est-il un multiple de 350 ? Où se trouve-t-elle ?

#### Solution

Un tour du circuit 1 dure 280 s : aux instants multiples de 280 s, Camille est au départ du circuit 1. Or :

$$
2800 = 10 \times 280
$$

donc après 2 800 s, Camille a terminé 10 tours et se trouve **au départ du circuit 1**.

De même, un tour du circuit 2 dure 350 s et :

$$
2800 = 8 \times 350
$$

donc après 2 800 s, Dominique a terminé 8 tours et se trouve **au départ du circuit 2**.

### Q3b
> [!INDICATION]
> Les deux personnes doivent avoir terminé un nombre entier de tours. Quel multiple commun des deux durées faut-il chercher pour obtenir leur premier retour après le départ ?

> [!INDICATION]
> Comparer les décompositions de la Q2. Quels facteurs faut-il ajouter à celle de 280 pour obtenir un multiple de 350 ? Convertir ensuite la durée en minutes et secondes.

#### Solution

Le premier retour simultané de Camille et Dominique au départ correspond au plus petit multiple commun strictement positif (PPCM) de 280 et de 350. D'après la Q2, la décomposition de tout multiple positif de 280 contient déjà les facteurs $2^3$, $5$ et $7$. Pour obtenir aussi un multiple de 350, il faut et il suffit d'avoir au moins deux facteurs $5$ au total. On obtient donc

$$
\begin{aligned}
\text{PPCM}(280, 350) &= 2^3 \times 5^2 \times 7\\
&= 1400
\end{aligned}
$$

$$
1400 \text{ s} = 23 \text{ min } 20 \text{ s}
$$

$$\boxed{\text{Il faut } 1\,400 \text{ secondes, soit } 23 \text{ min } 20 \text{ s.}}$$

> [!METHODE]
> Pour vérifier le premier retour, on peut aussi lister les multiples strictement positifs de 350 dans l’ordre. Parmi 350, 700, 1 050 et 1 400, le premier multiple de 280 est $1\,400 = 5 \times 280$.

## Exercice 3 (20 points) — programme de calcul et fonction $g$

**Rappel de cours** : un programme de calcul définit une fonction de la variable « nombre de départ ». Une équation produit nul $A \times B = 0$ équivaut à $A = 0$ ou $B = 0$. Les antécédents de 0 se lisent sur l'axe des abscisses aux points où la courbe rencontre cet axe.

**Partie A — Le programme de calcul.** On soustrait 2 au nombre de départ dans la branche de gauche et on ajoute 1 à ce même nombre dans la branche de droite. On multiplie ensuite les deux résultats.

### Q1
> [!INDICATION]
> Faire partir les deux branches du nombre 5. Quelle opération relie les deux résultats ?

#### Solution

En choisissant 5 comme nombre de départ :

$$
\begin{aligned}
5 - 2 &= 3\\
5 + 1 &= 6\\
3 \times 6 &= 18
\end{aligned}
$$

$$\boxed{\text{Le résultat final est } 18.}$$

### Q2
> [!INDICATION]
> Écrire 2 et 1 sous forme de fractions de dénominateur 2 pour effectuer les deux calculs à partir de $-\frac{3}{2}$.

> [!INDICATION]
> Repérer le signe de chaque facteur avant de les multiplier.

#### Solution

En choisissant $-\frac{3}{2}$ comme nombre de départ :

$$
\begin{aligned}
-\frac{3}{2} - 2 &= -\frac{7}{2}\\
-\frac{3}{2} + 1 &= -\frac{1}{2}\\
\left(-\frac{7}{2}\right) \times \left(-\frac{1}{2}\right) &= \frac{7}{4}
\end{aligned}
$$

$$\boxed{\text{Le résultat final est } \frac{7}{4}.}$$

> [!PIEGE]
> L'addition de 1 s'effectue sur le nombre de départ $-\frac{3}{2}$. Si l'on ajoute 1 au résultat de la soustraction, on enchaîne les deux branches au lieu de les calculer séparément.

### Q3
> [!INDICATION]
> La ligne 2 enregistre le nombre choisi dans `réponse`. Quels nombres faut-il soustraire et ajouter aux lignes 3 et 4 ?

> [!INDICATION]
> Quelles variables contiennent les deux résultats à multiplier dans le bloc « dire » ?

#### Solution

Les lignes 3 à 5 du script Scratch se complètent ainsi.

- Ligne 3 — mettre `a` à `réponse - 2`.
- Ligne 4 — mettre `b` à `réponse + 1`.
- Ligne 5 — dire `a * b` pendant 2 secondes.

> [!METHODE]
> Pour vérifier le script, choisir 5 comme à la Q1. Les variables `a` et `b` doivent alors contenir 3 et 6, et le script doit annoncer 18.

**Partie B — La fonction $g$.** Soit $g$ la fonction définie par $g(x) = x^2 - x - 2$.

### Q1
> [!INDICATION]
> Développer le produit $(x-2)(x+1)$ par double distributivité : distribuer chaque terme de la première parenthèse sur la seconde.

#### Solution

En développant par double distributivité :

$$
\begin{aligned}
(x-2)(x+1) &= x^2 + x - 2x - 2\\
&= x^2 - x - 2
\end{aligned}
$$

$$\boxed{(x-2)(x+1) = x^2 - x - 2}$$

### Q2a
> [!INDICATION]
> Rappel : un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul. Appliquer à $(x-2)(x+1) = 0$.

#### Solution

Un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul, donc $x - 2 = 0$ ou $x + 1 = 0$ :

$$\boxed{x = 2 \text{ ou } x = -1}$$

### Q2b
> [!INDICATION]
> Les antécédents de 0 par $g$ sont les solutions de l'équation $g(x) = 0$. Utiliser la Q2a.

#### Solution

Les antécédents de 0 par $g$ sont les solutions de $g(x) = 0$, c'est-à-dire d'après la Q2a :

$$\boxed{\text{Les antécédents de 0 par } g \text{ sont } -1 \text{ et } 2.}$$

### Q3
> [!INDICATION]
> Sur quel axe peut-on lire les antécédents de 0 trouvés à la Q2b ?

> [!INDICATION]
> Chercher la courbe qui passe par les deux points correspondants.

#### Solution

Le **graphique 3** est le seul dont la courbe coupe l'axe des abscisses en $-1$ et en $2$, les deux antécédents de 0 trouvés à la Q2b.

> [!METHODE]
> Pour distinguer plusieurs graphiques, on peut aussi calculer une image facile à lire. Ici $g(0) = -2$, alors que les deux droites passent par le point $(0\,; 2)$.

### Q4
> [!INDICATION]
> Le programme de calcul donne 0 comme résultat final exactement lorsque $g(x) = 0$. Quelles sont les solutions de cette équation (voir Q2) ?

#### Solution

Pour un nombre de départ $x$, le programme multiplie $x-2$ par $x+1$. D'après la Q1, ce produit est égal à $g(x)$. Il est nul exactement pour les deux solutions trouvées à la Q2a.

$$\boxed{x = -1 \text{ ou } x = 2}$$

**Il faut choisir $-1$ ou $2$ comme nombre de départ.**

## Exercice 4 (16 points) — géométrie

Données : E, A et F sont alignés ; E, B et D sont alignés ; (FD) ∥ (AB) ; AE = 4,4 cm ; EB = 3,3 cm ; AB = 5,5 cm ; BD = 6,6 cm. **Rappel de cours** : la réciproque du théorème de Pythagore dit que si $AB^2 = AE^2 + EB^2$, alors le triangle ABE est rectangle en E. Pour un angle aigu d'un triangle rectangle, $\cos(\text{angle}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$. Le théorème de Thalès : si E, B, D sont alignés, E, A, F sont alignés et (FD) ∥ (AB), alors $\frac{ED}{EB} = \frac{EF}{EA} = \frac{FD}{AB}$. Pour trouver le rapport d'une homothétie de centre E, on divise une longueur de l'image par la longueur correspondante de la figure de départ. On donne à ce quotient un signe positif si un point distinct de E et son image sont du même côté de E, négatif s'ils sont de part et d'autre de E.

### Q1
> [!INDICATION]
> Calculer séparément $AE^2 + EB^2$ et $AB^2$ avec les valeurs de l'énoncé. Que remarques-tu ?

> [!INDICATION]
> Quelle réciproque du théorème de Pythagore permet de conclure, et en quel point le triangle est-il rectangle ?

#### Solution

$$
\begin{aligned}
AE^2 + EB^2 &= 4{,}4^2 + 3{,}3^2\\
&= 19{,}36 + 10{,}89\\
&= 30{,}25
\end{aligned}
$$

et

$$
\begin{aligned}
AB^2 &= 5{,}5^2\\
&= 30{,}25
\end{aligned}
$$

On a donc $AE^2 + EB^2 = AB^2$ : d'après la **réciproque du théorème de Pythagore**, le triangle ABE est rectangle en E.

### Q2
> [!INDICATION]
> Le triangle ABE est rectangle en E (Q1). Dans ce triangle, quel est le côté adjacent à l'angle $\widehat{ABE}$, et quelle est l'hypoténuse ?

> [!INDICATION]
> Écrire $\cos\left(\widehat{ABE}\right) = \frac{EB}{AB}$, calculer ce rapport, puis utiliser la touche arccos (ou cos⁻¹) de la calculatrice réglée en degrés, et arrondir au degré.

#### Solution

Le triangle ABE est rectangle en E (Q1), donc :

$$
\begin{aligned}
\cos\left(\widehat{ABE}\right) &= \frac{\text{côté adjacent}}{\text{hypoténuse}}\\
&= \frac{EB}{AB}\\
&= \frac{3{,}3}{5{,}5}\\
&= 0{,}6
\end{aligned}
$$

$$
\widehat{ABE} = \arccos(0{,}6) \approx 53{,}13^\circ
$$

$$\boxed{\widehat{ABE} \approx 53^\circ}$$

> [!METHODE]
> Dans un triangle rectangle, retenir : cosinus = adjacent/hypoténuse, sinus = opposé/hypoténuse, tangente = opposé/adjacent. Ici, $\sin\left(\widehat{ABE}\right) = \frac{AE}{AB}$ vaut aussi $0{,}8$ : même conclusion.

### Q3
> [!INDICATION]
> Repérer les deux alignements et les deux droites parallèles de la figure. Quels rapports de longueurs sont égaux d'après le théorème de Thalès ?

> [!INDICATION]
> Exprimer ED à l'aide de EB et BD, calculer le rapport $\frac{ED}{EB}$, puis en déduire FD.

#### Solution

D'après la figure, $A \in [EF]$ et $B \in [ED]$. Comme $(AB) \parallel (FD)$, le **théorème de Thalès** appliqué aux triangles EAB et EFD donne

$$
\frac{FD}{AB} = \frac{ED}{EB}
$$

Or $ED = EB + BD = 3{,}3 + 6{,}6 = 9{,}9$ cm, donc :

$$
\begin{aligned}
\frac{ED}{EB} &= \frac{9{,}9}{3{,}3}\\
&= 3
\end{aligned}
$$

$$
\begin{aligned}
FD &= 3 \times AB\\
&= 3 \times 5{,}5\\
&= \boxed{16{,}5\ \text{cm}}
\end{aligned}
$$

### Q4
> [!INDICATION]
> B et D sont-ils du même côté de E ? En déduire le signe du rapport, puis utiliser les longueurs de la Q3.

#### Solution

L'homothétie de centre E transforme le triangle EAB en le triangle EFD : son rapport est

$$
\begin{aligned}
k &= \frac{ED}{EB}\\
&= \frac{9{,}9}{3{,}3}\\
&= 3
\end{aligned}
$$

Les points B et D étant situés du même côté de E, le rapport est positif :

$$\boxed{k = 3}$$

## Exercice 5 (24 points) — le chapeau de sorcier

**Rappel de cours** : dans un cône de révolution de sommet S, de centre de base O et de rayon OM, le triangle SOM est rectangle en O, donc $SM^2 = SO^2 + OM^2$.

La circonférence d'un cercle de rayon $R$ vaut $2\pi R$. La longueur d'un arc de cercle est proportionnelle à l'angle au centre : arc $= 2\pi R \times \frac{\text{angle en degrés}}{360}$.

Le volume d'un cône de rayon $R$ et de hauteur $h$ vaut $V = \frac{1}{3}\pi R^2 h$. Deux solides semblables de rapport $k$ sur les longueurs ont des volumes dans le rapport $k^3$.

**Partie A — Dimensions du chapeau.** Cône de rayon OM = 9 cm et de hauteur OS = 30 cm.

### Q1
> [!INDICATION]
> Le triangle SOM est rectangle en O : appliquer le théorème de Pythagore pour exprimer $MS^2$ en fonction de OM et OS.

> [!INDICATION]
> Prendre la racine carrée du résultat obtenu, puis arrondir au dixième de centimètre.

#### Solution

Le triangle SOM est rectangle en O (la hauteur OS est perpendiculaire à la base), donc d'après le théorème de Pythagore :

$$
\begin{aligned}
MS^2 &= OM^2 + OS^2\\
&= 9^2 + 30^2\\
&= 81 + 900\\
&= 981
\end{aligned}
$$

$$
MS = \sqrt{981} \approx 31{,}32
$$

$$\boxed{MS \approx 31{,}3\ \text{cm}}$$

### Q2
> [!INDICATION]
> Le chapeau convient si la circonférence de sa base dépasse le tour de tête de Léo (56 cm). Quelle formule donne la circonférence d'un disque de rayon 9 cm ?

#### Solution

La base du chapeau est un disque de rayon 9 cm : sa circonférence est

$$
\begin{aligned}
C &= 2\pi R\\
&= 2 \times \pi \times 9\\
&= 18\pi\\
&\approx 56{,}55\ \text{cm}
\end{aligned}
$$

Comme $56{,}55 > 56$, la circonférence de la base du chapeau convient au tour de tête de Léo :

$$\boxed{\text{Oui, les dimensions choisies sont adaptées au tour de tête de } 56 \text{ cm.}}$$

### Q3a
> [!INDICATION]
> Le patron est un secteur de cercle de centre S et de rayon SM : la longueur du cercle complet de ce rayon vaut $2\pi \times SM$. Quelle valeur de SM figure sur le patron ?

#### Solution

Avec le rayon $SM$ arrondi à $31{,}3$ cm comme sur le patron, on obtient pour la longueur $L$ du cercle de centre S

$$
\begin{aligned}
L &= 2 \times \pi \times 31{,}3\\
&\approx 196{,}66\ \text{cm}
\end{aligned}
$$

$$\boxed{L \approx 196{,}7\ \text{cm}}$$

L'arrondi demandé dépend du rayon indiqué sur le patron. Avec le rayon exact $\sqrt{981}$ cm, on obtiendrait $2\pi\sqrt{981} \approx 196{,}8$ cm au dixième.

### Q3b
> [!INDICATION]
> Dans le tableau de proportionnalité de l'annexe, à quelle case associer le cercle entier, c'est-à-dire l'angle au centre de 360° ?

#### Solution

Le cercle complet (angle au centre de 360°) a pour longueur d'arc le périmètre calculé en Q3a : on place **196,7** dans la colonne « 360 » du tableau de l'annexe :

$$
\begin{array}{l|c|c}
\text{Mesure de l'angle } \widehat{M'SM}\ \text{(en degrés)} & 360 & \ldots\\
\hline
\text{Longueur de l'arc } M'M\ \text{(en cm)} & \boxed{196{,}7} & 56{,}5
\end{array}
$$

### Q3c
> [!INDICATION]
> La longueur de l'arc est proportionnelle à l'angle au centre : écrire le produit en croix dans le tableau de proportionnalité pour trouver l'angle correspondant à un arc de 56,5 cm.

> [!INDICATION]
> Arrondir le résultat au degré.

#### Solution

La longueur d'un arc est proportionnelle à l'angle au centre : d'après le tableau de proportionnalité,

$$
\begin{aligned}
\widehat{M'SM} &\approx 360^\circ \times \frac{56{,}5}{196{,}7}\\
&\approx 103{,}4^\circ
\end{aligned}
$$

$$\boxed{\widehat{M'SM} \approx 103^\circ}$$

> [!METHODE]
> Arc d'un cercle : $\text{longueur} = 2\pi R \times \frac{\alpha}{360}$, donc $\alpha = 360 \times \frac{\text{longueur de l'arc}}{2\pi R}$. C'est un simple tableau de proportionnalité à deux lignes.

**Partie B — Volume du chapeau.** On rappelle que la hauteur du chapeau mesure 30 cm, et la formule du volume d'un cône de rayon $R$ et de hauteur $h$ est $V = \frac{1}{3} \times \pi \times R^2 \times h$.

### Q1
> [!INDICATION]
> Appliquer la formule du volume du cône avec R = 9 cm et h = 30 cm. Que vaut $\frac{1}{3} \times 9^2 \times 30$ ?

> [!INDICATION]
> Multiplier par $\pi$ et arrondir au cm³ près.

#### Solution

$$
\begin{aligned}
V &= \frac{1}{3} \times \pi \times R^2 \times h\\
&= \frac{1}{3} \times \pi \times 9^2 \times 30\\
&= 810\pi\\
&\approx 2544{,}69
\end{aligned}
$$

$$\boxed{V \approx 2545\ \text{cm}^3}$$

### Q2
> [!INDICATION]
> Les bonbons atteignent le milieu de la hauteur : le cône occupé est semblable au chapeau complet. Quel est le rapport $k$ sur les longueurs ?

> [!INDICATION]
> Le rapport sur les volumes vaut $k^3$. Calculer la fraction de volume occupée et la comparer à 15 %.

#### Solution

Les bonbons atteignent le milieu de la hauteur : le cône occupé a une hauteur de 15 cm, soit la moitié de celle du chapeau. La surface des bonbons étant parallèle à la base du chapeau, le petit cône est une **réduction** du cône initial. Le rapport de réduction vaut

$$
\begin{aligned}
k &= \frac{15}{30}\\
&= \frac{1}{2}
\end{aligned}
$$

Sur les volumes, le rapport vaut $k^3$ :

$$
\begin{aligned}
\frac{V_{\text{bonbons}}}{V_{\text{total}}} &= \left(\frac{1}{2}\right)^3\\
&= \frac{1}{8}\\
&= 0{,}125\\
&= 12{,}5\%
\end{aligned}
$$

Comme $12{,}5\% < 15\%$ :

$$\boxed{\text{L'estimation de Léo est correcte : les bonbons occupent } 12{,}5\% \text{ du volume total, soit moins de } 15\%.}$$

> [!PIEGE]
> Diviser la hauteur par deux ne suffit pas à déterminer le nouveau volume. Ici, la réduction divise aussi le rayon par deux. Le volume est donc divisé par huit.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : écriture scientifique $a \times 10^n$ (ici $1 \le a < 10$) ; vitesse moyenne $v = d/t$ avec conversion des minutes en heures décimales ; probabilité en situation d'équiprobabilité ; médiane/moyenne/étendue d'une série statistique ; fraction d'un reste partagé en plusieurs paiements.
- **Arithmétique et durées (exercice 2)** : durée d'un circuit = exercices + repos ; décomposition en produit de facteurs premiers ; les rendez-vous périodiques se lisent avec les multiples communs, le premier étant le PPCM (PPCM(280, 350) = 1400 s = 23 min 20 s).
- **Programme de calcul et fonction (exercice 3)** : un programme de calcul définit une fonction de la variable de départ ; exécution pas à pas, puis expression littérale $g(x) = x^2 - x - 2$ ; factorisation $(x-2)(x+1)$ ; équation produit nul. Les antécédents de 0 sont $-1$ et $2$. Ce sont les abscisses des points où la courbe du graphique 3 coupe l'axe des abscisses.
- **Géométrie (exercice 4)** : réciproque de Pythagore pour prouver qu'un triangle est rectangle ($4{,}4^2 + 3{,}3^2 = 5{,}5^2$) ; cosinus dans le triangle rectangle ($\cos(\widehat{ABE}) = 0{,}6$ → angle ≈ 53°) ; théorème de Thalès avec (FD) ∥ (AB) (rapport 3 → FD = 16,5 cm) ; homothétie de rapport $k = ED/EB = 3$.
- **Cône et proportionnalité (exercice 5)** : Pythagore dans le triangle SOM ($MS = \sqrt{981} \approx 31{,}3$ cm) ; circonférence $2\pi R = 18\pi \approx 56{,}5$ cm > 56 cm ; tableau de proportionnalité arc/angle (angle ≈ 103°) ; volume du cône $\frac{1}{3}\pi R^2 h = 810\pi \approx 2545$ cm³ ; réduction de rapport $\frac{1}{2}$ sur les longueurs → volume $\times \frac{1}{8} = 12{,}5\% < 15\%$.

**Prérequis à revoir** : écriture scientifique et vitesse moyenne ; statistiques de base et probabilités équiprobables ; division euclidienne et facteurs premiers et multiples communs ; calcul littéral (double distributivité, équation produit nul) et lecture graphique d'images et d'antécédents ; Pythagore et sa réciproque, cosinus, Thalès, homothétie ; périmètre du cercle, proportionnalité, volume du cône, effet d'une réduction sur les volumes ($k^3$).

**Questions classiques transposables à d'autres sujets** : QCM ex. 1 (écriture scientifique, vitesse, probabilité, médiane) ; exercice 2 (PPCM de deux durées, comme pour deux clignotants ou deux bus) ; programme de calcul traduit en fonction puis équation (ex. 3) ; réciproque de Pythagore, trigonométrie et théorème de Thalès (ex. 4) ; patron d'un cône par proportionnalité arc/angle et volume d'un cône réduit (ex. 5).
