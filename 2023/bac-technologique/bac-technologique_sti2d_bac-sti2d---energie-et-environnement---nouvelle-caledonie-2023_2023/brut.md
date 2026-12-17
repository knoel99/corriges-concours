# Bac technologique STI2D — Énergies et environnement · Nouvelle-Calédonie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8ab1f24dfeaa97326a84e4eeb06ad67e63318144#diff-499c88d6c986b72f68d762a3022061d0f088cfad61873a0b820324194f26dd99) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable dure 4 h. La partie commune porte sur le centre de tri multiflux de Morsbach (12 points, 2 h 30 indicatives). La partie spécifique Énergies et environnement étudie le chauffage de la serre pédagogique de Méthavalor (8 points, 1 h 30 indicative). Les deux parties sont indépendantes et se composent sur des copies séparées. Les documents réponses sont à rendre.

## Partie commune — Le centre de tri multiflux

L’étude porte sur le transport, la cadence des convoyeurs, la commande des trappes et la production photovoltaïque du centre.

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1

#### Solution

D’après le DT2, le centre reçoit 760 t de déchets par jour de collecte, à raison de cinq jours de collecte par semaine sur 52 semaines.

- **Total (100 %).** Le calcul $760 \times 5 \times 52$ donne **197 600 t/an**.
- **Déchets verts (26 %).** Le calcul $197\,600 \times 0{,}26$ donne **51 376 t/an**.
- **Recyclables (34 %).** Le calcul $197\,600 \times 0{,}34$ donne **67 184 t/an**.
- **Résiduels (40 %).** Le calcul $197\,600 \times 0{,}40$ donne **79 040 t/an**.

### Q1.2

#### Solution

La liaison entre l’usine de méthanisation et le camion, dans la figure 1, indique que le carburant utilisé est le **biométhane**.

### Q1.3

#### Solution

Dans le DT3, les barres orange donnent le bilan du transport et les barres bleues celui de la production. On reporte leur valeur signée, puis on additionne les deux contributions. Les valeurs de transport sont des lectures graphiques.

- **Collecte classique.** Le transport vaut environ $1{,}95 \times 10^6$ et la production vaut $0$. Le total vaut environ **$1{,}95 \times 10^6$**.
- **Collecte multiflux simultanée.** Le transport vaut environ $0{,}42 \times 10^6$ et la production vaut $-1{,}25 \times 10^6$. Le total vaut environ **$-0{,}83 \times 10^6$**.

Les valeurs sont exprimées en équivalents-jours d’un Européen moyen pour le cycle de 50 ans. La valeur de production multiflux figure déjà dans le DR1.

### Q1.4

#### Solution

Dans la simulation, le transport en multiflux mobilise environ un cinquième de l’énergie non renouvelable du transport classique. Le scénario combine la collecte des trois flux lors de la même tournée et l’utilisation d’un carburant renouvelable. Le crédit d’énergie non renouvelable de la phase de production dépasse la consommation associée au transport. **La collecte simultanée est avantageuse sur l’indicateur étudié.**

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1

#### Solution

Le rayon du sac assimilé à une sphère est la moitié du diamètre, soit 0,25 m.

$$V = \frac{4\pi R^3}{3}$$

$$V = \frac{4\pi(0{,}25)^3}{3}\,\mathrm{m^3}$$

$$\boxed{V \simeq 0{,}0654\,\mathrm{m^3}}$$

### Q2.2

#### Solution

À partir des 1 384 sacs théoriques annoncés dans le sujet, une majoration de 25 % donne

$$N = N_{\mathrm{th}}\left(1+\frac{25}{100}\right)$$

$$N = 1\,384 \times 1{,}25$$

La capacité estimée est de **1 730 sacs par remorque**. Le sujet fixe à 1 800 sacs la capacité à retenir pour la suite.

### Q2.3

#### Solution

