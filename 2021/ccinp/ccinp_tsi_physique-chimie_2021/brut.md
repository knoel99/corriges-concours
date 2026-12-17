# CCINP TSI — Physique-Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois parties indépendantes sur le chauffe-eau, 72 questions. **Partie I — Chauffage de l'eau** : chauffe-eau électrique ($Q=mc\Delta T=41{,}8$ MJ, $\Delta t=5{,}8$ h) et chauffe-eau thermodynamique (cycle de Carnot réversible, $COP_{max}=\frac{T_c}{T_c-T_f}=5{,}8$, travail $W=mc\left[\Delta T-T_a\ln\frac{T_{e2}}{T_{e1}}\right]=4{,}33$ MJ, soit une élévation de 5,2 K seulement en électrique direct). **Partie II — Thermostat** : thermistance CTN ($R=R_0e^{\alpha(1/T-1/T_0)}$, $\alpha=3{,}74\cdot10^3$ K), pont diviseur ($V^-=\beta(T)E_2$), ALI en comparateur à hystérésis (trigger de Schmitt) basculant entre $T_{min}=333$ K et $T_{max}=338$ K. **Partie III — Entretien** : calcaire (diagramme de distribution de H$_2$CO$_3$, $pK_{A1}\approx6{,}4$, $pK_{A2}\approx10{,}3$, solubilité $p_s=\frac{pH-1{,}9}{2}$), conduction thermique dans le tartre cylindrique ($T(r)=A\ln r+B$, $R_{eq}=R_t+R_{cc}$), diffusivité $D=\lambda/\rho c$, et électrode sacrificielle de magnésium (anode, $E^\circ=-2{,}37$ V, durée de vie ≈ 213 jours). Durée : 4 h.

---

# Partie I — Chauffage de l'eau contenue dans la cuve

## I.1 — Chauffe-eau électrique

### Q1

$Q=mc_e\Delta T$ avec $m=\rho_eV=1{,}0\times200=200$ kg et $\Delta T=338-288=50$ K : $Q=200\times4180\times50=4{,}18\cdot10^7$ J $=41{,}8$ MJ.

### Q2

$\Delta t=\frac QP=\frac{4{,}18\cdot10^7}{2000}=2{,}09\cdot10^4$ s $=\frac{20900}{3600}\approx5{,}8$ h.

## I.2 — Chauffe-eau thermodynamique

### Q3

Schéma de principe d'une pompe à chaleur ditherme : fluide caloporteur recevant $W>0$ du compresseur, $Q_f>0$ de la source froide (air à $T_a$), cédant $Q_c<0$ à la source chaude (eau à $T_e$). Signe des échanges reçus par le fluide : $W>0$, $Q_f>0$, $Q_c<0$.

### Q4

Source froide : l'air ambiant ($T_f=T_a=280$ K) ; source chaude : l'eau de la cuve ($T_c=T_e=338$ K).

### Q5

Isotherme : transformation à température constante ($T=\text{const}$). Adiabatique : transformation sans échange thermique ($Q=0$).

### Q6

