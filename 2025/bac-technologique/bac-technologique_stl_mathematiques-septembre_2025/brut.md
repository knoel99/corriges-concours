# Bac technologique STL — Biochimie, Biologie et Biotechnologies (septembre 2025) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b3512a6056e40f802ae118994f7b0b1a8501bc1e#diff-e7feea4a014139b0942428b9ab21e5336b3f063de64a4b78bb83c202eba686ea) |

## Présentation du sujet

Épreuve d'enseignement de spécialité **Sciences et technologies de laboratoire, Biochimie, Biologie et Biotechnologies** (Bac technologique STL, session de septembre 2025, durée 3 h, calculatrice autorisée). Le thème, **l'aquaponie** — culture de fruits et légumes et élevage de poissons dans un circuit fermé —, sert de fil conducteur à trois mises au point que doit réaliser une entreprise commercialisant un kit prêt à l'emploi : la standardisation de l'installation, le choix des souches bactériennes et le contrôle de la qualité de l'eau.

Le sujet comporte deux parties et **17 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q16) : cycle de l'azote et ordre d'introduction des acteurs (Q1–Q3), oxydoréduction de la nitratation et évolution du pH (Q4–Q5), lecture d'intervalles de pH et choix des souches bactériennes (Q6–Q8), mise au point d'une PCR sur le gène *mcyB* : Tm des amorces et protocole (Q9–Q12), comparaison immunochromatographie / PCR pour la détection de la microcystine (Q13–Q15), synthèse sous forme d'organigramme (Q16) ;
- **Partie II — Question de synthèse** (Q17) : discussion de l'apport des biotechnologies à une agriculture répondant aux enjeux du développement durable, à partir du document 7.

Les compétences évaluées sont celles de la page de garde : analyser un document (C1), effectuer les calculs (C2), interpréter des données (C3), argumenter un choix technique (C4), élaborer une synthèse (C5), communiquer à l'écrit (C6).

## Partie I — Questionnement scientifique et technologique

### Q1
#### Solution

La mise en route doit respecter les dépendances du cycle de l'azote (document 1).

**Les bactéries d'abord.** Ce sont elles qui transforment les ions ammonium $\mathrm{NH_4^+}$ en nitrites $\mathrm{NO_2^-}$ (nitritation), puis les nitrites en nitrates $\mathrm{NO_3^-}$ (nitratation). Or une quantité importante de bactéries est nécessaire pour obtenir suffisamment de nitrates et faire fonctionner le dispositif : cette population doit s'installer et se multiplier avant toute chose.

**Les plantes ensuite.** Leur source d'azote est constituée par les nitrates produits par les bactéries. Une fois la nitrification établie, elles disposent de suffisamment de nitrates pour croître et leur absorption contribue à épurer l'eau.

**Les poissons enfin.** Leurs déjections produisent en continu des ions ammonium, et les ions ammonium comme les nitrites sont toxiques à des concentrations importantes. Les poissons ne peuvent être introduits que lorsque les bactéries, en nombre suffisant, éliminent ces espèces toxiques, et lorsque les plantes participent à l'épuration de l'eau.

**L'ordre bactéries → plantes → poissons** permet donc de fournir des nitrates aux plantes puis d'accueillir les poissons dans une eau où le biofiltre transforme déjà l'ammonium et les nitrites.

### Q2
#### Solution

Le sulfate d'ammonium $(\mathrm{NH_4})_2\mathrm{SO_4}$ apporte des ions ammonium, le substrat des bactéries de la nitritation.

Lors de la **mise en route**, les compartiments ne contiennent pas encore de poissons. L'apport d'ammonium par leurs déjections manque donc aux bactéries qui ont besoin de ce substrat pour se développer. L'ajout de sulfate d'ammonium pallie cette absence et lance la nitrification.

Une fois les **poissons introduits**, leurs déjections produisent en continu des ions ammonium : la source devient permanente et suffit à alimenter les bactéries. Un ajout supplémentaire risquerait d'entraîner un excès d'ammonium, toxique pour les poissons, et une acidification accrue de l'eau (voir Q5).

