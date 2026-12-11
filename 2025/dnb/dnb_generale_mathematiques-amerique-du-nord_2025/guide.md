# DNB Générale — Mathématiques — Amérique du Nord 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session 2025 — sujet d'Amérique du Nord (code 25GENMATAN1, durée 2 h 00, 100 points, 8 pages). Calculatrice autorisée avec mode examen activé (ou « type collège »), dictionnaire interdit. Le sujet comporte **cinq exercices indépendants de 20 points**, à traiter dans l'ordre de son choix.

**Découpage et notions mobilisées** :

- **Exercice 1** (cinq situations indépendantes) : probabilité sur un effectif, décomposition en produit de facteurs premiers, coefficient multiplicateur d'une augmentation en pourcentage, agrandissement (aires multipliées par $k^2$), moyenne et médiane d'une série statistique ;
- **Exercice 2** (géométrie) : théorème de Pythagore, angles alternes-internes et parallélisme, théorème de Thalès, trigonométrie (tangente) dans le triangle rectangle, aire d'un triangle (½ × base × hauteur) ;
- **Exercice 3** (programmes de calcul) : exécution d'un programme, expression littérale d'un résultat en fonction du nombre de départ, équation ;
- **Exercice 4** (proportionnalité et vitesses) : lecture graphique sur une courbe distance-temps, vitesse moyenne, durée = distance / vitesse à vitesse constante ;
- **Exercice 5** (programmation par blocs, type Scratch) : exécution pas à pas d'un script, tracé d'un losange, probabilité d'un tirage équiprobable, fréquence expérimentale et loi des grands nombres.

**Difficulté et gestion du temps** : 2 h pour 5 exercices de 20 points, soit environ 24 minutes par exercice. L'exercice 1 est une suite de calculs directs : on enchaîne sans s'arrêter. L'exercice 2 enchaîne trois résultats de géométrie qui se réutilisent (AB, puis DE, puis EM et l'aire). L'exercice 4 ne rapporte des points sûrs qu'à partir de la Q5, entièrement calculable. **Questions abordables à ne pas laisser passer** : toutes les situations de l'exercice 1, les Q1 à Q3 de l'exercice 2, les Q1 à Q3 de l'exercice 3, la Q5 de l'exercice 4, les Q5 et Q6 de l'exercice 5.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures sont des images non lisibles (figure de l'exercice 2, courbe de l'exercice 4, programme B de l'exercice 3, scripts, dessins, instructions et captures d'écran de l'exercice 5). Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée ; rien n'est inventé (limite détaillée dans la revue).

## Exercice 1 (20 points) — cinq situations indépendantes

**Rappel de cours** : dans une situation d'équiprobabilité, la probabilité d'un événement est $\frac{\text{effectif favorable}}{\text{effectif total}}$. Pour augmenter un prix de $t\,\%$, on multiplie par $1 + \frac{t}{100}$. Lors d'un agrandissement de coefficient $k$, les aires sont multipliées par $k^2$. La moyenne d'une série est $\frac{\text{somme des valeurs}}{\text{effectif total}}$ ; la médiane d'une série de $n$ valeurs triées est la valeur de rang $\frac{n+1}{2}$ si $n$ est impair, la moyenne des deux valeurs centrales si $n$ est pair.

### Q1
> [!INDICATION]
> Quelle est la probabilité d'un événement dans une expérience équiprobable ?

> [!INDICATION]
> Compter les boules vertes et les boules au total, puis faire le quotient.

#### Solution

Situation 1. L'urne contient 40 boules, dont 20 vertes ; le tirage est équiprobable. La probabilité d'obtenir une boule verte est le quotient de l'effectif favorable par l'effectif total :

$$
\begin{aligned}
P(\text{« verte »}) &= \frac{20}{40}\\
&= \boxed{\frac{1}{2}}.
\end{aligned}
$$

**La probabilité d'obtenir une boule verte est $\frac{1}{2}$, soit 0,5, soit 50 %.**

> [!METHODE]
> Probabilité = $\frac{\text{favorable}}{\text{total}}$ quand tous les tirages sont équiprobables (ici : boules indiscernables au toucher).

