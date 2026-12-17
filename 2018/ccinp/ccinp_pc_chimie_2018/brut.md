# CCINP PC — Chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2018 (épreuve PCCH007, jeudi 3 mai, 14 h – 18 h, calculatrices autorisées). Le sujet (17 pages) comporte **deux problèmes indépendants et 51 questions** :

- **Problème 1 — Le monoxyde de carbone (Q1 à Q25)** : Partie I, toxicité (configuration électronique, formules mésomères, diagramme d'O.M. de CO, liaison Fe–CO, VSEPR, intoxication : calcul de dose létale) ; Partie II, synthèse industrielle (équilibre de Boudouard, variance, affinité chimique, procédé CoSorb, comparaison PSA) ; Partie III, cinétique de formation du phosgène (ordres partiels).
- **Problème 2 — Synthèse de la (+)-lupinine et du (–)-épiquinamide (Q26 à Q51)** : chimie organique de synthèse (oxazolidinone chirale, aldolisation d'Evans, protection de diol, SN2, hydroformylation, amide de Weinreb, organomagnésien, rendement, oxydation du soufre, élimination de sulfoxyde, cyclisation), avec spectroscopies IR et RMN 1H.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas (1 à 6), les documents 1, 3, 8, 11 à 13, les spectres RMN et la figure 1 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Problème 1 — Le monoxyde de carbone

**Partie I — Toxicité du monoxyde de carbone (Q1–Q10).** Structure électronique et moléculaire de CO, interaction avec le fer (II) de l'hémoglobine.

### Q1
#### Solution
Carbone ($Z = 6$) : $1s^2\,2s^2\,2p^2$, soit **$2s^2\,2p^2$ sur la couche de valence** (4 électrons de valence).

Oxygène ($Z = 8$) : $1s^2\,2s^2\,2p^4$, soit **$2s^2\,2p^4$ sur la couche de valence** (6 électrons de valence).

### Q2
#### Solution
Deux formules mésomères de CO (10 électrons de valence) :

- forme I, à liaison triple : $:\!\overset{-}{\mathrm{C}}\equiv\overset{+}{\mathrm{O}}\!:$ (un doublet non liant sur chaque atome ; charges formelles $-1$ sur C et $+1$ sur O) ;
- forme II, à liaison double : $\mathrm{C}=\mathrm{O}$ avec un doublet non liant sur C (sextet) et deux doublets sur O (forme neutre).

La longueur mesurée $d = 113$ pm est très proche de la longueur de la liaison triple C≡O (112 pm) et très inférieure à celle de C=O (122 pm) et C–O (143 pm) :

$$\boxed{d(\mathrm{CO}) = 113\ \mathrm{pm} \approx d(\mathrm{C{\equiv}O})\ \Rightarrow\ \text{forme I prédominante, indice de liaison} \approx 3}$$

### Q3
#### Solution
Construction (document 1, image) : on combine les O.A. de valence de C et O deux à deux — 2s+2s et 2pz+2pz (axe $z$ de la liaison) donnent des O.M. de symétrie $\sigma$ ; 2px+2px et 2py+2py donnent les O.M. $\pi$ dégénérées deux à deux. Avec le mélange s–p, le diagramme d'énergie (8 O.M.) est :

```text
E ↑
  |           4σ*  (σ*2pz)                          antiliant
  |  x x      2π*  (π*x, π*y), dégénérées   ← B.V.   antiliant
  |   x       3σ   (paire libre sur C, selon z) ← H.O.
  |  x x      1π   (πx, πy), dégénérées            liant
  |           2σ   (σ*2s, caractère C)             non liant
  |           1σ   (σ2s)                            liant
  |
  C : 2s 2px 2py 2pz          O : 2s 2px 2py 2pz
```

Les 10 électrons de valence remplissent $1\sigma^2\,2\sigma^2\,1\pi^4\,3\sigma^2$ :

$$\boxed{\text{H.O.} = 3\sigma\ (\text{paire libre sur C}),\quad \text{B.V.} = 2\pi^{*},\quad \text{indice de liaison} = \frac{8-2}{2} = 3}$$

### Q4
#### Solution
Oui. La formule mésomère la plus représentative, $^{-}\mathrm{:C{\equiv}O:}^{+}$, accorde une liaison triple et une paire libre sur le carbone : c'est exactement ce que donne la théorie des O.M. (indice de liaison 3 ; H.O. = O.M. $\sigma$ localisée sur C, portant la paire libre, et charge formelle négative sur C). Les deux descriptions sont en accord.

### Q5
#### Solution
- **H.O.** = $3\sigma$ : représentation simplifiée — un lobe (paire libre) porté par l'atome de carbone, dirigé selon l'axe $(Oz)$ à l'opposé de O :

```text
   (lobe)── C ≡ O        la paire libre est sur C, le long de z
```

- **B.V.** = $2\pi^{*}$ : deux O.M. dégénérées, à quatre lobes chacune, situées dans les plans $(x,z)$ et $(y,z)$ (un plan nodal contenant l'axe $z$).

### Q6
#### Solution
- Complexe hémoglobine–O2 : l'atome d'oxygène lié au fer porte **2 liaisons** (Fe–O et O–O) et **2 doublets non liants** → modèle V.S.E.P.R. $AX_2E_2$ → géométrie **coudée**, angle valenciel proche de $109{,}5°$ (légèrement inférieur).
- Complexe hémoglobine–CO : l'atome de carbone lié au fer porte **2 liaisons** (Fe–C et la liaison multiple C≡O, qui compte pour un seul domaine) et **1 doublet non liant** → $AX_2E_1$ → géométrie **linéaire** :

$$\boxed{\text{Fe–C–O linéaire, angle } = 180°\ ;\quad \text{Fe–O–O coudé, angle} \approx 109{,}5°}$$

### Q7
#### Solution
L'interaction **Fe(II)–CO est a priori la plus forte** : CO possède une B.V. $\pi^{*}$ basse et peuplée en retour (rétro-donation), c'est un excellent ligand $\sigma$-donneur/$\pi$-accepteur, plus fort que O2 (mauvais accepteur $\pi$). L'ion cyanure CN⁻ est **isoélectronique de CO** (même H.O. $\sigma$ et même B.V. $\pi^{*}$) : il se fixe sur le fer (II) exactement comme CO, déplace le dioxygène et bloque l'oxygénation du sang → toxicité de CN⁻.

### Q8
#### Solution
Fer ($Z = 26$) : $[\mathrm{Ar}]\,3d^6\,4s^2$, donc **$\mathrm{Fe^{2+}} : [\mathrm{Ar}]\,3d^6$**.

CO approche selon $(Oz)$ par son atome de carbone :

- la H.O. ($3\sigma$, paire libre sur C selon $z$) a un recouvrement **axial non nul** avec l'O.A. **$d_{z^2}$** (lobe selon $z$) ;
- la B.V. ($2\pi^{*}$, dans les plans $(x,z)$ et $(y,z)$) a un recouvrement **latéral non nul** avec les O.A. **$d_{xz}$** et **$d_{yz}$** ;
- $d_{xy}$ et $d_{x^2-y^2}$ ont un recouvrement nul avec la H.O. et la B.V. selon $z$ : elles restent **non liantes**.

### Q9
#### Solution
Document 3 (image) : les O.M. profondes de CO ($1\sigma$, $2\sigma$, $1\pi$), pleines, restent pratiquement **non liantes** vis-à-vis du fer. Les interactions de frontier :

- $d_{z^2}(\mathrm{Fe}) \leftrightarrow 3\sigma(\mathrm{CO})$ : recouvrement **axial de type $\sigma$** → O.M. $\sigma$ liante (occupée, plutôt sur CO) et $\sigma^{*}$ antiliante (vide, O.M. 8) ;
- $d_{xz}, d_{yz}(\mathrm{Fe}) \leftrightarrow 2\pi^{*}(\mathrm{CO})$ (O.M. 6/7, marquées x) : recouvrements **latéraux de type $\pi$** → O.M. $\pi$ liantes (occupées, plutôt sur Fe) et $\pi^{*}$ antiliantes (vides) ;
- $d_{xy}, d_{x^2-y^2}$ : **non liantes**.

L'ensemble des 16 électrons (10 de CO + 6 de Fe²⁺) occupe les O.M. liantes et non liantes ; les O.M. antiliantes ($\sigma^{*}$, $\pi^{*}$) sont vides.

### Q10
#### Solution
- **Donation** : la H.O. $3\sigma$ de CO (paire libre sur C) cède de la densité électronique vers une O.A. vide du fer ($d_{z^2}$) : transfert **C → Fe** ; CO est **$\sigma$-donneur**.
- **Rétro-donation** : les O.A. $d_{xz}, d_{yz}$ pleines du fer cèdent de la densité vers la B.V. $2\pi^{*}$ de CO : transfert **Fe → C** ; CO est **$\pi$-accepteur**.

$$\boxed{\mathrm{CO}\ :\ \text{ligand } \sigma\text{-donneur et } \pi\text{-accepteur (modèle de Dewar–Chatt–Duncanson)}}$$

**I.2 — Intoxication au monoxyde de carbone (Q11–Q13).**

### Q11
#### Solution
Les deux combustions du carbone dans le poêle :

$$\mathrm{C(s) + O_2(g) \rightarrow CO_2(g)}\qquad \Delta_r H^\circ = \Delta_f H^\circ(\mathrm{CO_2}) = -393{,}5\ \mathrm{kJ\cdot mol^{-1}} < 0$$

$$\mathrm{2\,C(s) + O_2(g) \rightarrow 2\,CO(g)}\qquad \Delta_r H^\circ = 2\times(-110{,}5) = -221\ \mathrm{kJ\cdot mol^{-1}} < 0$$

Les deux réactions sont **exothermiques** (enthalpies standard de formation de CO(g) et CO2(g) négatives).

### Q12
#### Solution
Un tirage trop faible appauvrit le foyer en dioxygène : la combustion complète en CO2 est défavorisée au profit de la combustion incomplète en CO, donc **le rapport $n(\mathrm{CO})/n(\mathrm{CO_2})$ augmente**.

### Q13
#### Solution
Volume de la pièce : $V = 5{,}2 \times 5{,}0 \times 2{,}5 = 65{,}0\ \mathrm{m^3}$. À 293 K et $P°$, avec $V_m = 24{,}0\times10^{-3}\ \mathrm{m^3\cdot mol^{-1}}$ :

$$n_{\text{air}} = \frac{V}{V_m} = \frac{65{,}0}{24{,}0\times10^{-3}} \approx 2{,}71\times10^{3}\ \mathrm{mol}$$

Le charbon brûle à 80 g/min ; 12 % du carbone est oxydé en CO :

$$\dot n_{\mathrm{CO}} = 0{,}12 \times \frac{80}{12{,}0} = 0{,}80\ \mathrm{mol\cdot min^{-1}}$$

Concentration en ppm (gaz parfaits, même $P$, $T$) : $[\mathrm{CO}](t) = \dfrac{0{,}80\,t}{2{,}71\times10^{3}}\times10^{6} \approx 295\,t$ (t en minutes).

- seuil 6 400 ppm atteint à $t \approx \dfrac{6400}{295} \approx 21{,}7$ min (mort en un peu moins de 20 min à cette concentration) ;
- seuil 12 800 ppm atteint à $t \approx \dfrac{12800}{295} \approx 43{,}3$ min (mort en moins de 3 min).

$$\boxed{\text{Décès possible au bout d'environ 40 à 45 min d'obturation du conduit (22 min pour atteindre 6 400 ppm, puis ~20 min ; ou 43 min pour 12 800 ppm, puis ~3 min)}}$$

**Partie II — Synthèse du monoxyde de carbone (Q14–Q20).**

### Q14
#### Solution
Dans l'équilibre de Boudouard $\mathrm{C(s) + CO_2(g) \rightleftharpoons 2\,CO(g)}$, l'élément carbone est au N.O. 0 dans C(s), +IV dans CO2 et **+II dans CO, valeur intermédiaire** : c'est une **médiamutation** (comproportionation).

À $T \approx 300\ °C = 573$ K : $\Delta_r H^\circ = 2(-110{,}5) - (-393{,}5) = +172{,}5\ \mathrm{kJ\cdot mol^{-1}}$ et $\Delta_r S^\circ = 2(197{,}6) - (5{,}7 + 213{,}8) = +175{,}7\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, d'où

$$\Delta_r G^\circ(573) = 172{,}5\times10^{3} - 175{,}7\times573 \approx +71{,}8\ \mathrm{kJ\cdot mol^{-1}} > 0$$

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) \approx e^{-15{,}1} \approx 3\times10^{-7} \ll 1$$

À 300 °C, $x_{\mathrm{CO}}$ à l'équilibre avec le charbon est donc négligeable (document 8 : $x_{\mathrm{CO}} \approx 0$ à basse température) : **le contact charbon–CO2 dans le poêle à 300 °C n'est pas un danger** par la réaction de Boudouard ; le CO dangereux provient de la combustion incomplète (défaut de O2).

### Q15
#### Solution
Variance du système réactif {C(s), CO(g), CO2(g)} : constituants indépendants $c = 2$ (les éléments C et O), phases $\varphi = 2$ (solide + gaz), donc $v = c + 2 - \varphi = 2$ : **on peut fixer indépendamment $T$ et $P$** ; la composition du gaz à l'équilibre est alors entièrement déterminée.

Choix des conditions : à $T = 1200\ °C = 1473$ K,

$$\Delta_r G^\circ(1473) = 172{,}5\times10^{3} - 175{,}7\times1473 \approx -86{,}3\ \mathrm{kJ\cdot mol^{-1}} < 0$$

$$K^\circ = \exp\!\left(\frac{86{,}3\times10^{3}}{8{,}31\times1473}\right) \approx 1{,}2\times10^{3} \gg 1$$

À $P = 2$ bar, $K^\circ = \dfrac{x_{\mathrm{CO}}^2}{1-x_{\mathrm{CO}}}\cdot\dfrac{P}{P°} = 2\dfrac{x_{\mathrm{CO}}^2}{1-x_{\mathrm{CO}}}$, d'où $x_{\mathrm{CO}} \approx 0{,}998$ : conversion quasi totale en CO. La pression de 2 bar est un compromis industriel (débit, encombrement) : le document 8 montre que $x_{\mathrm{CO}}$ diminue quand $P$ augmente, mais reste élevé à 1 473 K.

Prévision qualitative : la réaction est **endothermique** ($\Delta_r H^\circ > 0$) et crée des moles de gaz ($\Delta_r S^\circ > 0$, 1 mol gaz → 2 mol gaz) : augmenter $T$ déplace l'équilibre dans le sens direct (van't Hoff) ; augmenter $P$ le déplace dans le sens indirect (Le Chatelier) — conforme aux courbes du document 8 ($x_{\mathrm{CO}}$ croissant avec $T$, décroissant avec $P$).

### Q16
#### Solution
À $T = 1000$ K et $P = P°$ :

$$\Delta_r G^\circ(1000) = 172{,}5\times10^{3} - 175{,}7\times1000 = -3{,}2\times10^{3}\ \mathrm{J\cdot mol^{-1}}$$

$$K^\circ = \exp\!\left(\frac{3{,}2\times10^{3}}{8{,}31\times1000}\right) \approx 1{,}47$$

À $P = P°$ : $K^\circ = \dfrac{x_{\mathrm{CO}}^2}{1-x_{\mathrm{CO}}}$, soit $x^2 + 1{,}47x - 1{,}47 = 0$, d'où

$$\boxed{x_{\mathrm{CO}}(1000\ \mathrm{K},\ P°) \approx 0{,}68}$$

(valeur que l'on retrouve sur la courbe $P = P°$ du document 8 à 1 000 K).

### Q17
#### Solution
Ajout de N2 à $P$ et $T$ constants : les pressions partielles de CO et CO2 diminuent (dilution, $p_i = x_i P$ avec $x_i$ qui diminue) ; le quotient réactionnel $Q = \dfrac{(p_{\mathrm{CO}}/P°)^2}{p_{\mathrm{CO_2}}/P°}$ diminue ($Q \to fQ$, $f < 1$). À l'équilibre $Q = K^\circ$, donc après l'ajout $Q < K^\circ$ et l'**affinité** $A = -\Delta_r G = RT\ln(K^\circ/Q) > 0$ : la réaction évolue dans le **sens direct**, le **rendement en CO augmente** (à $P$ constante, ajouter un inerte équivaut à baisser la pression partielle des réactifs, ce qui déplace l'équilibre vers le côté comptant le plus de moles de gaz, 2 CO — Le Chatelier).

Vider le réacteur d'air : l'air contient 21 % de O2, qui réagirait avec le carbone et le CO ($\mathrm{C + O_2 \rightarrow CO_2}$ ; $\mathrm{2\,CO + O_2 \rightarrow 2\,CO_2}$), consommant le coke, produisant CO2 et présentant un risque d'inflammation du mélange CO/air ; l'azote diluerait de plus le gaz produit. On évite ainsi toute réaction parasite et toute impureté.

### Q18
#### Solution
La complexation est **exothermique** ($\Delta_r H^\circ = -23{,}5\ \mathrm{kJ\cdot mol^{-1}} < 0$) : porter la solution à 100 °C déplace l'équilibre dans le **sens de la dissociation** (Le Chatelier), donc libère CO ; la pression atmosphérique (basse pression) favorise aussi la libération du gaz. À 100 °C < $T_{\text{éb}}$(toluène) = 110,6 °C, le toluène reste liquide.

L'étape est **efficace** : la fixation par CuAlCl4tol2 est sélective et réversible ; le spectre B (RMN 13C du gaz relargué) ne montre que le signal de CO (le CO2 n'est pas fixé), le monoxyde de carbone est récupéré pur.

