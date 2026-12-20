# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2025/bac-technologique/bac-technologique_stl_epreuves-ecrites-de-specialite-hors-mathematiques_2025/guide.md) |

## Présentation du sujet

Épreuve de spécialité **Sciences physiques et chimiques en laboratoire** (SPCL) du baccalauréat technologique STL, session 2025 : sujet 25-TLSPCLME1 du 18 juin 2025, durée 3 heures, calculatrice autorisée, 12 pages dont un document-réponse à rendre avec la copie. Le fil conducteur est l'« Étude d'un orgue ancien » : la justesse de l'instrument, l'effet de la température sur le son, l'enregistrement numérique des notes et la composition de l'alliage des tuyaux.

**Découpage et notions mobilisées.** Le sujet compte 29 questions réparties en quatre parties indépendantes, que l'on peut traiter dans l'ordre de son choix.

- **Partie A — Accordage de l'orgue** (Q1 à Q5, 4 points) : ondes sonores, son pur et son complexe, période et fréquence, lecture d'un enregistrement.
- **Partie B — Mesure et effet de la température sur le son de l'orgue** (Q6 à Q15, 6 points) : onde stationnaire dans un tuyau, relation entre longueur d'onde, célérité et fréquence, capteur de température, modélisation linéaire, incertitude-type.
- **Partie C — Numérisation d'une mélodie** (Q16 à Q19, 4 points) : échantillonnage, critère de Shannon, quantum d'un CAN, taille d'un fichier.
- **Partie D — Analyse de l'alliage constituant les tuyaux** (Q20 à Q29, 6 points) : demi-équations d'oxydoréduction, échelle des potentiels standards, précipitation sélective, filtration, groupes caractéristiques, titrage colorimétrique.

**Difficulté et longueur.** Le sujet est long (29 questions en 3 heures, soit environ 6 minutes par question) mais très guidé : presque toutes les relations utiles sont fournies. Sept questions sont des « montrer que » (Q3, Q7, Q9, Q10, Q19, Q26, Q28) : le résultat est donné, c'est la démarche qui est évaluée, et la valeur annoncée peut servir pour la suite même si l'on n'a pas su l'établir.

**Questions abordables à ne pas laisser passer.** Q1, Q6, Q11, Q16, Q17, Q22, Q25, Q27 et Q29 demandent une définition, une lecture ou une application numérique directe.

**Gestion du temps.** Au prorata du barème indicatif (9 minutes par point), on peut prévoir environ 35 minutes pour la partie A, 55 pour la partie B, 35 pour la partie C et 55 pour la partie D, relecture comprise. Il faut penser à compléter le document-réponse (Q14 et Q24) et à le rendre avec la copie.

**Figures.** Les réponses appuyées sur une figure (enregistrements du document 1, figure 3, document-réponse) reposent sur une lecture graphique : la valeur lue est donnée avec la méthode de lecture.

## Partie A — Accordage de l'orgue

Cette partie exploite les deux enregistrements du document 1 pour identifier le diapason de référence, puis le document 2 pour corriger la note du tuyau.

**Rappel de cours.** Un son est une onde mécanique : une vibration qui se transmet de proche en proche dans un milieu matériel. Un signal périodique se caractérise par sa période $T$, durée d'un motif, et par sa fréquence $f = \dfrac{1}{T}$. La période s'exprime en seconde et la fréquence en hertz. La hauteur d'un son est liée à sa fréquence : plus la fréquence est élevée, plus le son est aigu.

Un **son pur** a un signal sinusoïdal et un spectre réduit à une seule fréquence. Un **son complexe** a un signal périodique non sinusoïdal ; son spectre contient le fondamental, qui fixe la hauteur de la note, et des harmoniques, dont les fréquences sont des multiples de celle du fondamental.

### Q1

> [!INDICATION]
> Se demander à quelle famille d'ondes appartient le son : qu'est-ce qui vibre quand il se propage ?

#### Solution

Le son est une onde mécanique : c'est une vibration de la matière qui se transmet de proche en proche. Il ne peut donc se propager que dans un **milieu matériel** (gaz, liquide ou solide). Ici, ce milieu est l'air ; dans le vide, le son ne se propage pas.

> [!PIEGE]
> Ne pas raisonner par analogie avec la lumière : la lumière est une onde électromagnétique, qui se propage aussi dans le vide.

### Q2

> [!INDICATION]
> Comparer la forme des deux signaux du document 1 : lequel est une sinusoïde ?

> [!INDICATION]
> Relier la forme du signal au contenu du spectre : combien de fréquences contient un son pur ? et un son complexe ?

#### Solution

Le signal de la figure 1 est périodique, puisque le même motif se répète régulièrement, mais il n'est pas sinusoïdal : chaque motif comporte plusieurs pics de hauteurs différentes. Or un son périodique non sinusoïdal est un **son complexe** : son spectre contient un fondamental et des harmoniques.

À l'inverse, le signal du diapason (figure 2) est une sinusoïde : c'est un son pur, dont le spectre ne contient qu'une seule fréquence.

> [!METHODE]
> Deux façons de reconnaître un son complexe : sur l'enregistrement, un signal périodique qui n'est pas une sinusoïde ; sur le spectre, plusieurs pics (le fondamental et ses harmoniques) au lieu d'un seul.

### Q3

> [!INDICATION]
> Toute lecture sur un axe gradué est entachée d'une incertitude. Comment faire pour qu'elle pèse le moins possible sur la valeur de la période ?

> [!INDICATION]
> Comparer deux lectures possibles sur la figure 2 : la durée d'un seul motif, ou la durée d'un grand nombre de motifs. Laquelle est la moins sensible à une petite erreur de lecture ?

#### Solution

