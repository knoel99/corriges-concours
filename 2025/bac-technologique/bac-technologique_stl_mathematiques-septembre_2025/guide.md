# Bac technologique STL — Mathématiques (septembre) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité **Sciences et technologies de laboratoire, Biochimie, Biologie et Biotechnologies** (Bac technologique STL, session de septembre 2025, durée 3 h, calculatrice autorisée). Le thème, **l'aquaponie** — culture de fruits et légumes et élevage de poissons dans un circuit fermé —, sert de fil conducteur à trois mises au point que doit réaliser une entreprise commercialisant un kit prêt à l'emploi : la standardisation de l'installation, le choix des souches bactériennes et le contrôle de la qualité de l'eau.

**Découpage et notions mobilisées** — deux parties, **17 questions** :

- **Partie I — Questionnement scientifique et technologique (Q1–Q16)** : cycle de l'azote et ordre d'introduction des acteurs (Q1–Q3, compétence C1/C3 : exploiter un document), oxydoréduction de la nitratation et évolution du pH (Q4–Q5, C2/C3 : couples redox, demi-équations, protons), lecture d'intervalles de pH et choix des souches bactériennes (Q6–Q8, C3/C4 : interpréter des courbes puis argumenter un choix technique), mise au point d'une PCR sur le gène *mcyB* — Tm des amorces par la formule de Wallace, choix du couple d'amorces et du protocole (Q9–Q12, C2/C4 : calculs et argumentation), comparaison immunochromatographie / PCR pour la détection de la microcystine (Q13–Q15, C3/C4 : analyser des résultats), synthèse sous forme d'organigramme (Q16, C5) ;
- **Partie II — Question de synthèse (Q17)** : discussion de l'apport des biotechnologies à une agriculture répondant aux enjeux du développement durable, à partir du document 7 (C5/C6).

**Difficulté et gestion du temps** : 3 h pour 17 questions, dont une synthèse de 30 minutes indicative — environ 8 à 9 minutes par question en moyenne. Les questions de calcul (Q9, Q11) et de lecture directe des tableaux (Q8, Q12) rapportent vite des points : les traiter sans y traîner. Les questions d'argumentation (Q1, Q3, Q10, Q12, Q15, Q17) exigent des phrases construites, appuyées explicitement sur les documents : recopier l'énoncé ne rapporte rien, mais un argument sans référence au document non plus.

**Questions abordables à ne pas manquer** : Q1–Q2 (restitution du document 1), Q4 (demi-équations guidées par les couples donnés), Q9 et Q11 (applications numériques directes), Q10 (une seule condition à vérifier), Q14 (tableau à lire).

