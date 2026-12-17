# Bac technologique STL — Biochimie, Biologie et Biotechnologies (septembre 2025) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b3512a6056e40f802ae118994f7b0b1a8501bc1e#diff-7971f9871586a42ac6e61dedfff6e1d2da6a74b9340cff09bc58c5baf8f2e1ff) |

## Présentation du sujet

Épreuve d'enseignement de spécialité **Sciences et technologies de laboratoire, Biochimie, Biologie et Biotechnologies** (Bac technologique STL, session de septembre 2025, durée 3 h, calculatrice autorisée). Le thème, **l'aquaponie** — culture de fruits et légumes et élevage de poissons dans un circuit fermé —, sert de fil conducteur à trois mises au point que doit réaliser une entreprise commercialisant un kit prêt à l'emploi : la standardisation de l'installation, le choix des souches bactériennes et le contrôle de la qualité de l'eau.

**Découpage et notions mobilisées** — deux parties, **17 questions** :

- **Partie I — Questionnement scientifique et technologique (Q1–Q16)** : cycle de l'azote et ordre d'introduction des acteurs (Q1–Q3, compétence C1/C3 : exploiter un document), oxydoréduction de la nitratation et évolution du pH (Q4–Q5, C3 : couples redox, demi-équations, protons), lecture d'intervalles de pH et choix des souches bactériennes (Q6–Q8, C1/C3/C4 : interpréter des courbes puis argumenter un choix technique), mise au point d'une PCR sur le gène *mcyB* — Tm des amorces par la formule de Wallace, choix du couple d'amorces et du protocole (Q9–Q12, C2/C4 : calculs et argumentation), comparaison immunochromatographie / PCR pour la détection de la microcystine (Q13–Q15, C3/C4 : analyser des résultats), synthèse sous forme d'organigramme (Q16, C5) ;
- **Partie II — Question de synthèse (Q17)** : discussion de l'apport des biotechnologies à une agriculture répondant aux enjeux du développement durable, à partir du document 7 (C5).

**Difficulté et gestion du temps** — Le sujet conseille de consacrer 2 h 30 aux 16 questions de la partie I, soit un peu plus de 9 minutes par question en moyenne, et 30 minutes à la synthèse. Les calculs de Q9 et Q11 sont courts. Prévoir davantage de temps pour justifier les choix en Q8 et Q12 et pour construire l'organigramme de Q16. Appuyer les arguments sur des données précises des documents.

**Questions abordables à ne pas manquer** : Q1–Q2 (restitution du document 1), Q4 (demi-équations guidées par les couples donnés), Q9 et Q11 (applications numériques directes), Q10 (une seule condition à vérifier), Q14 (tableau et gel à comparer).

## Partie I — Questionnement scientifique et technologique

Cette partie enchaîne trois démarches de mise au point du kit : installer le système (Q1–Q5), choisir les organismes (Q6–Q8), contrôler la qualité de l'eau (Q9–Q15), puis résumer ces trois démarches en un organigramme (Q16). **Rappels de cours** : la nitrification est l'oxydation biologique de l'ammonium en nitrates, en deux étapes — la nitritation ($\mathrm{NH_4^+ \rightarrow NO_2^-}$, bactéries du genre *Nitrosomonas*) et la nitratation ($\mathrm{NO_2^- \rightarrow NO_3^-}$, genre *Nitrobacter*) ; une demi-équation redox équilibre les atomes (en milieu acide, avec $\mathrm{H_2O}$ et $\mathrm{H^+}$) puis les charges (avec les électrons) ; le pH diminue quand la concentration en protons augmente ; en PCR, l'hybridation des amorces se fait quelques degrés sous leur température de fusion $\mathrm{T_m}$, et l'élongation progresse à une vitesse connue de la polymérase.

### Q1
> [!INDICATION]
> Relier chaque acteur à ce dont il a besoin pour vivre, et à ce qu'il fournit aux autres, à partir du document 1 et de ses données.

> [!INDICATION]
> Pourquoi les poissons doivent-ils venir en dernier ? Chercher, dans les données du document, quelles espèces chimiques leur sont toxiques à forte concentration et qui les transforme.

#### Solution

La mise en route doit respecter les dépendances du cycle de l'azote (document 1).

