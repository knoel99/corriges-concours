# Bac technologique STI2D — Bac STI2D 2024 SIN - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/36d9fb9c3b6e65d4a3d2f187bb94b058e4e3739b#diff-4b7a9b5072ff2e800427c64fa04354200d74b7848eb10a34cf134c79fd361e8d) |

## Présentation du sujet

Cette épreuve d’ingénierie, innovation et développement durable, spécialité systèmes d’information et numérique, dure 4 heures. La partie commune (12 points, 2 h 30 indicatives) étudie la récupération de chaleur, les performances thermiques et le choix du dissipateur. La partie spécifique SIN (8 points, 1 h 30 indicative) évalue les capacités de calcul et de communication du parc de 240 radiateurs, puis traite l’ajout d’une mesure de qualité de l’air. Les deux parties sont indépendantes.

Les réponses aux documents techniques et aux documents réponses comportant des figures s’appuient sur le PDF du sujet. Les valeurs lues sur les courbes sont approchées.

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1

#### Solution

- **Pilier environnemental.** La chaleur des processeurs est valorisée pour chauffer les pièces. Le système réduit ainsi le besoin de chauffage séparé et le besoin de refroidir les serveurs pour les calculs déportés.
- **Pilier économique.** La vente du temps de calcul finance le remboursement de l’électricité utilisée par le Q.RAD. Les entreprises clientes accèdent à une puissance de calcul à moindre coût, au tarif de 0,25 € par heure cité par le DT1.1.
- **Pilier social.** Les occupants bénéficient d’un chauffage silencieux, à chaleur douce, avec réglage local ou à distance et remboursement de la consommation du radiateur.

### Q1.2

#### Solution

Le DR1.1 compare la puissance maximale de chauffe, le confort et les coûts.

| Critère | Radiateur numérique Q.RAD | Radiateur basse consommation |
| --- | --- | --- |
| Puissance maximale de chauffe | −, 500 W | +, 1 500 W |
| Chaleur douce | = | = |
| Pilotage à distance | =, par application dédiée | =, le plus souvent disponible |
| Surface de chauffage moyenne | +, 20,5 m² pour la plage 14 à 27 m² | −, 17 m² pour la plage 15 à 19 m² |
| Économies d’énergie | +, chaleur des calculs valorisée | −, chaleur produite spécifiquement pour le chauffage |
| Prix d’achat | −, 4 000 € | +, 400 à 2 000 € |

Le Q.RAD chauffe une surface moyenne supérieure dans les conditions annoncées. La chaleur sert de coproduit des calculs et l’électricité mesurée est remboursée à l’occupant. **Les avantages d’usage sont la récupération de chaleur et le faible coût de chauffage pour l’occupant**, avec un investissement initial plus élevé.

### Q1.3

#### Solution

Dans le DR1.2, **convertir** correspond aux **processeurs**, qui dissipent sous forme de chaleur la puissance électrique qu’ils reçoivent. **Transmettre** correspond au **dissipateur thermique**, qui transfère la chaleur des processeurs vers la pièce.

### Q1.4

#### Solution

Dans l’ordre des quatre cases du DR1.2, les flux sont **électrique, électrique, électrique, thermique**.

| Liaison de la chaîne de puissance | Nature du flux |
| --- | --- |
| Réseau électrique → alimentation | Électrique |
| Alimentation → carte mère | Électrique |
| Carte mère → processeurs | Électrique |
| Processeurs → dissipateur | Thermique |

Du dissipateur au local à chauffer, le flux est également thermique.

### Q1.5

#### Solution

Le radiateur assure simultanément deux services. Il exécute des calculs vendus à des entreprises et valorise sur place la chaleur dégagée pour chauffer l’usager. L’implantation des processeurs dans les logements transforme à la fois la production de chaleur et la répartition des ressources de calcul. C’est une **innovation de rupture** pour la fonction de chauffage étudiée.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1

#### Solution

Le bloc « Conduction 1 » du mur 2 comporte les trois paramètres suivants dans le DT1.5.

