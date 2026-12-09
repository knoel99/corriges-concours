# CCINP PSI — Physique-chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière PSI (PSI2PC, session 2022), durée 4 h, calculatrices interdites. Le sujet comporte **six parties indépendantes** et **42 questions**, avec des données en fin d'énoncé (potentiels standard à 298 K, pouvoirs calorifiques du méthane et du fuel, $\mu_0$, $1\ \mathrm{ha} = 10^4\ \mathrm{m^2}$) :

- **Partie I — Traitement des effluents et récupération de métaux précieux** (Q1–Q13) : diagramme E–pH du chrome, précipitation de Cr(OH)₃, constante d'équilibre acido-basique et redox, décyanuration par l'eau de javel, électrolyse sélective de l'or (montage trois électrodes, courbe intensité–potentiel) ;
- **Partie II — Décantation dans le traitement des eaux** (Q14–Q21) : vitesse limite de chute (frottement de Stokes), loi de Fick, profil de concentration en régime permanent, clarification statique puis dynamique ;
- **Partie III — Ferme solaire** (Q22) : vecteur de Poynting d'une onde électromagnétique plane, bilan énergétique annuel ;
- **Partie IV — Séparateur à courants de Foucault** (Q23–Q27) : induction électromagnétique, force de Laplace moyenne, tri des déchets conducteurs/inertes/aimantables ;
- **Partie V — Turbine à gaz** (Q28–Q31) : comparaison des émissions de CO₂ méthane/fuel, cycle de Hirn de l'eau sur le diagramme $\log P$–$h$, rendement, débit massique ;
- **Partie VI — Machine synchrone** (Q32–Q42) : théorème d'Ampère dans le circuit magnétique, champ tournant diphasé, énergie magnétique de l'entrefer, couple électromagnétique et condition de synchronisme.

