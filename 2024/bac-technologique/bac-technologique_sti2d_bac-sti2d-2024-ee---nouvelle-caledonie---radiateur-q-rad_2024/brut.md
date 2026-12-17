# Bac technologique STI2D — Bac STI2D 2024 EE - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/923cdcfc599460627bb9bee7c9751afed349ceca#diff-0c352c7fd2ef3a5480913ed2622924520789ac38dd308e46f06eb5562a71f989) |

## Présentation du sujet

L’épreuve d’Ingénierie, innovation et développement durable dure 4 heures. La partie commune (12 points) étudie le radiateur Q.RAD, qui valorise la chaleur produite par des processeurs. La partie spécifique Énergies et Environnement (8 points) porte sur le refroidissement et l’alimentation de la baie de brassage. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune — Le radiateur numérique Q.RAD : une solution de chauffage innovante

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1

#### Solution

| Pilier | Effets positifs du Q.RAD |
| --- | --- |
| Environnemental | La chaleur dégagée par les calculs chauffe les logements. Sa récupération réduit le besoin de chauffage séparé et, pour les calculs déportés, le besoin de refroidissement en centre de données. |
| Économique | Le fournisseur vend des heures de calcul aux entreprises et centres de recherche à un tarif inférieur à celui des centres de données d’après le DT1.1. Il rembourse aux occupants l’électricité consommée par le Q.RAD. |
| Social | Les occupants bénéficient d’une chaleur douce et silencieuse. Ils règlent la température depuis l’écran tactile ou l’application. |

### Q1.2

#### Solution

Dans le DR1.1, on évalue la réserve de chauffe pour la puissance maximale. Pour comparer les consommations, on suppose que les deux appareils fonctionnent une heure à pleine puissance et que la puissance électrique absorbée est égale à la puissance de chauffe. Les surfaces moyennes indiquées sont les milieux des plages annoncées.

| Critère | Radiateur numérique Q.RAD | Radiateur basse consommation |
| --- | --- | --- |
| Puissance de chauffe maximale | − (500 W) | + (1 500 W) |
| Chaleur douce | = | = |
| Pilotage à distance | = (application dédiée) | = (possible selon le modèle) |
| Surface de chauffage moyenne | + (20,5 m²) | − (17 m²) |
| Économies d’énergie sur cette heure ($E=Pt$) | + (0,5 kWh) | − (1,5 kWh) |
| Prix d’achat | − (4 000 € d’investissement par machine) | + (400 à 2 000 €) |

**Le Q.RAD chauffe une surface annoncée plus grande en moyenne et la chaleur est gratuite à l’usage pour l’occupant.** Le remboursement de l’électricité explique cette gratuité. Pour chiffrer l’économie réelle en kWh, il faudrait comparer les consommations à besoins thermiques égaux.

### Q1.3

#### Solution

Sur le DR1.2, la fonction **Convertir** est assurée par les **quatre processeurs**, un par carte mère (DT1.4). Ils reçoivent de la puissance électrique et dégagent de la chaleur en exécutant les calculs. La fonction **Transmettre** est assurée par le **dissipateur thermique**, qui transmet cette chaleur au local.

### Q1.4

#### Solution

| Flèche de puissance du DR1.2 | Nature du flux |
| --- | --- |
| Réseau électrique → Alimenter | Électrique |
| Alimenter → Distribuer | Électrique |
| Distribuer → Convertir | Électrique |
| Convertir → Transmettre | Thermique |

La puissance fournie au local par le dissipateur est **thermique**.

### Q1.5

#### Solution

Le Q.RAD déplace une partie des moyens de calcul dans les logements et valorise la chaleur jusque-là évacuée. Un même équipement fournit une prestation de calcul vendue aux entreprises et du chauffage aux occupants. Ce double service et le modèle économique associé constituent **une innovation de rupture par rapport au radiateur conventionnel**.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1

#### Solution

Le bloc « Conduction 1 » du mur 2 dans le DT1.5 utilise les paramètres suivants.

