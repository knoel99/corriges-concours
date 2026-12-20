# Bac technologique STI2D — sti2d polynesie septembre 2018 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d0760be54c3ca480cd55eea0bc0f5363240b9c4e#diff-1c061c0195c0767af700467be2d797e515b88bf9eb7247e6b7b01e0c1b6c7d68) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (18ET2D, 4 h, coefficient 8) porte sur l’hydrolienne D10 de l’île d’Ouessant. La première partie étudie la production électrique en France et les pertes sur une ligne. La seconde examine le site d’implantation, le dimensionnement énergétique, l’ancrage, la surveillance et le montage de la nacelle.

## Partie 1 — Le maillage de production électrique en France

### Q1.1

#### Solution

Sur les dix dernières années (2005–2014), le plus haut bâton du DT1 (figure 5) correspond à **513,1 TWh consommés en 2010**. Le total des productions de la figure 6 vaut

$$
E_{\text{produite}} = (415{,}9 + 27{,}0 + 68{,}2 + 17{,}0 + 5{,}9 + 6{,}6)\,\mathrm{TWh}
$$

$$
\boxed{E_{\text{produite}} = 540{,}6\,\mathrm{TWh}}
$$

La production annuelle indiquée dépasse de **27,5 TWh** le maximum de consommation annuelle de la période. Elle est donc suffisante pour couvrir ce volume d’énergie. Le bilan en TWh laisse ouverte la question de la puissance disponible à l’heure d’une pointe.

### Q1.2

#### Solution

L’hydraulique, l’éolien et le photovoltaïque totalisent

$$
E_{\text{renouvelable identifiée}} = (68{,}2 + 17{,}0 + 5{,}9)\,\mathrm{TWh}
$$

La part de ces filières dans la production électrique est

$$
t = \frac{E_{\text{renouvelable identifiée}}}{E_{\text{produite}}}
$$

$$
\boxed{t \simeq 16{,}9\,\%}
$$

En classant toute la rubrique « autres sources d’énergie » parmi les renouvelables, on obtiendrait au plus $97{,}7/540{,}6$, soit **18,1 %**. **Réponse : non, la transition énergétique n’est pas respectée sur ces données.** La production électrique représentée est **en deçà de l’objectif de 23 %** pris comme référence dans l’exercice. La comparaison porte sur le mix électrique du DT1, tandis que l’objectif cité vise le bouquet énergétique.

### Q1.3

#### Solution

Le croisement des deux cartes du DT2 fait ressortir **la Bretagne** et **la Provence-Alpes-Côte d’Azur**. Ces régions ont des bassins de population, autour de Rennes et de Brest ou de Marseille et de Nice, et peu de grands sites de production sur la carte. L’apport d’électricité par les lignes venant d’autres régions devient déterminant. Une forte demande ou l’indisponibilité d’une ligne peut entraîner une saturation du réseau et des coupures locales.

### Q1.4

#### Solution

En isolant le courant dans la formule de la puissance triphasée, on obtient

$$
I = \frac{P}{\sqrt{3}\,U\cos\varphi}
$$

Pour $P=2{,}6\times 10^9\,\mathrm{W}$, $U=4{,}0\times 10^5\,\mathrm{V}$ et $\cos\varphi=1$, le courant par phase vaut

$$
\boxed{I \simeq 3{,}75\times 10^3\,\mathrm{A}}
$$

### Q1.5

#### Solution

Un conducteur a une longueur de $3{,}0\times 10^5\,\mathrm{m}$ et une section de $1{,}3\times 10^{-3}\,\mathrm{m^2}$. On exprime la résistivité en $\Omega\cdot\mathrm{m}$.

$$
R = \rho\frac{L}{S}
$$

$$
R \simeq 6{,}46\,\Omega
$$

Les trois phases dissipent au total, avec la valeur de $I$ avant arrondi,

$$
P_{\text{pertes}} = 3RI^2
$$

$$
\boxed{P_{\text{pertes}} \simeq 273\,\mathrm{MW}}
$$

La fraction perdue par rapport à la puissance au départ est

$$
t_{\text{pertes}} = \frac{P_{\text{pertes}}}{P}
$$

$$
\boxed{t_{\text{pertes}} \simeq 10{,}5\,\%}
$$

### Q1.6

#### Solution

Environ **un dixième de la puissance** de départ est dissipé par effet Joule dans l’hypothèse du sujet. Ces pertes sont donc importantes. Implanter des moyens de production renouvelable près des foyers de consommation, par exemple une production hydrolienne ou éolienne en Bretagne, réduirait l’appel aux lignes de transport et augmenterait la part des renouvelables dans la production. Des interconnexions permettraient de compléter cet apport quand la production locale baisse.

## Partie 2 — Étude du projet hydrolien « Eussabella »