| Paramètre | Nom dans le modèle | Unité |
| --- | --- | --- |
| Surface de la paroi | `long_mur*haut_mur` | m² |
| Épaisseur de béton | `larg_beton` | m |
| Conductivité thermique du béton | `coef_cond_beton` | W·m⁻¹·K⁻¹ |

### Q2.2

#### Solution

On utilise la hauteur $h$ et la largeur $l$ de la fenêtre 1.

$$S=h\,l$$

$$S=(1{,}1\times 1{,}7)\ \mathrm{m^2}$$

$$\boxed{S=1{,}87\ \mathrm{m^2}}$$

L’épaisseur à inscrire dans le bloc du DR1.3 est celle d’une vitre, **0,04 m**. La conductivité est déjà renseignée par le paramètre `coef_cond`.

### Q2.3

#### Solution

Sur le DT1.7, l’extérieur varie d’environ 3,5 à 19,5 °C et atteint son maximum l’après-midi. L’intérieur varie plus faiblement, d’environ 18 à 20 °C. Il reste généralement sous la ligne de consigne du graphe, située vers 19 °C, puis la rejoint ou la dépasse légèrement au moment le plus chaud. Le besoin de chauffe formulé en introduction est de 19,5 °C.

Pour une paroi d’épaisseur $e$, de surface $S$ et de conductivité $\lambda$, la puissance thermique transmise par conduction sous un écart de température $\Delta T$ entre les faces s’écrit

$$\Phi=\frac{\lambda\,S\,\Delta T}{e}$$

À écart de température fixé, on complète le DR1.3 ainsi.

| Paramètre | Sens | Justification |
| --- | :---: | --- |
| Conductivité thermique | − | Un matériau moins conducteur transmet moins de chaleur. |
| Épaisseur | + | Une vitre plus épaisse augmente la résistance thermique. |
| Surface | − | Une surface plus petite réduit la puissance thermique qui traverse la fenêtre. |

### Q2.4

#### Solution

Lire la température ambiante $\theta_a$ et la consigne $\theta_c$, puis calculer l’écart.

$$\varepsilon=\theta_c-\theta_a$$

Dans le DR1.4, compléter les deux losanges en testant successivement **$\varepsilon>1\,^\circ\mathrm{C}$**, puis **$\varepsilon>0{,}5\,^\circ\mathrm{C}$**. Chaque nouveau test suit la branche « non » du précédent.

| Branche de l’algorigramme | Fréquence à affecter |
| --- | --- |
| Oui au premier test, $\varepsilon>2\,^\circ\mathrm{C}$ | $F_u=F_{\max}$ |
| Oui au deuxième test | $F_u=0{,}80\,F_{\max}$ |
| Oui au troisième test | $F_u=0{,}60\,F_{\max}$ |
| Non au troisième test | $F_u=0{,}40\,F_{\max}$ |

Si l’on exigeait en plus que la température ambiante dépasse la consigne, comme le suggère la dernière ligne du tableau, les écarts de 0 à 0,5 °C resteraient sans fréquence attribuée. On suit donc le dernier « non » du DR1.4, qui couvre tout écart $\varepsilon\leq 0{,}5\,^\circ\mathrm{C}$, y compris lorsque la température ambiante excède la consigne.

### Q2.5

#### Solution

La consigne passe de 16,5 à 19,5 °C à 6 h 45 et revient à 16,5 °C à 9 h. Les températures ambiantes ci-dessous sont des lectures approchées du DR1.5.

| Heure | Consigne (°C) | Ambiante (°C) | Écart $\varepsilon$ (°C) | Part de $F_{\max}$ |
| --- | ---: | ---: | ---: | ---: |
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 % |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 % |
| 7 h 15 | 19,5 | 17,2 | 2,3 | 100 % |
| 7 h 45 | 19,5 | 18,6 | 0,9 | 60 % |
| 8 h | 19,5 | 19,0 | 0,5 | 40 % au seuil |
| 8 h 30 | 19,5 | 19,5 | 0,0 | 40 % |
| 9 h | 16,5 | 19,7 | −3,2 | 40 % |
| 9 h 30 | 16,5 | 19,3 | −2,8 | 40 % |
| 10 h 30 | 16,5 | 17,5 | −1,0 | 40 % |

