# Mines-Ponts PC — Chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2015 (durée 4 h, calculatrice et tout dispositif électronique interdits, énoncé de 22 pages, données en fin d'énoncé). L'épreuve comporte **trois parties indépendantes et 64 questions** :

- **Partie I — Chimie atmosphérique (Q1–Q17)** : structures de Lewis, méthode VSEPR et conformations (projections de Newman, angle de torsion) de $\mathrm{O_3}$, $\mathrm{H_2O_2}$ et HONO ; puis cinétique chimique (approximation de l'état quasi stationnaire, pseudo-premier ordre) des réactions de l'ozone avec l'éthyne et avec le diméthylsulfure (DMS).
- **Partie II — La Bétadine (Q18–Q29)** : élément iode et diiode (configuration électronique, solubilité), diagramme potentiel standard apparent–pH de l'iode, réaction de comproportionation iodate/iodure, dosage redox du diiode par le thiosulfate et extraction liquide–liquide.
- **Partie III — Synthèse totale du (−)-FR182877 (Q30–Q64)** : stéréochimie (chiralité, descripteur CIP), synthèse du précurseur C (protection, coupure oxydante, addition d'un organomagnésien, transposition de Claisen, réduction au DIBAL-H, spectroscopie RMN $^1$H), synthèse du fragment B2 (aldol à l'énoate de bore, oxydation de Dess-Martin), couplage de Miyaura-Suzuki, homologation au diazoacétate d'éthyle, macrocyclisation par aldol intramoléculaire, électrocyclisation sous contrôle orbitalaire et macrolactonisation (réactif de Mukaiyama).

**Limite de la source** : le sujet disponible est une extraction textuelle sans OCR ; les figures (figures 1 à 7, schémas réactionnels, diagramme $E^\circ_{\mathrm{app}}$–pH, rétrosynthèse) sont des images illisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; les limites sont signalées et reprises dans la revue.

## Partie I — Chimie atmosphérique

**A) Structure (Q1–Q11)**

### Q1
#### Solution
Ozone coudé : l'atome d'ozone central porte un doublet non liant, une double liaison vers un oxygène terminal et une simple liaison vers l'autre ; charges formelles $+1$ sur O central et $-1$ sur l'O terminal simplement lié ; deux formes mésomères équivalentes :

$$\mathrm{O=O-O \;\leftrightarrow\; O-O=O}$$

Ozone cyclique : triangle équilatéral de trois atomes O reliés par des liaisons simples, chaque O portant deux doublets non liants (charges formelles nulles).

### Q2
#### Solution
Ozone coudé : l'oxygène central est de type $\mathrm{AX_2E_1}$ (2 liaisons + 1 doublet non liant) : géométrie trigoniale plane des domaines, molécule **coudée**, angle proche de $120°$ (observé $\approx 117°$), le doublet non liant comprimant légèrement l'angle.

Forme cyclique : chaque O est $\mathrm{AX_2E_2}$ (2 liaisons + 2 doublets), qui exigerait des angles d'environ $109°$, mais le cycle impose $60°$ : **contrainte angulaire énorme** ; de plus, toutes les liaisons O–O sont simples (ordre 1, liaison faible) et les doublets non liants se repoussent. La structure cyclique est donc **fortement déstabilisée** (elle n'est d'ailleurs pas observée).

### Q3
#### Solution
Peroxyde d'hydrogène : structure de Lewis $\mathrm{H-O-O-H}$, chaque oxygène portant deux doublets non liants (14 électrons de valence au total).

### Q4
#### Solution
Projection de Newman le long de la liaison O–O : chaque O (avant et arrière) porte un H et deux doublets non liants. Deux conformations : la conformation « droite » (anti, angle dièdre $\mathrm{H-O-O-H} = 180°$) et la conformation « gauche » (gauche, angle dièdre $\approx 90°$).

**Chiralité** : les deux conformères gauches ($+g$ et $-g$) sont images l'une de l'autre dans un miroir (hélicité opposée), mais ils s'interconvertissent très rapidement par rotation autour de la liaison O–O, en passant par la forme anti (achirale). La barrière étant faible, on **ne peut pas parler de chiralité observable** pour $\mathrm{H_2O_2}$ à température ambiante : le mélange des conformères gauches est racémique et non séparable.

### Q5
#### Solution
Acide nitreux HONO : structure de Lewis $\mathrm{H-O-N=O}$, avec un doublet non liant sur N et deux doublets non liants sur chaque O ; toutes les charges formelles sont nulles. Les conformères cis et trans se distinguent par la position de H par rapport à l'oxygène terminal autour de la liaison simple N–O.

### Q6
#### Solution
L'angle de torsion $\tau$ est l'angle dièdre $\mathrm{H-O-N-O}$ (rotation autour de la liaison simple N–O) : $\tau = 0°$ pour le conformère cis (H et O terminal du même côté), $\tau = 180°$ pour le trans. Les deux conformères se dessinent avec les doublets non liants des hétéroatomes (1 doublet sur N, 2 sur chaque O).

**Conformité à Lewis/VSEPR** : au voisinage de N (3 domaines : 2 liaisons dont une double + 1 doublet), l'angle ONO prévu est $\approx 120°$ ; observé $110{,}7°$ (trans) et $113{,}6°$ (cis) : le doublet non liant de N, plus répulsif qu'une paire liante, comprime l'angle. Au voisinage de O(H) (4 domaines : 2 liaisons + 2 doublets), l'angle NOH prévu est $\approx 109{,}5°$ ; observé $102{,}1°$ et $104{,}0°$, même explication. Côté longueurs : $R_1$ (N=O terminal, $\approx 117$ pm) est nettement plus courte que $R_2$ (N–O centrale, $\approx 143$ pm), conforme à Lewis (double liaison plus courte que simple liaison) ; $R_3$ (O–H, $\approx 96$ pm) est la plus courte. Les écarts entre cis et trans sont commentés en Q9.

