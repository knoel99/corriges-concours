# Bac technologique STI2D — Corrigé — bac STI2D 2I2D AC 2025 - Bateau nettoyeur 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/387c1eda223c0a1c1d6e07fd37bec615845e9e83#diff-57f69d86dacdf29d0be0a4df99293e9042f4f5733718d748e900270da41f99ea) |

## Présentation du sujet

Le Manta est un projet de bateau-usine qui collecte, trie et valorise les déchets plastiques en mer. L’épreuve de 2I2D dure **4 h** et comporte **35 questions** réparties en deux parties indépendantes.

- La **partie commune** (12 points, 2 h 30) étudie l’effet de la dépollution, le débit de collecte, le coût de l’énergie et le choix du matériau de la coque.
- La **partie spécifique Architecture et construction** (8 points, 1 h 30) vérifie l’accessibilité et la tenue de la passerelle, puis le confort thermique de la cabine du capitaine.

## Partie commune — Le bateau nettoyeur des mers

Le projet vise à retirer 500 tonnes de déchets plastiques des océans chaque année en limitant la consommation de fioul du navire.

## Partie 1 — Comment agir durablement sur la dépollution des océans ?

### Q1.1

#### Solution

Le DT1 donne deux arguments pour chacun des **trois piliers du développement durable**.

| Pilier | Premier argument | Deuxième argument |
|---|---|---|
| Économique | La pollution plastique coûte environ 13 milliards d’euros au tourisme et à la pêche. | À l’horizon 2040, le risque financier pour les entreprises et les États est estimé à 670 milliards de dollars américains par an. |
| Social | Une personne ingère ou inhale environ 121 000 microparticules de plastique par an. | La pollution compromet l’accès à l’eau potable et la lutte contre les maladies dans les communautés les moins équipées. |
| Environnemental | La pollution plastique touche 3 800 espèces animales. | Elle cause la mort d’environ 1,5 million d’animaux par an. |

### Q1.2

#### Solution

Le débit de rejet $D$ est de 17 tonnes par minute. Une année de 365 jours compte 525 600 minutes. Sur cette durée $t$, la masse rejetée vaut

$$M_{\mathrm{rejets}}=Dt$$

$$M_{\mathrm{rejets}}=17\times525\,600\ \mathrm t$$

$$\boxed{M_{\mathrm{rejets}}=8\,935\,200\ \mathrm{t}}$$

L’objectif de collecte est de 500 tonnes sur la même période. Sa part dans les rejets annuels est

$$r=\frac{M_{\mathrm{objectif}}}{M_{\mathrm{rejets}}}$$

$$r=\frac{500}{8\,935\,200}\simeq 0{,}000056$$

$$\boxed{r\simeq 0{,}0056\,\%}$$

### Q1.3

#### Solution

Le DT2 demande de **sensibiliser les populations** en recevant du public à quai, de **naviguer en haute mer** en consommant peu et de **limiter l’empreinte carbone** par la voile et la production d’électricité à bord. La mise en situation précise que le Manta doit aussi **accueillir des scientifiques** pour localiser, quantifier et caractériser les nappes de déchets. Le laboratoire figure sur le DT3.

### Q1.4

#### Solution

**La collecte agit localement, mais sa part dans les rejets mondiaux reste très faible**, environ 0,006 %. Les mesures scientifiques aident à cibler les interventions. Les activités pédagogiques à quai et la diffusion de procédés de traitement peuvent réduire les rejets à la source. Le Manta associe donc action corrective et prévention.

## Partie 2 — En quoi les 4 modes de collecte permettent une récupération suffisante des déchets ?

### Q2.1

#### Solution

Le DT4 distingue quatre moyens complémentaires.

- Les **tapis roulants inclinés** remontent les déchets entre les coques.
- Les **filets de surface** traînés à l’arrière collectent les déchets flottants sur 58 m de largeur et jusqu’à 1 m de profondeur.
- La **grue arrière** extrait les gros débris.
- Les **deux bateaux Mobula** interviennent dans les zones étroites ou peu profondes, y compris pour récupérer des hydrocarbures.

### Q2.2

#### Solution

Le sujet donne un facteur de conversion $k$ de 1,857 km/h par nœud. Pour une vitesse de collecte $v_{\mathrm{nd}}$ de 2,5 nœuds, on obtient

$$V_C=k\,v_{\mathrm{nd}}$$

