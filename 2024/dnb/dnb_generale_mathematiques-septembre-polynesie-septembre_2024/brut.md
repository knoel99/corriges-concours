# DNB Générale — Mathématiques (septembre) — Polynésie septembre 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de mathématiques du diplôme national du brevet (DNB), série générale, session de septembre 2024 — sujet de Polynésie (code 24GENMATPO3, durée 2 h 00, 100 points, 7 pages dont l'annexe page 7 à rendre avec la copie). L'utilisation de la calculatrice avec mode examen actif est autorisée ; la calculatrice sans mémoire « type collège » l'est également. Le sujet comporte **cinq exercices indépendants**, que le candidat peut traiter dans l'ordre de son choix :

- **Exercice 1 (21 points)** — six questions indépendantes : divisibilité et décomposition en facteurs premiers, écriture scientifique, conversion de vitesse, équation produit nul, image par une fonction, théorème de Thalès ;
- **Exercice 2 (20 points)** — statistiques sur les températures maximales atteintes à Strasbourg le 25 juin de chaque année de 2010 à 2018 (formule de tableur, moyenne, médiane, étendue, probabilités) ;
- **Exercice 3 (17 points)** — trois triangles rectangles emboîtés de sommet commun O : théorème de Pythagore, triangles égaux, agrandissement et aires ;
- **Exercice 4 (19 points)** — pentagone régulier et transformations du plan (angle, bloc de tracé, translation / symétrie centrale / rotation, homothétie) ; les questions 2.a à 2.c se répondent sur l'annexe à rendre ;
- **Exercice 5 (23 points)** — vidange d'une piscine cylindrique par une pompe : volume d'un cylindre, débit, fonction affine du temps, lecture graphique.

**Limite de la source** : le sujet a été extrait en texte sans OCR. La feuille de calcul de l'exercice 2 et les programmes, copies d'écran et tableaux de l'annexe de l'exercice 4 sont des images non lisibles : pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée, sans inventer aucune valeur (limite détaillée dans la revue). Les figures des exercices 1, 3 et 5, bien que sous forme d'images, fournissent dans le texte toutes les données utiles (exercice 5 : la fonction $V$ étant donnée, les lectures graphiques demandées se retrouvent par le calcul).

## Exercice 1 (21 points)

### Q1
#### Solution
$21 = 3 \times 7$ : un nombre est divisible par 21 si et seulement si sa décomposition en facteurs premiers contient à la fois le facteur 3 et le facteur 7.

$$21 = 3 \times 7$$

- Nombre 1 : $2^2 \times 11 \times 2^3 = 2^5 \times 11$ — ni 3 ni 7 : **non divisible** ;
- Nombre 2 : $2^4 \times 3^4 \times 11$ — 3 présent, 7 absent : **non divisible** ;
- Nombre 3 : $7^3 \times 13 \times 17$ — 7 présent, 3 absent : **non divisible** ;
- Nombre 4 : $2 \times 3 \times 5 \times 7$ — 3 et 7 présents : **divisible** ;
- Nombre 5 : $2^3 \times 3^2 \times 7$ — 3 et 7 présents : **divisible**.

$$\boxed{\text{Les nombres divisibles par 21 sont les nombres 4 et 5.}}$$

### Q2
#### Solution
On décale la virgule de 6 rangs vers la droite pour ne garder qu'un chiffre non nul avant la virgule :

$$0{,}000\,002\,76 = 2{,}76 \times 10^{-6}$$

$$\boxed{2{,}76 \times 10^{-6}}$$

### Q3
#### Solution
$1\ \text{km} = 1\,000\ \text{m}$ et $1\ \text{min} = 60\ \text{s}$, donc :

$$v = \frac{2\,640 \times 1\,000}{60}\ \text{m/s}$$

$$v = 44\,000\ \text{m/s}$$

$$\boxed{v = 44\,000\ \text{m/s}}$$

### Q4
#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins des facteurs est nul :

$$2x - 7 = 0$$

$$3x + 1 = 0$$

