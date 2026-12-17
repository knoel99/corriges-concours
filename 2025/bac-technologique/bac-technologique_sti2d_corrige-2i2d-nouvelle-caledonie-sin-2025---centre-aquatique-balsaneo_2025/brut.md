# Bac technologique STI2D — Corrigé — 2I2D Nouvelle-Calédonie SIN 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5488a4de58b7712988fc1dc8e2a245215d9a7fe1#diff-0de96bcb6782da4bea32a0f2aff06c3d8272177ddcf574d0e4a6a15135f59991) |

## Présentation du sujet

L’épreuve de 4 h porte sur le centre aquatique Balsan’éo de Châteauroux. La partie commune étudie la démarche HQE, les besoins de chauffage, la gestion de l’eau et le confort des baigneurs. La partie spécifique SIN suit la transmission des mesures jusqu’au poste de supervision, puis la commande du chauffage de l’air.

Les deux parties sont indépendantes et se traitent sur des copies séparées. Les tableaux et tracés ci-dessous reprennent les documents réponses à rendre.

## Partie commune (12 points)

Durée indicative de 2 h 30 pour les questions 1.1 à 5.2.

## Partie 1 – Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1
#### Solution

La démarche HQE articule les trois piliers du développement durable sur tout le cycle de vie de l’ouvrage.

- **Environnemental.** La maîtrise des consommations d’eau et d’énergie limite les prélèvements de ressources et les impacts du bâtiment.
- **Sociétal.** La qualité de l’eau et de l’air, le confort thermique et acoustique répondent aux besoins des baigneurs et du personnel.
- **Économique.** Le choix des équipements et leur maintenance permettent de maîtriser le coût global, de la construction à l’exploitation. Ainsi, la réduction des besoins de chauffage diminue les dépenses d’énergie.

### Q1.2
#### Solution

Le profil du DT1 fait apparaître **quatre cibles au niveau « Performant » et quatre au niveau « Très performant »**.

```text
Niveau atteint   N°  Cible du DT1
───────────────  ──  ─────────────────────────────────────────
Performant        7  Maintenance et pérennité des performances
                     environnementales
                  9  Confort acoustique
                 12  Qualité sanitaire des espaces
                 13  Qualité sanitaire de l’air
Très performant   4  Gestion de l’énergie
                  5  Gestion de l’eau
                  8  Confort hygrothermique
                 14  Qualité sanitaire de l’eau
```

La proportion de cibles atteignant au moins le niveau « Performant » vaut

$$p=100\,\frac{N_{\mathrm{P}}+N_{\mathrm{TP}}}{N_{\mathrm{total}}}$$

$$p=100\,\frac{4+4}{14}$$

**Les 8 cibles sur 14 représentent 57,1 % du total.** L’exigence 1.1 du DT2 est satisfaite puisqu’elle fixe un minimum de 50 %.

## Partie 2 – Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1
#### Solution

Pour une paroi de résistance thermique surfacique $R_t$ et de surface $S$, on utilise

$$U=\frac{1}{R_t}$$

$$D=U S$$

Pour les menuiseries du hall des bassins, on applique le coefficient de transfert indiqué sur le DR1.

$$D_{10}=1{,}52\times 609\ \mathrm{W\,K^{-1}}$$

On obtient 925,68 W/K. Pour les repères 11 et A, l’inversion de la résistance donne les deux coefficients manquants.

$$U_{11}=\frac{1}{0{,}71}\ \mathrm{W\,m^{-2}\,K^{-1}}$$

$$U_{\mathrm A}=\frac{1}{6{,}25}\ \mathrm{W\,m^{-2}\,K^{-1}}$$

Pour le repère B, on utilise la résistance thermique avant d’arrondir.

$$D_{\mathrm B}=\frac{S_{\mathrm B}}{R_{t,\mathrm B}}$$

$$D_{\mathrm B}=\frac{1\,829}{7{,}14}\ \mathrm{W\,K^{-1}}$$

