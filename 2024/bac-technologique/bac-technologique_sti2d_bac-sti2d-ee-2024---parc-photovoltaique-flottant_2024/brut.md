# Bac technologique STI2D — Bac STI2D EE 2024 - Parc photovoltaïque flottant 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8b9b33767155c33bb97bb51e7da4c6ff15a89e15#diff-7d2e5d0f888aa61d0e815554a71990aaa964694c4693b853b2793b8eae7711f1) |

## Présentation du sujet

L’épreuve du 12 septembre 2024 dure quatre heures et porte sur le parc photovoltaïque flottant de Saint-Élix-le-Château. La partie commune (2 h 30, 12 points) étudie son impact environnemental, la disposition des panneaux, la flottaison, l’ancrage et le réseau de communication. La partie spécifique Énergies et environnement (1 h 30, 8 points) étudie la production annuelle, le raccordement électrique, les pertes dans les câbles et la surveillance de la production.

## Partie commune

Les parties 1 à 5 utilisent les données de la présentation commune, notamment les 34 000 panneaux du parc.

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

### Q1.1

#### Solution

D’après le DT1, les trois filières de production d’électricité qui émettent du CO₂ dans le modèle du sujet sont **le charbon, le fioul et le gaz**.

### Q1.2

#### Solution

Pour une part de production $f_i$ et un facteur d’émission $e_i$, on calcule l’énergie $W_i$ puis la masse $M_i$ à partir de la production annuelle $P$ de 15 450 MWh.

$$W_i=f_iP$$

$$M_i=e_iW_i$$

| Filière du DR1 | Part du mix | Énergie (MWh/an) | Facteur (t CO₂ éq./MWh) | Masse (t CO₂ éq./an) |
|---|---:|---:|---:|---:|
| Gaz | 6,3 % | 973,35 | 0,429 | 417,57 |
| Charbon | 0,7 % | 108,15 | 0,986 | 106,64 |
| Fioul | 0,4 % | 61,80 | 0,777 | 48,02 |

On additionne les masses avant arrondi.

$$M_{\mathrm{tot}}=M_{\mathrm{gaz}}+M_{\mathrm{charbon}}+M_{\mathrm{fioul}}$$

$$\boxed{M_{\mathrm{tot}}\simeq 572{,}22\,\mathrm{t/an}}$$

Si la production du parc se substitue à la même énergie produite selon le mix du DT1, la centrale permet d’**éviter environ 572 tonnes de CO₂ équivalent par an** dans ce modèle.

### Q1.3

#### Solution

On rapporte la surface des deux îlots à celle du lac.

$$p_{\mathrm{recouvrement}}=\frac{S_{\text{îlots}}}{S_{\mathrm{lac}}}\times100\,\%$$

$$\boxed{\frac{12}{27{,}6}\times100\,\%\simeq43{,}5\,\%}$$

**L’exigence du DT3 est respectée**, car le taux de recouvrement est inférieur à 50 %. Environ 56,5 % du plan d’eau reste découvert. Le rayonnement solaire peut y atteindre la surface de l’eau et contribuer à la photosynthèse.

### Q1.4

#### Solution

À production par hectare identique à celle du parc de Cintegabelle, la surface terrestre est proportionnelle à l’énergie annuelle produite.

$$S_{\mathrm{terrestre,eq}}=S_{\mathrm{Cintegabelle}}\frac{E_{\mathrm{flottant}}}{E_{\mathrm{Cintegabelle}}}$$

$$7{,}19\times\frac{15\,450}{6\,700}\,\mathrm{ha}\simeq16{,}58\,\mathrm{ha}$$

| Donnée du DR2 | Cintegabelle, au sol | Saint-Élix, flottant |
|---|---:|---:|
| Surface occupée par le parc | 7,19 ha | 12 ha sur l’eau |
| Production annuelle | 6 700 MWh | 15 450 MWh |
| Terres cultivables utilisées pour produire 15 450 MWh/an | 16,58 ha | 0 ha pour les îlots |

**Environ 16,6 ha de terres cultivables sont épargnés.**

### Q1.5

#### Solution

