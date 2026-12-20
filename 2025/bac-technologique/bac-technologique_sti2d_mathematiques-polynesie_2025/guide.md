# Bac technologique STI2D — Mathématiques — Polynésie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/246e33b310fc552d9e8b7296d8c7d08afac24299#diff-1ed28af401c4a8e4e64aa4b4db90d52381d4ea5f3d9ad76fa2ec64e884e5e1dd) |

## Présentation du sujet

Ce sujet est l'épreuve d'enseignement de spécialité **Physique-Chimie et Mathématiques** du baccalauréat technologique STI2D, session 2025, Polynésie (sujet 25-2DPCMAPO1). Elle dure 3 heures, a pour coefficient 16 et autorise la calculatrice (mode examen actif, ou type collège). Le sujet compte 15 pages ; la page 15 est un document-réponse à rendre avec la copie, pour la question 2 de l'exercice 2. Le corrigé traite les quatre exercices, physique-chimie comprise.

Le barème annonce 14 points pour la physique-chimie et 6 points pour les mathématiques, qui interviennent dans l'exercice 3 et dans une partie de l'exercice 1. Les quatre exercices sont indépendants ; ils totalisent 36 questions, dont la numérotation reprend à 1 dans chaque exercice.

| Exercice | Thème | Notions mobilisées | Questions |
|---|---|---|---|
| 1 (4 points) | Accélération d'un véhicule électrique | graphique de vitesse, dérivée, intégrale et aire, relation entre force et accélération | 7 |
| 2 (6 points) | Préserver son audition à un concert | intensité et niveau sonores, atténuation, période et fréquence, spectre, son pur ou complexe | 10 |
| 3 (4 points) | Mathématiques | forme exponentielle d'un nombre complexe, équation différentielle $y'=ay+b$, limite | 5 |
| 4 (6 points) | Rectifier le pH d'un étang | pH et concentration, quantité de matière, dilution, réaction acide-base, masse molaire | 14 |

**Difficulté et longueur.** Les questions sont courtes et aucun calcul n'est long. La difficulté tient à la lecture des documents (graphique, oscillogrammes, spectre, tableaux) et à la justification des réponses. Le sujet précise que la clarté des raisonnements et la qualité de la rédaction comptent, et que toute trace de recherche, même incomplète, est prise en compte.

**Questions à ne pas laisser passer.** Ce sont les applications directes d'une relation fournie : exercice 1, Q2 et Q7 ; exercice 2, Q2 et Q7 ; exercice 3, Q1 et Q3 à Q5 ; exercice 4, Q1, Q2, Q6 à Q8 et Q13. Quatre questions demandent d'établir une valeur annoncée : « montrer que » (exercice 2, Q4 ; exercice 4, Q6), « démontrer que » (exercice 3, Q2) et « en déduire que » (exercice 4, Q8). Même sans avoir abouti, on réutilise la valeur annoncée dans la suite.

**Gestion du temps.** Trois heures pour 20 points, cela fait environ 9 minutes par point. Compter 35 minutes pour chacun des exercices 1 et 3, 50 minutes pour chacun des exercices 2 et 4, et garder une dizaine de minutes pour relire et vérifier que le document-réponse est complété.

**Lectures graphiques.** Les valeurs lues sur les documents n°1, n°6, n°7 et sur le document-réponse sont données avec la précision que permettent les figures du sujet.

## Exercice 1 — Accélération d'un véhicule (4 points)

Le même graphique est lu de trois façons : la valeur de la vitesse donne la nature du mouvement, la pente de la courbe donne l'accélération, l'aire sous la courbe donne la distance. La fin de l'exercice applique la relation entre force et accélération.

**Rappel de cours.** Pour un mouvement rectiligne, la courbe de la vitesse en fonction du temps se lit ainsi : vitesse constante, mouvement uniforme ; vitesse croissante, mouvement accéléré ; vitesse décroissante, mouvement ralenti. L'accélération est la dérivée de la vitesse, c'est-à-dire la pente de la tangente à cette courbe ; si la courbe est un segment de droite, l'accélération est constante. La distance parcourue entre deux instants est l'intégrale de la vitesse, donc l'aire comprise entre la courbe et l'axe des temps. Enfin, d'après le principe fondamental de la dynamique, la somme des forces appliquées au véhicule est égale au produit de sa masse par son accélération.

### Q1

> [!INDICATION]
> Un graphique de vitesse ne montre pas la position du véhicule. Sur chaque intervalle, regarder si la vitesse augmente, diminue ou reste constante.

> [!INDICATION]
> L'énoncé précise que la route est rectiligne. Il reste à choisir, pour chaque intervalle, entre uniforme, accéléré et ralenti.

#### Solution

La route est rectiligne : le mouvement est rectiligne sur les quatre intervalles. Sa nature se lit sur le sens de variation de la vitesse (document n°1).

| Intervalle de temps (s) | Vitesse lue sur le graphique | Nature du mouvement |
|---|---|---|
| [0 ; 5] | augmente de 0 à $10\ \mathrm{m\cdot s^{-1}}$ | rectiligne accéléré |
| [5 ; 10] | constante, égale à $10\ \mathrm{m\cdot s^{-1}}$ | rectiligne uniforme |
| [10 ; 30] | augmente de 10 à $20\ \mathrm{m\cdot s^{-1}}$ | rectiligne accéléré |
| [30 ; 50] | diminue de $20\ \mathrm{m\cdot s^{-1}}$ à 0 | rectiligne ralenti (décéléré), jusqu'à l'arrêt |

Sur les trois intervalles où la vitesse varie, la courbe n'est pas un segment de droite d'un bout à l'autre : l'accélération n'y est pas constante. Le mouvement n'est uniformément accéléré que par portions, par exemple entre 1 s et 4 s, comme le montre la question suivante.

> [!PIEGE]
> Un palier de la courbe ne signifie pas que la voiture est à l'arrêt : entre 5 s et 10 s, elle roule à vitesse constante. De même, entre 30 s et 50 s, la voiture ne recule pas : sa vitesse reste positive, elle avance en ralentissant.

### Q2

> [!INDICATION]
> L'énoncé rappelle que l'accélération est la dérivée de la vitesse par rapport au temps. Quelle est la dérivée d'une fonction linéaire $t\mapsto kt$ ?

#### Solution

Sur [1 ; 4], la vitesse est donnée par $v(t)=2t$. C'est une fonction linéaire de coefficient 2 : sa dérivée est la constante 2.

$$
\begin{aligned}
a(t) &= \frac{\mathrm dv}{\mathrm dt}(t) \\
&= 2\ \mathrm{m\cdot s^{-2}}
\end{aligned}
$$

**Sur [1 ; 4], l'accélération est constante et vaut $2\ \mathrm{m\cdot s^{-2}}$** : le mouvement y est uniformément accéléré.

L'unité se retrouve en divisant une vitesse par une durée : des $\mathrm{m\cdot s^{-1}}$ divisés par des secondes donnent des $\mathrm{m\cdot s^{-2}}$.

> [!METHODE]
> L'accélération est la pente de la courbe de vitesse. On peut la contrôler avec deux points de la droite : la vitesse passe de 2 à $8\ \mathrm{m\cdot s^{-1}}$ entre 1 s et 4 s, soit une hausse de 6 en 3 s, donc bien 2 par seconde.

