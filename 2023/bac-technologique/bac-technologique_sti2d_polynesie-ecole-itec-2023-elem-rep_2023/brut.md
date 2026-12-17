# Bac technologique STI2D — Polynésie, ITEC, 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f7139f067b26de304f61e0b6d8199c5c50722b87#diff-d0e8f850b01a4faacc47c54f176daa3aadad8d507707fbfad592872df3dc3665) |

## Présentation du sujet

L’école maternelle Charles de Gaulle de Mons-en-Barœul doit réduire sa facture énergétique et rendre son réfectoire accessible aux élèves en fauteuil roulant. L’épreuve de 4 h comporte deux parties indépendantes et obligatoires.

- **Partie commune** (12 points, 2 h 30) — Étude de l’isolation d’une salle de classe et de l’éclairage de la salle de jeux, de Q1.1 à Q1.17.
- **Partie spécifique ITEC** (8 points, 1 h 30) — Choix d’une plateforme élévatrice et étude de la transmission de ses vérins électriques, de QA.1 à QA.6 puis de QB.1 à QB.11.

## Partie commune — Analyse thermique et gestion de l’éclairage d’une école

Le cahier des charges vise une baisse de 30 à 50 % de la facture énergétique de l’école. Les tableaux des documents réponses DR1 et DR2 sont complétés en Q1.4 à Q1.6.

## Partie 1 — L’isolation des bâtiments anciens par l’extérieur (ITE) constitue-t-elle un bon investissement ?

### Q1.1

#### Solution

**Oui, la rénovation répond aux trois piliers du développement durable.**

- **Environnement.** L’isolation des parois limite les déperditions et réduit les besoins en énergie pour le chauffage.
- **Société.** L’aménagement du cheminement vers le réfectoire permet aux élèves à mobilité réduite d’y accéder.
- **Économie.** La baisse des consommations doit alléger les dépenses d’énergie de la commune.

### Q1.2

#### Solution

L’école est un bâtiment existant construit après 1948. Sa surface de plancher de 1 500 m² dépasse 1 000 m² et le coût des travaux de rénovation thermique excède 25 % de la valeur du bâtiment. Ces trois conditions du DT1 conduisent, sur l’organigramme du DT2, à la **RT globale de l’existant, définie dans le dossier par l’arrêté du 13 juin 2008**.

### Q1.3

#### Solution

D’après le DT3, le besoin bioclimatique $B_{\mathrm{bio}}$ caractérise les besoins de chauffage, de refroidissement et d’éclairage liés à la conception du bâti. Ce besoin doit être inférieur à sa référence (DT2). Le DT4 contrôle l’isolation d’ensemble par le coefficient $U_{\text{bât}}$, qui doit rester sous le maximum admis.

La consommation d’énergie primaire $C_{\mathrm{ep}}$ doit diminuer d’au moins 30 % par rapport à l’état initial et rester sous la référence du scénario. Par temps chaud, la température opérative maximale $T_{\mathrm{ic}}$ pendant l’occupation doit rester sous sa référence. L’isolation, la ventilation et le chauffage doivent aussi respecter les performances minimales du DT3, les « garde-fous ».

```text
Contrôle du DT4                          Scénario 1  Scénario 2
U du bâti en W/(m²·K), maximum 0,934          0,576       0,576
Baisse de la consommation totale            32,58 %     60,81 %
Projet en kWh d’énergie primaire par m²      171,04       99,43
Référence dans la même unité                 144,26      133,47
Confort d’été                              Conforme    Conforme
Garde-fous                                Conformes   Conformes
```

Pour une consommation initiale de 253,687 kWh d’énergie primaire par m², le plafond correspondant à la baisse exigée vaut

$$C_{\mathrm{seuil}}=(1-0{,}30)\,C_{\mathrm{ep,initiale}}$$

$$C_{\mathrm{seuil}}\approx177{,}58\,\mathrm{kWh_{ep}/m^2}.$$