| Critère du DR3 | Parc flottant | Parc au sol | Justification |
|---|:---:|:---:|---|
| Influence de la température sur la production | + | − | L’eau aide à refroidir les panneaux flottants. L’échauffement des panneaux au sol diminue leur rendement. |
| Occupation des surfaces cultivables | + | − | À production équivalente, l’installation sur le lac préserve environ 16,6 ha de terres cultivables. |
| Faune et flore | 0 | 0 | Les nuisances sont jugées limitées dans les deux cas et donnent lieu à des mesures compensatoires. |
| Impact visuel | + | − | Les îlots sont bas et peu visibles. Les panneaux au sol sont plus visibles selon le DR3. |
| Maintenance | − | + | Les passerelles flottantes et le milieu humide compliquent l’accès. |

**Le parc flottant est le moins impactant selon cette grille.** Il est plus favorable pour les surfaces cultivables, l’impact visuel et l’effet de la température sur la production, avec une maintenance plus contraignante.

### Q1.6

#### Solution

La production photovoltaïque se substitue en partie à une production fossile. Avec le mix retenu, l’économie estimée à la Q1.2 dépasse les 12 tonnes de CO₂ par an visées dans le DT3. Sur le lac, les îlots préservent environ 16,6 ha de terres cultivables à production équivalente et restent visuellement discrets. Ils modifient toutefois l’éclairement de l’eau et demandent un ancrage et un entretien adaptés au milieu aquatique. **Le choix réduit les impacts étudiés sur le climat et l’usage des sols, sous les hypothèses de comparaison du sujet.**

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

### Q2.1

#### Solution

Le DT5 donne une puissance crête nominale de 425 Wc pour un module SPR-Max3-425. On additionne les puissances nominales des 34 000 modules.

$$P_c=NP_{\mathrm{module}}$$

$$\boxed{34\,000\times425\,\mathrm{Wc}=14{,}45\,\mathrm{MWc}}$$

La puissance crête calculée à l’installation dépasse les 13 MWc annoncés.

### Q2.2

#### Solution

D’après le DT4, le constructeur garantit à 25 ans au moins 92 % de la puissance nominale.

$$P_{C25}=0{,}92P_c$$

$$\boxed{0{,}92\times14{,}45\,\mathrm{MWc}\simeq13{,}29\,\mathrm{MWc}}$$

**Le seuil de 13 MWc après 25 ans du DT3 est respecté.**

### Q2.3

#### Solution

Sur le DR4, orienter les flèches de jour dans le sens suivant.

**Chaîne de panneaux → Onduleur → Transformateur → Poste de livraison → Réseau de distribution.**

Sur la branche des auxiliaires, conserver le sens **poste de livraison → auxiliaires**.

### Q2.4

#### Solution

| Liaison du DR4 | Flux électrique |
|---|---|
| Chaîne de panneaux → onduleur | **DC BT** |
| Onduleur → transformateur | **AC BT**, côté 400 V du DR4 |
| Transformateur → poste de livraison → réseau | **AC HTA**, à 20 kV |
| Poste de livraison → auxiliaires | **AC BT**, déjà indiqué sur le DR4 |

**L’onduleur convertit le courant continu des panneaux en courant alternatif** utilisable pour l’injection après élévation de la tension par le transformateur.

### Q2.5

#### Solution

Le paramétrage du DR5 concerne une rangée de 20 modules. Sa puissance crête se calcule à partir de la puissance unitaire en kWc.

$$P_{\text{rangée}}=N_{\text{rangée}}P_{\mathrm{module}}$$

$$20\times0{,}425\,\mathrm{kWc}=8{,}50\,\mathrm{kWc}$$

| Paramètre du DR5 | Choix ou valeur |
|---|---|
| Technologie | **Silicium monocristallin** |
| Position de montage | **À l’air libre** |
| Puissance crête | **8,50 kWc** |
| Inclinaison | **11°** |
| Azimut | **15° vers l’est du sud**, d’après l’énoncé et le DT8 |

Avec la convention PVGIS de l’est négatif à partir du sud, cet azimut se saisit **−15°**.

### Q2.6

#### Solution

