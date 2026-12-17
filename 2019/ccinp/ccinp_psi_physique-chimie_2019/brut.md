# CCINP PSI — Physique-chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière PSI, session 2019 (mardi 30 avril 2019, 8 h – 12 h, durée 4 h, **calculatrices interdites**). Sujet de 12 pages composé de **quatre parties indépendantes** et de **32 questions**, les données étant regroupées en page 12 ($K_s(\mathrm{PbSO_4}) = 1{,}6\times10^{-8}$, potentiels standard, $(RT\ln 10)/F = 0{,}06$ V/unité de pH, $\rho_0 = 1{,}2\ \mathrm{kg\cdot m^{-3}}$, H₂SO₄ diacide fort).

- **Partie I — Aspects aérodynamiques** (Q1–Q6) : traînée, vitesse maximale et consommation d'une automobile, appui d'un aileron arrière par bilan de quantité de mouvement sur un tube de courant ;
- **Partie II — Alimentation électrique** (Q7–Q16) : accumulateur au plomb — noyau de Pb, nombres d'oxydation, diagramme E-pH, couples de l'eau, stabilité du plomb en solution aqueuse, solubilité de PbSO₄ en milieu sulfurique, fonctionnement générateur, f.é.m. et pH, association d'éléments, masse de plomb ;
- **Partie III — Aspects liés à la sécurité routière** (Q17–Q20) : vitesse en début de freinage lors d'une sortie de route, dosage de l'éthanol sanguin par la méthode de Cordebard (nitrochromique puis iodométrie) ;
- **Partie IV — Aspects communications** (Q21–Q32) : modulation d'amplitude et démodulation synchrone, modulateur de fréquence d'Armstrong, propagation dans l'ionosphère, antenne quart d'onde.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (lignes de courant, aileron, courbes intensité-potentiel, photographie de la sortie de route, allure du signal modulé, schémas de montages, diagramme E-pH du plomb en page 12) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Partie I — Aspects aérodynamiques

### Q1
#### Solution
Sur la figure 1, l'écoulement est **laminaire** là où les lignes de courant restent régulières et attachées à la carrosserie (partie avant et flancs) ; il devient **turbulent** dans le sillage arrière, au niveau du décollement derrière la lunette arrière très inclinée (version break/hayon), où les lignes de courant se referment en tourbillons.

Le coefficient $C_x$ dépend de la **forme de la carrosserie** (profilage, inclinaison de la lunette arrière et du hayon), de l'**état de surface** (rugosité), du **nombre de Reynolds** (donc de la vitesse), de la **garde au sol** et des **appendices** (ailerons, rétroviseurs, passages de roue).

### Q2
#### Solution
À vitesse maximale, l'accélération est nulle : la puissance du moteur équilibre la puissance de la force de traînée (air au repos dans le référentiel terrestre, frottements de roulement négligés) :

$$P = F_x\,V_{\max} = \frac{1}{2}\rho_0 C_x S\,V_{\max}^3$$

$$\boxed{V_{\max} = \sqrt[3]{\frac{2P}{\rho_0 C_x S}}}$$

Application numérique :

$$V_{\max} = \sqrt[3]{\frac{2\times 62{,}5\times 10^{3}}{1{,}2\times 0{,}33\times 2{,}5}} = \sqrt[3]{1{,}263\times 10^{5}}$$

$$\boxed{V_{\max} \approx 50{,}2\ \mathrm{m\cdot s^{-1}} \approx 181\ \mathrm{km/h}}$$

### Q3
#### Solution
À vitesse stabilisée, la puissance utile du moteur vainc la traînée de l'air : $P_{\text{utile}} = F_x V = \frac{1}{2}\rho_0 C_x S V^3 \propto V^3$. Le débit volumique de carburant est proportionnel à cette puissance. La consommation pour 100 km vaut le débit de carburant divisé par la distance parcourue par unité de temps, c'est-à-dire par $V$ :

$$\frac{dV_{\text{carb}}/dt}{V} \propto \frac{V^3}{V} = V^2$$

$$\boxed{x = 2}$$

La consommation en L/100 km croît comme le carré de la vitesse.

### Q4
#### Solution
Écoulement stationnaire d'un fluide incompressible dans un tube de courant de section constante $S_e$ : la masse qui entre égale la masse qui sort, et le débit volumique se conserve :