**DR1, tableau 1.** Les valeurs à reporter sont **925,7 W/K** pour la ligne 10, **1,41 et 0,16 W/(m²·K)** pour les lignes 11 et A, et **256,2 W/K** pour la ligne B.

```text
Rep.  Paroi                          S      Rt         U        D
                                    m²  m²·K/W  W/(m²·K)      W/K
────  ─────────────────────────  ─────  ──────  ────────  ───────
1     Façades RDC et R+1         1 620    7,69      0,13    210,6
2     Façades cintrées             420    4,34      0,23     96,6
10    Menuiseries bassins          609    0,66      1,52    925,7
11    Menuiseries balnéo           152    0,71      1,41    214,3
12    Menuiseries accueil          178    0,59      1,69    300,8
14    Menuiseries horizontales     193    0,62      1,61    310,7
A     Toiture bassins et balnéo  3 105    6,25      0,16    496,8
B     Autres toitures            1 829    7,14      0,14    256,2
C     Plancher sur RDC           4 375    3,57      0,28  1 225,0
D     Plancher sur extérieur       412    7,14      0,14     57,7
      Total des parois                                    4 094,4
```

$$D_{\mathrm{totpar}}=\sum_i D_i$$

$$\boxed{D_{\mathrm{totpar}}\simeq 4\,094{,}4\ \mathrm{W\,K^{-1}}}$$

Avec le coefficient de B déjà arrondi à $0{,}14$, le produit par $1\,829$ donne $256{,}06\ \mathrm{W\,K^{-1}}$, soit un total de **4 094,3 W/K** au dixième. Cet écart d’arrondi est sans incidence sur la suite.

### Q2.2
#### Solution

On additionne les coefficients de déperdition des parois de chaque famille. La part d’une famille dans les déperditions des parois vaut

$$p_{\mathrm{famille}}=100\,\frac{D_{\mathrm{famille}}}{D_{\mathrm{totpar}}}$$

**DR1, tableau 2.** Le regroupement utilise les produits des surfaces par les coefficients $U$ affichés, avant arrondi des déperditions. Pour les deux familles à compléter, on trouve

$$D_{\mathrm{toiture}}=(496{,}8+256{,}06)\ \mathrm{W\,K^{-1}}$$

$$D_{\mathrm{planchers}}=(1\,225+57{,}68)\ \mathrm{W\,K^{-1}}$$

```text
Famille      Repères           Pertes (W/K)  Part (%)
───────────  ────────────────  ────────────  ────────
Façades      1 et 2                   307,2      7,50
Menuiseries  10, 11, 12 et 14      1 751,55     42,78
Toiture      A et B                   752,9     18,39
Planchers    C et D                 1 282,7     31,33
```

Les **menuiseries (42,78 %)** arrivent en tête. Sur 1 132 m², leurs coefficients de transfert vont de 1,41 à 1,69 W/(m²·K). Les **planchers (31,33 %)** arrivent ensuite en raison de leur grande surface, dont 4 375 m² pour le seul plancher C. Ensemble, ces deux familles représentent **74,11 %** des pertes par les parois.

### Q2.3
#### Solution

La ventilation mécanique contrôlée (VMC) représente 33 % des déperditions finales. Les parois représentent donc les 67 % restants.

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+0{,}33D_{\mathrm{totfin}}$$

$$D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{1-0{,}33}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}4}{0{,}67}\ \mathrm{W\,K^{-1}}$$

$$\boxed{D_{\mathrm{totfin}}\simeq 6\,111\ \mathrm{W\,K^{-1}}}$$

### Q2.4
#### Solution

En janvier, le DT5 donne une température extérieure moyenne de 4,1 °C. Pour une halle à 28 °C, l’écart de température se calcule par différence.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

$$\Delta T=(28-4{,}1)\ \mathrm{K}$$

$$\Delta T=23{,}9\ \mathrm{K}$$

