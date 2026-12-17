# DNB Générale — Sciences 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2bf2f023364b6fe5bebd385577438711a36dd1a6#diff-091b80c4b3f8bc938bb6614803933093b5776b5f172b36635a7a3ab68237a046) |

## Présentation du sujet

Épreuve de sciences du diplôme national du brevet, série générale, session 2024 (sujet 24GENSCMEAG1, durée 1 h, 50 points, calculatrice avec mode examen actif ou sans mémoire autorisée, dictionnaire interdit ; annexes 1 et 2 de technologie à rendre avec la copie). Le candidat traite les deux disciplines sur la même copie : **physique-chimie** (30 min conseillées, 25 points), mise dans le contexte des Jeux Olympiques de Paris 2024 — équilibre de l'eau de la piscine olympique (pH, indicateur coloré, équation chimique, tests caractéristiques) puis plongeon à 10 m (énergies, lecture graphique) — et **technologie** (30 min conseillées, 25 points), consacrée à la surveillance des forêts contre les incendies depuis une vigie (analyse fonctionnelle, nature d'un mouvement, autonomie d'une batterie, codage binaire d'un pixel, programmation du cycle de prises de vue).

Dix questions au total, courtes et largement indépendantes, qui mobilisent des connaissances et capacités du cycle 4 : acide/base et pH, formule chimique, atome/molécule/ion, tests d'identification d'espèces, énergie cinétique et énergie de position, conversion m/s ↔ km/h, lecture graphique, analyse fonctionnelle, mouvement de rotation, relation $Q = I \times t$, écriture binaire et algorithmique. Aucune question n'est infaisable ; aucune n'exige de calcul long.

## Physique-chimie — Piscine olympique et plongeon

### Q1
#### Solution
D'après l'introduction du sujet, une eau de piscine dont le pH tombe en dessous de 7 présente deux inconvénients :

- le **confort des baigneurs n'est plus assuré** : irritations de la peau et des yeux ;
- **la durée de vie des équipements, notamment métalliques, est réduite**.

### Q2a
#### Solution
Le test au rouge de phénol donne une couleur **rouge**. Le tableau des zones de coloration indique que le rouge de phénol est rouge pour des valeurs de pH comprises entre 8,4 et 14. L'eau testée a donc un pH supérieur à 7 (compris entre 8,4 et 14) : elle a un caractère **basique**.

### Q2b
#### Solution
La formule du rouge de phénol est $C_{19}H_{14}O_5S$. Chaque symbole chimique y désigne un type d'atome : $C$ le carbone, $H$ l'hydrogène, $O$ l'oxygène, $S$ le soufre. Les atomes autres que le soufre sont donc **le carbone, l'hydrogène et l'oxygène**.

### Q3
#### Solution
Dans l'équation de réaction $Fe + 2\,H^+ \rightarrow Fe^{2+} + H_2$ :

- la formule d'une **molécule** est $H_2$ (dihydrogène, formé de deux atomes d'hydrogène) ;
- la formule d'un **atome** est $Fe$ (atome de fer) ;
- la formule d'un **ion** est $H^+$ (ion hydrogène) ; l'ion $Fe^{2+}$ est une réponse tout aussi correcte.

