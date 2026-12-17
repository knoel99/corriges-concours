# DNB Générale — Mathématiques — Centres étrangers 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dcceb1630acdedfdafefcff959eb799abb375e17#diff-7ba2601ec4596a311bb8471d32fb1e9c1fc00d0aabd4030e7fa1adb087b3a520) |

## Présentation du sujet

Épreuve du diplôme national du brevet, série générale, session 2021, centres étrangers (sujet 21GENMATG11) : mathématiques, durée 2 h, 100 points, calculatrice autorisée. Le sujet comporte cinq exercices indépendants :

- **Exercice 1 (24 points)** : questions indépendantes, sans justification — décomposition en produit de facteurs premiers, transformations dans un pavage, calcul fractionnaire, volume de la Lune, trigonométrie dans le triangle rectangle ;
- **Exercice 2 (21 points)** : probabilités — un dé (partie 1), puis deux dés avec tableau à double entrée (partie 2) : événement impossible, scores, nombres premiers et multiples ;
- **Exercice 3 (16 points)** : trois programmes de calcul (deux en Scratch, un décrit pas à pas) : expressions littérales, équation produit ;
- **Exercice 4 (19 points)** : géométrie en situation (col de Hardknott, à vélo) : dénivelé, perpendicularité, théorème de Thalès, vitesse, notion de pente ;
- **Exercice 5 (20 points)** : trois formules de ski : tableau de valeurs, proportionnalité, fonctions linéaires et affines, lecture graphique.

## Exercice 1 (24 points)

### Q1
#### Solution

Divisions successives par 2, puis par 3, puis par 5 :

$$\begin{aligned}
360 &= 2 \times 180\\
&= 2^2 \times 90\\
&= 2^3 \times 45\\
&= 2^3 \times 3 \times 15
\end{aligned}$$

$$\boxed{360 = 2^3 \times 3^2 \times 5}$$

### Q2
#### Solution

a) B et J appartiennent à l'axe (BD) et restent fixes. Le symétrique de E est F. L'image du triangle BEJ est donc le **triangle BFJ**.

b) La translation qui transforme E en B envoie A sur E, M sur F et H sur M. L'image du triangle AMH est donc le **triangle EFM**.

c) I est le milieu de [AM] et H celui de [AD]. L'**homothétie de centre A et de rapport 2** laisse A fixe, envoie I sur M et H sur D. Elle transforme donc le triangle AIH en AMD.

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

En prenant 3 474 km pour diamètre de la Lune, on obtient un rayon de $R = 3\,474 \div 2 = 1\,737$ km. On assimile la Lune à une boule de rayon $R$.

$$\begin{aligned}
V &= \frac{4}{3} \times \pi \times R^3\\
&= \frac{4}{3} \times \pi \times 1737^3\\
&\approx 2{,}195 \times 10^{10}\ \text{km}^3
\end{aligned}$$

$$\boxed{\text{Réponse D} : 2{,}2 \times 10^{10}\ \text{km}^3}$$

### Q5
#### Solution

RS = 10 mm, ST = 24 mm, RT = 26 mm ; on vérifie que le triangle est bien rectangle en S : $10^2 + 24^2 = 100 + 576 = 676 = 26^2$.