$$V_C=1{,}857\times2{,}5\ \mathrm{km\,h^{-1}}$$

$$\boxed{V_C\simeq 4{,}64\ \mathrm{km\,h^{-1}}}$$

L’envergure $L_m$ de 58 m correspond à 0,058 km. En une heure, les filets parcourent 4,6425 km. La surface balayée par heure vaut

$$S_R=L_m V_C$$

$$S_R=0{,}058\times4{,}6425\ \mathrm{km^2\,h^{-1}}$$

$$\boxed{S_R\simeq 0{,}269\ \mathrm{km^2\,h^{-1}}}$$

### Q2.3

#### Solution

Pour les seuls filets, la masse collectée pendant une heure est le produit de la densité surfacique de 250 kg/km² par l’aire balayée, arrondie à 0,269 km².

$$M_h=\sigma_d S_R\times 1\ \mathrm h$$

$$M_h\simeq 250\times0{,}269\times1\ \mathrm{kg}$$

$$\boxed{M_h\simeq 67{,}3\ \mathrm{kg}}$$

Le DT4 indique 20 heures de collecte par jour. Les 67,25 kg collectés en une heure, avant arrondi au dixième, conduisent à la masse journalière suivante.

$$M_j=\sigma_d S_R\times 20\ \mathrm h$$

$$M_j\simeq\frac{67{,}25\times20}{1\,000}\ \mathrm t$$

$$\boxed{M_j\simeq 1{,}345\ \mathrm t}$$

Le calcul sans arrondi intermédiaire donne 1,346325 t, soit également **environ 1,35 t par jour**.

### Q2.4

#### Solution

Sur le DR1, la verticale issue de **22 h** coupe la droite de traitement. L’horizontale menée de ce point à l’axe des masses donne **environ 1,75 t**. Les deux traits de construction restent apparents.

```text
Masse traitée (t)
                          /
1,75 ├··················●
     │                / ⋮
     │              /   ⋮
     └──────────────────┴──── Durée (h)
                        22
```

Les quatre moyens réunis rapportent 1,70 t par jour, filets compris. **L’unité peut traiter toute la collecte journalière**, avec une marge d’environ 50 kg.

### Q2.5

#### Solution

Le DT4 prévoit 300 jours de collecte par an. Avec une masse journalière totale de 1,70 t, la masse annuelle récoltée est

$$M_{\mathrm{tot}}=N_{\mathrm{jours}}\,M_{\mathrm{tdr}}$$

$$M_{\mathrm{tot}}=300\times1{,}70\ \mathrm t$$

$$\boxed{M_{\mathrm{tot}}=510\ \mathrm t}$$

Le traitement quotidien étant suffisant, **l’objectif annuel de 500 t est réalisable**, avec une marge de 10 t.

## Partie 3 — Comment quantifier et qualifier la rentabilité des équipements de production d’énergie renouvelable sur le Manta ?

### Q3.1

#### Solution

Pendant les 6 h d’ensoleillement, les panneaux délivrent en moyenne 110 kW. L’énergie produite sur une journée type vaut

$$E_{\mathrm{PV},j}=P_{\mathrm{moy}}\,t_{\mathrm{soleil}}$$

$$E_{\mathrm{PV},j}=110\times6\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV},j}=660\ \mathrm{kWh}}$$

### Q3.2

#### Solution

Pour les 21 journées du transit, l’énergie à inscrire dans la dernière case de la ligne « Panneaux photovoltaïques » du DR2 est

$$E_{\mathrm{PV}}=N_{\mathrm{jours}}\,E_{\mathrm{PV},j}$$

$$E_{\mathrm{PV}}=21\times660\ \mathrm{kWh}$$

$$\boxed{E_{\mathrm{PV}}=13\,860\ \mathrm{kWh}}$$

### Q3.3

#### Solution

Les deux lignes à compléter dans le DR2 se lisent sur le diagramme du DT3. La puissance indiquée pour les éoliennes est celle de la paire.

| Équipement | Puissance maximale disponible | Taux de disponibilité |
|---|---:|---:|
| Éoliennes à axe vertical | **12 kW** | **25 %** |
| Hydrogénérateurs | **160 kW** | **83 %** |

### Q3.4

#### Solution

Pour un taux de disponibilité de $d$ pour cent, la puissance réellement disponible est

$$P_{\mathrm{dispo}}=P_{\max}\frac{d}{100}$$

