# CCINP PSI — Physique-chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6207d80755c9d9d625a7c7182a43c8b12f818a4a#diff-7a885c8789a8fe787324a05aa3b6c15af90d2cb062e43a15c0b777437ce3d628) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière PSI (PSI2PC, session 2022), durée 4 h, calculatrices interdites. Le sujet comporte **six parties indépendantes** et **42 questions**, avec des données en fin d'énoncé (potentiels standard à 298 K, pouvoirs calorifiques du méthane et du fuel, $\mu_0$, $1\ \mathrm{ha} = 10^4\ \mathrm{m^2}$) :

- **Partie I — Traitement des effluents et récupération de métaux précieux** (Q1–Q13) : diagramme E–pH du chrome, précipitation de Cr(OH)₃, constante d'équilibre acido-basique et redox, décyanuration par l'eau de javel, électrolyse sélective de l'or (montage trois électrodes, courbe intensité–potentiel) ;
- **Partie II — Décantation dans le traitement des eaux** (Q14–Q21) : vitesse limite de chute (frottement de Stokes), loi de Fick, profil de concentration en régime permanent, clarification statique puis dynamique ;
- **Partie III — Ferme solaire** (Q22) : vecteur de Poynting d'une onde électromagnétique plane, bilan énergétique annuel ;
- **Partie IV — Séparateur à courants de Foucault** (Q23–Q27) : induction électromagnétique, force de Laplace moyenne, tri des déchets conducteurs/inertes/aimantables ;
- **Partie V — Turbine à gaz** (Q28–Q31) : comparaison des émissions de CO₂ méthane/fuel, cycle de Hirn de l'eau sur le diagramme $\log P$–$h$, rendement, débit massique ;
- **Partie VI — Machine synchrone** (Q32–Q42) : théorème d'Ampère dans le circuit magnétique, champ tournant diphasé, énergie magnétique de l'entrefer, couple électromagnétique et condition de synchronisme.

## Partie I — Traitement des effluents et récupération de métaux précieux

Déchromatation (Q1–Q4), décyanuration (Q5–Q6), récupération de l'or résiduel (Q7–Q13).

### Q1
#### Solution

Nombres d'oxydation du chrome (O à −II, H à +I) :

- $\mathrm{Cr_2O_7^{2-}}$ : $2x - 14 = -2$, soit $x = +\mathrm{VI}$ ;
- $\mathrm{CrO_4^{2-}}$ : $x = +\mathrm{VI}$ ;
- $\mathrm{Cr^{3+}}$ et $\mathrm{Cr(OH)_3(s)}$ : $+\mathrm{III}$ ;
- $\mathrm{Cr^{2+}}$ : $+\mathrm{II}$ ;
- $\mathrm{Cr(s)}$ : $0$.

Le chrome garde le même nombre d'oxydation lors de la transformation du dichromate en chromate. En équilibrant avec l'eau, on obtient

$$\mathrm{Cr_2O_7^{2-} + H_2O = 2\,CrO_4^{2-} + 2\,H^+}$$

Le dichromate est la **forme acide** de ce système. Sa réaction avec l'eau libère deux protons sans échange d'électrons. Le chromate est la **forme basique** favorisée quand le pH augmente.

Allure du diagramme E–pH (tracé pour $C = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$, frontière verticale entre dichromate et chromate à pH = 6,7) :

```text
 E (V/ESH)
  1,5 │       Cr₂O₇²⁻           │           CrO₄²⁻
      │╲                        │
      │   ╲                     │
  1,0 │       ╲                 │
      │           ╲             │
  0,8 │               ●         │
      │               │    ╲    │
  0,5 │               │         ●
      │    Cr³⁺       │               ╲
      │               │                     ╲
    0 │               │                           ╲
      │               │                                  ╲
 −0,2 │               │      Cr(OH)₃(s)                        ╲
 −0,4 │───────────────●
      │                   ╲
      │     Cr²⁺            ╲
 −0,9 │───────────────────────────●
      │                                  ╲
      │             Cr(s)                       ╲
      │                                                ╲     ╲
 −1,5 └───────────────┬─────────┬────────────┬───────────────┬─→ pH
      0               4        6,7          10              14
```

- $\mathrm{Cr_2O_7^{2-}}$ : pH < 6,7 et E élevé (haut, à gauche) ;
- $\mathrm{CrO_4^{2-}}$ : pH > 6,7 et E élevé (haut, à droite) ;
- $\mathrm{Cr^{3+}}$ : pH acide, E intermédiaire ; $\mathrm{Cr^{2+}}$ : entre le métal et le chrome(III), jusqu’à pH voisin de 7 ;
- $\mathrm{Cr(OH)_3(s)}$ : pH supérieur à 4 (frontière avec $\mathrm{Cr^{3+}}$ vers pH ≈ 4), E intermédiaire ;
- $\mathrm{Cr(s)}$ : E très bas, quel que soit le pH.

### Q2
#### Solution

La frontière $\mathrm{Cr^{3+}/Cr(OH)_3(s)}$ se lit sur la figure 1 pour $C = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$ :

$$\boxed{\mathrm{pH}_{\text{début}} \approx 4{,}0}$$

Au seuil de précipitation, $[\mathrm{Cr^{3+}}] \simeq 10^{-1}\ \mathrm{mol\cdot L^{-1}}$ et $[\mathrm{OH^-}] \simeq 10^{4-14}\ \mathrm{mol\cdot L^{-1}}$. En rapportant les concentrations à $1\ \mathrm{mol\cdot L^{-1}}$, on obtient