Sur la figure 2, deux sacs orange successifs sont distants de 1,5 m. Pour que le second sac passe au même point au plus 5 s après le premier, la vitesse minimale vaut

$$v_{\min} = \frac{d}{\Delta t}$$

$$v_{\min} = \frac{1{,}5}{5}\,\mathrm{m\,s^{-1}}$$

Il faut donc **au moins 0,30 m/s** sur une ligne.

### Q2.4

#### Solution

D’après le DT5, la vis fait avancer les sacs d’un pas $p$ par tour. À partir de la vitesse de sortie $n$ en tours par minute, la vitesse d’avance vaut

$$v = p\frac{n}{60}$$

Le pas est de 0,510 m. On compare les vitesses d’avance à 0,30 m/s.

- **Modèle 1.** Le produit $0{,}510 \times 37/60$ donne **0,3145 m/s**, une vitesse suffisante.
- **Modèle 2.** Le produit $0{,}510 \times 27/60$ donne **0,2295 m/s**, une vitesse insuffisante.

**Le modèle 1 de la figure 2, NORD SK 9052.1 AZBH 132 LH/4 TF, respecte la vitesse minimale.**

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

### Q3.1

#### Solution

Une trappe ouverte laisse tomber le sac dans le convoyeur qui mène au bac associé. La fermeture de toutes les trappes place donc les cinq chaînes dans **un état initial connu**. Chaque sac poursuit son trajet jusqu’à l’ouverture commandée après la reconnaissance de sa couleur.

### Q3.2

#### Solution

Le bloc « poste de contrôle » du DT6 associe l’adresse **`$00`** à l’envoi à toutes les chaînes. Sur le DR2, cette valeur complète le champ « adresse ». La donnée `$15` commande la fermeture de toutes les trappes.

### Q3.3

#### Solution

Le DR2 se complète à l’aide du DT6.

- **Chaîne nº 3**, désignée par l’adresse `$30`.
- **Trappe des sacs orange**, désignée par la donnée `$01`.
- **Ouverture**, sens de manœuvre associé à cette donnée.
- **Oui** à la ligne « Objectif de tri atteint ». Le sac orange est dirigé vers le bac correspondant.

### Q3.4

#### Solution

Un bit de début, huit bits de données, un bit de parité et un bit de fin donnent **11 bits transmis pour un octet**. Sur le DR3, entourer les huit cases situées entre `start` et `parité`, dans l’ordre temporel **`1 0 0 0 1 0 0 0`**.

### Q3.5

#### Solution

La largeur indiquée sur le DR3 correspond à un bit de durée 104,16 µs. Le débit binaire $D$ est l’inverse de la durée $T_b$ d’un bit.

$$D = \frac{1}{T_b}$$

$$D = \frac{1}{104{,}16 \times 10^{-6}}\,\mathrm{bit\,s^{-1}}$$

On obtient **environ 9 600 bit/s**, conformément à la configuration, compte tenu de la précision de la durée affichée.

### Q3.6

#### Solution

La durée de transmission d’un octet avec ses bits d’encadrement et de parité vaut

$$T_{\mathrm{octet}} = 11T_b$$

$$T_{\mathrm{octet}} = 11 \times 104{,}16\,\mathrm{\mu s}$$

$$\boxed{T_{\mathrm{octet}} \simeq 1{,}146\,\mathrm{ms}}$$

### Q3.7

#### Solution

L’octet de données contient deux bits à 1. Ce nombre est déjà pair. Le **bit de parité vaut 0**. Sur le DR3, prolonger le niveau bas pendant la case « parité », puis remonter au niveau haut à l’entrée du bit de stop.

### Q3.8

#### Solution

La figure 4 donne l’ordre de transmission du bit 0 au bit 7. Le tableau du DR3 s’écrit du bit 7 au bit 0.

De gauche à droite dans les cases « Valeur binaire » du DR3, inscrire **`0 0 0 1 0 0 0 1`**.