## Partie 2.1 — Implantation de l’hydrolienne

### Q2.1.1

#### Solution

L’hydrolienne reçoit **l’énergie cinétique de l’eau**. L’hélice la convertit en énergie mécanique de rotation et la génératrice fournit **de l’énergie électrique**. À masse volumique et section de captage fixées, le DT3 donne une puissance disponible proportionnelle au cube de la vitesse de l’eau. **La vitesse du courant marin** est donc le facteur externe déterminant.

### Q2.1.2

#### Solution

Les courbes du DT4 passent des vitesses positives aux vitesses négatives vers le milieu du cycle. Le signe positif indique un écoulement dans le sens de référence et le signe négatif **un écoulement dans le sens opposé**. Ce changement de signe traduit l’inversion du courant de marée.

### Q2.1.3

#### Solution

Un nœud représente $1\,852\,\mathrm{m}$ parcourus en $3\,600\,\mathrm{s}$. Pour une vitesse de valeur numérique $v_{\text{nœuds}}$ en nœuds, sa valeur numérique en mètres par seconde est

$$
v_{\mathrm{SI}} = \frac{1\,852}{3\,600}\,v_{\text{nœuds}}
$$

| Coefficient de marée | Vitesse moyenne (nœuds) | Vitesse moyenne ($\mathrm{m\cdot s^{-1}}$) |
| --- | ---: | ---: |
| 0 à 40 | 0,48 | **0,247** |
| 40 à 70 | 2,48 | **1,28** |
| 70 à 100 | 3,5 | **1,80** |
| Supérieur à 100 | 4 | **2,06** |

### Q2.1.4

#### Solution

D’après le tableau 4 du DT4, la première classe de marées est défavorable. Les deux classes intermédiaires sont favorables, soit $40\,\%+43\,\%$ des marées. La dernière est optimale, avec $14\,\%$ des marées. Les conditions sont donc **favorables ou optimales pour 97 % des marées**. Le Fromveur est exploitable au regard du critère de vitesse.

### Q2.1.5

#### Solution

- **Environnemental** — La production valorise une ressource renouvelable et réduit le recours au fioul, donc les émissions liées à sa combustion.
- **Économique** — Les courants sont exploitables et la proximité d’Ouessant limite les pertes de transport. Le site à 65 m reste accessible au treuil prévu, dont la limite est de 70 m, et la production locale réduit la consommation de fioul.
- **Social** — L’installation alimente l’île et sa profondeur de 65 m dépasse le seuil de 40 m prévu pour maintenir la possibilité de pratiquer le chalutage.

## Partie 2.2 — Quelle gestion énergétique pour l’île ?

### Q2.2.1

#### Solution

Pour l’hydrolienne D10 de diamètre $D=10\,\mathrm{m}$, la surface du disque de captage vaut

$$
A = \pi\left(\frac{D}{2}\right)^2
$$

$$
A \simeq 78{,}5\,\mathrm{m^2}
$$

Avec $\rho=1\,025\,\mathrm{kg\cdot m^{-3}}$ et $V=2\,\mathrm{m\cdot s^{-1}}$, la formule du DT3 donne

$$
P_{\text{cinétique}} = \frac{1}{2}\rho V^3 A
$$

$$
\boxed{P_{\text{cinétique}} \simeq 322\,\mathrm{kW}}
$$

### Q2.2.2

#### Solution

Dans le DR1, les cinq flux à renseigner sont les suivants.

| Liaison | Nature de l’énergie |
| --- | --- |
| Courant marin vers l’hélice | Cinétique de l’eau |
| Hélice vers génératrice | Mécanique de rotation |
| Génératrice vers modulateur | Électrique produite |
| Modulateur vers câbles | Électrique adaptée |
| Sortie des câbles | Électrique livrée à terre |

Le rendement global est le produit des rendements successifs.

$$
\eta_{\text{globale}} = 0{,}56\times 0{,}90\times 0{,}90\times 0{,}985
$$

$$
\boxed{\eta_{\text{globale}} \simeq 44{,}7\,\%}
$$

### Q2.2.3

#### Solution

La puissance électrique récupérable à terre au régime considéré vaut

$$
P_{\text{terre}} = \eta_{\text{globale}}P_{\text{cinétique}}
$$

$$
\boxed{P_{\text{terre}} \simeq 144\,\mathrm{kW}}
$$

### Q2.2.4

#### Solution

La part $r_n$ de la consommation journalière représentée par la production de $n$ hydroliennes est

$$
r_n = \frac{E_n}{E_{\text{consommée}}}
$$

Pour $E_{\text{consommée}}=84\,471\,\mathrm{kWh}$, les valeurs inscrites au DR2 donnent