$$x = \frac{7}{2}$$

$$x = -\frac{1}{3}$$

$$\boxed{S = \left\{-\dfrac{1}{3}\,;\,\dfrac{7}{2}\right\}}$$

### Q5
#### Solution
L'image de $-3$ par $f$ s'obtient en remplaçant $x$ par $-3$ dans $f(x) = 5x^2 + 2$ :

$$f(-3) = 5 \times (-3)^2 + 2$$

$$f(-3) = 5 \times 9 + 2$$

$$f(-3) = 47$$

$$\boxed{f(-3) = 47}$$

### Q6
#### Solution
Les points A, E, C sont alignés, les points B, D, C sont alignés, et les droites (AB) et (ED) sont parallèles : d'après le théorème de Thalès dans les triangles CAB et CED :

$$\frac{CA}{CE} = \frac{CB}{CD} = \frac{AB}{ED}$$

On a $CB = CD + DB = 3 + 1 = 4$ cm, donc :

$$\frac{AB}{DE} = \frac{CB}{CD}$$

$$DE = \frac{AB \times CD}{CB} = \frac{5 \times 3}{4}$$

$$\boxed{DE = \frac{15}{4} = 3{,}75\ \text{cm}}$$

## Exercice 2 (20 points)

**Donnée du sujet** : les températures maximales $T_{\max}$ (en °C) atteintes à Strasbourg le 25 juin de 2010 à 2018 figurent dans une feuille de calcul (capture d'écran du sujet). Les neuf valeurs se lisent sur cette capture ; le corrigé donne la méthode et les réponses déductibles du texte, sans inventer de valeur lisible seulement sur l'image.

### Q1
#### Solution
La moyenne d'une série s'obtient dans un tableur avec la fonction `MOYENNE`, appliquée à la plage des neuf cellules contenant les températures. Dans la cellule B4, on saisit donc :

`=MOYENNE(` suivi de la plage des 9 cellules des températures, `)`

par exemple `=MOYENNE(B1:B9)` si les températures occupent les cellules B1 à B9 en colonne. L'essentiel est que la plage couvre exactement les neuf valeurs de la série.

$$\boxed{\texttt{=MOYENNE(plage des 9 cellules des températures)}}$$

### Q2
#### Solution
La moyenne se calcule en additionnant les neuf températures du tableau et en divisant par l'effectif 9, puis on arrondit au degré Celsius près :

$$\bar{T} = \frac{T_{2010} + T_{2011} + \dots + T_{2018}}{9}$$

**Valeur approchée au degré Celsius près** : on lit les neuf valeurs sur la feuille de calcul, on effectue le calcul ci-dessus et on arrondit à l'entier le plus proche (les valeurs chiffrées figurent sur la capture d'écran du sujet, image non lisible en texte — voir revue).

### Q3
#### Solution
On trie les neuf températures par ordre croissant : la médiane est la 5e valeur de cette série triée.

**Interprétation** : 4 des 9 années ont une température maximale inférieure ou égale à la médiane, et 4 ont une température maximale supérieure ou égale à la médiane. La médiane est donc la température maximale atteinte le 25 juin « une année sur deux » : c'est la valeur centrale de la série.

### Q4
#### Solution
L'étendue d'une série est : étendue = (valeur maximale) − (valeur minimale). Notons $m$ le minimum et $M$ le maximum des températures de 2010 à 2018 (lus sur le tableau). La série 2010-2019 a pour étendue 18,5 °C. Deux cas :

- si la température de 2019 est le nouveau maximum de la série : $T_{2019} = m + 18{,}5$ ;
- si la température de 2019 est le nouveau minimum de la série : $T_{2019} = M - 18{,}5$.

$$\boxed{T_{2019} = m + 18{,}5\ \text{°C} \text{ (si 2019 est le nouveau max) ou } T_{2019} = M - 18{,}5\ \text{°C} \text{ (si 2019 est le nouveau min)}}$$

