# DNB Générale — Sciences 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2bf2f023364b6fe5bebd385577438711a36dd1a6#diff-acb7a0f2629c3fc7eee3367c37a5881f5bd74bb991ce4bed96e67f1463a2fda1) |

## Présentation du sujet

Épreuve de sciences du brevet, série générale, session 2024 (sujet 24GENSCMEAG1) : **1 h pour 50 points**, calculatrice avec mode examen actif ou sans mémoire autorisée, annexes 1 et 2 de technologie à rendre avec la copie. Les deux disciplines se traitent sur la même copie, avec 30 minutes conseillées chacune : **physique-chimie (25 points)** dans le contexte des Jeux Olympiques de Paris 2024 (équilibre de l'eau de la piscine olympique, puis plongeon à 10 m) et **technologie (25 points)** sur la surveillance des forêts contre les incendies depuis une vigie équipée d'un système automatisé à deux appareils photo.

**Découpage et notions mobilisées** — dix questions courtes, indépendantes :

- **Physique-chimie, Q1 à Q4 (piscine)** : échelle de pH et caractère acide/basique/neutre, lecture d'un tableau de zones de coloration d'un indicateur coloré, formule chimique et symboles des atomes, distinction atome/molécule/ion, tests caractéristiques d'espèces chimiques (soude, flamme, allumette incandescente) ;
- **Physique-chimie, Q5 (plongeon)** : énergie cinétique et énergie de position, conversion d'énergie, lecture de courbes ($E_c(t)$ et $v(t)$), conversion m/s ↔ km/h, confrontation à une norme de sécurité ;
- **Technologie, Q1 à Q5 (vigie)** : analyse fonctionnelle (besoin, fonctions techniques, solutions techniques), nature d'un mouvement, autonomie d'une batterie ($Q = I \times t$), écriture binaire et conversion binaire/décimal, logique d'un programme de prise de vue.

**Difficulté et gestion du temps** : aucune question n'est longue ; le piège principal est le temps passé sur les annexes à compléter. Commencer par la discipline la plus confortable, réserver 5 minutes pour compléter les deux annexes de technologie à rendre avec la copie et 5 minutes de relecture. **Questions à ne pas laisser passer** : PC Q1, Q2, Q3 (restitution pure, réponses dans le texte ou quasi), techno Q2 et Q3 (calculs directs). En physique-chimie, la Q5d précise que toute démarche, même partielle, sera prise en compte.

## Physique-chimie — Piscine olympique et plongeon

Deux situations : la maîtrise du pH de l'eau du bassin (Q1 à Q4, chimie), puis la sécurité du plongeon à 10 m (Q5, physique). **Rappels de cours** : une solution aqueuse est acide si son pH est inférieur à 7, neutre s'il vaut 7, basique s'il est supérieur à 7 ; un indicateur coloré change de couleur selon la zone de pH ; une **molécule** est un assemblage électriquement neutre d'atomes liés, un **ion** est une espèce chimique chargée (exposant + ou −) ; l'énergie cinétique $E_c = \frac{1}{2}mv^2$ augmente avec la vitesse, l'énergie de position (potentielle) augmente avec l'altitude.

### Q1
> [!INDICATION]
> Les deux inconvénients d'un pH inférieur à 7 sont écrits noir sur blanc dans l'introduction du sujet : relire le passage qui suit « Si le pH de l'eau tombe en dessous de 7 ».

#### Solution
D'après l'introduction, une eau dont le pH tombe en dessous de 7 cause deux inconvénients :

- **le confort des baigneurs n'est plus assuré** : irritations de la peau et des yeux ;
- **la durée de vie des équipements, notamment métalliques, est réduite**.

> [!METHODE]
> Au brevet, plusieurs questions de restitution ont leur réponse dans le texte d'accroche : le réflexe est de souligner les données chiffrées (7,2 à 7,8 ; 8 ; 7) et leurs conséquences dès la première lecture, avant même de regarder les questions.

### Q2a
> [!INDICATION]
> Utiliser le tableau des zones de coloration : à quelle plage de pH correspond la couleur rouge du rouge de phénol ?

> [!INDICATION]
> Une fois la plage de pH trouvée, la comparer à 7 pour conclure sur le caractère de la solution.

#### Solution
Le test donne une couleur **rouge**. Le tableau indique que le rouge de phénol est rouge pour des pH compris entre **8,4 et 14**. Cette plage est entièrement supérieure à 7 : l'eau de la piscine a un caractère **basique**.

> [!PIEGE]
> Ne pas inverser les zones : jaune (0 à 6,6) serait acide, orange (6,6 à 8,4) est la zone de virage. Et ne pas répondre « neutre » : neutre, c'est pH = 7 exactement, pas « entre les deux couleurs ».

### Q2b
> [!INDICATION]
> Dans une formule chimique, chaque symbole (une majuscule, éventuellement suivie d'une minuscule) désigne un type d'atome ; les indices en petit comptent les atomes, ils n'en ajoutent pas de nouveaux. Le symbole $S$ (soufre) est donné par l'énoncé : citer tous les autres.

#### Solution
La formule du rouge de phénol est $C_{19}H_{14}O_5S$. On y lit quatre symboles chimiques. Le soufre étant exclu, les autres atomes qui constituent la molécule sont **le carbone ($C$), l'hydrogène ($H$) et l'oxygène ($O$)**.

> [!PIEGE]
> Ne pas citer « 19 », « 14 » ou « 5 » comme atomes : ce sont des nombres d'atomes (indices), pas des éléments chimiques.

### Q3
> [!INDICATION]
> Repérer d'abord les charges écrites en exposant. Parmi les espèces neutres de l'équation, lesquelles comportent un seul atome, lesquelles en comportent plusieurs ?

#### Solution
Dans $Fe + 2\,H^+ \rightarrow Fe^{2+} + H_2$ :

- la formule d'une **molécule** est $H_2$ : deux atomes d'hydrogène liés, aucune charge ;
- la formule d'un **atome** est $Fe$ : un seul symbole, aucune charge ;
- la formule d'un **ion** est $H^+$ : un atome d'hydrogène ayant perdu un électron, charge $+$. L'ion $Fe^{2+}$ est une réponse tout aussi valable.

> [!METHODE]
> Dans cette équation de réaction, repérer d'abord les charges : les espèces qui en portent sont des ions ; parmi les autres, celles formées de plusieurs atomes sont des molécules, celles d'un seul atome sont des atomes.

### Q4
> [!INDICATION]
> Quelles espèces sont produites par la réaction ? Regarder le membre de droite de l'équation.

> [!INDICATION]
> Pour chaque produit, chercher son test dans la banque de données et l'observation qui l'accompagne, puis confronter chaque proposition P1 à P4 à ces observations.

#### Solution
Les produits sont l'ion $Fe^{2+}$ et le dihydrogène $H_2$.

- Banque de données : test à la soude sur l'ion $Fe^{2+}$ → **précipité vert**. La proposition **P1 est correcte**. La proposition P2 (précipité rouille) caractérise l'ion $Fe^{3+}$, qui ne figure pas dans l'équation : P2 est incorrecte.
- Banque de données : test à la flamme sur le dihydrogène → **détonation**. La proposition **P3 est correcte**. Le rallumage d'une allumette incandescente (P4) caractérise le dioxygène $O_2$, absent de l'équation : P4 est incorrecte.

$$\boxed{\text{Propositions correctes : P1 et P3}}$$

> [!PIEGE]
> Ne pas confondre les deux ions du fer : $Fe^{2+}$ donne un précipité **vert**, $Fe^{3+}$ un précipité **rouille**. Pour choisir les tests, repérer les produits à droite de la flèche.

### Q5a
> [!INDICATION]
> Suivre la première courbe depuis le départ. Observer en particulier les trois premiers points, puis repérer les intervalles où la courbe monte ou descend.

#### Solution
Sur le premier graphique, l'énergie cinétique **diminue d'abord** d'environ 280 J à environ 140 J entre le départ et $t \approx 0{,}2$ s. Elle **augmente ensuite** de plus en plus vite jusqu'à l'impact, où elle atteint environ 6 900 J.

> [!METHODE]
> Pour décrire l'évolution d'une grandeur, repérer chaque changement de sens de variation. Préciser les instants et les valeurs correspondantes en lisant les deux axes.

### Q5b
> [!INDICATION]
> Que perd le plongeur pendant qu'il gagne de la vitesse ? Penser à son altitude par rapport à l'eau.

#### Solution
Pendant la descente, l'altitude du plongeur diminue : son **énergie de position** (énergie potentielle de pesanteur) diminue pendant que son énergie cinétique augmente. C'est donc **l'énergie de position qui est convertie en énergie cinétique** au cours du plongeon.

> [!PIEGE]
> Distinguer le début du saut, où le plongeur perd de la vitesse, de la descente, où la diminution de son altitude s'accompagne d'un gain d'énergie cinétique.

### Q5c
> [!INDICATION]
> Repérer le début du plongeon et la flèche « impact ». Sur quel axe lit-on les instants ?

> [!INDICATION]
> Compter les intervalles entre deux graduations numérotées pour déterminer la durée d'un petit intervalle.

#### Solution
Le plongeon commence à $t = 0$ s. Sur les deux graphiques, la verticale en pointillés marquée « impact » coupe l'axe du temps une petite graduation après 1,6 s. Chaque petite graduation vaut $0{,}1/5 = 0{,}02$ s.

$$\boxed{t_i \approx 1{,}62\ \text{s}}$$

### Q5d
> [!INDICATION]
> Lire $v_i$ sur le graphique $v(t)$ à l'instant $t = t_i$. Attention : la norme est exprimée en km/h, le graphique en m/s.

> [!INDICATION]
> Convertir : 1 m/s = 3,6 km/h, puis comparer le résultat à 80 km/h et conclure sur la norme de sécurité.

#### Solution
Sur le second graphique, le point marqué « impact » à $t_i \approx 1{,}62$ s a pour ordonnée $v_i \approx 14\ \text{m/s}$. Pour convertir cette vitesse en km/h, on multiplie sa valeur par 3,6.

$$\begin{aligned}
14\ \text{m/s} &= (14 \times 3{,}6)\ \text{km/h} \\
              &= 50{,}4\ \text{km/h}
\end{aligned}$$

La fédération fixe une limite d'environ 80 km/h. On compare les vitesses dans la même unité.

$$50{,}4\ \text{km/h} < 80\ \text{km/h}$$

$$\boxed{\text{La vitesse à l'impact respecte la norme de sécurité.}}$$

> [!PIEGE]
> Le piège classique est l'oubli de conversion : comparer « 14 » à « 80 » conclurait à tort sur une marge énorme — ce sont deux unités différentes. Écrire explicitement l'unité à chaque étape.

> [!METHODE]
> Toute question « la norme est-elle respectée ? » se traite en trois temps : lecture de la valeur sur le graphique, même unité que la norme (conversion), phrase de conclusion qui compare les deux nombres avec leur unité.

#### Compléments de cours — Physique-chimie

**pH et caractère d'une solution.** L'échelle de pH du tableau va de 0 à 14 : pH < 7 solution acide, pH = 7 neutre, pH > 7 basique. Un indicateur coloré (rouge de phénol, papier pH, etc.) prend une couleur qui dépend de la zone de pH ; son tableau de zones permet de situer le pH d'une solution testée sans en connaître la valeur exacte : la couleur observée donne un encadrement du pH (Q2a).

**Atome, ion, molécule.** Un atome s'écrit par son symbole ($Fe$, $H$, $O$). Une molécule assemble plusieurs atomes. Les indices indiquent le nombre d'atomes de chaque type ($H_2$, $H_2O$, $C_{19}H_{14}O_5S$).

Un ion est un atome ou un groupe d'atomes portant une charge, notée en exposant ($H^+$, $Fe^{2+}$, $Cl^-$). Une équation de réaction s'équilibre en conservant les atomes et les charges.

**Tests caractéristiques.** D'après la banque de données, le dihydrogène $H_2$ produit une détonation à la flamme et le dioxygène $O_2$ rallume une allumette incandescente. Avec la soude, l'ion $Fe^{2+}$ donne un précipité **vert** et l'ion $Fe^{3+}$ un précipité **rouille**. Pour la Q4, on retient les tests des produits de la réaction.

L'ion $Cu^{2+}$ donne un précipité bleu avec la soude. L'ion $Cl^-$ donne avec le nitrate d'argent un précipité blanc qui noircit à la lumière. Le dioxyde de carbone $CO_2$ est une molécule neutre qui trouble l'eau de chaux.

**Énergies et conversion.** L'énergie cinétique $E_c = \frac{1}{2}mv^2$ (en joules) croît avec la vitesse ; l'énergie de position (potentielle) croît avec l'altitude et la masse. En chute libre sans frottement, la somme $E_c + E_p$ se conserve : ce que l'une perd, l'autre le gagne (Q5a–Q5b).

**Conversions de vitesse.** 1 m/s = 3,6 km/h ; 1 km/h $\approx$ 0,28 m/s. Toujours convertir avant de comparer deux valeurs (Q5d).

## Technologie — Surveillance des départs de feu depuis une vigie

Le sujet étudie un système automatisé de surveillance posé sur le toit d'une vigie : le système compare des prises de vue successives d'une même zone pour détecter une anomalie pouvant signaler un départ de feu. **Rappels de cours** : l'analyse fonctionnelle relie le **besoin** (verbe à l'infinitif, à qui le système rend service), les **fonctions techniques** (ce que fait le système) et les **solutions techniques** (les composants qui réalisent chaque fonction) ; en **rotation**, le solide tourne autour d'un axe, tandis qu'en translation il garde la même orientation ; la capacité d'une batterie vérifie $Q = I \times t$ (en ampères-heures si $I$ est en ampères et $t$ en heures) ; un pixel codé sur un octet a 8 bits, de poids $128, 64, 32, 16, 8, 4, 2, 1$.

### Q1
> [!INDICATION]
> Relire la présentation de la vigie. À qui sert-elle et que permet-elle de repérer à distance ?

> [!INDICATION]
> Pour les associations : demander à chaque solution ce qu'elle fait. Protéger de quoi, alimenter quoi, soutenir quoi, photographier quoi ?

#### Solution
La vigie doit **permettre aux pompiers de surveiller la forêt pour détecter et localiser les départs de feu à distance**. Ils disposent d'une vue dégagée à 360° et peuvent repérer des départs de feu à plus de 20 km.

D'après le document 1 et l'annexe réponse 1, les six cases vides se remplissent de gauche à droite avec **7, 3, 6, 2, 5, 4**.

- **E1** — La structure métallique en acier (**7**) surélève le bâtiment et lui permet de résister aux vents.
- **E2** — Les volets pliants (**1**, déjà inscrit) protègent des intrusions.
- **E3** — L'isolation en laine de bois (**3**) et la ventilation (**6**) protègent les pompiers de la surchauffe.
- **E4** — Les appareils photo 1 et 2 (**2** et **5**) assurent ensemble la surveillance automatique à 360°.
- **E5** — Le panneau photovoltaïque et la batterie (**4**) assurent l'autonomie énergétique.

L'exigence E6 limite la hauteur du bâtiment à 4,50 m. Aucune case n'est à remplir pour cette exigence.

> [!METHODE]
> Un besoin s'écrit « verbe à l'infinitif + complément », sans nommer la solution : « détecter les départs de feu », pas « avoir des appareils photo ».

### Q2
> [!INDICATION]
> L'appareil conserve-t-il la même orientation ou pivote-t-il autour d'un axe ? Observer le schéma du document 2.

> [!INDICATION]
> Repérer sur le graphique du document 2 les deux passages à 60° pendant les phases de prise de vue. Dans quel sens l'angle évolue-t-il pendant ces phases ?

#### Solution
**Nature du mouvement** : l'appareil photo 1 pivote autour d'un axe vertical passant par son support, par pas de 10°, jusqu'à 180° : c'est un **mouvement de rotation**.

**Temps écoulé entre deux prises de vue à la position 6 (60°)** — Sur le graphique du document 2, l'appareil prend une photo à 60° à $t_1 = 12$ s au premier cycle et à $t_2 = 60$ s au deuxième cycle. On lit ces deux instants sur les portions montantes de la courbe, car l'appareil ne prend pas de photo pendant le retour.

$$\Delta t = t_2 - t_1$$

$$\Delta t = (60 - 12)\ \text{s}$$

$$\boxed{\Delta t = 48\ \text{s}}$$

> [!PIEGE]
> Les 2 s séparent les prises de vue de deux positions successives dans un cycle. Pour photographier de nouveau la **même zone**, il faut attendre un cycle complet. On peut le vérifier en additionnant les 36 s de balayage et les 12 s de retour.

### Q3
> [!INDICATION]
> Additionner les intensités de tous les appareils du système en fonctionnement normal : combien d'appareils photo, combien de moteurs, à combien d'ampères chacun (document 3) ?

> [!INDICATION]
> Repérer l'unité de durée demandée dans la formule du document 3 avant de multiplier l'intensité totale par la durée.

#### Solution
Le schéma du document 3 montre deux appareils photo à 0,7 A chacun et deux motorisations à 0,5 A chacune. On additionne les quatre intensités.

$$I = 2 \times 0{,}7 + 2 \times 0{,}5$$

$$I = 2{,}4\ \text{A}$$

Le document 3 donne $Q = I \times t$ avec $t$ en heures et $Q$ en ampères-heures. Pour assurer 12 h d'autonomie sans apport solaire, on calcule la capacité minimale.

$$Q = (2{,}4 \times 12)\ \text{Ah}$$

$$\boxed{Q = 28{,}8\ \text{Ah}}$$

> [!PIEGE]
> Compter les deux moteurs en plus des deux appareils photo. Garder la durée en heures pour obtenir la capacité en Ah. Avec une durée en secondes, le résultat serait exprimé en coulombs.

### Q4
> [!INDICATION]
> D'abord le cycle 1 : écrire chaque bit du pixel P (binaire 1 1 0 0 0 1 1 0) face à son poids (128, 64, 32, 16, 8, 4, 2, 1) et additionner les poids des bits à 1.

> [!INDICATION]
> Pour le cycle 2, lire le niveau du signal au milieu de chaque case du document 4, de gauche à droite. Utiliser le tableau du document 5 pour contrôler la conversion. Comparer ensuite l'écart entre les deux valeurs au seuil du document 4.

#### Solution
**Cycle 1** : l'annexe réponse 2 donne le binaire 1 1 0 0 0 1 1 0 (de $b_8$ à $b_1$). Seuls les bits de poids 128, 64, 4 et 2 sont à 1 :

$$d_1 = 128 + 64 + 4 + 2$$

$$\boxed{d_1 = 198}$$

**Pixel P, cycle 2** — Sur le tracé du cycle 2 dans le document 4, le niveau bas vaut 0 et le niveau haut vaut 1. De $b_8$ à $b_1$, on lit **0 1 1 0 1 1 1 0**. Les bits à 1 ont pour poids 64, 32, 8, 4 et 2.

$$d_2 = 64 + 32 + 8 + 4 + 2$$

$$\boxed{d_2 = 110}$$

Le tableau du document 5 confirme les deux correspondances, **11000110 → 198** et **01101110 → 110**.

**Alerte — Oui.** La valeur du pixel P diminue de $198 - 110 = 88$. Cet écart dépasse le seuil de 50 fixé par le document 4. Le système transmet donc une **alerte au centre de supervision**.

> [!METHODE]
> Conversion binaire → décimal : aligner les 8 bits sur les poids 128 64 32 16 8 4 2 1 et additionner les poids des bits à 1 — jamais bit par bit en additionnant 0 et 1.

### Q5
> [!INDICATION]
> Distinguer dans l'annexe réponse 2 les deux variables du programme. L'une indique l'orientation de l'appareil, l'autre signale si une anomalie a été détectée.

> [!INDICATION]
> Relire le document 2 pour trouver l'angle initial, l'angle de fin de balayage et le pas de rotation. Pour la détection, choisir deux valeurs distinctes selon qu'il faut ou non transmettre l'alerte.

#### Solution
Dans l'annexe réponse 2, on code l'absence d'anomalie par 0 et la détection d'une anomalie par 1. Les cinq cases à remplir de haut en bas sont **0, 0, 180, 10, 1**.

1. Mettre « angle app. photo » à **0**.
2. Mettre « détection anomalie » à **0**.
3. Répéter jusqu'à ce que « angle app. photo » soit égal à **180**.
4. Ajouter **10** à « angle app. photo » avant chaque prise de vue.
5. Si « détection anomalie » vaut **1**, transmettre l'alerte au centre de supervision.

La première photo est prise à 10° et la dix-huitième à 180°. La boucle « Répéter indéfiniment » ramène ensuite l'angle à 0° pour le cycle suivant.

> [!PIEGE]
> La condition d'arrêt compare des angles. Y inscrire le nombre de photos empêcherait la boucle de se terminer, car en ajoutant 10 à partir de 0, on n'atteint jamais 18. Le programme fourni ne comporte aucune case pour le délai entre deux vues.

#### Compléments de cours — Technologie

**Analyse fonctionnelle.** Le **besoin** exprime le service rendu (verbe à l'infinitif, sans nommer la solution). Les **fonctions techniques** décomposent ce service en actions intermédiaires ; une même fonction peut mobiliser plusieurs **solutions techniques**. Par exemple, les deux appareils photo assurent ensemble la surveillance à 360° (Q1).

**Nature d'un mouvement.** Rotation : le solide tourne autour d'un axe fixe, les points de l'axe restent fixes et les autres décrivent des arcs de cercle centrés sur cet axe. Translation : tous les points du solide subissent le même déplacement pendant un même intervalle de temps. Un mouvement peut être alterné (va-et-vient) ou continu ; ici, la rotation se fait par pas de 10° toutes les 2 s, puis retour à l'état initial : c'est un mouvement de **rotation par pas**, répété en cycles (Q2).

**Autonomie d'une batterie.** La capacité $Q$ d'une batterie mesure la charge électrique qu'elle peut délivrer : $Q = I \times t$. Avec $I$ en ampères et $t$ en heures, $Q$ s'exprime en ampères-heures (Ah). L'autonomie est la durée pendant laquelle la batterie peut fournir l'intensité consommée par le système. Exiger 12 h d'autonomie sous 2,4 A impose $Q \geq 28{,}8\ \text{Ah}$ (Q3).

**Image numérique et binaire.** Une image est un tableau de pixels ; ici, chaque pixel est codé sur un octet (8 bits). De gauche à droite, les poids des bits sont 128, 64, 32, 16, 8, 4, 2, 1 : la valeur décimale est la somme des poids des bits à 1. Comparer deux images pixel à pixel revient à comparer leurs valeurs décimales ; un écart supérieur à un seuil fixé (ici 50) signale une anomalie — c'est le principe de la détection par comparaison d'images (Q4).

**Programmation d'un cycle.** Le programme initialise les variables, puis une boucle répète les prises de vue jusqu'à ce que l'angle final soit atteint. Après chaque prise de vue, une condition détermine si l'alerte doit être transmise (Q5).

## Bilan

**Méthodes à retenir** :

- Chimie : situer un pH par les zones de coloration d'un indicateur, puis conclure acide/basique/neutre par comparaison à 7 (Q2a) ; lire une formule chimique symbole par symbole, les indices ne sont pas des atomes (Q2b) ; classer atome/molécule/ion par la présence d'une charge et le nombre d'atomes (Q3) ; associer chaque produit de la réaction à son test caractéristique (Q4).
- Physique : décrire une évolution en repérant ses changements de sens (Q5a) ; nommer la conversion énergie de position → énergie cinétique dans une chute (Q5b) ; lire un instant particulier sur un couple de courbes ($E_c$, $v$) à l'aide du repère « impact » (Q5c) ; convertir m/s → km/h avant toute comparaison à une norme (Q5d).
- Technologie : formuler le besoin par un verbe à l'infinitif et associer chaque fonction technique aux solutions correspondantes (Q1) ; identifier une rotation et mesurer la durée d'un cycle (Q2) ; sommer les intensités puis appliquer $Q = I \times t$ avec $t$ en heures pour obtenir des Ah (Q3) ; convertir les deux octets en décimal et comparer l'écart au seuil (Q4) ; repérer les initialisations, la condition d'arrêt, le pas et le test d'alerte (Q5).

**Prérequis à revoir** : échelle de pH et indicateurs colorés ; atome, ion, molécule et équation de réaction ; tests caractéristiques ($H_2$, $O_2$, $Fe^{2+}$, $Fe^{3+}$) ; $E_c = \frac{1}{2}mv^2$ et conversion d'énergie ; conversions d'unités (m/s ↔ km/h, h ↔ s) ; analyse fonctionnelle ; natures de mouvement ; binaire et poids des bits.

**Questions classiques transposables** : l'exploitation d'un tableau de coloration d'indicateur, le tri atome/ion/molécule dans une équation, le choix des propositions correctes à partir d'une banque de tests, la description d'une conversion d'énergie sur des courbes, le calcul de capacité d'une batterie, la détection d'anomalie par écart de pixel — ces six schémas reviennent régulièrement au DNB, dans des contextes différents (alimentation, habitat, sport, sécurité).
