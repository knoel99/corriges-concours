# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - ITEC - Plateau technique COMEX - Antilles Guyane 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/794439e3651e73766d65481622baa08cc5675200#diff-4aed4ac6e4f907a081ac67a51519aab160fbe76cc440296f5d8634f3179788c2) |

## Présentation du sujet

L’épreuve de 3 h 30 porte sur le plateau technique d’essais et d’entraînement de la COMEX. La partie commune (14 points, 2 h 30 indicatives) étudie les petits bassins, une caméra rapide, le pont roulant et les radiers. La partie spécifique ITEC (6 points, 1 h indicative) porte sur les hublots d’un caisson hyperbare et les rampes d’accès du chariot brancard. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune — Plateau technique d’essais et d’entraînement de la Compagnie Maritime d’Expertises (COMEX)

## Partie 1 — Quelle est la meilleure solution pour valoriser l’eau des petits bassins ?

### Q1.1

#### Solution

Le DT1 donne une longueur $L$ de 8 m et une largeur $\ell$ de 4 m. La hauteur d’eau $h$ est de 3,75 m.

$$V=L\ell h$$

$$V=(8\times4\times3{,}75)\ \mathrm{m^3}$$

$$\boxed{V=120\ \mathrm{m^3}}$$

### Q1.2

#### Solution

Pour un remplissage, le coût $C$ se calcule avec le prix volumique $p_{\text{eau}}$.

$$C=Vp_{\text{eau}}$$

$$C=(120\times4{,}43)\ \text{euros}$$

Le volume de $120\ \mathrm{m^3}$ correspond à $120\,000\ \mathrm{L}$. Avec $a=0{,}13\ \mathrm{g\cdot L^{-1}}$, la masse de dioxyde de carbone émise vaut

$$m_{\mathrm{CO_2}}=aV_{\text{en litres}}$$

$$m_{\mathrm{CO_2}}=\frac{0{,}13\times120\,000}{1\,000}\ \mathrm{kg}$$

**Un remplissage coûte 531,60 € et émet 15,6 kg de CO₂.** À raison de deux remplissages par an, le coût annuel d’un bassin est de **1 063,20 €** et ses émissions sont de **31,2 kg de CO₂**.

### Q1.3

#### Solution

En appliquant les plages du DT3 aux températures du DT2, on complète la colonne du DR1 comme suit.

| Nombre de cycles par jour | Mois |
| ---: | --- |
| **1** | Janvier, février, mars |
| **2** | Avril, mai, juin, octobre, novembre, décembre |
| **3** | Juillet, août, septembre |

### Q1.4

#### Solution

La puissance de la pompe indiquée dans le DT1 est **1,5 kW**. Avec $n_m$ cycles par jour au mois $m$, la pompe fonctionne pendant $n_m\,t_{\text{cycle}}\,N_{\text{jours}}$ sur le mois.

$$E_m=P\,n_m\,t_{\text{cycle}}\,N_{\text{jours}}$$

$$E_m=1{,}5\times n_m\times4\times30\ \mathrm{kW\cdot h}$$

| Énergie mensuelle (kWh) | Mois |
| ---: | --- |
| **180** | Janvier, février, mars |
| **360** | Avril, mai, juin, octobre, novembre, décembre |
| **540** | Juillet, août, septembre |

### Q1.5

#### Solution

L’énoncé donne 2 160 kWh pour six mois. Les mois à ajouter sont mars, mai, juin, août, octobre et décembre.

$$E_{\text{autres mois}}=(180+360+360+540+360+360)\ \mathrm{kW\cdot h}$$

$$E_{\text{an}}=E_{\text{mois donnés}}+E_{\text{autres mois}}$$

$$\boxed{E_{\text{an}}=4\,320\ \mathrm{kW\cdot h}}$$

### Q1.6

#### Solution

Avec les $4\,500\ \mathrm{kW\cdot h}$ imposés pour le calcul du coût et un tarif de 0,20 € par kWh, le coût d’électricité est

$$C_{\text{pompe}}=E_{\text{annuelle retenue}}\,p_{\mathrm{kWh}}$$

$$\boxed{C_{\text{pompe}}=900\ \text{euros}}$$

En ajoutant les produits de traitement à 750 € par an, on obtient

$$C_{\text{traitement}}=C_{\text{pompe}}+C_{\text{produits}}$$

$$\boxed{C_{\text{traitement}}=1\,650\ \text{euros par an et par bassin}}$$