Pour que l'incertitude soit la plus petite possible, on ne mesure pas une seule période : on mesure la durée $\Delta t$ du plus grand nombre possible de périodes entières, puis on divise par ce nombre. L'erreur de lecture sur $\Delta t$ reste à peu près la même quelle que soit la durée lue. Quand on divise $\Delta t$ par le nombre de périodes pour obtenir $T$, on divise donc aussi cette erreur par ce nombre : c'est l'incertitude sur la période qui diminue.

Sur la figure 2, l'enregistrement de 24 ms contient 10 périodes entières. Entre le premier maximum et le onzième, on lit $\Delta t = 23{,}3\ \text{ms}$.

$$\begin{aligned}
T &= \frac{\Delta t}{10} \\
&= \frac{23{,}3\ \text{ms}}{10} \\
&= 2{,}33\ \text{ms}
\end{aligned}$$

**La période de la note du diapason vaut bien 2,33 ms.**

Pour fixer les idées : si une durée se lit à 0,1 ms près sur l'axe, la période est connue à 0,1 ms près avec un seul motif, mais à 0,01 ms près avec dix motifs.

> [!METHODE]
> Pour mesurer une période sur un enregistrement : choisir deux points identiques et faciles à repérer (maximums, ou passages par zéro dans le même sens), les prendre aussi éloignés que possible, puis diviser la durée lue par le nombre de périodes qui les séparent.

> [!PIEGE]
> Onze maximums successifs délimitent dix périodes, et non onze : on compte les intervalles, pas les sommets.

### Q4

> [!INDICATION]
> Relier la fréquence à la période, en veillant à l'unité de la période. Comparer ensuite le résultat aux fréquences de référence du tableau.

#### Solution

La fréquence est l'inverse de la période, exprimée en seconde : $T = 2{,}33 \times 10^{-3}\ \text{s}$.

$$\begin{aligned}
f &= \frac{1}{T} \\
&= \frac{1}{2{,}33 \times 10^{-3}\ \text{s}} \\
&\approx 429\ \text{Hz}
\end{aligned}$$

La fréquence de référence la plus proche est 430 Hz, à 1 Hz de la valeur mesurée ; la suivante, 420 Hz, en est éloignée de 9 Hz. **Le diapason du document 1 est le diapason n° 4, qui correspond à l'année 1829.**

> [!PIEGE]
> Avec une période laissée en milliseconde, la calculatrice affiche 0,429 : c'est une fréquence en kilohertz, pas en hertz. La conversion de la période en seconde évite cette erreur.

### Q5

> [!INDICATION]
> Comparer la fréquence de la note de l'orgue à celle du diapason : la note de l'orgue est-elle trop grave ou trop aiguë ?

> [!INDICATION]
> Relire le document 2 : quel mouvement de la rasette produit l'effet recherché ?

#### Solution

Le tuyau émet une note de fréquence 417 Hz, inférieure à celle du diapason (430 Hz) : la note de l'orgue est trop grave. Il faut donc rendre le son plus aigu, c'est-à-dire augmenter sa fréquence.

D'après le document 2, **il faut enfoncer la rasette** : la longueur de la languette diminue et le son devient plus aigu. On l'enfonce progressivement, jusqu'à ce que la fréquence de la note atteigne celle du diapason.

On peut contrôler le réglage en enregistrant de nouveau la note du tuyau : sa période doit valoir 2,33 ms, comme celle du diapason.

## Partie B — Mesure et effet de la température sur le son de l'orgue

Les questions Q6 à Q10 établissent le lien entre la fréquence du tuyau et la température ; les questions Q11 à Q15 confrontent ce modèle à des mesures.

**Rappel de cours.** Pendant une période, une onde périodique parcourt une distance appelée longueur d'onde : $\lambda = c \times T$, ce qui s'écrit aussi $\lambda = \dfrac{c}{f}$. Dans un tuyau, seules certaines longueurs d'onde donnent une onde stationnaire : ce sont les modes, que l'énoncé fournit ici.

Deux grandeurs sont proportionnelles quand l'une s'obtient en multipliant l'autre par une constante ; le graphique de l'une en fonction de l'autre est alors une droite passant par l'origine. Un capteur associe à la grandeur mesurée (ici une température) une grandeur électrique (ici une résistance) ; sa caractéristique permet de passer de l'une à l'autre. Enfin, la température absolue s'obtient par la relation $T(\text{K}) = \theta(\text{°C}) + 273$.

### Q6

> [!INDICATION]
> Quelle valeur de l'entier $n$ correspond au mode fondamental ? La reporter dans la relation donnée.

#### Solution

Le mode fondamental correspond à $n = 0$ dans la relation donnée.

$$\begin{aligned}
\lambda_0 &= \frac{4L}{2 \times 0 + 1} \\
&= 4L
\end{aligned}$$

**La longueur d'onde du mode fondamental vaut $\lambda_0 = 4L$** : le tuyau mesure un quart de longueur d'onde.

### Q7

> [!INDICATION]
> Partir de la relation générale qui lie la longueur d'onde, la célérité et la fréquence d'une onde périodique.

> [!INDICATION]
> L'appliquer au mode fondamental, puis utiliser le résultat de la question Q6.

#### Solution

Pendant une période, l'onde parcourt une longueur d'onde : $\lambda = c \times T$. Comme $f = \dfrac{1}{T}$, cette relation s'écrit aussi $\lambda = \dfrac{c}{f}$.

Pour le mode fondamental du tuyau, on isole la fréquence, puis on utilise $\lambda_0 = 4L$.

$$\begin{aligned}
f_0 &= \frac{c_{\text{son}}}{\lambda_0} \\
&= \frac{c_{\text{son}}}{4L}
\end{aligned}$$

**On retrouve bien la relation demandée.**