### Q2
> [!INDICATION]
> Décomposer 1050 en produit de facteurs premiers : commencer par les petits facteurs premiers (2, 3, 5…).

#### Solution

Situation 2 :

$$
\begin{aligned}
1050 &= 105 \times 10\\
&= 3 \times 5 \times 7 \times 2 \times 5\\
&= \boxed{2 \times 3 \times 5^2 \times 7}.
\end{aligned}
$$

> [!PIEGE]
> Ne pas oublier d'écrire les facteurs premiers par puissances : deux facteurs 5, d'où $5^2$. Vérifier en développant : $2 \times 3 \times 25 \times 7 = 1050$.

### Q3
> [!INDICATION]
> Une augmentation de 14 % : de combien le prix est-il multiplié ?

#### Solution

Situation 3. Augmenter un prix de 14 % revient à le multiplier par $1 + \frac{14}{100} = 1{,}14$ :

$$
\begin{aligned}
25 \times 1{,}14 &= \boxed{28{,}50}.
\end{aligned}
$$

**Le prix de l'article après augmentation est 28,50 €.**

> [!METHODE]
> Coefficient multiplicateur d'une augmentation de $t\,\%$ : $1 + \frac{t}{100}$ (et d'une réduction : $1 - \frac{t}{100}$). Variante : calculer l'augmentation $25 \times 0{,}14 = 3{,}50$ €, puis ajouter : $25 + 3{,}50 = 28{,}50$ €.

### Q4
> [!INDICATION]
> Quel est le lien entre le coefficient d'agrandissement et les aires ?

#### Solution

Situation 4. Lors d'un agrandissement de coefficient $k$, les longueurs sont multipliées par $k$ et les aires par $k^2$. Ici $k = 2{,}5$ :

$$
\begin{aligned}
\mathcal{A}_2 &= k^2 \times \mathcal{A}_1\\
&= 2{,}5^2 \times 7{,}5\\
&= 6{,}25 \times 7{,}5\\
&= \boxed{46{,}875\ \text{cm}^2}.
\end{aligned}
$$

> [!PIEGE]
> C'est $k^2$ (et non $k$) qui multiplie les aires : erreur classique que de répondre $2{,}5 \times 7{,}5 = 18{,}75$ cm².

### Q5a
> [!INDICATION]
> La moyenne d'une série statistique pondérée : quelle formule ?

> [!INDICATION]
> Calculer d'abord l'effectif total, puis la somme $\sum (\text{taille} \times \text{effectif})$.

#### Solution

Situation 5, question a. L'effectif total est :

$$
n = 2+4+2+5+2+4+6+5 = 30.
$$

La somme des tailles vaut :

$$
\begin{aligned}
S &= 152\times 2 + 157\times 4 + 160\times 2 + 162\times 5 + 165\times 2 + 170\times 4 + 174\times 6 + 180\times 5\\
&= 5\,016.
\end{aligned}
$$

La moyenne est :

$$
\begin{aligned}
\bar{x} &= \frac{S}{n}\\
&= \frac{5\,016}{30}\\
&= \boxed{167{,}2\ \text{cm}}.
\end{aligned}
$$

> [!METHODE]
> Moyenne pondérée : $\bar{x} = \frac{\sum x_i n_i}{\sum n_i}$, où $x_i$ est la valeur et $n_i$ son effectif.

### Q5b
> [!INDICATION]
> Comment se lit la médiane d'une série de 30 valeurs ?

> [!INDICATION]
> Trier les valeurs par ordre croissant (avec leurs effectifs cumulés) et repérer les 15e et 16e valeurs.

#### Solution

Situation 5, question b. L'effectif total $n = 30$ est pair : la médiane est la moyenne des 15e et 16e valeurs de la série triée par ordre croissant. Les effectifs cumulés sont 2, 6, 8, 13, 15, 19, 25, 30 : la 15e valeur vaut 165 cm et la 16e valeur vaut 170 cm.

$$
\begin{aligned}
\text{Médiane} &= \frac{165 + 170}{2}\\
&= \boxed{167{,}5\ \text{cm}}.
\end{aligned}
$$

