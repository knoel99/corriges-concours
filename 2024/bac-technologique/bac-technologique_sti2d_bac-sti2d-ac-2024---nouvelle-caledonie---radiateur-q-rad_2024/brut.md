# Bac technologique STI2D — Bac STI2D AC 2024 - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/56b7a6451575db3acbd7f3573c0c74cf45e55bac#diff-37ff9c00162e80b7b4978b3d29f1c7b8945a50a41d9a41cac831d0f3f77c9d1b) |

## Présentation du sujet

L’épreuve dure quatre heures. La partie commune (12 points, 2 h 30 indicatives) étudie le radiateur numérique Q.RAD, sa commande et l’intérêt énergétique et économique de la récupération de chaleur. La partie spécifique Architecture et Construction (8 points, 1 h 30 indicative) étudie l’aménagement d’un terrarium dans un logement. Les deux parties sont indépendantes et se traitent sur des copies séparées, avec les documents réponses.

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1

#### Solution

- **Pilier environnemental.** La chaleur des processeurs est récupérée pour chauffer les logements. Le calcul déporté réduit les besoins de refroidissement en centre de données et le recours à un chauffage séparé.
- **Pilier économique.** La société vend la puissance de calcul, facturée 0,25 €/h dans le DT1.1, et rembourse à l’occupant l’électricité consommée par le radiateur.
- **Pilier social.** L’occupant bénéficie d’une chaleur douce et silencieuse, avec un réglage sur écran tactile ou à distance. Les entreprises et centres de recherche disposent d’une offre de calcul accessible à moindre coût.

### Q1.2

#### Solution

| Critère du DR1.1 | Q.RAD | Radiateur basse consommation | Justification |
|---|:---:|:---:|---|
| Puissance | + | - | 500 W contre 1 500 W. Une puissance installée plus faible est favorable pour un local qu’elle suffit à chauffer. |
| Chaleur douce | = | = | Les deux appareils procurent une chaleur douce. |
| Pilotage à distance | = | = | Disponible pour le Q.RAD et indiqué comme courant pour les radiateurs à inertie. |
| Surface moyenne chauffée | + | - | Milieux des plages annoncées de 14 à 27 m² et de 15 à 19 m², soit 20,5 m² et 17 m². |
| Économies d’énergie | + | - | La récupération valorise l’énergie du calcul pour le chauffage. Le remboursement supprime en plus la dépense d’électricité du Q.RAD pour l’occupant. |
| Prix d’achat | - | + | 4 000 € contre 400 à 2 000 €. |

**Le Q.RAD offre une chaleur douce et pilotable, avec une surface moyenne annoncée supérieure et un coût d’usage remboursé. Son prix d’achat est plus élevé.** Une comparaison des kWh consommés à confort identique demanderait des mesures dans les mêmes conditions.

### Q1.3

#### Solution

Sur le DR1.2, inscrire **processeurs** pour « convertir » et **dissipateur thermique** pour « transmettre ». Les processeurs dégagent de la chaleur en fonctionnant et le dissipateur transfère cette chaleur vers la pièce.

### Q1.4

#### Solution

| Liaison de la chaîne de puissance | Nature de la puissance |
|---|---|
| Réseau électrique → Alimenter | Électrique |
| Alimenter → Distribuer | Électrique |
| Distribuer → Convertir | Électrique |
| Convertir → Transmettre | Thermique |
| Transmettre → Agir sur le local | Thermique |

Les quatre cases à pointer sur le DR1.2 se remplissent de gauche à droite par **électrique, électrique, électrique, thermique**. Le flux d’information et les ordres relèvent de la chaîne d’information.

### Q1.5

#### Solution

C’est une **innovation de rupture**. Le système réunit deux services, le chauffage des locaux et le calcul informatique vendu à des clients. Il déplace une partie des serveurs vers les lieux qui ont besoin de leur chaleur. Leur fonctionnement fournit alors une chaleur utile et les revenus du calcul permettent le remboursement de l’électricité à l’occupant.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1

#### Solution

Les réglages du bloc « Conduction 1 » de « Mur 2 » dans le DT1.5 sont les suivants.

| Paramètre | Expression du simulateur | Unité |
|---|---|---|
| Surface du mur | `long_mur*haut_mur` | m² |
| Épaisseur du béton | `larg_beton` | m |
| Conductivité thermique du béton | `coef_cond_beton` | W·m⁻¹·K⁻¹ |

### Q2.2

#### Solution

Pour le bloc « Conduction 1 » de la fenêtre, la surface est le produit de la hauteur par la largeur.

