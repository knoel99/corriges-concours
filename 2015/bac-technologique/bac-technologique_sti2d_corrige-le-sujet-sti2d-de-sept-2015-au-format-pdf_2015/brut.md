# Bac technologique STI2D — Corrigé — Le sujet STI2D de Sept 2015 au format Pdf 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2015/bac-technologique/bac-technologique_sti2d_corrige-le-sujet-sti2d-de-sept-2015-au-format-pdf_2015/brut.md) |

## Présentation du sujet

L’épreuve d’enseignements technologiques transversaux de la session 2015 dure quatre heures, avec calculatrice autorisée. Elle porte sur une maison près de Lyon et comprend deux parties indépendantes. La première étudie l’éclairage naturel du séjour par deux conduits de lumière. La seconde évalue un chauffe-eau solaire individuel (CESI) à appoint électrique, de son bilan énergétique à la régulation du circulateur.

## Partie 1 — Le conduit de lumière

### Q1.1

#### Solution

Dans le séjour, la figure 1 du DT1 indique des facteurs de lumière du jour (FLJ) d’environ 0,1 à 0,7 % dans des zones éloignées de la fenêtre. La légende les classe comme **insuffisants** sous 0,5 % et **faibles** entre 0,5 et 1 %. La petite fenêtre éclaire surtout ses abords et le séjour ne dispose d’aucune ouverture sur sa façade sud côté rue. **Une partie du séjour reçoit donc trop peu de lumière naturelle pour offrir un bon confort visuel.**

### Q1.2

#### Solution

En toiture, le **collecteur** capte la lumière du jour par une coupole. L’anneau de préassemblage permet le montage et la jupe assure l’étanchéité de la traversée. Le **convoyeur**, un tube à paroi réfléchissante, transmet la lumière vers le séjour par réflexions successives. Le **diffuseur**, placé au plafond, répartit le flux dans la pièce.

### Q1.3

#### Solution

Un lux correspond à un lumen reçu par mètre carré. L’éclairement de 35 000 lx correspond donc à **35 000 lm par mètre carré**, soit 35 000 lm reçus sur une surface de 1 m² uniformément éclairée. Dans l’hypothèse où tout le flux des tubes atteint ce mètre carré, leur nombre $N$ doit satisfaire

$$N \ge \frac{35\,000}{3\,400}$$

Le quotient vaut environ 10,29. Il faut donc **11 tubes fluorescents pour 1 m²** dans cette comparaison idéale.

### Q1.4

#### Solution

Pour un diamètre $d$ de 0,375 m, la section est

$$S=\frac{\pi d^2}{4}$$

Sa valeur est d’environ 0,11045 m². Le DT3 donne 81 % pour le collecteur, 91 % pour le diffuseur rond et 98 % pour un convoyeur de 0,60 à 1,20 m (les trois lignes correspondantes du DT3 donnent 98 % pour 375 mm). Le flux transmis vaut

$$F_t=E_{\mathrm{ext}}\,S\,T_1\,T_2\,\eta$$

$$F_t=35\,000\times \frac{\pi(0{,}375)^2}{4}\times0{,}81\times0{,}91\times0{,}98\ \mathrm{lm}$$

$$\boxed{F_t\approx2\,792\ \mathrm{lm}}$$

Cette valeur correspond à **un conduit**.

### Q1.5

#### Solution

La figure 2 du DT1 montre que la zone du séjour qui était la plus sombre atteint désormais environ **3 à 7 % de FLJ** au voisinage des conduits. Elle passe ainsi des classes « insuffisant » ou « faible » aux classes « très bon » ou « excellent » près des apports. Des secteurs restent vers 1 à 2 %. **Les deux conduits corrigent le déficit principal du séjour.**

### Q1.6

#### Solution

À durée d’occupation identique de 2 695 h, les bilans annuels DT4 et DT5 donnent les évolutions suivantes.

| Indicateur annuel | Sans conduits | Avec deux conduits |
|---|---:|---:|
| Durée d’éclairage artificiel | 1 949 h | 1 262 h |
| Autonomie lumineuse affichée | 27 % | 53 % |
| Durée de confort | 1 133 h | 1 556 h |
| Consommation d’éclairage | 51 kWh | 34 kWh |

$$\Delta E = (51-34)\ \mathrm{kWh}$$

