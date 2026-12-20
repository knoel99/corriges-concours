# Bac technologique STI2D — Enseignements technologiques transversaux 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0b32633d393833cfbba1946a8a1efb24effd2aee#diff-c6bd79531bbdeb2494e24f2314554ce76994ed7629e2a7fa079fc738c1614d66) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux (19ET2D, 4 h, coefficient 8, calculatrice autorisée) étudie le refuge du Goûter, situé à 3 835 m d’altitude et isolé des réseaux. La première partie examine son enveloppe, son autonomie énergétique et sa gestion à distance. La seconde compare trois matériaux pour l’ossature et vérifie une barre de contreventement. Les deux parties sont indépendantes.

## Partie 1 — Comment tendre vers un refuge autonome ?

La conception associe la réduction des besoins, la production locale d’énergie et la supervision des équipements.

## 1.1 — Comment choisir l’enveloppe du refuge afin de limiter les déperditions thermiques ?

### Q1.1.1

#### Solution

Pour le parallélépipède de base carrée de côté $a$ et de hauteur $h$, on compte les deux bases, dont le sol, et les quatre faces latérales. Le cube de côté $b$ compte six faces de même aire.

$$S_{\mathrm{par}} = 2a^2+4ah$$

$$S_{\mathrm{cube}} = 6b^2$$

Le DR1 donne $a=11{,}10\,\mathrm{m}$, $h=13\,\mathrm{m}$ et $b=11{,}70\,\mathrm{m}$. On retient le volume commun de $1\,600\,\mathrm{m^3}$ indiqué dans le tableau, puis on calcule $C=V/S$.

| Cellule à compléter dans le DR1 | Parallélépipède | Cube |
|---|---:|---:|
| Surface extérieure $S$ | **823,62 m²** | **821,34 m²** |
| Compacité $C$ | **1,94 m** | **1,95 m** |

### Q1.1.2

#### Solution

À volume égal, l’ovoïde présente la plus petite surface extérieure, 640 m², et la plus forte compacité, 2,50 m. Son enveloppe offre environ 22 % de surface d’échange en moins que celle du cube. **À isolation comparable, la forme ovoïde réduit les déperditions thermiques.**

### Q1.1.3

#### Solution

La résistance thermique surfacique d’une couche est $R=e/\lambda$. Pour la laine de roche, les cases du DR2 reçoivent **$e=0{,}030\,\mathrm{m}$** et **$\lambda=0{,}041\,\mathrm{W\,m^{-1}\,K^{-1}}$**.

$$R_{\mathrm{roche}} = \frac{0{,}030}{0{,}041}\,\mathrm{m^2\,K\,W^{-1}}$$

$$\boxed{R_{\mathrm{roche}} \approx 0{,}73\,\mathrm{m^2\,K\,W^{-1}}}$$

Les résistances du DR2 s’additionnent dans le modèle de la paroi.

$$R_{\mathrm{globale}} = (1{,}82+5{,}26+0{,}73+0{,}10)\,\mathrm{m^2\,K\,W^{-1}}$$

$$\boxed{R_{\mathrm{globale}} \approx 7{,}91\,\mathrm{m^2\,K\,W^{-1}}}$$

### Q1.1.4

#### Solution

La résistance de $7{,}91\,\mathrm{m^2\,K\,W^{-1}}$ dépasse les trois seuils du tableau, respectivement 2,5, 3 et $4\,\mathrm{m^2\,K\,W^{-1}}$. Elle vaut presque deux fois le seuil le plus élevé, celui du type RT 2012. **La performance d’isolation de la paroi est supérieure aux trois références du sujet.**

### Q1.1.5

#### Solution

La compacité de l’ovoïde réduit la surface totale d’échange et l’isolation limite le flux thermique qui traverse chaque mètre carré de paroi. **Ces deux effets diminuent le besoin de chauffage et donc la consommation énergétique du refuge.**

## 1.2 — Comment tendre vers une autonomie énergétique totale ?

### Q1.2.1

#### Solution

| Point de l’IBD du DT1 | Type d’énergie | Flux correspondant |
|---|---|---|
| 1 | **Chimique** | Combustible à l’entrée de l’unité de cogénération |
| 2 | **Solaire** | Rayonnement reçu par les modules photovoltaïques |
| 3 | **Électrique** | Sortie des modules vers les régulateurs MPPT |
| 4 | **Électrique** | Échange entre les régulateurs et les batteries |
| 5 | **Thermique** | Chaleur récupérée de la cogénération |

Cases à cocher sur le DR3.

