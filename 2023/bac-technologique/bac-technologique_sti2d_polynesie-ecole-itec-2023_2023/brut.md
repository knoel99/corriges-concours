# Bac technologique STI2D — Polynésie, École ITEC 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3705e89c8546b651d48201eb89d6921cfecd0429#diff-bedc1bb4bbe2c2a6fdb0269463c425f908fe3f7952d54af0cee69c5829466da7) |

## Présentation du sujet

Cette épreuve de quatre heures étudie la rénovation de l’école maternelle Charles-de-Gaulle à Mons-en-Barœul. La partie commune (12 points) porte sur l’isolation extérieure d’une salle de classe et l’éclairage de la salle de jeux. La partie spécifique ITEC (8 points) étudie l’accès au réfectoire par une plateforme élévatrice FlexStep et la possibilité d’augmenter sa vitesse d’ascension.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

#### Solution

- **Environnemental** — Isoler les murs extérieurs diminue les déperditions de chaleur et donc l’énergie nécessaire au chauffage.
- **Sociétal** — Rendre le réfectoire accessible aux personnes à mobilité réduite permet à tous les élèves de bénéficier du service de restauration scolaire.
- **Économique** — Le DT1 fixe un objectif de baisse de la facture énergétique de l’école de 30 à 50 %, ce qui permettrait de réduire les dépenses de fonctionnement.

### Q1.2

#### Solution

L’école est un bâtiment existant construit après 1948. La surface de plancher du DT1 est de 1 500 m², au-dessus du seuil de 1 000 m², et le coût des travaux dépasse 25 % de la valeur du bâti. Cette succession de critères conduit, dans le DT2, à la **réglementation thermique globale des bâtiments existants**.

### Q1.3

#### Solution

Le besoin bioclimatique $B_{\mathrm{bio}}$ caractérise les besoins du bâtiment en chauffage, rafraîchissement et éclairage artificiel. Il est à limiter par une conception adaptée. Le coefficient $U_{\text{bât}}$ caractérise l’isolation globale. La consommation d’énergie primaire $C_{\mathrm{ep}}$ doit diminuer d’au moins 30 % par rapport à l’état initial et respecter sa valeur de référence. La température opérative $T_{\mathrm{ic}}$ en période d’occupation lors d’un jour chaud doit rester sous sa référence. Des performances minimales s’appliquent aussi aux composants.

| Scénario du DT4 | Baisse de la consommation primaire | Consommation du projet (kWh d’énergie primaire par m²) | Consommation de référence (même unité) |
| --- | ---: | ---: | ---: |
| 1 | 32,58 % | 171,04 | 144,26 |
| 2 | 60,81 % | 99,43 | 133,47 |

Le scénario 1 dépasse sa consommation de référence. Le scénario 2 satisfait les deux critères de consommation, la limite de $U_{\text{bât}}$, le critère $T_{\mathrm{ic}}$ et les garde-fous. **On retient le scénario 2**, qui ajoute une VMC double flux et le remplacement de l’éclairage à la rénovation des murs, de la toiture et des menuiseries.

### Q1.4

#### Solution

Pour chaque couche homogène, on applique la relation suivante.

$$R=\frac{e}{\lambda}$$

| Composant du DR1 | Calcul $e/\lambda$ | Résistance (m²·K·W⁻¹) |
| --- | ---: | ---: |
| Béton plein armé | $0{,}20/2{,}3$ | **0,087** |
| Polystyrène expansé | $0{,}05/0{,}05$ | **1,00** |
| Panneau sandwich en mousse rigide | $0{,}14/0{,}022$ | **6,36** |

### Q1.5

#### Solution

On additionne les résistances des trois couches et les résistances superficielles intérieure et extérieure. Le DR1 exclut la lame d’air et la vêture en brique du calcul en raison de la non-étanchéité de l’ensemble.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\mathrm{m^2\,K\,W^{-1}}$$

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\,\mathrm{m^2\,K\,W^{-1}}}$$

**Le mur rénové respecte le seuil de rénovation du DT5**, fixé à 2,3 m²·K·W⁻¹ pour les murs dans le tableau du sujet.

### Q1.6

#### Solution