Les deux projets respectent ce plafond. La consommation du scénario 1 reste toutefois supérieure aux 144,26 kWh d’énergie primaire par m² de sa référence. **Seul le scénario 2 est conforme.** Il complète l’isolation des murs et de la toiture et le remplacement des menuiseries par une ventilation mécanique contrôlée double flux et un nouvel éclairage.

### Q1.4

#### Solution

Pour une couche homogène d’épaisseur $e$ et de conductivité thermique $\lambda$, la résistance thermique surfacique vaut

$$R=\frac{e}{\lambda}.$$

Les trois résistances à reporter dans le DR1 sont **0,09**, **1,00** et **6,36 m²·K/W**.

```text
Composant du DR1          e (m)  λ (W/(m·K))  R (m²·K/W)
Surface intérieure            —            —        0,13
Béton plein armé           0,20          2,3        0,09
Polystyrène expansé        0,05         0,05        1,00
Panneau en mousse rigide   0,14        0,022        6,36
Lame d’air                 0,02            —      exclue
Vêture en brique           0,10            —      exclue
Surface extérieure            —            —        0,04
```

La lame d’air et la vêture en brique sont exclues du calcul par le DR1, l’ensemble n’étant pas étanche à l’air.

### Q1.5

#### Solution

Les résistances des couches traversées successivement s’ajoutent aux résistances superficielles intérieure et extérieure.

$$R_{\mathrm{therm}}=R_i+R_{\text{béton}}+R_{\text{polystyrène}}+R_{\mathrm{panneau}}+R_e$$

$$R_{\mathrm{therm}}=\left(0{,}13+\frac{0{,}20}{2{,}3}+\frac{0{,}05}{0{,}05}+\frac{0{,}14}{0{,}022}+0{,}04\right)\,\mathrm{m^2\cdot K/W}$$

La dernière case du DR1 reçoit la valeur

$$\boxed{R_{\mathrm{therm}}\approx 7{,}62\,\mathrm{m^2\cdot K/W}}.$$

Cette résistance dépasse le minimum de 2,3 m²·K/W indiqué au DT5 pour un mur en rénovation. **La paroi rénovée satisfait à cette exigence.**

### Q1.6

#### Solution

- **B, en haut à gauche.** Le régulateur compare la mesure à la consigne et commande le chauffage.
- **C, en haut à droite.** Le bloc représente la capacité thermique de l’air de la classe et la mesure de sa température.
- **A, en bas à droite.** La température extérieure variable intervient dans les déperditions à travers la paroi.

```text
Paramètre du DR2                         Type de variable
Conductivité thermique de la paroi       Interne
Épaisseur de la paroi                    Interne
Variations de la température extérieure  Externe
Variations de la température intérieure  Externe
```

Les deux premières grandeurs caractérisent la paroi. Les températures sont des signaux échangés entre les blocs. La température intérieure mesurée par C revient à l’entrée de B. Elle est externe au composant bien qu’elle soit calculée par le modèle.

### Q1.7

#### Solution

Sur les 12 h du DT6, la température intérieure oscille entre 18 et 20 °C. Après rénovation, elle décroît plus lentement lorsque le chauffage est coupé. On compte **5 impulsions au lieu de 23**, pour une même durée moyenne de 305 s par impulsion.

$$t=n\,\Delta t_{\mathrm{impulsion}}$$

$$t_{\mathrm{avant}}=23\times305\,\mathrm{s}$$

$$t_{\text{après}}=5\times305\,\mathrm{s}$$

Les durées respectives sont de 7 015 s et 1 525 s. À puissance installée constante, leur rapport est aussi celui des énergies fournies par les radiateurs dans cette simulation.

$$R_t=\frac{t_{\mathrm{avant}}}{t_{\text{après}}}$$

$$\boxed{R_t=4{,}6}$$

Dans le DT4, le poste chauffage du scénario 2 passe de 188,176 à 53,841 kWh d’énergie primaire par m².

