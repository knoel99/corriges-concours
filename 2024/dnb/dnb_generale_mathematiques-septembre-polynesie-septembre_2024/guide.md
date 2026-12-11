# DNB Générale — Mathématiques (septembre) — Polynésie septembre 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2024 — sujet de Polynésie (code 24GENMATPO3, durée 2 h 00, barème sur 100 points, 7 pages dont l'annexe page 7 à rendre avec la copie). La calculatrice avec mode examen actif est autorisée, ainsi que la calculatrice « type collège ». Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix :

- **Exercice 1 (21 points)** — six questions indépendantes et courtes : divisibilité (décomposition en facteurs premiers), écriture scientifique, conversion d'unité de vitesse, équation produit nul, image par une fonction, théorème de Thalès ;
- **Exercice 2 (20 points)** — statistiques sur les températures maximales $T_{\max}$ atteintes à Strasbourg le 25 juin de 2010 à 2018 : formule de tableur, moyenne, médiane, étendue d'une série élargie à 2019, probabilités sur 9 fiches ;
- **Exercice 3 (17 points)** — trois triangles rectangles emboîtés de sommet commun O : trigonométrie dans le triangle rectangle, théorème de Pythagore, comparaison de triangles, agrandissement et aires ;
- **Exercice 4 (19 points)** — pentagone régulier DEFGH et transformations du plan : angle et angles supplémentaires, bloc de tracé « pentagone », identification de translation / symétrie centrale / rotation, homothétie (questions 2.a à 2.c sur l'annexe à rendre) ;
- **Exercice 5 (23 points)** — vidange d'une piscine cylindrique (rayon 3,60 m, hauteur 1,50 m) par une pompe de débit 14,1 m³/h : volume du cylindre, volume restant, fonction affine $V(t)$, lectures graphiques.

**Notions du programme mobilisées** : arithmétique (facteurs premiers, divisibilité), écriture scientifique, grandeurs composées (vitesse), équations produit nul, calcul littéral et image, théorème de Thalès, statistiques (moyenne, médiane, étendue, fréquence/probabilité), tableur (fonction MOYENNE), trigonométrie du triangle rectangle (cosinus, tangente), théorème de Pythagore, agrandissement-réduction (rapport $k$, aires × $k^2$), angles d'un polygone régulier et angles supplémentaires, transformations (translation, symétrie centrale, rotation, homothétie), volume du cylindre, fonction affine et lecture graphique.

**Difficulté et gestion du temps** : 2 h pour 5 exercices, soit environ 20-25 min par exercice. L'exercice 1 est entièrement faisable rapidement (questions indépendantes, calculs directs) : ne pas s'y attarder plus de 15 min. L'exercice 5 est très guidé (les questions 1 à 3 préparent la lecture graphique de la question 4). **Questions abordables à ne pas manquer** : exercice 1 en entier, Q1-Q2 de l'exercice 3, Q1 de l'exercice 4, Q1-Q3 de l'exercice 5.

**Limite de la source** : le sujet a été extrait en texte sans OCR. La feuille de calcul de l'exercice 2 et les programmes, copies d'écran et tableaux de l'annexe de l'exercice 4 sont des images non lisibles : pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée, sans inventer aucune valeur (limite détaillée dans la revue). Les figures des exercices 1, 3 et 5 fournissent dans le texte toutes les données utiles (exercice 5 : la fonction $V$ étant donnée, les lectures graphiques se retrouvent par le calcul).

## Exercice 1 (21 points)

Cet exercice est une suite de six questions indépendantes, chacune sur une notion différente. **Rappel de cours** : un nombre est divisible par un entier $d$ si le reste de la division est nul ; avec la décomposition en facteurs premiers, il suffit que celle du nombre contienne celle de $d$. L'écriture scientifique d'un nombre est $a \times 10^n$ avec $1 \leq a < 10$. Pour convertir une vitesse, on convertit la distance et la durée séparément. Un produit est nul si et seulement si l'un de ses facteurs est nul. L'image de $x$ par $f$ est $f(x)$. Dans une configuration de Thalès ((AB) ∥ (ED), A, E, C alignés et B, D, C alignés), les triangles CAB et CED sont semblables et les rapports de longueurs homologues sont égaux.

### Q1
> [!INDICATION]
> Décomposer 21 en produit de facteurs premiers ; un nombre est divisible par 21 si sa propre décomposition contient tous les facteurs de celle de 21.

> [!INDICATION]
> Pour chacun des cinq nombres, repérer la présence du facteur 3 et celle du facteur 7.

#### Solution
$21 = 3 \times 7$ : un nombre est divisible par 21 si et seulement si sa décomposition en facteurs premiers contient à la fois 3 et 7.

$$21 = 3 \times 7$$

- Nombre 1 : $2^2 \times 11 \times 2^3 = 2^5 \times 11$ — ni 3 ni 7 : **non divisible** ;
- Nombre 2 : $2^4 \times 3^4 \times 11$ — 3 présent, 7 absent : **non divisible** ;
- Nombre 3 : $7^3 \times 13 \times 17$ — 7 présent, 3 absent : **non divisible** ;
- Nombre 4 : $2 \times 3 \times 5 \times 7$ — 3 et 7 présents : **divisible** ;
- Nombre 5 : $2^3 \times 3^2 \times 7$ — 3 et 7 présents : **divisible**.

$$\boxed{\text{Les nombres divisibles par 21 sont les nombres 4 et 5.}}$$

> [!METHODE]
> Pour tester la divisibilité par un nombre composé, décomposer ce nombre en facteurs premiers et vérifier la présence de chacun dans la décomposition du nombre étudié.

### Q2
> [!INDICATION]
> L'écriture scientifique $a \times 10^n$ a un seul chiffre non nul avant la virgule ; compter de combien de rangs la virgule doit être décalée vers la droite.

#### Solution
De 0,000 002 76 à 2,76, la virgule est décalée de 6 rangs vers la droite, donc l'exposant est $-6$ :

$$0{,}000\,002\,76 = 2{,}76 \times 10^{-6}$$

$$\boxed{2{,}76 \times 10^{-6}}$$

> [!PIEGE]
> Le signe de l'exposant est négatif quand le nombre est inférieur à 1 : autant de rangs de décalage que de zéros (plus un) avant le premier chiffre significatif.

### Q3
> [!INDICATION]
> Convertir d'abord le kilomètre en mètre et la minute en seconde, puis diviser la distance par la durée.

#### Solution
$1\ \text{km} = 1\,000\ \text{m}$ et $1\ \text{min} = 60\ \text{s}$, donc :

$$v = \frac{2\,640 \times 1\,000}{60}\ \text{m/s}$$

$$v = 44\,000\ \text{m/s}$$

$$\boxed{v = 44\,000\ \text{m/s}}$$

> [!METHODE]
> Une vitesse en km/min se convertit en m/s par $v_{\text{m/s}} = v_{\text{km/min}} \times \dfrac{1000}{60} = v_{\text{km/min}} \times \dfrac{50}{3}$.

### Q4
> [!INDICATION]
> Utiliser la règle du produit nul, puis résoudre chaque équation du premier degré.

#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul :

$$2x - 7 = 0$$

$$3x + 1 = 0$$

$$x = \frac{7}{2}$$

$$x = -\frac{1}{3}$$

$$\boxed{S = \left\{-\dfrac{1}{3}\,;\,\dfrac{7}{2}\right\}}$$

### Q5
> [!INDICATION]
> Remplacer $x$ par $-3$ dans l'expression de $f(x)$ ; calculer le carré en premier.

#### Solution
L'image de $-3$ par $f$ s'obtient en remplaçant $x$ par $-3$ dans $f(x) = 5x^2 + 2$ :

$$f(-3) = 5 \times (-3)^2 + 2$$

$$f(-3) = 5 \times 9 + 2$$

$$f(-3) = 47$$

$$\boxed{f(-3) = 47}$$

> [!PIEGE]
> $(-3)^2 = 9$ et non $-9$ : le carré d'un nombre négatif est positif.

### Q6
> [!INDICATION]
> Reconnaître la configuration de Thalès : (AB) ∥ (ED), avec A, E, C alignés et B, D, C alignés. Quels triangles sont semblables ?

> [!INDICATION]
> Écrire l'égalité des rapports de longueurs homologues, et exprimer CB à l'aide de CD et DB.

#### Solution
Les points A, E, C sont alignés, les points B, D, C sont alignés, et (AB) ∥ (ED) : d'après le théorème de Thalès dans les triangles CAB et CED :

$$\frac{CA}{CE} = \frac{CB}{CD} = \frac{AB}{ED}$$

On a $CB = CD + DB = 3 + 1 = 4$ cm, donc :

$$\frac{AB}{DE} = \frac{CB}{CD}$$

$$DE = \frac{AB \times CD}{CB} = \frac{5 \times 3}{4}$$

$$\boxed{DE = \frac{15}{4} = 3{,}75\ \text{cm}}$$

> [!METHODE]
> Thalès « papillon » : avec deux droites sécantes en C et deux parallèles (AB) et (ED), on a toujours $\dfrac{CA}{CE} = \dfrac{CB}{CD} = \dfrac{AB}{ED}$ ; penser à reconstituer les longueurs composées (ici $CB = CD + DB$).

## Exercice 2 (20 points)

Cet exercice est une étude statistique complète sur une série de 9 températures. **Rappel de cours** : la moyenne est la somme des valeurs divisée par l'effectif ; dans un tableur, la fonction `MOYENNE(plage)` effectue ce calcul. La médiane d'une série de 9 valeurs triées par ordre croissant est la 5e valeur : elle partage la série en deux groupes de 4. L'étendue est max − min. Si on tire une fiche au hasard parmi 9 fiches équiprobables, la probabilité d'un événement est (nombre de cas favorables)/9.

**Note sur la source** : le tableau des températures est une capture d'écran (image) dans le sujet extrait en texte. Les méthodes sont données ci-dessous ; les effectifs et valeurs numériques se lisent directement sur le tableau du sujet original (voir revue).

### Q1
> [!INDICATION]
> Quelle fonction du tableur calcule une moyenne ? Quelle plage de cellules doit-elle couvrir ?

> [!INDICATION]
> La série comporte 9 températures (2010 à 2018) : la plage doit couvrir exactement ces 9 cellules.

#### Solution
La moyenne d'une série s'obtient dans un tableur avec la fonction `MOYENNE`, appliquée à la plage des neuf cellules contenant les températures. Dans la cellule B4, on saisit donc :

`=MOYENNE(` suivi de la plage des 9 cellules des températures, `)`

par exemple `=MOYENNE(B1:B9)` si les températures occupent les cellules B1 à B9 en colonne. L'essentiel est que la plage couvre exactement les neuf valeurs de la série.

$$\boxed{\texttt{=MOYENNE(plage des 9 cellules des températures)}}$$

> [!PIEGE]
> Ne pas inclure dans la plage la cellule qui contiendra la moyenne (référence circulaire) ni les cellules d'en-tête : seules les 9 cellules de températures.

### Q2
> [!INDICATION]
> La moyenne se calcule à la main par somme des 9 valeurs divisée par 9 ; quel arrondi demande l'énoncé ?

#### Solution
La moyenne se calcule en additionnant les neuf températures du tableau et en divisant par l'effectif 9, puis on arrondit au degré Celsius près :

$$\bar{T} = \frac{T_{2010} + T_{2011} + \dots + T_{2018}}{9}$$

**Valeur approchée au degré Celsius près** : on lit les neuf valeurs sur la feuille de calcul, on effectue le calcul ci-dessus et on arrondit à l'entier le plus proche (les valeurs chiffrées figurent sur la capture d'écran du sujet, image non lisible en texte — voir revue).