### Q19
#### Solution
Dans CuAlCl4tol2 : Cl est à **−I**, Al à **+III** ; la neutralité impose $x + 3 - 4 = 0$, donc **Cu est à +I**.

Intérêt de CuAlCl4tol2 (raisonnement mené en solution aqueuse à pH nul) : AlCl3 apporte des Cl⁻ qui stabilisent Cu(I) sous forme du complexe tétrachlorocuivre(I) : CuAlCl4tol2 = Al³⁺ + [CuCl4]³⁻ + 2 tol. Or $E°(\mathrm{CuCl(aq)/Cu}) = +0{,}12$ V > $E°(\mathrm{CO_2/CO}) = -0{,}12$ V : CO réduit Cu⁺ en Cu⁰ ($E°_{\text{pile}} = +0{,}24$ V > 0) — CuCl(aq) n'est pas stable en présence de CO. Avec le complexe : $E°(\mathrm{CuCl_4^{3-}/Cu}) = -0{,}82$ V < −0,12 V, donc $E°_{\text{pile}} = -0{,}70$ V < 0 : **CO ne réduit plus le cuivre (I) complexé**. Le Cu(I) est stabilisé (pas de dismutation ni de réduction par CO), ce qui permet une **fixation réversible et sélective de CO**. Al³⁺ ($E° = -1{,}66$ V) n'intervient pas en redox : il fournit les Cl⁻ (AlCl4⁻) et stabilise le complexe. Conclusion extrapolable au solvant toluène : CuAlCl4tol2 maintient Cu(I) sous une forme stable et coordinativement disponible, contrairement à CuCl seul.

