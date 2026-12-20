# Bac technologique STI2D — STI2D sept-2021-sujet -SIN (septembre) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/18d24641bada09845f33cfec07a9c974920295e2#diff-9bbb91eabfc546f22396b79396d84d62689ba4b6f52328934da4cde7ae365551) |

## Présentation du sujet

L’épreuve de spécialité d’ingénierie, innovation et développement durable, enseignement spécifique systèmes d’information et numérique (SIN), dure quatre heures. Elle porte sur une chaudière à granulés de bois. La partie commune (12 points, 2 h 30 indicatives) étudie les émissions, le stockage des granulés et le fonctionnement de la chaudière. La partie spécifique (8 points, 1 h 30 indicative) traite le pesage et le suivi de la consommation.

Les parties commune et spécifique sont indépendantes et se traitent sur des copies séparées. Pour la partie spécifique, le candidat traite A, D et E, ainsi que **B ou C au choix**. Les deux options sont corrigées ci-dessous.

## Partie commune — Chaudière à granulés

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

### Q1.1

#### Solution

La barre la plus longue du DT1 est celle du **fioul domestique**, à **466 kg équivalent CO₂ par MWh de chaleur utile**.

### Q1.2

#### Solution

La part la plus élevée dans le tableau du DT1 est celle de **l’électricité**, qui représente **35,1 %** des énergies utilisées pour le chauffage des foyers français.

### Q1.3

#### Solution

Pour chaque énergie, on multiplie son facteur d’émission par sa part d’utilisation exprimée en fraction.

| Énergie | Part d’utilisation | Facteur (kg éq. CO₂ par MWh utile) | Contribution (kg éq. CO₂ par MWh utile) |
|---|---:|---:|---:|
| Gaz | 28,6 % | 222 | $0{,}286 \times 222 \approx 63{,}5$ |
| Électricité | 35,1 % | 180 | $0{,}351 \times 180 \approx 63{,}2$ |
| Fioul | 15,4 % | 466 | $0{,}154 \times 466 \approx 71{,}8$ |
| Bois (moyenne) | 17,3 % | 37 | $0{,}173 \times 37 \approx 6{,}4$ |

**Le fioul apporte la contribution la plus élevée des quatre énergies comparées.**

### Q1.4

#### Solution

À chaleur utile égale, **remplacer le fioul par le bois** limite le plus les émissions parmi les énergies proposées. Le DT1 donne en moyenne **37 kg éq. CO₂ par MWh utile** pour la filière bois contre **466** pour le fioul.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

### Q2.1

#### Solution

Leur diamètre, inférieur à $10\,\mathrm{\mu m}$ selon le DT1, permet aux PM10 de pénétrer dans les voies respiratoires. Elles peuvent contenir des métaux lourds et des hydrocarbures cancérogènes. **Leur inhalation accroît notamment les risques de cancer du poumon et de maladies cardiovasculaires.**

### Q2.2

#### Solution

En Île-de-France en 2010, le secteur résidentiel émet $29\,\%$ des PM10 et le chauffage au bois représente $80\,\%$ des émissions résidentielles.

$$p_{\mathrm{bois}} = 0{,}29 \times 0{,}80$$

$$\boxed{p_{\mathrm{bois}} = 23{,}2\,\%}$$

Le trafic routier représente **25 %** du total. Le chauffage au bois des ménages émet donc une part comparable, inférieure de **1,8 point de pourcentage**.

### Q2.3

#### Solution

Les foyers ouverts produisent la moitié des émissions du chauffage au bois résidentiel.

$$p_{\mathrm{ouvert}} = 0{,}50 \times 23{,}2\,\%$$

$$\boxed{p_{\mathrm{ouvert}} = 11{,}6\,\%}$$

### Q2.4

#### Solution

À usage de chauffage comparable, les appareils à granulés de remplacement émettent huit fois moins que les foyers ouverts. Rapportées au total initial, leurs émissions sont de $11{,}6\,\%/8$, soit **1,45 %**. Les autres émissions étant supposées constantes, le nouveau total vaut **89,85 % du total initial**.

$$\boxed{\text{Baisse des émissions totales de PM10} = 10{,}15\,\%}$$