**Limite de la source** : le sujet a été extrait en texte sans OCR fiable des figures (diagrammes E–pH des figures 1 et 2, courbe $J(E)$ de la figure 3, schémas des figures 4 à 6, diagramme $\log P$–$h$ de l'eau). Lorsqu'une valeur ne figure pas dans le texte, la méthode est donnée et la réponse déductible du texte ou des données est indiquée ; les limites sont signalées dans la revue.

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

Les deux espèces $\mathrm{Cr_2O_7^{2-}}$ et $\mathrm{CrO_4^{2-}}$ ont le même nombre d'oxydation et ne diffèrent que par des protons :

$$\mathrm{Cr_2O_7^{2-} + H_2O = 2\,CrO_4^{2-} + 2\,H^+}$$

C'est un **couple acido-basique** : l'**acide** est $\mathrm{Cr_2O_7^{2-}}$ (donneur de $2\ \mathrm{H^+}$), la **base** est $\mathrm{CrO_4^{2-}}$.

Allure du diagramme E–pH (tracé pour $C = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$, frontière verticale entre dichromate et chromate à pH = 6,7) :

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

- $\mathrm{Cr_2O_7^{2-}}$ : pH < 6,7 et E élevé (haut, à gauche) ;
- $\mathrm{CrO_4^{2-}}$ : pH > 6,7 et E élevé (haut, à droite) ;
- $\mathrm{Cr^{3+}}$ : pH acide, E intermédiaire ; $\mathrm{Cr^{2+}}$ : pH acide, E très bas ;
- $\mathrm{Cr(OH)_3(s)}$ : pH intermédiaire (frontière avec $\mathrm{Cr^{3+}}$ vers pH ≈ 4,3), E intermédiaire ;
- $\mathrm{Cr(s)}$ : E très bas, quel que soit le pH.

### Q2
#### Solution

La frontière $\mathrm{Cr^{3+}/Cr(OH)_3(s)}$ se lit sur la figure 1 pour $C = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$ :

$$\boxed{\mathrm{pH_{deb}} \approx 4{,}3}$$

À la frontière, $K_s = [\mathrm{Cr^{3+}}][\mathrm{OH^-}]^3$ avec $[\mathrm{Cr^{3+}}] = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$ et $[\mathrm{OH^-}] = 10^{-(14 - 4{,}3)} = 10^{-9{,}7}\ \mathrm{mol\cdot L^{-1}}$ :

$$K_s = 10^{-1} \times \left(10^{-9{,}7}\right)^3 \approx 8 \times 10^{-31}$$

$$\boxed{K_s \approx 10^{-30}\ \text{(soit } \mathrm{p}K_s \approx 30\text{)}}$$

### Q3
#### Solution

Sur la frontière verticale qui sépare les deux espèces dissoutes (pH = 6,7), la convention « autant d'élément chrome dans chaque espèce » s'écrit $2[\mathrm{Cr_2O_7^{2-}}] = [\mathrm{CrO_4^{2-}}]$, et la concentration totale en élément chrome dissous vaut $C = 2[\mathrm{Cr_2O_7^{2-}}] + [\mathrm{CrO_4^{2-}}] = 10^{-1}\ \mathrm{mol\cdot L^{-1}}$, d'où $[\mathrm{CrO_4^{2-}}] = C/2$ et $[\mathrm{Cr_2O_7^{2-}}] = C/4$. Alors :

$$K_1 = \frac{[\mathrm{CrO_4^{2-}}]^2\,[\mathrm{H^+}]^2}{[\mathrm{Cr_2O_7^{2-}}]} = C\,[\mathrm{H^+}]^2$$

$$\mathrm{p}K_1 = -\log\left(C\,[\mathrm{H^+}]^2\right) = 2\,\mathrm{pH_{frontiere}} - \log C = 2 \times 6{,}7 + 1$$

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

En milieu fortement basique (pH ≈ 12), la figure 2 donne pour le couple $\mathrm{ClO^-/Cl^-}$ un potentiel d'environ $+1{,}0\ \mathrm{V}$ (ligne horizontale), très supérieur à $E^\circ(\mathrm{CNO^-/CN^-}) = -0{,}13\ \mathrm{V}$. Sur les diagrammes E–pH, le domaine de prédominance de $\mathrm{ClO^-}$ (au-dessus de $\mathrm{Cl^-}$) domine largement, en potentiel, le couple $\mathrm{CNO^-/CN^-}$ : $\mathrm{ClO^-}$ est un oxydant fort vis-à-vis de $\mathrm{CN^-}$ (écart de potentiels ≈ 1,1 V). La réaction

$$\mathrm{CN^- + ClO^- = CNO^- + Cl^-}$$

est donc fortement déplacée vers la droite : elle est **quasi totale**.

### Q6
#### Solution

Sur la figure 2, le domaine du dichlore $\mathrm{Cl_2}$ n'existe qu'en milieu acide (pH < 7,5, frontière de disparition de $\mathrm{Cl_2}$). Acidifier fortement une eau de javel (solution équimolaire en $\mathrm{ClO^-}$ et $\mathrm{Cl^-}$) provoque la comproportionation en dichlore, gaz très toxique :

$$\boxed{\mathrm{ClO^- + Cl^- + 2\,H^+ = Cl_2 + H_2O}}$$

C'est pourquoi il est déconseillé d'utiliser l'eau de javel en milieu trop acide.

### Q7
#### Solution

Montage à trois électrodes dans le même bain (solution d'ions aurocyanure) : le générateur réglable $e$ débite dans la boucle E.T.–C.E. avec le milliampèremètre en série ; le millivoltmètre est branché entre E.T. et l'électrode de référence (aucun courant ne doit la traverser) :

```text
        ┌────────── mA ──────────┐
        │                        │
       (+)                      C.E.  (métal inerte)
     générateur e                 │
       (−)                       │
        │                        │
       E.T.  (Pt recouvert d'Au)  │
        │                        │
        └─────── mV ────── E.réf.┘
```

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

Sur la figure 3, la densité de courant est quasi nulle au voisinage de $E^\circ = -0{,}6\ \mathrm{V}$ et ne devient significative que pour $E < -0{,}6\ \mathrm{V}$ : il faut une surtension pour déposer l'or, le couple $\mathrm{Au(CN)_2^-/Au(s)}$ est donc un couple **lent** (faible densité de courant d'échange).

**Non**, il n'est pas préférable de fortement baisser le potentiel en dessous de −0,6 V : au-delà d'une certaine surtension, c'est la **réduction de l'eau** qui intervient ($2\,\mathrm{H_2O} + 2\,e^- = \mathrm{H_2} + 2\,\mathrm{OH^-}$), avec dégagement de dihydrogène et chute du rendement faradique. On se contente d'une surtension modérée.

### Q12
#### Solution

Lecture de la figure 3 à $E = -1{,}4\ \mathrm{V}$ : $J \approx -10\ \mathrm{mA\cdot cm^{-2}}$, soit

$$\boxed{|J| = 10 \times 10^{-3}\ \mathrm{A} / 10^{-4}\ \mathrm{m^2} = 100\ \mathrm{A\cdot m^{-2}}}$$

Rendement faradique de 100 % : un électron par atome d'or, donc $n(\mathrm{Au}) = Q/F = |J|\,S\,\Delta t / F$, d'où :

$$\boxed{m(\mathrm{Au(s)}) = \frac{|J|\,S\,\Delta t\,M(\mathrm{Au})}{F} = -\frac{J\,S\,\Delta t\,M(\mathrm{Au})}{F}\ \text{(car } J < 0\text{)}}$$

### Q13
#### Solution

L'énergie électrique consommée vaut $W = U\,I\,\Delta t = U\,|J|\,S\,\Delta t$ ($U$ = tension appliquée). Pour une masse $m$ d'or fixée, la charge $Q = F\,m/M(\mathrm{Au})$ est fixée, et comme $m = |J|\,S\,\Delta t\,M(\mathrm{Au})/F$ :

$$W = U\,Q = \frac{U\,F\,m}{M(\mathrm{Au})}$$

**L'énergie totale ne dépend pas de $S$** : augmenter la surface $S$ ne fait que diminuer la durée $\Delta t = mF/(|J|\,S\,M(\mathrm{Au}))$ (et augmenter la puissance $P = U|J|S$). Le coût énergétique par masse d'or récupérée ne dépend, à potentiel fixé, que de la tension appliquée $U$.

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

Unités : $D$ en $\mathrm{m^2\cdot s^{-1}}$, $n$ en $\mathrm{m^{-3}}$, $j_D$ en $\mathrm{m^{-2}\cdot s^{-1}}$.

La sédimentation concentre les particules vers le fond ($z = d_b$) : il existe un gradient de concentration, d'où un courant de diffusion des zones concentrées (fond) vers les zones diluées (surface). Ce courant est donc **ascendant** (selon $-\vec{e_z}$, puisque $dn/dz > 0$ entraîne $j_D < 0$).

### Q17
#### Solution

En régime permanent, les deux courants se compensent : $j + j_D = 0$, soit

$$n(z)\,v_l = D\,\frac{dn}{dz}$$

$$\frac{dn}{n} = \frac{v_l}{D}\,dz$$

$$\boxed{n(z) = n_0 \exp\left(\frac{v_l\,z}{D}\right)}$$

Graphe : exponentielle croissante de $n_0$ (en $z = 0$) jusqu'à $n(d_b) = n_0 e^{v_l d_b/D}$ (en $z = d_b$).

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

Avec $x = \tau_S/\tau_D = v_l d_b/D$, l'expression de Q18 se réécrit :

$$\boxed{n_0 = N_0\,\frac{\tau_S/\tau_D}{e^{\tau_S/\tau_D} - 1}}$$

La clarification statique est efficace lorsque $n_0 \ll N_0$, c'est-à-dire lorsque $x \gg 1$ ($x/(e^x - 1) \sim x e^{-x}$) :

$$\boxed{\text{condition : } \tau_S \gg \tau_D}$$

(la sédimentation doit être beaucoup plus rapide que la diffusion sur la hauteur du bassin).

### Q21
#### Solution

Temps de traversée du bassin à la vitesse horizontale $u$ :

$$\boxed{\tau_T = \frac{L_b}{u}}$$

La clarification dynamique est efficace si les particules ont le temps de tomber au fond ($\tau_S = d_b/v_l$) avant que l'eau n'atteigne la sortie ($\tau_T$) :

$$\boxed{\text{condition : } \tau_S \leq \tau_T}$$

$$\text{i.e.}\quad \frac{d_b}{v_l} \leq \frac{L_b}{u}$$

## Partie III — Ferme solaire

### Q22
#### Solution

L'onde lumineuse est une onde électromagnétique plane progressive ; dans le vide (air), la valeur moyenne du vecteur de Poynting vaut $\langle \Pi \rangle = \dfrac{E_0^2}{2\mu_0 c}$ (avec $\mu_0 c \approx 377\ \Omega$) :

$$\langle \Pi \rangle = \frac{600^2}{2 \times 4\pi\times10^{-7} \times 3\times10^8} \approx 477\ \mathrm{W\cdot m^{-2}}$$

Puissance lumineuse reçue par les panneaux ($S = 20\ \mathrm{ha} = 2\times10^5\ \mathrm{m^2}$) :

$$P = \langle \Pi \rangle S \approx 477 \times 2\times10^5 \approx 9{,}5\times10^7\ \mathrm{W}$$

Énergie lumineuse reçue pendant $\Delta t = 1800\ \mathrm{h}$ :

$$E_{lum} = P\,\Delta t \approx 9{,}5\times10^7 \times 1800\ \mathrm{Wh} \approx 1{,}7\times10^8\ \mathrm{kWh}$$

Énergie électrique produite (rendement 20 %) :

$$E_{elec} = 0{,}20 \times E_{lum} \approx 3{,}4\times10^7\ \mathrm{kWh}$$

Nombre de foyers (5 000 kWh par foyer et par an) :

$$\boxed{N = \frac{E_{elec}}{5\,000\ \mathrm{kWh}} \approx 6{,}9\times10^3 \ \text{foyers} \ \approx 7\,000\ \text{foyers}}$$

## Partie IV — Séparateur à courants de Foucault

### Q23
#### Solution

On observe des phénomènes d'induction électromagnétique dans deux cadres : (i) un **champ magnétique variable au cours du temps** (régime variable, ARQS — effet « transformateur ») ; (ii) un **circuit en mouvement (translation ou déformation) dans un champ magnétique statique non uniforme** (effet « moteur »). Ici, la particule se déplace à la vitesse $V(t)$ dans un champ $\vec{B}(x,t)$ non uniforme : le flux magnétique à travers un circuit lié à la particule varie, d'où le champ électrique induit.

### Q24
#### Solution

Loi d'Ohm locale $\vec{j} = \gamma \vec{E}$ ; la force de Laplace volumique $\vec{j} \wedge \vec{B}$ s'intègre sur le volume $\tau$ :

$$\vec{F} = \gamma\,\tau\,\vec{E} \wedge \vec{B}$$

Avec $\vec{E} = B_0\left(\frac{\omega}{k} - V(t)\right)\cos(\omega t - kx)\,\vec{e_y}$ et $\vec{B} = B_0\cos(\omega t - kx)\,\vec{e_z}$, et $\vec{e_y} \wedge \vec{e_z} = \vec{e_x}$ :

$$\boxed{\vec{F} = \gamma\,\tau\,B_0^2\left(\frac{\omega}{k} - V(t)\right)\cos^2(\omega t - kx)\,\vec{e_x}}$$

Si $\omega/k \gg V(t)$ :

$$\vec{F} \approx \gamma\,\tau\,B_0^2\,\frac{\omega}{k}\cos^2(\omega t - kx)\,\vec{e_x}$$

Moyenne temporelle ($\langle \cos^2 \rangle = 1/2$) :

$$\boxed{\langle \vec{F} \rangle = \frac{\gamma\,\tau\,B_0^2\,\omega}{2k}\,\vec{e_x}}$$

### Q25
#### Solution

Travail de la force moyenne pendant la traversée de la zone de longueur $a$ (selon $\vec{e_x}$) :

$$\Delta E_c = \langle F \rangle\,a = \frac{\gamma\,\tau\,B_0^2\,\omega\,a}{2k}$$

D'où, avec $m = \rho\tau$ masse de la particule :

$$\frac{1}{2}m\left(V_1^2 - V_0^2\right) = \Delta E_c$$

$$\boxed{V_1 = \sqrt{V_0^2 + \frac{\gamma\,B_0^2\,\omega\,a}{k\,\rho}}}$$

Pour les particules de type 3 (inertes, $\gamma = 0$) :

$$\boxed{V_3 = V_0}$$

### Q26
#### Solution

Après le convoyeur, chaque particule décrit une parabole ; la portée augmente avec la vitesse de sortie. Comme $V_1 > V_3 = V_0$, les particules de type 1 (conductrices) sont éjectées **plus loin** que les particules de type 3 :

```text
   convoyeur →  fin du tapis (x = Lb)
                  │
   trajectoire    │   parabole "type 1" (V1 > V0)  → bac 1, en aval (à droite, loin)
   courte (V3=V0)│   parabole "type 3"              → bac 3, sous l'extrémité du tapis
                  ▼
```

**Position des bacs** : bac des type 3 juste en dessous de l'extrémité du convoyeur (portée minimale), bac des type 1 décalé vers l'aval (à droite), là où aboutissent les trajectoires les plus rapides.

### Q27
#### Solution

Les particules de type 2 (aimantables) acquièrent un moment dipolaire magnétique dans le champ $\vec{B}$ et sont **attirées vers les zones de fort champ magnétique**, c'est-à-dire vers le rotor aimanté : elles sont attirées contre le rotor, y restent accrochées pendant sa rotation, puis tombent au voisinage immédiat du rotor. On les recueille dans un **bac placé sous le rotor**, séparément des bacs des type 1 et 3.

## Partie V — Turbine à gaz

### Q28
#### Solution

Combustions complètes (PCI = énergie thermique par mole de carburant) :

$$\mathrm{CH_4 + 2\,O_2 = CO_2 + 2\,H_2O}$$

$$\Delta H = -803\ \mathrm{kJ\cdot mol^{-1}} \ \Rightarrow\ 803\ \mathrm{kJ}\ \text{pour } 1\ \mathrm{mol\ CO_2}$$

$$\mathrm{C_{16}H_{34} + \frac{49}{2}\,O_2 = 16\,CO_2 + 17\,H_2O}$$

$$\Delta H = -7\,600\ \mathrm{kJ\cdot mol^{-1}} \ \Rightarrow\ \frac{7\,600}{16} = 475\ \mathrm{kJ}\ \text{pour } 1\ \mathrm{mol\ CO_2}$$

Pour produire 1 kJ, le méthane rejette $\frac{1}{803}\ \mathrm{mol\ CO_2}$ et le fuel $\frac{16}{7\,600} = \frac{1}{475}\ \mathrm{mol\ CO_2}$. Or $\frac{1}{475} \approx 1{,}7 \times \frac{1}{803}$ : **à énergie produite égale, la combustion du fuel libère environ 1,7 fois plus de CO₂ que celle du méthane**.

### Q29
#### Solution

Cycle de Hirn sur le diagramme $\log P$–$h$ : 1→2 isobare à 10 bar (vaporisation puis surchauffe), 2→3 détente adiabatique réversible (isentropique) jusqu'à 1 bar, 3→4 condensation isobare à 1 bar ($x_v$ passe de 1 à 0), 4→1 compression isenthalpique (pompe) jusqu'à 10 bar.

| Point | $T$ (°C) | $P$ (bar) | $h$ (kJ·kg⁻¹) | État |
|---|---|---|---|---|
| 1 | ≈ 100 | 10 | ≈ 417 ($h_1 = h_4$) | liquide |
| 2 | ≈ 370 (lu) | 10 | ≈ 3 200 ($s_2 = s_3$) | vapeur surchauffée |
| 3 | ≈ 100 (99,6) | 1 | ≈ 2 675 | vapeur saturante ($x_v = 1$) |
| 4 | ≈ 100 (99,6) | 1 | ≈ 417 | liquide saturé ($x_v = 0$) |

Valeurs de vapeur saturante à 1 bar : $h_f \approx 417$ et $h_g \approx 2\,675\ \mathrm{kJ\cdot kg^{-1}}$ ; pompe isenthalpique donc $h_1 = h_4$ ; turbine isentropique donc $s_2 = s_3 = s_g(1\ \mathrm{bar}) \approx 7{,}36\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$, ce qui donne à 10 bar $T_2 \approx 370\ °C$ et $h_2 \approx 3\,200\ \mathrm{kJ\cdot kg^{-1}}$ (lecture sur le diagramme $\log P$–$h$, document image ; valeurs issues des tables de vapeur d'eau — limite signalée dans la revue).

### Q30
#### Solution

Premier principe en régime permanent (variations d'énergie cinétique et potentielle négligées) :

- Turbine adiabatique : travail utile massique fourni par le fluide :
$$\boxed{w_{iT} = h_2 - h_3 \approx 3\,200 - 2\,675 \approx 5{,}2\times10^2\ \mathrm{kJ\cdot kg^{-1}}}$$
- Générateur de vapeur (isobare) : transfert thermique massique reçu par le fluide :
$$\boxed{q_{GV} = h_2 - h_1 \approx 3\,200 - 417 \approx 2{,}8\times10^3\ \mathrm{kJ\cdot kg^{-1}}}$$
- Condenseur (isobare) : pour le fluide $q_{Cond} = h_4 - h_3 \approx -2\,258\ \mathrm{kJ\cdot kg^{-1}}$ ; le circuit secondaire récupère :
$$\boxed{|q_{Cond}| = h_3 - h_4 \approx 2{,}3\times10^3\ \mathrm{kJ\cdot kg^{-1}}}$$
- Rendement :
$$\boxed{\eta = \frac{w_{iT}}{q_{GV}} = \frac{h_2 - h_3}{h_2 - h_1} \approx \frac{520}{2\,780} \approx 0{,}19\ \text{(19 \%)}}$$

Vérification : $q_{GV} + q_{Cond} = w_{iT}$ ($2\,780 - 2\,258 \approx 522$ ✓).

### Q31
#### Solution

Bilan de puissance : $P_{elec} = D_{m1}\,w_{iT}$ (rendement alternateur 100 %), donc

$$\boxed{D_{m1} = \frac{P_{elec}}{w_{iT}} \approx \frac{250\ \mathrm{kJ\cdot s^{-1}}}{520\ \mathrm{kJ\cdot kg^{-1}}} \approx 0{,}48\ \mathrm{kg\cdot s^{-1}}\ \approx 1{,}7\ \mathrm{t\cdot h^{-1}}}$$

## Partie VI — Machine synchrone

### Q32
#### Solution

**Non**, la norme de $\vec{B}$ n'est pas uniforme dans le circuit magnétique : les lignes de champ sont resserrées dans **l'entrefer** (et au voisinage immédiat des conducteurs de la spire), où le champ est **le plus intense** ; il est **le moins intense** dans l'air, à l'extérieur du circuit magnétique (loin du fer), où les lignes sont très écartées.

### Q33
#### Solution

Théorème d'Ampère appliqué à la ligne de champ moyenne (longueur $L_{fer}$ dans le fer, $2e$ dans l'entrefer — la ligne traverse l'entrefer deux fois ; une seule spire, donc courant enlacé $i_1(t)$) :

$$\boxed{2e\,H_{air} + L_{fer}\,H_{fer} = i_1(t)}$$

### Q34
#### Solution

$\vec{B} = \mu_0 \vec{H}$ dans l'air et $\vec{B} = \mu_0 \mu_r \vec{H}$ dans le fer, avec $B_{air} \approx B_{fer} = B$ (conservation du flux) : $H_{air} = B/\mu_0$ et $H_{fer} = B/(\mu_0\mu_r)$. En reportant dans Q33 :

$$\frac{2e\,B}{\mu_0} + \frac{L_{fer}\,B}{\mu_0\mu_r} = i_1(t)$$

$$B = \frac{\mu_0\,i_1(t)}{2e + L_{fer}/\mu_r}$$

Comme $\mu_r e \gg L_{fer}$, le terme $L_{fer}/\mu_r$ est négligeable devant $2e$ :

$$\boxed{B \approx \frac{\mu_0\,i_1(t)}{2e}}$$

### Q35
#### Solution

Pour $i_1(t) > 0$, le champ radial créé par la spire change de signe de part et d'autre des conducteurs : c'est une fonction **carrée (créneau)** de $\theta$, de période $2\pi$, impaire, d'amplitude $B$ :

$$B_{spire}(\theta,t) = B\ \text{pour } \theta \in \left]0,\pi\right[$$

$$B_{spire}(\theta,t) = -B\ \text{pour } \theta \in \left]-\pi,0\right[$$

```text
Bspire
  +B ────┐      ┌────
         │      │
  −B     └──────┘
       −π      0      π
```

### Q36
#### Solution

L'enroulement à trois spires décalées d'un angle $\alpha \approx \pi/6$ crée la somme de trois créneaux décalés : $B_1(\theta,t) = B_{spire}(\theta) + B_{spire}(\theta-\alpha) + B_{spire}(\theta-2\alpha)$. L'allure est un **« escalier » à six paliers** de largeur $\pi/6$, de valeurs $3B,\ B,\ -B,\ -3B$ sur $[0,\pi[$, symétrique (impaire) sur $[\pi,2\pi[$ — une approximation en marches d'escalier du cosinus, ce qui justifie l'admission $B_1 = K i_1(t)\cos\theta$ :

```text
B1
 3B ───┐
  B   ─┼──┐
 −B   ─┼──┼──┐
−3B   ─┘  └──┴── ...
     0  α 2α  π ...  θ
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

$R_e L_e e$ est homogène à un **volume** : unité $\mathrm{m^3}$. C'est le **volume de l'entrefer** : $R_e$ = rayon (moyen) de l'entrefer, $L_e$ = longueur axiale de la machine (longueur des tôles), $e$ = largeur de l'entrefer.

### Q40
#### Solution

Avec $\Gamma_z(t) = \dfrac{\partial W_m}{\partial \theta_R}$ et l'expression admise de $W_m$ :

$$\Gamma_z(t) = \frac{R_e L_e e}{2\mu_0} \times 2\pi B_{r0} B_{s0} \sin\left(\omega_s t - \theta_R(t)\right)$$

$$\boxed{\Gamma_z(t) = \frac{\pi R_e L_e e\,B_{r0}\,B_{s0}}{\mu_0}\,\sin\left((\omega_s - \Omega)t - \theta_0\right)}$$

### Q41
#### Solution

Le couple moyen $\langle \Gamma_z \rangle$ est non nul si et seulement si la sinusoïde ne oscille pas, c'est-à-dire si $\omega_s = \Omega$ : c'est la **condition de synchronisme** (accrochage entre la vitesse de rotation du rotor et la pulsation du champ tournant statorique).

Alors $\omega_s t - \theta_R(t) = -\theta_0$ et :

$$\boxed{\langle \Gamma_z \rangle = -\frac{\pi R_e L_e e\,B_{r0}\,B_{s0}}{\mu_0}\,\sin\theta_0}$$

### Q42
#### Solution

- **Fonctionnement alternateur** (la machine fournit de l'énergie électrique) : le couple électromagnétique est résistant, $\langle \Gamma_z \rangle < 0$, donc $\sin\theta_0 > 0$ :
$$\boxed{\theta_0 \in \left]0,\pi\right[}$$
- **Fonctionnement moteur stable** : le couple est moteur, $\langle \Gamma_z \rangle > 0$, donc $\sin\theta_0 < 0$ :
$$\boxed{\theta_0 \in \left]-\pi,0\right[\ \text{(stable autour de } \theta_0 = -\pi/2\text{)}}$$

## Bilan

- **Partie I (chimie)** : couples acido-basiques et redox sur diagrammes E–pH ; $K_s(\mathrm{Cr(OH)_3}) \approx 10^{-30}$ (pH de début de précipitation ≈ 4,3 à 0,1 mol/L) ; $\mathrm{p}K_1(\mathrm{Cr_2O_7^{2-}/CrO_4^{2-}}) \approx 14{,}4$ à $C = 0{,}1$ mol/L ; déchromatation quasi totale ($K_2 \approx 10^{118}$) ; décyanuration quasi totale en milieu basique ($E(\mathrm{ClO^-/Cl^-}) \approx 1\ \mathrm{V} \gg E^\circ(\mathrm{CNO^-/CN^-})$), danger du $\mathrm{Cl_2}$ en milieu acide ; électrolyse de l'or à −1,4 V, $|J| \approx 100\ \mathrm{A\cdot m^{-2}}$, $m(\mathrm{Au}) = |J|S\Delta t M/F$, énergie indépendante de $S$.
- **Partie II (décantation)** : $v_l = 2r^2(\rho_0-\rho_e)g/(9\eta)$, $\tau_c = 2\rho_0 r^2/(9\eta)$ ; profil $n(z) = n_0 e^{v_l z/D}$ ; $n_0 = N_0 x/(e^x-1)$ avec $x = \tau_S/\tau_D$ ; clarification statique si $\tau_S \gg \tau_D$, dynamique si $\tau_S \leq \tau_T = L_b/u$.
- **Partie III (solaire)** : $\langle\Pi\rangle = E_0^2/(2\mu_0 c) \approx 477\ \mathrm{W/m^2}$ ; la ferme de 20 ha alimente ≈ $6{,}9\times10^3$ foyers.
- **Partie IV (courants de Foucault)** : $\langle\vec{F}\rangle = \gamma\tau B_0^2\omega/(2k)\,\vec{e_x}$ ; $\Delta E_c = \gamma\tau B_0^2\omega a/(2k)$ ; $V_1 = \sqrt{V_0^2 + \gamma B_0^2\omega a/(k\rho)} > V_3 = V_0$ ; tri par la portée des trajectoires, les aimantables restent sur le rotor.
- **Partie V (turbine)** : le fuel émet ≈ 1,7 fois plus de CO₂ que le méthane par kJ produit ; cycle de Hirn : $h_1 \approx h_4 \approx 417$, $h_3 \approx 2\,675$, $h_2 \approx 3\,200\ \mathrm{kJ/kg}$ ; $w_{iT} \approx 520$, $q_{GV} \approx 2\,780$, $|q_{Cond}| \approx 2\,258\ \mathrm{kJ/kg}$ ; $\eta \approx 19\ \%$, $D_{m1} \approx 0{,}48\ \mathrm{kg/s}$.
- **Partie VI (synchrone)** : $B \approx \mu_0 i_1/(2e)$ ; champ tournant $\vec{B_s} = B_{s0}\cos(\theta-\omega_s t)\vec{e_r}$ ; $\Gamma_z = (\pi R_e L_e e B_{r0}B_{s0}/\mu_0)\sin((\omega_s-\Omega)t-\theta_0)$ ; synchronisme $\Omega = \omega_s$, $\langle\Gamma_z\rangle = -(\pi R_e L_e e B_{r0}B_{s0}/\mu_0)\sin\theta_0$ ; alternateur si $\theta_0 \in \left]0,\pi\right[$, moteur stable si $\theta_0 \in \left]-\pi,0\right[$.
- **Limites** : diagrammes E–pH, courbe $J(E)$, schémas et diagramme $\log P$–$h$ extraits en images non OCRisées — méthodes données, valeurs déductibles du texte (pH = 6,7, pH 7,5, 12, E° = −0,6 V, J ≈ −10 mA/cm² à −1,4 V) ou des tables de vapeur d'eau ; détails dans la revue.
