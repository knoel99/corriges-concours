# Bac technologique ST2S — Épreuves écrites de spécialité hors mathématiques — 24-2scbphme1v1-0 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0929aaf56bbb3dfc32c2fc0b274f4135eb621431#diff-74dab68efb5b275a38ceb0804ca897b7bf1c048ba34bdc0dd3bb6f90a1d73ab4) |

## Présentation du sujet

Cette épreuve de chimie, biologie et physiopathologie humaines du 19 juin 2024 dure quatre heures, pour un coefficient total de 16. Elle étudie la **maladie cœliaque**, une maladie auto-immune de l’intestin grêle déclenchée par le gluten chez des personnes prédisposées.

- **Chimie (une heure, coefficient 3).** Le premier exercice traite d’un titrage de la vitamine C par le diiode. Le second relie structure du cholestérol, traitements et mesure Doppler de la vitesse du sang. Les deux exercices sont indépendants.
- **Biologie et physiopathologie humaines (trois heures, coefficient 13).** Le cas de monsieur X relie quatre notions du programme. La réponse immunitaire humorale permet d’interpréter le test ELISA. L’organisation de l’intestin grêle explique la malabsorption. La régulation de la glycémie et la cancérogenèse éclairent deux complications possibles.

Les définitions, les légendes et les calculs directs se traitent rapidement. Les questions les plus longues demandent de justifier une conclusion à partir de plusieurs données, en particulier l’encadrement de la vitesse Doppler, le schéma de régulation et la comparaison des peptides. Le sujet prévoit **deux copies séparées**. Réserver du temps pour reporter les réponses et les cinq signes sur le document 6C, page 17, à joindre à la copie de BPH.

## Partie Chimie — Des conséquences de la maladie cœliaque

## Exercice 1 — Vitamine C et maladie cœliaque (10 points)

La réaction d’oxydoréduction fournit le rapport entre les quantités de matière à l’équivalence. Le titrage permet ainsi de mesurer une masse dans le prélèvement et de la comparer à une valeur de référence.

### Q1

> [!INDICATION]
> Repérer l’acide ascorbique dans les couples fournis. Dans quel ordre l’énoncé présente-t-il les deux espèces d’un couple ?

#### Solution

Dans un couple oxydant/réducteur, l’oxydant capte des électrons et le réducteur en cède. La vitamine C, $\mathrm{C_6H_8O_6}$, est la seconde espèce du couple $\mathrm{C_6H_6O_6/C_6H_8O_6}$ donné dans l’énoncé. **C’est le réducteur du dosage.**

L’équation du dosage montre que la vitamine C se transforme en $\mathrm{C_6H_6O_6}$. Elle cède deux électrons au diiode, qui forme deux ions iodure $\mathrm{I^-}$.

### Q2

> [!INDICATION]
> Relever quelle solution est ajoutée progressivement et où le protocole place le prélèvement et l’empois d’amidon.

#### Solution

```text
Support avec pince ── Burette graduée
                       │ Solution de diiode I₂
                       │ Espèce titrante, C₁ connue
                    Robinet
                       ↓ Ajout progressif
                      | |
                     /   \   Erlenmeyer
                    /_____\  10,0 mL de jus de citron filtré
                             + quelques gouttes d’empois d’amidon
                             Vitamine C C₆H₈O₆, espèce titrée
```

La burette permet de mesurer le volume de solution de diiode versé. On agite le contenu de l’erlenmeyer pour homogénéiser le mélange à mesure que l’on ajoute le titrant.

> [!METHODE]
> Légender le matériel, le contenu de chaque récipient et les espèces qui réagissent. La solution de diiode contient l’espèce titrante et le jus de citron contient l’espèce titrée.

### Q3

> [!INDICATION]
> Utiliser les coefficients de la réaction support pour formuler la condition sur les quantités de réactifs.

#### Solution

À l’équivalence, **le titrant a été ajouté dans les proportions stœchiométriques de la réaction avec la quantité initiale du réactif titré**. Lorsque la réaction est totale, les deux réactifs sont alors consommés. Dans ce dosage, le rapport stœchiométrique est de un pour un.

> [!PIEGE]
> La condition porte sur les quantités de matière. Le volume nécessaire dépend aussi de la concentration du titrant.

### Q4

> [!INDICATION]
> À quel moment le diiode ajouté peut-il rester dans l’erlenmeyer après agitation ? Relire les deux couleurs de l’indicateur dans le document 1.

#### Solution

Tant qu’il reste de la vitamine C, elle réagit avec le diiode ajouté. L’empois d’amidon demeure incolore après agitation. Dès qu’une petite quantité de diiode subsiste en excès, elle colore l’amidon. **Le passage de l’incolore au bleu foncé persistant** marque expérimentalement l’équivalence.