$$\boxed{dm_1 = dm_2}$$

$$\rho_0 S_e v_1\,dt = \rho_0 S_e v_2\,dt$$

$$\boxed{v_1 = v_2}$$

### Q5
#### Solution
Bilan de quantité de mouvement sur le système fermé défini dans l'énoncé : entre $t$ et $t+dt$, la variation de quantité de mouvement du système vaut la quantité de mouvement de la tranche qui sort en CD ($dm\,\vec{v_2}$) moins celle de la tranche qui entre en AB ($dm\,\vec{v_1}$) :

$$d\vec{P} = dm\,\vec{v_2} - dm\,\vec{v_1}$$

avec $\dot{m} = dm/dt = \rho_0 S_e v_1$. Les forces de pression en AB et CD se compensent (jet dans l'atmosphère, pression uniforme). Le théorème de la résultante cinétique donne la force exercée sur le tube de courant (sur l'air qu'il contient) :

$$\vec{F}_{\text{sur tube}} = \frac{d\vec{P}}{dt} = \rho_0 S_e v_1\,(\vec{v_2} - \vec{v_1})$$

$$\boxed{\vec{F}_{\text{sur tube}} = \rho_0 S_e v_1^{2}\,(\vec{u_2} - \vec{u_1})}$$

### Q6
#### Solution
La force exercée par l'air sur le véhicule est l'opposée de celle exercée sur le tube de courant :

$$\vec{F}_{\text{air}\to\text{véhicule}} = \rho_0 S_e v_1^{2}\,(\vec{u_1} - \vec{u_2})$$

En prenant $\vec{z}$ vertical ascendant et $\vec{x}$ vers l'avant du véhicule, l'air arrive le long de l'arrière incliné vers le bas ($\vec{u_1} = -\cos\alpha\,\vec{x} - \sin\alpha\,\vec{z}$) et est dévié vers le haut par l'aileron ($\vec{u_2} = -\cos\beta\,\vec{x} + \sin\beta\,\vec{z}$). La composante perpendiculaire à la route vaut :

$$F_{\perp} = \vec{F}_{\text{air}\to\text{véhicule}}\cdot\vec{z} = -\rho_0 S_e v_1^{2}\,(\sin\alpha + \sin\beta)$$

$$\boxed{\lvert F_{\perp}\rvert = \rho_0 S_e v_1^{2}\,(\sin\alpha + \sin\beta)}$$

**Sens** : comme $\alpha, \beta \in [0, \pi/2]$, on a $\sin\alpha + \sin\beta \geq 0$, donc la composante perpendiculaire est dirigée **vers le bas** (vers la route) : l'air dévié vers le haut exerce sur l'aileron une réaction descendante, c'est un **appui aérodynamique**, d'autant plus grand que la déviation $\alpha + \beta$ est grande.

## Partie II — Alimentation électrique

### Q7
#### Solution
Pour $^{207}_{82}\mathrm{Pb}$ : $Z = 82$ protons et $A = 207$ nucléons, donc

$$\boxed{N = A - Z = 207 - 82 = 125\ \text{neutrons}}$$

L'atome neutre comporte de plus 82 électrons.

### Q8
#### Solution
Nombres d'oxydation de Pb (O : −II, H : +I) :

| Espèce | NO de Pb |
|---|---|
| $\mathrm{Pb^{2+}(aq)}$ | +II |
| $\mathrm{PbO_2(s)}$ | +IV |
| $\mathrm{PbO(s)}$ | +II |
| $\mathrm{HPbO_2^-(aq)}$ | +II |
| $\mathrm{Pb(s)}$ | 0 |
| $\mathrm{Pb_3O_4(s)}$ | $+8/3$ (moyenne) |

**Reproduction du diagramme E-pH** : on classe les espèces par NO décroissant de haut en bas ; les frontières entre espèces de même NO sont **verticales** (équilibres acido-basiques), celles des couples redox sont **obliques** (pente $-0{,}06\,\nu_{\mathrm{H^+}}/n$ V par unité de pH). Qualitativement : $\mathrm{PbO_2}$ domine en haut (NO +IV), $\mathrm{Pb}$ en bas (NO 0), $\mathrm{Pb^{2+}}$ en milieu acide, $\mathrm{HPbO_2^-}$ en milieu basique, $\mathrm{PbO}$ et $\mathrm{Pb_3O_4}$ solides intermédiaires. Le tracé fourni en page 12 étant une image non OCRisée, l'association exacte espèce/domaine se lit directement sur cette figure.

Pour $\mathrm{Pb_3O_4}$ : $3\,n_{\mathrm{Pb}} + 4\times(-2) = 0$ donne un NO moyen $n_{\mathrm{Pb}} = +8/3$, **non entier** : ce n'est pas compatible avec la quantification de la charge (chaque atome de plomb doit porter un NO entier). Explication : $\mathrm{Pb_3O_4}$ (minium) est un composé à **valence mixte**, $2\,\mathrm{PbO}\cdot\mathrm{PbO_2}$, contenant deux Pb(II) et un Pb(IV) ($2\times 2 + 4 = 8$).

### Q9
#### Solution
Les deux couples de l'eau :

$$\mathrm{O_2(g) + 4H^+ + 4e^- = 2H_2O(l)}$$

$$\mathrm{2H^+(aq) + 2e^- = H_2(g)}$$

Avec $p(\mathrm{O_2}) = p(\mathrm{H_2}) = P^\circ = 1$ bar et $(RT\ln 10)/F = 0{,}06$ V/unité de pH, les droites du diagramme E-pH de l'eau sont :

$$\boxed{E(\mathrm{O_2/H_2O}) = 1{,}23 - 0{,}06\,\mathrm{pH}\quad(\text{V})}$$

$$\boxed{E(\mathrm{H^+/H_2}) = -0{,}06\,\mathrm{pH}\quad(\text{V})}$$

### Q10
#### Solution
En superposant les deux diagrammes, le domaine de stabilité de l'eau est la bande comprise entre les deux droites. Le plomb métal se trouve **hors** de ce domaine, au-dessous de la droite $\mathrm{H^+/H_2}$ : il est **instable en solution aqueuse acide comme en solution aqueuse basique**.

- En solution acide, $\mathrm{H^+}$ oxyde le plomb :

$$\mathrm{Pb(s) + 2H^+(aq) \rightarrow Pb^{2+}(aq) + H_2(g)}$$

- En solution basique, c'est l'eau qui oxyde le plomb en ion plumbite :

$$\mathrm{Pb(s) + OH^-(aq) + H_2O(l) \rightarrow HPbO_2^-(aq) + H_2(g)}$$

(Les domaines exacts se lisent sur le diagramme E-pH du plomb fourni en page 12, image non OCRisée.)

### Q11
#### Solution
H₂SO₄ est un diacide fort, totalement ionisé deux fois : une solution à $0{,}5\ \mathrm{mol\cdot L^{-1}}$ contient $[\mathrm{SO_4^{2-}}] = 0{,}5\ \mathrm{mol\cdot L^{-1}}$ (et $[\mathrm{H^+}] = 1{,}0\ \mathrm{mol\cdot L^{-1}})$. Équilibre de dissolution :

$$\mathrm{PbSO_4(s) \rightleftharpoons Pb^{2+}(aq) + SO_4^{2-}(aq)}$$

$$K_s = [\mathrm{Pb^{2+}}][\mathrm{SO_4^{2-}}] = 1{,}6\times 10^{-8}$$

**Approximation** : le sulfate apporté par la dissolution de PbSO₄ est négligeable devant $0{,}5\ \mathrm{mol\cdot L^{-1}}$, donc $[\mathrm{SO_4^{2-}}] \approx 0{,}5\ \mathrm{mol\cdot L^{-1}}$. La solubilité $s = [\mathrm{Pb^{2+}}]$ vaut :

$$s = \frac{K_s}{[\mathrm{SO_4^{2-}}]} = \frac{1{,}6\times 10^{-8}}{0{,}5}$$

$$\boxed{s = 3{,}2\times 10^{-8}\ \mathrm{mol\cdot L^{-1}}}$$

**Conclusion** : la solubilité du sulfate de plomb est extrêmement faible en milieu sulfurique ; PbSO₄ précipite (phénomène de **sulfatation** des plaques de l'accumulateur au plomb).

### Q12
#### Solution
En fonctionnement **générateur** (décharge, $I > 0$), l'oxydation a lieu à l'**anode** (électrode −, Pb) et la réduction à la **cathode** (électrode +, PbO₂) :

Anode (−) :

$$\mathrm{Pb(s) + SO_4^{2-}(aq) \rightarrow PbSO_4(s) + 2e^-}$$

Cathode (+) :

$$\mathrm{PbO_2(s) + 4H^+(aq) + SO_4^{2-}(aq) + 2e^- \rightarrow PbSO_4(s) + 2H_2O(l)}$$

Réaction globale de décharge :

$$\boxed{\mathrm{Pb(s) + PbO_2(s) + 4H^+(aq) + 2SO_4^{2-}(aq) \rightarrow 2PbSO_4(s) + 2H_2O(l)}}$$

soit $\mathrm{Pb + PbO_2 + 2H_2SO_4 \rightarrow 2PbSO_4 + 2H_2O}$.

### Q13
#### Solution
La f.é.m. de l'élément vaut $E = E_+ - E_-$. À la cathode, le couple $\mathrm{PbO_2/PbSO_4}$ fait intervenir $4\,\mathrm{H^+}$ pour $2e^-$ ; par Nernst :

$$E_+ = E^\circ_+ + \frac{0{,}06}{2}\log\big([\mathrm{H^+}]^4[\mathrm{SO_4^{2-}}]\big) = E^\circ_+ - 0{,}12\,\mathrm{pH} + 0{,}03\log[\mathrm{SO_4^{2-}}]$$

Le couple $\mathrm{PbSO_4/Pb}$ à l'anode ne fait pas intervenir $\mathrm{H^+}$. Finalement :

$$\boxed{E = E^\circ - 0{,}12\,\mathrm{pH} + 0{,}06\log[\mathrm{SO_4^{2-}}]}$$

**Oui**, la f.é.m. dépend du pH : elle diminue de $0{,}12$ V par unité de pH. Il est donc préférable d'utiliser de l'**acide sulfurique concentré** (pH très faible, $[\mathrm{H^+}]$ élevée) pour disposer d'une f.é.m. plus grande.

### Q14
#### Solution
- **Mise en série** : les tensions (f.é.m.) s'ajoutent ; la capacité $Q$ est inchangée (le même courant traverse tous les éléments).
- **Mise en parallèle** : la capacité $Q$ s'ajoute ; la tension est inchangée (celle d'un élément).

### Q15
#### Solution
D'après la figure 5, les potentiels d'électrode d'un élément en décharge sont $E(\mathrm{Pb}) = -0{,}33$ V et $E(\mathrm{PbO_2}) = +1{,}68$ V, donc la f.é.m. d'un élément vaut :

$$U_{0,\text{él}} = 1{,}68 - (-0{,}33) = 2{,}01\ \text{V}$$

Il faut $n$ éléments en série tels que $n\times 2{,}01 > 12$, soit $n > 5{,}97$ :

$$\boxed{n = 6\ \text{éléments en série}\quad(U_0 = 6\times 2{,}01 = 12{,}06\ \text{V} > 12\ \text{V})}$$

### Q16
#### Solution
À l'anode, chaque atome de plomb cède 2 électrons : la capacité $Q$ (en coulombs) échangée vaut $Q = 2F\,n(\mathrm{Pb})$. La masse de plomb pur solide (électrode négative) contenue dans la batterie est donc :

$$\boxed{m(\mathrm{Pb}) = M(\mathrm{Pb})\,\frac{Q}{2F}}$$

Application numérique pour $Q = 50\ \mathrm{A\cdot h} = 1{,}8\times 10^{5}$ C, avec $M(\mathrm{Pb}) = 207{,}2\ \mathrm{g\cdot mol^{-1}}$ et $F = 96485\ \mathrm{C\cdot mol^{-1}}$ :

$$m(\mathrm{Pb}) = \frac{207{,}2\times 1{,}8\times 10^{5}}{2\times 96485}\ \text{g}$$

$$\boxed{m(\mathrm{Pb}) \approx 193\ \text{g}\quad(\approx 0{,}19\ \text{kg pour } 50\ \mathrm{A\cdot h})}$$

## Partie III — Aspects liés à la sécurité routière

### Q17
#### Solution
**Méthode** : sur la photographie de la sortie de route (figure 6), on mesure la longueur $L$ des traces de freinage en prenant pour échelle le marquage au sol de la figure 7 (segments de 3 m, voie de 3,5 m). Pendant le freinage roues bloquées, la réaction du sol est décrite par la loi de Coulomb en glissement : $T = fN$ avec $f = 0{,}8$. Le théorème de l'énergie cinétique entre le début du freinage (vitesse $v$) et l'arrêt donne :

$$0 - \frac{1}{2}mv^{2} = -f\,m g L$$

$$\boxed{v = \sqrt{2fgL} = \sqrt{2\times 0{,}8\times 9{,}81\times L} \approx 3{,}96\,\sqrt{L}\quad(\mathrm{m\cdot s^{-1}})}$$

**Application numérique** (valeur de $L$ mesurée sur la figure 6, introduite par le candidat ; la photographie étant une image non OCRisée, seule la formule littérale est certaine) : pour $L = 30$ m,

$$v = \sqrt{15{,}7\times 30} \approx 21{,}7\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 78\ \mathrm{km/h}}$$

