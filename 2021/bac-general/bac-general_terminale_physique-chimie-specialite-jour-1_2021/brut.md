# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/12c3559914c76c1006b6758e986d7008753a0964#diff-e1bf9604a1e37ba20479640f246c31dc0fefe850c1aa3c7a9b381ecabe6da77a) |

## Présentation du sujet

L’épreuve 21-PYCJ1ME2 dure 3 h 30. La calculatrice en mode examen ou sans mémoire est autorisée. L’exercice 1, obligatoire et noté sur 10 points, porte sur les missions Apollo. Le candidat choisit ensuite deux exercices de 5 points parmi la synthèse de Cannizzaro (A), le degré d’hydratation du chlorure de magnésium (B) et l’étude d’un jus de pomelo (C). Les trois options sont corrigées ci-dessous.

## Exercice 1 — Missions sur la Lune · 1. Décollage depuis la Terre de la mission Apollo 11

### Q1.1

#### Solution

Sur l’orbite terrestre de rayon $r_{\mathrm T}$, le vaisseau parcourt une fois et demie la circonférence à la vitesse $v_h$. Avec $r_{\mathrm T}=6{,}56\times10^6\,\mathrm{m}$, la durée vaut

$$\Delta t=1{,}5\,\frac{2\pi r_{\mathrm T}}{v_h}$$

$$\boxed{\Delta t\simeq 7{,}94\times10^3\,\mathrm{s}}$$

Le vaisseau reste ainsi en orbite terrestre environ **2 h 12 min**.

### Q1.2.1

#### Solution

La masse en orbite terrestre est celle du vaisseau avec son module lunaire, $m_1$. Son énergie cinétique vaut

$$E_c=\frac12 m_1 v_h^2$$

$$\boxed{E_c\simeq 1{,}37\times10^{12}\,\mathrm{J}}$$

### Q1.2.2

#### Solution

L’énergie mécanique est la somme algébrique des énergies cinétique et potentielle.

$$E_m=E_c+E_p$$

$$\boxed{E_m\simeq -1{,}37\times10^{12}\,\mathrm{J}}$$

### Q1.3.1

#### Solution

En l’absence de pertes, l’énergie fournie au vaisseau correspond à l’augmentation de son énergie mécanique.

$$E_{\min}=E_m-E_{m0}$$

$$\boxed{E_{\min}\simeq 1{,}44\times10^{12}\,\mathrm{J}}$$

La capacité de Saturn V, d’environ $5\times10^{12}\,\mathrm{J}$, dépasse cette énergie minimale. **Le lanceur a la capacité énergétique requise.**

### Q1.3.2

#### Solution

Avant le décollage, le vaisseau est lié au sol de cap Canaveral et tourne avec la Terre autour de son axe. Les axes du référentiel géocentrique pointent vers des étoiles fixes. Le vaisseau a donc une vitesse dans ce référentiel et **son énergie cinétique y est positive**.

## Exercice 1 — Missions sur la Lune · 2. Michael Collins en orbite autour de la Lune lors de la mission Apollo 11

### Q2.1

#### Solution

La distance du vaisseau au centre de la Lune est $r_{\mathrm L}=R_L+h_L$. L’attraction lunaire est dirigée comme le vecteur unitaire $\vec n$ de l’énoncé, vers le centre de la Lune.

$$\vec F_{\mathrm{L}\to\mathrm{vaisseau}}=\frac{G M_L m_2}{(R_L+h_L)^2}\,\vec n$$

Dans le référentiel d’étude supposé galiléen, cette force seule intervient dans la deuxième loi de Newton.

$$m_2\vec a=\vec F_{\mathrm{L}\to\mathrm{vaisseau}}$$

$$\boxed{\vec a=\frac{G M_L}{(R_L+h_L)^2}\,\vec n}$$

### Q2.2

#### Solution

Pour le mouvement circulaire uniforme, l’accélération est centripète.

$$\vec a=\frac{v^2}{R_L+h_L}\,\vec n$$

Par identification avec l’expression de la Q2.1, on obtient

$$\frac{v^2}{R_L+h_L}=\frac{G M_L}{(R_L+h_L)^2}$$

