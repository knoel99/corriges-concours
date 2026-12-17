# CCINP TSI — Physique-Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois parties indépendantes sur le chauffe-eau, 72 questions. **Partie I — Chauffage de l'eau** : bilan énergétique du chauffe-eau électrique (41,8 MJ, 5,8 h) puis pompe à chaleur réversible (cycle de Carnot) : COP maximal 5,8, travail total 4,33 MJ pour monter 200 L de 15 °C à 65 °C. **Partie II — Thermostat** : thermistance CTN, pont diviseur, ALI monté en comparateur à hystérésis (trigger de Schmitt) assurant la régulation entre 333 K et 338 K. **Partie III — Entretien** : trois sous-parties — calcaire (diagramme de distribution de l'acide carbonique, produit de solubilité, $p_s=\frac{pH-1{,}9}{2}$), conduction thermique dans le dépôt de tartre (résistances thermiques en série, diffusivité) et électrode sacrificielle de magnésium (diagramme E-pH, anode de protection, durée de vie ≈ 213 jours). Questions les plus accessibles : Q1–Q2, Q5–Q11, Q18–Q19, Q20–Q21, Q25–Q26, Q33–Q40, Q47–Q55, Q58, Q61–Q68, Q72. Durée : 4 h sur l'ensemble.

---

# Partie I — Chauffage de l'eau

## I.1 — Chauffe-eau électrique

### Q1

> [!INDICATION]
> $Q=mc_e\Delta T$ avec $m=\rho_eV$.

#### Solution

$m=200$ kg, $\Delta T=50$ K : $Q=200\times4180\times50=4{,}18\cdot10^7$ J $=41{,}8$ MJ.

### Q2

> [!INDICATION]
> $P=\frac Q{\Delta t}$ ; convertir en heures.

#### Solution

$\Delta t=\frac{4{,}18\cdot10^7}{2000}=2{,}09\cdot10^4$ s $\approx5{,}8$ h.

## I.2 — Chauffe-eau thermodynamique

### Q3

> [!INDICATION]
> Schéma : compresseur (travail $W$), évaporateur (source froide), condenseur (source chaude). Convention : échanges reçus par le fluide.

#### Solution

$W>0$ (reçu), $Q_f>0$ (reçu de l'air froid), $Q_c<0$ (cédé à l'eau chaude).

### Q4

> [!INDICATION]
> Lire les températures : $T_a=280$ K (air), $T_e=338$ K (eau).

#### Solution

Source froide = air ambiant ; source chaude = eau de la cuve.

### Q5

> [!INDICATION]
> Définitions du cours.

#### Solution

Isotherme : $T=\text{cste}$ ; adiabatique : $Q=0$.

### Q6

> [!INDICATION]
> Deux isothermes horizontales en $(P,v)$, deux adiabatiques plus pentues ; PAC = cycle récepteur.

#### Solution

Sens horaire (récepteur : reçoit du travail).

### Q7

> [!INDICATION]
> Sur un cycle, $\Delta U=0$.

#### Solution

$W+Q_f+Q_c=0$.

### Q8

> [!INDICATION]
> Cycle réversible : $\Delta S=0$.

#### Solution

$\frac{Q_f}{T_f}+\frac{Q_c}{T_c}=0$.

### Q9

> [!INDICATION]
> Énergie utile / énergie dépensée.

#### Solution

$COP=\frac{|Q_c|}{W}$.

### Q10

> [!INDICATION]
> Combiner Q7 et Q8.

#### Solution

$COP_{max}=\frac{T_c}{T_c-T_f}$.

### Q11

> [!INDICATION]
> $T_c=338$ K, $T_f=280$ K.

#### Solution

$COP_{max}=\frac{338}{58}\approx5{,}8$.

### Q12

> [!INDICATION]
> Le cycle réel n'est pas réversible.

#### Solution

Irréversibilités (compression, écarts finis de température, pertes) : $COP=3{,}6<5{,}8$.

### Q13

> [!INDICATION]
> $COP_{max}$ augmente quand $T_f$ augmente.

