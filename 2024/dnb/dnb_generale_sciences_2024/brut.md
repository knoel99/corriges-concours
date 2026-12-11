# DNB Générale — Sciences 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de sciences du diplôme national du brevet, série générale, session 2024 (sujet 24GENSCMEAG1, durée 1 h, 50 points, calculatrice autorisée, dictionnaire interdit ; annexes 1 et 2 de technologie à rendre avec la copie). Le candidat traite les deux disciplines sur la même copie : **physique-chimie** (30 min conseillées, 25 points), mise dans le contexte des Jeux Olympiques de Paris 2024 — équilibre de l'eau de la piscine olympique (pH, indicateur coloré, équation chimique, tests caractéristiques) puis plongeon à 10 m (énergies, lecture graphique) — et **technologie** (30 min conseillées, 25 points), consacrée à la surveillance des forêts contre les incendies depuis une vigie (analyse fonctionnelle, nature d'un mouvement, autonomie d'une batterie, codage binaire d'un pixel, programmation du cycle de prises de vue).

Dix questions au total, courtes et largement indépendantes, qui mobilisent des connaissances et capacités du cycle 4 : acide/base et pH, formule chimique, atome/molécule/ion, tests d'identification d'espèces, énergie cinétique et énergie de position, conversion m/s ↔ km/h, lecture graphique, analyse fonctionnelle, mouvement de rotation, relation $Q = I \times t$, écriture binaire et algorithmique. Aucune question n'est infaisable ; aucune n'exige de calcul long.

**Limite de la source** : le sujet a été fourni en texte, sans les figures. Les deux graphiques du plongeon, le document 1 (schéma de la vigie et de son système), la formule du document 3, les images A et B du document 4 et le programme à compléter de l'annexe réponse 2 ne sont pas lisibles dans la source : pour ces questions, la méthode est donnée et la réponse déductible est indiquée, avec la limite signalée (détail dans la revue).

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
L'énergie cinétique vaut $E_c = \frac{1}{2} m v^2$. Au départ du plongeon, le plongeur est immobile : son énergie cinétique est nulle. Au cours de la chute, sa vitesse augmente sans cesse, donc son énergie cinétique aussi. **L'énergie cinétique du plongeur augmente au cours du temps, depuis zéro au départ jusqu'à sa valeur maximale au moment du contact avec l'eau**, et elle augmente d'autant plus vite que la vitesse grandit (la courbe $E_c(t)$ s'accentue).

### Q5b
#### Solution
En tombant, le plongeur descend : son altitude par rapport à l'eau diminue. La forme d'énergie convertie en énergie cinétique au cours du plongeon est **l'énergie de position (énergie potentielle de pesanteur)** : elle diminue pendant que l'énergie cinétique augmente.

### Q5c
#### Solution
La durée du plongeon se lit sur les graphiques : c'est l'abscisse de l'instant où la vitesse et l'énergie cinétique cessent d'augmenter, c'est-à-dire le moment du contact avec l'eau. La lecture graphique donne $t_i \approx 1{,}4$ s (valeur cohérente avec une chute de 10 m sans vitesse initiale, contrôle d'ordre de grandeur) :

$$t = \sqrt{\dfrac{2h}{g}} = \sqrt{\dfrac{2 \times 10}{9{,}81}} \approx 1{,}4\ \text{s}$$

$$\boxed{t_i \approx 1{,}4\ \text{s}}$$