$$\boxed{v=\sqrt{\frac{G M_L}{R_L+h_L}}}$$

### Q2.3

#### Solution

Pour $R_L+h_L=1{,}84\times10^6\,\mathrm{m}$, la vitesse vaut environ $1{,}63\times10^3\,\mathrm{m\,s^{-1}}$. La période de révolution est

$$T=\frac{2\pi(R_L+h_L)}{v}$$

$$\boxed{T\simeq 7{,}09\times10^3\,\mathrm{s}}$$

Cela représente environ 1 h 58 min. La durée du séjour au sol, 21 h 36 min, vaut $77\,760\,\mathrm{s}$. Le nombre de tours pendant cette durée est

$$N=\frac{77\,760\,\mathrm{s}}{T}$$

Michael Collins a effectué **environ 11 tours**.

## Exercice 1 — Missions sur la Lune · 3. Saut de John Young lors de la mission Apollo 16

### Q3.1

#### Solution

La vitesse algébrique est la dérivée de la position. En dérivant le modèle fourni, avec $t$ en secondes et $v_y$ en mètres par seconde, on obtient

$$\boxed{v_y(t)=-1{,}72\,t+1{,}4}$$

À l’instant initial, la vitesse est dirigée vers le haut.

$$\boxed{v_{0y}=1{,}4\,\mathrm{m\,s^{-1}}}$$

### Q3.2

#### Solution

La dérivée de $v_y(t)$ donne $a_y=-1{,}72\,\mathrm{m\,s^{-2}}$. En chute libre, la deuxième loi de Newton donne $a_y=-g_L$ puisque le poids est dirigé vers le bas.

$$\boxed{g_L\simeq 1{,}7\,\mathrm{m\,s^{-2}}}$$

### Q3.3

#### Solution

Sur Terre, dans le modèle de la chute libre et pour la même vitesse initiale, la position et la vitesse verticales vérifient

$$y_{\mathrm T}(t)=v_{0y}t-\frac12 g_Tt^2$$

$$v_{y,\mathrm T}(t)=v_{0y}-g_Tt$$

Au sommet, la vitesse s’annule à $t_{\max}=v_{0y}/g_T$. En reportant cet instant dans l’expression de la position, on trouve

$$h_{\mathrm T}=\frac{v_{0y}^2}{2g_T}$$

$$\boxed{h_{\mathrm T}\simeq 0{,}10\,\mathrm{m}}$$

La racine positive de $y_{\mathrm T}(t)=0$ donne la durée jusqu’au retour au sol.

$$\Delta t_{\mathrm T}=\frac{2v_{0y}}{g_T}$$

$$\boxed{\Delta t_{\mathrm T}\simeq 0{,}29\,\mathrm{s}}$$

Le saut terrestre serait donc d’environ **10 cm en 0,29 s**, contre environ 60 cm et 1,6 s sur la Lune d’après l’énoncé et le modèle. La pesanteur plus forte sur Terre réduit la hauteur et la durée à vitesse initiale identique. La masse s’élimine dans le calcul de l’accélération.

## Exercice A — Synthèse de Cannizzaro · 1. Modélisation de la synthèse de Cannizzaro

### Q1.1

#### Solution

Le benzaldéhyde est formé d’un cycle benzénique portant le groupe encadré ci-dessous. Le cercle représente l’aromaticité du cycle et les crochets délimitent le groupe à entourer.

```text
       ______
      /      \
     /   ○    \──[C(=O)─H]
     \        /
      \______/
```

Le groupe terminal $-\mathrm{C}(=\mathrm{O})-\mathrm{H}$ caractérise **la famille des aldéhydes**.

### Q1.2

#### Solution

Le couple ion benzoate / benzaldéhyde contient le benzaldéhyde comme réducteur. Il est oxydé en ion benzoate. Le couple benzaldéhyde / alcool benzylique le contient comme oxydant. Il est réduit en alcool benzylique. **La même espèce subit une oxydation et une réduction**, ce qui définit une dismutation.

## Exercice A — Synthèse de Cannizzaro · 2. Optimisation de la synthèse de Cannizzaro