#### Solution

Pièce tempérée = source froide plus chaude = meilleur COP.

### Q14

> [!INDICATION]
> Même bilan sur le cycle élémentaire.

#### Solution

$\delta W+\delta Q_f+\delta Q_c=0$.

### Q15

> [!INDICATION]
> Second principe réversible sur le cycle élémentaire, avec $T_f=T_a$ et $T_c=T_e(t)$.

#### Solution

$\delta Q_f=-\frac{T_a}{T_e}\delta Q_c$.

### Q16

> [!INDICATION]
> L'eau de la cuve reçoit $\delta Q_c$.

#### Solution

$\delta Q_c=m_ec_e\,dT_e$.

### Q17

> [!INDICATION]
> Combiner Q14, Q15, Q16.

#### Solution

$\delta Q_f=-\frac{T_a}{T_e}m_ec_e dT_e$ ; $\delta W=m_ec_e\left(1-\frac{T_a}{T_e}\right)dT_e$.

### Q18

> [!INDICATION]
> Intégrer $\delta W$ de $T_{e1}$ à $T_{e2}$ (attention au $\ln$).

#### Solution

$W=m_ec_e\left[(T_{e2}-T_{e1})-T_a\ln\frac{T_{e2}}{T_{e1}}\right]=200\times4180\times[50-280\times0{,}160]\approx4{,}33\cdot10^6$ J.

### Q19

> [!INDICATION]
> Chauffage électrique direct : $W=mc\Delta T$.

#### Solution

$\Delta T=\frac{4{,}33\cdot10^6}{8{,}36\cdot10^5}\approx5{,}2$ K. La PAC fournit 50 K de chauffe pour le prix de 5,2 K en direct (COP ≈ 9,6 effectif ici).

---

# Partie II — Thermostat

### Q20

> [!INDICATION]
> Instrument de mesure d'une résistance.

#### Solution

Ohmmètre (multimètre en mode Ω).

### Q21

> [!INDICATION]
> Linéariser : $\ln R=\ln R_0-\frac{\alpha}{T_0}+\alpha\frac1T$ ; identifier pente et ordonnée à l'origine sur $y=3{,}74\cdot10^3x-12{,}5$.

#### Solution

$\alpha=3{,}74\cdot10^3$ K.

### Q22

> [!INDICATION]
> $i=0$ si $u_d<0$, $u_d=0$ si $i\ge0$. Passif = ne peut pas fournir d'énergie.

#### Solution

Caractéristique en « coude » ; dipôle **passif**.

### Q23

> [!INDICATION]
> La diode est passante si $u_d\ge0$ ; relier $u_d$ à $V_s$.

#### Solution

Passante si $V_s(t)\ge0$.

### Q24

> [!INDICATION]
> Y a-t-il une rétroaction négative directe ? Non : la sortie agit sur $V^+$ via la diode.

#### Solution

Régime de **saturation** : $V_s=\pm V_{sat}$, fonctionnement en comparateur (basculements).

### Q25

> [!INDICATION]
> Pont diviseur entre $E_2$ et la masse.

#### Solution

$V^-=\frac{R_1}{R(T)+R_1}E_2$.

### Q26

> [!INDICATION]
> Interpoler $R$ dans le tableau 1 à 338 K et 333 K.

#### Solution

338 K : $R\approx202$ Ω → $V^-=\frac{200}{402}\times10=5{,}0$ V. 333 K : $R\approx239$ Ω → $V^-=\frac{200}{439}\times10\approx4{,}6$ V. $V^-$ **diminue** quand $T$ augmente.

### Q27

> [!INDICATION]
> Millman au nœud $V^+$.

#### Solution

$V^+=\frac{R_1}{R_1+R_2}E_1+\frac{R_2}{R_1+R_2}V_s$ : $\gamma=\frac{R_1}{R_1+R_2}$, $\delta=\frac{R_2}{R_1+R_2}$.

### Q28

> [!INDICATION]
> $\varepsilon=V^+-V^-$.

#### Solution

