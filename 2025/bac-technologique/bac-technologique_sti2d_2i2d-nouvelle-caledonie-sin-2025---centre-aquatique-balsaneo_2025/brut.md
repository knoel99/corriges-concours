# Bac technologique STI2D — 2I2D Nouvelle-Calédonie SIN 2025 - Centre Aquatique Balsan’éo · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a2427863cde179d7ce7edab42cd6aa74f923ceb2#diff-e76d9d1a69d4ae52394833a0a3df73d353b6d949c8093a0f74ce20df4c065e07) |

## Présentation du sujet

L’épreuve 25-2D2IDSINNC1 dure 4 heures. Elle comporte deux parties indépendantes, à traiter sur des copies séparées, et les documents réponses doivent être rendus. La partie commune, sur 12 points, étudie les exigences HQE du centre aquatique de Châteauroux. La partie spécifique SIN, sur 8 points, porte sur les communications de la gestion technique et la commande du chauffage.

## Partie commune (12 points)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1

#### Solution

La démarche HQE prend en compte les impacts du bâtiment sur l’ensemble de son cycle de vie et la qualité de son usage. Elle contribue à chacun des trois piliers du développement durable.

- **Environnemental.** La réduction des consommations d’énergie et d’eau, la rétention des eaux pluviales et l’intégration paysagère limitent les effets de l’ouvrage sur les ressources et sur son environnement.
- **Social.** La qualité sanitaire de l’eau et de l’air et les conditions de confort hygrothermique et acoustique améliorent l’accueil des usagers et les conditions de travail du personnel.
- **Économique.** La maîtrise des consommations réduit les dépenses d’exploitation. La maintenance et la pérennité des performances favorisent la maîtrise du coût sur la durée d’utilisation du bâtiment.

### Q1.2

#### Solution

La longueur finale de chaque barre du DT1 indique le niveau retenu pour la cible.

| Niveau | Cibles retenues | Nombre |
|---|---|---:|
| Performant | 7. Maintenance, pérennité des performances environnementales · 9. Confort acoustique · 12. Qualité sanitaire des espaces · 13. Qualité sanitaire de l’air | 4 |
| Très performant | 4. Gestion de l’énergie · 5. Gestion de l’eau · 8. Confort hygrothermique · 14. Qualité sanitaire de l’eau | 4 |

**Huit cibles sur quatorze, soit environ 57,1 %, atteignent l’un de ces niveaux.** L’exigence 1.1 du DT2 impose au moins 50 %, soit sept cibles. Elle est satisfaite.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1

#### Solution

Pour chaque paroi, on applique les relations suivantes.

$$
U=\frac{1}{R_t}
$$

$$
D=U\,S
$$

Les coefficients manquants sont obtenus en inversant les résistances. Les produits sont effectués avec les coefficients $U$ à deux décimales du DR1.

| N° | Paroi | $U$ (W·m⁻²·K⁻¹) | $D$ (W·K⁻¹) |
|---|---|---:|---:|
| 1 | Façades RDC et R+1 | 0,13 | 210,60 |
| 2 | Façades cintrées | 0,23 | 96,60 |
| 10 | Menuiseries verticales du hall bassins | 1,52 | **925,68** |
| 11 | Menuiseries verticales du hall balnéo | **1,41** | 214,32 |
| 12 | Menuiseries verticales du hall d’accueil | 1,69 | 300,82 |
| 14 | Menuiseries extérieures horizontales | 1,61 | 310,73 |
| A | Toiture du hall bassins et balnéo | **0,16** | 496,80 |
| B | Autres toitures | 0,14 | **256,06** |
| C | Plancher sur RDC | 0,28 | 1 225,00 |
| D | Plancher sur extérieur | 0,14 | 57,68 |

En additionnant les déperditions de toutes les parois, on obtient

$$
\boxed{D_{\mathrm{totpar}}=4\,094{,}29\ \mathrm{W\cdot K^{-1}}}
$$

### Q2.2

#### Solution

On regroupe les déperditions par famille. Pour une famille de déperdition $D_f$, sa part $p_f$ est donnée par

