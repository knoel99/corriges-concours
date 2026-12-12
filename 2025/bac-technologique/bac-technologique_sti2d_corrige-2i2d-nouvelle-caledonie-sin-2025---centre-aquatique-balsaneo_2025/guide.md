# Bac technologique STI2D — Corrigé — 2I2D Nouvelle-Calédonie SIN 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra Max standard

## Présentation du sujet

À Châteauroux, le centre aquatique Balsan’éo doit offrir de bonnes conditions de baignade tout en maîtrisant ses consommations. Les 30 questions de cette épreuve de 4 h demandent tour à tour de vérifier des exigences, de décoder des mesures et de prévoir la réaction d’une commande de chauffage.

- Les 17 questions de la **partie commune** valent 12 points. Prévoir 2 h 30 et rendre les documents DR1 à DR4.
- Les 13 questions de la **partie spécifique SIN** valent 8 points. Prévoir 1 h 30 et rendre les documents DRS1 à DRS6.

Les parties sont indépendantes. On les traite dans l’ordre de son choix, sur des copies séparées. La calculatrice est autorisée en mode examen ou sans mémoire de type collège.

**Organisation possible.** Dans la partie commune, réserver du temps aux tableaux thermiques des questions 2.1 à 2.6. La valeur fournie en 2.4 permet de reprendre le travail même si le bilan précédent est incomplet. Les questions 3.1, 3.2 et 4.1 se traitent rapidement. En SIN, commencer par repérer les champs de la trame sur le DTS3 et garder le DTS5 ouvert pour les trois dernières questions.

La difficulté consiste souvent à choisir la bonne grandeur. Une puissance se compare à une puissance, un volume à une capacité de stockage, un débit à un débit exprimé dans la même unité. Pour le chauffage, une même température peut correspondre à deux commandes différentes.

## Partie commune (12 points)

Le DT1 présente le profil HQE du bâtiment. Le DT2 fournit les critères chiffrés auxquels confronter les résultats. Les DT3 à DT9 décrivent le bâtiment, le climat et les installations.

## Partie 1 – Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

La démarche Haute Qualité Environnementale associe des objectifs à des indicateurs. On commence par relier ces objectifs aux besoins du centre, puis on vérifie la proportion de cibles prioritaires.

### Q1.1
> [!INDICATION]
> Relever dans le DT1 ce qui concerne les ressources, les personnes qui occupent le bâtiment et les dépenses de la collectivité.

> [!INDICATION]
> Pour chaque pilier, choisir une décision de conception et expliquer son effet au cours de la vie du bâtiment.

#### Solution

**Rappel de cours.** Le développement durable comporte trois dimensions, l’une environnementale, l’autre sociétale et la troisième économique. La démarche HQE permet au maître d’ouvrage de les prendre en compte en fixant des cibles et en suivant des indicateurs de performance.

- **Pilier environnemental.** Limiter les besoins de chauffage et les volumes d’eau consommés réduit les prélèvements et les impacts sur le cycle de vie de l’ouvrage.
- **Pilier sociétal.** Le centre offre aux baigneurs et au personnel un cadre sain et confortable grâce au contrôle de la qualité de l’eau et de l’air, au réglage de l’humidité et à la limitation du bruit.
- **Pilier économique.** Comparer les investissements, les dépenses d’exploitation et les frais de maintenance aide à maîtriser le coût global de l’équipement dans la durée.

**Une même décision peut servir plusieurs piliers.** Une meilleure isolation réduit les consommations d’énergie et les dépenses de chauffage tout en contribuant au confort des usagers.

### Q1.2
> [!INDICATION]
> Pour chaque ligne du graphique du DT1, repérer la colonne dans laquelle se termine la barre colorée.

> [!INDICATION]
> Regrouper les deux niveaux demandés. Quel est le nombre total de cibles qui doit servir de dénominateur pour la comparaison au DT2 ?

#### Solution

On affecte chaque cible à son niveau le plus élevé. Les cibles dont la barre s’arrête à « Base » restent dans l’effectif total.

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

On compte donc quatre cibles dans chacun des deux niveaux supérieurs. Si $N_{\mathrm{P}}$ et $N_{\mathrm{TP}}$ désignent ces deux effectifs, le pourcentage recherché est

$$p=100\,\frac{N_{\mathrm{P}}+N_{\mathrm{TP}}}{N_{\mathrm{total}}}$$

$$p=100\,\frac{4+4}{14}$$

$$\boxed{p\simeq 57{,}1\,\%}$$

L’exigence 1.1 fixe un minimum de 50 %, soit sept cibles sur quatorze. **Avec huit cibles, le centre satisfait cette exigence.**

> [!PIEGE]
> Une barre qui atteint « Très performant » traverse la colonne « Performant ». La compter dans les deux catégories reviendrait à compter deux fois le même objectif.

## Partie 2 – Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

L’étude porte sur la halle des bassins sportifs, d’apprentissage et de balnéothérapie en janvier. On calcule d’abord les pertes à travers l’enveloppe, puis celles liées au renouvellement d’air. On peut alors évaluer la part couverte par le soleil.

**Rappel de cours.** Une résistance thermique surfacique élevée indique une paroi isolante. Le coefficient $U$ exprime la puissance traversant un mètre carré pour un écart de température d’un kelvin. Le coefficient $D$ concerne la paroi entière.

### Q2.1
> [!INDICATION]
> Dans chaque case vide du tableau 1 du DR1, regarder l’unité de la colonne. La valeur cherchée concerne-t-elle un mètre carré ou toute la paroi ?

> [!INDICATION]
> Pour une case de la colonne $U$, inverser la résistance. Pour totaliser les déperditions, additionner les contributions des dix parois.