**L’économie annuelle est de 17 kWh**, soit environ un tiers de la consommation d’éclairage initiale. La durée d’éclairage artificiel baisse de 687 h et la durée de confort augmente de 423 h. Les cases mensuelles de consommation des DT4 et DT5 totalisent 45 et 27 kWh, et non 51 et 34 kWh comme les cases annuelles : l’économie de 17 kWh retient ces dernières, la somme mensuelle donnerait 18 kWh. La lumière est captée en toiture, ce qui préserve l’absence d’ouverture côté rue dans le séjour.

## Partie 2 — Le chauffe-eau solaire individuel (CESI)

### Q2.1

#### Solution

Les cinq blocs à compléter sur le DR1 sont les suivants.

| Exigence du DR1 | Composant |
|---|---|
| Chauffer un fluide caloporteur | Capteur solaire thermique |
| Assurer la circulation de l’énergie | Pompe de circulation |
| Stocker l’eau froide et l’eau chaude | Ballon de stockage |
| Restituer l’énergie solaire | Échangeur solaire |
| Pallier l’insuffisance d’ensoleillement | Résistance électrique d’appoint |

### Q2.2

#### Solution

Sur le DR2, le **capteur** est le panneau incliné à gauche. La **pompe** est sur la conduite de retour du circuit solaire, dans le groupe de transfert. Le **ballon** est la cuve à droite. Il contient la **résistance d’appoint**, figurée horizontalement, et l’**échangeur**, figuré par le serpentin inférieur.

| Couleur | Chemin à repasser sur le DR2 |
|---|---|
| Vert | Boucle fermée du caloporteur, du capteur au serpentin inférieur et retour au capteur par la pompe. |
| Rouge | Sortie d’eau chaude en haut du ballon jusqu’à l’entrée chaude du mitigeur thermostatique. |
| Bleu | Arrivée du réseau d’eau froide vers le bas du ballon par le groupe de sécurité, avec la dérivation vers l’entrée froide du mitigeur. |

### Q2.3

#### Solution

Le **capteur solaire thermique** absorbe le rayonnement solaire et transmet de la chaleur au fluide caloporteur. L’**échangeur solaire** transfère, à travers la paroi du serpentin, la chaleur du caloporteur à l’eau sanitaire du ballon.

### Q2.4

#### Solution

Le DT6 donne une irradiation d’environ 3,9 kWh par mètre carré et par jour à Lyon. L’inclinaison de 45° donne $f_i\approx0{,}99$ et le relèvement indiqué sur le plan, d’environ 60° par rapport au sud, conduit à $f_o\approx0{,}78$. On applique aussi $f_c=0{,}90$.

$$E_s=\frac{1}{2} E f_i f_o f_c$$

$$E_s=\frac{1}{2}\times3{,}9\times0{,}99\times0{,}78\times0{,}90\ \mathrm{kWh\,m^{-2}\,j^{-1}}$$

$$\boxed{E_s\approx1{,}36\ \mathrm{kWh\,m^{-2}\,j^{-1}}}$$

La surface d’entrée est de 2,00 m² par capteur. L’énergie utile journalière des deux capteurs, obtenue avec la valeur non arrondie de $E_s$, est

$$E_{\mathrm{inst}}=E_s\,S_{\mathrm{tot}}$$

$$\boxed{E_{\mathrm{inst}}\approx5{,}42\ \mathrm{kWh\,j^{-1}}}$$

La puissance moyenne sur 24 h est d’environ **226 W**, obtenue en divisant 5,42 kWh par 24 h. Les données fournissent un bilan journalier.

### Q2.5

#### Solution

L’alignement des capteurs sur le bâtiment favorise leur intégration architecturale, avec un facteur d’orientation d’environ 0,78. Le DT6 indique un maximum pour des capteurs **orientés plein sud et inclinés d’environ 40°**, avec $f_o$ et $f_i$ tous deux égaux à 1. Le gain d’orientation est ici le plus important, puisque le facteur d’inclinaison est déjà proche de 1. Une plus grande surface de capteurs augmenterait l’énergie récupérable, avec un risque accru d’excédent et de surchauffe en été.

### Q2.6

#### Solution

Un volume de 140 L d’eau correspond à 0,140 m³, soit une masse de 140 kg. L’écart entre 15 °C et 60 °C vaut 45 K. L’énergie à fournir chaque jour est