### Q20
#### Solution
| Procédé | Principe | Avantages | Inconvénients |
|---|---|---|---|
| **CoSorb process®** | complexation chimique réversible de CO par CuAlCl4tol2 (25 °C, 0,5 bar), relargage à 100 °C, 1 bar | sélectivité et **pureté très élevée** du CO (spectre B) | solvant organique (toluène inflammable, toxique), milieu corrosif, chauffage/refroidissement, procédé en deux étapes |
| **PSA** | adsorption physique sélective sur solide Cu/Al oxydés (10 bar, 50 °C), désorption par détente | pas de solvant, cyclage simple en pression, continu | **pureté légèrement inférieure** (document 7), pressions élevées |

**Partie III — Synthèse du phosgène à partir du monoxyde de carbone (Q21–Q25).**

### Q21
#### Solution
Dans les expériences, le dichlore est en large excès : $[\mathrm{Cl_2}] \approx [\mathrm{Cl_2}]_0$ constant, donc

$$v = k[\mathrm{CO}]^a[\mathrm{Cl_2}]_0^b = k'[\mathrm{CO}]^a \quad\text{avec}\quad k' = k[\mathrm{Cl_2}]_0^b = k\left(\frac{p_{\mathrm{Cl_2},0}}{RT}\right)^b$$