| Équipement | Calcul en kW | Puissance disponible |
|---|---:|---:|
| Éoliennes | 12 × 0,25 | **3 kW** |
| Hydrogénérateurs | 160 × 0,83 | **132,8 kW**, soit **133 kW** à l’unité près |
| Valorisation des déchets | 57 × 0 | **0 kW** |

### Q3.5

#### Solution

Le transit comporte 21 journées de 20 h de navigation, soit 420 h. Chaque source produit une énergie $E=P_{\mathrm{dispo}}\,t$ sur sa durée de fonctionnement. Avec la puissance des hydrogénérateurs arrondie à 133 kW comme sur le DR2, on obtient le bilan suivant.

| Équipement | Calcul en kW × h | Énergie du transit (kWh) |
|---|---:|---:|
| Panneaux photovoltaïques | 110 × 6 × 21 | 13 860 |
| Éoliennes | 3 × 420 | 1 260 |
| Hydrogénérateurs | 133 × 420 | 55 860 |
| Valorisation des déchets | 0 × 420 | 0 |
| **Total à bord** | | **70 980** |

En conservant 132,8 kW, les hydrogénérateurs fournissent 55 776 kWh et le total atteint **70 896 kWh**. Les deux calculs donnent environ 71 MWh.

### Q3.6

#### Solution

Sans production renouvelable, les générateurs diesel assurent les 110 MWh, soit 110 000 kWh. À 215 g/kWh, la masse de fioul vaut

$$m_{\mathrm{fioul}}=E_{\mathrm{gl}}\,\mathrm{Cons}_{\mathrm{moy}}$$

$$m_{\mathrm{fioul}}=110\,000\times215\ \mathrm g$$

$$m_{\mathrm{fioul}}=23\,650\,000\ \mathrm g$$

La consommation est donc de 23,65 t au prix unitaire de 1 000 €/t. La dépense par transit est donc

$$C_0=m_{\mathrm{fioul}}\,C_{\mathrm{fioul}}$$

$$C_0=23{,}65\times1\,000\ \text{euros}$$

$$\boxed{C_0=23\,650\ \text{euros}}$$

### Q3.7

#### Solution

Pour la suite du sujet, l’énoncé fixe la production embarquée à **72 MWh**. Sa part dans les 110 MWh nécessaires à la propulsion vaut

$$\tau=\frac{E_{\mathrm{emb}}}{E_{\mathrm{gl}}}$$

$$\tau=\frac{72}{110}\simeq 0{,}655$$

$$\boxed{\tau\simeq 65{,}5\,\%}$$

Cette couverture énergétique **se situe dans la plage annoncée de 40 à 75 %**.

### Q3.8

#### Solution

En remplaçant 72 000 kWh de production diesel, les équipements évitent la consommation de 15,48 t de fioul. Avec un prix de 0,001 € par gramme, l’économie vaut

$$\Delta C=E_{\mathrm{emb}}\,\mathrm{Cons}_{\mathrm{moy}}\,C_{\mathrm{fioul}}$$

$$\Delta C=72\,000\times215\times0{,}001\ \text{euros}$$

$$\boxed{\Delta C=15\,480\ \text{euros par transit}}$$

### Q3.9

#### Solution

Pour amortir les 690 000 € investis, le nombre de transits équivalents à effectuer est

$$n=\frac{C_{\mathrm{investissement}}}{\Delta C}$$

$$n=\frac{690\,000}{15\,480}$$

$$n\simeq 44{,}57$$

En supposant que les transits de 21 jours s’enchaînent au même rythme, le temps de retour en années est

$$T=\frac{21n}{365}$$

$$T=\frac{690\,000\times21}{15\,480\times365}$$

$$\boxed{T\simeq 2{,}56\ \mathrm{ans}}$$

Le seuil est atteint après environ 936 jours, au cours du 45e transit. Le délai étant compris entre deux et trois ans, **les investisseurs classent le projet comme « discutable »** selon la grille fournie.

## Partie 4 — Comment choisir les matériaux les plus adéquats pour la construction de la coque ?

### Q4.1

#### Solution

La consigne du DR3 attribue +1 à un avantage et −1 à un inconvénient. Le DT5 renseigne les cinq critères pour chaque matériau. Une masse faible et un entretien limité sont favorables.