**Les bactéries d'abord.** Ce sont elles qui transforment les ions ammonium $\mathrm{NH_4^+}$ en nitrites $\mathrm{NO_2^-}$ (nitritation), puis les nitrites en nitrates $\mathrm{NO_3^-}$ (nitratation). Or une quantité importante de bactéries est nécessaire pour obtenir suffisamment de nitrates et faire fonctionner le dispositif : cette population doit s'installer et se multiplier avant toute chose.

**Les plantes ensuite.** Leur source d'azote est constituée par les nitrates produits par les bactéries. Une fois la nitrification établie, elles disposent de suffisamment de nitrates pour croître et leur absorption contribue à épurer l'eau.

**Les poissons enfin.** Leurs déjections produisent en continu des ions ammonium, et les ions ammonium comme les nitrites sont toxiques à des concentrations importantes. Les poissons ne peuvent être introduits que lorsque les bactéries, en nombre suffisant, éliminent ces espèces toxiques, et lorsque les plantes participent à l'épuration de l'eau.

**L'ordre bactéries → plantes → poissons** permet donc de fournir des nitrates aux plantes puis d'accueillir les poissons dans une eau où le biofiltre transforme déjà l'ammonium et les nitrites.

> [!METHODE]
> Pour justifier un ordre d'introduction, suivre les flèches du document 1. Distinguer ce qui nourrit les plantes de ce qui protège les poissons, dont l'alimentation est apportée séparément.

### Q2
> [!INDICATION]
> Se demander qui produit l'ammonium en temps normal, et ce qui remplace ce producteur pendant la mise en route.

> [!INDICATION]
> Justifier ensuite pourquoi on ne continue pas l'ajout une fois les poissons installés : que devient l'ammonium excédentaire ?

#### Solution

Le sulfate d'ammonium $(\mathrm{NH_4})_2\mathrm{SO_4}$ apporte des ions ammonium, le substrat des bactéries de la nitritation.

Lors de la **mise en route**, les compartiments ne contiennent pas encore de poissons. L'apport d'ammonium par leurs déjections manque donc aux bactéries qui ont besoin de ce substrat pour se développer. L'ajout de sulfate d'ammonium pallie cette absence et lance la nitrification.

Une fois les **poissons introduits**, leurs déjections produisent en continu des ions ammonium : la source devient permanente et suffit à alimenter les bactéries. Un ajout supplémentaire risquerait d'entraîner un excès d'ammonium, toxique pour les poissons, et une acidification accrue de l'eau (voir Q5).

**Le sulfate d'ammonium n'est donc nécessaire qu'en phase de démarrage** : il substitue temporairement l'apport de l'éleveur à celui, naturel et continu, des poissons.

> [!PIEGE]
> Ne pas répondre « parce que c'est un engrais » : l'argument attendu est chronologique — le substrat est absent au départ, puis fourni en continu par les poissons. L'excès d'ammonium toxique est l'argument qui ferme la boucle.

### Q3
> [!INDICATION]
> Rappeler ce que veut dire « symbiotique » (association mutuellement bénéfique), puis vérifier que chacun des trois acteurs contribue au fonctionnement du système et en tire un bénéfice.

#### Solution

Un système est **symbiotique** lorsque les acteurs associés vivent ensemble dans une relation mutuellement bénéfique. Ici, chacun des trois acteurs contribue au fonctionnement du système :

- **les bactéries** transforment l'ammonium, toxique à forte concentration, en nitrates, assimilables par les plantes : elles débarrassent l'eau d'une espèce toxique pour les poissons et nourrissent les plantes ;
- **les plantes** absorbent les nitrates : elles limitent ainsi leur accumulation et épurent l'eau rendue aux poissons ;
- **les poissons** produisent par leurs déjections l'ammonium qui alimente les bactéries en substrat.

Chaque acteur tire un bénéfice de ces échanges. **L'association bactéries–plantes–poissons est donc symbiotique.** L'eau circule en circuit fermé et l'azote des déjections est valorisé par les plantes.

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
> Avant d'additionner les bilans de nitritation et de nitratation, ajuster leurs coefficients pour que les nitrites disparaissent. Quel est alors le bilan des protons ?

#### Solution

Après l'ajout des souches bactériennes, la nitrification démarre : il faut raisonner sur les protons produits ou consommés par l'ensemble des deux étapes.

La **nitritation** produit des protons (document 2) :

$$\mathrm{NH_4^+ + \tfrac{3}{2}\,O_2 \rightarrow NO_2^- + 2\,H^+ + H_2O}$$