| Paramètre | Expression ou nom dans le simulateur | Unité |
| --- | --- | --- |
| Surface du mur | `long_mur*haut_mur` | m² |
| Épaisseur de la couche de béton | `larg_beton` | m |
| Conductivité thermique du béton | `coef_cond_beton` | W·m⁻¹·K⁻¹ |

### Q2.2

#### Solution

Pour le champ « Surface » du DR1.3, on multiplie la hauteur par la largeur de la fenêtre.

$$
S_{\mathrm{fen}} = h_{\mathrm{fen}}l_{\mathrm{fen}}
$$

$$
\boxed{S_{\mathrm{fen}} = 1{,}87\,\mathrm{m^2}}
$$

Cette valeur provient des dimensions 1,1 m et 1,7 m du DT1.6. Dans le champ « Épaisseur », on saisit **0,04 m**, l’épaisseur d’une vitre donnée par le même document. Le champ de conductivité conserve le paramètre fourni.

### Q2.3

#### Solution

Le DT1.7 montre une consigne constante d’environ **19 °C**, alors que l’utilisateur souhaite **19,5 °C**. L’extérieur varie d’environ 3 à 20 °C. À l’intérieur, les variations sont bien plus faibles. La température passe d’environ 18 °C à 19,6 °C vers 17 h, puis redescend vers 18 °C. Elle dépasse la consigne simulée entre 14 h et 18 h environ et n’atteint les 19,5 °C souhaités que brièvement.

À écart de température fixé, la puissance thermique traversant un vitrage de conductivité $\lambda$, de surface $S$ et d’épaisseur $e$ s’écrit, dans le modèle de conduction plane,

$$
P_{\mathrm{th}} = \frac{\lambda S}{e}\left(\theta_{\mathrm{int}}-\theta_{\mathrm{ext}}\right)
$$

| Paramètre du DR1.3 | Sens | Justification |
| --- | --- | --- |
| Conductivité thermique | − | Un matériau moins conducteur réduit le flux traversant. |
| Épaisseur | + | Une couche plus épaisse accroît la résistance thermique. |
| Surface | − | Une surface vitrée plus petite réduit le flux traversant. |

### Q2.4

#### Solution

Après avoir calculé l’écart $\varepsilon=\theta_c-\theta_a$, on teste les seuils dans l’ordre du DR1.4.

| Test rencontré | Si oui | Si non |
| --- | --- | --- |
| $\varepsilon>2\,{}^\circ\mathrm C$ | 100 % de la fréquence maximale | Tester le seuil suivant. |
| $\varepsilon>1\,{}^\circ\mathrm C$ | 80 % | Tester le seuil suivant. |
| $\varepsilon>0{,}5\,{}^\circ\mathrm C$ | 60 % | 40 % |

La dernière branche du DR1.4 s’applique à **tout écart inférieur ou égal à 0,5 °C**, ce qui inclut le cas où l’ambiance est plus chaude que la consigne.

### Q2.5

#### Solution

On lit les deux températures sur le DR1.5, on soustrait la température ambiante de la consigne puis on applique les seuils de Q2.4. Les températures relevées sur la courbe sont approchées au dixième.

| Heure | Consigne (°C) | Ambiance (°C) | Écart (°C) | Fréquence |
| --- | ---: | ---: | ---: | ---: |
| 6 h 15 | 16,5 | ≈ 16,3 | ≈ 0,2 | 40 % |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 % |
| 7 h 15 | 19,5 | ≈ 17,2 | ≈ 2,3 | 100 % |
| 7 h 45 | 19,5 | ≈ 18,6 | ≈ 0,9 | 60 % |
| 8 h | 19,5 | ≈ 19,0 | ≈ 0,5 | 40 % au voisinage du basculement |
| 8 h 30 | 19,5 | ≈ 19,5 | ≈ 0,0 | 40 % |
| 9 h | 16,5 | 19,7 | −3,2 | 40 % |
| 9 h 30 | 16,5 | ≈ 19,3 | ≈ −2,8 | 40 % |
| 10 h 30 | 16,5 | ≈ 17,4 | ≈ −0,9 | 40 % |

À 6 h 45, le changement de consigne fait passer la commande de 40 % à 100 %. L’ambiance atteint ensuite 17,5 °C vers 7 h 20, 18,5 °C vers 7 h 43 et 19 °C vers 8 h. La fréquence passe alors successivement à 80 %, 60 % et 40 %. À 9 h, la baisse de consigne laisse la commande à 40 %.

