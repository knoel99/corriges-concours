# CCINP TSI — Physique-Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Quatre parties autour de la voile de plaisance, 74 questions. **Partie I — Mise à l'eau** : statique et dynamique du crochet (tension du câble $T=(m+m_c)g\approx39$ kN), théorème de l'énergie cinétique en phase de levage accéléré, accélération maximale ($a_{max}\approx4{,}2$ m/s²), puissance et couple du treuil ($P_u=112$ kW, $C=14$ kN·m < 23 kN·m), chute libre ($v=\sqrt{2gH}\approx14$ m/s) et puissance de freinage ($\approx20$ kW). **Partie II — Sécurité à bord** : gilet de sauvetage à cartouche de CO$_2$ (Lewis, $n=0{,}75$ mol, état liquide à 1245 bar, détente de Joule-Thomson, flottabilité 150 N → 15 L), lampe à secouer (induction, supercondensateur 10 F, décharge $\tau=RC$, modèle de la DEL $u_d=U_{seuil}+r_d i$, durée d'éclairage ≈ 20 s sans régulateur). **Partie III — Production d'électricité** : panneau photovoltaïque (250 W reçus à 500 W/m², 50 W électriques), pile à combustible au méthanol (réaction de synthèse exothermique $-91$ kJ/mol, combustion $-727$ kJ/mol, rendement ≈ 22 %). **Partie IV — Instruments** : onde VHF du canal 16 ($f=156{,}8$ MHz, $\lambda\approx1{,}9$ m, onde plane polarisée, réflexion sur métal parfait → onde stationnaire), perturbation du compas par un fil parcouru par un courant ($B=\mu_0 I/2\pi d$). Durée : 4 h.

---

# Partie I — Mise à l'eau

## I.1 — Tension du câble

### Q1

Schéma des forces sur le crochet : son poids $m_c\vec g$, les deux tensions des élingues $\vec T_1$ et $\vec T_2$ inclinées symétriquement, et la tension du câble $\vec T$ vers le haut. À l'équilibre, par symétrie $T_1=T_2$ et la résultante verticale des élingues vaut $m\vec g$ (bateau). Bilan vertical : $T=(m+m_c)g$ avec $m=3{,}5\cdot10^3$ kg et $m_c=5{,}0\cdot10^2$ kg, soit $T=4{,}0\cdot10^3\times9{,}81\approx3{,}9\cdot10^4$ N $=39$ kN.

### Q2

a) Mouvement uniformément accéléré depuis le repos : $v(t)=at$.
b) $h(t)=\frac12at^2$.
c) En éliminant $a$ : $v=\frac{2h}{t}$.
d) $v_f=a\,t_1=\frac{2H}{t_1}=\frac{20}{60}=0{,}33$ m/s.
e) TEC entre le départ et la fin du levage : $\frac12mv_f^2=(T'-mg)H$, d'où $T'=m\left(g+\frac{v_f^2}{2H}\right)$.
f) $T'=4{,}0\cdot10^3\times\left(9{,}81+\frac{0{,}111}{20}\right)\approx3{,}93\cdot10^4$ N : $T'\approx T$ à 0,1 % près, car l'accélération $a=2H/t_1^2\approx5{,}6\cdot10^{-3}$ m/s² est négligeable devant $g$.

### Q3

a) En phase accélérée : $T_{max}=(m+m_c)(g+a_{max})$ environ, soit $a_{max}=\frac{T_{max}}{m_{tot}}-g$.
b) $a_{max}=\frac{56\cdot10^3}{4{,}0\cdot10^3}-9{,}81=14-9{,}81\approx4{,}2$ m/s².
c) $v_{th,max}=\sqrt{2a_{max}H}=\sqrt{2\times4{,}19\times10}\approx9{,}2$ m/s.
d) $v_{th,max}\approx9{,}2$ m/s $\gg v_f=0{,}33$ m/s : la grue peut largement dépasser la vitesse de la phase de levage étudiée.

## I.2 — Puissance et couple du treuil

### Q4

$P_u=T\,v_{max}$ avec $v_{max}=1{,}2\cdot10^2$ m/min $=2{,}0$ m/s : $P_u=56\cdot10^3\times2{,}0=1{,}12\cdot10^5$ W $=112$ kW.

### Q5

