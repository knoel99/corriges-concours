# Bac technologique STI2D — Systèmes d’information et numérique — Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/11eba4686d8f4c0c75a95b18fba142ffd3e37894#diff-0511a1d646725f7558f066b7eb776896f9d9e5f94a3c8502254b4dd886e889af) |

## Présentation du sujet

Au centre de tri de Morsbach, le Sydeme sépare les biodéchets (sacs verts), les déchets recyclables (sacs orange) et les déchets résiduels (sacs bleus) après une collecte commune.

L’épreuve de 4 h comprend deux parties indépendantes. La partie commune (12 points, 2 h 30) étudie le bilan environnemental, la cadence des convoyeurs, les commandes Modbus et la production photovoltaïque. La partie spécifique SIN (8 points, 1 h 30) porte sur la durée du tri optique, la reconnaissance des couleurs et le signalement d’une trappe bloquée.

## Partie commune — Le centre de tri multiflux

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1

#### Solution

D’après le DT2, le site reçoit 760 tonnes par jour de collecte, cinq jours par semaine pendant 52 semaines. La masse annuelle est le produit de la masse journalière par le nombre de jours de collecte. Chaque flux représente sa fraction de cette masse. Le site traite au total **197 600 tonnes par an**. Les 51 376 tonnes de biodéchets déjà inscrites sur le DR1 correspondent bien à 26 % de ce total.

```text
Flux                   Taux  Calcul          Masse (t/an)
────────────────────  ─────  ──────────────  ────────────
Total                 100 %  5 × 52 × 760         197 600
Biodéchets (vert)      26 %  Donnée du DR1         51 376
Recyclables (orange)   34 %  197 600 × 0,34        67 184
Résiduels (bleu)       40 %  197 600 × 0,40        79 040
```

### Q1.2

#### Solution

Le camion utilise du **biométhane** fourni par l’usine de méthanisation alimentée en biodéchets des sacs verts (figure 1).

### Q1.3

#### Solution

Le DT3 donne les consommations d’énergie non renouvelable sur **50 ans**, en équivalents jours de consommation d’un Européen moyen. Les consommations de transport sont lues approximativement sur le graphique. Le crédit de production du multiflux, −1 250 000 équivalents jours, est déjà donné sur le DR1.

```text
Collecte      Transport  Production      Total
────────────  ─────────  ──────────  ─────────
1. Classique  1 950 000           0  1 950 000
2. Multiflux    400 000  −1 250 000   −850 000
```

La production de biocarburant est comptée en déduction de la consommation de transport. Le total atteint **−850 000 équivalents jours pour le multiflux**.

### Q1.4

#### Solution

Les trois couleurs sont ramassées en une seule tournée hebdomadaire par commune. La baisse relative de la consommation d’énergie non renouvelable pour le transport vaut

$$r=\frac{C_{\mathrm{classique}}-C_{\mathrm{multiflux}}}{C_{\mathrm{classique}}}$$

$$\frac{1\,950\,000-400\,000}{1\,950\,000}\approx\boxed{79\,\%}$$

Le crédit lié à la production de biométhane dépasse de 850 000 équivalents jours la consommation d’énergie non renouvelable du transport. **La collecte simultanée est donc favorable sur cet indicateur.**

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1

#### Solution

Le diamètre de 50 cm donne un rayon de 0,25 m. Le volume maximal du sac assimilé à une sphère vaut

$$V_{\mathrm{sac}}=\frac{4\pi R^3}{3}$$

$$\frac{4\pi(0{,}25\ \mathrm{m})^3}{3}\approx\boxed{0{,}0654\ \mathrm{m^3}}$$

Soit **environ 65 L**.

### Q2.2

#### Solution

Le nombre théorique donné pour la benne de 90 m³ est de 1 384 sacs. La déformation et le remplissage partiel des sacs permettent une majoration de 25 %.

$$N_{\text{réel}}=N_{\mathrm{th}}(1+0{,}25)$$

