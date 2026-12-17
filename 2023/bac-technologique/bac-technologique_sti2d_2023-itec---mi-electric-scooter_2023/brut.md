# Bac technologique STI2D — 2023-ITEC - Mi Electric Scooter 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6c49c7f2920193caa4a57ca3b4d9954a1ccc1471#diff-2fb3b7cbb17227fecb48b9f94b5b460dd012b31c9cd98b39106582c9f8c527c1) |

## Présentation du sujet

Cet oral de contrôle prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé. Les questions 1 à 5 portent sur l’autonomie du Mi Electric Scooter 3, le choix d’une batterie et les émissions liées à la recharge. Les questions 6 à 9 dimensionnent la planche en flexion, puis mettent le choix du matériau en regard de l’usage envisagé.

## Partie relative aux enseignements communs

### Q1

#### Solution

Dans le DTR1, la ligne « Travail » donne une distance moyenne de **22 km par personne et par jour**. La portée indiquée dans le DTR4 est de **30 km**. **L’autonomie théorique couvre la distance moyenne pour le travail, avec une marge de 8 km.**

### Q2

#### Solution

Le DTR4 donne une puissance nominale de 300 W et une tension nominale de batterie de 36 V. Avec un rendement de 100 %, la puissance électrique fournie est égale à la puissance nominale.

$$
I_{\mathrm{nom}}=\frac{P_{\mathrm{nom}}}{U_{\mathrm{nom}}}
$$

$$
\boxed{I_{\mathrm{nom}}\simeq 8{,}33\ \mathrm{A}}
$$

La capacité nominale est de 7 650 mA·h, soit 7,65 A·h. On divise la capacité par le courant nominal pour obtenir un temps en heures.

$$
t_{\mathrm{dech}}=\frac{Q}{I_{\mathrm{nom}}}
$$

$$
t_{\mathrm{dech}}=0{,}918\ \mathrm{h}
$$

$$
\boxed{t_{\mathrm{dech}}\simeq 55\ \mathrm{min}}
$$

Cette durée correspond à environ $3{,}30\times 10^3\ \mathrm{s}$.

### Q3

#### Solution

À 25 km/h pendant 50 min, soit $50/60$ h, la distance parcourue s’obtient par le produit de la vitesse par le temps.

$$
d_{\mathrm{eff}}=v\,t_{\mathrm{eff}}
$$

$$
\boxed{d_{\mathrm{eff}}\simeq 20{,}8\ \mathrm{km}}
$$

**Dans les conditions étudiées, une charge est insuffisante pour les 22 km moyens d’une journée de travail.** Il manque environ 1,2 km.

### Q4

#### Solution

L’énoncé impose une capacité d’au moins 12 A·h. Le DTR5 demande une tension de 36 V en courant continu, une durée de vie d’au moins 500 cycles avec une puissance maintenue au-dessus de 70 % et une masse totale inférieure à 15 kg. La trottinette sans batterie pèse 11,6 kg. La batterie doit donc peser moins de 3,4 kg.

| Modèle du DTR2 | Vérification des critères |
| --- | --- |
| AML9162 | Capacité insuffisante de 7,8 A·h |
| AML9182 | 12,8 A·h, 36 V, 600 cycles et masse totale de 14,1 kg |
| AMP9038 | Tension de 12 V |
| AMP9192 | Masse totale de 16,6 kg |
| AMP9202 | Durée de vie limitée à 400 cycles |

**On retient le modèle AML9182.** Les 600 cycles annoncés dépassent les 500 cycles exigés. Il reste à vérifier que la puissance se maintient au-dessus de 70 % pendant ces 500 cycles, car le DTR2 ne le précise pas.

### Q5

#### Solution

Le DTR3 indique **32,66 g de CO₂ par kWh** d’électricité produite en France en 2020. On assimile la puissance consommée pendant les 5,5 h de charge à la puissance de 71 W du chargeur indiquée dans le DTR4.

$$
E_{\mathrm{charge}}=P_{\mathrm{charge}}\,t_{\mathrm{charge}}
$$

$$
E_{\mathrm{charge}}=0{,}3905\ \mathrm{kWh}
$$