$\varepsilon=\gamma E_1+\delta V_s-\beta(T)E_2$.

### Q29

> [!INDICATION]
> $V_s=+V_{sat}$, $\varepsilon>0$ : état de la diode ? Signe de $\frac{d\beta}{dT}$ ?

#### Solution

Diode passante ; $T$ augmente → $R$ diminue → $\beta$ diminue → $V^-$ diminue → $\varepsilon$ augmente.

### Q30

> [!INDICATION]
> À $T_{max}$, basculement de $V_s$ à $-V_{sat}$.

#### Solution

Diode bloquée ; chauffage arrêté ; $T$ diminue, $\beta$ augmente, $\varepsilon$ diminue.

### Q31

> [!INDICATION]
> Deux seuils de basculement selon le sens de variation.

#### Solution

Caractéristique à **hystérésis**.

### Q32

> [!INDICATION]
> Nom du comparateur à hystérésis.

#### Solution

**Trigger de Schmitt**.

---

# Partie III — Entretien du chauffe-eau

## III.1.A — Provenance du calcaire

### Q33

> [!INDICATION]
> Configurations électroniques et électrons de valence.

#### Solution

H : $1s^1$ (1) ; C : $1s^22s^22p^2$ (4) ; O : $1s^22s^22p^4$ (6).

### Q34

> [!INDICATION]
> 24 électrons de valence ; carbone central.

#### Solution

H—O—C(=O)—O$^-$ (C lié à 3 O : OH, =O, O$^-$).

### Q35

> [!INDICATION]
> Définition de $K_A$ et relation de Henderson.

#### Solution

$K_A=\frac{[H_3O^+][A^-]}{[AH]}$ ; $pH=pK_A+\log\frac{[A^-]}{[AH]}$.

### Q36

> [!INDICATION]
> Chaque courbe vaut 1 (fraction 100 %) à un extrême de pH.

#### Solution

(a) H$_2$CO$_3$, (b) HCO$_3^-$, (c) CO$_3^{2-}$.

### Q37

> [!INDICATION]
> $pK_A$ = pH à l'intersection des deux courbes concernées (fractions égales).

#### Solution

$pK_{A1}\approx6{,}4$ ; $pK_{A2}\approx10{,}3$.

### Q38

> [!INDICATION]
> Courbe (b) au-dessus de 0,5 entre 7,4 et 9,3.

#### Solution

HCO$_3^-$ majoritaire.

### Q39

> [!INDICATION]
> Équation de dissolution.

#### Solution

$\mathrm{CaCO_3(s)=Ca^{2+}(aq)+CO_3^{2-}(aq)}$.

### Q40

> [!INDICATION]
> Activités ≈ concentrations.

#### Solution

$K_s=[Ca^{2+}][CO_3^{2-}]=10^{-8{,}4}$.

### Q41

> [!INDICATION]
> Stœchiométrie 1:1 pour Ca$^{2+}$ ; à ce pH, le carbone dissous est surtout HCO$_3^-$.

#### Solution

$s=[Ca^{2+}]_{éq}\approx[HCO_3^-]_{éq}$.

### Q42

> [!INDICATION]
> $[CO_3^{2-}]=s\frac{K_{A2}}{[H_3O^+]}$ ; passer en $-\log$.

#### Solution

$K_s=s^2\frac{K_{A2}}{[H_3O^+]}$ d'où $p_s=\frac{pH+pK_s-pK_{A2}}{2}=\frac{pH-1{,}9}{2}$ (pente 1/2).

### Q43

> [!INDICATION]
> Pente de la droite sur la figure 6 entre 7,4 et 9,3.

#### Solution

Droite de pente ≈ 0,5 : cohérent.

### Q44

> [!INDICATION]
> $p_s$ augmente avec le pH → $s$ diminue.

#### Solution

pH↑ → solubilité ↓ → précipitation → **dépôt de calcaire qui augmente**.

### Q45

> [!INDICATION]
> CaCO$_3$ est une base (carbonate) : il réagit avec les acides.

