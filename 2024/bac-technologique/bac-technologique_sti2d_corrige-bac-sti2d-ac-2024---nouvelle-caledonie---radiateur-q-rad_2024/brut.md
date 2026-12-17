# Bac technologique STI2D — Corrigé — Bac STI2D AC 2024 - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3a195f3211738424ca36fd19e028077c207fb153#diff-822930b4858cba41651d4cc05bd10512a9a629212bde0f8e1bcd3a1269bd0a11) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable dure 4 h. Ses deux parties indépendantes comportent 28 questions. La partie commune (2 h 30, 12 points) étudie la récupération de la chaleur des processeurs du Q.RAD et la rentabilité du service de calcul. La partie spécifique Architecture et Construction (1 h 30, 8 points) porte sur le plancher, l’éclairage et la cloison vitrée d’un terrarium tropical.

## Partie commune — Le radiateur numérique Q.RAD, une solution de chauffage innovante

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1
#### Solution

- **Environnement.** Déporter des calculs dans les logements permet de valoriser la chaleur des processeurs, de réduire les besoins de refroidissement des serveurs et de limiter la construction de centres de données.
- **Société.** Les occupants bénéficient d’une chaleur douce et silencieuse. Ils règlent la température souhaitée sur l’écran ou à distance.
- **Économie.** L’exploitant vend des heures de calcul aux entreprises à un tarif compétitif et rembourse aux occupants l’électricité consommée par les radiateurs.

### Q1.2
#### Solution

Les surfaces moyennes du DR1.1 sont les milieux des plages annoncées dans les DT1.1 et DT1.2.

$$
S_{\mathrm{moy}}=\frac{S_{\min}+S_{\max}}{2}
$$

$$
S_{\mathrm{Q.RAD}}=\frac{14+27}{2}\ \mathrm{m^2}
$$

$$
S_{\mathrm{inertie}}=\frac{15+19}{2}\ \mathrm{m^2}
$$

Le signe « + » désigne l’appareil le plus avantageux sur le critère considéré, « − » le moins avantageux et « = » une prestation comparable.

| Critère | Q.RAD | Radiateur basse consommation |
|---|---|---|
| Puissance de chauffe maximale | − (500 W) | + (1 500 W) |
| Chaleur douce | = Oui | = Oui |
| Pilotage à distance | = Oui | = Oui, le plus souvent |
| Surface de chauffage moyenne | + (20,5 m²) | − (17 m²) |
| Économies pour l’occupant | + Électricité remboursée | − Électricité à sa charge |
| Prix d’achat | − (4 000 €) | + (400 à 2 000 €) |

La ligne « Économies d’énergie » du DR1.1 est formulée « Économies pour le consommateur » dans le corrigé de référence. Les signes du tableau comparent le coût d’usage. Les données ne permettent pas de départager les appareils en kilowattheures pour les mêmes conditions de chauffe.

**Le Q.RAD couvre en moyenne 3,5 m² de plus et le chauffage est gratuit pour l’occupant.** Les économies à l’usage peuvent amortir le surcoût initial.

### Q1.3
#### Solution

Dans le DR1.2, **convertir** revient au **processeur de la carte mère**, qui dégage de la chaleur en effectuant les calculs. **Transmettre** revient au **dissipateur**, qui cède cette chaleur à la pièce.

### Q1.4
#### Solution

| Liaison de la chaîne de puissance du DR1.2 | Nature du flux |
|---|---|
| Réseau → alimenter | Électrique |
| Alimenter → distribuer | Électrique |
| Distribuer → convertir | Électrique |
| Convertir → transmettre | Thermique |

**La conversion a lieu dans le processeur.** Le flux reste thermique du dissipateur jusqu’au local chauffé.

### Q1.5
#### Solution

**Le même appareil rend deux services, le calcul à distance et le chauffage du logement.** La demande de chaleur règle l’activité des processeurs, dont le travail est vendu à des tiers. On peut retenir une **innovation de rupture** pour ce nouveau mode de fourniture et de financement du chauffage. Du seul point de vue du chauffage électrique régulé, l’amélioration du radiateur existant peut aussi être qualifiée d’**incrémentale**.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1
#### Solution