$C=\frac{P_u}{\omega}$ avec $\omega=\frac{v_{max}}{D/2}=\frac{2{,}0}{0{,}25}=8$ rad/s, donc $C=\frac{112\cdot10^3}{8}=1{,}4\cdot10^4$ N·m $=14$ kN·m (soit aussi $C=T\frac D2=56\cdot10^3\times0{,}25$). Le couple dynamique disponible est 23 kN·m : OK.

### Q6

Couple de maintien : $C_m=mg\frac D2=3{,}9\cdot10^4\times0{,}25\approx9{,}8\cdot10^3$ N·m $=9{,}8$ kN·m.

### Q7

$T=39$ kN $<T_{max}=56$ kN, $C=14$ kN·m $<23$ kN·m et $C_m=9{,}8$ kN·m $<23$ kN·m : le treuil peut lever le bateau.

## I.3 — Mise à l'eau

### Q8

Chute libre depuis $H=10$ m : théorème de l'énergie mécanique, $\frac12mv^2=mgH$, donc $v=\sqrt{2gH}=\sqrt{2\times9{,}81\times10}\approx14$ m/s.

### Q9

Vitesse constante $v=0{,}5$ m/s : le treuil doit exercer une force égale au poids, la puissance de freinage (résistante) vaut $P_f=mgv=3{,}9\cdot10^4\times0{,}5\approx2{,}0\cdot10^4$ W $=20$ kW.

---

# Partie II — Sécurité à bord

## II.1 — Gilet de sauvetage

### Q10

Carbone ($Z=6$) : $1s^2\,2s^2\,2p^2$. Oxygène ($Z=8$) : $1s^2\,2s^2\,2p^4$.

### Q11

16 électrons de valence. Formule de Lewis : $\mathrm{O=C=O}$ avec deux doubles liaisons C=O et deux doublets non liants sur chaque oxygène (octet respecté partout).

### Q12

VSEPR : deux sites doublement liés, aucune paire libre sur C → géométrie **linéaire**, angle 180°.

### Q13

$M(\mathrm{CO_2})=44$ g/mol ; $n=\frac{33}{44}=0{,}75$ mol.

### Q14

(1) domaine **liquide**, (2) domaine **vapeur**, (3) transformation de **vaporisation** (passage liquide → vapeur le long de la courbe), (4) transformation de **liquéfaction** (sens inverse), (5) **point critique** (31,1 °C ; 73,76 bar).

### Q15

Gaz parfait : $P=\frac{nRT}{V}=\frac{0{,}75\times8{,}3\times300}{15\cdot10^{-6}}\approx1{,}2\cdot10^8$ Pa $=1245$ bar. Cette pression dépasse largement la pression critique (73,76 bar) : à 300 K (27 °C < 31,1 °C), le CO$_2$ ne peut pas être gazeux dans la cartouche, il est **liquide** (sous pression).

### Q16

Volume massique : $v=\frac{V}{m}=\frac{15\cdot10^{-6}}{33\cdot10^{-3}}=4{,}5\cdot10^{-4}$ m³/kg. À 27 °C (tableau 1, entre 25 et 30 °C) : $v'\approx1{,}4\cdot10^{-3}$ m³/kg (liquide saturant) et $v''\approx3{,}6\cdot10^{-3}$ m³/kg (vapeur saturante). Comme $v<v'$, le fluide est à l'état **liquide** (liquide comprimé).

### Q17