| Constituant | Convertir l’énergie | Stocker l’énergie | Adapter l’énergie |
|---|:---:|:---:|:---:|
| Onduleur | | | ✓ |
| Capteur solaire thermique | ✓ | | |
| Batterie électrique | | ✓ | |
| Pompes des circuits hydrauliques d’eau froide | ✓ | | |

L’onduleur adapte l’énergie électrique en produisant de l’alternatif à partir du continu. Le capteur transforme le rayonnement solaire en chaleur, la batterie met de l’énergie en réserve et les pompes fournissent de l’énergie hydraulique à partir d’énergie électrique.

### Q1.2.2

#### Solution

L’échangeur du fondoir reçoit **la chaleur des capteurs solaires thermiques, la chaleur récupérée sur la cogénération et la chaleur des occupants de la salle commune récupérée par les ventilo-convecteurs** (DT1).

$$V_{\mathrm{jour}} = 120\times 11{,}6\,\mathrm{L}$$

$$V_{\mathrm{jour}} = 1\,392\,\mathrm{L}$$

Cela représente environ $1\,392\,\mathrm{kg}$ d’eau par jour. L’énergie massique $q$ additionne le chauffage de la glace de $-10$ à $0\,^\circ\mathrm{C}$, sa fusion et le chauffage de l’eau de $0$ à $10\,^\circ\mathrm{C}$.

$$q = (5{,}72+92{,}5+11{,}7)\,\mathrm{Wh\,kg^{-1}}$$

$$E_{\mathrm{jour}} = m_{\mathrm{jour}}q$$

$$\boxed{E_{\mathrm{jour}} \approx 153\,\mathrm{kWh\,jour^{-1}}}$$

### Q1.2.3

#### Solution

| Zone vide du DR3, de gauche à droite | Comparaison et décision du DT3 | Signe |
|---|---|:---:|
| De 5 h à environ 9 h | La production est insuffisante et la charge initiale est de 29 %. La cogénération démarre. | **=** |
| D’environ 9 h à midi | La production excède la consommation et la batterie peut emmagasiner le surplus. | **+** |
| D’environ 13 h à 16 h | La production redevient excédentaire et la batterie peut encore se charger. | **+** |

Entre les deux périodes de charge, le **−** déjà inscrit correspond à la décharge pendant le déficit photovoltaïque autour de midi.

### Q1.2.4

#### Solution

De 15 h à 18 h, l’effectif total augmente et la salle commune atteint 120 occupants vers 18–19 h. Le DR3 présente un pic de consommation proche de 14 kW vers 19 h. Les documents n’attribuent pas ce pic à une pièce : l’éclairage, la cuisine et la ventilation de la salle commune en sont des causes plausibles.

En soirée, les occupants passent dans les dortoirs. L’effectif reste de 120 personnes, tandis que la puissance appelée retombe vers 5 à 6 kW. Vers 2–3 h, environ 96 occupants sont de nouveau dans la salle commune et la puissance remonte vers 11 kW. Elle redescend à l’approche de 5 h, au moment où la salle commune se vide et où l’effectif total baisse. **À effectif égal, la répartition entre dortoirs et salle commune modifie la demande électrique.**

### Q1.2.5

#### Solution

Le DT5 conduit à additionner les cinq postes de consommation électrique. La production photovoltaïque du jour vaut $69\,\mathrm{kWh}$.

$$E_{\mathrm{cons}} = (7+6+30+8+41)\,\mathrm{kWh\,jour^{-1}}$$

$$\boxed{E_{\mathrm{cons}} = 92\,\mathrm{kWh\,jour^{-1}}}$$

$$E_{\mathrm{appoint}} = E_{\mathrm{cons}}-E_{\mathrm{PV}}$$

$$\boxed{E_{\mathrm{appoint}} = 23\,\mathrm{kWh\,jour^{-1}}}$$

Pour une journée type avec le même état de charge au début et à la fin, les batteries décalent l’utilisation de l’énergie solaire dans le temps et leur contribution nette au bilan est nulle. **Les 23 kWh manquants doivent donc être fournis chaque jour par la cogénération, même par beau temps.**

### Q1.2.6

#### Solution

L’enveloppe limite les besoins de chauffage. Le photovoltaïque fournit 69 des 92 kWh d’électricité de la journée de beau temps, et le solaire thermique ainsi que la récupération de chaleur alimentent notamment le fondoir. Les batteries restituent le surplus photovoltaïque aux heures de déficit. L’automate déclenche la cogénération si l’apport solaire est insuffisant et que les batteries sont chargées à moins de 30 %. **Le refuge fonctionne en site isolé grâce à ces moyens locaux. Une autonomie énergétique totale demanderait de couvrir aussi l’appoint assuré par le combustible livré.**