#### Solution

Les deux relations à appliquer sont

$$U=\frac{1}{R_t}$$

$$D=U S$$

Pour les menuiseries du hall des bassins, on multiplie le coefficient fourni par la surface vitrée du repère 10.

$$D_{10}=1{,}52\times 609\ \mathrm{W\,K^{-1}}$$

$$D_{10}=925{,}68\ \mathrm{W\,K^{-1}}$$

En inversant les résistances du DR1, on obtient **1,41 W/(m²·K)** pour la ligne 11 et **0,16 W/(m²·K)** pour la ligne A.

$$U_{11}=\frac{1}{0{,}71}\ \mathrm{W\,m^{-2}\,K^{-1}}$$

$$U_{\mathrm A}=\frac{1}{6{,}25}\ \mathrm{W\,m^{-2}\,K^{-1}}$$

Pour la toiture B, on peut effectuer le quotient directement avant d’arrondir.

$$D_{\mathrm B}=\frac{S_{\mathrm B}}{R_{t,\mathrm B}}$$

$$D_{\mathrm B}=\frac{1\,829}{7{,}14}\ \mathrm{W\,K^{-1}}$$

Voici le **tableau 1 du DR1** avec les résultats arrondis à la précision de chaque colonne.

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

Le modèle applique le même écart de température aux dix surfaces. Leurs contributions s’additionnent.

$$D_{\mathrm{totpar}}=\sum_i D_i$$

$$\boxed{D_{\mathrm{totpar}}\simeq 4\,094{,}4\ \mathrm{W\,K^{-1}}}$$

> [!METHODE]
> Le DR1 donne aussi $U_{\mathrm B}$ arrondi à 0,14 W/(m²·K). En partant de cette valeur, on trouve $0{,}14\times 1\,829$, soit 256,06 W/K. La ligne B s’arrondit alors à 256,1 W/K et le total à 4 094,3 W/K. La différence provient de l’étape à laquelle on arrondit.

### Q2.2
> [!INDICATION]
> Regrouper les lignes par famille architecturale. Pour chaque famille, diviser sa contribution par les déperditions de l’ensemble des parois.

> [!INDICATION]
> Pour expliquer le classement des deux premières familles, comparer séparément les surfaces et les coefficients de transfert.

#### Solution

Les toitures correspondent aux repères A et B. En reprenant les coefficients affichés dans le DR1 pour calculer les produits avant arrondi, on obtient

$$D_{\mathrm{toiture}}=0{,}16\times 3\,105+0{,}14\times 1\,829$$

$$D_{\mathrm{toiture}}=752{,}86\ \mathrm{W\,K^{-1}}$$

Les planchers correspondent aux repères C et D.

$$D_{\mathrm{planchers}}=0{,}28\times 4\,375+0{,}14\times 412$$

$$D_{\mathrm{planchers}}=1\,282{,}68\ \mathrm{W\,K^{-1}}$$

Le pourcentage de chaque famille s’obtient avec la même référence.

$$p_{\mathrm{famille}}=100\,\frac{D_{\mathrm{famille}}}{D_{\mathrm{totpar}}}$$

Le **tableau 2 du DR1** se complète ainsi.

```text
Famille      Repères           Pertes (W/K)  Part (%)
───────────  ────────────────  ────────────  ────────
Façades      1 et 2                   307,2      7,50
Menuiseries  10, 11, 12 et 14      1 751,55     42,78
Toiture      A et B                   752,9     18,39
Planchers    C et D                 1 282,7     31,33
```

Les **menuiseries (42,78 %)** totalisent 1 132 m² et transmettent de 1,41 à 1,69 W/(m²·K), contre 0,13 à 0,23 W/(m²·K) pour les façades opaques. Cette différence explique leur première place.

Les **planchers (31,33 %)** couvrent 4 787 m². À lui seul, le plancher C perd 1 225 W par kelvin. La grande surface explique la deuxième place de cette famille. Les deux postes représentent ensemble **74,11 %** des pertes par les parois.

> [!METHODE]
> La somme des quatre parts doit être voisine de 100 %. À ce stade, le total porte uniquement sur les parois. La ventilation intervient à la question suivante.

### Q2.3
> [!INDICATION]
> Dans l’expression « 33 % des déperditions finales », quelle grandeur représente les 100 % ?

> [!INDICATION]
> Remplacer la contribution de la VMC dans l’équation du bilan puis regrouper tous les termes qui contiennent l’inconnue.

#### Solution

Les deux contributions sont les pertes par les parois et les pertes dues à la ventilation mécanique contrôlée (VMC).

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+D_{\mathrm{VMC}}$$

La part annoncée se rapporte au total final.

$$D_{\mathrm{VMC}}=0{,}33D_{\mathrm{totfin}}$$

Après substitution et regroupement, il reste

$$(1-0{,}33)D_{\mathrm{totfin}}=D_{\mathrm{totpar}}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}4}{0{,}67}\ \mathrm{W\,K^{-1}}$$

$$\boxed{D_{\mathrm{totfin}}\simeq 6\,111\ \mathrm{W\,K^{-1}}}$$

Les parois comptent pour 67 % du total. La ventilation représente donc environ 2 017 W/K.

> [!PIEGE]
> Multiplier les pertes des parois par 1,33 attribuerait à la VMC 33 % des seules pertes par les parois. Le résultat serait trop faible.

### Q2.4
> [!INDICATION]
> Sur le DT5, sélectionner le mois et la ligne de température que demande la question. Reprendre la valeur imposée juste avant la question 2.4.

#### Solution

On lit en janvier une température extérieure **moyenne** de 4,1 °C. La halle doit rester à 28 °C. Un écart de température a la même valeur numérique en degrés Celsius et en kelvins.

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}$$