**Le sulfate d'ammonium n'est donc nécessaire qu'en phase de démarrage** : il substitue temporairement l'apport de l'éleveur à celui, naturel et continu, des poissons.

### Q3
#### Solution

Un système est **symbiotique** lorsque les acteurs associés vivent ensemble dans une relation mutuellement bénéfique. Ici, chacun des trois acteurs contribue au fonctionnement du système :

- **les bactéries** transforment l'ammonium, toxique à forte concentration, en nitrates, assimilables par les plantes : elles débarrassent l'eau d'une espèce toxique pour les poissons et nourrissent les plantes ;
- **les plantes** absorbent les nitrates : elles limitent ainsi leur accumulation et épurent l'eau rendue aux poissons ;
- **les poissons** produisent par leurs déjections l'ammonium qui alimente les bactéries en substrat.

Chaque acteur tire un bénéfice de ces échanges. **L'association bactéries–plantes–poissons est donc symbiotique.** L'eau circule en circuit fermé et l'azote des déjections est valorisé par les plantes.

### Q4
#### Solution

La **nitratation** est l'oxydation des nitrites en nitrates par les bactéries du genre *Nitrobacter*, en présence de dioxygène. Les couples redox mis en jeu sont $\mathrm{NO_3^-}/\mathrm{NO_2^-}$ et $\mathrm{O_2}/\mathrm{H_2O}$ (document 2).

**Demi-équation d'oxydation** (le nitrite perd des électrons, en milieu acide) :

$$\mathrm{NO_2^- + H_2O = NO_3^- + 2\,H^+ + 2\,e^-}$$

**Demi-équation de réduction** (le dioxygène gagne des électrons) :

$$\mathrm{O_2 + 4\,H^+ + 4\,e^- = 2\,H_2O}$$

