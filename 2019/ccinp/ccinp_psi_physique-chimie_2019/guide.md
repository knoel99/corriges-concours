# CCINP PSI — Physique-chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière PSI, session 2019 (mardi 30 avril 2019, 8 h – 12 h, durée **4 h**, **calculatrices interdites**). Sujet de 12 pages, **quatre parties indépendantes**, **32 questions**, données regroupées en page 12 ($K_s(\mathrm{PbSO_4}) = 1{,}6\times10^{-8}$ ; $E^\circ(\mathrm{H^+/H_2}) = 0{,}00$ V, $E^\circ(\mathrm{CH_3COOH/CH_3CH_2OH}) = 0{,}03$ V, $E^\circ(\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}) = 0{,}09$ V, $E^\circ(\mathrm{I_2/I^-}) = 0{,}62$ V, $E^\circ(\mathrm{O_2/H_2O}) = 1{,}23$ V, $E^\circ(\mathrm{Cr_2O_7^{2-}/Cr^{3+}}) = 1{,}33$ V ; $(RT\ln 10)/F = 0{,}06$ V/unité de pH ; $\rho_0 = 1{,}2\ \mathrm{kg\cdot m^{-3}}$ ; H₂SO₄ diacide fort).

**Découpage et notions mobilisées** :

- **Partie I — Aérodynamique (Q1–Q6)** : force de traînée, bilan de puissance à vitesse maximale, bilan de quantité de mouvement sur un tube de courant (fluide parfait, stationnaire, incompressible), appui d'aileron ;
- **Partie II — Accumulateur au plomb (Q7–Q16)** : structure du noyau, nombres d'oxydation, diagramme E-pH (droites de Nernst), solubilité et produit de solubilité, électrochimie en fonctionnement générateur, Nernst et dépendance en pH, association série/parallèle d'éléments ;
- **Partie III — Sécurité routière (Q17–Q20)** : théorème de l'énergie cinétique appliqué au freinage avec frottement de Coulomb, dosage en retour (méthode de Cordebard : oxydation nitrochromique puis iodométrie) ;
- **Partie IV — Communications (Q21–Q32)** : modulation d'amplitude et démodulation synchrone (multiplieur + filtrage), modulateur de fréquence d'Armstrong (ALI : soustracteur, intégrateur, multiplieur, déphaseur), propagation dans un plasma (relation de dispersion), antenne quart d'onde.

**Difficulté et gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question en moyenne. Les questions rapides et sûres : Q2, Q3, Q7, Q11, Q14, Q15, Q19, Q22, Q26, Q31, Q32. Les questions plus longues : Q5–Q6 (bilan vectoriel), Q8 (diagramme), Q17 (démarche autonome), Q20 (stœchiométrie en retour), Q23, Q28–Q30 (calculs trigonométriques). Ne pas rester bloqué sur une lecture graphique.

**Limite de la source** : extraction texte sans OCR ; les figures (lignes de courant, aileron, courbes intensité-potentiel, photo de la sortie de route, allure du signal modulé, schémas, diagramme E-pH du plomb en page 12) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, la limite étant signalée.

## Partie I — Aspects aérodynamiques

Cette partie enchaîne des questions de cours sur la traînée (Q1–Q3) et un bilan de quantité de mouvement sur un tube de courant (Q4–Q6) qui quantifie l'appui d'un aileron. **Rappels de cours** : la force de traînée vaut $F_x = \frac{1}{2}\rho_0 C_x S V^2$ ; à vitesse stabilisée (accélération nulle), la puissance motrice égale la puissance des forces résistantes, $P = F_x V$ ; pour un écoulement stationnaire de fluide incompressible, le débit massique $\dot{m} = \rho_0 S v$ se conserve le long d'un tube de courant ; le théorème de la résultante cinétique sur un système fermé s'écrit $d\vec{P}/dt = \sum\vec{F}_{\text{ext}}$.

### Q1
> [!INDICATION]
> Sur les lignes de courant de la figure 1, distinguer la zone où l'écoulement reste régulier et attaché à la carrosserie (laminaire) de la zone de sillage où il se referme en tourbillons (turbulent). Sur la berline et sur le break, le décollement se situe à des endroits différents.

> [!INDICATION]
> Pour $C_x$ : lister tout ce qui modifie la forme frontale, l'état de surface et le sillage (profilage, inclinaison des vitres, rugosité, vitesse via le nombre de Reynolds, garde au sol, appendices).

#### Solution
L'écoulement est **laminaire** là où les lignes de courant restent régulières et attachées à la carrosserie (partie avant, flancs) ; il devient **turbulent** dans le sillage arrière, au niveau du décollement derrière la lunette arrière très inclinée (break/hayon), où les lignes se referment en tourbillons.

$C_x$ dépend de la **forme** (profilage, inclinaison de la lunette et du hayon), de l'**état de surface** (rugosité), du **nombre de Reynolds** (donc de $V$), de la **garde au sol** et des **appendices** (ailerons, rétroviseurs, passages de roue).

### Q2
> [!INDICATION]
> À vitesse maximale, l'accélération est nulle : écrire le bilan de puissance. Avec l'air au repos et les frottements de roulement négligés, seule la traînée travaille.

#### Solution
$$P = F_x\,V_{\max} = \frac{1}{2}\rho_0 C_x S\,V_{\max}^3$$

$$\boxed{V_{\max} = \sqrt[3]{\frac{2P}{\rho_0 C_x S}}}$$

$$V_{\max} = \sqrt[3]{\frac{2\times 62{,}5\times 10^{3}}{1{,}2\times 0{,}33\times 2{,}5}} = \sqrt[3]{1{,}263\times 10^{5}}$$

$$\boxed{V_{\max} \approx 50{,}2\ \mathrm{m\cdot s^{-1}} \approx 181\ \mathrm{km/h}}$$

