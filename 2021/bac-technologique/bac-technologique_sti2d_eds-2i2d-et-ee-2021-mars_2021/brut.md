# Bac technologique STI2D — EDS 2I2D et EE 2021 (mars) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a6994997d4a1bc59f89abb9b7a7e06dabbad20bd#diff-e279f9429862378d68cbbdbdeb8eeba672f020ad47135181fccd68224ea718a5) |

## Présentation du sujet

L’épreuve dure 4 heures. La partie commune, sur 12 points, étudie les choix de conception de l’Arche des petites bêtes du zoo de Thoiry. La partie Énergies et environnement, sur 8 points, étudie la circulation de l’eau dans l’aquarium des méduses. Les deux parties sont indépendantes et se traitent sur des copies séparées. Dans la partie spécifique, B est obligatoire et le candidat choisit A ou C. Les deux choix sont corrigés ici. Les relevés graphiques proviennent des documents techniques du sujet.

## Partie commune — L’Arche des petites bêtes du zoo de Thoiry

### Q1.1

#### Solution

- **Pilier environnemental** — Le toit végétalisé restitue une surface d’accueil à la faune et à la flore locales (mise en situation et exigence 1.3.1.1 du DT1).
- **Pilier sociétal** — L’accès intégral aux personnes à mobilité réduite rend les activités de sensibilisation à la biodiversité accessibles à davantage de visiteurs (exigence 1.6).
- **Pilier économique** — L’isolation performante diminue les besoins de chauffage et donc les dépenses énergétiques d’exploitation (exigence 1.3).

## Partie 1 — Comment inscrire les matériaux choisis dans une démarche de développement durable ?

### Q1.2

#### Solution

Sur le DT3, on additionne les contributions des étapes du cycle de vie de 50 ans. Pour le bois, les matériaux dominent le bilan, avec une petite contribution de la fin de vie. Pour l’acier, les matériaux et le transport constituent l’essentiel du bilan.

| Poteau | Énergie totale estimée | Émissions totales estimées |
| --- | ---: | ---: |
| Bois lamellé-collé | **2 600 MJ** | **107 kg éq. CO₂** |
| Acier | **42 000 MJ** | **2 950 kg éq. CO₂** |

### Q1.3

#### Solution

On lit environ $8\,600\,\mathrm{MJ}$ et $620\,\mathrm{kg}$ éq. CO₂ pour le transport du poteau en acier. Chaque part s’obtient en rapportant le transport au total de l’indicateur considéré.

$$f_E=\frac{E_{\mathrm{transport}}}{E_{\mathrm{total}}}$$

$$\boxed{f_E\simeq 20\,\%}$$

$$f_{\mathrm{CO_2}}=\frac{m_{\mathrm{transport}}}{m_{\mathrm{total}}}$$

$$\boxed{f_{\mathrm{CO_2}}\simeq 21\,\%}$$

Le bois est acheminé sur 50 km, contre 1 500 km pour l’acier. La faible distance du scénario local réduit l’énergie dépensée et les émissions liées au transport. La masse transportée intervient aussi dans la comparaison.

### Q1.4

#### Solution

$$r_E=\frac{E_{\mathrm{acier}}}{E_{\mathrm{bois}}}$$

$$\boxed{r_E\simeq 16}$$

En notant $M$ le bilan en masse équivalente de CO₂ pour un poteau, l’autre rapport s’écrit

$$r_{\mathrm{CO_2}}=\frac{M_{\mathrm{acier}}}{M_{\mathrm{bois}}}$$

$$\boxed{r_{\mathrm{CO_2}}\simeq 28}$$

Pour un poteau et sur la durée étudiée, **le bois local réduit fortement l’énergie mobilisée et les émissions de gaz à effet de serre**. Le choix est justifié pour ces deux indicateurs.

### Q1.5

#### Solution

Le DT4 situe le béton de chanvre autour de $0{,}09\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$ de conductivité et de $1{,}5\,\mathrm{MPa}$ de résistance à la compression. Il conduit moins la chaleur que le liant seul, autour de $0{,}19\,\mathrm{W\cdot m^{-1}\cdot K^{-1}}$. Sa résistance à la compression est supérieure à celle du chanvre seul, autour de $0{,}4\,\mathrm{MPa}$. **Le composite associe une faible conductivité à une meilleure tenue mécanique que le granulat seul.**