### Q18
#### Solution
- Éthanol sur le dichromate de potassium (milieu acide) :

$$\boxed{3\,\mathrm{CH_3CH_2OH} + 2\,\mathrm{Cr_2O_7^{2-}} + 16\,\mathrm{H^+} \rightarrow 3\,\mathrm{CH_3COOH} + 4\,\mathrm{Cr^{3+}} + 11\,\mathrm{H_2O}}$$

- Iodure de potassium sur le dichromate de potassium :

$$\boxed{\mathrm{Cr_2O_7^{2-}} + 6\,\mathrm{I^-} + 14\,\mathrm{H^+} \rightarrow 2\,\mathrm{Cr^{3+}} + 3\,\mathrm{I_2} + 7\,\mathrm{H_2O}}$$

- Diode sur le thiosulfate de sodium :

$$\boxed{\mathrm{I_2} + 2\,\mathrm{S_2O_3^{2-}} \rightarrow 2\,\mathrm{I^-} + \mathrm{S_4O_6^{2-}}}$$

### Q19
#### Solution
Le diiode $\mathrm{I_2}$ donne en solution aqueuse une coloration **brune** (jaune-brun). À l'équivalence du dosage par le thiosulfate, cette coloration **disparaît** ; on peut la rendre plus nette avec de l'empois d'amidon (coloration bleue en présence de diiode, qui disparaît à l'équivalence).

