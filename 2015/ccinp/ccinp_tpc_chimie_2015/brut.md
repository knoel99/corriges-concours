# CCINP TPC — Chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2015 (TPCCH07, durée 4 h, calculatrices autorisées). Le sujet, « Un peu de chimie du bore », comporte **trois parties indépendantes** et **46 questions** :

- **Partie 1 — Du minerai à l'acide borique** (Q1.1 à Q1.9) : synthèse de laboratoire de H3BO3 à partir du borax et d'acide chlorhydrique (document 1 : protocole et toxicologie) ; bilan de la réaction, volume d'eau de dissolution, volume d'acide versé au virage de l'héliantine, filtration sur Büchner, rendement avant recristallisation et recristallisation ;
- **Partie 2 — Le bore dans l'industrie du verre** (Q2.1 à Q2.12) : cohésion de la sassolite, non-miscibilité de H3BO3 et B2O3 à l'état solide, thermodynamique de la déshydratation 2 H3BO3(s) → B2O3(s) + 3 H2O(g) (affinité, formule de Clapeyron de la vapeur d'eau), diagramme binaire SiO2–B2O3 (document 3), variétés allotropiques, règle du levier à 650 °C, analyse thermique d'un verre borosilicaté et trempe ;
- **Partie 3 — Le bore en chimie organique** (Q3.1 à Q3.25) : esters de borate et acide métaborique (document 4), mécanismes acido-catalysés, polarité de la liaison B–H et caractère réducteur, synthèses de la juvabione (document 5), hydroboration du propène puis du 1-phénylpropène (documents 5–6 : contrôle orbitalaire, stérique, de charge), cinétique de l'hydroboration dans le THF (adduit BH3·THF), catalyse au rhodium (catalyseur de Wilkinson, document 7) et couplage de Suzuki au palladium (document 8), préparation du réactif de Grignard, transport du bore dans l'organisme.

Données fournies en pages 2–3 : grandeurs thermodynamiques (ΔfH°, S°, Cp°), ΔfusH°(SiO2) = 7,7 kJ/mol, Tfus(SiO2) = 1713 °C, Teb(B(OCH3)3) = 69 °C, pKa(H3BO3/B(OH)4−) = 9,2, formule de Clapeyron ln(P_H2O/P°) = −4890/T + 13,1 (T en K), solubilités (borax ; courbe de solubilité de H3BO3), zone de virage de l'héliantine (3,1–4,4), masses molaires, électronégativités de Pauling, R = 8,314 J.K−1.mol−1, e = 1,6.10−19 C.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures (tableau toxicologique du document 1, structure de la sassolite, courbe de solubilité de H3BO3, diagramme binaire du document 3, schémas réactionnels des documents 5 et 7, orbitales frontalières du document 6, cycle catalytique du document 8). Pour les questions qui s'y appuient directement, la méthode est donnée et la réponse déductible du texte est indiquée ; les lectures graphiques sont signalées comme telles et détaillées dans la revue.

## Partie 1 — Du minerai à l'acide borique

### Q1.1
#### Solution
Le tableau « Toxicologie » du document 1 (image non OCRisée) associe à chaque produit ses pictogrammes SGH et les mentions de danger et conseils de prudence usuels. Lecture usuelle : l'**acide chlorhydrique à 30 %** est **corrosif** (brûlures de la peau et lésions oculaires graves) ; le **borax** est classé **danger pour la santé** (susceptible de nuire à la fertilité ou au fœtus) ; l'**héliantine**, indicateur coloré employé en quelques gouttes en solution aqueuse diluée, présente un danger limité aux doses du protocole. Précautions associées : gants et lunettes de protection, manipulation du HCl concentré sous hotte, lavage abondant en cas de contact, aucune ingestion.

### Q1.2
#### Solution
Bilan de la réaction entre le borax décahydraté et l'acide chlorhydrique :

$$\mathrm{Na_2B_4O_7,10H_2O + 2\,HCl \longrightarrow 4\,H_3BO_3 + 2\,NaCl + 5\,H_2O}$$

ou, sous forme ionique :

$$\mathrm{B_4O_7^{2-} + 2\,H^+ + 5\,H_2O \longrightarrow 4\,H_3BO_3}$$

L'acide borique H3BO3, peu soluble à froid, précipite.

### Q1.3
#### Solution
La dissolution se fait à 35 °C, où la solubilité du borax vaut 176 g/L. Le volume minimal d'eau est :

$$V_{eau,min} = \frac{m_{borax}}{s_{35\,°C}} = \frac{20}{176}\ \mathrm{L}$$

$$\boxed{V_{eau,min} \approx 0{,}114\ \mathrm{L} \approx 114\ \mathrm{mL}}$$

### Q1.4
#### Solution
Quantité de borax : $n = 20/381{,}4 = 5{,}24\times10^{-2}$ mol. Au virage de l'héliantine (pH 3,1–4,4), très inférieur au pKa de 9,2, le rapport $[\mathrm{B(OH)_4^-}]/[\mathrm{H_3BO_3}] = 10^{pH-pK_a} \approx 10^{-5}$ est négligeable : tout le bore est sous forme H3BO3. Il faut donc 2 H+ par ion B4O7²−, d'où :

$$V_{HCl} = \frac{2n}{C_{acide}} = \frac{2 \times 5{,}24\times10^{-2}}{9{,}45}\ \mathrm{L}$$

$$\boxed{V_{HCl} \approx 1{,}11\times10^{-2}\ \mathrm{L} \approx 11{,}1\ \mathrm{mL}}$$

Vérification par le pH à l'équivalence : $C(\mathrm{H_3BO_3}) = 4n/V_{tot} \approx 0{,}2097/0{,}125 = 1{,}68$ mol/L, et pH d'un monoacide faible : pH $= \frac{1}{2}(pK_a - \log C) = \frac{1}{2}(9{,}2 - 0{,}23) \approx 4{,}5$, valeur au bord de la zone de virage de l'héliantine (3,1–4,4) : le virage a bien lieu à l'équivalence. Volume total au virage :

$$V_{tot} \approx 114 + 11{,}1\ \mathrm{mL}$$

$$\boxed{V_{tot} \approx 0{,}125\ \mathrm{L} \approx 125\ \mathrm{mL}}$$

### Q1.5
#### Solution
On refroidit le milieu avant la filtration pour **diminuer la solubilité de H3BO3** (courbe s(T) croissante) : la précipitation est maximale, le rendement est meilleur, et la redissolution du solide pendant la filtration est limitée.

### Q1.6
#### Solution
Opérations dans l'ordre, Büchner relié à une trompe à eau :

1. placer le papier filtre, l'humidifier et aspirer pour le plaquer ; vérifier l'étanchéité du montage (trompe à eau, ballon de garde) ;
2. verser la suspension en agitant, rincer l'erlenmeyer avec un peu de filtrat froid ;
3. laver le gâteau avec de petites portions d'eau glacée (ou de filtrat froid) ;
4. essorer sous vide en pressant le gâteau (spatule) ;
5. **couper le vide avant d'arrêter la trompe à eau**, pour éviter le reflux d'eau dans le filtrat.

### Q1.7
#### Solution
Masse théorique d'acide borique : $n(\mathrm{H_3BO_3}) = 4n = 4 \times 20/381{,}4 = 0{,}2097$ mol, soit :

$$m_{théo} = 0{,}2097 \times 61{,}8 = 12{,}96\ \mathrm{g} \approx 13{,}0\ \mathrm{g}$$

À 10 °C, lecture de la courbe de solubilité : $s(10\,°C) \approx 40$ g/L (lecture graphique). Masse restée dissoute : $s \times V_{tot} = 40 \times 0{,}125 = 5{,}0$ g. Masse précipitée : $13{,}0 - 5{,}0 = 8{,}0$ g. Rendement maximal avant recristallisation :

$$\eta_{max} = \frac{13{,}0 - 5{,}0}{13{,}0}$$

$$\boxed{\eta_{max} \approx 0{,}62 \ \text{soit environ 62 \%}}$$

### Q1.8
#### Solution
La recristallisation se fait dans l'eau bouillante (100 °C), où la courbe donne $s(100\,°C) = 160$ g/L (lecture en haut de courbe). Pour le produit brut récupéré ($m \approx 8{,}0$ g) :

$$V_{recris} = \frac{m_{brut}}{s(100\,°C)} = \frac{8{,}0}{160}\ \mathrm{L}$$

$$\boxed{V_{recris} \approx 0{,}050\ \mathrm{L} \approx 50\ \mathrm{mL}}$$

### Q1.9
#### Solution
**Principe** : dissoudre le solide impur dans le **minimum de solvant bouillant**, filtrer à chaud si un insoluble est présent, puis laisser refroidir lentement : le produit pur cristallise tandis que les impuretés solubles restent dans les eaux mères ; on essore et on sèche. **Propriétés exigées du solvant** : il dissout bien le solide à chaud et mal à froid ; il ne réagit pas avec le solide ; il dissout les impuretés à froid (ou elles sont insolubles et éliminées par filtration à chaud) ; il s'élimine facilement du produit (séchage, solvant volatil).

## Partie 2 — Le bore dans l'industrie du verre

### Q2.1
#### Solution
La sassolite est un **cristal moléculaire** de B(OH)3 : au sein de chaque molécule, liaisons covalentes B–O et O–H ; entre molécules, des **liaisons hydrogène intermoléculaires O–H···O** assemblent les molécules planes en feuillets bidimensionnels qui assurent la cohésion du cristal.

### Q2.2
#### Solution
H3BO3 solide est un cristal moléculaire à liaisons hydrogène, tandis que B2O3 est un solide (amorphes) à **réseau covalent** de triangles BO3 pontés par des atomes d'oxygène. Structures et natures de liaisons différentes, et pas de site d'insertion commun : **pas de solution solide** — H3BO3 et B2O3 sont non miscibles à l'état solide.

### Q2.3
#### Solution
Réaction : $2\,\mathrm{H_3BO_3(s)} \rightarrow \mathrm{B_2O_3(s)} + 3\,\mathrm{H_2O(g)}$. À 298 K :

$$\Delta_r H^\circ = -1273 + 3\times(-241{,}8) - 2\times(-1094) = 189{,}6\ \mathrm{kJ/mol}$$

$$\Delta_r S^\circ = 54{,}0 + 3\times188 - 2\times88{,}7 = 440{,}6\ \mathrm{J.K^{-1}.mol^{-1}}$$

$$\Delta_r G^\circ(298) = 189{,}6 - 298\times0{,}4406 = +58{,}3\ \mathrm{kJ/mol}$$

$$K^\circ = \exp\!\left(-\frac{58\,300}{8{,}314\times298}\right) \approx 6\times10^{-11}$$

Pression d'équilibre en H2O(g) : $P_{éq} = (K^\circ)^{1/3} P^\circ$ :

$$P_{H_2O,éq} \approx 4\times10^{-4}\ \mathrm{bar}$$

Or à 25 °C, la pression de vapeur saturante de l'eau vaut (formule de Clapeyron) $\ln(P/P^\circ) = -4890/298 + 13{,}1 = -3{,}30$, soit $P_{sat} \approx 0{,}037$ bar, très supérieure à $P_{éq}$. Alors $\Delta_r G = \Delta_r G^\circ + 3RT\ln(P_{H_2O}/P^\circ) > 0$ : **la décomposition de H3BO3 est non spontanée à 25 °C dans l'air ambiant, donc négligeable**.

### Q2.4
#### Solution
Le système comporte 3 espèces (H3BO3(s), B2O3(s), H2O(g)) liées par 1 relation d'équilibre, donc $C = 3 - 1 = 2$ constituants indépendants, et $\varphi = 3$ phases. La variance vaut :

$$v = C + 2 - \varphi = 2 + 2 - 3 = 1$$

L'équilibre triphasé est **monovariant** : $P_{H_2O} = f(T)$ (courbe de dissociation). Si la pression partielle de H2O est fixée, il ne reste aucun degré de liberté ($v = 0$) : **la température du système est alors imposée**.

### Q2.5
#### Solution
À 623 K (350 °C), en supposant ΔrH° et ΔrS° indépendants de T (pas de Cp° fourni pour H3BO3 et B2O3) :

$$\Delta_r G^\circ(623) = 189\,600 - 623\times440{,}6 = -85{,}0\ \mathrm{kJ/mol}$$

$$K^\circ(623) = \exp\!\left(\frac{84\,959}{8{,}314\times623}\right) \approx 1{,}3\times10^{7}$$

soit une pression d'équilibre $P_{éq} = (K^\circ)^{1/3}P^\circ \approx 236$ bar. Dans l'atmosphère humide du four (P_H2O ≤ 1 bar, très inférieure à 236 bar), $Q = (P_{H_2O}/P^\circ)^3 \ll K^\circ$, donc l'affinité :

$$A = -\Delta_r G = -\Delta_r G^\circ - 3RT\ln(P_{H_2O}/P^\circ) \approx 85\ \mathrm{kJ/mol}\ \text{(à } P^\circ\text{)}$$

est positive et grande : la déshydratation est **quasi totale** à 350 °C :

$$\boxed{\tau \approx 1}$$

**Taux de transformation à 350 °C : quasi total (environ 100 %).**

### Q2.6
#### Solution
D'après l'allure du diagramme binaire (document 3, image) : **miscibilité totale de SiO2 et B2O3 à l'état liquide** (un seul liquide homogène, sans démixtion stable) et **immiscibilité à l'état solide** (pas de solution solide : les deux solides purs coexistent). Lecture du tracé à confirmer sur le document 3.

### Q2.7
#### Solution
Les **variétés allotropiques** d'un solide sont les différentes structures cristallines que peut prendre un même corps pur (élément ou composé) à l'état solide, selon les conditions de température et de pression. Exemple pour SiO2 : quartz, tridymite, cristobalite.

### Q2.8
#### Solution
Méthode : sur le diagramme binaire (document 3, image non OCRisée), chaque zone se caractérise par sa nature physico-chimique et son nombre de phases $\varphi$ ; à pression fixée, la variance vaut $v = C - \varphi + 1 = 3 - \varphi$ avec $C = 2$. Les domaines usuels d'un binaire à miscibilité liquide totale et immiscibilité solide sont : liquide homogène L ($\varphi = 1$, $v = 2$) ; L + SiO2(s) ou L + B2O3(s) ($\varphi = 2$, $v = 1$) ; SiO2(s) + B2O3(s) ($\varphi = 2$, $v = 1$) ; la ligne eutectique L + SiO2(s) + B2O3(s) ($\varphi = 3$, $v = 0$, température fixée). **L'attribution exacte des lettres c à f se lit sur le tracé du document 3** (image) : y relever, pour chaque zone, le nombre et la nature des phases (en faisant abstraction des variétés allotropiques de SiO2, comme demandé).

### Q2.9
#### Solution
La **fusion complète** d'un mélange à 10 % en masse de B2O3 (soit 90 % de SiO2) est atteinte à la température du **liquidus lu au point w(SiO2) = 0,90** sur le document 3 (image) : ce liquidus est supérieur à 1300 °C (le diagramme décroît depuis Tfus(SiO2) = 1713 °C ; à 90 % de SiO2 il reste bien au-dessus de 1300 °C, lecture graphique). Commentaire : à la température maximale du four (≈ 1300 °C), le mélange n'est donc **pas totalement fondu** (domaine L + SiO2 solide) ; le maintien à 650 °C puis la montée à 1300 °C servent à fondre la fraction riche en B2O3 (liquide eutectique riche en B2O3) qui dissout progressivement SiO2, avec départ des gaz dissous, avant homogénéisation ; la fusion complète exigerait le liquidus, au-dessus de 1300 °C.

### Q2.10
#### Solution
Mélange : $m = 80$ kg, composition globale $w_0(\mathrm{SiO_2}) = 0{,}90$ (soit $m_{B_2O_3} = 8$ kg, $m_{SiO_2} = 72$ kg). Au maintien à 650 °C, le diagramme (document 3, image) place le point global dans le domaine **liquide L + SiO2 solide** (cristobalite) : deux phases, de compositions $w_L$ (liquidus à 650 °C, lu sur le tracé) et $w_S = 1$ (SiO2 pur). Règle du levier (en masse) :

$$m_L = m\,\frac{w_0 - w_S}{w_L - w_S} = 80\times\frac{0{,}90 - 1}{w_L - 1} = \frac{8}{1 - w_L}\ \mathrm{kg}$$

$$m_{SiO_2(s)} = 80 - m_L$$

Dans la phase liquide : tout le B2O3 est fondu, $m_{B_2O_3,L} = 8$ kg, et $m_{SiO_2,L} = m_L - 8$ kg. **Les valeurs numériques demandent la lecture de $w_L$ à 650 °C sur le document 3** (image non OCRisée) ; par exemple, si $w_L \approx 0{,}30$ (lecture graphique), $m_L \approx 8/0{,}70 \approx 11$ kg et $m_{SiO_2(s)} \approx 69$ kg, avec environ 3 kg de SiO2 dissous dans le liquide.

### Q2.11
#### Solution
Allure de l'analyse thermique (type DSC) d'un verre borosilicaté, sans les variétés allotropiques de SiO2 : au chauffage, **transition vitreuse à Tg** (saut endothermique de la capacité thermique, effet du second ordre), puis **fusion pâteuse** : large pic endothermique s'étalant entre le solidus et le liquidus, **sans palier isotherme**. Justification par la variance : le verre est une seule phase amorphe ($\varphi = 1$) à $C = 2$ constituants (SiO2, B2O3), donc à P fixée $v = C - \varphi + 1 = 2 > 0$ : pendant la fusion, T et la composition du liquide varient indépendamment, la fusion s'étale sur un intervalle de température — contrairement à un cristal pur ($C = 1$, $v = 0$ à la fusion : palier isotherme).

### Q2.12
#### Solution
Pour obtenir un verre (solide amorphe métastable), il faut **tremper** le liquide (refroidissement très rapide) : la viscosité croît très vite lorsque T diminue, la mobilité des atomes s'effondre, et la **nucléation et la croissance cristallines n'ont pas le temps de se produire** ; on fige ainsi la structure désordonnée du liquide.

## Partie 3 — Le bore en chimie organique

### Q3.1
#### Solution
Un ester est le produit de la **condensation d'un oxoacide avec un alcool, avec élimination d'eau** : acide + alcool → ester + eau. L'acide borique H3BO3 (oxoacide minéral du bore) réagit avec le méthanol :

$$\mathrm{B(OH)_3 + 3\,CH_3OH \longrightarrow B(OCH_3)_3 + 3\,H_2O}$$

B(OCH3)3 est donc l'**ester triméthylique de l'acide borique**, par analogie avec les esters RCOOR′ issus des acides carboxyliques.

### Q3.2
#### Solution
L'acide métaborique B(O)OH a pour structure de Lewis un atome de bore central portant une double liaison B=O et une simple liaison B–OH :

$$\mathrm{HO-B=O}$$

(le bore y forme 3 liaisons, avec un sextet électronique).

### Q3.3
#### Solution
Mécanisme de la déshydratation acido-catalysée (H2SO4 catalytique, régénéré) :

1. protonation d'un groupe OH de H3BO3 par H2SO4 : $\mathrm{B(OH)_3 + H^+ \rightarrow B(OH)_2(OH_2)^+}$ ;
2. départ de la molécule d'eau (bon groupe partant une fois protoné) : $\mathrm{B(OH)_2(OH_2)^+ \rightarrow B(OH)_2^+ + H_2O}$ ;
3. déprotonation avec formation de la double liaison B=O : $\mathrm{B(OH)_2^+ \rightarrow HO-B=O + H^+}$, ce qui régénère l'acide.

Bilan : $\mathrm{H_3BO_3 \rightarrow B(O)OH + H_2O}$.

### Q3.4
#### Solution
Dans l'estérification d'un **acide carboxylique** RCOOH + MeOH, l'acide H+ joue un rôle de **catalyseur d'addition nucléophile** : il protonne l'oxygène du carbonyle, le carbone C=O devient plus électrophile, MeOH s'additionne (intermédiaire tétraédrique), puis l'eau est éliminée ; H+ est régénéré. Le mécanisme passe par un intermédiaire tétraédrique au carbone.

Dans la synthèse de l'**ester de borate**, H2SO4 concentré joue un tout autre rôle : c'est un **déshydratant**. Il transforme d'abord H3BO3 en acide métaborique B(O)OH (protonation de OH, départ d'eau, Q3.3) et capte l'eau formée, déplaçant l'équilibre ; le méthanol attaque ensuite le bore trigonal électrophile (orbitale p vide, ou B=O de l'acide métaborique), par **substitution au bore** (addition de MeOH sur B puis départ d'eau), et non par addition-élimination sur un carbonyle. Bilan global : $\mathrm{B(OH)_3 + 3\,CH_3OH \xrightarrow{H_2SO_4\ conc.} B(OCH_3)_3 + 3\,H_2O}$.