$$\Delta T=(28-4{,}1)\ \mathrm{K}$$

Le coefficient donné pour la suite est de 6 110 W/K. Multiplier par l’écart de 23,9 K fournit une puissance.

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}\Delta T$$

$$P_{\mathrm{tp}}=6\,110\times 23{,}9\ \mathrm{W}$$

$$P_{\mathrm{tp}}=146\,029\ \mathrm{W}$$

$$\boxed{P_{\mathrm{tp}}\simeq 146\ \mathrm{kW}}$$

> [!METHODE]
> Le produit des unités W/K et K donne des watts. Une énergie en kWh nécessiterait en plus une durée.

### Q2.5
> [!INDICATION]
> Localiser le département de l’Indre sur la carte du DT5. Croiser la zone climatique, l’orientation et la colonne de janvier.

> [!INDICATION]
> Utiliser uniquement la surface vitrée. Vérifier la lecture des lignes du DT5 en retrouvant un apport déjà inscrit sur le DR2.

#### Solution

Châteauroux est dans l’Indre, département 36, en **zone H2** sur la carte. Le tableau fournit une puissance reçue par unité de surface. Pour une orientation donnée, l’apport solaire vaut

$$A_{\mathrm{sth}}=I_s S$$

La ligne sud permet de vérifier le choix de la zone. Pour 292 m² de vitrage et 84,5 W/m², on retrouve les 24 674 W déjà inscrits. La surface horizontale vitrée mesure 193 m² sur les 3 105 m² de toiture.

Le **tableau 3 du DR2**, avec la valeur ouest utilisée dans le corrigé fourni, est le suivant.

```text
Orientation      Calcul (W/m² × m²)  Apport (W)
───────────────  ──────────────────  ──────────
Verticale sud            84,5 × 292      24 674
Verticale est              37 × 208       7 696
Verticale nord           21,8 × 274     5 973,2
Verticale ouest            37 × 263       9 731
Horizontale              57,7 × 193    11 136,1
Total                                  59 210,3
```

Le DR2 corrigé donne donc **9 731 W à l’ouest**, **11 136,1 W à l’horizontale** et un **total de 59 210,3 W**.

**Lecture du DT5 de l’énoncé.** En janvier, le DT5 indique 37 W/m² à l’est et **37,8 W/m² à l’ouest**. En prenant la valeur propre à l’ouest, le calcul devient

$$A_{\mathrm{ouest}}=37{,}8\times 263\ \mathrm{W}$$

$$A_{\mathrm{ouest}}=9\,941{,}4\ \mathrm{W}$$

La différence de $0{,}8\ \mathrm{W/m^2}$ porte sur 263 m². Elle ajoute 210,4 W au total du DR2 corrigé.

$$\boxed{A_{\mathrm{sth,tot}}=59\,420{,}7\ \mathrm{W}}$$

### Q2.6
> [!INDICATION]
> Écrire le rapport demandé avec deux puissances dans la même unité. Convertir aussi la fraction fixée par le DT2 en pourcentage.

#### Solution

Le soleil couvre une partie des pertes calculées en 2.4. La puissance perdue avant prise en compte des apports constitue la référence.

$$p_{\mathrm{sol}}=100\,\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

- Avec le **DR2 corrigé**, le calcul $100\times 59\,210{,}3/146\,029$ donne **40,5 %**.
- Avec le **DT5 de l’énoncé**, le calcul $100\times 59\,420{,}7/146\,029$ donne **40,7 %**.

L’exigence 1.2 impose au moins un tiers, soit environ 33,3 %. **La proportion est suffisante dans les deux calculs.**

> [!METHODE]
> On peut aussi calculer directement la puissance minimale requise. Le tiers de 146 029 W vaut environ 48,7 kW. Chacun des deux totaux dépasse 59 kW, ce qui confirme la conclusion.

## Partie 3 – Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

Trois bassins enterrés forment la zone 1 du plan de rétention. On vérifie leur capacité à recevoir l’eau de la crue centennale, puis la possibilité d’évacuer cette eau en moins d’une journée.

**Rappel de cours.** Le volume est la quantité d’eau présente à un instant donné. Le débit volumique est le volume qui traverse une section par unité de temps. À débit constant, le volume écoulé est proportionnel à la durée.

### Q3.1
> [!INDICATION]
> Repartir de la définition du coefficient de ruissellement. Exprimer le pourcentage sous forme décimale, puis isoler le volume qui parvient aux bassins.

#### Solution

Le coefficient relie le volume précipité $V_p$ au volume à absorber $V_a$.

$$C_r=\frac{V_a}{V_p}$$

En multipliant par le volume précipité, on obtient

$$V_a=C_r V_p$$

$$V_a=0{,}82\times 369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

Le volume reçu par les bassins est inférieur aux 369 m³ précipités, ce qui est cohérent avec un coefficient inférieur à 1.

### Q3.2
> [!INDICATION]
> Le débit de fuite est donné en litres par seconde. Choisir la même unité de volume au numérateur et dans le débit avant de chercher la durée en heures.

#### Solution

La durée à débit de fuite constant est le quotient du volume à évacuer par le débit.

$$t_v=\frac{V_a}{D_f}$$

On peut convertir directement les 4 L/s en mètres cubes par heure. En une heure, il s’écoule $4\times 3\,600$ litres.

$$D_f=\frac{4\times 3\,600}{1\,000}\ \mathrm{m^3\,h^{-1}}$$

Le débit est de 14,4 m³/h. Il en résulte

$$t_v=\frac{302{,}58}{14{,}4}\ \mathrm{h}$$

$$t_v=21{,}0125\ \mathrm{h}$$