### Q1.6

#### Solution

Le DT5 donne **−0,35 kg éq. CO₂ par m² de mur** en béton de chanvre sur le cycle de vie étudié. Le chanvre fixe du CO₂ en grandissant. Dans le bilan du DT5, le stockage pris en compte dépasse les émissions comptabilisées. Les trois autres parois comparées ont un bilan positif. **Le choix de l’architecte est favorable selon l’indicateur de gaz à effet de serre du DT5.**

## Partie 2 — Comment respecter la réglementation thermique en vigueur ?

### Q2.1

#### Solution

La coupe A–A du DT6 donne une épaisseur de béton de chanvre comprise entre 200 et 300 mm. Son épaisseur moyenne est la demi-somme des deux extrêmes.

$$e_{\mathrm{moy}}=\frac{e_{\max}+e_{\min}}{2}$$

On inscrit sur le DR1 **0,250 m** pour le béton de chanvre et **0,020 m** pour l’enduit de chaux d’épaisseur constante.

### Q2.2

#### Solution

Pour chaque couche, on divise l’épaisseur par la conductivité donnée sur le DR1.

$$R=\frac{e}{\lambda}$$

Les valeurs à reporter sur le DR1 sont

$$\boxed{R_{\mathrm{chanvre}}=2{,}50\,\mathrm{m^2\cdot K\cdot W^{-1}}}$$

$$\boxed{R_{\mathrm{chaux}}\simeq 0{,}029\,\mathrm{m^2\cdot K\cdot W^{-1}}}$$

### Q2.3

#### Solution

Pour une paroi verticale donnant sur l’extérieur, le flux est horizontal. Le DT8 donne **0,04 m²·K·W⁻¹** pour $R_{se}$ (surface extérieure) et **0,13 m²·K·W⁻¹** pour $R_{si}$ (surface intérieure). Les quatre résistances s’additionnent sur le DR1.

$$R_{\mathrm{tot}}=R_{se}+R_{\mathrm{chaux}}+R_{\mathrm{chanvre}}+R_{si}$$

$$\boxed{R_{\mathrm{tot}}\simeq 2{,}699\,\mathrm{m^2\cdot K\cdot W^{-1}}}$$

### Q2.4

#### Solution

$$U_P=\frac{1}{R_{\mathrm{tot}}}$$

$$\boxed{U_P\simeq 0{,}371\,\mathrm{W\cdot m^{-2}\cdot K^{-1}}}$$

Cette valeur à inscrire sur le DR1 est inférieure à $U_{\max}$, égal à $0{,}45\,\mathrm{W\cdot m^{-2}\cdot K^{-1}}$ pour ce mur selon le DT7. **L’exigence de transmission thermique de la paroi est respectée.**

### Q2.5

#### Solution

Le DT6 cote la hauteur du mur à **5 982 mm**, soit **5,982 m**. En négligeant les ouvertures, on multiplie la longueur totale par cette hauteur.

$$S_{\mathrm{murs}}=Lh$$

$$\boxed{S_{\mathrm{murs}}\simeq 531\,\mathrm{m^2}}$$

### Q2.6

#### Solution

Pour la moyenne sur les 212 jours, chaque température moyenne mensuelle $T_m$ du DT9 est pondérée par la durée $n_m$ du mois.

$$T_{\mathrm{ext,moy}}=\frac{\sum_m n_m T_m}{\sum_m n_m}$$

$$T_{\mathrm{ext,moy}}=\frac{31(10{,}7+3{,}6+2{,}7+6{,}7)+30(6{,}4+9{,}6)+28(3{,}5)}{212}\,{}^\circ\mathrm{C}$$

$$\boxed{T_{\mathrm{ext,moy}}\simeq 6{,}19\,{}^\circ\mathrm{C}}$$

$$\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext,moy}}$$

$$\boxed{\Delta T\simeq 12{,}81\,\mathrm{K}}$$