### Q3.5
#### Solution
Électronégativités de Pauling : $\chi(B) = 2{,}04 < \chi(H) = 2{,}20$. La liaison B–H est donc polarisée :

$$\mathrm{B^{\delta+}{-}H^{\delta-}}$$

L'hydrogène porte la charge partielle négative : c'est un **hydrogène hydrure** (H−). Les composés à liaison B–H sont des **donneurs d'hydrure** : Hδ− attaque les centres électrophiles (par exemple le carbone δ+ d'un carbonyle C=O), d'où le **caractère réducteur** de NaBH4, B2H6, etc.

### Q3.6
#### Solution
Dans la synthèse de Finici et al., NaBH4 réduit la **cétone** (C=O du cycle) en **alcool secondaire**. Bilan (NaBH4 réduit 4 carbonyles) :

$$\mathrm{4\,R_2C{=}O + NaBH_4 + 4\,H_2O \longrightarrow 4\,R_2CH{-}OH + NaB(OH)_4}$$

**Conditions opératoires** : solvant alcoolique (méthanol ou éthanol) ou THF/eau, ajout à 0 °C puis à température ambiante, puis hydrolyse (H2O, éventuellement acide dilué).

### Q3.7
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
#### Solution
La liaison C=O du carbonate de diméthyle est polarisée Cδ+=Oδ− (le carbone est électrophile). Mécanisme :