Le bloc « Conduction 1 » du mur 2 comporte trois paramètres (DT1.5).

| Paramètre | Variable du modèle | Unité |
|---|---|---|
| **Surface du mur** | `long_mur*haut_mur` | m² |
| **Épaisseur du béton** | `larg_beton` | m |
| **Conductivité thermique du béton** | `coef_cond_beton` | W/(m·K) |

### Q2.2
#### Solution

Le bloc du DR1.3 concerne une vitre de la fenêtre 1. Sa surface est le produit de sa hauteur par sa largeur.

$$
S_{\mathrm f}=h_{\mathrm f}\,l_{\mathrm f}
$$

$$
S_{\mathrm f}=1{,}1\times1{,}7\ \mathrm{m^2}
$$

Les deux valeurs à saisir sont **1,87 m² pour la surface** et **0,04 m pour l’épaisseur**. La conductivité reste celle du paramètre `coef_cond`.

### Q2.3
#### Solution

Sur le DT1.7, la température extérieure passe d’un minimum voisin de 3 à 4 °C à près de 20 °C. La consigne est annoncée à 19,5 °C dans l’énoncé et représentée vers 19 °C sur le graphique. **La température intérieure reste proche de la consigne tracée**, entre environ 18 et 20 °C. Elle est légèrement inférieure à cette ligne le matin et la dépasse un peu l’après-midi.

Pour un écart de température donné, la puissance thermique traversant une vitre plane vaut en valeur absolue

$$
\Phi=\frac{\lambda S}{e}\,\lvert\Delta T\rvert.
$$

| Paramètre du DR1.3 | Sens | Justification à autres paramètres fixés |
|---|---|---|
| Conductivité thermique | **−** | Un matériau moins conducteur laisse passer moins de chaleur. |
| Épaisseur | **+** | Une vitre plus épaisse accroît la résistance thermique. |
| Surface | **−** | La puissance perdue par la vitre est proportionnelle à sa surface. |

### Q2.4
#### Solution

Dans le DR1.4, on lit la température ambiante puis la consigne et on calcule l’écart signé.

$$
\varepsilon=\theta_c-\theta_a
$$

| Test effectué dans l’ordre | Branche « oui » | Branche « non » |
|---|---|---|
| $\varepsilon>2\,^\circ\mathrm C$ | $F_u=F_{\max}$ | Passer au deuxième test |
| $\varepsilon>1\,^\circ\mathrm C$ | $F_u=0{,}8F_{\max}$ | Passer au troisième test |
| $\varepsilon>0{,}5\,^\circ\mathrm C$ | $F_u=0{,}6F_{\max}$ | $F_u=0{,}4F_{\max}$ |

Chaque affectation termine le cycle. **Les seuils sont stricts.** À 0,5 °C d’écart ou en dessous, le processeur fonctionne à 40 %.

### Q2.5
#### Solution

Le DR1.5 se complète en soustrayant la température ambiante de la consigne à chaque instant, puis en appliquant les tests de Q2.4.

| Heure | Consigne (°C) | Ambiance (°C) | Écart (°C) | Fréquence en % du maximum |
|---|---:|---:|---:|---:|
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 |
| 7 h 15 | 19,5 | 17,3 | 2,2 | 100 |
| 7 h 45 | 19,5 | 18,5 | 1,0 | 60 |
| 8 h | 19,5 | 19,0 | 0,5 | 40 |
| 8 h 30 | 19,5 | 19,5 | 0,0 | 40 |
| 9 h | 16,5 | 19,7 | −3,2 | 40 |
| 9 h 30 | 16,5 | 19,2 | −2,7 | 40 |
| 10 h 30 | 16,5 | 17,5 | −1,0 | 40 |

Chronogramme en paliers de 6 h à 11 h, avec les instants de franchissement lus approximativement sur la courbe.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └────────────────────────────────────
      6 h   6 h 45    │    │  8 h                              11 h
                   7 h 20  │
                        7 h 45
