# Bac technologique STI2D — Corrigé — Bac STI2D 2024 EE - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/436acc23df61f7dc23feb8921d95ff6970c98e54#diff-0876ab70704085317dab38813e80a133b81d776f950e456890f5a9c6fff048cf) |

## Présentation du sujet

Le Q.RAD exécute des calculs pour des entreprises et chauffe un logement avec la chaleur dégagée par ses processeurs. L’étude porte sur les conditions dans lesquelles ces deux services peuvent être assurés simultanément.

L’épreuve de spécialité **Ingénierie, innovation et développement durable, enseignement spécifique Énergies et Environnement** dure 4 h. Ses 29 questions se répartissent en deux ensembles indépendants.

- La **partie commune** (12 points, 2 h 30) étudie le radiateur, sa commande, sa consommation et le choix du dissipateur.
- La **partie spécifique** (8 points, 1 h 30) étudie la continuité de l’alimentation et la régulation thermique du local serveur.

## Partie commune — Le radiateur numérique Q.RAD, une solution de chauffage innovante

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1

#### Solution

- **Environnemental.** La chaleur issue des calculs se substitue à une partie du chauffage. Déporter les calculs dans les logements limite les besoins en nouveaux centres de données et en refroidissement de ces centres.
- **Sociétal.** Les occupants bénéficient d’une chaleur douce, silencieuse, réglable sur place ou à distance. Le remboursement de l’électricité facilite l’accès au confort thermique.
- **Économique.** Carnot Computing vend des heures de calcul aux entreprises, au tarif de 0,25 € par heure indiqué dans le DT1.1. Elle rembourse aux occupants l’électricité consommée par les radiateurs.

**Une même dépense d’électricité rend deux services utiles, le calcul et le chauffage.**

### Q1.2

#### Solution

Dans le DR1.1, « + » désigne l’avantage pour l’utilisateur, « − » le désavantage et « = » une prestation comparable. Les surfaces moyennes correspondent aux milieux des plages annoncées, de 14 à 27 m² pour le Q.RAD et de 15 à 19 m² pour le radiateur à inertie sèche.

$$S_{\mathrm{moy}}=\frac{S_{\min}+S_{\max}}{2}$$

```text
Critère               Q.RAD             Basse consommation
────────────────────  ────────────────  ──────────────────────────
Puissance de chauffe  −  500 W          +  1 500 W
Chaleur douce         =  oui            =  oui
Pilotage à distance   =  oui            =  en général
Surface moyenne       +  20,5 m²        −  17 m²
Économies à l’usage   +  remboursement  −  à la charge de l’usager
Prix d’achat          −  4 000 €        +  400 à 2 000 €
```

**D’après les surfaces annoncées, le Q.RAD couvre en moyenne 3,5 m² de plus et son chauffage est gratuit à l’usage pour l’occupant.** Sa puissance maximale est plus faible et son investissement initial plus élevé. Les économies sur la facture peuvent compenser ce surcoût avec le temps.

La ligne « Économies d’énergie » du DR1.1 est renseignée ici du point de vue de la dépense de l’occupant, que le remboursement réduit. Pour comparer les consommations électriques en kWh, il faudrait des relevés réalisés dans les mêmes conditions de chauffage.

### Q1.3

#### Solution

- **Convertir.** Le **processeur** monté sur la carte mère dissipe sous forme thermique l’énergie électrique consommée pendant les calculs.
- **Transmettre.** Le **dissipateur thermique** reçoit la chaleur du processeur et la diffuse dans le local.

### Q1.4

#### Solution

Les quatre flèches repérées dans le DR1.2 se lisent de gauche à droite.

```text
Liaison                     Nature du flux de puissance
─────────────────────────   ───────────────────────────
Réseau → alimentation       Électrique
Alimentation → carte mère   Électrique
Carte mère → processeur     Électrique
Processeur → dissipateur    Thermique
```

**Le flux change de nature dans le processeur.** Du dissipateur au local, il reste thermique.

### Q1.5

#### Solution

Le Q.RAD adapte la fréquence de ses processeurs au besoin de chaleur. La vente du service informatique finance le chauffage de l’usager. **À l’échelle du service proposé, c’est une innovation de rupture** car les entreprises peuvent désormais faire exécuter leurs calculs dans les logements.