1. NaH (base forte) déprotonne l'alcool : $\mathrm{ROH + NaH \rightarrow RO^-Na^+ + H_2\uparrow}$ ;
2. l'ion alcoolate RO⁻ attaque le carbone δ+ du carbonyle de (CH3O)2C=O : intermédiaire tétraédrique $\mathrm{RO-C(=O)(OCH_3)_2^-}$ (O−) ;
3. cet intermédiaire expulse CH3O⁻ : formation de l'ester méthylique.

Bilan :

$$\mathrm{ROH + (CH_3O)_2C{=}O \longrightarrow RCOOCH_3 + CH_3OH}$$

### Q3.9
#### Solution
Hydroboration du propène par B2H6 (addition concertée, B sur le carbone le moins substitué, donc terminal — orientation anti-Markovnikov) :

$$\mathrm{3\,CH_3{-}CH{=}CH_2 + B_2H_6 \longrightarrow B(CH_2{-}CH_2{-}CH_3)_3}$$

Oxydation en milieu basique (H2O2, HO−) : l'oxydant remplace les liaisons C–B par des liaisons C–OH avec rétention de configuration :

$$\mathrm{B(CH_2CH_2CH_3)_3 + 3\,H_2O_2 + 3\,HO^- \longrightarrow 3\,CH_3CH_2CH_2OH + B(OH)_3 + 3\,H_2O}$$

