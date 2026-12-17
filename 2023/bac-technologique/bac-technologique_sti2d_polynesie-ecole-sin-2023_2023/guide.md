# Bac technologique STI2D — Polynésie 2023 · École (SIN) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bc488af477dd2ccb1430ecdcf9653879abd1aff0#diff-dd4ebd6c03916c904a829b9fdea577a2fae4c3eb7e796d25a098be31357b0ae1) |

## Présentation du sujet

Cette épreuve de 4 heures porte sur l’école maternelle Charles de Gaulle de Mons-en-Barœul. La partie commune (12 points, 2 h 30 indicatives) étudie la rénovation des parois d’une salle de classe, puis l’éclairage d’une salle de jeux. Elle mobilise les échanges thermiques, la lecture d’une simulation, l’éclairement et le bilan d’énergie électrique. La partie spécifique SIN (8 points, 1 h 30 indicative) suit la mesure de la lumière jusqu’à la commande d’un gradateur DALI, puis examine le réglage à distance par réseau IP et formulaire HTML.

Les deux parties sont indépendantes. Les calculs de résistance et de consommation, la conversion analogique-numérique et la détermination de la plage IPv4 sont accessibles à partir des données fournies. Pour les lectures graphiques, commencer par relever les axes et le critère à contrôler.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

Les questions 1.1 à 1.9 passent du cahier des charges au comportement thermique. Les questions 1.10 à 1.17 dimensionnent l’éclairage et estiment l’économie apportée par sa gestion.

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

> [!INDICATION]
> Chercher une conséquence du projet pour les ressources énergétiques, une pour les usagers et une pour les dépenses de l’école.

#### Solution

| Pilier | Argument fondé sur le sujet |
|---|---|
| **Environnemental** | L’isolation réduit les pertes thermiques et donc la consommation de ressources nécessaires au chauffage. |
| **Sociétal** | Le DT1 demande que les personnes à mobilité réduite puissent accéder au réfectoire depuis l’école. |
| **Économique** | La rénovation vise une baisse de 30 à 50 % de la facture énergétique de l’école selon le DT1. |

### Q1.2

> [!INDICATION]
> Partir de la branche du DT2 correspondant à la nature des travaux. Relever dans le DT1 l’époque de construction, la surface de plancher et la part de la valeur du bâtiment consacrée aux travaux.

#### Solution

La rénovation concerne le bâtiment **existant**. Le DT1 précise qu’il a été construit **après 1948**. Sa surface de plancher est de $1\,500\ \mathrm{m^2}$, au-dessus du seuil de $1\,000\ \mathrm{m^2}$ dans le DT2, et le coût des travaux dépasse **25 % de la valeur du bâtiment**. En suivant ces embranchements, on aboutit à la **RT globale de l’existant**.

> [!METHODE]
> Pour justifier l’issue d’un organigramme, écrire dans l’ordre la nature du projet et chacune des conditions franchies. Ici, il faut combiner les trois conditions de la branche « existant ».

### Q1.3

> [!INDICATION]
> Relever dans le DT3 les exigences liées à la conception, à la consommation et au confort en période chaude.

> [!INDICATION]
> Dans les résultats du DT4, examiner les deux tests portant sur la consommation primaire. Repérer les colonnes « projet » et « référence » de chaque scénario.

#### Solution

- **Besoin bioclimatique.** $B_{\mathrm{bio}}$ traduit les besoins de chauffage, de rafraîchissement et d’éclairage liés à la conception du bâti. Selon le DT2, ce besoin doit être inférieur à sa valeur de référence. Le DT4 présente le contrôle de l’isolation globale par $U_{\text{bât}}$, qui doit être au plus égal à son plafond.
- **Consommation d’énergie primaire.** $C_{\mathrm{ep}}$ regroupe le chauffage, le refroidissement, la ventilation, l’éclairage, l’eau chaude sanitaire et les auxiliaires. La réduction doit être d’au moins 30 % par rapport à l’état initial et la valeur du projet doit rester sous la référence.
- **Confort d’été.** La température opérative maximale $T_{\mathrm{ic}}$ calculée pendant l’occupation, pour un jour chaud, doit être inférieure à sa valeur de référence.

Les garde-fous portent en plus sur les performances minimales des composants. Le premier test sur la consommation s’écrit

$$C_{\mathrm{ep,projet}}\leq 0{,}70\,C_{\mathrm{ep,initial}}$$

Le DT4 donne les résultats suivants.

| Scénario | Baisse par rapport à l’état initial | $C_{\mathrm{ep}}$ projet (kWh d’énergie primaire par m²) | $C_{\mathrm{ep}}$ de référence (même unité) | Verdict du DT4 |
|---|---:|---:|---:|---|
| 1 | 32,58 % | 171,04 | 144,26 | Dépassement de la référence |
| 2 | 60,81 % | 99,43 | 133,47 | Conforme pour l’ensemble des critères |