À l’échelle du seul appareil de chauffage, on peut également défendre une **innovation incrémentale**. La fonction de chauffage électrique régulé est conservée, avec une nouvelle source de chaleur utile.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1

#### Solution

Le bloc « Conduction 1 » du mur 2, dans le DT1.5, utilise trois paramètres.

- La **surface du mur**, en m², est calculée par `long_mur*haut_mur`.
- L’**épaisseur de béton**, en m, est représentée par `larg_beton`.
- La **conductivité thermique du béton**, en W/(m·K), est désignée par `coef_cond_beton`.

### Q2.2

#### Solution

Le bloc « Conduction 1 » du DR1.3 correspond à une vitre de la fenêtre 1. Sa surface est le produit de la hauteur par la largeur.

$$
\begin{aligned}
S&=h\ell\\
S&=1{,}1\times1{,}7\ \mathrm{m^2}\\
S&=\boxed{1{,}87\ \mathrm{m^2}}.
\end{aligned}
$$

L’épaisseur à saisir est celle d’une seule vitre du DT1.6.

$$\boxed{e=0{,}04\ \mathrm{m}}$$

Le champ de conductivité conserve la valeur symbolique `coef_cond`.

### Q2.3

#### Solution

Sur les 24 h du DT1.7, l’extérieur descend vers 3 à 4 °C puis remonte près de 20 °C. L’intérieur évolue beaucoup moins, entre environ 18 et 20 °C. **La température intérieure reste proche de la consigne**, un peu en dessous aux heures froides et légèrement au-dessus en milieu d’après-midi.

La consigne tracée est voisine de 19 °C. La simulation montre donc un bon suivi de cette consigne, sans établir que les 24 m² restent en permanence à 19,5 °C, la température souhaitée.

Pour une vitre plane, la valeur du flux thermique par conduction, à écart de température fixé, est donnée par

$$\Phi=\frac{\lambda S}{e}\lvert\Delta T\rvert.$$

On complète le DR1.3 en modifiant un seul paramètre à la fois.

- **Conductivité thermique $\lambda$ (−).** Un matériau moins conducteur réduit le flux.
- **Épaisseur $e$ (+).** Une vitre plus épaisse augmente la résistance thermique.
- **Surface $S$ (−).** Réduire l’aire traversée diminue le flux.

### Q2.4

#### Solution

Le DR1.4 utilise l’écart signé entre la consigne et la température ambiante.

$$\varepsilon=\theta_c-\theta_a$$

Chaque réponse « non » conduit au test suivant. Chaque affectation de la fréquence conduit à la fin de l’algorigramme.

```text
Début
  Lire θa puis θc
  ε ← θc − θa
  Si ε > 2 °C alors
      Fu ← Fmax
  Sinon si ε > 1 °C alors
      Fu ← 0,8 × Fmax
  Sinon si ε > 0,5 °C alors
      Fu ← 0,6 × Fmax
  Sinon
      Fu ← 0,4 × Fmax
  Fin si
Fin
```

**Le dernier cas couvre tous les écarts inférieurs ou égaux à 0,5 °C**, y compris lorsque la pièce est plus chaude que la consigne.

Malgré la formulation de la dernière ligne du tableau de l’énoncé, le DR1.4 ne prévoit aucun test supplémentaire après le seuil de 0,5 °C. Le DR1.5 corrigé le confirme à 6 h 15 avec un écart positif de 0,2 °C et une fréquence de 40 %.

### Q2.5

#### Solution

Le tableau du DR1.5 s’obtient en soustrayant la température ambiante de la température désirée à chaque heure, puis en appliquant les tests de Q2.4.

```text
Heure     Désirée (°C)   Ambiante (°C)   Écart (°C)   Fu / Fmax
───────   ────────────   ─────────────   ──────────   ─────────
6 h 15            16,5            16,3          0,2        40 %
6 h 45            19,5            16,3          3,2       100 %
7 h 15            19,5            17,3          2,2       100 %
7 h 45            19,5            18,5          1,0        60 %
8 h               19,5            19,0          0,5        40 %
8 h 30            19,5            19,5          0,0        40 %
9 h               16,5            19,7         −3,2        40 %
9 h 30            16,5            19,2         −2,7        40 %
10 h 30           16,5            17,5         −1,0        40 %
```

