# BTS CIM — e4 bts cim juin 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e3afa55a17a2184a76896b2deb1cc9dc692b691a#diff-afcb8f9fac87c5e6119a537f900dc29f6671a7468a49856e0e1e8c2f30af1a40) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique (4 h, coefficient 2) porte sur une **imprimante pour cartes en matière plastique**. Les 25 questions relient la finesse d’impression à l’avance de la carte, puis étudient la commande électrique, le refroidissement, le relevage de la tête, la cadence, la détection et le freinage du ruban.

Les références DT, TD et DR renvoient aux dossiers technique, de travail demandé et de documents-réponses du sujet officiel. Les schémas et l’organigramme sont repris sous forme de descriptions, de tableaux et de pseudo-code.

## Résolution et entraînement de la carte

### Q1
#### Solution

À la distance $d$ de 300 mm, deux points séparés d’un pas $p_{\mathrm{lim}}$ sont vus sous l’angle limite $\alpha$ d’une minute d’arc. En partageant le triangle de visée en deux triangles rectangles, on obtient

$$p_{\mathrm{lim}}=2d\tan\left(\frac{\alpha}{2}\right)$$

$$p_{\mathrm{lim}}=2\times 300\tan\left(\frac{1^\circ}{120}\right)\ \mathrm{mm}$$

$$p_{\mathrm{lim}}\simeq 0{,}08727\ \mathrm{mm}$$

Un pouce mesure 25,4 mm. La résolution au seuil de perception vaut donc

$$D_{\mathrm{lim}}=\frac{25{,}4}{p_{\mathrm{lim}}}$$

$$\boxed{D_{\mathrm{lim}}\simeq 291{,}06\ \mathrm{dpi}}$$

Le seuil est d’environ **291 dpi**. Pour le dépasser avec un nombre entier de points par pouce, il faut **292 dpi** au minimum.

### Q2
#### Solution

Pour la fonction FP1 (DT2), on retient une résolution standard de **300 dpi**, supérieure au seuil de 291,06 dpi. La tête KPE-57-12GBH2-STA offre précisément 300 dpi d’après DT14. À 300 mm, **l’œil ne distingue plus deux points voisins** selon le critère retenu.

### Q3
#### Solution

Pour une résolution $D$ de 300 dpi, la dimension d’un point, assimilée au pas d’impression, vaut

$$p=\frac{25{,}4}{D}$$

$$\boxed{p\simeq 0{,}0847\ \mathrm{mm}}$$

Le passage à la ligne suivante demande donc une avance de **84,7 µm**.

### Q4
#### Solution

Le galet de diamètre 19,8 mm a un rayon $R$ de 9,9 mm. Sans glissement, l’avance d’une ligne est égale à la longueur de l’arc parcouru à sa périphérie.

$$\theta_{\mathrm{tambour}}=\frac{p}{R}$$

$$\theta_{\mathrm{tambour}}=\frac{25{,}4}{300\times 9{,}9}\ \mathrm{rad}$$

Le rouleau doit tourner de **0,00855 rad** par ligne, soit environ **0,490°**.

### Q5
#### Solution

Le moteur pas à pas tourne de **1,8° par pas entier**. La conversion en radians donne

$$\theta_{\mathrm{moteur}}=1{,}8\,\frac{\pi}{180}\ \mathrm{rad}$$

$$\boxed{\theta_{\mathrm{moteur}}\simeq 0{,}0314\ \mathrm{rad}}$$

### Q6
#### Solution

Pour obtenir une ligne par pas entier, le rapport des vitesses en valeur absolue est le rapport des angles parcourus pendant ce pas.

$$r=\frac{\omega_{\mathrm{tambour}}}{\omega_{\mathrm{moteur}}}$$

$$r=\frac{\theta_{\mathrm{tambour}}}{\theta_{\mathrm{moteur}}}$$

Avec les angles arrondis des Q4 et Q5, on obtient

$$r\simeq\frac{0{,}00855}{0{,}0314}$$

$$\boxed{r\simeq 0{,}2723}$$

Le facteur de réduction est son inverse.

$$i=\frac{1}{r}$$

$$\boxed{i\simeq 3{,}67}$$

Il faut donc **3,67 tours du moteur pour un tour du rouleau**.

### Q7
#### Solution

S1 désigne les engrenages à denture droite, S2 les poulies et la courroie crantées, S3 les poulies et la courroie poly-V. Le critère C4 évalue la simplicité de la chaîne pour le rapport de transmission recherché. Chaque case donne la note puis sa contribution après multiplication par le coefficient $K$.