Les deux groupes de quatre bits sont `0001` et `0001`, chacun de valeur 1. L’octet **`00010001` vaut `$11` en hexadécimal**.

### Q3.9

#### Solution

D’après le DT6, `$11` est l’ordre de **fermeture de la trappe des sacs orange**. Pour le sac bleu qui arrive sur la chaîne nº 3, cet ordre est cohérent avec la nécessité de laisser la trappe orange fermée.

Le contrôle de parité accepte l’octet représenté et détecterait une inversion isolée. Toute inversion d’un nombre impair de bits parmi les huit bits de données et le bit de parité est détectée. Un nombre pair d’inversions conserve la parité.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1

#### Solution

Dans le DR4, l’entrée des panneaux est l’**énergie solaire rayonnante**. Les panneaux standard la convertissent en énergie électrique en courant continu (DC), avec un rendement de **15 %** (DT7). Le deuxième bloc est « Convertir l’énergie électrique DC en énergie électrique AC » et l’élément associé est l’**onduleur**, de rendement 96 %. L’électricité en courant alternatif (AC) est ensuite injectée sur le réseau Enedis. Le compteur mesure l’énergie injectée en kWh pour établir la recette de la vente.

$$\eta_{\mathrm{global}} = \eta_{\mathrm{panneaux}}\eta_{\mathrm{onduleur}}$$

$$\eta_{\mathrm{global}} = 0{,}15 \times 0{,}96$$

Le rendement global de la chaîne simplifiée est donc **14,4 %**.

### Q4.2

#### Solution

La ligne « Annual » de la colonne « AC Energy » du DT8 donne **48 575 kWh produits et revendus par an**. La recette annuelle $G_{\mathrm{an}}$ est le produit de l’énergie annuelle et du tarif de vente $c$.

$$G_{\mathrm{an}} = E_{\mathrm{an}}c$$

Avec 0,19 € par kWh, la vente rapporte **9 229,25 € par an**. Pour un investissement initial $I$ de 150 000 €, le temps de retour simple vaut

$$t_{\mathrm{retour}} = \frac{I}{G_{\mathrm{an}}}$$

$$t_{\mathrm{retour}} = \frac{150\,000}{9\,229{,}25}\,\mathrm{an}$$

Le temps de retour est d’environ **16,3 ans**.

### Q4.3

#### Solution

Avec le facteur d’émission $f$ de 80 g de CO₂ par kWh donné par le sujet, la masse de CO₂ évitée par an vaut

$$m_{\mathrm{CO_2}} = E_{\mathrm{an}}f$$

$$m_{\mathrm{CO_2}} = 48\,575 \times 80\,\mathrm{g\,an^{-1}}$$

L’économie est de **3 886 kg de CO₂ par an**, soit environ **3,9 t/an**.

### Q4.4

#### Solution

**L’installation présente un intérêt économique si elle peut fonctionner au-delà d’environ 16,3 ans**, au tarif et au niveau de production retenus. Ce temps de retour simple repose sur la recette de revente et l’investissement initial. **Sur le plan environnemental**, l’électricité solaire se substitue à une production d’électricité qui émettrait environ **3,9 tonnes de CO₂ par an** d’après le facteur fourni.

## Partie spécifique — Serre pédagogique

L’étude vérifie la puissance de chauffage récupérable à Méthavalor, puis l’effet de la régulation sur la température intérieure.

## Partie A — L’intérêt environnemental de la solution de cogénération et de l’échangeur de chaleur est-il vérifié ?

### QA.1

#### Solution

Le principal flux d’énergie récupéré sur le site pour la serre est **la chaleur du groupe de cogénération**, produite à partir du biogaz issu des biodéchets (DTS3). En Lorraine, la serre tropicale permet de cultiver et de faire découvrir des plantes qui demandent une ambiance chaude et très humide (DTS1). La chaleur disponible sur place couvre le besoin important de chauffage de cette serre.