$$Q=mc\,\Delta T$$

$$Q=140\times4\,185\times45\ \mathrm{J}$$

$$Q=26\,365\,500\ \mathrm{J}$$

Avec 3 600 000 J par kWh, on obtient

$$\boxed{Q\approx7{,}32\ \mathrm{kWh\,j^{-1}}}$$

À consommation constante, en conservant les chiffres avant arrondi, il faut **219,71 kWh pour 30 jours**.

### Q2.7

#### Solution

Pour chaque mois, on note $B$ le besoin et $S$ l’énergie solaire fournie. La part solaire réellement utilisée s’arrête au besoin du mois.

$$S_{\mathrm{utile}}=\min(S,B)$$

$$\mathrm{TCS}=\frac{S_{\mathrm{utile}}}{B}\times100\ \%$$

$$E_{\mathrm{appoint}}=B-S_{\mathrm{utile}}$$

| Période | Besoin (kWh) | Solaire fourni (kWh) | TCS (%) | Appoint (kWh) |
|---|---:|---:|---:|---:|
| Janvier | 267 | 75 | 28,1 | 192 |
| Février | 239 | 123 | 51,5 | 116 |
| Mars | 254 | 198 | 78,0 | 56 |
| Avril | 238 | 240 | 100 | 0 |
| Mai | 236 | 272 | 100 | 0 |
| Juin | 219 | 284 | 100 | 0 |
| Juillet | 223 | 326 | 100 | 0 |
| Août | 111 | 288 | 100 | 0 |
| Septembre | 224 | 234 | 100 | 0 |
| Octobre | 242 | 165 | 68,2 | 77 |
| Novembre | 247 | 80 | 32,4 | 167 |
| Décembre | 264 | 48 | 18,2 | 216 |
| **Année** | **2 764** | **2 333** | **70,2** | **824** |

Les besoins sont **entièrement couverts d’avril à septembre**. L’énergie solaire valorisée sur l’année vaut 1 940 kWh, ce qui couvre **70,2 % du besoin annuel**. Les 73 % affichés sur le DR3 correspondent à la moyenne des taux mensuels. Le besoin moyen du DR3 est d’environ 230 kWh par mois, proche de l’estimation de 220 kWh obtenue en Q2.6.

### Q2.8

#### Solution

Le DT7 donne un coût d’énergie annuel de 107,12 € pour l’appoint électrique. Pour $x$ années de fonctionnement, le coût cumulé en euros est

$$C_{\mathrm{CESI}}(x)=2\,500+107{,}12x$$

Sur l’axe du DR3, 2012 correspond à la première année comptabilisée. Placer les points ci-dessous, puis tracer la droite qui les relie.

| Année | Nombre d’années comptabilisées | Coût cumulé (€) |
|---|---:|---:|
| 2012 | 1 | 2 607,12 |
| 2032 | 21 | 4 749,52 |

Le coût du chauffe-eau électrique classique est donné par

$$C_{\text{élec}}(x)=950+359{,}32x$$

Le surcoût initial de 1 550 € est compensé par une économie annuelle de 252,20 €, soit au bout d’environ **6,15 ans**. Sur le DR3, le CESI à appoint électrique devient moins coûteux vers **2018** que le chauffe-eau électrique classique et vers **2027** que le chauffe-eau au gaz. La droite du CESI à appoint gaz a une pente plus faible, de 57,68 €/an. Elle passe sous celle du CESI électrique vers **2021–2022**, selon la lecture du graphique.

### Q2.9

#### Solution

Sur les deux graphiques du DT8, les barres correspondant à l’**utilisation** dominent celles de la fabrication et de la fin de vie. L’utilisation est donc la phase la plus impactante, à la fois pour les émissions de CO₂ équivalent et pour la consommation d’énergie primaire non renouvelable sur le cycle de vie de 20 ans étudié.

### Q2.10

#### Solution

Le solaire réduit la dépense annuelle d’énergie et permet au CESI électrique de devenir moins coûteux que le chauffe-eau électrique à partir de 2018 et que le chauffe-eau gaz à partir de 2027, dans le scénario du DT7. L’investissement initial est plus élevé, un appoint reste nécessaire une partie de l’année et le CESI à appoint gaz devient moins coûteux à long terme.

