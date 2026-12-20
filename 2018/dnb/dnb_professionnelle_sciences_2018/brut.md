# DNB Professionnelle — Sciences 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/98144b18e0ba16af27fe76caf8701e5224f4ce06#diff-fd3f067d2ae0fffc7adf922eb7a94bfe0e8be35b5623faae6b8e9314863fec3b) |

## Présentation du sujet

L’épreuve dure **1 h** et vaut **50 points**, à raison de 30 minutes et 25 points par discipline. Les sept questions de physique-chimie portent sur l’identification d’un produit et l’alimentation électrique d’un atelier. Les quatre questions de technologie étudient un vélo à assistance électrique. Les documents réponses des pages 6 et 7 sont à rendre avec la copie.

## Physique-chimie

### Q1

#### Solution

J’utilise du **papier pH avec son nuancier**, une coupelle propre et sèche, un bécher et une pipette munie d’une poire.

1. Je verse un peu de solution dans le bécher et je pose une bandelette de papier pH dans la coupelle.
2. Avec la pipette, je prélève une goutte de solution dans le bécher et je la dépose sur la bandelette.
3. Après le délai indiqué sur la boîte, je compare la couleur obtenue aux couleurs du nuancier. Je relève **la valeur approchée du pH** associée à la teinte la plus proche.

### Q2

#### Solution

Au laboratoire, je porte **une blouse fermée, des lunettes de protection et des gants adaptés**. Je manipule de petites quantités pour limiter les projections. Je ne mélange pas les produits, je ne les goûte pas et je ne les sens pas directement. Je n’aspire jamais à la bouche. Après la manipulation, je dépose les déchets dans les récipients prévus, je retire mes gants et je me lave les mains.

### Q3

#### Solution

Le document 3 donne un pH de **6** pour la solution du flacon A. Cette valeur est inférieure à 7, le pH neutre sur l’échelle du document 2. **La solution A est donc légèrement acide.**

### Q4

#### Solution

En comparant les résultats du flacon A (document 3) aux tests du document 1, on identifie deux ions.

- Avec l’hydroxyde de sodium, le précipité bleu révèle les ions cuivre(II) $\mathrm{Cu}^{2+}$.
- Avec le chlorure de baryum, le précipité blanc révèle les ions sulfate $\mathrm{SO}_{4}^{2-}$.

Le nitrate d’argent ne forme aucun solide avec la solution A. Ce test ne révèle donc pas d’ions chlorure. Parmi les trois produits proposés, seule la bouillie bordelaise contient du sulfate de cuivre. **Le flacon A contient de la bouillie bordelaise.**

### Q5

#### Solution

Les puissances des deux radiateurs, du fer à souder et des trois lampes s’additionnent.

$$P = 2P_{\text{radiateur}} + P_{\text{fer}} + 3P_{\text{lampe}}$$

$$P = (2 \times 2\,000 + 130 + 3 \times 10)\,\mathrm{W}$$

$$\boxed{P = 4\,160\,\mathrm{W}}$$

### Q6

#### Solution

Sous une tension de 230 V, l’intensité totale se calcule avec la puissance obtenue à la question 5.

$$I = \frac{P}{U}$$

$$I = \frac{4\,160}{230}\,\mathrm{A}$$

$$I \approx 18{,}1\,\mathrm{A}$$

À l’ampère près, on obtient bien **environ 18 A**.

### Q7

#### Solution

**Oui.** L’intensité totale reste inférieure au calibre du disjoncteur.

$$18{,}1\,\mathrm{A} < 20\,\mathrm{A}$$

Les six appareils peuvent donc fonctionner ensemble sans provoquer de coupure pour surcharge dans les conditions du sujet.

## Technologie — Vélo à assistance électrique

### Q1

#### Solution

Sur la figure 1, la partie quadrillée des barres est la plus haute **en montée, vers 10 km/h**. L’assistance y est maximale. Elle est **nulle sur le plat à pleine vitesse, dès 25 km/h**.

Au démarrage, le cycliste doit mettre le vélo en mouvement. En montée, la pesanteur tend à faire redescendre le vélo, ce qui augmente l’effort à fournir. Le moteur utilise l’énergie électrique de la batterie pour compléter l’effort musculaire du cycliste. Le calculateur adapte cette aide au couple de pédalage et à la vitesse.

Jusqu’à environ 15 km/h, le graphique montre des contributions égales du cycliste et du moteur. De 15 à 25 km/h, l’assistance diminue progressivement. Dès 25 km/h, la directive européenne impose la coupure, pour que le VAE reste un vélo et non un cyclomoteur. Seule l’énergie musculaire assure alors la propulsion.

### Q2

#### Solution

**Document réponse n° 1 — Tableau A**

| Fonction | Composant associé et repère de la figure 2 |
|---|---|
| Renseigner le cycliste | **5** — Console de visualisation avec calculateur intégré |
| Transmettre de la puissance à la roue arrière | **6** — Chaîne de transmission |
| Mesurer la vitesse du vélo | **4** — Capteur de vitesse |
| Mesurer le couple de pédalage | **3** — Capteur de couple |
| Convertir l’énergie électrique en énergie mécanique | **2** — Moteur électrique |
| Stocker l’énergie | **1** — Batterie |

### Q3

#### Solution

**Document réponse n° 1 — Tableau B**

| Composant | Chaîne d’information | Chaîne d’énergie |
|---|:---:|:---:|
| Batterie | | X |
| Moteur électrique | | X |
| Capteur de couple | X | |
| Capteur de vitesse | X | |
| Console de visualisation et calculateur | X | |
| Chaîne de transmission | | X |

Les capteurs, le calculateur et la console assurent la mesure, le traitement et l’affichage des informations. La batterie stocke l’énergie, le moteur la convertit et la chaîne transmet la puissance du pédalier à la roue arrière.

### Q4

#### Solution

**Document réponse n° 2 — Figure 4**

| Cadre | Contenu à inscrire |
|---|---|
| A | **25** |
| B | **Mise en marche de l’assistance** |
| C | **Arrêt de l’assistance** |

Le signe de comparaison figure déjà dans le programme. À réception de la demande, le programme exécute B si la vitesse est strictement inférieure à 25 km/h. **À 25 km/h exactement et au-delà, il exécute C.**

## Bilan

Le flacon A contient de la **bouillie bordelaise**. Les appareils de l’atelier consomment ensemble **4 160 W** et demandent **environ 18 A** sous 230 V, ce que permet le disjoncteur de 20 A. Sur le vélo, l’assistance est maximale **en montée** et s’arrête **dès 25 km/h**. Le cycliste peut continuer à rouler au-delà de cette vitesse.