On emploie la valeur moyenne de $U_P$ imposée par l’énoncé pour l’ensemble des murs, soit $0{,}4\,\mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

$$\Phi=U_P S_{\mathrm{murs}}\Delta T$$

$$\boxed{\Phi\simeq 2{,}72\,\mathrm{kW}}$$

### Q2.7

#### Solution

La durée de chauffe est de 5 088 h sur 212 jours. On conserve la valeur de $\Phi$ avant l’arrondi de la Q2.6.

$$E_{\mathrm{murs}}=\Phi\,t_{\mathrm{chauffe}}$$

$$\boxed{E_{\mathrm{murs}}\simeq 13\,842\,\mathrm{kWh}}$$

Le DR2 se complète en ajoutant les pertes par les murs aux trois valeurs fournies.

| Paroi | Pertes sur la période de chauffe (kWh) |
| --- | ---: |
| Plancher bas | 10 260 |
| Mur extérieur | 13 842 |
| Toiture terrasse végétalisée | 11 215 |
| Plancher sous comble | 1 370 |
| **Total** | **36 687** |

### Q2.8

#### Solution

Le DT10 donne **41 025 kWh** de déperditions simulées, contre **36 687 kWh** au DR2, soit environ 37 000 kWh. L’écart est d’environ **4 300 kWh**. Les échanges par les portes et fenêtres, dont les surfaces ont été négligées en Q2.5, ainsi que les pertes par renouvellement de l’air (ventilation et infiltrations) peuvent contribuer à cet écart.

## Partie 3 — Comment couvrir de manière renouvelable une partie des besoins énergétiques de l’arche ?

### Q3.1

#### Solution

L’exigence 1.4.1 du DT1 fixe à **15 %** la part des besoins électriques à couvrir par la production solaire. On l’applique à l’estimation annuelle de 30 000 kWh retenue dans l’énoncé.

$$E_{\mathrm{cible}}=0{,}15\,E_{\mathrm{besoins}}$$

$$\boxed{E_{\mathrm{cible}}=4\,500\,\mathrm{kWh/an}}$$

### Q3.2

#### Solution

Les irradiations journalières moyennes du DT11 sont de 3,0525, 3,235 et $2{,}2425\,\mathrm{kWh\cdot m^{-2}}$ pour les inclinaisons respectives de 0°, 45° et 90°. **Le plan à 45° reçoit la plus forte irradiation moyenne des trois plans comparés.**

### Q3.3

#### Solution

Les valeurs du DT12 sont déjà cumulées sur chaque mois du plan à 45°. On additionne les douze valeurs.

$$H_{\mathrm{ann}}=\sum_m H_m$$

$$\boxed{H_{\mathrm{ann}}=1\,117\,\mathrm{kWh\cdot m^{-2}}}$$

### Q3.4

#### Solution

Le DT13 indique **156 mm × 156 mm** par cellule et **60 cellules**. Avec $a$ le côté d’une cellule en mètres, la surface active est $S_{\mathrm{cellules}}=60a^2$.

$$\boxed{S_{\mathrm{cellules}}\simeq 1{,}460\,\mathrm{m^2}}$$

### Q3.5

#### Solution

L’énergie solaire incidente sur la surface active est le produit de l’irradiation annuelle par cette surface.

$$E_{\mathrm{sol}}=H_{\mathrm{ann}}S_{\mathrm{cellules}}$$

$$\boxed{E_{\mathrm{sol}}\simeq 1\,631\,\mathrm{kWh/an}}$$

### Q3.6

#### Solution

Le DT13 indique un rendement de **18,6 %**. En l’appliquant à l’énergie incidente calculée à la Q3.5, on obtient la production électrique annuelle estimée d’un panneau.

$$E_{\mathrm{el}}=\eta E_{\mathrm{sol}}$$

$$\boxed{E_{\mathrm{el}}\simeq 303{,}4\,\mathrm{kWh/an}}$$

### Q3.7

#### Solution

$$E_{15}=15E_{\mathrm{el}}$$

$$\boxed{E_{15}\simeq 4\,550\,\mathrm{kWh/an}}$$