$$K_s = [\mathrm{Cr^{3+}}][\mathrm{OH^-}]^3 \simeq 10^{-1}\times(10^{-10})^3$$

$$\boxed{K_s \simeq 10^{-31}\quad (\mathrm{p}K_s \simeq 31)}$$

### Q3
#### Solution

Sur la frontière verticale qui sépare les deux espèces dissoutes (pH = 6,7), la convention « autant d'élément chrome dans chaque espèce » s'écrit $2[\mathrm{Cr_2O_7^{2-}}] = [\mathrm{CrO_4^{2-}}]$, et la concentration totale en élément chrome dissous vaut $C = 2[\mathrm{Cr_2O_7^{2-}}] + [\mathrm{CrO_4^{2-}}] = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$, d'où $[\mathrm{CrO_4^{2-}}] = C/2$ et $[\mathrm{Cr_2O_7^{2-}}] = C/4$. Alors :

$$K_1 = \frac{[\mathrm{CrO_4^{2-}}]^2\,[\mathrm{H^+}]^2}{[\mathrm{Cr_2O_7^{2-}}]} = C\,[\mathrm{H^+}]^2$$

$$\begin{aligned}
\mathrm{p}K_1 &= -\log\left(C\,[\mathrm{H^+}]^2\right) \\
&= 2\,\mathrm{pH}_{\text{frontière}} - \log C \\
&= 2 \times 6{,}7 + 1
\end{aligned}$$

$$\boxed{\mathrm{p}K_1 \approx 14{,}4}$$

### Q4
#### Solution

Demi-équations :

$$\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- = 2\,Cr^{3+} + 7\,H_2O}$$

$$E^\circ(\mathrm{Cr_2O_7^{2-}/Cr^{3+}}) = 1{,}33\ \mathrm{V}$$

$$\mathrm{HSO_3^- + H_2O = SO_4^{2-} + 3\,H^+ + 2\,e^-}$$

$$E^\circ(\mathrm{SO_4^{2-}/HSO_3^-}) = 0{,}17\ \mathrm{V}$$

En combinant (réduction × 1, oxydation × 3, six électrons échangés) :

$$\boxed{\mathrm{Cr_2O_7^{2-} + 3\,HSO_3^- + 5\,H^+ = 2\,Cr^{3+} + 3\,SO_4^{2-} + 4\,H_2O}}$$

$$\log K_2 = \frac{6\,\left(E^\circ_{\mathrm{ox}} - E^\circ_{\mathrm{red}}\right)}{0{,}059} = \frac{6 \times (1{,}33 - 0{,}17)}{0{,}059} \approx 118$$

$$\boxed{K_2 \approx 10^{118}}$$

**Conclusion** : $K_2 \gg 1$, la réduction des ions dichromate par les ions hydrogénosulfite est **quasi totale** en milieu acide.

### Q5
#### Solution

À pH 12, la frontière oblique $\mathrm{ClO^-/Cl^-}$ de la figure 2 se situe vers $+1{,}0\ \mathrm{V}$. Pour comparer les deux couples **au même pH**, on écrit

$$\mathrm{CNO^- + 2\,H^+ + 2\,e^- = CN^- + H_2O}$$

À concentrations égales en cyanate et en cyanure, la loi de Nernst à 298 K donne, en volts,

$$E_{\mathrm{CNO^-/CN^-}} = -0{,}13 - 0{,}059\,\mathrm{pH} \simeq -0{,}84.$$

Les domaines de $\mathrm{CN^-}$ (au-dessous de cette frontière) et de $\mathrm{ClO^-}$ (au-dessus de la sienne) sont disjoints, avec un écart d'environ $1{,}8\ \mathrm{V}$. La réaction

$$\mathrm{CN^- + ClO^- = CNO^- + Cl^-}$$

est donc fortement déplacée vers la droite : elle est **quasi totale**.

### Q6
#### Solution

Le petit domaine de $\mathrm{Cl_2}$ de la figure 2 s'arrête vers pH 2. La verticale à pH 7,5 sépare $\mathrm{HClO}$ et $\mathrm{ClO^-}$. En milieu très acide, les ions hypochlorite et chlorure de l'eau de Javel réagissent en formant du dichlore, gaz très toxique.

$$\boxed{\mathrm{ClO^- + Cl^- + 2\,H^+ = Cl_2 + H_2O}}$$

C'est pourquoi il est déconseillé d'utiliser l'eau de javel en milieu trop acide.

### Q7
#### Solution