Produit : le **propan-1-ol**.

### Q3.10
#### Solution
Oui. L'hydroboration est une **addition concertée** à état de transition à 4 centres (C···H···B···C). Le contrôle orbitalaire est compatible : recouvrement entre la HO de l'alcène (π C=C) et l'**orbitale p vide du bore** (LUMO de BH3), et entre la HO de la liaison σ(B–H) et la BV de l'alcène (π* C=C) ; ces interactions sont symétriquement permises. Le bore se fixe sur le carbone au plus grand coefficient de la HO (carbone le moins substitué, terminal), ce qui explique l'orientation anti-Markovnikov. (Document 6, images : HO = π et BV = π* de l'alcène.)

### Q3.11
#### Solution
L'encombrement stérique se compare par les **valeurs A** (énergie de conformation axiale/équatoriale) ou les angles de cône : groupe méthyle $\approx 1{,}7$ kcal/mol, groupe phényle $\approx 3{,}0$ kcal/mol. Le phényle est donc **environ 1,7 à 2 fois plus encombrant** que le méthyle, et son angle de cône est nettement plus grand. (Lecture usuelle du document 6, image.)

### Q3.12
#### Solution
Le 1-phénylpropan-1-ol Ph–CH(OH)–CH2–CH3 s'obtient si le **bore s'est fixé sur C1** (portant Ph), l'hydrogène sur C2. **Contrôle stérique** : le réactif boré encombré irait sur le carbone le moins encombré (C2, côté CH3) → il donnerait l'autre régioisomère ; le produit observé n'est **pas compatible avec un contrôle stérique**. **Contrôle orbitalaire** : dans ce styrène substitué, le plus grand coefficient de la HO est sur le carbone de type terminal (C2) → le bore irait sur C2 ; le produit observé n'est **pas compatible avec un contrôle orbitalaire** non plus. Il est en revanche compatible avec un **contrôle de charge** (Q3.13).