### Q20
#### Solution
Doser l'excès de dichromate par iodométrie : $1\ \mathrm{mol}$ de $\mathrm{Cr_2O_7^{2-}}$ produit $3\ \mathrm{mol}$ de $\mathrm{I_2}$, titrées par $6\ \mathrm{mol}$ de $\mathrm{S_2O_3^{2-}}$. Ainsi :

$$n(\mathrm{Cr_2O_7^{2-}}) = \frac{C_6 V_{\text{éq}}}{6}$$

L'essai à blanc (eau distillée à la place du distillat, $V_{\text{éq}7}$) donne le dichromate initialement introduit ; l'essai avec le distillat ($V_{\text{éq}6}$) donne le dichromate en excès. Le dichromate consommé par l'éthanol vaut :

$$n_{\text{consommé}} = \frac{C_6\,(V_{\text{éq}7} - V_{\text{éq}6})}{6}$$

La stœchiométrie de la première réaction (3 éthanol pour 2 dichromate) donne, dans le volume $V_4$ de distillat :

$$n(\text{éthanol dans } V_4) = \frac{3}{2}\,n_{\text{consommé}} = \frac{C_6\,(V_{\text{éq}7} - V_{\text{éq}6})}{4}$$

Le distillat de volume $V_2$ contient la totalité de l'alcool du prélèvement de sang $V_0$, d'où :