### Q2

#### Solution

Une solution d’hydroxyde de potassium concentrée augmente la concentration en ions hydroxyde, réactifs de la synthèse, et accélère la réaction. **Le chauffage à reflux** augmente la vitesse de réaction grâce à la température plus élevée. Le réfrigérant condense les vapeurs, qui retombent dans le ballon, ce qui limite les pertes de matière. L’agitation améliore le contact entre le benzaldéhyde et la solution aqueuse.

## Exercice A — Synthèse de Cannizzaro · 3. Séparation et contrôle de la pureté des produits de la synthèse

### Q3.1

#### Solution

L’éther diéthylique, de densité 0,71 par rapport à l’eau, forme la couche supérieure.

```text
             [ bouchon ]
                 | |
               /     \
              /       \
             |    1    |
             |---------|  interface
              \   2   /
               \     /
                 | |
              ---o---  robinet
                 |
```

1. **Phase organique** — éther diéthylique, alcool benzylique et benzaldéhyde résiduel.
2. **Phase aqueuse** — eau, ions benzoate, ions potassium et ions hydroxyde éventuellement restants.

### Q3.2

#### Solution

L’éther diéthylique est non miscible à l’eau. L’alcool benzylique y est soluble et passe dans la phase organique. L’ion benzoate, très soluble dans l’eau et insoluble dans l’éther, reste dans la phase aqueuse. **Les deux produits se répartissent dans des phases différentes**, que l’on sépare par décantation.

### Q3.3

#### Solution

Les ions oxonium apportés par la solution acide protonent l’ion benzoate.

$$\mathrm{C_6H_5COO^-}+\mathrm{H_3O^+}\longrightarrow \mathrm{C_6H_5COOH}+\mathrm{H_2O}$$

Pour les formes dissoutes, l’équilibre du couple donne

$$\frac{[\mathrm{C_6H_5COO^-}]}{[\mathrm{C_6H_5COOH}]}=10^{\mathrm{pH}-\mathrm{p}K_a}$$

À $\mathrm{pH}<2$, ce rapport est inférieur à $10^{-2{,}2}$. **L’acide benzoïque prédomine très largement.** Sa faible solubilité dans l’eau permet de le faire précipiter.

### Q3.4

#### Solution

La solubilité de l’acide benzoïque dans l’eau passe de $2{,}9\,\mathrm{g\,L^{-1}}$ à 20 °C à $1{,}7\,\mathrm{g\,L^{-1}}$ à 0 °C. **Le refroidissement augmente la quantité d’acide benzoïque qui précipite.**

### Q3.5

#### Solution

On isole le solide B par **filtration sous vide sur Büchner**.

### Q3.6

#### Solution

Sur le chromatogramme, la zone basse du dépôt (1) se trouve à une hauteur comparable à celle de l’alcool benzylique témoin (2). Le dépôt (3) présente une tache à la même hauteur que l’acide benzoïque témoin (4). **L’alcool benzylique se retrouve dans A et l’acide benzoïque dans B.** La séparation entre ces deux produits est efficace à l’échelle de la CCM.

### Q3.7

#### Solution

Le dépôt (1) du produit A présente deux zones. La seconde, plus haute, correspond au benzaldéhyde témoin (5). **A est un mélange d’alcool benzylique et de benzaldéhyde résiduel.** Le dépôt (3) du produit B donne une seule tache, attribuée à l’acide benzoïque. **B apparaît pur dans les conditions de la CCM.**

## Exercice B — Degré d’hydratation du chlorure de magnésium

### Q1

#### Solution

La poudre se dissocie en ions et son eau d’hydratation rejoint le solvant.

$$\boxed{\bigl(\mathrm{MgCl_2}\cdot 4{,}5\,\mathrm{H_2O}\bigr)_{(\mathrm{s})}\longrightarrow \mathrm{Mg}^{2+}_{(\mathrm{aq})}+2\,\mathrm{Cl}^{-}_{(\mathrm{aq})}+4{,}5\,\mathrm{H_2O}_{(\ell)}}$$

### Q2

#### Solution