> [!PIEGE]
> Une coloration locale peut apparaître au point de chute d’une goutte. Pour reconnaître le virage, vérifier que la coloration subsiste après avoir agité le mélange.

### Q5

> [!INDICATION]
> Déterminer la quantité de diiode ajoutée au virage à partir de sa concentration et du volume versé.

> [!INDICATION]
> Employer les coefficients de l’équation pour passer de la quantité de diiode à celle de vitamine C. Ramener le volume en litres.

#### Solution

La quantité de matière d’un soluté dans un volume $V$ de solution de concentration molaire $C$ se calcule avec la relation suivante.

$$n = CV$$

L’équation du dosage attribue le même coefficient au diiode et à l’acide ascorbique. La quantité de diiode versée à l’équivalence est donc égale à la quantité initiale $n_0$ de vitamine C dans le prélèvement de 10,0 mL.

$$n_0 = C_1 V_{\mathrm E}$$

On utilise $V_{\mathrm E}=9{,}0\times10^{-3}\ \mathrm L$ avec $C_1$ en mol·L⁻¹.

$$n_0 = (2{,}5\times10^{-3}\ \mathrm{mol\cdot L^{-1}})(9{,}0\times10^{-3}\ \mathrm L)$$

Le produit vaut $2{,}25\times10^{-5}\ \mathrm{mol}$ avant arrondi. Les données du calcul comportent deux chiffres significatifs.

$$\boxed{n_0 \simeq 2{,}3\times10^{-5}\ \mathrm{mol}}$$

### Q6

> [!INDICATION]
> La masse molaire donne la masse d’une mole. Choisir une opération qui transforme une quantité de matière en masse.

#### Solution

On multiplie la quantité de matière par la masse molaire de la vitamine C.

$$m_0 = n_0 M$$

$$m_0 = (2{,}25\times10^{-5}\ \mathrm{mol})(176\ \mathrm{g\cdot mol^{-1}})$$

Les moles se simplifient et le calcul donne $3{,}96\times10^{-3}\ \mathrm g$. Un gramme contient 1 000 mg, ce qui conduit à

$$\boxed{m_0 \simeq 4{,}0\ \mathrm{mg}}$$

C’est la masse de vitamine C dans **10,0 mL** du jus dosé.

### Q7

> [!INDICATION]
> Ramener les deux masses au même volume. Repérer ensuite à quel moment le jus du document 2 a été analysé.

#### Solution

Pour comparer au résultat de Q6, on ramène les 53 mg de vitamine C du document 2 à un volume dix fois plus petit.

$$m_{\mathrm{ref}} = 53\ \mathrm{mg}\times\frac{10{,}0\ \mathrm{mL}}{100\ \mathrm{mL}}$$

$$m_{\mathrm{ref}} = 5{,}3\ \mathrm{mg}$$

**À volume égal, le jus dosé contient moins de vitamine C** que le jus de référence, environ 4,0 mg contre 5,3 mg. La valeur de référence concerne du jus fraîchement pressé. Une exposition du jus dosé à l’air a pu oxyder une partie de l’acide ascorbique avant le titrage.

### Q8

> [!INDICATION]
> Déterminer combien de portions de 100 mL, à la teneur indiquée par le document 2, apportent la masse cherchée.

#### Solution

Pour un jus de composition homogène, la masse de vitamine C est proportionnelle au volume de jus. Le volume de référence $V_{100}=100\ \mathrm{mL}$ apporte une masse $m_{100}=53\ \mathrm{mg}$. On cherche le volume $V$ correspondant à la masse $m$ du comprimé.

$$V = V_{100}\frac{m}{m_{100}}$$

$$V = 100\ \mathrm{mL}\times\frac{500\ \mathrm{mg}}{53\ \mathrm{mg}}$$

$$\boxed{V \simeq 0{,}94\ \mathrm L}$$

Il faut environ 9,4 portions de 100 mL, soit presque un litre de jus. **Le volume à boire pour obtenir 500 mg de vitamine C est important.**

## Exercice 2 — Cholestérol et maladie cœliaque (10 points)

Les premiers documents portent sur les propriétés du cholestérol et ses traitements. La mesure Doppler introduit ensuite une autre question expérimentale. Il faut déterminer si la conclusion résiste à une orientation approximative de la sonde.

### Q1

> [!INDICATION]
> Repérer dans la formule topologique la partie pouvant former des liaisons hydrogène avec l’eau. Comparer sa taille à celle du squelette carboné.

#### Solution

Le cholestérol contient un groupe hydroxyle $\mathrm{-OH}$, qui peut interagir avec l’eau. Le reste de la molécule est constitué de quatre cycles carbonés et d’une chaîne hydrocarbonée, de caractère hydrophobe. **Ce vaste squelette hydrophobe domine les propriétés de la molécule**, qui est donc très peu soluble dans le plasma sanguin, riche en eau.