Avec les 6 110 W/K imposés pour la suite de l’étude, la puissance perdue vaut

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}\Delta T$$

$$P_{\mathrm{tp}}=6\,110\times 23{,}9\ \mathrm{W}$$

$$\boxed{P_{\mathrm{tp}}=146\,029\ \mathrm{W}}$$

La puissance thermique perdue est bien de **146 kW** à l’arrondi demandé.

### Q2.5
#### Solution

Châteauroux se situe en zone H2 sur la carte du DT5. Pour chaque orientation, on multiplie la puissance solaire reçue par mètre carré en janvier, $I_s$, par la surface vitrée $S$.

$$A_{\mathrm{sth}}=I_s S$$

**DR2, tableau 3.** Les valeurs du DT5 en zone H2 donnent les apports suivants.

```text
Orientation      Calcul (W/m² × m²)  Apport (W)
───────────────  ──────────────────  ──────────
Verticale sud            84,5 × 292      24 674
Verticale est              37 × 208       7 696
Verticale nord           21,8 × 274     5 973,2
Verticale ouest           37,8 × 263     9 941,4
Horizontale              57,7 × 193    11 136,1
Total                                  59 420,7
```

$$A_{\mathrm{sth,tot}}=\sum_i I_{s,i}S_i$$

$$\boxed{A_{\mathrm{sth,tot}}=59\,420{,}7\ \mathrm{W}}$$

### Q2.6
#### Solution

La fraction des pertes couverte par le soleil, exprimée en pourcentage, vaut

$$p_{\mathrm{sol}}=100\,\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

$$p_{\mathrm{sol}}=100\,\frac{59\,420{,}7}{146\,029}$$

$$\boxed{p_{\mathrm{sol}}\simeq 40{,}7\,\%}$$

Cette proportion dépasse le tiers demandé. **L’exigence 1.2 est satisfaite en janvier.**

## Partie 3 – Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1
#### Solution

Le coefficient de ruissellement $C_r$ est la fraction du volume précipité $V_p$ qui rejoint les bassins de la zone 1.

$$V_a=C_r V_p$$

$$V_a=0{,}82\times 369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

### Q3.2
#### Solution

Le volume à évacuer est de 302 580 L. Le débit de fuite de 4 L/s correspond à 14 400 L/h. À débit de fuite constant $D_f$, le temps de vidange est

$$t_v=\frac{V_a}{D_f}$$

$$t_v=\frac{302\,580}{4\times 3\,600}\ \mathrm{h}$$

$$\boxed{t_v\simeq 21{,}0\ \mathrm{h}}$$

### Q3.3
#### Solution

Pour les trois bassins enterrés du DT7, le volume utile est la somme des produits longueur × largeur × hauteur utile.

$$V_{b1}=\sum_i L_i\,\ell_i\,h_i$$

```text
Bassin du DT7   Dimensions utiles (m)  Volume (m³)
──────────────  ─────────────────────  ───────────
Haut du plan            76 × 3 × 0,75       171,00
Milieu du plan         100 × 1 × 0,72        72,00
Bas du plan             76 × 3 × 0,69       157,32
Zone 1                                      400,32
```

La capacité de **400,32 m³** dépasse de 97,74 m³ le volume à recueillir. Les 302,58 m³ de la crue centennale s’évacuent en environ 21 h, soit moins de 24 h. **Les deux conditions de l’exigence 1.3 sont satisfaites.**

## Partie 4 – Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1
#### Solution

Sur le DT8, l’intersection de la verticale à 26 °C et de l’horizontale à 70 % d’humidité relative se trouve dans la **zone de confort commune aux baigneurs secs et mouillés**. Le réglage de la centrale de traitement de l’air (CTA) convient donc aux deux groupes.

### Q4.2
#### Solution

Sur le DR3, chaque collecteur regroupe les débits de ses branches. Côté intérieur de l’échangeur, la conduite haute ramène l’air vicié et la conduite basse distribue l’air neuf.

