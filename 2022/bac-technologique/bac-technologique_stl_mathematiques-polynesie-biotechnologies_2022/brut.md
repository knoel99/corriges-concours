# Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique STL, option Biochimie, Biologie et Biotechnologies, session 2022, Polynésie (durée 3 h, calculatrice autorisée). Le sujet, « La ruminococcine C1 contre la résistance aux antibiotiques », étudie un peptide antimicrobien, RumC1, produit naturellement par *Ruminococcus gnavus*, puis produit par une souche d'*Escherichia coli* transformée, en vue d'une utilisation thérapeutique contre les infections du tube digestif.

Le sujet comporte **deux parties et 16 questions** :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q15, durée indicative 2 h 30) : conditions de culture des deux souches (Q1–Q3) ; transformation de *E. coli* et sélection des clones recombinés (Q4–Q6) ; extraction, purification et quantification du peptide (Q7–Q10) ; détermination de l'activité antibactérienne (Q11–Q12) ; étude de la toxicité et de la stabilité digestive (Q13–Q15) ;
- **Partie II — Question de synthèse** (Q16, durée indicative 30 min) : intérêt d'une nouvelle réglementation sur l'usage des antibiotiques dans les élevages.

Le sujet propose des choix : compétence C1, deux questions parmi Q1\*, Q4\* et Q15\* ; compétence C3, trois questions parmi Q5\*\*, Q9\*\*, Q11\*\* et Q13\*\* ; compétence C4, trois questions parmi Q3\*\*\*, Q6\*\*\*, Q12\*\*\* et Q14\*\*\*. Les questions Q2, Q7, Q8, Q10 et Q16 sont obligatoires. Ce corrigé traite toutes les questions, de sorte qu'il couvre toutes les combinaisons possibles.

Notions mobilisées : croissance microbienne et milieux de culture, transformation bactérienne, enzymes de restriction, plasmides, sélection par résistance à un antibiotique, gène rapporteur GFP, dosage des protéines par la méthode du biuret, concentration minimale inhibitrice, spectre d'action, cytotoxicité, digestion et antibiorésistance.

**Limite de la source** : le sujet a été extrait en texte ; la courbe de croissance (document 1b), la carte du plasmide (document 2, dont les éléments sont toutefois listés en texte), le graphique de viabilité cellulaire (document 5) et le tableau des conditions du tube digestif (document 6a) sont des images sans texte exploitable. Pour les questions qui s'y appuient, la méthode est donnée et la réponse est déduite de la lecture attendue du document, avec la limite signalée.

## Partie I — Questionnement scientifique et technologique

**1. Vérification des conditions de culture de la souche productrice**

### Q1
#### Solution

Le tableau suivant compare les deux souches à partir du document 1a.

| Critère | *E. coli* | *R. gnavus* |
|---|---|---|
| Milieu | Bouillon LB : peptones trypticase-soja (10 g), extrait de levure (5 g), NaCl (10 g), eau qsp 1 L | Bouillon Schaedler : peptones trypticase-soja (10 g), peptones de viande (5 g), extrait de levure (5 g), glucose (5 g), tampon Tris (0,75 g), cystéine (0,4 g), hémine (0,01 g), NaCl (1,7 g), eau qsp 1 L |
| Incubation | Aérobiose, 37 °C | Anaérobiose, 37 °C |
| Coût du milieu | 1,20 €/L | 4,90 €/L |
| Vitesse de croissance | µexpo à déterminer (Q2), de l'ordre de 2 h⁻¹ | µexpo = 1,0 h⁻¹ |

Les deux souches sont cultivées à 37 °C, température optimale de croissance. Le milieu LB d'*E. coli* est un milieu complexe simple, à trois composants, tandis que le milieu Schaedler de *R. gnavus* est plus riche et supplémenté : glucose, tampon Tris pour limiter les variations de pH, cystéine (agent réducteur qui consomme l'oxygène), hémine (facteur de croissance). *R. gnavus* est une bactérie anaérobie stricte : sa culture exige une atmosphère sans oxygène et un milieu réducteur, alors qu'*E. coli* se cultive facilement en aérobiose. Le milieu de *R. gnavus* coûte 4,90 €/L, soit environ quatre fois plus cher que le LB (1,20 €/L).

