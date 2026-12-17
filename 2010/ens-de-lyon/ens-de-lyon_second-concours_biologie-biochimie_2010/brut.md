# ENS de Lyon Second concours — Biologie-biochimie 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Autour de Ret » dure trois heures, sans document ni calculatrice. La partie I (45 min) demande un exposé concis et illustré sur la transduction des signaux extracellulaires. La partie II (2 h 15) étudie le récepteur Ret, de la cartographie génétique du syndrome MEN2 à l’analyse de la signalisation et du développement du système nerveux entérique. Les 17 questions et les figures sont lues dans le PDF scanné de l’épreuve.

## Partie I — La transduction des signaux extracellulaires

### Q1

#### Solution

Une cellule cible traduit un signal extracellulaire en une réponse grâce à un récepteur. La liaison du ligand change l’état du récepteur, ce qui modifie des activités dans la cellule. La réponse dépend à la fois du récepteur exprimé et des effecteurs disponibles. Comment cette organisation permet-elle de convertir un signal en réponses de nature et de durée différentes ?

**Reconnaître le signal.** Un ligand hydrophile, comme l’adrénaline, est reconnu à la surface cellulaire. À la jonction neuromusculaire, l’acétylcholine ouvre le canal cationique de son récepteur nicotinique. Le courant net entrant dépolarise la membrane et peut déclencher un potentiel d’action musculaire. Un ligand lipophile tel que le cortisol traverse la membrane, se lie à un récepteur intracellulaire et favorise son action dans le noyau sur la transcription de gènes cibles.

**Relayer et amplifier le signal.** Dans le muscle squelettique, le récepteur β-adrénergique activé stimule la protéine Gs en favorisant l’échange du GDP contre du GTP sur sa sous-unité α. Celle-ci stimule l’adénylate cyclase, qui produit de l’AMPc à partir d’ATP. L’AMPc active la protéine kinase A (PKA). Par une cascade de phosphorylations, la PKA active la phosphorylase kinase, qui active la glycogène phosphorylase et stimule la glycogénolyse. La synthèse de nombreuses molécules d’AMPc et l’action de chaque kinase sur plusieurs substrats amplifient le signal.

Le récepteur membranaire de l’EGF illustre une autre voie. La fixation du facteur de croissance favorise la dimérisation du récepteur et la phosphorylation croisée de ses tyrosines cytosoliques. Des protéines de relais se fixent sur certains de ces sites et activent Ras par échange GDP–GTP. La cascade Raf–MEK–ERK qui suit peut modifier l’activité de facteurs de transcription et favoriser l’entrée en prolifération.

```text
Extracellulaire     adrénaline                     EGF
                        ↓                           ↓
Membrane            récepteur β                 dimère d’EGFR
                        ↓                           ↓
Cytosol             Gs → cyclase → AMPc → PKA    pTyr → Ras-GTP → ERK
                        ↓                           ↓
Réponse             glycogénolyse                transcription de gènes cibles
```

**Ajuster la durée.** L’acétylcholinestérase hydrolyse le médiateur à la synapse. Dans la voie β-adrénergique, l’hydrolyse du GTP inactive Gs, une phosphodiestérase hydrolyse l’AMPc et des phosphatases inversent les phosphorylations. La cellule peut ainsi revenir à son état basal. **La nature du récepteur et celle des relais déterminent ensemble la spécificité, l’amplitude et la durée de la réponse.**

## Partie II — Caractérisation et fonctions de la protéine Ret

## A. Étude génétique : transmission du syndrome néoplasique endocrinien multiple de type 2 (MEN2)

### Q2

#### Solution

La figure 1 montre des femmes et des hommes atteints dans des générations successives, avec des transmissions de père à fils. L’hypothèse la plus simple est une **transmission autosomique dominante**. En notant $M$ l’allèle de prédisposition et $m$ l’allèle usuel, un individu sain est $m/m$ dans le modèle à pénétrance complète. Un individu atteint est $M/m$ ou théoriquement $M/M$. Un atteint qui a un parent ou un enfant sain est nécessairement $M/m$ dans ce modèle.

### Q3

#### Solution

Dans le Southern blot de la figure 2, seules sont visibles les bandes des fragments qui s’hybrident à la sonde IRBP. Une carte compatible avec les tailles observées est celle d’un site BglII supplémentaire sur l’allèle B. La sonde reconnaît une portion d’IRBP située sur les 4,3 kb communs. Le site polymorphe peut être dessiné de l’autre côté de la région reconnue sans modifier la lecture du gel.

