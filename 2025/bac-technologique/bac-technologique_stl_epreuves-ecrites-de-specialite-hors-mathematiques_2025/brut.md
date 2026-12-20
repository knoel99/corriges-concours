# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2025/bac-technologique/bac-technologique_stl_epreuves-ecrites-de-specialite-hors-mathematiques_2025/brut.md) |

## Présentation du sujet

Épreuve de spécialité **Sciences physiques et chimiques en laboratoire** du baccalauréat technologique STL, session 2025 (sujet 25-TLSPCLME1 du 18 juin 2025, durée 3 heures, calculatrice autorisée). Le sujet, intitulé « Étude d'un orgue ancien », compte **29 questions** réparties en **quatre parties indépendantes** :

- **Partie A — Accordage de l'orgue** (Q1 à Q5, 4 points) : propagation du son, son pur et son complexe, mesure d'une période, réglage d'un tuyau à anches ;
- **Partie B — Mesure et effet de la température sur le son de l'orgue** (Q6 à Q15, 6 points) : onde stationnaire dans un tuyau à bouche, célérité du son, sonde Pt100, modélisation linéaire et incertitudes ;
- **Partie C — Numérisation d'une mélodie** (Q16 à Q19, 4 points) : fréquence d'échantillonnage, critère de Shannon, quantum d'un CAN, taille d'un fichier audio ;
- **Partie D — Analyse de l'alliage constituant les tuyaux** (Q20 à Q29, 6 points) : oxydoréduction, précipitation sélective, filtration, titrage des ions plomb (II) par l'EDTA.

Les questions Q14 et Q24 se traitent sur le document-réponse à rendre avec la copie. Les réponses appuyées sur une figure (enregistrements du document 1, figure 3, document-réponse) reposent sur une lecture graphique : la valeur lue est donnée avec la méthode de lecture.

## Partie A — Accordage de l'orgue

### Q1

#### Solution

Le son est une onde mécanique : il ne peut se propager que dans un **milieu matériel** (gaz, liquide ou solide). Ici, ce milieu est l'air ; dans le vide, le son ne se propage pas.

### Q2

#### Solution

Le signal de la figure 1 est périodique, puisque le même motif se répète régulièrement, mais il n'est pas sinusoïdal : chaque motif comporte plusieurs pics de hauteurs différentes. Or un son périodique non sinusoïdal est un **son complexe** : son spectre contient un fondamental et des harmoniques.

À l'inverse, le signal du diapason (figure 2) est une sinusoïde : c'est un son pur.

### Q3

#### Solution

Pour que l'incertitude soit la plus petite possible, on ne mesure pas une seule période : on mesure la durée $\Delta t$ du plus grand nombre possible de périodes entières, puis on divise par ce nombre. L'erreur de lecture sur $\Delta t$ reste à peu près la même quelle que soit la durée lue. Quand on divise $\Delta t$ par le nombre de périodes pour obtenir $T$, on divise donc aussi cette erreur par ce nombre : c'est l'incertitude sur la période qui diminue.

Sur la figure 2, l'enregistrement de 24 ms contient 10 périodes entières. Entre le premier maximum et le onzième, on lit $\Delta t = 23{,}3\ \text{ms}$.

$$\begin{aligned}
T &= \frac{\Delta t}{10} \\
&= \frac{23{,}3\ \text{ms}}{10} \\
&= 2{,}33\ \text{ms}
\end{aligned}$$

**La période de la note du diapason vaut bien 2,33 ms.**

### Q4

#### Solution

La fréquence est l'inverse de la période, exprimée en seconde.

$$\begin{aligned}
f &= \frac{1}{T} \\
&= \frac{1}{2{,}33 \times 10^{-3}\ \text{s}} \\
&\approx 429\ \text{Hz}
\end{aligned}$$

La fréquence de référence la plus proche dans le tableau est 430 Hz. **Le diapason du document 1 est le diapason n° 4, qui correspond à l'année 1829.**

### Q5

#### Solution

Le tuyau émet une note de fréquence 417 Hz, inférieure à celle du diapason (430 Hz) : la note de l'orgue est trop grave. Il faut donc rendre le son plus aigu, c'est-à-dire augmenter sa fréquence.

D'après le document 2, **il faut enfoncer la rasette** : la longueur de la languette diminue et le son devient plus aigu. On l'enfonce progressivement, jusqu'à ce que la fréquence de la note atteigne celle du diapason.

## Partie B — Mesure et effet de la température sur le son de l'orgue

### Q6

#### Solution

Le mode fondamental correspond à $n = 0$ dans la relation donnée.

$$\begin{aligned}
\lambda_0 &= \frac{4L}{2 \times 0 + 1} \\
&= 4L
\end{aligned}$$

**La longueur d'onde du mode fondamental vaut $\lambda_0 = 4L$.**

