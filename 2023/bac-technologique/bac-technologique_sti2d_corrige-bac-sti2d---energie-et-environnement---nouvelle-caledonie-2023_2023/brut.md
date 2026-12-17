# Bac technologique STI2D — Énergies et environnement — Nouvelle-Calédonie 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/58ecbca1b008090c430b128243c0d45305ce70e2#diff-a9b7f51e060a585bc1ea5bccff4fc0ded4892e8119e78e54ee046046d7dea925) |

## Présentation du sujet

À Morsbach, le Sydeme collecte les sacs de trois couleurs en une seule tournée, puis les sépare au centre de tri. Les biodéchets alimentent l’unité de méthanisation Méthavalor. La partie commune étudie le bilan de la collecte, la cadence des convoyeurs, la commande des trappes et la production photovoltaïque. La partie spécifique porte sur le chauffage et la régulation d’une serre pédagogique de 200 m².

Les deux parties de cette épreuve de 4 h sont indépendantes. Le sujet conseille de consacrer 2 h 30 à la partie commune (12 points) et 1 h 30 à la partie spécifique (8 points).

## Partie commune — Le centre de tri multiflux

## Partie 1 — La collecte multiflux simultanée présente-t-elle un intérêt environnemental ?

### Q1.1
#### Solution

D’après le DT2, la masse journalière $m_j$ est de 760 t. Le site reçoit les collectes $N_j$ jours par an, à raison de 5 jours par semaine pendant 52 semaines.

$$
M=m_j N_j
$$

$$
M=760\times 5\times 52
$$

$$
\boxed{M=197\,600\ \mathrm{t/an}}
$$

Pour chaque flux de proportion $p$, la masse vaut $pM$. On complète le DR1 ainsi.

| Flux | Part | Calcul | Masse annuelle (t) |
|---|---:|---:|---:|
| Ensemble | 100 % | $760\times 5\times 52$ | **197 600** |
| Biodéchets, sacs verts | 26 % | $0{,}26\times 197\,600$ | **51 376** |
| Recyclables, sacs orange | 34 % | $0{,}34\times 197\,600$ | **67 184** |
| Résiduels, sacs bleus | 40 % | $0{,}40\times 197\,600$ | **79 040** |

### Q1.2
#### Solution

La figure 1 indique que l’usine de méthanisation alimente les camions en **biométhane**.

### Q1.3
#### Solution

Les valeurs du DT3 sont des lectures graphiques approchées sur **50 ans**, en jours équivalents de consommation d’énergie non renouvelable d’un Européen moyen. Le total du DR1 est la somme algébrique des deux phases.

| Collecte | Transport | Production | Total sur le cycle de vie |
|---|---:|---:|---:|
| Classique | 1 950 000 | 0 | **1 950 000** |
| Multiflux simultanée | 400 000 | −1 250 000 | **−850 000** |

La valeur négative de la production traduit la consommation d’énergie non renouvelable évitée grâce au biocarburant.

### Q1.4
#### Solution

Le ramassage simultané réduit le nombre de tournées. Pour la seule phase de transport, la baisse relative de consommation vaut

$$
r=\frac{C_{\mathrm{classique}}-C_{\mathrm{multiflux}}}{C_{\mathrm{classique}}}.
$$

$$
r=\frac{1\,950\,000-400\,000}{1\,950\,000}
$$

La consommation liée au transport diminue donc d’environ **80 %**. Le biocarburant produit permet d’économiser plus d’énergie non renouvelable que le transport n’en consomme. **Le bilan est donc favorable au multiflux sur l’indicateur d’énergie non renouvelable.** Le crédit net atteint environ 850 000 jours équivalents, contre une consommation d’environ 1 950 000 jours pour la collecte classique.

## Partie 2 — L’exigence de cadence du centre de tri multiflux est-elle vérifiée ?

### Q2.1
#### Solution

Le rayon du sac sphérique vaut la moitié du diamètre de 50 cm, soit $R=0{,}25\ \mathrm{m}$.

$$
V=\frac{4\pi R^3}{3}
$$

$$
V=\frac{4\pi\times 0{,}25^3}{3}
$$

$$
\boxed{V\simeq 0{,}065\ \mathrm{m^3}}
$$

Le volume maximal d’un sac est donc d’environ **65 L**.

### Q2.2
#### Solution

