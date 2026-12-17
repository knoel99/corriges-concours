# Bac technologique STI2D — 2023-SIN - Ecojoko 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3de9f809e03a3baccb2d777c541358533c714729#diff-b676edbc15e5499c5f1a96c391b6b7c724c04f866d39f196b83ca197a87ba14b) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable comporte une heure de préparation et vingt minutes d’interrogation, dont dix pour présenter les conclusions. Les neuf questions étudient Ecojoko, une solution qui aide les occupants d’un logement à repérer et à réduire leurs consommations électriques inutiles. Les enseignements communs abordent le bilan énergétique, les exigences du système et le choix de matériau. La partie spécifique SIN suit une mesure de courant jusqu’à son exploitation pour estimer la consommation de deux appareils.

## Partie relative aux enseignements communs

### Q1

#### Solution

L’énergie journalière inutile d’une catégorie est le produit du nombre d’appareils $n$ par la puissance moyenne $P$ et la durée journalière $t$ d’un appareil.

$$
E_{\mathrm{jour}}=\sum_k n_k P_k t_k
$$

| Équipements du DTR1 | Calcul journalier | Énergie journalière (Wh) |
| --- | --- | ---: |
| Box Internet | $1\times30\times22$ | 660 |
| Horloges numériques | $3\times3\times24$ | 216 |
| Chargeurs | $3\times0{,}3\times22$ | 19,8 |
| Divers appareils en veille | $8\times2\times22$ | 352 |

La somme vaut $1\,247{,}8\ \mathrm{Wh}$ par jour. En multipliant par 365 et en convertissant en kilowattheures, on obtient

$$
E_{\mathrm{an}}=\frac{365\times1\,247{,}8}{1\,000}\ \mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{an}}\approx455\ \mathrm{kWh}}
$$

### Q2

#### Solution

Avec $N$ résidences et la valeur imposée $E_{\mathrm{inutile}}$ par résidence, l’énergie totale annuelle est

$$
E_{\mathrm{total}}=N E_{\mathrm{inutile}}
$$

Comme un gigawattheure vaut un million de kilowattheures,

$$
E_{\mathrm{total}}=\frac{29\,201\,704\times450}{10^6}\ \mathrm{GWh}
$$

$$
\boxed{E_{\mathrm{total}}\approx13\,141\ \mathrm{GWh}}
$$

Le DTR2 donne une production mensuelle moyenne $E_{\mathrm{mois}}$ de $500\,000\ \mathrm{MWh}$ pour un réacteur de $900\ \mathrm{MW_e}$. Sur douze mois, on obtient

$$
E_{\mathrm{r}}=12E_{\mathrm{mois}}
$$

$$
E_{\mathrm{r}}=\frac{12\times500\,000}{1\,000}\ \mathrm{GWh}
$$

$$
E_{\mathrm{r}}=6\,000\ \mathrm{GWh}
$$

$$
N_{\mathrm{eq}}=\frac{E_{\mathrm{total}}}{E_{\mathrm{r}}}
$$

$$
\boxed{N_{\mathrm{eq}}\approx2{,}19}
$$

Cette énergie représente **la production annuelle d’environ 2,2 réacteurs**. Il faudrait **trois réacteurs entiers** pour la couvrir avec les productions annuelles du DTR2.

### Q3

#### Solution

| Exigence du DTR3 | Bloc et rôle dans le DTR4 |
| --- | --- |
| **1.1.1** — Acquérir la puissance absorbée à l’entrée du logement | Le **Capteur Ecojoko** acquiert la tension $u(t)$ et l’intensité $i(t)$ au niveau du disjoncteur principal. Le **Module communicant Ecojoko** transmet les deux mesures à l’assistant. Le bloc **Intelligence Artificielle Ecojoko** calcule ensuite $P(t)$ et la renvoie via le serveur. |
| **1.4.1** — Acquérir et afficher la température de la pièce | L’**Assistant Ecojoko** reçoit la grandeur $T^\circ$ issue de l’intérieur du logement et l’affiche à l’utilisateur. |
| **1.4.2** — Acquérir et afficher l’hygrométrie de la pièce | L’**Assistant Ecojoko** reçoit le taux $H\%$ issu de l’intérieur du logement et l’affiche à l’utilisateur. |

### Q4

#### Solution

La colonne « Énergie totale consommée » donne $5{,}9\ \mathrm{MJ}$ pour le polypropylène et $7{,}6\ \mathrm{MJ}$ pour l’ABS. **Le polypropylène (PP)** est donc le matériau à retenir pour cet objectif.

## Partie relative à l'enseignement spécifique

### Q5

#### Solution

Le signal de la figure 6 porte le **flux d’information $i(t)$ du Module communicant Ecojoko vers l’Assistant Ecojoko** dans le diagramme du DTR4.