(les valeurs de $m$ et $M$ se lisent sur la capture d'écran du tableau — voir revue).

### Q5a
#### Solution
Les 9 fiches ont la même probabilité d'être tirées. La probabilité que la température soit égale à 26 °C est le nombre de fiches où $T_{\max} = 26$ divisé par 9 :

$$P(T = 26) = \frac{n_{26}}{9}$$

où $n_{26}$ est l'effectif des températures égales à 26 °C dans le tableau (lu sur la capture — voir revue).

### Q5b
#### Solution
$$P(T \leq 24) = \frac{n_{\leq 24}}{9}$$

où $n_{\leq 24}$ est le nombre de fiches où la température est inférieure ou égale à 24 °C (effectif lu sur le tableau — voir revue).

### Q5c
#### Solution
$$P(T > 25) = \frac{n_{> 25}}{9}$$

où $n_{> 25}$ est le nombre de fiches où la température est strictement supérieure à 25 °C. « Plus de 40 % de chance » signifie $P(T > 25) > 0{,}40$. Or :

$$\frac{4}{9} \approx 0{,}444 > 0{,}40$$

$$\frac{3}{9} \approx 0{,}333 < 0{,}40$$

**On a raison de dire que l'on a plus de 40 % de chance de prendre une fiche où la température est supérieure à 25 °C si et seulement si au moins 4 des 9 fiches portent une température strictement supérieure à 25 °C** (critère déduit du texte ; l'effectif exact se lit sur le tableau — voir revue).

## Exercice 3 (17 points)

### Q1
#### Solution
Le triangle ONM est rectangle en N, donc dans ce triangle :

$$\tan(\widehat{MON}) = \frac{MN}{ON}$$

$$MN = ON \times \tan(32°) = 6 \times \tan(32°)$$

$$MN \approx 3{,}749\ \text{cm}$$

$$\boxed{MN \approx 3{,}7\ \text{cm}\ \text{(au millimètre près)}}$$

### Q2
#### Solution
Le triangle OPQ est rectangle en P, donc d'après le théorème de Pythagore :

$$OQ^2 = OP^2 + PQ^2$$

$$OP^2 = OQ^2 - PQ^2 = 6{,}5^2 - 2{,}5^2$$

$$OP^2 = 42{,}25 - 6{,}25 = 36$$

$$\boxed{OP = 6\ \text{cm}}$$

### Q3
#### Solution
D'après Q1 et Q2 : $ON = OP = 6$ cm, mais $MN \approx 3{,}7$ cm et $PQ = 2{,}5$ cm, donc $MN \neq PQ$. Si les deux triangles rectangles étaient égaux (superposables), leurs côtés homologues seraient égaux, en particulier les côtés opposés à l'angle en O. Ce n'est pas le cas. On peut aussi comparer les hypoténuses :

$$OM = \frac{ON}{\cos(32°)} \approx 7{,}1\ \text{cm} \neq 6{,}5\ \text{cm} = OQ$$

$$\boxed{\text{Les triangles ONM et OPQ ne sont pas des triangles égaux.}}$$

### Q4
#### Solution
Le triangle OPQ est un agrandissement du triangle ORS : le rapport d'agrandissement est le quotient des longueurs homologues issues de O :

$$k = \frac{OQ}{OS} = \frac{6{,}5}{3{,}25} = 2$$

L'aire du triangle OPQ (rectangle en P) est :

$$\mathcal{A}_{OPQ} = \frac{OP \times PQ}{2} = \frac{6 \times 2{,}5}{2} = 7{,}5\ \text{cm}^2$$

Lors d'un agrandissement de rapport $k$, les aires sont multipliées par $k^2$ :

$$\mathcal{A}_{ORS} = \frac{\mathcal{A}_{OPQ}}{k^2} = \frac{7{,}5}{2^2} = \frac{7{,}5}{4}$$

$$\boxed{\mathcal{A}_{ORS} = 1{,}875\ \text{cm}^2}$$

## Exercice 4 (19 points)

### Q1
#### Solution
Dans un pentagone régulier, chaque angle intérieur mesure :