> [!METHODE]
> Dans une question « montrer que », on part d'une relation du cours ou de l'énoncé et on arrive au résultat annoncé. On ne part jamais du résultat.

### Q8

> [!INDICATION]
> Dans la relation de la question Q7, quelle grandeur est la même pour tous les tuyaux ? Comment varie un quotient quand son dénominateur diminue ?

> [!INDICATION]
> Traduire le mot « aigu » en termes de fréquence.

#### Solution

À une température donnée, la célérité du son est la même dans tous les tuyaux. D'après la relation $f_0 = \dfrac{c_{\text{son}}}{4L}$, la fréquence est alors inversement proportionnelle à la longueur du tuyau : plus le tuyau est court, plus la fréquence est élevée.

Or un son est d'autant plus aigu que sa fréquence est élevée. **Les tuyaux les plus courts produisent donc les sons les plus aigus.**

Par exemple, un tuyau deux fois plus court émet un son de fréquence double.

### Q9

> [!INDICATION]
> Isoler la longueur dans la relation de la question Q7, puis faire l'application numérique en unités du système international.

#### Solution

On isole la longueur dans la relation de la question Q7.

$$\begin{aligned}
L &= \frac{c_{\text{son}}}{4 f_0} \\
&= \frac{340}{4 \times 121} \\
&\approx 0{,}702\ \text{m}
\end{aligned}$$

**Le tuyau doit mesurer environ 0,70 m : sa longueur est bien de l'ordre de 70 cm.**

> [!PIEGE]
> L'expression « de l'ordre de » ne dispense pas du calcul : on écrit la valeur obtenue, 0,702 m, avant de conclure qu'elle est proche de 70 cm.

### Q10

> [!INDICATION]
> Reporter l'expression de la célérité en fonction de la température dans la relation de la question Q7.

> [!INDICATION]
> Prendre pour la longueur la valeur arrondie de la question Q9, exprimée en mètre, et regrouper les constantes en un seul coefficient.

#### Solution

On remplace la célérité par son expression en fonction de la température dans la relation de la question Q7. La longueur du tuyau est celle de la question Q9, arrondie comme le propose l'énoncé : $L = 0{,}70\ \text{m}$.

$$\begin{aligned}
f_0 &= \frac{c_{\text{son}}}{4L} \\
&= \frac{20{,}03 \times \sqrt{T}}{4 \times 0{,}70} \\
&\approx 7{,}15 \times \sqrt{T}
\end{aligned}$$

En arrondissant le coefficient à deux chiffres significatifs, comme la longueur du tuyau, **on obtient bien $f_0 = 7{,}2 \times \sqrt{T}$**, la fréquence étant en hertz et la température en kelvin.

Remarque : avec la longueur non arrondie, 0,702 m, le coefficient vaudrait 7,13. C'est bien la valeur de 70 cm, donnée par l'énoncé, qui conduit à 7,2.

Vérification : à 15 °C, soit 288 K, la relation de l'énoncé donne une célérité de $20{,}03 \times \sqrt{288} \approx 340\ \text{m}\cdot\text{s}^{-1}$, en accord avec la donnée de la question Q9.

> [!PIEGE]
> Dans ces relations, la température est en kelvin. Avec 15 au lieu de 288, la célérité calculée tomberait à $78\ \text{m}\cdot\text{s}^{-1}$ environ, valeur absurde pour le son dans l'air.

### Q11

> [!INDICATION]
> La caractéristique de la sonde est une relation affine entre la résistance et la température : isoler la température.

#### Solution

On isole la température dans la caractéristique de la sonde, $R = 0{,}385 \times \theta + 100$.

$$\begin{aligned}
\theta &= \frac{R - 100}{0{,}385} \\
&= \frac{115 - 100}{0{,}385} \\
&\approx 39{,}0\ \text{°C}
\end{aligned}$$

**La température de l'air dans le tuyau est d'environ 39 °C.**

La caractéristique se lit ainsi : la résistance de la sonde vaut 100 Ω à 0 °C, puis elle augmente de 0,385 Ω par degré. Les 15 Ω mesurés au-dessus de 100 Ω correspondent donc à 39 °C environ.

> [!METHODE]
> Exploiter un capteur, c'est utiliser sa caractéristique dans le sens inverse : on mesure la grandeur de sortie (ici la résistance) et on en déduit la grandeur d'entrée (ici la température).

### Q12

> [!INDICATION]
> Quelle est la forme mathématique de la relation à valider si l'on prend comme variable la racine carrée de la température, et non la température elle-même ?

> [!INDICATION]
> Quelle est la représentation graphique d'une situation de proportionnalité ?

#### Solution

Si l'on prend $\sqrt{T}$ comme variable, la relation $f_0 = 7{,}2 \times \sqrt{T}$ traduit une proportionnalité : la fréquence s'obtient en multipliant cette variable par une constante, 7,2.

Le graphique de $f_0$ en fonction de $\sqrt{T}$ doit alors être une droite passant par l'origine, de coefficient directeur $7{,}2\ \text{Hz}\cdot\text{K}^{-1/2}$. **On peut donc modéliser les points expérimentaux par une fonction linéaire**, puis comparer son coefficient directeur à 7,2.

En portant directement la température en abscisse, on obtiendrait une courbe, bien plus difficile à reconnaître à l'œil qu'une droite.

> [!METHODE]
> Pour tester une loi qui n'est pas linéaire, on porte en abscisse la combinaison de la variable qui doit donner une droite : ici la racine carrée de la température.

### Q13

> [!INDICATION]
> Observer la position de la droite par rapport à la barre d'incertitude de chaque point.

#### Solution

Sur la figure 3, la droite du modèle traverse la barre d'incertitude de chacun des six points expérimentaux. Pour chaque mesure, l'écart entre la fréquence mesurée et la fréquence donnée par le modèle est donc inférieur à l'incertitude-type.