```text
100 %           ┌──────┐
 80 %           │      └────┐
 60 %           │           └──┐
 40 %  ─────────┘              └────────────────────────────────────
       ┬───────────┬───────────┬───────────┬───────────┬───────────┬
      6 h         7 h         8 h         9 h        10 h        11 h
```

**Le palier de 40 % est le plus utilisé**, pendant environ 3 h 45 au total.

### Q2.6

#### Solution

Pour un radiateur, la puissance moyenne vaut 0,425 kW et le calcul dure 5 000 h.

$$
E=P_{\mathrm{moy}}t
$$

On obtient **2 125 kWh**. Avec une consommation moyenne journalière $E_j$ de 10 kWh,

$$
N_j=\frac{E}{E_j}
$$

Il faut **212,5 jours**, soit **213 jours** si l’on compte en jours entiers.

### Q2.7

#### Solution

Sur le sous-réseau **192.168.23.0/24**, l’octet variable donne $2^8$ combinaisons. Les adresses **192.168.23.0** (adresse de réseau) et **192.168.23.255** (diffusion) sont réservées.

$$
N_{\mathrm{hotes}}=2^8-2
$$

Il y a **254 adresses utilisables**. Les 240 radiateurs de la partie commune peuvent donc tous recevoir une adresse.

| Octet source du DT1.8 | Calcul décimal | Valeur |
| --- | --- | ---: |
| `C0` | $12\times16+0$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0\times16+0$ | 0 |
| `16` | $1\times16+6$ | 22 |

L’adresse source de la trame fournie est **192.168.0.22**.

### Q2.8

#### Solution

Dans le bloc de type `07` et de longueur `04`, les quatre octets du compteur sont **`00 00 07 62`**.

$$
N_{\mathrm{imp}}=7\times16^2+6\times16+2
$$

On trouve **1 890 impulsions**. Avec $k$ de 300 impulsions par kWh, la consommation journalière vaut

$$
E_{\mathrm{nouvelle}}=\frac{N_{\mathrm{imp}}}{k}
$$

On obtient **6,3 kWh par jour**. En prenant la consommation initiale de 10 kWh par jour comme référence, le gain vaut

$$
g=\frac{E_{\mathrm{initiale}}-E_{\mathrm{nouvelle}}}{E_{\mathrm{initiale}}}
$$

**Le gain énergétique vaut 37 %.**

### Q2.9

#### Solution

Sur le diagramme d’Ashby du DT1.9, on recherche les familles à hauteur ou au-dessus de 100 W·m⁻¹·°C⁻¹ et dans la zone de prix inférieurs à 10 €/kg. L’argent et l’or sont dans la zone des prix élevés. La liste attendue d’après les familles repérées et les trois matériaux demandés est **alliages d’aluminium, de magnésium et de cuivre**. Pour le cuivre, l’étiquette est au voisinage du seuil de prix. Les limites de sa plage de prix ne sont pas visibles, ce qui laisse le critère strict de prix incertain à la seule lecture du graphique.

### Q2.10

#### Solution

Pour le volume $V$ de 2,5 dm³, la masse se déduit de la masse volumique $\rho$. L’empreinte $I_{\mathrm{CO_2}}$ s’obtient ensuite avec le facteur d’émission massique $f_{\mathrm{CO_2}}$.

$$
m=\rho V
$$

$$
I_{\mathrm{CO_2}}=m f_{\mathrm{CO_2}}
$$

| Alliage | Masse (kg) | Empreinte pour le dissipateur (kg de CO₂, arrondie) |
| --- | ---: | ---: |
| Aluminium | 6,75 | 84 |
| Magnésium | 4,50 | 106 |
| Cuivre | 22,25 | 118 |

**L’alliage d’aluminium a la plus faible empreinte carbone** pour le volume donné.

### Q2.11

#### Solution