Pendant le palier haut de la consigne, les passages de l’ambiante par 17,5 °C, 18,5 °C puis 19,0 °C correspondent aux trois abaissements de fréquence. Le basculement à 40 % se situe à la précision du graphe autour de 8 h. Une lecture de l’ambiante juste sous 19 °C à 8 h donne encore 60 % jusqu’au franchissement.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └────────────────────────────────────
      |        |      |    |  |                                   |
      t0       t1     t2   t3 t4                                  t5
```

| Repère | t0 | t1 | t2 | t3 | t4 | t5 |
| --- | --- | --- | --- | --- | --- | --- |
| Heure | 6 h | 6 h 45 | vers 7 h 20 | vers 7 h 43 | vers 8 h | 11 h |

La part de fréquence la plus utilisée est **40 %**, durant environ 3 h 45 sur les cinq heures.

### Q2.6

#### Solution

Pour un radiateur de puissance moyenne $P$ pendant une durée de calcul $t$, on a

$$E=P\,t$$

$$E=(0{,}425\times 5\,000)\ \mathrm{kWh}$$

$$\boxed{E=2\,125\ \mathrm{kWh}}$$

Si $E_j$ désigne la consommation quotidienne, le nombre de jours est

$$n=\frac{E}{E_j}$$

$$n=\frac{2\,125}{10}$$

$$\boxed{n=212{,}5\ \text{jours}}$$

Il faut donc **213 jours** si l’on compte en journées entières.

### Q2.7

#### Solution

Le dernier octet identifie la machine. Le masque est **255.255.255.0** et le sous-réseau est `192.168.23.0/24`. L’adresse `192.168.23.0` désigne le réseau et `192.168.23.255` est l’adresse de diffusion. Le nombre d’adresses hôtes disponibles vaut

$$N=2^8-2$$

$$\boxed{N=254}$$

**Les 240 radiateurs peuvent être adressés.**

Dans la trame du DT1.8, le champ d’adresse IP source se convertit octet par octet.

| Octet hexadécimal | Calcul décimal | Valeur |
| --- | --- | ---: |
| `C0` | $12\times 16+0$ | 192 |
| `A8` | $10\times 16+8$ | 168 |
| `00` | $0\times 16+0$ | 0 |
| `16` | $1\times 16+6$ | 22 |

L’adresse source de cette trame d’exemple est **`192.168.0.22`**.

### Q2.8

#### Solution

Le champ de comptage du wattmètre qui suit l’en-tête `07 04` est **`00 00 07 62`**, soit `0x00000762`. Le nombre d’impulsions et l’énergie quotidienne associée sont

$$N=7\times 16^2+6\times 16+2$$

$$N=1\,890\ \mathrm{impulsions}$$

$$E_j=\frac{1\,890}{300}\ \mathrm{kWh}$$

$$\boxed{E_j=6{,}3\ \text{kWh par jour}}$$

Par rapport aux 10 kWh par jour initiaux, le gain relatif vaut

$$g=\frac{E_{j,\mathrm{initiale}}-E_j}{E_{j,\mathrm{initiale}}}$$

$$g=\frac{10-6{,}3}{10}$$

$$\boxed{g=37\,\%}$$

### Q2.9

#### Solution

Sur le DT1.9, la zone de sélection est au-dessus du seuil de conductivité de 100 W·m⁻¹·°C⁻¹, seuil inclus, et à gauche de la limite de 10 €/kg. Les trois familles visées sont les **alliages d’aluminium, de magnésium et de cuivre**. Le cartouche des alliages de cuivre chevauche la limite de 10 €/kg. Il faut donc vérifier que le prix de l’alliage retenu est strictement inférieur à cette limite.

### Q2.10

#### Solution

Pour un matériau de masse volumique $\rho$ et d’empreinte par kilogramme $f_{\mathrm{CO_2}}$, la masse du dissipateur et son impact carbone sont donnés par

$$m=\rho V$$

$$M_{\mathrm{CO_2}}=m\,f_{\mathrm{CO_2}}$$

Avec un volume de 2,5 dm³, on obtient les valeurs suivantes.

| Alliage | Masse (kg) | Empreinte par kg (kg de CO₂/kg) | Impact du dissipateur (kg de CO₂, environ) |
| --- | ---: | ---: | ---: |
| Aluminium | 6,75 | 12,5 | 84,4 |
| Magnésium | 4,50 | 23,5 | 105,8 |
| Cuivre | 22,25 | 5,3 | 117,9 |

À volume égal, **l’alliage d’aluminium minimise l’impact carbone** parmi les trois familles retenues.

### Q2.11

#### Solution

Dans un **logement neuf bien isolé**, la faible déperdition facilite l’atteinte de la consigne avec un radiateur de 500 W. Le besoin de chaleur plus faible réduit le temps de fonctionnement des processeurs à haute fréquence, ce qui peut limiter la capacité de calcul vendue.

Dans un **logement ancien**, les besoins de chauffe plus élevés favorisent la valorisation de la chaleur des calculs. Les déperditions peuvent dépasser les 500 W disponibles par radiateur. Le dimensionnement dépend alors de l’isolation, du nombre de radiateurs et du besoin éventuel d’un chauffage d’appoint.

Des **bureaux, établissements scolaires ou médiathèques** peuvent aussi accueillir ce système si leur besoin de chauffage et leur raccordement au réseau informatique le permettent.

## Partie A — Étude de l’efficience de l’installation

### QA.1

#### Solution

Le DTS1 indique **quatre cartes mères équipées chacune d’un processeur**. Un processeur a une fréquence maximale de **3,9 GHz**. À 100 %, chacun traite 1 Go toutes les 10 min.

$$V_{100}=\left(4\times\frac{60}{10}\right)\ \mathrm{Go}$$

$$\boxed{V_{100}=24\ \mathrm{Go}}$$

En supposant le volume traité en une heure proportionnel à la fréquence, le DRS1 se complète ainsi.

| Part de la fréquence maximale | 100 % | 80 % | 60 % | 40 % |
| --- | ---: | ---: | ---: | ---: |
| Fréquence (GHz) | 3,90 | 3,12 | 2,34 | 1,56 |
| Volume traité en 1 h (Go) | 24 | 19,2 | 14,4 | 9,6 |

### QA.2

#### Solution

On prend le minimum de 60 % pendant 3 h et le palier de 40 % pendant les 21 h restantes. Pour un radiateur,

$$V_{\mathrm{rad}}=(3\times 14{,}4+21\times 9{,}6)\ \mathrm{Go}$$

$$V_{\mathrm{rad}}=244{,}8\ \mathrm{Go}$$

Pour les 240 radiateurs, avec 1 To pour 1 000 Go,

$$V_{\mathrm{parc}}=240\times V_{\mathrm{rad}}$$

$$\boxed{V_{\mathrm{parc}}=58{,}752\ \mathrm{To}\ \text{en 24 h}}$$

**La capacité minimale de traitement dépasse les 55 To requis en 24 h.**

### QA.3

#### Solution

Le temps de transmission d’un bit est l’inverse du débit binaire $D$.

$$t_{\mathrm{bit}}=\frac{1}{D}$$

$$t_{\mathrm{bit}}=\frac{1}{100\times 10^6}\ \mathrm{s}$$

$$\boxed{t_{\mathrm{bit}}=10\ \mathrm{ns}}$$

### QA.4

#### Solution

Le DTS2 représente six lignes de 32 bits d’en-tête IP, options comprises, avant les 1 500 octets utiles. Cet en-tête représente 24 octets. Les 12 octets d’intervalle représentent un temps équivalent à celui nécessaire pour transmettre 12 octets.

$$L=(8+6+6+2+24+1\,500+4+12)\ \text{octets}$$

$$\boxed{L=1\,562\ \text{octets, intervalle inclus}}$$

Avec $L$ exprimée en octets, le temps d’occupation correspondant au débit $D$ est

$$t_{\mathrm{trame}}=\frac{8L}{D}$$

$$\boxed{t_{\mathrm{trame}}=1{,}2496\times 10^{-4}\ \mathrm{s}}$$

### QA.5

#### Solution

Les 1 500 octets utiles du DTS2 correspondent à **12 000 bits utiles**. On rapporte ce nombre $N_u$ au temps d’occupation calculé en A.4.

$$D_u=\frac{N_u}{t_{\mathrm{trame}}}$$

$$D_u=\frac{12\,000}{1{,}2496\times 10^{-4}}\ \mathrm{bit\cdot s^{-1}}$$

$$\boxed{D_u\approx 96{,}03\ \mathrm{Mbit\cdot s^{-1}}}$$

### QA.6

#### Solution

Pour $D_u=96\ \mathrm{Mbit\cdot s^{-1}}$ et une durée $t$ d’une heure, le volume disponible en octets vaut

$$V_{\mathrm{liaison}}=\frac{D_u\,t}{8}$$

$$V_{\mathrm{liaison}}=\frac{96\times 10^6\times 3\,600}{8}\ \text{octets}$$

$$\boxed{V_{\mathrm{liaison}}=43\,200\,000\,000\ \text{octets}}$$

Ce volume équivaut à 43,2 Go. Le radiateur à 100 % reçoit 24 Go à traiter en une heure. Il doit retourner 70 % de ce volume, soit 16,8 Go.

$$V_{\text{échanges}}=(24+16{,}8)\ \mathrm{Go}$$

$$\boxed{V_{\text{échanges}}=40{,}8\ \mathrm{Go}}$$

**La liaison suffit pour les deux transferts en une heure**, avec une marge de 2,4 Go sur leur somme.

### QA.7

#### Solution

Le parc traite au moins **58,752 To en 24 h**, pour 55 To demandés. Une liaison étudiée en A.6 transporte en une heure les entrées et les résultats d’un radiateur à pleine fréquence. **Les critères étudiés sont satisfaits si les 55 To désignent le volume à traiter dont les résultats doivent être renvoyés**, avec un réseau et un serveur capables d’absorber le trafic cumulé du parc.

Si on applique les 55 To au volume renvoyé lui-même, le scénario minimal conduit à

$$V_{\mathrm{retour}}=0{,}70\times 58{,}752\ \mathrm{To}$$

$$V_{\mathrm{retour}}\approx 41{,}13\ \mathrm{To}\ \text{en 24 h}$$

Ce volume sortant minimal reste sous le seuil de 55 To. Pour calculer le maximum, on prend 100 % pendant 3 h et 40 % pendant les 21 h restantes. En 24 h, les 240 radiateurs peuvent alors renvoyer

$$V_{\mathrm{retour,max}}=0{,}70\times 240\times(3\times 24+21\times 9{,}6)\ \mathrm{Go}$$

$$\boxed{V_{\mathrm{retour,max}}=45{,}9648\ \mathrm{To}}$$

**Si le seuil de 55 To porte sur les résultats renvoyés, le parc ne peut pas l’atteindre dans les conditions de la question A.2.**

## Partie B — Ajout d’une fonction supplémentaire au radiateur Q.RAD

### QB.1

#### Solution

Les compléments à porter sur le DRS2 suivent le trajet de l’information.

| Fonction ou sortie | Éléments du système modifié |
| --- | --- |
| **Acquérir** | Ajouter un capteur de CO₂ et un capteur de COV aux côtés de l’écran tactile et de la thermistance. |
| Traiter | Le microcontrôleur de la carte de commande exploite les deux mesures pour déterminer l’état de qualité de l’air. |
| **Communiquer** | Ajouter le module de communication Bluetooth, qui transmet l’information au smartphone. |
| **Affichages** | Ajouter l’affichage de la qualité de l’air dans l’application du smartphone, en complément des affichages de l’écran tactile. |

### QB.2

#### Solution

Le seuil de danger du DTS4 est au-delà de 2 500 ppm de CO₂. La plage du capteur doit donc couvrir ce seuil et s’étendre au-dessus. Dans le DTS5, les capteurs numériques MHZ16B et SEN0220 s’arrêtent à 2 000 ppm. Le **SEN0159** est numérique et couvre **350 à 10 000 ppm**. Il est le seul capteur à satisfaire conjointement les critères de sortie et de plage.

Son volume d’encombrement est

$$V=32\times 52\times 23\ \mathrm{mm^3}$$

$$V=38\,272\ \mathrm{mm^3}$$

Il occupe environ **38,3 cm³**. Le MG811, plus compact et doté d’une plage suffisante, a une sortie analogique.

### QB.3

#### Solution

Sur le DRS3, tracer les liaisons suivantes selon les DTS6 et DTS7. Les deux modules partagent la masse de la carte de commande.

| Module | Broche du module | Broche de la carte de commande |
| --- | --- | --- |
| SGP30 | VIN | 5 V |
| SGP30 | 1V8 | Laisser libre |
| SGP30 | GND | GND |
| SGP30 | SCL | SCL (A5) |
| SGP30 | SDA | SDA (A4) |
| HC-05 | VCC | 5 V |
| HC-05 | GND | GND |
| HC-05 | TXD | RX (0) |
| HC-05 | RXD | TX (1) |

### QB.4

#### Solution

Dans le programme de gauche du DRS4, les trois cases de COV valent **3, 2, 1** de haut en bas. Les trois cases de CO₂ valent également **3, 2, 1** de haut en bas.

Remplir les six cases ne suffit pas. Pour inclure les seuils bas dans le niveau 2 comme le demande le DTS8, il faut remplacer `> 50` et `> 500` par `>= 50` et `>= 500`. Il faut aussi remplacer les deux envois successifs du DRS4 par un seul envoi par paire de mesures, en retenant le niveau le plus défavorable. Une transcription Python de cette logique, avec `Serial` représentant le port série, est

```python
if sgp.TCOV > 750 or sgp.eCO2 > 1000:
    valeur = 3