### Q3
> [!INDICATION]
> Combien de valeurs comporte la série ? Après tri, quelle est la position de la médiane ? Que représente-t-elle concrètement ?

#### Solution
On trie les neuf températures par ordre croissant : la médiane est la 5e valeur de cette série triée.

**Interprétation** : 4 des 9 années ont une température maximale inférieure ou égale à la médiane, et 4 ont une température maximale supérieure ou égale à la médiane. La médiane est donc la température maximale atteinte le 25 juin « une année sur deux » : c'est la valeur centrale de la série.

> [!METHODE]
> Interpréter une médiane : « la moitié des observations sont en dessous, la moitié au-dessus » — ici, 4 années sur 9 de part et d'autre de la 5e valeur.

### Q4
> [!INDICATION]
> Rappeler la définition de l'étendue. La série 2010-2019 ajoute une seule valeur à la série 2010-2018 : que peut être cette valeur pour que l'étendue vaille 18,5 °C ?

> [!INDICATION]
> Noter m le min et M le max de 2010-2018. Discuter selon que T2019 devient le nouveau maximum ou le nouveau minimum.

#### Solution
L'étendue d'une série est : étendue = (valeur maximale) − (valeur minimale). Notons $m$ le minimum et $M$ le maximum des températures de 2010 à 2018 (lus sur le tableau). La série 2010-2019 a pour étendue 18,5 °C. Deux cas :