L'intérêt de produire RumC1 par *E. coli* est donc triple : la culture est plus simple (aérobiose, milieu ordinaire), le milieu est moins coûteux et la croissance est plus rapide, ce qui augmente la productivité. *E. coli* est en outre un hôte de laboratoire bien connu, facile à transformer génétiquement, ce qui permet d'y introduire le gène *rumC1* et d'en contrôler l'expression.

### Q2
#### Solution

En phase exponentielle, la concentration en bactéries suit la loi :

$$N(t) = N_0 e^{\mu_{\text{expo}} t}$$

En prenant le logarithme népérien des deux membres :

$$\ln N(t) = \ln N_0 + \mu_{\text{expo}} t$$

La courbe du document 1b représente $\ln N$ en fonction du temps : sa partie linéaire (phase exponentielle) est une droite de coefficient directeur $\mu_{\text{expo}}$. On choisit deux points $M_1(t_1, \ln N_1)$ et $M_2(t_2, \ln N_2)$ de cette partie linéaire :

$$\mu_{\text{expo}} = \frac{\ln N_2 - \ln N_1}{t_2 - t_1}$$

La lecture de la pente sur le graphique donne :

$$\boxed{\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}}$$

soit un temps de doublement d'environ 0,35 h, c'est-à-dire environ 21 min. Cette valeur est cohérente avec la croissance rapide d'*E. coli* en milieu LB à 37 °C ; elle est à confirmer par la lecture précise du graphique original (voir la revue).

### Q3
#### Solution

Les trois critères de choix sont la facilité de culture, le coût minimum du milieu et la vitesse spécifique de croissance élevée.

- **Facilité de culture** : *E. coli* se cultive en aérobiose, dans un milieu LB simple ; *R. gnavus* est anaérobie stricte et exige un milieu réducteur supplémenté (cystéine, hémine, tampon), donc un dispositif de culture anaérobie plus contraignant.
- **Coût** : le milieu LB coûte 1,20 €/L contre 4,90 €/L pour le milieu Schaedler, soit un coût environ quatre fois plus faible pour *E. coli*.
- **Vitesse de croissance** : la vitesse spécifique de croissance d'*E. coli* en phase exponentielle (Q2) est d'environ 2,0 h⁻¹, soit deux fois celle de *R. gnavus* (1,0 h⁻¹) ; *E. coli* atteint donc plus vite une biomasse élevée.

*E. coli* satisfait les trois critères, alors que *R. gnavus* n'en satisfait aucun : culture plus difficile, milieu plus cher et croissance plus lente. De plus, *E. coli* est un hôte bien caractérisé, facile à transformer par un plasmide recombinant, ce qui permet d'y produire le peptide RumC1 qu'il ne synthétise pas naturellement. Le choix d'*E. coli* pour la production de RumC1 est donc pleinement justifié.

**2. Transformation de la bactérie *E. coli***

### Q4
#### Solution

Le gène *rumC1* est amplifié avec un site SmaI à chaque extrémité, puis digéré par SmaI ; le plasmide pETM-40 est digéré par la même enzyme. La ligation insère le gène *rumC1* au site SmaI du plasmide, à l'intérieur du gène codant la GFP. Le plasmide recombiné comporte donc :

- le gène *rumC1* inséré au site SmaI, encadré par les deux sites SmaI reconstitués ;
- le gène GFP interrompu par l'insert (GFP inactif) ;
- le gène *kanR*, conférant la résistance à la kanamycine ;
- l'origine de réplication Ori ;
- le promoteur P, en amont du gène inséré, qui contrôle sa transcription.

Schéma simplifié du plasmide recombiné :

```text
                         SmaI                  SmaI
                           │                     │
        P ──▶  [GFP 5'] ───┤      rumC1         ├─── [GFP 3']
                           │   (gène inséré)     │
        ┌──────────────────┴─────────────────────┴──────────────────┐
        │                  pETM-40 recombiné (circulaire)           │
        │                                                           │
        │   Ori (origine de réplication)                            │
        │   kanR (résistance à la kanamycine)                       │
        └───────────────────────────────────────────────────────────┘
```

Le gène *rumC1* doit être orienté dans le sens de transcription du promoteur P pour être exprimé ; comme la digestion par SmaI produit des extrémités identiques, la ligation n'est pas orientée et seule une partie des plasmides recombinés porte l'insert dans le bon sens.

### Q5
#### Solution

Le plasmide pETM-40 porte le gène *kanR*, qui confère à la bactérie une résistance à la kanamycine. Ce gène code une enzyme capable d'inactiver la kanamycine (par phosphorylation), de sorte que la bactérie qui l'exprime peut croître en présence de l'antibiotique.