### Q3

> [!INDICATION]
> L'intégrale d'une fonction positive est une aire. Le carré hachuré « 25 u.a. » donne l'échelle : multiplier ses deux côtés, unités comprises, pour savoir à quelle distance correspond une unité d'aire.

> [!INDICATION]
> Découper la surface sous la courbe en morceaux simples (triangle, rectangle, trapèze). Remplacer chaque portion courbe par un segment de droite qui laisse autant de surface au-dessus qu'en dessous de lui, ou bien compter les carreaux.

#### Solution

L'intégrale d'une fonction positive est l'aire comprise entre sa courbe et l'axe des abscisses. La distance $D$ est donc l'aire sous la courbe de vitesse entre 0 s et 50 s, exprimée en unités d'aire.

**Échelle.** Le carré hachuré du document n°1 a pour côtés 5 s et $5\ \mathrm{m\cdot s^{-1}}$ et vaut 25 u.a. Une unité d'aire est donc un petit carreau, de côtés 1 s et $1\ \mathrm{m\cdot s^{-1}}$.

$$
\begin{aligned}
1\ \text{u.a.} &= 1\ \mathrm{s}\times 1\ \mathrm{m\cdot s^{-1}} \\
&= 1\ \mathrm{m}
\end{aligned}
$$

L'aire lue en u.a. est directement la distance en mètre.

**Estimation.** On remplace chaque portion courbe par un segment de droite. Sur les portions en S, de 10 s à 50 s, la surface gagnée au-dessus compense à peu près celle perdue en dessous ; sur [0 ; 5], la courbe monte puis se stabilise, sans cette symétrie, et l'estimation y est moins sûre.

| Intervalle (s) | Segment de remplacement | Forme | Calcul de l'aire | Aire (u.a.) |
|---|---|---|---|---|
| [0 ; 5] | de (0 ; 0) à (5 ; 10) | triangle | 5 × 10 ÷ 2 | 25 |
| [5 ; 10] | palier à 10 | rectangle | 5 × 10 | 50 |
| [10 ; 30] | de (10 ; 10) à (30 ; 20) | trapèze | (10 + 20) ÷ 2 × 20 | 300 |
| [30 ; 50] | de (30 ; 20) à (50 ; 0) | triangle | 20 × 20 ÷ 2 | 200 |

$$
\begin{aligned}
D &\approx 25+50+300+200 \\
&\approx 575\ \text{u.a.}
\end{aligned}
$$

$$\boxed{D\approx 575\ \mathrm{m}}$$

Cela représente 23 grands carreaux de 25 u.a. C'est une estimation graphique : un comptage direct des carreaux donne une valeur voisine, à quelques dizaines de mètres près.

Contrôle d'ordre de grandeur : à la vitesse maximale de $20\ \mathrm{m\cdot s^{-1}}$ pendant 50 s, le véhicule parcourrait 1 000 m. La distance réelle est forcément inférieure, ce qui est bien le cas.

> [!PIEGE]
> Le carré hachuré ne vaut pas 1 u.a. mais 25. Compter un grand carreau pour un mètre diviserait la distance par 25.

### Q4

> [!INDICATION]
> La vitesse moyenne se calcule avec la distance totale et la durée totale du parcours, pas en faisant la moyenne de quelques vitesses lues.

> [!INDICATION]
> Pour passer des $\mathrm{m\cdot s^{-1}}$ aux $\mathrm{km\cdot h^{-1}}$, se rappeler qu'une heure compte 3 600 s et qu'un kilomètre compte 1 000 m.

#### Solution

La vitesse moyenne est le quotient de la distance parcourue par la durée du parcours, ici 50 s.

$$
\begin{aligned}
v_{\text{moy}} &= \frac{D}{\Delta t} \\
&\approx \frac{575}{50} \\
&\approx 11{,}5\ \mathrm{m\cdot s^{-1}}
\end{aligned}
$$

À cette vitesse, le véhicule parcourrait en une heure, soit 3 600 s, 41 400 m, c'est-à-dire 41,4 km. Autrement dit, on multiplie par 3,6.

$$
\begin{aligned}
v_{\text{moy}} &\approx 11{,}5\times 3{,}6 \\
&\approx 41{,}4\ \mathrm{km\cdot h^{-1}}
\end{aligned}
$$

**La vitesse moyenne du véhicule est d'environ $41\ \mathrm{km\cdot h^{-1}}$.**

> [!PIEGE]
> La moyenne de la plus petite et de la plus grande vitesse (0 et $20\ \mathrm{m\cdot s^{-1}}$) donnerait $10\ \mathrm{m\cdot s^{-1}}$. Ce n'est pas la vitesse moyenne, car le véhicule ne passe pas le même temps à chaque vitesse.

### Q5

> [!INDICATION]
> Chercher tout ce qui agit sur le véhicule : la Terre, la route, l'air. Ajouter la force qui le fait avancer, nommée dans l'énoncé.

#### Solution

| Force | Direction | Sens | Origine |
|---|---|---|---|
| Poids $\vec P$ | verticale | vers le bas | attraction de la Terre |
| Réaction normale de la route $\vec R$ | verticale | vers le haut | appui du sol sur les roues |
| Force de traction $\vec F$ | horizontale | celui du mouvement | motorisation, grâce à l'adhérence des roues motrices |
| Forces de frottement $\vec f$ | horizontale | opposé au mouvement | résistance de l'air, résistance au roulement |