$$1\,384\times1{,}25=\boxed{1\,730\ \text{sacs par remorque}}$$

### Q2.3

#### Solution

Pour le dimensionnement à 1 800 sacs par remorque, le débit imposé par ligne est d’un sac orange toutes les 5 s, soit 0,2 sac par seconde. Deux sacs orange consécutifs sont espacés de 1,5 m (figure 2). La vitesse d’avance minimale est donc

$$v_{\min}=\frac{d}{\Delta t}$$

$$\frac{1{,}5\ \mathrm{m}}{5\ \mathrm{s}}=\boxed{0{,}30\ \mathrm{m\,s^{-1}}}$$

### Q2.4

#### Solution

Le motoréducteur **NORD SK 9052.1 AZBH 132 LH/4 TF** entraîne la vis de pas 0,510 m à 37 tr/min (DT5). La vitesse d’avance est le produit du pas par la fréquence de rotation en tours par seconde.

$$v=p\frac{N}{60}$$

$$0{,}510\ \mathrm{m}\times\frac{37}{60}\ \mathrm{s^{-1}}=\boxed{0{,}3145\ \mathrm{m\,s^{-1}}}$$

Cette vitesse dépasse les 0,30 m/s requis. **Le modèle 1 convient.** Le modèle 2, limité à 0,2295 m/s, serait insuffisant.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Étude de la technologie de communication**

### Q3.1

#### Solution

Une trappe laissée ouverte pourrait dévier le premier sac vers un bac d’une autre couleur. **La fermeture initiale de toutes les trappes** place les cinq chaînes dans un état connu avant le premier ordre de tri.

### Q3.2

#### Solution

D’après le DT6, l’adresse de diffusion à toutes les chaînes est **`0x00`**. Dans la trame du DR2, la donnée `0x15` commande la fermeture générale. Le préfixe `0x` indique l’hexadécimal.

```text
Début   Adresse   Fonction   Donnée   Contrôle   Fin
start    0x00       0x10      0x15       XX      end
```

### Q3.3

#### Solution

Dans la trame du DR2, l’adresse `0x30` sélectionne la troisième chaîne. Après la fonction `0x06`, la donnée `0x01` commande l’ouverture de la trappe orange d’après le DT6.

- **Chaîne destinataire** — n° 3.
- **Trappe associée** — sacs orange.
- **Sens de manœuvre** — ouverture.
- **Objectif de tri atteint** — oui, le sac orange rejoint le bac des recyclables.

## Partie 3 (suite) — Étude de la fiabilité de la communication et décodage d’une trame Modbus

### Q3.4

#### Solution

En mode RTU, le caractère comprend un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt.

$$1+8+1+1=\boxed{11\ \text{bits}}$$

Sur le DR3, les huit cases à entourer sont celles situées entre le départ et la parité. Elles se lisent de $b_0$ à $b_7$.

```text
Départ   Données (b0 à b7)   Parité   Arrêt
   0       1 0 0 0 1 0 0 0       p        1
```

### Q3.5

#### Solution

Sur le DR3, un bit dure **104,16 µs**. Le débit binaire est l’inverse de cette durée exprimée en secondes.

$$D=\frac{1}{T_b}$$

$$\frac{1\ \mathrm{bit}}{104{,}16\times10^{-6}\ \mathrm{s}}\approx\boxed{9{,}60\times10^3\ \mathrm{bit\,s^{-1}}}$$

Ici, un symbole transporte un bit. La mesure est **conforme aux 9 600 bauds** configurés.

### Q3.6

#### Solution

Le temps d’émission d’un octet avec ses bits d’encadrement et de parité est

$$t_{\mathrm{car}}=11T_b$$

$$11\times104{,}16\ \mu\mathrm{s}=\boxed{1\,145{,}76\ \mu\mathrm{s}}$$

Soit environ **1,146 ms**.

### Q3.7

#### Solution