**Le modèle linéaire est compatible avec les valeurs expérimentales.**

Pour aller au bout de la validation, on peut comparer le coefficient directeur de la droite à 7,2. La droite passe près du point d'abscisse 17,2 et d'ordonnée 125 Hz ; comme elle représente une fonction linéaire, son coefficient directeur est le quotient de ces deux valeurs.

$$\begin{aligned}
a &\approx \frac{125}{17{,}2} \\
&\approx 7{,}27\ \text{Hz}\cdot\text{K}^{-1/2}
\end{aligned}$$

Cette valeur, issue d'une lecture graphique, est proche de 7,2 : l'écart est d'environ 1 %.

> [!METHODE]
> Un modèle est compatible avec des mesures quand l'écart entre chaque point et la courbe du modèle est de l'ordre de l'incertitude-type, ou plus petit. Graphiquement, la courbe traverse alors les barres d'incertitude.

### Q14

> [!INDICATION]
> L'abscisse du graphique n'est ni la température en degré Celsius ni la température en kelvin, mais la racine carrée de la température en kelvin : commencer par convertir.

> [!INDICATION]
> Le point demandé appartient à la droite du modèle : seule son abscisse est à calculer.

#### Solution

En été, la température de l'air est de 23 °C. On la convertit en kelvin.

$$\begin{aligned}
T_{\text{été}} &= 23 + 273 \\
&= 296\ \text{K}
\end{aligned}$$

L'abscisse du point est la racine carrée de cette température.

$$\begin{aligned}
\sqrt{T_{\text{été}}} &= \sqrt{296} \\
&\approx 17{,}2\ \text{K}^{1/2}
\end{aligned}$$

Sur le document-réponse, on place le point sur la droite en tirets, à l'abscisse 17,2 : il se trouve à l'intersection de cette droite et de la graduation verticale 17,2. **Son ordonnée, lue sur l'axe vertical, est voisine de 125 Hz.**

Le même calcul pour l'hiver redonne l'abscisse du point déjà placé, ce qui valide la méthode.

| Saison | Température (°C) | Température (K) | Abscisse $\sqrt{T}$ | Fréquence lue sur la droite |
|---|---|---|---|---|
| Hiver | 10 | 283 | 16,8 | environ 122 Hz |
| Été | 23 | 296 | 17,2 | environ 125 Hz |

> [!PIEGE]
> Ne pas calculer la racine carrée de 23 : on trouverait 4,8, valeur qui ne figure même pas sur l'axe des abscisses, gradué de 16,4 à 18,2. Il faut d'abord ajouter 273.

### Q15

> [!INDICATION]
> Comparer les ordonnées des points « Été » et « Hiver » sur la droite, puis relier la fréquence d'un son à sa hauteur.

#### Solution

On lit les deux fréquences sur la droite du modèle : environ 122 Hz pour le point « Hiver » et environ 125 Hz pour le point « Été ».

$$f_0(\text{été}) > f_0(\text{hiver})$$

La fréquence du son est plus élevée en été. Or un son est d'autant plus aigu que sa fréquence est élevée. **Le son est donc plus aigu en été, mais de peu : la fréquence augmente d'environ 2 %.**

La relation de la question Q10 donne le même classement : $7{,}2 \times \sqrt{296} \approx 124\ \text{Hz}$ en été, contre $7{,}2 \times \sqrt{283} \approx 121\ \text{Hz}$ en hiver. L'écart d'environ 1 Hz avec les lectures vient du coefficient directeur de la droite tracée, un peu supérieur à 7,2 ; il ne change pas la conclusion.

Explication physique : quand la température augmente, la célérité du son augmente alors que la longueur du tuyau ne change pas. D'après la relation de la question Q7, la fréquence du fondamental augmente donc, d'environ 2 % entre l'hiver et l'été.

## Partie C — Numérisation d'une mélodie

Cette partie compare deux convertisseurs analogique-numérique, puis vérifie que l'enregistrement tient sur une clé USB.

**Rappel de cours.** Numériser un signal, c'est l'échantillonner puis le quantifier. Échantillonner consiste à prélever une valeur de la tension à intervalles réguliers : la durée entre deux prélèvements est la période d'échantillonnage $T_e$, et son inverse est la fréquence d'échantillonnage $f_e$. Quantifier consiste à remplacer chaque valeur prélevée par la plus proche des valeurs que le convertisseur sait coder : avec $N$ bits, il en existe $2^N$, séparées par un pas appelé quantum.

Plus la fréquence d'échantillonnage est grande et plus le quantum est petit, plus le signal numérique ressemble au signal analogique, mais plus le fichier est volumineux.

### Q16

> [!INDICATION]
> La fréquence et la période d'échantillonnage sont inverses l'une de l'autre ; convertir les microsecondes en secondes.

#### Solution

Les deux CAN ont la même période d'échantillonnage, $T_e = 5{,}0\ \mu\text{s}$, donc la même fréquence d'échantillonnage. Une microseconde vaut $10^{-6}\ \text{s}$.

$$\begin{aligned}
f_e &= \frac{1}{T_e} \\
&= \frac{1}{5{,}0 \times 10^{-6}\ \text{s}} \\
&= 2{,}0 \times 10^{5}\ \text{Hz}
\end{aligned}$$

**La fréquence d'échantillonnage des deux CAN vaut 200 kHz.**

### Q17

> [!INDICATION]
> Identifier la plus haute fréquence présente dans les sons à numériser, puis appliquer le critère de Shannon.

#### Solution

La plus haute fréquence présente dans les sons à numériser est $f_{\text{max}} = 20\ \text{kHz}$. Le critère de Shannon impose une fréquence d'échantillonnage supérieure au double de cette valeur.