Après transformation, les bactéries sont cultivées sur un milieu contenant de la kanamycine. Seules les bactéries ayant acquis le plasmide, et donc le gène *kanR*, peuvent s'y multiplier et former des colonies ; les bactéries non transformées, sensibles à la kanamycine, ne se développent pas. Ce milieu sélectionne donc les bactéries transformées.

Cette sélection repose sur la présence du plasmide, mais elle ne permet pas de distinguer les plasmides recombinés (portant l'insert *rumC1*) des plasmides non recombinés (refermés sans insert) : les deux confèrent la résistance à la kanamycine. C'est pourquoi une seconde étape de criblage est nécessaire (Q6).

### Q6
#### Solution

Le site SmaI utilisé pour le clonage se situe à l'intérieur du gène codant la GFP. Lorsque le gène *rumC1* est inséré à ce site, il interrompt la séquence codante de la GFP : la protéine GFP n'est plus produite sous forme fonctionnelle, et la colonie ne fluoresce pas. C'est le phénomène d'inactivation insertionnelle.

Inversement, une colonie fluorescente possède un gène GFP intact : son plasmide s'est refermé sans insérer le gène *rumC1* (ou ne porte pas l'insert), et elle ne produit donc pas le peptide RumC1.

Ainsi, parmi les colonies résistantes à la kanamycine, les colonies non fluorescentes sont celles qui portent le plasmide recombiné avec l'insert *rumC1*. Ce sont elles qui peuvent être utilisées pour la suite du processus de production du peptide.

**3. Extraction, purification et quantification du peptide RumC1**

### Q7
#### Solution

La méthode du biuret repose sur la proportionnalité entre l'absorbance à 540 nm et la concentration en protéines. L'équation aux grandeurs du document 3 s'écrit :

$$\rho(\text{RumC1}) = \rho_{\text{étalon}} \times \frac{A_{\text{échantillon}}}{A_{\text{étalon}}}$$

Avec $\rho_{\text{étalon}} = 5{,}00\ \text{g}\cdot\text{L}^{-1}$, $A_{\text{étalon}} = 0{,}313$ et $A_{\text{échantillon}} = 0{,}387$ :

$$\rho(\text{RumC1}) = 5{,}00 \times \frac{0{,}387}{0{,}313}$$

$$\boxed{\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}}$$

Cette valeur est inférieure à la limite de linéarité de la méthode (10 g/L) : le dosage est donc valide.

### Q8
#### Solution

La concentration en masse est la masse de peptide par unité de volume :

$$m = \rho(\text{RumC1}) \times V$$

Le volume de la fraction purifiée est $V = 30\ \text{mL}$, soit $0{,}030\ \text{L}$ :

$$m = 6{,}18 \times 0{,}030$$

$$\boxed{m \approx 185\ \text{mg}}$$

La fraction purifiée contient donc environ 185 mg de peptide RumC1.

### Q9
#### Solution

La souche *R. gnavus* cultivée dans des conditions identiques produit 10 mg de peptide RumC1, tandis que la stratégie par *E. coli* permet d'en obtenir environ 185 mg. Le rapport des masses vaut :

$$\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} = \frac{185}{10}$$

$$\boxed{\frac{m_{\text{E. coli}}}{m_{\text{R. gnavus}}} \approx 18{,}5}$$

La stratégie choisie par les chercheurs est donc nettement plus efficace que la culture directe de *R. gnavus* : à volume de culture identique, elle fournit une quantité de peptide environ dix-huit fois supérieure. Ce résultat confirme l'intérêt du choix d'*E. coli* et valide le procédé de production in vitro.

### Q10
#### Solution

Logigramme des étapes de la démarche, de l'amplification du gène à la quantification du peptide :