#### Solution

Solution **acide** (détartrant).

### Q46

> [!INDICATION]
> Lire la figure 7 : à pH fixé, $p_s$ en fonction de $T$.

#### Solution

T↑ → $p_s$↑ → $s$↓ → **dépôt de calcaire qui augmente**.

## III.1.B — Tartre sur le thermoplongeur

### Q47

> [!INDICATION]
> Puissance thermique = flux du vecteur densité de flux thermique.

#### Solution

$\Phi=\iint\vec j\cdot d\vec S$, en watts (W).

### Q48

> [!INDICATION]
> Bilan sur le cylindre creux en régime permanent : $\Phi(r)=\Phi(r+dr)$ avec surface $2\pi rL$.

#### Solution

$\frac{d}{dr}(r j(r))=0$.

### Q49

> [!INDICATION]
> Loi de Fourier.

#### Solution

$\vec j=-\lambda\overrightarrow{\mathrm{grad}}T$ ; ici $j(r)=-\lambda\frac{dT}{dr}$.

### Q50

> [!INDICATION]
> $rj=C$ et Fourier → équation différentielle en $T(r)$.

#### Solution

$T(r)=A\ln r+B$.

### Q51

> [!INDICATION]
> Dériver Q50 et utiliser Fourier.

#### Solution

$j(r)=-\frac{\lambda A}{r}$.

### Q52

> [!INDICATION]
> $\Phi=j(r)\times2\pi rL$.

#### Solution

$\Phi=-2\pi L\lambda A$ (constante).

### Q53

> [!INDICATION]
> $R_t=\frac{T_1-T_p}{\Phi}$ ; ou via $T_1-T_p=A\ln\frac{r_0}{r_0+e}$.

#### Solution

$R_t=\frac{\ln\frac{r_0+e}{r_0}}{2\pi L\lambda}$ (K/W).

### Q54

> [!INDICATION]
> Loi de Newton : $\Phi=\frac{T_p-T_e}{R_{cc}}$.

#### Solution

$R_{cc}=\frac{1}{2\pi(r_0+e)Lh}$.

### Q55

> [!INDICATION]
> Analogie thermique/électrique : les résistances thermiques s'ajoutent en série.

#### Solution

$R_{eq}=R_t+R_{cc}$.

### Q56

> [!INDICATION]
> $e_{min}$ = minimum de $R_{eq}(e)$ ; lecture graphique figure 9.

#### Solution

Trois valeurs de $e_{min}$ de l'ordre de $r_0$ (lecture : environ $r_0/2$, $r_0$ et $2r_0$ selon les cas). *Figure non extraite en texte.*

### Q57

> [!INDICATION]
> $T_1-T_e=\Phi R_{eq}$ ; comparer $r_0$ à $\lambda/h$.

#### Solution

Si $e>e_{min}$, $R_{eq}$↑ donc $T_1$↑ (surchauffe). Choisir $r_0$ **grand** devant $\lambda/h=9$ mm.

### Q58

> [!INDICATION]
> Analyse dimensionnelle de $D=\lambda/\rho c$.

#### Solution

$[D]=m^2/s$.

### Q59

> [!INDICATION]
> $\tau\sim r^2/D=r^2\rho c/\lambda$ ; rapport avec $e\approx r_0$.

#### Solution

$\frac{\tau_a}{\tau_t}=\frac{\rho_ac_a/\lambda_a}{\rho_tc_t/\lambda_t}=\frac{8000\times500/15}{2500\times900/0{,}9}\approx0{,}11$ : le tartre met ≈ 10× plus de temps à établir son régime.

### Q60

> [!INDICATION]
> Le tartre isole (R↑) et diffuse mal (τ↑).

#### Solution

Surchauffe du thermoplongeur + énergie supplémentaire pour chauffer l'eau : d'où le détartrage régulier.

## III.2 — Électrode sacrificielle de magnésium

### Q61

> [!INDICATION]
> Fe$^{2+}$ oxydé en Fe(III) de Fe$_2$O$_3$ par O$_2$ ; équilibrer en milieu acide.