Les deux scénarios satisfont le test de réduction de 30 %. Le scénario 2 satisfait aussi le test de la référence, le plafond de $U_{\text{bât}}$, les garde-fous et la limite de $T_{\mathrm{ic}}$. **Le scénario 2 est retenu.** Il associe isolation des murs et de la toiture, remplacement des menuiseries, VMC double flux et renouvellement de l’éclairage.

### Q1.4

> [!INDICATION]
> Utiliser l’épaisseur en mètres et la conductivité de chaque matériau dans la formule de résistance par couche du DR1.

#### Solution

Une couche homogène oppose une résistance thermique surfacique donnée par

$$R=\frac{e}{\lambda}$$

Une épaisseur plus grande allonge le trajet thermique. Une conductivité plus faible rend le transfert de chaleur plus difficile. En divisant une épaisseur en mètres par une conductivité en W·m⁻¹·K⁻¹, la résistance obtenue s’exprime en m²·K·W⁻¹.

| Composant | Épaisseur (m) | Conductivité (W·m⁻¹·K⁻¹) | Calcul | Résistance (m²·K·W⁻¹) |
|---|---:|---:|---:|---:|
| Béton plein armé | 0,20 | 2,3 | $0{,}20/2{,}3$ | **0,087** |
| Polystyrène expansé | 0,05 | 0,05 | $0{,}05/0{,}05$ | **1,00** |
| Panneau sandwich en mousse rigide | 0,14 | 0,022 | $0{,}14/0{,}022$ | **6,36** |

La faible conductivité de la mousse lui donne la plus grande résistance des trois couches. Conserver des décimales intermédiaires pour la somme demandée ensuite.

### Q1.5

> [!INDICATION]
> Suivre le trajet de la chaleur depuis l’air intérieur jusqu’à l’extérieur. Vérifier dans la note du DR1 quelles couches sont prises en compte.

> [!INDICATION]
> Dans le DT5, repérer la ligne du composant étudié et la colonne qui correspond au type de travaux.

#### Solution

La chaleur traverse successivement les couches prises en compte. Leurs résistances s’ajoutent à celles des échanges superficiels intérieur et extérieur. Le DR1 exclut la lame d’air et la vêture de brique de la résistance d’isolation par convention, du fait de la non-étanchéité à l’air de l’ensemble.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\ \mathrm{m^2\cdot K\cdot W^{-1}}$$

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\ \mathrm{m^2\cdot K\cdot W^{-1}}}$$

Le seuil du DT5 pour les murs en rénovation est de $2{,}3\ \mathrm{m^2\cdot K\cdot W^{-1}}$. **La paroi rénovée satisfait ce garde-fou thermique.** La conformité du projet complet se vérifie avec le DT4.

### Q1.6

> [!INDICATION]
> Sur le DR2, repérer le radiateur, le thermomètre intérieur et le signal qui impose l’évolution de la température extérieure. Suivre les connexions de chaque composant.

#### Solution

- **B dans le cadre de gauche.** C’est la chaîne de régulation avec comparateur, commande et radiateur. Le chauffage se déclenche sous 18 °C et s’arrête lorsque la température atteint 20 °C.
- **C dans le cadre de droite au-dessus de A.** La capacité thermique représente l’air de la salle. Le thermomètre mesure la température intérieure et la renvoie à la régulation.
- **A dans le cadre inférieur.** La température extérieure est imposée et la paroi détermine les déperditions associées à l’écart de température.

| Paramètre | Type de variable | Justification |
|---|---|---|
| Conductivité thermique de la paroi | **Interne** | Elle caractérise la paroi choisie. |
| Épaisseur de la paroi | **Interne** | Elle paramètre cette même paroi. |
| Variations de la température extérieure | **Externe** | Le profil est imposé comme entrée. |
| Variations de la température intérieure | **Interne** | L’état thermique de la classe est calculé par le modèle. |

> [!METHODE]
> La mesure intérieure ferme la boucle de régulation. La température extérieure agit comme une perturbation imposée. Les paramètres de la paroi déterminent l’effet de cette perturbation sur la classe.

### Q1.7

> [!INDICATION]
> Observer la durée des phases de refroidissement. Sur chaque signal de régulation, compter les périodes pendant lesquelles le chauffage est en marche.

> [!INDICATION]
> Pour le second rapport, utiliser le poste chauffage du scénario retenu à la Q1.3. Comparer ensuite les périmètres et les durées étudiés dans les deux documents.

#### Solution