La remorque de 90 m³ contient théoriquement 1 384 sacs d’après l’énoncé. Les sacs étant déformables et partiellement remplis, on majore cet effectif de 25 %. Pour un taux de majoration $t$, le nombre estimé est

$$
N=N_{\mathrm{th}}(1+t).
$$

$$
N=1\,384\times 1{,}25
$$

$$
\boxed{N=1\,730\ \text{sacs par remorque}}
$$

### Q2.3
#### Solution

Pour la suite, l’énoncé fixe le chargement à 1 800 sacs. Sur chaque ligne, deux sacs orange successifs sont distants de $d=1{,}5\ \mathrm{m}$ (figure 2). Le débit minimal d’un sac orange toutes les 5 s, soit 0,20 sac/s par ligne, impose de parcourir cette distance en 5 s au plus.

$$
v_{\min}=\frac{d}{\Delta t_{\max}}
$$

$$
v_{\min}=\frac{1{,}5}{5}\ \mathrm{m\cdot s^{-1}}
$$

$$
\boxed{v_{\min}=0{,}30\ \mathrm{m\cdot s^{-1}}}
$$

### Q2.4
#### Solution

La figure 2 désigne le **NORD SK 9052.1 AZBH 132 LH/4 TF**, modèle 1 du DT5. Pour un pas $p$ de 0,510 m et une vitesse de sortie $n$ de 37 tr/min, la vis assure une vitesse d’avance

$$
v=\frac{pn}{60}.
$$

$$
v=\frac{0{,}510\times 37}{60}
$$

$$
\boxed{v=0{,}3145\ \mathrm{m\cdot s^{-1}}}
$$

Cette vitesse dépasse le minimum de 0,30 m/s. **Le motoréducteur installé satisfait l’exigence de cadence.** Le modèle 2, limité à 0,2295 m/s, serait insuffisant.

## Partie 3 — La communication avec les chaînes de tri est-elle vérifiée ?

## Étude de la technologie de communication

### Q3.1
#### Solution

Une trappe restée ouverte pourrait laisser tomber le premier sac dans un bac d’une autre couleur avant son aiguillage. **Fermer toutes les trappes des cinq chaînes à l’initialisation** impose un état de départ connu.

### Q3.2
#### Solution

Le DT6 attribue **l’adresse de diffusion `X00`** à l’ensemble des chaînes. Avec le préfixe hexadécimal `X` admis par le DT6, la trame du DR2 est la suivante.

| Début | Adresse | Fonction | Donnée | Contrôle | Fin |
|---|---|---|---|---|---|
| start | `X00` | `X10` | `X15` | `XX` | end |

La donnée `X15` demande la fermeture de toutes les trappes.

### Q3.3
#### Solution

Dans le second message du DR2, l’adresse est `X30`, la fonction `X06` et la donnée `X01`. Le DT6 donne les correspondances suivantes.

| Rubrique du DR2 | Réponse |
|---|---|
| Chaîne concernée | N° 3, adresse `X30` |
| Trappe associée | Sacs orange, bloc 3.1 |
| Sens de manœuvre | Ouverture, donnée `X01` |
| Objectif atteint | **Oui** |

Le sac orange détecté chute sur le convoyeur qui dessert le bac des recyclables.

## Étude de la fiabilité de la communication — Décodage d’une trame Modbus

### Q3.4
#### Solution

Le caractère RTU comporte un bit de départ, huit bits de données, un bit de parité et un bit d’arrêt.

$$
N=1+8+1+1
$$

$$
\boxed{N=11\ \text{bits}}
$$

Sur le DR3, on entoure les **huit intervalles qui suivent le bit de départ**, du bit 0 au bit 7. Les niveaux lus dans l’ordre d’émission sont `1 0 0 0 1 0 0 0`.

### Q3.5
#### Solution

Le DR3 donne la durée d’un bit, $T_b=104{,}16\ \mathrm{\mu s}$. Le débit binaire vaut

$$
D=\frac{1}{T_b}.
$$

$$
D=\frac{1}{104{,}16\times 10^{-6}}\ \mathrm{bit\cdot s^{-1}}
$$

$$
\boxed{D\simeq 9\,600\ \mathrm{bit\cdot s^{-1}}}
$$

Un symbole transporte ici un bit. **La transmission est conforme au réglage de 9 600 bauds.**

### Q3.6
#### Solution