Avec le nouveau total pour base, les appareils installés représentent **environ 1,61 %** des émissions. L’ensemble du chauffage au bois des ménages représente $13{,}05\,\%$ du total initial, en additionnant les $11{,}6\,\%$ des autres appareils à bois et les $1{,}45\,\%$ des appareils de remplacement. Cela correspond à **environ 14,5 % du nouveau total**. Le passage des foyers ouverts aux granulés réduit les émissions de particules.

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

### Q3.1

#### Solution

Le DT2 donne les pouvoirs calorifiques inférieurs suivants.

$$\boxed{PCi_{\mathrm{fioul}} = 9{,}97\,\mathrm{kWh\,L^{-1}}}$$

$$\boxed{PCi_{\text{granulés}} = 4\,600\,\mathrm{kWh\,t^{-1}}}$$

Par kilogramme de granulés, cela donne $4{,}6\,\mathrm{kWh\,kg^{-1}}$.

### Q3.2

#### Solution

L’énergie thermique utile est l’énergie du combustible multipliée par le rendement de l’ancienne chaudière.

$$E_T = \eta_{\mathrm{fioul}}\,V_{\mathrm{fioul}}\,PCi_{\mathrm{fioul}}$$

$$E_T = 0{,}75 \times 1\,380 \times 9{,}97\,\mathrm{kWh}$$

$$\boxed{E_T \approx 10\,319\,\mathrm{kWh}\text{ par an}}$$

### Q3.3

#### Solution

Le DT3 indique un **rendement de 91 % à charge partielle**. On conserve le même besoin annuel en chaleur utile.

$$m_{\text{granulés}} = \frac{E_T}{\eta_{\text{granulés}}\,PCi_{\text{granulés}}}$$

$$m_{\text{granulés}} = \frac{10\,318{,}95}{0{,}91 \times 4{,}6}\,\mathrm{kg}$$

$$\boxed{m_{\text{granulés}} \approx 2\,465\,\mathrm{kg}}$$

### Q3.4

#### Solution

Avec la masse volumique de $600\,\mathrm{kg\,m^{-3}}$ du DT4, le volume à stocker vaut

$$V_{\text{granulés}} = \frac{m_{\text{granulés}}}{\rho_{\text{granulés}}}$$

$$V_{\text{granulés}} \approx \frac{2\,465}{600}\,\mathrm{m^3}$$

$$\boxed{V_{\text{granulés}} \approx 4{,}11\,\mathrm{m^3}}$$

Le silo ECO200P offre de $3{,}2$ à $4{,}6\,\mathrm{m^3}$ selon la hauteur de montage. **Il convient si sa configuration offre au moins $4{,}11\,\mathrm{m^3}$**, par exemple à la hauteur maximale de $2{,}30\,\mathrm{m}$. Le volume minimal est insuffisant.

### Q3.5

#### Solution

À l’abscisse 2019 du DT6, on lit environ **1,65 million de tonnes produites** et **1,80 million de tonnes consommées**. L’écart est d’environ **150 000 tonnes**. Le graphique montre un solde des échanges importateur, avec davantage de granulés importés qu’exportés.

### Q3.6

#### Solution

On divise la production nationale de 2019 par la consommation moyenne annuelle d’un foyer.

$$N_{\mathrm{foyers}} = \frac{P_{\mathrm{2019}}}{m_{\mathrm{foyer}}}$$

$$N_{\mathrm{foyers}} \approx \frac{1\,650\,000}{2{,}5}$$

$$\boxed{N_{\mathrm{foyers}} \approx 660\,000}$$

### Q3.7

#### Solution

- **Économie.** Les granulés valorisent les résidus de l’industrie du bois. La production française constitue une ressource pour remplacer une partie du fioul domestique. Un silo correctement dimensionné permet de concentrer l’approvisionnement sur une livraison par saison de chauffe.
- **Social.** Le dosage automatique et le stockage saisonnier facilitent l’usage du chauffage. Le remplacement des foyers ouverts réduit l’exposition aux particules, avec un bénéfice sanitaire.
- **Environnement.** Le bois présente un facteur d’émission de gaz à effet de serre bien inférieur à celui du fioul dans le DT1. L’usage de granulés dans un appareil adapté réduit aussi les PM10 par rapport au foyer ouvert. Le rendement de $91\,\%$ à charge partielle limite la quantité de combustible nécessaire.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