```text
Case du DR3        Débits des branches (m³/h)  Total (m³/h)
─────────────────  ──────────────────────────  ────────────
Haut, reprise        14 000 + 30 000 + 36 000        80 000
Bas, insufflation             32 000 + 48 000        80 000
```

**Les débits de reprise et d’insufflation s’équilibrent à 80 000 m³/h chacun.**

### Q4.3
#### Solution

Un mètre cube correspond à 1 000 L et une heure à 3 600 s. Le débit de renouvellement vaut donc

$$Q_{\mathrm{L/s}}=\frac{1\,000}{3\,600}\,Q_{\mathrm{m^3/h}}$$

$$Q_{\mathrm{L/s}}=\frac{80\,000\times 1\,000}{3\,600}$$

On obtient **22 222 L/s** environ, dans l’intervalle de 20 000 à 25 000 L/s. **L’exigence 1.6.2 est satisfaite.**

### Q4.4
#### Solution

Le débit d’un circuit se partage à parts égales entre huit gaines.

$$Q_g=\frac{Q_{\mathrm{CTA}}}{8}$$

$$\boxed{Q_g=10\,000\ \mathrm{m^3\,h^{-1}}}$$

Chaque gaine a un diamètre de 0,80 m. Sa section vaut $S_g=\pi d^2/4$. On exprime le débit en mètres cubes par seconde pour calculer la vitesse moyenne.

$$V=\frac{4Q_g}{\pi d^2}$$

$$V=\frac{4\times(10\,000/3\,600)}{\pi\times 0{,}80^2}\ \mathrm{m\,s^{-1}}$$

$$\boxed{V\simeq 5{,}53\ \mathrm{m\,s^{-1}}}$$

La vitesse reste inférieure à 6 m/s. **L’exigence 1.6.1 relative au confort acoustique est satisfaite.**

## Partie 5 – Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1
#### Solution

Pour un volume annuel $V_i$ en m³ et une fréquentation annuelle $N$ de 245 000 baigneurs, la consommation du poste $i$ en litres par baigneur vaut

$$r_i=\frac{1\,000\,V_i}{N}$$

**DR4, tableau 4.** Pour le renouvellement et les douches, les calculs donnent respectivement $8\,082\,000/245\,000$ et $4\,893\,000/245\,000$ litres par baigneur.

```text
Poste                             Volume (m³/an)   L/baigneur
────────────────────────────────  ──────────────  ───────────
Nettoyage, lavabos et sanitaires           2 936           12
Évaporation                                3 221        13,15
Vidange                                    3 190           13
Renouvellement des bassins                 8 082           33
Douches                                    4 893           20
Arrosage                                       1  Négligeable
Total                                     22 323        91,15
```

On inscrit **33 L par baigneur** pour le renouvellement et **20 L par baigneur** pour les douches. La somme des ratios arrondis du DR4 donne **91,15 L par baigneur**. Le calcul direct sur le volume annuel donne 91,11 L par baigneur.

Les deux valeurs appartiennent à la tranche de 80 à 100 L par baigneur. Il faut **entourer C**. La consommation est strictement inférieure à 100 L par baigneur, conformément à l’exigence 1.5.3.

### Q5.2
#### Solution

L’ouverture de 7 h à 19 h dure 12 h. À un débit $Q$ de 526 m³/h, le volume renouvelé est de 6 312 m³, soit 6 312 000 L. La masse journalière $m$ de 1,5 kg représente 1 500 000 mg.

$$Q_c=\frac{m}{Q\,\Delta t}$$

$$Q_c=\frac{1\,500\,000}{526\times 1\,000\times 12}\ \mathrm{mg\,L^{-1}}$$

$$\boxed{Q_c\simeq 0{,}24\ \mathrm{mg\,L^{-1}}}$$

La masse de chlore utilisée par litre renouvelé dépasse 0,2 mg/L. **L’exigence 1.5.2 est satisfaite dans le modèle du sujet.**