> [!METHODE]
> Pour un inventaire de forces, passer en revue ce qui touche le système (la route, l'air), puis ce qui agit à distance (la Terre). Donner pour chaque force sa direction et son sens.

### Q6

> [!INDICATION]
> Comparer l'inventaire de la question précédente à la relation admise. Les forces verticales se compensent-elles ? Quelle force horizontale n'apparaît pas dans la relation ?

#### Solution

La route est horizontale : le poids et la réaction normale se compensent, ils n'interviennent pas dans le mouvement horizontal. Avec toutes les forces horizontales, le principe fondamental de la dynamique s'écrirait :

$$\vec F+\vec f=M\,\vec a$$

La relation admise, $\vec F=M\,\vec a$, ne garde que la traction. **Les forces de frottement (résistance de l'air et résistance au roulement) sont donc négligées dans cette étude.**

> [!PIEGE]
> Le poids et la réaction de la route ne sont pas négligés : ils se compensent exactement. La force négligée est une force horizontale.

### Q7

> [!INDICATION]
> Passer de la relation vectorielle à une relation entre les normes, puis faire l'application numérique avec la masse en kilogramme et l'accélération en $\mathrm{m\cdot s^{-2}}$.

#### Solution

Les vecteurs $\vec F$ et $\vec a$ ont même direction et même sens. En norme :

$$
\begin{aligned}
F &= M\times a \\
&= 1\,600\times 0{,}5 \\
&= 800\ \mathrm{N}
\end{aligned}
$$

**Sur [15 ; 25], l'intensité de la force de traction vaut bien environ 800 N : la valeur annoncée par le constructeur est vérifiée.**

Sur cet intervalle, la courbe du document n°1 est presque un segment de droite : l'accélération y est pratiquement constante, ce qui permet de la résumer par une seule valeur.

> [!PIEGE]
> La masse doit rester en kilogramme : le newton est un $\mathrm{kg\cdot m\cdot s^{-2}}$. Convertir 1 600 kg en tonnes ou en grammes fausserait le résultat.

## Exercice 2 — Préserver son audition (6 points)

L'exercice avance en trois temps : le niveau sonore à la place la plus éloignée (Q1 à Q5), l'atténuation apportée par un bouchon (Q6 et Q7), puis l'effet de la protection sur le son perçu (Q8 à Q10).

**Rappel de cours.** L'intensité sonore $I$ s'exprime en $\mathrm{W\cdot m^{-2}}$. Le niveau sonore $L$, en décibels, s'en déduit par la relation du document n°4, où $\log$ est le logarithme décimal. Multiplier l'intensité par 10 ajoute 10 dB au niveau.

Sur un oscillogramme, une tension se lit en multipliant un nombre de divisions verticales par la sensibilité verticale. Une durée se lit en multipliant un nombre de divisions horizontales par la sensibilité horizontale. La fréquence est l'inverse de la période exprimée en seconde.

Un son pur a un signal sinusoïdal et un spectre à un seul pic. Un son complexe a un spectre à plusieurs pics : le fondamental, qui fixe la hauteur du son, et les harmoniques, de fréquences multiples de celle du fondamental, dont les amplitudes relatives fixent le timbre.

### Q1

> [!INDICATION]
> Le graphique porte l'intensité sonore en fonction de l'inverse du carré de la distance. Quel appareil de la liste mesure une grandeur liée à l'intensité (document n°4) ? Lequel mesure la distance ?

> [!INDICATION]
> Penser à ce qui doit rester fixe pendant toute la série de mesures, comme le dit l'énoncé, et au traitement des mesures avant le tracé.

#### Solution

1. Relier le GBF au haut-parleur et régler un signal sinusoïdal. Ne plus modifier ensuite ni sa fréquence ni son amplitude : le son émis garde ainsi les mêmes caractéristiques.
2. Placer le sonomètre face au haut-parleur, à une distance $D$ mesurée avec le mètre ruban, et relever le niveau sonore $L$, en décibels.
3. Recommencer pour une dizaine de distances, par exemple entre 0,30 m et 2,0 m, sans toucher aux réglages du GBF et en gardant le sonomètre dans l'axe du haut-parleur.
4. Dans le tableur-grapheur, calculer pour chaque mesure l'inverse du carré de la distance, $1/D^2$, et l'intensité sonore $I=I_0\times 10^{L/10}$ (document n°4). Tracer enfin $I$ en fonction de $1/D^2$.

L'oscilloscope et le microphone ne servent pas ici : ils donnent une tension, pas un niveau sonore. On travaille dans une salle calme, loin des murs, pour limiter les bruits parasites et les échos.

> [!METHODE]
> Un protocole se rédige en étapes numérotées, verbe à l'infinitif : le montage, les réglages, la grandeur que l'on fait varier, la grandeur mesurée, puis l'exploitation des mesures.

### Q2

> [!INDICATION]
> L'abscisse du graphique n'est pas la distance mais l'inverse de son carré. Convertir d'abord la distance en mètre.

> [!INDICATION]
> Lire l'unité de l'axe vertical : le facteur $10^{-6}$ figure déjà dans la légende de l'axe.

#### Solution

La distance doit être exprimée en mètre : 40 cm, soit 0,40 m. L'abscisse du point est l'inverse du carré de cette distance.

$$
\begin{aligned}
\frac{1}{D^2} &= \frac{1}{0{,}40^2} \\
&= \frac{1}{0{,}16} \\
&= 6{,}25\ \mathrm{m^{-2}}
\end{aligned}
$$

L'axe vertical porte l'intensité en $10^{-6}\ \mathrm{W\cdot m^{-2}}$ : l'ordonnée du point est simplement 18,6.

**On place une croix au point de coordonnées (6,25 ; 18,6)** : juste à droite de la graduation 6 de l'axe horizontal, un peu en dessous de la graduation 20 de l'axe vertical.

D'après le quadrillage du document-réponse, un petit intervalle vaut 0,5 $\mathrm{m^{-2}}$ en abscisse et 1 en ordonnée. La croix se trouve donc à mi-chemin entre 6 et 6,5, et un peu au-dessus du milieu entre 18 et 19. Elle s'aligne avec les autres mesures, ce qui est un bon contrôle.

> [!PIEGE]
> En gardant la distance en centimètre, on trouverait une abscisse de 0,000 625, hors du graphique. L'axe est gradué en $\mathrm{m^{-2}}$ : la conversion en mètre est indispensable.

### Q3

> [!INDICATION]
> Que dessinent les croix, en comptant le point ajouté à la question précédente ? Par où passe la ligne qu'elles suggèrent ?

> [!INDICATION]
> Traduire cette forme par une relation entre les deux grandeurs portées sur les axes, puis dire ce que devient l'intensité quand la distance augmente.

#### Solution

Les croix du document-réponse, y compris le point ajouté à la Q2, sont pratiquement alignées sur une droite qui passe par l'origine. **L'intensité sonore est donc proportionnelle à l'inverse du carré de la distance** :

$$I=k\times\frac{1}{D^2}$$

Quand $1/D^2$ augmente, c'est-à-dire quand on se rapproche de la source, l'intensité augmente ; quand on s'éloigne, elle diminue rapidement. Si la distance double, $1/D^2$ est divisé par 4, et l'intensité aussi.

Pour le haut-parleur de l'expérience, la mesure de la Q2 donne l'ordre de grandeur du coefficient $k$.

$$
\begin{aligned}
k &= I\times D^2 \\
&= 18{,}6\times 10^{-6}\times 0{,}40^2 \\
&\approx 3{,}0\times 10^{-6}\ \mathrm{W}
\end{aligned}
$$

> [!METHODE]
> Des points alignés sur une droite passant par l'origine traduisent une proportionnalité. Si la droite ne passait pas par l'origine, la relation serait seulement affine.

### Q4

> [!INDICATION]
> Chercher sur le document n°2 la distance de la place la plus éloignée, puis calculer l'intensité sonore avec le modèle donné juste avant la question.

> [!INDICATION]
> Utiliser ensuite la première relation du document n°4. Sur la calculatrice, la touche à employer est celle du logarithme décimal.

#### Solution

D'après le document n°2, la place la plus éloignée est à 80 m des enceintes. Le modèle donne l'intensité sonore en $\mathrm{W\cdot m^{-2}}$ pour une distance en mètre.

$$
\begin{aligned}
I &= 14{,}3\times\frac{1}{80^2} \\
&= \frac{14{,}3}{6\,400} \\
&\approx 2{,}23\times 10^{-3}\ \mathrm{W\cdot m^{-2}}
\end{aligned}
$$

Le document n°4 donne alors le niveau sonore.

$$
\begin{aligned}
L &= 10\log\left(\frac{I}{I_0}\right) \\
&= 10\log\left(\frac{2{,}23\times 10^{-3}}{1{,}00\times 10^{-12}}\right) \\
&= 10\log\left(2{,}23\times 10^{9}\right) \\
&\approx 93{,}5\ \mathrm{dB}
\end{aligned}
$$

**Au plus loin des enceintes, le niveau sonore est d'environ 93 dB**, valeur annoncée par l'énoncé : le calcul donne 93,48 dB, que l'on arrondit à l'unité.

Contrôle : à la place la plus proche, à 30 m, le même modèle donne environ $1{,}59\times 10^{-2}\ \mathrm{W\cdot m^{-2}}$, soit 102 dB. C'est la valeur que l'énoncé fournit avant la Q7.

> [!PIEGE]
> Le coefficient 14,3 est celui des enceintes du concert, pour une intensité en $\mathrm{W\cdot m^{-2}}$. Il ne se lit pas sur le document-réponse : les mesures faites avec le haut-parleur donnent un coefficient bien plus petit (Q3). Seule la forme de la loi est commune. Il ne faut donc ni multiplier par $10^{-6}$, ni utiliser la pente du graphique.

### Q5

> [!INDICATION]
> Comparer le niveau trouvé à la limite fixée au début de l'exercice. Se demander ensuite ce que devient le niveau sonore aux autres places.

#### Solution

Même à la place la plus éloignée, le niveau sonore (93 dB) dépasse la limite de 90 dB. Plus près de la scène, l'intensité est plus grande (Q3), donc le niveau sonore aussi. **S'éloigner ne suffit pas : le spectateur doit porter des protections auditives, où qu'il se place.**

C'est ce qui motive la suite de l'exercice : mesurer l'atténuation apportée par un bouchon.

### Q6

> [!INDICATION]
> Mesurer sur chaque écran l'amplitude du signal en divisions : c'est la moitié de la hauteur totale de la courbe, du minimum au maximum.

> [!INDICATION]
> Les deux écrans n'ont pas la même sensibilité verticale. Convertir chaque amplitude en volt avant de former le rapport.

#### Solution

Sur chaque oscillogramme du document n°6, l'amplitude est la moitié de l'écart vertical entre un minimum et un maximum. Cet écart est d'environ 6 divisions sur les deux écrans, soit une amplitude d'environ 3,0 divisions.

Sans bouchon, à 500 mV par division :

$$
\begin{aligned}
U_{\text{sans}} &\approx 3{,}0\times 500\ \mathrm{mV} \\
&\approx 1{,}5\ \mathrm{V}
\end{aligned}
$$

Avec bouchon, à 50 mV par division :

$$
\begin{aligned}
U_{\text{avec}} &\approx 3{,}0\times 50\ \mathrm{mV} \\
&\approx 0{,}15\ \mathrm{V}
\end{aligned}
$$

Les deux tensions sont dans la même unité : leur rapport vaut 10. D'où l'atténuation :

$$
\begin{aligned}
A &= 20\log\left(\frac{U_{\text{sans}}}{U_{\text{avec}}}\right) \\
&\approx 20\log\left(\frac{1{,}5}{0{,}15}\right) \\
&\approx 20\log(10) \\
&\approx 20\ \mathrm{dB}
\end{aligned}
$$

**La protection auditive atténue le son d'environ 20 dB.**

La lecture des écrans se fait à environ 0,2 division près, ce qui fixe l'atténuation à 1 dB près. Le document n°8 indique 19,4 dB à 500 Hz pour la même protection : les deux valeurs sont cohérentes.

On obtient le même rapport avec les tensions crête à crête, 3,0 V et 0,30 V : c'est le rapport qui compte, pas la façon de mesurer chaque tension, pourvu qu'elle soit la même sur les deux écrans.

> [!PIEGE]
> Les deux courbes ont presque la même hauteur à l'écran, mais une division vaut dix fois moins sur le second. Sans lire les sensibilités verticales, on conclurait à tort que le bouchon n'atténue rien.

> [!METHODE]
> Avec la relation de l'énoncé, un rapport de tensions de 10 correspond à 20 dB, et un rapport de 100 à 40 dB. Ces repères permettent de vérifier un résultat de tête.

### Q7

> [!INDICATION]
> L'énoncé définit l'atténuation comme la baisse du niveau sonore à travers la protection. Comment combine-t-on alors deux valeurs en décibels ?

#### Solution

L'atténuation est la baisse du niveau sonore à la traversée de la protection : elle se retranche du niveau reçu.

$$
\begin{aligned}
L_{\text{perçu}} &= L-A \\
&\approx 102-20 \\
&\approx 82\ \mathrm{dB}
\end{aligned}
$$

**Juste devant la scène, le spectateur protégé perçoit environ 82 dB**, niveau inférieur à la limite de 90 dB. Il peut donc se placer où il le souhaite.

> [!PIEGE]
> Les niveaux en décibels ne se divisent pas. Diviser l'amplitude par 10 revient à retrancher 20 dB, et non à diviser 102 par 10.

### Q8

> [!INDICATION]
> Repérer un motif qui se répète et mesurer sa largeur en divisions. Pour gagner en précision, compter plusieurs périodes sur toute la largeur de l'écran.

> [!INDICATION]
> Convertir la période en seconde avant de calculer la fréquence. Comparer ensuite les deux oscillogrammes.

#### Solution

Les deux oscillogrammes ont la même sensibilité horizontale, 1,0 ms par division. Sur chacun, les 10 divisions de l'écran contiennent environ 5 périodes : une période occupe environ 2,0 divisions.

$$
\begin{aligned}
T &\approx 2{,}0\times 1{,}0\ \mathrm{ms} \\
&\approx 2{,}0\times 10^{-3}\ \mathrm{s}
\end{aligned}
$$

$$
\begin{aligned}
f &= \frac{1}{T} \\
&\approx \frac{1}{2{,}0\times 10^{-3}} \\
&\approx 5{,}0\times 10^{2}\ \mathrm{Hz}
\end{aligned}
$$

**La fréquence du son est d'environ 500 Hz, sans comme avec protection auditive.**

Sans bouchon, le signal est sinusoïdal. Avec bouchon, il est plus petit et légèrement déformé, mais le motif se répète au même rythme : le bouchon ne change pas la période.

> [!METHODE]
> Mesurer plusieurs périodes d'un coup, puis diviser par leur nombre, réduit l'erreur de lecture : ici, 10 ms pour 5 périodes.

> [!PIEGE]
> La période doit être en seconde pour obtenir des hertz. Avec 2,0 laissé en milliseconde, on trouverait 0,5 au lieu de 500.

### Q9

> [!INDICATION]
> Combien de pics comporte le spectre d'un son pur ? Combien en compte celui du document n°7 ?

> [!INDICATION]
> Pour justifier, regarder la position du premier pic et l'écart entre deux pics voisins, puis les comparer à la fréquence de la note chantée.

#### Solution

Le spectre d'un son pur ne comporte qu'un seul pic. Celui du document n°7 en comporte de nombreux :

- le premier, à 220 Hz, est le fondamental ; il correspond à la note chantée, le La₂ ;
- les suivants se trouvent à des fréquences multiples de 220 Hz (440 Hz, 660 Hz, 880 Hz, 1 100 Hz, 1 320 Hz…) : ce sont les harmoniques.

**La voix du chanteur est donc un son complexe.**

> [!PIEGE]
> Le fondamental n'est pas forcément le pic le plus haut. Ici, le pic le plus intense est le troisième, vers 660 Hz ; la hauteur de la note reste pourtant fixée par le fondamental, à 220 Hz.

### Q10

> [!INDICATION]
> La protection agit-elle de la même façon sur toutes les fréquences du tableau ? Repérer à partir de quelle fréquence l'atténuation change.

> [!INDICATION]
> Croiser avec le spectre du document n°7 : jusqu'où s'étendent les harmoniques de la voix, et lesquels sont les plus intenses ?

> [!INDICATION]
> Distinguer ce qui fixe la hauteur d'un son de ce qui fixe son timbre, puis examiner chacun des deux.

#### Solution

D'après le document n°8, l'atténuation est pratiquement la même, de 19,2 à 19,4 dB, pour toutes les fréquences de 220 Hz à 2 500 Hz. Elle est plus faible à 3 000 Hz (18,2 dB) et à 3 500 Hz (16,9 dB), soit jusqu'à 2,5 dB de moins.

- **Hauteur.** La protection ne change pas les fréquences (Q8) : le fondamental reste à 220 Hz, la note perçue est la même.
- **Harmoniques principaux.** Le fondamental et les harmoniques les plus intenses du spectre, situés en dessous de 2 500 Hz, sont atténués de la même façon : leurs proportions sont conservées.
- **Harmoniques aigus.** Ceux que l'on voit entre 3 000 Hz et 3 700 Hz environ sur le document n°7 sont un peu moins atténués que les autres : ils ressortent légèrement plus.

**Oui, mais légèrement : la voix est perçue moins fort (environ 19 dB de moins) et son timbre est un peu modifié du côté des aigus ; sa hauteur, elle, ne change pas.**

> [!METHODE]
> Pour dire si un son est modifié, examiner séparément son niveau (l'atténuation), sa hauteur (la fréquence du fondamental) et son timbre (les amplitudes relatives des harmoniques).

## Exercice 3 — Mathématiques (4 points)

Les deux parties sont indépendantes. La première porte sur les nombres complexes, la seconde sur une équation différentielle du premier ordre.

### Partie I

**Rappel de cours.** Un nombre complexe non nul $z=a+\mathrm ib$ a pour module $\lvert z\rvert=\sqrt{a^2+b^2}$. Un argument $\theta$ de $z$ est un angle tel que :

$$
\begin{aligned}
\cos\theta &= \frac{a}{\lvert z\rvert} \\
\sin\theta &= \frac{b}{\lvert z\rvert}
\end{aligned}
$$

La forme exponentielle de $z$ est alors $\lvert z\rvert\,\mathrm e^{\mathrm i\theta}$. Sous cette forme, un produit se calcule en multipliant les modules et en ajoutant les arguments. Une puissance se calcule en élevant le module à cette puissance et en multipliant l'argument par l'exposant.

L'énoncé définit $\mathrm i$ comme le nombre complexe de module 1 et d'argument $\dfrac{\pi}{2}$ : c'est bien le nombre $\mathrm i$ habituel.

### Q1

> [!INDICATION]
> Commencer par le module, puis le mettre en facteur dans l'écriture de $z_1$.

> [!INDICATION]
> Chercher l'angle dont on connaît à la fois le cosinus et le sinus. Le signe du sinus indique de quel côté de l'axe des réels se trouve le point image.

#### Solution

On calcule d'abord le module de $z_1=\sqrt3-\mathrm i$, dont la partie réelle est $\sqrt3$ et la partie imaginaire $-1$.

$$
\begin{aligned}
\lvert z_1\rvert &= \sqrt{\left(\sqrt3\right)^2+(-1)^2} \\
&= \sqrt{3+1} \\
&= 2
\end{aligned}
$$

On met ce module en facteur :

$$z_1=2\left(\frac{\sqrt3}{2}-\frac12\,\mathrm i\right)$$

Un argument $\theta$ de $z_1$ vérifie donc :

$$
\begin{aligned}
\cos\theta &= \frac{\sqrt3}{2} \\
\sin\theta &= -\frac12
\end{aligned}
$$

On reconnaît l'angle $-\dfrac{\pi}{6}$, à $2\pi$ près.

$$\boxed{z_1=2\,\mathrm e^{-\mathrm i\frac{\pi}{6}}}$$

Le point image de $z_1$ a une abscisse positive et une ordonnée négative : il se trouve sous l'axe des réels, ce qui confirme un argument négatif.

> [!PIEGE]
> Le cosinus seul ne suffit pas : les angles $\dfrac{\pi}{6}$ et $-\dfrac{\pi}{6}$ ont le même cosinus. C'est le signe du sinus qui tranche.

### Q2

> [!INDICATION]
> Les puissances et les produits se calculent bien plus simplement sous forme exponentielle que sous forme algébrique. Utiliser le résultat de la question précédente.

> [!INDICATION]
> Calculer séparément le cube et le carré, puis regarder ce que devient la somme des arguments dans le produit.

#### Solution

On utilise les formes exponentielles de $z_1$ et de $z_2$. Pour élever à une puissance, on élève le module à cette puissance et on multiplie l'argument par l'exposant.

$$
\begin{aligned}
z_1^3 &= 2^3\,\mathrm e^{-\mathrm i\frac{3\pi}{6}} \\
&= 8\,\mathrm e^{-\mathrm i\frac{\pi}{2}}
\end{aligned}
$$

$$
\begin{aligned}
z_2^2 &= 2^2\,\mathrm e^{\mathrm i\frac{2\pi}{4}} \\
&= 4\,\mathrm e^{\mathrm i\frac{\pi}{2}}
\end{aligned}
$$

Pour multiplier, on multiplie les modules et on ajoute les arguments.

$$
\begin{aligned}
Z &= 8\,\mathrm e^{-\mathrm i\frac{\pi}{2}}\times 4\,\mathrm e^{\mathrm i\frac{\pi}{2}} \\
&= 32\,\mathrm e^{\mathrm i\left(-\frac{\pi}{2}+\frac{\pi}{2}\right)} \\
&= 32\,\mathrm e^{0} \\
&= 32
\end{aligned}
$$

**Le nombre $Z$ est égal à 32 : c'est un nombre réel.**

Contrôle sous forme algébrique. Le nombre de module 1 et d'argument $-\dfrac{\pi}{2}$ est $-\mathrm i$. Celui de module 1 et d'argument $\dfrac{\pi}{2}$ est $\mathrm i$.

$$
\begin{aligned}
Z &= (-8\,\mathrm i)\times(4\,\mathrm i) \\
&= -32\,\mathrm i^2 \\
&= 32
\end{aligned}
$$

> [!METHODE]
> Un nombre complexe non nul est réel exactement quand son argument est un multiple de $\pi$. Ici, l'argument de $Z$ est nul : $Z$ est un réel positif.

> [!PIEGE]
> Dans une puissance, le module est lui aussi élevé à la puissance : $2^3$ vaut 8, et non 6. Seul l'argument est multiplié par l'exposant.

### Partie II

**Rappel de cours.** Les solutions de l'équation différentielle $y'=ay+b$, où $a$ est un réel non nul, sont les fonctions :

$$x\mapsto K\,\mathrm e^{ax}-\frac{b}{a}$$

où $K$ est une constante réelle quelconque. Une condition initiale fixe la valeur de $K$. Si $a$ est négatif, $\mathrm e^{ax}$ tend vers 0 quand $x$ tend vers $+\infty$.

### Q3

> [!INDICATION]
> Reconnaître une équation du type $y'=ay+b$ et identifier les deux coefficients, signes compris.

> [!INDICATION]
> Les solutions sont la somme d'une exponentielle et d'une constante. Cette constante est la solution constante de l'équation, celle dont la dérivée est nulle.

#### Solution

L'équation $(E)$ est de la forme $y'=ay+b$. Ici, $a=-4$ et $b=80$.

On cherche d'abord la solution constante : si $y$ est constante, sa dérivée est nulle, et l'équation devient :

$$-4y+80=0$$

La fonction constante égale à 20 est donc solution. C'est le terme $-\dfrac{b}{a}$ de la formule du cours.

$$
\begin{aligned}
-\frac{b}{a} &= -\frac{80}{-4} \\
&= 20
\end{aligned}
$$

Les autres solutions s'obtiennent en lui ajoutant le terme exponentiel $K\,\mathrm e^{ax}$, ici $K\,\mathrm e^{-4x}$. Les solutions de $(E)$ sont donc les fonctions définies sur $\mathbb R$ par la relation suivante, où $K$ est un réel quelconque :

$$\boxed{y(x)=K\,\mathrm e^{-4x}+20}$$

> [!PIEGE]
> Attention au double signe : avec un coefficient $a$ négatif, le terme $-\dfrac{b}{a}$ est positif. Écrire $-20$ est l'erreur la plus fréquente ; la recherche de la solution constante permet de s'en prémunir.

### Q4

> [!INDICATION]
> Remplacer $x$ par 0 dans l'expression générale, en se rappelant la valeur de l'exponentielle en 0. On obtient une équation dont l'inconnue est la constante.

#### Solution

La fonction $f$ est l'une des solutions trouvées : $f(x)=K\,\mathrm e^{-4x}+20$. Comme $\mathrm e^{0}=1$, la condition $f(0)=100$ s'écrit :

$$K+20=100$$

On en tire la valeur 80 pour la constante $K$.

$$\boxed{f(x)=80\,\mathrm e^{-4x}+20}$$

Vérification. La dérivée de $f$ est donnée par :

$$f'(x)=-320\,\mathrm e^{-4x}$$

Par ailleurs :

$$
\begin{aligned}
-4f(x)+80 &= -4\left(80\,\mathrm e^{-4x}+20\right)+80 \\
&= -320\,\mathrm e^{-4x}-80+80 \\
&= -320\,\mathrm e^{-4x}
\end{aligned}
$$

Les deux expressions sont égales : $f$ vérifie bien $(E)$, et $f(0)$ vaut bien 100.

> [!METHODE]
> Une solution d'équation différentielle se vérifie toujours en deux temps : la reporter dans l'équation, puis contrôler la condition initiale.

### Q5

> [!INDICATION]
> Que devient l'exponentielle de la question précédente quand $x$ devient très grand ? Regarder le signe du coefficient dans l'exposant.

#### Solution

$$\boxed{\lim_{x\to+\infty}f(x)=20}$$

L'énoncé ne demande pas de justification : le résultat suffit sur la copie.

Pour comprendre : quand $x$ devient très grand, l'exposant $-4x$ tend vers $-\infty$. L'exponentielle tend alors vers 0, et il ne reste que le terme constant, 20.

Cette limite est la solution constante de $(E)$. La courbe de $f$ se rapproche de la droite d'équation $y=20$, qui est son asymptote horizontale en $+\infty$.

## Exercice 4 — Un traitement respectueux de la biodiversité (6 points)

L'exercice caractérise d'abord l'eau de l'étang (Q1 à Q8), puis compare deux façons de faire remonter son pH de 5,8 à 6,8 : la dilution (Q9 à Q11) et l'ajout de carbonate de calcium (Q12 et Q13), avant de conclure (Q14).

**Rappel de cours.**

- Le pH se calcule par $\mathrm{pH}=-\log[\mathrm{H_3O^+}]$, la concentration étant en $\mathrm{mol\cdot L^{-1}}$ ; inversement, $[\mathrm{H_3O^+}]=10^{-\mathrm{pH}}$.
- Plus la concentration en ions oxonium est grande, plus le pH est petit. La diviser par 10 augmente le pH d'une unité.
- Quantité de matière d'un soluté : $n=C\times V$, avec le volume en litre. Quantité de matière d'un solide de masse $m$ : $n=m/M$.
- Une dilution ne change pas la quantité de matière du soluté.
- Dans une réaction acide-base, l'acide d'un couple cède un ion $\mathrm{H^+}$ à la base d'un autre couple.

### Q1

> [!INDICATION]
> Penser à l'appareil à sonde utilisé en travaux pratiques, que l'on étalonne avec des solutions tampons avant la mesure.

#### Solution

Le pH d'une solution se mesure avec un **pH-mètre**, préalablement étalonné. Le papier pH n'en donne qu'une estimation.

### Q2

> [!INDICATION]
> Situer le pH par rapport à celui de l'eau pure à 25 °C.

#### Solution

À 25 °C, une solution est **acide** si son pH est inférieur à 7, **neutre** si son pH est égal à 7 et **basique** si son pH est supérieur à 7.

L'eau de l'étang, de pH 5,8, est donc acide.

### Q3

> [!INDICATION]
> Utiliser la définition du pH à partir de la concentration en ions oxonium, avec la touche du logarithme décimal.

> [!INDICATION]
> Prévoir le résultat avant de calculer : la plus grande concentration donne-t-elle le plus grand ou le plus petit pH ?

#### Solution

Le pH est lié à la concentration en ions oxonium, exprimée en $\mathrm{mol\cdot L^{-1}}$, par la relation :

$$\mathrm{pH}=-\log\left[\mathrm{H_3O^+}\right]$$

Pour la concentration la plus faible :

$$
\begin{aligned}
\mathrm{pH} &= -\log\left(1{,}1\times 10^{-7}\right) \\
&\approx 6{,}96
\end{aligned}
$$

Pour la concentration la plus forte :

$$
\begin{aligned}
\mathrm{pH} &= -\log\left(3{,}2\times 10^{-7}\right) \\
&\approx 6{,}49
\end{aligned}
$$

**En milieu naturel, le pH doit donc rester compris entre 6,5 et 7,0 environ.**

> [!PIEGE]
> L'ordre s'inverse : la plus grande concentration en ions oxonium correspond au plus petit pH. La borne $3{,}2\times 10^{-7}$ donne 6,49 et non la borne haute du pH.

### Q4

> [!INDICATION]
> Préserver la biodiversité, c'est protéger à la fois les poissons, les plantes et les bactéries. Chercher les lignes du tableau où aucun des trois ne court un risque fort.

#### Solution

Préserver la biodiversité, c'est n'exposer à un risque fort ni les poissons, ni les plantes, ni les bactéries. Dans le document n°10, seules deux lignes ne contiennent aucun « Risque fort » :

- pH de 6 à 6,5 : risque faible pour les poissons et les bactéries, pas de risque pour les plantes ;
- pH de 6,5 à 7 : risque faible pour les trois.

**Les plages préconisées sont donc 6 – 6,5 et 6,5 – 7, soit un pH compris entre 6 et 7.**

La plage 6,5 – 7 est celle du milieu naturel trouvée à la Q3 ; elle contient le pH de 6,8 que l'agriculteur cherche à atteindre.

### Q5

> [!INDICATION]
> Repérer la ligne du tableau qui contient la valeur 5,8, puis lire les trois colonnes.

#### Solution

Un pH de 5,8 se situe dans la plage 5,5 – 6 du document n°10 : le risque est fort pour les poissons et pour les bactéries, nul pour les plantes. **Les poissons et les bactéries sont en danger.**

Les plantes, elles, ne courent aucun risque à ce pH, ce qui s'accorde avec la prolifération de plantes vertes signalée au début de l'énoncé.

### Q6

> [!INDICATION]
> Inverser la relation qui définit le pH : la concentration s'obtient avec une puissance de 10.

#### Solution

La concentration en ions oxonium se déduit du pH mesuré, 5,8 :

$$
\begin{aligned}
C_i &= 10^{-\mathrm{pH}} \\
&= 10^{-5{,}8} \\
&\approx 1{,}58\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}
\end{aligned}
$$

Arrondie à deux chiffres significatifs, **la concentration initiale vaut bien $1{,}6\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$.**

> [!METHODE]
> Dans une question « montrer que », on part de la donnée (ici le pH mesuré), on pose le calcul, puis on arrondit pour retrouver la valeur annoncée. On ne part jamais du résultat.

### Q7

> [!INDICATION]
> Le volume d'un parallélépipède rectangle est le produit de ses trois dimensions. Pour la conversion, partir du fait qu'un litre est un décimètre cube.

#### Solution

$$
\begin{aligned}
V &= L\times \ell\times p \\
&= 50{,}0\times 10{,}0\times 4{,}0 \\
&= 2{,}0\times 10^{3}\ \mathrm{m^3}
\end{aligned}
$$

Un mètre cube contient 1 000 décimètres cubes, donc 1 000 litres.

$$
\begin{aligned}
V &= 2{,}0\times 10^{3}\times 10^{3}\ \mathrm{L} \\
&= 2{,}0\times 10^{6}\ \mathrm{L}
\end{aligned}
$$

**Le volume initial de l'étang est de $2{,}0\times 10^{3}\ \mathrm{m^3}$, soit $2{,}0\times 10^{6}\ \mathrm{L}$** (deux millions de litres).

> [!PIEGE]
> Un mètre cube vaut 1 000 litres, et non 100 : un cube d'un mètre de côté contient 10 × 10 × 10 décimètres cubes.

### Q8

> [!INDICATION]
> Isoler la quantité de matière dans la relation donnée. Vérifier que le volume est en litre, puisque la concentration est en $\mathrm{mol\cdot L^{-1}}$.

#### Solution

La relation donnée s'écrit aussi $n=C\times V$, avec le volume en litre.

$$
\begin{aligned}
n_i &= C_i\times V \\
&= 1{,}6\times 10^{-6}\times 2{,}0\times 10^{6} \\
&= 3{,}2\ \mathrm{mol}
\end{aligned}
$$

**L'eau de l'étang contient bien 3,2 mol d'ions oxonium.**

Les puissances de 10 se compensent : $10^{-6}\times 10^{6}$ vaut 1, il reste le produit de 1,6 par 2,0.

### Variation du pH par ajout d'eau dans l'étang

### Q9

> [!INDICATION]
> Quand on ajoute de l'eau, la quantité d'ions oxonium ne change pas, mais le volume augmente. Que devient leur concentration ? Puis le pH ?

#### Solution

Ajouter de l'eau pure, c'est diluer : la même quantité d'ions oxonium occupe un volume plus grand, leur concentration diminue. **Le pH de l'eau de l'étang augmente** : l'eau devient moins acide.

Par dilution, le pH se rapproche de 7 sans pouvoir le dépasser.

### Q10

> [!INDICATION]
> Traduire le pH souhaité en concentration finale en ions oxonium.

> [!INDICATION]
> Écrire la conservation de la quantité de matière : les ions oxonium comptés à la Q8 se retrouvent tous dans le volume final.

#### Solution

Le pH souhaité est 6,8. La concentration finale en ions oxonium doit donc valoir :

$$
\begin{aligned}
C_f &= 10^{-6{,}8} \\
&\approx 1{,}6\times 10^{-7}\ \mathrm{mol\cdot L^{-1}}
\end{aligned}
$$

La quantité de matière d'ions oxonium ne varie pas pendant la dilution : $n_i=C_f\times V_f$.

$$
\begin{aligned}
V_f &= \frac{n_i}{C_f} \\
&= \frac{3{,}2}{1{,}6\times 10^{-7}} \\
&= 2{,}0\times 10^{7}\ \mathrm{L}
\end{aligned}
$$

**Le volume final serait de $2{,}0\times 10^{7}\ \mathrm{L}$, soit $2{,}0\times 10^{4}\ \mathrm{m^3}$.**

Ce calcul suit le modèle de l'énoncé, qui ne tient pas compte des ions oxonium apportés par l'eau elle-même. Cette simplification devient discutable près de pH 7, mais elle ne change ni l'ordre de grandeur ni la conclusion de la question suivante.

> [!METHODE]
> Gagner une unité de pH par dilution, c'est diviser la concentration par 10, donc multiplier le volume par 10. On retrouve ainsi le résultat sans calculatrice.

> [!PIEGE]
> Le volume calculé est le volume total après dilution, et non le volume d'eau à ajouter.

### Q11

> [!INDICATION]
> Comparer le volume final au volume de l'étang, puis calculer le volume d'eau qu'il faudrait apporter.

#### Solution

Le volume final est dix fois le volume initial. Il faudrait ajouter :

$$
\begin{aligned}
V_f-V &= 2{,}0\times 10^{7}-2{,}0\times 10^{6} \\
&= 1{,}8\times 10^{7}\ \mathrm{L}
\end{aligned}
$$

soit 18 000 $\mathrm{m^3}$ d'eau pure dans un étang de 2 000 $\mathrm{m^3}$. **C'est irréalisable** : l'étang ne peut pas contenir dix fois son volume (à surface égale, sa profondeur passerait de 4 m à 40 m) et l'on ne dispose pas d'une telle quantité d'eau pure.

### Variation du pH par ajout de carbonate de calcium solide CaCO₃ (s) dans l'eau

### Q12

> [!INDICATION]
> Dans une réaction acide-base, l'acide d'un couple cède un ion $\mathrm{H^+}$ à la base de l'autre couple. Repérer, parmi les deux réactifs, lequel est l'acide et lequel est la base.

> [!INDICATION]
> Écrire ce que devient chaque réactif après l'échange d'un ion $\mathrm{H^+}$, puis vérifier la conservation des éléments et des charges.

#### Solution

Parmi les réactifs, l'ion oxonium est l'acide du couple $\mathrm{H_3O^+/H_2O}$ : il peut céder un ion $\mathrm{H^+}$.

$$\mathrm{H_3O^+}=\mathrm{H_2O}+\mathrm{H^+}$$

L'ion carbonate est la base du couple $\mathrm{HCO_3^-/CO_3^{2-}}$ : il peut capter un ion $\mathrm{H^+}$.

$$\mathrm{CO_3^{2-}}+\mathrm{H^+}=\mathrm{HCO_3^-}$$

En ajoutant membre à membre, l'ion $\mathrm{H^+}$ échangé disparaît.

$$\boxed{\mathrm{H_3O^+(aq)}+\mathrm{CO_3^{2-}(aq)}\longrightarrow\mathrm{H_2O(\ell)}+\mathrm{HCO_3^-(aq)}}$$

Vérification : de chaque côté, on compte 3 atomes d'hydrogène, 1 atome de carbone, 4 atomes d'oxygène, et une charge totale égale à −1.

> [!PIEGE]
> L'énoncé impose le couple de l'ion hydrogénocarbonate et de l'ion carbonate : la réaction s'arrête à l'ion hydrogénocarbonate. Il ne faut pas écrire la formation de dioxyde de carbone.

### Q13

> [!INDICATION]
> Combien d'ions carbonate une mole de carbonate de calcium apporte-t-elle en se dissolvant ? En déduire la quantité de solide nécessaire.

> [!INDICATION]
> Calculer la masse molaire en comptant chaque atome de la formule, puis isoler la masse dans la relation donnée.

#### Solution

En se dissolvant, le carbonate de calcium libère un ion carbonate par motif $\mathrm{CaCO_3}$.

$$\mathrm{CaCO_3(s)}\longrightarrow\mathrm{Ca^{2+}(aq)}+\mathrm{CO_3^{2-}(aq)}$$

Pour apporter 3,4 mol d'ions carbonate, il faut donc 3,4 mol de carbonate de calcium. Sa masse molaire vaut :

$$
\begin{aligned}
M &= M_{\mathrm{Ca}}+M_{\mathrm{C}}+3\,M_{\mathrm{O}} \\
&= 40{,}1+12{,}0+3\times 16{,}0 \\
&= 100{,}1\ \mathrm{g\cdot mol^{-1}}
\end{aligned}
$$

La relation donnée s'écrit aussi $m=n\times M$.

$$
\begin{aligned}
m &= 3{,}4\times 100{,}1 \\
&\approx 3{,}4\times 10^{2}\ \mathrm{g}
\end{aligned}
$$

**Il faut ajouter environ 340 g de carbonate de calcium à l'eau de l'étang.**

> [!PIEGE]
> La formule contient trois atomes d'oxygène : oublier le facteur 3 donnerait une masse molaire de 68,1 au lieu de 100,1.

### Choix de la méthode pour faire varier le pH

### Q14

> [!INDICATION]
> Comparer ce que demande chaque méthode : la quantité à apporter, et la possibilité matérielle de le faire.

#### Solution

| Méthode | Apport nécessaire | Faisabilité |
|---|---|---|
| Ajout d'eau pure | 18 000 $\mathrm{m^3}$, soit neuf fois le volume de l'étang en plus | impossible : l'étang ne peut pas les contenir (Q11) |
| Ajout de carbonate de calcium | environ 340 g de solide (Q13) | simple : une pesée, puis on répand le solide |

**La méthode la plus réaliste est l'ajout de carbonate de calcium.**

## Bilan

**Méthodes à retenir**

- Lire un graphique de vitesse de trois façons : la valeur (nature du mouvement), la pente (accélération), l'aire (distance). Fixer l'échelle des aires avant de compter.
- Passer de l'intensité sonore au niveau sonore avec la relation du document n°4, puis raisonner en décibels par additions et soustractions : une atténuation se retranche.
- Sur un oscillogramme, lire d'abord les deux sensibilités, puis mesurer l'amplitude et la période en divisions ; mesurer plusieurs périodes pour gagner en précision.
- Sur un spectre : un seul pic, son pur ; plusieurs pics, son complexe. Le fondamental fixe la hauteur, les harmoniques le timbre.
- Nombres complexes : le module, puis le cosinus et le sinus pour l'argument ; puissances et produits sous forme exponentielle ; un argument multiple de $\pi$ signale un nombre réel.
- Équation $y'=ay+b$ : une exponentielle $K\,\mathrm e^{ax}$ plus la solution constante ; la condition initiale fixe $K$.
- Chimie des solutions : $[\mathrm{H_3O^+}]=10^{-\mathrm{pH}}$, $n=C\times V$ avec le volume en litre, $n=m/M$ ; une dilution conserve la quantité de matière.

**Points à revoir si une question a résisté**

- Les conversions : $\mathrm{m\cdot s^{-1}}$ en $\mathrm{km\cdot h^{-1}}$, millisecondes en secondes, centimètres en mètres, mètres cubes en litres.
- Le logarithme décimal et les puissances de 10 à la calculatrice.
- Le cercle trigonométrique : cosinus et sinus des angles usuels, signes compris.
- La formule des solutions de $y'=ay+b$ et la limite de l'exponentielle.
- Les couples acide-base et l'écriture d'une réaction par échange d'un ion $\mathrm{H^+}$.

**Questions classiques, transposables à d'autres sujets**

- Exercice 1, Q3 et Q4 : distance par l'aire sous une courbe de vitesse, puis vitesse moyenne.
- Exercice 2, Q4 : intensité, puis niveau sonore à une distance donnée.
- Exercice 2, Q6 et Q8 : amplitude, période et fréquence lues sur un oscillogramme.
- Exercice 3, Q1 et Q2 : forme exponentielle, puis puissance et produit de nombres complexes.
- Exercice 3, Q3 à Q5 : résolution de $y'=ay+b$ avec condition initiale, puis limite.
- Exercice 4, Q6 à Q10 : du pH à la concentration, à la quantité de matière, puis à une dilution.

**Résultats numériques du sujet**

- Exercice 1 : accélération de $2\ \mathrm{m\cdot s^{-2}}$ entre 1 s et 4 s ; distance d'environ 575 m ; vitesse moyenne d'environ $41\ \mathrm{km\cdot h^{-1}}$ ; force de traction de 800 N.
- Exercice 2 : point (6,25 ; 18,6) ; intensité de $2{,}23\times 10^{-3}\ \mathrm{W\cdot m^{-2}}$ et niveau de 93 dB à 80 m ; atténuation d'environ 20 dB ; 82 dB perçus ; fréquence de 500 Hz.
- Exercice 3 : $z_1=2\,\mathrm e^{-\mathrm i\pi/6}$ ; $Z=32$ ; $f(x)=80\,\mathrm e^{-4x}+20$ ; limite 20.
- Exercice 4 : pH de 6,49 et 6,96 ; $1{,}6\times 10^{-6}\ \mathrm{mol\cdot L^{-1}}$ ; $2{,}0\times 10^{6}\ \mathrm{L}$ ; 3,2 mol ; volume final de $2{,}0\times 10^{7}\ \mathrm{L}$ ; 340 g de carbonate de calcium.

**Limites de lecture.** L'aire du document n°1, les amplitudes et la période du document n°6, la position des pics du document n°7 sont des lectures graphiques, donc des estimations. Les conclusions (protections nécessaires, 82 dB perçus, son complexe, méthode retenue) n'en dépendent pas.
