# DNB Générale — Mathématiques — Centres étrangers 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2024 — centres étrangers (code 24GENMATG11, durée 2 h 00, 100 points, 8 pages, annexe page 8 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif (ou sans mémoire, « type collège ») est autorisée. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (20 points)** — questionnaire à choix multiple de cinq questions : écriture scientifique, vitesse moyenne, probabilité sur une roue à secteurs, statistiques (médiane, moyenne, étendue), fraction d'un paiement échelonné ;
- **Exercice 2 (20 points)** — deux circuits d'entraînement : durée d'un tour, décompositions en produit de facteurs premiers, multiples communs et PPCM ;
- **Exercice 3 (20 points)** — un programme de calcul (partie A, script à compléter en annexe) et la fonction $g(x) = x^2 - x - 2$ (partie B : factorisation, équation produit nul, antécédents, représentation graphique) ;
- **Exercice 4 (16 points)** — géométrie dans le plan : réciproque de Pythagore, trigonométrie, théorème de Thalès, homothétie ;
- **Exercice 5 (24 points)** — un cône (chapeau de sorcier) : théorème de Pythagore, circonférence de la base, proportionnalité arc/angle pour le patron, volume du cône, réduction au milieu de la hauteur.

**Notions du programme mobilisées** : écriture scientifique et vitesse moyenne (cycle 4) ; statistiques et probabilités simples ; arithmétique (facteurs premiers, PPCM) ; calcul littéral et équations produit nul ; fonctions (image par un programme de calcul, parabole) ; théorème de Pythagore et sa réciproque, cosinus, théorème de Thalès, homothétie ; grandeurs composées (circonférence, volume du cône, proportionnalité).

**Difficulté et gestion du temps** : 2 h pour 100 points, soit environ 20 à 25 minutes par exercice. L'exercice 1 est un QCM rapide (environ 2 minutes par question, aucune justification demandée) : on l'enchaîne sans s'y attarder. L'exercice 2 enchaîne des calculs directs et une question de PPCM classique. L'exercice 3 est court si l'on exprime directement le programme par la fonction $g$. L'exercice 4 concentre la difficulté sur la chaîne Pythagore → cosinus → Thalès, où chaque résultat sert au suivant. L'exercice 5 mélange géométrie du cône et proportionnalité. **Questions abordables à ne pas laisser passer** : tout l'exercice 1, les Q1 et Q2 de l'exercice 2, la Q3b de l'exercice 2 si l'on connaît le PPCM, les Q1–Q2 de la partie A et la Q1 de la partie B de l'exercice 3, la Q1 de l'exercice 4, la Q1 et la Q3a de la partie A de l'exercice 5.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; certaines figures sont des images non lisibles (la roue de la Q3 de l'exercice 1, l'organigramme du programme de calcul, les trois graphiques de la partie B de l'exercice 3, les lignes 1 et 2 du script de l'annexe). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; aucune valeur lisible seulement sur une image n'est inventée (limite détaillée dans la revue).

## Exercice 1 (20 points) — questionnaire à choix multiple

Pour chaque question, quatre réponses sont propuestas, une seule est exacte ; aucune justification n'est demandée sur la copie. **Rappel de cours** : l'écriture scientifique d'un nombre s'écrit $a \times 10^n$ avec $1 \le a < 10$ ; la vitesse moyenne vaut $v = \frac{d}{t}$ (attention aux unités) ; dans une situation d'équiprobabilité, la probabilité d'un événement est $\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$ ; la médiane d'une série triée est sa valeur centrale, la moyenne est la somme divisée par l'effectif, l'étendue est la différence entre les valeurs extrêmes ; une fraction d'un reste se calcule en multipliant les fractions.

### Q1
> [!INDICATION]
> Rappel : dans l'écriture scientifique $a \times 10^n$, la mantisse $a$ doit être comprise entre 1 et 10.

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
> La formule $v = \frac{d}{t}$ exige une durée en heures : convertir 42 min en fraction d'heure.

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

**Méthode.** Chaque secteur ayant la même probabilité $\frac{1}{n}$ d'être désigné par la flèche :