$$R_c=\frac{E_{\mathrm{chauffage,avant}}}{E_{\text{chauffage,après}}}$$

$$R_c=\frac{188{,}176}{53{,}841}$$

$$\boxed{R_c\approx 3{,}50}$$

La fraction d’énergie économisée s’écrit $g=1-1/R$ pour un rapport avant/après $R$. **La baisse est donc plus forte dans la simulation de la classe (78,3 %) que dans l’étude du bâtiment (71,4 %).** Le modèle de la classe ne représente que les pertes des murs extérieurs, avec une température extérieure simplifiée entre 6,5 et 14,5 °C. L’étude du bâtiment tient aussi compte du plancher, de la toiture, des menuiseries, du renouvellement d’air, du climat local et de l’occupation.

### Q1.8

#### Solution

Le DT1 limite la surcharge à 10 kg/m². Les deux panneaux du DT7 sont comparés pour 1 m² de paroi assurant sa fonction pendant 50 ans.

```text
Panneau                         Laine de roche  Mousse rigide
Parements                                Acier      Aluminium
Masse en kg/m²                            19,5           4,48
Climat en kg éq. CO₂ par m²               47,7           6,99
Conductivité en W/(m·K)                  0,043          0,022
```

**Seul le panneau en mousse rigide à parements en aluminium respecte la limite de masse.** Pour le changement climatique, le rapport des impacts par unité fonctionnelle est

$$k=\frac{I_{\mathrm{laine}}}{I_{\mathrm{mousse}}}$$

$$k=\frac{47{,}7}{6{,}99}$$

L’impact du panneau en mousse est ainsi environ 6,8 fois plus faible. À épaisseur égale, le rapport des résistances est l’inverse du rapport des conductivités.

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}=\frac{\lambda_{\mathrm{laine}}}{\lambda_{\mathrm{mousse}}}$$

$$\frac{R_{\mathrm{mousse}}}{R_{\mathrm{laine}}}\approx 1{,}95$$

La mousse procure donc presque le double de résistance thermique.

### Q1.9

#### Solution

**L’isolation par l’extérieur avec 14 cm de mousse rigide est justifiée.** La paroi atteint 7,62 m²·K/W, la surcharge reste sous 10 kg/m² et le panneau a l’impact climatique le plus faible des deux solutions étudiées.

La classe rénovée se refroidit plus lentement et reste dans la même plage de 18 à 20 °C avec moins de remises en chauffe. Le scénario 2 réduit les consommations de chauffage et contribue à l’objectif de baisse de 30 à 50 % de la facture. Les 60,81 % du DT4 portent sur l’énergie primaire de l’ensemble du projet. Pour chiffrer la rentabilité de l’ITE seule, il faudrait connaître les tarifs, le coût des travaux et l’effet de l’isolation sur l’ensemble des déperditions.

## Partie 2 — L’investissement dans de nouveaux luminaires de technologie LED est-il nécessaire ?

### Q1.10

#### Solution

La LED du comparatif DT8 coûte plus cher à l’achat, mais sa courbe de coût global croît moins vite. Sur dix ans, elle ne nécessite aucun rachat, contre un remplacement vers six ans pour la fluocompacte et environ tous les deux ans pour l’halogène.

À dix ans, le coût cumulé par lampe est d’environ 20 € pour la LED, 25 € pour la fluocompacte et 78 € pour l’halogène. **La LED est la plus économique sur la période étudiée.**

### Q1.11

#### Solution

Le DT9 donne pour le Philips CoreLine Downlight DN140B un **flux initial de 2 200 lm** et un **angle d’ouverture de 120°**. Le plan d’activité est le sol, à une distance $d$ de 2,8 m. La relation proposée donne

$$E=\frac{\Phi\cos(\alpha/2)}{d^2}$$

$$E=\frac{2\,200\cos(60^\circ)}{2{,}8^2}\,\mathrm{lx}$$

$$\boxed{E\approx 140{,}3\,\mathrm{lx}}$$