**La vidange dure environ 21 h**, plus précisément 21 h et 45 s.

> [!PIEGE]
> La partie décimale d’une durée en heures se convertit en minutes en la multipliant par 60. Ici, 0,0125 h représente moins d’une minute.

### Q3.3
> [!INDICATION]
> Pour chaque zone grisée du DT7, relever les trois dimensions utiles. Les hauteurs de stockage sont-elles identiques ?

> [!INDICATION]
> Distinguer la quantité d’eau effectivement arrivée lors de la crue et la capacité totale offerte par les ouvrages. Quelle quantité sert au calcul de la durée en 3.2 ?

#### Solution

Les bassins sont assimilés à des pavés droits. On retient leurs hauteurs utiles indiquées sur le plan. La profondeur d’enfouissement situe l’ouvrage sous le terrain.

$$V_{b1}=\sum_i L_i\,\ell_i\,h_i$$

```text
Bassin du DT7   Dimensions utiles (m)  Volume (m³)
──────────────  ─────────────────────  ───────────
Haut du plan            76 × 3 × 0,75       171,00
Milieu du plan         100 × 1 × 0,72        72,00
Bas du plan             76 × 3 × 0,69       157,32
Zone 1                                      400,32
```

Les deux vérifications de l’exigence 1.3 sont indépendantes.

- **Stockage.** La capacité de 400,32 m³ dépasse les 302,58 m³ à absorber. La réserve disponible après la pluie est de 97,74 m³ en l’absence d’évacuation simultanée.
- **Évacuation.** En 24 h, le débit de 14,4 m³/h permet d’évacuer $14{,}4\times 24$, soit 345,6 m³. Ce volume dépasse celui de la crue, en accord avec les 21 h calculées en 3.2.

**La zone 1 satisfait l’exigence pour la crue étudiée.**

> [!PIEGE]
> Une vidange de 400,32 m³ à ce débit durerait 27,8 h. Ce calcul correspond à trois bassins initialement pleins. La question 3.2 précise que l’essai porte sur le volume apporté par la crue.

## Partie 4 – Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

La centrale de traitement de l’air (CTA) doit renouveler l’air dans des conditions confortables. Deux vérifications s’imposent pour la ventilation, celle du débit global et celle de la vitesse dans une gaine.

### Q4.1
> [!INDICATION]
> Sur le graphique du DT8, placer le point de fonctionnement avec la température en abscisse et l’humidité relative en ordonnée. Lire la légende des zones qui le contiennent.

#### Solution

On repère 26 °C sur l’axe horizontal et 70 % sur l’axe vertical. Le point obtenu se situe dans la partie commune aux deux domaines de confort du DT8.

Les baigneurs mouillés sont sensibles à un air trop sec. Les maîtres-nageurs préfèrent en général une ambiance plus sèche. **Le réglage à 26 °C et 70 % d’humidité relative se situe dans la zone de confort commune aux baigneurs secs et mouillés.**

> [!METHODE]
> Sur un diagramme de confort, les deux réglages forment un seul point. Une température acceptable à une certaine humidité peut sortir du domaine de confort lorsque l’humidité change.

### Q4.2
> [!INDICATION]
> Suivre les flèches du côté intérieur du DR3. Distinguer les branches qui se rejoignent de celles qui se séparent.

> [!INDICATION]
> Écrire un bilan de débit à chaque raccordement. Contrôler ensuite l’équilibre global de la CTA.

#### Solution

**Rappel de cours.** En régime permanent et à masse volumique de l’air supposée constante, la somme des débits entrants dans un raccordement est égale à celle des débits sortants.

$$\sum Q_{\mathrm{entrants}}=\sum Q_{\mathrm{sortants}}$$

Dans la conduite supérieure, l’air repris dans les locaux revient vers l’échangeur. La conduite inférieure répartit l’air insufflé entre la halle du RDC bas et celle du R+2. Le croisement dessiné dans l’échangeur permet de suivre chacun des deux circuits.

```text
Case du DR3        Débits des branches (m³/h)  Total (m³/h)
─────────────────  ──────────────────────────  ────────────
Haut, reprise        14 000 + 30 000 + 36 000        80 000
Bas, insufflation             32 000 + 48 000        80 000
```

On inscrit **80 000 m³/h dans les deux cases**. Le débit qui entre dans les locaux compense celui qui en sort.

> [!PIEGE]
> Additionner les débits des deux collecteurs compterait deux fois le volume d’air renouvelé. Pour comparer au DT2, on utilise le débit d’un seul circuit.

### Q4.3
> [!INDICATION]
> Le critère 1.6.2 et le schéma utilisent deux unités de volume et deux unités de temps différentes. Traiter chacune des conversions séparément.

#### Solution

Dans un mètre cube, il y a 1 000 litres. Le volume fourni en une heure correspond à 3 600 secondes de fonctionnement. La relation entre les valeurs numériques des débits s’écrit

$$Q_{\mathrm{L/s}}=Q_{\mathrm{m^3/h}}\times\frac{1\,000}{3\,600}$$

$$Q_{\mathrm{L/s}}=\frac{80\,000}{3{,}6}$$

On obtient **environ 22 222 L/s**. Cette valeur dépasse le minimum de 20 000 L/s et reste sous le maximum de 25 000 L/s. **L’exigence 1.6.2 est satisfaite.**

### Q4.4
> [!INDICATION]
> Isoler une seule des huit gaines. Associer à sa section le débit qui la traverse.

> [!INDICATION]
> Passer le diamètre en mètres et le débit en mètres cubes par seconde. Écrire l’aire d’un disque en fonction de son diamètre.

#### Solution

Le partage équilibré du débit entre $n$ gaines identiques donne

