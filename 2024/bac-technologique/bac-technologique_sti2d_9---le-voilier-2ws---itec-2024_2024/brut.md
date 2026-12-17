# Bac technologique STI2D — 9 - Le voilier 2WS - ITEC 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9943ea6b2a0efaeebddb4bdc5096ef31c7eec7f0#diff-c3105efc94aeda74c628e4fa3bef7df16a0591d5f508d48ac660652bbd023292) |

## Présentation du sujet

Cet oral de contrôle de STI2D, enseignement spécifique ITEC, étudie le cargo-voile 2WS conçu pour le fret fluvial et côtier. L'épreuve comporte une heure de préparation et vingt minutes d'oral, dont dix minutes pour exposer les conclusions.

Les questions 1 à 5 portent sur les trois piliers du développement durable, les brevets de l'entreprise, les chaînes d'information et de puissance et le dimensionnement de la propulsion mécanique. Les questions 6 à 10 portent sur le choix d'une pompe, la flottabilité et la comparaison de solutions de lestage. Les lectures de schémas, de courbes et de tableaux se réfèrent au PDF du sujet.

## Partie relative aux enseignements communs

### Q1

#### Solution

- **Pilier environnemental.** Le vent fournit une partie de l'énergie de propulsion et réduit ainsi le recours au carburant en navigation. La desserte des côtes et la remontée du Rhône permettent de transférer vers la voie d'eau des trajets de conteneurs effectués par la route.
- **Pilier économique.** Le scénario d'exploitation à 11 nœuds au lieu de 15 et le recours à la voile réduisent la consommation de carburant et les coûts associés. L'utilisation de ports et de canaux existants limite les aménagements nécessaires.
- **Pilier social.** Le développement de la construction navale et des activités portuaires peut créer des emplois. La desserte fluviale des villes allège le trafic routier et l'usage du bateau comme entrepôt répond en partie au manque de place en zone urbaine.

### Q2

#### Solution

**Strongall®** est un procédé de construction d'une coque en V autoporteuse à partir de tôles épaisses en alliage d'aluminium. Selon le DTR1, elle est environ 30 % plus légère qu'une coque en acier à résistance comparable. L'allègement réduit la masse à déplacer. La meilleure résistance à la corrosion et le risque réduit de fatigue favorisent la durée de service. Les parties émergées et le pont peuvent se passer de peinture de protection et la réduction des renforts transversaux libère de l'espace de chargement.

**TurboKeels®** transfère un lest de plomb d'une quille-réservoir à l'autre dans un circuit fermé actionné par une pompe. Le déplacement latéral du centre de gravité accroît le couple de redressement lorsqu'on transfère le lest au vent. La gîte est ainsi mieux maîtrisée et la voile peut être exploitée plus efficacement. Le faible tirant d'eau par rapport à une quille pendulaire équivalente facilite l'accès aux zones fluviales et côtières peu profondes. Le DTR1 indique aussi des avantages de fiabilité et de coût.

### Q3

#### Solution

Le DTR2 attribue la fonction **ACQUÉRIR aux capteurs de profondeur, de position et de vitesse**. Le moteur de propulsion est actionné par une **commande manuelle** envoyée par l'opérateur à l'interface de puissance.

### Q4

#### Solution

- **Propulsion mécanique.** Réservoir de biocarburant → groupe électrogène → interface de puissance → moteur → hélice. Le moteur entraîne l'hélice, dont la poussée déplace le bateau.
- **Propulsion vélique.** Vent → voile → coque → déplacement du bateau. La voile capte l'énergie du vent et transmet l'effort de propulsion à la coque.

### Q5

#### Solution

Dans le DTR3, l'abscisse $v=2{,}5\ \mathrm{m\cdot s^{-1}}$ donne une traînée **$T\approx500\ \mathrm N$**. En déplacement rectiligne à vitesse établie, la poussée horizontale de l'hélice $F_h$ équilibre cette traînée.

$$
F_h = T
$$

Sur la courbe de poussée du DTR4, à lire sur l'axe vertical de gauche, cet effort est atteint vers **$N_{\min}\approx680\ \mathrm{tr\cdot min^{-1}}$**. À la même abscisse, la courbe du couple résistant, à lire sur l'axe de droite, donne **$C\approx35\ \mathrm{N\cdot m}$**.

La puissance mécanique à fournir sur l'arbre vaut le produit du couple par la vitesse angulaire.

$$
P_\mathrm{arbre} = C\,\frac{2\pi N_{\min}}{60}
$$

$$
P_\mathrm{arbre} \approx 35\times\frac{2\pi\times680}{60}\ \mathrm W
$$

$$
\boxed{P_\mathrm{arbre} \approx 2{,}5\ \mathrm{kW}}
$$

Si toute la puissance mécanique du moteur est transmise à l'hélice, **le besoin estimé en eau calme est au voisinage des 2,5 kW disponibles**. La précision des courbes ne permet pas de garantir que le moteur suffit à cette vitesse.

## Partie relative à l'enseignement spécifique

### Q6

#### Solution