### Q1.12

#### Solution

Dans le modèle d’éclairement uniforme, le flux se répartit sur une surface équivalente $S$.

$$S=\frac{\Phi}{E}$$

En utilisant l’expression de l’éclairement avant arrondi, on obtient

$$S=\frac{2{,}8^2}{\cos(60^\circ)}\,\mathrm{m^2}$$

$$\boxed{S=15{,}68\,\mathrm{m^2}}$$

Un luminaire couvre donc environ **15,7 m²** au niveau d’éclairement calculé.

### Q1.13

#### Solution

Un seul luminaire fournit environ 140 lx pour une exigence de 300 lx sur les plans d’activité du DT1. Il faut superposer les effets de plusieurs luminaires.

$$f=\frac{E_{\text{exigé}}}{E}$$

$$f\approx\frac{300}{140{,}3}$$

$$\boxed{f\approx 2{,}14}$$

Les courbes isolux du DT10 permettent de comparer l’éclairement de la zone centrale.

- **Implantation 1 (19 luminaires).** Des zones restent entre 180 et 240 lx.
- **Implantation 2 (29 luminaires).** Des zones à 240 lx subsistent entre les luminaires.
- **Implantation 3 (41 luminaires).** L’éclairement atteint environ 350 lx dans la zone centrale.
- **Implantation 4 (54 luminaires).** Le centre atteint environ 450 lx, bien au-delà du besoin.

**On retient l’implantation 3 avec 41 luminaires.** Elle satisfait le besoin au centre avec un éclairement relativement uniforme et 13 appareils de moins que l’implantation 4. Les bords de la salle peuvent rester sous 300 lx.

### Q1.14

#### Solution

Avec le facteur imposé de 2,15 et une salle de 215 m², l’effectif théorique avant arrondi vaut

$$N_{\mathrm{th}}=\frac{S_{\mathrm{salle}}}{S}\,f_{\text{imposé}}$$

$$N_{\mathrm{th}}=\frac{215}{15{,}68}\times 2{,}15$$

On obtient environ 29,48, soit **30 luminaires au minimum** en arrondissant à l’entier supérieur. Ce calcul global ignore les variations spatiales observées en Q1.13.

### Q1.15

#### Solution

Le DT9 donne une efficacité lumineuse initiale de **107 lm/W** contre 80 lm/W pour les anciens tubes.

$$g=\frac{\eta_{\mathrm{LED}}-\eta_{\mathrm{tube}}}{\eta_{\mathrm{tube}}}$$

$$g=\frac{107-80}{80}$$

$$\boxed{g=33{,}75\,\%}$$

C’est le gain de flux à puissance égale. À flux et durée identiques, la puissance requise est inversement proportionnelle à l’efficacité. L’économie d’énergie correspondante vaut donc

$$g_E=1-\frac{\eta_{\mathrm{tube}}}{\eta_{\mathrm{LED}}}$$

$$\boxed{g_E\approx 25{,}2\,\%}.$$

### Q1.16

#### Solution

Pour les **30 luminaires** demandés, de puissance unitaire 20,5 W, la puissance totale est $P=N P_u$, soit 615 W. La durée annuelle d’ouverture est le produit du nombre de semaines, du nombre de jours par semaine et de la durée quotidienne.

$$t=36\times5\times10\,\mathrm{h}$$

Sans gestion, les 1 800 h de fonctionnement conduisent à

$$E_0=P\,t$$

$$E_0=0{,}615\times1\,800\,\mathrm{kWh}$$

La consommation initiale est de 1 107 kWh par an. La gestion économise une fraction $s$ de 60 %.

$$E_{\text{gérée}}=(1-s)E_0$$

$$\boxed{E_{\text{gérée}}=442{,}8\,\mathrm{kWh}\ \text{par an}}$$

L’économie d’énergie est de 664,2 kWh par an. Au prix $c$ de 0,20 €/kWh, l’économie financière est