Lors de la percution, le CO$_2$ liquide se détend brutalement : détente de **Joule-Thomson** (détente adiabatique d'un fluide réel) → la cartouche se refroidit. Grandeur : l'**enthalpie massique de vaporisation** $L_v=h''-h'$ ; à 25 °C, $L_v=198{,}2-78{,}7=119{,}5$ kJ/kg $\approx120$ kJ/kg.

### Q18

$\vec\Pi=-\rho_{fluide}\,V_{immergé}\,\vec g$ (ou $\vec\Pi=\rho_{fluide}V_{immergé}\vec g$ vers le haut) : $\rho_{fluide}$ masse volumique du fluide déplacé, $V_{immergé}$ volume de la partie immergée, $\vec g$ champ de pesanteur.

### Q19

Flottabilité = norme de la poussée d'Archimède pour le gilet entièrement immergé : $F_a=\rho_{eau}Vg$ donc $V=\frac{F_a}{\rho_{eau}g}=\frac{150}{1{,}0\cdot10^3\times9{,}81}=1{,}53\cdot10^{-2}$ m³ $\approx15$ L.

### Q20

Après ouverture, le CO$_2$ occupe le volume du gilet $V=15$ L $=15\cdot10^{-3}$ m³ à $T=300$ K : $P=\frac{nRT}{V}=\frac{0{,}75\times8{,}3\times300}{15\cdot10^{-3}}=1{,}245\cdot10^5$ Pa $=1{,}245$ bar $>P_{atm}=1{,}0$ bar. Le gonflage est correct.

### Q21

Diagramme $(p,V)$ : l'isotherme est une hyperbole $pV=nRT=\text{const}$ ; la détente adiabatique suit $pV^\gamma=\text{const}$ (courbe plus raide, $\gamma>1$) jusqu'au volume final 15 L, suivie d'une évolution **isochore** (segment vertical à $V=15$ L) pendant laquelle la pression remonte (réchauffement).

### Q22

Déclenchement à 10 cm d'immersion : $\Delta p=\rho_{eau}\,g\,h=1{,}0\cdot10^3\times9{,}81\times0{,}10\approx9{,}8\cdot10^2$ Pa $\approx1{,}0\cdot10^3$ Pa $\approx0{,}01$ bar.

## II.2 — Lampe de secours rechargeable

### Q23

La bobine associée à un **aimant** qui coulisse à l'intérieur : lors du secouement, le flux magnétique à travers la bobine varie → force électromotrice induite. Principe : **induction électromagnétique**, loi de **Faraday** : $e=-\frac{d\Phi}{dt}$.

### Q24

Secouer vigoureusement augmente la vitesse relative aimant/bobine, donc $\frac{d\Phi}{dt}$ et la f.e.m. induite : l'énergie stockée par seconde est plus grande, la recharge est plus rapide et plus efficace.

### Q25

Maille : $u_C=Ri$ avec $i=-C\frac{du_C}{dt}$ (décharge) : $\frac{du_C}{dt}+\frac{u_C}{RC}=0$. Constante de temps $\tau=RC$.

### Q26

$u_C(t)=U_0\,e^{-t/\tau}$ avec $U_0=3{,}3$ V.

### Q27

$5\tau=20$ min $=1200$ s → $\tau=240$ s → $R=\frac{\tau}{C}=\frac{240}{10}=24$ Ω.

### Q28

Condensateur plan : $C=\frac{\varepsilon_0\varepsilon_r S}{e}$. Pour augmenter $C$ : augmenter la surface $S$ des armatures, diminuer l'épaisseur $e$ du diélectrique, augmenter la permittivité relative $\varepsilon_r$.

### Q29

$R_s$ la **plus petite possible** : c'est une résistance série qui dissipe de l'énergie (pertes Joule) et provoque une chute de tension lors des appels de courant.

### Q30

$R_f$ la **plus grande possible** : c'est une résistance de fuite en parallèle qui provoque l'autodécharge du condensateur au repos.

### Q31

Modèle de la DEL passante : générateur de tension seuil $U_{seuil}$ en série avec une résistance dynamique $r_d$ : $u_d=U_{seuil}+r_d\,i$. D'après le tableau 2 (à $i=200$ mA, $u_d\approx2{,}5$ V) : $U_{seuil}\approx2{,}3$ V et $r_d\approx1$ Ω (ordre de grandeur).

### Q32

Maille : $u_C=u_d=U_{seuil}+r_d i$ avec $i=-C\frac{du_C}{dt}$, d'où $\frac{du_C}{dt}+\frac{u_C}{r_dC}=\frac{U_{seuil}}{r_dC}$, soit $\frac{du_C}{dt}+\frac{u_C}{\tau'}=\frac{U_{seuil}}{\tau'}$ avec $\tau'=r_dC$.

### Q33

Solution avec $u_C(0)=U_0$ : $u_C(t)=U_{seuil}+(U_0-U_{seuil})\,e^{-t/\tau'}$.

### Q34

Graphe : décroissance exponentielle de $U_0=3{,}3$ V vers l'asymptote horizontale $u_C=U_{seuil}\approx2{,}3$ V ; tangente à l'origine de pente $-\frac{U_0-U_{seuil}}{\tau'}$.

### Q35

$i(t)=-C\frac{du_C}{dt}=\frac{U_0-U_{seuil}}{r_d}\,e^{-t/\tau'}$.

### Q36

$i(t)$ décroît exponentiellement de $I_0=\frac{U_0-U_{seuil}}{r_d}\approx\frac{1{,}0}{1}=1$ A vers 0, avec la constante de temps $\tau'=r_dC\approx10$ s.

### Q37

$I_0\approx1$ A $>i_M=250$ mA : la DEL risque d'être détruite. Solution : ajouter une résistance série $R$ telle que $\frac{U_0-U_{seuil}}{R+r_d}\le250$ mA, soit $R+r_d\ge\frac{1{,}0}{0{,}25}=4$ Ω, donc $R\ge3$ Ω (prendre par exemple $R=3{,}3$ Ω).

### Q38

La DEL cesse d'éclairer quand $u_C=U_{fin}=U_{seuil}+0{,}1$ V $=2{,}4$ V : $t=\tau'\ln\frac{U_0-U_{seuil}}{U_{fin}-U_{seuil}}=\tau'\ln\frac{1{,}0}{0{,}1}=\tau'\ln10\approx2{,}3\times10\approx23$ s. Durée d'éclairage ≈ 20 s, très inférieure aux 20 min annoncées sans régulation.

### Q39

Énergie restante : $\frac{E_{fin}}{E_0}=\frac{\frac12CU_{fin}^2}{\frac12CU_0^2}=\left(\frac{U_{fin}}{U_0}\right)^2=\left(\frac{2{,}4}{3{,}3}\right)^2\approx0{,}53$, soit environ **50 %** de l'énergie initiale (cohérent avec l'énoncé).

### Q40

Le régulateur à découpage U1V11A élève et stabilise une tension d'entrée très faible (dès 0,5 V) à une tension réglable entre 2 V et 5,25 V : il permet d'alimenter la DEL à tension constante même lorsque $u_C$ a beaucoup baissé, donc d'exploiter la quasi-totalité de l'énergie stockée dans le condensateur → durée d'éclairage très supérieure.

---

# Partie III — Production d'électricité à bord

## III.1 — Panneaux photovoltaïques

### Q41

Surface du panneau : $S=1{,}0\times0{,}5=0{,}50$ m². Puissance reçue à 500 W/m² : $P_{reçue}=500\times0{,}50=250$ W.

### Q42

Rendement 20 % : $P_{élec}=0{,}20\times250=50$ W (cohérent avec les 100 W annoncés à 1000 W/m²).

### Q43

Méthode : relever dans le tableau 4 les trois plus gros consommateurs, sommer leurs courants $I_{tot}=\sum I_i$ (fonctionnement simultané), la puissance nécessaire vaut $P=12\times I_{tot}$ ; nombre de panneaux $N=\lceil P/50\rceil$ à 500 W/m² (ou $P/100$ à 1000 W/m²), branchés **en parallèle** pour conserver la tension de 12 V. *Le tableau 4 étant une image non extraite en texte, les valeurs numériques ne sont pas exploitables ici.*

## III.2 — Pile à combustible au méthanol

### Q44

$\Delta_rH^\circ=\Delta_fH^\circ(\mathrm{CH_3OH(g)})-\Delta_fH^\circ(\mathrm{CO(g)})-2\Delta_fH^\circ(\mathrm{H_2(g)})=-201-(-110)-0=-91$ kJ/mol.

### Q45

Signe négatif : la réaction est **exothermique**.

### Q46

Le catalyseur (Cu/ZnO/Al$_2$O$_3$) abaisse l'énergie d'activation : il **accélère** la réaction (cinétique) sans modifier la thermodynamique ni la position de l'équilibre.

### Q47

$\Delta n_{gaz}=1-3=-2<0$ : augmenter la pression déplace l'équilibre dans le sens direct (diminution du nombre de moles de gaz). Réaction exothermique : augmenter la température déplace l'équilibre dans le sens **inverse** (endothermique).

### Q48

$2\,\mathrm{CH_3OH(l)}+3\,\mathrm{O_2(g)}=2\,\mathrm{CO_2(g)}+4\,\mathrm{H_2O(l)}$.

### Q49

5,0 L de méthanol, $d=0{,}80$ : $m=4{,}0$ kg $=4000$ g, $n=\frac{4000}{32}=125$ mol. D'après (2), 2 mol de méthanol donnent 4 mol d'eau : $n_{eau}=2\times125=250$ mol, soit $m_{eau}=250\times18=4500$ g, d'où $V_{eau}=\frac{4500}{1000}=4{,}5$ L.

### Q50

$\Delta_rH^\circ(2)=2(-393)+4(-286)-2(-238)-0=-1454$ kJ pour 2 mol de méthanol, soit $-727$ kJ/mol. Pour 125 mol : $Q=125\times727\approx9{,}1\cdot10^4$ kJ $\approx91$ MJ $\approx25$ kWh.

### Q51

Couples mis en jeu : $\mathrm{CO_2/CH_3OH}$ (anode) et $\mathrm{O_2/H_2O}$ (cathode).

### Q52

Anode (oxydation) : $\mathrm{CH_3OH(l)+H_2O(l)=CO_2(g)+6H^+ + 6e^-}$.
Cathode (réduction) : $\mathrm{O_2(g)+4H^+ + 4e^- = 2H_2O(l)}$ (à multiplier par 3/2 pour égaliser les 6 électrons... soit ×2 et ×3 pour 12 électrons).

### Q53

$2\times$(anode) $+3\times$(cathode) : $2\,\mathrm{CH_3OH}+3\,\mathrm{O_2}=2\,\mathrm{CO_2}+4\,\mathrm{H_2O}$, identique à l'équation de combustion (2).

### Q54

Trois conseils : porter des gants et des lunettes (toxique par contact cutané et inhalation) ; tenir à l'écart de toute flamme ou étincelle (inflammable) ; travailler dans un local aéré (vapeurs toxiques).

### Q55

Dans un espace confiné (bateau) : assurer une **aération permanente** car la pile consomme O$_2$ et produit CO$_2$ (risque d'anoxie), et ne jamais recharger la cartouche dans un espace clos.

### Q56

Énergie électrique restituée par la cartouche M5 : $E_{élec}=460\times12=5520$ Wh $=5{,}5$ kWh. Énergie de combustion de 5 L de méthanol (Q50) : $\approx25$ kWh. Rendement : $\eta=\frac{5{,}5}{25}\approx0{,}22$, soit environ **22 %**.

---

# Partie IV — Instruments de bord

## IV.1 — Communication (canal 16 de la VHF)

### Q57

Canal 16 : $f=156{,}8$ MHz. $\lambda=\frac{c}{f}=\frac{3{,}0\cdot10^8}{156{,}8\cdot10^6}\approx1{,}9$ m (ordre de grandeur : 2 m).

### Q58

Onde **plane**, **progressive**, **monochromatique** (sinusoïdale), **transversale**, à polarisation **rectiligne** (champ $\vec E$ selon $\vec u_y$).

### Q59

Phase $\omega t-kx$ : propagation selon $+\vec u_x$.

### Q60

Maxwell dans le vide sans charges ni courants : $\mathrm{div}\,\vec E=0$, $\mathrm{div}\,\vec B=0$, $\mathrm{rot}\,\vec E=-\frac{\partial\vec B}{\partial t}$, $\mathrm{rot}\,\vec B=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}$.

### Q61

En combinant rotationnel de Faraday et rotationnel d'Ampère-Maxwell : $\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\vec 0$ (équation de d'Alembert).

### Q62

En injectant l'onde : $c^2=\frac{1}{\mu_0\varepsilon_0}$.

### Q63

$\vec k=\frac{\omega}{c}\vec u_x=\frac{2\pi}{\lambda}\vec u_x$.

### Q64

Maxwell-Faraday : $\vec k\wedge\vec E=\omega\vec B$, donc $\vec B=\frac{\vec k\wedge\vec E}{\omega}=\frac{E_0}{c}\cos(\omega t-kx)\vec u_z$ (car $\vec u_x\wedge\vec u_y=\vec u_z$).

### Q65

$\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}=\frac{E_0^2}{\mu_0 c}\cos^2(\omega t-kx)\vec u_x$ : densité de flux d'énergie (W/m²) transportée selon la direction de propagation.

### Q66

$\langle\vec\Pi\rangle=\frac{E_0^2}{2\mu_0 c}\vec u_x=\frac{c\,\varepsilon_0E_0^2}{2}\vec u_x$ (valeur moyenne de $\cos^2$ = 1/2).

### Q67

Réflexion totale en $x=0$ sur un métal parfait, en opposition de phase : $\vec E_r=-E_0\cos(\omega t+kx)\vec u_y$.

### Q68

$\vec E_{tot}=E_0[\cos(\omega t-kx)-\cos(\omega t+kx)]\vec u_y=2E_0\sin(kx)\sin(\omega t)\vec u_y$.

### Q69

C'est une **onde stationnaire**. Nœuds de champ électrique en $kx=n\pi$, soit $x=n\frac{\lambda}{2}$ (n entier) ; ventres en $x=(2n+1)\frac{\lambda}{4}$. Aux nœuds ($x=n\lambda/2$, en particulier $x=0$ sur le métal), le champ est nul : la communication est perturbée.

## IV.2 — Perturbation du compas

### Q70

Il s'agit de **perturbations magnétiques** : le courant dans le câble crée un champ magnétique qui s'ajoute au champ terrestre et dévie l'aiguille aimantée du compas.

### Q71

Invariance par translation selon le fil et par rotation autour de son axe (symétrie cylindrique) : $\vec B$ est selon $\vec u_\theta$ (tangent aux cercles centrés sur le fil) et ne dépend que de la distance $d$ au fil : $\vec B=B(d)\vec u_\theta$.

### Q72

Lignes de champ : cercles concentriques centrés sur le fil, orientés selon la règle de la main droite (pouce dans le sens de $I$).

### Q73

Théorème d'Ampère sur un cercle de rayon $d$ : $B\times2\pi d=\mu_0I$, donc $B=\frac{\mu_0I}{2\pi d}$.

### Q74

Éloigner le compas du câble ; torsader les câbles d'alimentation (les champs créés par les deux fils s'annulent) ; utiliser un compas compensé ou électronique (GPS).