Le chronogramme se lit en paliers. Entre 7 h 15 et 7 h 45, la température ambiante franchit 17,5 °C vers 7 h 20. L’écart atteint alors 2 °C et la commande passe à 80 %.

```text
100 %          ┌──────┐
 80 %          │      └────┐
 60 %          │           └──┐
 40 % ─────────┘              └────────────────────────────────────
      6 h      A      B    C  D                                11 h
```

Le palier initial est à 40 %. On monte en **A** à 6 h 45 (100 %), puis on redescend en **B** vers 7 h 20 (80 %), en **C** vers 7 h 45 (60 %) et en **D** vers 8 h (40 %). À 9 h, la baisse de consigne maintient la fréquence au minimum. On prolonge ce palier jusqu’à 11 h à consigne inchangée.

**Le niveau le plus utilisé est 40 % de la fréquence maximale**, pendant environ 3 h 45 sur 5 h.

### Q2.6

#### Solution

Pour un Q.RAD, la puissance électrique moyenne vaut 0,425 kW et la durée de calcul du film est de 5 000 h.

$$
\begin{aligned}
E&=P_{\mathrm{moy}}\,t\\
E&=0{,}425\times 5\,000\ \mathrm{kWh}\\
E&=\boxed{2\,125\ \mathrm{kWh}}
\end{aligned}
$$

Avec la consommation journalière donnée de 10 kWh par radiateur, on obtient

$$
\begin{aligned}
N&=\frac{E}{E_{\mathrm{jour}}}\\
N&=\frac{2\,125}{10}\\
N&=212{,}5\ \text{jours}.
\end{aligned}
$$

**La durée estimée est de 212,5 jours, soit une fin de calcul au cours du 213ᵉ jour.** À puissance constante de 425 W, 5 000 h de marche continue représentent 208 jours et 8 h. Ce second calcul correspond à 10,2 kWh par jour, ce qui explique la différence entre les deux estimations.

### Q2.7

#### Solution

Sur le réseau `192.168.23.0/24`, les huit bits du dernier octet donnent 256 possibilités. L’adresse de réseau `192.168.23.0` et l’adresse de diffusion `192.168.23.255` sont réservées.

$$N_{\text{hôtes}}=2^8-2$$

**Les 254 adresses utilisables suffisent pour les 240 radiateurs.** Il reste 14 adresses disponibles.

Les quatre premiers octets du DT1.8 donnent l’adresse source.

```text
Hexadécimal   Calcul en base dix   Décimal
───────────   ──────────────────   ───────
C0                   12 × 16 + 0       192
A8                   10 × 16 + 8       168
00                    0 × 16 + 0         0
16                    1 × 16 + 6        22
```

**L’adresse source est `192.168.0.22`.** Avec le masque indiqué, cette adresse se trouve hors du sous-réseau annoncé pour le parc.

### Q2.8

#### Solution

Après l’en-tête `07 04` du DT1.8, le compteur du wattmètre contient **`00 00 07 62`**, soit `0762` en hexadécimal en conservant les deux derniers octets.

$$
\begin{aligned}
n&=7\times16^2+6\times16+2\\
n&=1\,890\ \text{impulsions}.
\end{aligned}
$$

Le compteur fournit 300 impulsions par kilowattheure. Pour le relevé journalier, on obtient

$$E_{\mathrm{nouvelle}}=\frac{n}{300}\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{nouvelle}}=6{,}3\ \mathrm{kWh}}$$

**La nouvelle consommation est de 6,3 kWh par jour.**

Pour obtenir le gain en pourcentage, on rapporte les 3,7 kWh économisés par jour aux 10 kWh consommés initialement.

$$
\begin{aligned}
g&=\frac{E_{\mathrm{initiale}}-E_{\mathrm{nouvelle}}}{E_{\mathrm{initiale}}}\times100\\
g&=\frac{10-6{,}3}{10}\times100
\end{aligned}
$$

**Le gain énergétique est de 37 %.**

### Q2.9

#### Solution

Sur le diagramme d’Ashby du DT1.9, on retient la zone située au-dessus du seuil de 100 W/(m·°C), seuil inclus, et strictement à gauche de la verticale de prix 10 €/kg.