## 1.3 — Quel est l’intérêt d’avoir une gestion technique à distance du refuge ?

### Q1.3.1

#### Solution

| Point du DT6 | Type de signal | Justification |
|---|---|---|
| 1 | **Analogique** | La tension de la sonde varie sur la plage 0–10 V. |
| 2 | **Numérique** | Le réseau IP transporte des données codées. |
| 3 | **Tout ou rien** | La commande de pompe et l’indication de défaut ont chacune deux états. |
| 4 | **Numérique** | Le bus Modbus RS485 transmet des trames codées. |

Le **GPRS/2G+** est le seul moyen du DT7 dont la portée maximale annoncée (12 km) couvre la distance de 10 km du scénario. Son débit de 50 kbit/s est adapté aux messages de mesure et d’alarme, sous réserve de couverture radio effective.

### Q1.3.2

#### Solution

La sonde associe linéairement les températures de 0 à $50\,^\circ\mathrm{C}$ aux tensions de 0 à 10 V, avec origine commune.

$$U = \frac{7}{50}\times 10\,\mathrm{V}$$

$$\boxed{U = 1{,}4\,\mathrm{V}}$$

Le codage de l’automate est linéaire sur la même plage de tension, de 0 à 1 000. Pour la valeur entière $N$ de la variable, on obtient

$$N = \frac{1{,}4}{10}\times 1\,000$$

$$\boxed{N = (140)_{10}}$$

$$\boxed{(140)_{10} = (10001100)_2}$$

### Q1.3.3

#### Solution

Le masque **255.255.255.0** fixe les 24 premiers bits. L’adresse de réseau est `10.121.33.0` et celle de diffusion est `10.121.33.255`. **Les adresses attribuables vont de `10.121.33.1` à `10.121.33.254`, bornes incluses.**

$$N_{\mathrm{hotes}} = 2^8-2$$

Les **254 adresses** disponibles suffisent pour les trois automates, l’interface de communication et le poste local de GTB visibles sur le réseau du DT6.

### Q1.3.4

#### Solution

En appliquant le découpage des trames du DT9, les repères à reporter sur le DR4 sont les suivants.

| Trame | À entourer en bleu | À entourer en vert |
|---|---|---|
| Requête `11 03 00 81 00 01 25 3D` | Premier octet **`11`** | |
| Réponse `11 03 02 04 CD 02 8E` | Premier octet **`11`** | Octets de donnée **`04 CD`** |

La requête demande un mot (`00 01`) à l’adresse `00 81`. Dans la réponse, le premier `02`, après le code fonction `03`, indique que ce mot occupe deux octets.

### Q1.3.5

#### Solution

L’adresse d’esclave vaut

$$\left(11\right)_{16} = 1\times 16+1$$

Elle désigne donc le **compteur C, esclave n° 17**. L’adresse `00 81` correspond, dans le DT9, à la puissance active totale absorbée en watts. Les deux octets renvoyés se lisent dans l’ordre poids fort puis poids faible.

$$\left(04\mathrm{CD}\right)_{16} = 4\times 16^2+12\times 16+13$$

$$\boxed{P_{\mathrm{active}} = 1\,229\,\mathrm{W}}$$

### Q1.3.6

#### Solution

**En période d’occupation**, la GTB permet de suivre les consommations et les productions, de détecter les défauts ou les surconsommations et d’ajuster la commande des équipements aux besoins. **En période de fermeture**, elle surveille les installations hors gel. Une température inférieure à $7\,^\circ\mathrm{C}$ dans la salle commune déclenche une alarme de l’automate A2 vers le poste distant. Depuis la vallée, l’exploitant peut ainsi décider d’une commande à distance ou d’une intervention sur place, selon le défaut constaté.

## 1.4 — Pourquoi choisir une unité de cogénération pour satisfaire les besoins énergétiques du refuge en cas de mauvais temps ?

### Q1.4.1

#### Solution

Le DR5 attribue à l’alternateur la fourniture des 94 kWh électriques pendant les 7 h de fonctionnement prévues.

$$P_{\mathrm{el,moy}} = \frac{E_{\mathrm{el}}}{t}$$

$$P_{\mathrm{el,moy}} = \frac{94}{7}\,\mathrm{kW}$$

La valeur à reporter sur le DR5 est

$$\boxed{P_{\mathrm{el,moy}} \approx 13{,}4\,\mathrm{kW}}$$

### Q1.4.2

#### Solution