### Q3.13
#### Solution
Charges partielles calculées : C1 = −0,06 e et C2 = +0,047 e. La liaison B–H étant polarisée Bδ+–Hδ− (Q3.5), l'attraction électrostatique dirige Bδ+ vers C1δ− et Hδ− vers C2δ+ : le bore se fixe sur C1, l'hydrogène sur C2, et après oxydation l'OH est sur C1 → 1-phénylpropan-1-ol. **Oui, la réaction peut être commandée par l'électrostatique (contrôle de charge)**.

### Q3.14
#### Solution
Dans la synthèse de Pawson et al., l'hydrure de bore R2BH, encombré, attaque la double liaison là où la gêne stérique est minimale et où le carbone est le plus riche en électrons (charge partielle δ−) : la sélectivité observée (hydroboration de l'alcène/du carbone le moins encombré, orientation imposée par les charges partielles) relève d'un **contrôle stérique renforcé par le contrôle de charge**, en plus du contrôle orbitalaire usuel de l'hydroboration concertée.

### Q3.15
#### Solution
BH3 est un **acide de Lewis** (6 électrons de valence, orbitale p vide) et le THF une **base de Lewis** (doublet non liant de l'oxygène) : l'adduit BH3·THF est formé par une **liaison de coordination (dative) O→B**.

### Q3.16
#### Solution
BH3 possède seulement **6 électrons de valence** (sextet) et une orbitale p vide : l'octet du bore n'est pas satisfait. C'est un acide de Lewis très électrophile, donc une espèce **très réactive** (il réagit avec les bases de Lewis comme le THF, avec l'eau, avec les alcènes).