### Q7

#### Solution

Pour une onde périodique, la longueur d'onde, la célérité et la fréquence sont liées par $\lambda = \dfrac{c}{f}$. Pour le mode fondamental du tuyau, avec $\lambda_0 = 4L$ :

$$\begin{aligned}
f_0 &= \frac{c_{\text{son}}}{\lambda_0} \\
&= \frac{c_{\text{son}}}{4L}
\end{aligned}$$

**On retrouve bien la relation demandée.**

### Q8

#### Solution

À une température donnée, la célérité du son est la même dans tous les tuyaux. D'après la relation $f_0 = \dfrac{c_{\text{son}}}{4L}$, la fréquence est alors inversement proportionnelle à la longueur du tuyau : plus le tuyau est court, plus la fréquence est élevée.

Or un son est d'autant plus aigu que sa fréquence est élevée. **Les tuyaux les plus courts produisent donc les sons les plus aigus.**

### Q9

#### Solution

On isole la longueur dans la relation de la question Q7.

$$\begin{aligned}
L &= \frac{c_{\text{son}}}{4 f_0} \\
&= \frac{340}{4 \times 121} \\
&\approx 0{,}702\ \text{m}
\end{aligned}$$

**Le tuyau doit mesurer environ 0,70 m : sa longueur est bien de l'ordre de 70 cm.**

### Q10

#### Solution

On remplace la célérité par son expression en fonction de la température dans la relation de la question Q7, avec $L = 0{,}70\ \text{m}$.

$$\begin{aligned}
f_0 &= \frac{c_{\text{son}}}{4L} \\
&= \frac{20{,}03 \times \sqrt{T}}{4 \times 0{,}70} \\
&\approx 7{,}15 \times \sqrt{T}
\end{aligned}$$

En arrondissant le coefficient à deux chiffres significatifs, comme la longueur du tuyau, **on obtient bien $f_0 = 7{,}2 \times \sqrt{T}$**, la fréquence étant en hertz et la température en kelvin.

### Q11

#### Solution

On isole la température dans la caractéristique de la sonde, $R = 0{,}385 \times \theta + 100$.

$$\begin{aligned}
\theta &= \frac{R - 100}{0{,}385} \\
&= \frac{115 - 100}{0{,}385} \\
&\approx 39{,}0\ \text{°C}
\end{aligned}$$

**La température de l'air dans le tuyau est d'environ 39 °C.**

### Q12

#### Solution

Si l'on prend $\sqrt{T}$ comme variable, la relation $f_0 = 7{,}2 \times \sqrt{T}$ traduit une proportionnalité : la fréquence s'obtient en multipliant cette variable par une constante, 7,2.

Le graphique de $f_0$ en fonction de $\sqrt{T}$ doit alors être une droite passant par l'origine, de coefficient directeur $7{,}2\ \text{Hz}\cdot\text{K}^{-1/2}$. **On peut donc modéliser les points expérimentaux par une fonction linéaire**, puis comparer son coefficient directeur à 7,2.

### Q13

#### Solution

Sur la figure 3, la droite du modèle traverse la barre d'incertitude de chacun des six points expérimentaux. Pour chaque mesure, l'écart entre la fréquence mesurée et la fréquence donnée par le modèle est donc inférieur à l'incertitude-type.

**Le modèle linéaire est compatible avec les valeurs expérimentales.**

### Q14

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

Le même calcul pour l'hiver (10 °C, soit 283 K) donne $\sqrt{283} \approx 16{,}8\ \text{K}^{1/2}$ : c'est bien l'abscisse du point « Hiver » déjà placé.

### Q15

#### Solution

On lit les deux fréquences sur la droite du modèle : environ 122 Hz pour le point « Hiver » et environ 125 Hz pour le point « Été ».

$$f_0(\text{été}) > f_0(\text{hiver})$$

La fréquence du son est plus élevée en été. Or un son est d'autant plus aigu que sa fréquence est élevée. **Le son est donc plus aigu en été, mais de peu : la fréquence augmente d'environ 2 %.**

La relation de la question Q10 donne le même classement : $7{,}2 \times \sqrt{296} \approx 124\ \text{Hz}$ en été, contre $7{,}2 \times \sqrt{283} \approx 121\ \text{Hz}$ en hiver. L'écart d'environ 1 Hz avec les lectures vient du coefficient directeur de la droite tracée, un peu supérieur à 7,2.

## Partie C — Numérisation d'une mélodie

### Q16

#### Solution

Les deux CAN ont la même période d'échantillonnage, $T_e = 5{,}0\ \mu\text{s}$, donc la même fréquence d'échantillonnage.

$$\begin{aligned}
f_e &= \frac{1}{T_e} \\
&= \frac{1}{5{,}0 \times 10^{-6}\ \text{s}} \\
&= 2{,}0 \times 10^{5}\ \text{Hz}
\end{aligned}$$