### Q1.7

#### Solution

Pour chaque mois du DR1, la masse $m_m$ émise en grammes est le produit de son énergie consommée $E_m$ par le facteur d’émission $a_m$ du DT4.

$$m_m=E_m a_m$$

| Mois | Cycles par jour | Énergie (kWh) | Facteur (g de CO₂/kWh) | Émissions (g de CO₂) |
| --- | ---: | ---: | ---: | ---: |
| Janvier | 1 | 180 | 14 | 2 520 |
| Février | 1 | 180 | 12 | 2 160 |
| Mars | 1 | 180 | 11 | 1 980 |
| Avril | 2 | 360 | 9 | 3 240 |
| Mai | 2 | 360 | 7 | 2 520 |
| Juin | 2 | 360 | 11 | **3 960** |
| Juillet | 3 | 540 | 13 | 7 020 |
| Août | 3 | 540 | 16 | 8 640 |
| Septembre | 3 | 540 | 12 | 6 480 |
| Octobre | 2 | 360 | 12 | **4 320** |
| Novembre | 2 | 360 | 16 | 5 760 |
| Décembre | 2 | 360 | 13 | 4 680 |

La somme des valeurs mensuelles est de 53 280 g de CO₂, soit **53,28 kg de CO₂ par an et par bassin**.

### Q1.8

#### Solution

| Solution | Coût annuel par bassin | Émissions annuelles par bassin |
| --- | ---: | ---: |
| Renouvellement et réemploi de l’eau | 1 063,20 € | 31,2 kg de CO₂ |
| Recirculation et traitement | 1 650 € | 53,28 kg de CO₂ |

**Le renouvellement après chaque essai est plus économique et émet moins de CO₂ dans le bilan demandé.** Il mobilise 240 m³ d’eau du robinet par an et par bassin. Le DT1 prévoit le réemploi de l’eau vidangée dans une citerne destinée à la lutte contre les incendies.

## Partie 2 — La caméra mise à disposition est-elle adaptée pour réaliser des séquences vidéo à haute vitesse ?

### Q2.1

#### Solution

Pour les trois couleurs, chaque pixel est codé sur $b=3\times12$ bits, soit 36 bits. Pour une image de $H$ pixels par $V$ pixels et une cadence de $f$ images par seconde, on obtient

$$D=H\,V\,b\,f$$

Le DR2 complété est le suivant.

| Résolution | Pixels par image | Images par seconde | Bits par pixel | Débit (bit/s) |
| --- | ---: | ---: | ---: | ---: |
| $2560\times1600$ | 4 096 000 | 800 | 36 | **117 964 800 000** |
| $1920\times1080$ | 2 073 600 | 1 540 | 36 | 114 960 384 000 |
| $1280\times720$ | 921 600 | 3 270 | 36 | **108 490 752 000** |
| $640\times480$ | 307 200 | 8 430 | 36 | 93 229 056 000 |

### Q2.2

#### Solution

Le maximum correspond au mode **2 560 × 1 600 à 800 images par seconde**. En divisant le débit en bit/s par $10^9$, on obtient

$$\boxed{D_{\max}\simeq118\ \mathrm{Gbit\cdot s^{-1}}}$$

### Q2.3

#### Solution

La taille brute $T_{\text{brut}}$ s’obtient en multipliant le débit retenu $D$ par la durée $\Delta t$.

$$T_{\text{brut}}=D\Delta t$$

$$\boxed{T_{\text{brut}}=885\ \mathrm{Gbit}}$$

Un octet contenant 8 bits, la division par 8 donne

$$\boxed{T_{\text{brut}}=110{,}625\ \mathrm{Go}}$$

### Q2.4

#### Solution

Le DT5 indique une capacité maximale de 72 Go. En notant $r_{\min}$ la diminution relative de taille exigée et $T_{\text{RAM}}$ la capacité de la mémoire,

$$r_{\min}=\frac{T_{\text{brut}}-T_{\text{RAM}}}{T_{\text{brut}}}$$

$$\boxed{r_{\min}\simeq34{,}9\,\%}$$

La fraction maximale de la taille brute que l’on peut conserver vaut $72/110{,}625$, soit environ **65,1 %**. Le facteur minimal de compression (taille brute divisée par la taille comprimée) vaut $110{,}625/72$, soit environ **1,54**.

### Q2.5

#### Solution