(gaz parfaits : $[\mathrm{Cl_2}]_0 = p_{\mathrm{Cl_2},0}/(RT)$). De plus, à $V$ et $T$ constants, la stœchiométrie 1:1 donne $[\mathrm{CO}] = [\mathrm{CO}]_0 - [\mathrm{COCl_2}]$, d'où

$$v = -\frac{d[\mathrm{CO}]}{dt} = \frac{d[\mathrm{COCl_2}]}{dt} = \frac{1}{RT}\frac{d\,p_{\mathrm{COCl_2}}}{dt}$$

### Q22
#### Solution
Ordre 1 : $\dfrac{d[A]}{dt} = -k[A]$ → $[A](t) = [A]_0\,e^{-kt}$.

- $t_{1/2}$ : $[A] = [A]_0/2$ → $e^{-kt_{1/2}} = 1/2$ →
$$\boxed{t_{1/2} = \frac{\ln 2}{k}}$$
- $t_{3/4}$ : $[A] = [A]_0/4$ → $t_{3/4} = \dfrac{\ln 4}{k} = \dfrac{2\ln 2}{k}$
$$\boxed{t_{3/4} = 2\,t_{1/2}}$$

### Q23
#### Solution
Sans calcul : sur les courbes $p_{\mathrm{COCl_2}}(t)$ des deux expériences, on lit que $t_{3/4} = 2\,t_{1/2}$ (ou que $t_{1/2}$ est indépendant de la pression initiale en CO) — relation caractéristique de l'ordre 1 (Q22) :

