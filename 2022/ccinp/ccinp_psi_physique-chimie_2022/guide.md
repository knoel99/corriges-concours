# CCINP PSI — Physique-chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière PSI (PSI2PC, session 2022) : **4 heures, calculatrices interdites**, six parties indépendantes et **42 questions**, des données en fin d'énoncé (potentiels standard à 298 K, pouvoirs calorifiques, $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H\cdot m^{-1}}$, $1\ \mathrm{ha} = 10^4\ \mathrm{m^2}$).

**Découpage et notions mobilisées** :

- **Partie I — Traitement des effluents et récupération de métaux précieux (Q1–Q13)** : chimie des solutions aqueuses — nombres d'oxydation, couples acido-basiques et redox, diagrammes E–pH (convention des frontières), produit de solubilité, constante d'équilibre redox à partir des $E^\circ$ ; électrochimie — montage à trois électrodes, courbe intensité–potentiel, loi de Faraday.
- **Partie II — Décantation (Q14–Q21)** : mécanique du point (poids, poussée d'Archimède, frottement fluide de Stokes, vitesse limite, temps caractéristique) ; diffusion (loi de Fick) et bilan de particules en régime permanent.
- **Partie III — Ferme solaire (Q22)** : électromagnétisme — onde plane progressive, vecteur de Poynting, bilan énergétique.
- **Partie IV — Séparateur à courants de Foucault (Q23–Q27)** : induction électromagnétique, loi d'Ohm locale, force de Laplace, théorème de l'énergie cinétique.
- **Partie V — Turbine à gaz (Q28–Q31)** : thermochimie (PCI, bilan de CO₂) ; thermodynamique industrielle — cycle de Hirn de l'eau sur le diagramme $\log P$–$h$, premier principe en régime permanent, rendement, débit massique.
- **Partie VI — Machine synchrone (Q32–Q42)** : magnétostatique (théorème d'Ampère, conservation du flux, reluctance négligeable du fer), champ tournant diphasé, énergie magnétique, couple électromagnétique et condition de synchronisme.

**Difficulté et gestion du temps** : 4 h pour 42 questions (≈ 5–6 min par question en moyenne) ; les parties sont indépendantes, il faut avancer sans s'arrêter. Questions rapides à ne pas manquer : Q1–Q4 (chimie calculatoire courte), Q9–Q10, Q12, Q14–Q15, Q22, Q24, Q28, Q33–Q34, Q37, Q40–Q42. Les questions appuyées sur les figures (diagrammes E–pH, courbe $J(E)$, diagramme $\log P$–$h$) demandent une lecture graphique : s'y entraîner au brouillon.

**Limite de la source** : extraction texte sans OCR fiable des figures. Pour les valeurs non lisibles dans le texte, la méthode est donnée et la réponse déductible du texte ou des données est indiquée ; les limites sont signalées dans la revue.

## Partie I — Traitement des effluents et récupération de métaux précieux

Cette partie enchaîne la chimie du chrome (diagramme E–pH, Q1–Q4), la décyanuration par l'eau de javel (Q5–Q6) et l'électrolyse de l'or (Q7–Q13). **Rappels de cours** : nombre d'oxydation (O à −II, H à +I, somme = charge) ; couple acido-basique = deux espèces différant par des $H^+$ ; sur une frontière entre deux espèces dissoutes d'un diagramme E–pH, la convention usuelle est l'égalité des concentrations en élément trace ; constante d'équilibre redox : $\log K = \frac{n\Delta E^\circ}{0{,}059}$ à 298 K ; loi de Nernst, loi de Faraday ($Q = nF$).

### Q1
> [!INDICATION]
> Calculer le nombre d'oxydation espèce par espèce (O à −II, H à +I) ; comparer $\mathrm{Cr_2O_7^{2-}}$ et $\mathrm{CrO_4^{2-}}$ : même nombre d'oxydation, différant par des protons → couple acido-basique.

> [!INDICATION]
> Pour le diagramme : repérer la frontière verticale à pH = 6,7 (lue sur la figure 1) entre les deux espèces dissoutes du haut, et placer Cr³⁺/Cr²⁺ en milieu acide, Cr(OH)₃(s) en milieu intermédiaire, Cr(s) en bas.

> [!INDICATION]
> Un domaine de diagramme E–pH est d'autant plus étendu en potentiel que l'espèce est stable vis-à-vis des transferts d'électrons : placer les espèces oxydées (Cr +VI) en haut, réduites (Cr 0) en bas.

#### Solution
Nombres d'oxydation : $\mathrm{Cr_2O_7^{2-}}$ et $\mathrm{CrO_4^{2-}}$ : $+\mathrm{VI}$ ; $\mathrm{Cr^{3+}}$ et $\mathrm{Cr(OH)_3(s)}$ : $+\mathrm{III}$ ; $\mathrm{Cr^{2+}}$ : $+\mathrm{II}$ ; $\mathrm{Cr(s)}$ : $0$.

$$\mathrm{Cr_2O_7^{2-} + H_2O = 2\,CrO_4^{2-} + 2\,H^+}$$

Couple **acido-basique** : acide = $\mathrm{Cr_2O_7^{2-}}$ (donneur de $2\ \mathrm{H^+}$), base = $\mathrm{CrO_4^{2-}}$.

Allure du diagramme (C = 10⁻¹ mol·L⁻¹) :

```text
 E (V)
  1,5 ┤ Cr2O7²⁻ │ CrO4²⁻
      │ pH<6,7  │ pH>6,7
    0 ┤ Cr3+    │ Cr(OH)3(s)
      │ Cr2+    │
 -1,5 ┤ Cr(s) : E très bas, tous pH
      └─────────┴──────────────  pH
        2   4  6,7   8   10   12
```

### Q2
> [!INDICATION]
> La frontière Cr³⁺/Cr(OH)₃(s) est une frontière solide/dissous : y lire le pH (figure 1, C = 0,1 mol/L). Ks s'écrit avec [OH⁻] = 10^(pH−14).

#### Solution
pH de début de précipitation (lu sur la figure 1) : $\boxed{\mathrm{pH_{deb}} \approx 4{,}3}$.

$$K_s = [\mathrm{Cr^{3+}}][\mathrm{OH^-}]^3 = 10^{-1} \times \left(10^{-9{,}7}\right)^3 \approx 8\times10^{-31}$$

$$\boxed{K_s \approx 10^{-30}\ (\mathrm{p}K_s \approx 30)}$$

> [!METHODE]
> Précipitation d'un hydroxyde : pH de début = $14 - \frac{1}{n}\left(\mathrm{p}K_s + \log C\right)$... le calculer plutôt via $[\mathrm{OH^-}] = (K_s/C)^{1/3}$.

### Q3
> [!INDICATION]
> Écrire K1, puis utiliser la convention de la frontière (autant d'élément chrome dans chaque espèce : 2[Cr₂O₇²⁻] = [CrO₄²⁻]) et la concentration totale C = 0,1 mol/L.

#### Solution
Sur la frontière verticale (pH = 6,7) : $[\mathrm{CrO_4^{2-}}] = C/2$ et $[\mathrm{Cr_2O_7^{2-}}] = C/4$. Alors :

$$K_1 = \frac{[\mathrm{CrO_4^{2-}}]^2[\mathrm{H^+}]^2}{[\mathrm{Cr_2O_7^{2-}}]} = C\,[\mathrm{H^+}]^2$$

$$\mathrm{p}K_1 = 2\,\mathrm{pH_{frontiere}} - \log C = 2 \times 6{,}7 + 1$$

$$\boxed{\mathrm{p}K_1 \approx 14{,}4}$$

> [!PIEGE]
> Ne pas écrire $[\mathrm{Cr_2O_7^{2-}}] = [\mathrm{CrO_4^{2-}}]$ sur la frontière : les deux espèces n'ont pas le même nombre d'atomes de chrome (2 contre 1), la convention porte sur l'élément chrome.

### Q4
> [!INDICATION]
> Écrire les deux demi-équations redox (données : E°(Cr₂O₇²⁻/Cr³⁺) = 1,33 V ; E°(SO₄²⁻/HSO₃⁻) = 0,17 V), les combiner pour éliminer les électrons avec 1 mole de Cr₂O₇²⁻ (6 e⁻).

> [!INDICATION]
> Constante d'équilibre : log K = n ΔE°/0,059 avec n = nombre d'électrons échangés.

#### Solution
$$\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- = 2\,Cr^{3+} + 7\,H_2O}$$
$$\mathrm{HSO_3^- + H_2O = SO_4^{2-} + 3\,H^+ + 2\,e^-}\ \text{(× 3)}$$

$$\boxed{\mathrm{Cr_2O_7^{2-} + 3\,HSO_3^- + 5\,H^+ = 2\,Cr^{3+} + 3\,SO_4^{2-} + 4\,H_2O}}$$

$$\log K_2 = \frac{6 \times (1{,}33 - 0{,}17)}{0{,}059} \approx 118$$

$$\boxed{K_2 \approx 10^{118}}$$

**Conclusion** : $K_2 \gg 1$, réaction quasi totale.

> [!METHODE]
> Pour combiner deux demi-équations redox : multiplier chaque demi-équation pour égaliser les électrons, sommer, simplifier les espèces communes ($\mathrm{H^+}$, $\mathrm{H_2O}$) ; $K$ se calcule directement depuis les $E^\circ$ : $\log K = n(E^\circ_{ox} - E^\circ_{red})/0{,}059$.

### Q5
> [!INDICATION]
> Comparer, à pH basique (≈ 12), le potentiel du couple ClO⁻/Cl⁻ lu sur la figure 2 (ligne ≈ +1,0 V) et E°(CNO⁻/CN⁻) = −0,13 V : qui oxyde qui ?

#### Solution
À pH ≈ 12, $E(\mathrm{ClO^-/Cl^-}) \approx +1{,}0\ \mathrm{V} \gg E^\circ(\mathrm{CNO^-/CN^-}) = -0{,}13\ \mathrm{V}$ : $\mathrm{ClO^-}$ domine en potentiel, c'est un oxydant fort pour $\mathrm{CN^-}$ (écart ≈ 1,1 V). La réaction $\mathrm{CN^- + ClO^- = CNO^- + Cl^-}$ est **quasi totale**.

### Q6
> [!INDICATION]
> Sur la figure 2, où se trouve le domaine de Cl₂ ? (pH < 7,5). Écrire la réaction de comproportionation entre ClO⁻ et Cl⁻ en milieu acide.

#### Solution
Le domaine de $\mathrm{Cl_2}$ n'existe qu'à pH < 7,5. Acidifier l'eau de javel (ClO⁻ + Cl⁻) forme du dichlore gazeux toxique :

$$\boxed{\mathrm{ClO^- + Cl^- + 2\,H^+ = Cl_2 + H_2O}}$$

### Q7
> [!INDICATION]
> Trois électrodes dans le même bain : la source réglable + l'ampèremètre en série entre E.T. et C.E. ; le voltmètre entre E.T. et E.réf.

#### Solution
```text
        ┌────────── mA ──────────┐
        │                        │
       (+)                      C.E.  (métal inerte)
     générateur e                 │
       (−)                       │
        │                        │
       E.T.  (Pt recouvert d'Au)  │
        └─────── mV ────── E.réf.┘
```

### Q8
> [!INDICATION]
> L'électrode de référence doit être traversée par un courant négligeable : quelle propriété du millivoltmètre garantit cela ?

#### Solution
Impédance d'entrée du millivoltmètre **très grande** (quasi infinie), pour que $I_{r\acute{e}f} \approx 0$ et que le potentiel de E.réf. ne soit pas faussé.

### Q9
> [!INDICATION]
> Réduction des ions aurocyanure à la cathode : équilibrer Au, CN, charge avec un électron.

#### Solution
$$\boxed{\mathrm{Au(CN)_2^- + e^- = Au(s) + 2\,CN^-}}$$

### Q10
> [!INDICATION]
> Convention : I > 0 de E.T. vers la solution. En réduction, les électrons arrivent à E.T. : quel est le signe de I ?

#### Solution
En mode cathodique, le courant dans la solution va de C.E. vers E.T., donc de E.T. vers la solution il est négatif : $\boxed{I < 0}$ (cohérent avec $J < 0$ sur la figure 3 pour $E < -0{,}6\ \mathrm{V}$).

### Q11
> [!INDICATION]
> Sur la figure 3, J est quasi nul à E° = −0,6 V et ne décolle que pour E < −0,6 V : couple lent ou rapide ? Quel phénomène parasite apparaît si on baisse trop le potentiel ?

#### Solution
Il faut une surtension : couple **lent**. **Non**, il n'est pas préférable de trop baisser le potentiel : risque de **réduction de l'eau en H₂** ($2\,\mathrm{H_2O} + 2e^- = \mathrm{H_2} + 2\,\mathrm{OH^-}$), donc rendement faradique < 100 %.

### Q12
> [!INDICATION]
> Lire J à E = −1,4 V sur la figure 3 (axe en mA·cm⁻²), convertir en A·m⁻². Loi de Faraday : 1 e⁻ par Au, Q = |J| S Δt.

> [!INDICATION]
> Conversion : 1 mA·cm⁻² = 10 A·m⁻² (1 mA = 10⁻³ A et 1 cm² = 10⁻⁴ m²). La masse déposée : m = M × n, avec n = Q/F.

#### Solution
$$J(-1{,}4\ \mathrm{V}) \approx -10\ \mathrm{mA\cdot cm^{-2}} = -100\ \mathrm{A\cdot m^{-2}}$$

$$\boxed{|J| = 100\ \mathrm{A\cdot m^{-2}}}$$

$$\boxed{m(\mathrm{Au}) = \frac{|J|\,S\,\Delta t\,M(\mathrm{Au})}{F}}$$

### Q13
> [!INDICATION]
> Énergie W = U I Δt avec I = |J| S. Exprimer S Δt grâce à la masse m fixée (Q12), et conclure sur le rôle de S.

#### Solution
Pour $m$ fixée, $Q = Fm/M$ est fixée et $W = UQ = UFm/M(\mathrm{Au})$ : **indépendante de S**. $S$ ne joue que sur la durée $\Delta t = mF/(|J|SM)$ et la puissance $P = U|J|S$.

> [!PIEGE]
> Ne pas conclure « plus S est grand, plus ça coûte cher en énergie » : à masse d'or fixée, l'énergie ne dépend que de la tension appliquée.

#### Compléments de cours — Partie I (diagrammes E–pH et électrochimie)

**Diagrammes E–pH.** Frontière entre deux espèces dissoutes : égalité des concentrations en élément dissous (attention aux coefficients stœchiométriques). Frontière avec un solide : la concentration en espèce dissoute vaut la concentration de tracé C. Potentiel d'une frontière redox : loi de Nernst. Un couple acido-basique a une frontière verticale (pH fixé), un couple redox une frontière oblique ou horizontale.

**Constantes d'équilibre.** Redox : $\log K = n\Delta E^\circ/0{,}059$ à 298 K ($n$ = nombre d'électrons échangés, $\Delta E^\circ = E^\circ_{\text{oxydant}} - E^\circ_{\text{réducteur}}$) ; réaction quasi totale si $K \gtrsim 10^4$–$10^5$. Précipitation : $K_s = \prod [\text{ions}]^{\nu}$ à la frontière avec le solide.

**Électrolyse à trois électrodes.** Le potentiel de l'électrode de travail est mesuré par rapport à une électrode de référence parcourue par un courant négligeable (d'où l'impédance d'entrée élevée du voltmètre) ; le courant passe entre E.T. et la contre-électrode. Convention : courant cathodique (réduction à E.T.) négatif. Loi de Faraday : $m = M Q/(nF)$ avec rendement faradique 100 %.