**Équation bilan** : on multiplie l'oxydation par 2 pour égaliser les électrons, puis on additionne et l'on simplifie (les électrons, les protons et l'eau compensés disparaissent) :

$$\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$$

Les nitrites sont oxydés en nitrates par le dioxygène, qui est réduit en eau.

### Q5
#### Solution

Après l'ajout des souches bactériennes, la nitrification démarre : il faut raisonner sur les protons produits ou consommés par l'ensemble des deux étapes.

La **nitritation** produit des protons (document 2) :

$$\mathrm{NH_4^+ + \tfrac{3}{2}\,O_2 \rightarrow NO_2^- + 2\,H^+ + H_2O}$$

La **nitratation** (Q4) consomme des protons dans la réduction du dioxygène, mais en même quantité que l'oxydation des nitrites en produit : elle est neutre vis-à-vis des protons dans l'équation bilan $\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$.

On divise les coefficients du bilan de la Q4 par deux pour que l'ion nitrite produit à la première étape soit consommé à la seconde. On obtient par addition le bilan de la nitrification.

$$\mathrm{NH_4^+ + 2\,O_2 \rightarrow NO_3^- + 2\,H^+ + H_2O}$$

**Chaque ion ammonium oxydé libère deux protons : la concentration en ions $\mathrm{H^+}$ augmente, donc le pH diminue — l'eau du dispositif s'acidifie.** C'est un point de surveillance essentiel du kit, l'acidité favorisant en outre le développement des cyanobactéries (partie 3 du sujet).

### Q6
#### Solution

Le document 3 donne, pour chaque acteur, la biomasse atteinte en fonction du pH. La méthode de lecture est la suivante :

1. repérer sur l'axe des ordonnées la biomasse correspondant à **25 % de l'optimum** de chaque courbe ;
2. lire sur l'axe des pH les **deux bornes** où la courbe coupe ce niveau ;
3. l'intervalle utile est celui, continu, compris entre ces deux bornes.

Le document 3 donne les intervalles de pH suivants, avec des bornes lues approximativement sur le graphique.

- **Plantes** (trait plein) — $4{,}6 < \mathrm{pH} < 7{,}2$.
- **Poissons** (pointillés) — $6{,}5 < \mathrm{pH} < 9{,}1$.

Les bornes sont exclues car la croissance doit être **strictement supérieure à 25 %** de l'optimum.

### Q7
#### Solution

L'eau circule entre le bac à plantes et le bassin des poissons (document 1). Pour que les deux croissances dépassent simultanément 25 % de leur optimum, on prend l'**intersection** des intervalles de la Q6. La borne inférieure vient des poissons et la borne supérieure des plantes. On lit donc approximativement

$$\boxed{6{,}5 < \mathrm{pH} < 7{,}2}$$

C'est ce compromis, centré entre l'optimum des plantes (plus acide) et celui des poissons (plus basique), que le protocole de mise en route doit ensuite **contrôler et stabiliser** (voir Q16).

### Q8
#### Solution

Faire fonctionner le cycle de l'azote exige **deux souches complémentaires** : une souche de **nitritation** (substrat $\mathrm{NH_4^+}$, produit $\mathrm{NO_2^-}$) et une souche de **nitratation** (substrat $\mathrm{NO_2^-}$, produit $\mathrm{NO_3^-}$), selon le document 4.

À **pH 6,9**, dans l'intervalle commun de la Q7, on peut retenir les deux souches suivantes.

- ***Nitrosomonas stercoris*** assure la nitritation. Son pH optimal est de 6,9 et sa température optimale de 24 °C.
- ***Nitrobacter* sp. Nb-311A** assure la nitratation. Sa plage de pH optimale, de 6,6 à 10, inclut 6,9. Sa température optimale est de 20 °C.

Le nitrite produit par la première souche sert de substrat à la seconde. Les deux souches ont donc un **pH optimal commun**, mais leurs températures optimales diffèrent de 4 °C. Le document 4 ne donne pas leurs plages de tolérance thermique.

*Autre compromis possible* — Avec *Nitrosomonas stercoris*, *Nitrobacter hamburgensis* offre une température optimale plus proche (25 °C, soit 1 °C d'écart). Son optimum de pH, 7,2, se situe toutefois à la limite supérieure lue en Q7. Il faudrait alors retenir un pH légèrement inférieur pour rester au-dessus du seuil de croissance des plantes.

### Q9
#### Solution

La formule de Wallace s'applique à chaque amorce antisens (document 5) : $\mathrm{T_m = 2\,(n_A + n_T) + 4\,(n_G + n_C)}$.

**Amorce antisens A** — `5' CAA TGG GAG CAT AAC GAG 3'`, 18 nucléotides. On compte $n_A = 7$, $n_T = 2$, $n_G = 6$, $n_C = 3$ :

$$\mathrm{T_m(A) = 2 \times (7 + 2) + 4 \times (6 + 3)}$$

$$\boxed{\mathrm{T_m(A) = 18 + 36 = 54\ °C}}$$

**Amorce antisens B** — `5' GCA CAA TGG GAG CAT AAC GAG 3'`, 21 nucléotides (l'amorce A précédée de `GCA`). On compte $n_A = 8$, $n_T = 2$, $n_G = 7$, $n_C = 4$ :

$$\mathrm{T_m(B) = 2 \times (8 + 2) + 4 \times (7 + 4)}$$

$$\boxed{\mathrm{T_m(B) = 20 + 44 = 64\ °C}}$$

*Cohérence* : la formule appliquée à l'amorce sens fournit bien $\mathrm{T_m = 2 \times 12 + 4 \times 8 = 56}$ °C, valeur donnée par le document.

### Q10
#### Solution

Le couple d'amorces comprend l'amorce sens ($\mathrm{T_m = 56}$ °C) et **une** des deux amorces antisens. La condition imposée est : l'écart entre les Tm des deux amorces d'un même couple ne doit pas dépasser 2 °C.

- **Avec l'amorce A** : écart $= |56 - 54| = 2$ °C $\leq 2$ °C — **condition respectée**.
- **Avec l'amorce B** : écart $= |56 - 64| = 8$ °C $> 2$ °C — **condition non respectée**.

$$\boxed{\text{L'amorce antisens à utiliser est l'amorce A}}$$

### Q11
#### Solution

La vitesse d'élongation de la Taq polymérase est de 1 000 pb par minute, et l'amplicon visé mesure 297 pb. Le temps théorique d'élongation est donc :

$$t = \frac{297}{1000}\ \text{min}$$

$$\boxed{t = 0{,}297 \times 60\ \text{s} = 17{,}82\ \text{s} \approx 18\ \text{s}}$$

Les deux durées proposées dans le document 5, 30 s et 60 s, dépassent ce temps théorique.

### Q12
#### Solution

Le protocole doit satisfaire aux conditions d'hybridation du document 5, puis être le plus efficace industriellement.

**Température d'hybridation.** Le couple d'amorces retenu a pour Tm 56 °C (sens) et 54 °C (antisens A). La température d'hybridation doit être inférieure au Tm des amorces, avec un écart d'au plus 4 °C, soit ici :

$$52\ °C \leq T_{hyb} < 54\ °C$$

- Protocoles A et B : $T_{hyb} = 52$ °C — **valide** (4 °C sous le Tm de l'amorce sens, 2 °C sous celui de l'amorce A).
- Protocoles C et D : $T_{hyb} = 55$ °C — **invalide** : elle dépasse le Tm (54 °C) de l'amorce antisens A.

**Temps d'élongation.** Les deux durées dépassent les 18 s calculées en Q11. Le protocole B fait gagner 30 s par cycle par rapport au protocole A, soit $30 \times 30 = 900$ s, donc **15 min** pour les 30 cycles.

**Le protocole le plus adapté est le protocole B** (30 cycles, hybridation 52 °C, élongation 30 s).

Il réunit la validité des conditions d'hybridation et la durée d'amplification la plus courte : c'est le critère d'efficacité industrielle (débit d'analyses et coût).

### Q13
#### Solution

D'après le document 5, le fragment attendu mesure **297 pb**. Sur le gel du document 6, on le recherche au voisinage de la bande de 300 pb du marqueur de taille M.

**Puits 1 — témoin positif.** Avec l'ADN de cyanobactéries productrices de toxine, on observe une bande proche de 300 pb. Sa taille est compatible avec celle du fragment attendu de *mcyB*. L'amplification a fonctionné.

**Puits 2 — témoin négatif.** Avec l'ADN de cyanobactéries non productrices, aucune bande n'est visible à cette hauteur. On ne détecte donc pas de faux positif pour ce témoin.

**Les deux témoins donnent les résultats attendus et valident la lecture du gel** pour les échantillons étudiés.

### Q14
#### Solution

**Détection de la toxine par immunochromatographie** (tableau du document 6). La bande contrôle reste colorée à chaque date. Tous les tests sont donc valides. La bande test reste négative avant la contamination, à J+0, à J+7 et à J+14. Elle est positive pour la première fois à **J+21**. Aux dates précédentes, la toxine pouvait être absente ou présente sous le seuil de détection de 1 µg·L⁻¹.

**Détection du gène par PCR** (gel du document 6). À la hauteur de la bande du témoin positif, on ne voit aucune bande dans les puits 3 (avant contamination), 4 (J+0) et 5 (J+7). Une bande apparaît dans le puits 6 (J+14) et elle est plus intense dans le puits 7 (J+21).

**Le premier prélèvement positif pour le gène *mcyB* est donc celui de J+14, une semaine avant le premier prélèvement positif pour la microcystine.**

### Q15
#### Solution

D'après la Q14, la PCR révèle le gène *mcyB* à J+14 et l'immunochromatographie révèle la microcystine à J+21. **Dans cet essai, la PCR donne donc l'alerte sept jours plus tôt.**

**Intérêt de la PCR en complément** :

- La détection du gène signale un risque de production de toxine. Cette alerte précoce permet d'engager les actions correctrices prévues par le sujet avant que la bandelette ne devienne positive.
- La détection reste **indirecte**. La présence du gène ne prouve pas que la toxine est produite. L'immunochromatographie conserve donc son rôle de **détection directe** de la toxine dans l'eau.

En cas de contamination, le sujet prévoit **l'arrêt de la consommation des aliments du kit**. L'avance donnée par la PCR ne dispense pas de cette mesure.

### Q16
#### Solution

L'organigramme des étapes de mise en place et de suivi du kit, construit à partir de l'ensemble du sujet :

```text
MISE EN PLACE
  1. Remplissage des trois compartiments
     (eau de pluie + eau du robinet) + sulfate d'ammonium   [Q2]
                      ↓
  2. Introduction des bactéries dans le biofiltre           [Q8]
     Nitrosomonas stercoris (nitritation)
     et Nitrobacter sp. Nb-311A (nitratation)
                      ↓
  3. Stabilisation de la nitrification                      [Q1, Q5 à Q8]
     Contrôler le pH et la production de nitrates.
                      ↓
  4. Introduction des plantes quand les nitrates
     sont disponibles en quantité suffisante               [Q1]
                      ↓
  5. Introduction des poissons une fois l'ammonium
     et les nitrites à des concentrations non toxiques.
     Nourrir les poissons. Leurs déjections prennent
     le relais du sulfate d'ammonium.                       [Q1, Q2]
                      ↓
SUIVI DU FONCTIONNEMENT
  6. Vérifier le pH (entre 6,5 et 7,2 environ).
     Le corriger si nécessaire.                            [Q5 à Q7]
     Surveiller aussi la lumière et les phosphates.        [partie 3]
                      ↓
  7. PCR sur le gène mcyB                                   [Q13 à Q15]
     Une détection du gène donne l'alerte
     (à J+14 dans l'essai).
                      ↓
  8. Recherche directe de la toxine par bandelette         [Q14, Q15]
     Le seuil de détection est de 1 µg/L.
     Sans bande contrôle colorée, refaire le test.
                      ↓
  9. Alerte par PCR ou détection de la toxine ?            [partie 3]
     ├─ Oui → Arrêter la consommation des aliments,
     │        engager les actions correctrices et
     │        renouveler les contrôles à partir de 6.
     └─ Non → Poursuivre la surveillance à partir de 6.
```

**L'ordre des étapes 1 à 5 reprend l'ordre d'introduction des acteurs (Q1) ; les étapes 6 à 9 couvrent le contrôle de la qualité de l'eau étudié dans le sujet (pH, microcystine).**

## Partie II — Question de synthèse

### Q17
#### Solution

La question demande de **discuter** : il faut d'une part montrer en quoi les biotechnologies répondent aux enjeux des trois piliers du développement durable cités dans le sujet (planète, population, prospérité), d'autre part en examiner les limites et les risques, puis se prononcer.

**Un outil au service des trois piliers présentés dans le sujet.**

- **Planète** : les biotechnologies permettent de réduire l'usage de substances nocives, en particulier les insecticides, grâce à des variétés résistantes aux insectes ; elles produisent des variétés résistantes à la sécheresse, à l'engorgement des sols ou aux températures extrêmes, ce qui stabilise les rendements. L'entreprise BioTech (Costa Rica) illustre cette voie : ses produits à base de micro-organismes renforcent la capacité des végétaux à combattre les pathogènes et visent une réduction de l'utilisation d'engrais jusqu'à 50 %, en préservant la santé du sol.
- **Population** : elles contribuent à la sécurité alimentaire (rendements stabilisés d'une année sur l'autre) et à la qualité nutritionnelle, avec des aliments plus riches en protéines, vitamines et micronutriments.
- **Prospérité** : elles procurent des revenus plus élevés aux producteurs et des prix plus bas aux consommateurs, tout en créant une activité économique (BioTech, fondée en 2007, développe une offre commerciale de lutte biologique).

**Des limites qui en contrarient l'usage durable.**

- **Économiques et sociales** : les biotechnologies agricoles sont davantage adaptées aux grandes exploitations des pays développés ; les petits exploitants des pays en développement risquent de ne pas en tirer avantage, ce qui peut creuser les inégalités — à rebours des piliers « population » et « prospérité ». Certaines technologies imposent l'achat de nouvelles semences à chaque saison, ce qui freine leur adoption et peut rendre les agriculteurs dépendants des fournisseurs.
- **Sanitaires et environnementales** : le génie génétique peut favoriser l'apparition d'allergies, et l'introduction de variétés génétiquement modifiées dans les écosystèmes peut conduire à des déséquilibres entre espèces.
- **Culturelles** : le cas BioTech montre que l'un des principaux freins est humain — faire adopter des pratiques durables suppose de faire changer d'état d'esprit des agriculteurs habitués aux pesticides chimiques, un processus qui prend du temps.

**Mise en perspective avec le sujet.** L'aquaponie étudiée en partie I est précisément une agriculture durable de ce type : utilisation circulaire de l'eau et de l'azote, valorisation des déjections des poissons grâce aux bactéries du biofiltre, autonomie alimentaire possible pour une famille ou une petite restauration. Elle en partage aussi les limites : elle demande une mise en route technique (choix des souches, contrôle du pH, surveillance de la microcystine) et une expertise que tous les publics ne possèdent pas.

**Conclusion.** Les biotechnologies apportent des réponses réelles aux enjeux de la planète, de la population et de la prospérité, mais leur bénéfice n'est durable que si l'accès des petits exploitants, l'indépendance semencière et l'évaluation sanitaire et écologique des variétés sont maîtrisés.

## Bilan

- **Cycle de l'azote et mise en route (Q1–Q3)** : l'ordre d'introduction bactéries → plantes → poissons suit les dépendances du cycle (nitrates nécessaires aux plantes, ammonium et nitrites toxiques pour les poissons) ; le sulfate d'ammonium ne sert qu'au démarrage, avant que les déjections des poissons n'assurent l'apport ; l'association des trois acteurs est une symbiose, chaque acteur rendant un service aux autres.
- **Oxydoréduction et pH (Q4–Q5)** : la nitratation s'écrit par les couples $\mathrm{NO_3^-}/\mathrm{NO_2^-}$ et $\mathrm{O_2}/\mathrm{H_2O}$, d'où $\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$ ; la nitrification globale $\mathrm{NH_4^+ + 2\,O_2 \rightarrow NO_3^- + 2\,H^+ + H_2O}$ libère des protons, donc **fait baisser le pH**.
- **Paramètres de croissance et choix des souches (Q6–Q8)** — Au-dessus de 25 % de chaque optimum, l'intervalle commun s'étend approximativement de pH 6,5 à pH 7,2. Un pH de 6,9 convient à *Nitrosomonas stercoris* et à *Nitrobacter* sp. Nb-311A, dont les températures optimales diffèrent de 4 °C.
- **PCR (Q9–Q12)** : formule de Wallace ($\mathrm{T_m = 2(n_A+n_T) + 4(n_G+n_C)}$) → Tm de 54 °C (amorce A) et 64 °C (amorce B) ; le couple sens/antisens impose un écart de Tm $\leq$ 2 °C → amorce A ; temps d'élongation $= 297/1000$ min ≈ 18 s ; protocole B (hybridation 52 °C, dans la fenêtre $[52\,;54[$ °C, élongation 30 s) — le plus court des protocoles valides.
- **Détection de la microcystine (Q13–Q15)** — Les témoins du gel sont conformes aux attentes. Le gène est détecté pour la première fois à J+14 et la toxine à J+21. La PCR apporte une semaine d'alerte dans cet essai, la bandelette assure la détection directe de la toxine.
- **Synthèse (Q17)** : la discussion des biotechnologies s'organise par piliers du développement durable (apports) puis par familles de limites (économiques, sanitaires, environnementales, culturelles), avec conclusion nuancée.