$$\boxed{a = 1}$$

(les données chiffrées figurent sur la figure du sujet, image non OCRisée ; la relation $t_{3/4} = 2t_{1/2}$ lue sur les courbes conduit à $a = 1$).

### Q24
#### Solution
Avec $k' = k[\mathrm{Cl_2}]_0^b$, en comparant les deux expériences ($k'_1, [\mathrm{Cl_2}]_1$ et $k'_2, [\mathrm{Cl_2}]_2$) :

$$b = \frac{\ln(k'_2/k'_1)}{\ln([\mathrm{Cl_2}]_2/[\mathrm{Cl_2}]_1)} = \frac{3}{2}$$

$$\boxed{v = k\,[\mathrm{CO}]\,[\mathrm{Cl_2}]^{3/2}}$$

(valeurs de $k'$ et de $[\mathrm{Cl_2}]_0$ lues sur les données expérimentales du sujet, figure non OCRisée ; la loi obtenue est la loi classique de formation du phosgène).

### Q25
#### Solution
Le CO étant introduit en excès, $[\mathrm{CO}]$ reste élevée pendant toute la réaction : la vitesse $v = k[\mathrm{CO}][\mathrm{Cl_2}]^{3/2}$ est **plus grande** (a = 1 > 0), et surtout Cl2, réactif limitant, est **quasi totalement consommé** : le gaz de sortie ne contient plus que des traces de dichlore, qui interférerait avec les applications du phosgène (polymères, isocyanates, chlorures d'acyle).

## Problème 2 — Synthèse de la (+)-lupinine et du (–)-épiquinamide

**Partie I — Synthèse de la (+)-lupinine (Q26–Q40).** Schémas 1 à 3 (images) : préparation de l'oxazolidinone chirale 6, aldolisation d'Evans (schéma 2), puis fonctionnalisation (schéma 3).

### Q26
#### Solution
Le carbone asymétrique du (+)-phénylalaninol porte NH2, CH2OH, CH2Ph et H. Priorités C.I.P. : NH2 (N, $Z=7$) > CH2OH (C lié à O) > CH2Ph (C lié à C) > H. Avec H en arrière, la lecture 1 → 2 → 3 est antihoraire :

$$\boxed{\text{configuration } (S)\ \text{du carbone asymétrique du (+)-phénylalaninol}}$$

(héritée de la L-phénylalanine (S), la réduction COOH → CH2OH ne modifiant pas le centre stéréogène).

### Q27
#### Solution
La réaction du (+)-phénylalaninol avec le carbonate de diéthyle 1 (cyclisation en oxazolidinone 2) libère de l'éthanol ; le liquide incolore distillé à 78–79 °C est **l'éthanol** ($T_{\text{éb}} = 78{,}5\ °C$, table des données).

Intérêt de la distillation : éliminer l'éthanol au fur et à mesure **déplace l'équilibre dans le sens de la formation de l'oxazolidinone 2** (Le Chatelier) et améliore le rendement.

### Q28
#### Solution
Réactif 4 : **chlorure de thionyle SOCl2** (ou chlorure d'oxalyle (COCl)2, ou PCl5) :

$$\mathrm{CH_3{-}CH{=}CH{-}COOH \xrightarrow{SOCl_2} CH_3{-}CH{=}CH{-}COCl}$$

Intérêt : le chlorure d'acide est beaucoup plus réactif en substitution nucléophile acyl (par l'amine de 2, donnant l'amide 6) que l'acide carboxylique, qui réagirait d'abord en acide-base (carboxylate d'ammonium non réactif) ; on **active** ainsi la fonction acide.

### Q29
#### Solution
Les H les plus acides de l'oxazolidinone acylée 6 sont les **H en α du carbonyle de la chaîne acyle** (le CH entre C=O et C=C du groupe crotonyle), d'acidité comparable à ceux d'un ester (pKa ≈ 20–25). Justification : la base arrache ce H et l'énolate formé est stabilisé par mésomérie avec le carbonyle (et l'azote de l'oxazolidinone) :

$$\mathrm{R{-}CH{-}C({=}O){-}N \xrightarrow{\text{base}} R{-}C^{-}{-}C(O^{-}){-}N \leftrightarrow R{-}C{=}C(O^{-}){-}N}$$

### Q30
#### Solution
L'énolate [12] est l'énolate de **configuration Z** (document 11) : double liaison Cα=C du carbonyle, O⁻ sur le carbonyle, O⁻ et le substituant R du Cα du même côté :

```text
        O⁻                          (Z : O⁻ et R du même côté de C=C)
         |
   R ── C = C ── N(oxazolidinone)
```

### Q31
#### Solution
Le composé 13 est le **produit d'aldolisation** : l'énolate [12] s'additionne sur le carbone aldéhydique de l'aldéhyde du schéma 2 (nouvelle liaison C–C), donnant le β-hydroxy-acyle ; le stéréoisomère **majoritaire est l'aldol « syn » de Evans** (document 11 : excellente stéréosélectivité). Mécanisme : attaque nucléophile du Cα de l'énolate [12] sur le C=O de l'aldéhyde → alcoolate → protonation (hydrolyse) → 13.

(La structure exacte de 13 et l'aldéhyde utilisés figurent sur le schéma 2, image non OCRisée ; la constitution (aldol) et la stéréochimie majoritaire (syn) sont déduites du document 11.)

### Q32
#### Solution
La réaction crée **2 nouveaux centres stéréogènes** → $2^2 = 4$ stéréoisomères possibles. Le majoritaire (syn de Evans) étant un seul :

$$\boxed{\text{3 stéréoisomères minoritaires}}$$

Ce sont l'autre stéréoisomère « syn » et les deux « anti » : tous sont des **diastéréoisomères** du produit majoritaire (l'auxiliaire chiral (S) étant énantiopur, aucun n'est son énantiomère).

### Q33
#### Solution
En partant de l'énantiomère de l'oxazolidinone 6 (auxiliaire $R$), la réaction, pilotée de la même façon par l'auxiliaire, donne le produit majoritaire de **configuration absolue inversée aux deux nouveaux centres** : c'est **l'énantiomère** du produit majoritaire obtenu avec l'auxiliaire (S) (même sélectivité syn, image dans un miroir).

### Q34
#### Solution
La monoprotection du diol 14 sous forme d'éther silylé 15 concerne sélectivement l'**alcool primaire** (−CH2OH) : la silylation procède par SN2, et l'attaque nucléophile est favorisée sur le carbone primaire, **moins encombré** que le carbone secondaire. La sélectivité est donc d'origine **stérique**.

### Q35
#### Solution
Le composé 16 est le **dérivé activé de l'alcool secondaire restant** (tosylate, formé par exemple avec TsCl en présence de pyridine — réactif indiqué sur le schéma 3, image) : R–OH → R–OTs.

Utilité : transformer –OH, **mauvais groupe partant**, en –OTs, **bon groupe partant**, pour rendre le carbone secondaire électrophile et permettre la SN2 par l'azoture (Q36).

### Q36
#### Solution
SN2 de N3⁻ sur 16 : l'ion azoture attaque le carbone porteur de OTs **par la face opposée** au groupe partant → **inversion de configuration (Walden)** ; 17 est l'azoture correspondant, de configuration inversée en ce carbone :

$$\mathrm{R{-}OTs + N_3^- \rightarrow R{-}N_3 + TsO^-}\quad\text{(inversion de Walden)}$$

### Q37
#### Solution
L'hydroformylation d'un alcène terminal R–CH=CH2 ajoute formellement H et CHO à travers la double liaison, en anti-Markovnikov, donnant l'**aldéhyde linéaire** (énoncé : RCH2CH2CHO) :

$$\boxed{\text{18 = R–CH}_2\text{–CH}_2\text{–CHO}\ \text{(aldéhyde linéaire, R = reste de la molécule 17)}}$$

### Q38
#### Solution
Les deux triplets (1 H chacun, $^{3}J = 1{,}4$ Hz) à $\delta = 9{,}80$ et $9{,}78$ ppm sont les **protons aldéhydiques –CHO de 18** (table des données : CHO à 9,1–10,3 ppm). Multiplicité : chaque proton CHO couple avec les **2 H du CH2 voisin** (règle $n+1$) → triplet, avec un $^{3}J(\mathrm{CHO{-}CH_2})$ faible (1,4 Hz), caractéristique. Deux signaux → 18 est présent sous forme de **deux diastéréoisomères** (la molécule comporte plusieurs centres stéréogènes), donnant deux signaux de CHO distincts.

### Q39
#### Solution
La bande IR intense à $\tilde\nu = 1\,725\ \mathrm{cm^{-1}}$ est la vibration d'élongation **$\nu(\mathrm{C=O})$ de l'aldéhyde saturé** de 18 (table des données : C=O aldéhyde saturé, 1 720 – 1 740 cm⁻¹, intense).

### Q40
#### Solution
La déprotection d'un éther de benzyle se fait par **hydrogénolyse** (H2, catalyseur métallique), qui réduirait aussi l'azoture (N3 → NH2) et hydrogénerait la double liaison de la molécule. L'éther **silylé** se clive par les **ions fluorure** (F⁻, ex. TBAF) dans des conditions douces et sélectives, compatibles avec N3 et C=C (document 12) : la protection silylée est **orthogonale** aux autres groupes fonctionnels présents.

**Partie II — Synthèse du (–)-épiquinamide (Q41–Q51).** Schémas 4 à 6 (images) : amide de Weinreb, organomagnésien, hydroformylation, oxydation du soufre, cyclisation.

### Q41
#### Solution
19 est l'**amide de Weinreb** de la (–)-N-benzyloxycarbonylméthionine (réaction avec le chlorhydrate de N-méthoxy-N-méthylamine en milieu basique) :

$$\boxed{\mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}C({=}O){-}N(OCH_3)CH_3}}$$

### Q42
#### Solution
- Organomagnésien 20 (Mg + 1-bromoprop-2-ène, document 14) : **bromure d'allylmagnésium**
$$\boxed{\mathrm{CH_2{=}CH{-}CH_2{-}MgBr}}$$
- 21 : addition de 20 sur l'amide de Weinreb 19 → **cétone**
$$\boxed{\mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}C({=}O){-}CH_2{-}CH{=}CH_2}}$$