Avec le facteur d’émission $a_{2020}$ du DTR3, la masse de CO₂ associée à la recharge vaut

$$
m_{\mathrm{CO_2}}=a_{2020}\,E_{\mathrm{charge}}
$$

$$
\boxed{m_{\mathrm{CO_2}}\simeq 13\ \mathrm{g\,CO_2}}
$$

Pour les 30 km de la comparaison du sujet, **la voiture thermique émet environ 230 fois la masse de CO₂ associée à la production de l’électricité d’une recharge**. La valeur de référence pour la voiture est de 2 910 g de CO₂.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

L’exigence « Supporter l’usager » du DTR5 fixe la masse maximale à **100 kg**. Le poids de l’utilisateur est dirigé verticalement vers le bas. Sa norme est le produit de la masse par $g$.

$$
P_{\mathrm{utilisateur}}=m_{\mathrm{max}}\,g
$$

$$
\boxed{P_{\mathrm{utilisateur}}=981\ \mathrm{N}}
$$

### Q7

#### Solution

Pour la poutre sur deux appuis chargée en son milieu, la flèche calculée vaut

$$
f_{\mathrm{calc}}=\frac{P_{\mathrm{totale}}\,L^3}{48 E I}
$$

La flèche calculée doit rester sous la limite $f_{\mathrm{lim}}=10^{-3}\ \mathrm{m}$. L’inégalité imprimée est inversée par rapport à ce critère.

$$
f_{\mathrm{calc}}<f_{\mathrm{lim}}
$$

À l’égalité, on obtient le module d’Young au seuil.

$$
E_{\min}=\frac{P_{\mathrm{totale}}\,L^3}{48 I f_{\mathrm{lim}}}
$$

Avec $P_{\mathrm{totale}}=1\,128\ \mathrm{N}$, $L=1{,}08\ \mathrm{m}$ et $I=2\times 10^{-6}\ \mathrm{m^4}$, on obtient

$$
E_{\min}\simeq 1{,}48\times 10^{10}\ \mathrm{Pa}
$$

$$
\boxed{E_{\min}\simeq 14{,}8\ \mathrm{GPa}}
$$

L’exigence stricte de flèche impose un module supérieur à ce seuil.

### Q8

#### Solution

L’étude complète impose un module d’Young d’au moins 18 GPa et une contrainte à la rupture d’au moins 110 MPa. Les matériaux compatibles sont les suivants d’après le DTR7.

| Matériau | Module d’Young (GPa) | Contrainte à la rupture (MPa) | Empreinte (kg éq. CO₂ par tonne produite) |
| --- | ---: | ---: | ---: |
| Composite à fibres de carbone haute résistance | 640 | 5 407 | 41 000 |
| Acier inoxydable | 203 | 360 | 2 211 |
| Aluminium | 70 | 240 | 7 803 |
| Bambou | 20 | 400 | 1 850 |

Le chêne est écarté avec 12 GPa et 97 MPa, deux valeurs inférieures aux seuils. **Le bambou est retenu. Parmi les matériaux mécaniquement compatibles, son empreinte carbone par tonne est la plus faible.**

### Q9

#### Solution

**La trottinette convient à un trajet urbain quotidien dont la distance totale reste dans son autonomie effective.** Dans l’étude, 20,8 km à 25 km/h sont possibles avec une charge, alors que le déplacement moyen pour le travail est de 22 km. Pour cette distance, il faut prévoir une recharge intermédiaire ou accroître l’autonomie. La vitesse est limitée à 25 km/h par le produit et la masse maximale de l’usager est de 100 kg. Le relief et les conditions de conduite peuvent aussi modifier l’autonomie.

Les émissions de CO₂ calculées pour la recharge sont nettement inférieures à celles de la voiture thermique sur les 30 km comparés. À la conception, il faut tenir compte de la masse et de la durée de vie de la batterie, de l’empreinte des matériaux et de leur fin de vie. Le bambou répond aux critères de flexion et de rupture du sujet tout en limitant l’empreinte du matériau produit.

## Bilan

Le dimensionnement articule réserve d’énergie, transportabilité et tenue mécanique. Les chiffres environnementaux éclairent deux étapes du cycle de vie, la recharge à l’usage et la production du matériau de la planche.