$$S_{\text{fenêtre}}=h_{\text{fenêtre}}\,l_{\text{fenêtre}}$$

$$\boxed{S_{\text{fenêtre}}=1{,}87\ \mathrm{m^2}}$$

Reporter **1,87 m²** dans « Surface » et **0,04 m** dans « Épaisseur ». Le champ de conductivité porte le paramètre `coef_cond`.

### Q2.3

#### Solution

D’après le DT1.7, la température extérieure varie d’environ 3,5 à 20 °C. La température intérieure varie bien moins, entre environ 18 et 20 °C. Elle est généralement supérieure à la température extérieure. Les deux courbes se rapprochent vers 15 à 17 h. La température intérieure reste proche de la consigne du graphe, lue vers 19 °C. Elle est en dessous en début et en fin de journée et la dépasse légèrement l’après-midi. Elle n’approche la cible de **19,5 °C** annoncée dans le texte que durant la période la plus douce.

En régime permanent, on note $T_1$ et $T_2$ les températures des deux faces d’une même vitre du double vitrage (DT1.5). À écart de température donné entre ces faces, le flux thermique par conduction dépend de la conductivité $\lambda$, de la surface $S$ et de l’épaisseur $e$.

$$|\Phi|=\frac{\lambda S}{e}\,|T_1-T_2|$$

| Paramètre du DR1.3 | Sens | Justification |
|---|:---:|---|
| Conductivité thermique | - | Un matériau moins conducteur laisse passer moins de chaleur. |
| Épaisseur | + | Une vitre plus épaisse présente davantage de résistance thermique. |
| Surface | - | Une surface vitrée plus faible réduit le flux total à travers la fenêtre. |

### Q2.4

#### Solution

On lit les deux températures, puis on calcule l’écart.

$$\varepsilon=\theta_c-\theta_a$$

Le DR1.4 teste les seuils dans l’ordre décroissant. À chaque « non », passer au test suivant.

| Test dans le DR1.4 | Fréquence si « oui » |
|---|---:|
| $\varepsilon>2\,°\mathrm C$ | $100\,\%$ de $F_{\max}$ |
| $\varepsilon>1\,°\mathrm C$ | $80\,\%$ de $F_{\max}$ |
| $\varepsilon>0{,}5\,°\mathrm C$ | $60\,\%$ de $F_{\max}$ |

Le dernier « non » mène à **40 % de $F_{\max}$** pour tout $\varepsilon\leq 0{,}5\,°\mathrm C$, cas qui inclut une ambiance au-dessus de la consigne. Le DR1.4 donne cette branche finale sans autre test.

### Q2.5

#### Solution

Les températures ambiantes sont lues sur la courbe pointillée du DR1.5. Les températures désirées se lisent sur la courbe en trait plein.

| Heure | 6 h 15 | 6 h 45 | 7 h 15 | 7 h 45 | 8 h | 8 h 30 | 9 h | 9 h 30 | 10 h 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Désirée (°C) | 16,5 | 19,5 | 19,5 | 19,5 | 19,5 | 19,5 | 16,5 | 16,5 | 16,5 |
| Ambiante (°C, environ) | 16,3 | 16,3 | 17,2 | 18,5 | 19,0 | 19,5 | 19,7 | 19,4 | 17,5 |
| $\varepsilon$ (°C, environ) | 0,2 | 3,2 | 2,3 | 1,0 | 0,5 | 0,0 | −3,2 | −2,9 | −1,0 |
| Fréquence (% de $F_{\max}$) | 40 | 100 | 100 | 60 | 40 | 40 | 40 | 40 | 40 |

À 6 h 45, la hausse de la consigne impose le passage de 40 à 100 %. Pour la consigne de 19,5 °C, les températures ambiantes de 17,5 °C, 18,5 °C et 19,0 °C marquent respectivement les bascules à 80, 60 et 40 %, vers 7 h 20, 7 h 45 et 8 h. Le saut de consigne de 9 h laisse la commande à 40 %.

```text
100 %            +------+
 80 %            |      +----+
 60 %            |           +--+
 40 %   ---------+              +------------------------------------
        6 h         7 h         8 h         9 h        10 h        11 h
```

**Le palier à 40 % est utilisé le plus longtemps**, pendant environ 3 h 45 au total.

### Q2.6

#### Solution

Pour un radiateur, la puissance moyenne vaut 0,425 kW. L’énergie de calcul s’obtient en multipliant la puissance moyenne par le temps de fonctionnement.