$$\Delta F=c\,(E_0-E_{\text{gérée}})$$

$$\boxed{\Delta F=132{,}84\,\text{euros par an}}.$$

### Q1.17

#### Solution

**L’implantation 3 associée à une commande automatique satisfait les deux exigences d’éclairage du DT1 dans la zone d’activité.** Ses 41 luminaires assurent environ 350 lx au centre pour 300 lx demandés. Leur gradation par l’interface DALI du DT9 permet d’ajuster le flux des LED en fonction de la lumière naturelle apportée par les trois puits de jour. La prise en compte des horaires et de la présence évite les allumages inutiles.

La durée de vie et l’efficacité des LED réduisent les coûts d’usage. L’économie de 60 % attribuée à la gestion est une hypothèse de l’étude. Les 132,84 € calculés en Q1.16 concernent le cas de 30 luminaires.

## Partie spécifique — Innovation technologique et écoconception

Le dispositif FlexStep transforme un escalier en plateforme élévatrice. Quatre vérins électriques synchronisés déplacent le plateau qui porte le fauteuil.

## Partie A — Comment mettre en conformité un bâtiment pour accueillir les personnes à mobilité réduite ?

### QA.1

#### Solution

La rubrique « Accéder aux étages » du DTS1 attribue le niveau 1 au handicap moteur. Le passage du couloir à la salle à manger est donc inaccessible en fauteuil. **Il faut installer un ascenseur ou un élévateur pour personne à mobilité réduite** sur ce trajet. L’appareil doit respecter les prescriptions d’accessibilité indiquées dans la fiche 35 du DTS1. La plateforme transformable conserve l’usage de l’escalier entre deux demandes.

### QA.2

#### Solution

La hauteur à franchir est la valeur absolue de la différence entre les cotes de nivellement.

$$H=\lvert z_{\mathrm{couloir}}-z_{\mathrm{salle}}\rvert$$

$$H=(44{,}36-43{,}89)\,\mathrm{m}$$

$$\boxed{H=0{,}47\,\mathrm{m}}$$

Ces 47 cm représentent 470 mm. **Le modèle à trois marches convient** puisque le DTS4 le prévoit pour une hauteur comprise entre 360 et 550 mm.

### QA.3

#### Solution

D’après l’extrait de la norme NF EN 81-70 donné au DTS2, les deux grandeurs à vérifier sont la **vitesse maximale de la plateforme** et la **précision d’arrêt au palier**.

$$v_{\max}\leq 15\,\mathrm{cm\cdot s^{-1}}$$

$$\lvert X_T-H\rvert\leq 10\,\mathrm{mm}$$

L’écart de position admissible est donc de ±10 mm.

### QA.4

#### Solution

Pendant la montée, le plateau reste horizontal et ses points suivent des droites verticales parallèles. Il est en **translation rectiligne verticale** par rapport au bâtiment. Le chronogramme du DTS5 conduit à la modélisation suivante.

- **Phase 1, de 0 à 1,5 s.** La vitesse croît presque linéairement. Le mouvement est uniformément accéléré.
- **Phase 2, de 1,5 à 9 s.** La vitesse reste pratiquement constante. Le mouvement est uniforme.
- **Phase 3, de 9 à 10,5 s.** La vitesse décroît presque linéairement jusqu’à zéro. Le mouvement est uniformément décéléré.

### QA.5

#### Solution

Le palier du DTS5 donne **une vitesse maximale d’environ 5,25 cm/s**. La plateforme part du repos avec une accélération de 3,5 cm/s².

$$X_1=\frac{1}{2}a\,(\Delta t_1)^2$$

$$X_1=\frac{1}{2}\times3{,}5\times1{,}5^2\,\mathrm{cm}$$

$$\boxed{X_1=3{,}9375\,\mathrm{cm}}$$

La deuxième phase dure 7,5 s.

$$X_2=v_{\max}(t_2-t_1)$$

$$X_2=5{,}25\times(9-1{,}5)\,\mathrm{cm}$$