**Les trois familles retenues sont les alliages d’aluminium, de cuivre et de magnésium.**

### Q2.10

#### Solution

Pour un volume $V$ de 2,5 dm³, la masse de chaque dissipateur dépend de la masse volumique $\rho$. On note $f$ l’empreinte par kilogramme d’alliage donnée par le DT1.10.

$$m=\rho V$$

$$M_{\mathrm{CO_2}}=mf$$

```text
Alliage    ρ (kg/dm³)  m (kg)  f (kg CO₂/kg)  Empreinte (kg CO₂)
─────────  ──────────  ──────  ─────────────  ──────────────────
Aluminium         2,7    6,75           12,5               84,38
Cuivre            8,9   22,25            5,3              117,93
Magnésium         1,8    4,50           23,5              105,75
```

**L’alliage d’aluminium minimise l’empreinte du dissipateur avec 84,38 kg de CO₂.** Le cuivre a le facteur d’émission par kilogramme le plus faible, mais sa masse élevée le pénalise à volume imposé.

### Q2.11

#### Solution

Dans un **logement neuf bien isolé**, les faibles déperditions limitent la durée de fonctionnement à fréquence élevée. L’occupant consomme moins d’énergie, mais Carnot Computing dispose de moins de calculs à vendre pour amortir les radiateurs.

Dans un **logement ancien moins isolé**, la demande de chaleur plus soutenue maintient les processeurs plus longtemps à fréquence élevée. Ils peuvent ainsi effectuer davantage de calculs, dans la limite de la puissance de chauffe disponible.

**Les sites à besoin thermique important et régulier sont les plus intéressants** pour cette utilisation, par exemple les halls de piscines couvertes, les établissements scolaires en période de chauffe ou les ateliers industriels ayant besoin de chaleur à basse température.

## Partie spécifique — Gestion de l’énergie de la baie de brassage de l’immeuble

## Partie A — Structure et choix des constituants du local réservé au serveur

### QA.1

#### Solution

Chaque niveau comporte un F5, un F4 et un F2, soit 6, 5 et 2 radiateurs respectivement. Pour quatre bâtiments de six étages, le nombre de radiateurs vaut

$$
\begin{aligned}
N&=N_{\text{bâtiments}}\,N_{\text{étages}}\,(n_{F5}+n_{F4}+n_{F2})\\
N&=4\times6\times(6+5+2)\\
N&=312.
\end{aligned}
$$

À raison d’une liaison par radiateur, il faut diviser ce nombre par les 48 ports disponibles par commutateur.

$$\frac{312}{48}=6{,}5$$

**Il faut 7 commutateurs pour les 312 radiateurs.** Les 336 ports offrent une réserve de 24 liaisons.

### QA.2

#### Solution

Pour chaque équipement, le rendement $\eta$ fixe la part utile de la puissance absorbée. La différence est dissipée sous forme de chaleur.

$$P_{\mathrm{u}}=\eta P_{\mathrm{abs}}$$

$$P_{\text{rejetée}}=P_{\mathrm{abs}}-P_{\mathrm{u}}$$

Le tableau donne les branches du diagramme de Sankey du DRS2.1. Les puissances rejetées rejoignent la sortie haute, les puissances utiles la sortie basse.

```text
Équipement      Absorbée (W)  Rendement  Rejetée (W)  Utile (W)
──────────────  ────────────  ─────────  ───────────  ─────────
7 commutateurs         6 020       95 %          301      5 719
Rafraîchisseur           570       86 %        79,80     490,20
Extracteur                23       80 %         4,60      18,40
Modem                      5       95 %         0,25       4,75
Pare-feu                  19       92 %         1,52      17,48
Serveur                  400       93 %           28        372
Contrôleur                 8       75 %            2          6
──────────────  ────────────  ─────────  ───────────  ─────────
Total                  7 045          —       417,17   6 627,83
```

**Les équipements fournissent environ 6 628 W utiles et dissipent 417 W dans le local.** Les deux sorties totalisent bien 7 045 W.

### QA.3

#### Solution

La simulation du DTS2.1 s’étend sur 3 000 s. En comptant un pas par point pour les 50 000 points demandés, on obtient