Sur le DR2, **B** est le cadre supérieur gauche qui contient la commande et le chauffage. **C** est le cadre à droite qui contient le volume d’air et le capteur de température intérieure. **A** est le cadre inférieur relié au générateur de température extérieure et à la paroi.

| Paramètre du DR2 | Type |
| --- | --- |
| Conductivité thermique de la paroi | **Interne** |
| Épaisseur de la paroi | **Interne** |
| Variations de la température extérieure | **Externe** |
| Variations de la température intérieure | **Interne** |

### Q1.7

#### Solution

Pour la même évolution de la température extérieure pendant 12 h, la régulation maintient la salle entre environ 18 et 20 °C dans les deux simulations. Après rénovation, la température intérieure descend moins vite entre deux activations du chauffage. Le DT6 montre **23 impulsions avant rénovation et 5 après**. En multipliant par la durée moyenne de 305 s par impulsion, on obtient respectivement 7 015 s et 1 525 s de chauffage.

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$R_t=\frac{7015}{1525}$$

$$\boxed{R_t=4{,}6}$$

Pour le scénario 2 retenu, la colonne « Chauffage » du DT4 donne 188,176 kWh d’énergie primaire par m² à l’état initial et 53,841 après travaux.

$$R_c=\frac{E_{\mathrm{avant}}}{E_{\text{après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

À puissance de chauffage identique, la durée est proportionnelle à l’énergie fournie par les radiateurs. Le gain simulé pour la salle est plus marqué que celui calculé pour le chauffage de l’école entière. Le modèle du DR2 limite le bilan à la capacité thermique de l’air d’une salle, aux déperditions par la paroi extérieure équivalente et à un chauffage tout ou rien. Il impose une évolution de température extérieure sur 12 h. Les échanges par les autres parois, le renouvellement d’air et les apports des occupants ou du soleil restent hors de ce modèle simplifié.

### Q1.8

#### Solution

Le DT1 autorise une surcharge de 10 kg·m⁻². Le panneau à âme en laine de roche et parements en acier pèse 19,5 kg·m⁻². **Le panneau en mousse rigide et parements en aluminium est retenu**, avec 4,48 kg·m⁻².

Pour la même unité fonctionnelle (1 m² de paroi pendant 50 ans), son impact climatique est de 6,99 kg éq. CO₂, contre 47,7 pour le panneau laine de roche et acier. Sa plus faible conductivité, 0,022 W·m⁻¹·K⁻¹ contre 0,043, lui donne une résistance supérieure à épaisseur égale. Dans la paroi étudiée, il contribue à atteindre 7,62 m²·K·W⁻¹, au-dessus du seuil de rénovation.

### Q1.9

#### Solution

**L’isolation extérieure par le panneau en mousse rigide répond au critère thermique du mur et sa masse surfacique est compatible avec la surcharge maximale.** Elle réduit le besoin de chauffage à confort modélisé comparable, ce qui contribue à réduire la facture énergétique. Le panneau présente aussi l’impact climatique le plus faible des deux produits comparés. L’ITE fait partie du scénario 2, qui satisfait les critères à l’échelle de l’école.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie DEL est-il nécessaire ?

### Q1.10

#### Solution

Le coût d’achat de la DEL est plus élevé sur le DT8. Sa courbe de coût global croît plus lentement et la même lampe dure au moins les dix années représentées. À cette échéance, le graphe donne environ 20 € pour la DEL, 25 € pour la fluocompacte et 78 € pour l’halogène. **La DEL présente le coût global le plus faible sur dix ans et la durée d’usage avant remplacement la plus longue dans cette comparaison.**

### Q1.11

#### Solution

Le DT9 donne un flux lumineux initial **de 2 200 lm** et un angle d’ouverture du faisceau de lumière **de 120°**. À 2,8 m du plan d’activité, la relation fournie donne l’éclairement d’un luminaire.

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2200\cos(60^\circ)}{2{,}8^2}\,\mathrm{lx}$$

$$\boxed{E\approx 140\,\mathrm{lx}}$$

### Q1.12

#### Solution

La surface éclairée se déduit de la relation entre le flux et l’éclairement.

$$S=\frac{\Phi}{E}$$

$$S=\frac{d^2}{\cos(\alpha/2)}$$

$$S=\frac{2{,}8^2}{0{,}5}\,\mathrm{m^2}$$

$$\boxed{S\approx 15{,}68\,\mathrm{m^2}}$$

### Q1.13

#### Solution

Le DT1 exige **300 lx sur les plans d’activité**. Les 140 lx d’un seul luminaire sont insuffisants. On peut retenir ce modèle en combinant plusieurs luminaires.

$$F=\frac{E_{\text{exigé}}}{E_{\mathrm{luminaire}}}$$

$$F\approx\frac{300}{140{,}306}$$

$$\boxed{F\approx 2{,}14}$$

**L’implantation 3, avec 41 luminaires, convient à la zone centrale d’activité.** Sur le DT10, la première implantation reste sous 300 lx et la deuxième n’atteint ce seuil que localement. La troisième donne environ 350 lx ou davantage au centre. La quatrième éclaire davantage le centre et mobilise 54 luminaires.

### Q1.14

#### Solution

On majore le quotient de la surface totale par la surface éclairée par un luminaire avec le facteur imposé de 2,15. Le résultat doit être arrondi à l’entier supérieur.

$$N_{\mathrm{th}}=F\frac{S_{\mathrm{salle}}}{S}$$

$$N_{\mathrm{th}}\approx 2{,}15\times\frac{215}{15{,}68}$$

On obtient environ 29,48, d’où **30 luminaires au minimum dans ce calcul théorique**.

### Q1.15

#### Solution

L’efficacité lumineuse du CoreLine Downlight est de **107 lm·W⁻¹** d’après le DT9. Le gain relatif est calculé par rapport aux 80 lm·W⁻¹ des anciens tubes.

$$g=\frac{\eta_{\mathrm{DEL}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

### Q1.16

#### Solution

L’ouverture annuelle représente $5\times10\times36$ heures, soit 1 800 h. Chaque luminaire absorbe 20,5 W selon le DT9. Les 30 luminaires totalisent donc 615 W, soit 0,615 kW.

$$E_{\text{réf}}=P_{\mathrm{tot}}t_{\mathrm{ouverture}}$$

$$E_{\text{réf}}=1107\,\mathrm{kWh}$$

Une économie de 60 % laisse 40 % de cette consommation.

$$E_{\text{gérée}}=(1-0{,}60)E_{\text{réf}}$$

$$\boxed{E_{\text{gérée}}=442{,}8\,\mathrm{kWh}}$$

Avec 664,2 kWh économisés et un prix unitaire $p_{\mathrm{kWh}}$ de 0,20 €, le gain financier est le suivant.

$$G=(E_{\text{réf}}-E_{\text{gérée}})p_{\mathrm{kWh}}$$

$$\boxed{G=132{,}84\,\text{euros sur un an}}$$

### Q1.17

#### Solution

**Le choix des DEL et de leur gestion répond à l’exigence d’éclairage du DT1** avec l’implantation 3 pour la zone d’activité centrale. Le DT9 indique que les luminaires sont graduables et pilotables par l’interface DALI. La gestion peut ainsi tenir compte de la lumière naturelle apportée par les puits de lumière, des horaires et de la présence des usagers.

## Partie spécifique — Innovation technologique et éco-conception

## Partie A — Comment mettre en conformité un bâtiment pour accueillir les personnes à mobilité réduite ?

### QA.1

#### Solution

La fiche 35 du DTS1 classe l’accès couloir–salle à manger au niveau 1 pour le handicap moteur, soit « non accessible ». Elle préconise **d’installer un dispositif élévateur conforme aux dispositions d’accessibilité qu’elle cite**. Le FlexStep retenu permet à l’élève venant de la classe n° 2 de passer du couloir au réfectoire en restant dans son fauteuil. Son mode escalier maintient le passage habituel des autres usagers.

### QA.2

#### Solution

La figure 1 donne 43,89 m NGF pour la salle à manger et 44,36 m NGF pour le couloir. La hauteur à franchir est la valeur absolue de la différence des cotes.

$$h=\lvert z_{\mathrm{couloir}}-z_{\mathrm{salle}}\rvert$$

$$h=\lvert44{,}36-43{,}89\rvert\,\mathrm{m}$$

$$\boxed{h=470\,\mathrm{mm}}$$

**Le modèle trois marches convient**, car le DTS4 le prévoit pour un dénivelé de 360 à 550 mm.

### QA.3

#### Solution

Le DTS2 demande de vérifier **une vitesse de déplacement limitée à 15 cm·s⁻¹** et **une précision d’arrêt de ±10 mm** autour du niveau du palier.

### QA.4

#### Solution

Le DTS3 montre que la plateforme reste horizontale au cours de la montée. Son mouvement par rapport au bâtiment est une **translation rectiligne verticale**. Le DTS5 permet de décomposer le mouvement en trois phases.

| Phase | Intervalle lu (s) | Nature du mouvement |
| --- | --- | --- |
| 1 | 0 à 1,5 | Rectiligne accéléré, avec une accélération approximativement constante |
| 2 | 1,5 à 9,0 | Rectiligne quasi uniforme |
| 3 | 9,0 à 10,5 | Rectiligne ralenti jusqu’à l’arrêt, avec une décélération approximativement constante |

### QA.5

#### Solution

Le palier du DTS5 donne **une vitesse maximale d’environ 5,25 cm·s⁻¹**. La plateforme part du repos et accélère pendant 1,5 s en phase 1.

$$X_1=\tfrac{1}{2}at_1^2$$

$$X_1=\tfrac{1}{2}\times3{,}5\times1{,}5^2\,\mathrm{cm}$$

$$\boxed{X_1\approx3{,}94\,\mathrm{cm}}$$

En phase 2, la vitesse reste proche du maximum pendant 7,5 s.

$$X_2=V_{\max}(t_2-t_1)$$

$$X_2=5{,}25\times7{,}5\,\mathrm{cm}$$

$$\boxed{X_2\approx39{,}38\,\mathrm{cm}}$$

Avec les 3,94 cm de phase 3 et les valeurs intermédiaires avant arrondi, on obtient la course totale.

$$X_T=X_1+X_2+X_3$$

$$\boxed{X_T\approx47{,}25\,\mathrm{cm}}$$

### QA.6

#### Solution

La vitesse maximale de 5,25 cm·s⁻¹ reste sous la limite de 15 cm·s⁻¹. L’écart d’arrêt se déduit de la comparaison de la course avec la hauteur à franchir de 47,0 cm.

$$\Delta=\lvert X_T-h\rvert$$

$$\Delta\approx\lvert47{,}25-47{,}0\rvert\,\mathrm{cm}$$

$$\boxed{\Delta\approx2{,}5\,\mathrm{mm}}$$

Cet écart est inférieur aux 10 mm admissibles. **Les deux critères du DTS2 sont satisfaits pour l’essai**, dans la précision des relevés du dossier.

## Partie B — Est-il possible d’améliorer les performances déjà attendues ?

### QB.1

#### Solution

Le constructeur annonce 5,25 cm·s⁻¹ et le DTS2 fixe la limite à 15 cm·s⁻¹. On rapporte la vitesse annoncée à la limite.

$$q=\frac{V_{\mathrm{constructeur}}}{V_{\mathrm{limite}}}$$

Le quotient $5{,}25/15$ donne **35 % de la limite**, soit un écart de 65 % par rapport à cette limite.

### QB.2

#### Solution

Pour accroître la vitesse de la tige (5) et de la plateforme (6), on peut **augmenter la fréquence de rotation du moteur (1)**, **augmenter le rapport sortie sur entrée du réducteur (2)** ou **augmenter le pas de l’ensemble vis (3)–écrou (4)**.

### QB.3

#### Solution

**Le réducteur adapte la transmission du moteur à la vis.** Il diminue la fréquence de rotation et augmente le couple disponible en sortie dans les conditions de fonctionnement considérées.

### QB.4

#### Solution

Le rapport de réduction est défini comme le rapport de la fréquence de rotation de la vis à celle du moteur.

$$N_3=R_2N_{\mathrm{mot}}$$

$$N_3=0{,}35\times3000\,\mathrm{tr\,min^{-1}}$$

$$\boxed{N_3=1050\,\mathrm{tr\,min^{-1}}}$$

### QB.5

#### Solution

Chaque tour de vis déplace l’écrou et la tige de la valeur du pas $p$. La plateforme se déplace à la vitesse de la tige.

$$V_6=N_3p$$

$$V_6=1050\times3\,\mathrm{mm\,min^{-1}}$$

$$V_6=3150\,\mathrm{mm\,min^{-1}}$$

$$\boxed{V_6=5{,}25\,\mathrm{cm\,s^{-1}}}$$

### QB.6

#### Solution

Les 5,25 cm·s⁻¹ calculés correspondent à la vitesse de sortie de tige annoncée au DTS4 et au palier mesuré au DTS5. Cette vitesse reste sous 15 cm·s⁻¹. **La cinématique de l’actionneur est validée pour la vitesse d’ascension prévue.**

### QB.7

#### Solution

La limite de 15 cm·s⁻¹ équivaut à 9 000 mm·min⁻¹. À pas et fréquence du moteur fixés, on isole le rapport nécessaire dans l’expression de la vitesse.

$$R_{2,\mathrm{lim}}=\frac{V_{\mathrm{limite}}}{N_{\mathrm{mot}}p}$$

$$R_{2,\mathrm{lim}}=\frac{9000}{3000\times3}$$

$$\boxed{R_{2,\mathrm{lim}}=1}$$

Il faut un rapport **1:1** pour atteindre la vitesse limite du DTS2.

### QB.8

#### Solution

À distance $X_2$ identique, la phase 2 dure actuellement 7,50 s. À la vitesse limite, elle durerait le temps suivant.

$$t_{2,\mathrm{lim}}=\frac{X_2}{V_{\mathrm{limite}}}$$

$$t_{2,\mathrm{lim}}=\frac{39{,}375}{15}\,\mathrm{s}$$

$$t_{2,\mathrm{lim}}=2{,}625\,\mathrm{s}$$

$$\Delta t_2=t_{2,\mathrm{actuel}}-t_{2,\mathrm{lim}}$$

$$\boxed{\Delta t_2=4{,}875\,\mathrm{s}}$$

**Le gain théorique est d’environ 4,88 s, soit 65 % de la durée de la phase 2.**

### QB.9

#### Solution

La fréquence de rotation doit être exprimée en tours par seconde avant de la convertir en vitesse angulaire.

$$\omega_{\mathrm{mot}}=\frac{2\pi N_{\mathrm{mot}}}{60}$$

$$\omega_{\mathrm{mot}}=100\pi\,\mathrm{rad\,s^{-1}}$$

$$\boxed{\omega_{\mathrm{mot}}\approx314\,\mathrm{rad\,s^{-1}}}$$

La puissance mécanique vaut 200 W puisque le rendement du moteur est pris égal à 1.

$$C_{\mathrm{mot}}=\frac{P_{\mathrm{mot}}}{\omega_{\mathrm{mot}}}$$

$$\boxed{C_{\mathrm{mot}}\approx0{,}637\,\mathrm{N\,m}}$$

### QB.10

#### Solution

À un rendement $\eta_2$ de 0,95, la puissance à la vis vaut 95 % de celle fournie par le moteur.

$$C_{\mathrm{vis}}\omega_3=\eta_2 C_{\mathrm{mot}}\omega_{\mathrm{mot}}$$

$$C_{\mathrm{vis}}=\frac{\eta_2 C_{\mathrm{mot}}}{R_{2,\mathrm{lim}}}$$

$$C_{\mathrm{vis}}=\frac{0{,}95}{1}\times\frac{200}{100\pi}\,\mathrm{N\,m}$$

$$\boxed{C_{\mathrm{vis}}\approx0{,}605\,\mathrm{N\,m}}$$

### QB.11

#### Solution

Le rapport 1:1 donnerait 15 cm·s⁻¹ sur le plan cinématique. À ce rapport, les 0,605 N·m transmis à la vis sont inférieurs au seuil de 1 N·m nécessaire à l’entraînement. **Le seul changement du rapport de réduction ne permet donc pas d’atteindre cette vitesse avec le moteur et le pas de vis retenus.**

## Bilan

Le scénario 2 et le panneau à âme en mousse rigide satisfont les critères thermiques étudiés. Pour la salle de jeux, l’implantation DEL à 41 luminaires assure l’éclairement demandé sur la zone centrale et le modèle permet une gestion intelligente. Le FlexStep trois marches franchit le dénivelé de 470 mm dans les conditions de l’essai. L’augmentation à 15 cm·s⁻¹ par modification du seul réducteur laisse un couple trop faible à la vis.