$$\begin{aligned}
2 \times f_{\text{max}} &= 2 \times 20\ \text{kHz} \\
&= 40\ \text{kHz}
\end{aligned}$$

Or la fréquence d'échantillonnage des deux CAN vaut 200 kHz, valeur supérieure à 40 kHz. **Le critère de Shannon est respecté : cette fréquence d'échantillonnage est adaptée à la numérisation des sons audibles.**

La fréquence d'échantillonnage vaut même dix fois la fréquence maximale : chaque période du son le plus aigu est décrite par dix échantillons.

> [!PIEGE]
> Le critère porte sur la plus haute fréquence du signal (20 kHz), pas sur la plus basse (20 Hz).

### Q18

> [!INDICATION]
> Que représente le quantum pour la tension numérisée ? Vaut-il mieux qu'il soit grand ou petit ?

> [!INDICATION]
> Calculer le quantum de chaque CAN avec la relation de l'énoncé, puis comparer les deux valeurs.

#### Solution

Les deux CAN ont la même fréquence d'échantillonnage et la même plage de conversion : ils ne diffèrent que par leur quantum $q$, le plus petit écart de tension que le convertisseur distingue. Plus le quantum est petit, plus le signal numérique est fidèle au signal analogique.

Pour le CAN 1 (12 bits) :

$$\begin{aligned}
q_1 &= \frac{\Delta U}{2^{N} - 1} \\
&= \frac{10}{2^{12} - 1} \\
&\approx 2{,}4 \times 10^{-3}\ \text{V}
\end{aligned}$$

Pour le CAN 2 (8 bits) :

$$\begin{aligned}
q_2 &= \frac{\Delta U}{2^{N} - 1} \\
&= \frac{10}{2^{8} - 1} \\
&\approx 3{,}9 \times 10^{-2}\ \text{V}
\end{aligned}$$

Le quantum du CAN 1 (environ 2,4 mV) est environ seize fois plus petit que celui du CAN 2 (environ 39 mV). **Le CAN 1 reproduira le signal numérique le plus fidèle au signal analogique.**

Autrement dit, le CAN 1 dispose de 4096 valeurs pour décrire les 10 V de la plage de conversion, contre 256 seulement pour le CAN 2.

> [!PIEGE]
> Dans la relation du quantum, le nombre de bits est un exposant : pour le CAN 1, le dénominateur vaut $2^{12} - 1$, soit 4095, et non $2 \times 12 - 1$, soit 23.

### Q19

> [!INDICATION]
> Appliquer la relation de la taille au CAN retenu à la question Q18, avec les deux durées exprimées en seconde.

> [!INDICATION]
> Le résultat est en bits : le convertir en octets, puis en kio, puis en Mio, avec les équivalences de l'énoncé.

#### Solution

Le CAN retenu est le CAN 1, de 12 bits. La durée d'enregistrement vaut 61 s et la période d'échantillonnage $5{,}0 \times 10^{-6}\ \text{s}$ : le convertisseur prélève environ 12 millions d'échantillons, codés chacun sur 12 bits.

$$\begin{aligned}
\text{Taille} &= \frac{N \times \Delta t}{T_e} \\
&= \frac{12 \times 61}{5{,}0 \times 10^{-6}} \\
&\approx 1{,}46 \times 10^{8}\ \text{bits}
\end{aligned}$$

On convertit en octets, en divisant par 8.

$$\begin{aligned}
\text{Taille} &= \frac{1{,}46 \times 10^{8}}{8}\ \text{octets} \\
&\approx 1{,}83 \times 10^{7}\ \text{octets}
\end{aligned}$$

On convertit en kio, en divisant par 1024.

$$\begin{aligned}
\text{Taille} &= \frac{1{,}83 \times 10^{7}}{1024}\ \text{kio} \\
&\approx 1{,}79 \times 10^{4}\ \text{kio}
\end{aligned}$$

On convertit enfin en Mio, en divisant de nouveau par 1024.

$$\begin{aligned}
\text{Taille} &= \frac{1{,}79 \times 10^{4}}{1024}\ \text{Mio} \\
&\approx 17{,}5\ \text{Mio}
\end{aligned}$$

Le fichier occupe environ 17,5 Mio, valeur inférieure aux 50 Mio disponibles. **La clé USB peut donc être utilisée pour stocker le fichier.**

> [!PIEGE]
> Deux oublis classiques. Sans la division par 8, on confond bits et octets et l'on trouve environ 140 Mio : on conclurait à tort que la clé est trop petite. Par ailleurs, 1 Mio vaut 1024 × 1024 octets, et non un million d'octets.

## Partie D — Analyse de l'alliage constituant les tuyaux

La partie suit les étapes d'une analyse : mise en solution de l'alliage par oxydoréduction (Q20 et Q21), séparation de l'étain par précipitation sélective et filtration (Q22 à Q24), puis titrage des ions plomb (II) (Q25 à Q29).

**Rappel de cours.** Un oxydant est une espèce capable de capter des électrons, un réducteur une espèce capable d'en céder ; ils forment un couple oxydant/réducteur, décrit par une demi-équation électronique. Une réaction d'oxydoréduction est favorisée entre l'oxydant du couple de potentiel standard le plus élevé et le réducteur du couple de potentiel standard le plus faible.

Un précipité est un solide qui se forme à partir d'ions en solution ; une filtration le sépare du liquide. Lors d'un titrage, l'équivalence est atteinte quand les réactifs ont été introduits dans les proportions stœchiométriques de la réaction support.

### Q20

> [!INDICATION]
> Repérer dans l'équation de l'énoncé les deux couples oxydant/réducteur : quelle espèce gagne des électrons, laquelle en cède ?