$$E=P_{\mathrm{moy}}t$$

L’application numérique est $0{,}425\times 5\,000$, en kilowattheures.

$$\boxed{E=2\,125\ \mathrm{kWh}}$$

Pour une consommation moyenne de $10\ \mathrm{kWh}$ par jour, le nombre de jours est le quotient suivant.

$$n=\frac{E}{E_{\mathrm{jour}}}$$

$$\boxed{n=212{,}5\ \text{jours}}$$

La réalisation s’achève **au cours du 213ᵉ jour**.

### Q2.7

#### Solution

Le masque est **255.255.255.0**. Pour le réseau 192.168.23.0/24, les deux adresses réservées sont **192.168.23.0** (adresse du réseau) et **192.168.23.255** (diffusion).

$$N_{\mathrm{utilisables}}=2^8-2$$

On peut donc adresser **254 machines au maximum**, ce qui suffit pour les **240 radiateurs**.

| Octet de l’adresse source du DT1.8 | Calcul en base 10 | Valeur |
|---|---|---:|
| `C0` | $12\times16+0$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0\times16+0$ | 0 |
| `16` | $1\times16+6$ | 22 |

L’adresse source de la **trame d’exemple** est **192.168.0.22**. Le troisième octet vaut 0 dans cette trame et 23 dans le plan d’adressage du parc.

### Q2.8

#### Solution

Le champ `wattmeter pulses count` contient **`00 00 07 62`**, soit **`0x00000762`**.

$$N_{\mathrm{impulsions}}=7\times16^2+6\times16+2$$

$$N_{\mathrm{impulsions}}=1\,890$$

Le relevé de cette journée donne l’énergie suivante.

$$E_{\mathrm{nouvelle}}=\frac{N_{\mathrm{impulsions}}}{300}\ \mathrm{kWh}$$

La nouvelle consommation moyenne est **6,3 kWh/jour**. Le gain se calcule par rapport aux 10 kWh/jour initiaux.

$$g_E=\frac{10-6{,}3}{10}$$

$$\boxed{g_E=37\,\%}$$

### Q2.9

#### Solution

Dans le DT1.9, il faut regarder la zone située au-dessus du seuil de conductivité de $100\ \mathrm{W\,m^{-1}\,°C^{-1}}$ (seuil inclus) et à gauche du prix de 10 €/kg. Les trois familles visées sont **les alliages d’aluminium, de magnésium et de cuivre**. L’étiquette du cuivre chevauche la limite de prix et le DT1.10 ne fournit aucun tarif. On retient donc le cuivre sous réserve de choisir un alliage à moins de 10 €/kg.

### Q2.10

#### Solution

Pour un volume $V$ de 2,5 dm³, la masse se calcule avec la masse volumique $\rho$. L’empreinte $I$ se déduit du facteur massique $a$ du DT1.10.

$$m=\rho V$$

$$I=am$$

| Alliage | Masse (kg) | Facteur (kg de CO₂ par kg d’alliage) | Empreinte pour le dissipateur (kg de CO₂) |
|---|---:|---:|---:|
| Aluminium | 6,75 | 12,5 | 84,4 |
| Magnésium | 4,50 | 23,5 | 105,8 |
| Cuivre | 22,25 | 5,3 | 117,9 |

**L’alliage d’aluminium présente l’empreinte carbone la plus faible pour le volume demandé.**

### Q2.11

#### Solution

- **Logements neufs.** Une bonne isolation diminue les besoins de chaleur. Un Q.RAD de 500 W a davantage de chances de suffire et consomme moins pour chauffer. La moindre demande de chaleur peut aussi réduire la durée de calcul à haute fréquence.
- **Logements anciens.** La récupération de chaleur est intéressante là où le chauffage fonctionne longtemps. Il faut vérifier que 500 W compensent les déperditions de la pièce. Une rénovation thermique ou un chauffage d’appoint peut être nécessaire.
- **Autres bâtiments.** Des bureaux, des établissements scolaires, des bibliothèques ou des bâtiments municipaux peuvent en bénéficier si leurs besoins de chaleur et leur connexion permettent de valoriser le calcul déporté.

## Partie A — Comment mettre en œuvre et étudier la structure du terrarium ?

### QA.1

#### Solution

Le DTS2.2 donne une épaisseur de substrat de 12 à 18 cm pour les vivaces sauvages. On retient **18 cm**, valeur reprise au DRS2.2. Le muret offre une hauteur disponible de 50 cm. La membrane a une épaisseur négligée.