| Matériau | Résistance aux chocs | Entretien | Capacité de charge | Recyclabilité | Masse | Total |
|---|---:|---:|---:|---:|---:|---:|
| Bois | −1 | −1 | −1 | +1 | +1 | **−1** |
| Fibre de verre | −1 | −1 | −1 | −1 | +1 | **−3** |
| Aluminium | −1 | −1 | −1 | +1 | +1 | **−1** |
| Acier | +1 | −1 | +1 | +1 | −1 | **+1** |

Le DR3 corrigé porte −1 aux chocs et +1 à l’entretien pour l’acier. Le DT5 indique une très forte résistance aux chocs et un entretien régulier contre la corrosion, d’où **+1 aux chocs et −1 à l’entretien**. Le total reste inchangé.

### Q4.2

#### Solution

**L’acier est retenu pour la coque.** Il obtient le meilleur total, +1. Sa résistance aux impacts convient aux interventions côtières. Sa capacité de charge permet d’embarquer les deux Mobula et de supporter le filet plein. Il se recycle facilement. Ces avantages compensent sa masse élevée et l’entretien nécessaire contre la corrosion.

## Partie spécifique — Architecture et construction

L’accueil du public à quai exige une passerelle accessible et rigide. En mer, l’équipage doit disposer de cabines dont la température peut être maintenue à 22 °C.

## Partie A — Comment rendre accessible le Manta par les utilisateurs et les visiteurs ?

### QA.1

#### Solution

Le DTS1 exige une largeur libre de passage d’au moins **1,40 m**. Le DTS4 indique 1 500 mm, soit 1,50 m. La largeur prévue dépasse le minimum de 10 cm. **Le critère de largeur est respecté.**

### QA.2

#### Solution

Le DTS1 tolère 8 % sur une longueur maximale de 2,00 m et 10 % sur 0,50 m au plus. La passerelle de 7,60 m dépasse ces deux longueurs. La pente maximale applicable est donc **5 %**.

### QA.3

#### Solution

Pour une variation de marée de 0,30 m, le DTS2 donne un dénivelé de 300 mm et une distance horizontale de 7 552 mm. La pente en valeur absolue est le rapport suivant.

$$p_{0{,}30}=\frac{|\Delta z|}{L_{\mathrm{horizontal}}}$$

$$p_{0{,}30}=\frac{300}{7\,552}\simeq 0{,}0397$$

$$\boxed{p_{0{,}30}\simeq 3{,}97\,\%}$$

**La pente est conforme** pour cette marée, car elle reste inférieure à 5 %.

## Partie B — Comment vérifier en déplacement et en contraintes la structure de la passerelle ?

### QB.1

#### Solution

L’axe solidaire du bateau en A autorise la rotation. Les roulettes en B permettent en plus le déplacement horizontal sur le quai. Dans le plan du DRS1, on obtient les choix suivants.

| Appui | Liaison | Symbole | Mouvements libres | Mouvements bloqués |
|---|---|---|---|---|
| A | **Rotule, appui double** | Triangle articulé fixe | $R_z$ | $T_x$ et $T_y$ |
| B | **Appui simple** | Triangle articulé sur rouleaux | $T_x$ et $R_z$ | $T_y$ |

En A, le symbole est le deuxième proposé. Le symbole à rouleaux, absent des choix imprimés pour B sur le DRS1 vierge, est celui de la première case de B sur le DRS1 corrigé.

### QB.2

#### Solution

**Il faut cocher le premier schéma du DRS2.** Le profilé de portée 7,60 m est articulé en A, sur appui simple en B et soumis à une charge verticale descendante uniformément répartie sur toute la portée. Les deux extrémités peuvent tourner.

```text
           charge répartie p
      ↓   ↓   ↓   ↓   ↓   ↓   ↓
    A ●───────────────────────● B
      △                       △
    ─────                    o o
                            ─────
```

### QB.3

#### Solution

Les deux profilés reprennent chacun la moitié de la largeur $\ell$ de 1,50 m, soit 0,75 m. Pour une charge surfacique d’exploitation $p_s$ de 2,0 kN/m², la charge linéique sur chacun vaut

$$q=p_s\,\frac{\ell}{2}$$

$$q=2{,}0\times\frac{1{,}50}{2}\ \mathrm{kN\,m^{-1}}$$

$$\boxed{q=1{,}50\ \mathrm{kN\,m^{-1}}}$$

### QB.4

#### Solution

La charge de calcul à l’état limite ultime est de 3,00 kN/m par profilé. L’expression donnée pour le moment fléchissant est