### QA.2

#### Solution

Sur le DRS1, le moteur thermique reçoit le **biogaz** (puissance chimique du combustible, 1 719 kW). Il transmet une **puissance mécanique de rotation** à l’alternateur, qui délivre une **puissance électrique** de 727 kW. Les 706 kW de puissance thermique utile sont dirigés vers l’échangeur principal. La flèche sortant du cadre du groupe représente les **pertes thermiques non récupérées**, dissipées dans l’environnement.

### QA.3

#### Solution

Le bilan à la frontière du groupe tient compte des deux puissances utiles.

$$P_{\mathrm{pertes}} = P_{\mathrm{comb}} - P_{\text{élec}} - P_{\mathrm{th}}$$

$$P_{\mathrm{pertes}} = (1\,719-727-706)\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{pertes}} = 286\,\mathrm{kW}}$$

$$\eta_{\mathrm{cog}} = \frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\mathrm{comb}}}$$

$$\eta_{\mathrm{cog}} = \frac{727+706}{1\,719}$$

$$\boxed{\eta_{\mathrm{cog}} \simeq 83{,}4\,\%}$$

### QA.4

#### Solution

Pour chaque filière, la puissance à fournir par le combustible est la puissance utile divisée par le rendement.

$$P_{\mathrm{comb}} = \frac{P_{\mathrm{utile}}}{\eta}$$

- **Centrale électrique.** Le quotient $727/0{,}50$ donne **1 454 kW** à l’entrée.
- **Chaudière.** Le quotient $706/0{,}93$ donne environ **759 kW** à l’entrée.
- **Total à reporter sur le DRS2.** La somme des deux puissances donne environ **2 213 kW**.

Le rendement global des filières séparées est d’environ 65 %, contre 83,4 % en cogénération. Pour les mêmes puissances utiles, la cogénération économise **environ 494 kW de puissance du combustible, soit 22 %**. Elle valorise le biogaz issu des biodéchets. À combustible comparable, la baisse de consommation réduit les rejets associés.

### QA.5

#### Solution

Dans le DTS3, **l’échangeur de chaleur principal** transfère la chaleur du circuit chaud de récupération du moteur vers le circuit d’eau à chauffer. Les deux fluides restent dans des circuits distincts.

### QA.6

#### Solution

Le DTS4 donne une puissance thermique en entrée de 706,31 kW et une efficacité de 95 % pour l’échangeur principal.

$$P_{\mathrm{utile}} = \eta_{\text{éch}}P_{\text{entrée}}$$

$$P_{\mathrm{utile}} = 0{,}95 \times 706{,}31\,\mathrm{kW}$$

La puissance utile en sortie de l’échangeur principal est d’environ **671 kW**. Une part de 87,23 kW est affectée au digesteur. La puissance disponible au niveau de l’émetteur de la serre vaut

$$P_{\text{émetteur}} = P_{\mathrm{utile}} - P_{\mathrm{digesteur}}$$

$$P_{\text{émetteur}} = (0{,}95 \times 706{,}31-87{,}23)\,\mathrm{kW}$$

$$\boxed{P_{\text{émetteur}} \simeq 584\,\mathrm{kW}}$$

### QA.7

#### Solution

Le DTS2 donne des déperditions de 389 kW pour le verre double vitrage et de 412 kW pour le polycarbonate. Le polycarbonate est donc le matériau le plus défavorable dans cette simulation.

Dans le DRS3, inscrire **412 kW** à la ligne « Puissance thermique nécessaire » et **environ 584 kW** à la ligne « Puissance thermique disponible ».

La puissance disponible excède les déperditions d’environ 172 kW. **La chaleur récupérée via l’échangeur suffit à chauffer la serre dans le cas étudié.**

## Partie B — La stabilité de la régulation de température de la serre pédagogique est-elle vérifiée ?

### QB.1

#### Solution

