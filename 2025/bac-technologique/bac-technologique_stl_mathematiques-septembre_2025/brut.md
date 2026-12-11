# Bac technologique STL — Mathématiques (septembre) 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité **Sciences et technologies de laboratoire, Biochimie, Biologie et Biotechnologies** (Bac technologique STL, session de septembre 2025, durée 3 h, calculatrice autorisée). Le thème, **l'aquaponie** — culture de fruits et légumes et élevage de poissons dans un circuit fermé —, sert de fil conducteur à trois mises au point que doit réaliser une entreprise commercialisant un kit prêt à l'emploi : la standardisation de l'installation, le choix des souches bactériennes et le contrôle de la qualité de l'eau.

Le sujet comporte deux parties et **17 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q16) : cycle de l'azote et ordre d'introduction des acteurs (Q1–Q3), oxydoréduction de la nitratation et évolution du pH (Q4–Q5), lecture d'intervalles de pH et choix des souches bactériennes (Q6–Q8), mise au point d'une PCR sur le gène *mcyB* : Tm des amorces et protocole (Q9–Q12), comparaison immunochromatographie / PCR pour la détection de la microcystine (Q13–Q15), synthèse sous forme d'organigramme (Q16) ;
- **Partie II — Question de synthèse** (Q17) : discussion de l'apport des biotechnologies à une agriculture répondant aux enjeux du développement durable, à partir du document 7.

Les compétences évaluées sont celles de la page de garde : analyser un document (C1), effectuer les calculs (C2), interpréter des données (C3), argumenter un choix technique (C4), élaborer une synthèse (C5), communiquer à l'écrit (C6).

