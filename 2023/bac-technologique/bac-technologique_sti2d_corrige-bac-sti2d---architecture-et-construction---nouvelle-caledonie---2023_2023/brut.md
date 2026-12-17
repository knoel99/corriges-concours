# Bac technologique STI2D — Architecture et construction — Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/24d04d005f5d01aa010c7e5cb64cdebc02e404d2#diff-4224d1d3cb535137088d7455b501f4ce58f5e6852c141a9d1b2072ddd7ae7be4) |

## Présentation du sujet

À Morsbach, le Sydeme collecte trois catégories de déchets ménagers au cours d’une même tournée. Le centre de tri multiflux sépare ensuite les sacs par couleur pour les diriger vers la bonne filière.

L’épreuve de 4 h comporte **29 questions**. La partie commune (2 h 30, 12 points) porte sur la collecte, la cadence de tri, la commande des trappes et la production photovoltaïque. La partie spécifique (1 h 30, 8 points) étudie la poutre B2 et la fondation du poteau B3 qui participent au support des auges.

## Partie commune — Le centre de tri multiflux

Les sacs verts sont destinés à la méthanisation, les sacs orange au recyclage et les sacs bleus au traitement des déchets résiduels.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1
#### Solution

D’après le DT2, le centre reçoit en moyenne 760 tonnes de déchets par jour de collecte, 5 jours par semaine pendant 52 semaines. Si $m_j$ est la masse journalière et $J$ le nombre de jours de collecte, la masse annuelle vaut

$$M=m_j J$$

Si $p_i$ est la fraction du total correspondant au flux $i$, sa masse annuelle vaut $M_i=p_i M$.

```text
DR1 — Flux             Part  Calcul (t/an)   Masse (t/an)
Ensemble              100 %  760 × 5 × 52         197 600
Biodéchets (vert)      26 %  —                     51 376
Recyclables (orange)   34 %  197 600 × 0,34        67 184
Résiduels (bleu)       40 %  197 600 × 0,40        79 040
```

Le centre traite **197 600 tonnes de déchets par an**.

### Q1.2
#### Solution

Le camion de collecte roule au **biométhane**. Le diagramme de contexte relie l’usine de méthanisation, alimentée par les biodéchets des sacs verts, au camion.

### Q1.3
#### Solution

Le DT3 compare les deux collectes sur **50 ans**. Les valeurs approchées du DR1 sont exprimées en équivalents-jours de consommation d’énergie non renouvelable d’un Européen moyen.

```text
DR1 — Collecte  Transport  Production  Total sur 50 ans
Classique       1 950 000           0         1 950 000
Multiflux         400 000  −1 250 000          −850 000
```

Le bilan est la somme algébrique des deux phases.

$$B=B_{\mathrm{transport}}+B_{\mathrm{production}}$$

$$B_{\mathrm{multiflux}}\simeq400\,000-1\,250\,000$$

Le bilan du multiflux atteint **−850 000 équivalents-jours**. La production de carburant compense plus que la consommation du transport.

### Q1.4
#### Solution

La tournée commune remplace les tournées séparées. La consommation d’énergie non renouvelable liée au transport diminue d’environ 1 550 000 équivalents-jours. En incluant la production de biométhane, le gain sur le cycle de vie s’obtient par différence des bilans.

$$\Delta B=B_{\mathrm{classique}}-B_{\mathrm{multiflux}}$$

$$\Delta B\simeq1\,950\,000-(-850\,000)$$

Le gain atteint environ **2 800 000 équivalents-jours sur 50 ans**.

**La collecte multiflux est avantageuse.** Sur le périmètre étudié, son bilan énergétique est positif au sens où elle évite davantage d’énergie non renouvelable qu’elle n’en consomme.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1
#### Solution

Pour un diamètre de 50 cm, le rayon vaut 0,25 m. Le volume maximal du sac assimilé à une sphère est donné par

$$V=\frac{4}{3}\pi R^3$$