> [!METHODE]
> Vitesse maximale d'un véhicule : $P = F_{\text{résistante}} V$, avec $F_{\text{résistante}} = \frac{1}{2}\rho C_x S V^2$ quand la traînée domine → $V_{\max} \propto P^{1/3}$.

### Q3
> [!INDICATION]
> La consommation en L/100 km est le débit de carburant (volume par unité de temps) divisé par la distance parcourue par unité de temps, c'est-à-dire par $V$. Or le débit de carburant est proportionnel à la puissance utile, donc à la traînée fois $V$ (Q2).

#### Solution
$P_{\text{utile}} = F_x V \propto V^3$, donc $\dfrac{dV_{\text{carb}}/dt}{V} \propto \dfrac{V^3}{V} = V^2$ :

$$\boxed{x = 2}$$

La consommation en L/100 km croît comme le carré de la vitesse.

> [!PIEGE]
> Ne pas confondre consommation par unité de temps ($\propto V^3$) et consommation par unité de distance ($\propto V^2$) : la question porte sur des litres pour 100 km.

### Q4
> [!INDICATION]
> Régime stationnaire et fluide incompressible : écrire la conservation de la masse (débit massique) sur le tube de courant de section constante $S_e$.

#### Solution
$$\boxed{dm_1 = dm_2}$$

$$\rho_0 S_e v_1\,dt = \rho_0 S_e v_2\,dt$$

$$\boxed{v_1 = v_2}$$

### Q5
> [!INDICATION]
> Système fermé entre $t$ et $t+dt$ : sa variation de quantité de mouvement vaut la qdm de la tranche qui sort en CD moins celle de la tranche qui entre en AB. Appliquer le théorème de la résultante cinétique ; les forces de pression en AB et CD se compensent (pression atmosphérique uniforme).

> [!INDICATION]
> Exprimer $dm/dt$ avec $\rho_0$, $S_e$ et $v_1$, et utiliser $v_1 = v_2$ (Q4).

#### Solution
$$d\vec{P} = dm\,\vec{v_2} - dm\,\vec{v_1}$$

$$\vec{F}_{\text{sur tube}} = \frac{d\vec{P}}{dt} = \rho_0 S_e v_1\,(\vec{v_2} - \vec{v_1})$$

$$\boxed{\vec{F}_{\text{sur tube}} = \rho_0 S_e v_1^{2}\,(\vec{u_2} - \vec{u_1})}$$