L’octet contient exactement deux bits à 1. Pour conserver ce total pair, **le bit de parité vaut 0**. Sur le DR3, le signal reste au niveau bas durant la case de parité puis remonte à 1 au début du bit d’arrêt.

### Q3.8

#### Solution

Les bits à 1 sont $b_0$ et $b_4$. Le tableau du DR3 se remplit du poids fort au poids faible.

```text
Bit       7  6  5  4     3  2  1  0
Valeur    0  0  0  1     0  0  0  1
Hexa          1              1
```

Chaque groupe `0001` vaut 1. L’octet **`0001 0001`** s’écrit donc **`0x11`**.

### Q3.9

#### Solution

Le DT6 associe `0x11` à la **fermeture de la trappe des sacs orange**. À l’arrivée d’un sac bleu sur la chaîne n° 3, cet ordre empêche sa chute dans le bac orange.

**L’ordre reçu est cohérent et la parité est correcte.** Le contrôle détecte un nombre impair d’inversions parmi les huit bits de données et le bit de parité. Deux inversions peuvent passer inaperçues.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1

#### Solution

La chaîne de puissance du DR4 relie les panneaux au réseau Enedis.

```text
Énergie solaire
    ↓
Panneaux photovoltaïques standard (15 %)
    ↓  Convertir l’énergie
    ↓  Énergie électrique en courant continu (DC)
Onduleur (96 %)
    ↓  Adapter l’énergie
    ↓  Énergie électrique en courant alternatif (AC)
    ↓  400 V, 50 Hz
Compteur d’énergie
    ↓  Mesurer l’énergie livrée
Réseau Enedis
```

Le compteur relève les kWh vendus et permet de calculer la somme due au Sydeme. Les rendements des deux conversions en série se multiplient.

$$\eta_{\mathrm{global}}=\eta_{\mathrm{PV}}\times\eta_{\mathrm{ond}}$$

$$0{,}15\times0{,}96=0{,}144$$

$$\boxed{\eta_{\mathrm{global}}=14{,}4\,\%}$$

### Q4.2

#### Solution

Le DT8 indique une énergie annuelle en sortie d’onduleur de **48 575 kWh**, intégralement revendue. Au tarif $p$ de 0,19 €/kWh, la recette annuelle est

$$G=E_{\mathrm{an}}\times p$$

$$48\,575\ \mathrm{kWh/an}\times0{,}19\ \text{euro/kWh}=\boxed{9\,229{,}25\ \text{euros/an}}$$

À recette constante et hors frais, le temps de retour simple de l’investissement $C_0$ est

$$t_{\mathrm{retour}}=\frac{C_0}{G}$$

$$\frac{150\,000\ \text{euros}}{9\,229{,}25\ \text{euros/an}}\approx\boxed{16{,}25\ \text{ans}}$$

Il faut donc environ **16 ans et 3 mois**.

### Q4.3

#### Solution

Avec le facteur d’émission de 80 g de CO₂ par kWh remplacé, l’économie annuelle vaut

$$m_{\mathrm{CO_2}}=E_{\mathrm{an}}\times f_{\mathrm{CO_2}}$$

$$48\,575\ \mathrm{kWh}\times0{,}080\ \mathrm{kg/kWh}=\boxed{3\,886\ \mathrm{kg}}$$

Cela représente **3,886 tonnes de CO₂ évitées par an**.

### Q4.4

#### Solution

**L’intérêt environnemental est établi pour l’électricité produite.** Les 420 m² de toiture permettent d’éviter environ 3,89 tonnes de CO₂ par an selon le facteur retenu.

**L’intérêt économique dépend de la durée d’exploitation.** Les recettes de vente couvrent l’investissement initial en un peu plus de 16 ans dans le calcul simplifié. Des frais d’entretien ou de remplacement de l’onduleur allongeraient ce délai.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Quel est le temps mis pour trier un sac ?

### QA.1

#### Solution