**Limite de la source** : le sujet a été extrait en texte ; les documents 1 (schéma du cycle de l'azote), 3 (courbes de biomasse en fonction du pH) et 6 (bandelette et photographie du gel) sont des figures sans texte exploitable. Pour les questions qui s'y appuient, la méthode est donnée, la réponse déductible du texte est indiquée et la limite est signalée en marge.

## Partie I — Questionnement scientifique et technologique

### Q1
#### Solution

La mise en route doit respecter les dépendances du cycle de l'azote (document 1).

**Les bactéries d'abord.** Ce sont elles qui transforment les ions ammonium $\mathrm{NH_4^+}$ en nitrites $\mathrm{NO_2^-}$ (nitritation), puis les nitrites en nitrates $\mathrm{NO_3^-}$ (nitratation). Or une quantité importante de bactéries est nécessaire pour obtenir suffisamment de nitrates et faire fonctionner le dispositif : cette population doit s'installer et se multiplier avant toute chose.

**Les plantes ensuite.** Leur source d'azote est constituée par les nitrates produits par les bactéries. Elles ne peuvent croître qu'une fois la nitrification établie ; en retour, elles absorbent ces nitrates et épurent l'eau.

**Les poissons enfin.** Leurs déjections produisent en continu des ions ammonium, et les ions ammonium comme les nitrites sont toxiques à des concentrations importantes. Les poissons ne peuvent être introduits que lorsque les bactéries, en nombre suffisant, éliminent ces espèces toxiques, et lorsque les plantes participent à l'épuration de l'eau.

**L'ordre bactéries → plantes → poissons est donc celui des dépendances trophiques du cycle de l'azote** : chaque acteur ne peut être introduit que lorsque la ressource dont il dépend et la protection contre les espèces toxiques sont assurées par le précédent.

### Q2
#### Solution

Le sulfate d'ammonium $(\mathrm{NH_4})_2\mathrm{SO_4}$ apporte des ions ammonium, le substrat des bactéries de la nitritation.

Lors de la **mise en route**, les compartiments ne contiennent pas de poissons : il n'existe donc aucune source d'ammonium, alors que les bactéries doivent trouver leur substrat pour se développer en quantité suffisante. L'ajout de sulfate d'ammonium pallie cette absence et lance la nitrification.

Une fois les **poissons introduits**, leurs déjections produisent en continu des ions ammonium : la source devient permanente et suffit à alimenter les bactéries. Un ajout supplémentaire deviendrait au contraire néfaste — excès d'ammonium, toxique pour les poissons, et acidification accrue de l'eau (voir Q5).

**Le sulfate d'ammonium n'est donc nécessaire qu'en phase de démarrage** : il substitue temporairement l'apport de l'éleveur à celui, naturel et continu, des poissons.

### Q3
#### Solution

Un système est **symbiotique** lorsque les acteurs associés vivent ensemble dans une relation mutuellement bénéfique. Ici, chacun des trois acteurs fournit un service indispensable aux autres :

- **les bactéries** transforment l'ammonium, toxique, en nitrates, assimilables par les plantes : elles débarrassent l'eau d'une espèce toxique pour les poissons et nourrissent les plantes ;
- **les plantes** absorbent les nitrates : elles sont le puits d'azote qui empêche son accumulation et épurent l'eau rendue aux poissons ;
- **les poissons** produisent par leurs déjections l'ammonium qui alimente les bactéries en substrat.

Chaque acteur bénéficie de la présence des deux autres et rend un service en retour : **l'association bactéries–plantes–poissons réalise une symbiose**, dont le circuit fermé de l'eau et de l'azote est l'expression matérielle.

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

En additionnant les deux étapes, la nitrification globale s'écrit :

$$\mathrm{NH_4^+ + 2\,O_2 \rightarrow NO_3^- + 2\,H^+ + H_2O}$$

**Chaque ion ammonium oxydé libère deux protons : la concentration en ions $\mathrm{H^+}$ augmente, donc le pH diminue — l'eau du dispositif s'acidifie.** C'est un point de surveillance essentiel du kit, l'acidité favorisant en outre le développement des cyanobactéries (partie 3 du sujet).

### Q6
#### Solution

Le document 3 donne, pour chaque acteur, la biomasse atteinte en fonction du pH. La méthode de lecture est la suivante :

1. repérer sur l'axe des ordonnées la biomasse correspondant à **25 % de l'optimum** de chaque courbe ;
2. lire sur l'axe des pH les **deux bornes** où la courbe coupe ce niveau ;
3. l'intervalle utile est celui, continu, compris entre ces deux bornes.

**Limite signalée** : les courbes du document 3 sont une figure non exploitable dans la source texte ; les valeurs numériques des bornes doivent être lues sur le graphique original. On retient la méthode : *l'intervalle demandé pour les plantes est celui où leur courbe reste au-dessus de 25 % de leur optimum, et celui pour les poissons où leur propre courbe reste au-dessus de 25 % de leur optimum* — les deux intervalles sont distincts, la biomasse des plantes étant maximale pour un pH plus acide que celle des poissons, dont l'optimum se situe plutôt vers un pH neutre à légèrement basique.

### Q7
#### Solution

Le kit doit réunir **les deux acteurs simultanément** dans le même bassin : l'intervalle de pH optimal du système est l'**intersection** des deux intervalles déterminés en Q6.

$$\text{pH optimal du système} = [\text{plantes} \cap \text{poissons}]$$

Concrètement :

- si les deux intervalles se recouvrent, la zone de recouvrement est l'intervalle retenu, à maintenir par le réglage du dispositif ;
- s'ils ne se recouvraient pas, le kit serait impossible en l'état : il faudrait changer d'espèces.

C'est ce compromis, centré entre l'optimum des plantes (plus acide) et celui des poissons (plus basique), que le protocole de mise en route doit ensuite **contrôler et stabiliser** (voir Q16).

### Q8
#### Solution

Faire fonctionner le cycle de l'azote exige **deux souches complémentaires** : une souche de **nitritation** (substrat $\mathrm{NH_4^+}$, produit $\mathrm{NO_2^-}$) et une souche de **nitratation** (substrat $\mathrm{NO_2^-}$, produit $\mathrm{NO_3^-}$), selon le document 4. Leurs paramètres de croissance doivent être compatibles entre elles et avec l'intervalle de pH optimal du système (Q7) :

- les **pH optimaux** des deux souches doivent être voisins et inclus dans l'intervalle de pH retenu en Q7, sinon l'une des deux étapes ne fonctionne pas au pH imposé par les plantes et les poissons ;
- les **températures optimales** doivent être compatibles avec une même consigne de fonctionnement du kit.

**Choix cohérent** (pH voisins de 7,5–8) : ***Nitrosomonas europaea*** (pH optimal 7,4–8, température 26 °C, oxyde $\mathrm{NH_4^+}$ en $\mathrm{NO_2^-}$) et ***Nitrobacter winogradskyi*** (pH optimal 7,6, température 20 °C, oxyde $\mathrm{NO_2^-}$ en $\mathrm{NO_3^-}$). Les deux pH optimaux se recouvrent largement, et la plage de fonctionnement du kit peut être fixée autour de 20–26 °C pour satisfaire les deux souches.

*Variante acceptable* : *Nitrosomonas cryotolerans* (pH 7,8, 20 à 30 °C) en remplacement de *N. europaea* — sa plage de température encore plus large la rend tolérante aux variations du kit. En revanche, une association telle que *Nitrosomonas stercoris* (pH 6,9) avec *Nitrobacter agilis* (pH 8) est à écarter : des optima de pH trop éloignés empêchent les deux étapes de fonctionner dans le même bassin.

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
- **Avec l'amorce B** : écart $= |56 - 64| = 8$ °C $> 2$ °C — condition non respectée : lors de l'hybridation, l'amorce B (Tm élevée) ne s'apparierait pas efficacement à sa cible alors que l'amorce sens le ferait, ce qui compromet l'amplification.

$$\boxed{\text{L'amorce antisens à utiliser est l'amorce A}}$$

Sa longueur (18 nucléotides) est par ailleurs tout à fait suffisante pour la spécificité de l'hybridation.

### Q11
#### Solution

La vitesse d'élongation de la Taq polymérase est de 1 000 pb par minute, et l'amplicon visé mesure 297 pb. Le temps théorique d'élongation est donc :

$$t = \frac{297}{1000}\ \text{min}$$

$$\boxed{t \approx 0{,}297\ \text{min} \approx 17{,}8\ \text{s} \approx 18\ \text{s}}$$

Une phase d'élongation de 30 s suffit largement ; une phase de 60 s ne rapporte rien pour cet amplicon, elle allonge inutilement chaque cycle.

### Q12
#### Solution

Le protocole doit satisfaire aux conditions d'hybridation du document 5, puis être le plus efficace industriellement.

**Température d'hybridation.** Le couple d'amorces retenu a pour Tm 56 °C (sens) et 54 °C (antisens A). La température d'hybridation doit être inférieure au Tm des amorces, avec un écart d'au plus 4 °C, soit ici :

$$52\ °C \leq T_{hyb} < 54\ °C$$

- Protocoles A et B : $T_{hyb} = 52$ °C — **valide** (4 °C sous le Tm de l'amorce sens, 2 °C sous celui de l'amorce A).
- Protocoles C et D : $T_{hyb} = 55$ °C — **invalide** : elle dépasse le Tm (54 °C) de l'amorce antisens A, dont l'hybridation serait défaillante.

**Temps d'élongation.** Le temps théorique est d'environ 18 s (Q11) : 30 s suffisent, 60 s est un temps mort de 30 s par cycle, soit 30 cycles $\times$ 30 s $= 15$ min de perdues par PCR.

$$\boxed{\text{Le protocole le plus adapté est le protocole B (30 cycles, hybridation 52 °C, élongation 30 s)}}$$

Il réunit la validité des conditions d'hybridation et la durée d'amplification la plus courte : c'est le critère d'efficacité industrielle (débit d'analyses et coût).

### Q13
#### Solution

Le plan des dépôts (document 6) précise : puits 1, amplification à partir d'ADN de cyanobactéries **productrices** de toxine (gène *mcyB* présent) ; puits 2, amplification à partir d'ADN de cyanobactéries **non productrices** (gène absent).

**Puits 1** : on attend une **bande à 297 pb** — l'amplicon visé. Sa présence confirme que le couple d'amorces amplifie bien le fragment du gène *mcyB* : la réaction fonctionne.

**Puits 2** : on attend **l'absence de bande à 297 pb** — ces souches ne possèdent pas le gène cible. Son absence confirme la **spécificité** des amorces : elles n'amplifient pas d'ADN non porteur du gène.

**Limite signalée** : la photographie du gel est une image non exploitable dans la source texte ; l'analyse ci-dessus donne la lecture attendue, qui valide la méthode : amplification efficace (puits 1) **et** spécifique (puits 2). Si une bande de 297 pb apparaissait au puits 2, l'amplification serait non spécifique et la méthode à rejeter.

### Q14
#### Solution

**Détection de la toxine par immunochromatographie** (tableau du document 6). La bande contrôle reste colorée à chaque date : tous les tests sont valides. La bande test reste négative de l'avant-contamination jusqu'à J+14 et devient positive à **J+21** : **la toxine n'est détectable directement qu'à partir de J+21**, c'est-à-dire une fois accumulée au-dessus du seuil de détection de 1 µg·L⁻¹.

**Détection du gène par PCR** (puits 3 à 7). Le puits 3 (eau avant contamination) est négatif : absence de signal, conforme à l'absence de cyanobactéries productrices. Les puits 4 à 7 (échantillons prélevés à J+0, J+7, J+14 et J+21) présentent la bande à 297 pb dès les premiers prélèvements après contamination : **le gène *mcyB* est détectable dès J+0/J+7, soit environ deux à trois semaines avant la toxine elle-même**.

**Limite signalée** : le gel est une image non exploitable dans la source texte ; la lecture attendue des puits 4 à 7 est celle de la détection précoce, cohérente avec la logique du dispositif expérimental (contamination volontaire, prélèvements échelonnés) et avec la question suivante.

### Q15
#### Solution

La comparaison des deux cinétiques (Q14) montre un **décalage de détection d'environ deux à trois semaines** : la PCR révèle le gène dès l'introduction des cyanobactéries productrices, alors que l'immunochromatographie ne révèle la toxine qu'à J+21, lorsque sa concentration dépasse 1 µg·L⁻¹.

**Intérêt de la PCR en complément** :

- elle détecte la **présence des organismes producteurs** (leur gène) avant que la toxine n'ait eu le temps de s'accumuler : l'alerte est **précoce**, au moment où les actions correctrices (traitement de l'eau, limitation de la lumière) sont les plus simples et les moins coûteuses ;
- elle permet d'**éviter l'arrêt de la consommation** des aliments du kit : sans PCR, la toxine ne serait constatée qu'une fois présente, après trois semaines d'une eau potentiellement consommée ;
- elle reste **indirecte** (un gène détecté ne prouve pas une toxine sécrétée) : l'immunochromatographie conserve son rôle de **confirmation directe** de la toxine.

$$\boxed{\text{La PCR apporte l'alerte précoce que la détection directe de la toxine ne peut pas donner}}$$

### Q16
#### Solution

L'organigramme des étapes de mise en place et de suivi du kit, construit à partir de l'ensemble du sujet :

```text
MISE EN PLACE
  1. Remplissage des trois compartiments
     (eau de pluie + eau du robinet) + sulfate d'ammonium   [Q2]
                      │
  2. Introduction des bactéries
     Nitrosomonas (nitritation) + Nitrobacter (nitratation) [Q8]
                      │
  3. Stabilisation : la nitrification produit les nitrates
     et acidifie l'eau -> contrôle du pH                    [Q5, Q6, Q7]
                      │
  4. Introduction des plantes
     (elles absorbent les nitrates)                         [Q1]
                      │
  5. Introduction des poissons
     (leurs déjections alimentent le cycle en ammonium)     [Q1, Q2]
                      │
SUIVI DU FONCTIONNEMENT (en continu)
  6. Contrôle du pH dans l'intervale optimal
     plantes ∩ poissons -> correction si besoin             [Q5, Q7]
                      │
  7. Détection précoce des cyanobactéries toxiques
     PCR sur le gène mcyB (alerte à J+0)                    [Q12 à Q15]
                      │
  8. Confirmation de la toxine par bandelette
     immunochromatographique (seuil 1 µg/L)                 [Q14, Q15]
                      │
  9. Si alerte : actions correctrices
     (limiter la lumière, traiter l'eau, arrêter la
     consommation des aliments) puis nouveau contrôle       [partie 3]
```

**L'ordre des étapes 1 à 5 reprend l'ordre d'introduction des acteurs (Q1) ; les étapes 6 à 9 couvrent le contrôle de la qualité de l'eau que le sujet a développé (pH, microcystine).**

## Partie II — Question de synthèse

### Q17
#### Solution

La question demande de **discuter** : il faut d'une part montrer en quoi les biotechnologies répondent aux enjeux des piliers du développement durable (planète, population, prospérité), d'autre part en examiner les limites et les risques, puis se prononcer.

**Un outil au service des trois piliers du développement durable.**

- **Planète** : les biotechnologies permettent de réduire l'usage de substances nocives, en particulier les insecticides, grâce à des variétés résistantes aux insectes ; elles produisent des variétés résistantes à la sécheresse, à l'engorgement des sols ou aux températures extrêmes, ce qui stabilise les rendements. L'entreprise BioTech (Costa Rica) illustre cette voie : ses produits à base de micro-organismes renforcent la capacité des végétaux à combattre les pathogènes et visent une réduction de l'utilisation d'engrais jusqu'à 50 %, en préservant la santé du sol.
- **Population** : elles contribuent à la sécurité alimentaire (rendements stabilisés d'une année sur l'autre) et à la qualité nutritionnelle, avec des aliments plus riches en protéines, vitamines et micronutriments.
- **Prospérité** : elles procurent des revenus plus élevés aux producteurs et des prix plus bas aux consommateurs, tout en créant une activité économique (BioTech, fondée en 2007, développe une offre commerciale de lutte biologique).

**Des limites qui en contrarient l'usage durable.**

- **Économiques et sociales** : les biotechnologies agricoles sont davantage adaptées aux grandes exploitations des pays développés ; les petits exploitants des pays en développement risquent de ne pas en tirer avantage, ce qui creuse les inégalités — à rebours des piliers « population » et « prospérité ». Certaines technologies imposent l'achat de nouvelles semences à chaque saison, ce qui freine leur adoption et dépend les agriculteurs vis-à-vis des fournisseurs.
- **Sanitaires et environnementaux** : le génie génétique peut favoriser l'apparition d'allergies, et l'introduction de variétés génétiquement modifiées dans les écosystèmes peut conduire à des déséquilibres entre espèces.
- **Culturelles** : le cas BioTech montre que le frein principal est humain — faire adopter des pratiques durables suppose de faire changer d'état d'esprit des agriculteurs habitués aux pesticides chimiques, un processus qui prend du temps.

**Mise en perspective avec le sujet.** L'aquaponie étudiée en partie I est précisément une agriculture durable de ce type : utilisation circulaire de l'eau et de l'azote, recours à des micro-organismes utiles plutôt qu'à des intrants chimiques, autonomie alimentaire possible pour une famille ou une petite restauration. Elle en partage aussi les limites : elle demande une mise en route technique (choix des souches, contrôle du pH, surveillance de la microcystine) et une expertise que tous les publics ne possèdent pas.

**Conclusion.** Les biotechnologies apportent des réponses réelles aux enjeux de la planète, de la population et de la prospérité, mais leur bénéfice n'est durable que si l'accès des petits exploitants, l'indépendance semencière et l'évaluation sanitaire et écologique des variétés sont maîtrisés. L'agenda 2030 ne fait pas des biotechnologies une condition suffisante du développement durable : elles en sont un levier, à encadrer.

## Bilan

- **Cycle de l'azote et mise en route (Q1–Q3)** : l'ordre d'introduction bactéries → plantes → poissons suit les dépendances du cycle (nitrates nécessaires aux plantes, ammonium et nitrites toxiques pour les poissons) ; le sulfate d'ammonium ne sert qu'au démarrage, avant que les déjections des poissons n'assurent l'apport ; l'association des trois acteurs est une symbiose, chaque acteur rendant un service aux autres.
- **Oxydoréduction et pH (Q4–Q5)** : la nitratation s'écrit par les couples $\mathrm{NO_3^-}/\mathrm{NO_2^-}$ et $\mathrm{O_2}/\mathrm{H_2O}$, d'où $\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$ ; la nitrification globale $\mathrm{NH_4^+ + 2\,O_2 \rightarrow NO_3^- + 2\,H^+ + H_2O}$ libère des protons, donc **fait baisser le pH**.
- **Paramètres de croissance et choix des souches (Q6–Q8)** : intervalles lus à 25 % de l'optimum, intervalle du système = intersection des deux ; les deux souches (une *Nitrosomonas* de nitritation, un *Nitrobacter* de nitratation) doivent avoir des pH et températures optimaux compatibles, ex. *N. europaea* + *N. winogradskyi*.
- **PCR (Q9–Q12)** : formule de Wallace ($\mathrm{T_m = 2(n_A+n_T) + 4(n_G+n_C)}$) → Tm de 54 °C (amorce A) et 64 °C (amorce B) ; le couple sens/antisens impose un écart de Tm $\leq$ 2 °C → amorce A ; temps d'élongation $= 297/1000$ min ≈ 18 s ; protocole B (hybridation 52 °C, dans la fenêtre $[52\,;54[$ °C, élongation 30 s) — le plus court des protocoles valides.
- **Détection de la microcystine (Q13–Q15)** : validation de la PCR par les puits 1 (bande à 297 pb) et 2 (absence de bande) ; la toxine n'est détectée par bandelette qu'à J+21 alors que le gène est détecté dès J+0/J+7 : la PCR apporte l'alerte précoce, la bandelette la confirmation directe.
- **Synthèse (Q17)** : la discussion des biotechnologies s'organise par piliers du développement durable (apports) puis par familles de limites (économiques, sanitaires, environnementales, culturelles), avec conclusion nuancée.
- **Limites de la source** : les documents 1, 3 et 6 sont des figures non exploitables dans la source texte — Q6, Q7 (lecture des courbes de pH), Q13 et Q14 (lecture du gel) sont traités par la méthode et la lecture attendue ; les valeurs graphiques exactes sont à confronter au sujet original.