La case « Total » de la colonne $E_m$ du DT8 donne la valeur à reporter en Q2.6 sur le DR6, à 11°.

$$\boxed{E_{\mathrm{an}}=10\,002{,}5\,\mathrm{kWh}}$$

La somme des douze valeurs mensuelles du DT8 vaut 11 967,5 kWh. Pour le DR6 et la suite du calcul, on conserve le total imprimé puisque la question demande de le relever.

### Q2.7

#### Solution

Le DR6 indique « m » pour les valeurs 158, 205 et 251, alors que la figure 4 cote $D_p$ en centimètres. On retient les centimètres, cohérents avec la largeur de 1,046 m d’un panneau, puis on convertit les espacements en mètres avant la division.

$$R_A=\frac{E_{\mathrm{an}}}{D_p}$$

| Inclinaison | $D_p$ (m) | $E_{\mathrm{an}}$ (kWh) | $R_A$ (kWh/m) |
|---:|---:|---:|---:|
| 11° | 1,58 | 10 002,5 | **6 331** |
| 22° | 2,05 | 12 673 | **6 182** |
| 35° | 2,51 | 13 053 | **5 200** |

Avec les distances prises littéralement en mètres comme l’indique le DR6, les ratios seraient de 63,31, 61,82 et 52,00 kWh/m respectivement. Le classement resterait le même.

### Q2.8

#### Solution

L’azimut et l’inclinaison déterminent le rayonnement reçu par les panneaux. L’espacement agit à la fois sur l’ombre portée d’une rangée sur l’autre et sur le nombre de rangées installables. À surface disponible et longueur de rangée fixées, **le couple 11° et 1,58 m donne le meilleur résultat parmi les trois configurations testées**. Son ratio est le plus élevé, même si l’énergie par rangée est la plus élevée à 35°.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

### Q3.1

#### Solution

- **Solution 2, centrale sur pilotis**. Sous le plancher, inscrire **Pilotis** dans le bloc intérieur puis **Fond de l’étang** dans le bloc extérieur.
- **Solution 3, centrale suspendue**. Sous les fixations, inscrire **Plancher**. Entre les câbles et les rives, inscrire **Piliers**.

### Q3.2

#### Solution

Le rectangle du DT10 mesure 1,812 m de long. Sa largeur est la somme des deux cotes de 1,046 m et 0,758 m.

$$S=L_{\mathrm{rect}}(l_1+l_2)$$

$$\boxed{1{,}812(1{,}046+0{,}758)\,\mathrm{m^2}\simeq3{,}269\,\mathrm{m^2}}$$

On retranche les deux ouvertures de type $S_1$ et les quatre de type $S_2$ visibles sur le DT10.

$$S_m=S-2S_1-4S_2$$

$$\boxed{(3\,268\,848-2\times63\,248-4\times35\,140)\times10^{-6}\,\mathrm{m^2}\simeq3{,}002\,\mathrm{m^2}}$$

Pour les 34 000 panneaux, en gardant la valeur non arrondie par panneau, on obtient la surface de masque totale.

$$S_{mt}=NS_m$$

$$\boxed{S_{mt}\simeq102\,061\,\mathrm{m^2}}$$

Soit **environ 10,21 ha**.

### Q3.3

#### Solution

**Les panneaux et les flotteurs mettent une partie de l’eau à l’ombre.** La surface directement exposée au Soleil diminue, ce qui réduit l’apport de chaleur à l’eau sur la zone masquée. La couverture peut aussi réduire localement l’action du vent sur l’eau. Ces effets limitent l’évaporation.

### Q3.4

#### Solution

La surface d’appui est celle du rectangle extérieur diminuée du trou oblong. Celui-ci comprend un rectangle de dimensions $a$ et $d$ et deux demi-disques de diamètre $d$.

$$S_a=L\,l-ad-\frac{\pi d^2}{4}$$

$$\boxed{\left(1{,}890\times0{,}980-0{,}631\times0{,}315-\frac{\pi(0{,}315)^2}{4}\right)\mathrm{m^2}\simeq1{,}58\,\mathrm{m^2}}$$

### Q3.5

#### Solution

La poussée d’Archimède équilibre le poids de l’ensemble.