$$e_{\text{végétale}}=\bigl[50-(18+5+10)\bigr]\,\mathrm{cm}$$

La couche végétale a **17 cm** d’épaisseur. Le détail du DRS2.1 se complète avec l’ordre suivant, du dessus vers le plancher porteur.

| Couche | Épaisseur |
|---|---:|
| Couche végétale | 17 cm |
| Substrat | 18 cm |
| Billes d’argile drainantes | 5 cm |
| Membrane d’étanchéité, relevée aux bords | Négligée |
| Isolant thermique | 10 cm |
| **Hauteur totale au-dessus du plancher** | **50 cm** |

### QA.2

#### Solution

Les cotes intérieures du sol, lues dans le plan du DTS2.1, sont **2,30 m** et **2,73 m**. La cote de 2,80 m inclut les 7 cm du muret.

$$S=L_{\mathrm{int}}\,l_{\mathrm{int}}$$

$$S=2{,}30\times2{,}73\ \mathrm{m^2}$$

Reporter **6,279 m²**, soit **6,28 m²** à deux décimales, dans la cinquième colonne du DRS2.2.

### QA.3

#### Solution

Pour la couche végétale, de masse surfacique $\mu$, puis pour les couches de masse volumique $\rho$ et d’épaisseur $e$, on utilise les expressions suivantes.

$$m_{\text{végétale}}=\mu S$$

$$m_{\mathrm{couche}}=\rho e S$$

On calcule le poids avec $g=9{,}81\ \mathrm{N\,kg^{-1}}$. La division par $1\,000$ convertit les newtons en kilonewtons.

$$P=mg$$

| Élément | Calcul de la masse (kg) | Masse (kg) | Poids (kN) |
|---|---|---:|---:|
| Couche végétale | $250\times6{,}279$ | 1 569,75 | 15,40 |
| Substrat | $1\,400\times0{,}180\times6{,}279$ | 1 582,31 | 15,52 |
| Billes d’argile | $300\times0{,}050\times6{,}279$ | 94,19 | 0,92 |
| Membrane d’étanchéité | Négligée | Négligée | Négligé |
| Isolant | $20\times0{,}100\times6{,}279$ | 12,56 | 0,12 |
| **Total calculé avant arrondi** | | **3 258,80** | **31,97** |

### QA.4

#### Solution

Pour la grande portée $l_y$ de 6,00 m, le DTS2.3 donne des déplacements verticaux extrêmes d’environ −0,00860 m sans le terrarium et −0,01394 m avec le terrarium. La flèche maximale se compare en valeur absolue.

$$f_{\mathrm{adm}}=\frac{L}{200}$$

$$f_{\mathrm{adm}}=\frac{6\,000}{200}\ \mathrm{mm}$$

| Cas, grande portée $l_y$ | Flèche maximale (mm) | Flèche admissible (mm) |
|---|---:|---:|
| Sans terrarium | 8,60 | 30 |
| Avec terrarium | 13,94 | 30 |

$$\boxed{13{,}94\ \mathrm{mm}<30\ \mathrm{mm}}$$

**La flèche est admissible avec le terrarium.**

### QA.5

#### Solution

Sur les diagrammes d’isocontraintes normales du DTS2.3, prendre le plus grand module de contrainte de flexion pour chacun des cas de la grande portée.

| Cas, grande portée $l_y$ | Contrainte maximale de flexion (MPa) | Contrainte admissible (MPa) |
|---|---:|---:|
| Sans terrarium | 8,14 | 15 |
| Avec terrarium | 14,03 | 15 |

$$\boxed{14{,}03\ \mathrm{MPa}<15\ \mathrm{MPa}}$$

**La contrainte de flexion est admissible avec le terrarium.**

## Partie B — Comment calculer la consommation d’énergie en fonction des lampes utilisées dans le logement ?

### QB.1

#### Solution

Le point froid est à **27 °C**. La ligne correspondante du DTS2.4 donne un éclairement de **1 600 lx**. Pour un éclairement moyen $E$ sur la surface $S$, le flux lumineux à fournir est le suivant.

$$\Phi_{\mathrm{lum}}=ES$$

$$\Phi_{\mathrm{lum}}=10\,046{,}4\ \mathrm{lm}$$

Une lampe fournit $4\,327\ \mathrm{lm}$. Dans le modèle où tout ce flux éclaire la surface utile, le rapport vaut

$$\frac{\Phi_{\mathrm{lum}}}{\Phi_{\mathrm{lampe}}}\approx 2{,}32$$

Il faut donc **au moins trois lampes** d’après ce modèle.