- si la température de 2019 est le nouveau maximum de la série : $T_{2019} = m + 18{,}5$ ;
- si la température de 2019 est le nouveau minimum de la série : $T_{2019} = M - 18{,}5$.

$$\boxed{T_{2019} = m + 18{,}5\ \text{°C} \text{ (si 2019 est le nouveau max) ou } T_{2019} = M - 18{,}5\ \text{°C} \text{ (si 2019 est le nouveau min)}}$$

(les valeurs de $m$ et $M$ se lisent sur la capture d'écran du tableau — voir revue).

> [!METHODE]
> Étendue avec ajout d'une valeur : si la nouvelle valeur reste entre l'ancien min et l'ancien max, l'étendue ne change pas ; sinon elle devient la nouvelle valeur extrême, et l'étendue se recalcule avec elle.

### Q5a
> [!INDICATION]
> Les 9 fiches sont équiprobables : la probabilité d'un événement est le nombre de fiches favorables divisé par 9. Combien de fiches portent 26 °C ?

#### Solution
Les 9 fiches ont la même probabilité d'être tirées. La probabilité que la température soit égale à 26 °C est le nombre de fiches où $T_{\max} = 26$ divisé par 9 :

$$P(T = 26) = \frac{n_{26}}{9}$$

où $n_{26}$ est l'effectif des températures égales à 26 °C dans le tableau (lu sur la capture — voir revue).

### Q5b
> [!INDICATION]
> Même principe : compter les fiches où la température est inférieure ou égale à 24 °C.

#### Solution
$$P(T \leq 24) = \frac{n_{\leq 24}}{9}$$

où $n_{\leq 24}$ est le nombre de fiches où la température est inférieure ou égale à 24 °C (effectif lu sur le tableau — voir revue).

### Q5c
> [!INDICATION]
> « Plus de 40 % de chance » se traduit par une inégalité sur la probabilité : P > 0,40. Quelle fraction de 9 dépasse 0,40 ?

> [!INDICATION]
> Comparer 3/9 et 4/9 à 0,40 pour trouver le seuil sur l'effectif.

#### Solution
$$P(T > 25) = \frac{n_{> 25}}{9}$$

où $n_{> 25}$ est le nombre de fiches où la température est strictement supérieure à 25 °C. « Plus de 40 % de chance » signifie $P(T > 25) > 0{,}40$. Or :

$$\frac{4}{9} \approx 0{,}444 > 0{,}40$$

$$\frac{3}{9} \approx 0{,}333 < 0{,}40$$

**On a raison de dire que l'on a plus de 40 % de chance de prendre une fiche où la température est supérieure à 25 °C si et seulement si au moins 4 des 9 fiches portent une température strictement supérieure à 25 °C** (critère déduit du texte ; l'effectif exact se lit sur le tableau — voir revue).