- si l'on écrit **2** dans le secteur effacé : $P(2) = \frac{k+1}{n}$ ;
- si l'on écrit **1** (ou si l'on laisse le secteur vide) : $P(2) = \frac{k}{n}$.

Il faut donc lire sur la figure si $\frac{k+1}{n} = \frac{3}{5}$ (réponse « oui, en écrivant le nombre 2 »), si $\frac{k}{n} = \frac{3}{5}$ (réponse « oui, en écrivant le nombre 1 » ou « oui, en laissant le secteur vide »), et sinon « ce n'est pas possible ».

La roue étant une image non lisible dans l'extraction textuelle, les valeurs de $n$ et de $k$ ne sont pas déductibles du texte seul : la bonne réponse se lit sur le sujet original. Aucune valeur n'est inventée ici (limite signalée dans la revue).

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

**Rappel de cours** : un circuit « commence à l'exercice 1 et se termine en revenant à l'exercice 1 », donc chaque exercice est suivi d'un repos, y compris le dernier. Pour décomposer un entier en produit de facteurs premiers, on le divise successivement par les nombres premiers (2, 3, 5, 7…) jusqu'à obtenir 1. Le PPCM de deux entiers s'obtient à partir de leurs décompositions : produit des facteurs premiers communs et non communs, chacun pris avec sa plus grande puissance.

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

$$\boxed{280 = 2^3 \times 5 \times 7}
$$

$$
\begin{aligned}
350 &= 2 \times 175\\
&= 2 \times 5 \times 35\\
&= 2 \times 5^2 \times 7
\end{aligned}
$$

$$\boxed{350 = 2 \times 5^2 \times 7}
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
> « Se retrouver en même temps au départ de leur circuit » signifie être au départ à un instant multiple commun des deux durées de tour. Le premier tel instant est le PPCM de 280 et de 350.

> [!INDICATION]
> Calculer le PPCM grâce aux décompositions de la Q2, puis convertir le résultat en minutes et secondes.

#### Solution

Camille et Dominique sont en même temps au départ de leur circuit aux instants multiples communs de 280 et de 350. Le premier de ces instants est le PPCM :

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
> Deux objets périodiques reviennent simultanément à leur position de départ au bout de PPCM(durée 1, durée 2) : toujours utiliser les décompositions en facteurs premiers pour calculer ce PPCM.

## Exercice 3 (20 points) — programme de calcul et fonction $g$

**Rappel de cours** : un programme de calcul définit une fonction de la variable « nombre de départ ». Une équation produit nul $A \times B = 0$ équivaut à $A = 0$ ou $B = 0$. La courbe d'une fonction polynôme du second degré $ax^2 + bx + c$ est une parabole tournée vers le haut si $a > 0$, vers le bas si $a < 0$ ; elle coupe l'axe des abscisses aux racines du trinôme.

**Partie A — Le programme de calcul.** Le programme de calcul enchaîne les opérations : élever le nombre de départ au carré, soustraire le nombre de départ, soustraire 2 (programme confirmé par la question 1 et par la partie B).

### Q1
> [!INDICATION]
> Exécuter le programme pas à pas à partir de 5 : d'abord le carré de 5, puis la soustraction du nombre de départ, puis la soustraction de 2.

#### Solution

En choisissant 5 comme nombre de départ :

$$
\begin{aligned}
5^2 &= 25\\
25 - 5 &= 20\\
20 - 2 &= 18
\end{aligned}
$$

$$\boxed{\text{Le résultat final est } 18.}$$

### Q2
> [!INDICATION]
> Exécuter le même programme avec $-\frac{3}{2}$. Mettre les fractions au même dénominateur (4).

> [!INDICATION]
> Attention aux signes : le carré d'un nombre négatif est positif, et soustraire $-\frac{3}{2}$ revient à ajouter $+\frac{3}{2}$.

#### Solution

En choisissant $-\frac{3}{2}$ comme nombre de départ :

