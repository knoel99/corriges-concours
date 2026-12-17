# Bac technologique STI2D — 7 - Système PEP micro-centrale hydro-électrique - ITEC 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a27caf15e67ade6f5fa4af409da0dd8776d8ddf0#diff-bfddcf2b87c1b7ed1d6a6c94eecef54d6de99a35c8652051162335e3a5dd21b0) |

## Présentation du sujet

Cet oral de contrôle d'ingénierie, innovation et développement durable (ITEC, session 2024) dure 20 minutes, après une heure de préparation. Les dix premières minutes de l'oral sont consacrées à l'exposé. Le sujet étudie le remplacement d'une commande de turbine oléohydraulique par le système PEP à vérin électrique.

La partie commune examine le bénéfice environnemental du changement de commande, le choix de la turbine du site de Saint-Crépin et la rapidité de la fermeture. La partie spécifique porte sur l'équilibre d'un levier et sur le choix du matériau de l'axe en B.

## Partie relative aux enseignements communs

### Q1

#### Solution

- **ODD 6 — Eau propre et assainissement.** Le remplacement du circuit d'actionnement à huile supprime le risque de fuite de cette huile dans le cours d'eau.
- **ODD 12 — Consommation et production responsables.** L'actionnement électrique évite de consommer de l'huile hydraulique pour cette commande et de produire les déchets liés à son renouvellement.

### Q2

#### Solution

Le débit maximal de $0{,}25\ \mathrm{m^3\cdot s^{-1}}$ vaut $250\ \mathrm{L\cdot s^{-1}}$. Sur la figure 2, le point d'abscisse $250\ \mathrm{L\cdot s^{-1}}$ et d'ordonnée $270\ \mathrm{m}$ est dans le domaine Pelton. **Une turbine Pelton convient pour ce site.**

Avec le débit exprimé en litres par seconde, la puissance électrique maximale se calcule par la relation du sujet.

$$P_{\text{élec}}=g\,h_{\mathrm{chute}}\,Q\,\eta_{\mathrm{insta}}$$

$$P_{\text{élec}}=9{,}8\times 270\times 250\times 0{,}8\ \mathrm{W}$$

$$\boxed{P_{\text{élec}}\approx 0{,}53\ \mathrm{MW}}$$

La puissance est inférieure au seuil de $2\ \mathrm{MW}$. **L'installation est une micro-centrale.**

### Q3

#### Solution

| Repère du DTR3 | Bloc du DTR4 | Chaîne | Fonction |
| --- | --- | --- | --- |
| 1 | **Vérin électrique** | **Puissance** | Convertir l'énergie électrique en énergie mécanique de translation pour déplacer le pointeau par le mécanisme. Le motoréducteur entraîne en rotation le système vis-écrou, qui produit la translation de la tige. |
| 2 | **Capteur de fin de course** | **Information** | Acquérir l'information d'arrivée en fin de course pour permettre l'arrêt du moteur. |

### Q4

#### Solution

| Case | Proposition | Contenu |
| --- | --- | --- |
| A | **2** | La fermeture de l'injection en urgence est-elle demandée ? |
| B | **1** | Alimenter le moteur du vérin électrique dans le sens de la fermeture. |
| C | **4** | Le capteur détecte-t-il la fin de course en fermeture ? |
| D | **3** | Couper l'alimentation du moteur du vérin électrique. |

En A et en C, la branche « non » ramène au test. À l'issue de D, l'algorigramme affiche « Injecteur fermé ».

### Q5

#### Solution

Pour une course $L$ à la vitesse $v$ du vérin, le temps de fermeture vaut

$$t_{\mathrm{ferm}}=\frac{L}{v}$$

Avec $L=80\ \mathrm{mm}$ et $v=30\ \mathrm{mm\cdot s^{-1}}$ pour le rapport 1L (DTR6), on obtient

$$\boxed{t_{\mathrm{ferm}}\approx 2{,}67\ \mathrm{s}}$$

Ce temps est inférieur aux $3\ \mathrm{s}$ fixées par l'exigence de vitesse Id 2 (DTR7). **Le vérin satisfait l'exigence de réactivité à la vitesse indiquée.**

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Le levier bascule 3 est isolé et en équilibre. D'après le bilan du DTR8, il reçoit l'action de la tige 10 en A, celle de la biellette 5 en B et celle de la barre du bâti 2 en C. Le principe fondamental de la statique impose une **résultante nulle** et un **moment résultant nul**.