| Nombre d’hydroliennes | Énergie inscrite au DR2 (kWh) | Part de la consommation |
| ---: | ---: | ---: |
| 1 | 16 995 | **20,12 %** |
| 2 | 33 990 | **40,24 %** |
| 4 | 67 980 | **80,48 %** |
| 6 | 135 960 | **160,95 %** |

La dernière énergie imprimée correspond à huit fois celle d’une hydrolienne. Avec la même production journalière par machine, **six hydroliennes donneraient 101 970 kWh, soit 120,72 %**.

### Q2.2.5

#### Solution

Deux hydroliennes produisent l’équivalent de 40,24 % de la consommation journalière de référence, et quatre en produisent 80,48 %. Même en supposant une production proportionnelle au nombre de machines, trois n’atteindraient que 60,36 %. **Il faut entourer 4 sur le DR2** pour satisfaire le critère théorique d’au moins 70 %.

### Q2.2.6

#### Solution

Sur le DR2, il faut surligner **la courbe en tirets et points orange des quatre hydroliennes**, dont les plateaux sont à 4 000 kW. Elle est tantôt au-dessus, tantôt au-dessous de la courbe rouge de consommation.

L’écart est la puissance produite moins la puissance consommée. Le complément thermique vaut

$$
P_{\text{groupes}} = \max(0, P_{\text{consommation}}-P_{\text{hydroliennes}})
$$

Les lectures au droit des heures indiquées donnent les valeurs suivantes. La ligne de 16 h est préremplie dans le DR2.

| Heure | Production des quatre hydroliennes (kW) | Consommation (kW) | Écart production moins consommation (kW) | Complément des groupes (kW) |
| --- | ---: | ---: | ---: | ---: |
| 16 h | 4 000 | 3 000 | +1 000 | 0 |
| 6 h | ≈ 1 250 | ≈ 3 300 | ≈ −2 050 | ≈ 2 050 |
| 9 h | ≈ 4 000 | ≈ 3 150 | ≈ +850 | 0 |
| 11 h | ≈ 3 400 | ≈ 3 900 | ≈ −500 | ≈ 500 |

**Les groupes électrogènes fournissent le déficit instantané.** Sans stockage, une surproduction hydrolienne à une heure donnée est indisponible pour couvrir un déficit ultérieur. Le taux journalier de la Q2.2.5 porte sur la production totale. **Conclusion :** les deux sources sont complémentaires : les hydroliennes ne couvrent pas la consommation à toutes les heures (déficit à 6 h et à 11 h), et l’excédent de 9 h et de 16 h ne peut pas être stocké. Les groupes électrogènes restent donc indispensables.

## Partie 2.3 — Assurer l’ancrage de l’hydrolienne

### Q2.3.1

#### Solution

Les composantes verticales des forces exercées par les pieds sur le sol, données au DT5, sont les suivantes.

| Pied | $F_z$ (kN) |
| --- | ---: |
| Arrière | **−1 500** |
| Avant droit | **−750** |
| Avant gauche | **−750** |

Le signe négatif indique un effort dirigé vers le bas.

### Q2.3.2

#### Solution

Le cas le plus défavorable pour l’enfoncement est celui d’un pied avant, dont la force d’appui a la plus faible intensité. Pour $R_{\text{sol}}=25\times 10^6\,\mathrm{Pa}$, on obtient

$$
S = \frac{|F_z|}{R_{\text{sol}}}
$$

$$
S = 0{,}030\,\mathrm{m^2}
$$

$$
\boxed{S = 30\,000\,\mathrm{mm^2}}
$$

Sur le DR3, on part de cette ordonnée, on rejoint la courbe horizontalement, puis on projette sur l’axe des abscisses. On lit **environ 175 mm**. Cette profondeur dépasse les 150 mm exigés pour le pied le moins chargé. **Le critère d’ancrage est donc satisfait pour les trois pieds au posage.**

## Partie 2.4 — Surveillance du bon positionnement de l’hydrolienne

### Q2.4.1

#### Solution

Il faut choisir **une sortie analogique en courant de 4 à 20 mA**. Le DT6 indique une faible sensibilité aux parasites pour les signaux en courant. Le signal normal reste au moins égal à 4 mA, ce qui permet de distinguer une liaison coupée, qui donne un courant nul, d’une mesure au bas de la plage.

### Q2.4.2

#### Solution

La fiche du DT6 indique que l’**IS1AxxP18** est un inclinomètre **à un axe** doté d’une **boucle de courant de 4 à 20 mA**. Il convient à la surveillance de l’angle d’assiette et à la détection d’une rupture de liaison. Le choix de l’étendue de mesure (±10°, ±45° ou ±60°, figure 10) dépend de l’amplitude maximale à surveiller.

## Partie 2.5 — Organisation matérielle du dispositif de communication

### Q2.5.1

#### Solution