- **Logements neufs bien isolés** — Le besoin de chauffage est moindre. Le Q.RAD peut couvrir ce besoin avec une consommation plus faible et des remboursements moindres pour l’exploitant. Les périodes à haute fréquence diminuent aussi, ce qui limite le volume de calculs valorisable. La rentabilité dépend de la durée pendant laquelle chaleur et calcul sont demandés simultanément.
- **Logements anciens moins isolés** — Un besoin de chauffage plus soutenu favorise l’utilisation des processeurs à fréquence élevée et la récupération de chaleur. La puissance maximale de 500 W doit être comparée aux déperditions de chaque pièce pour savoir si un appoint est nécessaire.

Des bureaux, des établissements scolaires ou des bâtiments municipaux disposant d’un accès réseau peuvent accueillir ce système si leur besoin de chauffage coïncide avec les périodes de calcul.

## Partie spécifique — Gestion de l’énergie de la baie de brassage de l’immeuble

## Partie A — Structure et choix des constituants du local serveur

### QA.1

#### Solution

Chaque niveau compte un F5, un F4 et un F2, soit 13 radiateurs. Avec quatre bâtiments de six niveaux, on obtient

$$
N_{\mathrm{rad}}=4\times6\times(6+5+2)
$$

Il y a **312 radiateurs** selon la répartition de la partie spécifique. En divisant par 48 liaisons par commutateur et en arrondissant à l’entier supérieur, on obtient **7 commutateurs**. Ils offrent 336 liaisons.

### QA.2

#### Solution

Pour chaque constituant, on applique le rendement $\eta$ à sa puissance absorbée. La puissance perdue est le complément de la puissance utile.

$$
P_{\mathrm u}=\eta P_{\mathrm{abs}}
$$

$$
P_{\mathrm{rejetee}}=P_{\mathrm{abs}}-P_{\mathrm u}
$$

| Équipement | Puissance absorbée (W) | Puissance utile (W) | Puissance rejetée (W) |
| --- | ---: | ---: | ---: |
| 7 commutateurs | 6 020 | 5 719 | 301 |
| Rafraîchisseur | 570 | 490,20 | 79,80 |
| Extracteur | 23 | 18,40 | 4,60 |
| Modem | 5 | 4,75 | 0,25 |
| Firewall | 19 | 17,48 | 1,52 |
| Serveur | 400 | 372 | 28 |
| Contrôleur | 8 | 6 | 2 |
| **Total** | **7 045** | **6 627,83** | **417,17** |

Sur le Sankey du DRS2.1, chaque entrée se divise en une branche vers la zone haute « puissance rejetée » et une branche vers la zone basse « puissance utile », de largeurs proportionnelles aux puissances. Les totaux à droite sont **environ 417 W rejetés** et **6 628 W utiles**.

### QA.3

#### Solution

Le DTS2.1 couvre une durée de 3 000 s. Pour $N$ points régulièrement espacés, bornes comprises, le pas entre deux points est

$$
\Delta t=\frac{t_{\mathrm f}-t_{\mathrm i}}{N-1}
$$

Avec 50 000 points, le pas est **d’environ 0,060 s**.

La température du garage reste proche de 19 °C. Celle du local passe d’environ 36 °C à plus de 43 °C, avec un maximum voisin de 44 °C. Le modem, le firewall et le contrôleur ont une limite supérieure de 40 °C. **Dans le scénario simulé, le refroidissement est insuffisant** pour respecter leur plage de fonctionnement.

## Partie B — Choix de la solution d’Alimentation Sans Interruption (ASI)

### QB.1

#### Solution

L’ASI on-line assure une double conversion permanente en mode normal. Elle délivre ainsi une tension alternative régulée et la charge reste alimentée sans temps de basculement lors d’une coupure. Les conversions réduisent le rendement et dégagent de la chaleur, que la ventilation doit évacuer avec un bruit possible.

| Élément du DTS2.2 | Rôle |
| --- | --- |
| A — Redresseur-chargeur | Convertit l’alternatif du réseau en continu pour alimenter l’onduleur et recharger la batterie. |
| B — Batterie | Stocke l’énergie et alimente le circuit continu lors d’une coupure. |
| C — Onduleur | Reconstruit l’alternatif à partir du continu en régime normal et en secours. |
| D — Contacteur statique | En mode dérivation, relie la charge au réseau de dérivation disponible en contournant la double conversion. |