La **nitratation** (Q4) consomme des protons dans la réduction du dioxygène, mais en même quantité que l'oxydation des nitrites en produit : elle est neutre vis-à-vis des protons dans l'équation bilan $\mathrm{2\,NO_2^- + O_2 = 2\,NO_3^-}$.

On divise les coefficients du bilan de la Q4 par deux pour que l'ion nitrite produit à la première étape soit consommé à la seconde. On obtient par addition le bilan de la nitrification.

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

Le document 3 donne les intervalles de pH suivants, avec des bornes lues approximativement sur le graphique.

- **Plantes** (trait plein) — $4{,}6 < \mathrm{pH} < 7{,}2$.
- **Poissons** (pointillés) — $6{,}5 < \mathrm{pH} < 9{,}1$.

Les bornes sont exclues car la croissance doit être **strictement supérieure à 25 %** de l'optimum.

> [!METHODE]
> « Croissance supérieure à 25 % de l'optimum » se lit sur l'axe des ordonnées, pas sur l'axe des pH : on cherche d'abord le niveau horizontal, puis les deux intersections avec la courbe, et l'intervalle est entre les abscisses de ces intersections.

### Q7
> [!INDICATION]
> Les plantes et les poissons partagent la même eau : quelle condition géométrique sur les deux intervalles de la Q6 garantit que les deux croissent ?

#### Solution

L'eau circule entre le bac à plantes et le bassin des poissons (document 1). Pour que les deux croissances dépassent simultanément 25 % de leur optimum, on prend l'**intersection** des intervalles de la Q6. La borne inférieure vient des poissons et la borne supérieure des plantes. On lit donc approximativement

$$\boxed{6{,}5 < \mathrm{pH} < 7{,}2}$$

C'est ce compromis, centré entre l'optimum des plantes (plus acide) et celui des poissons (plus basique), que le protocole de mise en route doit ensuite **contrôler et stabiliser** (voir Q16).

> [!METHODE]
> Une question « en déduire » attend une phrase qui exploite explicitement le résultat précédent : l'intersection des deux intervalles, justifiée par le fait que les deux organismes vivent dans la même eau. La seule recopie d'une zone du graphique, sans ce lien logique, ne suffit pas.

### Q8
> [!INDICATION]
> Le cycle de l'azote comporte deux étapes bactériennes successives : quelles deux fonctions métaboliques faut-il couvrir, d'après les colonnes « substrat » et « produit » du document 4 ?

> [!INDICATION]
> Une fois les deux familles identifiées, croiser les colonnes pH et température pour retenir deux souches dont les optima sont compatibles avec l'intervalle trouvé en Q7.

#### Solution

Faire fonctionner le cycle de l'azote exige **deux souches complémentaires** : une souche de **nitritation** (substrat $\mathrm{NH_4^+}$, produit $\mathrm{NO_2^-}$) et une souche de **nitratation** (substrat $\mathrm{NO_2^-}$, produit $\mathrm{NO_3^-}$), selon le document 4.

À **pH 6,9**, dans l'intervalle commun de la Q7, on peut retenir les deux souches suivantes.

- ***Nitrosomonas stercoris*** assure la nitritation. Son pH optimal est de 6,9 et sa température optimale de 24 °C.
- ***Nitrobacter* sp. Nb-311A** assure la nitratation. Sa plage de pH optimale, de 6,6 à 10, inclut 6,9. Sa température optimale est de 20 °C.

Le nitrite produit par la première souche sert de substrat à la seconde. Les deux souches ont donc un **pH optimal commun**, mais leurs températures optimales diffèrent de 4 °C. Le document 4 ne donne pas leurs plages de tolérance thermique.