Montage à trois électrodes dans le même bain (solution d'ions aurocyanure) : le générateur réglable $e$ débite dans la boucle E.T.–C.E. avec le milliampèremètre en série ; le millivoltmètre est branché entre E.T. et l'électrode de référence (aucun courant ne doit la traverser) :

```text
                  générateur réglable e
          ┌──←── mA ─── (+)   (−) ───←──────┐
          │                                 │
          │                ┌── (−) mV (+)───┤
          │                │                │
       │  │                │                │  │
       │ C.E.           E.réf.            E.T. │
       │  └················→················┘  │
       │               solution                │
       └───────────────────────────────────────┘
```

Les flèches donnent le sens du courant en mode cathodique (Q10). Les pointillés figurent le trajet du courant dans la solution. La référence est reliée uniquement à la borne négative du millivoltmètre.

### Q8
#### Solution

Le millivoltmètre doit avoir une **impédance d'entrée très grande** (idéalement infinie), pour que le courant qui traverse l'électrode de référence soit négligeable : sinon on polariserait E.réf. et la mesure du potentiel de l'électrode de travail serait faussée.

### Q9
#### Solution

En mode cathodique, l'électrode de travail réduit les ions aurocyanure :

$$\boxed{\mathrm{Au(CN)_2^- + e^- = Au(s) + 2\,CN^-}}$$

### Q10
#### Solution

Par convention, $I > 0$ circule de l'électrode de travail vers la solution. En mode cathodique (réduction à E.T.), les électrons arrivent à E.T. par le circuit extérieur et, dans la solution, le courant va de C.E. vers E.T. : le courant conventionnel de E.T. vers la solution est donc **négatif** :

$$\boxed{I < 0 \ \text{(courant cathodique)}}$$

Cohérent avec la figure 3, où $J < 0$ pour $E < -0{,}6\ \mathrm{V}$.

### Q11
#### Solution

Sur la figure 3, le courant cathodique apparaît dès que le potentiel passe au-dessous du potentiel d'équilibre lu vers $-0{,}6\ \mathrm{V}$. L'absence de plage à courant nul discernable caractérise un système **rapide à l'échelle du tracé**.

**Du seul point de vue cinétique, oui.** Quand le potentiel diminue, $|J|$ augmente sans palier visible sur la courbe. Le dépôt d'or s'accélère. À potentiel trop négatif, la réduction concurrente de l'eau peut toutefois dégager du dihydrogène et abaisser le rendement faradique du dépôt.

$$\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,OH^-}$$

### Q12
#### Solution

À $E = -1{,}4\ \mathrm{V}$, la figure 3 donne $J \approx -7{,}5\ \mathrm{mA\cdot cm^{-2}}$. Comme $1\ \mathrm{mA\cdot cm^{-2}} = 10\ \mathrm{A\cdot m^{-2}}$, on a

$$\boxed{J \approx -75\ \mathrm{A\cdot m^{-2}}}$$

Rendement faradique de 100 % : un électron par atome d'or, donc $n(\mathrm{Au}) = Q/F = |J|\,S\,\Delta t / F$, d'où :

$$\boxed{m(\mathrm{Au(s)}) = \frac{|J|\,S\,\Delta t\,M(\mathrm{Au})}{F} = -\frac{J\,S\,\Delta t\,M(\mathrm{Au})}{F}\ \text{(car } J < 0\text{)}}$$

### Q13
#### Solution

L'énergie électrique consommée vaut $W = U\,|I|\,\Delta t = U\,|J|\,S\,\Delta t$ ($U$ est la tension positive aux bornes de la cellule). Pour une masse $m$ d'or fixée, la charge $Q = F\,m/M(\mathrm{Au})$ est fixée d'après Q12. Ainsi,

$$W = U\,Q = \frac{U\,F\,m}{M(\mathrm{Au})}$$

**À tension de cellule et rendement fixés**, l'énergie est indépendante de $S$. Pour une même densité de courant, augmenter la surface réduit la durée d'électrolyse.

**À masse et durée imposées**, le courant total est fixé. Augmenter $S$ réduit alors $|J|=|I|/S$. D'après la figure 3, la cathode peut fonctionner à un potentiel moins négatif. À potentiel d'anode et chute ohmique inchangés, la tension nécessaire diminue, donc aussi le coût énergétique.

## Partie II — Décantation dans le traitement des eaux

Décantation statique (Q14–Q20), clarification dynamique (Q21).

### Q14
#### Solution

Bilan des forces sur une particule sphérique de rayon $r$ : poids $\frac{4}{3}\pi r^3 \rho_0 g\,\vec{e_z}$, poussée d'Archimède $-\frac{4}{3}\pi r^3 \rho_e g\,\vec{e_z}$, frottement fluide $-6\pi\eta r\,\vec{v}$. La seconde loi de Newton selon $\vec{e_z}$ (vertical descendant) donne :

$$\frac{4}{3}\pi r^3 \rho_0 \frac{dv}{dt} = \frac{4}{3}\pi r^3 (\rho_0 - \rho_e) g - 6\pi\eta r\,v$$

En régime permanent ($dv/dt = 0$) :

$$\boxed{v_l = \frac{2 r^2 (\rho_0 - \rho_e) g}{9\eta}}$$

**Signe** : $\rho_0 > \rho_e$, donc $v_l > 0$ : la vitesse limite est **descendante** (selon $+\vec{e_z}$).

Le temps caractéristique d'établissement s'identifie en écrivant $dv/dt = (v_l - v)/\tau_c$ :

$$\boxed{\tau_c = \frac{\frac{4}{3}\pi r^3 \rho_0}{6\pi\eta r} = \frac{2\rho_0 r^2}{9\eta}}$$

### Q15
#### Solution

Le courant convectif de particules est le produit de la densité par la vitesse :

$$\boxed{\vec{j} = n(z)\,v_l\,\vec{e_z}}$$

Unité de $j$ : des particules par mètre carré et par seconde, soit $\mathrm{m^{-2}\cdot s^{-1}}$.

### Q16
#### Solution

**Loi de Fick** : $\vec{j_D} = -D\,\overrightarrow{\mathrm{grad}}\,n$, soit ici

$$\vec{j_D} = -D\,\frac{dn}{dz}\,\vec{e_z}$$