> [!METHODE]
> Bilan de quantité de mouvement sur un tube de courant : $\vec{F} = \dot{m}(\vec{v}_{\text{sortie}} - \vec{v}_{\text{entrée}}$, avec $\dot{m} = \rho S v$. C'est l'analogue du bilan de masse pour la quantité de mouvement.

### Q6
> [!INDICATION]
> La force air → véhicule est l'opposée de celle sur le tube. Exprimer $\vec{u_1}$ et $\vec{u_2}$ dans la base $(\vec{x}, \vec{z})$ avec les angles $\alpha$ et $\beta$ — attention aux signes : l'arrière du véhicule descend, l'aileron relève l'air.

> [!INDICATION]
> Projeter sur la verticale $\vec{z}$ et discuter le signe de $\sin\alpha + \sin\beta$ pour $\alpha, \beta \in [0, \pi/2]$.

#### Solution
$$\vec{F}_{\text{air}\to\text{véhicule}} = \rho_0 S_e v_1^{2}\,(\vec{u_1} - \vec{u_2})$$

Avec $\vec{u_1} = -\cos\alpha\,\vec{x} - \sin\alpha\,\vec{z}$ et $\vec{u_2} = -\cos\beta\,\vec{x} + \sin\beta\,\vec{z}$ :

$$F_{\perp} = \vec{F}_{\text{air}\to\text{véhicule}}\cdot\vec{z} = -\rho_0 S_e v_1^{2}\,(\sin\alpha + \sin\beta)$$

$$\boxed{\lvert F_{\perp}\rvert = \rho_0 S_e v_1^{2}\,(\sin\alpha + \sin\beta)}$$

**Sens** : $\sin\alpha + \sin\beta \geq 0$, donc la composante perpendiculaire est dirigée **vers le bas** : l'air dévié vers le haut exerce une réaction descendante sur l'aileron — c'est un **appui**, d'autant plus grand que $\alpha + \beta$ est grand.

> [!PIEGE]
> Le signe de la composante verticale : c'est l'air qui monte (dévié par l'aileron), donc par réaction le véhicule est poussé vers le bas. Une composante « vers le haut » serait un décollement (effet inverse).

#### Compléments de cours — Partie I (traînée et tube de courant)

**Force de traînée.** Pour un obstacle de section de référence $S$ et de coefficient $C_x$ dans un écoulement de masse volumique $\rho_0$ à la vitesse relative $V$ : $F_x = \frac{1}{2}\rho_0 C_x S V^2$. $C_x$ est d'autant plus faible que la carrosserie est profilée et que le sillage est réduit.

**Bilan de puissance.** En régime permanent (vitesse constante), la puissance fournie par le moteur égale la puissance des forces résistantes : $P = F_x V$ (traînée seule) — d'où $V_{\max} = (2P/(\rho_0 C_x S))^{1/3}$ (Q2) et une consommation au kilomètre $\propto P/V \propto V^2$ (Q3).

**Tube de courant et bilans.** Pour un écoulement stationnaire de fluide incompressible, le débit massique $\dot m = \rho_0 S v$ est le même à travers toute section du tube (Q4 : $v_1 = v_2$ si $S_e$ constant). Le théorème de la résultante cinétique appliqué au système fermé entre deux sections donne la force exercée sur le fluide : $\vec{F} = \dot m(\vec{v}_2 - \vec{v}_1)$ (Q5) ; la réaction sur l'obstacle est opposée (Q6).

## Partie II — Alimentation électrique

Cette partie étudie l'accumulateur au plomb : structure de l'atome (Q7), diagramme E-pH (Q8–Q10), solubilité de PbSO₄ (Q11), fonctionnement en générateur (Q12–Q13) et dimensionnement de la batterie (Q14–Q16). **Rappels de cours** : NO = somme des charges partielles ; règle de Nernst à 298 K : $E = E^\circ + \frac{0{,}06}{n}\log\frac{[\text{oxydant}]}{[\text{réducteur}]}$ (forme simplifiée), soit une droite $E = E^\circ - 0{,}06\,\mathrm{pH}$ par couple $\mathrm{H^+/H_2}$ ; un diagramme E-pH se lit en plaçant les espèces par NO décroissant de haut en bas ; $K_s = $ produit des concentrations à l'équilibre de dissolution ; en fonctionnement générateur, l'anode est l'électrode − (oxydation) et la cathode l'électrode + (réduction).

### Q7
> [!INDICATION]
> Dans $^{A}_{Z}\mathrm{Pb}$, $Z$ est le nombre de protons et $A$ le nombre de nucléons ; les neutrons complètent le noyau.

#### Solution
$$\boxed{Z = 82\ \text{protons}\quad N = A - Z = 207 - 82 = 125\ \text{neutrons}}$$

L'atome neutre comporte de plus 82 électrons.

### Q8
> [!INDICATION]
> NO de Pb : écrire que la somme des NO vaut 0 pour un solide neutre, la charge de l'ion sinon (O : −II, H : +I). Pour Pb₃O₄, le NO moyen tombe-t-il sur un entier ?

> [!INDICATION]
> Pour le diagramme : classer les espèces par NO décroissant de haut en bas ; frontières verticales entre espèces de même NO, obliques pour les couples redox (pente $-0{,}06\,\nu_{\mathrm{H^+}}/n$ V/pH). Le tracé fourni (page 12) se lit directement.

#### Solution
| Espèce | NO de Pb |
|---|---|
| $\mathrm{Pb^{2+}(aq)}$ | +II |
| $\mathrm{PbO_2(s)}$ | +IV |
| $\mathrm{PbO(s)}$ | +II |
| $\mathrm{HPbO_2^-(aq)}$ | +II |
| $\mathrm{Pb(s)}$ | 0 |
| $\mathrm{Pb_3O_4(s)}$ | $+8/3$ (moyenne) |

Qualitativement : $\mathrm{PbO_2}$ en haut (NO +IV), $\mathrm{Pb}$ en bas (NO 0), $\mathrm{Pb^{2+}}$ en milieu acide, $\mathrm{HPbO_2^-}$ en milieu basique, $\mathrm{PbO}$ et $\mathrm{Pb_3O_4}$ solides intermédiaires. Le diagramme de la page 12 étant une image non OCRisée, l'association exacte espèce/domaine se lit sur la figure fournie.

Le NO moyen $+8/3$ de $\mathrm{Pb_3O_4}$ n'est **pas entier** : non compatible avec la quantification de la charge. Explication : valence mixte, $\mathrm{Pb_3O_4} = 2\,\mathrm{PbO}\cdot\mathrm{PbO_2}$ (deux Pb(II) et un Pb(IV) ; $2\times 2 + 4 = 8$).

> [!PIEGE]
> Dans $\mathrm{HPbO_2^-}$, ne pas oublier le H (+I) dans le bilan : $+1 + n_{\mathrm{Pb}} - 4 = -1$ donne $n_{\mathrm{Pb}} = +2$, et non +III.

### Q9
> [!INDICATION]
> Les deux couples de l'eau sont $\mathrm{O_2/H_2O}$ et $\mathrm{H^+/H_2}$. Écrire les demi-équations, puis Nernst avec $(RT\ln10)/F = 0{,}06$ V et $pH = -\log[\mathrm{H^+}]$, à $p(\mathrm{O_2}) = p(\mathrm{H_2}) = 1$ bar.

#### Solution
$$\mathrm{O_2(g) + 4H^+ + 4e^- = 2H_2O(l)}$$

$$\mathrm{2H^+(aq) + 2e^- = H_2(g)}$$

$$\boxed{E(\mathrm{O_2/H_2O}) = 1{,}23 - 0{,}06\,\mathrm{pH}\quad(\text{V})}$$

$$\boxed{E(\mathrm{H^+/H_2}) = -0{,}06\,\mathrm{pH}\quad(\text{V})}$$

### Q10
> [!INDICATION]
> Superposer les deux diagrammes : le domaine de stabilité de l'eau est entre les deux droites. Le plomb métal est-il au-dessus de la droite $\mathrm{H^+/H_2}$ ? Si oui, qui oxyde qui ?

> [!INDICATION]
> En milieu basique, le plomb forme l'ion plumbite $\mathrm{HPbO_2^-}$ : écrire la demi-réaction de $\mathrm{Pb}$ en milieu basique et la coupler avec la réduction de l'eau.

#### Solution
Le plomb est **instable** en solution aqueuse acide comme basique :

- acide : $\mathrm{Pb(s) + 2H^+(aq) \rightarrow Pb^{2+}(aq) + H_2(g)}$
- basique : $\mathrm{Pb(s) + OH^-(aq) + H_2O(l) \rightarrow HPbO_2^-(aq) + H_2(g)}$

(Domaines exacts lus sur le diagramme E-pH du plomb, page 12, image non OCRisée.)

### Q11
> [!INDICATION]
> H₂SO₄ diacide fort : quelles sont $[\mathrm{SO_4^{2-}}]$ et $[\mathrm{H^+}]$ dans une solution à 0,5 mol/L ? Écrire $K_s(\mathrm{PbSO_4})$ et l'approximation qui rend $[\mathrm{SO_4^{2-}}]$ constante.

#### Solution
$[\mathrm{SO_4^{2-}}] = 0{,}5\ \mathrm{mol\cdot L^{-1}}$ (ionisation totale des deux acidités). Approximation : le sulfate apporté par PbSO₄ est négligeable. Alors :

$$s = [\mathrm{Pb^{2+}}] = \frac{K_s}{[\mathrm{SO_4^{2-}}]} = \frac{1{,}6\times 10^{-8}}{0{,}5}$$

$$\boxed{s = 3{,}2\times 10^{-8}\ \mathrm{mol\cdot L^{-1}}}$$

**Conclusion** : solubilité extrêmement faible ; PbSO₄ précipite en milieu sulfurique (sulfatation des plaques de l'accumulateur).

### Q12
> [!INDICATION]
> En générateur, l'oxydation a lieu à l'anode (−) : $\mathrm{Pb}$ vers $\mathrm{PbSO_4}$. À la cathode (+), $\mathrm{PbO_2}$ est réduit en $\mathrm{PbSO_4}$. Équilibrer chaque demi-réaction avec $\mathrm{SO_4^{2-}}$, $\mathrm{H^+}$ et $\mathrm{H_2O}$, puis sommer.

#### Solution
Anode (−) :

$$\mathrm{Pb(s) + SO_4^{2-}(aq) \rightarrow PbSO_4(s) + 2e^-}$$

Cathode (+) :

$$\mathrm{PbO_2(s) + 4H^+(aq) + SO_4^{2-}(aq) + 2e^- \rightarrow PbSO_4(s) + 2H_2O(l)}$$

Bilan :

$$\boxed{\mathrm{Pb(s) + PbO_2(s) + 4H^+(aq) + 2SO_4^{2-}(aq) \rightarrow 2PbSO_4(s) + 2H_2O(l)}}$$

### Q13
> [!INDICATION]
> Appliquer Nernst aux deux demi-pôles : lequel fait intervenir $\mathrm{H^+}$ ? Combien de H⁺ pour combien d'électrons ? En déduire la pente en pH de la f.é.m.

#### Solution
Seule la cathode ($\mathrm{PbO_2/PbSO_4}$, 4 H⁺ pour 2 e⁻) dépend du pH :

$$E_+ = E^\circ_+ - 0{,}12\,\mathrm{pH} + 0{,}03\log[\mathrm{SO_4^{2-}}]$$

$$\boxed{E = E^\circ - 0{,}12\,\mathrm{pH} + 0{,}06\log[\mathrm{SO_4^{2-}}]}$$

**Oui**, la f.é.m. dépend du pH (elle diminue de 0,12 V par unité de pH) ; il est préférable d'utiliser un **acide sulfurique concentré** pour augmenter la f.é.m.

### Q14
> [!INDICATION]
> En série, le même courant traverse tous les éléments ; en parallèle, ils ont tous la même tension. Quelles grandeurs s'ajoutent dans chaque cas ?

#### Solution
- **Série** : les tensions (f.é.m.) s'ajoutent ; la capacité $Q$ est inchangée.
- **Parallèle** : la capacité $Q$ s'ajoute ; la tension est inchangée.

### Q15
> [!INDICATION]
> La figure 5 donne les potentiels d'électrode d'un élément : $-0{,}33$ V (Pb) et $+1{,}68$ V (PbO₂). La f.é.m. d'un élément est leur différence. Chercher le plus petit entier $n$ tel que $n U_{\text{él}} > 12$ V.

#### Solution
$$U_{0,\text{él}} = 1{,}68 - (-0{,}33) = 2{,}01\ \text{V}$$

$n\times 2{,}01 > 12 \Rightarrow n > 5{,}97$ :

$$\boxed{n = 6\ \text{éléments en série}\quad(U_0 = 12{,}06\ \text{V})}$$

### Q16
> [!INDICATION]
> À l'anode, 1 atome de Pb cède 2 électrons : relier la capacité $Q$ (en C) à la quantité de matière de Pb par $Q = nF z$. Masse = masse molaire × quantité de matière.

#### Solution
$$Q = 2F\,n(\mathrm{Pb})$$

$$\boxed{m(\mathrm{Pb}) = M(\mathrm{Pb})\,\frac{Q}{2F}}$$

Pour $Q = 50\ \mathrm{A\cdot h} = 1{,}8\times10^5$ C :

$$m(\mathrm{Pb}) = \frac{207{,}2\times 1{,}8\times 10^{5}}{2\times 96485}\ \text{g}$$

$$\boxed{m(\mathrm{Pb}) \approx 193\ \text{g}}$$

> [!PIEGE]
> Ne pas oublier le facteur 2 (deux électrons par Pb) ni la conversion A·h → C (× 3600).

#### Compléments de cours — Partie II (accumulateur au plomb)

**Diagramme E-pH.** On porte $E$ en fonction du pH. Les espèces se placent par NO décroissant de haut en bas. Une frontière verticale sépare deux espèces de même NO (réaction acido-basique, sans électron) ; une frontière oblique sépare deux espèces de NO différents (couple redox) — si la demi-équation comporte $\nu_{\mathrm{H^+}}$ ions H⁺ pour $n$ électrons, la pente est $-0{,}06\,\nu_{\mathrm{H^+}}/n$ V/pH. Les droites de l'eau ($E = 1{,}23 - 0{,}06\,\mathrm{pH}$ et $E = -0{,}06\,\mathrm{pH}$ à 1 bar) délimitent son domaine de stabilité : en dehors, l'eau est oxydée en O₂ ou réduite en H₂.

**Accumulateur au plomb en décharge.** Anode − : $\mathrm{Pb + SO_4^{2-} \to PbSO_4 + 2e^-}$ ; cathode + : $\mathrm{PbO_2 + 4H^+ + SO_4^{2-} + 2e^- \to PbSO_4 + 2H_2O}$. Bilan : $\mathrm{Pb + PbO_2 + 2H_2SO_4 \to 2PbSO_4 + 2H_2O}$. La f.é.m. dépend du pH car la cathode consomme 4 H⁺ : $E = E^\circ - 0{,}12\,\mathrm{pH} + 0{,}06\log[\mathrm{SO_4^{2-}}]$.

**Solubilité en milieu sulfurique.** H₂SO₄ étant un diacide fort, $[\mathrm{SO_4^{2-}}] = 0{,}5$ mol/L dans une solution à 0,5 mol/L ; avec $K_s(\mathrm{PbSO_4}) = 1{,}6\times10^{-8}$, $s = K_s/[\mathrm{SO_4^{2-}}] = 3{,}2\times10^{-8}$ mol/L.

**Association d'éléments.** Série : tensions additives, capacité commune. Parallèle : capacité additive, tension commune. Un élément au plomb délivre environ 2,01 V (12,06 V pour 6 en série). La masse de plomb métal consommable vaut $m = M(\mathrm{Pb})\,Q/(2F)$ (2 électrons par Pb).

## Partie III — Aspects liés à la sécurité routière

Deux sous-parties : la limitation de vitesse (Q17, démarche autonome : cinématique/énergétique du freinage avec la loi de Coulomb) et le contrôle d'alcoolémie (Q18–Q20, dosage en retour de l'éthanol par la méthode de Cordebard). **Rappels de cours** : en glissement, $T = fN$ (Coulomb) ; TEC : $\Delta E_c = \sum W(\vec{F})$ ; dosage en retour : on fait réagir le réactif en excès, puis on dose l'excès, la différence donnant la quantité cherchée ; iodométrie : $\mathrm{Cr_2O_7^{2-} + 6I^- + 14H^+ \to 2Cr^{3+} + 3I_2 + 7H_2O}$ et $\mathrm{I_2 + 2S_2O_3^{2-} \to 2I^- + S_4O_6^{2-}}$.

### Q17
> [!INDICATION]
> Mesurer la longueur $L$ des traces de freinage sur la photographie (figure 6) en prenant pour échelle le marquage au sol de la figure 7 (segments de 3 m, voie de 3,5 m). Introduire $m$, $f = 0{,}8$, $g$.

> [!INDICATION]
> Pendant le freinage roues bloquées, appliquer le TEC entre le début du freinage (vitesse $v$) et l'arrêt : seule la composante tangentielle $T = fN = fmg$ travaille, sur la distance $L$.

#### Solution
$$0 - \frac{1}{2}mv^{2} = -f\,m g L$$

$$\boxed{v = \sqrt{2fgL} = \sqrt{2\times 0{,}8\times 9{,}81\times L} \approx 3{,}96\,\sqrt{L}\quad(\mathrm{m\cdot s^{-1}})}$$

Exemple numérique (la photographie étant une image non OCRisée, $L$ est introduite par le candidat ; pour $L = 30$ m) :

$$v = \sqrt{15{,}7\times 30} \approx 21{,}7\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 78\ \mathrm{km/h}}$$

> [!METHODE]
> Freinage avec roues bloquées : TEC avec $T = fN$ → $v = \sqrt{2fgL}$, indépendante de la masse. Toujours mesurer $L$ à l'échelle d'un élément connu du cliché.

### Q18
> [!INDICATION]
> Écrire les demi-équations des couples $\mathrm{Cr_2O_7^{2-}/Cr^{3+}}$, $\mathrm{CH_3CH_2OH/CH_3COOH}$, $\mathrm{I_2/I^-}$ et $\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}$ en milieu acide, puis combiner : 3 éthanol pour 2 dichromate ; 1 dichromate pour 3 I₂ ; 1 I₂ pour 2 thiosulfate.