> [!INDICATION]
> Pour le couple de l'ion nitrate, équilibrer dans l'ordre : l'azote, puis l'oxygène avec des molécules d'eau, puis l'hydrogène avec des ions $\mathrm{H^+}$, enfin les charges avec des électrons.

> [!INDICATION]
> Contrôler le résultat : combinées de façon à échanger le même nombre d'électrons, les deux demi-équations doivent redonner les coefficients de l'énoncé.

#### Solution

Les deux couples mis en jeu sont $\mathrm{NO_3^-/NO}$ et $\mathrm{Sn^{4+}/Sn}$ : l'ion nitrate est réduit en monoxyde d'azote, l'étain est oxydé en ion étain (IV).

Réduction de l'ion nitrate :

$$\mathrm{NO_3^-(aq)} + 4\,\mathrm{H^+(aq)} + 3\,\mathrm{e^-} = \mathrm{NO(g)} + 2\,\mathrm{H_2O}(\ell)$$

Oxydation de l'étain :

$$\mathrm{Sn(s)} = \mathrm{Sn^{4+}(aq)} + 4\,\mathrm{e^-}$$

Vérification : on multiplie la première demi-équation par 4 et la seconde par 3, pour échanger 12 électrons de part et d'autre.

$$4\,\mathrm{NO_3^-} + 16\,\mathrm{H^+} + 12\,\mathrm{e^-} = 4\,\mathrm{NO} + 8\,\mathrm{H_2O}$$

$$3\,\mathrm{Sn} = 3\,\mathrm{Sn^{4+}} + 12\,\mathrm{e^-}$$

La somme membre à membre, après simplification des 12 électrons, redonne l'équation de l'énoncé.

> [!METHODE]
> Équilibrer une demi-équation en milieu acide : 1) l'élément commun à l'oxydant et au réducteur ; 2) l'oxygène, avec des molécules d'eau ; 3) l'hydrogène, avec des ions $\mathrm{H^+}$ ; 4) les charges, avec des électrons. On contrôle enfin les atomes et les charges de chaque côté.

### Q21

> [!INDICATION]
> Repérer sur l'échelle des potentiels standards le couple de l'ion nitrate et celui de l'ion plomb (II), puis comparer leurs positions.

> [!INDICATION]
> D'après leurs positions relatives sur l'échelle, quel oxydant peut réagir spontanément avec quel réducteur ?

#### Solution

L'échelle fournie classe les couples par potentiel standard décroissant.

| Couple oxydant/réducteur | Potentiel standard |
|---|---|
| $\mathrm{NO_3^-/NO}$ | $+0{,}96\ \text{V}$ |
| $\mathrm{Sn^{4+}/Sn^{2+}}$ | $+0{,}15\ \text{V}$ |
| $\mathrm{Sn^{4+}/Sn}$ | $+0{,}05\ \text{V}$ |
| $\mathrm{Pb^{2+}/Pb}$ | $-0{,}13\ \text{V}$ |

Le potentiel standard du couple $\mathrm{NO_3^-/NO}$ est supérieur à celui du couple $\mathrm{Pb^{2+}/Pb}$. L'ion nitrate, oxydant du couple de potentiel le plus élevé, peut donc réagir avec le plomb, réducteur du couple de potentiel le plus faible : la transformation est thermodynamiquement favorisée. **Les ions nitrate peuvent oxyder le plomb en ions $\mathrm{Pb^{2+}}$.**

L'équation de cette réaction, qui n'est pas demandée, s'obtient comme à la question Q20, avec 6 électrons échangés.

$$2\,\mathrm{NO_3^-(aq)} + 3\,\mathrm{Pb(s)} + 8\,\mathrm{H^+(aq)} \longrightarrow 2\,\mathrm{NO(g)} + 4\,\mathrm{H_2O}(\ell) + 3\,\mathrm{Pb^{2+}(aq)}$$

Le même raisonnement justifie la réaction de l'énoncé : le couple de l'ion nitrate est aussi placé au-dessus du couple $\mathrm{Sn^{4+}/Sn}$.

> [!METHODE]
> Sur une échelle de potentiels standards, l'oxydant le plus fort appartient au couple placé le plus haut, le réducteur le plus fort au couple placé le plus bas. La réaction favorisée associe un oxydant à un réducteur placé plus bas que lui : c'est la « règle du gamma ».

### Q22

> [!INDICATION]
> Un précipité est électriquement neutre : combien d'ions hydroxyde faut-il associer à un ion étain (IV), qui porte quatre charges positives ?

#### Solution

Un ion étain (IV) s'associe à quatre ions hydroxyde pour former le précipité, électriquement neutre.

$$\mathrm{Sn^{4+}(aq)} + 4\,\mathrm{HO^-(aq)} \longrightarrow \mathrm{Sn(OH)_4(s)}$$

De la même façon, la précipitation de l'hydroxyde de plomb mettrait en jeu deux ions hydroxyde par ion plomb (II).

### Q23

> [!INDICATION]
> Reporter sur un axe de pH les deux seuils de précipitation donnés par l'énoncé.

> [!INDICATION]
> Un seuil indique le début de la précipitation, pas sa fin. Que faut-il pour que la quasi-totalité des ions étain (IV) ait précipité ? Tester ensuite chaque intervalle sur toute son étendue.

#### Solution

On reporte les deux seuils sur un axe de pH.

```text
pH   0,2  0,3                              7,3
      |----|--------------------------------|---------->
Sn :  Sn4+ | Sn(OH)4 solide
Pb :  Pb2+ en solution                      | Pb(OH)2 solide
```

**L'intervalle qui convient est l'intervalle (b) : pH compris entre 2 et 5.**