> [!METHODE]
> Pour expliquer la solubilité à partir d’une formule topologique, examiner l’ensemble de la structure. Un groupe polaire peut coexister avec une partie hydrophobe beaucoup plus étendue.

### Q2

> [!INDICATION]
> Suivre le devenir du cholestérol transporté par les LDL en cas d’excès, d’après le document 1.

#### Solution

Les LDL amènent le cholestérol vers les cellules. En excès, **le cholestérol transporté par les LDL peut s’accumuler dans la paroi des artères et favoriser des plaques d’athérome**. Le développement d’une plaque peut rétrécir le passage du sang dans l’artère et augmenter le risque d’accident cardiovasculaire.

### Q3

> [!INDICATION]
> Décomposer le terme « nanomédicament », puis chercher dans le document la propriété particulière de la surface des particules.

#### Solution

Un nanomédicament utilise **des particules dont les dimensions sont de l’ordre du nanomètre**. Les nanoparticules peuvent, par exemple, servir de vecteurs à une substance active. Le document 2 décrit une surface capable de se lier sélectivement aux cellules malades, ce qui cible le site d’action du médicament.

### Q4

> [!INDICATION]
> Pour chaque traitement, relever à la fois les résultats favorables, les risques ou limites et le type d’étude dont proviennent les observations.

#### Solution

| Traitement | Avantages | Inconvénient ou limite |
| --- | --- | --- |
| Statines | Traitement de référence. Au moins 27 grands essais cliniques de plus de 1 000 patients chacun étayent son efficacité et sa sécurité. | Une légère hausse de la glycémie et une faible augmentation du risque de diabète de type 2 sont rapportées. Le document juge ce risque limité au regard du bénéfice. |
| Nanocapsules | Le ciblage des cellules malades vise à limiter les effets secondaires. Des résultats préliminaires indiquent 74 % de réduction de la formation de lésions artérielles et 88 % de réduction de la libération de molécules inflammatoires. | La stratégie est encore à l’étude. Son efficacité et sa tolérance demandent confirmation. |

> [!METHODE]
> Rattacher chaque pourcentage au critère réellement mesuré. Ici, la formation de lésions et la libération de molécules inflammatoires sont deux observations distinctes.

### Q5

> [!INDICATION]
> Relier le mot « échographie » à la nature de l’écho et comparer la fréquence d’émission donnée à la limite supérieure du domaine audible.

#### Solution

Une échographie Doppler utilise **des ultrasons**, des ondes mécaniques acoustiques de fréquence supérieure à 20 kHz. La fréquence d’émission de 3,0 MHz appartient à ce domaine. La sonde compare cette fréquence à celle des ultrasons réfléchis par les globules rouges en mouvement.

### Q6

> [!INDICATION]
> Multiplier l’équation par le dénominateur, puis isoler $v$ en divisant par les facteurs qui la multiplient.

#### Solution

La relation de départ est

$$\Delta f = \frac{2f_{\mathrm E}v\cos\theta}{c}$$

On multiplie par $c$.

$$c\,\Delta f = 2f_{\mathrm E}v\cos\theta$$

Pour un cosinus non nul, on peut alors écrire

$$\boxed{v = \frac{c\,\Delta f}{2f_{\mathrm E}\cos\theta}}$$

### Q7

> [!INDICATION]
> Exprimer les deux fréquences en hertz et employer la valeur du cosinus donnée dans l’énoncé.

#### Solution

La conversion préalable donne

$$f_{\mathrm E} = 3{,}0\times10^6\ \mathrm{Hz}$$

Pour l’angle de 45°, on utilise le cosinus 0,707 dans la relation de Q6.

$$v = \frac{(1{,}57\times10^3\ \mathrm{m\cdot s^{-1}})(1500\ \mathrm{Hz})}{2(3{,}0\times10^6\ \mathrm{Hz})\times0{,}707}$$

$$\boxed{v \simeq 0{,}56\ \mathrm{m\cdot s^{-1}}}$$

Le rapport des fréquences est sans unité. La vitesse obtenue a donc la même unité que $c$.

### Q8

> [!INDICATION]
> L’angle varie alors que le décalage mesuré est fixé. Examiner comment le cosinus, puis son inverse, évoluent entre les angles extrêmes.

> [!INDICATION]
> Pour que la conclusion tienne quel que soit l’angle, comparer la borne pertinente à la limite de vitesse donnée pour une artère sans anomalie. Choisir une unité commune.

#### Solution

Entre 40° et 50°, le cosinus diminue de 0,77 à 0,64. Comme il figure au dénominateur et reste positif, la vitesse calculée augmente avec l’angle. On évalue donc le calcul aux deux extrémités.

$$v_{\min} = \frac{c\,\Delta f}{2f_{\mathrm E}\cos(40^\circ)}$$