Angles (arrondis à l'unité), avec $\tan \widehat{STR} = \dfrac{RS}{ST} = \dfrac{10}{24}$ et $\tan \widehat{SRT} = \dfrac{ST}{RS} = \dfrac{24}{10}$ :

$$\widehat{STR} \approx 22{,}6^\circ \approx 23^\circ$$

$$\widehat{SRT} \approx 67{,}4^\circ \approx 67^\circ$$

Périmètre et aire :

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
Avec 1 comme nombre de départ, le programme A calcule successivement $1 + 1 = 2$, puis $3 \times 2 = 6$ et enfin $6 - 3 = 3$.

Il affiche pendant 2 s « On obtient 3 ».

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
**Oui, l'élève a raison.** Pour un nombre de départ $x$, le programme A calcule d'abord $1 + x$, puis $3(1 + x)$. Il soustrait enfin 3.

$$\begin{aligned}
A(x) &= 3(1+x)-3\\
&= 3+3x-3\\
&= 3x
\end{aligned}$$

On obtient donc toujours le triple du nombre de départ. Les deux autres programmes ne vérifient pas cette propriété (par exemple $B(2) = -15$ et $C(1) = 9$).

### Q4 a)
#### Solution
Un produit de facteurs est nul si et seulement si l'un au moins de ses facteurs est nul.

Pour que $(x+3)(x-5) = 0$, il faut et il suffit que $x+3 = 0$ ou que $x-5 = 0$.

Le premier facteur s'annule pour $x = -3$ et le second pour $x = 5$.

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
&= 0{,}0745 \times 60\ \text{min}\\
&= 4{,}47\ \text{min}
\end{aligned}$$

Arrondi à la minute, le trajet dure 4 min. Aurélie part à 9 h 55 du point D : **elle arrivera au point E vers 9 h 59**.

### Q4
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
Les montants du tableau sont en euros.

$$\begin{array}{l|ccc}
\text{Journées de ski} & 2 & 6 & 10\\ \hline
\text{Formule A} & 73 & 219 & 365\\
\text{Formule B} & 127 & 201 & 275\\
\text{Formule C} & 448{,}50 & 448{,}50 & 448{,}50
\end{array}$$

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
- La droite horizontale $(d_1)$ représente **$g$** (formule C).
- La droite $(d_2)$ passant par l'origine représente **$h$** (formule A).
- La droite $(d_3)$ coupant l'axe des ordonnées à 90 représente **$f$** (formule B).

### Q3 b)
#### Solution
Sur le graphique, l'horizontale d'ordonnée 320 coupe $(d_2)$ entre 8 et 9 journées et $(d_3)$ entre 12 et 13 journées. La droite $(d_1)$ est au-dessus du budget.

$$\boxed{\text{Marin peut skier au maximum 12 journées, en choisissant la formule B}}$$

### Q3 c)
#### Solution
La droite $(d_1)$ passe sous $(d_2)$ entre 12 et 13 journées, puis sous $(d_3)$ entre 19 et 20 journées. La formule C est donc la moins chère **à partir de 20 journées de ski**.

## Bilan

- **Exercice 1** : décomposition en facteurs premiers par divisions successives ; transformations usuelles (symétrie, translation, homothétie) à reconnaître sur un pavage, en suivant les sommets ; priorité de la multiplication sur l'addition et réduction en fraction irréductible ; volume de la boule $V = \frac{4}{3}\pi R^3$ et écriture scientifique ; trigonométrie du triangle rectangle ($\tan = \dfrac{\text{opposé}}{\text{adjacent}}$), périmètre et aire.
- **Exercice 2** : en situation d'équiprobabilité, $P = \dfrac{\text{cas favorables}}{\text{cas possibles}}$ ; événement impossible de probabilité 0 ; le tableau à double entrée dénombre les 36 issues de deux dés et permet de compter premiers (15 issues), multiples de 4 (9) et scores > 7 (15).
- **Exercice 3** : traduire un programme de calcul en expression littérale puis la réduire ($7x + 3 - x = 6x + 3$) ; équation produit : un produit est nul si et seulement si un facteur est nul ; résoudre $6x + 3 = 3x$ par transpositions successives.
- **Exercice 4** : dénivelé = différence d'altitudes ; deux droites perpendiculaires à une même droite sont parallèles ; théorème de Thalès pour en déduire AE puis DE ; théorème de Pythagore pour AB ; $t = \dfrac{d}{v}$ avec conversion des unités (m en km, heures en minutes) ; pente = $\dfrac{\text{dénivelé}}{\text{longueur horizontale}}$.
- **Exercice 5** : fonction linéaire $x \mapsto ax$ (proportionnalité, droite par l'origine), fonction affine $x \mapsto ax + b$ (ordonnée à l'origine b), fonction constante ; résoudre $h(x) = f(x)$ (égalité des formules A et B). Pour un budget ou un seuil de prix, lire les intersections sur le graphique et tenir compte du nombre entier de journées.