*Autre compromis possible* — Avec *Nitrosomonas stercoris*, *Nitrobacter hamburgensis* offre une température optimale plus proche (25 °C, soit 1 °C d'écart). Son optimum de pH, 7,2, se situe toutefois à la limite supérieure lue en Q7. Il faudrait alors retenir un pH légèrement inférieur pour rester au-dessus du seuil de croissance des plantes.

> [!METHODE]
> Distinguer un optimum d'une limite de croissance. Comparer les substrats et les produits des deux souches, puis leurs optima de pH et de température. Indiquer sur quel paramètre porte le compromis.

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
> L'amorce B contient l'amorce A plus trois nucléotides (G, C, A) : c'est un moyen rapide de vérifier les comptages. Une erreur de comptage d'une base change le Tm de 2 ou 4 °C et peut modifier la conclusion de la Q10.

### Q10
> [!INDICATION]
> Le couple d'amorces associe l'amorce sens (Tm 56 °C, donnée) à l'une des deux antisens : la seule condition à vérifier est l'écart maximal de 2 °C entre les Tm.

#### Solution

Le couple d'amorces comprend l'amorce sens ($\mathrm{T_m = 56}$ °C) et **une** des deux amorces antisens. La condition imposée est : l'écart entre les Tm des deux amorces d'un même couple ne doit pas dépasser 2 °C.

- **Avec l'amorce A** : écart $= |56 - 54| = 2$ °C $\leq 2$ °C — **condition respectée**.
- **Avec l'amorce B** : écart $= |56 - 64| = 8$ °C $> 2$ °C — **condition non respectée**.

$$\boxed{\text{L'amorce antisens à utiliser est l'amorce A}}$$

> [!METHODE]
> Pour argumenter le choix, comparer chacun des écarts à la limite du document 5. La longueur d'une amorce ne suffit pas à établir sa spécificité.

### Q11
> [!INDICATION]
> Un calcul de proportionnalité : la polymérase avance à vitesse constante, l'amplicon a une longueur connue.

#### Solution

La vitesse d'élongation de la Taq polymérase est de 1 000 pb par minute, et l'amplicon visé mesure 297 pb. Le temps théorique d'élongation est donc :

$$t = \frac{297}{1000}\ \text{min}$$

$$\boxed{t = 0{,}297 \times 60\ \text{s} = 17{,}82\ \text{s} \approx 18\ \text{s}}$$

Les deux durées proposées dans le document 5, 30 s et 60 s, dépassent ce temps théorique.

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
- Protocoles C et D : $T_{hyb} = 55$ °C — **invalide** : elle dépasse le Tm (54 °C) de l'amorce antisens A.

**Temps d'élongation.** Les deux durées dépassent les 18 s calculées en Q11. Le protocole B fait gagner 30 s par cycle par rapport au protocole A, soit $30 \times 30 = 900$ s, donc **15 min** pour les 30 cycles.

**Le protocole le plus adapté est le protocole B** (30 cycles, hybridation 52 °C, élongation 30 s).

Il réunit la validité des conditions d'hybridation et la durée d'amplification la plus courte : c'est le critère d'efficacité industrielle (débit d'analyses et coût).

> [!METHODE]
> Un choix de protocole se traite en deux temps : **validité** d'abord (écarter les propositions qui ne respectent pas les conditions du sujet), **optimisation** ensuite (parmi les valides, choisir selon le critère demandé — ici la durée). Cette structure « éliminer puis optimiser » est réutilisable pour tout choix technique.

## Partie I (suite) — Contrôle de la qualité de l'eau : les résultats

Cette dernière séquence est une chaîne de validation : la PCR est-elle fiable (Q13) ? Que voient les deux méthodes et à quelles dates (Q14) ? Que gagne-t-on à les combiner (Q15) ? **Rappels de cours** : sur un gel d'électrophorèse, un fragment d'ADN amplifié apparaît comme une bande dont la position par rapport au marqueur permet d'estimer la taille ; la PCR détecte une séquence d'ADN sans renseigner sur l'expression du gène ; un test immunochromatographique détecte la molécule elle-même (ici la toxine), avec un seuil de sensibilité, et n'est exploitable que si sa bande contrôle est colorée.

### Q13
> [!INDICATION]
> D'après le plan des dépôts, quel puits sert de témoin positif et lequel sert de témoin négatif ? Que doit-on observer dans chaque cas ?

> [!INDICATION]
> À quelle hauteur se situe le fragment attendu par rapport au marqueur M ? Comparer les deux témoins à cette hauteur.

#### Solution

D'après le document 5, le fragment attendu mesure **297 pb**. Sur le gel du document 6, on le recherche au voisinage de la bande de 300 pb du marqueur de taille M.

**Puits 1 — témoin positif.** Avec l'ADN de cyanobactéries productrices de toxine, on observe une bande proche de 300 pb. Sa taille est compatible avec celle du fragment attendu de *mcyB*. L'amplification a fonctionné.

**Puits 2 — témoin négatif.** Avec l'ADN de cyanobactéries non productrices, aucune bande n'est visible à cette hauteur. On ne détecte donc pas de faux positif pour ce témoin.

**Les deux témoins donnent les résultats attendus et valident la lecture du gel** pour les échantillons étudiés.

### Q14
> [!INDICATION]
> Côté bandelette : que dit la bande contrôle sur la validité des tests, et à quelle date la bande test devient-elle positive ?

> [!INDICATION]
> Côté PCR : comparer le puits 3 (avant contamination) aux puits 4 à 7 (J+0 à J+21), puis mettre les deux chronologies en regard : laquelle des deux détections est la plus précoce ?

#### Solution

**Détection de la toxine par immunochromatographie** (tableau du document 6). La bande contrôle reste colorée à chaque date. Tous les tests sont donc valides. La bande test reste négative avant la contamination, à J+0, à J+7 et à J+14. Elle est positive pour la première fois à **J+21**. Aux dates précédentes, la toxine pouvait être absente ou présente sous le seuil de détection de 1 µg·L⁻¹.

**Détection du gène par PCR** (gel du document 6). À la hauteur de la bande du témoin positif, on ne voit aucune bande dans les puits 3 (avant contamination), 4 (J+0) et 5 (J+7). Une bande apparaît dans le puits 6 (J+14) et elle est plus intense dans le puits 7 (J+21).

**Le premier prélèvement positif pour le gène *mcyB* est donc celui de J+14, une semaine avant le premier prélèvement positif pour la microcystine.**

> [!PIEGE]
> Une bandelette négative ne permet pas d'exclure la présence de cyanobactéries productrices. Les prélèvements sont espacés d'une semaine. Ils indiquent la première date où le test est positif, sans dater précisément le franchissement du seuil.

### Q15
> [!INDICATION]
> Comparer les dates des deux premiers résultats positifs en Q14. Quel délai supplémentaire l'entreprise obtient-elle pour réagir ?

> [!INDICATION]
> Ne pas jeter la bandelette : que mesure-t-elle que la PCR ne mesure pas ?

#### Solution

D'après la Q14, la PCR révèle le gène *mcyB* à J+14 et l'immunochromatographie révèle la microcystine à J+21. **Dans cet essai, la PCR donne donc l'alerte sept jours plus tôt.**

**Intérêt de la PCR en complément** :

- La détection du gène signale un risque de production de toxine. Cette alerte précoce permet d'engager les actions correctrices prévues par le sujet avant que la bandelette ne devienne positive.
- La détection reste **indirecte**. La présence du gène ne prouve pas que la toxine est produite. L'immunochromatographie conserve donc son rôle de **détection directe** de la toxine dans l'eau.

En cas de contamination, le sujet prévoit **l'arrêt de la consommation des aliments du kit**. L'avance donnée par la PCR ne dispense pas de cette mesure.

> [!METHODE]
> « Argumenter l'intérêt de X en complément de Y » : montrer ce que X apporte que Y n'a pas (l'anticipation), sans réclamer X à la place de Y — les deux méthodes se répartissent alerte précoce et confirmation.

### Q16
> [!INDICATION]
> Revenir aux trois démarches annoncées en tête de sujet : mise en place, choix des souches, contrôle de la qualité de l'eau — l'organigramme doit les reprendre dans l'ordre chronologique.

> [!INDICATION]
> Chaque étape de mise en place peut renvoyer à la question qui la justifie, et le suivi doit couvrir les deux indicateurs de qualité étudiés : le pH et la microcystine.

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

> [!METHODE]
> Les flèches donnent l'ordre des étapes. Faire apparaître les décisions et le retour aux contrôles après une action correctrice. Les renvois aux questions permettent de vérifier que le schéma reprend l'ensemble du sujet.

## Partie II — Question de synthèse

Cette question de 30 minutes s'appuie sur le document 7 (deux textes : une vue d'ensemble de la FAO et le témoignage d'une entreprise, BioTech) et peut être illustrée par l'exemple de l'aquaponie. **Rappel de cours** : l'agenda 2030 des Nations Unies fixe 17 objectifs de développement durable regroupés autour de cinq piliers ; le sujet en rappelle trois — la planète (ressources et biodiversité), la population (alimentation, santé, éducation), la prospérité (richesse, emploi, production durable). « Discuter » impose les deux sens : ce que les biotechnologies apportent à ces piliers, et ce qui en limite l'usage, avant une position argumentée.

### Q17
> [!INDICATION]
> Structure recommandée : d'abord les apports, organisés par pilier du développement durable ; puis les limites, organisées par nature (économique, sanitaire, environnementale, culturelle) ; enfin une conclusion qui se prononce.

> [!INDICATION]
> Le document 7 contient les deux sens de la discussion : le premier texte liste les apports puis les inquiétudes, le second (BioTech) montre à la fois une solution concrète et la difficulté humaine de son adoption. Exploiter les deux.

> [!INDICATION]
> Pour illustrer la discussion, on peut aussi s'appuyer sur la partie I : l'aquaponie est un exemple de biotechnologie au service d'une agriculture durable, avec ses propres limites (expertise, surveillance).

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

> [!PIEGE]
> Une copie qui ne reprendrait que les apports du document 7 laisserait de côté les limites. Pour chacune, appuyer l'argument sur un exemple précis. Ainsi, BioTech vise une réduction de l'utilisation d'engrais pouvant atteindre 50 %, sans affirmer avoir déjà obtenu ce résultat.

> [!METHODE]
> La Q17 évalue la capacité à élaborer une synthèse (C5). La communication écrite (C6) compte pour un point sur l'ensemble de l'épreuve. Faire apparaître les apports, les limites et la conclusion, en distinguant les constats de la FAO du témoignage de BioTech.

## Bilan

**Méthodes à retenir** :

- **Exploiter un document biologique** (Q1–Q3) : les questions « expliquer » autour d'un schéma de cycle se traitent en suivant les dépendances (qui a besoin de quoi, qu'est-ce qui est toxique) et en citant les données du document ; « symbiotique » s'appuie sur la définition (mutuellement bénéfique) vérifiée acteur par acteur.
- **Écrire une demi-équation redox** (Q4–Q5) : équilibrer l'élément, l'oxygène avec $\mathrm{H_2O}$, l'hydrogène avec $\mathrm{H^+}$, les charges avec les électrons ; égaliser les électrons puis additionner. Le lien avec le pH se fait par le **bilan global** des protons — pas par une étape prise isolément (Q5 : la nitrification globale libère 2 H$^+$ par ammonium, donc acidifie).
- **Lire des courbes de croissance** (Q6–Q7) : un seuil relatif (« 25 % de l'optimum ») se place d'abord sur l'axe des ordonnées ; l'intervalle utile est entre les deux intersections ; combiner deux organismes impose l'**intersection** des intervalles.
- **Argumenter un choix technique** (Q8, Q10, Q12) : éliminer d'abord ce qui viole une condition chiffrée (écart de Tm, fenêtre d'hybridation), puis optimiser selon le critère demandé (durée, coût) — en citant les valeurs du document.
- **Calculs de PCR** (Q9, Q11) : formule de Wallace (compter A+T et G+C), proportionnalité longueur/vitesse d'élongation ; toujours vérifier un comptage sur un Tm donné dans le sujet.
- **Analyser des résultats expérimentaux** (Q13–Q15) : distinguer le rôle des témoins positif (puits 1) et négatif (puits 2), chronologie des deux méthodes (Q14) et complémentarité (Q15 : alerte précoce contre confirmation directe) ; une bande contrôle colorée conditionne la validité du test immunochromatographique étudié.
- **Synthétiser** (Q16–Q17) : l'organigramme renvoie chaque bloc à la question source ; la question de synthèse se structure par piliers (apports) puis par natures de limites, avec conclusion nuancée.

**Prérequis à revoir si ces questions ont posé problème** : le cycle de l'azote et la nitrification, les demi-équations redox en milieu acide et la relation protons/pH, les conditions de culture des micro-organismes (pH, température), le principe de la PCR (dénaturation, hybridation, élongation ; Tm et formule de Wallace), l'électrophorèse et l'immunochromatographie, les objectifs de développement durable de l'agenda 2030.

**Questions classiques transposables à d'autres sujets** : « pourquoi cet ordre d'introduction des acteurs » (tout écosystème ou procédé en circuit fermé), demi-équations à partir de couples donnés (toute oxydoréduction biologique), « en déduire l'intervalle compatible avec deux organismes » (milieux de culture, paramètres physico-chimiques), choix d'un protocole expérimental sous contraintes chiffrées (Tm, temps, budget), comparaison de deux méthodes de détection (précocité contre confirmation).