$$\rho gS_a h_i=mg$$

Avec l’aire imposée de $1{,}60\,\mathrm{m^2}$, on obtient après simplification par $g$ la hauteur immergée.

$$h_i=\frac{m}{\rho S_a}$$

$$\boxed{\frac{34{,}4}{1\,000\times1{,}60}\,\mathrm m=21{,}5\,\mathrm{mm}}$$

### Q3.6

#### Solution

**La structure flotte en surface.** Les 21,5 mm immergés sont inférieurs aux 150 mm d’épaisseur du flotteur. Il reste 128,5 mm de flotteur au-dessus de l’eau dans le modèle d’équilibre.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac ?

### Q4.1

#### Solution

Sur le DT11, à la ligne « La rafale maximale de vent » et dans la colonne « Année », le record de Palaminy est de **33,7 m/s**, soit environ 121 km/h. La fiche situe ce record en décembre 2011.

### Q4.2

#### Solution

On place 33,7 m/s sur l’axe des vitesses du DT12, on rejoint la courbe de l’îlot Sud puis on lit l’ordonnée. On obtient l’effort horizontal pour le vent de direction nord-ouest.

$$\boxed{F_v\simeq210\,\mathrm{kN}}$$

### Q4.3

#### Solution

Les valeurs tabulées qui encadrent le couple mesuré de 6 700 N·m sont 6 404 et 7 294 N·m. On retient **6 404 N·m**, le palier immédiatement inférieur, pour éviter de surestimer la capacité d’arrachement du pieu.

### Q4.4

#### Solution

À la ligne 6 404 N·m du DT13, la colonne « Capacité en tension » donne la résistance à l’arrachement en service.

$$\boxed{T_{A,\mathrm{L5K}}=47{,}3\,\mathrm{kN}}$$

### Q4.5

#### Solution

La capacité horizontale est la projection de la résistance à l’arrachement sur l’horizontale.

$$T_{H,\mathrm{L5K}}=T_{A,\mathrm{L5K}}\cos(12^\circ)$$

$$\boxed{47{,}3\cos(12^\circ)\,\mathrm{kN}\simeq46{,}3\,\mathrm{kN}}$$

On suppose que les pieux mobilisés dans la direction étudiée se partagent l’effort.

$$\frac{F_v}{T_{H,\mathrm{L5K}}}\simeq4{,}54$$

Quatre pieux reprendraient environ 185 kN et cinq environ 231 kN. **Il faut donc au minimum cinq pieux pour l’effort horizontal étudié sur l’îlot Sud.**

## Partie 5 — Comment structurer le réseau de communication ?

### Q5.1

#### Solution

Le DT7 identifie un **flux d’informations numériques de production** transmis par la centrale au logiciel distant de supervision SCADA.

### Q5.2

#### Solution

Le réseau local est 172.16.64.0/27. Dans ce sous-réseau, les adresses d’hôtes vont de 172.16.64.1 à 172.16.64.30. Les adresses finissant par .2, .6 et .30 sont déjà affectées sur le schéma. Une adresse possible pour la caméra 2 est **172.16.64.7/27**, si elle est disponible sur le LAN.

### Q5.3

#### Solution

Le schéma partiel montre **trois clients du LAN**. Il s’agit des deux caméras et de la station météo. Le serveur DNS et le routeur sont également raccordés.

- **LAN**. Le réseau Ethernet local relie les équipements sur le site de la centrale.
- **WAN**. Le réseau étendu donne accès à Internet et aux équipements distants. Le routeur relie le LAN à ce réseau.

## Partie spécifique — Énergies et environnement

Les parties A à D prennent les effectifs de la mise en situation spécifique. Pour le branchement étudié à partir de la Q B.3, l’énoncé impose 30 592 modules.

## Partie A — Quelle quantité d’énergie peut produire la centrale photovoltaïque flottante ?

### QA.1

#### Solution

Les 30 590 modules ont une puissance crête unitaire de 425 Wc.

$$P_c=NP_{\mathrm{module}}$$

$$\boxed{30\,590\times425\,\mathrm{Wc}=13\,000{,}75\,\mathrm{kWc}}$$