Le DT11 donne **$2\,000\,\mathrm{tr\,min^{-1}}$** pour chacun des deux moteurs, diesel et gaz. Sur le DT13, la poulie motrice de 56 mm entraîne celle de 50 mm sur l’arbre intermédiaire. La poulie de 118 mm solidaire de cet arbre entraîne celle de 106 mm de l’alternateur. Sans glissement, le produit $nD$ est le même pour les deux poulies d’une même courroie.

$$n_{\mathrm{alt}} = n_{\mathrm{mot}}\frac{56}{50}\frac{118}{106}$$

$$\boxed{n_{\mathrm{alt}} \approx 2\,494\,\mathrm{tr\,min^{-1}}}$$

Cela correspond à environ 41,6 tours par seconde.

### Q1.4.3

#### Solution

Avec les rendements de la transmission et de l’alternateur donnés sur le DR5, la puissance mécanique à l’arbre du moteur vaut

$$P_{\mathrm{mot}} = \frac{P_{\mathrm{el}}}{\eta_1\eta_2}$$

$$P_{\mathrm{mot}} = \frac{13}{0{,}82\times 0{,}86}\,\mathrm{kW}$$

$$\boxed{P_{\mathrm{mot}} \approx 18{,}4\,\mathrm{kW}}$$

**L’unité diesel (21 kW) convient.** L’unité à gaz (17 kW) est sous-dimensionnée.

### Q1.4.4

#### Solution

Pour une consommation volumique $q_v$ de $6{,}7\,\mathrm{L\,h^{-1}}$ pendant 7 h, on obtient

$$V_{\mathrm{jour}} = q_v t$$

$$V_{\mathrm{jour}} = 46{,}9\,\mathrm{L}$$

La masse volumique de $850\,\mathrm{kg\,m^{-3}}$ vaut $0{,}850\,\mathrm{kg\,L^{-1}}$.

$$m_{\mathrm{jour}} = \rho V_{\mathrm{jour}}$$

$$\boxed{m_{\mathrm{jour}} \approx 39{,}9\,\mathrm{kg}}$$

### Q1.4.5

#### Solution

Le nombre $N$ de journées entières entre deux ravitaillements vérifie

$$Nm_{\mathrm{jour}} \leq 400\,\mathrm{kg}$$

Avec la masse journalière nominale, dix journées consomment environ 399 kg et onze journées environ 439 kg. **L’intervalle maximal est de 10 jours.**

### Q1.4.6

#### Solution

Pour une production équivalente d’électricité et de chaleur, le DT10 donne les consommations des groupes électrogènes et des chaudières ; la cogénération diesel reprend la masse journalière calculée à la question Q1.4.4. Les intervalles sont comptés en journées entières avec un apport maximal de 400 kg de combustible.

| Solution | Combustible par jour | Intervalle maximal |
|---|---:|---:|
| Cogénération diesel | 39,9 kg | 10 jours |
| Groupe électrogène et chaudière, au gaz | 38 + 10 = 48 kg | 8 jours |
| Groupe électrogène et chaudière, au diesel | 51 + 13 = 64 kg | 6 jours |

**La cogénération diesel consomme environ 24 kg de moins par jour que la combinaison au diesel et environ 8 kg de moins que la combinaison au gaz.** La chaleur récupérée sur le moteur sert en même temps que la production d’électricité. Le choix du maître d’ouvrage réduit la consommation de combustible et espace les ravitaillements en hélicoptère.

## Partie 2 — Avec quel matériau construire la structure du refuge ?

### Q2.1

#### Solution

Le DT15 donne une température maximale de $5{,}6\,^\circ\mathrm{C}$ en juin et en août, et une température minimale de $-32{,}5\,^\circ\mathrm{C}$ en février.

$$\Delta T = 5{,}6-(-32{,}5)$$

$$\Delta T = 38{,}1\,^\circ\mathrm{C}$$

Avec les coefficients du DT16, on applique la formule donnée.

$$\frac{\Delta L}{L_0}\times 100 = 100\,\alpha\,\Delta T$$

| Matériau | Coefficient $\alpha$ en $\mathrm{^\circ C^{-1}}$ | Allongement relatif |
|---|---:|---:|
| Bois lamellé-collé | $4\times 10^{-6}$ | **0,0152 %** |
| Acier | $11\times 10^{-6}$ | **0,0419 %** |
| Béton armé | $10\times 10^{-6}$ | **0,0381 %** |

### Q2.2

#### Solution