Le DT5 confirme le mode couleur 2 560 × 1 600 à 800 images par seconde, avec 12 bits par couleur. Pour 7,5 s, la diminution de taille nécessaire est d’environ 35 %, sous le plafond de 60 % donné par le DT1 avec cette convention. Le DT5 annonce cette durée à la résolution maximale avec la RAM maximale. **La Phantom VEO-E 340L est adaptée à l’enregistrement demandé avec une compression suffisante.**

## Partie 3 — Le pont roulant respecte-t-il la norme NF EN 15011 ?

### Q3.1

#### Solution

Le DT1 demande au pont roulant d’avoir une **capacité nominale de 5 tonnes** et de **permettre le levage et le déplacement de l’équipement spécifique de 4 800 kg**. La mise en conformité doit prendre en compte les prescriptions de résistance et de stabilité de la norme citée dans le sujet.

### Q3.2

#### Solution

La capacité nominale de 5 tonnes vaut 5 000 kg. En comptant la charge utile et les élingues, la masse suspendue est

$$m_{\text{suspendue}}=m_{\text{charge utile}}+m_{\text{élingues}}$$

$$m_{\text{suspendue}}=4\,820\ \mathrm{kg}$$

**La masse est compatible avec la capacité nominale**, avec une marge de 180 kg avant prise en compte du crochet et du câble.

### Q3.3

#### Solution

La masse du câble est le produit de sa masse linéique $\lambda$ par sa longueur $L_c$.

$$m_{\text{câble}}=\lambda L_c$$

$$\boxed{m_{\text{câble}}=16\ \mathrm{kg}}$$

Cette valeur correspond à $0{,}8\ \mathrm{kg\cdot m^{-1}}$ sur 20 m.

### Q3.4

#### Solution

Dans le DT6, la première charge maximale d’utilisation au moins égale à 4 800 kg vaut 5 300 kg. Le crochet compatible de plus petite CMU porte la **désignation 13-8**. Sa masse est **4,8 kg**.

### Q3.5

#### Solution

La condition sur la masse d’essai est

$$C_{\mathrm{ES}}>1{,}25m_{\mathrm N}+m_{\text{crochet}}+m_{\text{câble}}$$

Le seuil correspondant est

$$m_{\text{seuil}}=(1{,}25\times5\,000+4{,}8+16)\ \mathrm{kg}$$

$$\boxed{C_{\mathrm{ES}}>6\,270{,}8\ \mathrm{kg}}$$

La masse d’essai de **6 300 kg** fixée pour la suite satisfait cette condition.

### Q3.6

#### Solution

Le rail supporte la masse d’essai et celle du chariot.

$$C_{\mathrm T}=m_{\text{chariot}}+C_{\mathrm{ES}}$$

$$\boxed{C_{\mathrm T}=6\,450\ \mathrm{kg}}$$

Son poids a pour intensité

$$P_{\mathrm T}=C_{\mathrm T}g$$

$$\boxed{P_{\mathrm T}=63\,274{,}5\ \mathrm N}$$

### Q3.7

#### Solution

Le rail est assimilé à une poutre horizontale sur appuis (DT7). L’effort ponctuel de 200 kN est vertical, donc transversal à la poutre. La déformée du DT8 se courbe entre les appuis. **La sollicitation principale est la flexion.**

### Q3.8

#### Solution

La borne supérieure de l’échelle des déplacements de la simulation de la portée 4 (DT8) indique $5{,}966\times10^0\ \mathrm{mm}$.

$$\boxed{f_4=5{,}966\ \mathrm{mm}}$$

### Q3.9

#### Solution

Pour le rapport $I_{\mathrm s}=L/f$, on utilise les déplacements imposés de 5 mm et 6 mm. Les longueurs des portées 1 et 4 lues dans le DT7 sont respectivement de 6 496 mm et 6 275 mm.

$$I_{\mathrm{s1}}=\frac{6\,496}{5}$$

$$I_{\mathrm{s4}}=\frac{6\,275}{6}$$

On trouve **1 299,2 pour la portée 1 et 1 045,8 pour la portée 4**. Les deux indices dépassent la borne supérieure de la plage recommandée $750<I_{\mathrm s}<1\,000$. Leur faible flèche favorise le positionnement précis de la charge. Au regard du critère de l’étude, **le rail est surdimensionné sur les deux portées**.

## Partie 4 — Quelle épaisseur de radier faut-il choisir pour assurer la stabilité structurelle des petits bassins ?

### Q4.1

#### Solution

La masse d’eau de 158 tonnes vaut 158 000 kg. Le poids de cette eau est