Sur le DRS4, tracer **une horizontale à 28 °C** de janvier à décembre. La température intérieure sans chauffage suit les variations saisonnières de la température extérieure et lui reste supérieure sur les douze points. L’écart entre l’intérieur et l’extérieur varie de 2,2 °C en mars à 16,7 °C en juillet. La température intérieure est inférieure à la consigne sauf en juillet (32 °C) et en août (30 °C).

Le plus grand écart avec la consigne se produit en janvier, où la température intérieure sans chauffage est de 0 °C.

$$\Delta T_{\max} = (28-0)\,^\circ\mathrm{C}$$

L’écart maximal est de **28 °C**. Sans régulation, la consigne est loin d’être tenue sur l’ensemble de l’année.

### QB.2

#### Solution

Selon le DTS5, le DTTH fonctionne entre −40 °C et +60 °C, ce qui inclut les 28 °C demandés. Le boîtier est **IP65**. D’après le DTS6, le chiffre 6 indique l’étanchéité à la poussière et le chiffre 5 la protection contre les jets d’eau provenant de toutes les directions.

La plage de mesure s’étend de 0 à 100 % d’humidité relative (HR). La fiche fixe l’humidité ambiante admissible à **90 % HR au maximum, sans condensation**. **La température et la protection contre les jets conviennent. Un boîtier directement exposé aux 98 % HR annoncés au DTS1 serait hors des conditions d’utilisation spécifiées.**

### QB.3

#### Solution

Inscrire **28 °C** comme consigne dans les deux schémas du DRS5. Le comparateur reçoit la consigne sur l’entrée `+` et la température intérieure $T_i$ sur l’entrée `−`.

$$\varepsilon = T_{\mathrm{consigne}}-T_i$$

- **En hiver**, le domaine admissible correspond à $\varepsilon \leq +1\,^\circ\mathrm{C}$. Sous 27 °C, on a **$\varepsilon > +1\,^\circ\mathrm{C}$**, ce qui demande davantage de chauffage.
- **En été**, le domaine admissible correspond à $\varepsilon \geq -1\,^\circ\mathrm{C}$. Au-dessus de 29 °C, on a **$\varepsilon < -1\,^\circ\mathrm{C}$**, ce qui demande de réduire ou de couper le chauffage.

### QB.4

#### Solution

Sur le DRS6, entourer **le bloc à pictogramme de boucle à deux seuils placé juste après le comparateur $\Sigma$**. Il commande la bascule du chauffage.

- **Scénario nº 1 (±0,1 °C).** La température simulée reste très proche de 28 °C, entre environ 27,9 et 28,1 °C. Le chauffage commute très fréquemment.
- **Scénario nº 2 (±1 °C).** La température simulée oscille entre environ 27 et 29 °C. Le chauffage commute nettement moins souvent.

**Retenir le scénario nº 2, à ±1 °C.** Il respecte la plage de température demandée dans la simulation et réduit les cycles marche-arrêt, donc les sollicitations des équipements. Le nombre de commutations renseigne sur l’usure. L’énergie consommée se détermine à partir de la puissance et des durées de marche.

### QB.5

#### Solution

**L’association de la récupération de chaleur et de la régulation présente un double intérêt.** Sur le plan environnemental, elle valorise une chaleur disponible sur le site et limite le recours à un chauffage d’appoint. Sur le plan économique, elle évite l’achat de l’énergie de chauffage que fournit la récupération. La régulation adapte le chauffage aux besoins et le réglage retenu limite les commutations, ce qui peut réduire les coûts d’entretien.

## Bilan

Sur le site de Morsbach, le tri des biodéchets permet de relier la collecte à la production de biométhane et au chauffage de la serre. La toiture fournit un flux d’électricité distinct, valorisé par la revente. Pour la serre, la puissance thermique disponible permet de couvrir les déperditions simulées, tandis que le réglage du chauffage détermine les variations autour de la consigne et la fréquence des commutations.