$$V=\frac{4}{3}\pi(0{,}25)^3\ \mathrm{m^3}$$

$$\boxed{V\simeq 0{,}0654\ \mathrm{m^3}}$$

Un sac plein occupe donc environ **65 L**.

### Q2.2
#### Solution

L’énoncé donne 1 384 sacs théoriques pour une remorque de 90 m³. Les sacs se déforment et sont partiellement remplis. Le taux de majoration $t$ de 25 % s’applique à leur nombre.

$$N_{\text{réel}}=N_{\mathrm{th}}(1+t)$$

$$N_{\text{réel}}=1\,384\times 1{,}25$$

La remorque contient ainsi **1 730 sacs**. L’étude de cadence fixe ensuite la capacité à **1 800 sacs** par remorque.

### Q2.3
#### Solution

La figure 2 donne une distance de 1,5 m entre deux sacs orange successifs. Sur chaque ligne, cette distance doit être parcourue en 5 s au plus.

$$v_{\min}=\frac{d}{\Delta t}$$

$$v_{\min}=\frac{1{,}5}{5}\ \mathrm{m\,s^{-1}}$$

$$\boxed{v_{\min}=0{,}30\ \mathrm{m\,s^{-1}}}$$

### Q2.4
#### Solution

La figure 2 identifie le modèle 1, **NORD SK 9052.1 AZBH 132 LH/4 TF**. D’après le DT5, sa sortie tourne à 37 tr/min et le pas $p$ de la vis est de 0,510 m. Avec la fréquence de rotation $n$ en tours par minute, la vitesse d’avance en mètres par seconde vaut

$$v=\frac{p\,n}{60}$$

$$v=\frac{0{,}510\times 37}{60}\ \mathrm{m\,s^{-1}}$$

La vitesse obtenue, **0,3145 m/s**, dépasse les 0,30 m/s requis. **Le modèle installé convient.** Le modèle 2, à 0,2295 m/s, serait insuffisant.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

**Étude de la technologie de communication**

Le poste de contrôle communique avec les cinq chaînes de tri par une liaison RS 485 utilisant le protocole Modbus.

### Q3.1
#### Solution

Une trappe restée ouverte pourrait laisser tomber le premier sac dans un bac destiné à une autre couleur. **La fermeture initiale de toutes les trappes** place les cinq chaînes dans un état connu avant le premier ordre de tri.

### Q3.2
#### Solution

Le bloc du poste de contrôle du DT6 donne **l’adresse de diffusion `00`** pour joindre les cinq chaînes. La donnée `15` commande la fermeture de toutes les trappes. Les champs numériques du DR2 sont en hexadécimal.

```text
Début  Adresse  Fonction  Donnée  Contrôle  Fin
start     00       10       15       XX     end
```

### Q3.3
#### Solution

Le message reçu est `start 30 06 01 XX end`. On lit les champs numériques en hexadécimal, avec `06` comme fonction. Le DT6 permet de compléter le DR2.

- L’adresse `30` sélectionne la **chaîne n° 3**.
- Le bloc 3.1 désigne la **trappe des sacs orange**.
- La donnée `01` commande son **ouverture**.
- Dans la case « Objectif de tri atteint », cocher **Oui**.

Le sac orange détecté tombe sur le convoyeur qui le dirige vers le bac des déchets recyclables.

## Partie 3 (suite) — Étude de la fiabilité de la communication par décodage d’une trame Modbus

### Q3.4
#### Solution

Le caractère RTU inclut un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt.

$$n=n_{\text{départ}}+n_{\text{données}}+n_{\text{parité}}+n_{\text{arrêt}}$$

$$n=1+8+1+1$$

Il faut **11 bits**. Les crochets indiquent la zone à entourer sur le DR3, dans l’ordre temporel de $b_0$ à $b_7$.

```text
Départ     Données à entourer     Parité     Arrêt
   0       [1 0 0 0 1 0 0 0]         P          1
```