$$M_f(x)=\frac{p_{\mathrm{ELU}}}{2}\,x(L-x)$$

Pour une portée de 7,60 m et une abscisse $x$ exprimée en mètres, le moment en kN·m vaut

$$M_f(x)=1{,}50\,x(7{,}60-x)$$

Au quart de portée, à 1,90 m de A, on obtient 16,245 kN·m. Par symétrie, le même moment s’exerce aux trois quarts. Les cinq points à placer sur le DRS3 sont les suivants.

| Position | A | Quart | Milieu | Trois quarts | B |
|---|---:|---:|---:|---:|---:|
| $x$ (m) | 0,00 | 1,90 | 3,80 | 5,70 | 7,60 |
| $M_f$ (kN·m) | 0,00 | 16,25 | 21,66 | 16,25 | 0,00 |

```text
Mf (kN·m)
21,66 │                ····●····
      │            ····         ····
16,25 │          ●                   ●
      │       ··                       ··
      │    ··                             ··
      │  ·                                   ·
 0,00 │●─────────┬─────────┬─────────┬─────────●  x (m)
       0        1,90      3,80      5,70      7,60
```

La courbe est une parabole tournée vers le bas, symétrique par rapport à la verticale de mi-portée. Son sommet se situe à 3,80 m de A.

$$M_{f,\max}=\frac{p_{\mathrm{ELU}}L^2}{8}$$

$$M_{f,\max}=\frac{3{,}00\times7{,}60^2}{8}\ \mathrm{kN\,m}$$

$$\boxed{M_{f,\max}=21{,}66\ \mathrm{kN\,m}}$$

### QB.5

#### Solution

Le plat rectangulaire a une largeur de 15 mm et une hauteur de 200 mm. La fibre extrême est à la distance $y=h/2$, soit 100 mm de l’axe neutre. Le moment quadratique vaut

$$I_{Gz}=\frac{bh^3}{12}$$

$$I_{Gz}=\frac{15\times200^3}{12}\ \mathrm{mm^4}$$

$$I_{Gz}=10^7\ \mathrm{mm^4}$$

Avec le moment de $22\times10^6\ \mathrm{N\,mm}$ imposé pour cette question, la contrainte maximale en valeur absolue est

$$\sigma_{\max}=\frac{M_{f,\max}\,y}{I_{Gz}}$$

$$\sigma_{\max}=\frac{22\times10^6\times100}{10^7}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma_{\max}=220\ \mathrm{MPa}}$$

**La résistance est vérifiée.** La contrainte reste inférieure de 15 MPa à la limite d’élasticité de 235 MPa. Dans le domaine élastique, le profilé reprend sa forme après déchargement. Un dépassement de la limite d’élasticité peut laisser une déformation permanente.

### QB.6

#### Solution

La zone rouge à mi-portée du DTS3 donne **une flèche maximale de 41 mm**. Pour une portée de 7 600 mm, la limite de déplacement vaut

$$f_{\mathrm{lim}}=\frac{L}{200}$$

$$f_{\mathrm{lim}}=38\ \mathrm{mm}$$

La flèche devrait être strictement inférieure à cette limite. Elle la dépasse de 3 mm. **Le critère de déplacement n’est pas respecté.**

### QB.7

#### Solution

**La passerelle résiste à la charge, mais les profilés sont trop souples.** Le premier cas du DRS2 donne la flèche maximale sous charge uniforme $p$ pour un matériau de module d’élasticité $E$.

$$f_{\max}=\frac{5pL^4}{384EI_{Gz}}$$

Augmenter la hauteur des plats accroît ce moment quadratique, proportionnel au cube de la hauteur, et réduit donc la flèche à charge égale. Les deux vérifications sont à reprendre avec la nouvelle section.

## Partie C — Comment répondre aux critères de confort thermique dans les cabines de l’équipage ?

### QC.1

#### Solution

La paroi extérieure de la cabine du capitaine est repérée **TH.1** sur le DTS5. Les résistances superficielles sont négligées conformément au DTS6. Les résistances de l’aluminium, de la laine de roche et de la fibre de verre s’ajoutent.

$$R_{\mathrm{tot}}=\sum_i\frac{e_i}{\lambda_i}$$

$$R_{\mathrm{tot}}=\frac{0{,}002}{220}+\frac{0{,}150}{0{,}04}+\frac{0{,}003}{0{,}03}$$