Sur les deux courbes du DT6, la température intérieure varie entre **18 et 20 °C**. Lorsque le chauffage s’arrête, la salle rénovée met davantage de temps à atteindre 18 °C. Avec le même profil extérieur, les redémarrages sont plus espacés. Le signal de commande passe au niveau 1 pendant **23 impulsions avant rénovation** et **5 après**.

En notant $n$ le nombre d’impulsions et $\bar{\tau}$ leur durée moyenne de 305 s, le temps de marche s’estime par

$$t=n\bar{\tau}$$

$$t_{\mathrm{avant}}=7\,015\ \mathrm{s}$$

$$t_{\text{après}}=1\,525\ \mathrm{s}$$

$$R_t=\frac{23\times 305}{5\times 305}$$

$$\boxed{R_t\approx 4{,}6}$$

Le DT4, scénario 2, donne 188,176 kWh d’énergie primaire par m² avant rénovation pour le poste chauffage et 53,841 après. La surface d’étude étant identique dans les deux états, elle se simplifie dans le rapport d’énergies.

$$R_c=\frac{E_{\mathrm{avant}}}{E_{\text{après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

Le temps de marche diminue d’environ 78 % dans la simulation de la classe. L’étude du DT4 prévoit une baisse d’environ 71 % de l’énergie primaire du chauffage pour l’école. Pour un rapport avant sur après noté $R$, la part économisée par rapport à l’état initial vaut

$$\text{part économisée}=1-\frac{1}{R}$$

Dans le modèle du DR2, la puissance de chauffe en marche est constante. L’énergie délivrée par les radiateurs est donc proportionnelle au temps de marche ($E=Pt$). Les hypothèses sont une capacité thermique ramenée à l’air de la pièce, un échange avec l’extérieur par la paroi modélisée, une commande tout ou rien et un profil extérieur de 12 heures. Le calcul du DT4 porte sur toute l’école et tient compte, entre autres, de la toiture, des menuiseries, de la ventilation double flux et de l’occupation.

> [!PIEGE]
> Dans le DT4, lire la colonne « Chauffage » pour $R_c$. La colonne « Total » regroupe les usages et sert à vérifier la consommation primaire du projet à la Q1.3.

### Q1.8

> [!INDICATION]
> Comparer d’abord les masses surfaciques à la surcharge du DT1. Utiliser ensuite une même unité fonctionnelle pour le climat et raisonner à épaisseur égale pour l’isolation.

#### Solution

La surcharge due à l’isolation ne doit pas dépasser **10 kg·m⁻²** (DT1).

| Panneau sandwich (DT7) | Masse (kg·m⁻²) | Changement climatique (kg éq. CO₂ par unité fonctionnelle) | Conductivité (W·m⁻¹·K⁻¹) |
|---|---:|---:|---:|
| Laine de roche et parements acier | 19,5 | 47,7 | 0,043 |
| Mousse rigide et parements aluminium | 4,48 | 6,99 | 0,022 |

La laine de roche avec parements acier dépasse le seuil de masse. La mousse rigide avec parements aluminium le respecte. Pour le climat, le DT7 compare le même service, à savoir un mètre carré de paroi pendant 50 ans. L’indicateur du panneau en mousse est inférieur d’environ 85 % sur cette unité fonctionnelle. Du point de vue thermique, sa conductivité est plus faible, ce qui augmente sa résistance à épaisseur égale. Les 14 cm de panneau étudiés à la Q1.4 apportent à eux seuls environ 6,36 m²·K·W⁻¹.

**Le panneau en mousse rigide avec parements aluminium est retenu pour la masse, l’impact climatique et la performance thermique.**

### Q1.9

> [!INDICATION]
> Croiser les résultats de la paroi avec les critères de masse et de climat. S’appuyer sur la simulation pour expliquer l’effet attendu à l’usage.

#### Solution

Avec les mêmes résistances superficielles qu’à la Q1.5, la paroi initiale de béton et de polystyrène a une résistance d’environ **1,26 m²·K·W⁻¹**. La paroi rénovée atteint **7,62 m²·K·W⁻¹**. Pour le même écart de température entre les deux côtés de la paroi, le flux thermique diminue quand la résistance augmente. La durée plus longue entre les déclenchements du chauffage sur le DT6 est cohérente avec ce résultat.

**Le choix d’une ITE en mousse rigide satisfait le seuil thermique du mur et la contrainte de masse vérifiée sur le panneau.** Il contribue au confort d’hiver et à la réduction des dépenses de chauffage. Pour un même service, l’indicateur climatique est le plus faible des deux panneaux proposés. La conformité du bâtiment entier repose sur le scénario 2. L’étude chiffre des gains d’énergie et la comparaison des consommations de chauffage. Un temps de retour financier propre à l’isolation nécessiterait aussi le coût de cette opération et des économies monétaires correspondantes.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie DEL est-il nécessaire ?

La lecture du coût sur la durée précède deux vérifications. Le dimensionnement doit donner l’éclairement requis sur le plan d’activité. Le calcul d’énergie estime ensuite l’effet de la puissance des luminaires et des horaires.

### Q1.10

> [!INDICATION]
> Lire le prix initial, l’évolution du coût cumulé et les rachats signalés sur le DT8. Comparer les lampes au même horizon.

#### Solution

Le coût global du DT8 combine l’achat et l’usage à service d’éclairage comparable. L’ordonnée au départ correspond au prix d’achat, la hausse traduit le coût d’usage dans la durée et les repères de rachat indiquent le remplacement d’une lampe.

La DEL étudiée coûte plus cher à l’achat, autour de 11 €. Sur dix ans, son coût cumulé augmente moins vite et s’établit vers **20 €**. On lit environ 25 € pour la fluocompacte et près de 80 € pour l’halogène. La DEL tient les dix années tracées sans rachat. Le graphique indique un rachat pour la fluocompacte et plusieurs pour l’halogène. **La durée d’usage et le coût cumulé justifient le choix de la technologie DEL.**

> [!METHODE]
> Le DT8 évalue la technologie à partir d’un exemple de lampes. Pour chiffrer la consommation du luminaire précis de l’école, la Q1.16 utilise la puissance absorbée de sa fiche DT9.

### Q1.11

> [!INDICATION]
> Sur le DT9, relever le flux initial et la ligne qui porte exactement le nom « angle d’ouverture du faisceau de lumière ». Vérifier quel angle entre dans le cosinus de la formule du sujet.

#### Solution

Le luminaire Philips CoreLine Downlight du DT9 a un flux lumineux initial **de 2 200 lm**. L’angle d’ouverture demandé est **de 120°**. Dans le calcul fourni, le cosinus s’applique au demi-angle, soit 60°. La distance à prendre est la hauteur du luminaire au-dessus du plan d’activité, ici 2,8 m.

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2\,200\cos(60^\circ)}{2{,}8^2}\ \mathrm{lx}$$

$$\boxed{E\approx 140\ \mathrm{lx}}$$

> [!PIEGE]
> Choisir le mode degrés pour calculer le cosinus. La fiche comporte aussi la ligne « faisceau du luminaire » à 90°. L’intitulé demandé dans l’énoncé désigne l’autre ligne.

### Q1.12

> [!INDICATION]
> Isoler la surface dans la relation fournie en utilisant l’éclairement avant son arrondi en lux entiers.

#### Solution

Le lux s’exprime en lumens par mètre carré. La surface équivalente du modèle est donc

$$S=\frac{\Phi}{E}$$

Comme le flux figure aussi au numérateur de l’expression de $E$, on peut le simplifier en y remplaçant $E$ par la formule de la Q1.11.

$$S=\frac{d^2}{\cos(\alpha/2)}$$

$$\boxed{S=15{,}68\ \mathrm{m^2}}$$

La répartition des lux sur le plan d’activité est étudiée sur les cartes de la question suivante.

### Q1.13

> [!INDICATION]
> Diviser l’exigence du DT1 par l’éclairement d’un seul luminaire. Interpréter le facteur en fonction de la zone où se déroulent les jeux.

> [!INDICATION]
> Sur chaque carte Dialux, suivre les isolux autour du centre et observer si une zone continue atteint le seuil. Comparer le nombre d’appareils parmi les implantations qui satisfont ce critère.

#### Solution

L’exigence est **300 lx sur les plans d’activité**. La valeur obtenue pour un seul luminaire, autour de 140 lx, est insuffisante. Des zones éclairées par plusieurs luminaires doivent se recouvrir.

$$f=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$f=\frac{300\times 2{,}8^2}{2\,200\cos(60^\circ)}$$

$$\boxed{f\approx 2{,}14}$$

Les courbes isolux relient les points qui reçoivent le même éclairement. On évalue la continuité au centre de la salle, où se déroule l’essentiel de l’activité.

| Implantation (DT10) | Nombre de luminaires | Lecture au centre |
|---|---:|---|
| 1 | 19 | Les valeurs restent sous 300 lx. |
| 2 | 29 | Les zones à 300 lx sont ponctuelles, avec des intervalles moins éclairés. |
| 3 | 41 | La courbe à 350 lx délimite une large zone centrale éclairée au-dessus du seuil. |
| 4 | 54 | Le seuil est aussi satisfait, avec un éclairage plus intense et davantage de luminaires. |

**On retient l’implantation 3 (41 luminaires).** C’est la première des configurations proposées qui atteint l’éclairement exigé dans la zone principale d’activité.

### Q1.14

> [!INDICATION]
> Estimer le nombre de surfaces unitaires qui couvrent la pièce, puis appliquer le facteur d’insuffisance fixé par l’énoncé. Choisir le sens de l’arrondi en pensant au mot « minimal ».

#### Solution

Sans correction d’éclairement, le rapport de la surface de la salle $S_{\mathrm{salle}}$ à la surface équivalente $S$ donne le nombre théorique associé à une couverture simple. On multiplie ce rapport par le facteur de 2,15 fixé par l’énoncé pour compenser l’insuffisance.

$$N_{\mathrm{th}}=f\frac{S_{\mathrm{salle}}}{S}$$

$$N_{\mathrm{th}}=\frac{2{,}15\times 215}{15{,}68}$$

$$N_{\mathrm{th}}\approx 29{,}48$$

Il faut arrondir à l’entier supérieur. Le minimum du modèle est **30 luminaires**. Le calcul porte sur une surface globale, et la simulation Dialux contrôle la répartition locale.

### Q1.15

> [!INDICATION]
> Relever l’efficacité du luminaire neuf en lumens par watt. Rapporter l’écart à l’efficacité des anciens tubes.

#### Solution

L’efficacité lumineuse rapporte le flux lumineux produit à la puissance électrique absorbée. Le DT9 donne **107 lm·W⁻¹** pour le luminaire DEL. Il fournit donc environ 27 lumens supplémentaires par watt par rapport aux anciens tubes de 80 lm·W⁻¹.

$$g=\frac{\eta_{\mathrm{DEL}}-\eta_{\mathrm{fluo}}}{\eta_{\mathrm{fluo}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\ \%}$$

Le gain d’efficacité initiale est d’environ 34 %. Le calcul d’économie annuelle utilise ensuite la puissance installée et les durées de fonctionnement.

### Q1.16

> [!INDICATION]
> Partir de la puissance électrique absorbée, totaliser la durée annuelle d’ouverture et convertir la puissance en kilowatts.

> [!INDICATION]
> Calculer l’énergie de la situation de référence. Déterminer la part consommée après gestion, puis appliquer le prix au nombre de kilowattheures évités.

#### Solution

Pour l’hypothèse demandée de 30 luminaires, le DT9 donne une puissance initiale absorbée de **20,5 W par appareil**.

$$P_{\mathrm{totale}}=30\times 20{,}5\ \mathrm{W}$$

$$P_{\mathrm{totale}}=0{,}615\ \mathrm{kW}$$

Les données d’ouverture correspondent à cinq journées de dix heures chacune pendant 36 semaines.

$$t_{\mathrm{ouverture}}=5\times 10\times 36\ \mathrm{h}$$

$$t_{\mathrm{ouverture}}=1\,800\ \mathrm{h}$$

L’énergie de référence suppose que l’éclairage fonctionne durant toute cette période.

$$E_{\mathrm{sans\ gestion}}=P_{\mathrm{totale}}t_{\mathrm{ouverture}}$$

$$E_{\mathrm{sans\ gestion}}=1\,107\ \mathrm{kWh}$$

Une économie de 60 % laisse 40 % de l’énergie de référence à consommer.

$$E_{\mathrm{avec\ gestion}}=0{,}40\,E_{\mathrm{sans\ gestion}}$$

$$\boxed{E_{\mathrm{avec\ gestion}}=442{,}8\ \mathrm{kWh\ par\ an}}$$

L’économie d’énergie est la différence entre les deux consommations. Elle vaut 664,2 kWh par an. En notant $p$ le prix de 0,20 € par kilowattheure, l’économie annuelle s’obtient par

$$\Delta C=p\,\Delta E$$

Le produit de $0{,}20$ par $664{,}2$ donne une **économie annuelle de 132,84 €**.

### Q1.17

> [!INDICATION]
> Reprendre les deux exigences relatives à l’éclairage au DT1. Associer chacune à une réponse du système et à la vérification correspondante.

#### Solution

**Le critère de 300 lx est atteint dans la zone centrale d’activité** avec l’implantation 3 des luminaires DEL, d’après la simulation du DT10. Les trois puits de lumière contribuent à l’éclairage naturel. La **gestion intelligente** module l’éclairage électrique à partir de la lumière ambiante et tient compte de l’occupation et des horaires. Dans le bilan à 30 appareils de la Q1.16, la gestion produit l’économie annoncée de 60 % par hypothèse. Le DT1 vise aussi une baisse de la facture de l’école. Cette exigence s’apprécie avec un bilan financier portant sur tous les usages.

## Partie spécifique — Gestion de l’éclairage de la salle de jeux avec un bus DALI

L’étude de la commande se concentre sur la zone équipée des puits de lumière. Le contrôleur utilise la mesure et les consignes pour transmettre un ordre aux gradateurs. La passerelle ajoute ensuite l’accès depuis le réseau de l’école.

## Partie A — Comment acquérir l’information de luminosité pour piloter le système d’éclairage ?

### QA.1

> [!INDICATION]
> Repérer dans le DTS1 les sources de l’information automatique et manuelle, le composant qui décide et le support qui relie les équipements.

#### Solution

Sur le DRS1, les fonctions se lisent de gauche à droite.

| Fonction | Constituants à renseigner | Rôle |
|---|---|---|
| **Acquérir** | Capteur de luminosité et de présence avec interface DALI et boutons variateurs avec interface DALI | Obtenir des mesures et recueillir les commandes de l’utilisateur. |
| **Traiter** | Contrôleur DALI | Exploiter les informations pour calculer la commande d’éclairage. |
| **Communiquer** | Bus à deux fils « Ligne DALI » | Acheminer les données entre équipements, dont la commande du contrôleur vers les gradateurs. |

Le gradateur exploite l’ordre reçu pour agir sur la puissance du luminaire associé.

### QA.2

> [!INDICATION]
> Lire ce qui est envoyé au contrôleur par les capteurs puis par les boutons variateurs. Pour chaque nom, déterminer si les valeurs désignent un état à deux possibilités ou un niveau numérique.

#### Solution

Le DTS2 associe les messages 2 et 4 à l’acquisition automatique. Les messages 6, 8 et 10 correspondent à la commande par les boutons.

| Nom | Désignation | Type retenu |
|---|---|---|
| `P` | État de présence, `True` si une présence est détectée et `False` dans l’autre cas | **Booléen** |
| `L` | Éclairement ambiant mesuré, compris entre 0 et 10 000 lx | **Entier**, si transmis en lux entiers |
| `E` | État du bouton variateur, `ON` ou `OFF` | **Booléen** |
| `V` | Niveau lumineux demandé par l’utilisateur, de 0 à 10 000 | **Entier**, si la consigne progresse par unités |

Pour `E`, `ON` et `OFF` désignent deux états et peuvent être codés par un booléen. Pour `L` et `V`, le DTS2 fournit les plages. Un codage en réel convient également si le système doit conserver des fractions d’unité.

### QA.3

> [!INDICATION]
> Utiliser la loi de la photodiode aux deux extrémités. Pour dimensionner la résistance, associer au courant maximal la tension maximale du schéma équivalent.

> [!INDICATION]
> Examiner le rôle du filtre pour les fréquences élevées par rapport aux variations d’éclairement que le contrôleur doit suivre.

#### Solution

La photodiode BPW21 délivre un courant proportionnel à l’éclairement. Avec $E_x$ exprimé en lux et $I_p$ en microampères, la loi numérique du sujet est

$$I_p=\frac{E_x}{100}$$

$$\boxed{I_p(0\ \mathrm{lx})=0\ \mu\mathrm{A}}$$

$$\boxed{I_p(1\,000\ \mathrm{lx})=10\ \mu\mathrm{A}}$$

Le schéma équivalent de la figure 3 donne une tension de sortie positive proportionnelle au courant.

$$V_{\mathrm{out}}=R_F I_p$$

Pour obtenir 5 V à 1 000 lx, on convertit 10 microampères en $10\times 10^{-6}$ A avant la division.

$$R_F=\frac{V_{\mathrm{out,max}}}{I_{p,\mathrm{max}}}$$

$$R_F=\frac{5}{10\times 10^{-6}}\ \Omega$$

$$\boxed{R_F=5{,}0\times 10^5\ \Omega}$$

La tension est nulle pour un courant nul et varie linéairement, ce qui couvre 0 à 5 V pour la plage étudiée. Le condensateur et la résistance constituent un **filtre passe-bas** de coupure à 15 Hz. Il préserve les évolutions lentes de la lumière utile et atténue les fluctuations rapides et le bruit avant la conversion.

### QA.4

> [!INDICATION]
> Dénombrer les mots binaires possibles avec dix bits. Le quantum correspond à l’écart de tension entre deux seuils successifs dans le modèle fourni.

> [!INDICATION]
> Pour la conversion binaire finale, garder la partie entière du quotient puis la décomposer en puissances de deux. Vérifier la longueur du mot demandé.

#### Solution

Chaque bit a deux états. Le nombre de mots distincts se calcule par

$$N_{\mathrm{valeurs}}=2^{10}$$

Il y a **1 024 mots**, du code 0 au code 1 023. Selon la définition du sujet, le quantum est la plage d’entrée divisée par le nombre de niveaux.

$$q=\frac{P_e}{2^n}$$

$$q=\frac{5}{1\,024}\ \mathrm{V}$$

$$\boxed{q\approx 4{,}88\ \mathrm{mV}}$$

Avec $U_e$ de 100 mV, soit 0,100 V, le quotient vaut

$$N_{100}=\frac{U_e}{q}$$

$$N_{100}=\frac{0{,}100}{5/1\,024}$$

$$N_{100}=20{,}48$$

La partie entière est **20**. Les poids $2^4$ et $2^2$ sont les seuls retenus. On obtient `10100`, que l’on complète à gauche par des zéros pour former le **mot sur 10 bits `0000010100`**.

> [!METHODE]
> Pour calculer le code à partir d’une tension, garder le quantum non arrondi et utiliser la même unité pour la tension et le quantum. L’énoncé précise ici de retenir la partie entière.

### QA.5

> [!INDICATION]
> Attribuer à chaque bit à 1 son poids, en comptant les positions à partir de la droite. Identifier sur le DTS3 l’axe du code décimal et celui du niveau lumineux.

#### Solution

En numérotant les positions depuis 0 à droite, les bits à 1 occupent les positions 7, 5, 4 et 2.

$$\left(0010110100\right)_2=2^7+2^5+2^4+2^2$$

$$\boxed{\left(0010110100\right)_2=180_{10}}$$

Tracer mentalement l’horizontale d’ordonnée 180 sur le DTS3, jusqu’à la courbe, puis descendre verticalement sur l’axe « Relative lighting level % ». L’abscisse lue est d’environ **30 % de l’éclairement maximal**.

> [!PIEGE]
> La courbe donnée est non linéaire. La conversion utilise l’abaque, avec le code en ordonnée et le pourcentage en abscisse.

### QA.6

> [!INDICATION]
> Suivre le signal de la lumière incidente jusqu’au gradateur. À chaque étape, préciser la forme de l’information obtenue et son utilité pour la suivante.

#### Solution

1. La **photodiode** transforme l’éclairement en courant analogique. En mode automatique, le DTS2 indique aussi que le contrôleur demande l’état de présence et interroge régulièrement le capteur de luminosité. Les boutons transmettent l’état et la consigne en mode manuel.
2. Le **conditionnement** convertit le courant en tension compatible avec la plage d’entrée 0 à 5 V. Le filtre atténue les variations rapides qui perturberaient la mesure exploitée.
3. Le **CAN** transforme la tension analogique en un mot binaire sur 10 bits accessible au microcontrôleur.
4. Le **contrôleur DALI** utilise ces informations pour calculer le niveau de commande. Le DTS2 indique un ordre de priorité qui place l’état du bouton puis la consigne manuelle devant la présence et la luminosité ambiante.
5. Le **bus DALI** transmet l’ordre numérique aux gradateurs concernés lorsque les informations changent. Les gradateurs règlent la puissance des luminaires. Le niveau lumineux obtenu agit ensuite sur la mesure du capteur, comme l’indique le message 14 du DTS2.

## Partie B — Comment piloter le système à distance ?

### QB.1

> [!INDICATION]
> Dans la liste du DTS4, identifier les interfaces de communication réseau filaires et sans fil.

#### Solution

Le Raspberry Pi 4 possède un port **Ethernet Gigabit**. Il dispose aussi du **Wi-Fi bibande 2,4 et 5 GHz** avec prise en charge du 802.11ac et du **Bluetooth 5.0**, dont le Bluetooth Low Energy (BLE). La liaison choisie pour la passerelle est le câble Ethernet. La mention PoE désigne la possibilité d’alimenter la carte via ce câble avec une carte d’extension dédiée.

### QB.2

> [!INDICATION]
> Repérer la ligne de la classe B dans le DTS5. Pour retrouver les effectifs, compter les bits libres du réseau et de l’hôte dans une adresse IPv4 de cette classe.

#### Solution

Une adresse IPv4 a 32 bits. Dans l’adressage de classe B du sujet, le masque réseau réserve les 16 premiers bits au réseau. Parmi ces bits, les deux premiers sont imposés et valent `10`. Il reste donc 14 bits libres pour numéroter les réseaux.

$$N_{\text{réseaux}}=2^{14}$$

Cela donne **16 384 réseaux**. Les 16 derniers bits codent la partie hôte. La combinaison où ils sont tous à zéro identifie le réseau et celle où ils sont tous à un identifie la diffusion. Les autres combinaisons servent aux équipements.

$$N_{\text{hôtes}}=2^{16}-2$$

Il y a **65 534 hôtes adressables par réseau**, conformément au tableau du DTS5.

### QB.3

> [!INDICATION]
> Avec le masque fourni, faire varier la partie hôte en écartant les deux adresses réservées. Pour identifier la passerelle, chercher dans le tableau la ligne de son adresse MAC.

#### Solution

Le masque **`255.255.0.0`** fixe les 16 premiers bits, soit les octets `172.16`. Les deux derniers octets codent les hôtes.

| Usage | Adresse |
|---|---|
| Réseau (bits hôte tous à 0) | `172.16.0.0` |
| Premier hôte | **`172.16.0.1`** |
| Dernier hôte | **`172.16.255.254`** |
| Diffusion (bits hôte tous à 1) | `172.16.255.255` |

La plage utilisable est comprise entre le premier et le dernier hôte, bornes incluses. La MAC `28:47:E6:D5:62:44` figure dans le DTS6 avec des tirets comme séparateurs. Sur la ligne correspondante, le Raspberry Pi reçoit l’adresse **`172.16.48.41`**. Le statut `Static` et l’expiration `N/A` caractérisent une attribution fixe à cette MAC dans le tableau du DHCP. Cette adresse est une adresse privée du réseau local.

### QB.4

> [!INDICATION]
> Dans l’ouverture du formulaire, relever l’attribut qui fixe le mode d’envoi des données.

#### Solution

Dans le formulaire du DTS7, l’attribut `method="get"` indique que le navigateur utilise **GET** lorsque le formulaire est soumis. L’attribut `action="save_seuil.php"` indique le script destinataire.

### QB.5

> [!INDICATION]
> Relever la cible du formulaire et les attributs `name` de ses champs. Lire les deux valeurs saisies dans l’aperçu du DTS7.

> [!INDICATION]
> Pour chacun des deux appuis, examiner le type et la valeur du bouton. Utiliser la construction décrite au DTS8 pour assembler l’adresse.

#### Solution

L’appui sur « Valider » appelle **`save_seuil.php`**, la cible donnée par `action`. En GET, les champs sont encodés sous la forme `nom=valeur` dans la chaîne ajoutée à l’URL. Le premier séparateur est `?`, puis `&` sépare les champs. Les valeurs de l’aperçu sont 250 pour `Z1` et 300 pour `Z2`. Les deux boutons sont de type `submit` et portent le nom `btn`. La valeur de `btn` est celle du bouton actionné. En reprenant la forme d’adresse HTTP du DTS8, on obtient les deux URL suivantes.

| Bouton actionné | URL |
|---|---|
| **Valider** | `http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Valider` |
| **Annuler** | `http://www.serverdali.fr/save_seuil.php?Z1=250&Z2=300&btn=Annuler` |

Le serveur reçoit les deux seuils dans les deux cas. La valeur de `btn` lui permet de traiter la validation ou l’annulation selon la logique du script.

### QB.6

> [!INDICATION]
> Suivre un seuil depuis le navigateur jusqu’au luminaire. Identifier le rôle du Raspberry Pi et celui de la carte ajoutée, pour les deux liaisons de la passerelle.

#### Solution

Le formulaire Web sert à **régler à distance le seuil de chaque zone**. Les valeurs saisies passent par le réseau IP. Le **Raspberry Pi 4**, connecté en Ethernet et joignable à une adresse fixe sur le réseau de l’école, sert de passerelle. Sa carte **AL DALI HAT** assure l’interface avec la ligne DALI à deux fils. Les réglages sont ainsi utilisables pour la régulation de la zone correspondante, et le bus transmet aux gradateurs les commandes de niveau destinées aux luminaires.

## Bilan

- **Isolation et régulation.** Calculer les résistances d’une paroi couche par couche, puis comparer leur somme au seuil du bon composant. Pour une commande tout ou rien, utiliser le temps de marche comme indicateur de l’énergie fournie à puissance constante. Les Q1.4 à Q1.7 reprennent ces deux méthodes et montrent l’intérêt de préciser la durée et le périmètre de la simulation.
- **Éclairage.** Revoir la différence entre flux en lumens, éclairement en lux, efficacité en lumens par watt et puissance en watts. La Q1.13 vérifie la distribution de l’éclairement sur un plan. La Q1.16 passe de la puissance totale et des heures d’usage aux kilowattheures, puis à la dépense annuelle.
- **Acquisition.** Les QA.3 à QA.5 font successivement appliquer la loi d’un capteur, dimensionner son conditionnement, calculer un quantum, convertir un code et lire une loi de commande. Écrire l’unité de l’entrée à chaque étape aide à suivre ce que représente le nombre obtenu.
- **Pilotage à distance.** L’adresse du réseau et le masque permettent de déterminer la plage d’adresses utilisables par les hôtes. Le tableau DHCP relie la MAC à l’IP. Dans un formulaire GET, `method`, `action`, `name` et la valeur du bouton actionné suffisent à construire la chaîne de requête pour les valeurs saisies.