### Q4
#### Solution
Les produits de la réaction (à droite de l'équation) sont l'ion $Fe^{2+}$ et le dihydrogène $H_2$.

- Test à la soude sur l'ion $Fe^{2+}$ : observation d'un **précipité vert**. La proposition **P1 est correcte** ; P2 ne l'est pas (le précipité rouille caractérise l'ion $Fe^{3+}$, absent de l'équation).
- Test à la flamme sur le dihydrogène : **détonation**. La proposition **P3 est correcte** ; P4 ne l'est pas (le rallumage d'une allumette incandescente caractérise le dioxygène $O_2$, qui n'est ni réactif ni produit de la réaction).

$$\boxed{\text{Propositions correctes : P1 et P3}}$$

### Q5a
#### Solution
Sur le premier graphique, l'énergie cinétique **diminue d'abord** d'environ 280 J à environ 140 J entre le départ et $t \approx 0{,}2$ s. Elle **augmente ensuite** de plus en plus vite jusqu'à l'impact, où elle atteint environ 6 900 J.

### Q5b
#### Solution
En tombant, le plongeur descend : son altitude par rapport à l'eau diminue. La forme d'énergie convertie en énergie cinétique au cours du plongeon est **l'énergie de position (énergie potentielle de pesanteur)** : elle diminue pendant que l'énergie cinétique augmente.

### Q5c
#### Solution
Le plongeon commence à $t = 0$ s. Sur les deux graphiques, la verticale en pointillés marquée « impact » coupe l'axe du temps une petite graduation après 1,6 s. Chaque petite graduation vaut $0{,}1/5 = 0{,}02$ s.

$$\boxed{t_i \approx 1{,}62\ \text{s}}$$

### Q5d
#### Solution
Sur le second graphique, le point marqué « impact » à $t_i \approx 1{,}62$ s a pour ordonnée $v_i \approx 14\ \text{m/s}$. Pour convertir cette vitesse en km/h, on multiplie sa valeur par 3,6.

$$\begin{aligned}
14\ \text{m/s} &= (14 \times 3{,}6)\ \text{km/h} \\
              &= 50{,}4\ \text{km/h}
\end{aligned}$$

La vitesse à l'impact est inférieure à la limite de 80 km/h. **La norme de sécurité est respectée.**

## Technologie — Surveillance des départs de feu depuis une vigie

### Q1
#### Solution
La vigie doit **permettre aux pompiers de surveiller la forêt pour détecter et localiser les départs de feu à distance**. Ils disposent d'une vue dégagée à 360° et peuvent repérer des départs de feu à plus de 20 km.

D'après le document 1 et l'annexe réponse 1, les six cases vides se remplissent de gauche à droite avec **7, 3, 6, 2, 5, 4**.

- **E1** — La structure métallique en acier (**7**) surélève le bâtiment et lui permet de résister aux vents.
- **E2** — Les volets pliants (**1**, déjà inscrit) protègent des intrusions.
- **E3** — L'isolation en laine de bois (**3**) et la ventilation (**6**) protègent les pompiers de la surchauffe.
- **E4** — Les appareils photo 1 et 2 (**2** et **5**) assurent ensemble la surveillance automatique à 360°.
- **E5** — Le panneau photovoltaïque et la batterie (**4**) assurent l'autonomie énergétique.

L'exigence E6 limite la hauteur du bâtiment à 4,50 m. Aucune case n'est à remplir pour cette exigence.

### Q2
#### Solution
**Nature du mouvement** : l'appareil photo 1 tourne autour d'un axe vertical passant par son support, par pas de 10° entre deux prises de vue, jusqu'à 180°. Son mouvement est un **mouvement de rotation**.

**Temps écoulé entre deux prises de vue à la position 6 (60°)** — Sur le graphique du document 2, l'appareil prend une photo à 60° à $t_1 = 12$ s au premier cycle et à $t_2 = 60$ s au deuxième cycle. On lit ces deux instants sur les portions montantes de la courbe, car l'appareil ne prend pas de photo pendant le retour.

$$\Delta t = t_2 - t_1$$

$$\Delta t = (60 - 12)\ \text{s}$$

$$\boxed{\Delta t = 48\ \text{s}}$$

Les 2 s indiquées dans le texte séparent deux prises de vue à des positions successives du même cycle.

### Q3
#### Solution
D'après le document 3, chaque appareil photo consomme 0,7 A et chaque moteur 0,5 A. Le système compte deux appareils et deux moteurs. On additionne les quatre intensités.

$$I = 2 \times 0{,}7 + 2 \times 0{,}5$$

$$I = 2{,}4\ \text{A}$$

Le document 3 donne $Q = I \times t$ avec $t$ en heures et $Q$ en ampères-heures. Pour assurer 12 h d'autonomie sans apport solaire, on calcule la capacité minimale.

$$Q = (2{,}4 \times 12)\ \text{Ah}$$

$$\boxed{Q = 28{,}8\ \text{Ah}}$$

### Q4
#### Solution
**Pixel P, cycle 1** : l'annexe réponse 2 donne son écriture binaire, de $b_8$ à $b_1$ : 1 1 0 0 0 1 1 0. Conversion en décimal avec les poids du tableau :

$$d_1 = 128 + 64 + 4 + 2$$

$$\boxed{d_1 = 198}$$

**Pixel P, cycle 2** — Sur le tracé du cycle 2 dans le document 4, on lit de $b_8$ à $b_1$ les niveaux **0 1 1 0 1 1 1 0**. Les bits à 1 ont pour poids 64, 32, 8, 4 et 2.

$$d_2 = 64 + 32 + 8 + 4 + 2$$

$$\boxed{d_2 = 110}$$

Le tableau du document 5 confirme les deux correspondances, **11000110 → 198** et **01101110 → 110**.

**Alerte — Oui.** La valeur du pixel P diminue de $198 - 110 = 88$. Cet écart dépasse le seuil de 50 fixé par le document 4. Le système transmet donc une **alerte au centre de supervision**.

### Q5
#### Solution
Dans l'annexe réponse 2, on code l'absence d'anomalie par 0 et la détection d'une anomalie par 1. Les cinq cases à remplir de haut en bas sont **0, 0, 180, 10, 1**.

1. Mettre « angle app. photo » à **0**.
2. Mettre « détection anomalie » à **0**.
3. Répéter jusqu'à ce que « angle app. photo » soit égal à **180**.
4. Ajouter **10** à « angle app. photo » avant chaque prise de vue.
5. Si « détection anomalie » vaut **1**, transmettre l'alerte au centre de supervision.

La première photo est prise à 10° et la dix-huitième à 180°. La boucle « Répéter indéfiniment » ramène ensuite l'angle à 0° pour le cycle suivant.

## Bilan

- **Physique-chimie** : pH inférieur à 7 → irritations et équipements fragilisés ; indicateur coloré rouge (zone 8,4–14) → eau **basique** ; atomes C, H et O dans le rouge de phénol ; molécule $H_2$, atome $Fe$, ion $H^+$ ; tests caractéristiques des produits ($Fe^{2+}$ : précipité vert ; $H_2$ : détonation) → **P1 et P3**.
- **Plongeon** — L'énergie cinétique diminue jusqu'à 0,2 s environ, puis augmente jusqu'à l'impact. Durant la descente, l'énergie de position se convertit en énergie cinétique. À $t_i \approx 1{,}62$ s, la vitesse d'environ 14 m/s (50,4 km/h) **respecte la norme**.
- **Technologie** — Pour surveiller la forêt et localiser les départs de feu, les six cases de l'annexe 1 reçoivent **7, 3, 6, 2, 5, 4**. L'appareil effectue une **rotation** et photographie la même zone toutes les **48 s**. La batterie doit fournir au moins **28,8 Ah**. Le pixel passe de 198 à 110, soit un écart de 88 qui déclenche l'alerte. Les cinq cases du programme reçoivent **0, 0, 180, 10, 1**.