$$v_{\min} \simeq 0{,}510\ \mathrm{m\cdot s^{-1}}$$

$$v_{\max} = \frac{c\,\Delta f}{2f_{\mathrm E}\cos(50^\circ)}$$

$$v_{\max} \simeq 0{,}613\ \mathrm{m\cdot s^{-1}}$$

La coronaire entre dans la catégorie « autre artère » du document 4. Sa vitesse de référence sans anomalie est au plus de 500 mm·s⁻¹, soit 0,500 m·s⁻¹. La borne basse calculée vaut environ 510 mm·s⁻¹. **Même à l’angle le plus défavorable, la vitesse dépasse la référence.**

D’après le document 4, les plaques d’athérome rétrécissent l’artère, ce qui accélère l’écoulement du sang. **La mesure est donc en faveur de la présence de plaques malgré l’incertitude sur l’angle.**

> [!PIEGE]
> Garder les chiffres intermédiaires jusqu’à la comparaison. Un arrondi au dixième de m·s⁻¹ ferait coïncider artificiellement la borne basse avec la vitesse limite du tableau.

## Partie Biologie et physiopathologie humaines — La maladie cœliaque et pathologies associées

## 1. Origine immunitaire de la maladie cœliaque

Le raisonnement part des symptômes de monsieur X, puis suit les cellules impliquées dans la réponse immunitaire. Le test ELISA utilise la reconnaissance spécifique entre un anticorps et la molécule à laquelle il se fixe.

### Q1.1

> [!INDICATION]
> Faire deux listes à partir du paragraphe. Pour les mots soulignés, préciser la manifestation ou l’inflammation en cause. Pour les expressions en gras, chercher le terme médical correspondant.

#### Solution

| Terme souligné | Définition |
| --- | --- |
| Diarrhées | Émissions fréquentes de selles molles ou liquides. |
| Colite | Inflammation du côlon. |
| Rectorragies | Émissions de sang rouge par l’anus, généralement d’origine digestive basse. |

| Expression en gras | Terme médical |
| --- | --- |
| Douleurs au niveau de l’intestin grêle | **Entéralgies**. |
| Fatigue intense | **Asthénie**. |
| Perte d’appétit | **Anorexie**. |

Le suffixe *-ite* indique une inflammation. Le mot *anorexie* désigne ici un symptôme, la perte d’appétit.

### Q1.2

> [!INDICATION]
> Partir de la présentation de la gliadine et suivre les flèches jusqu’aux anticorps. Distinguer l’étape qui augmente le nombre de cellules de celle qui modifie leur fonction.

#### Solution

| Repère du document 1 | Identification |
| --- | --- |
| Cellule 1 | Lymphocyte T auxiliaire (LT CD4), activé par la présentation de l’antigène. |
| Processus A | Multiplication clonale du lymphocyte T auxiliaire activé. |
| Molécules X | Interleukines, des cytokines qui activent les lymphocytes B. |
| Cellule 2 | Lymphocyte B spécifique de la gliadine. |
| Processus B | Différenciation des lymphocytes B activés en plasmocytes. |
| Cellule 3 | Plasmocyte, qui sécrète les anticorps anti-gliadine. |

Dans la réponse adaptative humorale, un lymphocyte B reconnaît un antigène par ses récepteurs. Les cytokines des lymphocytes T auxiliaires contribuent à son activation. Les lymphocytes B activés se multiplient et une partie se différencie en plasmocytes, spécialisés dans la sécrétion d’anticorps. Le document représente la diffusion de ces anticorps dans le sang.

### Q1.3

> [!INDICATION]
> Suivre une chaîne d’une extrémité à l’autre. Distinguer les repères qui désignent une chaîne entière de ceux qui délimitent des régions.

#### Solution

| Repère du document 2A | Annotation |
| --- | --- |
| 1 | Sites de fixation de l’antigène, aux deux extrémités du Y. |
| 2 | Chaînes lourdes, les deux longues chaînes qui se prolongent dans la tige du Y. |
| 3 | Chaînes légères, les deux chaînes plus courtes, à l’extérieur des bras. |
| 4 | Régions variables, à l’extrémité des bras. |
| 5 | Régions constantes, dans le reste de l’anticorps. |

Chaque site de fixation de l’antigène associe les régions variables d’une chaîne lourde et d’une chaîne légère. Ces régions déterminent la spécificité de la reconnaissance.

### Q1.4

> [!INDICATION]
> Dessiner d’abord le support et ce qui y est fixé. Pour chacun des deux lavages, se demander quelle molécule reste attachée et à quoi elle se lie.

#### Solution

On reprend les triangles de la légende pour les fragments de gliadine et les Y, bras vers le bas, pour les anticorps. Deux liaisons successives retiennent la peroxydase dans le puits.