$$\boxed{R_{\mathrm{tot}}\simeq 3{,}85\ \mathrm{m^2\,K\,W^{-1}}}$$

Le résultat de 3,76 m²·K/W du corrigé fourni s’obtient avec une conductivité de 0,30 W/(m·K) pour la fibre de verre. Le tableau du DTS5 indique 0,03 W/(m·K).

### QC.2

#### Solution

Le coefficient de transmission thermique surfacique est l’inverse de la résistance thermique de la paroi.

$$U_{\mathrm{tot}}=\frac{1}{R_{\mathrm{tot}}}$$

$$\boxed{U_{\mathrm{tot}}\simeq 0{,}260\ \mathrm{W\,m^{-2}\,K^{-1}}}$$

Cette valeur est inférieure au maximum de 0,30 W/(m²·K). **La paroi respecte le cahier des charges.**

### QC.3

#### Solution

Les deux pans extérieurs du DTS5 mesurent 2,30 m et 5,50 m de long pour une hauteur de 2,30 m. La surface des hublots est négligée.

$$S=(\ell_1+\ell_2)h$$

$$S=(2{,}30+5{,}50)\times2{,}30\ \mathrm{m^2}$$

$$\boxed{S=17{,}94\ \mathrm{m^2}}$$

Pour la suite, l’énoncé impose $U=0{,}30\ \mathrm{W\,m^{-2}\,K^{-1}}$. Entre 35 °C à l’extérieur et 22 °C à l’intérieur, l’écart est de 13 K. Le flux entrant par transmission est

$$\Phi_{\mathrm{paroi}}=US\,(T_{\mathrm{ext}}-T_{\mathrm{int}})$$

$$\Phi_{\mathrm{paroi}}=0{,}30\times17{,}94\times13\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{paroi}}\simeq 69{,}97\ \mathrm W}$$

La couleur blanche de la paroi donne $\alpha=0{,}40$. Pour le coefficient de transmission imposé, on lit $F=0{,}15$ sur la droite du DTS7. La ligne de midi et la colonne ouest donnent $R_m=860\ \mathrm{W\,m^{-2}}$.

$$\Phi_{\mathrm{rayonnement}}=\alpha F S R_m$$

$$\Phi_{\mathrm{rayonnement}}=0{,}40\times0{,}15\times17{,}94\times860\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{rayonnement}}\simeq 925{,}70\ \mathrm W}$$

Enfin, le DTS6 donne **un flux de 90 W par le plafond**.

### QC.4

#### Solution

Pour maintenir 22 °C dans la cabine, la climatisation doit évacuer la somme des trois apports de chaleur, les contributions du sol et des hublots étant négligées.

$$\Phi_{\mathrm{totale}}=\Phi_{\mathrm{paroi}}+\Phi_{\mathrm{plafond}}+\Phi_{\mathrm{rayonnement}}$$

$$\Phi_{\mathrm{totale}}=(69{,}97+90+925{,}70)\ \mathrm W$$

$$\boxed{\Phi_{\mathrm{totale}}=1\,085{,}67\ \mathrm W}$$

### QC.5

#### Solution

Rapportée aux 15,2 m² de plancher, la puissance frigorifique nécessaire par unité de surface vaut

$$P_{\mathrm{surf}}=\frac{\Phi_{\mathrm{totale}}}{S_{\mathrm{cabine}}}$$

$$P_{\mathrm{surf}}=\frac{1\,085{,}67}{15{,}2}\ \mathrm{W\,m^{-2}}$$

$$\boxed{P_{\mathrm{surf}}\simeq 71{,}4\ \mathrm{W\,m^{-2}}}$$

**La climatisation est correctement dimensionnée** dans les conditions étudiées. Les 80 W/m² disponibles correspondent à 1 216 W pour la cabine, soit environ 130 W de marge.

## Bilan

Le Manta pourrait collecter et traiter **510 t par an**, au-delà des 500 t visées. Sa contribution à la prévention et à l’étude des déchets complète cette action locale. L’acier convient à la coque. Sur le transit étudié, la production embarquée annoncée couvre **65,5 %** du besoin et le temps de retour de **2,56 ans** place le projet dans la catégorie « discutable ».

La passerelle satisfait aux critères de largeur, de pente et de contrainte. **Sa flèche de 41 mm dépasse la limite de 38 mm**, ce qui impose de la rigidifier. La paroi et la climatisation de la cabine satisfont aux exigences thermiques étudiées.