### Q3.5
#### Solution

Le DR3 donne une durée de **104,16 µs** pour un bit. Le débit binaire est l’inverse de cette durée exprimée en secondes.

$$D=\frac{1}{T_b}$$

$$D=\frac{1}{104{,}16\times 10^{-6}}\ \mathrm{bit\,s^{-1}}$$

$$\boxed{D\simeq 9\,600\ \mathrm{bit\,s^{-1}}}$$

Chaque symbole transporte ici un bit. La mesure est **conforme au réglage de 9 600 bauds** à la précision du relevé.

### Q3.6
#### Solution

Les onze intervalles de bit ont la même durée.

$$T_{\mathrm{car}}=nT_b$$

$$T_{\mathrm{car}}=11\times 104{,}16\ \mu\mathrm{s}$$

La transmission d’un octet avec son encadrement prend **1 145,76 µs**, soit environ **1,146 ms**.

### Q3.7
#### Solution

Seuls $b_0$ et $b_4$ valent 1. Le nombre de bits à 1 dans les données est donc pair. Il faut donc inscrire **0 pour la parité** et prolonger le niveau bas du dernier bit de donnée jusqu’au front montant du bit d’arrêt.

### Q3.8
#### Solution

La figure 4 indique que le bit de poids faible est transmis en premier. On remplit donc le tableau du DR3 de droite à gauche.

```text
Rang          7  6  5  4     3  2  1  0
Binaire       0  0  0  1     0  0  0  1
Hexadécimal        1              1
```

Chaque groupe de quatre bits `0001` représente le chiffre 1. L’octet vaut **`0001 0001` en binaire**, soit **`11` en hexadécimal**.

### Q3.9
#### Solution

Pour la chaîne n° 3, le bloc 3.1 du DT6 associe `11` en hexadécimal à la **fermeture de la trappe des sacs orange**. Le sac bleu qui arrive ne tombe donc pas dans le bac orange.

**La commande reçue est cohérente et la parité est correcte.** La parité détecte toute inversion isolée d’un bit parmi les données et la parité. Deux inversions peuvent toutefois passer inaperçues.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1
#### Solution

La chaîne de puissance du DR4 se lit du Soleil au réseau.

```text
Énergie solaire
       ↓
Convertir l’énergie
Panneaux photovoltaïques standard (15 %)
       ↓  Énergie électrique continue (DC)
Adapter l’énergie
Onduleur (96 %)
       ↓  Énergie électrique alternative (AC)
Compteur d’énergie
       ↓
Réseau Enedis
```

En sortie d’onduleur, le **compteur d’énergie** mesure en kWh l’énergie injectée sur le réseau Enedis. Cette mesure permet de calculer le montant versé au Sydeme.

Le rendement global est le produit des rendements des deux étages.

$$\eta_{\mathrm{g}}=\eta_{\mathrm{PV}}\,\eta_{\mathrm{ond}}$$

$$\eta_{\mathrm{g}}=0{,}15\times 0{,}96$$

$$\boxed{\eta_{\mathrm{g}}=14{,}4\,\%}$$

### Q4.2
#### Solution

Le DT8 donne une production annuelle en courant alternatif de **48 575 kWh**, entièrement revendue. Au tarif de 0,19 € par kWh, la recette annuelle en euros vaut

$$R=E_{\mathrm{an}}\,p_{\mathrm{kWh}}$$

$$R=48\,575\times 0{,}19$$

Le Sydeme perçoit **9 229,25 € par an**. À recette constante et hors frais, le temps de retour simple de l’investissement est

$$T=\frac{I_0}{R}$$

$$T=\frac{150\,000}{9\,229{,}25}\ \mathrm{ans}$$

$$\boxed{T\simeq 16{,}25\ \mathrm{ans}}$$

Il faut environ **16 ans et 3 mois** pour récupérer la mise initiale.

### Q4.3
#### Solution