1. Dans l’exemple représenté, chacun des deux sites de fixation de l’anticorps anti-gliadine du sérum de monsieur X se lie à un fragment de gliadine immobilisé. Le premier lavage élimine les molécules du sérum restées libres.
2. L’anticorps de lapin reconnaît l’anticorps humain déjà fixé et apporte la peroxydase. Le second lavage élimine les anticorps de lapin restés libres.

```text
              ●──│           Anticorps de lapin
                / \          ● Peroxydase
               │
              / \            Anticorps humain anti-gliadine
             △   △           Fragments de gliadine
           ─────────         Fond du puits
```

Le disque sur l’anticorps de lapin représente l’enzyme qui **transforme le substrat incolore en produit coloré**. La coloration révèle ainsi l’anticorps du sérum fixé à la gliadine.

### Q1.5

> [!INDICATION]
> Vérifier d’abord l’aspect des deux témoins. Chercher ensuite auquel le puits de monsieur X ressemble.

#### Solution

Le témoin négatif reste incolore et le témoin positif est coloré. Les deux témoins donnent donc les résultats attendus. Le puits de monsieur X est coloré comme le témoin positif. **Le sérum contient des anticorps anti-gliadine.** Ce résultat soutient le diagnostic envisagé. Le sujet prévoit aussi l’observation des biopsies intestinales pour rechercher une atteinte de la muqueuse.

> [!METHODE]
> Lire un test à témoins en trois étapes. Vérifier les témoins, comparer le résultat à ces témoins, puis nommer la molécule que le test permet de détecter.

## 2. Atteintes de la paroi intestinale dans la maladie cœliaque

Les documents 3 à 5 passent de l’appareil digestif à la muqueuse de l’intestin grêle. La comparaison des structures permet de déduire le retentissement de l’inflammation sur la fonction d’absorption.

### Q2.1

> [!INDICATION]
> Suivre le trajet des aliments depuis la bouche jusqu’à l’extrémité du tube digestif. Repérer aussi les organes qui y déversent leurs sécrétions.

#### Solution

| Repère du document 3 | Organe | Position sur le schéma |
| --- | --- | --- |
| 1 | Œsophage | Conduit qui descend vers l’estomac. |
| 2 | Foie | Gros organe situé au-dessus de l’intestin, sous le diaphragme. |
| 3 | Glandes salivaires | Glandes signalées au voisinage de la bouche. |
| 4 | Estomac | Poche dans le prolongement de l’œsophage. |
| 5 | Pancréas | Glande allongée visible sous l’estomac. |
| 6 | Intestin grêle | Anses au centre du cadre colique. |
| 7 | Côlon (gros intestin) | Cadre qui entoure les anses de l’intestin grêle. |
| 8 | Rectum | Segment terminal du gros intestin avant l’anus. |

### Q2.2

> [!INDICATION]
> Regarder si les cellules du tissu T sont jointives et si elles forment une couche au contact de la lumière.

#### Solution

Le tissu T borde la surface des villosités exposée à la lumière intestinale. Il est constitué de cellules hautes qui se touchent et forment une couche continue. Ces caractères identifient **un épithélium de revêtement simple cylindrique**. Le terme *simple* désigne ici une seule couche de cellules.

### Q2.3

> [!INDICATION]
> Parcourir le document 4 du plus grand au plus petit grossissement. Repérer à chaque échelle ce qui agrandit la surface et ce qui facilite le transport des nutriments.

#### Solution

**La surface d’absorption est agrandie à trois échelles.** Les valvules conniventes forment de grands replis de la paroi. Les villosités multiplient les reliefs à la surface de ces replis. Les microvillosités, au sommet des entérocytes, agrandissent encore la surface au contact du contenu intestinal.

La couche épithéliale est mince et les vaisseaux sont proches. Les capillaires sanguins emportent notamment le glucose et les acides aminés. Le vaisseau chylifère, de nature lymphatique, draine une grande partie des lipides absorbés.

> [!METHODE]
> Pour relier structure et fonction, nommer une caractéristique, puis préciser son effet. Ici, l’épithélium mince facilite le passage et la proximité des vaisseaux facilite le transport.

### Q2.4

> [!INDICATION]
> Comparer la hauteur et la forme des villosités dans les deux schémas. En déduire la conséquence sur la surface au contact de la lumière.

#### Solution

Chez le sujet sain, les villosités sont longues, saillantes et bien individualisées. Chez monsieur X, la muqueuse présente des villosités très raccourcies et aplaties. Il s’agit d’une **atrophie villositaire**. Pour une même portion d’intestin, la surface de contact avec les nutriments diminue. **La capacité d’absorption intestinale est réduite.**

### Q2.5

> [!INDICATION]
> Suivre les conséquences d’une réduction de l’absorption sur les apports énergétiques et sur l’utilisation des réserves.

#### Solution