(valeur de lecture graphique, les courbes n'étant pas lisibles dans la source texte.)

### Q5d
#### Solution
On lit sur le graphique $v(t)$ la vitesse au moment de l'impact, à l'instant $t = t_i$. La lecture graphique donne $v_i \approx 14$ m/s, valeur cohérente avec une chute libre de 10 m :

$$v = \sqrt{2\,g\,h} = \sqrt{2 \times 9{,}81 \times 10} \approx 14\ \text{m/s}$$

Conversion en km/h (1 m/s = 3,6 km/h) :

$$v_i \approx 14 \times 3{,}6 \approx 50\ \text{km/h}$$

Comparaison à la norme : $50\ \text{km/h} < 80\ \text{km/h}$.

$$\boxed{v_i \approx 50\ \text{km/h} < 80\ \text{km/h} : \text{la norme de sécurité est respectée}}$$

## Technologie — Surveillance des départs de feu depuis une vigie

### Q1
#### Solution
**Besoin** : le système automatisé répond au besoin de **surveiller la forêt depuis la vigie afin de détecter et de localiser des départs de feu à distance** (vue dégagée à 360°, détection à plus de 20 km), sans présence humaine permanente.

**Associations fonctions techniques ↔ solutions techniques** (six réponses attendues, d'après le document 1 et la liste des solutions de l'annexe réponse 1) :

| Fonction technique | Solution technique |
|---|---|
| Surveiller la forêt / détecter un départ de feu (zone couverte par l'appareil 1) | 2 — appareil photo 1 |
| Surveiller la forêt / détecter un départ de feu (seconde zone) | 5 — appareil photo 2 |
| Se protéger des intempéries (vent, pluie) | 1 — volets pliants |
| Protéger le système de la chaleur / maintenir une température convenable | 6 — ventilation |
| Se protéger du froid | 3 — isolation laine de bois |
| Alimenter le système en énergie | 4 — panneau photovoltaïque et batterie |

La solution 7 (structure métallique acier) relève de la construction de la vigie et ne répond pas à une fonction technique du système de surveillance : c'est l'intrus probable. Les libellés exacts des fonctions techniques figurent sur le document 1, non lisible dans la source texte ; les associations ci-dessus suivent les solutions listées par l'annexe.

### Q2
#### Solution
**Nature du mouvement** : l'appareil photo 1 ne se déplace pas d'un point à un autre, il tourne autour d'un axe vertical passant par son support, par pas de 10° entre deux prises de vue, jusqu'à 180°. Son mouvement est un **mouvement de rotation**.

**Temps écoulé entre deux prises de vue à la position 6 (60°)** : le document 2 précise qu'il s'écoule deux secondes entre deux prises de vue consécutives, et cela à chaque étape du cycle, de la prise de vue 1 à la prise de vue 18. Le temps écoulé entre les prises de vue 5 (50°) et 6 (60°) vaut donc :

$$\boxed{\Delta t = 2\ \text{s}}$$

### Q3
#### Solution
Le système en fonctionnement normal consomme, d'après le document 3 : deux appareils photo à 0,7 A chacun et deux moteurs à 0,5 A chacun (un moteur par appareil photo, d'après le schéma du document 1). L'intensité totale vaut :

$$I = 2 \times 0{,}7 + 2 \times 0{,}5$$

$$I = 2{,}4\ \text{A}$$

L'exigence est une autonomie de 12 heures sans apport solaire, soit $t = 12$ h $= 43\,200$ s. Avec la formule du document 3, $Q = I \times t$ :

$$Q = 2{,}4 \times 43\,200$$

$$\boxed{Q = 103\,680\ \text{C} \approx 1{,}0 \times 10^{5}\ \text{C}}$$

soit, exprimée en ampères-heure, $Q = 2{,}4 \times 12 = 28{,}8$ Ah. (La formule $Q = I \times t$ et le nombre de moteurs se lisent sur les documents 3 et 1, images non lisibles dans la source texte.)

### Q4
#### Solution
**Pixel P, cycle 1** : l'annexe réponse 2 donne son écriture binaire, de $b_8$ à $b_1$ : 1 1 0 0 0 1 1 0. Conversion en décimal avec les poids du tableau :

$$d_1 = 128 + 64 + 4 + 2$$

$$\boxed{d_1 = 198}$$

**Pixel P, cycle 2** : son écriture binaire se lit sur l'image B du document 4 (prise de vue 1 du cycle 2), qui n'est pas lisible dans la source texte. La conversion se fait avec les mêmes poids :

$$d_2 = 128\,b_8 + 64\,b_7 + 32\,b_6 + 16\,b_5 + 8\,b_4 + 4\,b_3 + 2\,b_2 + b_1$$

**Alerte** : d'après le document 4, une anomalie est détectée si la valeur décimale d'un pixel varie de plus de 50 entre deux prises de vue consécutives de la même zone. On compare donc $d_2$ à $d_1 = 198$ :

- si $|d_2 - 198| > 50$ : une anomalie est détectée et une **alerte est donnée** (oui), transmise au centre de supervision ;
- si $|d_2 - 198| \leq 50$ : aucune alerte (non).

Le calcul certain est la valeur du cycle 1 (198) et la règle de décision ; la conclusion oui/non dépend des bits du pixel P lus sur l'image B, absent de la source texte (limite signalée en revue).

### Q5
#### Solution
Le programme à compléter traduit le cycle de mouvement décrit par le document 2 : cinq éléments sont attendus, d'après ce cycle :

1. placer l'appareil photo 1 dans son **état initial**, à l'angle **0°** ;
2. **répéter 18 fois** les actions d'un pas (18 prises de vue par cycle) ;
3. **pivoter de 10°** avant chaque prise de vue ;
4. **attendre 2 secondes** entre deux prises de vue consécutives ;
5. après la prise de vue 18 (180° parcourus), **retourner à l'état initial** et démarrer un nouveau cycle.

Traduction en pseudocode :

```text
angle ← 0°                     # élément 1 : état initial, angle 0°
répéter 18 fois                # élément 2 : 18 prises de vue par cycle
    pivoter de 10°             # élément 3 : pas de 10°
    prendre une prise de vue
    attendre 2 secondes        # élément 4 : délai entre deux prises
fin répéter
retourner à l'état initial     # élément 5 : nouveau cycle
```

(Le support exact du programme et la nature des cinq cases à compléter figurent sur l'annexe réponse 2, image non lisible dans la source texte ; les valeurs 0°, 18, 10° et 2 s sont celles du document 2.)

## Bilan

- **Physique-chimie** : pH inférieur à 7 → irritations et équipements fragilisés ; indicateur coloré rouge (zone 8,4–14) → eau **basique** ; atomes C, H et O dans le rouge de phénol ; molécule $H_2$, atome $Fe$, ion $H^+$ ; tests caractéristiques des produits ($Fe^{2+}$ : précipité vert ; $H_2$ : détonation) → **P1 et P3** ; au plongeon, $E_c$ croît de 0 à sa valeur maximale, l'énergie de position se convertit en énergie cinétique, $t_i \approx 1{,}4$ s et $v_i \approx 14$ m/s $\approx 50$ km/h $< 80$ km/h : **norme respectée**.
- **Technologie** : besoin = détecter les départs de feu à distance ; associations fonctions/solutions (appareils photo 1 et 2, volets, ventilation, isolation, panneau photovoltaïque et batterie) ; mouvement de **rotation**, 2 s entre deux prises de vue ; capacité $Q = I \times t = 2{,}4 \times 43\,200 \approx 1{,}0 \times 10^{5}$ C (28,8 Ah) ; binaire 1 1 0 0 0 1 1 0 → 198, alerte si la valeur décimale varie de plus de 50 ; programme : 0°, répéter 18 fois, pivoter de 10°, attendre 2 s, retour à l'état initial.
- **Limites** : lectures graphiques du plongeon ($t_i$, $v_i$) déduites de la physique de la chute et cohérentes avec l'allure attendue des courbes ; documents images non lus (schéma de la vigie, formule $Q = I \times t$, images A et B, programme) → méthodes et valeurs déductibles données, limites détaillées dans la revue.