Les unités sont $\mathrm{m^2\cdot s^{-1}}$ pour $D$ et $\mathrm{m^{-3}}$ pour $n$. Le gradient s'exprime en $\mathrm{m^{-4}}$.

La densité de courant $j_D$ s'exprime en $\mathrm{m^{-2}\cdot s^{-1}}$.

La sédimentation concentre les particules vers le fond ($z = d_b$) : il existe un gradient de concentration, d'où un courant de diffusion des zones concentrées (fond) vers les zones diluées (surface). Ce courant est donc **ascendant** (selon $-\vec{e_z}$, puisque $dn/dz > 0$ entraîne $j_D < 0$).

### Q17
#### Solution

En régime permanent, les deux courants se compensent : $j + j_D = 0$, soit

$$n(z)\,v_l = D\,\frac{dn}{dz}$$

$$\frac{dn}{n} = \frac{v_l}{D}\,dz$$

$$\boxed{n(z) = n_0 \exp\left(\frac{v_l\,z}{D}\right)}$$

Le profil est croissant et convexe, de $n_0$ à $n(d_b)=n_0 e^{v_l d_b/D}$. Sa pente initiale vaut $n_0v_l/D$.

```text
 n(z)
   ↑
   │                         ● n(d_b)
   │                        ╱┊
   │                       ╱ ┊
   │                     ╱   ┊
   │                  ╱      ┊
   │             _.-´        ┊
n₀ ●__..--''´                ┊
   └─────────────────────────┴──→ z
   0                        d_b
```

### Q18
#### Solution

Conservation du nombre de particules sur une tranche verticale du bassin (par unité de surface horizontale) : le nombre total de particules dans la tranche est conservé et vaut $N_0\,d_b$ (remplissage initial uniforme) :

$$\int_0^{d_b} n(z)\,dz = N_0\,d_b$$

$$n_0 \int_0^{d_b} e^{v_l z/D}\,dz = n_0\,\frac{D}{v_l}\left(e^{v_l d_b/D} - 1\right) = N_0\,d_b$$

$$\boxed{n_0 = \frac{N_0\,v_l\,d_b}{D\left(e^{v_l d_b/D} - 1\right)}}$$

### Q19
#### Solution

$$\boxed{\tau_S = \frac{d_b}{v_l}} \quad \text{(temps de sédimentation : chute sur la hauteur } d_b\text{)}$$

$$\boxed{\tau_D = \frac{d_b^2}{D}} \quad \text{(temps de diffusion sur la hauteur } d_b\text{)}$$

### Q20
#### Solution

Avec $x = \tau_D/\tau_S = v_l d_b/D$, l'expression de Q18 se réécrit :

$$\boxed{n_0 = N_0\,\frac{\tau_D/\tau_S}{e^{\tau_D/\tau_S} - 1}}$$

La clarification statique est efficace lorsque $n_0 \ll N_0$, c'est-à-dire lorsque $x \gg 1$ ($x/(e^x - 1) \sim x e^{-x}$) :

$$\boxed{\text{condition : } \tau_S \ll \tau_D}$$

(la sédimentation doit être beaucoup plus rapide que la diffusion sur la hauteur du bassin).

### Q21
#### Solution

Temps de traversée du bassin à la vitesse horizontale $u$ :

$$\boxed{\tau_T = \frac{L_b}{u}}$$

La clarification dynamique est efficace si les particules ont le temps de tomber au fond ($\tau_S = d_b/v_l$) avant que l'eau n'atteigne la sortie ($\tau_T$) :

$$\boxed{\text{condition : } \tau_S < \tau_T}$$

$$\frac{d_b}{v_l}<\frac{L_b}{u}$$

En cas d'égalité, une particule entrée en surface atteint le fond juste à la sortie du bassin.

## Partie III — Ferme solaire

### Q22
#### Solution

On modélise le rayonnement par une onde plane progressive sinusoïdale en incidence normale. Dans l'air assimilé au vide, la norme du vecteur de Poynting moyen vaut $\langle \Pi \rangle = \dfrac{E_0^2}{2\mu_0 c}$ (avec $\mu_0 c \approx 377\ \Omega$) :

$$\langle \Pi \rangle = \frac{600^2}{2 \times 4\pi\times10^{-7} \times 3\times10^8} \approx 477\ \mathrm{W\cdot m^{-2}}$$

Puissance lumineuse reçue par les panneaux ($S = 20\ \mathrm{ha} = 2\times10^5\ \mathrm{m^2}$) :

$$P = \langle \Pi \rangle S \approx 477 \times 2\times10^5 \approx 9{,}5\times10^7\ \mathrm{W}$$

Énergie lumineuse reçue pendant $\Delta t = 1800\ \mathrm{h}$ :

$$E_{lum} = P\,\Delta t \approx 9{,}5\times10^7 \times 1800\ \mathrm{Wh} \approx 1{,}7\times10^8\ \mathrm{kWh}$$

Énergie électrique produite (rendement 20 %) :

$$E_{elec} = 0{,}20 \times E_{lum} \approx 3{,}4\times10^7\ \mathrm{kWh}$$

Nombre de foyers (5 000 kWh par foyer et par an) :

$$\boxed{N = \frac{E_{elec}}{5\,000\ \mathrm{kWh}} \approx 6{,}9\times10^3 \ \text{foyers} \ \approx 7\,000\ \text{foyers}}$$

Ce résultat est un **bilan annuel**. Une alimentation continue sans autre apport demanderait de stocker l'énergie produite en excès pour les périodes sans soleil.