**Construction d'un diagramme E–pH.** Frontière redox entre oxydant et réducteur dissous : loi de Nernst, $E = E^\circ + \frac{0{,}059}{n}\log\frac{[\mathrm{ox}]}{[\mathrm{red}]}$ (les protons éventuels font la frontière oblique ; sans proton, horizontale). Frontière avec un solide : la concentration de l'espèce dissoute est fixée à la concentration de tracé $C$. Frontière acido-basique : verticale. Les espèces dissoutes sont placées selon leur domaine de prédominance ; un solide occupe un domaine propre.

**Équilibres chimiques usuels.** Acido-basique : $\mathrm{p}K_a$ lu sur la frontière verticale. Redox : $\log K = n\Delta E^\circ/0{,}059$ à 298 K ; une réaction est quasi totale si $K \gg 10^4$. Solubilité : à la frontière solide/dissous, $K_s = \prod [\mathrm{ion}]^{\nu_i}$ avec $[\mathrm{ion}]$ lu à $C$ ; le pH de début de précipitation d'un hydroxyde métallique $\mathrm{M(OH)_n}$ à la concentration $C$ se déduit de $[\mathrm{OH^-}] = (K_s/C)^{1/n}$, soit $\mathrm{pH} = 14 - \frac{1}{n}(\mathrm{p}K_s + \log C)$.