Le facteur d’émission donné vaut 80 g de CO₂ par kWh, soit 0,080 kg par kWh. La masse évitée sur un an est

$$m_{\mathrm{CO_2}}=E_{\mathrm{an}}\,f_{\mathrm{CO_2}}$$

$$m_{\mathrm{CO_2}}=48\,575\times 0{,}080\ \mathrm{kg}$$

L’économie annuelle estimée est de **3 886 kg de CO₂**, soit **3,886 t**.

### Q4.4
#### Solution

**L’intérêt environnemental est établi pour la production d’électricité étudiée.** Les panneaux installés sur 420 m² de toiture captent une énergie renouvelable et permettent d’éviter environ 3,9 t de CO₂ par an avec le facteur d’émission retenu.

**L’intérêt économique dépend de la durée d’exploitation et des frais.** Les recettes couvrent les 150 000 € initiaux après un peu plus de 16 ans dans le calcul simple. Les dépenses d’entretien ou de remplacement, notamment de l’onduleur, allongeraient ce délai.

## Partie spécifique — Architecture et construction

Les auges des convoyeurs sont supportées par une poutre B2 en acier de type IPE 120, de portée 8 m, et par deux poteaux B1 et B3 de type HE 120 B.

## Partie A — Le dimensionnement de la poutre métallique B2 est-il conforme aux conditions de sécurité ?

### QA.1
#### Solution

Le diagramme des moments du DTS1 indique un maximum de **$1{,}71\times 10^6\ \mathrm{N\,mm}$**. Le DTS2 donne, pour l’IPE 120, un module de flexion **$\mu_{Gz}=43\,800\ \mathrm{mm^3}$**.

$$\lvert\sigma_f\rvert_{\max}=\frac{\lvert M_{fGz}\rvert_{\max}}{\mu_{Gz}}$$

$$\lvert\sigma_f\rvert_{\max}=\frac{1{,}71\times10^6}{43\,800}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\lvert\sigma_f\rvert_{\max}\simeq 39\ \mathrm{MPa}}$$

La lecture approchée de $1{,}70\times10^6\ \mathrm{N\,mm}$ donne 38,8 MPa, soit le même résultat au mégapascal près.

### QA.2
#### Solution

Le coefficient de sécurité est le rapport de la limite d’élasticité de l’acier à la contrainte maximale de flexion.

$$C_s=\frac{R_e}{\lvert\sigma_f\rvert_{\max}}$$

$$C_s\simeq\frac{235}{39}$$

**Le coefficient vaut environ 6,0.** Il dépasse le minimum de 3, donc la condition de résistance est satisfaite.

### QA.3
#### Solution

La portée de 8 m correspond à 8 000 mm. La flèche maximale admissible est

$$f_{\mathrm{adm}}=\frac{L}{500}$$

$$f_{\mathrm{adm}}=\frac{8\,000}{500}\ \mathrm{mm}$$

La déformée du DTS1 donne **16,7 mm** pour une limite de **16 mm**. Le dépassement est de 0,7 mm. **La condition de rigidité n’est pas respectée.**

### QA.4
#### Solution

On peut **remplacer l’IPE 120 par un profilé plus haut**, par exemple un IPE 140. Son moment quadratique autour de l’axe $z$ est plus grand d’après le DTS2. À chargement identique, la poutre fléchit moins. Une autre possibilité est de réduire la portée en ajoutant un poteau intermédiaire. La flèche de la structure modifiée devra être vérifiée.

## Partie B — Comment justifier une semelle isolée sous le poteau B3 ?

### QB.1
#### Solution

Le poteau B3 reprend les charges diverses indiquées sur le DRS1, la moitié du poids propre de B2 et son propre poids. Pour un profilé de longueur $\ell$ et de masse linéique $m_\ell$, le poids vaut $P=m_\ell\ell g$. On prend $g=9{,}81\ \mathrm{m\,s^{-2}}$. Les charges d’exploitation sont négligées.

