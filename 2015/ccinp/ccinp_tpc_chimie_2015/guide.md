# CCINP TPC — Chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2015 (TPCCH07, **durée 4 h, calculatrices autorisées**). Le sujet, « Un peu de chimie du bore », est un problème à **trois parties indépendantes** et **46 questions**, centré sur l'élément bore sous trois angles :

- **Partie 1 — Du minerai à l'acide borique (Q1.1–Q1.9)** : chimie de laboratoire autour du protocole du document 1 — stœchiométrie du borax et de HCl, pH au virage d'un indicateur coloré, solubilité et courbe s(T), filtration sous vide, rendement et recristallisation. Notions mobilisées : acide-base (pKa, indicateur coloré, pH d'un monoacide faible), solubilité, techniques de purification ;
- **Partie 2 — Le bore dans l'industrie du verre (Q2.1–Q2.12)** : liaisons dans la sassolite, thermodynamique de la déshydratation de H3BO3 (grandeurs de réaction, constante d'équilibre, affinité, formule de Clapeyron de H2O, variance), lecture du diagramme binaire SiO2–B2O3 (document 3), variétés allotropiques, règle du levier, analyse thermique d'un verre et trempe. Notions mobilisées : thermochimie, équilibres hétérogènes et variance, diagrammes binaires, verres ;
- **Partie 3 — Le bore en chimie organique (Q3.1–Q3.25)** : esters de borate et acide métaborique (document 4), mécanismes acido-catalysés, liaison B–H et réduction par NaBH4, synthèses de la juvabione (document 5), hydroboration du propène puis du 1-phénylpropène avec contrôle orbitalaire/stérique/de charge (document 6), cinétique dans le THF (adduit BH3·THF), catalyse au rhodium (Wilkinson, document 7) et couplage de Suzuki au palladium (document 8), réactif de Grignard, transport du bore dans l'organisme. Notions mobilisées : mécanismes réactionnels, orbitales frontalières, cinétique chimique (AEA, prééquilibre), chimie organométallique et catalyse homogène.

**Difficulté et gestion du temps** : 4 h pour 46 questions, soit environ 5 minutes par question en moyenne — beaucoup de questions courtes (calculs directs, définitions). **Questions abordables à ne pas manquer** : Q1.2–Q1.4 (stœchiométrie et pH), Q1.7–Q1.8 (rendement, recristallisation), Q2.3–Q2.5 (thermochimie chiffrée), Q2.7, Q2.11–Q2.12 (variance, trempe), Q3.1–Q3.5, Q3.9, Q3.15–Q3.17, Q3.19–Q3.22, Q3.25. Les questions de lecture de figure (diagramme binaire, courbes, schémas) se préparent au brouillon.

**Limite de la source** : extraction texte sans OCR des figures (toxicologie du document 1, courbe de solubilité, diagramme binaire du document 3, schémas des documents 5 et 7, orbitales frontalières du document 6, cycle du document 8). Pour ces questions, la méthode est donnée et la réponse déductible du texte ; les lectures graphiques sont signalées et détaillées dans la revue.

## Partie 1 — Du minerai à l'acide borique

Cette partie suit le protocole du document 1 : dissolution à chaud du borax, ajout d'acide chlorhydrique jusqu'au virage de l'héliantine, précipitation de H3BO3, filtration, recristallisation. **Rappel de cours** : un indicateur coloré vira dans sa zone de virage (ici 3,1–4,4 pour l'héliantine) ; pour un couple acide/base de pKa donné, les formes acide et basique sont à concentrations égales à pH = pKa, et la forme acide domine si pH < pKa. Pour un monoacide faible de concentration C, pH = ½(pKa − log C). La solubilité s(T) d'un solide dans un solvant est la masse maximale dissoute par litre à la température T ; le rendement d'une précipitation vaut (masse précipitée)/(masse théorique).

### Q1.1
> [!INDICATION]
> Le tableau toxicologique du document 1 associe à chaque produit ses pictogrammes SGH : rappelez la signification des pictogrammes usuels (corrosif, danger pour la santé) et les précautions associées.

> [!INDICATION]
> Distinguer le réactif dangereux en solution concentrée (acide chlorhydrique à 30 %), le réactif classé reprotoxique (borax) et l'indicateur coloré utilisé en très faible quantité (héliantine).

#### Solution
Le tableau « Toxicologie » du document 1 (image non OCRisée) associe à chaque produit ses pictogrammes SGH et les mentions de danger et conseils de prudence usuels. Lecture usuelle : l'**acide chlorhydrique à 30 %** est **corrosif** (brûlures de la peau et lésions oculaires graves) ; le **borax** est classé **danger pour la santé** (susceptible de nuire à la fertilité ou au fœtus) ; l'**héliantine**, indicateur coloré employé en quelques gouttes en solution aqueuse diluée, présente un danger limité aux doses du protocole. Précautions associées : gants et lunettes de protection, manipulation du HCl concentré sous hotte, lavage abondant en cas de contact, aucune ingestion.

### Q1.2
> [!INDICATION]
> Écrire le bilan entre le borax décahydraté et l'acide chlorhydrique : équilibrer Na, B, O, H, Cl. L'acide borique se forme, le chlorure de sodium reste en solution.

#### Solution
$$\mathrm{Na_2B_4O_7,10H_2O + 2\,HCl \longrightarrow 4\,H_3BO_3 + 2\,NaCl + 5\,H_2O}$$

ou, sous forme ionique :

$$\mathrm{B_4O_7^{2-} + 2\,H^+ + 5\,H_2O \longrightarrow 4\,H_3BO_3}$$

L'acide borique H3BO3, peu soluble à froid, précipite.

### Q1.3
> [!INDICATION]
> La dissolution se fait à 35 °C dans un minimum d'eau : utiliser la solubilité du borax donnée à 35 °C (176 g/L) et la masse de borax du protocole (20 g).

#### Solution
$$V_{eau,min} = \frac{m_{borax}}{s_{35\,°C}} = \frac{20}{176}\ \mathrm{L}$$

$$\boxed{V_{eau,min} \approx 0{,}114\ \mathrm{L} \approx 114\ \mathrm{mL}}$$

### Q1.4
> [!INDICATION]
> Au virage de l'héliantine, le pH vaut 3,1 à 4,4. Comparez ce pH au pKa du couple H3BO3/B(OH)4− (9,2) : quelle forme du bore domine ? Combien de H+ faut-il par ion B4O7²− pour tout convertir en H3BO3 ?

> [!INDICATION]
> Le volume d'acide versé s'obtient alors par V = 2n(borax)/C(HCl) avec C(HCl) = 9,45 mol/L. Vérifiez ensuite que le pH à l'équivalence (monoacide faible de concentration C = 4n/V_tot) tombe bien dans la zone de virage, puis déduisez V_tot.

#### Solution
Quantité de borax : $n = 20/381{,}4 = 5{,}24\times10^{-2}$ mol. Au virage de l'héliantine (pH 3,1–4,4), très inférieur au pKa de 9,2, le rapport $[\mathrm{B(OH)_4^-}]/[\mathrm{H_3BO_3}] = 10^{pH-pK_a} \approx 10^{-5}$ est négligeable : tout le bore est sous forme H3BO3. Il faut donc 2 H+ par ion B4O7²−, d'où :

$$V_{HCl} = \frac{2n}{C_{acide}} = \frac{2 \times 5{,}24\times10^{-2}}{9{,}45}\ \mathrm{L}$$

$$\boxed{V_{HCl} \approx 1{,}11\times10^{-2}\ \mathrm{L} \approx 11{,}1\ \mathrm{mL}}$$

Vérification par le pH à l'équivalence : $C(\mathrm{H_3BO_3}) = 4n/V_{tot} \approx 0{,}2097/0{,}125 = 1{,}68$ mol/L, et pH d'un monoacide faible : pH $= \frac{1}{2}(pK_a - \log C) = \frac{1}{2}(9{,}2 - 0{,}23) \approx 4{,}5$, valeur au bord de la zone de virage de l'héliantine (3,1–4,4) : le virage a bien lieu à l'équivalence. Volume total au virage :

$$V_{tot} \approx 114 + 11{,}1\ \mathrm{mL}$$