```text
Critère                    K      S1       S2       S3
C1  Précision              3     1 → 3    4 → 12   2 → 6
C2  Silence                2     1 → 2    4 → 8    4 → 8
C3  Facilité de réglages   1     4 → 4    3 → 3    3 → 3
C4  Simplicité             1     4 → 4    3 → 3    3 → 3
Total pondéré                       13        26      20
```

On retient **S2, la transmission par courroie crantée**. Elle obtient la meilleure note en précision et fait jeu égal avec S3 en silence. Ses six points d’avance sur S3 proviennent de la précision, critère de poids maximal. L’engrènement des dents permet de synchroniser le rouleau avec le moteur.

## Commande du moteur pas à pas et de la tête d’impression

### Q8
#### Solution

En mode bipolaire, le courant demandé est de **420 mA par phase**, soit 0,42 A par enroulement alimenté.

### Q9
#### Solution

Une sortie du microcontrôleur peut fournir 30 mA. Le rapport entre le courant demandé par une phase et le maximum admissible sur une broche vaut

$$k_I=\frac{I_{\mathrm{phase}}}{I_{\mathrm{sortie,max}}}$$

$$k_I=\frac{420}{30}$$

Chaque phase demande **14 fois** le courant admissible d’une sortie. **Une interface de puissance est indispensable** pour alimenter les enroulements à partir des ordres logiques du microcontrôleur.

### Q10
#### Solution

```text
Grandeur                 Besoin      Limite absolue (DT18)
Courant par phase        0,42 A            2,0 A
Tension d’alimentation     24 V             36 V
```

Le circuit BD63847EFV fonctionne entre 19 et 28 V, avec un courant de sortie limité à 1,7 A par phase dans les conditions thermiques prévues par le constructeur. À 24 V et 0,42 A par phase, **l’interface convient** pour ces deux critères.

### Q11
#### Solution

Pour le fonctionnement au **seizième de pas**, les deux entrées de mode restent au niveau haut. Seule l’entrée `CW_CCW` change avec le sens. Le rotor parcourt alors 0,1125° par micropas, soit un pas entier en seize micropas.

```text
Sens de rotation    Mode 0    Mode 1    CW_CCW
Horaire              NL1       NL1        NL0
Trigonométrique      NL1       NL1        NL1
```

### Q12
#### Solution

Les deux signaux sont au repos à 1. La durée active se mesure entre le passage à 0 et le retour à 1.

- **`LATCH` actif à NL0 durant au moins 70 ns** (DT15) pour mémoriser les données d’une ligne.
- **`STROBE` actif à NL0 durant typiquement 2 ms** (DT14) pour chauffer les points sélectionnés et permettre la sublimation.

### Q13
#### Solution

Le compteur $n$ commence à 0. Les indices 0 à 289 sont envoyés sur `DATA IN 2` (290 valeurs), puis les indices 290 à 673 sur `DATA IN 1` (384 valeurs). Dans le DR2, les deux tests de dépassement sont donc $n>289$ et $n>673$.

```text
Début gestion_impression
    LATCH ← 1
    STROBE ← 1
    CLOCK ← 0
    n ← 0
    Tant que n ≤ 673 faire
        Si n ≤ 289 alors
            DATA IN 2 ← pixel[n]
        Sinon
            DATA IN 1 ← pixel[n]
        Fin si
        Attendre 20 ns
        CLOCK ← 1
        Attendre 10 ns
        CLOCK ← 0
        n ← n + 1
    Fin tant que
    LATCH ← 0
    Attendre 70 ns
    LATCH ← 1
    Attendre 50 ns
    STROBE ← 0
    Attendre 2 ms
    STROBE ← 1
Fin gestion_impression
```

Dans le DR2, la boucle émet **674 impulsions d’horloge**, dont 290 pour les données de la première plage et 384 pour celles de la seconde. Après le transfert série, une seule impulsion de `LATCH` valide la ligne en parallèle, puis `STROBE` commande l’impression.

Les 20 ns et 10 ns du DR2 sont les temps minimaux de préparation et de maintien de la donnée. Lors de l’exécution, il faut aussi respecter la limite de 16 MHz, le rapport cyclique de 50 % ± 5 % et les 50 ns au moins entre le dernier front d’horloge et l’activation de `LATCH` (DT15).