Cette production couvre environ **15,2 %** des besoins de 30 000 kWh. **Les 15 panneaux atteignent les 4 500 kWh/an dans le calcul demandé**, avec une marge d’environ 50 kWh/an.

## Partie 4 — Comment améliorer la communication envers les publics scolaires ?

### Q4.1

#### Solution

Selon l’exigence 1.5.1 du DT1, les enfants scannent des **QR codes avec des tablettes prêtées et connectées en Wi-Fi**. Ils accèdent ainsi à des informations ludiques pendant la visite.

### Q4.2

#### Solution

Le DT14 montre cinq postes de laboratoire, adressés de 172.20.0.10 à 172.20.0.14, et une interface interne du routeur à 172.20.0.1. **Six adresses sont déjà utilisées sur le réseau interne, routeur compris.**

### Q4.3

#### Solution

Le préfixe /24 indique que les 24 premiers bits appartiennent au réseau. La partie hôte occupe le dernier octet, mis à zéro pour obtenir l’adresse du réseau.

| Paramètre | Valeur décimale |
| --- | --- |
| Adresse du réseau | **172.20.0.0** |
| Masque de sous-réseau | **255.255.255.0** |

### Q4.4

#### Solution

172.20.0.0 désigne le réseau et 172.20.0.255 la diffusion. En écartant ces adresses et celles déjà attribuées, il reste deux plages inclusives.

- **172.20.0.2 à 172.20.0.9**
- **172.20.0.15 à 172.20.0.254**

### Q4.5

#### Solution

La première plage contient 8 adresses, la seconde 240. Le nombre d’adresses de chaque plage est la différence de ses bornes augmentée d’une unité.

$$\boxed{N_{\mathrm{disponibles}}=248}$$

### Q4.6

#### Solution

Deux groupes de 30 enfants nécessitent jusqu’à **60 tablettes**, conformément à l’exigence 1.5.1.1 du DT1. Les **248 adresses libres** permettent d’attribuer une adresse à chaque tablette. **Le plan d’adressage suffit pour les deux groupes.** La connexion simultanée suppose également une couverture Wi-Fi et un débit suffisants.

## Conclusion générale

### Q4.7

#### Solution

| Étude | Pilier environnemental | Pilier sociétal | Pilier économique |
| --- | --- | --- | --- |
| 1. Matériaux | Le bois local diminue l’énergie et les émissions associées aux poteaux. Le béton de chanvre présente le bilan de CO₂ le plus bas des parois comparées. | La structure et des parois isolantes contribuent aux conditions d’accueil des visiteurs et des animaux. | La provenance locale soutient l’activité des fournisseurs proches et réduit les distances de transport. |
| 2. Thermique | L’isolation des murs réduit les déperditions et la demande de chauffage. | Le chauffage à 19 °C vise le confort des visiteurs pendant la saison froide. | La réduction des pertes par les murs limite la dépense de chauffage. |
| 3. Photovoltaïque | La production renouvelable couvre environ 15 % des besoins selon le modèle du sujet. | Le recours au solaire illustre concrètement la démarche de développement durable présentée au public. | La part autoconsommée réduit les achats d’électricité. Les panneaux sont fabriqués en France. |
| 4. Visite scolaire | Le contenu pédagogique explique l’intérêt de préserver les espèces menacées. | La visite interactive facilite l’accès des enfants à ces connaissances. | Les plages d’adresses libres permettent de réutiliser le plan d’adressage existant. |

## Partie spécifique — Protection des méduses, la zone Océan

## Partie A — Vérification des performances hydrauliques (choix 1)

### QA.1

#### Solution

Le gradateur distribue une puissance électrique à la pompe, qui la convertit en puissance hydraulique. Les cases du DRS1 se complètent par les grandeurs suivantes.

| Liaison à compléter | Nature de l’énergie | Grandeur d’effort | Grandeur de flux |
| --- | --- | --- | --- |
| Modulateur de puissance → pompe | Électrique | Tension $U$ (V) | Intensité $I$ (A) |
| Pompe → échangeur | Hydraulique | Pression $p$ (Pa) | Débit volumique $Q_v$ (m³·s⁻¹) |