$$\boxed{C_0 = \frac{C_6\,(V_{\text{éq}7} - V_{\text{éq}6})\,V_2}{4\,V_4\,V_0}\quad(\mathrm{mol\cdot L^{-1}})}$$

## Partie IV — Aspects communications

### Q21
#### Solution
Sur la figure 8, l'enveloppe du signal modulé varie entre $U_{\max} = U(1+m)$ et $U_{\min} = U(1-m)$, donc :

$$\boxed{m = \frac{U_{\max} - U_{\min}}{U_{\max} + U_{\min}}}$$

$f_0 = \omega_0/2\pi$ est la fréquence de l'enveloppe (période $T_0$ du signal informatif) et $f_p = \omega_p/2\pi$ la fréquence de la porteuse (période $T_p$ comptée sur la figure 8). Les valeurs numériques se lisent graphiquement sur la figure 8 (image non OCRisée dans l'extraction texte : méthode de lecture donnée, limite signalée dans la revue).

### Q22
#### Solution
$s_m(t) = k\,u(t)\,e_p(t)$ : deux tensions en entrée, une tension en sortie, donc

$$\boxed{[k] = \mathrm{V^{-1}}}$$

Le multiplieur utilisé en TP (AD633) délivre $W = XY/10$, soit :

$$\boxed{k = 0{,}1\ \mathrm{V^{-1}}}$$