### Q4.1

#### Solution

Sur le DR1, les traits à repasser sont les suivants.

| Couleur | Trajet sur le diagramme |
|---|---|
| **Bleu** | Consigne de température vers le tableau de commande. Mesures de la sonde extérieure et de la sonde d’eau de départ chauffage vers la carte de gestion du chauffage. Échanges des données de température sur l’eBUS qui relie les cartes et le tableau. |
| **Vert** | Entrée des granulés dans le stockage journalier, puis transfert de ce stockage à la vis de dosage, à la vis anti-retour de flammes et enfin à la chambre de combustion. |
| **Rouge** | Liaison « Chaleur » de la chambre de combustion vers l’échangeur de chaleur. |

### Q4.2

#### Solution

Après 5 h, la température de confort demandée est $20\,^\circ\mathrm{C}$. Dans le DT7, à l’abscisse $\theta_{\mathrm{ext}}=7\,^\circ\mathrm{C}$, la droite de consigne intérieure $20\,^\circ\mathrm{C}$ donne une température d’eau entre $42$ et $43\,^\circ\mathrm{C}$. En arrondissant à l’entier supérieur,

$$\boxed{\theta_{\mathrm{edc}} = 43\,^\circ\mathrm{C}}$$

### Q4.3

#### Solution

La contenance de $90\,\mathrm{L}$ du DT3 correspond à $90\,\mathrm{kg}$ d’eau. L’eau passe de $23$ à $43\,^\circ\mathrm{C}$.

$$Q_E = m_{\mathrm{eau}}\,C_{\mathrm{eau}}\,(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})$$

$$Q_E = 90 \times 4\,185 \times (43-23)\,\mathrm{J}$$

$$\boxed{Q_E = 7\,533\,000\,\mathrm{J}}$$

### Q4.4

#### Solution

La montée en température doit durer $10\,\mathrm{min}$, soit $600\,\mathrm{s}$.

$$P_c = \frac{Q_E}{\Delta t}$$

$$P_c = \frac{7\,533\,000}{600}\,\mathrm{W}$$

$$\boxed{P_c = 12\,555\,\mathrm{W}}$$

Il faut une puissance de chauffe d’environ **12,6 kW** dans le modèle du sujet.

### Q4.5

#### Solution

Un kilogramme vaut $10^3\,\mathrm g$ et un mètre cube vaut $10^9\,\mathrm{mm^3}$.

$$\rho_{\text{granulés}} = \frac{600 \times 10^3}{10^9}\,\mathrm{g\,mm^{-3}}$$

$$\boxed{\rho_{\text{granulés}} = 6{,}0 \times 10^{-4}\,\mathrm{g\,mm^{-3}}}$$

Le volume utile par tour de la vis est de $125\,000\,\mathrm{mm^3}$.

$$m_{\mathrm{tour}} = \rho_{\text{granulés}}\,V_{\mathrm{tour}}$$

$$m_{\mathrm{tour}} = 6{,}0 \times 10^{-4} \times 125\,000\,\mathrm g$$

$$\boxed{m_{\mathrm{tour}} = 75\,\mathrm g}$$

### Q4.6

#### Solution

La vitesse de sortie du motoréducteur est de $3\,\mathrm{tr\,min^{-1}}$ d’après le DT8.

$$n_{\mathrm{tours}} = N_{\mathrm{vis}}\,t_{\mathrm{cycle}}$$

$$n_{\mathrm{tours}} = 3 \times \frac{20}{60}\,\mathrm{tr}$$

$$\boxed{n_{\mathrm{tours}} = 1\,\mathrm{tr}}$$

### Q4.7

#### Solution

$$m_{\mathrm{total}} = \dot m\,t_{\mathrm{chauffe}}$$

$$m_{\mathrm{total}} = 0{,}7 \times 600\,\mathrm g$$

$$\boxed{m_{\mathrm{total}} = 420\,\mathrm g}$$

Un cycle complet amène $75\,\mathrm g$. Le nombre de cycles équivalents vaut

$$n_{\mathrm{eq}} = \frac{m_{\mathrm{total}}}{m_{\mathrm{cycle}}}$$