Dans la comparaison du DT8, le CESI électrique présente **les plus faibles émissions de CO₂ équivalent**. En consommation d’énergie primaire non renouvelable, il se classe **troisième sur quatre**, devant le chauffe-eau électrique classique, derrière les deux solutions au gaz.

### Q2.11

#### Solution

Les deux paramètres manquants du bloc « isolation » sont **l’épaisseur**, de **31 mm**, et **la conductivité thermique** du polyuréthane, de **0,030 W·m⁻¹·K⁻¹**, d’après le DT9.

### Q2.12

#### Solution

Le rayon extérieur $R$ vaut 0,300 m. Le rayon intérieur $r$ est obtenu en retranchant 0,031 m, soit 0,269 m. La couronne latérale est comptée sur la hauteur $H$ de 1,20 m, puis on ajoute les deux disques d’extrémité d’épaisseur $e$.

$$V_{\mathrm{isolant}}=\pi H(R^2-r^2)+2\pi R^2 e$$

$$m_{\mathrm{isolant}}=\rho_{\mathrm{isolant}}\,V_{\mathrm{isolant}}$$

Avec la masse volumique de 40 kg·m⁻³ donnée par le DT9, on trouve

$$m_{\mathrm{isolant}}=40\pi\left[1{,}20(0{,}300^2-0{,}269^2)+2\times0{,}300^2\times0{,}031\right]\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{isolant}}\approx3{,}36\ \mathrm{kg}}$$

### Q2.13

#### Solution

À l’abscisse de 86 400 s, soit 24 h, la courbe des pertes cumulées du DT9 indique **environ 2 550 Wh**, soit 2,55 kWh. Pour diminuer ces pertes et la constante de refroidissement $C_r$, le constructeur peut **augmenter l’épaisseur de l’isolant** ou **choisir un matériau de conductivité thermique plus faible**. En augmentant l’épaisseur, il faut tenir compte de l’évolution de la surface extérieure d’échange.

### Q2.14

#### Solution

On peut proposer de la **ouate de cellulose insufflée**. Pour 1 m² d’isolant et une même résistance thermique de 5 m²·K·W⁻¹, le DT8 lui attribue une contribution à l’effet de serre et une consommation d’énergie primaire non renouvelable inférieures à celles du polyuréthane. La comparaison se fait à résistance thermique égale. L’épaisseur nécessaire et l’intégration autour du ballon restent à vérifier.

### Q2.15

#### Solution

On pose $\Delta T=T_{\mathrm{cap}}-T_{\mathrm{bal}}$. Sur la journée type du DT10, la pompe reste arrêtée le matin tant que l’écart reste sous le seuil de démarrage de 7 °C. Elle démarre à **100 %** lorsque ce seuil est franchi. Lorsque l’écart redescend de 7 à 3 °C, le régime de rotation baisse progressivement de **100 % à 30 %**, puis la pompe s’arrête sous le seuil de 3 °C.

Le démarrage attend un écart favorable au transfert de chaleur. La réduction du régime prolonge les échanges lorsque l’apport solaire faiblit, et l’arrêt évite une dépense électrique pour un gain thermique trop faible. Les deux seuils limitent les cycles marche-arrêt.

### Q2.16

#### Solution

Pour chaque vitesse, tracer une horizontale depuis la hauteur imposée jusqu’à la courbe de hauteur correspondante. Reporter verticalement le débit ainsi obtenu sur la courbe de puissance de la même vitesse, puis lire la puissance en ordonnée.

| Vitesse | Point du diagramme de hauteur (débit, hauteur) | Point du diagramme de puissance (débit, puissance) |
|---|---|---|
| Maximale | (≈ 2,0 m³/h, 3,6 m CE) | (≈ 2,0 m³/h, 0,080 kW) |
| Minimale | (≈ 1,2 m³/h, 1,3 m CE) | (≈ 1,2 m³/h, 0,044 kW) |

$$g=\frac{P_{\max}-P_{\min}}{P_{\max}}\times100\ \%$$

Pour une baisse de puissance de 36 W par rapport à 80 W, **l’économie relative est de 45 %**.

### Q2.17

#### Solution

Pour une même durée de marche, le régime minimal consomme **45 % d’énergie électrique de moins** que le régime maximal aux deux points étudiés. Le gain de la régulation sur une journée dépend des durées d’arrêt et de marche ainsi que de la répartition des régimes.

### Q2.18

#### Solution