## Signal SLEEP et alimentation du ventilateur

### Q14
#### Solution

D’après les courbes de TD4, lorsque `SLEEP` vaut 5 V (NL1), U32 est alimenté et le ventilateur reçoit 12 V. Lorsque `SLEEP` vaut 0 V (NL0), la tension aux bornes du ventilateur tombe à environ 0 V. **Pour faire tourner le ventilateur, il faut donc placer `SLEEP` à NL1.**

### Q15
#### Solution

La ligne *Power current* indique un courant de **110 mA** pour le ventilateur, soit 0,110 A.

### Q16
#### Solution

Le régulateur linéaire U32 reçoit 24 V et fournit 12 V au ventilateur. En négligeant son courant propre, il dissipe la différence entre les puissances d’entrée et de sortie.

$$P_{\mathrm{U32}}=(U_e-U_s)I_{\mathrm{vent}}$$

$$P_{\mathrm{U32}}=(24-12)\times 0{,}110\ \mathrm{W}$$

**U32 dissipe 1,32 W** sous forme de chaleur.

### Q17
#### Solution

La figure 11 de DT17 donne, sans dissipateur, une résistance thermique jonction-air de 65 °C/W et une température maximale de jonction de 150 °C. La courbe *No Heatsink* fixe la puissance admissible à chaque température ambiante. À la limite, la jonction atteint sa température maximale.

$$T_j=T_a+\theta_{JA}P_{\mathrm{U32}}$$

On en déduit la température ambiante limite pour 1,32 W.

$$T_{a,\mathrm{lim}}=T_{j,\max}-\theta_{JA}P_{\mathrm{U32}}$$

$$T_{a,\mathrm{lim}}=(150-65\times 1{,}32)\,^\circ\mathrm{C}$$

$$\boxed{T_{a,\mathrm{lim}}=64{,}2\,^\circ\mathrm{C}}$$

**Aucun dissipateur supplémentaire n’est nécessaire** tant que l’ambiance au voisinage du composant reste en dessous de cette limite, dans les conditions de la figure. La marge thermique s’annule à la limite.

## Relevage de la tête d’impression

### Q18
#### Solution

La simulation mécanique donne pour la came un couple résistant maximal de **310 N·mm**, soit **0,310 N·m** en valeur absolue.

### Q19
#### Solution

L’entrée $e$ est l’arbre du moteur à courant continu, la sortie $s$ est la came. Le rapport des vitesses et le rendement de l’ensemble des deux réducteurs valent respectivement

$$r_{\mathrm{g}}=\frac{1}{19{,}225}\times\frac{1}{5}$$

$$r_{\mathrm{g}}=\frac{1}{96{,}125}$$

$$\eta_{\mathrm{g}}=0{,}72\times 0{,}80$$

$$\eta_{\mathrm{g}}=0{,}576$$

En régime de transmission de puissance, on a

$$\eta_{\mathrm{g}}=\frac{C_s\omega_s}{C_e\omega_e}$$

La vitesse de la came étant $r_{\mathrm{g}}$ fois celle du moteur, le couple moteur requis au maximum de charge vaut

$$C_{e,\mathrm{requis}}=\frac{C_{s,\max}r_{\mathrm{g}}}{\eta_{\mathrm{g}}}$$

$$C_{e,\mathrm{requis}}=\frac{310}{19{,}225\times 5\times 0{,}72\times 0{,}80}\ \mathrm{N\,mm}$$

$$\boxed{C_{e,\mathrm{requis}}\simeq 5{,}6\ \mathrm{N\,mm}}$$

Sur la courbe vitesse-couple de DT12, le point à 5,6 N·mm se situe dans la zone de fonctionnement continu. Il n’est pas trop éloigné du rendement optimal du moteur. **Le moteur proposé peut vaincre le couple résistant maximal.**

### Q20
#### Solution

Au couple moteur **moyen** de 3,5 N·mm, la courbe de vitesse $N$ de DT12 donne environ **4 700 tr/min**.

### Q21
#### Solution

La vitesse moyenne de la came se déduit du rapport des deux réducteurs.

$$N_s=r_{\mathrm{g}}N_e$$

$$N_s\simeq\frac{4\,700}{96{,}125}\ \mathrm{tr/min}$$

$$N_s\simeq 48{,}9\ \mathrm{tr/min}$$

La vitesse angulaire correspondante vaut

$$\omega_s=\frac{2\pi N_s}{60}$$