## Partie IV — Séparateur à courants de Foucault

### Q23
#### Solution

D'après la loi de Faraday, une variation du flux magnétique à travers un circuit induit une force électromotrice $\mathcal{E}=-d\Phi/dt$. Elle peut provenir d'un **champ variable dans le temps** à circuit fixe ou du **mouvement ou de la déformation du circuit** dans un champ permanent. Par exemple, une rotation peut faire varier le flux même en champ uniforme. Ici, la particule se déplace dans un champ qui varie aussi avec le temps.

### Q24
#### Solution

Les dimensions de la particule étant petites devant $1/k$, les champs sont pratiquement uniformes dans son volume. D'après la loi d'Ohm locale $\vec{j}=\gamma\vec{E}$. La force volumique de Laplace $\vec{j}\wedge\vec{B}$ s'intègre donc sur le volume $\tau$ selon

$$\vec{F} = \gamma\,\tau\,\vec{E} \wedge \vec{B}$$

Avec $\vec{E} = B_0\left(\frac{\omega}{k} - V(t)\right)\cos(\omega t - kx)\,\vec{e_y}$ et $\vec{B} = B_0\cos(\omega t - kx)\,\vec{e_z}$, et $\vec{e_y} \wedge \vec{e_z} = \vec{e_x}$ :

$$\boxed{\vec{F} = \gamma\,\tau\,B_0^2\left(\frac{\omega}{k} - V(t)\right)\cos^2(\omega t - kx)\,\vec{e_x}}$$

Si $\omega/k \gg V(t)$ :

$$\vec{F} \approx \gamma\,\tau\,B_0^2\,\frac{\omega}{k}\cos^2(\omega t - kx)\,\vec{e_x}$$

Le long de la trajectoire, la phase varie à la vitesse $\omega-kV(t)\simeq\omega$. En assimilant la durée de traversée à un temps long devant la période, comme le suggère $\omega\gg V_0/a$, on peut remplacer $\cos^2$ par sa moyenne $1/2$.

$$\boxed{\langle \vec{F} \rangle = \frac{\gamma\,\tau\,B_0^2\,\omega}{2k}\,\vec{e_x}}$$

### Q25
#### Solution

Le déplacement est horizontal. Le poids et la réaction normale ne travaillent pas. En négligeant les frottements, l'augmentation d'énergie cinétique est égale au travail de la force moyenne sur la longueur $a$.

$$\Delta E_c = \langle F \rangle\,a = \frac{\gamma\,\tau\,B_0^2\,\omega\,a}{2k}$$

D'où, avec $m = \rho\tau$ masse de la particule :

$$\frac{1}{2}m\left(V_1^2 - V_0^2\right) = \Delta E_c$$

$$\boxed{V_1 = \sqrt{V_0^2 + \frac{\gamma\,B_0^2\,\omega\,a}{k\,\rho}}}$$

Pour les particules de type 3 (inertes, $\gamma = 0$) :

$$\boxed{V_3 = V_0}$$

### Q26
#### Solution

En négligeant les frottements de l'air, les particules quittant le tapis horizontalement de la même hauteur ont le même temps de chute. Leur trajectoire est parabolique et la portée est proportionnelle à la vitesse de sortie.

Comme $V_1>V_3=V_0$, les deux bacs se placent **en bas à droite** du convoyeur, celui des particules de **type 3 au plus près** de l'extrémité et celui des particules de **type 1 plus loin** vers l'aval.

### Q27
#### Solution

Les particules aimantables de type 2 sont attirées vers la zone de fort champ, près du rotor aimanté situé **à l'intérieur** du convoyeur. Si l'attraction magnétique domine, elles restent plaquées contre le tapis, suivent son enroulement et se détachent lorsque le champ faiblit sur le brin de retour. On les recueille dans un **bac sous le convoyeur**, en retrait de son extrémité.

## Partie V — Turbine à gaz

### Q28
#### Solution

On utilise les pouvoirs calorifiques molaires des deux carburants pour une combustion complète.

$$\mathrm{CH_4 + 2\,O_2 = CO_2 + 2\,H_2O}$$

Une mole de méthane libère $803\ \mathrm{kJ}$ et produit une mole de $\mathrm{CO_2}$.

$$\mathrm{C_{16}H_{34} + \frac{49}{2}\,O_2 = 16\,CO_2 + 17\,H_2O}$$

Une mole de fuel libère $7\,600\ \mathrm{kJ}$ et produit $16$ moles de $\mathrm{CO_2}$, soit $7\,600/16=475\ \mathrm{kJ}$ par mole de $\mathrm{CO_2}$.

Pour produire 1 kJ, le méthane rejette $\frac{1}{803}\ \mathrm{mol\ CO_2}$ et le fuel $\frac{16}{7\,600} = \frac{1}{475}\ \mathrm{mol\ CO_2}$. Or $\frac{1}{475} \approx 1{,}7 \times \frac{1}{803}$ : **à énergie produite égale, la combustion du fuel libère environ 1,7 fois plus de CO₂ que celle du méthane**.

### Q29
#### Solution

Cycle de Hirn sur le diagramme $\log P$–$h$ : 1→2 isobare à 10 bar (chauffage, vaporisation puis surchauffe), 2→3 détente adiabatique réversible (isentropique) jusqu'à 1 bar, 3→4 condensation isobare à 1 bar ($x_v$ passe de 1 à 0), 4→1 compression isenthalpique (pompe) jusqu'à 10 bar.