$$\boxed{\vec{A}_{10\to 3}+\vec{B}_{5\to 3}+\vec{C}_{2\to 3}=\vec{0}}$$

Dans le plan de l'étude, en prenant les moments en C, l'action de la barre en C a un moment nul. Il reste

$$\boxed{M_C(\vec{A}_{10\to 3})+M_C(\vec{B}_{5\to 3})=0}$$

Les deux premières forces étant verticales, la somme des forces impose aussi une direction verticale pour l'action en C.

### Q7

#### Solution

Le haut de l'échelle du DTR9 donne la contrainte maximale équivalente de von Mises lors de la simulation en ouverture.

$$\boxed{\sigma_{\max}=1{,}649\times 10^8\ \mathrm{N\cdot m^{-2}}}$$

Cette valeur vaut $164{,}9\ \mathrm{MPa}$. Avec le coefficient de sécurité $k_s=1{,}6$, la limite élastique minimale vaut

$$R_{e,\min}=k_s\,\sigma_{\max}$$

$$\boxed{R_{e,\min}\approx 264\ \mathrm{MPa}}$$

### Q8

#### Solution

On trace une horizontale à $300\ \mathrm{MPa}$ sur le DTR10. Une famille est utilisable si son domaine comporte une partie située sur cette droite ou au-dessus. Les familles retenues sont

- **acier faiblement allié, fonte de fer ductile (nodulaire), acier à basse teneur en carbone et acier inoxydable**.
- **alliages de cuivre, de zinc, d'aluminium, de nickel, de titane et de tungstène**. Le zinc franchit le seuil de peu.

Le sommet du domaine de l'argent est très proche du seuil, légèrement en dessous à la lecture du diagramme. **Il faut choisir, dans l'une des familles retenues, une nuance dont la limite élastique atteint effectivement $300\ \mathrm{MPa}$.**

### Q9

#### Solution

On retient **un acier inoxydable d'une nuance garantissant au moins $300\ \mathrm{MPa}$ de limite élastique**. L'inox est adapté à l'environnement humide (Id 3) et le DTR10 lui attribue une empreinte de production primaire inférieure à celles des alliages d'aluminium, de nickel et de titane (Id 4). Les familles placées plus à gauche sur le diagramme demanderaient de justifier la résistance à la corrosion de la nuance ou de sa protection. Le diagramme renseigne l'empreinte par kilogramme de matériau.

On lit par exemple environ 4 kg de CO₂ par kilogramme d'alliage de cuivre, contre 5,5 pour l'inox. Faute de données comparatives sur la corrosion, on ne peut pas garantir que l'inox minimise l'empreinte parmi les matériaux adaptés au milieu humide.

La fermeture en $2{,}67\ \mathrm{s}$ satisfait l'Id 2. Pour l'Id 1, dans la position représentée au DTR1, la tige agit avec un bras de levier $d_A$ plus grand que celui $d_B$ de la biellette par rapport à C. L'équilibre des moments donne, pour les intensités,

$$F_B=F_A\,\frac{d_A}{d_B}$$

La biellette transmet l'effort au pointeau dans le modèle idéal. À l'effort d'entrée de $4\,130\ \mathrm{N}$ du DTR8, l'effort ainsi amplifié dépasse les $500\ \mathrm{N}$ demandés dans ce modèle. Le choix d'une nuance de limite élastique d'au moins $300\ \mathrm{MPa}$ valide aussi la résistance de l'axe en B pour le cas simulé avec le coefficient de sécurité retenu.

**Le PEP satisfait les critères mécaniques dans les conditions étudiées. L'inox retenu concilie tenue en milieu humide et empreinte de production. Le remplacement de la commande à huile supprime une source de pollution de l'eau.**

## Bilan

Le débit et la hauteur de chute valident l'emploi d'une Pelton en micro-centrale. Le remplacement de l'actionnement est justifié par le temps de fermeture calculé, l'équilibre du levier et le dimensionnement de l'axe. La validation du matériau suppose de spécifier une nuance d'inox compatible avec la contrainte de service et le milieu humide.