$$
\begin{aligned}
\Delta t&=\frac{t_{\mathrm{fin}}-t_{\text{début}}}{N}\\
\Delta t&=\frac{3\,000}{50\,000}\ \mathrm{s}\\
\Delta t&=\boxed{60\ \mathrm{ms}}.
\end{aligned}
$$

Si les 50 000 points incluent les deux bornes, il y a 49 999 intervalles. Le pas reste de 60 ms à la précision retenue.

Avec les 500 W de pertes retenus pour la simulation, le garage reste vers 19 °C. Le local passe d’environ 36 °C à près de 44 °C et franchit 40 °C vers 700 s. Le modem, le pare-feu et le contrôleur dépassent alors leur température maximale de fonctionnement.

**Le refroidissement est insuffisant dans les conditions simulées.** L’écart avec l’air du garage justifie son utilisation pour ventiler le local, avec un rafraîchisseur en complément pour maintenir la température sous 40 °C.

## Partie B — Choix de la solution d’alimentation sans coupures (ASI)

### QB.1

#### Solution

Dans une **alimentation sans interruption en ligne à double conversion**, l’onduleur fournit la tension de sortie en fonctionnement normal comme en secours. Le DTS2.2 distingue quatre composants.

- **A, redresseur-chargeur.** Il convertit l’alternatif du réseau en continu et recharge la batterie.
- **B, batterie.** Elle stocke l’énergie et alimente le circuit continu lors d’une coupure.
- **C, onduleur.** Il reconstitue une tension alternative de 230 V à partir du continu.
- **D, contacteur statique de dérivation.** Si la double conversion est indisponible, il transfère la charge vers la voie de dérivation alimentée par le réseau.

En service normal, l’énergie passe par A puis C. En secours, la batterie B alimente directement l’onduleur C. **La tension de sortie est régulée et le temps de basculement sur batterie est nul.** Les équipements informatiques sont ainsi protégés des perturbations du réseau en fonctionnement normal.

En contrepartie, les deux conversions diminuent le rendement. Les pertes augmentent la consommation et l’échauffement du local, ce qui impose une ventilation susceptible d’être bruyante.

### QB.2

#### Solution

On additionne les puissances du modem, du pare-feu, du serveur, du contrôleur et des sept commutateurs, puis on applique la marge de 10 % à cet ensemble.

$$
\begin{aligned}
P_{\mathrm{nom}}&=\sum_i n_i P_i\\
P_{\mathrm{nom}}&=(5+19+400+8+7\times860)\ \mathrm{W}\\
P_{\mathrm{nom}}&=6\,452\ \mathrm{W}.
\end{aligned}
$$

$$
\begin{aligned}
P_{\mathrm{requise}}&=1{,}10\,P_{\mathrm{nom}}\\
P_{\mathrm{requise}}&=7\,097{,}2\ \mathrm{W}.
\end{aligned}
$$

**Pour cette première estimation de 7,10 kW, on retient la SRT8KXLI ou la SRT8KRMXLI**, donnée pour 8 kW et 8 kVA dans le DTS2.3. Le calibre inférieur de 6 kW est insuffisant.

### QB.3

#### Solution

La nouvelle estimation donne 8 050 W utiles. Avec le rendement $\eta$ de 94 % et le facteur de puissance $F_p$ de 0,98, les relations du DTS2.3 donnent

$$
\begin{aligned}
P_{\mathrm{abs}}&=\frac{P_{\mathrm{u}}}{\eta}\\
S&=\frac{P_{\mathrm{u}}}{\eta F_p}\\
S&=\frac{8\,050}{0{,}94\times0{,}98}\ \mathrm{VA}\\
S&\approx8\,738{,}6\ \mathrm{VA}.
\end{aligned}
$$

Pour 15 minutes de maintien, la capacité minimale selon la convention du catalogue vaut

$$
\begin{aligned}
Q_{\min}&=S\,t_{\mathrm{h}}\\
Q_{\min}&\approx8\,738{,}6\times\frac{15}{60}\ \mathrm{VAh}\\
Q_{\min}&\approx2\,185\ \mathrm{VAh}.
\end{aligned}
$$

La capacité de base de 1 805 VAh est insuffisante. **L’option avec un pack SRT192BP2, de 3 610 VAh au total**, est la première qui couvre le besoin.

