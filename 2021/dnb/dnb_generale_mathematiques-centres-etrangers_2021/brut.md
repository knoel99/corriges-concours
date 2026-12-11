# DNB Générale — Mathématiques — Centres étrangers 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve du diplôme national du brevet, série générale, session 2021, centres étrangers (sujet 21GENMATG11) : mathématiques, durée 2 h, 100 points, calculatrice autorisée. Le sujet comporte cinq exercices indépendants :

- **Exercice 1 (24 points)** : questions indépendantes, sans justification — décomposition en produit de facteurs premiers, transformations dans un pavage, calcul fractionnaire, volume de la Lune, trigonométrie dans le triangle rectangle ;
- **Exercice 2 (21 points)** : probabilités — un dé (partie 1), puis deux dés avec tableau à double entrée (partie 2) : événement impossible, scores, nombres premiers et multiples ;
- **Exercice 3 (16 points)** : trois programmes de calcul (deux en Scratch, un décrit pas à pas) : expressions littérales, équation produit ;
- **Exercice 4 (19 points)** : géométrie en situation (col de Hardknott, à vélo) : dénivelé, perpendicularité, théorème de Thalès, vitesse, notion de pente ;
- **Exercice 5 (20 points)** : trois formules de ski : tableau de valeurs, proportionnalité, fonctions linéaire et affines, lecture graphique.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (pavage de l'exercice 1 question 2, captures Scratch de l'exercice 3, graphique page 7 de l'exercice 5) ne sont pas lisibles. Pour ces questions, la méthode est donnée et seule la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Exercice 1 (24 points)

### Q1
#### Solution

Divisions successives par 2, puis par 3, puis par 5 :

$$360 = 2 \times 180 = 2^2 \times 90 = 2^3 \times 45 = 2^3 \times 5 \times 9$$

$$\boxed{360 = 2^3 \times 3^2 \times 5}$$

### Q2
#### Solution

La figure (pavage de triangles BEJ rectangle isocèle en J) n'est pas lisible dans la source texte ; on donne la méthode et ce qui en est déductible.

a) La symétrie d'axe (BD) laisse invariant tout point situé sur l'axe : B appartient à (BD), donc B est sa propre image. L'image du triangle BEJ est le triangle ayant pour sommet B et pour autres sommets les symétriques de E et J par rapport à la droite (BD) — leurs noms sur la figure ne peuvent pas être restitués sans celle-ci.

b) La translation qui transforme E en B a pour vecteur $\overrightarrow{EB}$ : l'image du triangle AMH est le triangle dont les sommets sont les images de A, M et H par cette translation (translatés du vecteur $\overrightarrow{EB}$).

c) Les triangles AIH et AMD ont le sommet A commun : la transformation cherchee laisse A fixe. Dans un pavage de triangles rectangle-isocèles congruents, c'est une **rotation de centre A** (d'un quart de tour) ou une **symétrie d'axe passant par A** ; l'angle et le sens se lisent sur la figure.

### Q3
#### Solution

La multiplication est prioritaire sur l'addition :

$$\begin{aligned}
\frac{15}{6} \times \frac{7}{25} &= \frac{15 \times 7}{6 \times 25}\\
&= \frac{105}{150}\\
&= \frac{7}{10}
\end{aligned}$$

Puis la somme, en réduisant au dénominateur 10 :

$$\begin{aligned}
\frac{7}{2} + \frac{7}{10} &= \frac{35}{10} + \frac{7}{10}\\
&= \frac{42}{10}\\
&= \frac{21}{5}
\end{aligned}$$

$$\boxed{\frac{7}{2} + \frac{15}{6} \times \frac{7}{25} = \frac{21}{5}}$$

### Q4
#### Solution

Le diamètre de la Lune est 3 474 km, donc son rayon vaut $R = \dfrac{3474}{2} = 1737$ km. Son volume est celui d'une sphère :

$$\begin{aligned}
V &= \frac{4}{3} \times \pi \times R^3\\
&= \frac{4}{3} \times \pi \times 1737^3\\
&\approx 2{,}195 \times 10^{10}\ \text{km}^3
\end{aligned}$$