```text
                    4,3 kb                 2,0 kb
              ├──────────────────────┤─────────────┤
Allèle A      |────[région IRBP]───────────────────|  6,3 kb détectés
Allèle B      |────[région IRBP]─────|─────────────|  4,3 kb détectés
              | : site BglII
```

L’écart de longueur peut aussi s’expliquer par une insertion ou une délétion entre sites. Les pistes 1 et 3 montrent A et B. Les pistes 2, 4 et 5 montrent uniquement A, avec un signal plus intense. **Les génotypes sont AB pour 1 et 3, AA pour 2, 4 et 5.**

### Q4

#### Solution

Dans la figure 3, les atteints de génération II sont AB. Pour déterminer quel allèle ils transmettent avec la prédisposition, on examine leurs enfants avec un conjoint AA. Les enfants atteints sont AA et ont reçu A du parent atteint. Les enfants sains AB ont reçu B de ce même parent. **Dans ces transmissions informatives, l’allèle de prédisposition est en phase avec A chez les parents atteints de génération II.**

En supposant des transmissions sans recombinaison, le grand-père atteint est **AA** et la grand-mère saine **AB** au marqueur. Les enfants atteints ont reçu A du père avec la prédisposition et B de la mère. La fille saine AA a reçu l’autre chromosome paternel, également marqué A, et un A maternel. Un grand-père AB et une grand-mère AB restent compatibles si une recombinaison a transmis A avec l’allèle sain du père à la fille saine. Avec un grand-père AB et une grand-mère AA, il faudrait des recombinaisons répétées dans les transmissions informatives vers la troisième génération pour rendre compte du profil observé.

La coségrégation indique une **liaison génétique avec le marqueur IRBP du chromosome 10**, situé en 10q21.1. Des individus sains et atteints partagent des génotypes au marqueur. La cartographie oriente donc la recherche vers la région liée. L’énoncé identifie ensuite RET comme le gène impliqué.

## B. Études des mutations de RET

### Q5

#### Solution

```text
Extérieur      N — domaine de surface (exons 1–9) — région à Cys (10–11)
                                                        │
Membrane plasmique                           segment hydrophobe (12)
                                                        │
Cytosol                                domaine tyrosine kinase (13–16) — C
```

Le segment hydrophobe permet un ancrage par une traversée de la bicouche. Le domaine N-terminal reçoit un signal extracellulaire et le domaine catalytique cytosolique peut phosphoryler des résidus tyrosine. **Ret a l’architecture d’un récepteur transmembranaire à activité tyrosine kinase.**

### Q6

#### Solution

On suit la flèche 5′ vers 3′ de haut en bas, à partir de la ligne pointillée. Les triplets sauvages lus dans les deux fenêtres de la figure 4 sont `5′-AAG TGC TTC TGC-3′` à gauche et `5′-GAG CTG TGC CGC-3′` à droite. Un G isolé est visible à gauche après le dernier triplet. Les doubles bandes au rang muté superposent le signal des deux allèles chez des individus hétérozygotes.

| Famille | Base supplémentaire au rang muté | Triplet d’ADN mutant | Effet d’après le code génétique |
|---|---|---|---|
| 2A.1 | G au niveau du T initial du premier `TGC` du panneau gauche | `GGC` | Cys → Gly |
| 2A.2 | C au niveau du G central du `TGC` du panneau droit | `TCC` | Cys → Ser |
| 2A.3 | A au niveau du même G | `TAC` | Cys → Tyr |

**Chaque substitution est faux-sens et fait perdre une cystéine extracellulaire.** La perte de son thiol peut rompre l’appariement d’un pont disulfure intramoléculaire. La cystéine partenaire libérée pourrait alors former un pont disulfure avec une autre molécule de Ret et favoriser l’activation du récepteur.

### Q7

#### Solution

Les exons 15 et 16 codent une partie du domaine tyrosine kinase intracellulaire. Leurs mutations peuvent modifier l’activité catalytique, sa régulation ou les substrats reconnus. **Une hypothèse pour MEN2B est un gain d’activité basale de la kinase**, même en l’absence de stimulation du domaine extracellulaire. Les expériences fonctionnelles permettent d’évaluer cette hypothèse.

## C. Étude fonctionnelle de la protéine Ret

## C.1 — Observation de cellules exprimant la protéine Ret sauvage ou mutée

### Q8