- Intervalle (a) : entre pH 0,2 et pH 0,3, le précipité $\mathrm{Sn(OH)_4}$ ne se forme pas, et juste au-dessus de 0,3 la précipitation ne fait que commencer. Sur une partie de cet intervalle, la plupart des ions $\mathrm{Sn^{4+}}$ sont donc encore en solution.
- Intervalle (b) : le pH est nettement supérieur à 0,3, donc la précipitation de $\mathrm{Sn(OH)_4}$ est quasi totale ; il reste inférieur à 7,3, donc $\mathrm{Pb(OH)_2}$ ne se forme pas et les ions $\mathrm{Pb^{2+}}$ restent en solution.
- Intervalle (c) : au-dessus de pH 7,3, le précipité $\mathrm{Pb(OH)_2}$ se forme aussi ; les deux éléments ne sont plus séparés.

Le protocole du document 6 est cohérent avec ce choix : on y amène la solution à pH = 5, la borne supérieure de l'intervalle (b).

Pour comprendre le mot « quasi-totalité » : tant que le précipité est présent, le produit $[\mathrm{Sn^{4+}}] \times [\mathrm{HO^-}]^4$ garde une valeur constante, le produit de solubilité. Quand le pH augmente d'une unité, la concentration des ions hydroxyde est multipliée par 10 et celle des ions étain (IV) restants est divisée par $10^4$. Entre pH 0,3 et pH 2, elle est ainsi divisée par plusieurs millions.

> [!PIEGE]
> L'intervalle (a) est tentant, car il se termine lui aussi à pH 5. Mais il commence à pH 0,2, en dessous du seuil de 0,3 : au début de cet intervalle, aucun précipité d'étain n'existe encore.

### Q24

> [!INDICATION]
> Une filtration sépare un solide d'un liquide : où se retrouve chacun des deux ?

> [!INDICATION]
> À pH = 5, d'après la question Q23, quel élément se trouve sous forme de précipité et lequel reste en solution ?

#### Solution

Légendes du schéma, de haut en bas :

| Flèche | Élément désigné | Nom du matériel |
|---|---|---|
| 1 | tige verticale qui porte le montage | potence (support) |
| 2 | flanc du cône, où repose le filtre qui retient le solide | papier-filtre |
| 3 | tige de l'entonnoir, sous le cône | entonnoir |
| 4 | récipient placé sous l'entonnoir | bécher |

Cases à cocher :

- **résidu** (solide retenu par le papier-filtre) : il contient majoritairement l'hydroxyde d'étain $\mathrm{Sn(OH)_4}$ ;
- **filtrat** (liquide recueilli dans le bécher) : il contient majoritairement les ions $\mathrm{Pb^{2+}}$.

À pH = 5, les ions $\mathrm{Sn^{4+}}$ ont précipité (pH supérieur à 0,3), alors que les ions $\mathrm{Pb^{2+}}$ restent en solution (pH inférieur à 7,3). C'est pourquoi le protocole demande de conserver le filtrat pour le dosage.

Dans une filtration par gravité, le liquide traverse le papier-filtre sous l'effet de son propre poids, sans aspiration.

> [!PIEGE]
> Ne pas inverser les deux mots : le résidu est le solide qui reste sur le filtre, le filtrat est le liquide qui l'a traversé.

### Q25

> [!INDICATION]
> Repérer les groupes d'atomes caractéristiques de la molécule : ceux qui contiennent à la fois une liaison C=O et un groupe O−H, puis l'environnement des atomes d'azote.

#### Solution

La molécule d'EDTA comporte quatre groupes carboxyle $\mathrm{-COOH}$ : c'est la fonction **acide carboxylique**. Elle comporte aussi deux atomes d'azote, liés chacun à trois atomes de carbone : c'est la fonction **amine** (amine tertiaire).

Les quatre groupes carboxyle expliquent le terme « tétra-acide » et la formule simplifiée $\mathrm{H_4Y}$ du document 8.

> [!PIEGE]
> Ne pas répondre « amide » : dans un amide, l'atome d'azote est lié directement à l'atome de carbone d'un groupe C=O. Ici, chaque atome d'azote n'est lié qu'à des groupes $\mathrm{CH_2}$.

### Q26

> [!INDICATION]
> Rappeler la définition de l'équivalence d'un titrage, puis lire les nombres stœchiométriques de l'équation du document 8.

#### Solution

À l'équivalence, les réactifs ont été introduits dans les proportions stœchiométriques de l'équation support du titrage (document 8).

$$\mathrm{Pb^{2+}(aq)} + \mathrm{H_2Y^{2-}(aq)} \longrightarrow \mathrm{PbY^{2-}(aq)} + 2\,\mathrm{H^+(aq)}$$

Une mole d'ions $\mathrm{Pb^{2+}}$ réagit avec une mole d'ions $\mathrm{H_2Y^{2-}}$ : la quantité de matière d'ions plomb (II) titrée est égale à la quantité de matière d'EDTA versée à l'équivalence. Or la solution titrante a pour concentration $C_2$ (document 7) et le volume versé à l'équivalence est $V_E$.

$$\boxed{n_1 = C_2 \times V_E}$$

L'équivalence est repérée par le changement de couleur de l'orange de xylénol : cet indicateur change de teinte quand il n'y a plus d'ions plomb (II) libres dans la solution.

> [!METHODE]
> Pour une réaction de titrage $a\,\mathrm{A} + b\,\mathrm{B} \longrightarrow \text{produits}$, la relation à l'équivalence s'écrit $\dfrac{n(\mathrm{A})}{a} = \dfrac{n(\mathrm{B})}{b}$, avec la quantité de A titrée et la quantité de B versée à l'équivalence. Ici, les deux nombres stœchiométriques valent 1.

### Q27

> [!INDICATION]
> Application numérique directe de la relation précédente, le volume équivalent étant exprimé en litre.