### Q23
#### Solution
$$s_m(t) = k\,u(t)\,e_p(t) = kUE_p\,(1 + m\cos\omega_0 t)\cos^2\omega_p t$$

avec $\cos^2\omega_p t = \frac{1 + \cos 2\omega_p t}{2}$ et $\cos a\cos b = \frac{1}{2}[\cos(a-b) + \cos(a+b)]$ :

$$s_m(t) = \frac{kUE_p}{2}\Big[1 + \cos 2\omega_p t + m\cos\omega_0 t + \frac{m}{2}\cos(2\omega_p + \omega_0)t + \frac{m}{2}\cos(2\omega_p - \omega_0)t\Big]$$

**Spectre** (pour $0 < m < 1$) : cinq raies :

| Composante | Amplitude |
|---|---|
| $0$ (composante continue) | $kUE_p/2$ |
| $\omega_0$ | $kUE_p\,m/2$ |
| $2\omega_p$ | $kUE_p/2$ |
| $2\omega_p \pm \omega_0$ | $kUE_p\,m/4$ |

### Q24
#### Solution
Après le multiplieur, le signal informatif occupe les basses fréquences (composantes à $0$ et $\omega_0$). Il faut donc :

1. **filtrer passe-bas** (fréquence de coupure entre $\omega_0$ et $2\omega_p - \omega_0$) pour éliminer les raies à $2\omega_p$ et $2\omega_p \pm \omega_0$ ;
2. **supprimer la composante continue** (filtre passe-haut ou soustraction) ;
3. **amplifier** (gain $2/(kUE_p m)$) pour retrouver le signal informatif $\sin_f(t) = \cos\omega_0 t$.

### Q25
#### Solution
C'est le **câblage en contre-réaction négative** qui rend le montage potentiellement stable : la sortie est ramenée sur l'entrée **inverseuse** (−) (par $R_2$), de sorte que l'ALI puisse fonctionner en régime linéaire.

### Q26
#### Solution
ALI idéal en régime linéaire : $V_+ = V_-$. Diviseur de tension en $+$ :

$$V_+ = \frac{R_4}{R_3 + R_4}\,V_d$$

Nœud en $-$ :

$$V_- = \frac{R_2 V_m + R_1 V_s}{R_1 + R_2}$$

D'où :

$$V_s = \left(1 + \frac{R_2}{R_1}\right)\frac{R_4}{R_3 + R_4}\,V_d - \frac{R_2}{R_1}\,V_m$$

Pour obtenir $V_s = V_d - V_m$, il faut $R_2/R_1 = 1$ et $2R_4/(R_3+R_4) = 1$, soit la condition simple :

$$\boxed{R_1 = R_2\ \text{et}\ R_3 = R_4}$$

(plus généralement $R_2/R_1 = R_4/R_3$, avec alors $V_s = \frac{R_2}{R_1}(V_d - V_m)$).

### Q27
#### Solution
Montage intégrateur : ALI dont l'entrée $+$ est à la masse, résistance $R$ entre $V_1$ et l'entrée $-$, condensateur $C$ entre l'entrée $-$ et la sortie :