$$P_{\text{eau}}=m_{\text{eau}}g$$

$$P_{\text{eau}}=(158\,000\times9{,}81)\ \mathrm N$$

$$\boxed{P_{\text{eau}}\simeq1\,550\ \mathrm{kN}}$$

### Q4.2

#### Solution

La pression moyenne s’obtient en rapportant la charge normale $N$ à la surface $S$.

$$p=\frac{N}{S}$$

$$\boxed{p=38{,}75\ \mathrm{kPa}}$$

Le quotient $1\,550/40$ s’exprime en $\mathrm{kN\cdot m^{-2}}$, unité équivalente au kPa.

### Q4.3

#### Solution

La pression de $38{,}75\ \mathrm{kN\cdot m^{-2}}$ appartient à la tranche $35<p\leq60$ en $\mathrm{kN\cdot m^{-2}}$. Dans le DT9, à la ligne « Rocailleux » et dans cette colonne, l’épaisseur requise est de **45 cm de béton armé**.

### Q4.4

#### Solution

Le DT1 indique 47 cm d’épaisseur. Cette valeur dépasse les 45 cm requis. **Le radier de 47 cm assure la stabilité des deux petits bassins identiques selon le critère du DT9 et les hypothèses de charge de l’étude.**

## Partie spécifique — Caisson thérapeutique hyperbare

## Partie A — Les hublots du caisson résistent-ils à la pression lors de la phase d’essais ?

### QA.1

#### Solution

Le tableau du DTS1 permet d’exprimer la pression maximale admissible en fonction de la pression de service maximale.

$$P_{\mathrm{MA}}=\frac{P_{\mathrm S}}{0{,}91}$$

$$\boxed{P_{\mathrm{MA}}\simeq6{,}59\ \mathrm{bar}}$$

La pression d’essai s’en déduit en conservant la valeur non arrondie du quotient précédent.

$$P_{\mathrm N}=1{,}43P_{\mathrm{MA}}$$

$$\boxed{P_{\mathrm N}\simeq9{,}43\ \mathrm{bar}}$$

### QA.2

#### Solution

D’après le paragraphe 4.2.12 du DTS1, **le verre est interdit**. **L’acrylique (PMMA) conforme aux spécifications ASME PVHO** est un matériau approprié pour la vitre.

### QA.3

#### Solution

La corde torique est comprimée entre la vitre et le cerclage. Elle obture le jeu à leur interface et **assure l’étanchéité à l’air du hublot**, ce qui permet de maintenir la pression du caisson.

### QA.4

#### Solution

Pour une vitre en disque plat, le DTS2 donne un rapport minimal $t/D_0$ de **0,08**.

$$\frac{t}{D_0}=\frac{34}{250}$$

$$\boxed{\frac{t}{D_0}=0{,}136}$$

Le rapport dépasse 0,08. L’épaisseur de 34 mm dépasse aussi le minimum de 12,5 mm indiqué dans le DTS2. **La géométrie respecte les deux seuils d’épaisseur du disque plat.**

### QA.5

#### Solution

$$\frac{D_0}{D_f}=\frac{250}{200}$$

$$\boxed{\frac{D_0}{D_f}=1{,}25}$$

La condition de l’abaque du DTS3 est $D_0/D_f\geq1{,}25$. **La valeur à la borne autorise son utilisation.**

### QA.6

#### Solution

$$\frac{t}{D_f}=\frac{34}{200}$$

$$\boxed{\frac{t}{D_f}=0{,}17}$$

On projette cette abscisse sur la courbe du DTS3, puis on lit l’ordonnée sur l’échelle en MPa. La pression critique lue est **d’environ 5,9 MPa**. L’énoncé fixe 5,8 MPa pour les calculs suivants.

### QA.7

#### Solution

Avec la donnée de calcul $\mathrm{STCP}=5{,}8\ \mathrm{MPa}$ et le coefficient $\mathrm{CF}=6$, la pression de dimensionnement vaut

$$P=\frac{\mathrm{STCP}}{\mathrm{CF}}$$

$$\boxed{P\simeq0{,}967\ \mathrm{MPa}}$$

Comme 1 bar correspond à 0,1 MPa, on obtient **9,67 bar**, valeur supérieure à la pression d’essai de **9,5 bar** retenue par le sujet. **Les dimensions des hublots satisfont le critère de tenue à la pression d’essai.**