La durée de transmission d’un octet avec ses bits d’encadrement et de contrôle est

$$
T_{\mathrm{car}}=N T_b.
$$

$$
T_{\mathrm{car}}=11\times 104{,}16\ \mathrm{\mu s}
$$

On obtient **1 145,76 µs**, soit environ **1,146 ms**.

### Q3.7
#### Solution

Les bits de données 0 et 4 valent 1. Leur nombre est déjà pair. **Le bit de parité vaut 0.** Sur le DR3, le tracé reste au niveau bas pendant la case de parité, puis remonte à 1 au début du bit d’arrêt.

### Q3.8
#### Solution

Le bit 0 est émis le premier. Dans le tableau du DR3, il s’inscrit à droite.

| Rang du bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| Valeur | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

Chaque groupe de quatre bits `0001` vaut 1. L’octet **`0001 0001` en binaire** s’écrit **`X11` en hexadécimal**.

### Q3.9
#### Solution

Sur la chaîne n° 3, `X11` commande la **fermeture de la trappe des sacs orange** (DT6). À l’arrivée du sac bleu, cet ordre l’empêche de tomber dans le bac orange. **L’ordre reçu est cohérent et la parité est correcte.** La parité détecte un nombre impair d’inversions parmi les données et le bit de parité. Deux inversions peuvent passer inaperçues.

## Partie 4 — Les intérêts économiques et environnementaux des panneaux photovoltaïques sont-ils justifiés ?

### Q4.1
#### Solution

La chaîne du DR4 se lit de la toiture vers le réseau.

| Élément | Fonction | Sortie |
|---|---|---|
| Modules photovoltaïques standard, 15 % | Convertir l’énergie solaire | Énergie électrique en courant continu (DC) |
| Onduleur, 96 % | Adapter l’énergie électrique au réseau | Énergie électrique en courant alternatif (AC), 400 V, 50 Hz |
| Compteur d’énergie | Mesurer l’énergie injectée | Énergie livrée au réseau Enedis, comptabilisée en kWh |

Le relevé du compteur sert à **calculer la rémunération du Sydeme** pour l’énergie vendue. Le rendement des deux conversions en série est

$$
\eta_{\mathrm{global}}=\eta_{\mathrm{modules}}\eta_{\mathrm{onduleur}}.
$$

$$
\eta_{\mathrm{global}}=0{,}15\times 0{,}96
$$

$$
\boxed{\eta_{\mathrm{global}}=14{,}4\,\%}
$$

### Q4.2
#### Solution

La ligne annuelle de la colonne « AC Energy » du DT8 donne **48 575 kWh vendus par an**. Avec le tarif $p$ de 0,19 €/kWh, la recette annuelle vaut

$$
G=E_{\mathrm{an}}p.
$$

$$
G=48\,575\times 0{,}19\ \text{euros/an}
$$

$$
\boxed{G=9\,229{,}25\ \text{euros/an}}
$$

Pour un investissement initial $I$ de 150 000 €, le temps de retour simple est

$$
t_r=\frac{I}{G}.
$$

$$
t_r=\frac{150\,000}{9\,229{,}25}\ \text{ans}
$$

$$
\boxed{t_r\simeq 16{,}25\ \text{ans}}
$$

Il faut donc environ **16 ans et 3 mois**, à recette constante et hors frais d’exploitation.

### Q4.3
#### Solution

Le facteur d’émission donné est de 80 g de CO₂ par kWh, soit $f=0{,}080\ \mathrm{kg/kWh}$.

$$
m_{\mathrm{CO_2}}=E_{\mathrm{an}}f
$$

$$
m_{\mathrm{CO_2}}=48\,575\times 0{,}080\ \mathrm{kg}
$$

L’économie annuelle estimée est de **3 886 kg de CO₂**, soit **3,886 t**.

### Q4.4
#### Solution

Les 216 panneaux valorisent 420 m² de toiture et permettent d’éviter **environ 3,9 t de CO₂ par an** selon le facteur fourni. L’intérêt environnemental est établi sur ce critère. La revente rapporte environ 9 229 € par an. **L’intérêt économique dépend de la durée d’exploitation et des frais engagés**, car il faut déjà plus de 16 ans de recettes brutes pour couvrir l’investissement initial.

## Partie spécifique — Énergies et environnement — Serre pédagogique