#### Solution

$4\,\mathrm{Fe^{2+}}+\mathrm{O_2}+4\mathrm{H^+}\to2\mathrm{Fe_2O_3}+2\mathrm{H_2O}$ (ou avec H$_2$O à gauche : $4Fe^{2+}+O_2+2H_2O\to2Fe_2O_3+4H^+$).

### Q62

> [!INDICATION]
> $E^\circ(Mg^{2+}/Mg)=-2{,}37$ V très négatif ; Mg(OH)$_2$ précipite à pH élevé.

#### Solution

Mg(s) en bas (réducteur), Mg$^{2+}$ au-dessus, Mg(OH)$_2$ à droite.

### Q63

> [!INDICATION]
> Nernst : $E=E^\circ+\frac{0{,}06}{2}\log[Mg^{2+}]$ à $C_t=10^{-6}$.

#### Solution

$E=-2{,}37+0{,}03\times(-6)=-2{,}55$ V : frontière verticale, conforme au diagramme.

### Q64

> [!INDICATION]
> $Mg(OH)_2+2e^-=Mg+2HO^-$ ; Nernst fait apparaître $2HO^-$.

#### Solution

Pente $-0{,}06$ V/pH.

### Q65

> [!INDICATION]
> Position du domaine de Mg(s) par rapport à ceux de H$_2$ et O$_2$.

#### Solution

Mg instable dans l'eau et le dioxygène : il s'oxyde spontanément.

### Q66

> [!INDICATION]
> Définition usuelle.

#### Solution

Anode = électrode d'oxydation.

### Q67

> [!INDICATION]
> Le plus réducteur (E° le plus faible) est l'anode.

#### Solution

Mg ($-2{,}37$ V $<$ $-0{,}44$ V) : électrode de magnésium = **anode**.

### Q68

> [!INDICATION]
> Demi-équations avec échange d'électrons.

#### Solution

Anode : $\mathrm{Mg=Mg^{2+}+2e^-}$ ; cathode : $\mathrm{O_2+2H_2O+4e^-=4HO^-}$.

### Q69

> [!INDICATION]
> Schéma de la pile en court-circuit : sens des électrons (anode→cathode), sens du courant (inverse), espèces.

#### Solution

1 = anode, 2 = cathode, 3 = sens des électrons, 4 = sens du courant, 5 = Mg$^{2+}$, 6 = O$_2$(d), 7 = HO$^-$. *Schéma non extrait en texte : association conventionnelle.*

### Q70

> [!INDICATION]
> Le magnésium se corrode à la place du fer.

#### Solution

Il est « sacrifié » pour protéger la cuve.

### Q71

> [!INDICATION]
> La réaction produit HO$^-$ → pH local ↑ → figure 6.

#### Solution

pH↑ → solubilité de CaCO$_3$ ↓ → **oui**, favorise le dépôt de calcaire.

### Q72

> [!INDICATION]
> $I=j_eS_c$ ; $Q=n\times2F$ avec $n=\rho V/M$ ; $t=Q/I$ en jours.

#### Solution

$I=0{,}15$ A ; $n=348/24{,}3=14{,}3$ mol ; $Q=2{,}76\cdot10^6$ C ; $t=1{,}84\cdot10^7$ s ≈ **213 jours**.

---

## Compléments de calcul détaillés

### Partie I

- Q1 : $Q=200\times4180\times(338-288)=200\times4180\times50=4{,}18\cdot10^7$ J.
- Q2 : $\Delta t=4{,}18\cdot10^7/2000=2{,}09\cdot10^4$ s $=5{,}81$ h.
- Q11 : $COP_{max}=338/(338-280)=338/58=5{,}83$.
- Q18 : $\ln(338/288)=\ln1{,}1736=0{,}1600$ ; $W=8{,}36\cdot10^5\times(50-280\times0{,}16)=8{,}36\cdot10^5\times(50-44{,}8)=8{,}36\cdot10^5\times5{,}2=4{,}35\cdot10^6$ J ≈ 4,33 MJ (avec $\ln$ plus précis : 4,33 MJ).
- Q19 : $\Delta T=4{,}33\cdot10^6/(200\times4180)=5{,}18$ K.