## Partie B — Les deux rampes facilitant l’entrée du chariot brancard dans le caisson résistent-elles aux sollicitations ?

### QB.1

#### Solution

La masse du chariot brancard à vide est **45 kg** (DTS4).

$$P_{\text{chariot}}=m_{\text{chariot}}g$$

$$\boxed{P_{\text{chariot}}=441{,}45\ \mathrm N}$$

### QB.2

#### Solution

La capacité de chargement est **250 kg** (DTS4).

$$P_{\text{chargement}}=m_{\text{chargement}}g$$

$$\boxed{P_{\text{chargement}}=2\,452{,}5\ \mathrm N}$$

Les deux poids s’ajoutent.

$$P_{\text{total}}=(m_{\text{chariot}}+m_{\text{chargement}})g$$

$$\boxed{P_{\text{total}}=2\,893{,}95\ \mathrm N}$$

Cette valeur s’arrondit à environ 2 900 N.

### QB.3

#### Solution

Dans le repère du DRS1, la réaction des deux rampes a pour composantes

$$\vec L_{\text{rampes}\to\text{chariot}}=\begin{pmatrix}-130\\225\\0\end{pmatrix}\ \mathrm N$$

$$L_{\text{rampes}\to\text{chariot}}=\sqrt{L_x^2+L_y^2}$$

$$\boxed{L_{\text{rampes}\to\text{chariot}}\simeq260\ \mathrm N}$$

À l’échelle de 50 N par cm, la flèche part de **$L$** et mesure **5,20 cm**. Son extrémité est décalée de **2,60 cm dans le sens $-x$** et de **4,50 cm dans le sens $+y$**. Sur le DRS1 en orientation portrait, elle suit la droite d’action indiquée et pointe en bas à gauche.

### QB.4

#### Solution

D’après le principe des actions réciproques,

$$\vec L_{\text{chariot}\to\text{rampes}}=-\vec L_{\text{rampes}\to\text{chariot}}$$

L’intensité de l’action du chariot sur les deux rampes est donc **260 N**. En supposant une répartition symétrique entre les deux rampes, une rampe supporte la moitié de cette action.

$$\boxed{L_{\text{chariot}\to\text{1 rampe}}\simeq130\ \mathrm N}$$

### QB.5

#### Solution

La propriété attendue est **la résistance à la corrosion en milieu marin**, en particulier au contact de l’humidité et des sels.

### QB.6

#### Solution

Le DTS5 représente **la limite élastique** en abscisse, en MPa, et **l’empreinte CO₂ associée au recyclage** en ordonnée, en kg de CO₂ par kg de matériau. La zone de l’acier inoxydable est plus basse et globalement plus à droite que celle des alliages d’aluminium. **L’acier inoxydable** offre, sur ce graphique, une empreinte plus faible pour le recyclage et des limites élastiques globalement plus élevées.

### QB.7

#### Solution

Le maximum de l’échelle des contraintes de von Mises du DTS6 est $5{,}723\times10^7\ \mathrm{N\cdot m^{-2}}$. Comme 1 MPa vaut $10^6\ \mathrm{Pa}$, on trouve

$$\boxed{\sigma_{\max}=57{,}23\ \mathrm{MPa}}$$

### QB.8

#### Solution

Le DTS6 indique une limite élastique de $5{,}800\times10^8\ \mathrm{N\cdot m^{-2}}$, soit **580 MPa**. Le coefficient de sécurité vaut

$$s=\frac{R_{\mathrm e}}{\sigma_{\max}}$$

$$\boxed{s\simeq10{,}1}$$

Il dépasse le minimum exigé de 2. **Le critère de résistance mécanique est satisfait pour la sollicitation simulée.**

### QB.9

#### Solution

Parmi les deux familles comparées dans le DTS5, seul l’acier inoxydable présente une plage de limites élastiques qui inclut les 580 MPa du DTS6. Le coefficient de sécurité de la rampe simulée dépasse 2. **L’acier inoxydable convient aux rampes à condition de choisir une nuance résistante à la corrosion en milieu marin.**

## Bilan

Le renouvellement de l’eau avec réemploi est le choix le moins coûteux et le moins émetteur de CO₂ dans le bilan proposé. La caméra peut assurer l’enregistrement demandé avec compression. Les deux portées étudiées sont plus rigides que prévu et les radiers de 47 cm dépassent le minimum requis. Pour le caisson hyperbare, les critères étudiés de tenue à la pression des hublots et de résistance des rampes en acier inoxydable sont satisfaits.