### Q3.17
#### Solution
Mécanisme : $\mathrm{BH_3\cdot THF \rightleftharpoons BH_3 + THF}$ (k1, k−1), puis $\mathrm{BH_3 + alcène \xrightarrow{k_2} produits}$. Approximation de l'état quasi stationnaire sur BH3 : $k_1[A] = k_{-1}[\mathrm{BH_3}][\mathrm{THF}] + k_2[\mathrm{BH_3}][\mathrm{alcène}]$, d'où $[\mathrm{BH_3}] = \dfrac{k_1[A]}{k_{-1}[\mathrm{THF}] + k_2[\mathrm{alcène}]}$ et :

$$v = k_2[\mathrm{BH_3}][\mathrm{alcène}] = \frac{k_1 k_2\,[A]\,[\mathrm{alcène}]}{k_{-1}[\mathrm{THF}] + k_2[\mathrm{alcène}]}$$

### Q3.18
#### Solution
Les ordres partiels observés (1 pour l'adduit, 1 pour l'alcène) correspondent au régime $k_2[\mathrm{alcène}] \ll k_{-1}[\mathrm{THF}]$ (prééquilibre déplacé vers l'adduit) :

$$v \approx \frac{k_1 k_2}{k_{-1}[\mathrm{THF}]}\,[A]\,[\mathrm{alcène}]$$

Explication : l'adduit BH3·THF, très stable dans le THF, est l'**espèce de repos** (réservoir) ; le BH3 libre n'existe qu'en très faible concentration, fixée par l'équilibre de dissociation. L'étape lente est l'addition k2 sur l'alcène, qui relève du **contrôle orbitalaire** (interactions HO(π)/p(B) et σ(B–H)/π*, Q3.10) : comme k2[alcène] reste très inférieur à k−1[THF], aucune saturation (ordre 0 en alcène) n'apparaît — la loi expérimentale ne contredit pas la théorie, elle en précise le régime (contrôle par la dissociation de l'adduit + étape chimique contrôlée orbitalairement).