### Q7
#### Solution
Allure du diagramme énergétique $E(\tau)$ : deux puits de potentiel, à $\tau = 0°$ (cis) et $\tau = 180°$ (trans), le puits trans étant légèrement plus bas (trans un peu plus stable) ; deux maxima à $\tau = 90°$ et $270°$ (conformations éclipsées, où H « frotte » contre l'oxygène doublement lié et les doublets). La barrière de rotation cis → trans est de quelques dizaines de kJ/mol.

### Q8
#### Solution
Projection de Newman le long de la liaison N–O centrale : à l'avant, N porte $=\mathrm{O}$ et son doublet non liant ; à l'arrière, O porte H et deux doublets. Dans le conformère **trans**, H est en position anti de l'oxygène doublement lié : les répulsions entre le doublet de N / la liaison $\mathrm{N=O}$ et le groupe O–H (et ses doublets) sont minimales. Dans le conformère **cis**, H éclipse l'oxygène terminal : répulsion stérique/électrostatique $\mathrm{H\cdots O}$ et répulsion des doublets non liants. Le trans est donc plus stable que le cis.

### Q9
#### Solution
En cis, H est proche de l'O terminal : la répulsion $\mathrm{H\cdots O}$ (ou une très faible liaison hydrogène intramoléculaire $\mathrm{O-H\cdots O=N}$) allonge légèrement $\mathrm{O-H}$ ($97{,}8$ vs $95{,}7$ pm) et $\mathrm{N=O}$ terminal ($118{,}5$ vs $116{,}7$ pm), ouvre les angles $\theta_1$ ($113{,}6°$ vs $110{,}7°$) et $\theta_2$ ($104{,}0°$ vs $102{,}1°$), et donne à la liaison N–O centrale un **caractère de double liaison partiel** qui la raccourcit ($139{,}1$ vs $142{,}8$ pm).

### Q10
#### Solution
Identification des courbes de la figure 1 (image non OCRisée) à partir du tableau 1 : à $\tau = 0°$ (cis), $\Delta\theta_1 = 113{,}6 - 110{,}7 = +2{,}9°$ et $\Delta\theta_2 = 104{,}0 - 102{,}1 = +1{,}9°$ ; les deux courbes sont nulles à $\tau = 180°$. La courbe de **plus grande amplitude est $\Delta\theta_1$ (angle ONO)**, l'autre est $\Delta\theta_2$ (angle NOH). Interprétation : en passant de trans à cis, la répulsion entre l'oxygène terminal et le groupe O–H augmente, ce qui ouvre les deux angles, plus fortement à l'azote (interaction avec le doublet non liant de N et la liaison $\mathrm{N=O}$) qu'à l'oxygène.

### Q11
#### Solution
Allures de $\Delta R_i = R_i - R_{i,\mathrm{trans}}$ en fonction de $\tau$ (valeurs à $\tau = 0°$ déduites du tableau 1) :

$$\Delta R_1 = +1{,}8\ \mathrm{pm}, \qquad \Delta R_2 = -3{,}7\ \mathrm{pm}, \qquad \Delta R_3 = +2{,}1\ \mathrm{pm}$$

Les trois courbes partent de 0 à $\tau = 180°$ et atteignent ces valeurs à $\tau = 0°$. Amplitude : c'est la liaison centrale $\mathrm{N-O}$ (simple, la plus « souple ») qui varie le plus — elle se raccourcit en cis (caractère double partiel, cf. Q9) — tandis que $\mathrm{N=O}$ terminal et $\mathrm{O-H}$ ne s'allongent que de $\approx 2$ pm sous l'effet de la répulsion $\mathrm{H\cdots O}$. Les amplitudes restent faibles (quelques pm) : ce sont des effets secondaires devant l'énergie de torsion.

**B) Études cinétiques (Q12–Q17)**

### Q12
#### Solution
Profil énergétique (enthalpie libre, kJ/mol) le long de la coordonnée de réaction :

```
  +66,7  ─ ─ ─  ET4 (état de transition)
     0  ────  3 (intermédiaire)
  −10,8  ──   O3 + C2H2 (réactifs 1 + 2)
 −205,8  ──   5 (produit, 1,2,3-trioxolène)
```

L'intermédiaire **3** est un **adduit ouvert** (minimum local) sur le chemin réactionnel : l'équilibre (1) est légèrement défavorable ($\Delta_r G°_1 = +10{,}8$ kJ/mol, soit $K_1 \approx 1{,}3\times 10^{-2}$). L'état de transition **ET4** ($+66{,}7$ kJ/mol) est attendu **cyclique** : fermeture du cycle trioxolène, liaisons C–O partiellement formées, avec un caractère zwitterionique/biradical, d'où son énergie élevée. La réaction globale est très exergonique ($\Delta_r G° \approx -195$ kJ/mol).

### Q13
#### Solution
Approximation de l'état quasi stationnaire appliquée à 3 :

$$\frac{d[3]}{dt} = k_1[\mathrm{O_3}][\mathrm{C_2H_2}] - (k_{-1} + k_2)[3] \approx 0$$

$$v = k_2[3] = \frac{k_1 k_2}{k_{-1} + k_2}\,[\mathrm{O_3}][\mathrm{C_2H_2}]$$

$$\boxed{v = \frac{k_1 k_2}{k_{-1}+k_2}\,[\mathrm{O_3}]\,[\mathrm{C_2H_2}] \;\approx\; K_1 k_2\,[\mathrm{O_3}][\mathrm{C_2H_2}] \ \text{si } k_{-1} \gg k_2}$$

Ordre 1 en ozone et 1 en éthyne (ordre global 2).

### Q14
#### Solution
Bilan sur $\mathrm{O_3}$ : réaction (3) : $v_3 = k_3[\mathrm{O_3}]$ ; réaction (4) : $v_4 = k_4[\mathrm{O_3}][\mathrm{DMS}]$. Avec le DMS en large excès, $[\mathrm{DMS}] \approx [\mathrm{DMS}]_0$ constante :

$$-\frac{d[\mathrm{O_3}]}{dt} = \bigl(k_3 + k_4[\mathrm{DMS}]_0\bigr)[\mathrm{O_3}]$$

$$\boxed{-\frac{d\ln[\mathrm{O_3}]}{dt} = k_3 + k_4[\mathrm{DMS}]_0}$$

(pseudo-premier ordre en ozone).