### QA.2

#### Solution

Le débit de $500\,\mathrm{L\cdot h^{-1}}$ vaut environ $1{,}389\times10^{-4}\,\mathrm{m^3\cdot s^{-1}}$. La canalisation de diamètre intérieur 16 mm a pour section $S=\pi d^2/4$.

$$V=\frac{Q_v}{S}$$

$$\boxed{V\simeq 0{,}691\,\mathrm{m\cdot s^{-1}}}$$

$$p_d=\frac{\rho V^2}{2}$$

Avec la masse volumique de l’eau de mer donnée au DTS2, $1\,020\,\mathrm{kg\cdot m^{-3}}$, on trouve **243 Pa** de pression dynamique.

### QA.3

#### Solution

$$\xi_{\mathrm{tot}}=60+80+4\times1{,}5$$

$$\Delta p_{\mathrm{sing}}=\xi_{\mathrm{tot}}p_d$$

$$\boxed{\Delta p_{\mathrm{sing}}\simeq 3{,}55\times10^4\,\mathrm{Pa}}$$

Une colonne d’eau de 1 m correspond à 9 810 Pa selon le DTS2. En divisant la perte de pression en pascals par 9 810, on obtient **environ 3,62 mCE**, soit 3,6 mCE à la précision demandée.

### QA.4

#### Solution

Dans la recirculation du bassin, la pompe compense les pertes singulières et la perte régulière de 1,5 mCE donnée à cette question.

$$H_{\min}=H_{\mathrm{sing}}+H_{\mathrm{reg}}$$

$$\boxed{H_{\min}\simeq 5{,}12\,\mathrm{mCE}}$$

On multiplie la hauteur en mCE par le coefficient de 9 810 Pa/mCE.

$$\boxed{\Delta p_{\min}\simeq 5{,}02\times10^4\,\mathrm{Pa}}$$

$$P_{\mathrm{hyd}}=Q_v\Delta p_{\min}$$

$$\boxed{P_{\mathrm{hyd}}\simeq 6{,}98\,\mathrm{W}}$$

### QA.5

#### Solution

Le DTS3 donne une plage de **400 à 1 000 L·h⁻¹**, qui contient le débit demandé de 500 L·h⁻¹, et une **hauteur de refoulement annoncée de 6 m**, supérieure aux 5,1 mCE calculés. Ces deux critères justifient la présélection de la pompe CompactOn 1000. La courbe hauteur-débit permettrait de vérifier les deux critères au même point de fonctionnement.

## Partie B — Vérification des performances électriques (obligatoire)

### QB.1

#### Solution

On choisit le **gradateur à angle de phase**. En faisant varier la durée de conduction à chaque alternance, il module la tension efficace appliquée au moteur de la pompe. Une commande par trains d’ondes alimente le moteur par salves espacées, ce qui peut provoquer des variations de couple et de débit.

### QB.2

#### Solution

Le gradateur doit accepter l’alimentation monophasée de 230 V à 50 Hz et fonctionner par angle de phase. Le DTS4 indique une intensité mesurée de 86 mA. Parmi les modèles à angle de phase du DTS5, le calibre 2 A couvre cette intensité et correspond au prix le plus bas. On retient **la référence 008200**, à **230 € HT**.

### QB.3

#### Solution

Les mesures du DTS4 donnent $U_{\mathrm{eff}}=146\,\mathrm{V}$, $I_{\mathrm{eff}}=0{,}086\,\mathrm{A}$ et un facteur de puissance de 0,74.

$$S=U_{\mathrm{eff}}I_{\mathrm{eff}}$$

$$\boxed{S\simeq 12{,}56\,\mathrm{VA}}$$

$$P=S\,\mathrm{PF}$$

$$\boxed{P\simeq 9{,}29\,\mathrm{W}}$$

Dans le modèle sinusoïdal du triangle des puissances, la valeur de la puissance réactive pour le moteur supposé inductif est positive.

$$Q=\sqrt{S^2-P^2}$$