$$
\begin{aligned}
\left(-\frac{3}{2}\right)^2 &= \frac{9}{4}\\
\frac{9}{4} - \left(-\frac{3}{2}\right) &= \frac{9}{4} + \frac{3}{2}\\
\frac{9}{4} + \frac{3}{2} &= \frac{15}{4}\\
\frac{15}{4} - 2 &= \frac{7}{4}
\end{aligned}
$$

$$\boxed{\text{Le résultat final est } \frac{7}{4}.}$$

> [!PIEGE]
> $\left(-\frac{3}{2}\right)^2 = +\frac{9}{4}$ (pas $-\frac{9}{4}$) et $-\left(-\frac{3}{2}\right) = +\frac{3}{2}$ : les deux signes négatifs se compensent.

### Q3
> [!INDICATION]
> Chaque ligne du script traduit une étape du programme de calcul. Quelles opérations reste-t-il à écrire aux lignes 3, 4 et 5 (soustraction du nombre de départ, soustraction de 2, affichage) ?

> [!INDICATION]
> La dernière ligne doit afficher le résultat final : quelle instruction d'affichage utiliser ?

#### Solution

**Méthode.** Le script de l'annexe traduit le programme de calcul ligne par ligne : la ligne 1 lit le nombre de départ, la ligne 2 forme son carré, et les lignes 3, 4 et 5 (à compléter) traduisent les opérations restantes puis l'affichage : soustraire le nombre de départ, soustraire 2, afficher le résultat final. Avec des noms de variables usuels (si la ligne 1 stocke le nombre de départ dans `nombre` et la ligne 2 son carré dans `carre`) :

```python
3   resultat = carre - nombre        # soustraire le nombre de depart
4   resultat = resultat - 2           # soustraire 2
5   print("Resultat final :", resultat)
```

Les lignes 1 et 2 de l'annexe étant des images non lisibles dans l'extraction textuelle, les noms exacts des variables se lisent sur le sujet original ; les opérations à écrire aux lignes 3, 4 et 5 sont celles ci-dessus (limite signalée dans la revue).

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
> Quel est le signe du coefficient de $x^2$ dans $g(x)$ ? Vers où est tournée la parabole ?

> [!INDICATION]
> Où la parabole coupe-t-elle l'axe des abscisses (voir Q2) ? Et où se trouve son sommet ? Parmi les trois graphiques, lequel a toutes ces propriétés ?

#### Solution

**Méthode.** $g$ est une fonction polynôme du second degré de coefficient $a = 1 > 0$ : sa courbe représentative est une **parabole tournée vers le haut**. D'après la Q2, elle coupe l'axe des abscisses en $-1$ et $2$. Son sommet a pour abscisse $x = \frac{1}{2}$ et pour ordonnée $g\left(\frac{1}{2}\right) = -\frac{9}{4}$.

Le graphique correspondant est donc **la parabole tournée vers le haut passant par les points d'abscisses $-1$ et $2$**. Les trois graphiques étant des images non lisibles dans l'extraction textuelle, le numéro du bon graphique se lit sur le sujet original à l'aide de ces critères (limite signalée dans la revue).

> [!METHODE]
> Pour reconnaître la courbe d'un trinôme : signe de $a$ (sens de la parabole), racines (abscisses des points d'intersection avec l'axe des abscisses), sommet en $x = -\frac{b}{2a}$.

### Q4
> [!INDICATION]
> Le programme de calcul donne 0 comme résultat final exactement lorsque $g(x) = 0$. Quelles sont les solutions de cette équation (voir Q2) ?

#### Solution

Le programme de calcul donne 0 comme résultat final lorsque $g(x) = 0$, c'est-à-dire d'après la Q2 :

$$\boxed{x = -1 \text{ ou } x = 2}$$

**Il faut choisir $-1$ ou $2$ comme nombre de départ.**

## Exercice 4 (16 points) — géométrie