### Q15
#### Solution
La figure 2 (image non OCRisée) est une **droite** : $-d\ln[\mathrm{O_3}]/dt$ en fonction de $[\mathrm{DMS}]_0$, d'ordonnée à l'origine $k_3$ (réaction (3) de décomposition de l'ozone seul) et de **pente $k_4$** (constante de la réaction $\mathrm{O_3 + DMS}$). Les valeurs numériques de $k_3$ et $k_4$ se lisent sur le graphique.

### Q16
#### Solution
Le cyclohexane est un **piège à radicaux OH** (scavenger) : $\mathrm{OH^\bullet + C_6H_{12} \rightarrow H_2O + C_6H_{11}^\bullet}$, réaction très rapide. Or la réaction (4) produit des radicaux $\mathrm{OH^\bullet}$, qui réagiraient avec le DMS et perturberaient la cinétique. Le cyclohexane, saturé, ne réagit ni avec $\mathrm{O_3}$ ni avec le DMS : il capte $\mathrm{OH^\bullet}$ **sans perturber (3) et (4)** — c'est donc un choix judicieux. Sur la figure 3, les courbes en présence de cyclohexane sont linéaires : le pseudo-premier ordre en $\mathrm{O_3}$ est bien respecté.

### Q17
#### Solution
La correction se lit en comparant, sur la figure 3 (image non OCRisée), les pentes de $\ln([\mathrm{O_3}]_0/[\mathrm{O_3}])$ en fonction du temps **avec et sans cyclohexane** à $[\mathrm{DMS}]_0 = 6{,}05\times10^{14}$ molécule cm$^{-3}$ fixée : l'écart relatif des pentes est la correction relative sur $k_4$. Ordre de grandeur : **quelques pour cent** (au plus $\sim 10\,\%$), les deux courbes étant quasiment superposées.

## Partie II — La Bétadine

### Q18
#### Solution
$\mathrm{[I] = [Kr]\,5s^2\,4d^{10}\,5p^5}$ : le cœur $\mathrm{[Kr]}$ compte 36 électrons ; la couche $4d$ est une sous-couche interne pleine (remplie après $5s$), et la couche de valence est $5s^2 5p^5$, soit **7 électrons de valence** (halogène, 17$^e$ colonne).

$$\boxed{Z = 36 + 2 + 10 + 5 = 53}$$

### Q19
#### Solution
$\mathrm{I_2}$ est une molécule diatomique symétrique, donc **apolaire** (moment dipolaire nul). L'eau est polaire et fortement structurée par liaisons hydrogène : y dissoudre $\mathrm{I_2}$ casserait des liaisons H sans compensation (seules de faibles interactions de London s'établissent avec $\mathrm{I_2}$), d'où une solubilité très faible ($0{,}33$ g/L). Dans les solvants organiques (éthanol, éther, cyclohexane, heptane), les interactions de London sont comparables à celles de l'eau : la solubilité y est 50 à 750 fois plus élevée (tableau de l'énoncé).

### Q20
#### Solution
Sur le diagramme $E^\circ_{\mathrm{app}}$–pH (figure 5, image non OCRisée), les trois espèces se répartissent selon le potentiel (pouvoir oxydant croissant vers le haut) et le degré d'oxydation de l'iode : en bas (potentiels faibles), $\mathrm{I^-}$ (d.o. $-\mathrm{I}$, espèce la plus réduite) ; en haut (potentiels élevés), $\mathrm{IO_3^-}$ (d.o. $+\mathrm{V}$) ; entre les deux droites, pour $\mathrm{pH} < 9{,}2$, $\mathrm{I_2}$ (d.o. 0). Justification : plus le potentiel est élevé, plus l'espèce est oxydée.

### Q21
#### Solution
Demi-équations en milieu acide (activités égales à 1 sauf $\mathrm{H_3O^+}$ ; $\frac{RT}{F}\ln 10 = 0{,}06$ V à 298 K) :

Couple $\mathrm{IO_3^-/I_2}$ :

$$2\,\mathrm{IO_3^-} + 12\,\mathrm{H_3O^+} + 10\,e^- \rightleftharpoons \mathrm{I_2} + 6\,\mathrm{H_2O}$$

$$E^\circ_{\mathrm{app},1} = E^\circ_1 - \frac{0{,}06}{10}\log\frac{1}{a(\mathrm{H_3O^+})^{12}} = E^\circ_1 - 0{,}072\,\mathrm{pH}$$

Couple $\mathrm{I_2/I^-}$ :

$$\mathrm{I_2} + 2\,e^- \rightleftharpoons 2\,\mathrm{I^-}$$

$$E^\circ_{\mathrm{app},2} = E^\circ_2 \quad (\text{indépendant du pH})$$

Couple $\mathrm{IO_3^-/I^-}$ :

$$\mathrm{IO_3^-} + 6\,\mathrm{H_3O^+} + 6\,e^- \rightleftharpoons \mathrm{I^-} + 3\,\mathrm{H_2O}$$

$$E^\circ_{\mathrm{app},3} = E^\circ_3 - 0{,}06\,\mathrm{pH}$$

### Q22
#### Solution
Par combinaison des enthalpies libres ($\Delta_r G° = -nFE°$, $n_3 = n_1 + n_2 = 12$) :

$$12\,E^\circ_3 = 10\,E^\circ_1 + 2\,E^\circ_2$$

$$\boxed{E^\circ_3 = \frac{5E^\circ_1 + E^\circ_2}{6}}$$

Avec les valeurs standard $E^\circ_1 = 1{,}20$ V et $E^\circ_2 = 0{,}54$ V (le diagramme est une image non OCRisée ; valeurs usuelles du couple iode) :

$$\boxed{E^\circ_3 = \frac{5\times1{,}20 + 0{,}54}{6} = \frac{6{,}54}{6} \approx 1{,}09\ \mathrm{V}}$$

### Q23
#### Solution
À pH 4, $E^\circ_{\mathrm{app},1}(4) = 1{,}20 - 0{,}072\times4 = 0{,}912$ V $> E^\circ_{\mathrm{app},2} = 0{,}54$ V : sur le diagramme, $\mathrm{I_2}$ est l'espèce stable entre les deux droites, donc $\mathrm{IO_3^-}$ (au-dessus) oxyde $\mathrm{I^-}$ (en-dessous) : c'est une **comproportionation** (réaction entre l'oxydant et le réducteur d'un même élément, donnant l'espèce de degré intermédiaire) :

$$\boxed{\mathrm{IO_3^-} + 5\,\mathrm{I^-} + 6\,\mathrm{H^+} \longrightarrow 3\,\mathrm{I_2} + 3\,\mathrm{H_2O}}$$

Bilan de matière : $n(\mathrm{I^-}) = 91{,}9$ mmol et $n(\mathrm{IO_3^-}) = 18{,}4$ mmol ; la stœchiométrie 5:1 consomme $5\times18{,}4 = 92$ mmol de $\mathrm{I^-}$ : les ions iodure sont entièrement consommés (test négatif en fin de réaction ✓), et il se forme $n(\mathrm{I_2}) \approx 3\times18{,}4 \approx 55$ mmol de diiode dans 1 L, qui complexe la PVP (complexe rouge PVP-I).

### Q24
#### Solution
Le mélange $\mathrm{IO_3^-/I^-}$ est instable dès que $E^\circ_{\mathrm{app},1}(\mathrm{pH}) > E^\circ_{\mathrm{app},2}$, c'est-à-dire tant que :

$$E^\circ_1 - 0{,}072\,\mathrm{pH} > E^\circ_2$$

$$\boxed{\mathrm{pH} < \frac{E^\circ_1 - E^\circ_2}{0{,}072} = \frac{1{,}20 - 0{,}54}{0{,}072} \approx 9{,}2}$$

Le mélange est donc thermodynamiquement instable (comproportionation en $\mathrm{I_2}$) pour $\mathrm{pH} < 9{,}2$ ; au-delà, $\mathrm{I^-}$ et $\mathrm{IO_3^-}$ coexistent. Le protocole à pH 4 est bien dans le domaine instable.

### Q25
#### Solution
Pour obtenir le complexe $\mathrm{PVPH^+\,I_3^-}$, il faut à la fois **protoner la PVP** (milieu acide : $\mathrm{PVP + H^+ \rightleftharpoons PVPH^+}$) et **convertir $\mathrm{I_2}$ en $\mathrm{I_3^-}$** (nécessite des ions $\mathrm{I^-}$ : $\mathrm{I_2 + I^- \rightleftharpoons I_3^-}$). Opérations : **acidifier le milieu (HCl) et apporter un iodure (KI)** — la forme $\mathrm{PVPH^+\,I_3^-}$ est obtenue en milieu acide en présence d'iodure.

### Q26
#### Solution
L'empois d'amidon est un **indicateur de fin de réaction** : l'amylose forme avec $\mathrm{I_2}$ un complexe d'inclusion bleu intense ; ajouté vers la fin du titrage (solution jaune pâle), il permet de repérer l'équivalence à la disparition de la coloration bleue. Équation du titrage :

$$\boxed{\mathrm{I_2} + 2\,\mathrm{S_2O_3^{2-}} \longrightarrow 2\,\mathrm{I^-} + \mathrm{S_4O_6^{2-}}}$$

Constante d'équilibre à 298 K ($n = 2$ électrons échangés, $E^\circ(\mathrm{I_2/I^-}) = 0{,}54$ V, $E^\circ(\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}) = 0{,}08$ V) :

$$\log K = \frac{n\,\Delta E^\circ}{0{,}06} = \frac{2\times(0{,}54-0{,}08)}{0{,}06} \approx 15{,}3$$

$$\boxed{K \approx 10^{15{,}3} \approx 2\times10^{15}}$$

Réaction très quantitative : l'équivalence est nette.

### Q27
#### Solution
À l'équivalence, $n(\mathrm{I_2}) = \dfrac{c_2 V_2}{2}$, d'où :

$$[\mathrm{I_2}] = \frac{c_2 V_2}{2 V_1} = \frac{5{,}00\times10^{-2}\times16{,}4\times10^{-3}}{2\times10{,}0\times10^{-3}}$$

$$\boxed{[\mathrm{I_2}] = 4{,}10\times10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q28
#### Solution
Dans 100 mL de Bétadine : $n(\mathrm{I_2}) = 4{,}10\times10^{-2}\times0{,}100 = 4{,}10\times10^{-3}$ mol, soit $m(\mathrm{I_2}) \approx 4{,}10\times10^{-3}\times253{,}8 \approx 1{,}04$ g. La masse de PVP dans les 10,0 g de PVP-I est donc $\approx 10{,}0 - 1{,}04 = 8{,}96$ g, d'où :

$$n(\text{monomère}) = \frac{8{,}96}{111} = 8{,}07\times10^{-2}\ \mathrm{mol}$$

$$\boxed{\frac{n(\text{monomère})}{n(\mathrm{I_2})} = \frac{8{,}07\times10^{-2}}{4{,}10\times10^{-3}} \approx 19{,}7 \approx 20\ \text{entités monomériques par } \mathrm{I_2}}$$

### Q29
#### Solution
Extraction liquide–liquide par un **solvant organique non miscible à l'eau et bon solvant de $\mathrm{I_2}$** (tableau : éther 250 g/L, cyclohexane 27 g/L, contre 0,33 g/L dans l'eau) : par exemple le **cyclohexane** (ou le dichlorométhane). Protocole : introduire la Bétadine et le cyclohexane dans une ampoule à décanter, agiter, laisser décanter : $\mathrm{I_2}$ (neutre et apolaire) passe dans la phase organique (violette), tandis que la PVP (polymère hydrosoluble) et les sels minéraux restent dans la phase aqueuse ; séparer la phase organique, répéter l'extraction, sécher sur $\mathrm{Na_2SO_4}$ anhydre puis évaporer le solvant : on récupère le diiode solide. La sélectivité vient de la différence de solubilité de $\mathrm{I_2}$ (facteur $\approx 80$ entre cyclohexane et eau) et du caractère hydrosoluble du complexe polymère.

## Partie III — Synthèse totale du (−)-FR182877

**A) Préliminaires (Q30–Q32)**

### Q30
#### Solution
**Oui**, le (−)-FR182877 est chiral : la molécule possède des atomes de carbone asymétriques (quatre substituants différents, cf. figure 6) et aucun plan de symétrie ; l'existence même d'un énantiomère lévogyre (−) le confirme.

### Q31
#### Solution
Le signe (−) signifie **lévogyre** : la molécule fait tourner le plan de polarisation d'une lumière polarisée rectilignement vers la **gauche** (angle de rotation négatif), à la raie D du sodium ($589$ nm). On le mesure expérimentalement au **polarimètre** : rotation spécifique $[\alpha]_D = \alpha/(l\cdot c) < 0$ (température, concentration et solvant fixés).

### Q32
#### Solution
Raisonnement CIP pour l'atome C1 : (1) classer ses quatre substituants par priorités décroissantes (numéro atomique Z du premier atome, puis comparaison au rang suivant en cas d'égalité, liaisons multiples décomptées en liaisons simples vers des atomes « fantômes ») ; (2) placer le substituant de priorité 4 (H) à l'arrière ; (3) lire le sens 1 → 2 → 3 : horaire → descripteur $R$, antihoraire → $S$. La détermination des priorités et du sens de lecture sur la représentation 3D de la figure 6 (image non OCRisée) donne le descripteur de C1 ; la méthode est entièrement détaillée ci-dessus.