```text
 P (bar, échelle logarithmique)
      ↑
      │                        ..─────────..
  100 │                     ╱                ╲
      │                 ╱                      ╲
      │              ╱                          │
      │     1      ╱                            │     2
   10 │     ●─────┼──────────────→──────────────┼─────●
      │     │   ╱                              │    ╱
      │     ↑  ╱                               │  ↙
      │     │╱                                │ ╱
    1 │     ●────────────────←────────────────●
      │    ╱ 4                               │ 3
      │   ╱                                  │
      │  ╱                                  ╱
  0,1 │ ╱                                   │
      └──────────────────────────────────────────────────→ h (kJ/kg)
      0    417                             2 675    3 200
```

Les valeurs de température et d'enthalpie sont approchées.

$$\begin{array}{c|cccc}
\text{Point} & 1 & 2 & 3 & 4\\ \hline
T\ ({}^\circ\mathrm{C}) & 100 & 370 & 100 & 100\\
P\ (\mathrm{bar}) & 10 & 10 & 1 & 1\\
h\ (\mathrm{kJ\cdot kg^{-1}}) & 417 & 3\,200 & 2\,675 & 417\\
\text{État} & \text{liquide} & \text{vapeur} & \text{vapeur} & \text{liquide}\\
 & & \text{surchauffée} & \text{saturante} & \text{saturé}\\
 & & & x_v=1 & x_v=0
\end{array}$$

La cloche représente la courbe de saturation. Les points 3 et 4 en sont les intersections avec l'isobare à 1 bar, respectivement du côté vapeur et du côté liquide. La pompe impose $h_1=h_4$.

Pour situer le point 2, on remonte de 3 jusqu'à 10 bar à entropie constante. En interpolant entre les isentropes 7 et 7,5, on estime $s_2=s_3\simeq 7{,}4\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$.

À 10 bar, on lit alors $h_2\approx 3\,200\ \mathrm{kJ\cdot kg^{-1}}$ et, entre les isothermes à 350 et 400 °C, $T_2\approx 370\,{}^\circ\mathrm{C}$.

### Q30
#### Solution

En régime permanent, les variations d'énergie cinétique et potentielle sont négligeables. Le premier principe s'écrit $\Delta h=w+q$ pour les échanges **reçus par l'eau du circuit primaire**.

La turbine est adiabatique. L'eau reçoit un travail $h_3-h_2\simeq -525\ \mathrm{kJ\cdot kg^{-1}}$. En comptant positivement le travail utile **fourni par la turbine**, on obtient

$$\boxed{w_{iT}=h_2-h_3\simeq 525\ \mathrm{kJ\cdot kg^{-1}}}$$

Les échangeurs n'échangent aucun travail utile. L'eau du circuit primaire reçoit du générateur de vapeur

$$\boxed{q_{GV}=h_2-h_1\simeq 2\,783\ \mathrm{kJ\cdot kg^{-1}}}$$

Dans le condenseur, elle cède de l'énergie. Le transfert **récupéré par le circuit secondaire**, rapporté à un kilogramme d'eau du primaire, est donc

$$\boxed{q_{Cond}=h_3-h_4\simeq 2\,258\ \mathrm{kJ\cdot kg^{-1}}}$$

Comme $h_1=h_4$, le bilan donne bien $q_{GV}-q_{Cond}=w_{iT}$. Le rendement de l'installation est

$$\boxed{\eta = \frac{w_{iT}}{q_{GV}} = \frac{h_2-h_3}{h_2-h_1}\simeq 0{,}19}$$

### Q31
#### Solution

Bilan de puissance : $P_{elec} = D_{m1}\,w_{iT}$ (rendement alternateur 100 %), donc

$$\boxed{D_{m1} = \frac{P_{elec}}{w_{iT}} \approx \frac{250\ \mathrm{kJ\cdot s^{-1}}}{525\ \mathrm{kJ\cdot kg^{-1}}} \approx 0{,}48\ \mathrm{kg\cdot s^{-1}}\ \approx 1{,}7\ \mathrm{t\cdot h^{-1}}}$$

## Partie VI — Machine synchrone

### Q32
#### Solution

**Non**, la norme de $\vec B$ varie dans le circuit magnétique. Sur la figure 7, le champ est **le plus intense près des conducteurs**, en haut et en bas, où les lignes de champ se resserrent. Il est **le plus faible dans les parties latérales du stator**, près de l'axe horizontal porté par $\vec n_1$, où elles sont les plus espacées.

### Q33
#### Solution

Théorème d'Ampère appliqué à la ligne de champ moyenne (longueur $L_{fer}$ dans le fer, $2e$ dans l'entrefer — la ligne traverse l'entrefer deux fois ; le parcours orienté dans le sens du champ enlace un conducteur de la spire, soit un courant $|i_1(t)|$) :

$$\boxed{2e\,H_{air} + L_{fer}\,H_{fer} = |i_1(t)|}$$

### Q34
#### Solution

$\vec{B} = \mu_0 \vec{H}$ dans l'air et $\vec{B} = \mu_0 \mu_r \vec{H}$ dans le fer, avec $B_{air} \approx B_{fer} = B$ (conservation du flux) : $H_{air} = B/\mu_0$ et $H_{fer} = B/(\mu_0\mu_r)$. En reportant dans Q33 :

$$\frac{2e\,B}{\mu_0} + \frac{L_{fer}\,B}{\mu_0\mu_r} = |i_1(t)|$$