#### Solution

On exprime le volume équivalent en litre : $V_E = 11{,}3 \times 10^{-3}\ \text{L}$.

$$\begin{aligned}
n_1 &= C_2 \times V_E \\
&= 6{,}00 \times 10^{-3} \times 11{,}3 \times 10^{-3} \\
&= 6{,}78 \times 10^{-5}\ \text{mol}
\end{aligned}$$

**La prise d'essai contient $6{,}78 \times 10^{-5}\ \text{mol}$ d'ions plomb (II).**

### Q28

> [!INDICATION]
> Le titrage ne porte que sur une partie de la solution S. Par quel facteur passe-t-on du volume titré au volume total ?

> [!INDICATION]
> Passer ensuite de la quantité de matière à la masse, grâce à la masse molaire du plomb.

#### Solution

Le volume titré, 40,0 mL, représente le dixième du volume de la solution S, 400 mL. La solution S contient donc dix fois plus d'ions plomb (II) que la prise d'essai, et cette quantité est égale à la quantité de plomb de l'échantillon d'alliage.

$$\begin{aligned}
n(\mathrm{Pb}) &= n_1 \times \frac{V_0}{V_1} \\
&= 6{,}78 \times 10^{-5} \times \frac{400}{40{,}0} \\
&= 6{,}78 \times 10^{-4}\ \text{mol}
\end{aligned}$$

On en déduit la masse de plomb.

$$\begin{aligned}
m(\mathrm{Pb}) &= n(\mathrm{Pb}) \times M(\mathrm{Pb}) \\
&= 6{,}78 \times 10^{-4} \times 207{,}2 \\
&\approx 0{,}140\ \text{g}
\end{aligned}$$

**La masse de plomb présente dans l'alliage vaut bien 140 mg.**

Variante : on peut d'abord calculer la concentration des ions plomb (II) dans la solution S, quotient de la quantité titrée par le volume titré, puis la multiplier par le volume total de 400 mL. Le résultat est le même.

> [!PIEGE]
> Oublier le facteur 10 entre la prise d'essai et la solution S donne 14 mg de plomb, soit moins de 5 % de l'alliage : un résultat dix fois trop faible.

### Q29

> [!INDICATION]
> Un pourcentage en masse est le quotient de deux masses exprimées dans la même unité. Comparer ensuite le résultat à la limite donnée au début de la partie D.

#### Solution

Le pourcentage en masse de plomb est le quotient de la masse de plomb par la masse de l'échantillon d'alliage, 0,300 g.

$$\begin{aligned}
w(\mathrm{Pb}) &= \frac{m(\mathrm{Pb})}{m_{\text{alliage}}} \\
&= \frac{0{,}140}{0{,}300} \\
&\approx 0{,}467
\end{aligned}$$

Le tuyau contient environ 46,7 % de plomb en masse ; le reste, environ 53,3 %, est de l'étain. Cette valeur est inférieure à la limite de 50 % : **l'alliage convient à la fabrication de tuyaux d'orgue.**

## Bilan

**Méthodes à retenir**

- **Mesurer une période** sur le plus grand nombre possible de motifs, puis passer à la fréquence par $f = \dfrac{1}{T}$, la période étant en seconde (Q3, Q4).
- **Exploiter une relation fournie** : repérer la grandeur cherchée, l'isoler, convertir les données dans les bonnes unités, puis calculer (Q6 à Q11, Q16 à Q19).
- **Valider un modèle** : choisir l'abscisse qui doit donner une droite, puis regarder si la droite traverse les barres d'incertitude (Q12, Q13).
- **Numériser un signal** : le critère de Shannon fixe la fréquence d'échantillonnage, le nombre de bits fixe le quantum, et la taille du fichier est le produit du nombre d'échantillons par le nombre de bits (Q16 à Q19).
- **Prévoir une réaction d'oxydoréduction** : écrire les demi-équations en milieu acide, puis comparer les potentiels standards des deux couples (Q20, Q21).
- **Séparer deux ions par précipitation sélective** : placer les seuils de pH sur un axe, puis choisir un domaine où un seul précipité existe, loin du premier seuil (Q22 à Q24).
- **Exploiter un titrage** : écrire la relation à l'équivalence, passer de la prise d'essai à la solution entière, puis à la masse et au pourcentage (Q26 à Q29).

**Prérequis à revoir** : la relation entre longueur d'onde, célérité et fréquence ; les conversions d'unités (milliseconde, microseconde, millilitre, degré Celsius et kelvin, bit, octet, kio et Mio) ; la proportionnalité et sa représentation graphique ; les groupes caractéristiques en chimie organique ; les relations $n = C \times V$ et $m = n \times M$.

**Questions classiques transposables** : la mesure d'une période sur un enregistrement (Q3), la fréquence du fondamental d'un tuyau sonore (Q7 à Q9), l'exploitation de la caractéristique d'un capteur (Q11), la compatibilité d'un modèle avec des mesures (Q13), le choix d'un CAN et la taille d'un fichier (Q17 à Q19), l'écriture de demi-équations (Q20), le choix d'un domaine de pH (Q23), le titrage d'une prise d'essai (Q26 à Q29).

**Valeurs repères du sujet** : période du diapason 2,33 ms et fréquence 429 Hz ; tuyau de 0,70 m pour 121 Hz ; 39 °C pour 115 Ω ; abscisse 17,2 pour l'été ; fréquence d'échantillonnage de 200 kHz ; quanta de 2,4 mV et 39 mV ; fichier de 17,5 Mio ; $6{,}78 \times 10^{-5}\ \text{mol}$ d'ions plomb (II) dans la prise d'essai ; 140 mg de plomb, soit 46,7 % de l'alliage.