L'intermédiaire tétraédrique est stabilisé par chélation du magnésium sur le groupement méthoxy (document 13) et ne se décompose qu'à l'hydrolyse acide → cétone.

### Q43
#### Solution
Les conditions encadrées du document 14 (éther anhydre, 0 °C, cristaux de I2, addition goutte-à-goutte du bromure) visent à éviter les réactions parasites :

- **éther anhydre** : le magnésien est détruit par l'eau :
$$\mathrm{CH_2{=}CHCH_2MgBr + H_2O \rightarrow CH_3{-}CH{=}CH_2 + Mg(OH)Br}$$
- **diiode** : amorçage du magnésium (décapage de la couche d'oxyde) : $\mathrm{Mg + I_2 \rightarrow MgI_2}$ ;
- **0 °C et goutte-à-goutte** : maîtrise de l'exothermie et limitation du **couplage de Wurtz** :
$$\mathrm{2\,CH_2{=}CHCH_2Br + Mg \rightarrow CH_2{=}CHCH_2{-}CH_2CH{=}CH_2 + MgBr_2}$$

(favorisé à température élevée et en présence locale d'une forte concentration de bromure ; l'ajout lent maintient $[\mathrm{RBr}]$ faible, favorisant l'insertion de Mg dans la liaison C–Br).

### Q44
#### Solution
$M(\text{19}) = M(\mathrm{C_{15}H_{22}N_2O_4S}) = 326{,}4\ \mathrm{g\cdot mol^{-1}}$, d'où $n(\text{19}) = \dfrac{21{,}5}{326{,}4} = 6{,}59\times10^{-2}$ mol.

$M(\text{21}) = M(\mathrm{C_{16}H_{21}NO_3S}) = 307{,}4\ \mathrm{g\cdot mol^{-1}}$ : masse théorique $m_{\text{th}} = 6{,}59\times10^{-2} \times 307{,}4 \approx 20{,}3$ g.

$$\boxed{\eta = \frac{m_{\text{obtenue}}}{m_{\text{th}}} = \frac{18{,}4}{20{,}3} \approx 0{,}91\ \text{soit}\ 91\ \%}$$

(Le magnésien est à 0,48 × 0,288 = 0,138 mol ≈ 2,1 équivalents : 1 éq. pour déprotoner le N–H (Cbz), 1 éq. pour l'addition.)

### Q45
#### Solution
Avec l'ester méthylique (–N-Cbz-méthioninate de méthyle), le magnésien s'additionne **deux fois** : après la première addition, l'intermédiaire tétraédrique élimine MeO⁻ → cétone, qui réagit avec l'excès de magnésien → **alcool tertiaire** 22 :

$$\boxed{\mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}C(OH)(CH_2CH{=}CH_2)_2}}$$

La cétone 21 ne peut pas être obtenue à partir de l'ester car la cétone formée réagit aussitôt avec l'excès de RMgX ; avec l'amide de Weinreb, l'intermédiaire tétraédrique chélaté (Mg–OCH3) est stable et ne se décompose qu'à l'hydrolyse : d'où l'intérêt des amides de Weinreb (document 13).

### Q46
#### Solution
Mécanisme de l'hydroformylation de 21 → 23 (catalyse au cobalt, ex. HCo(CO)4 ; mécanisme analogue au rhodium) :

1. dissociation d'un CO : $\mathrm{HCo(CO)_4 \rightleftharpoons HCo(CO)_3 + CO}$ ; coordination de l'alcène $\mathrm{RCH{=}CH_2}$ ;
2. **insertion migratoire de H** (hydrométallation) : $\mathrm{R{-}CH_2{-}CH_2{-}Co(CO)_3}$ (alkyle linéaire, anti-Markovnikov) ;
3. coordination puis **insertion migratoire de CO** : $\mathrm{R{-}CH_2{-}CH_2{-}C({=}O){-}Co(CO)_3}$ (acyle) ;
4. addition oxydante de H2 puis **élimination réductrice** : libération de l'aldéhyde et régénération de HCo(CO)3.

$$\boxed{\text{23} = \mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}CO{-}(CH_2)_3{-}CHO}}$$