### QB.2

#### Solution

Pour obtenir 27 °C, le DTS2.4 indique une distance lampe–animal de **1,35 m**. Le point froid est pris au niveau du sol du terrarium, à 0,50 m du plancher du logement. La hauteur sous plafond lue sur la coupe A-A est de **2,50 m**.

$$d_{\mathrm{suspension}}=H_{\text{pièce}}-h_{\mathrm{sol}}-d_{\mathrm{lampe,animal}}$$

$$\boxed{d_{\mathrm{suspension}}=0{,}65\ \mathrm m}$$

### QB.3

#### Solution

Les cinq lampes de 38,4 W représentent une puissance totale de **192 W**. Sur une année de 365 jours, elles fonctionnent **8 760 h**.

$$E_{\mathrm{annuelle}}=5P_{\mathrm{lampe}}\,t_{\mathrm{annuel}}$$

$$\boxed{E_{\mathrm{annuelle}}=1\,681\,920\ \mathrm{Wh}}$$

Cette énergie vaut **1 681,92 kWh**. Au tarif de 0,1765 € par kWh, le coût de l’éclairage s’obtient par le produit suivant.

$$C=1\,681{,}92\times0{,}1765\ \text{euros}$$

$$\boxed{C\approx 296{,}86\ \text{euros par an}}$$

## Partie C — Comment déterminer s’il y a de la condensation sur les parois du logement ?

### QC.1

#### Solution

L’air du terrarium est à **30 °C**, avec **80 % d’humidité relative**. Sur le DRS2.4, on croise l’isotherme de 30 °C avec la courbe à 80 %. On descend à teneur en vapeur d’eau constante jusqu’à la courbe de saturation à 100 %, puis on lit l’isotherme correspondante.

$$\boxed{T_{\text{rosée}}\approx 26\,°\mathrm C}$$

### QC.2

#### Solution

Le DTS2.5 donne **$R_{\mathrm{verre}}=0{,}0455\ \mathrm{m^2\,K\,W^{-1}}$**. Les deux résistances superficielles s’ajoutent à celle du verre, en série.

$$R_{\mathrm{tot}}=R_{\mathrm{si}}+R_{\mathrm{verre}}+R_{\mathrm{se}}$$

$$\boxed{R_{\mathrm{tot}}=0{,}3055\ \mathrm{m^2\,K\,W^{-1}}}$$

On oriente le flux du terrarium vers le bureau.

$$\varphi=\frac{T_{\mathrm{terrarium}}-T_{\mathrm{bureau}}}{R_{\mathrm{tot}}}$$

$$\boxed{\varphi\approx 36{,}0\ \mathrm{W\,m^{-2}}}$$

| Position du DRS2.5 | Calcul | Température |
|---|---|---:|
| Air du terrarium | Donnée | 30 °C |
| Face du verre côté terrarium | $T_{\mathrm{terrarium}}-R_{\mathrm{si}}\varphi$ | **25,3 °C** |
| Face du verre côté bureau | $T_{\mathrm{bureau}}+R_{\mathrm{se}}\varphi$ | **23,7 °C** |
| Air du bureau | Donnée | 19 °C |

### QC.3

#### Solution

$$T_{\mathrm{surface,\,terrarium}}<T_{\text{rosée}}$$

La face du verre côté terrarium est à environ 25,3 °C et l’air humide y atteint la saturation vers 26 °C. **Il y a donc un risque de condensation sur la face côté terrarium.**

## Partie D — Conclusion

### QD.1

#### Solution

Le plancher respecte les deux critères mécaniques avec le terrarium. Les cinq lampes retenues par le propriétaire dépassent le minimum de trois calculé en B.1. Suspendues à 65 cm sous le plafond, elles respectent la distance requise au point froid (B.2). Leur fonctionnement continu coûte **environ 297 € d’électricité par an**. La face intérieure du verre se trouve sous le point de rosée.

**L’aménagement est techniquement envisageable à condition de traiter la condensation**, par exemple en augmentant la résistance thermique de la cloison vitrée pour relever la température de sa face côté terrarium. Le coût calculé correspond à l’éclairage annuel.

## Bilan

Le Q.RAD valorise la chaleur du calcul déporté. L’amélioration de l’isolation réduit la consommation du radiateur, de 10 à 6,3 kWh/jour dans le relevé étudié. Pour le terrarium, la flèche et la contrainte de flexion sont admissibles, l’éclairage retenu revient à environ 297 € par an et la comparaison au point de rosée met en évidence la condensation côté terrarium.