### QB.2

#### Solution

On additionne les puissances nominales de tous les équipements du tableau de la partie B, puis on applique la marge de 10 %.

$$
P_{\mathrm{nom}}=5+19+400+8+7\times860
$$

$$
P_{\mathrm{dim}}=1{,}10\,P_{\mathrm{nom}}
$$

La puissance nominale est de 6 452 W et la puissance requise avec marge est de **7 097,2 W**. Sur le critère de puissance active, le premier calibre suffisant est **8 kVA / 8 kW**, de référence **SRT8KXLI** ou **SRT8KRMXLI**. Pour respecter aussi la limite de 8 kVA, le facteur de puissance global doit vérifier $F_p \geq 7\,097{,}2/8\,000 = 0{,}88715$.

### QB.3

#### Solution

Avec l’estimation affinée, les équipements requièrent une puissance utile $P_{\mathrm u}$ de 8 050 W. D’après les relations du DTS2.3, la puissance apparente de dimensionnement vaut

$$
S=\frac{P_{\mathrm u}}{\eta F_p}
$$

Avec un rendement de 0,94 et un facteur de puissance de 0,98, on obtient environ 8,74 kVA. Pour une durée $t_h$ de 0,25 h,

$$
Q=S t_h
$$

Il faut **environ 2 185 VAh**. La capacité de 1 805 VAh est insuffisante. L’option **SRT192BP2 1**, donnée pour **3 610 VAh** dans le tableau, est la première capacité suffisante.

La puissance utile affinée dépasse également les 8 kW du modèle retenu à la question B.2. Le premier calibre qui couvre cette charge affinée est **10 kVA / 10 kW** (SRT10KXLI ou SRT10KRMXLI).

### QB.4

#### Solution

Dans le diagramme de Ragone, une durée de 15 min se situe entre les repères de durée de décharge de 6 min et 1 h. La courbe du plomb-acide couvre cette zone. La plage de durées du DTS2.4, de 10 min à quelques dizaines d’heures, confirme la compatibilité. Le coût par unité de capacité énergétique est faible, ce qui convient à un secours stationnaire et occasionnel. La masse élevée et le cyclage moins favorable sont acceptables dans cet usage. **Le stockage au plomb satisfait le besoin de secours de 15 min.**

## Partie C — Gestion du fonctionnement de l’extracteur et du rafraîchisseur

### QC.1

#### Solution

Pour passer de `Etat_OFF` à `Etat_ON`, le graphe demande `BP_ON == 1`, `BP_OFF == 0` et `ARU == 0`. Vers `Etat_OFF`, un arrêt normal correspond à `BP_ON == 0`, `BP_OFF == 1`, `ARU == 0` lorsque seul le bouton d’arrêt est appuyé. L’appui sur l’ARU impose également l’arrêt, quels que soient les états des autres boutons. La garde d’arrêt s’écrit donc `[BP_OFF == 1 ou ARU == 1]`.

Dans l’état ON, l’écart autour de la consigne vaut 1 °C pour l’extracteur et 3 °C pour le rafraîchisseur. On retient la mise en marche dès que la température atteint le seuil haut, en cohérence avec le déclenchement à 27 °C de la partie D. L’arrêt intervient en dessous du seuil bas, comme dans l’exemple du DRS2.2.

| Équipement | Garde de mise en marche | Garde d’arrêt |
| --- | --- | --- |
| Extracteur | `temperature >= consigne_ext + epsilon_ext` (21 °C) | `temperature < consigne_ext - epsilon_ext` (19 °C) |
| Rafraîchisseur | `temperature >= consigne_raf + epsilon_raf` (27 °C) | `temperature < consigne_raf - epsilon_raf` (21 °C) |

Entre les seuils, chaque appareil conserve son état. Les variables de sortie `KM_Ext` et `KM_Raf` valent 1 dans leurs états de marche respectifs et 0 dans leurs états d’arrêt.

### QC.2

#### Solution

**Mise en service** — Appuyer sur BP_ON, avec BP_OFF relâché et l’arrêt d’urgence désactivé. L’état ON autorise alors la commande automatique des deux appareils selon la température.