$$Q_g=\frac{Q_{\mathrm{CTA}}}{n}$$

$$Q_g=\frac{80\,000}{8}\ \mathrm{m^3\,h^{-1}}$$

Le débit par gaine vaut **10 000 m³/h**, soit environ 2,778 m³/s. Le diamètre de 800 mm correspond à 0,80 m et le rayon à 0,40 m.

$$S_g=\frac{\pi d^2}{4}$$

$$S_g=\frac{\pi\times 0{,}80^2}{4}\ \mathrm{m^2}$$

La section est voisine de 0,503 m². Le débit est le produit de la section par la vitesse moyenne de l’air. On en déduit

$$V=\frac{Q_g}{S_g}$$

$$V=\frac{4\times(10\,000/3\,600)}{\pi\times 0{,}80^2}\ \mathrm{m\,s^{-1}}$$

$$\boxed{V\simeq 5{,}53\ \mathrm{m\,s^{-1}}}$$

Le débit se répartit sur une section suffisante pour rester sous la limite de 6 m/s. **Le critère de vitesse 1.6.1 lié au confort acoustique est respecté.**

> [!METHODE]
> Le même résultat s’obtient en divisant le débit total par la section cumulée des huit gaines. Une fois le débit divisé par huit, il faut utiliser la section d’une seule gaine.

## Partie 5 – Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

On évalue successivement la consommation annuelle rapportée à la fréquentation et la quantité de chlore rapportée au volume d’eau renouvelé pendant une journée.

### Q5.1
> [!INDICATION]
> Associer chaque poste annuel du DT9 à la ligne correspondante du DR4. Retrouver d’abord une des valeurs déjà imprimées, par exemple celle de la vidange.

> [!INDICATION]
> Reprendre la précision choisie sur le DR4 pour les lignes à compléter. Une fois le total trouvé, utiliser l’échelle des lettres puis le critère numérique du DT2.

#### Solution

Pour un volume annuel $V_i$ exprimé en m³ et $N$ entrées sur la même année, le ratio en litres par baigneur est

$$r_i=\frac{1\,000\,V_i}{N}$$

La vidange correspond à $3\,190\,000/245\,000$, soit 13,02 L par baigneur. Le tableau indique 13 L par baigneur après arrondi. On applique la même démarche aux deux lignes manquantes.

$$r_{\mathrm{renouvellement}}=\frac{8\,082\,000}{245\,000}$$

$$r_{\mathrm{douches}}=\frac{4\,893\,000}{245\,000}$$

Les résultats valent environ 32,99 et 19,97 L par baigneur. On retient respectivement 33 et 20 dans le **tableau 4 du DR4**.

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

L’arrosage consomme seulement 1 000 L pour 245 000 entrées, soit environ 0,004 L par baigneur. La somme des valeurs affichées donne

$$r_{\mathrm{DR4}}=12+13{,}15+13+33+20$$

$$\boxed{r_{\mathrm{DR4}}=91{,}15\ \text{L par baigneur}}$$

La tranche de 80 à 100 L par baigneur correspond à la **lettre C à entourer**. Le résultat reste strictement inférieur aux 100 L par baigneur fixés par l’exigence 1.5.3. **Le critère est respecté.**

> [!METHODE]
> Pour contrôler le résultat, additionner les six volumes du DT9 avant la division. Les 22 323 m³ donnent $22\,323\,000/245\,000$, soit 91,11 L par baigneur. L’écart de 0,04 L par rapport au DR4 s’explique par les arrondis poste par poste et ne change pas la classe.

### Q5.2
> [!INDICATION]
> La masse est donnée pour une journée et le débit pour une heure. Calculer le volume renouvelé pendant les seules heures d’ouverture.

> [!INDICATION]
> Reconstituer l’unité demandée en convertissant séparément la masse et le volume.

#### Solution

**Rappel de cours.** Pour exprimer une masse par unité de volume en mg/L, il faut disposer d’une masse en milligrammes et d’un volume en litres. Un kilogramme contient un million de milligrammes.

L’ouverture s’étend de 7 h à 19 h, soit 12 h. Le volume renouvelé par le circuit du bassin sportif pendant cette durée est

$$V_{\mathrm{jour}}=Q\,\Delta t$$

$$V_{\mathrm{jour}}=526\times 12\ \mathrm{m^3}$$

On obtient 6 312 m³, soit 6 312 000 L. La consommation de 1,5 kg de chlore pendant la même période représente 1 500 000 mg. On rapporte cette masse au volume renouvelé.

$$Q_c=\frac{m_{\mathrm{jour}}}{V_{\mathrm{jour}}}$$

$$Q_c=\frac{1\,500\,000}{6\,312\,000}\ \mathrm{mg\,L^{-1}}$$

$$\boxed{Q_c\simeq 0{,}238\ \mathrm{mg\,L^{-1}}}$$

Ce résultat, arrondi à **0,24 mg/L**, dépasse 0,2 mg/L. L’exigence 1.5.2 est donc satisfaite selon le calcul demandé.

> [!PIEGE]
> La grandeur calculée rapporte une masse consommée au volume renouvelé. Une mesure du chlore résiduel dans le bassin demanderait d’autres données.

## Partie spécifique (8 points) — Systèmes d’information et numérique

Le synoptique DTS1 relie les automates programmables industriels (API) et le PC de supervision. L’étude A explique comment une mesure du bassin sportif atteint la supervision. L’étude B analyse la boucle de chauffage de l’air.

## Partie A – Comment transmettre des informations techniques entre plusieurs réseaux de communication ?

**Rappel de cours.** Une adresse IPv4 occupe 32 bits groupés en quatre octets. Le préfixe CIDR donne le nombre de bits réservés au réseau. Les bits restants permettent de distinguer les équipements du même sous-réseau.