Le DTR5 prescrit un débit de $230\ \mathrm{L\cdot min^{-1}}$. Pour le convertir, on multiplie par 60 pour passer à l'heure et on divise par 1 000 pour passer au mètre cube.

$$
q_\mathrm{requis} = \frac{230\times60}{1\,000}\ \mathrm{m^3\cdot h^{-1}}
$$

$$
\boxed{q_\mathrm{requis} = 13{,}8\ \mathrm{m^3\cdot h^{-1}}}
$$

Dans le DTR6, la **CMH 43.220.3** est une pompe triphasée $3\times400\ \mathrm V$ dont le débit maximal de $22\ \mathrm{m^3\cdot h^{-1}}$ dépasse le débit demandé. La validation en service suppose de vérifier la tension disponible et le débit au point de fonctionnement avec l'huile et les pertes de charge du circuit.

### Q7

#### Solution

Le DTR5 donne une masse à vide de 150 tonnes et une charge de 350 tonnes. On additionne ces deux masses et on convertit le total à raison de 1 000 kg par tonne.

$$
m_b = m_\mathrm{vide} + m_\mathrm{charge}
$$

$$
\boxed{m_b = 500\,000\ \mathrm{kg}}
$$

Le bateau flotte à l'équilibre lorsque son poids est égal à la poussée d'Archimède. La masse d'eau déplacée vaut donc **$m_e=m_b$**, soit 500 000 kg. Avec la masse volumique de l'eau donnée, $1\,000\ \mathrm{kg\cdot m^{-3}}$, le volume d'eau déplacée s'obtient par division.

$$
v_e = \frac{m_e}{\rho}
$$

$$
\boxed{v_e = 500\ \mathrm{m^3}}
$$

Le volume immergé de la coque est égal à ce volume déplacé dans le modèle du sujet.

### Q8

#### Solution

Le DTR7 assimile la partie immergée à un prisme de longueur $L=50\ \mathrm m$ et de section triangulaire de base $b=12\ \mathrm m$ et de hauteur $h$. On prend $v_i=500\ \mathrm{m^3}$ comme imposé.

$$
v_i = L\,\frac{b h}{2}
$$

$$
h = \frac{2v_i}{L b}
$$

$$
h = \frac{2\times500}{50\times12}\ \mathrm m
$$

$$
\boxed{h \approx 1{,}67\ \mathrm m}
$$

La hauteur de coque de $2{,}50\ \mathrm m$ laisse environ $0{,}83\ \mathrm m$ de franc-bord à la coupe centrale. **La coque flotte dans les conditions du modèle.** La ligne de flottaison est aussi sous la limite de $1{,}80\ \mathrm m$ du DTR5. La hauteur $h$ est mesurée depuis le fond de la coque sur cette coupe.

### Q9

#### Solution

Le DTR8 compare des voiliers de même longueur, largeur et chargement. Les configurations TurboKeels® repérées 15° et 23° atteignent respectivement **$99\,000\ \mathrm{N\cdot m}$** et **$108\,400\ \mathrm{N\cdot m}$**. Le meilleur des autres systèmes, la quille pendulaire avec deux dérives sabres, atteint $93\,100\ \mathrm{N\cdot m}$. Les deux variantes TurboKeels® offrent donc un couple de redressement supérieur, ce qui aide à contenir la gîte sous l'action du vent.

Le DTR2 indique un tirant d'eau de $1{,}80\ \mathrm m$ pour le système TurboKeels® illustré, contre $3{,}40\ \mathrm m$ pour la quille pendulaire équivalente. **Le choix associe un meilleur redressement dans les simulations et un tirant d'eau réduit dans le comparatif du DTR2**, deux atouts pour une exploitation à la voile sur les fleuves et près des côtes.

### Q10

#### Solution

Le 2WS réunit une **coque en aluminium Strongall®** légère, résistante à la corrosion et libérant du volume de chargement, et un **lest mobile TurboKeels®** qui améliore le redressement tout en facilitant l'accès aux zones de faible profondeur. Avec les 350 tonnes de charge considérées, la hauteur de flottaison du modèle reste sous le seuil prévu. La propulsion mécanique permet les manœuvres portuaires et le secours, avec une puissance nominale au voisinage du besoin à $2{,}5\ \mathrm{m\cdot s^{-1}}$ en eau calme.

La **propulsion principale par le vent** et l'usage de voies d'eau existantes peuvent réduire la consommation de carburant et une partie des trajets routiers. Le biocarburant alimente le groupe de propulsion d'appoint. Ces choix rendent le projet pertinent pour le fret fluvial et côtier. Le gain environnemental global dépend des conditions réelles d'exploitation, de la construction et de la fin de vie.

## Bilan

Le dimensionnement met en regard la puissance requise sur l'arbre et les 2,5 kW du moteur, le débit minimal et les caractéristiques du catalogue, puis le déplacement d'eau et la géométrie de coque. Dans les modèles du sujet, le besoin de propulsion arrive au seuil de la puissance moteur, la hauteur de flottaison respecte l'exigence et TurboKeels® présente les meilleurs couples de redressement simulés.