**Arrêt** — Appuyer sur BP_OFF pour un arrêt normal ou sur ARU pour un arrêt d’urgence. Le passage à l’état OFF désactive la commande de refroidissement.

## Partie D — Contrôle de la température de la pièce

### QD.1

#### Solution

Sur le DTS2.5, on lit environ 1 000 Ω à 0 °C et 1 235 Ω à 50 °C. Le premier point donne l’ordonnée à l’origine $B$. Le coefficient directeur vaut

$$
A=\frac{R(50)-R(0)}{50-0}
$$

On obtient environ 4,7 Ω·°C⁻¹. Avec la résistance en ohms et la température en degrés Celsius, le modèle affine s’écrit

$$
\boxed{R(\theta)\simeq 4{,}7\,\theta+1\,000}
$$

La loi d’Ohm donne la résistance pour le courant mesuré de 20,3 mA sous 24 V.

$$
R=\frac{U}{I}
$$

On obtient environ 1 182 Ω. En inversant le modèle affine,

$$
\theta=\frac{R-B}{A}
$$

La température du local est **d’environ 39 °C**.

### QD.2

#### Solution

La chaîne directe du DRS2.3 va du **thermostat numérique** au **comparateur**, puis à l’**API V350 (correcteur PID)**, au **climatiseur** et au **local**. Le thermostat fournit la consigne à l’entrée positive du comparateur. La **sonde ambiante** mesure la température du local et renvoie cette mesure à l’entrée négative.

### QD.3

#### Solution

La consigne est de 22 °C. On compare les réponses à partir de la mise en marche du climatiseur, au voisinage de 1 500 s.

| Réglage | Réponse observée dans le DTS2.6 |
| --- | --- |
| 1 | La température se stabilise au-dessus de 22 °C. Il subsiste une erreur statique. |
| 2 | La température descend sous 22 °C, le rafraîchisseur s’arrête et la température remonte. |
| 3 | La température rejoint 22 °C vers 2 000 s et s’y maintient, avec un écart final négligeable à la lecture. |
| 4 | La température rejoint aussi 22 °C, avec une stabilisation plus lente. |

**Le paramétrage n° 3 est retenu** avec un gain proportionnel de 1, un gain intégral de 0,001 et un gain dérivé nul. L’intégrale réduit l’écart statique et l’ajout du terme dérivé du réglage 4 ralentit ici le retour à la consigne.

### QD.4

#### Solution

En régime normal, les commutateurs acheminent vers le serveur les relevés des Q.RAD, dont la consommation et l’état des cartes mères. Le serveur sauvegarde ces informations utiles à Carnot Computing pour suivre le parc. L’API et le modem GSM permettent le suivi thermique à distance. La régulation avec le réglage n° 3 ramène le local à 22 °C dans le scénario simulé, sous la limite de 40 °C des composants les plus sensibles.

Lors d’une coupure, l’ASI dimensionnée en partie B peut soutenir la charge considérée pendant 15 min dans le modèle du sujet. **La continuité de la transmission et de la sauvegarde exige que l’ASI alimente aussi le serveur et les équipements de communication nécessaires**, en plus des commutateurs. Le schéma de la page 18 place bien le serveur, le modem et le pare-feu en sortie de l’onduleur. En revanche, le texte de la page 19 prévoit de secourir uniquement les commutateurs. Dans ce dernier cas, les Q.RAD restent partiellement alimentés par PoE, mais la sauvegarde sur le serveur n’est pas garantie.

## Bilan

La récupération de chaleur permet de réunir chauffage et calcul informatique. Dans le cas étudié, l’isolation améliorée abaisse la consommation journalière de 10 à 6,3 kWh. À volume égal, l’alliage d’aluminium présente l’empreinte carbone la plus faible parmi les trois candidats.

Dans la baie de brassage, sept commutateurs couvrent la répartition de la partie spécifique. Le bilan de puissance sert à dimensionner le secours électrique et l’étude thermique fixe les conditions de régulation. La disponibilité de toute la chaîne alimentant la transmission et la sauvegarde conditionne la continuité du service.