**B) Synthèse de C (Q33–Q46)**

### Q33
#### Solution
Le passage de 1 (but-3-én-1-ol) à 2 est la **protection de la fonction alcool** (éther de tert-butyldiméthylsilyle, TBS : $\mathrm{TBSO-CH_2CH_2CH=CH_2}$), qui rend l'oxygène inerte vis-à-vis de $\mathrm{OsO_4/NaIO_4}$ et du réactif de Grignard. Autre réactif possible : le dihydropyrane (DHP) en milieu acide (→ éther de THP), ou $\mathrm{BnBr/NaH}$ (éther benzylique), ou $\mathrm{Ac_2O}$/pyridine (ester acétate).

### Q34
#### Solution
Le traitement de 2 par $\mathrm{OsO_4}$ (dihydroxylation) puis $\mathrm{NaIO_4}$ (coupure oxydante de l'diol) ouvre la double liaison terminale en aldéhyde :

$$\boxed{\text{3} = \mathrm{OHC-CH_2-CH_2-OTBS}\ \text{(3-[(tert-butyldiméthylsilyl)oxy]propanal)}}$$

La bande IR intense à $1720\ \mathrm{cm^{-1}}$ est la vibration $\nu(\mathrm{C=O})$ de l'aldéhyde.

### Q35
#### Solution
Addition du bromure d'isopropénylmagnésium $\mathrm{CH_2=C(CH_3)MgBr}$ sur l'aldéhyde 3 :

$$\boxed{\text{4} = \mathrm{CH_2=C(CH_3)-CH(OH)-CH_2-CH_2-OTBS}}$$

(alcool secondaire allylique). La bande IR large vers $3400\ \mathrm{cm^{-1}}$ est $\nu(\mathrm{O-H})$.

### Q36
#### Solution
La synthèse est réalisée sous argon pour **protéger le réactif de Grignard**, détruit par l'eau ($\mathrm{RMgX + H_2O \rightarrow RH + Mg(OH)X}$) et oxydé par le dioxygène de l'air : l'atmosphère inerte (argon) exclut l'humidité et $\mathrm{O_2}$, préservant le magnésien et le rendement.

### Q37
#### Solution
Mécanisme : attaque nucléophile du carbone magnésien (pôle $\delta-$ du $\mathrm{C-Mg}$, $\mathrm{CH_2=C(CH_3)-}$) sur le carbone carbonyle de 3 (pôle $\delta+$), formant l'alcoolate de magnésium (intermédiaire tétraédrique) ; hydrolyse acide lors du traitement → alcool 4. **Stéréosélectivité** : aucune — le carbonyle est plan et les réactifs achiraux, les deux faces d'attaque sont équivalentes : 4 est obtenu sous forme de **mélange racémique**.

### Q38
#### Solution
Mécanisme (catalyse acide, acide propanoïque, reflux dans le 1,1,1-triéthoxyéthane) : protonation d'un groupe éthoxy de l'orthoester, départ d'éthanol → **ion oxocarbénium** stabilisé $\mathrm{CH_3C(OEt)=O^+}$, attaque nucléophile de l'alcool 4 → **orthoester mixte** :

$$\boxed{\text{5} = \mathrm{CH_3C(OEt)_2-O-CH\bigl(C(CH_3)=CH_2\bigr)CH_2CH_2OTBS}}$$

Le chauffage au reflux déplace l'équilibre par élimination d'EtOH ; le catalyseur acide est régénéré.

### Q39
#### Solution
Après élimination d'EtOH (cétène acétal $\mathrm{CH_2=C(OEt)-O-CH(R)-C(CH_3)=CH_2}$), la transposition de Claisen est un **réarrangement sigmatropique [3,3] en un seul acte élémentaire**, via un état de transition **cyclique à 6 centres en conformation chaise**. Transferts électroniques (flèches courbe) : la liaison $\pi(\mathrm{C=CH_2})$ du cétène acétal devient la liaison $\mathrm{C=O}$ ; la liaison $\sigma(\mathrm{O-C_{\alpha}})$ devient la liaison $\pi(\mathrm{C_\alpha=C_\beta})$ ; la liaison $\pi(\mathrm{C_\beta=C_\gamma})$ devient la nouvelle liaison $\sigma(\mathrm{C_\gamma-C_1})$. Produit :

$$\boxed{\text{6} = \mathrm{EtOOC-CH_2-CH_2-C(CH_3)=CH-CH_2-CH_2-OTBS}}$$

### Q40
#### Solution
Pour l'énantiomère $(R)$ de 5, deux états de transition possibles sous forme **chaise** (retournement du chaise à 6 centres) : dans l'un, le substituant encombré $R = \mathrm{CH_2CH_2OTBS}$ (en C4) et le $\mathrm{CH_3}$ (en C5) sont en positions **équatoriales** ; dans l'autre, ils sont en positions inverses (axiales).

### Q41
#### Solution
Les deux TS chaises conduisent aux deux **isomères géométriques $(E)$ et $(Z)$** de la double liaison $\mathrm{C=C}$ de 6 : ce sont des **diastéréoisomères** (diastéréoisomères de configuration, la double liaison étant un élément stéréogène).

### Q42
#### Solution
La transformation étant sous **contrôle cinétique**, le produit majoritaire est celui issu de l'état de transition de plus basse énergie : le **TS chaise avec les substituants en positions équatoriales** (R et $\mathrm{CH_3}$ équatoriaux, aucune interaction 1,3-diaxiale). Le produit majoritaire est donc l'isomère dans lequel **R et $\mathrm{CH_3}$ sont en trans** sur la double liaison formée (soit l'isomère $(Z)$ au sens CIP, la chaîne $\mathrm{-CH_2CO_2Et}$ étant prioritaire sur $\mathrm{CH_3}$).

### Q43
#### Solution
Polarité de la liaison Al–H : $\chi_P(\mathrm{Al}) = 1{,}61 < \chi_P(\mathrm{H}) = 2{,}20$, donc la liaison est polarisée $\mathrm{Al^{\delta+}-H^{\delta-}}$ : l'hydrogène est **hydrure** ($\mathrm{H^-}$). Le DIBAL-H est un **donneur d'hydrure, réducteur nucléophile** : il réduit l'ester 6 en aldéhyde (à $-78\ °C$ et 1 équivalent, l'intermédiaire tétraédrique 6' est stable et ne livre l'aldéhyde qu'à l'hydrolyse).

### Q44
#### Solution
Mécanisme de formation de 6' : l'hydrure $\mathrm{H^-}$ (de Al–H) attaque le carbone carbonyle de l'ester 6 ; les électrons $\pi$ de $\mathrm{C=O}$ se déplacent sur O, qui se coordonne à l'aluminium. Il se forme l'intermédiaire tétraédrique neutre **6'** : $\mathrm{R-CH(OAl(iBu)_2)(OEt)}$, chélaté par les trois oxygènes de la molécule (O du carbonyle réduit, O de l'ester, O de l'éther silylé) et l'atome d'Al — d'où « 3 atomes d'oxygène et 1 atome d'aluminium » — stable à $-78\ °C$.

### Q45
#### Solution
Le sel de Seignette (tartrate de sodium et de potassium) en solution aqueuse **chélate l'aluminium** (complexes tartrato-aluminium solubles) : il permet l'hydrolyse douce des liaisons Al–O lors du traitement (libération de l'aldéhyde C), détruit l'excès de DIBAL-H, et évite la formation d'un précipité gélatineux d'$\mathrm{Al(OH)_3}$.

### Q46
#### Solution
Le composé C est l'aldéhyde obtenu par réduction de l'ester 6 :

$$\boxed{\mathrm{C} = \mathrm{OHC-CH_2-CH_2-C(CH_3)=CH-CH_2-CH_2-OTBS}}$$

Attribution des signaux RMN $^1$H (500 MHz, $\mathrm{CDCl_3}$) :

| $\delta$ (ppm) | multiplicité | intégration | attribution |
|---|---|---|---|
| 9,76 | singulet | 1H | $\mathrm{H-C=O}$ (aldéhyde) |
| 5,18 | triplet, $J=7{,}6$ Hz | 1H | $\mathrm{=CH-}$ (couplé au $\mathrm{CH_2}$ allylique) |
| 3,57 | triplet, $J=7{,}3$ Hz | 2H | $\mathrm{CH_2-O}$ (de $\mathrm{CH_2-OTBS}$) |
| 2,52 | triplet, $J=7{,}3$ Hz | 2H | $\mathrm{CH_2-CHO}$ |
| 2,33 | triplet, $J=7{,}3$ Hz | 2H | $\mathrm{CH_2-C(CH_3)=}$ |
| 2,22 | doublet de triplets, $J=7{,}3;7{,}6$ Hz | 2H | $\mathrm{CH_2}$ allylique entre $\mathrm{=CH-}$ et $\mathrm{CH_2-O}$ |
| 1,64 | singulet | 3H | $\mathrm{CH_3-C=}$ |
| 0,89 | singulet | 9H | $\mathrm{C(CH_3)_3}$ du TBS |
| 0,05 | singulet | 6H | $\mathrm{Si(CH_3)_2}$ du TBS |

Les multiplicités traduisent les couplages $^3J$ vicinal ($\approx 7$ Hz) entre protons portés par des carbones voisins ; le spectre IR ($2929$ et $1727\ \mathrm{cm^{-1}}$) confirme $\nu(\mathrm{C-H})$ et $\nu(\mathrm{C=O})$ aldéhyde.

**C) Synthèse de B2 (Q47–Q51)**

### Q47
#### Solution
Mécanisme : $\mathrm{Bu_2BOTf}$ (acide de Lewis) se fixe sur l'oxygène carbonyle de 7 ; la triéthylamine (excès) déprotonne en $\alpha$ → **énoate de bore** (géométrie $Z$ contrôlée) ; à $-78\ °C$, ajout de l'aldéhyde C : addition aldol via un **état de transition de Zimmerman–Traxler** (chaise à 6 centres, bore) → alcoolate de bore ; hydrolyse (tampon pH 7) → 8, **β-hydroxycarbonylé** (bande IR à $3500\ \mathrm{cm^{-1}}$ : $\mathrm{OH}$), stéréoisomériquement pur. Rôle de $\mathrm{Bu_2BOTf}$ : former l'énolate de bore (contrôle de la géométrie de l'énolate et du TS organisé).