**Le calibre de l’ASI doit aussi être revu.** Les 8 050 W utiles dépassent les 8 000 W de QB.2. Avec cette charge, il faut passer au calibre 10 kW du DTS2.3, **SRT10KXLI ou SRT10KRMXLI**.

### QB.4

#### Solution

Le diagramme de Ragone et le tableau du DTS2.4 placent les 15 min demandées dans le domaine du **plomb-acide**, de 10 min à plusieurs dizaines d’heures. Le supercondensateur est limité ici à quelques minutes.

Le plomb présente une faible énergie massique, de 20 à 30 Wh/kg, mais la batterie reste à poste fixe. Les décharges profondes sont rares car le réseau alimente normalement la baie. Le nombre de cycles limité est donc peu pénalisant.

**Le plomb convient à ce secours de courte durée.** Son coût d’investissement comporte une part de 0,2 €/Wh pour l’énergie et de 0,8 €/W pour la puissance. La part liée à l’énergie est inférieure à celle indiquée pour le nickel ou le lithium.

## Partie C — Gestion du fonctionnement de l’extracteur et du rafraîchisseur

### QC.1

#### Solution

Le graphe du DRS2.2 démarre dans `Etat_OFF`. Un bouton actionné vaut 1. Les trois dernières lignes illustrent les arrêts possibles lorsque le bouton de marche est relâché.

```text
Passage                               BP_ON   BP_OFF   ARU
───────────────────────────────────   ─────   ──────   ───
Arrêt → marche                            1        0     0
Marche → arrêt normal                     0        1     0
Marche → arrêt d’urgence                  0        0     1
Marche → arrêt par les deux boutons       0        1     1
```

Dans `Etat_ON`, les deux commandes `KM_Ext` et `KM_Raf` sont initialement à 0. Les demi-largeurs d’hystérésis valent 1 °C autour de 20 °C pour l’extracteur et 3 °C autour de 24 °C pour le rafraîchisseur.

```text
Commande              Condition de transition                   Seuil
────────────────────  ────────────────────────────────────────  ─────────
Extracteur 0 → 1      temperature > consigne_ext + epsilon_ext  T > 21 °C
Extracteur 1 → 0      temperature < consigne_ext - epsilon_ext  T < 19 °C
Rafraîchisseur 0 → 1  temperature > consigne_raf + epsilon_raf  T > 27 °C
Rafraîchisseur 1 → 0  temperature < consigne_raf - epsilon_raf  T < 21 °C
```

**Tant qu’aucune condition de transition n’est satisfaite, chaque appareil conserve son état.** L’extracteur fonctionne donc encore quand le rafraîchisseur vient le renforcer.

### QC.2

#### Solution

**La mise en marche** exige une impulsion sur `BP_ON`, sans demande d’arrêt normal ni d’arrêt d’urgence.

$$M=\mathrm{BP\_ON}\land\neg\mathrm{BP\_OFF}\land\neg\mathrm{ARU}$$

**L’arrêt** intervient si l’un ou l’autre des boutons d’arrêt est actionné.

$$A=\mathrm{BP\_OFF}\lor\mathrm{ARU}$$

L’arrêt est prioritaire même si le bouton de marche reste enfoncé. Après le démarrage, le système reste en marche quand on relâche `BP_ON`.

## Partie D — Contrôle de la température de la pièce

### QD.1

#### Solution

Sur le DTS2.5, la sonde présente environ 1 000 Ω à 0 °C et 1 230 Ω à 50 °C. On en déduit l’ordonnée à l’origine et la pente du modèle affine.

$$
\begin{aligned}
B&=1\,000\ \Omega\\
A&=\frac{R_2-R_1}{\theta_2-\theta_1}\\
A&=\frac{1\,230-1\,000}{50-0}\ \Omega/{}^\circ\mathrm{C}\\
A&=4{,}6\ \Omega/{}^\circ\mathrm{C}.
\end{aligned}
$$

Avec $\theta$ en degrés Celsius et $R$ en ohms, la relation est

$$\boxed{R(\theta)=4{,}6\,\theta+1\,000}$$

Pour un courant de 20,3 mA sous 24 V, la loi d’Ohm puis l’inversion de la relation donnent