La diminution de la surface villositaire réduit le passage des nutriments de l’intestin vers le sang et la lymphe. L’organisme dispose donc de moins de nutriments pour fournir de l’énergie aux cellules. Ce déficit contribue à la **fatigue intense**. Lorsqu’il se prolonge, l’organisme mobilise ses réserves énergétiques, notamment lipidiques, et la masse corporelle diminue. La perte d’appétit de monsieur X peut accentuer l’**amaigrissement** en diminuant ses apports.

## 3. Hypoglycémie et maladie cœliaque

Une hormone est libérée dans le sang par une glande endocrine et agit sur des cellules cibles. Ici, on déduit le rôle des hormones pancréatiques du sens de variation de la glycémie après chaque injection.

### Q3.1

> [!INDICATION]
> Décomposer le mot en un préfixe, un élément qui désigne la substance mesurée et un élément qui localise la mesure.

#### Solution

| Unité de sens | Signification |
| --- | --- |
| hypo- | Insuffisant, inférieur à la normale. |
| glyc- | Sucre, ici glucose. |
| -émie | Présence ou concentration dans le sang. |

L’hypoglycémie est **une concentration de glucose dans le sang inférieure à la normale**. La glycémie désigne la concentration mesurée, quel que soit son niveau.

### Q3.2

> [!INDICATION]
> Attribuer les courbes à l’aide de la légende. Choisir une même abscisse après injection pour les deux courbes, puis comparer chaque valeur à la glycémie initiale.

#### Solution

Les deux courbes ont une glycémie initiale voisine de 0,8 g·L⁻¹. La courbe en tirets et losanges correspond à l’insuline. La glycémie diminue jusqu’à environ 0,4 g·L⁻¹ vers l’abscisse 30 min, puis remonte partiellement. **L’insuline est hypoglycémiante.**

La courbe continue à points ronds correspond au glucagon. La glycémie augmente jusqu’à environ 1,9 g·L⁻¹ vers 25 à 30 min, puis redescend vers 1,6 g·L⁻¹ à 60 min. **Le glucagon est hyperglycémiant.**

> [!METHODE]
> Avant de conclure sur un effet, relever dans la légende le traitement étudié et citer au moins deux valeurs avec leurs unités. Les temps lus sont les abscisses du document.

### Q3.3

> [!INDICATION]
> Décrire la tendance des barres du document 6B. Mettre en relation l’évolution de la réserve du foie avec la courbe correspondant à la même hormone dans le document 6A.

#### Solution

Le glycogène est une forme de stockage du glucose. Dans le document 6B, la concentration hépatique de glycogène vaut 250 µmol·L⁻¹ avant l’injection de glucagon. Elle diminue progressivement pour atteindre environ 10 µmol·L⁻¹ à l’abscisse 240 min.

Le document 6A montre par ailleurs une augmentation de la glycémie après injection de glucagon. Les deux observations s’expliquent par **la stimulation de la glycogénolyse**, qui dégrade le glycogène hépatique et permet au foie de libérer du glucose dans la circulation. L’apport de glucose au sang élève la glycémie.

### Q3.4

> [!INDICATION]
> Identifier le stimulus à partir de l’effet final dessiné. Nommer les deux hormones en s’appuyant sur les effets établis en Q3.2.

> [!INDICATION]
> Pour les deux flèches internes à l’organe effecteur, suivre le sens de transformation de la réserve. Déterminer laquelle doit être favorisée pour remettre du glucose en circulation.

#### Solution

| Pointillés du document 6C | Terme à inscrire |
| --- | --- |
| Stimulus | Hypoglycémie. |
| Glande endocrine | Pancréas endocrine, avec les îlots de Langerhans. |
| Hormone hypoglycémiante | Insuline. |
| Hormone hyperglycémiante | Glucagon. |
| Organe effecteur | Foie. |
| Phénomène du haut, flèche glycogène vers glucose | Glycogénolyse. |
| Phénomène du bas, flèche glucose vers glycogène | Glycogénogenèse. |

| Position du cercle | Signe et justification |
| --- | --- |
| Pancréas vers insuline, à gauche | **−**. La sécrétion d’insuline par les cellules bêta diminue. |
| Pancréas vers glucagon, à droite | **+**. La sécrétion de glucagon par les cellules alpha augmente. |
| Glucagon vers foie, sous la case du glucagon | **+**. Le glucagon active la réponse hépatique qui libère du glucose. |
| Flèche du haut, glycogénolyse | **+**. La dégradation du glycogène est stimulée. |
| Flèche du bas, glycogénogenèse | **−**. La mise en réserve sous forme de glycogène est freinée. |

Le glucose libéré par le foie augmente la glycémie. Cette augmentation corrige la baisse initiale.

> [!PIEGE]
> Lire le sens de chaque flèche avant d’inscrire le signe. Le signe placé près d’une hormone indique l’évolution de sa sécrétion pendant l’hypoglycémie. Les deux signes à l’intérieur du foie indiquent l’effet sur les transformations du glycogène.