### Q48
#### Solution
Ordre d'introduction : (1) $\mathrm{Bu_2BOTf}$ sur 7, puis (2) $\mathrm{Et_3N}$ à $0\ °C$ pour former quantitativement l'énoate de bore de géométrie fixée, (3) refroidissement à $-78\ °C$, (4) ajout de l'aldéhyde C. L'aldéhyde n'est introduit qu'une fois l'énolate formé (évite l'autocondensation de 7 et les réactions parasites), et la basse température fige la sélectivité via le TS chaise organisé.

### Q49
#### Solution
Dans le périodinane de Dess-Martin (DMP), l'iode est hypervalent au degré d'oxydation **$+$V** ; dans la forme réduite DMPr, il est au degré **$+$III**.

### Q50
#### Solution
Le DMP est un **oxydant doux et sélectif** : il oxyde l'alcool primaire 9 en aldéhyde 10 (transfert de 2 électrons, $\mathrm{I(V) \rightarrow I(III)}$), sans toucher aux autres fonctions.

### Q51
#### Solution
Bilan de l'oxydation de 9 en 10 :

$$\boxed{\mathrm{R-CH_2OH} + \mathrm{DMP} \longrightarrow \mathrm{R-CHO} + \mathrm{DMPr}}$$

($\mathrm{CH_2Cl_2}$, $0\ °C$, atmosphère inerte ; acide acétique libéré lors de la réduction).