$$\boxed{\text{Réponse D} : 2{,}2 \times 10^{10}\ \text{km}^3}$$

(La réponse A vaut de l'ordre de $10^{18}$ km³ : un million de fois trop grande, et non écrite en notation scientifique.)

### Q5
#### Solution

RS = 10 mm, ST = 24 mm, RT = 26 mm ; on vérifie que le triangle est bien rectangle en S : $10^2 + 24^2 = 100 + 576 = 676 = 26^2$.

Angles (arrondis à l'unité), avec $\tan \widehat{STR} = \dfrac{RS}{ST} = \dfrac{10}{24}$ et $\tan \widehat{SRT} = \dfrac{ST}{RS} = \dfrac{24}{10}$ :

$$\widehat{STR} \approx 22{,}6° \approx 23°$$

$$\widehat{SRT} \approx 67{,}4° \approx 67°$$

Périmètre et aire :

$$\mathcal{P} = 10 + 24 + 26 = 60\ \text{mm}$$

$$\mathcal{A} = \frac{RS \times ST}{2} = \frac{10 \times 24}{2} = 120\ \text{mm}^2$$

Tableau complété :

| Longueurs | Angles | Périmètre du triangle RST | Aire du triangle RST |
|---|---|---|---|
| RS = 10 mm | $\widehat{RST} = 90°$ | $\mathcal{P} = 60$ mm | $\mathcal{A} = 120$ mm² |
| ST = 24 mm | $\widehat{STR} \approx 23°$ | | |
| RT = 26 mm | $\widehat{SRT} \approx 67°$ | | |

## Exercice 2 (21 points) — Partie 1

### Q1
#### Solution

Les issues possibles sont les numéros des six faces : **1, 2, 3, 4, 5 et 6**.

### Q2
#### Solution
Le dé est bien équilibré : les six issues sont équiprobables, et une seule donne 2.

$$\boxed{P(A) = \frac{1}{6}}$$

### Q3
#### Solution
Trois issues favorables (1, 3, 5) sur six possibles :

$$\boxed{P(B) = \frac{3}{6} = \frac{1}{2}}$$

## Exercice 2 (21 points) — Partie 2

### Q1
#### Solution
Le score est la somme de deux entiers compris entre 1 et 6 : il est au plus égal à 12. L'événement C « le score est 13 » ne peut pas se réaliser :

$$\boxed{P(C) = 0}$$

Un tel événement s'appelle un **événement impossible**.

### Q2 a)
#### Solution
Tableau complété (chaque case porte la somme du numéro du dé rouge, en ligne, et du dé vert, en colonne) :

| Dé rouge \ Dé vert | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | 2 | 3 | 4 | 5 | 6 | 7 |
| **2** | 3 | 4 | 5 | 6 | 7 | 8 |
| **3** | 4 | 5 | 6 | 7 | 8 | 9 |
| **4** | 5 | 6 | 7 | 8 | 9 | 10 |
| **5** | 6 | 7 | 8 | 9 | 10 | 11 |
| **6** | 7 | 8 | 9 | 10 | 11 | 12 |

### Q2 b)
#### Solution
D'après le tableau, les scores possibles sont **tous les entiers de 2 à 12**.

### Q3 a)
#### Solution
Il y a $6 \times 6 = 36$ issues équiprobables. Le score 10 est obtenu pour (4 ; 6), (5 ; 5) et (6 ; 4), soit 3 issues :

$$\boxed{P(D) = \frac{3}{36} = \frac{1}{12}}$$

### Q3 b)
#### Solution
Les multiples de 4 parmi les scores possibles sont 4, 8 et 12. Le tableau donne 3 issues pour le score 4, 5 issues pour le score 8 et 1 issue pour le score 12 :

$$\begin{aligned}
P(E) &= \frac{3 + 5 + 1}{36}\\
&= \frac{9}{36}\\
&= \frac{1}{4}
\end{aligned}$$

$$\boxed{P(E) = \frac{1}{4}}$$

### Q3 c)
#### Solution
Scores premiers possibles : 2, 3, 5, 7 et 11. Le tableau donne respectivement 1, 2, 4, 6 et 2 issues, soit :

$$1 + 2 + 4 + 6 + 2 = 15\ \text{issues}$$

La probabilité d'obtenir un score premier vaut donc $\dfrac{15}{36} = \dfrac{5}{12}$.

Scores strictement supérieurs à 7 : 8, 9, 10, 11 et 12, avec respectivement 5, 4, 3, 2 et 1 issues, soit :

$$5 + 4 + 3 + 2 + 1 = 15\ \text{issues}$$

La probabilité d'obtenir un score strictement supérieur à 7 vaut aussi $\dfrac{15}{36} = \dfrac{5}{12}$.

**Les deux probabilités sont égales : le score a autant de chances d'être un nombre premier que d'être strictement plus grand que 7.**

## Exercice 3 (16 points)

### Q1 a)
#### Solution
Le programme A calcule le triple du nombre choisi. Avec 1 comme nombre de départ, il obtient :

$$1 \times 3 = 3$$

et il affiche pendant 2 s « On obtient 3 ».

### Q1 b)
#### Solution
Le programme B calcule le produit $(x+3)(x-5)$ pour le nombre de départ $x$. Avec 2 :

$$(2+3) \times (2-5) = 5 \times (-3) = -15$$

et il affiche pendant 2 s « On obtient −15 ».

### Q2
#### Solution
Programme C : on choisit $x$, on multiplie par 7 (on obtient $7x$), on ajoute 3 (on obtient $7x+3$), puis on soustrait le nombre de départ :

$$\boxed{7x + 3 - x = 6x + 3}$$

### Q3
#### Solution
**Oui, l'élève a raison.** Le programme A donne $3x$ quel que soit le nombre $x$ choisi : on obtient toujours le triple du nombre de départ. Les deux autres programmes ne vérifient pas cette propriété (par exemple $B(2) = -15$ et $C(1) = 9$).

### Q4 a)
#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul :

$$(x+3)(x-5) = 0 \quad \Longleftrightarrow \quad x + 3 = 0 \ \text{ou} \ x - 5 = 0$$

$$\boxed{S = \{-3\ ;\ 5\}}$$

### Q4 b)
#### Solution
Le programme B affiche « On obtient 0 » lorsque $B(x) = (x+3)(x-5) = 0$, c'est-à-dire, d'après la question précédente, pour :

$$\boxed{x = -3 \ \text{ou} \ x = 5}$$

### Q5
#### Solution
On cherche $x$ tel que le programme C affiche le même résultat que le programme A, c'est-à-dire $6x + 3 = 3x$ :

$$\begin{aligned}
6x + 3 &= 3x\\
6x - 3x &= -3\\
3x &= -3\\
x &= -1
\end{aligned}$$

Vérification : $C(-1) = 7 \times (-1) + 3 - (-1) = -7 + 3 + 1 = -3$ et $A(-1) = 3 \times (-1) = -3$.

$$\boxed{\text{Le programme C affiche le même résultat que le programme A pour } x = -1}$$

## Exercice 4 (19 points)

### Q1
#### Solution
Le dénivelé est la différence d'altitude entre le sommet E et le départ A :

$$\boxed{EC = 393 - 251 = 142\ \text{m}}$$

### Q2 a)
#### Solution
Les droites (DB) et (EC) sont toutes deux perpendiculaires à la droite (AC) : (DB) est perpendiculaire à (AB) et A, B, C sont alignés ; (CE) est perpendiculaire à (AC). Or, si deux droites sont perpendiculaires à une même troisième, alors elles sont parallèles entre elles :

$$\boxed{(DB) \parallel (EC)}$$

### Q2 b)
#### Solution
Dans le triangle ACE, B est un point du côté [AC], D est un point du côté [AE] et les droites (BD) et (EC) sont parallèles. D'après le théorème de Thalès :

$$\frac{AD}{AE} = \frac{DB}{EC}$$

d'où $AE = AD \times \dfrac{EC}{DB}$ :

$$\begin{aligned}
AE &= 51{,}25 \times \frac{142}{11{,}25}\\
&\approx 646{,}89\ \text{m}
\end{aligned}$$

Puis, comme D appartient au segment [AE] :

$$DE = AE - AD \approx 646{,}89 - 51{,}25 \approx 595{,}64\ \text{m}$$

$$\boxed{DE \approx 596\ \text{m}}$$

### Q3
#### Solution
Temps de parcours avec $t = \dfrac{d}{v}$, où $d = 596\ \text{m} = 0{,}596\ \text{km}$ et $v = 8\ \text{km/h}$ :

$$\begin{aligned}
t &= \frac{0{,}596}{8}\\
&= 0{,}0745\ \text{h}\\
&\approx 4{,}5\ \text{min}
\end{aligned}$$

Arrondi à la minute, le trajet dure 4 min. Aurélie part à 9 h 55 du point D : **elle arrivera au point E vers 9 h 59**.

### Q4
#### Solution
La pente est le rapport du dénivelé à la longueur horizontale parcourue, c'est-à-dire ici $\dfrac{EC}{AC}$. Il faut donc d'abord AC.

Le triangle ADB est rectangle en B : d'après le théorème de Pythagore,

$$\begin{aligned}
AB^2 &= AD^2 - DB^2\\
&= 51{,}25^2 - 11{,}25^2\\
&= 2626{,}5625 - 126{,}5625\\
&= 2500
\end{aligned}$$

$$AB = 50\ \text{m}$$

D'après le théorème de Thalès (même configuration qu'à la question 2b) :

$$\frac{EC}{AC} = \frac{DB}{AB}$$

La pente vaut donc :

$$\begin{aligned}
\text{pente} &= \frac{EC}{AC}\\
&= \frac{DB}{AB}\\
&= \frac{11{,}25}{50}\\
&= 0{,}225
\end{aligned}$$

$$\boxed{\text{pente} = 0{,}225 = 22{,}5\ \%}$$

## Exercice 5 (20 points)

### Q1
#### Solution
Tableau complété :

| Nombre de journées de ski | 2 | 6 | 10 |
|---|---|---|---|
| Formule A | 73 € | 219 € | 365 € |
| Formule B | 127 € | 201 € | 275 € |
| Formule C | 448,50 € | 448,50 € | 448,50 € |

(Formule A : $36{,}5 \times n$ ; formule B : $90 + 18{,}5 \times n$ ; formule C : montant fixe.)

### Q2 a)
#### Solution
La fonction $h(x) = 36{,}5x$ est une fonction **linéaire** : le montant à payer est proportionnel au nombre de journées de ski, de coefficient 36,5. Les fonctions $f$ (terme constant 90) et $g$ (constante) ne représentent pas de situation de proportionnalité.

### Q2 b)
#### Solution
- $h(x) = 36{,}5x$ correspond à la **formule A** (36,50 € par journée de ski) ;
- $f(x) = 90 + 18{,}5x$ correspond à la **formule B** (90 € d'abonnement, puis 18,50 € par journée) ;
- $g(x) = 448{,}5$ correspond à la **formule C** (forfait unique de 448,50 €).

### Q2 c)
#### Solution
On cherche $x$ tel que le montant de la formule A égale celui de la formule B, c'est-à-dire $h(x) = f(x)$ :

$$\begin{aligned}
36{,}5x &= 90 + 18{,}5x\\
36{,}5x - 18{,}5x &= 90\\
18x &= 90\\
x &= 5
\end{aligned}$$

**Les formules A et B coûtent le même montant pour 5 journées de ski** (chaque formule coûte alors $36{,}5 \times 5 = 182{,}50$ €).

### Q3 a)
#### Solution
Le graphique page 7 n'est pas lisible dans la source texte ; on donne les critères d'association. La droite **passant par l'origine** représente $h$ (fonction linéaire, formule A) ; la droite **horizontale** à la hauteur 448,5 représente $g$ (formule C) ; la droite **coupant l'axe des ordonnées à 90**, moins pentue que la première, représente $f$ (formule B). On associe (d1), (d2) et (d3) à $f$, $g$ ou $h$ selon ces trois critères lus sur la figure.

### Q3 b)
#### Solution
Avec un budget de 320 € :

- formule A : $\dfrac{320}{36{,}5} \approx 8{,}8$, donc au plus **8 journées** ($8 \times 36{,}5 = 292$ € ; 9 journées coûteraient 328,50 €) ;
- formule B : $\dfrac{320 - 90}{18{,}5} \approx 12{,}4$, donc au plus **12 journées** ($90 + 12 \times 18{,}5 = 312$ € ; 13 journées coûteraient 330,50 €) ;
- formule C : 448,50 € > 320 €, donc **aucune journée**.

$$\boxed{\text{Marin peut skier au maximum 12 journées, en choisissant la formule B}}$$

### Q3 c)
#### Solution
La formule C devient avantageuse lorsque son montant est inférieur ou égal aux autres, c'est-à-dire lorsque $f(x) \geq g(x)$ (la formule A est déjà plus chère que B dès 5 journées et que C dès 13 journées) :

$$\begin{aligned}
90 + 18{,}5x &\geq 448{,}5\\
18{,}5x &\geq 358{,}5\\
x &\geq \frac{358{,}5}{18{,}5}\\
x &\geq 19{,}4
\end{aligned}$$

$x$ est un nombre entier de journées : **à partir de 20 journées de ski, la formule C est avantageuse**. Sur le graphique, cela se lit à l'abscisse du point d'intersection de la droite représentant $f$ et de la droite horizontale représentant $g$ (environ 19,4, arrondi à l'entier supérieur).

## Bilan

- **Exercice 1** : décomposition en facteurs premiers par divisions successives ; transformations usuelles (symétrie, translation, rotation) à reconnaître sur un pavage, avec points invariants et vecteur de translation ; priorité de la multiplication sur l'addition et réduction en fraction irréductible ; volume de la sphère $V = \frac{4}{3}\pi R^3$ et écriture scientifique ; trigonométrie du triangle rectangle ($\tan = \dfrac{\text{opposé}}{\text{adjacent}}$), périmètre et aire.
- **Exercice 2** : en situation d'équiprobabilité, $P = \dfrac{\text{cas favorables}}{\text{cas possibles}}$ ; événement impossible de probabilité 0 ; le tableau à double entrée dénombre les 36 issues de deux dés et permet de compter premiers (15 issues), multiples de 4 (9) et scores > 7 (15).
- **Exercice 3** : traduire un programme de calcul en expression littérale puis la réduire ($7x + 3 - x = 6x + 3$) ; équation produit : un produit est nul si et seulement si un facteur est nul ; résoudre $6x + 3 = 3x$ par transpositions successives.
- **Exercice 4** : dénivelé = différence d'altitudes ; deux droites perpendiculaires à une même droite sont parallèles ; théorème de Thalès pour en déduire AE puis DE ; théorème de Pythagore pour AB ; $t = \dfrac{d}{v}$ avec conversion des unités (m en km, heures en minutes) ; pente = $\dfrac{\text{dénivelé}}{\text{longueur horizontale}}$.
- **Exercice 5** : fonction linéaire $x \mapsto ax$ (proportionnalité, droite par l'origine), fonction affine $x \mapsto ax + b$ (ordonnée à l'origine b), fonction constante ; résoudre $h(x) = f(x)$ (égalité des formules A et B) et $f(x) \geq g(x)$ (à partir de quand C est avantageuse) ; comparer les formules pour un budget donné en quotientant puis en prenant l'entier inférieur.
- **Limites de la source** : figures non lisibles (pavage, Scratch, graphique page 7) — méthodes données et réponses limitées à ce qui est déductible du texte, voir la revue.