$$\boxed{n_{\mathrm{eq}} = 5{,}6}$$

Il faut **six mises en marche** pour atteindre $420\,\mathrm g$ si l’on fait cinq cycles complets et une dernière alimentation de $12\,\mathrm s$. Avec six cycles complets, la masse amenée serait de $450\,\mathrm g$.

### Q4.8

#### Solution

À $\lambda_{\mathrm{réf}}=1{,}3$, le DT9 donne **$A/G \approx 7{,}8$** (la droite du DT9 suit $A/G \approx 6\lambda$). Pour $75\,\mathrm g$ de granulés, soit $0{,}075\,\mathrm{kg}$, on obtient

$$m_{\mathrm{air}} = \frac{A}{G}\,m_{\text{granulés}}$$

$$m_{\mathrm{air}} \approx 7{,}8 \times 0{,}075\,\mathrm{kg}$$

$$\boxed{m_{\mathrm{air}} \approx 0{,}585\,\mathrm{kg}}$$

Le volume d’air correspondant est donné par

$$V_{\mathrm{air}} = \frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}$$

$$V_{\mathrm{air}} \approx \frac{0{,}585}{1{,}204}\,\mathrm{m^3}$$

$$\boxed{V_{\mathrm{air}} \approx 0{,}486\,\mathrm{m^3}}$$

### Q4.9

#### Solution

Le débit horaire s’obtient en rapportant ce volume à un cycle de $20\,\mathrm s$ exprimé en heures.

$$D_{\mathrm{air}} = \frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}}$$

$$D_{\mathrm{air}} \approx \frac{0{,}486}{20/3\,600}\,\mathrm{m^3\,h^{-1}}$$

$$\boxed{D_{\mathrm{air}} \approx 87\,\mathrm{m^3\,h^{-1}}}$$

Le maximum indiqué par le DT3 est $290\,\mathrm{m^3\,h^{-1}}$. **Le moto-ventilateur peut fournir le débit demandé.**

### Q4.10

#### Solution

La bande grisée « Zone idéale » du DT9 est comprise entre les deux abscisses suivantes.

$$\boxed{\lambda_{\mathrm{mini}} = 1{,}2}$$

$$\boxed{\lambda_{\mathrm{maxi}} = 1{,}4}$$

### Q4.11

#### Solution

Le premier losange du DR2 teste **$\lambda>\lambda_{\mathrm{maxi}}$**. Sur la branche « Oui », on soustrait $10$ à $C_v$, ce qui réduit l’extraction et l’arrivée d’air frais. Sur la branche « Non », on passe au second test.

Le second losange teste **$\lambda<\lambda_{\mathrm{mini}}$**. Sur la branche « Oui », on ajoute $10$ à $C_v$ pour accroître l’apport d’air. Sur la branche « Non », on garde la consigne. Pour les deux losanges, la branche « Oui » part vers la droite et la branche « Non » descend. Après une pause de $10\,\mathrm s$, la mesure reprend tant que la chaudière est en marche.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Peut-on obtenir 6 mesures de consommation différentes par jour pour un débit moyen de 0,7 g·s⁻¹ ?

### QA.1

#### Solution

La charge déforme élastiquement le barreau et les jauges collées sur celui-ci. La résistance d’une jauge augmente en traction et diminue en compression. Les quatre jauges, montées en pont de Wheatstone alimenté, convertissent ces variations de résistance en une **tension différentielle proportionnelle à la charge** dans la plage de mesure.

### QA.2

#### Solution

Un capteur placé sous l’un des deux pieds les plus chargés supporte la moitié de la masse des granulés et le quart de la masse propre de l’ensemble silo et structure.

$$C_{\mathrm{capteur}} = \frac{m_{\text{granulés}}}{2} + \frac{m_{\mathrm{silo}}}{4}$$

$$C_{\mathrm{capteur}} = \frac{3\,000}{2} + \frac{240}{4}\,\mathrm{kg}$$

$$\boxed{C_{\mathrm{capteur}} = 1\,560\,\mathrm{kg}}$$

### QA.3

#### Solution