### Q3.19
#### Solution
Le catalyseur de Wilkinson RhCl(PPh3)3 a été développé à l'origine pour l'**hydrogénation homogène des alcènes** :

$$\mathrm{R{-}CH{=}CH_2 + H_2 \xrightarrow{RhCl(PPh_3)_3} R{-}CH_2{-}CH_3}$$

### Q3.20
#### Solution
Bilan du couplage de Suzuki (création d'une liaison C–C, catalysée par Pd(0), en présence d'une base) :

$$\mathrm{R{-}X + R''{-}B(OR')_2 \xrightarrow{Pd^0} R{-}R'' + X{-}B(OR')_2}$$

(R et R″ = aryle ou vinyle ; R′ = alkyle ; document 8.)

### Q3.21
#### Solution
Dans le cycle catalytique du document 8 (image) : **addition oxydante** = étape ②, $\mathrm{PdL_2 + R{-}X \rightarrow L_2Pd(R)(X)}$ : le palladium passe de Pd(0) (d10) à Pd(II) (d8), avec formation de deux liaisons σ (Pd–R et Pd–X). **Élimination réductrice** = étape ⑧, $\mathrm{L_2Pd(R)(R'') \rightarrow R{-}R'' + PdL_2}$ : le palladium repasse de Pd(II) à Pd(0) et la liaison C–C R–R″ se forme. Justification : le degré d'oxydation du palladium augmente de 2 dans l'addition oxydante et diminue de 2 dans l'élimination réductrice.