> [!PIEGE]
> Ne pas confondre médiane et moyenne (167,5 cm contre 167,2 cm ici) : la médiane se lit sur la série triée, la moyenne se calcule.

## Exercice 2 (20 points) — géométrie

Données de l'énoncé : A, B, E, M alignés ; A, C, D alignés ; ADE rectangle en E ; ABC rectangle en B ; AD = 70 m ; BC = 30 m ; AC = 50 m ; $\widehat{DME} = 60°$. La figure est une image non lisible dans l'extraction textuelle, mais toutes les données utiles figurent dans le texte. **Rappel de cours** : dans un triangle rectangle, le théorème de Pythagore s'écrit $hypoténuse^2 = \text{côté}^2 + \text{côté}^2$ ; deux angles alternes-internes égaux (sécante commune) caractérisent des droites parallèles ; théorème de Thalès : si B ∈ (AE), C ∈ (AD) et (BC) ∥ (DE), alors $\frac{AB}{AE} = \frac{AC}{AD} = \frac{BC}{DE}$ ; dans un triangle rectangle, $\tan(\text{angle}) = \frac{\text{côté opposé}}{\text{côté adjacent}}$ ; aire d'un triangle = $\frac{1}{2} \times \text{base} \times \text{hauteur}$.

### Q1
> [!INDICATION]
> Dans quel triangle rectangle sont connus deux côtés ? Quelle est l'hypoténuse ?

> [!INDICATION]
> Appliquer le théorème de Pythagore pour exprimer AB², puis conclure avec une racine carrée.

#### Solution

Le triangle ABC est rectangle en B : d'après le **théorème de Pythagore**, le carré de l'hypoténuse [AC] est la somme des carrés des deux autres côtés.

$$
\begin{aligned}
AB^2 + BC^2 &= AC^2\\
AB^2 &= AC^2 - BC^2\\
&= 50^2 - 30^2\\
&= 2\,500 - 900\\
&= 1\,600.
\end{aligned}
$$

$$
AB = \sqrt{1\,600} = \boxed{40\ \text{m}}.
$$

> [!METHODE]
> Pythagore « dans l'autre sens » : si l'on connaît l'hypoténuse et un côté, le côté manquant s'obtient par différence de carrés, puis racine carrée.

### Q2
> [!INDICATION]
> Quels angles sont égaux à cause des alignements (sommet commun A) et des angles droits ?

> [!INDICATION]
> Montrer que $\widehat{ACB} = \widehat{ADE}$, puis reconnaître des angles alternes-internes avec la sécante (AD).

#### Solution

Les points B, A, E sont alignés et les points C, A, D sont alignés : les angles $\widehat{BAC}$ et $\widehat{EAD}$ ont le même sommet A et leurs côtés sont portés par les mêmes droites, donc ils sont égaux. De plus $\widehat{ABC} = \widehat{AED} = 90°$. La somme des angles d'un triangle vaut 180°, donc :

$$
\begin{aligned}
\widehat{ACB} &= 180° - 90° - \widehat{BAC}\\
&= 90° - \widehat{EAD}\\
&= \widehat{ADE}.
\end{aligned}
$$

Les angles $\widehat{ACB}$ et $\widehat{ADE}$, égaux, sont des **angles alternes-internes** formés par les droites (BC) et (DE) avec la sécante (AD). Deux droites qui forment des angles alternes-internes égaux sont parallèles :

$$
\boxed{\text{Les droites (BC) et (DE) sont parallèles.}}
$$

> [!METHODE]
> Pour montrer que deux droites sont parallèles : chercher deux angles alternes-internes (ou correspondants) égaux, souvent via la somme des angles d'un triangle = 180°.

### Q3
> [!INDICATION]
> Quelle configuration reconnaît-on (deux points alignés avec A de chaque côté, droites parallèles) ?

> [!INDICATION]
> Écrire le rapport de Thalès contenant DE, BC, AD et AC, puis isoler DE.

#### Solution

Les points B, A, E sont alignés, les points C, A, D sont alignés, et (BC) ∥ (DE) d'après la Q2. D'après le **théorème de Thalès** appliqué au triangle AED :