Sur le DRS1, le trajet à tracer en vert va du point initial à la branche « présence sac », puis à la prise de vue et au traitement d’image. Au premier test de couleur, il bifurque à droite vers « sac vert reconnu », passe par l’ouverture de la trappe verte et rejoint la barre commune puis l’état final.

Les deux décisions durent chacune 0,1 ms. L’ouverture prend 600 ms.

$$t_{\min}=t_{\text{présence}}+t_{\mathrm{vue}}+t_{\mathrm{traitement}}+t_{\mathrm{vert}}+t_{\mathrm{ouverture}}$$

$$(0{,}1+20+30+0{,}1+600)\ \mathrm{ms}=\boxed{650{,}2\ \mathrm{ms}}$$

### QA.2

#### Solution

Un sac non reconnu impose à chaque essai une prise de vue, un traitement, trois tests de couleur et le test du nombre de prises. La boucle revient neuf fois à la prise de vue. Au dixième échec, la quatrième trappe renvoie le sac en début de tri.

$$t_{\max}=t_{\text{présence}}+10(t_{\mathrm{vue}}+t_{\mathrm{traitement}}+4t_{\text{décision}})+t_{\mathrm{ouverture}}$$

$$[0{,}1+10(20+30+4\times0{,}1)+600]\ \mathrm{ms}=\boxed{1\,104{,}1\ \mathrm{ms}}$$

### QA.3

#### Solution

L’exigence « Trier les sacs » impose un temps inférieur à 1 500 ms. Dans le cas le plus long, la marge est

$$\Delta t=t_{\mathrm{limite}}-t_{\max}$$

$$(1\,500-1\,104{,}1)\ \mathrm{ms}=\boxed{395{,}9\ \mathrm{ms}}$$

**La cadence est respectée.** Le système termine le cycle avant l’arrivée du sac suivant, ce qui évite un bourrage dû à la durée du traitement.

## Partie B — Comment reconnaître la couleur d’un sac ?

### QB.1

#### Solution

Le DRS1 indique **20 ms** pour une prise de vue. La fréquence d’acquisition est

$$f=\frac{1}{t_{\mathrm{vue}}}$$

$$\frac{1\ \text{image}}{0{,}020\ \mathrm{s}}=\boxed{50\ \text{images par seconde}}$$

Cette cadence satisfait l’exigence de vitesse du DTS1.

### QB.2

#### Solution

La **LXG-20CP** du DTS2 est la seule caméra couleur **Raw Bayer** capable de prendre **50 images par seconde**. Elle délivre **2 048 × 1 088 pixels**. La LXG-20C est limitée à 26 images/s et les deux modèles plus rapides sont monochromes.

Le DTS1 demande exactement 2 048 × 1 048 pixels. La caméra retenue fournit 40 lignes de plus. **Le format demandé serait obtenu en recadrant l’image** si ce traitement est possible. Aucun modèle du tableau n’affiche exactement les trois caractéristiques demandées.

### QB.3

#### Solution

En base 16, le premier chiffre d’un octet a pour poids 16 et le second pour poids 1.

```text
Composante  Code        Calcul  Décimal
──────────  ────  ────────────  ───────
Rouge       0x1A   1 × 16 + 10       26
Vert        0xBE  11 × 16 + 14      190
Bleu        0x2D   2 × 16 + 13       45
```

Le triplet moyen **(26, 190, 45)** présente une **dominante verte**, puisque la composante verte est la plus élevée. La proportion de pixels verts reste à vérifier en QB.5.

### QB.4

#### Solution

Le vert vaut 190, dans l’intervalle de 80 à 200. La limite commune au rouge et au bleu vaut 30 % du niveau vert.

$$S=0{,}30\,V$$

$$0{,}30\times190=57$$

Le rouge (26) et le bleu (45) sont chacun strictement inférieurs à 57. **Les trois critères de reconnaissance du vert sont vérifiés pour le code moyen.**

### QB.5

#### Solution