## 4. La prédisposition aux cancers de l’intestin grêle et du côlon, conséquence de la maladie cœliaque

Cette partie relie l’observation d’une lésion à son diagnostic microscopique. Le document 8 permet ensuite de passer d’une modification de l’ADN à ses conséquences possibles sur une protéine qui contrôle le cycle cellulaire.

### Q4.1

> [!INDICATION]
> Préciser ce qui est prélevé et à quelle fin.

#### Solution

Une **biopsie** est le prélèvement d’un fragment de tissu sur un organisme vivant afin de l’examiner, par exemple au microscope. Lors d’une coloscopie, on peut prélever un fragment de muqueuse au niveau de la lésion observée.

### Q4.2

> [!INDICATION]
> Décrire le trajet de l’instrument, puis distinguer ce que le médecin peut voir, prélever ou retirer.

#### Solution

La coloscopie est une endoscopie du côlon. Un tube souple muni d’une caméra et d’un éclairage est introduit par l’anus, puis progresse dans le rectum et le côlon. Le médecin peut ainsi **visualiser la muqueuse, localiser une lésion, effectuer des biopsies et retirer certains polypes**. Le prélèvement permet de faire examiner au microscope une zone suspecte.

### Q4.3

> [!INDICATION]
> Chercher quels indices sur le tissu et ses cellules permettent de caractériser la lésion au microscope.

#### Solution

Le prélèvement est préparé en coupes fines colorées qui permettent d’examiner l’architecture du tissu et l’aspect des cellules. La recherche porte sur des critères de malignité, tels que des cellules et des noyaux atypiques, des mitoses anormales et une perte de l’organisation du tissu. Quand le cancer est invasif, l’examen permet aussi de mettre en évidence le franchissement de la membrane basale et l’infiltration du tissu voisin. **L’examen anatomopathologique confirme le cancer en établissant la nature maligne de la lésion prélevée.**

### Q4.4

> [!INDICATION]
> Observer la cellule atteinte dans A, puis comparer le nombre, la forme et l’organisation des cellules dans B et C.

#### Solution

| Étape | Observation et interprétation |
| --- | --- |
| **A — Initiation** | Le facteur cancérigène atteint une cellule de l’épithélium. Une lésion de son ADN peut se fixer sous forme de mutation. |
| **B — Promotion** | Un petit groupe de cellules apparaît dans l’épithélium. La cellule initiée a proliféré et forme un clone. |
| **C — Progression** | Le groupe devient plus volumineux et désorganisé. Les cellules ont une forme anormale. L’accumulation d’anomalies et la multiplication des cellules conduisent au développement d’une tumeur maligne primaire. |

Le schéma représente le développement local de la tumeur. L’étape suivante explique l’apparition de tumeurs à distance.

### Q4.5

> [!INDICATION]
> Imaginer le trajet qu’une cellule de la tumeur doit accomplir avant de pouvoir former un foyer dans un autre organe.

#### Solution

L’étape est **la dissémination métastatique**. Des cellules cancéreuses envahissent les tissus voisins, puis pénètrent dans des vaisseaux sanguins ou lymphatiques. Transportées à distance, certaines quittent ces vaisseaux et se multiplient dans un autre tissu. Le nouveau foyer tumoral est une **métastase**, issue de cellules de la tumeur primaire.

### Q4.6

> [!INDICATION]
> Aligner les deux fragments et compter à partir du nucléotide repéré 244. Vérifier la base en vis-à-vis sur l’autre brin.

#### Solution

Le premier G affiché du brin transcrit porte le numéro 244. La différence se trouve sur la treizième base, à 12 positions de ce premier G.

$$244 + 12 = 256$$

Dans l’allèle normal, la base 256 est C. Dans l’allèle muté, c’est T. **Il s’agit d’une substitution ponctuelle C vers T sur le brin transcrit.** Sur le brin complémentaire, le changement correspondant est G vers A.

### Q4.7

> [!INDICATION]
> Utiliser le brin indiqué « brin transcrit ». Former l’ARNm par complémentarité, en se rappelant quelles bases sont propres à l’ARN et à l’ADN.

> [!INDICATION]
> Découper l’ARNm dans son sens de lecture et lire dans le tableau du code génétique les trois bases de chaque codon.

#### Solution

Le brin du haut est celui que le document 8 désigne comme **brin transcrit**. Pour le fragment fourni, on adopte la lecture de gauche à droite du brin transcrit dans le sens 3′ vers 5′, avec le premier triplet à partir du nucléotide 244. L’ARNm complémentaire est écrit de 5′ vers 3′. Sur l’ARNm, U fait face à A, A à T, C à G et G à C.