$$\frac{(5-2) \times 180°}{5} = 108°$$

Donc l'angle $\widehat{DEF} = 108°$. Le point E appartient à la demi-droite $[Dy)$, donc les points D, E et la direction $y$ sont alignés : les angles $\widehat{FED}$ et $\widehat{FEy}$ sont supplémentaires.

$$\widehat{FEy} = 180° - \widehat{FED}$$

$$\widehat{FEy} = 180° - 108°$$

$$\boxed{\widehat{FEy} = 72°}$$

### Q2a
#### Solution
Un pentagone régulier a 5 côtés égaux et la somme de ses angles extérieurs vaut 360°, donc chaque « tour » vaut $360°/5 = 72°$. Le bloc « pentagone » se complète ainsi :

```text
définir pentagone
  répéter 5 fois
    avancer de (longueur) pas
    tourner à droite de 72 degrés
```

La variable « longueur » règle la longueur des côtés.

### Q2b
#### Solution
**Méthode** (les trois programmes et les trois copies d'écran sont des images du sujet ; on associe chaque prénom à sa copie d'écran et à sa transformation en appliquant les critères suivants) :

- **translation** : le pentagone image a la même orientation que le pentagone initial et est simplement déplacé d'un vecteur ;
- **symétrie centrale** : le pentagone image est « retourné » par rapport à un centre (les deux pentagones sont symétriques l'un de l'autre par rapport à un point) ;
- **rotation** : le pentagone image est tourné d'un angle autour d'un centre.