La puissance installée vaut **environ 13,0 MWc**.

### QA.2

#### Solution

Le total de la colonne terrestre du DRS1 donne $e_{\mathrm{terr}}=1\,334{,}4\,\mathrm{kWh/kWc}$ pour un an. On le multiplie par la puissance installée exprimée en kWc.

$$E_{\mathrm{terr}}=P_c e_{\mathrm{terr}}$$

$$\boxed{13\,000{,}75\times1\,334{,}4\,\mathrm{kWh}\simeq17{,}35\,\mathrm{GWh}}$$

### QA.3

#### Solution

Le DTS1 donne la loi de correction de puissance. Le DTS2 donne le coefficient de puissance $c=-0{,}27$ en pourcentage par degré Celsius. D’avril à novembre, la variation de température est $\Delta\theta=-2{,}5\,^\circ\mathrm C$. Le facteur de correction vaut alors

$$k=1+\frac{c}{100}\Delta\theta$$

$$1+\frac{-0{,}27}{100}(-2{,}5)=1{,}00675$$

À ensoleillement inchangé, on applique ce facteur à l’énergie mensuelle de la colonne flottante pour l’intervalle concerné. Les autres mois conservent leur valeur.

| Case du DRS1 à compléter | Sans refroidissement (kWh/kWc) | Avec refroidissement (kWh/kWc) |
|---|---:|---:|
| Avril | 122,7 | **123,5** |
| Mai | 131,6 | **132,5** |
| Juin | 137,8 | **138,7** |

### QA.4

#### Solution

On additionne les douze valeurs de la colonne avec refroidissement, arrondies au dixième comme dans le DRS1.

$$e_{\mathrm{ref}}=\sum_{\mathrm{mois}}e_{\mathrm{mois,ref}}$$

$$\boxed{e_{\mathrm{ref}}=1\,213{,}7\,\mathrm{kWh/kWc}}$$

La production annuelle correspondante pour la centrale entière s’obtient en multipliant par la puissance crête installée.

$$E_{\mathrm{ref}}=P_c e_{\mathrm{ref}}$$

$$\boxed{13\,000{,}75\times1\,213{,}7\,\mathrm{kWh}\simeq15{,}78\,\mathrm{GWh}}$$

### QA.5

#### Solution

La puissance crête étant la même dans les trois cas, les rapports se calculent directement avec les productions annuelles par kWc installé.

$$r=\frac{e_{\mathrm{flottant}}}{e_{\mathrm{terr}}}\times100\,\%$$

Pour le parc flottant sans refroidissement, on obtient

$$\boxed{\frac{1\,207{,}5}{1\,334{,}4}\times100\,\%\simeq90{,}49\,\%}$$

Avec le refroidissement, on obtient

$$\boxed{\frac{1\,213{,}7}{1\,334{,}4}\times100\,\%\simeq90{,}95\,\%}$$

### QA.6

#### Solution

On compare les deux productions flottantes, à puissance identique.

$$\Delta E=P_c(e_{\mathrm{ref}}-e_{\mathrm{sans}})$$

$$13\,000{,}75(1\,213{,}7-1\,207{,}5)\,\mathrm{kWh}\simeq80\,605\,\mathrm{kWh}$$

$$N_{\mathrm{foyers}}=\frac{\Delta E}{E_{\mathrm{foyer}}}$$

$$\frac{80\,605}{4\,679}\simeq17{,}2$$

Le supplément d’énergie représente **la consommation annuelle moyenne de 17 foyers entiers**.

### QA.7

#### Solution

L’installation flottante valorise un plan d’eau et préserve des surfaces cultivables. Le refroidissement améliore la production de la centrale flottante d’environ 81 MWh par an dans le modèle. **Avec l’inclinaison de 11° étudiée, la centrale flottante refroidie produit environ 91 % de l’énergie de la centrale au sol inclinée à 38°**, à puissance installée égale. Le refroidissement compense donc seulement une partie de l’écart entre les deux configurations.

## Partie B — Quel type d’onduleur et quelle association choisir pour raccorder la centrale au réseau de distribution ?

### QB.1