#### Solution
$$\boxed{3\,\mathrm{CH_3CH_2OH} + 2\,\mathrm{Cr_2O_7^{2-}} + 16\,\mathrm{H^+} \rightarrow 3\,\mathrm{CH_3COOH} + 4\,\mathrm{Cr^{3+}} + 11\,\mathrm{H_2O}}$$

$$\boxed{\mathrm{Cr_2O_7^{2-}} + 6\,\mathrm{I^-} + 14\,\mathrm{H^+} \rightarrow 2\,\mathrm{Cr^{3+}} + 3\,\mathrm{I_2} + 7\,\mathrm{H_2O}}$$

$$\boxed{\mathrm{I_2} + 2\,\mathrm{S_2O_3^{2-}} \rightarrow 2\,\mathrm{I^-} + \mathrm{S_4O_6^{2-}}}$$

### Q19
> [!INDICATION]
> Quelle est la couleur du diiode en solution aqueuse ? Quel virage observe-t-on au cours du dosage par le thiosulfate (éventuellement avec empois d'amidon) ?

#### Solution
Le diiode donne une coloration **brune** en solution aqueuse. À l'équivalence, la coloration brune **disparaît** (avec de l'empois d'amidon : la coloration bleue disparaît à l'équivalence).

### Q20
> [!INDICATION]
> Dosage en retour : l'essai à blanc ($V_{\text{éq}7}$, eau à la place du distillat) donne le dichromate total ; $V_{\text{éq}6}$ donne le dichromate en excès. Chaînage : $1\ \mathrm{Cr_2O_7^{2-}} \leftrightarrow 6\ \mathrm{S_2O_3^{2-}}$ et $2\ \mathrm{Cr_2O_7^{2-}} \leftrightarrow 3$ éthanol.