Dans chaque programme, l'instruction de transformation se lit dans le code (translation de vecteur, rotation d'angle autour d'un point, symétrie par rapport à un point) ; sur chaque copie d'écran, on reconnaît la transformation à la position relative des deux pentagones. Le tableau de l'annexe se complète alors en associant Camille, Lou et Zoé aux copies d'écran 1, 2, 3 et aux trois transformations (limite de l'extraction texte signalée dans la revue).

### Q2c
#### Solution
**Méthode** : une homothétie de centre O et de rapport $k$ transforme un point M en un point M' tel que O, M, M' soient alignés et $OM' = k \times OM$. Dans le programme de Sofia, le pentagone image s'obtient en multipliant par le rapport $k$ les coordonnées (ou les longueurs) du pentagone initial : on place l'instruction de multiplication par $k$ après la définition des sommets du pentagone et avant le tracé de l'image, en respectant l'ordre d'apparition imposé pour les deux instructions repérées (1re et 6e) dans le tableau de l'annexe (tableau en image — limite signalée dans la revue).

## Exercice 5 (23 points)

### Q1
#### Solution
Le bassin est un cylindre de rayon $R = 3{,}60$ m et de hauteur $h = 1{,}50$ m. Son volume est :

$$V = \pi \times R^2 \times h = \pi \times 3{,}6^2 \times 1{,}5$$

$$V = 19{,}44\,\pi \approx 61{,}07\ \text{m}^3$$

$$\boxed{V \approx 61{,}1\ \text{m}^3\ \text{(arrondi au dixième de m}^3\text{)}}$$

### Q2
#### Solution
La pompe débite $14{,}1\ \text{m}^3/\text{h}$. En 2 heures, le volume pompé est :

$$14{,}1 \times 2 = 28{,}2\ \text{m}^3$$

Le volume restant à vider est :

$$V_{\text{restant}} = 61{,}1 - 28{,}2$$

$$\boxed{V_{\text{restant}} = 32{,}9\ \text{m}^3}$$

### Q3a
#### Solution
Le débit de la pompe, exprimé en m³/min, est :

$$\frac{14{,}1}{60} = 0{,}235\ \text{m}^3/\text{min}$$

Après $t$ minutes d'utilisation, la pompe a donc vidé $0{,}235\,t$ m³. Le volume restant à vider dans le bassin est le volume initial moins le volume pompé :

$$V(t) = 61{,}1 - 0{,}235\,t$$

$$\boxed{V(t) = 61{,}1 - 0{,}235\,t\ \text{(en m}^3\text{, avec } t \text{ en minutes)}}$$

### Q3b
#### Solution
On cherche $t$ tel que $V(t) = 30$ :

$$61{,}1 - 0{,}235\,t = 30$$

$$0{,}235\,t = 31{,}1$$

$$t = \frac{31{,}1}{0{,}235} \approx 132{,}34$$

$$\boxed{t \approx 132\ \text{min}\ \text{(à la minute près)}}$$

### Q4a
#### Solution
L'antécédent de 40 par $V$ se lit graphiquement à l'intersection de la courbe avec la droite horizontale d'ordonnée 40 ; il se retrouve par le calcul :

$$61{,}1 - 0{,}235\,t = 40$$

$$0{,}235\,t = 21{,}1$$

$$t = \frac{21{,}1}{0{,}235} \approx 89{,}8$$

$$\boxed{t \approx 90\ \text{min}}$$

**Interprétation** : au bout d'environ 90 minutes (1 h 30 min) de fonctionnement de la pompe, il reste 40 m³ d'eau à vider dans le bassin.

### Q4b
#### Solution
La pompe vide complètement le bassin lorsque $V(t) = 0$, c'est-à-dire à l'intersection de la courbe avec l'axe des abscisses. Par le calcul :

$$61{,}1 - 0{,}235\,t = 0$$

$$t = \frac{61{,}1}{0{,}235} = 260$$

$$\boxed{t = 260\ \text{min} = 4\ \text{h}\ 20\ \text{min}}$$

## Bilan

- **Exercice 1** : $21 = 3 \times 7$ → divisibles par 21 : nombres 4 et 5 ; $0{,}000\,002\,76 = 2{,}76 \times 10^{-6}$ ; $2\,640\ \text{km/min} = 44\,000\ \text{m/s}$ ; solutions de $(2x-7)(3x+1)=0$ : $S = \{-1/3\,;\,7/2\}$ ; $f(-3) = 47$ ; Thalès : $DE = \dfrac{5 \times 3}{4} = 3{,}75$ cm.
- **Exercice 2** : formule `=MOYENNE(` plage des 9 températures `)` ; moyenne = somme/9 arrondie au degré ; médiane = 5e valeur triée (valeur centrale, « une année sur deux ») ; étendue 2010-2019 = 18,5 °C → $T_{2019} = m + 18{,}5$ ou $M - 18{,}5$ ; probabilités = effectif/9, et « plus de 40 % » équivaut à un effectif favorable d'au moins 4 (car $4/9 \approx 44{,}4\,\% > 40\,\%$). Données du tableau sur image : méthode donnée, aucune valeur inventée (voir revue).
- **Exercice 3** : $MN = 6\tan 32° \approx 3{,}7$ cm ; Pythagore : $OP = \sqrt{6{,}5^2 - 2{,}5^2} = 6$ cm ; triangles non égaux car $MN \neq PQ$ (ou $OM \approx 7{,}1 \neq 6{,}5 = OQ$) ; agrandissement de rapport $k = 6{,}5/3{,}25 = 2$ → $\mathcal{A}_{ORS} = 7{,}5/4 = 1{,}875$ cm².
- **Exercice 4** : angle intérieur du pentagone régulier = 108°, donc $\widehat{FEy} = 180° - 108° = 72°$ ; bloc « pentagone » : répéter 5 fois (avancer de « longueur », tourner de 72°) ; Q2b et Q2c : méthode de lecture des programmes/captures et de l'homothétie (images, voir revue).
- **Exercice 5** : $V = \pi \times 3{,}6^2 \times 1{,}5 = 19{,}44\pi \approx 61{,}1$ m³ ; après 2 h il reste $61{,}1 - 28{,}2 = 32{,}9$ m³ ; $V(t) = 61{,}1 - 0{,}235\,t$ ; $V(t) = 30$ pour $t \approx 132$ min ; antécédent de 40 : $t \approx 90$ min ; vidange complète : $t = 260$ min = 4 h 20 min.