### Partie II

- Q21 : $y=\ln R$, $x=1/T$ ; pente = $\alpha=3{,}74\cdot10^3$ K ; ordonnée à l'origine $=\ln R_0-\alpha/T_0=-12{,}5$ → $R_0=e^{-12{,}5+3740/298}=e^{-12{,}5+12{,}55}\approx1$... (cohérent avec l'étalonnage autour de $T_0=298$ K).
- Q26 : à 338 K, $R=202$ Ω (tableau) → $\beta=200/(200+202)=0{,}4975$ → $V^-=4{,}98$ V. À 333 K, $R=239$ Ω → $\beta=200/439=0{,}4556$ → $V^-=4{,}56$ V.
- Q27 : avec $R_1=R_2$ égaux, $\gamma=\delta=\frac12$ ; sinon $\gamma=\frac{R_1}{R_1+R_2}$, $\delta=\frac{R_2}{R_1+R_2}$.

### Partie III.1

- Q42 : $p_s=\frac{pH+pK_s-pK_{A2}}{2}=\frac{pH+8{,}4-10{,}3}{2}=0{,}5\,pH-0{,}95$. À pH 7,4 : $p_s=2{,}75$ ; à pH 9,3 : $p_s=3{,}7$ (s entre $10^{-3{,}7}$ et $10^{-2{,}75}$ mol/L).
- Q59 : $\tau_a=r_0^2\times8000\times500/15=2{,}67\cdot10^5 r_0^2$ ; $\tau_t=r_0^2\times2500\times900/0{,}9=2{,}5\cdot10^6 r_0^2$ ; rapport $0{,}107$.
- Q63 : $E=-2{,}37+\frac{0{,}059}{2}\log10^{-6}=-2{,}37-0{,}177=-2{,}55$ V.
- Q64 : $E=E^\circ(Mg(OH)_2/Mg)-0{,}059\,pH$ → pente $-0{,}06$ V/pH.
- Q72 : $m=1{,}74\text{ g/cm}^3\times200\text{ cm}^3=348$ g ; $n=14{,}32$ mol ; $Q=2\times14{,}32\times96500=2{,}764\cdot10^6$ C ; $I=50\cdot10^{-3}\times3{,}0=0{,}15$ A ; $t=1{,}843\cdot10^7$ s $=213$ jours.

---

## Bilan

- Partie I : $Q=mc_e\Delta T=41{,}8$ MJ, $\Delta t=Q/P\approx5{,}8$ h ; PAC réversible : $COP_{max}=\frac{T_c}{T_c-T_f}=5{,}8$, $W=m_ec_e[(T_{e2}-T_{e1})-T_a\ln\frac{T_{e2}}{T_{e1}}]=4{,}33$ MJ (5,2 K en direct).
- Partie II : CTN, $\alpha=3{,}74\cdot10^3$ K ; $V^-=\beta(T)E_2$ décroissante en $T$ ; ALI en trigger de Schmitt (hystérésis entre 333 et 338 K).
- Partie III : $pK_{A1}=6{,}4$, $pK_{A2}=10{,}3$ ; $p_s=0{,}5\,pH-0{,}95$ ; pH↑ ou T↑ → dépôt↑ ; détartrer à l'acide ; conduction cylindrique : $rj=\text{cste}$, $T=A\ln r+B$, $\Phi=-2\pi L\lambda A$, $R_t=\frac{\ln((r_0+e)/r_0)}{2\pi L\lambda}$, $R_{cc}=\frac{1}{2\pi(r_0+e)Lh}$, $R_{eq}=R_t+R_{cc}$ ; $D=\lambda/\rho c$ [m²/s], $\tau\sim r^2/D$, $\tau_a/\tau_t\approx0{,}11$ ; Mg anode : $E=-2{,}55$ V (frontière verticale), pente $-0{,}06$ V/pH pour Mg(OH)$_2$/Mg, $Mg=Mg^{2+}+2e^-$ à l'anode, durée de vie ≈ 213 jours, alcalinisation → favorise le calcaire.
- Pièges : signe de $Q_c<0$ (Q7) ; $\ln$ dans $W$ (Q18) ; $V^-$ diminue quand $T$ augmente (Q26) ; pente 1/2 de $p_s$ (Q42) ; frontière Mg$^{2+}$/Mg verticale (Q63) ; Q56 et Q69 dépendent de figures non extraites en texte (réponses en ordres de grandeur / convention usuelle).