## Partie A — L’intérêt environnemental de la solution de cogénération et de l’échangeur de chaleur est-il vérifié ?

### QA.1
#### Solution

Le flux principal fourni à la serre est **la chaleur récupérée sur le groupe de cogénération** de Méthavalor. Elle permet de recréer en Lorraine un milieu chaud et humide. Les élèves peuvent ainsi cultiver et observer des espèces tropicales qui supporteraient mal l’hiver local et découvrir comment les biodéchets contribuent au chauffage de la serre.

### QA.2
#### Solution

Les indications à porter sur le DRS1 sont les suivantes.

| Emplacement | Flux ou grandeur |
|---|---|
| Entrée du moteur thermique | **Biogaz** issu du digesteur, puissance chimique de 1 719 kW |
| Arbre entre le moteur et l’alternateur | **Puissance mécanique** |
| Sortie de l’alternateur | **Puissance électrique** de 727 kW |
| Départ vers l’échangeur principal | **Puissance thermique récupérée** de 706 kW |
| Flèche sortant du groupe vers le bas | **Pertes thermiques et mécaniques** |

### QA.3
#### Solution

Le groupe fournit deux puissances utiles, l’une électrique et l’autre thermique. Le bilan donne

$$
P_{\mathrm{pertes}}=P_{\text{entrée}}-P_{\text{élec}}-P_{\mathrm{th}}.
$$

$$
P_{\mathrm{pertes}}=(1\,719-727-706)\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{pertes}}=286\ \mathrm{kW}}
$$

Le rendement global tient compte des deux productions.

$$
\eta=\frac{P_{\text{élec}}+P_{\mathrm{th}}}{P_{\text{entrée}}}
$$

$$
\eta=\frac{727+706}{1\,719}
$$

$$
\boxed{\eta\simeq 83{,}4\,\%}
$$

### QA.4
#### Solution

À production utile identique, chaque filière séparée demande une puissance de combustible $P_{\mathrm{comb}}=P_{\mathrm{utile}}/\eta$. Le DRS2 se complète ainsi.

| Filière | Puissance utile | Rendement | Puissance du combustible |
|---|---:|---:|---:|
| Centrale électrique | 727 kW | 50 % | $727/0{,}50$, soit **1 454 kW** |
| Chaudière | 706 kW | 93 % | $706/0{,}93$, soit **environ 759 kW** |
| Total des deux filières | 1 433 kW | Environ 65 % | **Environ 2 213 kW** |
| Cogénération | 1 433 kW | 83,4 % | **1 719 kW** |

La réduction de puissance de combustible est

$$
\Delta P=P_{\text{séparé}}-P_{\text{cogénération}}.
$$

$$
\boxed{\Delta P\simeq 494\ \mathrm{kW}}
$$

Rapportée aux 2 213 kW de référence, l’économie est de **22,3 %**. À durée égale, la valorisation de la chaleur du moteur réduit l’énergie consommée sous forme de combustible. Elle peut réduire le recours aux énergies fossiles selon les sources remplacées.

### QA.5
#### Solution

**L’échangeur de chaleur** transfère de l’énergie thermique du fluide chaud du circuit moteur au fluide plus froid du circuit de chauffage, sans mélanger les deux fluides.

### QA.6
#### Solution

Le DTS4 donne une puissance thermique d’entrée de 706,31 kW et une efficacité $e$ de 95 %.

$$
P_{\mathrm{utile}}=eP_{\text{entrée}}
$$

$$
P_{\mathrm{utile}}=0{,}95\times 706{,}31\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{utile}}\simeq 671\ \mathrm{kW}}
$$

La branche du digesteur prélève 87,23 kW. Il reste à l’émetteur de la serre

$$
P_{\mathrm{serre}}=P_{\mathrm{utile}}-P_{\mathrm{digesteur}}.
$$

$$
P_{\mathrm{serre}}=(670{,}9945-87{,}23)\ \mathrm{kW}
$$

$$
\boxed{P_{\mathrm{serre}}\simeq 584\ \mathrm{kW}}
$$

### QA.7
#### Solution

Le DTS2 donne 389 kW de déperditions avec le double vitrage et 412 kW avec le polycarbonate. **Le polycarbonate est le cas le plus défavorable.**

| Grandeur du DRS3 | Puissance |
|---|---:|
| Besoin maximal de chauffage | 412 kW |
| Puissance disponible à l’émetteur | 584 kW |