> [!METHODE]
> Pour comparer une fréquence $n/9$ à un pourcentage, passer le pourcentage en nombre décimal (40 % = 0,40) et comparer $n$ à $0{,}40 \times 9 = 3{,}6$ : il faut donc $n \geq 4$.

## Exercice 3 (17 points)

Cet exercice enchaîne trois triangles rectangles emboîtés de sommet commun O. **Rappel de cours** : dans un triangle rectangle, $\cos(\text{angle}) = \dfrac{\text{côté adjacent}}{\text{hypoténuse}}$ et $\tan(\text{angle}) = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$ ; le théorème de Pythagore s'écrit $hypoténuse^2 = \text{somme des carrés des deux autres côtés}$. Deux triangles sont égaux (superposables) si leurs côtés homologues sont deux à deux égaux. Un agrandissement de rapport $k$ multiplie les longueurs par $k$ et les aires par $k^2$.

### Q1
> [!INDICATION]
> Le triangle ONM est rectangle en N : quel côté est l'hypoténuse ? Quelle formule de trigonométrie fait intervenir l'angle en O, le côté ON et le côté MN ?

> [!INDICATION]
> Exprimer MN en fonction de ON et de tan(32°), puis calculer.

#### Solution
Le triangle ONM est rectangle en N, donc dans ce triangle :

$$\tan(\widehat{MON}) = \frac{MN}{ON}$$

$$MN = ON \times \tan(32°) = 6 \times \tan(32°)$$

$$MN \approx 3{,}749\ \text{cm}$$

$$\boxed{MN \approx 3{,}7\ \text{cm}\ \text{(au millimètre près)}}$$

> [!PIEGE]
> Dans un triangle rectangle, la tangente = opposé/adjacent ; ne pas confondre avec le sinus (opposé/hypoténuse) et le cosinus (adjacent/hypoténuse).

### Q2
> [!INDICATION]
> Le triangle OPQ est rectangle en P : quelle est l'hypoténuse ? Appliquer le théorème de Pythagore.

> [!INDICATION]
> Isoler OP², calculer 6,5² − 2,5², conclure sur OP.

#### Solution
Le triangle OPQ est rectangle en P, donc d'après le théorème de Pythagore :

$$OQ^2 = OP^2 + PQ^2$$