$$
\begin{aligned}
R&=\frac{U}{I}\\
R&=\frac{24}{0{,}0203}\ \Omega\\
R&\approx1\,182{,}3\ \Omega.
\end{aligned}
$$

$$
\begin{aligned}
\theta&=\frac{R-B}{A}\\
\theta&\approx\frac{1\,182{,}3-1\,000}{4{,}6}\,^\circ\mathrm{C}\\
\theta&\approx39{,}6\,^\circ\mathrm{C}.
\end{aligned}
$$

**La température du local est voisine de 40 °C.**

### QD.2

#### Solution

En partie D, l’API V350 reçoit l’autorisation de réguler dès 27 °C. Cette température de déclenchement est distincte de la consigne du thermostat.

Le thermostat fixe la consigne à l’entrée positive du comparateur. La sonde d’ambiance renvoie la température mesurée à son entrée négative. Le DRS2.3 se complète ainsi.

```text
Consigne du       +      Correcteur de
thermostat ──────► Σ ──► l’API V350 ──► Climatiseur ──► Local ──┬──► θ
                 − ▲                                            │
                   └────────── Sonde d’ambiance ◄───────────────┘
```

**Le correcteur agit sur le climatiseur en fonction de l’écart** entre la consigne et la température mesurée.

$$e=\theta_{\mathrm{consigne}}-\theta_{\text{mesurée}}$$

### QD.3

#### Solution

**On choisit le paramétrage n° 3**, qui correspond à un correcteur proportionnel-intégral (PI).

$$
\begin{aligned}
K_p&=1\\
K_i&=0{,}001\\
K_d&=0
\end{aligned}
$$

Les quatre simulations du DTS2.6 ont la même consigne de 22 °C et le même gain proportionnel. Après le démarrage du climatiseur vers 1 500 s, elles se distinguent par leur retour à la consigne.

- **N° 1.** Sans action intégrale, la température se stabilise légèrement au-dessus de 22 °C. Une erreur statique persiste.
- **N° 2.** Avec un gain intégral de 0,01, dix fois celui du n° 3, la température descend vers 21 °C. Le rafraîchisseur s’arrête et la température remonte.
- **N° 3.** La température rejoint 22 °C vers 2 000 s et s’y maintient, sans oscillation visible.
- **N° 4.** À gains proportionnel et intégral identiques au n° 3, l’action dérivée de gain 100 ralentit ici l’approche de la consigne.

### QD.4

#### Solution

Les commutateurs assurent le transfert des résultats des Q.RAD et leur fournissent une partie de leur alimentation par les câbles Ethernet (PoE). L’ASI en ligne régule la tension et, en cas de coupure, la batterie prend le relais sans interruption. Dans le modèle de QB.3, l’ASI de 10 kW et l’option de 3 610 VAh couvrent les 15 min prévues pour terminer les traitements et sauvegarder les résultats sur le serveur local.

En fonctionnement normal, l’extracteur utilise d’abord l’air plus frais du garage. Le rafraîchisseur intervient ensuite. Avec le réglage n° 3, la température se stabilise vers 22 °C, sous la limite de 40 °C des appareils les plus sensibles. Les auxiliaires de refroidissement restent alimentés par le secteur, ce qui impose de vérifier la tenue thermique pendant une coupure.

**La sauvegarde pendant la coupure suppose que le serveur et sa liaison avec les radiateurs restent opérationnels et que la température demeure admissible.** Si seuls les commutateurs sont secourus, comme l’indique la mise en situation, le serveur peut s’arrêter. Les résultats sauvegardés peuvent être transmis à Carnot Computing pendant la coupure si la liaison externe reste disponible, ou après son rétablissement.

## Bilan

Le Q.RAD valorise la chaleur des calculs. L’amélioration du vitrage réduit de **37 %** la consommation journalière étudiée et limite le temps passé à haute fréquence. À volume fixé, **l’alliage d’aluminium** minimise l’empreinte du dissipateur.

Pour la baie, **7 commutateurs** desservent les 312 radiateurs de la partie spécifique. Le maintien du service repose sur une ASI adaptée à la puissance réévaluée, une capacité de **3 610 VAh** et une régulation de température par le **correcteur n° 3**.