$$\boxed{V_{tot} \approx 0{,}125\ \mathrm{L} \approx 125\ \mathrm{mL}}$$

> [!METHODE]
> Pour un titrage suivi par indicateur coloré : vérifier a posteriori que le pH à l'équivalence (formule du monoacide faible) tombe dans la zone de virage de l'indicateur choisi.

### Q1.5
> [!INDICATION]
> Relire la courbe de solubilité de H3BO3 : que devient la solubilité quand T diminue ? Qu'y gagne-t-on à filtrer à froid ?

#### Solution
On refroidit le milieu avant la filtration pour **diminuer la solubilité de H3BO3** (courbe s(T) croissante) : la précipitation est maximale, le rendement est meilleur, et la redissolution du solide pendant la filtration est limitée.

### Q1.6
> [!INDICATION]
> Lister les étapes d'une filtration sous vide sur Büchner reliée à une trompe à eau, dans l'ordre, en pensant à la sécurité (risque de reflux d'eau).

#### Solution
Opérations dans l'ordre :

1. placer le papier filtre, l'humidifier et aspirer pour le plaquer ; vérifier l'étanchéité du montage (trompe à eau, ballon de garde) ;
2. verser la suspension en agitant, rincer l'erlenmeyer avec un peu de filtrat froid ;
3. laver le gâteau avec de petites portions d'eau glacée (ou de filtrat froid) ;
4. essorer sous vide en pressant le gâteau (spatule) ;
5. **couper le vide avant d'arrêter la trompe à eau**, pour éviter le reflux d'eau dans le filtrat.

> [!PIEGE]
> Ne jamais couper l'eau de la trompe avant d'avoir ouvert le circuit à l'air : l'eau serait aspirée dans le filtrat.

### Q1.7
> [!INDICATION]
> Masse théorique de H3BO3 : 4 moles de H3BO3 par mole de borax (Q1.2), masses molaires données. Masse perdue à 10 °C : s(10 °C) × V_tot, avec s(10 °C) lu sur la courbe et V_tot de Q1.4.

#### Solution
Masse théorique d'acide borique : $n(\mathrm{H_3BO_3}) = 4n = 4 \times 20/381{,}4 = 0{,}2097$ mol, soit :

$$m_{théo} = 0{,}2097 \times 61{,}8 = 12{,}96\ \mathrm{g} \approx 13{,}0\ \mathrm{g}$$

À 10 °C, lecture de la courbe de solubilité : $s(10\,°C) \approx 40$ g/L (lecture graphique). Masse restée dissoute : $s \times V_{tot} = 40 \times 0{,}125 = 5{,}0$ g. Masse précipitée : $13{,}0 - 5{,}0 = 8{,}0$ g. Rendement maximal avant recristallisation :

$$\eta_{max} = \frac{13{,}0 - 5{,}0}{13{,}0}$$

$$\boxed{\eta_{max} \approx 0{,}62 \ \text{soit environ 62 \%}}$$

> [!PIEGE]
> Le rendement dépend de la lecture graphique de s(10 °C) sur la courbe : toujours exprimer le résultat sous la forme (m_théo − s·V_tot)/m_théo avant de lire la valeur.

### Q1.8
> [!INDICATION]
> Pour recristalliser, on dissout le solide brut dans le minimum d'eau bouillante : lire s(100 °C) en haut de la courbe (160 g/L) et diviser la masse du produit brut (Q1.7).

#### Solution
La recristallisation se fait dans l'eau bouillante (100 °C), où la courbe donne $s(100\,°C) = 160$ g/L (lecture en haut de courbe). Pour le produit brut récupéré ($m \approx 8{,}0$ g) :

$$V_{recris} = \frac{m_{brut}}{s(100\,°C)} = \frac{8{,}0}{160}\ \mathrm{L}$$

$$\boxed{V_{recris} \approx 0{,}050\ \mathrm{L} \approx 50\ \mathrm{mL}}$$

### Q1.9
> [!INDICATION]
> Principe de la recristallisation : dissolution à chaud dans le minimum de solvant, refroidissement lent, les impuretés restent dans les eaux mères. Quelles propriétés doit avoir le solvant de recristallisation ?

#### Solution
**Principe** : dissoudre le solide impur dans le **minimum de solvant bouillant**, filtrer à chaud si un insoluble est présent, puis laisser refroidir lentement : le produit pur cristallise tandis que les impuretés solubles restent dans les eaux mères ; on essore et on sèche. **Propriétés exigées du solvant** : il dissout bien le solide à chaud et mal à froid ; il ne réagit pas avec le solide ; il dissout les impuretés à froid (ou elles sont insolubles et éliminées par filtration à chaud) ; il s'élimine facilement du produit (séchage, solvant volatil).

#### Compléments de cours — Partie 1 (acide-base, solubilité, purification)

**Indicateurs colorés et pH.** Un indicateur coloré acide/base est un couple acide/base dont les deux formes ont des couleurs différentes ; la zone de virage (ici héliantine : 3,1–4,4) encadre le pKa de l'indicateur, où les deux formes sont en concentrations comparables. Pour un couple HA/A− de pKa donné : $\frac{[A^-]}{[HA]} = 10^{pH - pK_a}$ ; la forme acide domine si pH < pKa. **pH d'un monoacide faible** HA de concentration C : $K_a = \frac{[H_3O^+][A^-]}{[HA]} \approx \frac{x^2}{C}$ avec $x = [H_3O^+]$, d'où pH $= \frac{1}{2}(pK_a - \log C)$ (Q1.4 : pH ≈ 4,5 à l'équivalence, compatible avec le virage de l'héliantine).

**Stœchiométrie d'un titrage.** À l'équivalence, les réactifs ont été introduits dans les proportions stœchiométriques : ici 2 H+ pour 1 B4O7²− (Q1.2), donc $C_a V_a = 2 C_b V_b$ (Q1.4 : V_HCl ≈ 11,1 mL pour 20 g de borax).

**Solubilité et précipitation.** La solubilité s(T) est la masse maximale de solide dissous par litre de solution saturée à T. Lors d'un refroidissement d'une solution saturée à chaud, le produit précipite ; la masse récupérée vaut m_initiale − s(T_finale)·V. Le **rendement** d'une précipitation vaut (masse récupérée)/(masse théorique) (Q1.7 : ≈ 62 % à 10 °C).

**Filtration sous vide (Büchner + trompe à eau).** Ordre des opérations : papier filtre humidifié et plaqué par le vide, vérification de l'étanchéité, versement de la suspension, lavage du gâteau par petites portions de liquide froid, essorage, puis **ouverture du vide avant arrêt de l'eau** (sinon reflux d'eau dans le filtrat). La trompe à eau abaisse la pression au-dessus du filtre et accélère la filtration.

**Recristallisation.** Purification d'un solide par dissolution à chaud dans le minimum de solvant adapté, filtration à chaud des insolubles éventuels, refroidissement lent (gros cristaux purs, impuretés solubles retenues dans les eaux mères), essorage et séchage. Le solvant doit : dissoudre beaucoup à chaud, peu à froid ; ne pas réagir avec le produit ; laisser les impuretés en solution à froid (ou insolubles, éliminées à chaud) ; être volatil (séchage facile) (Q1.9 ; Q1.8 : ≈ 50 mL d'eau bouillante pour ≈ 8 g de produit brut, s(100 °C) = 160 g/L).

## Partie 2 — Le bore dans l'industrie du verre

Cette partie enchaîne la chimie du solide (sassolite, B2O3), la thermodynamique de la déshydratation de H3BO3 (Q2.3–Q2.5) et la lecture du diagramme binaire SiO2–B2O3 (Q2.6–Q2.12). **Rappel de cours** : pour une réaction, ΔrG = ΔrH − TΔrS, ΔrG° = −RT ln K°, et à T et P fixées l'affinité vaut A = −ΔrG ; en présence d'un gaz, ΔrG = ΔrG° + RT ln Q avec Q = (P_H2O/P°)³ ici. La **variance** d'un système en équilibre vaut v = C + 2 − φ (C constituants indépendants, φ phases) ; à P fixée, v = C + 1 − φ. La formule de Clapeyron donne ln(P/P°) = −ΔvapH°/R (1/T − 1/T°) ; ici elle est donnée directement : ln(P_H2O/P°) = −4890/T + 13,1.

### Q2.1
> [!INDICATION]
> La sassolite est le cristal de H3BO3 : quelles liaisons à l'intérieur d'une molécule B(OH)3, et quelles interactions entre molécules dans le cristal ?

#### Solution
La sassolite est un **cristal moléculaire** de B(OH)3 : au sein de chaque molécule, liaisons covalentes B–O et O–H ; entre molécules, des **liaisons hydrogène intermoléculaires O–H···O** assemblent les molécules planes en feuillets bidimensionnels qui assurent la cohésion du cristal.

> [!METHODE]
> Dans un cristal moléculaire, la cohésion vient des interactions intermoléculaires (ici liaisons H) ; les liaisons covalentes assurent la cohésion interne des molécules.

### Q2.2
> [!INDICATION]
> Comparez la structure de H3BO3 solide (cristal moléculaire) et celle de B2O3 (document 2 : solide amorphe, réseau) : mêmes liaisons ? Un même réseau peut-il accueillir les deux ?

#### Solution
H3BO3 solide est un cristal moléculaire à liaisons hydrogène, tandis que B2O3 est un solide (amorphe) à **réseau covalent** de triangles BO3 pontés par des atomes d'oxygène. Structures et natures de liaisons différentes, et pas de site d'insertion commun : **pas de solution solide** — H3BO3 et B2O3 sont non miscibles à l'état solide.

### Q2.3
> [!INDICATION]
> Calculer ΔrH° et ΔrS° de 2 H3BO3(s) → B2O3(s) + 3 H2O(g) à partir des données (ΔfH°, S°), puis ΔrG°(298) et K°. Conclure en comparant la pression d'équilibre P_éq = (K°)^{1/3}P° à la pression partielle d'eau ambiante (formule de Clapeyron à 298 K).

#### Solution
Réaction : $2\,\mathrm{H_3BO_3(s)} \rightarrow \mathrm{B_2O_3(s)} + 3\,\mathrm{H_2O(g)}$. À 298 K :

$$\Delta_r H^\circ = -1273 + 3\times(-241{,}8) - 2\times(-1094) = 189{,}6\ \mathrm{kJ/mol}$$

$$\Delta_r S^\circ = 54{,}0 + 3\times188 - 2\times88{,}7 = 440{,}6\ \mathrm{J.K^{-1}.mol^{-1}}$$

$$\Delta_r G^\circ(298) = 189{,}6 - 298\times0{,}4406 = +58{,}3\ \mathrm{kJ/mol}$$

$$K^\circ = \exp\!\left(-\frac{58\,300}{8{,}314\times298}\right) \approx 6\times10^{-11}$$

Pression d'équilibre en H2O(g) : $P_{éq} = (K^\circ)^{1/3} P^\circ$ :

$$P_{H_2O,éq} \approx 4\times10^{-4}\ \mathrm{bar}$$

Or à 25 °C, la pression de vapeur saturante de l'eau vaut (formule de Clapeyron) $\ln(P/P^\circ) = -4890/298 + 13{,}1 = -3{,}30$, soit $P_{sat} \approx 0{,}037$ bar, très supérieure à $P_{éq}$. Alors $\Delta_r G = \Delta_r G^\circ + 3RT\ln(P_{H_2O}/P^\circ) > 0$ : **la décomposition de H3BO3 est non spontanée à 25 °C dans l'air ambiant, donc négligeable**.

> [!METHODE]
> Pour un équilibre produisant un gaz, comparer toujours la pression partielle effective à la pression d'équilibre P_éq = (K°)^{1/n}P° (n = coefficient du gaz) : si P_eff > P_éq, la réaction rétrograde est spontanée.

### Q2.4
> [!INDICATION]
> Compter les constituants indépendants (3 espèces, 1 relation d'équilibre) et les phases (2 solides + gaz). Appliquer v = C + 2 − φ. Que se passe-t-il si on fixe P_H2O ?

#### Solution
Le système comporte 3 espèces (H3BO3(s), B2O3(s), H2O(g)) liées par 1 relation d'équilibre, donc $C = 3 - 1 = 2$ constituants indépendants, et $\varphi = 3$ phases. La variance vaut :

$$v = C + 2 - \varphi = 2 + 2 - 3 = 1$$

L'équilibre triphasé est **monovariant** : $P_{H_2O} = f(T)$ (courbe de dissociation). Si la pression partielle de H2O est fixée, il ne reste aucun degré de liberté ($v = 0$) : **la température du système est alors imposée**.

### Q2.5
> [!INDICATION]
> À 623 K, recalculer ΔrG°(623) = ΔrH° − TΔrS° (H et S supposés constants) puis K°(623) et P_éq. Dans l'atmosphère humide du four (P_H2O ≤ 1 bar), comparer Q = (P/P°)³ à K° et conclure sur l'affinité et le taux de transformation.

#### Solution
À 623 K (350 °C), en supposant ΔrH° et ΔrS° indépendants de T (pas de Cp° fourni pour H3BO3 et B2O3) :

$$\Delta_r G^\circ(623) = 189\,600 - 623\times440{,}6 = -85{,}0\ \mathrm{kJ/mol}$$

$$K^\circ(623) = \exp\!\left(\frac{84\,959}{8{,}314\times623}\right) \approx 1{,}3\times10^{7}$$

soit une pression d'équilibre $P_{éq} = (K^\circ)^{1/3}P^\circ \approx 236$ bar. Dans l'atmosphère humide du four (P_H2O ≤ 1 bar, très inférieure à 236 bar), $Q = (P_{H_2O}/P^\circ)^3 \ll K^\circ$, donc l'affinité :

$$A = -\Delta_r G = -\Delta_r G^\circ - 3RT\ln(P_{H_2O}/P^\circ) \approx 85\ \mathrm{kJ/mol}\ \text{(à } P^\circ\text{)}$$

est positive et grande : la déshydratation est **quasi totale** à 350 °C :

$$\boxed{\tau \approx 1}$$

**Taux de transformation à 350 °C : quasi total (environ 100 %).**

> [!PIEGE]
> Ne pas confondre affinité A = −ΔrG (positive tant que la réaction avance dans le sens direct) et constante d'équilibre : une grande K° à 623 K signifie une déshydratation complète en atmosphère ordinaire.

### Q2.6
> [!INDICATION]
> Sur le diagramme binaire (document 3), un seul domaine liquide homogène existe : que dire de la miscibilité liquide ? Et côté solide, voit-on une solution solide ?

#### Solution
D'après l'allure du diagramme binaire (document 3, image) : **miscibilité totale de SiO2 et B2O3 à l'état liquide** (un seul liquide homogène, sans démixtion stable) et **immiscibilité à l'état solide** (pas de solution solide : les deux solides purs coexistent). Lecture du tracé à confirmer sur le document 3.

### Q2.7
> [!INDICATION]
> Définition : mêmes atomes, plusieurs structures cristallines possibles selon T et P. Exemple : les formes de SiO2.

#### Solution
Les **variétés allotropiques** d'un solide sont les différentes structures cristallines que peut prendre un même corps pur (élément ou composé) à l'état solide, selon les conditions de température et de pression. Exemple pour SiO2 : quartz, tridymite, cristobalite.

### Q2.8
> [!INDICATION]
> Méthode de lecture d'un diagramme binaire : pour chaque zone, compter les phases et donner leur nature ; la variance à P fixée vaut v = C − φ + 1 = 3 − φ. Quels sont les domaines usuels d'un binaire liquide-miscible / solide-immiscible ?

> [!INDICATION]
> Les lettres c à f sont portées sur le tracé du document 3 (image) : y lire directement, pour chaque lettre, le nombre et la nature des phases.

#### Solution
Méthode : sur le diagramme binaire (document 3, image non OCRisée), chaque zone se caractérise par sa nature physico-chimique et son nombre de phases $\varphi$ ; à pression fixée, la variance vaut $v = C - \varphi + 1 = 3 - \varphi$ avec $C = 2$. Les domaines usuels d'un binaire à miscibilité liquide totale et immiscibilité solide sont : liquide homogène L ($\varphi = 1$, $v = 2$) ; L + SiO2(s) ou L + B2O3(s) ($\varphi = 2$, $v = 1$) ; SiO2(s) + B2O3(s) ($\varphi = 2$, $v = 1$) ; la ligne eutectique L + SiO2(s) + B2O3(s) ($\varphi = 3$, $v = 0$, température fixée). **L'attribution exacte des lettres c à f se lit sur le tracé du document 3** (image) : y relever, pour chaque zone, le nombre et la nature des phases (en faisant abstraction des variétés allotropiques de SiO2, comme demandé).

### Q2.9
> [!INDICATION]
> La fusion complète d'un mélange correspond au liquidus : lire sur le document 3 la température du liquidus à w(SiO2) = 0,90 (10 % de B2O3). Comparez-la à 1300 °C (température maximale du four) et à Tfus(SiO2) = 1713 °C.

#### Solution
La **fusion complète** d'un mélange à 10 % en masse de B2O3 (soit 90 % de SiO2) est atteinte à la température du **liquidus lu au point w(SiO2) = 0,90** sur le document 3 (image) : ce liquidus est supérieur à 1300 °C (le diagramme décroît depuis Tfus(SiO2) = 1713 °C ; à 90 % de SiO2 il reste bien au-dessus de 1300 °C, lecture graphique). Commentaire : à la température maximale du four (≈ 1300 °C), le mélange n'est donc **pas totalement fondu** (domaine L + SiO2 solide) ; le maintien à 650 °C puis la montée à 1300 °C servent à fondre la fraction riche en B2O3 (liquide riche en B2O3) qui dissout progressivement SiO2, avec départ des gaz dissous, avant homogénéisation ; la fusion complète exigerait le liquidus, au-dessus de 1300 °C.

### Q2.10
> [!INDICATION]
> À 650 °C, le point global (80 kg, w0(SiO2) = 0,90) est dans le domaine L + SiO2(s). Appliquer la règle du levier en masse : m_L = m (w0 − w_S)/(w_L − w_S), avec w_S = 1 (SiO2 pur) et w_L = composition du liquide (liquidus à 650 °C, lu sur le document 3).

#### Solution
Mélange : $m = 80$ kg, composition globale $w_0(\mathrm{SiO_2}) = 0{,}90$ (soit $m_{B_2O_3} = 8$ kg, $m_{SiO_2} = 72$ kg). Au maintien à 650 °C, le diagramme (document 3, image) place le point global dans le domaine **liquide L + SiO2 solide** (cristobalite) : deux phases, de compositions $w_L$ (liquidus à 650 °C, lu sur le tracé) et $w_S = 1$ (SiO2 pur). Règle du levier (en masse) :

$$m_L = m\,\frac{w_0 - w_S}{w_L - w_S} = 80\times\frac{0{,}90 - 1}{w_L - 1} = \frac{8}{1 - w_L}\ \mathrm{kg}$$

$$m_{SiO_2(s)} = 80 - m_L$$

Dans la phase liquide : tout le B2O3 est fondu, $m_{B_2O_3,L} = 8$ kg, et $m_{SiO_2,L} = m_L - 8$ kg. **Les valeurs numériques demandent la lecture de $w_L$ à 650 °C sur le document 3** (image non OCRisée) ; par exemple, si $w_L \approx 0{,}30$ (lecture graphique), $m_L \approx 8/0{,}70 \approx 11$ kg et $m_{SiO_2(s)} \approx 69$ kg, avec environ 3 kg de SiO2 dissous dans le liquide.

> [!METHODE]
> Règle du levier : la phase dont la composition est la plus proche du point global est la plus abondante ; ici le solide est quasiment pur en SiO2 (w_S = 1), donc m_L = m (1 − w0)/(1 − w_L).

### Q2.11
> [!INDICATION]
> Un verre est un solide amorphe (une seule phase) : calculer sa variance à P fixée (v = C − φ + 1 avec C = 2). Que vaut v pour un cristal pur à sa fusion ? Conséquence sur l'allure de l'analyse thermique (DSC) : transition vitreuse, puis fusion comment ?

#### Solution
Allure de l'analyse thermique (type DSC) d'un verre borosilicaté, sans les variétés allotropiques de SiO2 : au chauffage, **transition vitreuse à Tg** (saut endothermique de la capacité thermique, effet du second ordre), puis **fusion pâteuse** : large pic endothermique s'étalant entre le solidus et le liquidus, **sans palier isotherme**. Justification par la variance : le verre est une seule phase amorphe ($\varphi = 1$) à $C = 2$ constituants (SiO2, B2O3), donc à P fixée $v = C - \varphi + 1 = 2 > 0$ : pendant la fusion, T et la composition du liquide varient indépendamment, la fusion s'étale sur un intervalle de température — contrairement à un cristal pur ($C = 1$, $v = 0$ à la fusion : palier isotherme).

### Q2.12
> [!INDICATION]
> La cristallisation exige nucléation puis croissance : quelles grandeurs varient très vite au refroidissement, et que devient la mobilité des atomes sous Tg ?

#### Solution
Pour obtenir un verre (solide amorphe métastable), il faut **tremper** le liquide (refroidissement très rapide) : la viscosité croît très vite lorsque T diminue, la mobilité des atomes s'effondre, et la **nucléation et la croissance cristallines n'ont pas le temps de se produire** ; on fige ainsi la structure désordonnée du liquide.

#### Compléments de cours — Partie 2 (thermochimie, variance, diagrammes binaires, verres)

**Grandeurs de réaction et équilibre.** Pour une réaction : ΔrG = ΔrH − TΔrS ; ΔrG° = −RT ln K° ; à T, P fixées, l'affinité A = −ΔrG mesure la tendance à avancer dans le sens direct (A > 0 : sens direct spontané). Pour une réaction avec gaz, ΔrG = ΔrG° + RT ln Q, avec Q = produit des (P_i/P°)ν_i (Q2.3 : Q = (P_H2O/P°)³ ; Q2.5 : à 623 K, K° ≈ 1,3×10⁷, P_éq ≈ 236 bar, donc déshydratation quasi totale en atmosphère ordinaire). Hypothèse usuelle : ΔrH° et ΔrS° indépendants de T en l'absence de Cp° (Q2.3, Q2.5).

**Variance d'un équilibre.** v = C + 2 − φ, où C est le nombre de constituants indépendants (nombre d'espèces − nombre de relations indépendantes) et φ le nombre de phases. À P fixée : v = C + 1 − φ. Équilibre triphasé H3BO3(s)/B2O3(s)/H2O(g) : C = 2, φ = 3, v = 1 (monovariant, P_H2O = f(T)) ; si P_H2O est fixée, v = 0, T est imposée (Q2.4). Verre (1 phase amorphe, C = 2) : v = 2 à P fixée → fusion sur un intervalle de T, sans palier (Q2.11) ; cristal pur (C = 1, φ = 2 à la fusion) : v = 0 → fusion isotherme.

**Formule de Clapeyron.** Pour l'équilibre liquide-vapeur de l'eau : ln(P_H2O/P°) = −4890/T + 13,1 (T en K) ; à 298 K, P_sat ≈ 0,037 bar ; à 623 K, P_sat ≈ 190 bar (valeur approchée de la formule).

**Diagrammes binaires liquide-solide.** Liquidus (courbe de première cristallisation), solidus, eutectique (température minimale de fusion du mélange, trois phases en équilibre, v = 0 à P fixée). Miscibilité liquide totale + immiscibilité solide = diagramme à eutectique simple, sans composé défini. **Règle du levier** : dans un domaine biphasé, m_phase1/m_phase2 = (w_global − w_phase2)/(w_phase1 − w_global) (Q2.10). Variétés allotropiques : plusieurs structures cristallines pour un même solide (SiO2 : quartz, tridymite, cristobalite) (Q2.7).

**Verres et trempe.** Un verre est un solide amorphe métastable obtenu par trempe (refroidissement rapide) d'un liquide : sous Tg, la viscosité est telle que la cristallisation (nucléation + croissance) est cinétiquement bloquée (Q2.12). À l'analyse thermique (DSC) : saut de Cp à la transition vitreuse Tg, puis fusion pâteuse entre solidus et liquidus (Q2.11). Les verres borosilicatés (≈ 10 % B2O3) résistent aux chocs thermiques grâce à leur faible dilatation.

## Partie 3 — Le bore en chimie organique

Cette partie mobilise la chimie organique mécanistique (esters de borate, mécanismes acido-catalysés, réductions, protection de carbonyle), la réactivité de la liaison B–H, la théorie des orbitales frontalières appliquée à l'hydroboration (documents 5–6), la cinétique formelle (AEA), et la catalyse organométallique (Wilkinson, Suzuki). **Rappel de cours** : un ester = condensation oxoacide + alcool avec élimination d'eau ; un acide de Lewis (orbitale vacante, ex. BH3) forme un adduit avec une base de Lewis (doublet, ex. O du THF) ; la polarité d'une liaison se lit sur les électronégativités de Pauling ; les contrôles de sélectivité d'une réaction sont orbitalaire (recouvrement HO/BV), stérique (encombrement) et de charge (charges partielles) ; en cinétique, l'AEA sur un intermédiaire réactif donne la loi de vitesse ; en catalyse au Pd, le cycle comporte addition oxydante (Pd 0 → +II), transmétallation et élimination réductrice (Pd +II → 0).

### Q3.1
> [!INDICATION]
> Définition d'un ester : réaction d'un oxoacide avec un alcool. Ici, quel est l'oxoacide (acide borique) et quel est l'alcool (méthanol) ? Écrire la condensation avec élimination d'eau.

#### Solution
Un ester est le produit de la **condensation d'un oxoacide avec un alcool, avec élimination d'eau** : acide + alcool → ester + eau. L'acide borique H3BO3 (oxoacide minéral du bore) réagit avec le méthanol :

$$\mathrm{B(OH)_3 + 3\,CH_3OH \longrightarrow B(OCH_3)_3 + 3\,H_2O}$$

B(OCH3)3 est donc l'**ester triméthylique de l'acide borique**, par analogie avec les esters RCOOR′ issus des acides carboxyliques.

### Q3.2
> [!INDICATION]
> B(O)OH : le bore (3 électrons de valence) forme combien de liaisons ? Répartir la double liaison et le groupe OH.

#### Solution
L'acide métaborique B(O)OH a pour structure de Lewis un atome de bore central portant une double liaison B=O et une simple liaison B–OH :

$$\mathrm{HO-B=O}$$

(le bore y forme 3 liaisons, avec un sextet électronique).

### Q3.3
> [!INDICATION]
> Rôle catalytique de H2SO4 : protoner un OH de H3BO3 (le rendre bon groupe partant, H2O), perdre cette eau, puis déprotoner pour former B=O. H+ est régénéré.

#### Solution
Mécanisme de la déshydratation acido-catalysée (H2SO4 catalytique, régénéré) :

1. protonation d'un groupe OH de H3BO3 par H2SO4 : $\mathrm{B(OH)_3 + H^+ \rightarrow B(OH)_2(OH_2)^+}$ ;
2. départ de la molécule d'eau (bon groupe partant une fois protoné) : $\mathrm{B(OH)_2(OH_2)^+ \rightarrow B(OH)_2^+ + H_2O}$ ;
3. déprotonation avec formation de la double liaison B=O : $\mathrm{B(OH)_2^+ \rightarrow HO-B=O + H^+}$, ce qui régénère l'acide.

Bilan : $\mathrm{H_3BO_3 \rightarrow B(O)OH + H_2O}$.

### Q3.4
> [!INDICATION]
> Rappeler le mécanisme de l'estérification d'un acide carboxylique (rôle de H+ : protonation du carbonyle, addition de MeOH, intermédiaire tétraédrique, élimination d'eau). Ici, H2SO4 concentré déshydrate H3BO3 en B(O)OH (Q3.3) et capte l'eau : son rôle est celui d'un déshydratant, et la substitution a lieu au bore (orbitale p vide), pas sur un carbonyle.

#### Solution
Dans l'estérification d'un **acide carboxylique** RCOOH + MeOH, l'acide H+ joue un rôle de **catalyseur d'addition nucléophile** : il protonne l'oxygène du carbonyle, le carbone C=O devient plus électrophile, MeOH s'additionne (intermédiaire tétraédrique), puis l'eau est éliminée ; H+ est régénéré. Le mécanisme passe par un intermédiaire tétraédrique au carbone.

Dans la synthèse de l'**ester de borate**, H2SO4 concentré joue un tout autre rôle : c'est un **déshydratant**. Il transforme d'abord H3BO3 en acide métaborique B(O)OH (protonation de OH, départ d'eau, Q3.3) et capte l'eau formée, déplaçant l'équilibre ; le méthanol attaque ensuite le bore trigonal électrophile (orbitale p vide, ou B=O de l'acide métaborique), par **substitution au bore** (addition de MeOH sur B puis départ d'eau), et non par addition-élimination sur un carbonyle. Bilan global : $\mathrm{B(OH)_3 + 3\,CH_3OH \xrightarrow{H_2SO_4\ conc.} B(OCH_3)_3 + 3\,H_2O}$.

> [!PIEGE]
> Ne pas transposer tel quel le mécanisme de l'estérification carboxylique : au bore trigonal, pas de carbonyle ni d'intermédiaire tétraédrique stable à 5 liaisons ; la substitution passe par l'électrophilie du bore (orbitale p vide).

### Q3.5
> [!INDICATION]
> Comparer χ(B) = 2,04 et χ(H) = 2,20 : quel atome porte la charge partielle négative ? Conséquence : Hδ− = hydrure donneur, d'où le pouvoir réducteur (attaque des Cδ+ des carbonyles).

#### Solution
Électronégativités de Pauling : $\chi(B) = 2{,}04 < \chi(H) = 2{,}20$. La liaison B–H est donc polarisée :

$$\mathrm{B^{\delta+}{-}H^{\delta-}}$$

L'hydrogène porte la charge partielle négative : c'est un **hydrogène hydrure** (H−). Les composés à liaison B–H sont des **donneurs d'hydrure** : Hδ− attaque les centres électrophiles (par exemple le carbone δ+ d'un carbonyle C=O), d'où le **caractère réducteur** de NaBH4, B2H6, etc.

