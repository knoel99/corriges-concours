# Bac technologique STI2D — 10 - Système de mesurage Bluelab Guardian Monitor Connect - SIN 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3df057a40c5ddf642f4f1e7eac0ada3a5a0723b1#diff-5ed14101a49a250a708a785072fb1f6400bb17be105737b979e50166176ecfe6) |

## Présentation du sujet

Cet oral de contrôle de la session 2024 (2024-19-SIN) étudie une ferme aquaponique en Seine-Maritime équipée d’un moniteur Bluelab Guardian Monitor Connect. L’épreuve prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé.

Les Q1 à Q5 traitent du développement durable, des consommations des pompes et de l’installation photovoltaïque. Les Q6 à Q10 portent sur la numérisation des mesures, leur transmission et l’intérêt des solutions étudiées pour l’exploitation de la ferme.

## Partie relative aux enseignements communs

### Q1

#### Solution

- **Pilier environnemental.** L’eau circule entre les bassins et les cultures. Les plantes utilisent les nitrates issus de la transformation des déjections des poissons. Ce cycle permet de réutiliser l’eau et de réduire les besoins en engrais.
- **Pilier économique.** La vente directe et les circuits courts soutiennent l’activité locale et peuvent réduire les coûts de transport de la production.
- **Pilier social.** L’implantation de fermes en zone urbaine ou périurbaine rapproche les producteurs des habitants et facilite l’accès à des produits locaux.

### Q2

#### Solution

L’énergie consommée est le produit de la puissance électrique par la durée de fonctionnement.

$$E=P\,t$$

En trente jours, les pompes en fonctionnement continu tournent 720 h. La pompe des tables à marées fonctionne quatre fois quinze minutes par jour, soit 30 h sur le mois. Pour la pompe de relevage, on suppose un cycle de vingt minutes par jour, soit 10 h sur le mois.

| Pompe (DTR1) | Puissance (kW) | Durée sur 30 jours (h) | Énergie (kWh) |
| --- | ---: | ---: | ---: |
| À eau principale | 0,155 | 720 | 111,60 |
| À eau des tables à marées | 0,045 | 30 | 1,35 |
| De relevage pour la minéralisation | 0,250 | 10 | 2,50 |
| À air | 0,400 | 720 | 288,00 |

$$E_{\mathrm{mois}}=(111{,}60+1{,}35+2{,}50+288{,}00)\,\mathrm{kWh}$$

**Les quatre pompes consomment 403,45 kWh en trente jours sous cette hypothèse.**

### Q3

#### Solution

En 2030, le graphique du DTR2 donne environ 27,3 centimes par kilowattheure, soit 0,273 €/kWh. Avec la consommation annuelle de 4 922 kWh fournie par le sujet, la dépense vaut

$$C_{2030}=E_{\mathrm{an}}\,p_{2030}$$

$$C_{2030}\approx (4\,922\times 0{,}273)\,\text{euros}$$

$$\boxed{C_{2030}\approx 1\,344\,\text{euros}}$$

L’augmentation relative se rapporte à la dépense de 2018.

$$\tau=\frac{C_{2030}-C_{2018}}{C_{2018}}$$

En conservant le produit intermédiaire de 1 343,706 € pour le calcul,

$$\boxed{\tau\approx 67{,}5\,\%}$$

### Q4

#### Solution

Pour un rendement $\eta$ et une irradiation journalière $H_j$, l’énergie électrique fournie par mètre carré en une journée vaut

$$e_{\mathrm{PV}}=\eta H_j$$

Avec le DTR1, on obtient

$$e_{\mathrm{PV}}=0{,}14\times3\,\mathrm{kWh\cdot m^{-2}}$$

La production journalière est donc de **0,42 kWh par mètre carré**. Pour couvrir le besoin journalier $E_j$ avec cette irradiation, la surface minimale vaut

$$S_{\min}=\frac{E_j}{e_{\mathrm{PV}}}$$

$$S_{\min}=\frac{13{,}5\,\mathrm{kWh}}{0{,}42\,\mathrm{kWh\cdot m^{-2}}}$$

$$\boxed{S_{\min}\approx 32{,}1\,\mathrm{m^2}}$$