```
         R            C
V1 ──/\/\/──●────────┤├────┬────→ Vint
            │                 │
            └─────────────────┘
            │   ALI
           −┤>
           +┤>── masse
```

$$\boxed{v_{\text{int}}(t) = -\frac{1}{RC}\int_0^{t} v_1(\tau)\,d\tau}$$

(avec $v_{\text{int}}(0) = 0$).

### Q28
#### Solution
Avec $v_1(t) = V_{1m}\cos\omega_1 t$ :

$$v_{\text{int}}(t) = -\frac{V_{1m}}{RC\,\omega_1}\sin\omega_1 t$$

Le multiplieur délivre :

$$v_m(t) = k\,v_{\text{int}}\,v_2 = -\varepsilon\,V_{2m}\sin\omega_1 t\cos\omega_2 t$$

avec $\varepsilon = \dfrac{kV_{1m}}{RC\,\omega_1}$. Le déphaseur (retard de phase $\pi/2$) donne $v_d = V_{2m}\sin\omega_2 t$, et le soustracteur $v_s = v_d - v_m$ :

$$v_s = V_{2m}\big[\sin\omega_2 t + \varepsilon\sin\omega_1 t\cos\omega_2 t\big]$$

En écrivant $A\sin(\omega_2 t + \varphi) = A\sin\omega_2 t\cos\varphi + A\cos\omega_2 t\sin\varphi$ et en identifiant ($A\cos\varphi = V_{2m}$, $A\sin\varphi = V_{2m}\varepsilon\sin\omega_1 t$) :

$$\boxed{v_s(t) = V_{2m}\sqrt{1 + \varepsilon^{2}\sin^{2}\omega_1 t}\ \sin\big(\omega_2 t + \varphi(t)\big)}$$

$$\boxed{\varepsilon = \frac{kV_{1m}}{RC\,\omega_1}}$$

$$\boxed{\tan\varphi(t) = \varepsilon\sin\omega_1 t = \frac{kV_{1m}}{RC\,\omega_1}\sin\omega_1 t}$$

### Q29
#### Solution
Lorsque $\varepsilon$ et $\varphi(t)$ sont petits devant 1, $\sqrt{1+\varepsilon^2\sin^2\omega_1 t} \approx 1$ et $\varphi \approx \tan\varphi = \varepsilon\sin\omega_1 t$ :

$$v_s(t) \approx V_{2m}\sin\big(\omega_2 t + \varepsilon\sin\omega_1 t\big) = V_{2m}\sin\big(\omega_2 t + m\sin\omega_1 t\big)$$

Par identification :

$$\boxed{m = \varepsilon = \frac{kV_{1m}}{RC\,\omega_1}}$$

### Q30
#### Solution
La phase instantanée est $\psi(t) = \omega_2 t + m\sin\omega_1 t$, donc :

$$\Omega(t) = \frac{d\psi}{dt} = \omega_2 + m\omega_1\cos\omega_1 t$$

Or $m\omega_1 = \dfrac{kV_{1m}}{RC}$ et $V_1(t) = V_{1m}\cos\omega_1 t$, d'où :

$$\boxed{\Omega(t) = \omega_2 + \frac{k}{RC}\,V_1(t)}$$

**Justification** : la pulsation instantanée est la pulsation de la porteuse décalée d'un terme **proportionnel au signal informatif** $V_1(t)$ — c'est la définition d'une modulation de fréquence.

### Q31
#### Solution
La relation de dispersion $k^2 = (\omega^2 - \omega_{\text{plasma}}^2)/c^2$ n'admet de solution réelle ($k$ réel) que si $\omega > \omega_{\text{plasma}}$, c'est-à-dire $f > f_{\text{plasma}} \approx 10$ MHz. Avec $f_{\text{plasma}} \sim 10$ MHz :

- $f_1 = 162$ kHz $< 10$ MHz : onde réfléchie par l'ionosphère → **radio MA (AM, grandes ondes)** ;

$$\boxed{f_1 = 162\ \mathrm{kHz} \ \to\ \text{radio MA}}$$

- $f_3 = 1227$ MHz $\gg 10$ MHz : onde transmise à travers l'ionosphère → **communications par satellite** (bande GPS, fréquence L2 = 1227,6 MHz) ;