**Le temps de tri est conforme** même après dix prises de vue. **La couleur moyenne est reconnue comme verte.** Pour valider le sac, le logiciel doit aussi classer en vert au moins 80 % des pixels à l’intérieur du contour, soit

$$N_{\min}=0{,}80\,N_{\mathrm{pixels}}$$

$$0{,}80\times182\,000=\boxed{145\,600\ \text{pixels}}$$

La moyenne RVB seule ne permet pas de vérifier ce décompte. La validation complète reste donc conditionnée à ce seuil.

## Partie C — Comment générer l’alarme d’une trappe bloquée ?

### QC.1

#### Solution

Le DRS3 distingue les tensions analogiques des informations logiques à deux états.

```text
Information  Nature
───────────  ──────────
To           Logique
Tf           Logique
Vref         Analogique
Vim          Analogique
Imax         Logique
Alarme       Logique
```

**Imax signale un dépassement** du seuil de courant.

### QC.2

#### Solution

Les flèches du DRS2 vont de la source de chaque information vers le bloc qui l’utilise.

```text
Trappe ouverte    ── To ─────→ Traitement
Trappe fermée     ── Tf ─────→ Traitement
Mesure du courant ── Vim ────→ Détection courant
Référence courant ── Vref ───→ Détection courant
Détection courant ── Imax ───→ Traitement
Traitement        ── Alarme ─→ Sortie « Défaut trappe »
```

**Imax sort à droite du bloc Détection courant et entre par la droite du bloc Traitement**, avec une flèche d’entrée vers la gauche.

### QC.3

#### Solution

Lorsque le curseur du potentiomètre est relié à la masse, la référence vaut 0 V. En position haute, il prélève la tension aux bornes de toute la piste de 33 kΩ. Sous une alimentation de 5 V, cette tension doit atteindre 3 V.

$$V_{\mathrm{ref,max}}=V_{\mathrm{cc}}\frac{P}{P+R_d}$$

$$R_d=P\left(\frac{V_{\mathrm{cc}}}{V_{\mathrm{ref,max}}}-1\right)$$

$$33\left(\frac{5}{3}-1\right)\ \mathrm{k\Omega}=\boxed{22\ \mathrm{k\Omega}}$$

### QC.4

#### Solution

Le comparateur du DRS4 signale un **dépassement strict** de la référence.

```text
Comparaison  Imax  État du courant
───────────  ────  ─────────────────────────
Vim ≤ Vref      0  À la limite ou en dessous
Vim > Vref      1  Au-dessus de la limite
```

### QC.5

#### Solution

L’équation du signal « Défaut trappe » comporte une négation sur chacune des deux informations de position.

$$D=(\overline{T_o}+\overline{T_f})\cdot I_{\max}$$

```text
To  Tf  Imax  Défaut trappe
──  ──  ────  ─────────────
 0   0     0              0
 0   0     1              1
 0   1     0              0
 0   1     1              1
 1   0     0              0
 1   0     1              1
```

Dans les six cas du DRS5, au moins une indication de position vaut 0. La fonction OU appliquée aux indications inversées vaut donc 1 et **la sortie reproduit Imax**.

### QC.6

#### Solution

**Le système signale à l’opérateur un blocage qui fait dépasser le seuil de courant réglé.** Pour chacune des positions prévues au DRS5, le comparateur active alors Imax et le traitement déclenche l’alarme. Un blocage sans surintensité resterait indétecté par cette logique.

## Bilan

Le regroupement des tournées et la valorisation des biodéchets rendent le bilan d’énergie non renouvelable favorable. Le convoyeur atteint la vitesse requise et l’ordre Modbus étudié protège le bac orange lors du passage d’un sac bleu. La production photovoltaïque évite environ 3,89 tonnes de CO₂ par an pour un retour simple de 16 ans et 3 mois.

Le tri optique conserve près de 396 ms de marge. Le code moyen satisfait aux critères du vert. La validation du sac requiert le décompte des pixels verts. L’alarme repose sur le franchissement du seuil de courant moteur.