$$B = \frac{\mu_0\,|i_1(t)|}{2e + L_{fer}/\mu_r}$$

Comme $\mu_r e \gg L_{fer}$, le terme $L_{fer}/\mu_r$ est négligeable devant $2e$ :

$$\boxed{B \approx \frac{\mu_0\,|i_1(t)|}{2e}}$$

### Q35
#### Solution

Pour $i_1(t)>0$, la règle de la main droite appliquée à la figure 7 donne un champ dirigé selon $\vec n_1$ au centre. Dans l'entrefer, le champ sort du rotor à droite et y entre à gauche. L'angle étant mesuré depuis $\vec n_1$, la composante radiale est un **créneau pair** de période $2\pi$. Les changements de signe ont lieu au droit des conducteurs.

$$B_{\mathrm{spire}}(\theta,t)=
\begin{cases}
+B & \text{si } |\theta|<\pi/2,\\
-B & \text{si } \pi/2<|\theta|\leq\pi.
\end{cases}$$

```text
     ↑ Bspire
  +B │             ┌───────────────────────┐
   0 ┼─┬───────────┼───────────┬───────────┼───────────┬─→ θ
  −B │ ────────────┘                       └────────────
     │
      −π        −π/2           0          π/2          π
```

### Q36
#### Solution

Les axes des spires de la figure 9 sont décalés de $-\alpha$, $0$ et $+\alpha$ par rapport à $\vec n_1$. Par superposition,

$$B_1(\theta,t) = B_{\mathrm{spire}}(\theta+\alpha,t)+B_{\mathrm{spire}}(\theta,t)+B_{\mathrm{spire}}(\theta-\alpha,t).$$

La somme est **paire** et de période $2\pi$. À $\theta=0$, les trois contributions valent $+B$.

Quand $\theta$ parcourt $[0,\pi]$, une contribution change de signe à chacun des angles $\pi/2-\alpha$, $\pi/2$ et $\pi/2+\alpha$. Avec $\alpha=\pi/6$, on obtient

$$B_1(\theta,t)=
\begin{cases}
 3B & \text{si } |\theta|<\pi/3,\\
 B & \text{si } \pi/3<|\theta|<\pi/2,\\
 -B & \text{si } \pi/2<|\theta|<2\pi/3,\\
 -3B & \text{si } 2\pi/3<|\theta|\leq\pi.
\end{cases}$$

Sur le tracé, les abscisses sont graduées en unités de $\pi/6$.

```text
     ↑ B₁
 +3B │                 ┌───────────────┐
     │                 │               │
  +B │             ┌───┘               └───┐
   0 ┼─┬───────┬───┼───┬───────┬───────┬───┼───┬───────┬─→ θ (π/6)
  −B │         ┌───┘                       └───┐
     │         │                               │
 −3B │ ────────┘                               └────────
     │
      −6      −4  −3  −2       0       2   3   4       6
```

### Q37
#### Solution

$$\vec{B_s} = \vec{B_1} + \vec{B_2} = K i_1(t)\cos\theta\,\vec{e_r} + K i_2(t)\sin\theta\,\vec{e_r}$$

Avec $i_1 = I_{max}\cos(\omega_s t)$ et $i_2 = I_{max}\sin(\omega_s t)$ :

$$\vec{B_s} = K I_{max}\left[\cos(\omega_s t)\cos\theta + \sin(\omega_s t)\sin\theta\right]\vec{e_r} = B_{s0}\cos(\theta - \omega_s t)\,\vec{e_r}$$

$$\boxed{\vec{B_s}(\theta,t) = B_{s0}\cos(\theta - \omega_s t)\,\vec{e_r}\ \text{avec } B_{s0} = K I_{max}}$$

La distribution $\cos(\theta - \omega_s t)$, translatée de $\omega_s t$ à chaque instant, est un **champ tournant** à la vitesse angulaire $\vec{\omega} = \omega_s\,\vec{e_z}$ (dans le sens des $\theta$ croissants).

### Q38
#### Solution

L'énergie magnétique stockée dans l'entrefer (volume élémentaire $dV = e\,R_e\,d\theta\,dz$) :

$$\boxed{W_m = \int_{V_{entrefer}} \frac{(\vec{B_s} + \vec{B_R})^2}{2\mu_0}\,dV = \frac{e\,R_e}{2\mu_0}\int_0^{L_e}\int_0^{2\pi} \left(\vec{B_s}(\theta,t) + \vec{B_R}(\theta,t)\right)^2 d\theta\,dz}$$

(intégrale laissée sous cette forme, non évaluée).

### Q39
#### Solution

Le produit $R_eL_e e$ a pour unité le **mètre cube** ($\mathrm{m^3}$). Ici, $R_e$ est le rayon moyen de l'entrefer, $L_e$ sa longueur axiale et $e$ sa largeur radiale. L'intégration sur un tour donne le volume total $V_{\text{entrefer}}=2\pi R_eL_e e$.

### Q40
#### Solution

Avec $\Gamma_z(t) = \dfrac{\partial W_m}{\partial \theta_R}$ et l'expression admise de $W_m$ :

$$\Gamma_z(t) = \frac{R_e L_e e}{2\mu_0} \times 2\pi B_{r0} B_{s0} \sin\left(\omega_s t - \theta_R(t)\right)$$

$$\boxed{\Gamma_z(t) = \frac{\pi R_e L_e e\,B_{r0}\,B_{s0}}{\mu_0}\,\sin\left((\omega_s - \Omega)t - \theta_0\right)}$$