Parmi les capacités disponibles, **seule la capacité nominale de $2\,000\,\mathrm{kg}$ par capteur** couvre la charge maximale calculée sur un pied. On équipe chacun des quatre pieds d’un capteur de cette capacité pour pouvoir sommer toutes les charges et tenir compte des répartitions inégales.

### QA.4

#### Solution

| Emplacement sur le DRS1 | Libellé à inscrire |
|---|---|
| Flèche de charge sur le silo | **Poids de l’ensemble** |
| Sorties des capteurs, aux entrées des amplificateurs | **Tension analogique** |
| Sorties $U_{01}$ à $U_{04}$ des amplificateurs, aux entrées des CAN | **Tension analogique amplifiée** |
| Sorties $N_1$ à $N_4$ des CAN, aux entrées du traitement | **Information numérique** |

### QA.5

#### Solution

Sur la droite en trait plein du DTS3, associée à $U_{\mathrm{alim}}=10\,\mathrm V$, l’abscisse $2\,000\,\mathrm{kg}$ donne

$$\boxed{(V_{\mathrm{IN+}}-V_{\mathrm{IN-}})_{\mathrm{nominal}} = 20\,\mathrm{mV}}$$

### QA.6

#### Solution

La tension issue du capteur utilise une faible fraction de la plage $0$ à $5\,\mathrm V$ du CAN. L’amplification exploite cette plage jusqu’à la pleine échelle à la charge nominale.

$$G = \frac{U_{0,\mathrm{nominal}}}{(V_{\mathrm{IN+}}-V_{\mathrm{IN-}})_{\mathrm{nominal}}}$$

$$G = \frac{5}{0{,}020}$$

$$\boxed{G = 250}$$

### QA.7

#### Solution

Le DTS4 associe la pleine échelle à la valeur numérique maximale $2^n-1$. Le pas de tension pour un changement de code d’une unité vaut

$$q = \frac{U_{\mathrm{PE}}}{2^n-1}$$

$$q = \frac{5}{2^{10}-1}\,\mathrm V$$

$$\boxed{q \approx 4{,}89\,\mathrm{mV}}$$

### QA.8

#### Solution

Avec la conversion de l’énoncé de $400\,\mathrm{kg\,V^{-1}}$, un quantum correspond pour un capteur à

$$m_{\mathrm{mini}} = 400\,q$$

$$\boxed{m_{\mathrm{mini}} \approx 1{,}955\,\mathrm{kg}}$$

Pour les quatre voies, en additionnant les quatre pas de masse comme dans l’estimation du sujet,

$$m_{\mathrm{4mini}} = 4\,m_{\mathrm{mini}}$$

$$\boxed{m_{\mathrm{4mini}} \approx 7{,}82\,\mathrm{kg}}$$

### QA.9

#### Solution

On utilise ici la masse minimale corrigée de l’erreur des capteurs, soit $9{,}18\,\mathrm{kg}$. À $0{,}7\,\mathrm{g\,s^{-1}}$,

$$t = \frac{m_{\mathrm{4mini}}}{\dot m}$$

$$t = \frac{9\,180}{0{,}7 \times 3\,600}\,\mathrm h$$

$$\boxed{t \approx 3{,}64\,\mathrm h}$$

Cela correspond à environ **3 h 39 min**.

### QA.10

#### Solution

Six mesures par jour correspondent à un intervalle de $24/6$, soit **4 h**. La masse consommée pendant cet intervalle vaut $0{,}7 \times 4 \times 3\,600\,\mathrm g$, soit **10,08 kg**, au-dessus du seuil de $9{,}18\,\mathrm{kg}$. **Les six relevés peuvent donc être distincts au débit moyen étudié.**

La résolution des CAN représente environ $7{,}82\,\mathrm{kg}$ dans l’estimation du seuil, contre $1{,}36\,\mathrm{kg}$ pour l’erreur des capteurs. Il faut modifier en priorité **les CAN**, en augmentant le nombre de bits pour réduire le quantum. Le gain actuel utilise déjà la pleine échelle à la charge nominale.

## Partie B — Comment vérifier la bonne réception de la valeur de la masse de granulés par le serveur ? (choix 1)

### QB.1

#### Solution

À la ligne 17, convertir la somme des quatre codes en kilogrammes, puis soustraire la tare.