$$OP^2 = OQ^2 - PQ^2 = 6{,}5^2 - 2{,}5^2$$

$$OP^2 = 42{,}25 - 6{,}25 = 36$$

$$\boxed{OP = 6\ \text{cm}}$$

> [!METHODE]
> 6,5 et 2,5 forment avec 6 un triplet pythagoricien (6 ; 2,5 ; 6,5) = (12 ; 5 ; 13) × 0,5 : reconnaître $6^2 + 2{,}5^2 = 36 + 6{,}25 = 42{,}25 = 6{,}5^2$.

### Q3
> [!INDICATION]
> Deux triangles égaux ont leurs côtés homologues égaux. Quels côtés de ONM et OPQ peut-on comparer (côtés opposés à l'angle en O, ou hypoténuses) ?

#### Solution
D'après Q1 et Q2 : $ON = OP = 6$ cm, mais $MN \approx 3{,}7$ cm et $PQ = 2{,}5$ cm, donc $MN \neq PQ$. Si les deux triangles rectangles étaient égaux (superposables), leurs côtés homologues seraient égaux, en particulier les côtés opposés à l'angle en O. Ce n'est pas le cas. On peut aussi comparer les hypoténuses :

$$OM = \frac{ON}{\cos(32°)} \approx 7{,}1\ \text{cm} \neq 6{,}5\ \text{cm} = OQ$$

$$\boxed{\text{Les triangles ONM et OPQ ne sont pas des triangles égaux.}}$$

> [!PIEGE]
> « Égaux » signifie superposables, pas « de même aire » ni « de même forme approchée » : comparer les longueurs homologues, pas seulement un côté égal (ON = OP = 6 ne suffit pas).

### Q4
> [!INDICATION]
> « OPQ est un agrandissement de ORS » : quel est le rapport k ? Le calculer avec les longueurs issues de O homologues (OQ et OS).

> [!INDICATION]
> Calculer l'aire de OPQ (triangle rectangle), puis utiliser le fait que les aires sont multipliées par k² dans un agrandissement.

#### Solution
Le triangle OPQ est un agrandissement du triangle ORS : le rapport d'agrandissement est le quotient des longueurs homologues issues de O :

$$k = \frac{OQ}{OS} = \frac{6{,}5}{3{,}25} = 2$$

L'aire du triangle OPQ (rectangle en P) est :

$$\mathcal{A}_{OPQ} = \frac{OP \times PQ}{2} = \frac{6 \times 2{,}5}{2} = 7{,}5\ \text{cm}^2$$

Lors d'un agrandissement de rapport $k$, les aires sont multipliées par $k^2$ :

$$\mathcal{A}_{ORS} = \frac{\mathcal{A}_{OPQ}}{k^2} = \frac{7{,}5}{2^2} = \frac{7{,}5}{4}$$

$$\boxed{\mathcal{A}_{ORS} = 1{,}875\ \text{cm}^2}$$

> [!METHODE]
> Agrandissement de rapport k : longueurs × k, aires × k², volumes × k³. Ici k = 2, donc l'aire est divisée par 4 quand on « redescend » de OPQ à ORS.

## Exercice 4 (19 points)

Cet exercice mêle géométrie des angles et programmation par blocs (type Scratch) autour d'un pentagone régulier. **Rappel de cours** : la somme des angles intérieurs d'un polygone à $n$ côtés vaut $(n-2) \times 180°$ ; dans un polygone régulier, chaque angle intérieur vaut cette somme divisée par $n$, et chaque angle extérieur vaut $360°/n$. Deux angles sont supplémentaires si leur somme vaut 180°. Une translation déplace chaque point d'un même vecteur (orientation conservée) ; une symétrie centrale envoie M sur M' tel que le centre soit le milieu de [MM'] ; une rotation tourne chaque point d'un angle donné autour d'un centre ; une homothétie de centre O et de rapport $k$ envoie M sur M' aligné avec O et M, avec $OM' = k \times OM$. Dans un bloc de tracé, « avancer de L pas » trace un segment de longueur L et « tourner de a degrés » change l'orientation de a degrés.

### Q1
> [!INDICATION]
> Combien vaut chaque angle intérieur d'un pentagone régulier ? Le calculer avec la formule des polygones.

> [!INDICATION]
> E appartient à la demi-droite [Dy) : quels angles en E sont supplémentaires ? Conclure.

#### Solution
Dans un pentagone régulier, chaque angle intérieur mesure :

$$\frac{(5-2) \times 180°}{5} = 108°$$

Donc l'angle $\widehat{DEF} = 108°$. Le point E appartient à la demi-droite $[Dy)$, donc les points D, E et la direction $y$ sont alignés : les angles $\widehat{FED}$ et $\widehat{FEy}$ sont supplémentaires.

$$\widehat{FEy} = 180° - \widehat{FED}$$

$$\widehat{FEy} = 180° - 108°$$

$$\boxed{\widehat{FEy} = 72°}$$

> [!METHODE]
> Angle extérieur d'un polygone régulier = 360°/n : on le retrouve ici comme supplément de l'angle intérieur (180° − 108° = 72°), cohérent avec 360°/5.

### Q2a
> [!INDICATION]
> Un pentagone régulier a combien de côtés ? Le bloc « répéter … fois » doit donc répéter combien de fois le tracé d'un côté ?

> [!INDICATION]
> Après chaque côté, de quel angle faut-il tourner pour refermer le polygone ? Penser à la somme des angles extérieurs (360°).

#### Solution
Un pentagone régulier a 5 côtés égaux et la somme de ses angles extérieurs vaut 360°, donc chaque « tour » vaut $360°/5 = 72°$. Le bloc « pentagone » se complète ainsi :

```text
définir pentagone
  répéter 5 fois
    avancer de (longueur) pas
    tourner à droite de 72 degrés
```

La variable « longueur » règle la longueur des côtés.

> [!PIEGE]
> Ne pas tourner de 108° (angle intérieur) : dans un tracé, c'est l'angle extérieur (72°) qui fait « tourner » le lutin entre deux côtés.

### Q2b
> [!INDICATION]
> Lire dans chaque programme l'instruction qui transforme le pentagone : translation de vecteur, rotation d'angle autour d'un point, ou symétrie par rapport à un point.

> [!INDICATION]
> Sur chaque copie d'écran, reconnaître la transformation à la position relative des deux pentagones : même orientation et déplacé (translation), retourné par rapport à un centre (symétrie centrale), tourné (rotation).

#### Solution
**Méthode** (les trois programmes et les trois copies d'écran sont des images du sujet ; on associe chaque prénom à sa copie d'écran et à sa transformation en appliquant les critères suivants) :

- **translation** : le pentagone image a la même orientation que le pentagone initial et est simplement déplacé d'un vecteur ;
- **symétrie centrale** : le pentagone image est « retourné » par rapport à un centre (les deux pentagones sont symétriques l'un de l'autre par rapport à un point) ;
- **rotation** : le pentagone image est tourné d'un angle autour d'un centre.

Dans chaque programme, l'instruction de transformation se lit dans le code (translation de vecteur, rotation d'angle autour d'un point, symétrie par rapport à un point) ; sur chaque copie d'écran, on reconnaît la transformation à la position relative des deux pentagones. Le tableau de l'annexe se complète alors en associant Camille, Lou et Zoé aux copies d'écran 1, 2, 3 et aux trois transformations (limite de l'extraction texte signalée dans la revue).

> [!METHODE]
> Pour distinguer les trois transformations sur une figure : translation → deux figures « parallèles », même orientation ; rotation → même figure tournée autour d'un point ; symétrie centrale → figure « retournée », le centre de symétrie est le milieu de tout segment joignant un point et son image.

### Q2c
> [!INDICATION]
> Rappeler la définition d'une homothétie de centre O et de rapport k : que deviennent les coordonnées / les longueurs ?

> [!INDICATION]
> Dans le programme, quelles instructions faut-il ordonner pour obtenir le pentagone image (multiplication par k) puis le tracer ? Respecter l'ordre imposé pour les deux instructions repérées 1re et 6e.

#### Solution
**Méthode** : une homothétie de centre O et de rapport $k$ transforme un point M en un point M' tel que O, M, M' soient alignés et $OM' = k \times OM$. Dans le programme de Sofia, le pentagone image s'obtient en multipliant par le rapport $k$ les coordonnées (ou les longueurs) du pentagone initial : on place l'instruction de multiplication par $k$ après la définition des sommets du pentagone et avant le tracé de l'image, en respectant l'ordre d'apparition imposé pour les deux instructions repérées (1re et 6e) dans le tableau de l'annexe (tableau en image — limite signalée dans la revue).

> [!PIEGE]
> Une homothétie n'est ni une translation ni une rotation : l'image est « agrandie ou rétrécie » par rapport au centre, sans tourner ni déplacer. Dans le programme, c'est le rapport k qui multiplie les coordonnées, pas un angle ni un vecteur.

## Exercice 5 (23 points)

Cet exercice modélise la vidange d'une piscine cylindrique par une pompe à débit constant. **Rappel de cours** : le volume d'un cylindre de rayon $R$ et de hauteur $h$ est $V = \pi R^2 h$. Un débit de $D$ m³/h signifie que $D$ m³ sont pompés en 1 h ; en $t$ heures, le volume pompé est $D \times t$. Pour passer de m³/h à m³/min, on divise par 60. La fonction $V(t) = 61{,}1 - 0{,}235\,t$ est affine : sa représentation graphique est une droite ; l'antécédent d'un nombre par une fonction se lit à l'intersection de la courbe avec la droite horizontale correspondante.

### Q1
> [!INDICATION]
> Quelle est la formule du volume d'un cylindre de rayon R et de hauteur h ?

> [!INDICATION]
> Remplacer R = 3,60 m et h = 1,50 m, calculer, puis arrondir au dixième de m³ comme demandé.

#### Solution
Le bassin est un cylindre de rayon $R = 3{,}60$ m et de hauteur $h = 1{,}50$ m. Son volume est :

$$V = \pi \times R^2 \times h = \pi \times 3{,}6^2 \times 1{,}5$$

$$V = 19{,}44\,\pi \approx 61{,}07\ \text{m}^3$$

$$\boxed{V \approx 61{,}1\ \text{m}^3\ \text{(arrondi au dixième de m}^3\text{)}}$$

### Q2
> [!INDICATION]
> Quel volume la pompe a-t-elle vidé en 2 h ? Quel calcul faut-il faire ensuite avec le volume initial ?

#### Solution
La pompe débite $14{,}1\ \text{m}^3/\text{h}$. En 2 heures, le volume pompé est :

$$14{,}1 \times 2 = 28{,}2\ \text{m}^3$$

Le volume restant à vider est :

$$V_{\text{restant}} = 61{,}1 - 28{,}2$$

$$\boxed{V_{\text{restant}} = 32{,}9\ \text{m}^3}$$

> [!METHODE]
> Volume pompé = débit × durée : toujours vérifier la cohérence des unités (ici h avec m³/h).

### Q3a
> [!INDICATION]
> Convertir le débit 14,1 m³/h en m³/min. Après t minutes, quel volume a été pompé ?

> [!INDICATION]
> Le volume restant est le volume initial (61,1 m³, question 1) moins le volume pompé. Retrouver l'expression V(t) = 61,1 − 0,235 t.

#### Solution
Le débit de la pompe, exprimé en m³/min, est :

$$\frac{14{,}1}{60} = 0{,}235\ \text{m}^3/\text{min}$$

Après $t$ minutes d'utilisation, la pompe a donc vidé $0{,}235\,t$ m³. Le volume restant à vider dans le bassin est le volume initial moins le volume pompé :

$$V(t) = 61{,}1 - 0{,}235\,t$$

$$\boxed{V(t) = 61{,}1 - 0{,}235\,t\ \text{(en m}^3\text{, avec } t \text{ en minutes)}}$$

### Q3b
> [!INDICATION]
> On veut le temps t tel que V(t) = 30 : poser l'équation, isoler t, calculer, puis arrondir à la minute près.

#### Solution
On cherche $t$ tel que $V(t) = 30$ :

$$61{,}1 - 0{,}235\,t = 30$$

$$0{,}235\,t = 31{,}1$$

$$t = \frac{31{,}1}{0{,}235} \approx 132{,}34$$

$$\boxed{t \approx 132\ \text{min}\ \text{(à la minute près)}}$$

> [!PIEGE]
> « À la minute près » : 132,34 min se lit 132 min (et non 133) ; l'arrondi se fait sur la valeur exacte, pas en arrondissant d'abord les étapes intermédiaires.

### Q4a
> [!INDICATION]
> L'antécédent de 40 par V se lit sur la courbe à l'ordonnée 40. Comme V est donnée, on peut aussi résoudre V(t) = 40.

> [!INDICATION]
> Ne pas oublier d'interpréter le résultat dans le contexte : que se passe-t-il pour la piscine à cet instant ?

#### Solution
L'antécédent de 40 par $V$ se lit graphiquement à l'intersection de la courbe avec la droite horizontale d'ordonnée 40 ; il se retrouve par le calcul :

$$61{,}1 - 0{,}235\,t = 40$$

$$0{,}235\,t = 21{,}1$$

$$t = \frac{21{,}1}{0{,}235} \approx 89{,}8$$

$$\boxed{t \approx 90\ \text{min}}$$

**Interprétation** : au bout d'environ 90 minutes (1 h 30 min) de fonctionnement de la pompe, il reste 40 m³ d'eau à vider dans le bassin.

### Q4b
> [!INDICATION]
> La piscine est vide quand le volume restant est nul : lire l'intersection de la courbe avec l'axe des abscisses, ou résoudre V(t) = 0.

#### Solution
La pompe vide complètement le bassin lorsque $V(t) = 0$, c'est-à-dire à l'intersection de la courbe avec l'axe des abscisses. Par le calcul :

$$61{,}1 - 0{,}235\,t = 0$$

$$t = \frac{61{,}1}{0{,}235} = 260$$

$$\boxed{t = 260\ \text{min} = 4\ \text{h}\ 20\ \text{min}}$$

> [!METHODE]
> Lecture graphique d'une fonction affine : l'antécédent de y₀ est l'abscisse du point de la droite d'ordonnée y₀ ; la racine (V = 0) est l'intersection avec l'axe des abscisses. Ici, la droite passe par (0 ; 61,1) et (260 ; 0), de pente −0,235.

## Bilan

**Méthodes à retenir** :

- **Arithmétique et calculs de base** (exercice 1) : divisibilité via les facteurs premiers ($21 = 3 \times 7$) ; écriture scientifique (décaler la virgule, exposant négatif si nombre < 1) ; conversion d'unités ($1\ \text{km} = 1000\ \text{m}$, $1\ \text{min} = 60\ \text{s}$) ; équation produit nul ; image d'un nombre par une fonction (attention au carré d'un négatif) ; théorème de Thalès avec reconstitution des longueurs composées ($CB = CD + DB$).
- **Statistiques** (exercice 2) : fonction `MOYENNE(plage)` du tableur ; moyenne = somme/effectif ; médiane = valeur centrale d'une série impaire triée (5e sur 9) ; étendue = max − min, et comportement de l'étendue quand on ajoute une valeur ; probabilité sur un tirage équiprobable = effectif favorable / effectif total ; pour comparer à un pourcentage, passer en décimal ($40\,\% = 0{,}40$) et multiplier par l'effectif total.
- **Géométrie** (exercice 3) : trigonométrie du triangle rectangle ($\tan = \text{opposé}/\text{adjacent}$) ; théorème de Pythagore ; deux triangles égaux ont leurs côtés homologues égaux (comparer MN et PQ, ou OM et OQ) ; agrandissement de rapport $k$ : longueurs × $k$, aires × $k^2$.
- **Angles et transformations** (exercice 4) : angle intérieur d'un polygone régulier à $n$ côtés = $(n-2)×180°/n$, angle extérieur = $360°/n$ ; angles supplémentaires (somme 180°) ; bloc de tracé d'un polygone régulier (répéter $n$ fois : avancer, tourner de $360°/n$) ; reconnaître translation / symétrie centrale / rotation / homothétie sur un programme et une figure.
- **Grandeurs et fonctions** (exercice 5) : volume du cylindre $V = \pi R^2 h$ ; débit × durée = volume pompé ; conversion m³/h → m³/min (diviser par 60) ; fonction affine $V(t) = 61{,}1 - 0{,}235\,t$ : résolution de $V(t) = y_0$ et lecture graphique (antécédent = abscisse au point d'ordonnée $y_0$, racine = intersection avec l'axe des abscisses).

**Pré-requis à revoir** : décomposition en facteurs premiers et critères de divisibilité, écriture scientifique, conversions d'unités, équations produit nul, théorème de Thalès, statistiques (moyenne, médiane, étendue, fréquence), tableur (fonction MOYENNE), trigonométrie du triangle rectangle, Pythagore, agrandissement et aires, angles des polygones réguliers, transformations usuelles, volume du cylindre, fonction affine et lecture graphique.

**Questions classiques transposables à d'autres sujets** : Q1 (divisibilité par un composé), Q2 (écriture scientifique), Q3 (conversion km/min → m/s), Q4 (équation produit nul), Q6 (Thalès « papillon »), exercice 2 en entier (étude statistique complète d'une série de 9 valeurs), Q1-Q2 de l'exercice 3 (trigonométrie + Pythagore), Q4 de l'exercice 3 (agrandissement et aires), Q1 de l'exercice 4 (angle extérieur d'un polygone régulier), exercice 5 en entier (modélisation d'une vidange par une fonction affine).

**Limites** : la feuille de calcul de l'exercice 2 et les documents de l'exercice 4 (programmes, copies d'écran, tableaux de l'annexe) sont des images non lisibles dans l'extraction texte : méthodes données, réponses déductibles du texte indiquées, aucune valeur inventée — la revue détaille ces limites. Les lectures graphiques de l'exercice 5 sont exactes car la fonction $V$ est fournie dans l'énoncé.