Par intervalle d’un bit, la sinusoïde montre trois oscillations pour le bit `0` à 28,8 kHz et une seule pour le bit `1` à 9,6 kHz. On retire à chaque octet le bit de début et le bit de fin. Les données arrivent de $b_0$ à $b_7$ et s’écrivent usuellement de $b_7$ à $b_0$.

| Octet | Début | Données reçues de $b_0$ à $b_7$ | Fin | Écriture binaire de $b_7$ à $b_0$ | Hexadécimal |
| --- | --- | --- | --- | --- | --- |
| Poids fort | `0` | `10000100` | `1` | `00100001` | **`0x21`** |
| Poids faible | `0` | `00011111` | `1` | `11111000` | **`0xF8`** |

La valeur numérique du mot `0x21F8` s’obtient en multipliant l’octet de poids fort par 256 et en ajoutant l’octet de poids faible.

$$
i(t)=(33\times256+248)\ \mathrm{mA}
$$

$$
\boxed{i(t)=8\,696\ \mathrm{mA}}
$$

### Q6

#### Solution

| Champ du DTR6 | Code et adresse dans la figure 7 | Octets de la valeur en hexadécimal | Chaîne ASCII | Valeur |
| --- | --- | --- | --- | --- |
| Courant | `0x08` en `0x0049` | `30 38 36 39 36` | `08696` | $8\,696\ \mathrm{mA}$ |
| Tension | `0x09` en `0x004F` | `32 33 30` | `230` | $230\ \mathrm{V}$ |

Après conversion du courant en ampères, la puissance instantanée vaut

$$
p(t)=u(t)i(t)
$$

$$
p(t)=230\times8{,}696\ \mathrm{W}
$$

$$
\boxed{p(t)\approx2{,}00\ \mathrm{kW}}
$$

### Q7

#### Solution

Sur la figure 8, les plateaux du four atteignent **$2\,000\ \mathrm{W}$**. En fonctionnement, le frigo atteint **environ $380\ \mathrm{W}$** au démarrage et descend à **environ $300\ \mathrm{W}$** avant l’arrêt. Un démarrage du frigo, vers $7\,000\ \mathrm{s}$, coïncide avec le premier plateau du four.

$$
P_{\mathrm{tot,max}}=P_{\mathrm{four,max}}+P_{\mathrm{frigo,max}}
$$

$$
\boxed{P_{\mathrm{tot,max}}\approx2\,380\ \mathrm{W}}
$$

### Q8

#### Solution

Le premier test, $P>2\,100\ \mathrm{W}$, isole le fonctionnement simultané. À lui seul, le four appelle $2\,000\ \mathrm{W}$ et le frigo au plus environ $380\ \mathrm{W}$. Le second test, $P>1\,500\ \mathrm{W}$, une fois le premier écarté, identifie **le four seul**. Dans le rectangle en gras, on renseigne **$P_{\mathrm{four}}\gets2\,000\ \mathrm{W}$** et **$P_{\mathrm{frigo}}\gets0\ \mathrm{W}$**.

Lorsque les deux premiers tests échouent, il reste à distinguer le frigo seul des deux appareils arrêtés. Le losange en gras peut être complété par **$P>100\ \mathrm{W}$**, car le frigo en fonctionnement absorbe au moins environ $300\ \mathrm{W}$ et les deux appareils arrêtés totalisent $0\ \mathrm{W}$. Chaque branche est suivie de l’ajout à chaque compteur d’énergie de la puissance attribuée à l’appareil multipliée par $10\ \mathrm{s}$.

### Q9

#### Solution

Le logement type du DTR1 présente environ $455\ \mathrm{kWh}$ de consommation évitable par an. Ecojoko aide à repérer les veilles et les fonctionnements inutiles en affichant la puissance du logement et en estimant la consommation par appareil. Le suivi des économies financières et les pistes proposées aux occupants (exigence 1.3 du DTR3) les aident à agir, par exemple en débranchant des chargeurs inutilisés. La baisse de la consommation réduit la facture et le besoin de production électrique. La température et l’hygrométrie affichées (exigence 1.4) donnent aussi des repères pour adapter le chauffage au confort recherché.

Le choix du polypropylène réduit aussi l’énergie consommée sur le cycle de vie de la coque, conformément à l’objectif d’impact environnemental de l’exigence 1.7. **Le bénéfice énergétique net dépend des économies réellement réalisées par les occupants**, à comparer à l’énergie mobilisée pour fabriquer, faire fonctionner et traiter en fin de vie l’ensemble de la solution.

## Bilan

Le bilan du DTR1 donne environ $455\ \mathrm{kWh}$ par an. Avec l’hypothèse nationale du sujet, la consommation inutile représente environ $13\,141\ \mathrm{GWh}$ par an. Les mesures de courant et de tension permettent ensuite de calculer la puissance du logement. Les signatures de puissance et l’intervalle de dix secondes servent à estimer l’énergie attribuable à chaque appareil.