| Brin transcrit normal, de 3′ vers 5′ | GGC | GGC | ATG | AAC | CGG | AGG | CCC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **ARNm, de 5′ vers 3′** | CCG | CCG | UAC | UUG | GCC | UCC | GGG |
| **Acide aminé** | Pro | Pro | Tyr | Leu | Ala | Ser | Gly |

Par exemple, le premier codon de l’ARNm, `CCG`, correspond à la proline dans le tableau du document 8. En traduisant tous les codons dans l’ordre, on obtient **Pro – Pro – Tyr – Leu – Ala – Ser – Gly**.

> [!METHODE]
> Le code génétique associe des codons d’ARNm à des acides aminés. Écrire d’abord la séquence d’ARNm, puis vérifier que chaque triplet comporte trois bases avant d’utiliser le tableau.

### Q4.8

> [!INDICATION]
> Conserver le cadre de lecture utilisé pour l’allèle normal. Repérer le triplet touché, puis chercher si le changement de base modifie l’acide aminé correspondant.

#### Solution

La mutation concerne la première base du cinquième triplet affiché. Le triplet `CGG` du brin transcrit devient `TGG`. L’ARNm muté est donc, de 5′ vers 3′, `CCG CCG UAC UUG ACC UCC GGG`.

| Allèle | Cinquième codon de l’ARNm | Cinquième acide aminé du fragment |
| --- | --- | --- |
| Normal | GCC | Alanine (Ala) |
| Muté | ACC | Thréonine (Thr) |

Le peptide muté est **Pro – Pro – Tyr – Leu – Thr – Ser – Gly**. Les deux peptides comportent sept acides aminés. **Une thréonine remplace l’alanine en cinquième position.** Une substitution qui change un acide aminé est une mutation faux-sens.

### Q4.9

> [!INDICATION]
> Relier l’inflammation, le risque de mutation et le rôle de p53. Que devient une cellule dont le cycle se poursuit malgré une lésion de l’ADN ?

#### Solution

L’inflammation chronique associée à la maladie cœliaque augmente, selon le sujet, le risque de mutation du gène *P53*. La protéine p53 normale participe au contrôle du cycle cellulaire. En cas de lésion de l’ADN, elle peut provoquer l’arrêt du cycle, ce qui laisse le temps de réparer l’ADN. Le remplacement d’un acide aminé peut modifier sa structure et gêner son fonctionnement.

Si ce contrôle est altéré, une cellule porteuse d’anomalies peut continuer à se diviser et les transmettre à ses cellules filles. L’accumulation de mutations et la prolifération qui en résulte **augmentent la probabilité de formation d’une tumeur**.

> [!METHODE]
> Dans une explication du risque, relier chaque niveau au suivant. Partir du facteur de risque, expliquer son effet possible sur le gène et la protéine, puis préciser la conséquence pour la multiplication des cellules.

## 5. Bilan de la maladie cœliaque

### Q5

> [!INDICATION]
> Construire un texte court qui relie le déclenchement de la maladie, les indices diagnostiques, l’atteinte de la muqueuse et les complications. Terminer par la prise en charge donnée dans l’énoncé.

#### Solution

La **maladie cœliaque** est une maladie auto-immune déclenchée par la gliadine du gluten chez des personnes génétiquement prédisposées. L’organisme produit des anticorps anti-gliadine, détectables par ELISA, et la muqueuse de l’intestin grêle subit une inflammation chronique. La biopsie permet d’observer l’atrophie des villosités. La malabsorption qui en découle contribue aux troubles digestifs, à la fatigue et à l’amaigrissement, et peut entraîner des carences et des hypoglycémies. L’inflammation prolongée favorise des mutations, susceptibles d’accroître le risque de certains cancers de l’intestin grêle et du côlon. **La prise en charge repose sur un régime strict sans gluten à vie.**

## Bilan

- **Dosage par titrage.** Revoir l’identification de l’oxydant et du réducteur dans un couple, les proportions stœchiométriques à l’équivalence et les conversions entre masse, quantité de matière et volume. Pour comparer deux teneurs, ramener les mesures à un même volume.
- **Échographie Doppler.** Isoler la grandeur recherchée et convertir les fréquences avant l’application numérique. Avec un paramètre incertain, encadrer la valeur recherchée et comparer l’extrémité pertinente de l’intervalle au seuil.
- **Lecture de résultats en BPH.** Nommer ce qui est mesuré, comparer les témoins ou les valeurs et tirer une conclusion précise. Les questions sur l’ELISA et les courbes hormonales se prêtent à cette démarche.
- **Structure et fonction.** Revoir l’organisation d’une villosité, la spécificité des anticorps et le rôle du foie dans la régulation de la glycémie. Pour comparer deux allèles, écrire les codons de l’ARNm dans le même cadre et identifier l’effet sur le peptide avant de discuter la fonction de la protéine.