La marge $P_{\mathrm{serre}}-P_{\mathrm{besoin}}$ est d’environ **172 kW**. **La récupération suffit à chauffer la serre sans appoint payant** dans les conditions étudiées.

## Partie B — La stabilité de la régulation de température de la serre pédagogique est-elle vérifiée ?

### QB.1
#### Solution

Sur le DRS4, la consigne est une **droite horizontale à 28 °C de janvier à décembre**. Sans chauffage, la température intérieure suit les variations extérieures en restant au-dessus de la température extérieure. En janvier, il fait 0 °C dans la serre pour −3,7 °C dehors. En juillet et en août, la serre atteint respectivement 32 °C et 30 °C. L’écart intérieur–extérieur se creuse en été, passant de 3,7 °C en janvier à 16,7 °C en juillet, où la température extérieure est de 15,3 °C.

L’écart absolu maximal à la consigne se produit en janvier.

$$
\Delta T_{\max}=\lvert T_{\mathrm{consigne}}-T_{i,\mathrm{janvier}}\rvert
$$

$$
\boxed{\Delta T_{\max}=28\ ^\circ\mathrm{C}}
$$

L’excès atteint 4 °C en juillet. Il faut donc réguler le chauffage en hiver et limiter la surchauffe en été.

### QB.2
#### Solution

Le DTTH accepte une température ambiante de −40 à +60 °C, ce qui couvre 28 °C. Son boîtier **IP65** est étanche aux poussières (6) et protégé contre les jets d’eau de toutes directions (5). **L’exigence de protection contre les jets est satisfaite.**

Le DTS5 limite toutefois l’humidité ambiante admissible à **90 % d’humidité relative sans condensation**. La plage de mesure s’étend à 100 %, mais les 98 % prévus par le DTS1 dépassent la limite d’utilisation du boîtier. Son exposition directe à cette ambiance n’est donc pas validée.

### QB.3
#### Solution

Dans les deux boucles du DRS5, **la consigne est de 28 °C**. Le transmetteur renvoie la température intérieure $T_i$ sur l’entrée négative du comparateur.

$$
\varepsilon=T_{\mathrm{consigne}}-T_i
$$

| Situation | Condition à inscrire | Température correspondante | Action attendue |
|---|---|---|---|
| Hiver, déperditions | $\varepsilon>+1\,^\circ\mathrm{C}$ | $T_i<27\,^\circ\mathrm{C}$ | Demander du chauffage |
| Été, apports thermiques | $\varepsilon<-1\,^\circ\mathrm{C}$ | $T_i>29\,^\circ\mathrm{C}$ | Couper le chauffage |

### QB.4
#### Solution

Sur le DRS6, il faut entourer **le bloc au symbole de boucle rectangulaire fléchée, juste à la sortie du sommateur** $\Sigma$. Ce bloc commande l’interrupteur du chauffage.

| Simulation du DTS7 | Seuils autour de 28 °C | Comportement |
|---|---|---|
| 1, réglage à ±0,1 °C | 27,9 et 28,1 °C | Très faible variation de température, commutations très fréquentes |
| 2, réglage à ±1 °C | 27 et 29 °C | Variation admise, cycles plus longs et moins de commutations |

Les deux simulations respectent la plage demandée. **Le scénario 2 est préférable** car il limite les sollicitations et l’usure des organes de commande tout en maintenant la température entre 27 et 29 °C.

### QB.5
#### Solution

**La régulation adapte le chauffage et la ventilation aux besoins des plantes.** Elle limite les dépenses d’énergie en évitant de chauffer ou de ventiler inutilement. Les commutations moins fréquentes réduisent l’usure, les frais de maintenance et la quantité de matériel à remplacer. La température reste dans la plage favorable aux plantations, sous réserve que le transmetteur fonctionne dans ses conditions admissibles.

## Bilan

La collecte simultanée et la production de biométhane réduisent le recours aux énergies non renouvelables. Le convoyeur atteint la cadence requise et les deux ordres étudiés dirigent correctement les sacs. La toiture fournit **48 575 kWh par an** selon la simulation. La cogénération couvre le chauffage de la serre avec **environ 172 kW de marge**. L’hystérésis de **±1 °C** maintient la température dans la plage demandée en limitant les commutations.
