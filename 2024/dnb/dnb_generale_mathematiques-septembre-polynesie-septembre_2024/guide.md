# DNB Générale — Mathématiques (septembre) — Polynésie septembre 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1674d139b41170510e667a8a85ce56c594b50938#diff-a8f51eea1f43d59c6d3c465b3c19541ca3a2c689511d82460dd749983e188c38) |

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2024 — sujet de Polynésie (code 24GENMATPO3, durée 2 h 00, barème sur 100 points, 7 pages dont l'annexe page 7 à rendre avec la copie). La calculatrice avec mode examen actif est autorisée, ainsi que la calculatrice « type collège ». Le sujet comporte **cinq exercices indépendants**, à traiter dans l'ordre de son choix :

- **Exercice 1 (21 points)** — six questions indépendantes et courtes : divisibilité (décomposition en facteurs premiers), écriture scientifique, conversion d'unité de vitesse, équation produit nul, image par une fonction, théorème de Thalès ;
- **Exercice 2 (20 points)** — statistiques sur les températures maximales $T_{\max}$ atteintes à Strasbourg le 25 juin de 2010 à 2018 : formule de tableur, moyenne, médiane, étendue d'une série élargie à 2019, probabilités sur 9 fiches ;
- **Exercice 3 (17 points)** — trois triangles rectangles de sommet commun O : trigonométrie dans le triangle rectangle, théorème de Pythagore, comparaison de triangles, agrandissement et aires ;
- **Exercice 4 (19 points)** — pentagone régulier DEFGH et transformations du plan : angle et angles supplémentaires, bloc de tracé « pentagone », identification de translation / symétrie centrale / rotation, homothétie (questions 2.a à 2.c sur l'annexe à rendre) ;
- **Exercice 5 (23 points)** — vidange d'une piscine cylindrique (rayon 3,60 m, hauteur 1,50 m) par une pompe de débit 14,1 m³/h : volume du cylindre, volume restant, fonction affine $V(t)$, lectures graphiques.

**Notions du programme mobilisées** : arithmétique (facteurs premiers, divisibilité), écriture scientifique, grandeurs composées (vitesse), équations produit nul, calcul littéral et image, théorème de Thalès, statistiques (moyenne, médiane, étendue, fréquence/probabilité), tableur (fonction MOYENNE), trigonométrie du triangle rectangle (cosinus, tangente), théorème de Pythagore, agrandissement-réduction (rapport $k$, aires × $k^2$), angles d'un polygone régulier et angles supplémentaires, transformations (translation, symétrie centrale, rotation, homothétie), volume du cylindre, fonction affine et lecture graphique.

**Difficulté et gestion du temps** : 2 h pour 5 exercices, soit environ 20-25 min par exercice. L'exercice 1 est entièrement faisable rapidement (questions indépendantes, calculs directs) : ne pas s'y attarder plus de 15 min. L'exercice 5 est très guidé (les questions 1 à 3 préparent la lecture graphique de la question 4). **Questions abordables à ne pas manquer** : exercice 1 en entier, Q1-Q2 de l'exercice 3, Q1 de l'exercice 4, Q1-Q3 de l'exercice 5.

## Exercice 1 (21 points)

Cet exercice est une suite de six questions indépendantes, chacune sur une notion différente. **Rappel de cours** : un entier est divisible par un entier $d$ non nul si le reste de la division est nul ; avec la décomposition en facteurs premiers, il suffit que celle du nombre contienne celle de $d$.

L'écriture scientifique d'un nombre positif non nul est $a \times 10^n$ avec $1 \leq a < 10$ et $n$ entier. Pour convertir une vitesse, on convertit la distance et la durée séparément. Un produit est nul si et seulement si l'un de ses facteurs est nul. L'image de $x$ par $f$ est $f(x)$. Dans une configuration de Thalès ((AB) ∥ (ED), A, E, C alignés et B, D, C alignés), les triangles CAB et CED sont semblables et les rapports de longueurs homologues sont égaux.

### Q1
> [!INDICATION]
> Décomposer 21 en produit de facteurs premiers ; un nombre est divisible par 21 si sa propre décomposition contient tous les facteurs de celle de 21.

> [!INDICATION]
> Pour chacun des cinq nombres, repérer la présence du facteur 3 et celle du facteur 7.

#### Solution
$21 = 3 \times 7$ : un nombre est divisible par 21 si et seulement si sa décomposition en facteurs premiers contient à la fois 3 et 7.

$$21 = 3 \times 7$$

- Nombre 1 : $2^2 \times 11 \times 23$ — ni 3 ni 7 : **non divisible** ;
- Nombre 2 : $2^4 \times 3^4 \times 11$ — 3 présent, 7 absent : **non divisible** ;
- Nombre 3 : $7^3 \times 13 \times 17$ — 7 présent, 3 absent : **non divisible** ;
- Nombre 4 : $2 \times 3 \times 5 \times 7$ — 3 et 7 présents : **divisible** ;
- Nombre 5 : $2^3 \times 3^2 \times 7$ — 3 et 7 présents : **divisible**.

$$\boxed{\text{Les nombres divisibles par 21 sont les nombres 4 et 5.}}$$

> [!METHODE]
> Pour tester la divisibilité par un nombre composé, le décomposer en facteurs premiers. Chaque facteur premier doit apparaître dans la décomposition du nombre étudié avec un exposant au moins aussi grand.

### Q2
> [!INDICATION]
> L'écriture scientifique $a \times 10^n$ a un seul chiffre non nul avant la virgule ; compter de combien de rangs la virgule doit être décalée vers la droite.

#### Solution
$$\boxed{2{,}76 \times 10^{-6}}$$

> [!PIEGE]
> Pour un nombre strictement compris entre 0 et 1, l'exposant est négatif. Ici, cinq zéros séparent la virgule du premier chiffre non nul, donc on décale la virgule de six rangs vers la droite.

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

- Si $2x - 7 = 0$, alors $x = \dfrac{7}{2}$.
- Si $3x + 1 = 0$, alors $x = -\dfrac{1}{3}$.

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

D est entre B et C, donc $CB = CD + DB = 3 + 1 = 4$ cm. On en déduit le rapport suivant.

$$\frac{AB}{DE} = \frac{CB}{CD}$$

$$DE = \frac{AB \times CD}{CB} = \frac{5 \times 3}{4}$$

$$\boxed{DE = \frac{15}{4} = 3{,}75\ \text{cm}}$$

> [!METHODE]
> Ici, les triangles CED et CAB sont emboîtés. Avec deux droites sécantes en C et deux parallèles (AB) et (ED), on a toujours $\dfrac{CA}{CE} = \dfrac{CB}{CD} = \dfrac{AB}{ED}$. Penser à reconstituer les longueurs composées (ici $CB = CD + DB$).

## Exercice 2 (20 points)

Cet exercice est une étude statistique complète sur une série de 9 températures. **Rappel de cours** : la moyenne est la somme des valeurs divisée par l'effectif ; dans un tableur, la fonction `MOYENNE(plage)` effectue ce calcul. La médiane d'une série de 9 valeurs triées par ordre croissant est la 5e valeur : quatre valeurs la précèdent et quatre la suivent. L'étendue est max − min. Si on tire une fiche au hasard parmi 9 fiches équiprobables, la probabilité d'un événement est (nombre de cas favorables)/9.

De 2010 à 2018, les températures maximales relevées à Strasbourg le 25 juin sont, dans l'ordre, 29 °C, 23,1 °C, 22,6 °C, 17,4 °C, 23,4 °C, 25,7 °C, 25,2 °C, 26 °C et 24 °C.

### Q1
> [!INDICATION]
> Quelle fonction du tableur calcule une moyenne ? Quelle plage de cellules doit-elle couvrir ?

> [!INDICATION]
> La série comporte 9 températures (2010 à 2018) : la plage doit couvrir exactement ces 9 cellules.

#### Solution
Les neuf températures occupent les cellules B2 à J2. Dans la cellule B4, on saisit **`=MOYENNE(B2:J2)`**.

> [!PIEGE]
> Ne pas inclure dans la plage la cellule qui contiendra la moyenne (référence circulaire) ni les cellules d'en-tête : seules les 9 cellules de températures.

### Q2
> [!INDICATION]
> La moyenne se calcule à la main par somme des 9 valeurs divisée par 9 ; quel arrondi demande l'énoncé ?

#### Solution
La moyenne des neuf températures, arrondie au degré près, est de **24 °C**.

### Q3
> [!INDICATION]
> Combien de valeurs comporte la série ? Après tri, quelle est la position de la médiane ? Que représente-t-elle concrètement ?

#### Solution
On trie les neuf températures par ordre croissant : la médiane est la 5e valeur de cette série triée.

La médiane indiquée en B5 est **24 °C**. Sur les neuf années, la température maximale du 25 juin a été strictement inférieure à 24 °C quatre fois, égale à 24 °C une fois et strictement supérieure à 24 °C quatre fois.

> [!METHODE]
> Au moins la moitié des valeurs sont inférieures ou égales à la médiane et au moins la moitié lui sont supérieures ou égales. Ici, on compte cinq années sur neuf dans chaque groupe, car l'année 2018 appartient aux deux.

### Q4
> [!INDICATION]
> Rappeler la définition de l'étendue. La série 2010-2019 ajoute une seule valeur à la série 2010-2018 : que peut être cette valeur pour que l'étendue vaille 18,5 °C ?

> [!INDICATION]
> Repérer le minimum et le maximum de 2010 à 2018. Examiner les deux cas où $T_{2019}$ devient le nouveau maximum ou le nouveau minimum.

#### Solution
De 2010 à 2018, le minimum est de 17,4 °C et le maximum de 29 °C. L'étendue passe de 11,6 °C à 18,5 °C avec la seule valeur de 2019. Celle-ci doit donc être un nouvel extrême.

- Si 2019 donne le nouveau maximum, on ajoute l'étendue à l'ancien minimum. On obtient $17{,}4 + 18{,}5 = 35{,}9$ °C.
- Si 2019 donne le nouveau minimum, on retranche l'étendue à l'ancien maximum. On obtient $29 - 18{,}5 = 10{,}5$ °C.

**Les deux valeurs, 35,9 °C et 10,5 °C, sont possibles.** L'énoncé ne permet pas de trancher.

> [!METHODE]
> Étendue avec ajout d'une valeur : si la nouvelle valeur reste entre l'ancien min et l'ancien max, l'étendue ne change pas ; sinon elle devient la nouvelle valeur extrême, et l'étendue se recalcule avec elle.

### Q5a
> [!INDICATION]
> Les 9 fiches sont équiprobables : la probabilité d'un événement est le nombre de fiches favorables divisé par 9. Combien de fiches portent 26 °C ?

#### Solution
Les 9 fiches ont la même probabilité d'être tirées. On note $T$ la température en degrés Celsius inscrite sur la fiche tirée. Seule la fiche de 2017 indique 26 °C.

$$\boxed{P(T = 26) = \frac{1}{9}}$$

### Q5b
> [!INDICATION]
> Même principe : compter les fiches où la température est inférieure ou égale à 24 °C.

#### Solution
Les fiches de 2011, 2012, 2013, 2014 et 2018 indiquent au plus 24 °C. On compte donc 5 fiches favorables sur 9.

$$\boxed{P(T \le 24) = \frac{5}{9}}$$

### Q5c
> [!INDICATION]
> « Plus de 40 % de chance » se traduit par une inégalité sur la probabilité : P > 0,40. Combien de fiches favorables faut-il au minimum sur les neuf ?

> [!INDICATION]
> Comparer 3/9 et 4/9 à 0,40 pour trouver le seuil sur l'effectif.

#### Solution
Les quatre fiches de 2010, 2015, 2016 et 2017 indiquent une température strictement supérieure à 25 °C.

$$P(T > 25) = \frac{4}{9} \approx 44{,}4\,\%$$

**Oui, cette probabilité dépasse 40 %.**

> [!METHODE]
> Pour comparer une fréquence $n/9$ à un pourcentage, passer le pourcentage en nombre décimal (40 % = 0,40) et comparer $n$ à $0{,}40 \times 9 = 3{,}6$ : il faut donc $n \geq 4$.

## Exercice 3 (17 points)

Cet exercice enchaîne trois triangles rectangles de sommet commun O. **Rappel de cours** : dans un triangle rectangle, $\cos(\text{angle}) = \dfrac{\text{côté adjacent}}{\text{hypoténuse}}$ et $\tan(\text{angle}) = \dfrac{\text{côté opposé}}{\text{côté adjacent}}$ ; le théorème de Pythagore s'écrit $\text{hypoténuse}^2 = \text{somme des carrés des deux autres côtés}$. Deux triangles sont égaux (superposables) si leurs côtés homologues sont deux à deux égaux. Un agrandissement de rapport $k$ multiplie les longueurs par $k$ et les aires par $k^2$.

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
> En doublant les trois longueurs, on reconnaît le triplet pythagoricien $(12, 5, 13)$, car $12^2 + 5^2 = 13^2$.

### Q3
> [!INDICATION]
> Deux triangles égaux ont leurs côtés homologues égaux. Quels côtés de ONM et OPQ peut-on comparer (côtés opposés à l'angle en O, ou hypoténuses) ?

#### Solution
Les deux triangles sont rectangles et $ON = OP = 6$ cm. S'ils étaient superposables, le second côté de l'angle droit aurait aussi la même longueur dans les deux triangles. Or, d'après la question 1, $MN \approx 3{,}7$ cm, tandis que $PQ = 2{,}5$ cm. On peut aussi comparer les hypoténuses.

$$OM = \frac{ON}{\cos(32^\circ)} \approx 7{,}1\ \text{cm}$$

Or $OQ = 6{,}5$ cm, donc $OM \neq OQ$.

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

$$
\begin{aligned}
k &= \frac{OQ}{OS} \\
  &= \frac{6{,}5}{3{,}25} \\
  &= 2
\end{aligned}
$$

L'aire du triangle OPQ (rectangle en P) est :

$$
\begin{aligned}
\mathcal{A}_{OPQ} &= \frac{OP \times PQ}{2} \\
  &= \frac{6 \times 2{,}5}{2} \\
  &= 7{,}5\ \text{cm}^2
\end{aligned}
$$

Lors d'un agrandissement de rapport $k$, les aires sont multipliées par $k^2$ :

$$
\begin{aligned}
\mathcal{A}_{ORS} &= \frac{\mathcal{A}_{OPQ}}{k^2} \\
  &= \frac{7{,}5}{2^2} \\
  &= \frac{7{,}5}{4}
\end{aligned}
$$

$$\boxed{\mathcal{A}_{ORS} = 1{,}875\ \text{cm}^2}$$

> [!METHODE]
> Agrandissement de rapport k : longueurs × k, aires × k², volumes × k³. Ici k = 2, donc l'aire est divisée par 4 quand on « redescend » de OPQ à ORS.

## Exercice 4 (19 points)

Cet exercice mêle géométrie des angles et programmation par blocs (type Scratch) autour d'un pentagone régulier. Deux angles sont supplémentaires si leur somme vaut 180°. Dans un polygone régulier à $n$ côtés, chaque angle extérieur mesure $360^\circ/n$.

Une translation déplace chaque point dans la même direction, dans le même sens et de la même distance. Une symétrie centrale envoie M sur M' de sorte que le centre soit le milieu de [MM']. Une rotation fait tourner chaque point d'un angle donné autour d'un centre. Dans une homothétie de centre O et de rapport positif $k$, l'image M' d'un point M distinct de O appartient à la demi-droite $[OM)$ et vérifie $OM' = k \times OM$.

Lorsque le stylo est en position d'écriture, « avancer de L pas » trace un segment de longueur L. L'instruction « tourner de a degrés » change l'orientation de a degrés.

### Q1
> [!INDICATION]
> Quelle mesure l'énoncé donne-t-il pour l'angle intérieur du pentagone en E ?

> [!INDICATION]
> E appartient à la demi-droite [Dy) : quels angles en E sont supplémentaires ? Conclure.

#### Solution
D'après l'énoncé, $\widehat{FED} = 108^\circ$. Comme E appartient à la demi-droite $[Dy)$, les demi-droites $[ED)$ et $[Ey)$ sont opposées. Les angles $\widehat{FED}$ et $\widehat{FEy}$ sont donc supplémentaires.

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
  stylo en position d'écriture
  répéter 5 fois
    avancer de (longueur) pas
    tourner à gauche de 72 degrés
  relever le stylo
```

La variable « longueur » règle la longueur des côtés.

> [!PIEGE]
> Ne pas tourner de 108° (angle intérieur) : dans un tracé, c'est l'angle extérieur (72°) qui fait « tourner » le lutin entre deux côtés.

### Q2b
> [!INDICATION]
> Comparer la ligne 7 des trois programmes. Entre les deux tracés, le lutin change-t-il de position ou d'orientation ?

> [!INDICATION]
> Sur chaque copie d'écran, reconnaître la transformation à la position relative des deux pentagones : même orientation et déplacé (translation), retourné par rapport à un centre (symétrie centrale), tourné (rotation).

#### Solution
- **Camille — copie d'écran 3 — translation** de 120 pas vers la droite.
- **Lou — copie d'écran 1 — rotation** de 60° dans le sens inverse des aiguilles d'une montre autour du point de départ.
- **Zoé — copie d'écran 2 — symétrie centrale** dont le centre est le point de départ.

> [!METHODE]
> Le bloc « pentagone » ramène le lutin à son point de départ, avec son orientation initiale et le stylo levé. Camille peut ainsi avancer sans tracer de trait. Lou et Zoé tournent sur place. Le demi-tour de Zoé réalise une symétrie centrale.

### Q2c
> [!INDICATION]
> Pour agrandir le pentagone en gardant le même sommet de départ et la même orientation, quelle variable faut-il modifier ?

> [!INDICATION]
> Respecter les rangs 1 et 6 déjà indiqués. Où placer la multiplication de la longueur pour que les deux pentagones aient des tailles différentes ?

#### Solution
Un ordre possible pour le programme de Sofia est le suivant.

1. Quand le drapeau est cliqué
2. Effacer tout
3. Aller à $x = 0$, $y = 0$
4. S'orienter à 90°
5. Mettre « longueur » à 60
6. Pentagone
7. Mettre « longueur » à « longueur » × 1,5
8. Pentagone

De haut en bas, les rangs à inscrire dans le tableau de l'annexe sont **2, 4, 6, 1, 5, 3, 8, 7**.

> [!PIEGE]
> Si l'on effectue la multiplication avant le premier appel du bloc, les deux tracés se superposent. En la multipliant par 1,5 entre les deux appels, on passe de 60 à 90 pas par côté. Le sommet de départ reste fixe, c'est le centre de l'homothétie de rapport 1,5.

## Exercice 5 (23 points)

Cet exercice modélise la vidange d'une piscine cylindrique par une pompe à débit constant. **Rappel de cours** : le volume d'un cylindre de rayon $R$ et de hauteur $h$ est $V = \pi R^2 h$.

Un débit de $D$ m³/h signifie que $D$ m³ sont pompés en 1 h. En $t$ heures, le volume pompé est $D \times t$. Pour passer de m³/h à m³/min, on divise par 60.

La fonction $V(t) = 61{,}1 - 0{,}235\,t$ est affine : sa représentation graphique est une droite ; l'antécédent d'un nombre par une fonction se lit à l'intersection de la courbe avec la droite horizontale correspondante.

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

On reprend le volume initial arrondi au dixième de m³ pour évaluer le volume restant à vider.

$$V_{\text{restant}} \approx 61{,}1 - 28{,}2$$

$$\boxed{V_{\text{restant}} \approx 32{,}9\ \text{m}^3}$$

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

Au bout de $t$ minutes de pompage, le volume d'eau évacué est de $0{,}235\,t$ m³. Jusqu'à la vidange complète, il suffit de soustraire ce volume au volume initial arrondi à 61,1 m³.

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
> Partir de 40 sur l'axe des ordonnées. Suivre l'horizontale jusqu'à la droite, puis descendre verticalement vers l'axe des abscisses.

> [!INDICATION]
> Ne pas oublier d'interpréter le résultat dans le contexte : que se passe-t-il pour la piscine à cet instant ?

#### Solution
Chaque carreau représente 10 minutes en abscisse et 10 m³ en ordonnée. L'horizontale d'ordonnée 40 coupe la droite environ un carreau avant la graduation 100. L'abscisse lue est l'antécédent de 40.

$$\boxed{t \approx 90\ \text{min}}$$

**Interprétation** : au bout d'environ 90 minutes (1 h 30 min) de fonctionnement de la pompe, il reste 40 m³ d'eau à vider dans le bassin.

### Q4b
> [!INDICATION]
> La piscine est vide quand le volume restant est nul. Sur quel axe se trouvent les points dont l'ordonnée vaut zéro ?

#### Solution
Le bassin est vide lorsque $V(t) = 0$. La droite coupe l'axe des abscisses un carreau après la graduation 250. On lit une durée d'environ **260 minutes**, soit **4 h 20 min**.

> [!METHODE]
> L'antécédent de $y_0$ est l'abscisse du point de la droite d'ordonnée $y_0$. Pour $y_0 = 0$, on lit l'abscisse du point d'intersection avec l'axe des abscisses.

## Bilan

**Méthodes à retenir** :

- **Arithmétique et calculs de base** (exercice 1) : divisibilité via les facteurs premiers ($21 = 3 \times 7$) ; écriture scientifique (décaler la virgule, exposant négatif pour un nombre strictement compris entre 0 et 1) ; conversion d'unités ($1\ \text{km} = 1000\ \text{m}$, $1\ \text{min} = 60\ \text{s}$) ; équation produit nul ; image d'un nombre par une fonction (attention au carré d'un négatif) ; théorème de Thalès avec reconstitution des longueurs composées ($CB = CD + DB$).
- **Statistiques** (exercice 2) : fonction `MOYENNE(plage)` du tableur ; moyenne = somme/effectif ; médiane = valeur centrale d'une série impaire triée (5e sur 9) ; étendue = max − min, et comportement de l'étendue quand on ajoute une valeur ; probabilité sur un tirage équiprobable = effectif favorable / effectif total ; pour comparer à un pourcentage, passer en décimal ($40\,\% = 0{,}40$) et multiplier par l'effectif total.
- **Géométrie** (exercice 3) : trigonométrie du triangle rectangle ($\tan = \text{opposé}/\text{adjacent}$) ; théorème de Pythagore ; deux triangles égaux ont leurs côtés homologues égaux (comparer MN et PQ, ou OM et OQ) ; agrandissement de rapport $k$ : longueurs × $k$, aires × $k^2$.
- **Angles et transformations** (exercice 4) : angle intérieur d'un polygone régulier à $n$ côtés = $(n-2)×180°/n$, angle extérieur = $360°/n$ ; angles supplémentaires (somme 180°) ; bloc de tracé d'un polygone régulier (répéter $n$ fois : avancer, tourner de $360°/n$) ; reconnaître translation / symétrie centrale / rotation / homothétie sur un programme et une figure.
- **Grandeurs et fonctions** (exercice 5) : volume du cylindre $V = \pi R^2 h$ ; débit × durée = volume pompé ; conversion m³/h → m³/min (diviser par 60) ; fonction affine $V(t) = 61{,}1 - 0{,}235\,t$ : résolution de $V(t) = y_0$ et lecture graphique (antécédent = abscisse au point d'ordonnée $y_0$, racine = abscisse du point d'intersection avec l'axe des abscisses).

**Pré-requis à revoir** : décomposition en facteurs premiers et critères de divisibilité, écriture scientifique, conversions d'unités, équations produit nul, théorème de Thalès, statistiques (moyenne, médiane, étendue, fréquence), tableur (fonction MOYENNE), trigonométrie du triangle rectangle, Pythagore, agrandissement et aires, angles des polygones réguliers, transformations usuelles, volume du cylindre, fonction affine et lecture graphique.

**Questions classiques transposables à d'autres sujets** : Q1 (divisibilité par un composé), Q2 (écriture scientifique), Q3 (conversion km/min → m/s), Q4 (équation produit nul), Q6 (Thalès en configuration emboîtée), exercice 2 en entier (étude statistique complète d'une série de 9 valeurs), Q1-Q2 de l'exercice 3 (trigonométrie + Pythagore), Q4 de l'exercice 3 (agrandissement et aires), Q1 de l'exercice 4 (angle extérieur d'un polygone régulier), exercice 5 en entier (modélisation d'une vidange par une fonction affine).