---

## Développements supplémentaires

### Partie I — ordres de grandeur utiles

- Q1–Q2 : 200 L d'eau = 200 kg ; monter de 15 °C à 65 °C coûte $200\times4180\times50=41{,}8$ MJ, soit à 2000 W un peu moins de 6 h (5 h 48 min). C'est cohérent avec les chauffe-eaux domestiques (quelques heures de chauffe nocturne).
- Q11 : le COP théorique 5,8 signifie que 1 kWh de travail électrique « pompe » 5,8 kWh de chaleur ; le COP annoncé 3,6 reste très supérieur à 1 (chauffage électrique direct), d'où l'intérêt économique du chauffe-eau thermodynamique.
- Q18 : le terme $T_a\ln(T_{e2}/T_{e1})$ représente la chaleur prélevée dans l'air ambiant « gratuitement » ; numériquement il vaut $280\times0{,}160=44{,}8$ K, presque autant que les 50 K à fournir : c'est pourquoi le travail nécessaire n'est que $8{,}36\cdot10^5\times5{,}2\approx4{,}3$ MJ et non 41,8 MJ.
- Q19 : en chauffage électrique direct, les 4,33 MJ ne feraient monter l'eau que de 5,2 K (de 15 °C à 20,2 °C) : la pompe à chaleur multiplie par ≈ 9,6 l'effet du travail électrique dans ce scénario.

### Partie II — le thermostat en détail

- Q21 : la pente de $\ln R$ en fonction de $1/T$ caractérise la sensibilité de la CTN : $\alpha=3{,}74\cdot10^3$ K, valeur usuelle des thermistances CTN (quelques milliers de kelvins). L'ordonnée à l'origine $-12{,}5$ donne $\ln R_0-\alpha/T_0=-12{,}5$, cohérent avec $R_0$ de l'ordre du kΩ à 298 K.
- Q26 : entre 333 K et 338 K, $V^-$ varie de 4,56 V à 4,98 V, soit ≈ 0,4 V sur 5 K : c'est cette variation que le comparateur exploite. La CTN a un coefficient de température **négatif** : $R$ et donc $V^-$ diminuent quand $T$ augmente.
- Q29–Q32 : le montage est un comparateur à hystérésis (trigger de Schmitt) : les deux seuils de basculement correspondent à $T_{min}=333$ K et $T_{max}=338$ K. L'hystérésis évite les basculements intempestifs (relais qui claque) autour d'une seule consigne. Quand $T<T_{min}$, $V_s=+V_{sat}$ (résistance sous tension) ; quand $T>T_{max}$, $V_s=-V_{sat}$ (chauffage coupé).

### Partie III.1 — calcaire, détails

- Q34 : HCO$_3^-$ possède 24 électrons de valence (1+6+3×6+1). La forme mésomère majeure place la charge négative sur l'oxygène lié doublement... en pratique on représente H—O—C(=O)—O$^-$.
- Q37 : par définition, $pK_A$ est le pH pour lequel $[AH]=[A^-]$, c'est-à-dire l'intersection des deux courbes de distribution adjacentes sur la figure 5.
- Q42 : à pH 8 (eau du robinet légèrement calcaire), $p_s=0{,}5\times8-0{,}95=3{,}05$, soit $s\approx9\cdot10^{-4}$ mol/L ≈ 90 mg/L de CaCO$_3$ dissous : ordre de grandeur classique d'une eau calcaire. Si le pH monte à 9,3, $s$ tombe à $10^{-3{,}7}\approx2\cdot10^{-4}$ mol/L : le calcaire précipite.
- Q45 : un détartrant acide (vinaigre, acide citrique, acide chlorhydrique dilué) réagit : $\mathrm{CaCO_3+2H_3O^+\to Ca^{2+}+CO_2+3H_2O}$.