Données : E, A et F sont alignés ; E, B et D sont alignés ; (FD) ∥ (AB) ; AE = 4,4 cm ; EB = 3,3 cm ; AB = 5,5 cm ; BD = 6,6 cm. **Rappel de cours** : la réciproque du théorème de Pythagore dit que si $AB^2 = AE^2 + EB^2$, alors le triangle ABE est rectangle en E. Dans un triangle rectangle, $\cos(\text{angle}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$. Le théorème de Thalès : si E, B, D sont alignés, E, A, F sont alignés et (FD) ∥ (AB), alors $\frac{ED}{EB} = \frac{EF}{EA} = \frac{FD}{AB}$. Le rapport d'une homothétie de centre E est $\frac{\text{longueur image}}{\text{longueur antécédent}}$.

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
> E, B, D alignés et (FD) ∥ (AB) : on est dans une configuration de Thalès. Quels rapports de longueurs sont égaux ?

> [!INDICATION]
> Exprimer ED à l'aide de EB et BD, calculer le rapport $\frac{ED}{EB}$, puis en déduire FD.

#### Solution

Les points E, B, D sont alignés et (FD) ∥ (AB) : d'après le **théorème de Thalès** dans les triangles EAB et EFD :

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
> Une homothétie de centre E transforme EAB en EFD : son rapport est le quotient d'une longueur du triangle image par la longueur correspondante du triangle de départ. Lequel ? Quel est son signe (B et D sont-ils du même côté de E ?) ?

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

**Rappel de cours** : dans un cône de révolution de sommet S, de centre de base O et de rayon OM, le triangle SOM est rectangle en O, donc $SM^2 = SO^2 + OM^2$. La circonférence d'un cercle de rayon $R$ vaut $2\pi R$. La longueur d'un arc de cercle est proportionnelle à l'angle au centre : arc $= 2\pi R \times \frac{\text{angle}}{360}$. Le volume d'un cône de rayon $R$ et de hauteur $h$ vaut $V = \frac{1}{3}\pi R^2 h$. Deux solides semblables de rapport $k$ sur les longueurs ont des volumes dans le rapport $k^3$.

**Partie A — Dimensions du chapeau.** Cône de rayon OM = 9 cm et de hauteur OS = 30 cm.

### Q1
> [!INDICATION]
> Le triangle SOM est rectangle en O : appliquer le théorème de Pythagore pour exprimer $MS^2$ en fonction de OM et OS.

> [!INDICATION]
> Calculer $MS = \sqrt{981}$ à la calculatrice et arrondir au dixième de centimètre.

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
> Le patron est un secteur de cercle de centre S et de rayon SM : la longueur du cercle complet de ce rayon vaut $2\pi \times SM$. Avec quelle valeur de SM (question 1) faut-il calculer ?

#### Solution

Le cercle de centre S et de rayon SM a pour longueur :

$$
\begin{aligned}
2\pi \times SM &\approx 2 \times \pi \times 31{,}3\\
&\approx 196{,}67
\end{aligned}
$$

$$\boxed{\approx 196{,}7\ \text{cm}}$$

### Q3b
> [!INDICATION]
> Dans le tableau de proportionnalité de l'annexe, à quelle case associer le cercle entier, c'est-à-dire l'angle au centre de 360° ?

#### Solution

Le cercle complet (angle au centre de 360°) a pour longueur d'arc le périmètre calculé en Q3a : on place **196,7** dans la colonne « 360 » du tableau de l'annexe :

| Mesure de l'angle $\widehat{M'SM}$ (en degré) | 360 | … |
|---|---|---|
| Longueur de l'arc $M'M'$ (valeur arrondie au dixième de centimètre) | **196,7** | 56,5 |

### Q3c
> [!INDICATION]
> La longueur de l'arc est proportionnelle à l'angle au centre : écrire le produit en croix dans le tableau de proportionnalité pour trouver l'angle correspondant à un arc de 56,5 cm.

> [!INDICATION]
> Arrondir le résultat au degré.

#### Solution

La longueur d'un arc est proportionnelle à l'angle au centre : d'après le tableau de proportionnalité,