```

Sous la consigne de 19,5 °C, l’ambiance franchit successivement 17,5 °C, 18,5 °C et 19 °C. Ces passages commandent les descentes à 80 %, 60 % puis 40 %. À 9 h, la baisse de consigne maintient le dernier palier.

**Les processeurs fonctionnent le plus souvent à 40 % de leur fréquence maximale**, avant 6 h 45 puis à partir de 8 h.

### Q2.6
#### Solution

Pour un radiateur de puissance moyenne 425 W, la durée de calcul du film est de 5 000 h.

$$
E=P_{\mathrm{moy}}\,t
$$

$$
E=0{,}425\times5\,000\ \mathrm{kWh}
$$

$$
\boxed{E=2\,125\ \mathrm{kWh}}
$$

Avec la consommation quotidienne indiquée de 10 kWh, la durée en jours est donnée par

$$
N=\frac{E}{E_{\mathrm{jour}}}
$$

$$
N=\frac{2\,125}{10}\ \text{jours}
$$

$$
\boxed{N=212{,}5\ \text{jours}}
$$

Le film est donc achevé **au cours du 213e jour**. À 425 W sans interruption, la consommation en 24 h serait légèrement supérieure.

$$
E_{24\,\mathrm h}=0{,}425\times24\ \mathrm{kWh}
$$

Ce régime de 10,2 kWh par jour correspond à 5 000 h de fonctionnement continu, soit 208 jours et 8 h.

### Q2.7
#### Solution

Le dernier octet comporte huit bits. L’adresse du réseau `192.168.23.0` et l’adresse de diffusion `192.168.23.255` sont réservées.

$$
N_{\text{hôtes}}=2^8-2
$$

**Les 254 adresses utilisables suffisent aux 240 radiateurs.** Il en reste 14 avant prise en compte des autres équipements.

| Octet source du DT1.8 | Calcul en base dix | Valeur |
|---|---|---:|
| `C0` | $12\times16+0$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0\times16+0$ | 0 |
| `16` | $1\times16+6$ | 22 |

**L’adresse source de la trame est `192.168.0.22`.** Son troisième octet diffère de celui du réseau annoncé pour le parc.

### Q2.8
#### Solution

Après l’en-tête `07 04` du DT1.8, le compteur d’énergie vaut **`00 00 07 62`** en hexadécimal. Les deux octets de tête sont nuls.

$$
n=7\times16^2+6\times16+2
$$

On obtient **1 890 impulsions**. Pour un coefficient $k$ de 300 impulsions par kilowattheure, la consommation quotidienne devient

$$
E_1=\frac{n}{k}
$$

$$
E_1=\frac{1\,890}{300}\ \mathrm{kWh}
$$

$$
\boxed{E_1=6{,}3\ \mathrm{kWh}}
$$

Le gain relatif à la consommation initiale de 10 kWh par jour est

$$
G=\frac{E_0-E_1}{E_0}\times100
$$

$$
G=\frac{10-6{,}3}{10}\times100
$$

**Le gain est de 37 %, soit 3,7 kWh par jour et par radiateur.**

### Q2.9
#### Solution

Sur le diagramme du DT1.9, on retient les matériaux de conductivité au moins égale à 100 W/(m·K) et de prix strictement inférieur à 10 €/kg. La zone recherchée est sur ou au-dessus de l’horizontale 100 et strictement à gauche de la verticale 10. Les domaines des familles sont peu lisibles sur le diagramme fourni. Le corrigé de référence retient des **alliages d’aluminium, de cuivre et de magnésium**.

### Q2.10
#### Solution

Pour un dissipateur de volume $V$, de masse volumique $\rho$ et d’empreinte massique $c$, la masse et l’empreinte carbone sont données par

$$
m=\rho V
$$

$$
B=m\,c
$$

Pour l’alliage d’aluminium, le DT1.10 donne une masse volumique de 2,7 kg/dm³ et une empreinte de 12,5 kg de CO₂ par kilogramme d’alliage.

$$
B_{\mathrm{Al}}=2{,}5\times2{,}7\times12{,}5\ \mathrm{kg\ de\ CO_2}
$$

| Alliage | Volume (dm³) | Masse volumique (kg/dm³) | Masse (kg) | Empreinte (kg de CO₂/kg) | Bilan (kg de CO₂) |
|---|---:|---:|---:|---:|---:|
| Aluminium | 2,5 | 2,7 | 6,75 | 12,5 | **84,38** |
| Cuivre | 2,5 | 8,9 | 22,25 | 5,3 | 117,93 |
| Magnésium | 2,5 | 1,8 | 4,50 | 23,5 | 105,75 |

**L’alliage d’aluminium a l’empreinte carbone la plus faible à volume identique.** La masse élevée de l’alliage de cuivre annule l’avantage de sa faible empreinte par kilogramme.

### Q2.11
#### Solution

Dans un logement neuf bien isolé, les faibles déperditions limitent le besoin de chauffage. Les processeurs sont moins sollicités et l’exploitant vend moins de calculs. **La solution est économiquement plus intéressante dans un logement ancien plus déperditif**, si la puissance installée suffit à couvrir les besoins. L’amélioration de l’isolation reste favorable aux économies d’énergie.

Une piscine couverte, des locaux scolaires occupés en hiver ou des ateliers ayant un besoin thermique régulier peuvent aussi valoriser la chaleur des calculs.

## Partie spécifique — Architecture et Construction · Confort de l’habitat

## Partie A — Comment mettre en œuvre et étudier la structure du terrarium ?

### QA.1
#### Solution

Les vivaces sauvages demandent de 12 à 18 cm de substrat (DTS2.2). Avec les 18 cm du DRS2.2, l’épaisseur disponible pour la couche végétale sous le sommet du muret est

$$
e_{\text{vég}}=H-e_{\mathrm{isolant}}-e_{\mathrm{billes}}-e_{\mathrm{substrat}}
$$

$$
e_{\text{vég}}=(50-10-5-18)\ \mathrm{cm}.
$$

Coupe A-A du DRS2.1, du haut vers le bas, avec relevés de la membrane contre les bords.

```text
Sommet du muret                         50 cm
│ Couche végétale                       17 cm │
│ Substrat pour vivaces sauvages        18 cm │
│ Billes d’argile pour le drainage       5 cm │
└── Membrane d’étanchéité, épaisseur négligée ┘
  Isolant thermique                     10 cm