$$\boxed{f_3 = 1227\ \mathrm{MHz} \ \to\ \text{communications par satellite}}$$

### Q32
#### Solution
Antenne quart d'onde : $L = \lambda/4 = c/(4f)$. À $f = 100$ MHz, $\lambda = c/f = 3$ m, donc :

$$L = \frac{3\times 10^{8}}{4\times 100\times 10^{6}} = 0{,}75\ \text{m}$$

$$\boxed{L \approx 75\ \text{cm}\quad(\text{ordre de grandeur } \sim 1\ \text{m})}$$

Pour le GPS ($f \approx 1{,}2$ – $1{,}6$ GHz), $\lambda \approx 19$ – $25$ cm, soit une antenne quart d'onde de **quelques centimètres** ($\approx 5$ cm) : l'antenne d'un récepteur GPS est une petite pastille bien plus courte que l'antenne radio FM de la voiture, ce que l'on constate sur les équipements — cohérent avec une fréquence satellite très supérieure à 100 MHz.

## Bilan

- **Partie I (aérodynamique)** : à vitesse maximale $P = \frac{1}{2}\rho_0 C_x S V^3$ d'où $V_{\max} \approx 50\ \mathrm{m/s} \approx 181\ \mathrm{km/h}$ ; consommation en L/100 km $\propto V^2$ ; sur un tube de courant de section constante, $v_1 = v_2$ et la force sur le tube vaut $\rho_0 S_e v_1^2(\vec{u_2}-\vec{u_1})$ ; l'aileron crée un appui $\rho_0 S_e v_1^2(\sin\alpha+\sin\beta)$ dirigé vers le bas.
- **Partie II (accumulateur au plomb)** : $^{207}_{82}$Pb = 82 protons, 125 neutrons ; NO de Pb : 0, +II, +IV (Pb₃O₄ à valence mixte 2 Pb(II) + 1 Pb(IV)) ; droites de l'eau $E = 1{,}23 - 0{,}06\,\mathrm{pH}$ et $E = -0{,}06\,\mathrm{pH}$ ; Pb instable en milieu acide et basique ; $s(\mathrm{PbSO_4})$ dans H₂SO₄ 0,5 mol/L $= 3{,}2\times10^{-8}\ \mathrm{mol\cdot L^{-1}}$ ; décharge : $\mathrm{Pb + PbO_2 + 2H_2SO_4 \to 2PbSO_4 + 2H_2O}$, f.é.m. dépendant du pH ($-0{,}12$ V/pH) ; 6 éléments en série (2,01 V chacun) ; masse de plomb $m = M Q/(2F) \approx 193$ g pour 50 A·h.
- **Partie III (sécurité routière)** : freinage en glissement $v = \sqrt{2fgL}$ ($f = 0{,}8$) ; dosage de Cordebard : $C_0 = C_6(V_{\text{éq}7}-V_{\text{éq}6})V_2/(4V_4V_0)$, avec les réactions éthanol/dichromate, iodure/dichromate et diiode/thiosulfate.
- **Partie IV (communications)** : $m = (U_{\max}-U_{\min})/(U_{\max}+U_{\min})$ ; $k = 0{,}1\ \mathrm{V^{-1}}$ ; spectre du signal multiplié : raies en $0$, $\omega_0$, $2\omega_p$, $2\omega_p\pm\omega_0$ ; démodulation = filtrage passe-bas + suppression de la continue ; soustracteur stable en contre-réaction négative, $V_s = V_d - V_m$ si $R_1=R_2$ et $R_3=R_4$ ; modulateur d'Armstrong : $\varepsilon = m = kV_{1m}/(RC\omega_1)$, $\Omega(t) = \omega_2 + (k/RC)V_1(t)$ ; ionosphère : $f > f_{\text{plasma}}$ transmise (satellite, 1227 MHz), $f < f_{\text{plasma}}$ réfléchie (AM, 162 kHz) ; antenne quart d'onde $\lambda/4 = 75$ cm à 100 MHz, quelques cm au GPS.
- **Limites** : questions appuyées sur des images non OCRisées (figures 1, 5, 6, 8, diagramme E-pH p. 12) traitées par la méthode et les seules valeurs présentes dans le texte (−0,33 V, +1,68 V) ; voir la revue pour le détail.