$$\boxed{Q\simeq 8{,}45\,\mathrm{var}}$$

Avec des formes d’onde déformées par le gradateur, le dernier calcul donne la puissance non active totale. La puissance réactive proprement dite demanderait une mesure complémentaire.

### QB.4

#### Solution

La pompe fournit 7 W hydrauliques au point d’essai. Le rendement rapporte cette puissance à la puissance électrique active absorbée.

$$\eta_{\mathrm{pompe}}=\frac{P_{\mathrm{hyd}}}{P}$$

$$\boxed{\eta_{\mathrm{pompe}}\simeq 75\,\%}$$

### QB.5

#### Solution

**Le rendement mesuré, voisin de 75 %, dépasse le minimum de 60 %.** Le critère de rendement est satisfait dans les conditions de l’essai.

## Partie C — Vérification des performances de régulation (choix 2)

### QC.1

#### Solution

Le capteur délivre une tension de 0 à 5 V pour une plage de 0 à 750 L·h⁻¹. Son gain est le rapport de ces étendues.

$$K_d=\frac{\Delta U}{\Delta Q_v}$$

$$\boxed{K_d\simeq 6{,}67\times10^{-3}\,\mathrm{V/(L\cdot h^{-1})}}$$

### QC.2

#### Solution

Dans le DRS2, placer **Correcteur → Gradateur → Pompe → Circuit hydraulique** dans les cases de la chaîne directe, en suivant les flèches à partir de la sortie du comparateur. Placer **Débitmètre** sur le retour vers son entrée négative. Le correcteur a le gain déjà inscrit de 2.

Inscrire dans les trois cases numériques la consigne de **500 L·h⁻¹**, le gain du débitmètre de **0,00667 V/(L·h⁻¹)** et **le même gain pour l’adaptation de consigne**. Le comparateur reçoit ainsi en entrée positive la tension équivalente à la consigne.

$$U_{\mathrm{cons}}=K_dQ_{\mathrm{cons}}$$

$$\boxed{U_{\mathrm{cons}}\simeq 3{,}33\,\mathrm{V}}$$

### QC.3

#### Solution

Le plateau du débit simulé sur le DTS7 se situe vers **435 L·h⁻¹**. L’écart avec la consigne de 500 L·h⁻¹ se mesure en régime établi.

$$\varepsilon_{\mathrm{stat}}=Q_{\mathrm{cons}}-Q_{\infty}$$

$$\boxed{\varepsilon_{\mathrm{stat}}\simeq 65\,\mathrm{L\cdot h^{-1}}}$$

$$\varepsilon_{\mathrm{rel}}=\frac{|\varepsilon_{\mathrm{stat}}|}{Q_{\mathrm{cons}}}$$

$$\boxed{\varepsilon_{\mathrm{rel}}\simeq 13\,\%}$$

La tolérance de 10 % autorise un écart de 50 L·h⁻¹. Le débit simulé est inférieur à **450 L·h⁻¹**, borne basse admissible. **L’erreur dépasse la tolérance du cahier des charges.**

### QC.4

#### Solution

On peut **remplacer le correcteur proportionnel par un correcteur proportionnel-intégral**. L’intégrale accumule l’erreur de débit et ajuste la commande jusqu’à la résorber en régime permanent, si la boucle est stable et que la pompe dispose d’une marge de commande. Le réglage du correcteur doit être validé sur un essai de démarrage.

### QC.5

#### Solution

La pompe assure une circulation en régime établi et son rendement dépasse 60 % lors de l’essai. Avec le correcteur proportionnel de gain 2, la simulation donne un débit inférieur à la limite de 450 L·h⁻¹ (écart maximal de 10 %). **Le débit stabilisé est hors tolérance au réglage actuel.** Une régulation corrigée doit être vérifiée au débit demandé.

## Bilan

Les comparaisons portent sur des périmètres distincts dans le cahier des charges. Le calcul thermique valide la paroi étudiée, le calcul photovoltaïque estime une production annuelle, et le plan du réseau établit une capacité d’adressage. Pour l’aquarium, le rendement au point d’essai et le débit en régime permanent constituent deux critères à vérifier.