> [!INDICATION]
> Remonter de la quantité d'éthanol dans $V_4$ à celle contenue dans tout le distillat $V_2$ (facteur $V_2/V_4$), puis diviser par $V_0$ pour obtenir $C_0$.

#### Solution
$$n(\mathrm{Cr_2O_7^{2-}}) = \frac{C_6 V_{\text{éq}}}{6}$$

$$n_{\text{consommé}} = \frac{C_6\,(V_{\text{éq}7} - V_{\text{éq}6})}{6}$$

$$n(\text{éthanol dans } V_4) = \frac{3}{2}n_{\text{consommé}} = \frac{C_6\,(V_{\text{éq}7} - V_{\text{éq}6})}{4}$$

$$\boxed{C_0 = \frac{C_6\,(V_{\text{éq}7} - V_{\text{éq}6})\,V_2}{4\,V_4\,V_0}\quad(\mathrm{mol\cdot L^{-1}})}$$

> [!PIEGE]
> Le facteur 4 au dénominateur vient de la stœchiométrie 3 éthanol : 2 dichromate combinée au facteur 6 du titrage iodométrique. Ne pas oublier la dilution $V_2/V_4$ entre le prélèvement et le distillat total.

#### Compléments de cours — Partie III (freinage et dosage)

**Freinage en glissement.** Si les roues sont bloquées, la loi de Coulomb en glissement donne $T = fN$ ; le TEC sur la distance de freinage $L$ donne $\frac{1}{2}mv^2 = fmgL$, d'où $v = \sqrt{2fgL}$ (indépendante de la masse). En freinage sans glissement (ABS), c'est l'adhérence statique qui intervient et la distance est plus courte.