### Q41
#### Solution

Si $\Omega\ne\omega_s$, le couple sinusoïdal a une moyenne nulle sur une période $2\pi/|\omega_s-\Omega|$. Un couple moyen non nul exige donc la **condition de synchronisme** $\boxed{\Omega=\omega_s}$.

Alors $\omega_s t - \theta_R(t) = -\theta_0$ et :

$$\boxed{\langle \Gamma_z \rangle = -\frac{\pi R_e L_e e\,B_{r0}\,B_{s0}}{\mu_0}\,\sin\theta_0}$$

Pour des champs d'amplitudes non nulles, il faut en outre $\sin\theta_0\ne 0$ pour que cette moyenne soit non nulle.

### Q42
#### Solution

À synchronisme avec $\Omega=\omega_s>0$, la puissance mécanique du couple électromagnétique a le signe de $\Gamma_z=-C\sin\theta_0$, où $C=\pi R_eL_e e\,B_{r0}B_{s0}/\mu_0>0$.

**Alternateur.** Le couple est résistant, donc $\sin\theta_0>0$, soit

$$\boxed{0<\theta_0<\pi\pmod{2\pi}}$$

**Moteur stable.** Le couple doit être positif, donc $\sin\theta_0<0$. À couple de charge constant, une petite avance du rotor doit diminuer le couple moteur pour le ramener à l'équilibre. Pour un décalage $\delta\theta$,

$$\delta\Gamma_z\simeq -C\cos\theta_0\,\delta\theta.$$

Un couple de rappel exige $\cos\theta_0>0$. En combinant les deux conditions, on obtient

$$\boxed{-\frac{\pi}{2}<\theta_0<0\pmod{2\pi}}$$

À $\theta_0=-\pi/2$, le couple moteur est maximal et sa dérivée s'annule. C'est la limite de décrochage.

## Bilan

- **Partie I (chimie)** : couples acido-basiques et redox sur diagrammes E–pH ; $K_s(\mathrm{Cr(OH)_3}) \approx 10^{-31}$ (pH de début de précipitation ≈ 4,0 à 0,1 mol/L) ; $\mathrm{p}K_1(\mathrm{Cr_2O_7^{2-}/CrO_4^{2-}}) \approx 14{,}4$ à $C = 0{,}1$ mol/L ; déchromatation quasi totale ($K_2 \approx 10^{118}$) ; décyanuration quasi totale en milieu basique (écart de $1{,}8\ \mathrm{V}$ à pH 12), danger du $\mathrm{Cl_2}$ en milieu acide.

  Électrolyse de l'or à −1,4 V, $J \approx -75\ \mathrm{A\cdot m^{-2}}$, $m(\mathrm{Au}) = |J|S\Delta t M/F$, énergie indépendante de $S$ à tension et rendement fixés.
- **Partie II (décantation)** : $v_l = 2r^2(\rho_0-\rho_e)g/(9\eta)$, $\tau_c = 2\rho_0 r^2/(9\eta)$ ; profil $n(z) = n_0 e^{v_l z/D}$ ; $n_0 = N_0 x/(e^x-1)$ avec $x = \tau_D/\tau_S$.

  Clarification statique si $\tau_S \ll \tau_D$, dynamique si $\tau_S < \tau_T = L_b/u$.
- **Partie III (solaire)** : $\langle\Pi\rangle = E_0^2/(2\mu_0 c) \approx 477\ \mathrm{W/m^2}$ ; le bilan annuel de la ferme de 20 ha correspond à la consommation d’environ $6{,}9\times10^3$ foyers.
- **Partie IV (courants de Foucault)** : $\langle\vec{F}\rangle = \gamma\tau B_0^2\omega/(2k)\,\vec{e_x}$ ; $\Delta E_c = \gamma\tau B_0^2\omega a/(2k)$ ; $V_1 = \sqrt{V_0^2 + \gamma B_0^2\omega a/(k\rho)} > V_3 = V_0$ ; tri par la portée des trajectoires, les aimantables suivent le tapis jusqu'à ce que le champ faiblisse.
- **Partie V (turbine)** : le fuel émet ≈ 1,7 fois plus de CO₂ que le méthane par kJ produit ; cycle de Hirn : $h_1 \approx h_4 \approx 417$, $h_3 \approx 2\,675$, $h_2 \approx 3\,200\ \mathrm{kJ/kg}$.

  $w_{iT} \approx 525$, $q_{GV} \approx 2\,783$, $q_{Cond} \approx 2\,258\ \mathrm{kJ/kg}$ ; $\eta \approx 19\ \%$, $D_{m1} \approx 0{,}48\ \mathrm{kg/s}$.
- **Partie VI (synchrone)** : $B \approx \mu_0 |i_1|/(2e)$ ; champ tournant $\vec{B_s} = B_{s0}\cos(\theta-\omega_s t)\vec{e_r}$ ; $\Gamma_z = (\pi R_e L_e e B_{r0}B_{s0}/\mu_0)\sin((\omega_s-\Omega)t-\theta_0)$.

  Synchronisme $\Omega = \omega_s$, $\langle\Gamma_z\rangle = -(\pi R_e L_e e B_{r0}B_{s0}/\mu_0)\sin\theta_0$ ; alternateur si $\theta_0 \in \left]0,\pi\right[$, moteur stable si $\theta_0 \in \left]-\pi/2,0\right[$, modulo $2\pi$.