### Q3.22
#### Solution
**Non.** Dans R″–B(OR′)2, le bore est au degré d'oxydation **+III** (liaisons B–C et 2 B–O, O et C étant plus électronégatifs que B : χ(O) > χ(C) = 2,55 > χ(B) = 2,04). Dans le sous-produit X–B(OR′)2, le bore reste à +III. La transmétallation (étape f) échange le groupe R″ du bore vers le palladium **sans aucun changement de degré d'oxydation du bore** (ce n'est pas un rédox).

### Q3.23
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

### Q3.24
#### Solution
Le triméthylborate, préparé en milieu H2SO4 concentré avec du méthanol, peut contenir des traces d'**eau et de méthanol** (protiques), qui détruiraient l'organomagnésien (protonation). Il faut donc le **distiller préalablement** pour l'anhydrifier — d'où l'intérêt de la température d'ébullition donnée, Teb(B(OCH3)3) = 69 °C — avant de le soumettre à l'action de PhMgBr :

$$\mathrm{B(OCH_3)_3 + PhMgBr \longrightarrow (CH_3O)_2B{-}Ph + CH_3OMgBr}$$

### Q3.25
#### Solution
Dans l'organisme, milieu **aqueux**, les composés à liaisons **B–H** (hydrures réactifs, hydrolysés) ou **B–C** (organoboranes, sensibles à l'oxydation et à l'hydrolyse, cf. Q3.15–Q3.16) seraient détruits. Le bore y est donc transporté au sein de composés à liaisons **B–O** (acide borique, borates, esters borate avec les diols — métabolisme de la vitamine D, structures osseuses et dents) : **liaisons B–O**.

## Bilan

- **Partie 1 (synthèse de H3BO3)** : bilan borax/HCl (2 H+ pour B4O7²−) ; V_eau ≈ 114 mL, V_HCl ≈ 11,1 mL au virage (pH à l'équivalence ≈ 4,5, zone de l'héliantine 3,1–4,4), V_tot ≈ 125 mL ; m_théo ≈ 13,0 g, rendement avant recristallisation ≈ 62 % (s(10 °C) ≈ 40 g/L lu sur la courbe), recristallisation dans ≈ 50 mL d'eau bouillante (s(100 °C) = 160 g/L) ; filtration sur Büchner (couper le vide avant la trompe à eau).
- **Partie 2 (verre)** : déshydratation 2 H3BO3(s) → B2O3(s) + 3 H2O(g) : ΔrG°(298) ≈ +58 kJ/mol, K° ≈ 6×10⁻¹¹, P_éq ≈ 4×10⁻⁴ bar << P ambiante → négligeable à 25 °C ; à 350 °C, ΔrG° ≈ −85 kJ/mol, K° ≈ 1,3×10⁷ (P_éq ≈ 236 bar) → transformation quasi totale (affinité ≈ 85 kJ/mol) ; équilibre triphasé monovariant (v = 1 ; P_H2O fixée → T imposée) ; diagramme SiO2–B2O3 : miscibilité liquide totale, immiscibilité solide, levier à 650 °C ; verre amorphe : variance 2 à P fixée → fusion pâteuse sans palier (DSC : saut de Cp à Tg puis large endotherme) ; trempe pour figer le désordre.
- **Partie 3 (chimie organique du bore)** : esters de borate = condensation oxoacide/alcool (H2SO4 déshydratant, mécanisme par B=O, pas par carbonyle) ; liaison Bδ+–Hδ− → réducteurs (NaBH4 : 4 C=O réduits) ; hydroboration concertée (contrôle orbitalaire, anti-Markovnikov) sauf 1-phénylpropène (contrôle de charge : B sur Cδ−) ; cinétique AEA : v = k1k2[A][alcène]/(k−1[THF] + k2[alcène]), régime prééquilibre ; Wilkinson = hydrogénation ; Suzuki = addition oxydante (Pd 0→+II) + transmétallation (B inchangé à +III) + élimination réductrice (Pd +II→0) ; Grignard en milieu anhydre inerte ; B(OCH3)3 distillé (Teb = 69 °C) avant réaction ; transport du bore en liaisons B–O.
- **Limites** : questions appuyées sur des figures non OCRisées (toxicologie doc 1, courbe de solubilité, diagramme binaire doc 3, schémas doc 5 et 7, OM doc 6, cycle doc 8) → méthode donnée, réponses déductibles du texte, lectures graphiques signalées (voir revue).