**Non.** Le transfert peut aussi se faire **du ballon vers le capteur**. En situation de fort ensoleillement, la pompe peut d’abord évacuer la chaleur du capteur vers le ballon, sous la limite de sécurité de 85 °C du ballon. Quand le capteur devient ensuite plus froid que le ballon, la circulation peut extraire de la chaleur du ballon et la dissiper par le capteur. Le sens du transfert thermique est alors inversé.

### Q2.19

#### Solution

Depuis l’état « Acquérir tensions capteurs », les gardes du DR4 se testent dans l’ordre suivant. Dans chaque ligne, toutes les conditions indiquées doivent être vérifiées.

| Macro-état d’arrivée | Conditions à inscrire sur la transition |
|---|---|
| Production d’eau chaude sanitaire | $T_{\mathrm{cap}}-T_{\mathrm{bal}}>7\,^\circ\mathrm C$ et $T_{\mathrm{bal}}<65\,^\circ\mathrm C$ et $T_{\mathrm{cap}}<120\,^\circ\mathrm C$ |
| Gestion des surchauffes | $T_{\mathrm{cap}}\ge120\,^\circ\mathrm C$ et $T_{\mathrm{bal}}<85\,^\circ\mathrm C$ |
| Refroidissement | $T_{\mathrm{bal}}>65\,^\circ\mathrm C$ et $T_{\mathrm{bal}}-T_{\mathrm{cap}}>2\,^\circ\mathrm C$ |

Si aucune de ces gardes ne s’applique, le système revient à l’acquisition, **pompe arrêtée**.

### Q2.20

#### Solution

| Point | $T_{\mathrm{cap}}$ | $T_{\mathrm{bal}}$ | État ou macro-état et action |
|---|---:|---:|---|
| 1 | 20 °C | 32 °C | **Acquérir tensions capteurs.** L’écart vaut −12 °C et le ballon est sous 65 °C. La pompe reste arrêtée et les sondes sont lues. |
| 2 | 55 °C | 43 °C | **Production d’eau chaude sanitaire.** L’écart de 12 °C dépasse le seuil de démarrage et le ballon est sous sa consigne. Pompe en marche à 100 %, transfert vers le ballon. |
| 3 | 121 °C | 65 °C | **Gestion des surchauffes.** Le capteur franchit 120 °C et le ballon est sous 85 °C. La pompe démarre pour refroidir le capteur. |
| 4 | 67 °C | 70 °C | **Refroidissement.** Le ballon dépasse 65 °C et le capteur est plus froid de 3 °C. La pompe se met en marche à l’entrée du macro-état pour refroidir le ballon. |

Dans le macro-état de refroidissement, le DT11 prévoit d’abord un pompage à 100 %. Sa garde d’arrêt interne (Tbal < 85 °C) est déjà vraie à 70 °C : la durée de pompage ne se déduit pas de ce seul couple de températures.

### Q2.21

#### Solution

L’unité de régulation utilise les mesures des sondes pour faire circuler le caloporteur lorsque l’échange thermique est utile. Elle adapte la vitesse à l’écart de température et arrête la pompe lorsque le gain est insuffisant, ce qui réduit sa consommation électrique. Les modes de protection limitent les surchauffes du capteur et du ballon, protègent le fluide glycolé et contribuent à prolonger la durée de vie du système.

### Q2.22

#### Solution

**Le CESI à appoint électrique est adapté aux besoins étudiés de cette famille.** Il s’intègre à la maison et couvre entièrement, par le solaire, la demande d’avril à septembre. Sur l’ensemble de l’année, il couvre environ 70 % du besoin par le solaire, l’appoint assurant le complément. Dans le scénario étudié, il réduit les émissions de CO₂ équivalent et devient moins coûteux que les chauffe-eau classiques après plusieurs années. L’isolation limite les pertes de stockage et peut être améliorée. Le circulateur à vitesse variable et les modes de protection optimisent les échanges et protègent le fluide caloporteur.

## Bilan

Les deux conduits améliorent le FLJ dans les zones sombres et économisent **17 kWh d’éclairage par an** d’après les totaux du dossier. Le CESI valorise **1 940 kWh solaires par an** et nécessite **824 kWh d’appoint**. Les méthodes transposables sont le bilan de flux, la comparaison de coûts cumulés, le calcul de pertes de stockage et la lecture des gardes d’une régulation.