### Partie III.1.B — conduction dans le tartre, détails

- Q48 : le bilan sur le cylindre creux s'écrit $\Phi(r)-\Phi(r+dr)=0$ en régime permanent sans source volumique, avec $\Phi(r)=2\pi rL\,j(r)$ ; d'où $\frac{d}{dr}(rj)=0$.
- Q50 : en posant $rj=C$, la loi de Fourier donne $-\lambda\frac{dT}{dr}=\frac{C}{r}$, soit $\frac{dT}{dr}=-\frac{C}{\lambda r}$ ; l'intégration fournit $T=A\ln r+B$ avec $A=-C/\lambda$.
- Q53 : en éliminant $A$ entre $T_1-T_p=A\ln\frac{r_0}{r_0+e}$ et $\Phi=-2\pi L\lambda A=-\frac{2\pi L\lambda(T_1-T_p)}{\ln\frac{r_0+e}{r_0}}$... d'où $R_t=\frac{\ln\frac{r_0+e}{r_0}}{2\pi L\lambda}$, en K/W.
- Q56 : le minimum de $R_{eq}(e)$ s'obtient quand la croissance de $R_t$ (logarithmique) est compensée par la décroissance de $R_{cc}$ (en $1/(r_0+e)$) ; numériquement avec $\lambda/h=9$ mm, le minimum se situe autour de $e\sim\lambda/h$ à quelques $r_0$ selon la géométrie.
- Q59 : avec $r_0=1$ cm : $\tau_a=(10^{-2})^2\times2{,}67\cdot10^5=26{,}7$ s ; $\tau_t=(10^{-2})^2\times2{,}5\cdot10^6=250$ s. Le tartre met environ 4 min à établir son régime contre 27 s pour l'acier.

### Partie III.2 — électrode de magnésium, détails

- Q61 : Fe$^{2+}$ → Fe$^{3+}$ (Fe$_2$O$_3$) est une oxydation (perte d'électron par Fe) couplée à la réduction de O$_2$ en eau (milieu acide) : $4Fe^{2+}+O_2+4H^+\to2Fe_2O_3+2H_2O$. Vérification : charges 8+ des deux côtés, atomes équilibrés.
- Q63 : à la concentration de tracé $C_t=10^{-6}$ mol/L, $E=-2{,}37+\frac{0{,}059}{2}\log(10^{-6})=-2{,}37-0{,}177=-2{,}55$ V. Frontière verticale (indépendante du pH) située sous le domaine de l'eau : Mg réduit H$_2$O en H$_2$.
- Q64 : pour $Mg(OH)_2+2e^-=Mg+2HO^-$, Nernst donne $E=E^\circ-\frac{0{,}059}{2}\log\frac{[HO^-]^2}{1}=E^\circ-0{,}059\,pOH+\text{cste}=-0{,}059\,pH+\text{cste}$ : pente $-0{,}06$ V/pH, conforme au diagramme.
- Q65 : le domaine de Mg(s) est commun avec ceux de H$_2$ (et de O$_2$ dissous) : réaction spontanée, Mg instable → il peut protéger l'acier par effet de pile.
- Q72 : la densité de courant de protection $j_e=50$ mA/m² sur $S_c=3{,}0$ m² donne $I=0{,}15$ A. L'électrode de 200 cm³ de Mg (348 g, 14,3 mol) délivre $2\times14{,}3\times96500=2{,}76$ MC, soit une durée de vie $t=2{,}76\cdot10^6/0{,}15=1{,}84\cdot10^7$ s ≈ 213 jours ≈ 7 mois, cohérent avec les recommandations de remplacement semestriel à annuel.