Pour un facteur de dilution de 5, le volume $V_p$ à prélever est le cinquième du volume final $V_f$.

$$V_p=\frac{V_f}{5}$$

$$\boxed{V_p=20{,}0\,\mathrm{mL}}$$

Prélever ce volume de $\mathrm{S_1}$ avec une pipette jaugée rincée à la solution mère et munie d’une propipette. Transvaser dans une fiole jaugée de 100,0 mL, ajouter de l’eau distillée et agiter. Compléter jusqu’au trait de jauge en plaçant le bas du ménisque au niveau du trait. Boucher et homogénéiser par retournements.

### Q3

#### Solution

Les ions magnésium et nitrate sont **spectateurs** car ils ne sont ni consommés ni formés par la réaction de précipitation. Ils restent dissous dans le milieu et contribuent à sa conductivité.

### Q4

#### Solution

La conductivité est la somme des contributions ioniques.

$$\sigma=\sum_i\lambda_i[i]$$

Les quelque 200 mL d’eau ajoutés limitent la variation relative du volume au cours du titrage. Avant l’équivalence, chaque ion argent versé précipite un ion chlorure et s’accompagne de l’arrivée d’un ion nitrate en solution. La conductivité molaire du nitrate, $7{,}14\,\mathrm{mS\,m^2\,mol^{-1}}$, est inférieure à celle du chlorure, $7{,}63\,\mathrm{mS\,m^2\,mol^{-1}}$. La conductivité diminue légèrement. Après l’équivalence, les ions argent et nitrate apportés restent en solution et la conductivité augmente.

Le changement de pente se lit à l’intersection des deux portions prolongées de la courbe.

$$\boxed{V_E\simeq 9{,}1\,\mathrm{mL}}$$

### Q5

#### Solution

À l’équivalence, les ions argent versés et les ions chlorure initialement prélevés sont en proportions un pour un. La concentration $c_1$ en ions chlorure dans $\mathrm{S_1}$ est cinq fois celle dans $\mathrm{S_2}$.

$$c_1=5\,\frac{C_S V_E}{V_2}$$

$$\boxed{c_1\simeq 2{,}3\times10^{-1}\,\mathrm{mol\,L^{-1}}}$$

Une mole de chlorure de magnésium libère deux moles d’ions chlorure. Le sachet entier a servi à préparer $V_1=1{,}00\,\mathrm{L}$ de $\mathrm{S_1}$. Avec la valeur de calcul $c_1\simeq 0{,}2275\,\mathrm{mol\,L^{-1}}$, on trouve

$$m(\mathrm{MgCl_2})=\frac{c_1 V_1 M_2}{2}$$

$$\boxed{m(\mathrm{MgCl_2})\simeq 10{,}8\,\mathrm{g}}$$

### Q6

#### Solution

En notant $m_2^{\ast}$ la masse de chlorure de magnésium anhydre dans le sachet, l’eau d’hydratation a pour masse $m-m_2^{\ast}$, soit 9,5 g. Le degré d’hydratation est le rapport des quantités de matière d’eau et de chlorure de magnésium.

$$x=\frac{(m-m_2^{\ast})/M_{\mathrm{eau}}}{m_2^{\ast}/M_2}$$

$$\boxed{x\simeq 4{,}7}$$

Cette estimation est proche du **degré d’hydratation annoncé de 4,5**.

## Exercice C — Le pomelo · 1. Acidité titrable d’un jus de pomelo

### Q1.1

#### Solution

L’ordonnée de la courbe avant tout ajout de solution titrante donne **un pH initial d’environ 3**. Il est inférieur à 7. Le jus frais et filtré est acide.

### Q1.2

#### Solution

La burette graduée placée sur un support contient la solution titrante d’hydroxyde de sodium à $0{,}50\,\mathrm{mol\,L^{-1}}$. Elle délivre la solution dans le bécher où sont placés $20{,}0\,\mathrm{mL}$ de jus filtré.

```text
          Support ── burette graduée (solution de soude)
                            │
                         Robinet
                            ↓
                   ┌───────────────┐
     pH-mètre ─────┼─ Sonde        │
                   │  immergée     │  Bécher (jus de pomelo)
                   │      ━━━      │  Barreau aimanté
                   └───────────────┘
                    Agitateur magnétique
```