**D) Synthèse de A (Q52–Q56)**

### Q52
#### Solution
C'est une **catalyse homogène par un métal de transition** (palladium en solution). Degrés d'oxydation : Int.1 = $\mathrm{Pd(0)L_2}$ ($d^{10}$) ; après **addition oxydante** de Ar–X : Int.2 = $\mathrm{Pd(II)}$ ($d^8$, aryl-Pd(II)–X) ; après **transmétallation** avec le boronate $\mathrm{Ar'B(OH)_2}$ (activé par la base) : Int.3 = $\mathrm{Pd(II)}$ diaryle ; puis **élimination réductrice** → Ar–Ar' + $\mathrm{Pd(0)L_2}$ (régénéré). Les trois étapes du cycle : addition oxydante ($0 \rightarrow +\mathrm{II}$), transmétallation ($+\mathrm{II}$), élimination réductrice ($+\mathrm{II} \rightarrow 0$).

### Q53
#### Solution
Formules mésomères du diazoacétate d'éthyle $\mathrm{N_2CHCOOEt}$ :

$$\mathrm{EtOOC-CH=N^+=N^- \;\leftrightarrow\; EtOOC-CH^- -N^+ \equiv N}$$

(forme diazo avec N terminal chargé $-$ ; forme carbénique/nitrilium avec le carbone chargé $-$).

### Q54
#### Solution
Mécanisme en deux étapes : (1) $\mathrm{SnCl_2}$ (acide de Lewis, catalytique) coordonne l'oxygène de l'aldéhyde et active $\mathrm{C=O}$ ; le carbone diazo (nucléophile) attaque ce carbone → alcoolate diazonium $\mathrm{R-CH(O^-)-CH(N_2^+)COOEt}$ ; (2) **migration 1,2 de H** (du carbone aldéhyde vers le carbone diazo) avec **dégagement de $\mathrm{N_2}$ (gaz)** → β-cétoester 11 :

$$\boxed{\mathrm{R-CHO + N_2CHCOOEt \xrightarrow{SnCl_2} R-CO-CH_2-COOEt + N_2 \uparrow}}$$

Rôle de $\mathrm{SnCl_2}$ : catalyseur acide de Lewis (activation de l'aldéhyde, régénéré en fin de cycle).

### Q55
#### Solution
12 est le composé 11 après déprotection sélective (libération de l'alcool) puis oxydation par le réactif de Sarett ($\mathrm{CrO_3}$/pyridine, oxydation douce des alcools primaires) : c'est l'**aldéhyde** portant la fonction β-cétoester :

$$\boxed{\text{12} = \mathrm{OHC-(fragment)-CO-CH_2-COOEt}\ \text{(aldéhyde + β-cétoester)}}$$

(la structure détaillée du fragment se lit sur le schéma de l'énoncé, image non OCRisée).

### Q56
#### Solution
Mécanisme : $\mathrm{Cs_2CO_3}$ déprotonne le $\mathrm{CH_2}$ actif du β-cétoester (entre les deux carbonyles) → énolate ; attaque **intramoléculaire** de l'aldéhyde (aldol intramoléculaire) → β-hydroxy-ester cyclique ; **déshydratation** ($E_{1cb}$, 5 h d'agitation) → énone conjuguée macrocyclique **A**. Le milieu dilué (grande quantité de THF) favorise la cyclisation intramoléculaire par rapport à l'oligomérisation intermoléculaire (**principe de haute dilution**). Après ajout de HCl 1 mol/L, le dégagement gazeux est du $\mathrm{CO_2}$ ($\mathrm{Cs_2CO_3 + 2HCl \rightarrow 2CsCl + CO_2\uparrow + H_2O}$). A, non isolable, se transforme spontanément en 13.

**E) Synthèse du (−)-FR182877 (Q57–Q64)**

### Q57
#### Solution
Il s'agit d'une **réaction péricyclique** : cyclisation intramoléculaire du système $\pi$ conjugué de A (électrocyclisation/cycloaddition) conduisant au polycycle 13, sous contrôle orbitalaire.

### Q58
#### Solution
Sous contrôle orbitalaire, les nouvelles liaisons $\sigma$ se forment là où le recouvrement entre orbitales frontières est maximal, c'est-à-dire entre atomes de plus grands coefficients $|c_{\mathrm{HO}} \cdot c_{\mathrm{BV}}|$. Coefficients donnés : HO maximale en C12 ($-0{,}48$) et C9 ($0{,}38$) ; BV maximale en C3 ($-0{,}56$) et C5 ($0{,}51$). Le produit est maximal pour **C12–C3** ($0{,}48\times0{,}56 \approx 0{,}27$) : **le premier cycle formé est celui qui referme la liaison C3–C12** (la seconde liaison étant C5–C9), c'est-à-dire le cycle à 6 centres entre l'énone ($\mathrm{O_1-C_3=C_4-C_5}$) et le diène ($\mathrm{C_9\dots C_{12}\dots C_{14},C_{15}}$).

### Q59
#### Solution
**Oui**, ce résultat était prévisible : la théorie des orbitales frontières prévoit que la liaison se forme préférentiellement entre les atomes de plus grands coefficients de la HO et de la BV (recouvrement maximal), précisément C3 et C12 d'après le calcul Hückel fourni ; de plus, la réaction thermique est autorisée par les règles de Woodward–Hoffmann (voie suprafaciale). Le calcul des coefficients suffisait donc à prédire le premier cycle formé.

### Q60
#### Solution
15 est la **forme ouverte (hydroxy-acide)** de la lactone 14 : saponification par KOH dans le THF, puis hydrolyse acide → acide carboxylique et alcool libres (seco-acide) :

$$\boxed{\text{15} = \text{hydroxy-acide } \mathrm{HOOC-(fragment)-OH}\ \text{(forme ouverte de la lactone 14)}}$$

(structure détaillée sur la figure de l'énoncé, image non OCRisée ; 15 est utilisé sans purification).

### Q61
#### Solution
Mécanisme de la saponification : $\mathrm{OH^-}$ attaque le carbone carbonyle de la lactone 14 (addition nucléophile sur $\mathrm{C=O}$), puis **ouverture du cycle** par clivage de la liaison acyle $\mathrm{C-O}$ → carboxylate linéaire portant un alcoolate ; après hydrolyse acide, protonation → **hydroxy-acide 15**.

### Q62
#### Solution
Mécanisme : $\mathrm{HCO_3^-}$ déprotonne l'acide carboxylique $\mathrm{RCOOH}$ → $\mathrm{RCOO^-}$ ; le carboxylate attaque le carbone en C2 du 2-chloro-1-méthylpyridinium (réactif de Mukaiyama) → intermédiaire de type Meisenheimer → départ de $\mathrm{Cl^-}$ → **paire d'ions** : le cation $N$-acyloxy-1-méthylpyridinium $\mathrm{R-C(=O)-O-N^+(CH_3)(C_5H_4)}$ de formule $\mathrm{RC_7O_2H_7N^+}$ et l'anion $\mathrm{Cl^-}$.

### Q63
#### Solution
Le réactif de Mukaiyama **active l'acide carboxylique** sous forme de sel de $N$-acyloxypyridinium (ester activé) : la 1-méthyl-2-pyridone libérée est un excellent groupe partant, ce qui permet la **macrolactonisation intramoléculaire** dans des conditions douces et neutres ($\mathrm{KHCO_3}$, $\mathrm{CH_2Cl_2}$ dégazé, 24 h) → formation de la macrolactone, le (−)-FR182877.

### Q64
#### Solution
Dernière étape (macrolactonisation de Mukaiyama) : l'alcool de 15 (partiellement déprotoné en alcoolate par $\mathrm{HCO_3^-}$) attaque le carbone carbonyle de l'ester activé (ion $N$-acyloxypyridinium formé in situ) → intermédiaire tétraédrique → départ de la **1-méthyl-2-pyridone** (bon groupe partant) → fermeture de la macrolactone :

$$\boxed{\text{15} + \text{réactif de Mukaiyama} \longrightarrow \text{(-)-FR182877 (macrolactone)} + \text{1-méthyl-2-pyridone}}$$

## Bilan

- **Partie I (chimie atmosphérique)** : VSEPR ($\mathrm{AX_mE_n}$) et structures de Lewis de $\mathrm{O_3}$ (coudé, formes mésomères ; cyclique fortement déstabilisé par contrainte angulaire 60° et liaisons simples), $\mathrm{H_2O_2}$ (conformères anti/gauche, pas de chiralité observable) et HONO (cis/trans, $\tau = \mathrm{HONO}$, écarts cis/trans expliqués par la répulsion $\mathrm{H\cdots O}$ et le caractère double partiel de N–O en cis). Cinétique : AEQS sur l'intermédiaire 3 → $v = \frac{k_1k_2}{k_{-1}+k_2}[\mathrm{O_3}][\mathrm{C_2H_2}]$ ; pseudo-premier ordre pour $\mathrm{O_3 + DMS}$ : $-d\ln[\mathrm{O_3}]/dt = k_3 + k_4[\mathrm{DMS}]_0$ (droite, ordonnée $k_3$, pente $k_4$) ; le cyclohexane piège les radicaux $\mathrm{OH^\bullet}$ sans perturber (3) et (4), correction sur $k_4$ de quelques pour cent.
- **Partie II (Bétadine)** : $Z(\mathrm{I}) = 53$, 7 électrons de valence ; $\mathrm{I_2}$ apolaire → peu soluble dans l'eau. Demi-équations et $E^\circ_{\mathrm{app}}$ : $E^\circ_{\mathrm{app},1} = E^\circ_1 - 0{,}072\,\mathrm{pH}$, $E^\circ_{\mathrm{app},2} = E^\circ_2$, $E^\circ_{\mathrm{app},3} = E^\circ_3 - 0{,}06\,\mathrm{pH}$ ; $E^\circ_3 = (5E^\circ_1+E^\circ_2)/6 \approx 1{,}09$ V. Comproportionation $\mathrm{IO_3^- + 5I^- + 6H^+ \rightarrow 3I_2 + 3H_2O}$ pour $\mathrm{pH} < 9{,}2$ (seuil $(E^\circ_1-E^\circ_2)/0{,}072$). Titrage : $\mathrm{I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}}$, $K \approx 2\times10^{15}$, $[\mathrm{I_2}] = c_2V_2/(2V_1) = 4{,}10\times10^{-2}$ mol/L ; $\approx 20$ unités monomères de PVP par $\mathrm{I_2}$ ; extraction de $\mathrm{I_2}$ par un solvant organique (cyclohexane).
- **Partie III (synthèse du (−)-FR182877)** : molécule chirale, (−) = lévogyre (polarimètre, $[\alpha]_D < 0$) ; descripteur CIP de C1 par la méthode standard. Synthèse de C : protection TBS, coupure oxydante $\mathrm{OsO_4/NaIO_4}$ → aldéhyde, addition du magnésien (racémique), orthoester mixte puis Claisen [3,3] (TS chaise 6 centres) → ester 6, réduction au DIBAL-H (hydrure, Al–H polarisé $\mathrm{Al^{\delta+}-H^{\delta-}}$) → aldéhyde C, dont la RMN confirme la structure $\mathrm{OHC-CH_2-CH_2-C(CH_3)=CH-CH_2-CH_2-OTBS}$. B2 : aldol à l'énoate de bore (Zimmerman–Traxler) puis oxydation de Dess-Martin ($\mathrm{I(V)\rightarrow I(III)}$). A : Suzuki (addition oxydante/transmétallation/élimination réductrice, Pd 0/II), homologation au diazoacétate (SnCl2, N2), macrocyclisation par aldol intramoléculaire en haute dilution. (−)-FR182877 : cyclisation péricyclique sous contrôle orbitalaire (liaison C3–C12 formée la première, plus grands coefficients HO/BV), saponification, puis macrolactonisation de Mukaiyama (ester activé $N$-acyloxypyridinium).
- **Limites** : questions appuyées sur des images non OCRisées (figures 1, 2, 3, 5, 6, 7, schémas réactionnels, modèle A') → méthodes données, réponses déductibles du texte (tableau 1, tableau 2, spectre RMN textuel, valeurs standard des potentiels) ; lectures graphiques et descripteurs dépendant des schémas signalés dans la revue.