$$\boxed{X_2=39{,}375\,\mathrm{cm}}$$

Avec les 3,93 cm indiqués pour la phase 3 dans les éléments de réponse, la course totale vaut

$$X_T=X_1+X_2+X_3$$

$$X_T=(3{,}9375+39{,}375+3{,}93)\,\mathrm{cm}$$

$$\boxed{X_T\approx47{,}24\,\mathrm{cm}}$$

Avec les 3,94 cm du sujet candidat, la course vaut environ **47,25 cm**. Deux rampes symétriques de 1,5 s donnent la même valeur au centième de centimètre.

### QA.6

#### Solution

La vitesse de 5,25 cm/s reste inférieure à la limite de 15 cm/s. Pour un dénivelé de 47 cm, la tolérance de ±1 cm autorise une course comprise entre 46 et 48 cm.

$$\varepsilon=X_T-H$$

$$\varepsilon=(47{,}2425-47)\,\mathrm{cm}$$

L’écart est d’environ **+2,4 mm** avec les éléments de réponse et de +2,5 mm environ avec le sujet candidat ou le profil symétrique. Sa valeur absolue reste inférieure à 10 mm. **Les deux critères du DTS2 sont respectés.**

## Partie B — Est-il possible d’améliorer les performances déjà attendues ?

### QB.1

#### Solution

On rapporte la vitesse du DTS4 à la valeur limite du DTS2.

$$k=\frac{v_{\mathrm{constructeur}}}{v_{\mathrm{limite}}}$$

$$k=\frac{5{,}25}{15}$$

La vitesse du constructeur représente **35 % de la limite**. Elle lui est donc inférieure de 65 %.

### QB.2

#### Solution

L’avance de la tige (5) dépend du nombre de tours de la vis par seconde et de l’avance par tour. On peut donc agir sur trois éléments.

- **Moteur (1)** — Augmenter sa fréquence de rotation par la commande d’alimentation dans la plage prévue pour le moteur.
- **Réducteur (2)** — Augmenter le rapport sortie/entrée afin que la vis tourne plus vite pour une même vitesse moteur.
- **Vis (3) et écrou (4)** — Choisir un pas plus grand pour augmenter l’avance par tour.

### QB.3

#### Solution

Le réducteur (2) adapte la rotation du moteur à la vis (3). Dans la configuration d’origine, il **diminue la vitesse de rotation et augmente le couple disponible sur la vis**. Une partie de la puissance est dissipée dans la transmission.

### QB.4

#### Solution

Le rapport $R_2$ est défini par le quotient de la fréquence de sortie par la fréquence d’entrée.

$$N_3=R_2\,N_{\mathrm{mot}}$$

$$N_3=0{,}35\times3\,000\,\mathrm{tr/min}$$

$$\boxed{N_3=1\,050\,\mathrm{tr/min}}$$

### QB.5

#### Solution

La vis fait avancer l’écrou de $p$ millimètres par tour. L’écrou, la tige et la plateforme ont la même vitesse de translation. Avec $N_3$ en tours par minute, la vitesse en millimètres par seconde vaut

$$V_6=\frac{p\,N_3}{60}$$

$$V_6=\frac{3\times1\,050}{60}\,\mathrm{mm/s}$$

On obtient 52,5 mm/s, soit

$$\boxed{V_6=5{,}25\,\mathrm{cm/s}}.$$

### QB.6

#### Solution

Les 5,25 cm/s calculés coïncident avec la vitesse de sortie de tige du DTS4 et le palier du chronogramme du DTS5. **La cinématique de l’actionneur d’origine est validée.**

### QB.7

#### Solution

La vitesse visée de 15 cm/s correspond à 150 mm/s. Avec le pas inchangé de 3 mm par tour, la fréquence de la vis requise en tours par minute est

$$N'_3=\frac{60\,v_{\mathrm{limite}}}{p}$$