### Q1.3.1

#### Solution

Le pH à l’équivalence se lit au point d’inflexion du saut de pH et vaut environ 8. La zone de virage du **rouge de crésol**, de 7,2 à 8,8, encadre cette valeur dans la portion raide de la courbe.

### Q1.3.2

#### Solution

Le pH augmente lors de l’ajout de soude. Le rouge de crésol passe de sa forme acide jaune à sa forme basique rouge. **Le changement observé est du jaune au rouge.**

### Q1.4

#### Solution

La pente maximale du saut de pH est atteinte vers $V_E=10{,}0\,\mathrm{mL}$. À l’équivalence, une mole de $\mathrm{H_3A}$ a réagi avec trois moles d’ions hydroxyde. En notant $C_b$ la concentration de la soude et $V_j$ le volume de jus titré, l’acidité titrable $t_{\mathrm{cit}}$ vaut

$$t_{\mathrm{cit}}=M(\mathrm{C_6H_8O_7})\,\frac{C_b V_E}{3V_j}$$

$$\boxed{t_{\mathrm{cit}}\simeq 16\,\mathrm{g\,L^{-1}}}$$

Cette valeur est de l’ordre de la dizaine de grammes d’acide citrique équivalent par litre, comme l’indique le sujet.

## Exercice C — Le pomelo · 2. Détermination de la quantité d’acide ascorbique dans un jus de pomelo

### Q2.1

#### Solution

Sur la droite d’étalonnage, l’absorbance 0,11 correspond à la concentration de diiode restant dans le mélange F.

$$\boxed{c_{\mathrm F}\simeq 1{,}1\,\mathrm{mmol\,L^{-1}}}$$

Notons $C_{\mathrm{I_2}}$ et $V_{\mathrm{I_2}}$ la concentration et le volume de la solution de diiode introduite, et $V_{\mathrm F}$ le volume final de 10,0 mL. La quantité de diiode consommée vaut

$$n_{\text{réagi}}=C_{\mathrm{I_2}}V_{\mathrm{I_2}}-c_{\mathrm F}V_{\mathrm F}$$

$$\boxed{n_{\text{réagi}}\simeq 2{,}9\times10^{-5}\,\mathrm{mol}}$$

### Q2.2

#### Solution

La réaction totale consomme une mole de diiode pour chaque mole d’acide ascorbique contenue dans le volume initial de jus $V_j=5{,}0\,\mathrm{mL}$.

$$c_{\mathrm{asc}}=\frac{n_{\text{réagi}}}{V_j}$$

$$\boxed{c_{\mathrm{asc}}\simeq 5{,}8\times10^{-3}\,\mathrm{mol\,L^{-1}}}$$

À un chiffre significatif, cette valeur s’arrondit à $6\times10^{-3}\,\mathrm{mol\,L^{-1}}$ comme annoncé.

### Q2.3

#### Solution

Pour une masse d’acide ascorbique $m_{\mathrm{asc}}=0{,}100\,\mathrm{g}$, le volume de jus nécessaire est

$$V=\frac{m_{\mathrm{asc}}}{M(\mathrm{C_6H_8O_6})\,c_{\mathrm{asc}}}$$

$$\boxed{V\simeq 9{,}8\times10^{-2}\,\mathrm{L}}$$

Il faut donc **environ 100 mL** du jus étudié, soit un petit verre, pour atteindre la masse de référence donnée par l’énoncé.

## Bilan

L’étude d’Apollo donne une durée en orbite terrestre d’environ 2 h 12 min et environ 11 tours lunaires pendant le séjour au sol. Le saut à même vitesse initiale atteint environ 10 cm sur Terre. La synthèse de Cannizzaro fournit deux fractions distinctes, avec du benzaldéhyde résiduel dans l’alcool. Le titrage des chlorures conduit à un degré d’hydratation voisin de 4,7. Le jus étudié présente une acidité titrable de 16 g/L en équivalent d’acide citrique et environ 100 mL apportent la quantité d’acide ascorbique de référence.