```text
masseGranulesFloat ← somme × NversM − tare
```

### QB.2

#### Solution

$$\mathrm{somme} = 307+276+317+245$$

$$\mathrm{somme} = 1\,145$$

$$\mathrm{masseGranulesFloat} = 1\,145 \times 1{,}955 - 240$$

La masse nette calculée est de $1\,998{,}475\,\mathrm{kg}$. La fonction `INT` en prend la partie entière.

$$\boxed{\mathrm{masseGranulesInt} = 1\,998}$$

La valeur transmise représente **1 998 kg**.

### QB.3

#### Solution

Dans la trame 310 du DTS7, les quatre octets encadrés après `masse=` sont `31 39 39 38` en hexadécimal. En ASCII, ils codent respectivement `1`, `9`, `9` et `8`. Le paramètre transmis est donc **`masse=1998`**, soit **1 998 kg**.

### QB.4

#### Solution

Le serveur `192.168.0.23` répond au client Arduino `192.168.0.28` par **`HTTP/1.1 200 OK`** (trame 312). Ce statut confirme la bonne réception et le traitement HTTP de la requête. La valeur du paramètre relevée à la question B.3 correspond à la masse calculée en B.2.

## Partie C — Comment gérer la transmission d’information au sein de la chaudière ? (choix 2)

### QC1

#### Solution

La requête va de la carte de gestion chaudière (`0B`) vers la carte de gestion chauffage (`02`). Les adresses sont permutées dans la réponse. La température extérieure $7\,^\circ\mathrm{C}$ est codée `07`. Les octets à reporter dans l’ordre du DRS3 sont les suivants.

| Trame | Octets en hexadécimal |
|---|---|
| Requête (1) | `0B 02 05 00 01 AA 77 00 AA` |
| Réponse (2) | `02 0B 05 01 05 AA ?? 39 07 64 A2 00 AA` |

L’octet marqué `??` est la consigne d’eau de départ, à renseigner en C.2.

### QC.2

#### Solution

Après avoir écarté le bit de start et celui de stop, on lit les bits $D_0$ à $D_7$ dans l’ordre d’émission **`0 1 0 1 0 1 0 0`**. Du poids fort vers le poids faible, la valeur binaire est **`0010 1010`**, soit **`2A`** en hexadécimal.

$$\theta_{\mathrm{edc}} = (32+8+2)\,^\circ\mathrm{C}$$

$$\boxed{\theta_{\mathrm{edc}} = 42\,^\circ\mathrm{C}}$$

La trame de réponse (2) complétée est **`02 0B 05 01 05 AA 2A 39 07 64 A2 00 AA`**.

### QC3

#### Solution

Un caractère occupe **10 bits transmis** avec le start, les huit bits utiles et le stop. En comptant tous les octets du DRS3, on obtient le tableau suivant.

| Trame | Octets | Bits transmis |
|---|---:|---:|
| Requête (1) | 9 | 90 |
| Réponse (2) | 13 | 130 |
| Fin de transmission (3) | 11 | 110 |
| **Total** | **33** | **330** |

Sans temps d’attente supplémentaire entre les trames, le temps de transmission vaut

$$t_{\mathrm{transmission}} = \frac{N_{\mathrm{bits}}}{d_{\mathrm{binaire}}}$$

$$t_{\mathrm{transmission}} = \frac{330}{2\,400}\,\mathrm s$$

$$\boxed{t_{\mathrm{transmission}} = 137{,}5\,\mathrm{ms}}$$

### QC4

#### Solution

La réponse transporte **cinq octets de données utiles** pour le statut de chauffage, le départ chauffage, la consigne d’eau chaude sanitaire, la température extérieure et la performance de la chaudière. Un échange occupe environ **0,14 s** pour ces quelques paramètres de régulation thermique. **Le débit de l’eBUS convient à ces échanges périodiques**, dont les données sont peu volumineuses et évoluent lentement.

## Partie D — Comment suivre la consommation énergétique du chauffage de l’habitation ?

### QD.1

#### Solution

Les flèches du DRS4 se numérotent de haut en bas **2, 3, 1, 4**.