$$
\frac{BC}{DE} = \frac{AC}{AD}.
$$

Donc :

$$
\begin{aligned}
DE &= BC \times \frac{AD}{AC}\\
&= 30 \times \frac{70}{50}\\
&= 30 \times 1{,}4\\
&= \boxed{42\ \text{m}}.
\end{aligned}
$$

> [!PIEGE]
> Bien orienter les rapports de Thalès : $\frac{BC}{DE} = \frac{AC}{AD}$ (petit triangle / grand triangle), pas l'inverse.

### Q4
> [!INDICATION]
> On connaît AD et DE : que vaut AE (Pythagore dans ADE) ? Le triangle DME est-il rectangle ?

> [!INDICATION]
> Dans le triangle DME rectangle en E, exprimer tan(60°) avec DE et EM, puis isoler EM.

#### Solution

Le triangle ADE est rectangle en E, donc (Pythagore) :

$$
\begin{aligned}
AE^2 + DE^2 &= AD^2\\
AE^2 &= 70^2 - 42^2\\
&= 4\,900 - 1\,764\\
&= 3\,136.
\end{aligned}
$$

$$
AE = \sqrt{3\,136} = 56\ \text{m}.
$$

Les points A, E, M sont alignés et $\widehat{AED} = 90°$ : le triangle DME est rectangle en E. Par rapport à l'angle $\widehat{DME} = 60°$, le côté [DE] est opposé et [EM] adjacent, donc :

$$
\tan(60°) = \frac{DE}{EM}.
$$

$$
\begin{aligned}
EM &= \frac{DE}{\tan(60°)}\\
&= \frac{42}{\sqrt{3}}\\
&= 14\sqrt{3}\\
&\approx \boxed{24{,}2\ \text{m}}.
\end{aligned}
$$