**La fréquence d'échantillonnage des deux CAN vaut 200 kHz.**

### Q17

#### Solution

La plus haute fréquence présente dans les sons à numériser est $f_{\text{max}} = 20\ \text{kHz}$. Le critère de Shannon impose une fréquence d'échantillonnage supérieure au double de cette valeur.

$$\begin{aligned}
2 \times f_{\text{max}} &= 2 \times 20\ \text{kHz} \\
&= 40\ \text{kHz}
\end{aligned}$$

Or la fréquence d'échantillonnage des deux CAN vaut 200 kHz, valeur supérieure à 40 kHz. **Le critère de Shannon est respecté : cette fréquence d'échantillonnage est adaptée à la numérisation des sons audibles.**

### Q18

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

### Q19

#### Solution

Le CAN retenu est le CAN 1, de 12 bits. La durée d'enregistrement vaut 61 s et la période d'échantillonnage $5{,}0 \times 10^{-6}\ \text{s}$.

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

On convertit enfin en Mio, en divisant deux fois par 1024.

$$\begin{aligned}
\text{Taille} &= \frac{1{,}83 \times 10^{7}}{1024 \times 1024}\ \text{Mio} \\
&\approx 17{,}5\ \text{Mio}
\end{aligned}$$

Le fichier occupe environ 17,5 Mio, valeur inférieure aux 50 Mio disponibles. **La clé USB peut donc être utilisée pour stocker le fichier.**

## Partie D — Analyse de l'alliage constituant les tuyaux

### Q20

#### Solution

Réduction de l'ion nitrate (couple $\mathrm{NO_3^-/NO}$) :

$$\mathrm{NO_3^-(aq)} + 4\,\mathrm{H^+(aq)} + 3\,\mathrm{e^-} = \mathrm{NO(g)} + 2\,\mathrm{H_2O}(\ell)$$

Oxydation de l'étain (couple $\mathrm{Sn^{4+}/Sn}$) :

$$\mathrm{Sn(s)} = \mathrm{Sn^{4+}(aq)} + 4\,\mathrm{e^-}$$

En multipliant la première demi-équation par 4 et la seconde par 3, on échange 12 électrons de part et d'autre ; leur somme redonne l'équation de l'énoncé.

### Q21

#### Solution

L'échelle des potentiels standards donne les valeurs suivantes.

$$\begin{aligned}
E^\circ(\mathrm{NO_3^-/NO}) &= +0{,}96\ \text{V} \\
E^\circ(\mathrm{Pb^{2+}/Pb}) &= -0{,}13\ \text{V}
\end{aligned}$$

Le potentiel standard du couple $\mathrm{NO_3^-/NO}$ est supérieur à celui du couple $\mathrm{Pb^{2+}/Pb}$. L'ion nitrate, oxydant du couple de potentiel le plus élevé, peut donc réagir avec le plomb, réducteur du couple de potentiel le plus faible : la transformation est thermodynamiquement favorisée. **Les ions nitrate peuvent oxyder le plomb en ions $\mathrm{Pb^{2+}}$.**

L'équation de cette réaction s'écrit :

$$2\,\mathrm{NO_3^-(aq)} + 3\,\mathrm{Pb(s)} + 8\,\mathrm{H^+(aq)} \longrightarrow 2\,\mathrm{NO(g)} + 4\,\mathrm{H_2O}(\ell) + 3\,\mathrm{Pb^{2+}(aq)}$$

### Q22

#### Solution

Un ion étain (IV) s'associe à quatre ions hydroxyde pour former le précipité, électriquement neutre.

$$\mathrm{Sn^{4+}(aq)} + 4\,\mathrm{HO^-(aq)} \longrightarrow \mathrm{Sn(OH)_4(s)}$$

### Q23

#### Solution

**L'intervalle qui convient est l'intervalle (b) : pH compris entre 2 et 5.**

- Intervalle (a) : entre pH 0,2 et pH 0,3, le précipité $\mathrm{Sn(OH)_4}$ ne se forme pas, et juste au-dessus de 0,3 la précipitation ne fait que commencer. Sur une partie de cet intervalle, la plupart des ions $\mathrm{Sn^{4+}}$ sont donc encore en solution.
- Intervalle (b) : le pH est nettement supérieur à 0,3, donc la précipitation de $\mathrm{Sn(OH)_4}$ est quasi totale ; il reste inférieur à 7,3, donc $\mathrm{Pb(OH)_2}$ ne se forme pas et les ions $\mathrm{Pb^{2+}}$ restent en solution.
- Intervalle (c) : au-dessus de pH 7,3, le précipité $\mathrm{Pb(OH)_2}$ se forme aussi ; les deux éléments ne sont plus séparés.

### Q24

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