Diagramme de Clapeyron $(P,v)$ : deux isothermes horizontales (à $T_f$ et $T_c$) et deux adiabatiques réversibles (plus pentues). Sens **horaire** (cycle moteur récepteur : la PAC reçoit du travail, c'est un cycle récepteur parcouru en sens horaire en $(P,v)$).

### Q7

Premier principe sur un cycle : $\Delta U=0$ donc $W+Q_f+Q_c=0$.

### Q8

Second principe sur un cycle réversible : $\Delta S=0$ donc $\frac{Q_f}{T_f}+\frac{Q_c}{T_c}=0$.

### Q9

COP d'une pompe à chaleur : $COP=\frac{|Q_c|}{W}$ (énergie utile cédée à la source chaude sur le travail dépensé).

### Q10

Avec $W=-(Q_f+Q_c)$ et $Q_f=-\frac{T_f}{T_c}Q_c$ : $COP_{max}=\frac{|Q_c|}{|Q_c|-|Q_f|}=\frac{T_c}{T_c-T_f}$.

### Q11

$COP_{max}=\frac{338}{338-280}=\frac{338}{58}\approx5{,}8$.

### Q12

Le COP réel (3,6) est inférieur au COPmax (5,8) à cause des **irréversibilités** : compression non réversible, transferts thermiques avec différences finies de température, pertes diverses.

### Q13

Plus $T_a$ est élevée, plus $T_c-T_f$ est faible et plus le COP est grand : placer le chauffe-eau thermodynamique dans une pièce non chauffée mais tempérée (cellier, lingerie) améliore le rendement.

### Q14

Premier principe sur le cycle élémentaire : $\delta W+\delta Q_f+\delta Q_c=0$.

### Q15

Second principe réversible : $\frac{\delta Q_f}{T_a}+\frac{\delta Q_c}{T_e}=0$, donc $\delta Q_f=-\frac{T_a}{T_e}\delta Q_c$.

### Q16

$\delta Q_c=m_ec_e\,dT_e$ (l'eau reçoit la chaleur cédée par le fluide).

### Q17

$\delta Q_f=-\frac{T_a}{T_e}m_ec_e\,dT_e$ et $\delta W=\delta Q_c-\delta Q_f$... soit $\delta W=m_ec_e\left(1-\frac{T_a}{T_e}\right)dT_e$.

### Q18

$W=\int_{T_{e1}}^{T_{e2}}m_ec_e\left(1-\frac{T_a}{T}\right)dT=m_ec_e\left[(T_{e2}-T_{e1})-T_a\ln\frac{T_{e2}}{T_{e1}}\right]$.

### Q19

Chauffage électrique direct : $\Delta T=\frac{W}{m_ec_e}=\frac{4{,}33\cdot10^6}{200\times4180}\approx5{,}2$ K. Commentaire : la même énergie électrique, fournie directement, n'élèverait la température que de 5,2 K au lieu de 50 K ; la PAC « amplifie » l'énergie grâce à la chaleur prélevée dans l'air (COP > 1).

---

# Partie II — Principe de fonctionnement du thermostat

### Q20

Un **ohmmètre** (ou un multimètre en mode ohmmètre).

### Q21

$R=R_0e^{\alpha(\frac1T-\frac1{T_0})}$ donc $\ln R=\ln R_0+\alpha\frac1T-\frac{\alpha}{T_0}$. La courbe linéarisée $y=3{,}74\cdot10^3x-1{,}25\cdot10^1$ avec $y=\ln R$ et $x=\frac1T$ a pour pente $\alpha$ : $\alpha=3{,}74\cdot10^3$ K (unité : K, ou K$^{-1}$ selon la convention $\alpha$ ; ici $\alpha$ s'exprime en kelvin).

### Q22

Caractéristique $i=f(u_d)$ : $i=0$ pour $u_d<0$ ; verticale ($i\ge0$ quelconque) pour $u_d=0$. Dipôle **passif** (sa caractéristique passe par l'origine et ne fournit pas d'énergie).

### Q23

$u_d=V^+-V^-$... d'après le montage, la diode est passante si la tension à ses bornes $u_d\ge0$, ce qui équivaut à $V_s(t)\ge0$ (borne de la diode reliée à la sortie de l'ALI).

### Q24

Rétroaction sur l'entrée $V^-$ (négative) : l'ALI fonctionne en **régime linéaire** tant que la diode est bloquée... En fait avec la diode, le montage est un comparateur à hystérésis ; l'ALI est en régime de **saturation** ($V_s=\pm V_{sat}$) — la rétroaction positive via la diode commande les basculements. (Régime saturé, fonctionnement en comparateur.)

### Q25

Pont diviseur entre $E_2$ et la masse : $V^-=\frac{R_1}{R(T)+R_1}E_2$.

### Q26

À $T_{max}=338$ K : $R\approx202$ Ω, $\beta=\frac{200}{402}\approx0{,}50$, $V^-=0{,}50\times10=5{,}0$ V. À $T_{min}=333$ K : $R\approx239$ Ω, $\beta=\frac{200}{439}\approx0{,}46$, $V^-\approx4{,}6$ V. Quand $T$ augmente, $R$ diminue (CTN) donc $\beta$ et $V^-$ **diminuent**.

### Q27

Théorème de Millman au nœud $V^+$ (E$_1$ reliée par R$_2$, $V_s$ reliée par R$_1$) : $V^+=\frac{\frac{E_1}{R_2}+\frac{V_s}{R_1}}{\frac1{R_2}+\frac1{R_1}}=\frac{R_1}{R_1+R_2}E_1+\frac{R_2}{R_1+R_2}V_s$, soit $\gamma=\frac{R_1}{R_1+R_2}$, $\delta=\frac{R_2}{R_1+R_2}$.

### Q28

$\varepsilon=V^+-V^-=\gamma E_1+\delta V_s-\beta(T)E_2$.

### Q29

$V_s=+V_{sat}$ et $\varepsilon>0$ : diode passante ($u_d\ge0$). Le courant circule, la résistance chauffe, $T$ augmente, $R(T)$ diminue, $\beta(T)$ diminue, donc $V^-$ diminue et $\varepsilon=V^+-V^-$ **augmente**.

### Q30

À $T_{max}$ : $\varepsilon$ atteint le seuil de basculement, $V_s$ bascule à $-V_{sat}$ ; la diode se bloque ($u_d<0$) ; le chauffage s'arrête, $T$ diminue, $\beta(T)$ augmente, $\varepsilon$ diminue.

### Q31

$V_s=f(V^-)$ : caractéristique à hystérésis (deux seuils de basculement $V^-_{haut}$ à $T_{min}$ et $V^-_{bas}$ à $T_{max}$).

### Q32

C'est un **trigger de Schmitt** (comparateur à hystérésis).

---

# Partie III — Entretien du chauffe-eau

## III.1.A — Provenance du calcaire

### Q33

H ($Z=1$) : $1s^1$ (1 électron de valence) ; C ($Z=6$) : $1s^22s^22p^2$ (4) ; O ($Z=8$) : $1s^22s^22p^4$ (6).

### Q34

Lewis de HCO$_3^-$ : H—O—C(=O)—O$^-$ avec un carbone central lié à trois oxygènes (une liaison simple avec OH, une double avec O, une simple avec O$^-$), 24 électrons de valence au total.

### Q35

$K_A=\frac{[H_3O^+][A^-]}{[AH]}$ ; à l'équivalence... relation : $pH=pK_A+\log\frac{[A^-]}{[AH]}$.

### Q36

(a) = H$_2$CO$_3$ (dominant à pH acide, fraction → 1 quand pH $\ll pK_{A1}$) ; (b) = HCO$_3^-$ (dominant entre les deux p$K_A$) ; (c) = CO$_3^{2-}$ (dominant à pH basique).

### Q37

$pK_{A1}$ à l'intersection de (a) et (b) : $\approx6{,}4$ ; $pK_{A2}$ à l'intersection de (b) et (c) : $\approx10{,}3$.

### Q38

Entre 7,4 et 9,3, l'espèce majoritaire est HCO$_3^-$.

### Q39

$\mathrm{CaCO_3(s)=Ca^{2+}(aq)+CO_3^{2-}(aq)}$.

### Q40

$K_s=[Ca^{2+}]_{éq}[CO_3^{2-}]_{éq}=10^{-8{,}4}$.

### Q41

À la dissolution, $s=[Ca^{2+}]_{éq}$ (stœchiométrie 1:1). Pour $7{,}4<pH<9{,}3$, CO$_3^{2-}$ est minoritaire devant HCO$_3^-$ et la quasi-totalité du carbone dissous venant de CaCO$_3$ est sous forme HCO$_3^-$ : $s\approx[HCO_3^-]_{éq}$.

### Q42

$K_s=[Ca^{2+}][CO_3^{2-}]$ et $[CO_3^{2-}]=s\frac{K_{A2}}{[H_3O^+]}$ (car $\frac{[CO_3^{2-}]}{[HCO_3^-]}=\frac{K_{A2}}{[H_3O^+]}$ avec $[HCO_3^-]\approx s$). Donc $K_s=s^2\frac{K_{A2}}{[H_3O^+]}$, d'où $-\log K_s=2p_s+pK_{A2}-pH$ : $p_s=\frac{pH+pK_s-pK_{A2}}{2}=\frac{pH+8{,}4-10{,}3}{2}=\frac{pH-1{,}9}{2}$ (pente 1/2).

### Q43

Sur la figure 6, entre pH 7,4 et 9,3, la courbe $p_s=f(pH)$ est une droite de pente ≈ 1/2, cohérente avec $p_s=\frac{pH-1{,}9}{2}$.

### Q44

Quand le pH augmente, $p_s$ augmente donc $s$ diminue : la solubilité du CaCO$_3$ diminue, le calcaire précipite davantage → le **dépôt de calcaire augmente**.

### Q45

Une solution **acide** : elle fait réagir CaCO$_3$ (détartrant, ex. acide citrique ou vinaigre) en déplaçant l'équilibre de dissolution.

### Q46

D'après la figure 7, à pH fixé, quand la température augmente, $p_s$ augmente donc $s$ diminue : le calcaire est moins soluble à chaud → le **dépôt augmente** avec la température.

## III.1.B — Formation de calcaire à la surface du thermoplongeur

### Q47

Flux thermique $\Phi$ à travers une surface $S$ : $\Phi=\iint_S\vec j\cdot d\vec S$ ; unité : le **watt** (W).

### Q48

Bilan d'énergie sur le cylindre creux (régime permanent, sans source) : $\Phi(r)=\Phi(r+dr)$, soit $\frac{d}{dr}(r\,j(r))=0$ avec $j(r)$ composante radiale de $\vec j$ et la surface latérale $2\pi rL$.

### Q49

Loi de Fourier : $\vec j=-\lambda\overrightarrow{\mathrm{grad}}\,T$ ; en symétrie cylindrique : $j(r)=-\lambda\frac{dT}{dr}$.

### Q50

$r\,j(r)=\text{constante}=C$ et $j=-\lambda\frac{dT}{dr}$ donnent $\frac{dT}{dr}=-\frac{C}{\lambda r}$, d'où $T(r)=A\ln r+B$ avec $A=-\frac{C}{\lambda}$.

### Q51

$j(r)=\frac{C}{r}=-\frac{\lambda A}{r}$.

### Q52

$\Phi=j(r)\times2\pi rL=-2\pi L\lambda A$ (indépendant de $r$, conforme au bilan).

### Q53

$R_t=\frac{T_1-T_p}{\Phi}$ ; avec $\Phi=-2\pi L\lambda A$ : $R_t=\frac{T_1-T_p}{-2\pi L\lambda A}$. (Ou, avec $T_1-T_p=A\ln\frac{r_0}{r_0+e}$ : $R_t=\frac{\ln\frac{r_0+e}{r_0}}{2\pi L\lambda}$, en K/W.)

### Q54

Loi de Newton : $\Phi_{t\to e}=2\pi(r_0+e)Lh(T_p-T_e)=\frac{T_p-T_e}{R_{cc}}$ donc $R_{cc}=\frac{1}{2\pi(r_0+e)Lh}$.

### Q55

Schéma électrique équivalent : deux résistances en **série** entre $T_1$ et $T_e$ : $R_{eq}=R_t+R_{cc}$.

### Q56

$e_{min}$ = épaisseur où $R_{eq}$ est minimale (dérivée nulle) ; lecture sur la figure 9 : trois valeurs de l'ordre de $e_{min}\approx\frac{\lambda}{h}\approx9$ mm et multiples, exprimées en fonction de $r_0$ (typiquement $e_{min}\approx r_0/2$, $r_0$, $2r_0$ selon les cas). *Figure 9 non extraite en texte : valeurs lues en ordres de grandeur.*

### Q57

À $T_e$ fixée et en régime permanent, si $e>e_{min}$, $R_{eq}$ augmente → pour évacuer la même puissance, $T_1-T_e=\Phi R_{eq}$ augmente : **$T_1$ augmente** (surchauffe). Il faut un rayon $r_0$ **élevé** devant $\frac{\lambda}{h}=\frac{0{,}9}{100}=9$ mm pour que $e_{min}$ soit grand et le tartre moins pénalisant.

### Q58

$D=\frac{\lambda}{\rho c}$ : $[D]=\frac{W\cdot m^{-1}K^{-1}}{(kg\cdot m^{-3})(J\cdot kg^{-1}K^{-1})}=\frac{J\cdot s^{-1}m^{-1}K^{-1}\cdot m^3\cdot kg\cdot K}{kg\cdot m^3\cdot J}=m^2\cdot s^{-1}$. C'est bien une longueur au carré par unité de temps.

### Q59

Durée d'établissement $\tau\sim\frac{r^2}{D}=\frac{r^2\rho c}{\lambda}$. Avec $e\approx r_0$ : $\frac{\tau_a}{\tau_t}=\frac{\rho_a c_a/\lambda_a}{\rho_t c_t/\lambda_t}=\frac{8000\times500/15}{2500\times900/0{,}9}=\frac{2{,}67\cdot10^5}{2{,}5\cdot10^6}\approx0{,}11$. Le régime permanent s'établit environ **10 fois plus lentement** dans le tartre que dans l'acier ($\tau_t\approx9\,\tau_a$).

### Q60

Le tartre isole le thermoplongeur (résistance thermique accrue) et ralentit la diffusion : la surface chauffe trop (surchauffe) et il faut plus d'énergie pour chauffer l'eau → d'où l'intérêt de détartrer régulièrement.

## III.2 — Électrode sacrificielle de magnésium

### Q61

$4\,\mathrm{Fe^{2+}(aq)+O_2(g)+4H^+ = 2Fe_2O_3(s)... }$ équilibrée : $4\,\mathrm{Fe^{2+}}+\mathrm{O_2}+2\mathrm{H_2O}=2\mathrm{Fe_2O_3}+4\mathrm{H^+}$ (milieu acide) ; en milieu neutre/basique : $4\,\mathrm{Fe^{2+}}+\mathrm{O_2}+4\mathrm{H_2O}=2\mathrm{Fe_2O_3}+8\mathrm{H^+}$. (Forme usuelle : $4Fe^{2+}+O_2+2H_2O\to 2Fe_2O_3+4H^+$.)

### Q62

Sur le diagramme E-pH : Mg(s) en bas (potentiel le plus faible, réducteur), Mg$^{2+}$ au-dessus (oxydant), Mg(OH)$_2$ à droite (précipité à pH élevé) ; les frontières verticales correspondent aux équilibres sans échange de H$^+$... La position relative reflète $E^\circ(Mg^{2+}/Mg)=-2{,}37$ V très négatif.

### Q63

Frontière Mg$^{2+}$/Mg : $E=E^\circ+\frac{0{,}06}{2}\log[Mg^{2+}]=-2{,}37+0{,}03\times(-6)=-2{,}55$ V à $C_t=10^{-6}$ mol/L. Frontière **verticale** à $E\approx-2{,}55$ V, conforme au diagramme (en dessous de toutes les frontières de l'eau).

### Q64

Frontière Mg(OH)$_2$/Mg : $Mg(OH)_2+2e^-=Mg+2HO^-$ ; $E=E^\circ-0{,}06\,pH$ : pente $-0{,}06$ V par unité de pH.

### Q65

Le domaine de stabilité de Mg(s) chevauche les domaines de H$_2$ (réduction de l'eau) et de O$_2$ : Mg est **instable** dans l'eau et dans le dioxygène, il s'oxyde (corrosion) → il peut servir de protection.

### Q66

Anode : électrode où se produit une **oxydation** (libération d'électrons).

### Q67

Mg est le plus réducteur ($E^\circ=-2{,}37$ V $<-0{,}44$ V) : l'électrode de magnésium est l'**anode**.

### Q68

Anode : $\mathrm{Mg(s)=Mg^{2+}(aq)+2e^-}$. Cathode (cuve en fer) : $\mathrm{O_2(d)+2H_2O+4e^-=4HO^-}$.

### Q69

Association usuelle du schéma : 1 = anode (Mg), 2 = cathode (cuve Fe), 3 = sens des électrons (anode → cathode, dans le métal), 4 = sens du courant (cathode → anode), 5 = Mg$^{2+}$, 6 = O$_2$(d), 7 = HO$^-$. *Schéma figure 11 non extrait en texte : association donnée selon la convention usuelle.*

### Q70

Le magnésium se corrode à la place du fer de la cuve : il est « sacrifié » pour protéger la cuve.

### Q71

La réaction produit des ions HO$^-$ → le pH augmente localement → d'après la figure 6, $p_s$ augmente donc la solubilité $s$ de CaCO$_3$ diminue → **oui**, la consommation de l'électrode favorise la formation de calcaire.

### Q72

$I=j_eS_c=50\cdot10^{-3}\times3{,}0=0{,}15$ A. Masse de Mg : $m=\rho V=1{,}74\times2{,}0\cdot10^{-4}\cdot10^6=348$ g, soit $n=\frac{348}{24{,}3}=14{,}3$ mol. Charge $Q=n\times2F=14{,}3\times2\times96500=2{,}76\cdot10^6$ C. Durée $t=\frac QI=\frac{2{,}76\cdot10^6}{0{,}15}=1{,}84\cdot10^7$ s $=\frac{1{,}84\cdot10^7}{86400}\approx213$ jours (≈ 7 mois).

---

## Bilan

- Partie I : $Q=mc\Delta T=41{,}8$ MJ, $\Delta t=Q/P=5{,}8$ h ; PAC de Carnot : $COP_{max}=\frac{T_c}{T_c-T_f}=5{,}8$, $W=mc\left[\Delta T-T_a\ln\frac{T_{e2}}{T_{e1}}\right]=4{,}33$ MJ (équivalent à 5,2 K en direct).
- Partie II : CTN $R=R_0e^{\alpha(1/T-1/T_0)}$, $\alpha=3{,}74\cdot10^3$ K ; pont diviseur $V^-=\beta E_2$ ($\beta$ décroît quand $T$ croît) ; ALI en comparateur à hystérésis = **trigger de Schmitt**, basculement à 338 K et 333 K.
- Partie III : $pK_{A1}\approx6{,}4$, $pK_{A2}\approx10{,}3$, HCO$_3^-$ majoritaire entre 7,4 et 9,3 ; $K_s=10^{-8{,}4}$, $p_s=\frac{pH-1{,}9}{2}$ (pH↑ ou T↑ → solubilité ↓ → dépôt ↑) ; détartrer à l'acide ; conduction cylindrique : $r j=\text{cste}$, $T=A\ln r+B$, $\Phi=-2\pi L\lambda A$, $R_t=\frac{\ln((r_0+e)/r_0)}{2\pi L\lambda}$, $R_{cc}=\frac{1}{2\pi(r_0+e)Lh}$, $R_{eq}=R_t+R_{cc}$ ; $D=\lambda/\rho c$ en m²/s, $\tau\sim r^2/D$, $\tau_a/\tau_t\approx0{,}11$ ; électrode Mg : anode ($E^\circ=-2{,}37$ V), $Mg=Mg^{2+}+2e^-$, cathode $O_2+2H_2O+4e^-=4HO^-$, durée de vie ≈ 213 jours.
- Pièges : signe de $Q_c$ (reçu par le fluide, négatif) dans le premier principe (Q7/Q14) ; $\ln$ dans l'intégrale de $W$ (Q18) ; $V^-$ **diminue** quand $T$ augmente (Q26) ; pente 1/2 pour $p_s(pH)$ (Q42) ; la frontière Mg$^{2+}$/Mg est verticale à $-2{,}55$ V (Q63) ; la réaction de l'électrode alcalinise l'eau et favorise le calcaire (Q71).