#### Solution

Le nombre de modules doit permettre d’atteindre au moins la puissance crête voulue.

$$N_{\min}=\left\lceil\frac{P_{c,\mathrm{cible}}}{P_{\mathrm{module}}}\right\rceil$$

$$\boxed{\left\lceil\frac{13\,000\,000}{425}\right\rceil=30\,589\ \text{panneaux}}$$

### QB.2

#### Solution

La tension d’un module au point de puissance maximale est de 70,0 V selon le DTS2. Dans une ligne, les modules sont en série et leurs tensions s’additionnent.

$$n_{\text{série}}=\frac{U_{\mathrm{ligne}}}{U_{\mathrm{mpp,module}}}$$

$$\boxed{\frac{560}{70{,}0}=8\ \text{panneaux}}$$

### QB.3

#### Solution

On utilise l’effectif de 30 592 panneaux imposé pour la suite du dimensionnement.

$$N_{\mathrm{lignes}}=\frac{N_{\mathrm{panneaux}}}{n_{\text{série}}}$$

$$\boxed{\frac{30\,592}{8}=3\,824\ \text{lignes}}$$

### QB.4

#### Solution

La mise en situation indique **sept postes de transformation**. Pour une répartition équilibrée, la puissance crête théorique par poste vaut

$$P_{c,\mathrm{poste}}=\frac{N_{\mathrm{panneaux}}P_{\mathrm{module}}}{N_{\mathrm{postes}}}$$

$$\boxed{\frac{30\,592\times425}{7}\,\mathrm{Wc}\simeq1{,}86\,\mathrm{MWc}}$$

En lignes entières, on répartit les 3 824 lignes en **cinq postes de 546 lignes et deux postes de 547 lignes**.

### QB.5

#### Solution

Dans le DTS3, le conteneur de 1 760 kWc est en dessous des quelque 1 857 kWc par poste. La configuration adaptée est le **SUNSYS Shelter SHELT 021 A FR de 2 200 kWc, équipé de 20 onduleurs**.

### QB.6

#### Solution

On répartit la puissance crête des panneaux d’un poste sur ses 20 onduleurs.

$$P_{c,\mathrm{par\ onduleur}}=\frac{P_{c,\mathrm{poste}}}{20}$$

La charge moyenne est d’environ 92,9 kWc par onduleur. Le DTS4 donne une puissance PV maximale d’entrée de 120 kW pour le **SUNSYS P100TL**, contre 80 kW pour le P66TL. Les **560 V** d’une ligne sont au-dessus du seuil de démarrage de 520 V et dans la plage de suivi du point de puissance maximale (MPPT) de **450 à 850 V**. Le P100TL délivre en sortie un courant alternatif triphasé à 50 Hz, avec une puissance nominale de 100 kW et une puissance maximale de 110 kW. Vingt appareils offrent ainsi une puissance AC maximale cumulée de 2,20 MW.

Une répartition équilibrée des 546 ou 547 lignes d’un poste entre ses 20 onduleurs donne 27 ou 28 lignes par appareil. L’onduleur le plus chargé reçoit donc une puissance crête de $28\times8\times425\,\mathrm{Wc}=95{,}2\,\mathrm{kWc}$, inférieure aux 120 kW admissibles en entrée du P100TL.

## Partie C — Quelle est l’influence des câbles sur le bon fonctionnement des onduleurs ?

### QC.1

#### Solution

Le DTS2 donne un courant au point de puissance maximale de 6,07 A par module, donc aussi de 6,07 A par ligne puisque ses modules sont en série. Les 16 lignes rejoignent la boîte de jonction en parallèle.

$$I=16I_{\mathrm{mpp,ligne}}$$

$$\boxed{16\times6{,}07\,\mathrm A=97{,}12\,\mathrm A}$$

### QC.2

#### Solution

Dans la colonne « À l’air libre » du DTS5 à 70 °C ambiants, le câble de 10 mm² admet 89 A et celui de 16 mm² admet 120 A. Pour 97,12 A, **la première section admissible est de 16 mm²**.

### QC.3

#### Solution