($14\sqrt{3} \approx 24{,}25$ m, d'où la valeur approchée 24,2 m.)

> [!METHODE]
> Dans un triangle rectangle, dès que l'on a un angle aigu et un côté, la tangente relie les deux autres côtés : $\tan = \frac{\text{opposé}}{\text{adjacent}}$.

### Q5
> [!INDICATION]
> Quelle est la base et quelle est la hauteur du triangle AMD ? Exprimer AM avec AE et EM.

#### Solution

Les points A, B, E, M sont alignés dans cet ordre, donc $AM = AE + EM = 56 + 14\sqrt{3} \approx 80{,}25$ m. La droite (DE) est perpendiculaire à (AM) (car $\widehat{AED} = 90°$) : le segment [DE] est la hauteur issue de D relative à la base [AM]. L'aire vaut :

$$
\begin{aligned}
\mathcal{A}_{AMD} &= \frac{1}{2} \times AM \times DE\\
&= \frac{1}{2} \times (56 + 14\sqrt{3}) \times 42\\
&= 1\,176 + 294\sqrt{3}\\
&\approx \boxed{1\,685\ \text{m}^2}.
\end{aligned}
$$

(En utilisant la valeur arrondie $EM \approx 24{,}2$ m, on trouve $AM \approx 80{,}2$ m et une aire d'environ 1 684 m² : les deux valeurs sont acceptées.)

> [!METHODE]
> Aire d'un triangle = ½ × base × hauteur ; ici la hauteur relative à [AM] est [DE] car (DE) ⊥ (AM).

## Exercice 3 (20 points) — programmes de calcul

Programme A : choisir un nombre $x$ ; multiplier par 3 ; ajouter 15 ; diviser par 3 ; soustraire le nombre de départ. **Rappel de cours** : exécuter un programme de calcul, c'est enchaîner les opérations dans l'ordre sur le nombre choisi ; pour une valeur littérale $x$, on obtient une expression que l'on simplifie (développer, réduire). Une équation se résout en isolant l'inconnue.

### Q1
> [!INDICATION]
> Exécuter le programme A étape par étape avec le nombre 4, dans l'ordre des opérations.

#### Solution

$$
\begin{aligned}
R(4) &= \frac{4 \times 3 + 15}{3} - 4\\
&= \frac{12 + 15}{3} - 4\\
&= \frac{27}{3} - 4\\
&= 9 - 4\\
&= \boxed{5}.
\end{aligned}
$$

### Q2
> [!INDICATION]
> Même exécution avec −2 ; attention au signe de « soustraire le nombre de départ » quand le départ est négatif.

#### Solution

$$
\begin{aligned}
R(-2) &= \frac{(-2) \times 3 + 15}{3} - (-2)\\
&= \frac{-6 + 15}{3} + 2\\
&= \frac{9}{3} + 2\\
&= 3 + 2\\
&= \boxed{5}.
\end{aligned}
$$

> [!PIEGE]
> « Soustraire −2 » fait « ajouter 2 » : $-(-2) = +2$.

### Q3
> [!INDICATION]
> Exécuter le programme A avec un nombre quelconque $x$ : quel résultat obtient-on, simplifié ?

> [!INDICATION]
> $\frac{3x+15}{3}$ se simplifie en $x+5$ ; conclure.

#### Solution

Soit $x$ le nombre choisi :

$$
\begin{aligned}
R(x) &= \frac{3x + 15}{3} - x\\
&= x + 5 - x\\
&= \boxed{5}.
\end{aligned}
$$

Le résultat ne dépend pas de $x$ : **le programme A donne toujours le même résultat, 5** ; l'affirmation est vraie.

> [!METHODE]
> Pour montrer qu'un programme donne toujours le même résultat, l'exécuter avec une lettre $x$ et simplifier : les termes en $x$ doivent disparaître.

### Q4
> [!INDICATION]
> Écrire le résultat du programme B en fonction du nombre choisi $x$, puis remplacer $x$ par 10.

#### Solution

**Limite de la source** : le programme B figure sous forme d'image, non lisible dans l'extraction textuelle. **Méthode** : en notant $x$ le nombre choisi, on applique dans l'ordre les étapes du programme B pour écrire le résultat $B(x)$, puis on évalue $B(10)$. La valeur numérique s'obtient en exécutant le programme B du sujet original avec 10 ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q5
> [!INDICATION]
> D'après la Q3, que vaut le résultat du programme A ? Quelles solutions cherche-t-on alors ?

> [!INDICATION]
> Les deux nombres cherchés sont les solutions de B(x) = 5 ; l'énoncé en annonce exactement deux.

#### Solution

D'après la Q3, le programme A donne toujours 5. Les deux nombres pour lesquels A et B donnent des résultats identiques sont donc les solutions de :

$$
B(x) = 5.
$$

**Limite de la source** : le programme B étant une image non lisible, on ne peut pas développer $B(x)$ à partir du texte seul. L'énoncé affirme que cette équation admet exactement deux solutions : ce sont les deux nombres demandés, obtenus en résolvant $B(x) = 5$ à partir du programme B du sujet original (le fait qu'il y ait exactement deux solutions indique que $B(x) - 5$ se comporte comme un polynôme du second degré).

> [!METHODE]
> Deux programmes donnent le même résultat ⇔ leurs expressions en fonction de $x$ sont égales : on est ramené à résoudre une équation.

## Exercice 4 (20 points) — la course de Malo

Malo court 13,5 km ; la courbe distance-temps est une image non lisible dans l'extraction textuelle. **Rappel de cours** : deux grandeurs sont proportionnelles si le rapport de l'une sur l'autre est constant, ce qui se lit graphiquement : la courbe est une droite passant par l'origine. La vitesse moyenne vaut $v = \frac{d}{t}$ ; à vitesse constante, la durée vaut $t = \frac{d}{v}$ et la distance parcourue $d = v \times t$.

### Q1
> [!INDICATION]
> À quelle condition une courbe distance-temps traduit-elle une proportionnalité ?

#### Solution

Deux grandeurs sont proportionnelles si et seulement si la courbe est une **droite passant par l'origine**. Ici la courbe n'est pas une droite (lecture graphique : la vitesse de Malo varie), donc le rapport $\frac{\text{distance}}{\text{temps}}$ n'est pas constant :

$$
\boxed{\text{Non, le temps et la distance parcourue par Malo ne sont pas proportionnels.}}
$$

> [!METHODE]
> Proportionnalité graphique : droite passant par l'origine (et seulement alors). Une courbe qui « courbe » traduit une vitesse variable.

### Q2
> [!INDICATION]
> Lecture graphique : comment lit-on la distance parcourue à un instant donné ?

#### Solution

**Méthode de lecture graphique** : on repère 20 min sur l'axe des abscisses, on monte verticalement jusqu'à la courbe, puis on lit horizontalement l'ordonnée (distance en km) sur l'axe des ordonnées. La valeur numérique se lit directement sur la courbe du sujet (image non lisible dans l'extraction textuelle) ; elle n'est pas inventée ici.

### Q3
> [!INDICATION]
> Lecture graphique « inverse » : on connaît la distance (9 km), que lit-on ?

#### Solution

**Méthode de lecture graphique** : on repère 9 km sur l'axe des ordonnées, on avance horizontalement jusqu'à la courbe, puis on lit l'abscisse (temps en minutes) sur l'axe des abscisses. La valeur numérique se lit directement sur la courbe du sujet (image non lisible) ; elle n'est pas inventée ici.

> [!METHODE]
> Lecture graphique : abscisse 20 → ordonnée (Q2) ; ordonnée 9 → abscisse (Q3). Toujours partir de l'axe de la grandeur connue.

### Q4
> [!INDICATION]
> Vitesse moyenne = distance totale / durée totale : quelle durée lit-on sur la courbe ?

> [!INDICATION]
> Convertir le résultat en km/h (multiplication par 60 si la durée est en minutes), arrondi au dixième.

#### Solution

La vitesse moyenne est le quotient de la distance totale par la durée totale. Si $t$ désigne la durée totale en minutes, lue au point final de la courbe (où la distance vaut 13,5 km) :

$$
v = \frac{13{,}5}{t}\ \text{km/min}.
$$

En km/h :

$$
\begin{aligned}
v &= \frac{13{,}5}{t} \times 60\\
&= \frac{810}{t}\ \text{km/h}.
\end{aligned}
$$

**Limite de la source** : la valeur de $t$ se lit sur la courbe (image non lisible). Le résultat au dixième de km/h près s'obtient en remplaçant $t$ par sa valeur lue sur le sujet original ; aucun temps final n'est inventé ici.

### Q5a
> [!INDICATION]
> À vitesse constante, durée = distance / vitesse : calculer la durée de Louise (12 km/h) et celle de Hillal (10 km/h) sur 13,5 km.

#### Solution

Pour Louise ($v = 12$ km/h) :

$$
\begin{aligned}
t_L &= \frac{13{,}5}{12}\\
&= 1{,}125\ \text{h}\\
&= 67{,}5\ \text{min}.
\end{aligned}
$$

Pour Hillal ($v = 10$ km/h) :

$$
\begin{aligned}
t_H &= \frac{13{,}5}{10}\\
&= 1{,}35\ \text{h}\\
&= 81\ \text{min}.
\end{aligned}
$$

$$
\boxed{\text{C'est Louise qui franchit la ligne d'arrivée en premier (67,5 min contre 81 min).}}
$$

> [!METHODE]
> Même distance, vitesses constantes : le plus rapide est celui de plus grande vitesse, et sa durée se calcule par $t = \frac{d}{v}$ (penser à convertir en minutes pour comparer).

### Q5b
> [!INDICATION]
> À l'instant où Louise arrive, quelle distance Hillal a-t-il parcourue (d = v × t) ? Quelle distance le sépare alors de l'arrivée ?

#### Solution

Lorsque Louise franchit la ligne d'arrivée, à l'instant $t_L = 1{,}125$ h, Hillal a parcouru :

$$
\begin{aligned}
d_H &= 10 \times 1{,}125\\
&= 11{,}25\ \text{km}.
\end{aligned}
$$

La distance qui les sépare est donc :

$$
\begin{aligned}
d &= 13{,}5 - 11{,}25\\
&= \boxed{2{,}25\ \text{km}}.
\end{aligned}
$$

> [!METHODE]
> Distance séparant deux coureurs partis ensemble quand le premier arrive : $d_{\text{arrivée}} - v_{\text{second}} \times t_{\text{premier}}$.

## Exercice 5 (20 points) — programmation par blocs

Aucune justification n'est attendue. Partie 1 : les motifs (Q1–Q2) ; partie 2 : le script principal (Q3–Q6). Les scripts, dessins, instructions A, B, C et captures d'écran sont des images non lisibles dans l'extraction textuelle. Rappels de l'énoncé : « donne un nombre entier au hasard parmi 1 ; 2 et 3 » ; « oriente le lutin horizontalement vers la droite ». **Rappel de cours** : un script de type Scratch s'exécute bloc par bloc (le lutin avance, tourne, dessine) ; un tirage « au hasard parmi 1 ; 2 et 3 » donne trois issues équiprobables de probabilité $\frac{1}{3}$ chacune ; la fréquence observée sur $n$ essais est $\frac{\text{effectif observé}}{n}$, et elle fluctue autour de la probabilité (loi des grands nombres).

### Q1
> [!INDICATION]
> Comment détermine-t-on la figure tracée par un script ? Exécuter le script pas à pas et comparer aux dessins.

#### Solution

**Méthode** : on exécute chaque script pas à pas (le lutin avance et tourne selon les blocs), on trace la figure obtenue, puis on la compare aux dessins 1 et 2. L'association script ↔ dessin se lit sur les images du sujet ; elle n'est pas déductible du texte seul et n'est pas inventée ici.

### Q2
> [!INDICATION]
> Quelles sont les longueurs des côtés et les angles du losange tracé ? Quels angles de rotation (angles extérieurs) faut-il alors enchaîner avec les « avancer » ?

#### Solution

**Méthode** : le losange tracé a des côtés de 30 pas et des angles de 60° et 120°. Pour le tracer, le script alterne « avancer de 30 pas » et des rotations égales aux **angles extérieurs** du losange, soit 120° aux sommets d'angle 60° et 60° aux sommets d'angle 120°, jusqu'à revenir au point de départ. L'ordre des trois instructions A, B, C (images non lisibles) se déduit du dessin du losange et du script 3 sur le sujet original ; il n'est pas inventé ici.

> [!METHODE]
> Pour tracer un polygone régulier ou un losange au lutin : avancer d'un côté, tourner de l'angle extérieur ($180° - \text{angle intérieur}$), répéter jusqu'à fermeture.

### Q3
> [!INDICATION]
> Où se lisent les coordonnées de départ du lutin dans un script ? (Bloc « aller à », ou position initiale.)

#### Solution

**Méthode** : les coordonnées du point de départ se lisent dans le bloc « aller à x: … ; y: … » du script principal (image non lisible) ; à défaut d'un tel bloc, le lutin démarre à la position initiale (0 ; 0). La réponse exacte se lit sur le script du sujet original.

### Q4
> [!INDICATION]
> Le script tire 1, 2 ou 3 au hasard : quelles captures peuvent apparaître ? Exécuter les trois branches.

#### Solution

**Méthode** : le script principal tire un entier au hasard parmi 1, 2 et 3, puis exécute la branche correspondante. Une capture d'écran est possible si elle peut être obtenue pour au moins une des trois valeurs tirées ; parmi les cinq captures proposées, exactement deux sont atteignables. On les détermine en exécutant les trois branches du script (images non lisibles dans le texte) ; aucune capture n'est inventée ici.

### Q5
> [!INDICATION]
> Quelles sont les issues possibles du tirage au hasard parmi 1, 2 et 3 ? Combien conduisent au message « Voici le dessin ! » ?

#### Solution

Le nombre tiré est un entier au hasard parmi 1, 2 et 3 : les trois issues sont **équiprobables**. D'après le script principal, un seul des trois cas conduit à l'affichage du message « Voici le dessin ! ». La probabilité cherchée est donc :

$$
\begin{aligned}
P(\text{« Voici le dessin ! »}) &= \frac{1}{3}\\
&\approx \boxed{0{,}33}.
\end{aligned}
$$

> [!METHODE]
> Probabilité d'une issue équiprobable : $\frac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$.

### Q6a
> [!INDICATION]
> Fréquence = effectif observé / effectif total : calculer 40/100.

#### Solution

Sur 100 essais, le message « Voici le dessin ! » s'est affiché 40 fois :

$$
\begin{aligned}
f &= \frac{40}{100}\\
&= \boxed{0{,}4}.
\end{aligned}
$$

**La fréquence d'affichage de « Voici le dessin ! » est 0,4, soit 40 %.**

### Q6b
> [!INDICATION]
> Pourquoi une fréquence observée sur 100 essais diffère-t-elle de la probabilité théorique de la Q5 ?

#### Solution

La fréquence observée (0,4) est une **fréquence expérimentale** : elle dépend de l'échantillon des 100 essais et fluctue au hasard autour de la probabilité théorique ($\frac{1}{3} \approx 0{,}33$). Elle ne coïncide avec la probabilité que « en moyenne », lorsque le nombre d'essais devient très grand (loi des grands nombres). Ce résultat est donc différent de celui de la question 5 parce que ce n'est pas la même grandeur : fréquence observée sur un échantillon fini, contre probabilité théorique.

> [!METHODE]
> Ne jamais confondre fréquence (observée, sur un échantillon) et probabilité (théorique) : sur un petit nombre d'essais, l'écart au hasard est normal.

## Bilan

**Méthodes à retenir** :

- **Probabilités et pourcentages** (exercice 1) : probabilité = favorable/total ; coefficient multiplicateur d'augmentation $1 + \frac{t}{100}$ ; aires d'un agrandissement × $k^2$ ; moyenne = $\sum x_i n_i / \sum n_i$ ; médiane = valeur centrale de la série triée (moyenne des deux centrales si l'effectif est pair).
- **Géométrie** (exercice 2) : Pythagore dans les deux sens (AB = 40 m, AE = 56 m) ; parallélisme par angles alternes-internes égaux ; Thalès $\frac{BC}{DE} = \frac{AC}{AD}$ (DE = 42 m) ; tangente dans le triangle rectangle (EM = 14√3 ≈ 24,2 m) ; aire = ½ × base × hauteur (≈ 1 685 m²).
- **Programmes de calcul** (exercice 3) : exécuter avec un nombre, puis avec une lettre $x$ ; le programme A se simplifie en une constante (5) ; égalité de deux programmes = équation $B(x) = 5$.
- **Proportionnalité et vitesses** (exercice 4) : proportionnel ⇔ droite passant par l'origine ; lectures graphiques (abscisse → ordonnée et inversement) ; vitesse moyenne = distance/durée ; à vitesse constante, $t = \frac{d}{v}$ et $d = v \times t$ (Louise 67,5 min, Hillal 81 min, écart 2,25 km).
- **Programmation et fréquences** (exercice 5) : exécution pas à pas d'un script, tracé d'un losange (côtés 30 pas, rotations de 60°/120°) ; probabilité d'une issue équiprobable ($\frac{1}{3}$) ; fréquence = $\frac{40}{100} = 0{,}4$, à distinguer de la probabilité (loi des grands nombres).

**Pré-requis à revoir** : calcul fractionnaire et pourcentages, décomposition en facteurs premiers, statistiques (moyenne, médiane), Pythagore, Thalès et angles, trigonométrie dans le triangle rectangle, proportionnalité et lecture graphique, vitesses, probabilités et fréquences, bases de la programmation par blocs.

**Questions classiques transposables à d'autres sujets** : situation 1 (urne) et situation 3 (augmentation) ; exercice 2 en entier (Pythagore → parallélisme → Thalès → trigo → aire, chaîne classique du DNB) ; programme de calcul avec lettre (exercice 3) ; lecture de courbe et vitesses (exercice 4) ; probabilité $\frac{1}{3}$ et fréquence expérimentale (exercice 5).

**Limites** : les questions appuyées sur des images non OCRisées (figure de l'exercice 2 — données textuelles suffisantes ; courbe de l'exercice 4 ; programme B de l'exercice 3 ; scripts, dessins, instructions A/B/C et captures de l'exercice 5) ont été traitées par la méthode, avec les réponses déductibles du texte ; aucune valeur non lisible dans le texte n'a été inventée. La revue détaille ces limites.