──────────────── Plancher existant ────────────
```

**Les 17 cm de couche végétale portent l’épaisseur totale à 50 cm**, sans dépasser le muret.

### QA.2
#### Solution

Les dimensions intérieures sur le DTS2.1 sont de 2,30 m sur 2,73 m. La surface à reporter dans le DRS2.2 est

$$
S=L\,l
$$

$$
S=2{,}30\times2{,}73\ \mathrm{m^2}
$$

$$
\boxed{S=6{,}279\ \mathrm{m^2}}
$$

### QA.3
#### Solution

La couche végétale est définie par sa masse surfacique $\mu$. Les autres couches sont définies par leur masse volumique $\rho$ et leur épaisseur $e$.

$$
m_{\text{vég}}=\mu S
$$

$$
m=\rho eS
$$

Avec la convention $g=10\ \mathrm{N/kg}$, le poids exprimé en kilonewtons se déduit de la masse en kilogrammes.

$$
P_{\mathrm{(kN)}}=\frac{m_{\mathrm{(kg)}}\,g}{1\,000}
$$

| Élément du DRS2.2 | Calcul de la masse (kg) | Masse (kg) | Poids (kN) |
|---|---|---:|---:|
| Couche végétale | $250\times6{,}279$ | 1 569,750 | 15,698 |
| Substrat | $1\,400\times0{,}18\times6{,}279$ | 1 582,308 | 15,823 |
| Billes d’argile | $300\times0{,}05\times6{,}279$ | 94,185 | 0,942 |
| Membrane | Masse négligée | — | — |
| Isolant | $20\times0{,}10\times6{,}279$ | 12,558 | 0,126 |
| **Total avant arrondi des poids** | | **3 258,801** | **32,588** |

**Le sol ajoute environ 32,6 kN au plancher.**

### QA.4
#### Solution

Les flèches de la petite portée sont données dans le DRS2.3. Celles de la grande portée sont relevées en valeur absolue sur les déformées du DTS2.3. Pour une portée $L$ exprimée en millimètres, la limite est

$$
f_{\mathrm{adm}}=\frac{L}{200}.
$$

La petite portée de 4 000 mm admet 20 mm et la grande de 6 000 mm admet 30 mm. Sur cette dernière, le déplacement minimal lu sur la déformée avec terrarium est de $-1{,}394\times10^{-2}\ \mathrm m$. Sa valeur absolue donne la flèche.

$$
f_{\max,y}=1{,}394\times10^{-2}\times1\,000\ \mathrm{mm}
$$

| Portée du DRS2.3 | Flèche sans terrarium (mm) | Flèche avec terrarium (mm) | Flèche admissible (mm) |
|---|---:|---:|---:|
| Petite $l_x$ | 0,550 | 1,097 | 20 |
| Grande $l_y$ | 8,601 | 13,940 | 30 |

**La flèche maximale avec terrarium est de 13,94 mm**, à environ 3,08 m de l’appui gauche sur la grande portée. Elle est inférieure aux 30 mm admissibles. La petite portée satisfait également le critère.

### QA.5
#### Solution

Les contraintes maximales de la petite portée sont données dans le DRS2.3. Pour la grande portée, on prend la plus grande valeur absolue des contraintes normales de flexion lues sur les cartes du DTS2.3.

| Portée du DRS2.3 | Sans terrarium (MPa) | Avec terrarium (MPa) | Limite (MPa) |
|---|---:|---:|---:|
| Petite $l_x$ | 1,20 | 2,40 | 15 |
| Grande $l_y$ | 8,14 | 14,03 | 15 |

La marge sur la grande portée est

$$
\Delta\sigma=\sigma_{\mathrm{adm}}-\lvert\sigma\rvert_{\max}
$$

$$
\Delta\sigma=(15-14{,}03)\ \mathrm{MPa}.
$$

**La contrainte maximale de 14,03 MPa reste admissible**, avec une marge de 0,97 MPa.

## Partie B — Comment calculer la consommation d’énergie en fonction des lampes utilisées dans le logement ?

### QB.1
#### Solution

Le point froid à 27 °C correspond à **1 600 lx** dans le DTS2.4. En supposant le flux lumineux réparti uniformément sur le sol, le flux nécessaire vaut

$$
\Phi_{\text{nécessaire}}=E_{\mathrm{lum}}S
$$

$$
\Phi_{\text{nécessaire}}=1\,600\times6{,}279\ \mathrm{lm}
$$

Il faut donc 10 046,4 lm. Le nombre théorique de lampes de 4 327 lm est

$$
n=\frac{\Phi_{\text{nécessaire}}}{\Phi_{\mathrm{lampe}}}
$$

$$
n=\frac{10\,046{,}4}{4\,327}.
$$

Le quotient vaut environ 2,32. Deux lampes fourniraient 8 654 lm, trois en fournissent 12 981. **Il faut au minimum trois lampes.**

### QB.2
#### Solution

Le point froid est à 1,35 m de la lampe. Il se situe sur le sol du terrarium, à 0,50 m au-dessus du plancher. La distance au plafond vaut

$$
d=H_{\text{pièce}}-h_{\mathrm{sol}}-d_{\text{lampe-animal}}
$$

$$
d=(2{,}50-0{,}50-1{,}35)\ \mathrm m.
$$

**Il faut suspendre les lampes à 65 cm sous le plafond.**

### QB.3
#### Solution

Les cinq lampes choisies absorbent chacune 38,4 W pendant 24 h par jour et 365 jours par an.

$$
E_{\mathrm{an}}=N\,P_{\mathrm{lampe}}\,t_{\mathrm{an}}
$$

$$
E_{\mathrm{an}}=5\times38{,}4\times24\times365\ \mathrm{Wh}
$$

La puissance totale est de 192 W pour 8 760 h de fonctionnement. La consommation annuelle atteint **1 681 920 Wh, soit 1 681,92 kWh**. Au tarif de 0,1765 € par kilowattheure, le coût vaut

$$
C_{\mathrm{an}}=E_{\mathrm{an}}\,p_{\mathrm{kWh}}
$$

$$
C_{\mathrm{an}}=1\,681{,}92\times0{,}1765\ \text{euros}
$$

$$
\boxed{C_{\mathrm{an}}\approx 296{,}86\ \text{euros}}
$$

## Partie C — Comment déterminer s’il y a de la condensation sur les parois du logement ?

### QC.1
#### Solution

Sur le DRS2.4, on repère l’intersection de l’isotherme 30 °C et de la courbe d’humidité relative 80 %. En descendant à teneur en vapeur constante jusqu’à la courbe de saturation, on lit **une température de rosée voisine de 26 °C**.

### QC.2
#### Solution

Le DTS2.5 donne pour le verre une résistance de 0,0455 m²·K/W. Les deux résistances superficielles valent chacune 0,13 m²·K/W. Ces trois résistances sont en série.

$$
R_{\mathrm{tot}}=R_{\mathrm{si}}+R_{\mathrm{verre}}+R_{\mathrm{se}}
$$

$$
\boxed{R_{\mathrm{tot}}=0{,}3055\ \mathrm{m^2\,K/W}}
$$

La chaleur va du terrarium à 30 °C vers le bureau à 19 °C.

$$
\varphi=\frac{T_{\mathrm{terrarium}}-T_{\mathrm{bureau}}}{R_{\mathrm{tot}}}
$$

$$
\varphi=\frac{30-19}{0{,}3055}\ \mathrm{W/m^2}
$$

$$
\boxed{\varphi\approx 36{,}01\ \mathrm{W/m^2}}
$$

Les températures des faces du verre se déduisent des chutes de température dans les deux couches superficielles.

$$
T_1=T_{\mathrm{terrarium}}-R_{\mathrm{si}}\varphi
$$

$$
T_1\approx (30-0{,}13\times36{,}01)\,^\circ\mathrm C
$$

$$
T_2=T_{\mathrm{bureau}}+R_{\mathrm{se}}\varphi
$$

$$
T_2\approx (19+0{,}13\times36{,}01)\,^\circ\mathrm C
$$

| Position sur le DRS2.5 | Température |
|---|---:|
| Air du terrarium | 30 °C |
| Verre côté terrarium | **25,3 °C** |
| Verre côté bureau | **23,7 °C** |
| Air du bureau | 19 °C |

### QC.3
#### Solution

**Il y a un risque de condensation côté terrarium.** La face à 25,3 °C est plus froide que le point de rosée de l’air qui la touche, voisin de 26 °C. L’air refroidi au contact du verre atteint la saturation.

**Côté bureau, il n’y a pas de condensation dans les conditions étudiées.** Le point de rosée de l’air du bureau ne dépasse pas sa température de 19 °C. Le verre y est plus chaud, à 23,7 °C.

## Partie D — Conclusion

### QD.1
#### Solution

Avec le sol de 50 cm, le plancher respecte les deux limites sur la portée la plus sollicitée. La flèche reste à 13,94 mm pour 30 mm admissibles et la contrainte à 14,03 MPa pour 15 MPa admissibles. Trois lampes à 65 cm du plafond suffisent au calcul d’éclairement. Les cinq lampes prévues coûtent **environ 297 € d’électricité par an**.

**Le projet est réalisable sous réserve de traiter la condensation côté terrarium.** Un vitrage plus isolant permettrait de relever la température de cette face. Il faudra vérifier qu’elle reste au-dessus du point de rosée. Le coût annuel calculé couvre uniquement les cinq lampes.

## Bilan

Le Q.RAD valorise la chaleur des calculs. L’amélioration des fenêtres réduit de **37 %** la consommation étudiée et le dissipateur en **alliage d’aluminium** minimise l’empreinte carbone à volume fixé.

Le plancher supporte la charge étudiée. Pour le terrarium, la réserve concerne la **face humide du vitrage**, environ 0,7 °C sous le point de rosée.