| Numéro | Émetteur → destinataire | Action |
|---|---|---|
| 2 | Client → serveur HTTP | Demande de la masse restante |
| 3 | Serveur HTTP → base de données | Interrogation de la base |
| 1 | Base de données → serveur HTTP | Retour des données |
| 4 | Serveur HTTP → client | Envoi de la page HTML |

### QD.2

#### Solution

Le préambule et le SFD étant absents, les six premiers octets sont l’adresse MAC de destination et les six suivants donnent la **MAC source `78:24:AF:82:EB:9A`**. Après les deux octets `08 00` d’EtherType, l’en-tête IPv4 débute à l’offset `0E`. L’IP source occupe les quatre octets à partir de l’offset `1A`.

| Représentation | Adresse IP source |
|---|---|
| Hexadécimal | **`C0 A8 00 1F`** |
| Décimal pointé | **`192.168.0.31`** |

Le DTS5 associe cette adresse au **PC 1**.

### QD.3

#### Solution

Le premier cadre multiplie la masse mensuelle $C_n$ par le pouvoir calorifique inférieur de $4{,}6\,\mathrm{kWh\,kg^{-1}}$.

$$\boxed{E_n = C_n\,PCi}$$

Le deuxième cadre calcule l’écart signé entre la consommation réelle et la consommation de référence.

$$\boxed{\Delta E_n = E_n-E_{\mathrm{ref},n}}$$

### QD.4

#### Solution

Le rechargement est signalé si $G$ est strictement inférieur à $0{,}15 \times 3\,000\,\mathrm{kg}$, soit **450 kg**. L’écart est affiché en rouge s’il est strictement positif et en vert dans les autres cas.

| Mois | Mai | Décembre | Mars |
|---|---:|---:|---:|
| $G$ (kg) | 430 | 2 707 | 904 |
| Alerte de rechargement (O/N) | **O** | **N** | **N** |
| $E_n$ (kWh) | 197 | 2 487 | 863 |
| $E_{\mathrm{ref},n}$ (kWh) | 658 | 1 897 | 1 068 |
| $\Delta E_n$ (kWh) | **−461** | **+590** | **−205** |
| Couleur de $\Delta E_n$ | **Vert** | **Rouge** | **Vert** |

## Partie E — Conclusion

### QE.1

#### Solution

Un relevé occupe $4+2+20$ octets, soit $26$ octets. Il y a $24/4$ relevés par jour de fonctionnement, soit $6$.

$$N_{\mathrm{relevés}} = 6 \times 245 \times 10$$

$$N_{\mathrm{relevés}} = 14\,700$$

$$M_{\mathrm{min}} = 14\,700 \times 26\,\text{octets}$$

$$\boxed{M_{\mathrm{min}} = 382\,200\,\text{octets}}$$

Cela représente **382,2 ko** avec $1\,\mathrm{ko}$ valant $1\,000$ octets, ou environ **373,24 Kio** avec $1\,\mathrm{Kio}$ valant $1\,024$ octets.

### QE.2

#### Solution

**Le suivi de consommation est viable au débit moyen étudié.** Les quatre capteurs et leur chaîne d’acquisition permettent de distinguer les changements de masse sur quatre heures. Le serveur conserve la masse restante horodatée, affiche les consommations des douze mois précédents, compare chaque mois à sa référence et signale un stock bas. Dix années de relevés occupent au minimum $382\,200$ octets pour les champs stockés.

## Bilan

- **Partie commune.** Le passage du fioul au bois diminue les émissions de gaz à effet de serre par MWh utile, et le passage d’un foyer ouvert aux granulés diminue les PM10. L’habitation étudiée requiert environ $2{,}47\,\mathrm t$ de granulés par saison, soit $4{,}11\,\mathrm{m^3}$. La montée en température demande environ $12{,}6\,\mathrm{kW}$. La régulation maintient $\lambda$ entre $1{,}2$ et $1{,}4$ en agissant sur le ventilateur.
- **Partie spécifique.** Le seuil de variation mesurable de $9{,}18\,\mathrm{kg}$ permet un relevé distinct toutes les quatre heures au débit retenu. La masse est transmise au serveur en HTTP. L’eBUS assure les échanges internes de la chaudière. L’affichage mensuel et l’archivage sur dix ans répondent au besoin de suivi.