**Cinétique électrochimique.** Une courbe intensité–potentiel qui ne décolle qu'au-delà d'une surtension traduit un couple **lent** (faible densité de courant d'échange) ; à trop forte surtension cathodique, c'est souvent la réduction du solvant (ici l'eau, dégagement de $\mathrm{H_2}$) qui prend le relais, ce qui dégrade le rendement faradique.

## Partie II — Décantation dans le traitement des eaux

Statique (Q14–Q20) puis dynamique (Q21). **Rappels de cours** : poussée d'Archimède = poids du volume de fluide déplacé ; frottement de Stokes $\vec{F} = -6\pi\eta r\vec{v}$ ; vitesse limite atteinte quand la résultante s'annule, avec $\tau_c = m/\lambda$ ($\lambda = 6\pi\eta r$) ; loi de Fick $\vec{j} = -D\overrightarrow{\mathrm{grad}}\,n$ ; régime permanent = divergence du courant total nulle.

### Q14
> [!INDICATION]
> Bilan des forces (poids, Archimède, Stokes) + seconde loi de Newton selon ez vertical descendant. Vitesse limite : résultante nulle. τc : mettre l'équation sous la forme dv/dt = (vl − v)/τc.

#### Solution
$$\frac{4}{3}\pi r^3 \rho_0 \frac{dv}{dt} = \frac{4}{3}\pi r^3 (\rho_0 - \rho_e) g - 6\pi\eta r\,v$$

$$\boxed{v_l = \frac{2 r^2 (\rho_0 - \rho_e) g}{9\eta} > 0}$$

La vitesse limite est descendante (selon $+\vec{e_z}$, car $\rho_0 > \rho_e$).

$$\boxed{\tau_c = \frac{2\rho_0 r^2}{9\eta}}$$

### Q15
> [!INDICATION]
> Courant de particules = densité × vitesse. Unité : particules/(m²·s).

#### Solution
$$\boxed{\vec{j} = n(z)\,v_l\,\vec{e_z}}$$

Unité : $[j] = \mathrm{m^{-2}\cdot s^{-1}}$.

### Q16
> [!INDICATION]
> Loi de Fick : jD = −D grad n, soit −D dn/dz ez. La sédimentation concentre les particules en bas : d'où vient le gradient, et vers où va le courant de diffusion ?

#### Solution
$$\vec{j_D} = -D\,\frac{dn}{dz}\,\vec{e_z}$$

$D$ en $\mathrm{m^2\cdot s^{-1}}$, $n$ en $\mathrm{m^{-3}}$. Le courant de diffusion va du fond (concentré) vers la surface (dilué) : il est **ascendant** (selon $-\vec{e_z}$ car $dn/dz > 0$).

### Q17
> [!INDICATION]
> Régime permanent : les deux courants verticaux se compensent (j + jD = 0). Résoudre l'équation différentielle en n(z), avec n(0) = n0.

> [!INDICATION]
> L'allure attendue : n croît avec z (les particules s'accumulent en fond de bassin) ; le graphe est une exponentielle croissante, de valeur n0 en z = 0.

#### Solution
$$n v_l = D\frac{dn}{dz}$$

$$\boxed{n(z) = n_0 \exp\left(\frac{v_l z}{D}\right)}$$

Graphe : exponentielle croissante de $n_0$ à $n(d_b) = n_0 e^{v_l d_b/D}$.

> [!METHODE]
> Bilan de courant en régime permanent : poser j_total = 0 (conservation des particules, pas d'accumulation locale), ce qui donne une équation différentielle du premier ordre en n(z).

### Q18
> [!INDICATION]
> Conservation du nombre de particules sur une tranche verticale (par unité de surface horizontale) : ∫₀^db n(z) dz = N0 db (remplissage initial uniforme). Intégrer l'exponentielle.

#### Solution
$$n_0\frac{D}{v_l}\left(e^{v_l d_b/D} - 1\right) = N_0 d_b$$

$$\boxed{n_0 = \frac{N_0\,v_l\,d_b}{D\left(e^{v_l d_b/D} - 1\right)}}$$

### Q19
> [!INDICATION]
> Temps de chute sur db à la vitesse vl ; temps de diffusion sur la distance db (analyse dimensionnelle : db²/D).

#### Solution
$$\boxed{\tau_S = \frac{d_b}{v_l}}$$

$$\boxed{\tau_D = \frac{d_b^2}{D}}$$

### Q20
> [!INDICATION]
> Réécrire n0 avec x = τS/τD. Quand a-t-on n0 << N0 ? (x/(eˣ−1) petit)

#### Solution
$$\boxed{n_0 = N_0\,\frac{\tau_S/\tau_D}{e^{\tau_S/\tau_D}-1}}$$

Clarification efficace si $n_0 \ll N_0$, soit $x \gg 1$ : $\boxed{\tau_S \gg \tau_D}$.

### Q21
> [!INDICATION]
> Temps de traversée τT = Lb/u. La particule tombe en τS = db/vl : condition de clarification avant la sortie ?

#### Solution
$$\boxed{\tau_T = \frac{L_b}{u}}$$

$$\boxed{\text{clarification efficace si } \tau_S \leq \tau_T}$$

#### Compléments de cours — Partie II (chute dans un fluide visqueux, diffusion)

**Chute d'une particule sphérique.** Bilan : poids, poussée d'Archimède ($-\frac{4}{3}\pi r^3\rho_e g$), frottement de Stokes ($-6\pi\eta r v$). Vitesse limite $v_l = \frac{2r^2(\rho_0-\rho_e)g}{9\eta}$ (loi de Stokes, régime laminaire $Re \ll 1$) ; temps d'établissement $\tau_c = \frac{2\rho_0 r^2}{9\eta}$.

**Diffusion.** Loi de Fick $\vec{j} = -D\overrightarrow{\mathrm{grad}}\,n$ ; équation de la diffusion $\frac{\partial n}{\partial t} = D\frac{\partial^2 n}{\partial z^2}$ ; temps de diffusion sur une distance $L$ : $L^2/D$. En régime permanent avec un courant convectif $n v_l$ compensé par la diffusion, le profil est exponentiel.

**Conservation sur une tranche.** En régime permanent, le flux total de particules à travers toute section horizontale est nul ; le nombre de particules par unité de surface dans une tranche verticale est donc conservé (égal à celui du remplissage initial uniforme $N_0 d_b$). C'est cette contrainte globale qui fixe $n_0$.

**Clarification.** On compare les temps caractéristiques : sédimentation $\tau_S = d_b/v_l$ (chute sur la hauteur du bassin) et diffusion $\tau_D = d_b^2/D$. La décantation statique n'est efficace ($n_0 \ll N_0$, eau claire en surface) que si la sédimentation l'emporte nettement, $\tau_S \gg \tau_D$ ; en dynamique, il faut en plus que la chute ait lieu avant la sortie du bassin, $\tau_S \leq \tau_T = L_b/u$.

## Partie III — Ferme solaire

**Rappel de cours** : onde électromagnétique plane progressive dans le vide ; valeur moyenne du vecteur de Poynting $\langle\vec{\Pi}\rangle = \frac{E_0^2}{2\mu_0 c}\vec{u}$ (impédance du vide $Z_0 = \mu_0 c \approx 377\ \Omega$) ; puissance = flux de Poynting à travers la surface.

### Q22
> [!INDICATION]
> Puissance surfacique moyenne reçue = valeur moyenne du vecteur de Poynting, avec E0 = 600 V/m. Énergie = puissance × surface × durée (1800 h). Rendement 20 %, puis diviser par 5 000 kWh/foyer.

> [!INDICATION]
> Attention aux unités : 1 W × 1 h = 1 Wh ; convertir en kWh.

#### Solution
$$\langle \Pi \rangle = \frac{E_0^2}{2\mu_0 c} = \frac{600^2}{2 \times 377} \approx 477\ \mathrm{W\cdot m^{-2}}$$

$$P = \langle\Pi\rangle S = 477 \times 2\times10^5 \approx 9{,}5\times10^7\ \mathrm{W}$$

$$E_{lum} = P\,\Delta t \approx 9{,}5\times10^7 \times 1800\ \mathrm{Wh} \approx 1{,}7\times10^8\ \mathrm{kWh}$$

$$E_{elec} = 0{,}20\,E_{lum} \approx 3{,}4\times10^7\ \mathrm{kWh}$$

$$\boxed{N = \frac{3{,}4\times10^7}{5\,000} \approx 6{,}9\times10^3 \ \text{foyers}}$$

> [!PIEGE]
> E0 = 600 V/m est l'amplitude maximale : la moyenne du carré donne le facteur 1/2. Ne pas oublier le rendement de 20 %.

#### Compléments de cours — Partie III (onde électromagnétique et bilan énergétique)

**Vecteur de Poynting.** Pour une onde électromagnétique plane progressive se propageant selon $\vec{u}$ dans le vide, $\vec{E}$ et $\vec{B}$ sont orthogonaux et en phase, avec $B = E/c$ ; la puissance surfacique instantanée est le vecteur de Poynting $\vec{\Pi} = \frac{\vec{E}\wedge\vec{B}}{\mu_0}$, de valeur moyenne $\langle\Pi\rangle = \frac{E_0^2}{2\mu_0 c} = \frac{E_0^2}{2 Z_0}$ ($Z_0 = \mu_0 c \approx 377\ \Omega$). C'est cette moyenne qui compte pour le bilan énergétique (l'éclairement « maximal » de l'énoncé correspond à l'amplitude $E_0$).

**Bilan énergétique d'un récepteur.** Puissance reçue $P = \langle\Pi\rangle S$ (surface réceptrice perpendiculaire à la propagation) ; énergie sur une durée $\Delta t$ : $E = P\Delta t$ ; énergie utile = rendement × énergie reçue ; nombre de foyers = énergie utile / consommation annuelle par foyer. Unités : $1\ \mathrm{W}\cdot 1\ \mathrm{h} = 1\ \mathrm{Wh} = 3\,600\ \mathrm{J}$.

## Partie IV — Séparateur à courants de Foucault

**Rappels de cours** : induction électromagnétique (flux variable par B(t) variable ou par déplacement dans B non uniforme) ; loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ ; force de Laplace volumique $\vec{j}\wedge\vec{B}$ ; théorème de l'énergie cinétique.

### Q23
> [!INDICATION]
> Deux cadres pour l'induction : champ B variable dans le temps (ARQS) ou circuit en mouvement dans un champ statique non uniforme.

#### Solution
(i) $\vec{B}$ variable au cours du temps (régime quasi stationnaire, effet « transformateur ») ; (ii) déplacement de la particule (conducteur) dans un champ $\vec{B}(x)$ non uniforme (effet « moteur »). Ici les deux : $\vec{B}(x,t)$ et $V(t)$.

### Q24
> [!INDICATION]
> Force de Laplace sur le volume τ : F = ∫ j∧B dV avec j = γE. Calculer e_y ∧ e_z, puis la moyenne temporelle de cos².

> [!INDICATION]
> La force est suivant e_x (direction du mouvement) ; en moyenne, <cos²(ωt−kx)> = 1/2 sur une période.

#### Solution
$$\vec{F} = \gamma\tau\,\vec{E}\wedge\vec{B} = \gamma\tau B_0^2\left(\frac{\omega}{k}-V(t)\right)\cos^2(\omega t - kx)\,\vec{e_x}$$

Si $\omega/k \gg V(t)$ et en moyennant ($\langle\cos^2\rangle = 1/2$) :

$$\boxed{\langle\vec{F}\rangle = \frac{\gamma\tau B_0^2\omega}{2k}\,\vec{e_x}}$$

### Q25
> [!INDICATION]
> Travail de la force moyenne sur la longueur a : ΔEc = <F> a. TEC : ½m(V²−V0²) = ΔEc, avec m = ρτ. Type 3 : γ = 0.

#### Solution
$$\Delta E_c = \frac{\gamma\tau B_0^2\omega a}{2k}$$

$$\boxed{V_1 = \sqrt{V_0^2 + \frac{\gamma B_0^2\omega a}{k\rho}}}$$

$$\boxed{V_3 = V_0}$$

### Q26
> [!INDICATION]
> Après le convoyeur, trajectoire parabolique ; la portée croît avec la vitesse de sortie. V1 > V3 : placer les bacs en conséquence.

#### Solution
```text
   convoyeur →  fin du tapis
                  │  parabole type 1 (V1 > V0) → bac 1, en aval (loin, à droite)
                  │  parabole type 3 (V0)      → bac 3, sous l'extrémité du tapis
                  ▼
```

### Q27
> [!INDICATION]
> Les particules aimantables sont attirées vers les zones de fort champ magnétique : où se trouve le fort champ ? Où tombent-elles ?

#### Solution
Elles sont attirées vers le **rotor aimanté** (zones de fort champ), restent accrochées au rotor et tombent **au voisinage immédiat du rotor** : bac placé sous le rotor.

#### Compléments de cours — Partie IV (induction et force de Laplace)

**Induction.** Un conducteur placé dans un champ magnétique variable (en temps ou en espace) est le siège d'un champ électrique induit (loi de Faraday) ; dans un conducteur, il apparaît des courants induits (courants de Foucault) de densité $\vec{j} = \gamma\vec{E}$, qui subissent la force de Laplace $\vec{j}\wedge\vec{B}$ — c'est le principe du freinage et du tri par courants de Foucault.

## Partie V — Turbine à gaz

**Rappels de cours** : PCI = énergie libérée par combustion d'une mole de carburant ; premier principe en régime permanent pour un écoulement : $q + w = \Delta h$ (énergie cinétique et potentielle négligées) ; turbine adiabatique réversible = isentropique ; pompe isenthalpique ; vapeur saturante à 1 bar : $T \approx 99{,}6\ °C$, $h_f \approx 417$, $h_g \approx 2\,675\ \mathrm{kJ\cdot kg^{-1}}$.

### Q28
> [!INDICATION]
> Écrire les deux combustions complètes. Comparer le CO₂ émis **par kJ produit** (et non par mole de carburant) : méthane 803 kJ pour 1 CO₂, fuel 7 600 kJ pour 16 CO₂.

#### Solution
$$\mathrm{CH_4 + 2O_2 = CO_2 + 2H_2O}$$

$$\frac{1}{803}\ \mathrm{mol\ CO_2/kJ}$$

$$\mathrm{C_{16}H_{34} + \frac{49}{2}O_2 = 16CO_2 + 17H_2O}$$

$$\frac{16}{7\,600} = \frac{1}{475}\ \mathrm{mol\ CO_2/kJ}$$

$\frac{1}{475} \approx 1{,}7\times\frac{1}{803}$ : **le fuel émet ≈ 1,7 fois plus de CO₂ par kJ produit**.

### Q29
> [!INDICATION]
> Cycle de Hirn sur log P–h : 1→2 isobare 10 bar, 2→3 isentropique jusqu'à 1 bar, 3→4 isobare 1 bar (condensation totale), 4→1 pompe isenthalpique. h1 = h4 (isenthalpique) ; h3 = hg(1 bar), h4 = hf(1 bar) ; h2 lu tel que s2 = s3.

#### Solution
| Point | $T$ (°C) | $P$ (bar) | $h$ (kJ·kg⁻¹) | État |
|---|---|---|---|---|
| 1 | ≈ 100 | 10 | ≈ 417 ($h_1=h_4$) | liquide |
| 2 | ≈ 370 (lu) | 10 | ≈ 3 200 ($s_2=s_3$) | vapeur surchauffée |
| 3 | ≈ 100 (99,6) | 1 | ≈ 2 675 | vapeur saturante $x_v=1$ |
| 4 | ≈ 100 (99,6) | 1 | ≈ 417 | liquide saturé $x_v=0$ |

(Diagramme $\log P$–$h$ en image : valeurs issues des tables de vapeur d'eau, $s_g(1\ \mathrm{bar}) \approx 7{,}36\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$ — limite signalée dans la revue.)

### Q30
> [!INDICATION]
> Premier principe en régime permanent : turbine adiabatique → w = Δh ; échangeurs isobares → q = Δh. Rendement = w utile / q fournie.

> [!INDICATION]
> Valeurs de h : h1 = h4 (pompe isenthalpique) ; h3 et h4 = enthalpies de vapeur/liquide saturés à 1 bar (tables ou diagramme) ; h2 lu à 10 bar tel que s2 = s3 (détente isentropique).

#### Solution
$$\boxed{w_{iT} = h_2 - h_3 \approx 520\ \mathrm{kJ\cdot kg^{-1}}}$$
$$\boxed{q_{GV} = h_2 - h_1 \approx 2\,780\ \mathrm{kJ\cdot kg^{-1}}}$$
$$\boxed{q_{Cond} = h_4 - h_3 \approx -2\,258\ \mathrm{kJ\cdot kg^{-1}}}$$

Le circuit secondaire récupère $|q_{Cond}| = h_3 - h_4$.
$$\boxed{\eta = \frac{h_2-h_3}{h_2-h_1} \approx 0{,}19}$$

### Q31
> [!INDICATION]
> Bilan de puissance : P = Dm × w utile (alternateur parfait).

#### Solution
$$\boxed{D_{m1} = \frac{250}{520} \approx 0{,}48\ \mathrm{kg\cdot s^{-1}}}$$

#### Compléments de cours — Partie V (thermodynamique des machines)

**Combustion et PCI.** Comparer les carburants « à énergie produite égale » : masse (ou moles) de CO₂ émise par kJ = (nombre de C du carburant)/(PCI molaire).

**Premier principe en régime permanent** pour un système ouvert parcouru par un débit massique $D_m$ : $D_m\,\Delta h = P + Q$ (écoulement, énergie cinétique/potentielle négligées). Turbine adiabatique réversible : $w = \Delta h$ (isentropique). Échangeur sans travail : $q = \Delta h$. Pompe isenthalpique : $h_1 = h_4$. Rendement d'un moteur thermique : $\eta = |w|/q_{chaude}$.

## Partie VI — Machine synchrone

**Rappels de cours** : théorème d'Ampère $\oint\vec{H}\cdot d\vec{l} = \sum I_{enlacés}$ ; relations de passage $\vec{B} = \mu_0\vec{H}$ (air) et $\vec{B} = \mu_0\mu_r\vec{H}$ (fer) ; conservation du flux magnétique ; énergie magnétique $\frac{B^2}{2\mu_0}$ par unité de volume ; champ tournant diphasé ; $\Gamma = \partial W_m/\partial\theta$ à flux... (dérivée partielle de l'énergie magnétique par rapport à l'angle du rotor).

### Q32
> [!INDICATION]
> Observer les lignes de champ de la figure 7 : où sont-elles resserrées (B intense) ? Où sont-elles écartées (B faible) ?

#### Solution
B non uniforme : **maximal dans l'entrefer** (et près des conducteurs), **minimal dans l'air extérieur** au circuit magnétique.

### Q33
> [!INDICATION]
> Théorème d'Ampère sur la ligne de champ moyenne : la ligne traverse l'entrefer deux fois (2e) et le fer une fois (Lfer). Une spire → courant enlacé i1(t).

#### Solution
$$\boxed{2e\,H_{air} + L_{fer}\,H_{fer} = i_1(t)}$$

### Q34
> [!INDICATION]
> Exprimer Hair et Hfer en fonction de B (Bair ≈ Bfer = B), reporter dans Ampère, et négliger Lfer/μr devant 2e (car μr e >> Lfer).

#### Solution
$$B = \frac{\mu_0 i_1(t)}{2e + L_{fer}/\mu_r} \approx \boxed{\frac{\mu_0 i_1(t)}{2e}}$$

### Q35
> [!INDICATION]
> Une spire crée dans l'entrefer un champ radial qui change de signe en traversant chaque conducteur : fonction carrée de θ, de période 2π.

#### Solution
$$B_{spire}(\theta,t) = +B\ \text{sur } \left]0,\pi\right[$$

$$B_{spire}(\theta,t) = -B\ \text{sur } \left]-\pi,0\right[$$

(allure : créneau, amplitude B, impaire, période 2π — pour $i_1 > 0$.)

### Q36
> [!INDICATION]
> Trois créneaux décalés de α ≈ π/6 : sommer les trois fonctions carrées et décrire l'allure résultante (paliers de largeur π/6).

#### Solution
Allure en **escalier à six paliers** ($3B, B, -B, -3B$ sur $[0,\pi[$, symétrique ensuite), impaire, de période $2\pi$ — qui approche un cosinus, d'où l'admission $B_1 = K i_1\cos\theta$.

### Q37
> [!INDICATION]
> Sommer B1 et B2, utiliser i1 = Imax cos(ωs t), i2 = Imax sin(ωs t) et la formule cos(a−b). Montrer que la distribution tourne à ωs.

> [!INDICATION]
> La forme cos(θ − ωs t) est celle d'un profil qui se translate à la vitesse angulaire ωs : à chaque instant, le maximum est en θ = ωs t.

#### Solution
$$\vec{B_s} = B_{s0}\cos(\theta - \omega_s t)\,\vec{e_r}$$

$$B_{s0} = K I_{max}$$

**Champ tournant** à la vitesse angulaire $\omega_s\,\vec{e_z}$.

### Q38
> [!INDICATION]
> Énergie magnétique volumique B²/(2μ0), intégrée sur le volume de l'entrefer (élément de volume e Re dθ dz). Ne pas intégrer.

#### Solution
$$W_m = \int_{V_{entrefer}} \frac{(\vec{B_s}+\vec{B_R})^2}{2\mu_0}\,dV = \frac{eR_e}{2\mu_0}\int_0^{L_e}\!\!\int_0^{2\pi} (\vec{B_s}+\vec{B_R})^2\,d\theta\,dz$$

### Q39
> [!INDICATION]
> Unité de Re Le e : m³. Quels paramètres géométriques de l'entrefer sont Re et Le ?

#### Solution
$\mathrm{m^3}$ : volume de l'entrefer. $R_e$ = rayon moyen de l'entrefer, $L_e$ = longueur axiale de la machine.

### Q40
> [!INDICATION]
> Dériver l'expression admise de Wm par rapport à θR (dérivée de cos(ωs t − θR)), puis remplacer θR = Ωt + θ0.

> [!INDICATION]
> Attention au signe : d/dθR cos(ωs t − θR) = +sin(ωs t − θR).

#### Solution
$$\boxed{\Gamma_z(t) = \frac{\pi R_e L_e e\,B_{r0}B_{s0}}{\mu_0}\sin\left((\omega_s-\Omega)t - \theta_0\right)}$$

### Q41
> [!INDICATION]
> La moyenne d'une sinusoïde de pulsation (ωs − Ω) est non nulle seulement si ωs = Ω : nommer cette condition. Puis calculer la moyenne.

#### Solution
Condition de **synchronisme** $\Omega = \omega_s$ :

$$\boxed{\langle\Gamma_z\rangle = -\frac{\pi R_e L_e e\,B_{r0}B_{s0}}{\mu_0}\sin\theta_0}$$

### Q42
> [!INDICATION]
> Alternateur = couple résistant (Γ < 0) ; moteur stable = couple moteur (Γ > 0) avec stabilité autour du maximum de couple. Signe de sin θ0 dans chaque cas.

#### Solution
Alternateur : $\sin\theta_0 > 0$, $\boxed{\theta_0 \in \left]0,\pi\right[}$. Moteur stable : $\sin\theta_0 < 0$, $\boxed{\theta_0 \in \left]-\pi,0\right[}$ (stable autour de $-\pi/2$).

#### Compléments de cours — Partie VI (machine synchrone)

**Circuit magnétique avec entrefer.** Théorème d'Ampère sur une ligne moyenne : $N i = H_{fer}L_{fer} + 2H_{air}e$. Avec $B_{air} \approx B_{fer} = B$ (conservation du flux) et $\mu_r e \gg L_{fer}$ (l'entrefer domine la réluctance) : $B \approx \frac{\mu_0 N i}{2e}$.

**Champ tournant diphasé.** Deux enroulements en quadrature spatiale, alimentés en courants sinusoïdaux déphasés de $\pi/2$ : $\vec{B_s} = B_{s0}\cos(\theta - \omega_s t)\vec{e_r}$, champ tournant à $\omega_s$. Le rotor (alimenté en continu, champ $B_{r0}\cos(\theta_R - \theta)$) ne peut fournir un couple moyen que s'il tourne à la vitesse du champ tournant : **condition de synchronisme** $\Omega = \omega_s$. Couple : $\langle\Gamma\rangle = -C\sin\theta_0$ ; alternateur ($\theta_0 \in \left]0,\pi\right[$, couple résistant), moteur stable ($\theta_0 \in \left]-\pi,0\right[$, autour de $-\pi/2$).

**Énergie et couple électromagnétiques.** Densité volumique d'énergie magnétique $\frac{B^2}{2\mu_0}$ dans l'entrefer (le fer canalise le flux, l'énergie y est concentrée) ; pour un entrefer cylindrique de rayon $R_e$, de longueur $L_e$ et de largeur $e$, $dV = eR_e\,d\theta\,dz$. Le couple sur le rotor s'obtient par dérivation virtuelle : $\Gamma_z = \frac{\partial W_m}{\partial\theta_R}$ (à courants maintenus). En ne gardant que le terme lent, $W_m$ contient $\cos(\omega_s t - \theta_R)$, d'où un couple sinusoïdal en $(\omega_s - \Omega)t - \theta_0$ : la moyenne n'est non nulle qu'à synchronisme.

**Allures de champ d'une spire et d'un enroulement.** Une spire donne dans l'entrefer un créneau en $\theta$ (amplitude $B$, changement de signe aux conducteurs) ; trois spires décalées de $\alpha$ donnent un escalier à six paliers qui approche le cosinus — d'où le modèle $B_1 = K i_1\cos\theta$ retenu par l'énoncé.

## Bilan

**Méthodes à retenir** :

- Diagrammes E–pH : NO, couples acido-basiques (frontière verticale), convention des frontières dissoutes (égalité en élément), $\log K = n\Delta E^\circ/0{,}059$, $K_s$ à la frontière solide/dissous (Q1–Q4). Électrolyse trois électrodes, loi de Faraday (Q7–Q13).
- Chute dans un fluide visqueux : vitesse limite de Stokes $v_l = 2r^2\Delta\rho g/(9\eta)$, $\tau_c = 2\rho_0 r^2/(9\eta)$ ; loi de Fick et profil exponentiel en régime permanent ; clarification si $\tau_S \gg \tau_D$ (statique) ou $\tau_S \leq \tau_T$ (dynamique) (Q14–Q21).
- Onde plane : $\langle\Pi\rangle = E_0^2/(2\mu_0 c)$ ; bilan énergétique avec rendement (Q22).
- Induction + force de Laplace moyenne $\langle F\rangle = \gamma\tau B_0^2\omega/(2k)$ ; tri par portée (Q23–Q27).
- PCI et comparaison de CO₂ par kJ ; cycle de Hirn, premier principe en régime permanent ($w=\Delta h$ adiabatique, $q=\Delta h$ isobare), $\eta \approx 19\ \%$ (Q28–Q31).
- Machine synchrone : Ampère + entrefer ($B \approx \mu_0 Ni/2e$), champ tournant, couple $\Gamma = \partial W_m/\partial\theta_R$, synchronisme $\Omega = \omega_s$ (Q32–Q42).

**Pré-requis à revoir** : nombres d'oxydation et lois de Nernst, produit de solubilité, loi de Faraday, frottement de Stokes et diffusion de Fick, vecteur de Poynting, induction et loi d'Ohm locale, premier principe en régime permanent et vapeur d'eau (tables), théorème d'Ampère et énergie magnétique.

**Questions classiques transposables** : Q2–Q4 (diagramme E–pH calculatoire), Q12 (Faraday), Q14/Q17 (Stokes + Fick), Q22 (Poynting), Q24 (Laplace moyenne), Q30 (cycle de Hirn), Q37/Q41 (champ tournant et synchronisme).

**Limites** : figures extraites en images non OCRisées (diagrammes E–pH, courbe $J(E)$, schémas, diagramme $\log P$–$h$) — méthodes données, valeurs déduites du texte ou des tables standard ; la revue détaille ces limites.