## Partie spécifique (8 points) — Systèmes d’information et numérique

Durée indicative de 1 h 30 pour les questions A.1 à B.6.

## Partie A – Comment transmettre des informations techniques entre plusieurs réseaux de communication ?

### QA.1
#### Solution

Un préfixe IPv4 `/26` fixe 26 bits de réseau. Le masque contient trois octets à 255, puis l’octet binaire `11000000`, de valeur $128+64$. Le masque à inscrire sur le DRS1 est **`255.255.255.192`**.

### QA.2
#### Solution

Il reste six bits pour numéroter les hôtes. Sur les 64 combinaisons, deux servent à identifier le sous-réseau et sa diffusion.

$$N_{\text{hôtes}}=2^{32-26}-2$$

$$\boxed{N_{\text{hôtes}}=62}$$

Les derniers octets des équipements répertoriés dans le DTS2 vont de 1 à 35. Ils appartiennent donc au premier bloc de 64 adresses, dont les derniers octets vont de 0 à 63. La plage utilisable va de **`192.20.1.1` à `192.20.1.62` incluses**.

### QA.3
#### Solution

L’automate ARM02 porte l’adresse `192.20.1.7`. En mettant à zéro les six bits d’hôte de son dernier octet `00000111`, on obtient `00000000`. L’adresse du sous-réseau des automates est **`192.20.1.0`**.

### QA.4
#### Solution

Pour la diffusion, les six bits d’hôte passent à 1. Le dernier octet devient `00111111`, soit 63 en décimal. L’adresse de diffusion est **`192.20.1.63`**.

### QA.5
#### Solution

Dans l’en-tête IPv4, les quatre octets de l’adresse source suivent la somme de contrôle `C6 0D`. Viennent ensuite les quatre octets de destination.

L’octet `C0` vaut $12\times 16$, soit 192, et `14` vaut $16+4$, soit 20. Le dernier octet de la destination, `19`, vaut $16+9$, soit 25. Le DTS2 permet alors de compléter le DRS2.

- **Source** — `C0 14 01 07` donne `192.20.1.7`, adresse de l’**automate de traitement d’eau n° 2, ARM02**.
- **Destinataire** — `C0 14 01 19` donne `192.20.1.25`, adresse du **PC de supervision**.

### QA.6
#### Solution

La réponse de la page 23 se décompose selon le format du DTS3. Les champs à reporter sur le DRS3 sont les suivants.

```text
Champ                Hexadécimal  Décimal et signification
───────────────────  ───────────  ────────────────────────
Transaction          03 12        786
Protocole            00 00        0, Modbus
Longueur             00 05        5 octets à suivre
Unité                01           1
Fonction             03           3, lecture de mots
Taille de la valeur  02           2 octets
Température          19 25        25,37 °C
```

Le numéro de transaction **786** se calcule par $3\times 256+18$. Les cinq octets qui suivent le champ de longueur sont `01 03 02 19 25`. Les deux derniers portent la valeur mesurée.

Pour la température, le premier octet `19` vaut 25 et le second `25` vaut 37 en décimal. Selon le codage de la sonde, ils représentent les degrés entiers et les centièmes de degré.

$$\boxed{T_{\mathrm{bassin}}=25{,}37\,^\circ\mathrm{C}}$$

### QA.7
#### Solution

Sur le DRS4, il faut cocher **Encapsulation**. Le message Modbus-TCP constitue les données d’un segment TCP. Ce segment est transporté dans un paquet IP, lui-même contenu dans une trame Ethernet.

## Partie B – Comment réguler la température de chauffage de l’air ambiant du centre aquatique ?

### QB.1
#### Solution

À l’abscisse $X=25\,^\circ\mathrm{C}$, la courbe décroissante du DTS4 donne une résistance voisine de 10 000 Ω pour la thermistance à coefficient de température négatif (CTN).

$$\boxed{R_{\mathrm{CTN}}\simeq 10\ \mathrm{k\Omega}}$$