$$
p_f=100\,\frac{D_f}{D_{\mathrm{totpar}}}
$$

| Élément architectural | Déperdition (W·K⁻¹) | Part (%) |
|---|---:|---:|
| Façades | 307,20 | 7,50 |
| Menuiseries | 1 751,55 | 42,78 |
| Toitures | **752,86** | **18,39** |
| Planchers | **1 282,68** | **31,33** |

**Les menuiseries et les planchers** sont les plus déperditifs, avec environ 74,1 % du total à eux deux. Les menuiseries ont les coefficients $U$ les plus élevés du tableau. La déperdition des planchers tient surtout aux $4\,375\ \mathrm{m^2}$ du plancher sur RDC.

### Q2.3

#### Solution

La VMC représente 33 % de la déperdition finale. Les parois en représentent donc 67 %.

$$
D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{0{,}67}
$$

$$
\boxed{D_{\mathrm{totfin}}\approx 6\,111\ \mathrm{W\cdot K^{-1}}}
$$

### Q2.4

#### Solution

D’après le DT5, la température extérieure moyenne à Châteauroux en janvier vaut $4{,}1\ ^\circ\mathrm{C}$. L’écart avec les $28\ ^\circ\mathrm{C}$ intérieurs vaut

$$
\Delta T=23{,}9\ \mathrm{K}
$$

Avec la valeur de $D_{\mathrm{totfin}}$ imposée pour la suite, on obtient

$$
P_{\mathrm{tp}}=D_{\mathrm{totfin}}\,\Delta T
$$

$$
\boxed{P_{\mathrm{tp}}\approx146\ \mathrm{kW}}
$$

### Q2.5

#### Solution

Châteauroux (Indre, 36) se trouve en zone H2 sur la carte du DT5. On applique $A_{\mathrm{sth}}=I_s\,S$ avec les valeurs de janvier et les surfaces vitrées.

| Orientation | Calcul de $A_{\mathrm{sth}}$ | $A_{\mathrm{sth}}$ (W) |
|---|---:|---:|
| Verticale Sud | $84{,}5\times292$ | 24 674 |
| Verticale Est | $37\times208$ | 7 696 |
| Verticale Nord | $21{,}8\times274$ | 5 973,2 |
| Verticale Ouest | $37{,}8\times263$ | **9 941,4** |
| Horizontale | $57{,}7\times193$ | **11 136,1** |
| **Total** | Somme des cinq apports | **59 420,7** |

### Q2.6

#### Solution

La part $r_s$ de la puissance perdue couverte par les apports solaires est

$$
r_s=\frac{A_{\mathrm{sthtot}}}{P_{\mathrm{tp}}}
$$

$$
\boxed{r_s\approx40{,}7\,\%}
$$

Cette part dépasse le tiers de la puissance de chauffage nécessaire, soit environ 33,3 %. **L’exigence 1.2 du DT2 est satisfaite en janvier.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1

#### Solution

Le volume qui arrive aux ouvrages de rétention lors de la crue centennale vaut

$$
V_a=C_r\,V_p
$$

$$
\boxed{V_a=302{,}58\ \mathrm{m^3}}
$$

### Q3.2

#### Solution

Le débit de fuite de $4\ \mathrm{L\cdot s^{-1}}$ équivaut à $14{,}4\ \mathrm{m^3\cdot h^{-1}}$. À débit constant, le temps nécessaire pour évacuer le volume reçu est

$$
t_v=\frac{V_a}{D_f}
$$

$$
\boxed{t_v\approx21{,}0\ \mathrm{h}}
$$

### Q3.3

#### Solution

Pour les trois bassins du DT7, le volume utile est le produit de la longueur, de la largeur et de la hauteur utile.

| Bassin du DT7 | Calcul du volume utile (m³) | Volume utile (m³) |
|---|---:|---:|
| Supérieur | $76\times3\times0{,}75$ | 171,00 |
| Central | $100\times1\times0{,}72$ | 72,00 |
| Inférieur | $76\times3\times0{,}69$ | 157,32 |
| **Total $V_{\mathrm{b1}}$** | | **400,32** |