### Q5

#### Solution

Sur le DTR3, la zone hachurée occupe toute la cote de 12,00 m dans un sens. Dans l’autre, sa largeur se déduit de la cote totale de 22,00 m en retranchant les 15,75 m qui s’étendent de la limite droite de la zone au bord droit du plan.

$$S_{\mathrm{zone}}=12{,}00\times(22{,}00-15{,}75)\,\mathrm{m^2}$$

$$\boxed{S_{\mathrm{zone}}=75{,}0\,\mathrm{m^2}}$$

**La zone d’implantation est suffisante pour les 40 m² de panneaux.** Avec l’irradiation du DTR1, ces panneaux produiraient 16,8 kWh sur une journée, ce qui couvre les 13,5 kWh consommés sur cette durée.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Le DTR4 indique un **CAN de 12 bits**. Pour la plage de conversion de 0 à 5 V retenue dans le calcul, le quantum vaut

$$q=\frac{V_{\mathrm{ref}+}-V_{\mathrm{ref}-}}{2^{12}}$$

$$q=\frac{5\,\mathrm{V}}{4\,096}$$

$$\boxed{q\approx 1{,}22\,\mathrm{mV}}$$

### Q7

#### Solution

Les codes du CAN commencent à zéro. Le plus grand est donc

$$N_{\max}=2^{12}-1$$

Il correspond à douze bits à 1. Chaque groupe de quatre bits à 1 vaut F en hexadécimal. **Le maximum est 4 095 en décimal et 0xFFF en hexadécimal.**

### Q8

#### Solution

Sur la capture de la figure 3, le front descendant marque le START. Le DTR5 et la figure 4 donnent le format de lecture, du bit de poids faible $B_0$ au bit de poids fort $B_7$.

| Créneau | START | B0 | B1 | B2 | B3 | B4 | B5 | B6 | B7 | STOP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Niveau logique | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |

Écrit du poids fort vers le poids faible, l’octet est **01000001 en binaire**, soit $2^6+2^0$, donc **65 en décimal**.

Les curseurs de la figure 3 sont espacés d’une durée de bit $T_b$ d’environ 104 µs. Le débit vaut

$$D=\frac{1}{T_b}$$

$$D\approx \frac{1}{104\times 10^{-6}\,\mathrm{s}}$$

$$D\approx 9{,}62\times 10^3\,\mathrm{bit\cdot s^{-1}}$$

Ce résultat confirme la vitesse nominale de **9 600 bit/s**.

### Q9

#### Solution

Le DTR6 donne les bandes suivantes.

| Région indiquée dans le DTR6 | Bande (MHz) |
| --- | --- |
| Europe | 868 à 868,6 |
| États-Unis | 902 à 928 |
| Toutes les régions | 2 400 à 2 483,50 |

**Le choix de la bande de 2,4 GHz permet d’utiliser la même solution radio sur les différents marchés du fabricant**, qui commercialise son moniteur à l’international.

### Q10

#### Solution

Le système de mesurage suit le pH, la température et la conductivité de l’eau. Il enregistre ces données et les envoie par ZigBee au Connect Stick relié en USB au PC. **Le suivi à distance permet à l’exploitant de repérer une dérive et d’intervenir pour protéger les poissons et les cultures.** ZigBee convient à la transmission de petits volumes de données avec une faible consommation électrique.

La circulation de l’eau et l’aération exigent de l’énergie en continu. Dans le bilan du sujet, **40 m² de panneaux peuvent produire 16,8 kWh sur une journée**, pour un besoin de 13,5 kWh. Cette production peut réduire l’électricité achetée. Une autonomie continue suppose de disposer d’énergie la nuit et en période de faible ensoleillement, par exemple grâce à un stockage dimensionné pour les besoins des pompes.

## Bilan

Le bilan du sujet donne 403,45 kWh sur trente jours pour les pompes avec un cycle quotidien de relevage. La zone de 75 m² permet d’implanter les 40 m² de panneaux envisagés. La chaîne de mesure associe un CAN de 12 bits, une liaison série à 9 600 bit/s et une transmission ZigBee dans la bande de 2,4 GHz pour le suivi à distance.