### QB.2
#### Solution

La tension est mesurée aux bornes de la résistance fixe $R_0$ du pont diviseur alimenté sous 5 V.

$$V=\frac{R_0}{R_0+R_{\mathrm{CTN}}}\,V_{\mathrm{cc}}$$

$$V=\frac{10}{10+10}\times 5\ \mathrm{V}$$

$$\boxed{V=2{,}5\ \mathrm{V}}$$

### QB.3
#### Solution

La consigne $W$ vaut 25 °C. Le DTS5 place le seuil haut $W_1$ un degré au-dessus, à **26 °C**, et le seuil bas $W_2$ un degré au-dessous, à **24 °C**.

$$\Delta W=W_1-W_2$$

$$\Delta W=(26-24)\,^\circ\mathrm{C}$$

$$\boxed{\Delta W=2\,^\circ\mathrm{C}}$$

### QB.4
#### Solution

Sur le DRS5, la température $X$ augmente vers le haut et la commande $Y$ vers la gauche. Le chauffage est initialement à 100 % puisque $X_i$ est sous le seuil bas.

- **En haut, à 26 °C, flèche →** vers la droite. Le chauffage passe de 100 % à 0 %.
- **En bas, au franchissement descendant de 24 °C, flèche ←** vers la gauche. Le chauffage repasse de 0 % à 100 % dès que la mesure est sous le seuil.
- **Sur la verticale à 100 % sous le seuil bas, double flèche ↕**. La température monte au démarrage. Lors d’une reprise, elle baisse encore brièvement par inertie avant de remonter.

Entre les deux seuils, on monte à gauche en chauffe et on descend à droite à l’arrêt. **Le cycle se parcourt dans le sens horaire** sur ces axes.

Les quatre pointillés de gauche à droite repèrent $t_1$ à $t_4$. Le chronogramme de $Y$ est le suivant, sans échelle de temps chiffrée.

```text
Y (%)
100 ─────────────────┐       ┌───────┐
                     │       │       │
  0                  └───────┘       └───────
    0                t1      t2      t3      t4   t (min)
```

On coupe en $t_1$ et $t_3$ à la montée. On réenclenche au passage sous 24 °C en $t_2$. Au dernier point $t_4$, la température rejoint 24 °C. La commande reste nulle à l’égalité et repassera à 100 % dès la première mesure strictement inférieure à 24 °C.

### QB.5
#### Solution

Le DRS6 code la marche par 1 et l’arrêt par 0. Le premier test porte sur la commande précédente.

```text
Début
    Si Y = 1 alors
        Si X < 26 alors
            Y ← 1
        Sinon
            Y ← 0
        Fin si
    Sinon
        Si X < 24 alors
            Y ← 1
        Sinon
            Y ← 0
        Fin si
    Fin si
Fin
```

**De 24 °C inclus à 26 °C exclu, la commande conserve son état précédent.** À 24 °C, elle peut donc valoir 0 ou 1 selon le sens du parcours. À 26 °C, elle vaut toujours 0.

### QB.6
#### Solution

Après la montée initiale, **la température oscille autour de 25 °C**. L’inertie thermique prolonge la hausse après la coupure et la baisse après le réenclenchement. Les extrema dépassent donc les seuils de commutation. La régulation tout ou rien (TOR) évite les commutations trop rapprochées. Sa précision reste limitée par la bande d’hystérésis et l’inertie thermique.

## Bilan

Les huit cibles privilégiées satisfont l’exigence HQE étudiée. En janvier, le soleil couvre environ 41 % des 146 kW perdus. La zone 1 peut stocker puis évacuer en une journée le ruissellement de la crue considérée. Les débits, la vitesse d’air et les indicateurs de traitement de l’eau respectent les seuils du dossier.

La réponse Modbus indique **25,37 °C pour l’eau du bassin sportif**. La commande à hystérésis concerne **l’air ambiant** et le maintient au voisinage de 25 °C avec des oscillations.