### QA.1
> [!INDICATION]
> Écrire les bits à 1 du masque en partant de la gauche, compléter par des zéros jusqu’à 32 bits, puis découper en octets.

#### Solution

Le préfixe `/26` impose 26 bits à 1. On remplit trois octets complets, puis les deux positions de poids fort du dernier octet.

```text
11111111.11111111.11111111.11000000
```

Dans un octet, les poids des bits de gauche à droite sont 128, 64, 32, 16, 8, 4, 2 et 1. Les trois premiers octets valent chacun 255. Le dernier vaut $128+64$, soit 192.

**Le masque en décimal pointé à reporter sur le DRS1 est `255.255.255.192`.**

### QA.2
> [!INDICATION]
> Compter les bits libres après le préfixe et déterminer le nombre de combinaisons possibles. Repérer ensuite le bloc auquel appartiennent les adresses du DTS2.

> [!INDICATION]
> Deux combinaisons ont un rôle collectif. Les écarter pour obtenir les bornes de la plage attribuable aux équipements.

#### Solution

Le nombre de bits d’hôte est la différence entre la taille de l’adresse et celle du préfixe.

$$n_h=32-26$$

Il reste six bits. Le nombre total de combinaisons est donc

$$N_{\mathrm{total}}=2^6$$

On dispose de 64 adresses consécutives. Les derniers octets des équipements du DTS2 sont compris entre 1 et 35, dans le premier bloc qui s’étend de 0 à 63. La première adresse identifie le réseau, la dernière sert à la diffusion.

$$N_{\text{hôtes}}=N_{\mathrm{total}}-2$$

Les deux lignes A.2 du DRS1 se complètent ainsi.

- **Nombre d’adresses d’hôtes** — 62.
- **Plage utilisable** — de `192.20.1.1` à `192.20.1.62` incluses.

> [!PIEGE]
> La capacité d’adressage du sous-réseau inclut les équipements déjà installés. Compter les lignes encore libres dans le DTS2 répondrait à une autre question.

### QA.3
> [!INDICATION]
> Prendre l’adresse d’un automate du DTS2 et effectuer un ET logique entre chaque octet de son adresse et l’octet correspondant du masque.

#### Solution

**Rappel de cours.** L’opération ET logique conserve un bit si le bit du masque vaut 1 et l’annule si le bit du masque vaut 0. Ce calcul isole le préfixe commun.

Prenons l’automate de traitement d’eau n° 2, d’adresse `192.20.1.7`. Les trois premiers octets sont inchangés. Sur le dernier octet, on effectue le calcul suivant.

```text
Adresse    00000111
Masque     11000000
ET         00000000
```

L’adresse du sous-réseau des API à reporter sur le DRS1 est **`192.20.1.0`**.

### QA.4
> [!INDICATION]
> Reprendre le préfixe trouvé en A.3. Pour obtenir l’adresse de diffusion, donner à la partie hôte sa plus grande valeur possible.

#### Solution

Les deux premiers bits du dernier octet identifient toujours le premier bloc. En mettant tous les bits d’hôte à 1, on obtient

```text
Réseau     00 000000
Diffusion  00 111111
```

La somme des six poids actifs est $32+16+8+4+2+1$, soit 63. L’adresse de diffusion est **`192.20.1.63`**.

> [!METHODE]
> Vérifier que l’adresse du réseau, les 62 adresses d’hôtes et l’adresse de diffusion forment exactement un bloc de 64 adresses sans trou.

### QA.5
> [!INDICATION]
> Localiser l’en-tête IPv4 après le champ de type Ethernet. Utiliser le schéma du DTS3 pour repérer les deux champs de 32 bits consécutifs.

> [!INDICATION]
> Poursuivre la lecture à la ligne suivante si nécessaire. Convertir chaque octet séparément, puis identifier les appareils dans le DTS2.

#### Solution

Dans l’extrait de la page 23, le champ `08 00` indique IPv4. L’en-tête IP commence par `45 00`. Après les trois premières lignes de 32 bits du schéma IP du DTS3, dont la dernière se termine par la somme de contrôle `C6 0D`, viennent les huit octets utiles.

```text
C0 14 01 07    C0 14 01 19
   source       destination
```

Dans la capture, chaque octet est écrit avec deux chiffres hexadécimaux. Celui de gauche compte des groupes de seize. Ainsi, `C0` vaut $12\times 16$, soit 192. Le groupe `14` vaut $1\times 16+4$, soit 20. De même, `19` vaut 25.

Le tableau du **DTS2** associe les deux adresses aux équipements à inscrire sur le **DRS2**.

- **Source** — `C0 14 01 07` donne `192.20.1.7`, adresse de l’**automate de traitement d’eau n° 2, ARM02**.
- **Destinataire** — `C0 14 01 19` donne `192.20.1.25`, adresse du **PC de supervision**.

La trame va donc de **l’automate vers la supervision**.

> [!PIEGE]
> Dans l’en-tête Ethernet, l’adresse MAC de destination apparaît en premier. Dans l’en-tête IPv4, l’adresse IP source précède l’adresse IP de destination. Il faut suivre l’ordre du champ étudié.

### QA.6
> [!INDICATION]
> Utiliser le second extrait de la page 23. Découper la réponse selon les tailles indiquées dans le DTS3, en commençant par les trois champs de deux octets.

> [!INDICATION]
> Compter les octets qui suivent le champ de longueur. Pour les deux derniers, relire la convention de codage propre au relevé de température.

#### Solution

Les séparations suivantes matérialisent les champs du message de réponse.