Le DT14 (exigence 004.2.1) impose une dilatation inférieure à 0,02 % de la longueur. L’allongement relatif de l’acier et celui du béton armé dépassent cette limite. **Seul le bois lamellé-collé respecte l’exigence avec 0,0152 %.**

### Q2.3

#### Solution

Le DT14 (exigence 004.2.2) impose de conserver au moins 60 % de la capacité portante pendant une heure. Dans le DT17, le bois lamellé-collé reste au-dessus de 60 % sur les 60 premières minutes et se situe vers 65 % à une heure. Les courbes de l’acier et du béton franchissent le seuil avant une heure et atteignent 0 % vers 30 et 50 min respectivement. **Seul le bois lamellé-collé satisfait l’exigence dans la comparaison proposée.**

### Q2.4

#### Solution

Pendant sa croissance, l’arbre capte du CO₂ atmosphérique et fixe du carbone dans le bois. Dans le périmètre retenu par le DR6 pour l’extraction et la fabrication, le crédit lié à ce stockage est supérieur aux émissions de production. **Le bilan de cette étape est donc négatif.**

### Q2.5

#### Solution

Avec la masse linéique $\mu$ du lamellé-collé, la masse de la poutre de 50 m vaut

$$m = L_0\mu$$

$$m = 3\,000\,\mathrm{kg}$$

À raison de 500 kg par voyage aller-retour, le nombre de voyages vaut

$$N = \frac{3\,000}{500}$$

$$N = 6$$

Les émissions sont exprimées dans le DR6 en kg éq. CO₂. Chaque aller-retour en hélicoptère représente 184 kg éq. CO₂. La fabrication de 3 tonnes de lamellé-collé est comptabilisée à −917 kg éq. CO₂ par tonne.

| Case à compléter sur le DR6 | Bois lamellé-collé |
|---|---:|
| Masse de matériau | **3 000 kg** |
| Nombre de voyages | **6** |
| Transport ($6\times 184$) | **1 104 kg éq. CO₂** |
| Extraction et fabrication ($3\times(-917)$) | **−2 751 kg éq. CO₂** |
| Total | **−1 647 kg éq. CO₂** |

Les totaux du DR6 sont de 5 446 kg éq. CO₂ pour l’acier et de 15 375 kg éq. CO₂ pour le béton armé. **Le lamellé-collé minimise le bilan carbone combiné de la poutre (exigence 002 du DT14).** Pour le transport seul (002.2), l’acier présente les émissions les plus faibles avec 920 kg éq. CO₂.

### Q2.6

#### Solution

Avec deux articulations et le poids négligé, les efforts aux extrémités sont axiaux. Le signe de la contrainte normale uniforme sur le DT18 distingue les deux sollicitations.

| Cas | Contrainte normale | Sollicitation de AE |
|---|---:|---|
| N° 1, refuge occupé | −2,1 MPa | **Compression simple** |
| N° 2, refuge vide | +3,2 MPa | **Traction simple** |

### Q2.7

#### Solution

En traction, on rapporte la contrainte limite du matériau à la contrainte normale simulée dans le cas n° 2.

$$s_{\mathrm{reel}} = \frac{\sigma_{\mathrm{lim,traction}}}{\lvert\sigma_{\mathrm{sim}}\rvert}$$

$$s_{\mathrm{reel}} = \frac{19{,}5}{3{,}2}$$

$$\boxed{s_{\mathrm{reel}} \approx 6{,}1}$$

Le coefficient réel dépasse le minimum de 3. **La barre AE est correctement dimensionnée vis-à-vis de la contrainte normale de traction dans ce cas.**

### Q2.8

#### Solution

**Le bois lamellé-collé est adapté au site du refuge.** Sa faible dilatation limite les variations de longueur entre l’hiver et l’été. Dans le scénario d’incendie du DT17, sa capacité portante reste suffisante pendant l’heure requise, ce qui ménage le délai d’évacuation. Le contreventement AE satisfait la vérification en traction dans le cas n° 2. Enfin, la poutre réalisée en plusieurs éléments est compatible avec le montage par hélicoptère et présente le meilleur bilan carbone sur le périmètre extraction, fabrication et transport.

## Bilan

L’enveloppe réduit la demande avant tout recours aux systèmes actifs. Le stockage permet de décaler l’usage de la production solaire et la cogénération fournit l’appoint. La GTB permet de surveiller cet équilibre à distance, y compris en période de fermeture.

Pour l’ossature, le lamellé-collé répond aux critères de dilatation et de tenue au feu et minimise le bilan carbone total de la poutre. La vérification du coefficient de sécurité confirme la résistance de la barre AE en traction pour la sollicitation étudiée.