---

## Bilan

- Partie I : statique ($T=(m+m_c)g\approx39$ kN), TEC ($T'=m(g+v_f^2/2H)$), $a_{max}=T_{max}/m_{tot}-g\approx4{,}2$ m/s², $v=\sqrt{2aH}$, treuil ($P_u=Tv_{max}=112$ kW, $C=TD/2=14$ kN·m), chute libre $v=\sqrt{2gH}\approx14$ m/s, freinage $P=mgv\approx20$ kW.
- Partie II : Lewis/VSEPR de CO$_2$ (linéaire), $n=33/44=0{,}75$ mol, état liquide ($P\approx1245$ bar si gaz, $v<v'$), détente de Joule-Thomson ($L_v\approx120$ kJ/kg à 25 °C), flottabilité $V=F_a/\rho g\approx15$ L, $\Delta p=\rho g h\approx10^3$ Pa ; lampe : Faraday $e=-d\Phi/dt$, $\tau=RC$, $R=24$ Ω, $C=\varepsilon S/e$, modèle DEL $u_d=U_{seuil}+r_di$ avec $\tau'=r_dC$, $i(t)=I_0e^{-t/\tau'}$, protection $R\ge3$ Ω, durée ≈ 23 s, énergie restante $\approx(U_{fin}/U_0)^2\approx50$ %.
- Partie III : PV ($P_{reçue}=250$ W, $P_{élec}=50$ W à 20 %), méthanol : $\Delta_rH^\circ(1)=-91$ kJ/mol, combustion $-727$ kJ/mol, 5 L → 4,5 L d'eau et ≈ 91 MJ, pile DMFC (mêmes couples que la combustion), rendement ≈ 22 %.
- Partie IV : VHF canal 16, $\lambda=c/f\approx1{,}9$ m, onde plane polarisée rectiligne, d'Alembert, $c^2=1/\mu_0\varepsilon_0$, $\vec B=(\vec k\wedge\vec E)/\omega$, $\vec\Pi=\vec E\wedge\vec B/\mu_0$, réflexion en opposition de phase → onde stationnaire $E_{tot}=2E_0\sin(kx)\sin(\omega t)$ (nœuds en $x=n\lambda/2$) ; compas : $B=\mu_0I/2\pi d$, lignes de champ circulaires.
- Pièges : le crochet fait partie de la charge (Q1) ; $v=2h/t$ et non $h/t$ (Q2c) ; volume de la cartouche en m³ ($15\cdot10^{-6}$ m³, pas 15 mL en L) pour Q15 ; le tableau 4 (consommations) est une image non extraite, Q43 traitée en méthode ; aux nœuds de l'onde stationnaire le champ est nul (Q69).