```text
DRS1 — Origine    Calcul (N)               G (N)  Q (N)
Charges diverses  —                        1 088      —
Demi-poutre B2    (8/2) × 10,4 × 9,81    408,096      —
Poteau B3         1,5 × 26,2 × 9,81      385,533      —
Somme                                  1 881,629      0
```

L’effort ultime au pied du poteau est

$$N_u=1{,}35G+1{,}5Q$$

$$N_u=(1{,}35\times 1\,881{,}629+1{,}5\times 0)\ \mathrm{N}$$

$$\boxed{N_u\simeq 2\,540\ \mathrm{N}}$$

### QB.2
#### Solution

Pour la suite, la question B.2 impose **$N_u=2\,300\ \mathrm{N}$**. La section d’acier du HE 120 B lue dans le DTS3 vaut 34 cm², soit 3 400 mm².

$$\sigma_{\mathrm{pied}}=\frac{N_u}{S_{\mathrm{B3}}}$$

$$\sigma_{\mathrm{pied}}=\frac{2\,300}{3\,400}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma_{\mathrm{pied}}\simeq 0{,}676\ \mathrm{MPa}}$$

La pression dépasse la capacité portante de 0,10 MPa. **L’appui direct est insuffisant.** On peut réduire les charges, améliorer le sol ou augmenter la surface d’appui. Une semelle isolée répartit l’effort sur une plus grande aire sans modifier les charges de la superstructure.

### QB.3
#### Solution

La pression moyenne transmise au sol doit satisfaire

$$\frac{N_u}{S}\leq q_{\mathrm{sol}}$$

La condition sur la surface d’appui s’en déduit.

$$S\geq\frac{N_u}{q_{\mathrm{sol}}}$$

$$S_{\min}=\frac{2\,300}{0{,}10}\ \mathrm{mm^2}$$

Il faut au moins **23 000 mm²**, soit **0,023 m²**, avant prise en compte du poids propre de la semelle.

### QB.4
#### Solution

Les dimensions extérieures du HE 120 B sont de 120 mm sur 120 mm. On adopte une semelle carrée de côté $a$.

$$a_{\min}=\sqrt{S_{\min}}$$

$$a_{\min}=\sqrt{0{,}023}\ \mathrm{m}$$

Le minimum théorique est d’environ 0,152 m. On retient **0,20 m × 0,20 m**. Pour une aire de 40 000 mm², la pression avant prise en compte du poids propre vaut

$$\sigma_0=\frac{N_u}{a^2}$$

$$\sigma_0=\frac{2\,300}{200^2}\ \mathrm{N\,mm^{-2}}$$

On obtient **0,0575 MPa**, en dessous de 0,10 MPa. Ce prédimensionnement reste à vérifier en intégrant le poids propre $G_s$ de la semelle aux charges permanentes.

$$\frac{N_u+1{,}35G_s}{a^2}\leq q_{\mathrm{sol}}$$

L’effort total admissible se déduit de la surface retenue.

$$N_{\lim}=q_{\mathrm{sol}}\,a^2$$

$$N_{\lim}=0{,}10\times40\,000\ \mathrm{N}$$

Sur les 4 000 N admissibles, il reste donc **1 700 N pour le poids pondéré de la semelle**. Son épaisseur et son poids volumique ne sont pas précisés.

## Bilan

À Morsbach, la collecte simultanée réduit la consommation d’énergie non renouvelable. Le motoréducteur atteint la vitesse requise et les deux commandes étudiées aiguillent correctement les sacs. L’installation photovoltaïque évite environ 3,9 t de CO₂ par an pour un temps de retour simple de 16 ans et 3 mois.

**B2 résiste en flexion mais fléchit trop.** Sous B3, la semelle carrée de 20 cm de côté répartit suffisamment la charge imposée de 2 300 N. La validation finale exige d’inclure le poids de la semelle.