$$\omega_s\simeq 5{,}12\ \mathrm{rad/s}$$

La rotation de 90° correspond à un quart de tour. Avec $N_s$ en tours par minute, la durée de relevage en secondes vaut

$$T_4=\frac{90}{360}\,\frac{60}{N_s}$$

$$\boxed{T_4\simeq 0{,}307\ \mathrm{s}}$$

## Cadence d’impression en couleur simple face

### Q22
#### Solution

Dans l’algorigramme de DT7, les durées $T_1$ et $T_6$ interviennent une fois par carte. La séquence allant de $T_2$ à $T_5$ intervient cinq fois, une fois par panneau Y, M, C, K et O.

$$T_{\mathrm{cycle}}=T_1+5(T_2+T_3+T_4+T_5)+T_6$$

Pour la suite de l’étude, on reprend la durée $T_4=0{,}307\ \mathrm{s}$ calculée à la question 21. Avec les autres durées de DT7, on trouve

$$T_{\mathrm{cycle}}=\big[3{,}5+5(0{,}2+2+0{,}307+0{,}2)+2{,}5\big]\ \mathrm{s}$$

$$\boxed{T_{\mathrm{cycle}}=19{,}535\ \mathrm{s}}$$

### Q23
#### Solution

En régime répétitif, le nombre de cartes produites en une heure vaut

$$q=\frac{3\,600}{T_{\mathrm{cycle}}}$$

$$q=\frac{3\,600}{19{,}535}\ \mathrm{cartes/h}$$

$$\boxed{q\simeq 184{,}3\ \mathrm{cartes/h}}$$

On peut terminer **184 cartes en une heure**. La cadence calculée dépasse les 180 cartes par heure de DT2 de 2,4 %, dans la tolérance de ±10 %. **L’exigence est satisfaite** en couleur simple face.

## Capteur photoélectrique et freinage du tambour

### Q24
#### Solution

Relier l’anode de la diode émettrice (broche 1) au +5 V par la résistance de limitation R24. Relier sa cathode (2) et l’émetteur du phototransistor (3) à la masse du microcontrôleur. Le collecteur (4) est relié directement à l’entrée PD3 et rappelé au +5 V par R25 de 12 kΩ.

```text
       +5 V                         +5 V
         │                            │
        R24                      R25 (12 kΩ)
         │                            │
       1 (A)                          ├──── PD3
        DEL    ··· lumière ···>     4 (C)
       2 (K)                  phototransistor
         │                          3 (E)
         │                            │
         └─────────── 0 V ────────────┘
```

- **Faisceau reçu, PD3 à NL0.** Un éclairement suffisant sature le phototransistor. La tension du collecteur est proche de 0 V.
- **Faisceau interrompu, PD3 à NL1.** Le phototransistor est bloqué. R25 ramène le collecteur à +5 V.

### Q25
#### Solution

On installe un **frein à friction axiale sur la roue dentée R1**, en prise avec le tambour de ruban neuf T1. Le frein agit ainsi sur le tambour sans modifier la cassette standard. R1 tourne sur un axe fixe et s’appuie axialement sur une butée. Un patin garni, guidé en translation et immobilisé en rotation par le bâti, est poussé contre une face de R1 par un ressort de compression.

```text
              engrènement avec T1
                       │
bâti ┃ butée axiale ┃ R1 ║ patin ← ressort comprimé ┃ bâti
                       ↻      └─ guidage axial sur le bâti
```

Pour une face frottante, avec un effort normal $F_N$, un coefficient de frottement $\mu$ et un rayon moyen de contact $R_m$, le couple de freinage a pour module

$$C_f=\mu F_N R_m$$

Le couple s’oppose à la rotation de R1. La précharge du ressort est réglée pour **maintenir le ruban tendu et limiter le déroulement par inertie** tout en permettant l’avance commandée du ruban.

## Bilan

À **300 dpi**, la carte avance de **84,7 µm par ligne**. Avec la transmission crantée de facteur de réduction **3,67**, cette avance correspond à un pas entier du moteur. La tête reçoit **674 pixels** avant chaque impulsion de chauffage.

Le moteur de relevage peut fournir les **5,6 N·mm** requis. La durée de levée calculée est d’environ **0,307 s**. Avec cette durée, le cycle de **19,535 s** permet de dépasser les **180 cartes par heure** demandées. Le capteur fournit deux niveaux logiques distincts et le frein sur R1 maintient le ruban sous tension.