```text
03 12 | 00 00 | 00 05 | 01 | 03 | 02 | 19 25
```

Le numéro de transaction est un entier sur deux octets. L’octet de poids fort compte des groupes de 256. L’octet `12` en hexadécimal vaut 18 en décimal.

$$N_{\mathrm{transaction}}=3\times 256+18$$

$$\boxed{N_{\mathrm{transaction}}=786}$$

Le champ de longueur annonce les cinq octets `01 03 02 19 25`. Parmi eux, `02` précise que deux octets portent la mesure. On peut donc compléter le **DRS3**.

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

Le DTS3 attribue à chaque octet de température un rôle distinct. Le premier fournit la partie entière, le deuxième les chiffres après la virgule.

$$(19)_{16}=1\times 16+9$$

$$(25)_{16}=2\times 16+5$$

On lit donc 25 degrés entiers et 37 centièmes de degré.

$$T_{\mathrm{bassin}}=\left(25+\frac{37}{100}\right)\,^\circ\mathrm{C}$$

$$\boxed{T_{\mathrm{bassin}}=25{,}37\,^\circ\mathrm{C}}$$

> [!PIEGE]
> Deux octets successifs ne représentent pas toujours un entier unique. La règle de conversion du numéro de transaction et celle de la température sont différentes.

### QA.7
> [!INDICATION]
> Sur le DTS3, suivre la position du message Modbus-TCP par rapport aux en-têtes ajoutés au cours de son transport.

#### Solution

Pour l’envoi, chaque couche reçoit les données de la couche supérieure et y ajoute les informations nécessaires à son propre fonctionnement. Le schéma suivant se lit de l’extérieur vers l’intérieur.

```text
Trame Ethernet
└── Paquet IPv4
    └── Segment TCP
        └── Message Modbus-TCP
```

Le message Modbus-TCP forme les données du segment TCP. Le paquet IP transporte ce segment et la trame Ethernet transporte ce paquet. Il faut cocher **Encapsulation** sur le DRS4.

> [!METHODE]
> Pour justifier le choix, préciser quel message est contenu dans quel autre. La commutation décrit l’acheminement de la trame entre les ports d’un commutateur.

## Partie B – Comment réguler la température de chauffage de l’air ambiant du centre aquatique ?

Une sonde transforme une variation de température en variation de résistance. Un pont diviseur fournit une tension à la carte à microcontrôleur. La carte compare la température mesurée $X$ aux seuils définis autour de la consigne $W$ et commande le chauffage.

### QB.1
> [!INDICATION]
> Repérer la température demandée sur l’axe horizontal du DTS4, rejoindre la courbe et projeter le point obtenu sur l’axe des résistances.

#### Solution

Le DTS4 donne la caractéristique d’une thermistance à coefficient de température négatif (CTN). Sa résistance diminue quand la température augmente. À 25 °C, la courbe passe au niveau de la graduation 10 000 Ω.

$$\boxed{R_{\mathrm{CTN}}\simeq 10\ \mathrm{k\Omega}}$$

Il s’agit de la résistance de la sonde à la température de consigne. Elle varie ensuite avec la température de l’air.

### QB.2
> [!INDICATION]
> Identifier sur le schéma la résistance placée entre le point de mesure et la masse. Comparer sa valeur à celle trouvée en B.1.

#### Solution

**Rappel de cours.** Deux résistances en série sont traversées par le même courant lorsque l’entrée de mesure absorbe un courant négligeable. La tension sur chacune est proportionnelle à sa résistance.

La tension de sortie est prélevée aux bornes de $R_0$. Le pont est alimenté par $V_{\mathrm{cc}}$.

$$V=\frac{R_0}{R_0+R_{\mathrm{CTN}}}\,V_{\mathrm{cc}}$$

Les deux résistances sont exprimées en kΩ. Leur unité disparaît dans le quotient.

$$V=\frac{10}{10+10}\times 5\ \mathrm{V}$$

$$\boxed{V=2{,}5\ \mathrm{V}}$$

À 25 °C, les résistances sont égales. Chaque résistance porte bien la moitié de la tension d’alimentation.

> [!PIEGE]
> La plage de 0 à 10 V indique les tensions acceptées par la carte. L’alimentation du pont est celle du schéma de la sonde, soit 5 V.

### QB.3
> [!INDICATION]
> Placer la consigne et les deux seuils du DTS5 sur un axe gradué. Identifier les deux valeurs qui délimitent la largeur de la bande d’hystérésis.

#### Solution

Le seuil haut et le seuil bas sont symétriques par rapport à la consigne de 25 °C.

$$W_1=W+1\,^\circ\mathrm{C}$$

$$W_2=W-1\,^\circ\mathrm{C}$$

Le seuil haut vaut **26 °C** et le seuil bas **24 °C**. L’hystérésis se mesure entre ces deux seuils.

$$\Delta W=W_1-W_2$$

$$\Delta W=(26-24)\,^\circ\mathrm{C}$$

$$\boxed{\Delta W=2\,^\circ\mathrm{C}}$$

> [!METHODE]
> L’écart entre la consigne et un seuil vaut ici la moitié de la largeur de la bande. La largeur de cette bande fixe l’écart entre les températures de basculement.

### QB.4
> [!INDICATION]
> Lire les axes du graphique de gauche avant de placer les flèches. Sur le graphique temporel, partir de la position de $X_i$ par rapport aux seuils.

> [!INDICATION]
> Pour chaque pointillé, examiner le sens de variation de la température et l’état du chauffage juste avant le passage. Entre deux changements d’état, prolonger le palier de commande.

#### Solution

Le chauffage fonctionne en **tout ou rien** (TOR). La commande vaut 100 % en marche et 0 % à l’arrêt. La température initiale est inférieure au seuil bas, donc le premier palier est à 100 %.