elif sgp.TCOV >= 50 or sgp.eCO2 >= 500:
    valeur = 2
else:
    valeur = 1

Serial.write(bytes([valeur]))
```

Le programme de droite du DRS4 applique les réglages suivants aux propriétés `Visible`.

| `valeur_recue` | `emoji_rouge` | `emoji_jaune` | `emoji_vert` | `prob_de_connexion` |
| --- | :---: | :---: | :---: | :---: |
| 1 | faux | faux | vrai | faux |
| 2 | faux | vrai | faux | faux |
| 3 | vrai | faux | faux | faux |
| Autre valeur | faux | faux | faux | vrai |

### QB.5

#### Solution

Sur le DRS3, dans le sens d’envoi de l’information vers le smartphone, le signal du DTS9 est observé entre **la sortie TX (broche 1) de la carte de commande** et **l’entrée RXD du module HC-05**. Le DTS7 identifie cette liaison filaire comme une **liaison série asynchrone UART**. Le tracé présente un bit de départ et un bit d’arrêt.

### QB.6

#### Solution

Dans le DTS9, le bit de départ est à 0. Viennent ensuite huit bits utiles du poids faible vers le poids fort, dans l’ordre **1, 1, 0, 0, 0, 0, 0, 0**. Le bit de parité et le bit d’arrêt valent 1.

En écriture binaire usuelle de poids fort à poids faible, la donnée est `00000011`.

$$v=2^0+2^1$$

$$\boxed{v=3}$$

Le DTS8 associe la valeur **3** à l’**émoji rouge**.

## Bilan

Le Q.RAD valorise la chaleur dégagée par ses calculs. Le scénario de meilleure isolation ramène la consommation quotidienne à **6,3 kWh**, soit **37 % d’économie**. L’alliage d’aluminium obtient l’empreinte carbone la plus faible pour le volume de dissipateur étudié. Le parc traite au minimum **58,752 To par jour** selon le scénario retenu. La liaison Fast Ethernet d’un radiateur suffit aux échanges à pleine charge, et l’extension SIN permet de signaler la qualité de l’air sur un smartphone.