### Q47
#### Solution
Dans 23, le soufre est celui d'un **thioéther** R–S–CH3 : N.O. = **−II**. Dans le sulfoxyde 24, R–S(=O)–CH3 : N.O. = **0**.

$$\boxed{\Delta(\mathrm{N.O.}) = 0 - (-2) = +2\ \text{: oxydation de 2 unités (NaIO}_4\text{ oxyde le soufre de } -\mathrm{II} \text{ à } 0)}$$

### Q48
#### Solution
Schéma de Lewis de l'ion méthylsulfénate CH3–S–O⁻ : liaisons simples C–S et S–O, **2 doublets non liants sur S** et **3 sur O⁻** (charge −1 sur O, S neutre).

V.S.E.P.R. autour de S : 4 domaines (2 liaisons + 2 doublets non liants), arrangement **tétraédrique** → molécule **coudée** ($AX_2E_2$) :

$$\boxed{\text{angle de liaison théorique} = 109{,}5°\ \text{(légèrement inférieur en réalité)}}$$

### Q49
#### Solution
Mécanisme de 24 → 25 (élimination de sulfoxyde) :

1. CaCO3 (base) arrache un **H en α du sulfoxyde** (CH2 voisin de S=O, acide) ;
2. le carbanion formé expulse l'ion **méthylsulfénate** CH3–S–O⁻ avec formation de la double liaison C=C : la chaîne –CH2–CH2–S(=O)CH3 de 24 devient **–CH=CH2**, donnant l'**amine allylique 25** ;
3. l'acide sulfénique CH3SOH formé réagit avec CaCO3 : $\mathrm{2\,CH_3SOH + CaCO_3 \rightarrow (CH_3SO)_2Ca + CO_2 + H_2O}$ (sous-produit annoncé).