À pH = 5, les ions $\mathrm{Sn^{4+}}$ ont précipité (pH supérieur à 0,3), alors que les ions $\mathrm{Pb^{2+}}$ restent en solution (pH inférieur à 7,3).

### Q25

#### Solution

La molécule d'EDTA comporte quatre groupes carboxyle $\mathrm{-COOH}$ : c'est la fonction **acide carboxylique**. Elle comporte aussi deux atomes d'azote, liés chacun à trois atomes de carbone : c'est la fonction **amine** (amine tertiaire).

### Q26

#### Solution

À l'équivalence, les réactifs ont été introduits dans les proportions stœchiométriques de l'équation support du titrage (document 8).

$$\mathrm{Pb^{2+}(aq)} + \mathrm{H_2Y^{2-}(aq)} \longrightarrow \mathrm{PbY^{2-}(aq)} + 2\,\mathrm{H^+(aq)}$$

Une mole d'ions $\mathrm{Pb^{2+}}$ réagit avec une mole d'ions $\mathrm{H_2Y^{2-}}$ : la quantité de matière d'ions plomb (II) titrée est égale à la quantité de matière d'EDTA versée à l'équivalence. Or la solution titrante a pour concentration $C_2$ (document 7) et le volume versé à l'équivalence est $V_E$.

$$\boxed{n_1 = C_2 \times V_E}$$

### Q27

#### Solution

On exprime le volume équivalent en litre : $V_E = 11{,}3 \times 10^{-3}\ \text{L}$.

$$\begin{aligned}
n_1 &= C_2 \times V_E \\
&= 6{,}00 \times 10^{-3} \times 11{,}3 \times 10^{-3} \\
&= 6{,}78 \times 10^{-5}\ \text{mol}
\end{aligned}$$

**La prise d'essai contient $6{,}78 \times 10^{-5}\ \text{mol}$ d'ions plomb (II).**

### Q28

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

### Q29

#### Solution

Le pourcentage en masse de plomb est le quotient de la masse de plomb par la masse de l'échantillon d'alliage, 0,300 g.

$$\begin{aligned}
w(\mathrm{Pb}) &= \frac{m(\mathrm{Pb})}{m_{\text{alliage}}} \\
&= \frac{0{,}140}{0{,}300} \\
&\approx 0{,}467
\end{aligned}$$

Le tuyau contient environ 46,7 % de plomb en masse. Cette valeur est inférieure à la limite de 50 % : **l'alliage convient à la fabrication de tuyaux d'orgue.**

## Bilan

**Partie A**

- Le son a besoin d'un milieu matériel pour se propager.
- Le signal de l'orgue, périodique mais non sinusoïdal, est un son complexe.
- Dix périodes en 23,3 ms donnent une période de 2,33 ms, soit une fréquence d'environ 429 Hz : c'est le diapason n° 4 (430 Hz, année 1829).
- La note de l'orgue (417 Hz) est trop grave : il faut enfoncer la rasette.

**Partie B**

- $\lambda_0 = 4L$ et $f_0 = \dfrac{c_{\text{son}}}{4L}$ : les tuyaux les plus courts sont les plus aigus.
- Un tuyau d'environ 0,70 m émet 121 Hz à 15 °C ; sa fréquence suit la relation $f_0 = 7{,}2 \times \sqrt{T}$.
- La sonde Pt100 indique environ 39 °C.
- La droite du modèle traverse toutes les barres d'incertitude : le modèle linéaire est compatible avec les mesures.
- Le point « Été » se place à l'abscisse 17,2, vers 125 Hz, contre 122 Hz environ en hiver : le son est plus aigu en été.

**Partie C**

- La fréquence d'échantillonnage vaut 200 kHz, valeur supérieure à 40 kHz : le critère de Shannon est respecté.
- Le quantum vaut environ 2,4 mV pour le CAN 1 contre 39 mV pour le CAN 2 : on retient le CAN 1.
- Le fichier de 61 s occupe environ 17,5 Mio, moins que les 50 Mio disponibles.

**Partie D**

- Les demi-équations sont celles des couples $\mathrm{NO_3^-/NO}$ et $\mathrm{Sn^{4+}/Sn}$.
- Les ions nitrate oxydent aussi le plomb, car leur couple a le potentiel standard le plus élevé.
- L'hydroxyde d'étain précipite seul pour un pH compris entre 2 et 5, intervalle (b) : le résidu contient $\mathrm{Sn(OH)_4}$ et le filtrat les ions $\mathrm{Pb^{2+}}$.
- L'EDTA porte les fonctions acide carboxylique et amine.
- Le titrage donne $n_1 = 6{,}78 \times 10^{-5}\ \text{mol}$ dans la prise d'essai, soit 140 mg de plomb dans 0,300 g d'alliage : 46,7 % en masse, moins de 50 %, l'alliage convient.