```text
[ADN génomique de R. gnavus]
             │
             │ PCR avec des amorces portant un site SmaI
             ▼
[gène rumC1 amplifié, flanqué de deux sites SmaI]
             │
             │ digestion par SmaI
             ▼
[insert rumC1]        [plasmide pETM-40 digéré par SmaI]
             └──────────────┬──────────────┘
                            │ ligation
                            ▼
[plasmide recombinant pETM-40-rumC1]
                            │
                            │ transformation
                            ▼
[bactéries E. coli transformées]
                            │
                            │ sélection sur milieu à la kanamycine
                            ▼
[clones résistants à la kanamycine]
                            │
                            │ criblage : colonies non fluorescentes
                            ▼
[clone recombinant retenu]
                            │
                            │ culture en milieu LB, 37 °C, aérobiose
                            ▼
[biomasse bactérienne]
                            │
                            │ extraction du peptide
                            ▼
[fraction peptidique brute]
                            │
                            │ purification
                            ▼
[fraction purifiée de RumC1 (30 mL)]
                            │
                            │ dosage du biuret
                            ▼
[quantification : ρ ≈ 6,18 g/L, m ≈ 185 mg]
```

Les étapes situées avant la transformation (amplification, digestion, ligation) construisent le plasmide recombinant ; la production proprement dite commence avec la culture du clone recombinant, puis se poursuit par l'extraction, la purification et la quantification.

**4. Vérification de l'effet antibactérien du peptide RumC1 sur différentes souches bactériennes**

### Q11
#### Solution

La concentration minimale inhibitrice (CMI) est la plus faible concentration d'agent antibactérien qui inhibe totalement la croissance visible après 24 à 48 h à 37 °C. Dans le tableau du document 4, la croissance est notée « + » et l'absence de croissance « − ». Pour chaque souche, on cherche la plus faible concentration pour laquelle la croissance est absente.

| Souche | CMI (µmol·L⁻¹) |
|---|---|
| *Clostridium difficile* (Gram +) | 6,25 |
| *Enterococcus faecalis* (Gram +) | 12,5 |
| *Staphylococcus aureus* (Gram +) | 25 |
| *Pseudomonas aeruginosa* (Gram −) | > 100 (non atteinte) |
| *Salmonella enterica* (Gram −) | > 100 (non atteinte) |

Pour *C. difficile*, la croissance est absente à 6,25 µmol·L⁻¹ et présente à 3,125 µmol·L⁻¹ : la CMI vaut 6,25 µmol·L⁻¹. Pour *E. faecalis*, elle vaut 12,5 µmol·L⁻¹ ; pour *S. aureus*, 25 µmol·L⁻¹. Pour *P. aeruginosa* et *S. enterica*, la croissance est présente à toutes les concentrations testées, y compris 100 µmol·L⁻¹ : la CMI n'est pas atteinte et dépasse 100 µmol·L⁻¹.

Une molécule est qualifiée d'antibactérienne vis-à-vis d'une souche si sa CMI est inférieure ou égale à 25 µmol·L⁻¹. RumC1 est donc actif sur *C. difficile*, *E. faecalis* et *S. aureus*, mais pas sur *P. aeruginosa* ni *S. enterica*.

### Q12
#### Solution

Les trois souches sensibles à RumC1 (*C. difficile*, *E. faecalis*, *S. aureus*) sont des bactéries à Gram positif. Les deux souches insensibles (*P. aeruginosa* et *S. enterica*) sont des bactéries à Gram négatif.

Un agent antibactérien à spectre large agit à la fois sur les bactéries Gram + et Gram −. RumC1 n'agit que sur les bactéries Gram + et reste sans effet sur les Gram − : son spectre d'action est donc **étroit**.