À 90 °C, un conducteur de 16 mm² a une résistance linéique de 1,587 Ω/km selon le DTS5. Pour un câble de longueur $L=0{,}050\,\mathrm{km}$, on obtient

$$R_{\text{câble}}=r_{90}L$$

$$1{,}587\times0{,}050\,\Omega=0{,}07935\,\Omega$$

La chute de tension d’un seul câble suit la loi d’Ohm.

$$\Delta U_{\text{câble}}=R_{\text{câble}}I$$

$$\boxed{\Delta U_{\text{câble}}\simeq7{,}71\,\mathrm V}$$

### QC.4

#### Solution

Le courant traverse les deux câbles de 50 m. Leurs chutes s’additionnent.

$$\Delta U_{\mathrm{ligne}}=2\Delta U_{\text{câble}}$$

$$\boxed{\Delta U_{\mathrm{ligne}}\simeq15{,}41\,\mathrm V}$$

On rapporte cette chute à la tension des lignes côté boîte de jonction.

$$p_{\mathrm{chute}}=\frac{\Delta U_{\mathrm{ligne}}}{U_{\mathrm{ligne}}}\times100\,\%$$

$$\boxed{\frac{15{,}41}{560}\times100\,\%\simeq2{,}75\,\%}$$

### QC.5

#### Solution

Sur l’abaque du DTS5, à environ 97 A pour la section de 16 mm², on lit environ 15 W/m par conducteur. La longueur totale des deux conducteurs est de 100 m.

$$P_J=p_{\text{linéique}}L_{\mathrm{tot}}$$

$$\boxed{15\times100\,\mathrm W=1{,}5\,\mathrm{kW}}$$

Le calcul par effet Joule à partir de la résistance linéique donne la même estimation.

$$P_J=2R_{\text{câble}}I^2$$

### QC.6

#### Solution

**La chute de 2,75 % respecte le maximum de 5 %.** La tension reçue à puissance maximale est diminuée de la chute de tension de la ligne.

$$U_{\mathrm{ond}}=U_{\mathrm{ligne}}-\Delta U_{\mathrm{ligne}}$$

L’onduleur reçoit environ 545 V, une valeur dans sa plage MPPT. La puissance dissipée par effet Joule dans la liaison réduit la puissance disponible à l’entrée de l’onduleur et donc la production injectable au réseau.

Cette vérification de tension ne suffit pas à valider le raccordement direct. D’après le DTS4, les 97,12 A des 16 lignes dépassent les 80 A admis par un seul suiveur MPPT. De plus, les bornes côté continu acceptent des câbles de 25 à 120 mm². Le câble de 16 mm² retenu sur le critère thermique ne peut donc pas y être raccordé directement.

## Partie D — Comment identifier un défaut de production ?

### QD.1

#### Solution

**Le 16 mars, la production mesurée passe sous la prévision pendant une partie importante de la journée.** Le passage des poussières sahariennes a pu atténuer le rayonnement reçu par les panneaux. Des dépôts sur leur surface ont aussi pu réduire la lumière atteignant les cellules.

### QD.2

#### Solution

**Le 18 mars, les courbes mesurée et prévisionnelle sont proches.** La fin de l’épisode de poussières a pu rendre l’atmosphère plus transparente. Un lessivage des éventuels dépôts par la pluie ou un nettoyage des panneaux expliquerait aussi le retour de la production vers la prévision.

### QD.3

#### Solution

**Le suivi de l’écart entre production prévue et mesurée permet de repérer rapidement une baisse anormale.** En confrontant l’écart aux données météorologiques et à l’état des équipements, l’exploitant peut chercher la cause et intervenir si nécessaire pour limiter les pertes de production.

## Bilan

Le projet respecte les exigences étudiées sur le recouvrement du lac et la garantie de puissance à 25 ans. La faible inclinaison est avantageuse lorsque l’espace entre rangées limite le nombre de modules installables. Dans les conditions des calculs, les flotteurs restent partiellement émergés et cinq pieux reprennent l’effort de vent retenu pour l’îlot Sud. La partie spécifique quantifie le gain du refroidissement et vérifie que les pertes de la liaison DC restent compatibles avec la limite de chute de tension.