$$
\begin{aligned}
\widehat{M'SM} &= 360 \times \frac{56{,}5}{196{,}7}\\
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

Les bonbons atteignent le milieu de la hauteur : le cône occupé a une hauteur de 15 cm, soit la moitié de celle du chapeau. C'est un cône **semblable** au chapeau complet, de rapport de réduction :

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
> Le rapport sur les aires/volumes n'est pas le rapport sur les longueurs : un cône deux fois plus petit en hauteur a un volume $(1/2)^3 = 1/8$ du volume total, pas la moitié. Ici 12,5 % < 15 %, donc Léo a raison de penser que sa récolte n'est pas bonne.

## Bilan

**Méthodes à retenir** :

- **QCM (exercice 1)** : écriture scientifique (mantisse entre 1 et 10) ; vitesse moyenne $v = d/t$ avec conversion des minutes en heures décimales ; probabilité en situation d'équiprobabilité ; médiane/moyenne/étendue d'une série statistique ; fraction d'un reste partagé en plusieurs paiements.
- **Arithmétique et durées (exercice 2)** : durée d'un circuit = exercices + repos ; décomposition en produit de facteurs premiers ; les rendez-vous périodiques se lisent avec les multiples communs, le premier étant le PPCM (PPCM(280, 350) = 1400 s = 23 min 20 s).
- **Programme de calcul et fonction (exercice 3)** : un programme de calcul définit une fonction de la variable de départ ; exécution pas à pas, puis expression littérale $g(x) = x^2 - x - 2$ ; factorisation $(x-2)(x+1)$ ; équation produit nul ; antécédents = racines ; parabole tournée vers le haut (car $a = 1 > 0$), racines $-1$ et $2$, sommet $\left(\frac{1}{2}, -\frac{9}{4}\right)$.
- **Géométrie (exercice 4)** : réciproque de Pythagore pour prouver qu'un triangle est rectangle ($4{,}4^2 + 3{,}3^2 = 5{,}5^2$) ; cosinus dans le triangle rectangle ($\cos = 0{,}6$ → angle ≈ 53°) ; théorème de Thalès avec (FD) ∥ (AB) (rapport 3 → FD = 16,5 cm) ; homothétie de rapport $k = ED/EB = 3$.
- **Cône et proportionnalité (exercice 5)** : Pythagore dans le triangle SOM ($MS = \sqrt{981} \approx 31{,}3$ cm) ; circonférence $2\pi R = 18\pi \approx 56{,}5$ cm > 56 cm ; tableau de proportionnalité arc/angle (angle ≈ 103°) ; volume du cône $\frac{1}{3}\pi R^2 h = 810\pi \approx 2545$ cm³ ; réduction de rapport $\frac{1}{2}$ sur les longueurs → volume $\times \frac{1}{8} = 12{,}5\% < 15\%$.

**Pré-requis à revoir** : écriture scientifique et vitesse moyenne ; statistiques de base et probabilités équiprobables ; division euclidienne et facteurs premiers, PPCM ; calcul littéral (double distributivité, équation produit nul) et lecture graphique d'une parabole ; Pythagore et sa réciproque, cosinus, Thalès, homothétie ; périmètre du cercle, proportionnalité, volume du cône, effet d'une réduction sur les volumes ($k^3$).

**Questions classiques transposables à d'autres sujets** : QCM ex. 1 (écriture scientifique, vitesse, probabilité, médiane) ; exercice 2 (PPCM de deux durées, comme pour deux clignotants ou deux bus) ; programme de calcul traduit en fonction puis équation (ex. 3) ; chaîne Pythagore → trigonométrie → Thalès (ex. 4) ; patron d'un cône par proportionnalité arc/angle et volume d'un cône tronqué par réduction (ex. 5).

**Limites** : la roue de la Q3 de l'exercice 1, l'organigramme de l'exercice 3, les trois graphiques de la partie B et les lignes 1–2 du script de l'annexe sont des images non lisibles dans l'extraction textuelle du sujet : la méthode est donnée, les réponses déductibles du texte (programme de calcul, opérations du script, critères du bon graphique) sont indiquées, et aucune valeur lisible seulement sur une image n'est inventée — la revue détaille ces limites.