#### Solution

Dans la figure 5, les boîtes 2A et 2B présentent de nombreux foyers denses après 14 jours. Les cellules exprimant Ret sauvage ou ayant reçu le vecteur vide restent pour l’essentiel en monocouche. **L’expression de chacune des formes mutées suffit à induire un phénotype de transformation dans cette culture**, compatible avec une perte de l’inhibition de croissance par contact. Les foyers sont plus marqués dans la boîte 2A montrée. Les images établissent un effet qualitatif dans ce système de culture.

## C.2 — Analyse des protéines Ret à l’aide d’un anticorps spécifique

### Q9

#### Solution

Le panneau réducteur de la figure 6 vérifie que les trois formes de Ret sont présentes et détectées par l’anti-Ret dans la même gamme de masses apparentes, vers 155–175 kDa. Un pont disulfure est une liaison covalente S–S produite par l’oxydation des thiols de deux cystéines. Le β-mercaptoéthanol réduit le pont et restitue les deux thiols, ce qui sépare les chaînes lorsque le pont était intermoléculaire.

La bande haute, de l’ordre de 330 kDa, apparaît dans la piste MEN2A en condition non réductrice. Elle disparaît après réduction. Sa masse est proche du double de celle d’une chaîne Ret. **Le résultat suggère un dimère de Ret MEN2A relié par pont disulfure.** La perte d’une cystéine du domaine extracellulaire peut laisser un thiol disponible pour une liaison entre deux récepteurs et favoriser leur activation en l’absence de ligand ajouté.

### Q10

#### Solution

Dans la figure 7, l’anti-Ret détecte des quantités du même ordre de Ret sauvage et des trois protéines mutées. Le témoin non transfecté reste au niveau du fond. À la hauteur de Ret, l’anti-phosphotyrosine révèle les formes MEN2A.1, MEN2A.2 et MEN2B. Ret sauvage présente un signal comparable au fond dans ces conditions. **Les formes mutées présentent une phosphorylation accrue sur tyrosine sans stimulation spécifique rapportée**, ce qui indique une activation constitutive de la signalisation par Ret. Une autophosphorylation est cohérente avec l’activité tyrosine kinase du récepteur.

## C.3 — Analyse des protéines Shc

### Q11

#### Solution

Dans la figure 8, l’anti-Shc détecte des quantités comparables des isoformes p52 et p46 dans toutes les pistes. L’anti-phosphotyrosine montre un faible signal basal, surtout en p52, dans le témoin et avec Ret sauvage. Les formes mutées augmentent le signal aux positions des deux isoformes. **Les formes MEN2 activent la voie en aval de Ret jusqu’à la phosphorylation de Shc.** La figure établit un effet sur ce relais dans les cellules transfectées.

### Q12

#### Solution

En haut de la figure 9, l’immunoprécipitation anti-Ret récupère les quatre formes de Ret transfectées, y compris celles portant Y1062F. Le témoin T− reste au niveau du fond pour Ret. L’immunoprécipitation anti-Shc récupère Shc dans les cinq conditions. Ces contrôles valident la récupération de chacune des protéines ciblées.

En A en bas, Shc coprécipite avec Ret C634R et Ret M918T lorsqu’ils portent la tyrosine 1062. Le signal retombe au niveau du témoin quand cette tyrosine est remplacée par une phénylalanine. Ce remplacement conserve un cycle aromatique et supprime le groupement hydroxyle phosphorylable. **Dans Ret sauvage activé, Tyr1062 constitue vraisemblablement un site de recrutement de Shc après phosphorylation.** La coprécipitation révèle une association au sein d’un complexe.

En B en bas, le signal anti-phosphotyrosine aux masses de Shc est détecté avec C634R et M918T. Il retombe au niveau du témoin avec les doubles mutants Y1062F alors que Shc est bien récupérée. **Tyr1062 est donc requise pour la forte phosphorylation de Shc observée en présence des mutants étudiés.**

## C.4 — Ret et transcription

### Q13

#### Solution

Le témoin T− reçoit le rapporteur NGFI-CAT seul, et son activité CAT est fixée à 1 unité relative. Dans la figure 10, Ret sauvage donne un signal voisin du basal, C634R environ 26 unités et C634R/Y1062F environ 2 à 3 unités. Le promoteur de NGFI commande ici la production de CAT. **C634R active fortement le promoteur de NGFI et l’essentiel de cette activation dépend de Tyr1062.** Ce résultat relie le site de recrutement de Shc à une réponse transcriptionnelle, compatible avec un relais par Shc.