$$N'_3=\frac{60\times150}{3}\,\mathrm{tr/min}$$

La vis doit donc tourner à 3 000 tr/min, comme le moteur.

$$r_1=\frac{N'_3}{N_{\mathrm{mot}}}$$

$$\boxed{r_1=1}$$

La transmission recherchée conserve la vitesse de rotation du moteur.

### QB.8

#### Solution

On conserve la course de la phase 2 calculée en QA.5.

$$\Delta t'_2=\frac{X_2}{v_{\mathrm{limite}}}$$

$$\Delta t'_2=\frac{39{,}375}{15}\,\mathrm{s}$$

La nouvelle durée serait de 2,625 s. Le gain est

$$G_t=\Delta t_2-\Delta t'_2$$

$$G_t=(7{,}5-2{,}625)\,\mathrm{s}$$

$$\boxed{G_t=4{,}875\,\mathrm{s}}$$

Le gain théorique serait donc d’environ **4,9 s sur la seule phase 2**.

### QB.9

#### Solution

Pour le moteur d’un vérin, la conversion des tours par minute en radians par seconde donne

$$\omega_{\mathrm{mot}}=\frac{2\pi N_{\mathrm{mot}}}{60}$$

$$\omega_{\mathrm{mot}}=100\pi\,\mathrm{rad/s}$$

$$\boxed{\omega_{\mathrm{mot}}\approx314\,\mathrm{rad/s}}$$

Avec un rendement moteur unitaire, la puissance mécanique disponible est de 200 W.

$$C_{\mathrm{mot}}=\frac{P_{\mathrm{mot}}}{\omega_{\mathrm{mot}}}$$

$$C_{\mathrm{mot}}=\frac{200}{100\pi}\,\mathrm{N\cdot m}$$

$$\boxed{C_{\mathrm{mot}}\approx0{,}637\,\mathrm{N\cdot m}}$$

### QB.10

#### Solution

La puissance transmise à la vis est égale à 95 % de la puissance mécanique du moteur.

$$C_{\mathrm{vis}}\,\omega_3=\eta\,C_{\mathrm{mot}}\,\omega_{\mathrm{mot}}$$

La vitesse de la vis est liée à celle du moteur par le rapport $r_1$ déterminé en QB.7.

$$\omega_3=r_1\,\omega_{\mathrm{mot}}$$

En substituant dans le bilan de puissance, on obtient

$$C_{\mathrm{vis}}=\frac{\eta}{r_1}\,C_{\mathrm{mot}}$$

$$C_{\mathrm{vis}}=\frac{0{,}95}{1}\times\frac{200}{100\pi}\,\mathrm{N\cdot m}$$

$$\boxed{C_{\mathrm{vis}}\approx 0{,}605\,\mathrm{N\cdot m}}$$

### QB.11

#### Solution

L’entraînement exige un couple sur la vis **strictement supérieur à 1 N·m**. Avec le rapport d’origine de 0,35 et le même rendement, on dispose de

$$C_{\mathrm{vis,origine}}=\frac{\eta}{R_2}\,C_{\mathrm{mot}}$$

$$C_{\mathrm{vis,origine}}\approx1{,}73\,\mathrm{N\cdot m}.$$

Avec le rapport 1, le couple tombe à 0,605 N·m, sous le seuil exigé.

**La modification ne permet donc pas d’entraîner la plateforme à 15 cm/s avec ce moteur et cette vis.** Le gain de temps calculé en QB.8 ne peut pas être obtenu dans ces conditions.

## Bilan

Le **scénario 2** satisfait l’ensemble des critères thermiques du dossier. L’isolation extérieure en mousse rigide limite les pertes en respectant la charge admissible. Pour la salle de jeux, **41 luminaires LED avec gradation** assurent le confort au centre dans la configuration retenue.

La **plateforme à trois marches** franchit les 47 cm avec la précision requise. Sa vitesse d’origine est compatible avec le DTS2. À la vitesse limite, le couple devient insuffisant.