Sur le graphique de gauche du DRS5, $X$ croît vers le haut et l’axe de $Y$ est orienté vers la gauche. La marche se place à gauche du dessin. Les trois cercles se complètent ainsi.

- **En haut, à 26 °C, flèche →** vers la droite. Le chauffage passe de 100 % à 0 %.
- **En bas, au franchissement descendant de 24 °C, flèche ←** vers la gauche. Le chauffage repasse de 0 % à 100 % dès que la mesure est sous le seuil.
- **Sur la verticale à 100 % sous le seuil bas, double flèche ↕**. La température monte au démarrage. Lors d’une reprise, elle baisse encore brièvement par inertie avant de remonter.

Le cycle principal se parcourt **dans le sens horaire**. En chauffe, la température monte sur la branche de gauche. À la coupure, on passe à droite. Après le maximum, on redescend à droite jusqu’au seuil bas.

Pour tracer le chronogramme, on nomme $t_1$ à $t_4$ les quatre instants marqués par les pointillés verticaux, dans l’ordre. L’axe des minutes ne fournit aucune valeur numérique.

```text
Y (%)
100 ─────────────────┐       ┌───────┐
                     │       │       │
  0                  └───────┘       └───────
    0                t1      t2      t3      t4   t (min)
```

- Au **départ**, la température est inférieure au seuil bas. La commande vaut 100 %.
- En **$t_1$**, la première montée à 26 °C fait passer la commande à 0 %.
- Au franchissement descendant repéré par **$t_2$**, le chauffage repart à 100 % dès la première mesure sous 24 °C.
- En **$t_3$**, la deuxième montée à 26 °C provoque une nouvelle coupure.
- En **$t_4$**, la courbe rejoint 24 °C. La commande vaut encore 0 % à l’égalité. Le chauffage repartira si la baisse continue.

> [!PIEGE]
> Le sommet de la courbe est décalé après la coupure. Le creux est décalé après la remise en chauffe. Les fronts du signal de commande s’alignent sur les franchissements des seuils.

### QB.5
> [!INDICATION]
> Le premier losange du DRS6 interroge la commande précédente. Dans chaque branche, chercher quel seuil peut provoquer un changement d’état.

> [!INDICATION]
> Tester mentalement une mesure au milieu de la bande, puis une mesure exactement égale à chaque seuil. Respecter les signes de comparaison imprimés.

#### Solution

On représente la marche par 1 et l’arrêt par 0. La variable $Y$ contient l’état précédent à l’entrée de l’algorigramme et le nouvel état à la sortie. $X$ est la température en degrés Celsius.

- À gauche, le chauffage fonctionne déjà. Il reste en marche tant que la mesure est strictement inférieure à 26 °C.
- À droite, le chauffage est arrêté. Il redémarre si la mesure est strictement inférieure à 24 °C.

Une exécution du DRS6 s’écrit ainsi.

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

Pour vérifier les quatre affectations, on peut dresser la table des transitions.

```text
Mesure X (°C)  Y précédent à 0  Y précédent à 1
─────────────  ───────────────  ────────────────
X < 24         Arrêt → marche   Marche maintenue
24 ≤ X < 26    Arrêt maintenu   Marche maintenue
X ≥ 26         Arrêt maintenu   Marche → arrêt
```

**Dans la bande intermédiaire, la commande mémorise l’état précédent.** À 24 °C exactement, un chauffage arrêté reste arrêté. À 26 °C exactement, un chauffage en marche s’arrête.

> [!METHODE]
> À 25 °C, essayer successivement les deux états d’entrée. Le résultat doit être différent pour chacun. Ce test simple vérifie que l’algorithme conserve la mémoire nécessaire à l’hystérésis.

### QB.6
> [!INDICATION]
> Distinguer la montée initiale du régime qui s’établit ensuite. Comparer la position des maxima et des minima aux deux seuils de commande.

#### Solution

Au départ, le chauffage reste en marche pendant que l’air se réchauffe. À 26 °C, la commande coupe le chauffage, mais la chaleur déjà accumulée continue brièvement à élever la température. Quand le chauffage reprend sous 24 °C, la température continue d’abord à baisser.

**La température oscille autour de la consigne de 25 °C.** Sur le DTS5, la valeur maximale dépasse 26 °C et la valeur minimale descend sous 24 °C. L’écart entre ces deux extrema est donc supérieur aux 2 °C d’hystérésis.

La commande TOR à deux seuils évite des commutations répétées au voisinage immédiat de la consigne. **Sa précision est limitée** par la largeur de la bande et l’inertie thermique. Le graphique ne permet pas de chiffrer précisément les dépassements.

## Bilan

- **Identifier la référence d’un pourcentage.** Les parois représentent 67 % des pertes finales. Le soleil couvre environ 41 % de la puissance perdue.
- **Associer un volume à la bonne durée.** Les 302,58 m³ apportés par la crue s’évacuent en 21 h environ.
- **Adapter le débit à la section.** Le débit d’une gaine et sa section donnent une vitesse de 5,53 m/s.
- **Identifier les champs avant de convertir les octets.** Le numéro de transaction vaut 786 et la température du bassin vaut 25,37 °C.
- **Conserver l’état antérieur d’une commande à hystérésis.** À 25 °C dans l’air, la marche et l’arrêt sont tous deux possibles.

Pour refaire l’épreuve sans aide, commencer par reconstituer le tableau du DR1 et le schéma du DR3 avec leurs unités. Puis masquer le DRS6 et retrouver les deux tests à partir du chronogramme. Ces exercices font travailler les conversions, les bilans de flux et la logique d’une commande à mémoire.