**Dosage en retour (méthode de Cordebard).** L'éthanol est oxydé en acide acétique par un excès de dichromate en milieu acide ; l'excès de dichromate est dosé par iodométrie (ajout d'iodure en excès → I₂, titré au thiosulfate). La différence entre l'essai à blanc et l'essai réel donne la quantité d'oxydant consommée par l'éthanol, d'où $C_0$. Chaînage stœchiométrique : $2\ \mathrm{Cr_2O_7^{2-}} \leftrightarrow 3$ éthanol et $1\ \mathrm{Cr_2O_7^{2-}} \leftrightarrow 3\ \mathrm{I_2} \leftrightarrow 6\ \mathrm{S_2O_3^{2-}}$.

## Partie IV — Aspects communications

Trois sous-parties : modulation d'amplitude et démodulation synchrone (Q21–Q24), modulation de fréquence par la méthode d'Armstrong (Q25–Q30, montages à ALI), propagation dans l'ionosphère et antennes (Q31–Q32). **Rappels de cours** : signal modulé en amplitude $u(t) = U(1 + m\cos\omega_0 t)\cos\omega_p t$ ; linéarisation $\cos a\cos b = \frac{1}{2}[\cos(a-b)+\cos(a+b)]$ ; ALI idéal en linéaire : $V_+ = V_-$ et courants d'entrée nuls ; intégrateur : $v_s = -\frac{1}{RC}\int v_e\,dt$ ; relation de dispersion d'un plasma : $k^2 = (\omega^2 - \omega_p^2)/c^2$ (propagation seulement si $\omega > \omega_p$) ; antenne quart d'onde : $L = \lambda/4 = c/(4f)$.

### Q21
> [!INDICATION]
> Sur la figure 8, lire l'enveloppe du signal : $U_{\max} = U(1+m)$ et $U_{\min} = U(1-m)$. En déduire $m$. Compter les périodes de l'enveloppe ($T_0$) et de la porteuse ($T_p$) pour $f_0$ et $f_p$.

#### Solution
$$\boxed{m = \frac{U_{\max} - U_{\min}}{U_{\max} + U_{\min}}}$$

$f_0 = 1/T_0$ (fréquence du signal informatif) et $f_p = 1/T_p$ (fréquence de la porteuse). Les valeurs numériques se lisent graphiquement sur la figure 8 (image non OCRisée dans l'extraction texte : méthode donnée, limite signalée dans la revue).

### Q22
> [!INDICATION]
> $s_m = k\,u\,e_p$ : deux tensions en entrée, une tension en sortie. Quelle est l'unité de $k$ ? Le multiplieur AD633 utilisé en TP délivre $W = XY/10$.

#### Solution
$$\boxed{[k] = \mathrm{V^{-1}}\qquad k = 0{,}1\ \mathrm{V^{-1}}}$$

### Q23
> [!INDICATION]
> $s_m = kUE_p(1+m\cos\omega_0 t)\cos^2\omega_p t$. Linéariser $\cos^2$ puis $\cos\cdot\cos$ avec les formules de l'énoncé. Quelles raies obtient-on, avec quelles amplitudes ?

#### Solution
$$s_m(t) = \frac{kUE_p}{2}\Big[1 + \cos 2\omega_p t + m\cos\omega_0 t + \frac{m}{2}\cos(2\omega_p + \omega_0)t + \frac{m}{2}\cos(2\omega_p - \omega_0)t\Big]$$

Spectre (5 raies) :

| Composante | Amplitude |
|---|---|
| $0$ (continue) | $kUE_p/2$ |
| $\omega_0$ | $kUE_p\,m/2$ |
| $2\omega_p$ | $kUE_p/2$ |
| $2\omega_p \pm \omega_0$ | $kUE_p\,m/4$ |

### Q24
> [!INDICATION]
> Après multiplication, où se trouve l'information (basses fréquences) et quelles raies faut-il éliminer (autour de $2\omega_p$) ? Quelles opérations reste-t-il ensuite ?

#### Solution
1. **Filtrage passe-bas** (coupure entre $\omega_0$ et $2\omega_p - \omega_0$) : on garde $0$ et $\omega_0$, on élimine $2\omega_p$ et $2\omega_p \pm \omega_0$ ;
2. **Suppression de la composante continue** (passe-haut) ;
3. **Amplification** de gain $2/(kUE_p m)$ : on retrouve $\sin_f(t) = \cos\omega_0 t$.

> [!METHODE]
> Démodulation synchrone = multiplication par la porteuse + filtrage passe-bas. C'est la démodulation cohérente, qui préserve l'amplitude et la phase du signal informatif.

### Q25
> [!INDICATION]
> Pour qu'un ALI fonctionne en régime linéaire (stable), la sortie doit être rebouclée sur quelle entrée ? Regarder le câblage de la figure 11 : $R_2$ relie la sortie à quelle borne ?

#### Solution
La sortie est ramenée sur l'entrée **inverseuse (−)** par $R_2$ : c'est un câblage en **contre-réaction négative**, qui assure la stabilité du montage (ALI en régime linéaire).

### Q26
> [!INDICATION]
> ALI idéal en linéaire : $V_+ = V_-$, courants nuls. $V_+$ est un diviseur de tension ($R_3$, $R_4$) ; écrire la loi des nœuds au point $-$ ($R_1$ vers $V_m$, $R_2$ vers $V_s$). Choisir les rapports de résistances pour obtenir $V_s = V_d - V_m$.

#### Solution
$$V_+ = \frac{R_4}{R_3 + R_4}\,V_d$$

$$V_- = \frac{R_2 V_m + R_1 V_s}{R_1 + R_2}$$

$$V_s = \left(1 + \frac{R_2}{R_1}\right)\frac{R_4}{R_3 + R_4}\,V_d - \frac{R_2}{R_1}\,V_m$$

Condition simple pour $V_s = V_d - V_m$ :

$$\boxed{R_1 = R_2\ \text{et}\ R_3 = R_4}$$

### Q27
> [!INDICATION]
> Montage intégrateur classique à ALI : entrée $+$ à la masse, $R$ entre $V_1$ et $-$, $C$ en contre-réaction entre $-$ et la sortie. Établir $v_{\text{int}}$ par la loi des nœuds en $-$ ($V_- = 0$).

#### Solution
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

### Q28
> [!INDICATION]
> $v_{\text{int}} = -\frac{V_{1m}}{RC\omega_1}\sin\omega_1 t$ ; le déphaseur (retard $\pi/2$) donne $v_d = V_{2m}\sin\omega_2 t$ ; $v_m = k v_{\text{int}} v_2$. Écrire $v_s = v_d - v_m = V_{2m}[\sin\omega_2 t + \varepsilon\sin\omega_1 t\cos\omega_2 t]$.

> [!INDICATION]
> Mettre $A\sin(\omega_2 t + \varphi)$ sous forme développée et identifier : $A\cos\varphi = V_{2m}$ et $A\sin\varphi = V_{2m}\varepsilon\sin\omega_1 t$. En déduire $A$ et $\tan\varphi$.

#### Solution
$$v_s = V_{2m}\big[\sin\omega_2 t + \varepsilon\sin\omega_1 t\cos\omega_2 t\big]$$

$$\boxed{v_s(t) = V_{2m}\sqrt{1 + \varepsilon^{2}\sin^{2}\omega_1 t}\ \sin\big(\omega_2 t + \varphi(t)\big)}$$

$$\boxed{\varepsilon = \frac{kV_{1m}}{RC\,\omega_1}}$$

$$\boxed{\tan\varphi(t) = \varepsilon\sin\omega_1 t = \frac{kV_{1m}}{RC\,\omega_1}\sin\omega_1 t}$$

### Q29
> [!INDICATION]
> Si $\varepsilon$ et $\varphi$ sont petits devant 1 : que valent $\sqrt{1+\varepsilon^2\sin^2}$ et $\varphi$ (≈ tanφ) ? Identifier $m$ dans $V_{2m}\sin(\omega_2 t + m\sin\omega_1 t)$.

#### Solution
$$v_s(t) \approx V_{2m}\sin\big(\omega_2 t + \varepsilon\sin\omega_1 t\big)$$

$$\boxed{m = \varepsilon = \frac{kV_{1m}}{RC\,\omega_1}}$$

### Q30
> [!INDICATION]
> $\psi(t) = \omega_2 t + m\sin\omega_1 t$ : dériver. Faire apparaître $V_1(t) = V_{1m}\cos\omega_1 t$ grâce à $m\omega_1 = kV_{1m}/(RC)$.

#### Solution
$$\Omega(t) = \frac{d\psi}{dt} = \omega_2 + m\omega_1\cos\omega_1 t$$

$$\boxed{\Omega(t) = \omega_2 + \frac{k}{RC}\,V_1(t)}$$

**Justification** : la pulsation instantanée est la pulsation porteuse modulée par un terme proportionnel au signal informatif $V_1(t)$ — c'est une **modulation de fréquence**.

### Q31
> [!INDICATION]
> $k^2 = (\omega^2 - \omega_{\text{plasma}}^2)/c^2$ : $k$ réel seulement si $f > f_{\text{plasma}} \approx 10$ MHz. Comparer 162 kHz et 1227 MHz à 10 MHz : l'une est réfléchie (radio de terre), l'autre transmise (satellite).

#### Solution
- $f_1 = 162$ kHz $< 10$ MHz, réfléchie par l'ionosphère :

$$\boxed{f_1 = 162\ \mathrm{kHz} \ \to\ \text{radio MA (grandes ondes)}}$$

- $f_3 = 1227$ MHz $\gg 10$ MHz, transmise à travers l'ionosphère (bande GPS, L2 = 1227,6 MHz) :

$$\boxed{f_3 = 1227\ \mathrm{MHz} \ \to\ \text{communications par satellite}}$$

### Q32
> [!INDICATION]
> Antenne quart d'onde : $L = \lambda/4 = c/(4f)$. Calculer $\lambda$ à 100 MHz. Même calcul à ~1,2–1,6 GHz (GPS) : que devient la taille de l'antenne ?

#### Solution
À 100 MHz : $\lambda = 3$ m, donc

$$\boxed{L = \frac{\lambda}{4} = 0{,}75\ \text{m}\approx 75\ \text{cm}}$$

Au GPS ($f \approx 1{,}2$–$1{,}6$ GHz) : $\lambda \approx 19$–$25$ cm, soit une antenne de **quelques centimètres** ($\approx 5$ cm). L'antenne GPS observée sur les récepteurs est une petite pastille, bien plus courte que l'antenne FM — cohérent avec $f_{\text{satellite}} \gg 100$ MHz.

#### Compléments de cours — Partie IV (modulation, ALI, propagation)

**Modulation d'amplitude.** $u(t) = U(1+m\cos\omega_0 t)\cos\omega_p t$, $0 < m < 1$ (sinon surmodulation). Taux de modulation $m = (U_{\max}-U_{\min})/(U_{\max}+U_{\min})$. Multiplication par la porteuse $e_p = E_p\cos\omega_p t$ (détection synchrone) : $\cos^2\omega_p t = (1+\cos2\omega_p t)/2$ déplace le spectre autour de $2\omega_p$ ; un filtrage passe-bas (coupure entre $\omega_0$ et $2\omega_p-\omega_0$) puis la suppression de la continue restituent le signal informatif.

**Montages à ALI.** Soustracteur ($V_s = V_d - V_m$ si $R_1=R_2$ et $R_3=R_4$), intégrateur ($v_s = -\frac{1}{RC}\int v_e\,dt$), multiplieur ($W = kXY$, AD633 : $k = 0{,}1\ \mathrm{V^{-1}}$). La stabilité en linéaire exige la contre-réaction sur l'entrée −.

**Modulation de fréquence (Armstrong).** $v_s = V_{2m}\sqrt{1+\varepsilon^2\sin^2\omega_1 t}\,\sin(\omega_2 t + \varphi(t))$ avec $\varepsilon = kV_{1m}/(RC\omega_1)$ et $\tan\varphi = \varepsilon\sin\omega_1 t$ ; en bande étroite ($\varepsilon \ll 1$) : $v_s \approx V_{2m}\sin(\omega_2 t + m\sin\omega_1 t)$, $m = \varepsilon$, et la pulsation instantanée $\Omega = d\psi/dt = \omega_2 + (k/RC)V_1(t)$ varie au rythme du signal informatif.

**Propagation dans l'ionosphère.** Plasma de pulsation propre $\omega_p$ ($f_p \sim 10$ MHz) : $k^2 = (\omega^2-\omega_p^2)/c^2$. Si $f < f_p$, $k$ est imaginaire : l'onde est réfléchie (ondes kilométriques/hectométriques, AM). Si $f > f_p$, elle traverse (satellite, GPS à 1227/1575 MHz). Antenne quart d'onde : $L = c/(4f)$ — 75 cm à 100 MHz, ~5 cm au GPS.

## Bilan

**Méthodes à retenir** :

- Aérodynamique : $V_{\max} = (2P/(\rho_0 C_x S))^{1/3}$ (Q2) ; consommation au km $\propto V^2$ (Q3) ; bilan de quantité de mouvement sur un tube de courant $\vec{F} = \dot m(\vec{v}_2-\vec{v}_1)$ (Q5–Q6), l'aileron crée un appui $\rho_0 S_e v^2(\sin\alpha+\sin\beta)$ vers le bas.
- Électrochimie : NO et valence mixte (Q8) ; droites E-pH de l'eau et de Nernst $E = E^\circ - 0{,}06\,\mathrm{pH}$ par H⁺/électron (Q9) ; stabilité d'un métal dans l'eau (Q10) ; solubilité via $K_s$ en milieu sulfurique (Q11) ; accumulateur en générateur : anode −, cathode +, $E$ dépend du pH (Q12–Q13) ; série/parallèle (Q14–Q16).
- Sécurité routière : freinage en glissement $v = \sqrt{2fgL}$ (Q17) ; dosage en retour de Cordebard, $C_0 = C_6(V_{\text{éq}7}-V_{\text{éq}6})V_2/(4V_4V_0)$ (Q18–Q20).
- Communications : $m = (U_{\max}-U_{\min})/(U_{\max}+U_{\min})$ ; spectre de la détection synchrone (raies en $0$, $\omega_0$, $2\omega_p$, $2\omega_p\pm\omega_0$) puis filtrage passe-bas (Q21–Q24) ; soustracteur $R_1=R_2$, $R_3=R_4$ (Q26) ; intégrateur (Q27) ; Armstrong : $\varepsilon = m = kV_{1m}/(RC\omega_1)$, $\Omega(t) = \omega_2 + (k/RC)V_1(t)$ (Q28–Q30) ; ionosphère : $f > f_p$ transmis (satellite), $f < f_p$ réfléchi (AM) (Q31) ; antenne $\lambda/4$ (Q32).

**Pré-requis à revoir** : loi de Coulomb et TEC ; Nernst et diagrammes E-pH ; $K_s$ et solubilité ; demi-équations redox en milieu acide et basique ; stœchiométrie d'un dosage en retour ; trigométrie (linéarisation) ; ALI en linéaire ($V_+=V_-$) ; relations de dispersion et antennes.

**Questions classiques transposables** : Q2–Q3 (traînée et puissance), Q5–Q6 (bilan sur tube de courant), Q9–Q11 (E-pH, solubilité), Q17 (freinage), Q20 (dosage en retour), Q23–Q24 (spectre et démodulation), Q28–Q30 (modulation FM), Q31–Q32 (plasma et antenne).

**Limites** : les questions appuyées sur des images non OCRisées (figures 1, 5, 6, 8, diagramme E-pH p. 12) ont été traitées par la méthode et les seules valeurs présentes dans le texte ; les lectures graphiques (Q21, mesure de $L$ en Q17, tracé E-pH en Q8/Q10) sont signalées comme telles — voir la revue.