La liaison entre l’hydrolienne et le poste de contrôle doit couvrir 2 km. Dans le tableau 2, **la fibre optique monomode** est le seul support dont la portée atteint cette distance, avec un maximum de 5 km. Elle permet aussi la communication bidirectionnelle simultanée.

### Q2.5.2

#### Solution

Le DT7 indique le préfixe `/29` pour le sous-réseau de la ferme. Le masque a trois octets pleins et un dernier octet `11111000`, dont la valeur est $128+64+32+16+8$. **Le masque décimal est 255.255.255.248.**

### Q2.5.3

#### Solution

On effectue un **ET bit à bit** entre l’adresse d’une unité, par exemple `192.168.1.2`, et le masque `255.255.255.248`. Les trois premiers octets restent identiques. Sur le dernier, `00000010 ET 11111000` donne `00000000`. **Le réseau est 192.168.1.0/29.**

### Q2.5.4

#### Solution

Les trois bits d’hôte offrent huit adresses. `192.168.1.0` désigne le réseau et `192.168.1.7` est l’adresse de diffusion. Les **six adresses d’hôtes**, de `192.168.1.1` à `192.168.1.6`, permettent d’adresser quatre hydroliennes, le routeur et le serveur.

Le DT7 attribue par erreur l’adresse de diffusion au serveur. En donnant au serveur l’adresse libre `192.168.1.1`, les six adresses utilisables sont occupées. **Réponse : non.** Seule l’adresse `192.168.1.1` est libre, mais le serveur doit recevoir une adresse d’hôte valide : il ne reste alors aucune adresse pour une cinquième hydrolienne. La supervision de plus de quatre hydroliennes exige donc de modifier le plan d’adressage.

## Partie 2.6 — Montage de la nacelle sur l’embase en toute sécurité

### Q2.6.1

#### Solution

La masse de 90 tonnes vaut $90\,000\,\mathrm{kg}$. L’intensité du poids est

$$
P = mg
$$

$$
\boxed{P = 882\,900\,\mathrm{N}}
$$

### Q2.6.2

#### Solution

Sur le DR4, tracer les droites $(AC)$ et $(BC)$ et orienter les deux tractions vers $C$. Le bilan des actions extérieures sur la nacelle est le suivant. Les deux intensités des tractions se lisent à la question suivante.

| Force | Point d’application | Direction | Sens | Intensité (N) |
| --- | --- | --- | --- | ---: |
| Poids | $G$ | Verticale | Vers le bas | 882 900 |
| Traction gauche | $A$ | Droite $(AC)$ | De $A$ vers $C$ | À déterminer |
| Traction droite | $B$ | Droite $(BC)$ | De $B$ vers $C$ | À déterminer |

### Q2.6.3

#### Solution

À l’équilibre, le triangle des forces est fermé.

$$
\vec P+\vec F_A+\vec F_B = \vec 0
$$

À l’échelle de 1 cm pour 150 kN, on trace d’abord le poids vertical vers le bas, de longueur $882{,}9/150$, soit 5,89 cm. Depuis sa pointe, on trace une parallèle à $(AC)$. Depuis son origine, on trace une parallèle à $(BC)$. L’intersection est l’extrémité de $\vec F_A$ et l’origine de $\vec F_B$, qui revient à l’origine du poids.

La construction donne deux côtés d’environ 3,0 cm, conformément à la symétrie du DR4. On complète le tableau avec **environ 450 000 N en $A$ et en $B$**.

### Q2.6.4

#### Solution

On applique la relation donnée pour l’élingage à quatre brins.

$$
F_{\text{élingue}} = \frac{F_A}{2\cos 15^\circ}
$$

Avec $F_A$ voisin de 450 kN, chaque élingue est soumise à un effort de

$$
\boxed{F_{\text{élingue}} \simeq 2{,}3\times 10^5\,\mathrm{N}}
$$

### Q2.6.5

#### Solution

Le montage s’effectue à terre, donc à l’extérieur. Avec le coefficient 3, la charge limite de travail requise par élingue vaut au moins

$$
\mathrm{CLT}_{\min} = 3F_{\text{élingue}}
$$

$$
\mathrm{CLT}_{\min} \simeq 7{,}0\times 10^5\,\mathrm{N}
$$

La GPL 50 est limitée à 500 kN. La **GPL 80**, dont la charge limite est **800 kN** d’après le DT8, est la première référence du tableau qui satisfait le critère.

## Bilan

Le transport étudié dissipe environ 10,5 % de la puissance au départ. Le site du Fromveur présente des courants exploitables, et quatre hydroliennes atteignent le seuil théorique de production journalière. Les groupes électrogènes restent nécessaires aux heures de déficit. La profondeur d’ancrage, la surveillance de l’assiette et le choix de l’élingue satisfont les critères étudiés. La capacité du réseau local est limitée à quatre hydroliennes après attribution d’une adresse d’hôte valide au serveur.