### Q14

#### Solution

Le modèle suivant relie le mode d’activation de Ret, les phosphorylations et les réponses cellulaires observées.

```text
Sauvage : ligand de la famille du GDNF → complexe récepteur → rapprochement de Ret
MEN2A   : perte d’une Cys extracellulaire → dimère covalent de Ret
MEN2B   : mutation du domaine kinase     → activation de Ret
                                          ↓
                      activité tyrosine kinase de Ret et phosphorylation
                                          ↓
                   Tyr1062 phosphorylée → recrutement et phosphorylation de Shc
                                          ↓
                             relais intracellulaires vers le noyau
                                          ↓
                           expression de gènes de réponse au signal
```

Pour Ret sauvage, le signal extracellulaire commande l’activation. La dimérisation favorise la phosphorylation croisée des récepteurs. Dans MEN2A, le dimère à pont disulfure fournit un mécanisme d’activation constitutive. Dans MEN2B, l’altération de la kinase rend compte de l’activation sans dimère covalent détectable. Le rapporteur NGFI-CAT illustre la réponse transcriptionnelle avec C634R. **Dans les cultures, les mutants MEN2A et MEN2B forment des foyers de transformation.**

## D. Ret et maladie de Hirschsprung

### Q15

#### Solution

Dans la figure 11, le côlon sauvage présente un maillage marqué à l’acétylcholinestérase dans les régions B, C et D. Chez le mutant S697A (sérine 697 remplacée par une alanine), le réseau est encore visible près du cæcum (F), devient plus lâche en G et disparaît comme maillage régulier dans la région distale H, où demeurent quelques traits marqués. **Le profil est compatible avec un défaut d’innervation ganglionnaire surtout distal.** Ce déficit perturbe la coordination des contractions et du relâchement de la paroi. Il peut provoquer un obstacle fonctionnel, l’accumulation du contenu en amont et les symptômes de distension, de constipation ou d’occlusion.

### Q16

#### Solution

Dans la figure 12, le tissu clair s’étend hors du contour initial de l’explant sauvage, principalement vers les billes de GDNF. Avec S697A, l’extension reste limitée au voisinage de l’explant et n’atteint pas les billes. Les cellules claires pourraient être des précurseurs des neurones entériques issus des crêtes neurales, qui quittent l’explant et migrent dans le gel. **Ret sauvage participe à la réponse au GDNF et favorise la migration et la colonisation de l’intestin embryonnaire par ces précurseurs.** L’identité précise des cellules et la part respective de la migration, de la prolifération et de la survie restent à établir.

### Q17

#### Solution

```text
RET code un récepteur membranaire à activité tyrosine kinase.
│
├─ Ret sauvage et signal GDNF
│  → réponse des précurseurs entériques issus des crêtes neurales
│  → colonisation du côlon jusque dans sa partie distale
│  → formation des plexus ganglionnaires → motricité coordonnée
│
├─ MEN2 : prédisposition dominante liée au marqueur IRBP (chromosome 10)
│  ├─ MEN2A : mutation de Cys → dimérisation covalente
│  ├─ MEN2B : mutation de la kinase → activation constitutive
│  ├─ Signalisation : phosphorylations de Ret et de Shc, recrutement via Tyr1062
│  ├─ Réponse transcriptionnelle mesurée pour C634R
│  └─ Foyers de transformation en culture avec les deux types de mutants
│
└─ Hirschsprung, modèle Ret S697A
   → faible extension des cellules vers le GDNF dans l’explant
   → colonisation distale insuffisante proposée
   → déficit du réseau ganglionnaire distal → obstacle fonctionnel au transit
```

La branche développementale relie les figures 11 et 12. Dans la branche MEN2, l’activité du rapporteur NGFI-CAT a été mesurée avec le mutant C634R et sa variante Y1062F. **Les mutations MEN2 étudiées entraînent un gain de signalisation en condition basale. S697A entraîne un déficit de la fonction développementale de Ret dans le modèle étudié.**

## Bilan

L’étude familiale situe la prédisposition MEN2 à proximité d’un marqueur du chromosome 10. Les expériences en culture relient l’activation de mutants de Ret à la phosphorylation de Ret et de Shc ainsi qu’à une réponse transcriptionnelle. Le modèle Hirschsprung montre l’importance de Ret dans la formation du réseau nerveux entérique distal.