Les $400{,}32\ \mathrm{m^3}$ disponibles dépassent les $302{,}58\ \mathrm{m^3}$ à stocker. Ce volume d’eau est évacué en environ 21 h, durée inférieure à 24 h. **Le stockage et l’évacuation sont conformes à l’exigence 1.3 du DT2 pour la crue étudiée.**

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1

#### Solution

Le point de coordonnées $26\ ^\circ\mathrm{C}$ en température résultante sèche et 70 % en humidité relative se situe **dans la zone de confort commune aux baigneurs secs et mouillés** du DT8. Ce réglage concilie le confort des personnes mouillées, plus sensibles à un air sec, et celui des personnes sèches, qui préfèrent généralement une ambiance moins humide.

### Q4.2

#### Solution

Le débit de chaque collecteur est la somme des débits de ses branches, en $\mathrm{m^3\cdot h^{-1}}$. Sur le DR3, la case supérieure correspond à l’extraction d’air vicié. On additionne $30\,000$, $36\,000$ et $14\,000$.

$$
\boxed{Q_{\mathrm{extrait}}=80\,000\ \mathrm{m^3\cdot h^{-1}}}
$$

La case inférieure correspond à l’insufflation d’air neuf après l’échangeur. On additionne $32\,000$ et $48\,000$.

$$
\boxed{Q_{\text{insufflé}}=80\,000\ \mathrm{m^3\cdot h^{-1}}}
$$

### Q4.3

#### Solution

Pour chacun des deux flux, la conversion en litres par seconde donne

$$
Q=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L\cdot s^{-1}}
$$

$$
Q\approx22\,222\ \mathrm{L\cdot s^{-1}}
$$

**Les débits d’insufflation et d’extraction sont conformes.** Ils se situent chacun dans l’intervalle de 20 000 à 25 000 L·s⁻¹ fixé par l’exigence 1.6.2 du DT2.

### Q4.4

#### Solution

En répartissant le débit de la halle des bassins sur les huit gaines identiques, on obtient

$$
Q_{\mathrm{gaine}}=\frac{Q}{8}
$$

**Chaque gaine transporte $10\,000\ \mathrm{m^3\cdot h^{-1}}$, soit environ $2{,}78\ \mathrm{m^3\cdot s^{-1}}$.** Avec un diamètre $d$ de $0{,}800\ \mathrm{m}$, la section vaut

$$
S=\frac{\pi d^2}{4}
$$

$$
S\approx0{,}503\ \mathrm{m^2}
$$

La vitesse moyenne dans une gaine vaut

$$
V=\frac{Q_{\mathrm{gaine}}}{S}
$$

$$
\boxed{V\approx5{,}53\ \mathrm{m\cdot s^{-1}}}
$$

**Cette vitesse est conforme à l’exigence 1.6.1 du DT2**, qui impose une vitesse inférieure à $6\ \mathrm{m\cdot s^{-1}}$.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1

#### Solution

Le ratio d’un poste de volume annuel $V_{\mathrm{poste}}$ exprimé en mètres cubes s’obtient en divisant le volume en litres par la fréquentation annuelle $N$.

$$
r_{\mathrm{poste}}=\frac{1\,000\,V_{\mathrm{poste}}}{N}
$$

Avec $N$ égal à $245\,000$ baigneurs, le DR4 se complète ainsi.