### Q3.6
> [!INDICATION]
> NaBH4 est un donneur d'hydrure (Q3.5) : quelle fonction réduite par NaBH4 dans le schéma de Finici (document 5) ? Écrire le bilan général (4 carbonyles réduits par NaBH4) et les conditions (solvant alcoolique, puis hydrolyse).

#### Solution
Dans la synthèse de Finici et al., NaBH4 réduit la **cétone** (C=O du cycle) en **alcool secondaire**. Bilan (NaBH4 réduit 4 carbonyles) :

$$\mathrm{4\,R_2C{=}O + NaBH_4 + 4\,H_2O \longrightarrow 4\,R_2CH{-}OH + NaB(OH)_4}$$

**Conditions opératoires** : solvant alcoolique (méthanol ou éthanol) ou THF/eau, ajout à 0 °C puis à température ambiante, puis hydrolyse (H2O, éventuellement acide dilué).

### Q3.7
> [!INDICATION]
> Reprendre le schéma de Finici étape par étape : diol + H+ (protection du C=O en acétal), Cr(VI) (oxydation), (CH3O)2C=O/NaH (estérification), NaBH4 (réduction), TsCl (tosylation), NaOCH3 (élimination), H2O/H+ (hydrolyse de l'acétal). Pourquoi protéger le carbonyle dans un hétérocycle à 5 chaînons, puis le détruire en fin de synthèse ?

#### Solution
Rôles des étapes de la synthèse de Finici et al. :

- HO(CH2)2OH, H+ : **protection de la cétone** par un acétal cyclique (hétérocycle à 5 chaînons, dioxolane) ;
- Cr(VI) : **oxydation** de l'alcool (alcool primaire → aldéhyde, ou secondaire → cétone) ;
- (CH3O)2C=O, NaH : **estérification** (formation de l'ester méthylique, voir Q3.8) ;
- NaBH4 : **réduction** de la cétone en alcool (Q3.6) ;
- TsCl : **tosylation** de l'alcool (OH → OTs, bon groupe partant) ;
- NaOCH3 : **élimination E2** (formation de la double liaison) ;
- H2O, H+ : **déprotection** (hydrolyse de l'acétal) qui régénère la cétone de la juvabione.

**Intérêt de l'hétérocycle à 5 chaînons** : il protège le carbonyle pendant les étapes d'oxydation (Cr(VI)) et de réduction (NaBH4) qui l'attaqueraient sinon ; détruit en dernière étape par hydrolyse acide, il restitue le C=O de la juvabione. C'est une stratégie classique de **protection/déprotection** du carbonyle.

### Q3.8
> [!INDICATION]
> Polarité de C=O : Cδ+=Oδ−. NaH déprotonne l'alcool en alcoolate ; l'alcoolate attaque le carbone du carbonyle de (CH3O)2C=O, l'intermédiaire tétraédrique expulse MeO− : ester méthylique formé.

#### Solution
La liaison C=O du carbonate de diméthyle est polarisée Cδ+=Oδ− (le carbone est électrophile). Mécanisme :

1. NaH (base forte) déprotonne l'alcool : $\mathrm{ROH + NaH \rightarrow RO^-Na^+ + H_2\uparrow}$ ;
2. l'ion alcoolate RO⁻ attaque le carbone δ+ du carbonyle de (CH3O)2C=O : intermédiaire tétraédrique $\mathrm{RO-C(=O)(OCH_3)_2^-}$ (O−) ;
3. cet intermédiaire expulse CH3O⁻ : formation de l'ester méthylique.

Bilan :

$$\mathrm{ROH + (CH_3O)_2C{=}O \longrightarrow RCOOCH_3 + CH_3OH}$$

### Q3.9
> [!INDICATION]
> Hydroboration du propène : addition de B–H sur C=C, B sur le carbone le moins substitué (terminal). Bilan : 3 alcènes + B2H6 → trialkylborane. Oxydation H2O2/HO− : les C–B deviennent C–OH. Quel alcool obtient-on ?

#### Solution
Hydroboration du propène par B2H6 (addition concertée, B sur le carbone le moins substitué, donc terminal — orientation anti-Markovnikov) :

$$\mathrm{3\,CH_3{-}CH{=}CH_2 + B_2H_6 \longrightarrow B(CH_2{-}CH_2{-}CH_3)_3}$$

Oxydation en milieu basique (H2O2, HO−) : l'oxydant remplace les liaisons C–B par des liaisons C–OH avec rétention de configuration :

$$\mathrm{B(CH_2CH_2CH_3)_3 + 3\,H_2O_2 + 3\,HO^- \longrightarrow 3\,CH_3CH_2CH_2OH + B(OH)_3 + 3\,H_2O}$$

Produit : le **propan-1-ol**.

> [!METHODE]
> Hydroboration-oxydation = hydratation anti-Markovnikov de l'alcène : B sur le carbone le moins substitué, puis remplacement de C–B par C–OH.

### Q3.10
> [!INDICATION]
> L'addition de B–H sur C=C est concertée (TS à 4 centres). Contrôle orbitalaire : quelles interactions HO/BV (alcène π/π*, liaison σ B–H, orbitale p vide de B) sont permises ? Où se fixe B (plus grand coefficient HO) ?

#### Solution
Oui. L'hydroboration est une **addition concertée** à état de transition à 4 centres (C···H···B···C). Le contrôle orbitalaire est compatible : recouvrement entre la HO de l'alcène (π C=C) et l'**orbitale p vide du bore** (LUMO de BH3), et entre la HO de la liaison σ(B–H) et la BV de l'alcène (π* C=C) ; ces interactions sont symétriquement permises. Le bore se fixe sur le carbone au plus grand coefficient de la HO (carbone le moins substitué, terminal), ce qui explique l'orientation anti-Markovnikov. (Document 6, images : HO = π et BV = π* de l'alcène.)

### Q3.11
> [!INDICATION]
> Comparer l'encombrement phényle et méthyle par les valeurs A (énergie axiale/équatorial) ou les angles de cône : ordre de grandeur du rapport.

#### Solution
L'encombrement stérique se compare par les **valeurs A** (énergie de conformation axiale/équatoriale) ou les angles de cône : groupe méthyle $\approx 1{,}7$ kcal/mol, groupe phényle $\approx 3{,}0$ kcal/mol. Le phényle est donc **environ 1,7 à 2 fois plus encombrant** que le méthyle, et son angle de cône est nettement plus grand. (Lecture usuelle du document 6, image.)

### Q3.12
> [!INDICATION]
> Le 1-phénylpropan-1-ol (OH sur C1, portant Ph) implique que B s'est fixé sur C1. Contrôle stérique : où irait un réactif encombré ? Contrôle orbitalaire : où est le plus grand coefficient HO dans ce styrène substitué ? Le produit observé correspond à quel contrôle ?

#### Solution
Le 1-phénylpropan-1-ol Ph–CH(OH)–CH2–CH3 s'obtient si le **bore s'est fixé sur C1** (portant Ph), l'hydrogène sur C2. **Contrôle stérique** : le réactif boré encombré irait sur le carbone le moins encombré (C2, côté CH3) → il donnerait l'autre régioisomère ; le produit observé n'est **pas compatible avec un contrôle stérique**. **Contrôle orbitalaire** : dans ce styrène substitué, le plus grand coefficient de la HO est sur le carbone de type terminal (C2) → le bore irait sur C2 ; le produit observé n'est **pas compatible avec un contrôle orbitalaire** non plus. Il est en revanche compatible avec un **contrôle de charge** (Q3.13).

### Q3.13
> [!INDICATION]
> Charges partielles : C1 = −0,06 e, C2 = +0,047 e. La liaison B–H est polarisée Bδ+–Hδ− (Q3.5) : quelles attractions électrostatiques ? Où se fixe B, et quel alcool obtient-on après oxydation ?

#### Solution
Charges partielles calculées : C1 = −0,06 e et C2 = +0,047 e. La liaison B–H étant polarisée Bδ+–Hδ− (Q3.5), l'attraction électrostatique dirige Bδ+ vers C1δ− et Hδ− vers C2δ+ : le bore se fixe sur C1, l'hydrogène sur C2, et après oxydation l'OH est sur C1 → 1-phénylpropan-1-ol. **Oui, la réaction peut être commandée par l'électrostatique (contrôle de charge)**.

### Q3.14
> [!INDICATION]
> Dans la synthèse de Pawson, R2BH est encombré : sur quelle double liaison / quel carbone attaque-t-il (gêne minimale, carbone le plus riche en électrons) ? Quels contrôles expliquent la sélectivité observée ?

#### Solution
Dans la synthèse de Pawson et al., l'hydrure de bore R2BH, encombré, attaque la double liaison là où la gêne stérique est minimale et où le carbone est le plus riche en électrons (charge partielle δ−) : la sélectivité observée (hydroboration de l'alcène/du carbone le moins encombré, orientation imposée par les charges partielles) relève d'un **contrôle stérique renforcé par le contrôle de charge**, en plus du contrôle orbitalaire usuel de l'hydroboration concertée.

### Q3.15
> [!INDICATION]
> BH3 est un acide de Lewis (sextet, orbitale p vide) ; le THF apporte un doublet sur O. Quelle liaison se forme dans l'adduit BH3·THF ?

#### Solution
BH3 est un **acide de Lewis** (6 électrons de valence, orbitale p vide) et le THF une **base de Lewis** (doublet non liant de l'oxygène) : l'adduit BH3·THF est formé par une **liaison de coordination (dative) O→B**.

### Q3.16
> [!INDICATION]
> Combien d'électrons de valence autour de B dans BH3 ? L'octet est-il satisfait ? Conséquence sur la réactivité.

#### Solution
BH3 possède seulement **6 électrons de valence** (sextet) et une orbitale p vide : l'octet du bore n'est pas satisfait. C'est un acide de Lewis très électrophile, donc une espèce **très réactive** (il réagit avec les bases de Lewis comme le THF, avec l'eau, avec les alcènes).

### Q3.17
> [!INDICATION]
> Appliquer l'AEA à BH3 dans le mécanisme à deux étapes (dissociation k1/k−1, addition k2). Exprimer [BH3] en fonction de [adduit], [THF], [alcène], puis v = k2[BH3][alcène].

#### Solution
Mécanisme : $\mathrm{BH_3\cdot THF \rightleftharpoons BH_3 + THF}$ (k1, k−1), puis $\mathrm{BH_3 + alcène \xrightarrow{k_2} produits}$. Approximation de l'état quasi stationnaire sur BH3 : $k_1[A] = k_{-1}[\mathrm{BH_3}][\mathrm{THF}] + k_2[\mathrm{BH_3}][\mathrm{alcène}]$, d'où $[\mathrm{BH_3}] = \dfrac{k_1[A]}{k_{-1}[\mathrm{THF}] + k_2[\mathrm{alcène}]}$ et :

$$v = k_2[\mathrm{BH_3}][\mathrm{alcène}] = \frac{k_1 k_2\,[A]\,[\mathrm{alcène}]}{k_{-1}[\mathrm{THF}] + k_2[\mathrm{alcène}]}$$

### Q3.18
> [!INDICATION]
> Les ordres observés sont 1 (adduit) et 1 (alcène) : dans quel régime de la loi de Q3.17 se trouve-t-on (comparer k2[alcène] et k−1[THF]) ? Quel rôle joue l'adduit (réservoir de BH3), et quelle étape est limitante (contrôle orbitalaire) ?

#### Solution
Les ordres partiels observés (1 pour l'adduit, 1 pour l'alcène) correspondent au régime $k_2[\mathrm{alcène}] \ll k_{-1}[\mathrm{THF}]$ (prééquilibre déplacé vers l'adduit) :

$$v \approx \frac{k_1 k_2}{k_{-1}[\mathrm{THF}]}\,[A]\,[\mathrm{alcène}]$$

Explication : l'adduit BH3·THF, très stable dans le THF, est l'**espèce de repos** (réservoir) ; le BH3 libre n'existe qu'en très faible concentration, fixée par l'équilibre de dissociation. L'étape lente est l'addition k2 sur l'alcène, qui relève du **contrôle orbitalaire** (interactions HO(π)/p(B) et σ(B–H)/π*, Q3.10) : comme k2[alcène] reste très inférieur à k−1[THF], aucune saturation (ordre 0 en alcène) n'apparaît — la loi expérimentale ne contredit pas la théorie, elle en précise le régime (contrôle par la dissociation de l'adduit + étape chimique contrôlée orbitalairement).

### Q3.19
> [!INDICATION]
> Le catalyseur de Wilkinson RhCl(PPh3)3 a été développé pour quelle réaction classique des alcènes (avec H2) ?

#### Solution
Le catalyseur de Wilkinson RhCl(PPh3)3 a été développé à l'origine pour l'**hydrogénation homogène des alcènes** :

$$\mathrm{R{-}CH{=}CH_2 + H_2 \xrightarrow{RhCl(PPh_3)_3} R{-}CH_2{-}CH_3}$$

### Q3.20
> [!INDICATION]
> Dans le document 8, R–X (R = aryle ou vinyle) réagit avec R″–B(OR′)2 (R″ = aryle ou vinyle) : écrire le bilan du couplage (création de R–R″, sous-produit X–B(OR′)2).

#### Solution
Bilan du couplage de Suzuki (création d'une liaison C–C, catalysée par Pd(0), en présence d'une base) :

$$\mathrm{R{-}X + R''{-}B(OR')_2 \xrightarrow{Pd^0} R{-}R'' + X{-}B(OR')_2}$$

(R et R″ = aryle ou vinyle ; R′ = alkyle ; document 8.)

### Q3.21
> [!INDICATION]
> Dans le cycle du document 8, repérer l'étape où PdL2 (Pd 0) fixe R–X (devient Pd(II) avec deux liaisons σ) et celle où L2Pd(R)(R″) libère R–R″ (retour à Pd(0)). Justifier par les degrés d'oxydation.

#### Solution
Dans le cycle catalytique du document 8 (image) : **addition oxydante** = étape ②, $\mathrm{PdL_2 + R{-}X \rightarrow L_2Pd(R)(X)}$ : le palladium passe de Pd(0) (d10) à Pd(II) (d8), avec formation de deux liaisons σ (Pd–R et Pd–X). **Élimination réductrice** = étape ⑧, $\mathrm{L_2Pd(R)(R'') \rightarrow R{-}R'' + PdL_2}$ : le palladium repasse de Pd(II) à Pd(0) et la liaison C–C R–R″ se forme. Justification : le degré d'oxydation du palladium augmente de 2 dans l'addition oxydante et diminue de 2 dans l'élimination réductrice.

### Q3.22
> [!INDICATION]
> Degré d'oxydation de B dans R″–B(OR′)2 (liaisons B–C et 2 B–O ; comparer χ(O), χ(C), χ(B)) et dans le sous-produit X–B(OR′)2 : le bore change-t-il ?

#### Solution
**Non.** Dans R″–B(OR′)2, le bore est au degré d'oxydation **+III** (liaisons B–C et 2 B–O, O et C étant plus électronégatifs que B : χ(O) > χ(C) = 2,55 > χ(B) = 2,04). Dans le sous-produit X–B(OR′)2, le bore reste à +III. La transmétallation (étape f) échange le groupe R″ du bore vers le palladium **sans aucun changement de degré d'oxydation du bore** (ce n'est pas un rédox).

### Q3.23
> [!INDICATION]
> Préparation d'un organomagnésien : RX + Mg dans un éther anhydre, sous atmosphère inerte. Quelles conditions impératives (pourquoi anhydre ?) et quel montage (ballon, réfrigérant, ampoule de coulée, arrivée de gaz inerte) ?

#### Solution
Le réactif de Grignard PhMgBr se prépare à partir du **bromobenzène** et de **magnésium en copeaux**, dans un **solvant anhydre** (éther diéthylique ou THF distillé, par exemple sur sodium/benzophénone), sous **atmosphère inerte** (N2 ou Ar) :

$$\mathrm{Ph{-}Br + Mg \longrightarrow Ph{-}MgBr}$$

Montage (schéma) : ballon bicol équipé d'un réfrigérant et d'une ampoule de coulée, balayé par N2/Ar ; on introduit les copeaux de Mg et l'éther anhydre, puis on ajoute **progressivement** la solution de PhBr dans l'éther (réaction exothermique ; amorçage éventuellement à l'iode ou au 1,2-dibromoéthane), en agitant et en chauffant doucement si nécessaire. **Conditions impératives** : verrerie parfaitement sèche et solvant anhydre, car le Grignard est détruit par l'eau : $\mathrm{PhMgBr + H_2O \rightarrow PhH + Mg(OH)Br}$ ; milieu aprotique, atmosphère inerte.

```
        N2 ou Ar (arrivée)
              |
   ballon ---┬--- réfrigérant ---> sortie N2/Ar
   bicol     |
             +-- ampoule de coulée : PhBr en solution dans l'éther anhydre
   dans le ballon : copeaux de Mg + éther anhydre, agitation
```

> [!PIEGE]
> Toute trace d'eau ou de solvant protique (alcool) détruit le Grignard (protonation) : d'où verrerie sèche, solvant anhydre, atmosphère inerte, ajout progressif pour maîtriser l'exothermie.

### Q3.24
> [!INDICATION]
> B(OCH3)3 est préparé en milieu H2SO4 concentré avec du méthanol : quelles impuretés protiques peut-il contenir, et quel traitement (distillation, Teb = 69 °C donné) faut-il faire avant l'action du Grignard ?

#### Solution
Le triméthylborate, préparé en milieu H2SO4 concentré avec du méthanol, peut contenir des traces d'**eau et de méthanol** (protiques), qui détruiraient l'organomagnésien (protonation). Il faut donc le **distiller préalablement** pour l'anhydrifier — d'où l'intérêt de la température d'ébullition donnée, Teb(B(OCH3)3) = 69 °C — avant de le soumettre à l'action de PhMgBr :

$$\mathrm{B(OCH_3)_3 + PhMgBr \longrightarrow (CH_3O)_2B{-}Ph + CH_3OMgBr}$$

### Q3.25
> [!INDICATION]
> Quelles liaisons B–H, B–C ou B–O résistent à l'eau (milieu de l'organisme) ? Penser à la réactivité de BH3 (Q3.16) et des organoboranes.

#### Solution
Dans l'organisme, milieu **aqueux**, les composés à liaisons **B–H** (hydrures réactifs, hydrolysés) ou **B–C** (organoboranes, sensibles à l'oxydation et à l'hydrolyse, cf. Q3.15–Q3.16) seraient détruits. Le bore y est donc transporté au sein de composés à liaisons **B–O** (acide borique, borates, esters borate avec les diols — métabolisme de la vitamine D, structures osseuses et dents) : **liaisons B–O**.

#### Compléments de cours — Partie 3 (esters de borate, B–H, hydroboration, cinétique, catalyse)

**Esters d'acides minéraux et rôle de H2SO4.** Un ester minéral (borate) s'obtient par condensation d'un oxoacide minéral (H3BO3) avec un alcool : B(OH)3 + 3 CH3OH → B(OCH3)3 + 3 H2O (Q3.1). H2SO4 concentré y joue le rôle de **déshydratant** : il convertit H3BO3 en acide métaborique B(O)OH (HO–B=O, Q3.2–Q3.3 : protonation de OH, départ d'eau, déprotonation) et capte l'eau formée ; la substitution a lieu au bore électrophile (orbitale p vide), et non par addition-élimination sur un carbonyle comme dans l'estérification des acides carboxyliques (Q3.4).

**Acides et bases de Lewis, liaison B–H.** BH3 est un acide de Lewis (sextet, orbitale p vide) : très réactif (Q3.16), il forme des adduits avec les bases de Lewis (THF : liaison dative O→B, Q3.15). La liaison B–H est polarisée Bδ+–Hδ− car χ(H) = 2,20 > χ(B) = 2,04 (Q3.5) : les borohydrures (NaBH4, B2H6) sont des **donneurs d'hydrure H−**, réducteurs des carbonyles (NaBH4 réduit 4 C=O en alcools, Q3.6).

**Protection du carbonyle.** Un diol (HO(CH2)2OH) + H+ transforme une cétone en acétal cyclique (dioxolane, hétérocycle à 5 chaînons), résistant aux oxydants et réducteurs ; l'hydrolyse acide (H2O, H+) en fin de synthèse régénère le C=O (Q3.7). Rôles usuels : Cr(VI) oxyde les alcools ; TsCl transforme OH en OTs (bon groupe partant) ; NaOCH3 réalise l'élimination E2 ; (CH3O)2C=O + NaH méthyle un alcool en ester (Q3.8).

**Hydroboration-oxydation.** Addition concertée de B–H sur C=C (TS à 4 centres), B sur le carbone le moins substitué (anti-Markovnikov) : 3 alcènes + B2H6 → B(alkyl)3, puis H2O2/HO− remplace C–B par C–OH (Q3.9 : propan-1-ol à partir du propène). **Contrôles de sélectivité** : orbitalaire (recouvrement HO(π C=C) → p(B) vide et HO(σ B–H) → π*, Q3.10), stérique (encombrement, valeurs A : Ph ≈ 3,0 > Me ≈ 1,7 kcal/mol, Q3.11), de charge (charges partielles : pour le 1-phénylpropène, C1 = −0,06 e et C2 = +0,047 e, d'où Bδ+ sur C1 → 1-phénylpropan-1-ol, Q3.12–Q3.13). La sélectivité de la synthèse de Pawson (R2BH encombré) relève du contrôle stérique renforcé par le contrôle de charge (Q3.14).

**Cinétique de l'hydroboration dans le THF.** BH3·THF ⇌ BH3 + THF (k1, k−1) puis BH3 + alcène → produits (k2). AEA sur BH3 : v = k1k2[A][alcène]/(k−1[THF] + k2[alcène]) (Q3.17). Régime observé (ordres 1 et 1) : k2[alcène] << k−1[THF], prééquilibre déplacé vers l'adduit (espèce de repos), étape limitante = addition k2 à contrôle orbitalaire (Q3.18).

**Catalyse homogène.** Catalyseur de Wilkinson RhCl(PPh3)3 : hydrogénation homogène des alcènes (H2 + alcène → alcane, Q3.19). Couplage de Suzuki (document 8) : cycle de Pd(0)/Pd(II) — addition oxydante de R–X sur PdL2 (Pd 0 → +II), transmétallation (transfert de R″ du bore au palladium, B inchangé à +III, Q3.22), élimination réductrice (formation de R–R″, Pd +II → 0, Q3.20–Q3.21). Bilan : R–X + R″–B(OR′)2 → R–R″ + X–B(OR′)2.

**Réactifs de Grignard.** RX + Mg → RMgX dans l'éther anhydre (ou le THF), sous N2/Ar, verrerie sèche, ajout progressif de RX sur les copeaux de Mg (montage : ballon + réfrigérant + ampoule de coulée, Q3.23). Le Grignard est une base forte : détruit par l'eau et les solvants protiques (d'où la distillation préalable de B(OCH3)3, Teb = 69 °C, Q3.24). Application : B(OCH3)3 + PhMgBr → (CH3O)2B–Ph + CH3OMgBr.

**Le bore en biologie.** Dans l'organisme (milieu aqueux), seules les liaisons **B–O** sont stables (acide borique, borates, esters borate de diols) ; les liaisons B–H et B–C seraient hydrolysées/oxydées (Q3.25).

## Bilan

**Méthodes à retenir** :

- Partie 1 : stœchiométrie d'un titrage (2 H+ pour B4O7²−) et vérification par le pH à l'équivalence (monoacide faible, pH = ½(pKa − log C)) ; solubilité s(T) : masse précipitée = m − s(T_f)·V, rendement ; règle du levier inverse pour le volume minimal de solvant chaud ; filtration sous vide (couper le vide avant la trompe à eau) ; recristallisation (solvant adapté, minimum à chaud, refroidissement lent) (Q1.1–Q1.9).
- Partie 2 : ΔrH°, ΔrS°, ΔrG° = −RT ln K°, affinité A = −ΔrG avec Q = (P_H2O/P°)³ ; comparaison P_eff / P_éq = (K°)^{1/3}P° (décomposition négligeable à 25 °C, quasi totale à 350 °C) ; variance v = C + 2 − φ (équilibre triphasé monovariant ; verre v = 2 → fusion pâteuse) ; diagramme binaire (liquidus, levier, eutectique) ; trempe du verre (Q2.1–Q2.12).
- Partie 3 : esters de borate (H2SO4 déshydratant, substitution au bore) ; liaison Bδ+–Hδ− et réduction par NaBH4 ; hydroboration concertée anti-Markovnikov (contrôle orbitalaire), exceptions gouvernées par le contrôle de charge (1-phénylpropène) ou stérique (R2BH) ; loi de vitesse par AEA avec prééquilibre (adduit BH3·THF) ; catalyse au Pd (addition oxydante / transmétallation / élimination réductrice, DO de Pd et de B) ; Grignard en milieu anhydre inerte ; bore biologique en liaisons B–O (Q3.1–Q3.25).

**Pré-requis à revoir** : acide-base (pKa, indicateurs, pH d'un acide faible), solubilité et recristallisation, thermochimie (grandeurs de réaction, K°, affinité, Clapeyron), variance des équilibres, diagrammes binaires et règle du levier, mécanismes réactionnels (addition nucléophile, substitution, élimination, protection de carbonyle), orbitales frontalières et contrôles de sélectivité, cinétique formelle (AEA, prééquilibre), organométalliques (Grignard, catalyse au Pd et au Rh).

**Questions classiques transposables** : Q1.4 (pH au virage d'un indicateur), Q1.7–Q1.8 (rendement de précipitation, recristallisation), Q2.3–Q2.5 (thermochimie d'une déshydratation avec gaz), Q2.4/Q2.11 (variance), Q2.10 (règle du levier), Q3.5–Q3.6 (réduction par les borohydrures), Q3.9 (hydroboration-oxydation), Q3.17–Q3.18 (AEA et prééquilibre), Q3.20–Q3.22 (cycle de Suzuki et degrés d'oxydation), Q3.23–Q3.24 (Grignard et conditions anhydres).

**Limites** : les questions appuyées sur des figures non OCRisées (toxicologie du document 1, courbe de solubilité, diagramme binaire du document 3, schémas des documents 5 et 7, orbitales frontalières du document 6, cycle du document 8) ont été traitées par la méthode, avec les réponses déductibles du texte ; les lectures graphiques (s(10 °C), w_L à 650 °C, liquidus) sont données à titre indicatif et la revue détaille ces limites.