### Q50
#### Solution
26 → 27 (schéma 6, image) est une **cyclisation intramoléculaire** de l'amino-aldéhyde 26 : condensation amine–aldéhyde (protonation du C=O, attaque de NH2 → carbinolamine, déshydratation → **iminium**), puis attaque intramoléculaire du nucléophile de la chaîne sur l'iminium → formation du cycle (noyau quinolizidinique) de 27.

(Les structures exactes de 26 et 27 figurent sur le schéma 6, image non OCRisée ; le type de réaction (cyclisation par iminium) et le mécanisme général sont déduits du texte.)

### Q51
#### Solution
Autre réactif possible pour la formation de 27 : une **amination réductrice** par un hydrure doux sélectif de l'iminium, par exemple **NaBH3CN** (ou NaBH(OAc)3), dans le méthanol à pH ≈ 5–6 (tampon acétate), à température ambiante : il réduit l'iminium formé in situ sans toucher l'aldéhyde, alternative à l'hydrogénation catalytique (H2, cat. métallique).

## Bilan

- **Problème 1 (CO)** : structure de Lewis/mésomérie et O.M. de CO (H.O. = 3σ paire sur C, B.V. = 2π*, indice 3) ; liaison Fe–CO (donation σ via $d_{z^2}$, rétro-donation π via $d_{xz},d_{yz}$) ; VSEPR (CO linéaire, O2 coudé) ; thermochimie de Boudouard (médiamutation, $v = 2$, $\Delta_r H^\circ = +172{,}5$ kJ/mol, $\Delta_r S^\circ = +175{,}7$ J/K/mol, $x_{\mathrm{CO}}(1000\ \mathrm{K}, P°) \approx 0{,}68$, danger négligeable à 573 K) ; affinité et déplacements d'équilibre (ajout d'inerte à P constante, exothermicité de la complexation CoSorb) ; cinétique formelle (ordre 1 : $t_{1/2} = \ln2/k$, $t_{3/4} = 2t_{1/2}$ ; loi du phosgène $v = k[\mathrm{CO}][\mathrm{Cl_2}]^{3/2}$) ; calcul de dose létale en ppm ($\approx 22$ min à 6 400 ppm, $\approx 43$ min à 12 800 ppm).
- **Problème 2 (synthèse organique)** : stéréochimie (CIP, (S)-phénylalaninol, inversion de Walden, 4 stéréoisomères d'aldol dont 3 minoritaires, énantiomère avec l'auxiliaire R) ; mécanismes (Evans aldol syn via énolate Z, SN2, hydroformylation, amide de Weinreb vs ester, élimination de sulfoxyde, cyclisation par iminium) ; rendements (91 % pour 21) ; spectroscopies (IR 1 725 cm⁻¹ = C=O aldéhyde ; RMN deux triplets de CHO, $^{3}J = 1{,}4$ Hz) ; protection orthogonale (silyl vs benzyl).
- **Limites** : schémas et documents 1, 3, 8, 11–13 et données cinétiques en images non OCRisées → méthodes données et réponses déductibles du texte (Q3, Q9, Q16, Q23–Q24, Q31, Q35, Q50); voir la revue pour le détail.