| Poste | Calcul pour les valeurs manquantes | Ratio (L/baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | | 12 |
| Évaporation | | 13,15 |
| Vidange | | 13 |
| Renouvellement des bassins | $8\,082\,000/245\,000$ | **32,99** |
| Douches | $4\,893\,000/245\,000$ | **19,97** |
| Arrosage | | Négligeable |
| **Total** | Somme des ratios | **91,11** |

**Il faut entourer C**, classe de 80 à 100 L par baigneur. Le total est inférieur à 100 L par baigneur. L’exigence 1.5.3 du DT2 est satisfaite.

### Q5.2

#### Solution

La durée d’ouverture $\Delta t$ est de 12 h. Au débit de renouvellement $Q_{\mathrm{eau}}$ indiqué, le volume d’eau traité est

$$
V_{\mathrm{eau}}=Q_{\mathrm{eau}}\,\Delta t
$$

On obtient $6\,312\ \mathrm{m^3}$, soit $6\,312\,000\ \mathrm{L}$. La masse de chlore utilisée vaut $1\,500\,000\ \mathrm{mg}$. On rapporte la masse de chlore $m_{\mathrm{chlore}}$ au volume traité $V_{\mathrm{eau}}$.

$$
Q_c=\frac{m_{\mathrm{chlore}}}{V_{\mathrm{eau}}}
$$

$$
\boxed{Q_c\approx0{,}238\ \mathrm{mg\cdot L^{-1}}}
$$

**L’exigence 1.5.2 du DT2 est satisfaite**, car la quantité calculée est supérieure à $0{,}2\ \mathrm{mg\cdot L^{-1}}$.

## Partie spécifique — Systèmes d’information et numérique (8 points)

## Partie A — Comment transmettre des informations techniques entre plusieurs réseaux de communication ?

### QA.1

#### Solution

Le masque /26 comporte 26 bits à 1 suivis de 6 bits à 0. Les trois premiers octets valent 255 et le dernier, `11000000` en binaire, vaut 192. **On inscrit `255.255.255.192` sur le DRS1.**

### QA.2

#### Solution

Les six bits d’hôte donnent $2^6$ combinaisons. En retirant l’adresse de réseau et l’adresse de diffusion, il reste $2^6-2$ adresses attribuables.

$$
\boxed{N_{\text{hôtes}}=62}
$$

Les adresses de DTS2 appartiennent au premier bloc de 64 adresses de `192.20.1.0/24`. **La plage attribuable sur DRS1 va de `192.20.1.1` à `192.20.1.62` incluses.**

### QA.3

#### Solution

Pour une adresse d’API telle que `192.20.1.7` dans DTS2, le dernier octet s’écrit `00000111` en binaire. Son ET logique avec `11000000` donne `00000000`. **On inscrit l’adresse de sous-réseau `192.20.1.0` sur le DRS1.**

### QA.4

#### Solution

On met à 1 les six bits d’hôte et on conserve les bits de réseau. Le dernier octet vaut alors `00111111` en binaire, soit 63. **On inscrit l’adresse de diffusion `192.20.1.63` sur le DRS1.**

### QA.5

#### Solution

Le type Ethernet `08 00` indique IPv4. Dans l’en-tête IPv4 qui suit, on lit d’abord l’adresse source puis l’adresse destination, chacune sur quatre octets. La correspondance avec DTS2 donne le DRS2 suivant.

| Champ | Octets lus (hexadécimal) | Décimal pointé | Équipement |
|---|---|---|---|
| Source | `C0 14 01 07` | **`192.20.1.7`** | **Automate Traitement d’Eau n°2 – ARM02** |
| Destination | `C0 14 01 19` | **`192.20.1.25`** | **PC Supervision** |

### QA.6

#### Solution

On découpe la réponse Modbus suivant DTS3. Les données de température se lisent octet par octet selon le codage du sujet.

| Champ de DRS3 | Hexadécimal | Décimal |
|---|---|---|
| Numéro de transaction | `0x0312` | **786** |
| Nombre d’octets envoyés après le champ longueur | `0x0005` | **5** |
| Code fonction | `0x03` | **3**, lecture de registres de maintien |
| Nombre d’octets pour la valeur | `0x02` | **2** |
| Température transmise | `19 25` | **25,37 °C** |

Le champ longueur compte les octets `01 03 02 19 25`. L’octet `0x19` donne la partie entière 25 et l’octet `0x25` donne la partie décimale 37.

### QA.7

#### Solution

**Cocher « Encapsulation » sur le DRS4.** Le message Modbus-TCP est transporté dans un segment TCP, lui-même placé dans un paquet IP puis dans une trame Ethernet.

## Partie B — Comment réguler la température de chauffage de l’air ambiant du centre aquatique ?

### QB.1

#### Solution

On lit l’ordonnée de la courbe du DTS4 à l’abscisse $X$ de $25\ ^\circ\mathrm{C}$. **La résistance de la CTN vaut environ $10\ \mathrm{k\Omega}$.**

### QB.2

#### Solution

Avec $R_0$ et $R_{\mathrm{CTN}}$ tous deux proches de $10\ \mathrm{k\Omega}$, le pont diviseur fournit la moitié de la tension d’alimentation.

$$
V=\frac{R_0}{R_0+R_{\mathrm{CTN}}}\,V_{\mathrm{cc}}
$$

$$
\boxed{V\approx2{,}5\ \mathrm{V}}
$$

### QB.3

#### Solution

Le DTS5 donne un seuil haut $W_1$ de $26\ ^\circ\mathrm{C}$ et un seuil bas $W_2$ de $24\ ^\circ\mathrm{C}$. La largeur d’hystérésis est l’écart entre les deux seuils.

$$
\Delta W=W_1-W_2
$$

$$
\boxed{\Delta W=2\ ^\circ\mathrm{C}}
$$

### QB.4

#### Solution

Sur le cycle du DRS5, $X$ augmente vers le haut et la commande $Y$ augmente vers la gauche. Sur la branche à 100 %, la flèche monte. Au seuil haut, la flèche va vers la droite, de 100 % à 0 %. Sur la branche à 0 %, la température redescend. Au seuil bas, la flèche va vers la gauche, de 0 % à 100 %.

La température initiale est sous le seuil bas, donc le chauffage démarre à 100 %. Les repères `t1` et `t3` correspondent aux passages montants au seuil haut, `t2` et `t4` aux passages descendants au seuil bas. Placer les fronts du tracé sur les quatre traits verticaux du DRS5.

```text
Y (%)
100 |───────────────────┐       ┌───────┐       ┌───
    |                   │       │       │       │
  0 |                   └───────┘       └───────┘
    +-------------------|-------|-------|-------|---> t (min)
    0                   t1      t2      t3      t4
```

### QB.5

#### Solution

On complète les deux losanges avec $X$ comme grandeur comparée et les rectangles avec les affectations de $Y$. Les branches du DRS6 se lisent ainsi.

| État à l’entrée | Test | Si vrai | Si faux |
|---|---|---|---|
| $Y=1$ | $X<26\ ^\circ\mathrm{C}$ | Affecter 1 à $Y$ | Affecter 0 à $Y$ |
| $Y=0$ | $X<24\ ^\circ\mathrm{C}$ | Affecter 1 à $Y$ | Affecter 0 à $Y$ |

Le chauffage reste dans son état précédent entre les seuils, pour $24\ ^\circ\mathrm{C}\le X<26\ ^\circ\mathrm{C}$. À $26\ ^\circ\mathrm{C}$, il est coupé. Sa remise en route se fait strictement sous $24\ ^\circ\mathrm{C}$.

### QB.6

#### Solution

Après une phase de montée initiale, **la température oscille autour de la consigne de $25\ ^\circ\mathrm{C}$**. Par inertie thermique, elle continue de monter au-dessus de $26\ ^\circ\mathrm{C}$ après la coupure et de descendre sous $24\ ^\circ\mathrm{C}$ après la remise en marche. L’écart entre le maximum et le minimum du cycle dépasse donc $2\ ^\circ\mathrm{C}$. L’hystérésis limite les commutations et la température présente un écart instantané à la consigne qui dépasse $1\ ^\circ\mathrm{C}$ aux extrema montrés.

## Bilan

Les critères étudiés sont satisfaits pour le profil HQE, les apports solaires de janvier, la rétention de la crue centennale, les débits et la vitesse d’air, et les deux indicateurs de traitement de l’eau. La répartition des pertes désigne les menuiseries et les planchers comme les principaux postes. Le réseau fournit 62 adresses d’hôtes et la réponse Modbus indique $25{,}37\ ^\circ\mathrm{C}$ pour l’eau du bassin sportif. Le chauffage de l’air commute avec une hystérésis de $2\ ^\circ\mathrm{C}$.