**Limite de la source** : le sujet a été extrait en texte ; les documents 1 (schéma du cycle de l'azote), 3 (courbes de biomasse en fonction du pH) et 6 (bandelette et photographie du gel) sont des figures sans texte exploitable. Pour les questions qui s'y appuient, la méthode est donnée, la réponse déductible du texte est indiquée et la limite est signalée en marge.

## Partie I — Questionnement scientifique et technologique

Cette partie enchaîne trois démarches de mise au point du kit : installer le système (Q1–Q5), choisir les organismes (Q6–Q8), contrôler la qualité de l'eau (Q9–Q15), puis la résumer en un organigramme (Q16). **Rappels de cours** : la nitrification est l'oxydation biologique de l'ammonium en nitrates, en deux étapes — la nitritation ($\mathrm{NH_4^+ \rightarrow NO_2^-}$, bactéries du genre *Nitrosomonas*) et la nitratation ($\mathrm{NO_2^- \rightarrow NO_3^-}$, genre *Nitrobacter*) ; une demi-équation redox équilibre les atomes (en milieu acide, avec $\mathrm{H_2O}$ et $\mathrm{H^+}$) puis les charges (avec les électrons) ; le pH mesure la concentration en protons — en produire fait baisser le pH, en consommer le fait monter ; en PCR, l'hybridation des amorces se fait quelques degrés sous leur température de fusion $\mathrm{T_m}$, et l'élongation progresse à une vitesse connue de la polymérase.

### Q1
> [!INDICATION]
> Relier chaque acteur à ce dont il a besoin pour vivre, et à ce qu'il fournit aux autres, à partir du document 1 et de ses données.

> [!INDICATION]
> Pourquoi les poissons doivent-ils venir en dernier ? Chercher, dans les données du document, quelle espèce chimique leur est toxique et qui l'élimine.

#### Solution

La mise en route doit respecter les dépendances du cycle de l'azote (document 1).

**Les bactéries d'abord.** Ce sont elles qui transforment les ions ammonium $\mathrm{NH_4^+}$ en nitrites $\mathrm{NO_2^-}$ (nitritation), puis les nitrites en nitrates $\mathrm{NO_3^-}$ (nitratation). Or une quantité importante de bactéries est nécessaire pour obtenir suffisamment de nitrates et faire fonctionner le dispositif : cette population doit s'installer et se multiplier avant toute chose.

**Les plantes ensuite.** Leur source d'azote est constituée par les nitrates produits par les bactéries. Elles ne peuvent croître qu'une fois la nitrification établie ; en retour, elles absorbent ces nitrates et épurent l'eau.

**Les poissons enfin.** Leurs déjections produisent en continu des ions ammonium, et les ions ammonium comme les nitrites sont toxiques à des concentrations importantes. Les poissons ne peuvent être introduits que lorsque les bactéries, en nombre suffisant, éliminent ces espèces toxiques, et lorsque les plantes participent à l'épuration de l'eau.

**L'ordre bactéries → plantes → poissons est donc celui des dépendances trophiques du cycle de l'azote** : chaque acteur ne peut être introduit que lorsque la ressource dont il dépend et la protection contre les espèces toxiques sont assurées par le précédent.

> [!METHODE]
> Une question « expliquer pourquoi cet ordre » se traite en montrant, pour chaque étape, la dépendance qui la précède : ressource nécessaire, espèce toxique à éliminer. Les données de l'énoncé (en tête du document 1) contiennent les mots-clés de la justification : « quantité importante de bactéries », « nitrates », « ammonium et nitrites toxiques ».

### Q2
> [!INDICATION]
> Se demander qui produit l'ammonium en temps normal, et ce qui remplace ce producteur pendant la mise en route.

> [!INDICATION]
> Justifier ensuite pourquoi on ne continue pas l'ajout une fois les poissons installés : que devient l'ammonium excédentaire ?

#### Solution

Le sulfate d'ammonium $(\mathrm{NH_4})_2\mathrm{SO_4}$ apporte des ions ammonium, le substrat des bactéries de la nitritation.

Lors de la **mise en route**, les compartiments ne contiennent pas de poissons : il n'existe donc aucune source d'ammonium, alors que les bactéries doivent trouver leur substrat pour se développer en quantité suffisante. L'ajout de sulfate d'ammonium pallie cette absence et lance la nitrification.

Une fois les **poissons introduits**, leurs déjections produisent en continu des ions ammonium : la source devient permanente et suffit à alimenter les bactéries. Un ajout supplémentaire deviendrait au contraire néfaste — excès d'ammonium, toxique pour les poissons, et acidification accrue de l'eau (voir Q5).

**Le sulfate d'ammonium n'est donc nécessaire qu'en phase de démarrage** : il substitue temporairement l'apport de l'éleveur à celui, naturel et continu, des poissons.

> [!PIEGE]
> Ne pas répondre « parce que c'est un engrais » : l'argument attendu est chronologique — le substrat est absent au départ, puis fourni en continu par les poissons. L'excès d'ammonium toxique est l'argument qui ferme la boucle.

### Q3
> [!INDICATION]
> Rappeler ce que veut dire « symbiotique » (association mutuellement bénéfique), puis vérifier que chacun des trois acteurs rend un service aux deux autres.

#### Solution

Un système est **symbiotique** lorsque les acteurs associés vivent ensemble dans une relation mutuellement bénéfique. Ici, chacun des trois acteurs fournit un service indispensable aux autres :

- **les bactéries** transforment l'ammonium, toxique, en nitrates, assimilables par les plantes : elles débarrassent l'eau d'une espèce toxique pour les poissons et nourrissent les plantes ;
- **les plantes** absorbent les nitrates : elles sont le puits d'azote qui empêche son accumulation et épurent l'eau rendue aux poissons ;
- **les poissons** produisent par leurs déjections l'ammonium qui alimente les bactéries en substrat.

Chaque acteur bénéficie de la présence des deux autres et rend un service en retour : **l'association bactéries–plantes–poissons réalise une symbiose**, dont le circuit fermé de l'eau et de l'azote est l'expression matérielle.

### Q4
> [!INDICATION]
> Écrire d'abord chaque demi-équation à partir des couples donnés : oxydation du nitrite en nitrate, réduction du dioxygène en eau, en milieu acide.

> [!INDICATION]
> Équilibrer les atomes puis les charges, multiplier pour égaliser les électrons, puis additionner : les électrons, les protons et l'eau qui se compensent disparaissent du bilan.

#### Solution

La **nitratation** est l'oxydation des nitrites en nitrates par les bactéries du genre *Nitrobacter*, en présence de dioxygène. Les couples redox mis en jeu sont $\mathrm{NO_3^-}/\mathrm{NO_2^-}$ et $\mathrm{O_2}/\mathrm{H_2O}$ (document 2).

**Demi-équation d'oxydation** (le nitrite perd des électrons, en milieu acide) :

$$\mathrm{NO_2^- + H_2O = NO_3^- + 2\,H^+ + 2\,e^-}$$

**Demi-équation de réduction** (le dioxygène gagne des électrons) :

$$\mathrm{O_2 + 4\,H^+ + 4\,e^- = 2\,H_2O}$$

**Équation bilan** : on multiplie l'oxydation par 2 pour égaliser les électrons, puis on additionne et l'on simplifie (les électrons, les protons et l'eau compensés disparaissent) :

$$\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$$

Les nitrites sont oxydés en nitrates par le dioxygène, qui est réduit en eau.

> [!METHODE]
> Pour toute demi-équation en milieu acide : équilibrer l'élément principal, puis l'oxygène avec $\mathrm{H_2O}$, puis l'hydrogène avec $\mathrm{H^+}$, puis les charges avec les électrons. Ici l'oxydation produit du H$^+$ et la réduction le consomme : c'est exactement ce qu'il faut retenir pour la Q5.

### Q5
> [!INDICATION]
> Chercher, dans les deux étapes de la nitrification, où apparaissent ou disparaissent les protons H$^+$.

> [!INDICATION]
> Additionner les deux équations bilans (nitritation du document 2, nitratation de la Q4) pour obtenir l'équation globale, et regarder le signe net des protons.

#### Solution

Après l'ajout des souches bactériennes, la nitrification démarre : il faut raisonner sur les protons produits ou consommés par l'ensemble des deux étapes.

La **nitritation** produit des protons (document 2) :

$$\mathrm{NH_4^+ + \tfrac{3}{2}\,O_2 \rightarrow NO_2^- + 2\,H^+ + H_2O}$$

La **nitratation** (Q4) consomme des protons dans la réduction du dioxygène, mais en même quantité que l'oxydation des nitrites en produit : elle est neutre vis-à-vis des protons dans l'équation bilan $\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$.

En additionnant les deux étapes, la nitrification globale s'écrit :

$$\mathrm{NH_4^+ + 2\,O_2 \rightarrow NO_3^- + 2\,H^+ + H_2O}$$

**Chaque ion ammonium oxydé libère deux protons : la concentration en ions $\mathrm{H^+}$ augmente, donc le pH diminue — l'eau du dispositif s'acidifie.** C'est un point de surveillance essentiel du kit, l'acidité favorisant en outre le développement des cyanobactéries (partie 3 du sujet).

> [!PIEGE]
> S'arrêter à la nitratation (« elle consomme des H$^+$, donc le pH monte ») est l'erreur classique : la réduction du dioxygène consomme les protons que la même oxydation du nitrite vient de produire. C'est le bilan global des deux étapes qui compte, et il libère des protons.

### Q6
> [!INDICATION]
> Sur chaque courbe du document 3, repérer l'optimum de biomasse, puis placer le niveau « 25 % de l'optimum » et lire les deux pH où la courbe coupe ce niveau.

> [!INDICATION]
> Les deux courbes (plantes et poissons) n'ont pas le même optimum : noter lequel est le plus acide, sans encore confondre les deux intervalles.

#### Solution

Le document 3 donne, pour chaque acteur, la biomasse atteinte en fonction du pH. La méthode de lecture est la suivante :

1. repérer sur l'axe des ordonnées la biomasse correspondant à **25 % de l'optimum** de chaque courbe ;
2. lire sur l'axe des pH les **deux bornes** où la courbe coupe ce niveau ;
3. l'intervalle utile est celui, continu, compris entre ces deux bornes.

**Limite signalée** : les courbes du document 3 sont une figure non exploitable dans la source texte ; les valeurs numériques des bornes doivent être lues sur le graphique original. On retient la méthode : *l'intervalle demandé pour les plantes est celui où leur courbe reste au-dessus de 25 % de leur optimum, et celui pour les poissons où leur propre courbe reste au-dessus de 25 % de leur optimum* — les deux intervalles sont distincts, la biomasse des plantes étant maximale pour un pH plus acide que celle des poissons, dont l'optimum se situe plutôt vers un pH neutre à légèrement basique.

> [!METHODE]
> « Croissance supérieure à 25 % de l'optimum » se lit sur l'axe des ordonnées, pas sur l'axe des pH : on cherche d'abord le niveau horizontal, puis les deux intersections avec la courbe, et l'intervalle est entre les abscisses de ces intersections.

### Q7
> [!INDICATION]
> Les plantes et les poissons partagent la même eau : quelle condition géométrique sur les deux intervalles de la Q6 garantit que les deux croissent ?

#### Solution

Le kit doit réunir **les deux acteurs simultanément** dans le même bassin : l'intervalle de pH optimal du système est l'**intersection** des deux intervalles déterminés en Q6.

$$\text{pH optimal du système} = [\text{plantes} \cap \text{poissons}]$$

Concrètement :

- si les deux intervalles se recouvrent, la zone de recouvrement est l'intervalle retenu, à maintenir par le réglage du dispositif ;
- s'ils ne se recouvraient pas, le kit serait impossible en l'état : il faudrait changer d'espèces.

C'est ce compromis, centré entre l'optimum des plantes (plus acide) et celui des poissons (plus basique), que le protocole de mise en route doit ensuite **contrôler et stabiliser** (voir Q16).

> [!JURY]
> Une question « en déduire » attend une phrase qui exploite explicitement le résultat précédent : l'intersection des deux intervalles, justifiée par le fait que les deux organismes vivent dans la même eau. La seule recopie d'une zone du graphique, sans ce lien logique, ne suffit pas.

### Q8
> [!INDICATION]
> Le cycle de l'azote comporte deux étapes bactériennes successives : quelles deux fonctions métaboliques faut-il couvrir, d'après les colonnes « substrat » et « produit » du document 4 ?

> [!INDICATION]
> Une fois les deux familles identifiées, croiser les colonnes pH et température pour retenir deux souches dont les optima sont compatibles avec l'intervalle trouvé en Q7.

#### Solution

Faire fonctionner le cycle de l'azote exige **deux souches complémentaires** : une souche de **nitritation** (substrat $\mathrm{NH_4^+}$, produit $\mathrm{NO_2^-}$) et une souche de **nitratation** (substrat $\mathrm{NO_2^-}$, produit $\mathrm{NO_3^-}$), selon le document 4. Leurs paramètres de croissance doivent être compatibles entre elles et avec l'intervalle de pH optimal du système (Q7) :

- les **pH optimaux** des deux souches doivent être voisins et inclus dans l'intervalle de pH retenu en Q7, sinon l'une des deux étapes ne fonctionne pas au pH imposé par les plantes et les poissons ;
- les **températures optimales** doivent être compatibles avec une même consigne de fonctionnement du kit.

**Choix cohérent** (pH voisins de 7,5–8) : ***Nitrosomonas europaea*** (pH optimal 7,4–8, température 26 °C, oxyde $\mathrm{NH_4^+}$ en $\mathrm{NO_2^-}$) et ***Nitrobacter winogradskyi*** (pH optimal 7,6, température 20 °C, oxyde $\mathrm{NO_2^-}$ en $\mathrm{NO_3^-}$). Les deux pH optimaux se recouvrent largement, et la plage de fonctionnement du kit peut être fixée autour de 20–26 °C pour satisfaire les deux souches.

*Variante acceptable* : *Nitrosomonas cryotolerans* (pH 7,8, 20 à 30 °C) en remplacement de *N. europaea* — sa plage de température encore plus large la rend tolérante aux variations du kit. En revanche, une association telle que *Nitrosomonas stercoris* (pH 6,9) avec *Nitrobacter agilis* (pH 8) est à écarter : des optima de pH trop éloignés empêchent les deux étapes de fonctionner dans le même bassin.

> [!METHODE]
> « Argumenter le choix de deux souches dont l'action combinée... » : d'abord nommer la fonction de chaque souche (chaînon du cycle), puis justifier la compatibilité de leurs conditions de culture avec la contrainte du système (le pH de Q7, la température de consigne). Citer les valeurs du tableau : c'est la référence au document qui fait la note.

### Q9
> [!INDICATION]
> Compter d'abord les nucléotides de chaque amorce, base par base, en séparant A+T de G+C : la formule de Wallace ne demande que ces deux nombres.

> [!INDICATION]
> Vérifier la méthode en recalculant le Tm de l'amorce sens, dont la valeur (56 °C) est donnée dans le document 5.

#### Solution

La formule de Wallace s'applique à chaque amorce antisens (document 5) : $\mathrm{T_m = 2\,(n_A + n_T) + 4\,(n_G + n_C)}$.

**Amorce antisens A** — `5' CAA TGG GAG CAT AAC GAG 3'`, 18 nucléotides. On compte $n_A = 7$, $n_T = 2$, $n_G = 6$, $n_C = 3$ :

$$\mathrm{T_m(A) = 2 \times (7 + 2) + 4 \times (6 + 3)}$$

$$\boxed{\mathrm{T_m(A) = 18 + 36 = 54\ °C}}$$

**Amorce antisens B** — `5' GCA CAA TGG GAG CAT AAC GAG 3'`, 21 nucléotides (l'amorce A précédée de `GCA`). On compte $n_A = 8$, $n_T = 2$, $n_G = 7$, $n_C = 4$ :

$$\mathrm{T_m(B) = 2 \times (8 + 2) + 4 \times (7 + 4)}$$

$$\boxed{\mathrm{T_m(B) = 20 + 44 = 64\ °C}}$$

*Cohérence* : la formule appliquée à l'amorce sens fournit bien $\mathrm{T_m = 2 \times 12 + 4 \times 8 = 56}$ °C, valeur donnée par le document.

> [!PIEGE]
> L'amorce B contient l'amorce A plus trois nucléotides (G, C, A) : c'est un moyen rapide de vérifier les comptages. Une erreur de comptage d'une base change le Tm de 2 ou 4 °C et fait basculer la Q10.

### Q10
> [!INDICATION]
> Le couple d'amorces associe l'amorce sens (Tm 56 °C, donnée) à l'une des deux antisens : la seule condition à vérifier est l'écart maximal de 2 °C entre les Tm.

#### Solution

Le couple d'amorces comprend l'amorce sens ($\mathrm{T_m = 56}$ °C) et **une** des deux amorces antisens. La condition imposée est : l'écart entre les Tm des deux amorces d'un même couple ne doit pas dépasser 2 °C.

- **Avec l'amorce A** : écart $= |56 - 54| = 2$ °C $\leq 2$ °C — **condition respectée**.
- **Avec l'amorce B** : écart $= |56 - 64| = 8$ °C $> 2$ °C — condition non respectée : lors de l'hybridation, l'amorce B (Tm élevée) ne s'apparierait pas efficacement à sa cible alors que l'amorce sens le ferait, ce qui compromet l'amplification.

$$\boxed{\text{L'amorce antisens à utiliser est l'amorce A}}$$

Sa longueur (18 nucléotides) est par ailleurs tout à fait suffisante pour la spécificité de l'hybridation.

> [!JURY]
> « Argumenter » suppose d'expliquer les conséquences d'un mauvais choix, pas seulement d'écrire les deux écarts : pourquoi deux Tm trop éloignées empêchent l'amplification (une amorce hybride, l'autre non). C'est le raisonnement physiologique, appuyé sur la condition chiffrée, qui est évalué en C4.

### Q11
> [!INDICATION]
> Un calcul de proportionnalité : la polymérase avance à vitesse constante, l'amplicon a une longueur connue.

#### Solution

La vitesse d'élongation de la Taq polymérase est de 1 000 pb par minute, et l'amplicon visé mesure 297 pb. Le temps théorique d'élongation est donc :

$$t = \frac{297}{1000}\ \text{min}$$

$$\boxed{t \approx 0{,}297\ \text{min} \approx 17{,}8\ \text{s} \approx 18\ \text{s}}$$

Une phase d'élongation de 30 s suffit largement ; une phase de 60 s ne rapporte rien pour cet amplicon, elle allonge inutilement chaque cycle.

### Q12
> [!INDICATION]
> Traiter d'abord la validité : quelle fenêtre de température d'hybridation respecte les trois conditions du document 5 pour le couple sens/antisens A ?

> [!INDICATION]
> Puis l'efficacité industrielle : à hybridation valide fixée, comparer les temps d'élongation à la valeur théorique de la Q11.

#### Solution

Le protocole doit satisfaire aux conditions d'hybridation du document 5, puis être le plus efficace industriellement.

**Température d'hybridation.** Le couple d'amorces retenu a pour Tm 56 °C (sens) et 54 °C (antisens A). La température d'hybridation doit être inférieure au Tm des amorces, avec un écart d'au plus 4 °C, soit ici :

$$52\ °C \leq T_{hyb} < 54\ °C$$

- Protocoles A et B : $T_{hyb} = 52$ °C — **valide** (4 °C sous le Tm de l'amorce sens, 2 °C sous celui de l'amorce A).
- Protocoles C et D : $T_{hyb} = 55$ °C — **invalide** : elle dépasse le Tm (54 °C) de l'amorce antisens A, dont l'hybridation serait défaillante.

**Temps d'élongation.** Le temps théorique est d'environ 18 s (Q11) : 30 s suffisent, 60 s est un temps mort de 30 s par cycle, soit 30 cycles $\times$ 30 s $= 15$ min de perdues par PCR.

$$\boxed{\text{Le protocole le plus adapté est le protocole B (30 cycles, hybridation 52 °C, élongation 30 s)}}$$

Il réunit la validité des conditions d'hybridation et la durée d'amplification la plus courte : c'est le critère d'efficacité industrielle (débit d'analyses et coût).

> [!METHODE]
> Un choix de protocole se traite en deux temps : **validité** d'abord (écarter ce qui ne fonctionne pas), **optimisation** ensuite (parmi les valides, choisir selon le critère demandé — ici la durée). Cette structure « éliminer puis optimiser » est réutilisable pour tout choix technique.

## Partie I (suite) — Contrôle de la qualité de l'eau : les résultats

Cette dernière séquence est une chaîne de validation : la PCR est-elle fiable (Q13) ? Que voient les deux méthodes et à quelles dates (Q14) ? Que gagne-t-on à les combiner (Q15) ? **Rappels de cours** : sur un gel d'électrophorèse, un fragment d'ADN amplifié apparaît comme une bande dont la position donne la taille ; la PCR détecte une séquence d'ADN (gène), donc la présence des organismes qui le portent, sans rien dire de son expression ; un test immunochromatographique détecte la molécule elle-même (ici la toxine), avec un seuil de sensibilité, et n'est exploitable que si sa bande contrôle est colorée.

### Q13
> [!INDICATION]
> Relire le plan des dépôts : que contient le puits 1 ? le puits 2 ? Lequel valide l'efficacité de l'amplification, lequel sa spécificité ?

> [!INDICATION]
> Se demander ce que serait une bande à 297 pb dans le puits 2 : validité ou disfonctionnement de la méthode ?

#### Solution

Le plan des dépôts (document 6) précise : puits 1, amplification à partir d'ADN de cyanobactéries **productrices** de toxine (gène *mcyB* présent) ; puits 2, amplification à partir d'ADN de cyanobactéries **non productrices** (gène absent).

**Puits 1** : on attend une **bande à 297 pb** — l'amplicon visé. Sa présence confirme que le couple d'amorces amplifie bien le fragment du gène *mcyB* : la réaction fonctionne.

**Puits 2** : on attend **l'absence de bande à 297 pb** — ces souches ne possèdent pas le gène cible. Son absence confirme la **spécificité** des amorces : elles n'amplifient pas d'ADN non porteur du gène.

**Limite signalée** : la photographie du gel est une image non exploitable dans la source texte ; l'analyse ci-dessus donne la lecture attendue, qui valide la méthode : amplification efficace (puits 1) **et** spécifique (puits 2). Si une bande de 297 pb apparaissait au puits 2, l'amplification serait non spécifique et la méthode à rejeter.

### Q14
> [!INDICATION]
> Côté bandelette : que dit la bande contrôle sur la validité des tests, et à quelle date la bande test devient-elle positive ?

> [!INDICATION]
> Côté PCR : comparer le puits 3 (avant contamination) aux puits 4 à 7 (J+0 à J+21), puis mettre les deux chronologies en regard : laquelle des deux détections est la plus précoce ?

#### Solution

**Détection de la toxine par immunochromatographie** (tableau du document 6). La bande contrôle reste colorée à chaque date : tous les tests sont valides. La bande test reste négative de l'avant-contamination jusqu'à J+14 et devient positive à **J+21** : **la toxine n'est détectable directement qu'à partir de J+21**, c'est-à-dire une fois accumulée au-dessus du seuil de détection de 1 µg·L⁻¹.

**Détection du gène par PCR** (puits 3 à 7). Le puits 3 (eau avant contamination) est négatif : absence de signal, conforme à l'absence de cyanobactéries productrices. Les puits 4 à 7 (échantillons prélevés à J+0, J+7, J+14 et J+21) présentent la bande à 297 pb dès les premiers prélèvements après contamination : **le gène *mcyB* est détectable dès J+0/J+7, soit environ deux à trois semaines avant la toxine elle-même**.

**Limite signalée** : le gel est une image non exploitable dans la source texte ; la lecture attendue des puits 4 à 7 est celle de la détection précoce, cohérente avec la logique du dispositif expérimental (contamination volontaire, prélèvements échelonnés) et avec la question suivante.

> [!PIEGE]
> La bande test négative avant J+21 ne signifie pas « absence de cyanobactéries toxiques » : elles sont présentes dès la contamination, mais leur toxine n'atteint le seuil de détection (1 µg·L⁻¹) qu'à J+21. Distinguer toujours la présence de l'organisme de la concentration de la molécule détectée.

### Q15
> [!INDICATION]
> Traduire le décalage temporel de la Q14 en termes de sécurité : que peut faire l'entreprise entre J+0 et J+21 avec la PCR, qu'elle ne pourrait pas faire avec la seule bandelette ?

> [!INDICATION]
> Ne pas jeter la bandelette : que mesure-t-elle que la PCR ne mesure pas ?

#### Solution

La comparaison des deux cinétiques (Q14) montre un **décalage de détection d'environ deux à trois semaines** : la PCR révèle le gène dès l'introduction des cyanobactéries productrices, alors que l'immunochromatographie ne révèle la toxine qu'à J+21, lorsque sa concentration dépasse 1 µg·L⁻¹.

**Intérêt de la PCR en complément** :

- elle détecte la **présence des organismes producteurs** (leur gène) avant que la toxine n'ait eu le temps de s'accumuler : l'alerte est **précoce**, au moment où les actions correctrices (traitement de l'eau, limitation de la lumière) sont les plus simples et les moins coûteuses ;
- elle permet d'**éviter l'arrêt de la consommation** des aliments du kit : sans PCR, la toxine ne serait constatée qu'une fois présente, après trois semaines d'une eau potentiellement consommée ;
- elle reste **indirecte** (un gène détecté ne prouve pas une toxine sécrétée) : l'immunochromatographie conserve son rôle de **confirmation directe** de la toxine.

$$\boxed{\text{La PCR apporte l'alerte précoce que la détection directe de la toxine ne peut pas donner}}$$

> [!METHODE]
> « Argumenter l'intérêt de X en complément de Y » : montrer ce que X apporte que Y n'a pas (l'anticipation), sans réclamer X à la place de Y — les deux méthodes se répartissent alerte précoce et confirmation.

### Q16
> [!INDICATION]
> Revenir aux trois démarches annoncées en tête de sujet : mise en place, choix des souches, contrôle de la qualité de l'eau — l'organigramme doit les reprendre dans l'ordre chronologique.

> [!INDICATION]
> Chaque étape de mise en place doit renvoyer à la question qui la justifie, et le suivi doit couvrir les deux indicateurs de qualité étudiés : le pH et la microcystine.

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

> [!METHODE]
> Un organigramme de synthèse gagne des points par ce qu'il **renvoie** : chaque bloc cite sa source (numéro de question), ce qui montre que la démarche est reconstituée depuis le sujet entier et pas inventée. Les flèches portent la chronologie ; un bloc sans flèche d'entrée ni sortie trahit une étape orpheline.

## Partie II — Question de synthèse

Cette question de 30 minutes s'appuie sur le document 7 (deux textes : une vue d'ensemble de la FAO et le témoignage d'une entreprise, BioTech) et sur l'ensemble du sujet. **Rappel de cours** : l'agenda 2030 des Nations Unies fixe 17 objectifs de développement durable regroupés autour de cinq piliers ; le sujet en rappelle trois — la planète (ressources et biodiversité), la population (alimentation, santé, éducation), la prospérité (richesse, emploi, production durable). « Discuter » impose les deux sens : ce que les biotechnologies apportent à ces piliers, et ce qui en limite l'usage, avant une position argumentée.

### Q17
> [!INDICATION]
> Structure recommandée : d'abord les apports, organisés par pilier du développement durable ; puis les limites, organisées par nature (économique, sanitaire, environnementale, culturelle) ; enfin une conclusion qui se prononce.

> [!INDICATION]
> Le document 7 contient les deux sens de la discussion : le premier texte liste les apports puis les inquiétudes, le second (BioTech) montre à la fois une solution concrète et la difficulté humaine de son adoption. Exploiter les deux.

> [!INDICATION]
> Ne pas oublier le sujet lui-même : l'aquaponie étudiée en partie I est un exemple de biotechnologie au service d'une agriculture durable, avec ses propres limites (expertise, surveillance).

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

> [!PIEGE]
> Une copie qui ne reprendrait que les apports du document 7 traiterait la moitié du sujet : « discuter » implique les limites. À l'inverse, un avis personnel sans appui sur les textes (« je pense que les OGM sont dangereux ») ne rapporte rien : chaque limite citée doit être celle d'un des deux textes du document 7.

> [!JURY]
> La question de synthèse évalue C5 (élaborer une synthèse) et C6 (communiquer à l'écrit) : une structure visible (apports par pilier, limites par nature, conclusion), des références explicites aux documents (« d'après le texte de la FAO... », « l'entreprise BioTech montre que... ») et une langue soignée pèsent autant que le contenu. Une trentaine de minutes suffit à cette structure si elle est préparée au brouillon en quelques lignes.

## Bilan

**Méthodes à retenir** :

- **Exploiter un document biologique** (Q1–Q3) : les questions « expliquer » autour d'un schéma de cycle se traitent en suivant les dépendances (qui a besoin de quoi, qu'est-ce qui est toxique) et en citant les données du document ; « symbiotique » s'appuie sur la définition (mutuellement bénéfique) vérifiée acteur par acteur.
- **Écrire une demi-équation redox** (Q4–Q5) : équilibrer l'élément, l'oxygène avec $\mathrm{H_2O}$, l'hydrogène avec $\mathrm{H^+}$, les charges avec les électrons ; égaliser les électrons puis additionner. Le lien avec le pH se fait par le **bilan global** des protons — pas par une étape prise isolément (Q5 : la nitrification globale libère 2 H$^+$ par ammonium, donc acidifie).
- **Lire des courbes de croissance** (Q6–Q7) : un seuil relatif (« 25 % de l'optimum ») se place d'abord sur l'axe des ordonnées ; l'intervalle utile est entre les deux intersections ; combiner deux organismes impose l'**intersection** des intervalles.
- **Argumenter un choix technique** (Q8, Q10, Q12) : éliminer d'abord ce qui viole une condition chiffrée (écart de Tm, fenêtre d'hybridation), puis optimiser selon le critère demandé (durée, coût) — en citant les valeurs du document.
- **Calculs de PCR** (Q9, Q11) : formule de Wallace (compter A+T et G+C), proportionnalité longueur/vitesse d'élongation ; toujours vérifier un comptage sur un Tm donné dans le sujet.
- **Analyser des résultats expérimentaux** (Q13–Q15) : distinguer efficacité (puits 1), spécificité (puits 2), chronologie des deux méthodes (Q14) et complémentarité (Q15 : alerte précoce contre confirmation directe) ; une bande contrôle colorée conditionne la validité de tout test immunochromatographique.
- **Synthétiser** (Q16–Q17) : l'organigramme renvoie chaque bloc à la question source ; la question de synthèse se structure par piliers (apports) puis par natures de limites, avec conclusion nuancée.

**Prérequis à revoir si ces questions ont posé problème** : le cycle de l'azote et la nitrification (programme de SVT/STL), les demi-équations redox en milieu acide et la relation protons/pH, les conditions de culture des micro-organismes (pH, température), le principe de la PCR (dénaturation, hybridation, élongation ; Tm et formule de Wallace), l'électrophorèse et l'immunochromatographie, les objectifs de développement durable de l'agenda 2030.

**Questions classiques transposables à d'autres sujets** : « pourquoi cet ordre d'introduction des acteurs » (tout écosystème ou procédé en circuit fermé), demi-équations à partir de couples donnés (toute oxydoréduction biologique), « en déduire l'intervalle compatible avec deux organismes » (milieux de culture, paramètres physico-chimiques), choix d'un protocole expérimental sous contraintes chiffrées (Tm, temps, budget), comparaison de deux méthodes de détection (précocité contre confirmation).

**Limites de la source** : les documents 1, 3 et 6 sont des figures non exploitables dans la source texte — Q6, Q7 (lecture des courbes de pH), Q13 et Q14 (lecture du gel) sont traités par la méthode et la lecture attendue ; les valeurs graphiques exactes sont à confronter au sujet original.