$$\boxed{\text{RumC1 présente un spectre d'action étroit, limité aux bactéries Gram +}}$$

**5. Étude de l'utilisation possible in vivo du peptide RumC1 en thérapeutique**

### Q13
#### Solution

Le document 5 mesure la viabilité de cellules intestinales et gastriques en présence de concentrations croissantes de RumC1 ; la survie est considérée comme satisfaisante au-delà de 80 %.

La lecture du graphique consiste à repérer, pour chaque type cellulaire, la concentration à partir de laquelle la viabilité descend sous le seuil de 80 %. Les courbes restent au-dessus de ce seuil dans la gamme des concentrations actives (CMI inférieure ou égale à 25 µmol·L⁻¹) : aux concentrations nécessaires à l'activité antibactérienne, la viabilité des cellules intestinales et gastriques reste satisfaisante.

RumC1 n'exerce donc pas d'effet toxique notable sur les cellules intestinales et gastriques aux doses thérapeutiques envisagées. La condition d'absence de toxicité pour le patient est remplie (lecture graphique à confirmer sur le document original, voir la revue).

### Q14
#### Solution

Chaque expérience du document 6 reproduit les conditions physico-chimiques d'un compartiment du tube digestif.

- **Expérience 1** : pepsine, pH 2,0, 37 °C, 2 h. La pepsine est une enzyme sécrétée dans l'estomac ; le pH 2,0 correspond à l'acidité gastrique ; 37 °C est la température corporelle ; la durée de 2 h représente le temps de séjour gastrique. Cette expérience reproduit donc les conditions de l'estomac.
- **Expérience 2** : pancréatine, pH 7,3, 37 °C, 2 h. La pancréatine est un mélange d'enzymes sécrétées par le pancréas et libérées dans l'intestin grêle ; le pH 7,3 correspond au pH neutre de l'intestin ; 37 °C est la température corporelle ; la durée de 2 h représente le temps de transit intestinal. Cette expérience reproduit donc les conditions de l'intestin grêle.

Le choix de ces conditions est pertinent : il couvre les deux principaux compartiments du tube digestif, avec leurs enzymes, leur pH et leur température, et permet de vérifier si RumC1 conserve son activité antimicrobienne lors de son passage dans l'appareil digestif.

### Q15
#### Solution

Après 2 h d'incubation en présence de pepsine à pH 2,0 (expérience 1) comme en présence de pancréatine à pH 7,3 (expérience 2), l'activité antimicrobienne résiduelle du peptide RumC1 est de 100 %.

Cela signifie que RumC1 n'est pas inactivé par les conditions acides de l'estomac ni par les enzymes protéolytiques du tube digestif : il conserve intégralement son activité antibactérienne après passage dans les conditions gastriques et intestinales.

$$\boxed{\text{RumC1 résiste aux conditions du tube digestif et y conserve son activité}}$$

Le peptide peut donc être administré par voie orale et rester actif dans le tube digestif, ce qui est compatible avec le traitement d'infections digestives. La condition d'activité effective dans le tube digestif est remplie ; associée à l'absence de toxicité (Q13), elle fait de RumC1 un candidat thérapeutique prometteur. Ces résultats sont obtenus in vitro et devront être confirmés in vivo.

## Partie II — Question de synthèse

### Q16
#### Solution

L'antibiorésistance est un phénomène mondial en constante augmentation : l'OMS alerte sur le risque de 10 millions de décès par an à l'horizon 2050. L'usage excessif des antibiotiques, notamment en élevage, accélère l'apparition de bactéries résistantes. Une nouvelle réglementation européenne sur le recours aux antibiotiques dans les élevages vise à limiter ce phénomène. En quoi cette réglementation est-elle un levier utile pour réduire l'antibiorésistance ?

**I. La réglementation agit sur les causes de l'antibiorésistance en élevage**

Le document 7 rappelle que l'usage excessif des antibiotiques en élevage accélère l'apparition de résistances. La nouvelle législation européenne limite fortement le recours aux antibiotiques dans les élevages : les médicaments vétérinaires ne doivent plus servir à améliorer la performance ou à compenser le non-respect des bonnes pratiques d'élevage. Autrement dit, l'usage non thérapeutique, qui exerce une pression de sélection permanente sur les bactéries, est interdit. En réduisant l'exposition des animaux aux antibiotiques, la réglementation réduit la pression de sélection qui favorise l'émergence et la multiplication des bactéries résistantes. Le plan Écoantibio illustre cette logique : il vise à maintenir la baisse de l'exposition des animaux aux antibiotiques, et les résultats montrent une diminution de 10,9 % de l'exposition globale entre 2018 et 2019.

**II. Elle limite la transmission des bactéries résistantes à l'homme**

Le document du ministère de l'Agriculture souligne que l'antibiorésistance est un problème commun à l'être humain et à l'animal : la résistance peut se propager dans l'environnement, être transmise à d'autres bactéries et être à l'origine de résistances croisées. Le risque pour la santé humaine existe par voie de contamination alimentaire ou par contact direct avec des animaux contaminés. La nouvelle réglementation européenne vise précisément à exclure les bactéries résistantes de l'alimentation humaine et impose que les denrées alimentaires importées respectent les normes de l'UE, notamment l'interdiction d'utiliser des antibiotiques pour favoriser la croissance des animaux. En empêchant les bactéries résistantes d'atteindre le consommateur par la chaîne alimentaire, la réglementation protège la santé humaine. Elle s'inscrit ainsi dans une approche « une seule santé », qui relie santé animale, santé humaine et environnement.

**III. Elle préserve les antibiotiques critiques pour la médecine humaine**

Le document de l'ANSES rappelle que certains antibiotiques, dits critiques, sont particulièrement importants en médecine humaine : ils constituent une alternative, parfois la seule, aux antibiotiques auxquels les bactéries sont devenues résistantes. La nouvelle législation confie à la Commission européenne le pouvoir de sélectionner les antimicrobiens qui devront être réservés aux traitements humains. En réservant ces molécules à la médecine humaine et en limitant leur usage vétérinaire, la réglementation préserve leur efficacité pour le traitement des infections humaines. Les résultats du plan Écoantibio confirment l'efficacité de cette approche : l'exposition aux antibiotiques d'importance critique a diminué de 86,0 % pour les fluoroquinolones et de 94,1 % pour les céphalosporines de dernières générations par rapport à 2013.

**Conclusion**

La nouvelle réglementation sur l'usage des antibiotiques dans les élevages est un levier essentiel contre l'antibiorésistance : elle supprime les usages non thérapeutiques qui favorisent l'émergence de résistances, elle limite la transmission des bactéries résistantes à l'homme par l'alimentation et le contact, et elle préserve les antibiotiques critiques pour la médecine humaine. Les résultats du plan Écoantibio montrent que cette action réglementaire produit des effets mesurables. Elle doit toutefois être complétée par la surveillance, la formation des éleveurs et des prescripteurs, la recherche d'alternatives aux antibiotiques — comme les peptides antimicrobiens tels que RumC1 — et une coordination internationale, car l'antibiorésistance ne connaît pas les frontières.

## Bilan

**Méthodes à retenir**

- **Comparer deux procédés** : dresser un tableau critère par critère (milieu, atmosphère, température, coût, vitesse de croissance) et conclure sur les critères imposés (Q1, Q3).
- **Déterminer une vitesse spécifique de croissance** : en phase exponentielle, $\ln N = \ln N_0 + \mu t$ ; µ est la pente de la partie linéaire de la courbe $\ln N = f(t)$ (Q2).
- **Clonage** : amplification avec des sites de restriction, digestion par la même enzyme, ligation, transformation, sélection par un gène de résistance, criblage par inactivation insertionnelle d'un gène rapporteur (Q4–Q6).
- **Dosage colorimétrique** : appliquer l'équation aux grandeurs du biuret, vérifier la limite de linéarité, puis convertir une concentration en masse en masse par le volume (Q7–Q8).
- **Évaluer un rendement** : comparer les masses obtenues dans les mêmes conditions et exprimer le rapport (Q9).
- **Déterminer une CMI** : chercher la plus faible concentration inhibant totalement la croissance visible ; en déduire le spectre d'action à partir de la coloration de Gram (Q11–Q12).
- **Interpréter un test de cytotoxicité** : comparer la viabilité au seuil de 80 % aux concentrations actives (Q13).
- **Justifier un protocole** : associer chaque paramètre (enzyme, pH, température, durée) aux conditions physiologiques de l'organe étudié (Q14).
- **Question de synthèse** : organiser la réponse en parties argumentées, chaque argument appuyé sur un document précis (Q16).

**Résultats numériques**

$\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}$ pour *E. coli* ; $\rho(\text{RumC1}) \approx 6{,}18\ \text{g}\cdot\text{L}^{-1}$ ; $m \approx 185\ \text{mg}$ ; rapport *E. coli*/*R. gnavus* $\approx 18{,}5$ ; CMI : 6,25 µmol·L⁻¹ (*C. difficile*), 12,5 µmol·L⁻¹ (*E. faecalis*), 25 µmol·L⁻¹ (*S. aureus*), supérieure à 100 µmol·L⁻¹ (*P. aeruginosa*, *S. enterica*).

**Pré-requis à revoir**

Croissance bactérienne et milieux de culture ; transformation génétique et plasmides ; enzymes de restriction et ligation ; sélection et criblage ; dosage des protéines ; CMI et spectre d'action ; coloration de Gram ; physiologie de la digestion ; antibiorésistance et approche « une seule santé ».

**Limites**

La courbe de croissance (document 1b), le graphique de viabilité (document 5) et le tableau des conditions digestives (document 6a) sont des images non exploitables en texte. Les valeurs qui en dépendent ($\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}$ ; viabilité supérieure à 80 % aux concentrations actives) sont des lectures attendues, à confirmer sur le document original ; la méthode et le raisonnement restent valables.
