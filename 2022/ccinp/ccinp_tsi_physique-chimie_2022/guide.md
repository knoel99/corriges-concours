# CCINP TSI — Physique-Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Quatre parties indépendantes autour de la voile de plaisance, 74 questions. **Partie I — Mise à l'eau** : équilibre du crochet et des élingues, théorème de l'énergie cinétique en phase de levage accéléré, accélération maximale limitée par la tension du câble, puissance et couple du treuil, chute libre et puissance de freinage à la mise à l'eau. **Partie II — Sécurité à bord** : cartouche de CO$_2$ du gilet de sauvetage (structure de Lewis, état physique sous pression, détente de Joule-Thomson, poussée d'Archimède) et lampe à secouer (induction, décharge d'un supercondensateur dans une résistance puis dans une DEL, modèle à seuil). **Partie III — Production d'électricité à bord** : panneaux photovoltaïques (puissance reçue, rendement) et pile à combustible au méthanol (thermochimie, combustion, rendement). **Partie IV — Instruments de bord** : onde radio VHF du canal 16 (équations de Maxwell, onde plane, réflexion sur métal parfait et onde stationnaire) et perturbation du compas par un câble parcouru par un courant (théorème d'Ampère). Questions les plus accessibles : Q1, Q4–Q9, Q10–Q13, Q18–Q20, Q25–Q27, Q44–Q45, Q48–Q50, Q57–Q59, Q73. Durée : 4 h sur l'ensemble.

---

# Partie I — Mise à l'eau

## I.1 — Tension du câble

### Q1

> [!INDICATION]
> Le crochet est soumis à son poids, à la tension du câble et aux deux tensions d'élingues. Par symétrie, la résultante des élingues équilibre le poids du bateau.

#### Solution

Bilan sur l'ensemble {crochet + bateau} : $T=(m+m_c)g=4{,}0\cdot10^3\times9{,}81\approx3{,}92\cdot10^4$ N $\approx39$ kN. ($m=3{,}5\cdot10^3$ kg, $m_c=5{,}0\cdot10^2$ kg.)

### Q2

> [!INDICATION]
> Mouvement uniformément accéléré : $v=at$, $h=\frac12at^2$ ; TEC : $\frac12mv_f^2=\sum W(\vec F)$.

#### Solution

a) $v(t)=at$. b) $h(t)=\frac12at^2$. c) $v=\frac{2h}{t}$. d) $a=\frac{2H}{t_1^2}=\frac{20}{3600}=5{,}6\cdot10^{-3}$ m/s², $v_f=at_1=\frac{2H}{t_1}=0{,}33$ m/s. e) $T'=m\left(g+\frac{v_f^2}{2H}\right)$. f) $T'\approx3{,}93\cdot10^4$ N, quasi égale à $T$ car $a\ll g$.

### Q3

> [!INDICATION]
> PFD sur la charge en phase accélérée : $T_{max}=m_{tot}(g+a_{max})$ ; puis $v^2=2aH$.

#### Solution

a) $a_{max}=\frac{T_{max}}{m_{tot}}-g$. b) $a_{max}=\frac{56\cdot10^3}{4{,}0\cdot10^3}-9{,}81\approx4{,}2$ m/s². c) $v_{th,max}=\sqrt{2a_{max}H}\approx9{,}2$ m/s. d) $v_{th,max}\gg v_f=0{,}33$ m/s.

## I.2 — Puissance et couple du treuil

### Q4

> [!INDICATION]
> $P_u=T\,v$ ; convertir $v_{max}$ en m/s.

#### Solution

$v_{max}=2{,}0$ m/s, $P_u=56\cdot10^3\times2{,}0=112$ kW.

### Q5

> [!INDICATION]
> $P=C\omega$ avec $\omega=\frac{v}{D/2}$ ; ou directement $C=T\frac D2$.

#### Solution

$C=14$ kN·m (couple dynamique disponible : 23 kN·m).

### Q6

> [!INDICATION]
> À vitesse nulle, le couple équilibre le moment de la tension du câble.

#### Solution

$C_m=mg\frac D2=3{,}9\cdot10^4\times0{,}25\approx9{,}8$ kN·m.

### Q7

> [!INDICATION]
> Comparer $T$, $C$ et $C_m$ aux valeurs maximales annoncées.

#### Solution

39 kN < 56 kN ; 14 kN·m et 9,8 kN·m < 23 kN·m : le treuil peut lever le bateau.

## I.3 — Mise à l'eau

### Q8

> [!INDICATION]
> Chute libre : théorème de l'énergie mécanique, seule force : le poids.

#### Solution

$v=\sqrt{2gH}=\sqrt{196{,}2}\approx14$ m/s.

### Q9

> [!INDICATION]
> Vitesse constante : la force du treuil équilibre le poids ; puissance résistante $P=mgv$.

#### Solution

$P_f=3{,}9\cdot10^4\times0{,}5\approx2{,}0\cdot10^4$ W $=20$ kW.

---

# Partie II — Sécurité à bord

## II.1 — Gilet de sauvetage

### Q10

> [!INDICATION]
> Remplissage des orbitales par ordre croissant d'énergie (règle de Klechkowski).

#### Solution

C ($Z=6$) : $1s^2\,2s^2\,2p^2$ ; O ($Z=8$) : $1s^2\,2s^2\,2p^4$.

### Q11

> [!INDICATION]
> 16 électrons de valence à répartir ; l'atome central est le carbone.

#### Solution

$\mathrm{O=C=O}$, deux doubles liaisons, deux doublets non liants par oxygène : octet partout.

### Q12

> [!INDICATION]
> Méthode VSEPR : compter les sites liants et les doublets non liants sur l'atome central.

#### Solution

Deux sites doublement liés, aucun doublet non liant sur C : géométrie **linéaire** (AX2), angle 180°.

### Q13

> [!INDICATION]
> $n=\frac mM$ avec $M(\mathrm{CO_2})=44$ g/mol.

#### Solution

$n=\frac{33}{44}=0{,}75$ mol.

### Q14

> [!INDICATION]
> Lire la figure 3 : domaines de part et d'autre de la courbe de vaporisation ; extrémité supérieure de la courbe.

#### Solution

(1) liquide, (2) vapeur, (3) vaporisation (L→V), (4) liquéfaction (V→L), (5) point critique (31,1 °C ; 73,76 bar).

### Q15

> [!INDICATION]
> Gaz parfait $PV=nRT$ ; attention aux unités : $V=15$ mL $=15\cdot10^{-6}$ m³. Comparer à la pression critique.

#### Solution

$P=\frac{0{,}75\times8{,}3\times300}{15\cdot10^{-6}}\approx1{,}245\cdot10^8$ Pa $=1245$ bar $\gg73{,}76$ bar : à 27 °C, le CO$_2$ est **liquide** (compressé), jamais gazeux dans la cartouche.

### Q16

> [!INDICATION]
> Volume massique $v=V/m$ ; comparer à $v'$ et $v''$ du tableau 1 à 25–30 °C.

#### Solution

$v=\frac{15\cdot10^{-6}}{33\cdot10^{-3}}=4{,}5\cdot10^{-4}$ m³/kg $<v'\approx1{,}4\cdot10^{-3}$ m³/kg : état **liquide**.

### Q17

> [!INDICATION]
> Détente rapide d'un fluide réel : nommer la détente ; la grandeur cherchée se lit dans le tableau 1.

#### Solution

Détente de **Joule-Thomson** (adiabatique) : refroidissement. Enthalpie massique de vaporisation à 25 °C : $L_v=h''-h'=198{,}2-78{,}7=119{,}5$ kJ/kg $\approx120$ kJ/kg.

### Q18

> [!INDICATION]
> Énoncé du principe d'Archimède.

#### Solution

$\vec\Pi=-\rho_{fluide}V_{immergé}\vec g$ : $\rho_{fluide}$ masse volumique du fluide déplacé, $V_{immergé}$ volume immergé, $\vec g$ champ de pesanteur ; la poussée est verticale ascendante.

### Q19

> [!INDICATION]
> $F_a=\rho_{eau}Vg$.

#### Solution

$V=\frac{150}{10^3\times9{,}81}=1{,}53\cdot10^{-2}$ m³ $\approx15$ L.

### Q20

> [!INDICATION]
> Gaz parfait dans le volume du gilet : $V=15$ L $=15\cdot10^{-3}$ m³ (attention, pas la cartouche).

#### Solution

$P=\frac{0{,}75\times8{,}3\times300}{15\cdot10^{-3}}=1{,}245\cdot10^5$ Pa $=1{,}245$ bar $>1{,}0$ bar : gonflage correct.

### Q21

> [!INDICATION]
> Isotherme : $pV=\text{const}$ ; adiabatique : $pV^\gamma=\text{const}$ avec $\gamma>1$ (plus raide) ; isochore : segment vertical.

#### Solution

Schéma $(p,V)$ : hyperbole de $V_{cartouche}$ à 15 L ; courbe adiabatique plus pentue atteignant 15 L à plus basse pression, puis remontée verticale (isochore) à 15 L.

### Q22

> [!INDICATION]
> Loi de la statique des fluides : $\Delta p=\rho g h$.

#### Solution

$\Delta p=10^3\times9{,}81\times0{,}10\approx9{,}8\cdot10^2$ Pa $\approx10^3$ Pa $\approx0{,}01$ bar.

## II.2 — Lampe de secours rechargeable

### Q23

> [!INDICATION]
> Qu'y a-t-il à l'intérieur de la lampe, à côté de la bobine ? Quel principe physique relie variation de flux et tension induite ?

#### Solution

Un **aimant** mobile ; principe de l'**induction électromagnétique**, loi de **Faraday** $e=-\frac{d\Phi}{dt}$.

### Q24

> [!INDICATION]
> $e=-\frac{d\Phi}{dt}$ : que faut-il augmenter pour augmenter $e$ ?

#### Solution

La vitesse de déplacement de l'aimant : secouer vigoureusement augmente $\frac{d\Phi}{dt}$, donc la f.e.m. et la puissance de recharge.

### Q25

> [!INDICATION]
> Loi des mailles avec $i=-C\frac{du_C}{dt}$ en décharge.

#### Solution

$\frac{du_C}{dt}+\frac{u_C}{RC}=0$, $\tau=RC$.

### Q26

> [!INDICATION]
> Équation du premier ordre, condition initiale $u_C(0)=U_0$.

#### Solution

$u_C(t)=U_0e^{-t/\tau}$.

### Q27

> [!INDICATION]
> $5\tau=1200$ s et $\tau=RC$.

#### Solution

$\tau=240$ s, $R=\frac{240}{10}=24$ Ω.

### Q28

> [!INDICATION]
> Formule du condensateur plan.

#### Solution

$C=\frac{\varepsilon_0\varepsilon_rS}{e}$ : augmenter $S$, diminuer $e$, augmenter $\varepsilon_r$.

### Q29

> [!INDICATION]
> $R_s$ est en série dans le circuit de charge/décharge.

#### Solution

$R_s$ la **plus petite possible** : pertes Joule et chute de tension interne.

### Q30

> [!INDICATION]
> $R_f$ est en parallèle sur le condensateur.

#### Solution

$R_f$ la **plus grande possible** : sinon autodécharge permanente.

### Q31

> [!INDICATION]
> Une diode passante se modélise par un seuil de tension + une résistance dynamique ; lire le tableau 2 à $i=200$ mA.

#### Solution

$u_d=U_{seuil}+r_d i$ avec $U_{seuil}\approx2{,}3$ V, $r_d\approx1$ Ω (à $i=200$ mA, $u_d\approx2{,}5$ V typ., 2,8 V max).

### Q32

> [!INDICATION]
> Maille $u_C=u_d=U_{seuil}+r_di$ avec $i=-C\frac{du_C}{dt}$.

#### Solution

$\frac{du_C}{dt}+\frac{u_C}{\tau'}=\frac{U_{seuil}}{\tau'}$ avec $\tau'=r_dC$.

### Q33

> [!INDICATION]
> Solution particulière + solution homogène, $u_C(0)=U_0$.

#### Solution

$u_C(t)=U_{seuil}+(U_0-U_{seuil})e^{-t/\tau'}$.

### Q34

> [!INDICATION]
> Allure exponentielle décroissante vers l'asymptote $U_{seuil}$.

#### Solution

Décroissance de 3,3 V vers 2,3 V ; tangente à l'origine de pente $-\frac{U_0-U_{seuil}}{\tau'}=-\frac{1}{10}$ V/s.

### Q35

> [!INDICATION]
> $i=-C\frac{du_C}{dt}$.

#### Solution

$i(t)=\frac{U_0-U_{seuil}}{r_d}e^{-t/\tau'}\approx1\cdot e^{-t/10}$ A.

### Q36

> [!INDICATION]
> Exponentielle décroissante vers 0.

#### Solution

$i(0)=I_0\approx1$ A, décroissance de constante de temps $\tau'\approx10$ s vers 0.

### Q37

> [!INDICATION]
> Comparer $I_0$ à $i_M=250$ mA (tableau 2) ; ajouter une résistance série $R$.

#### Solution

$I_0\approx1$ A $>250$ mA : danger. $R+r_d\ge\frac{U_0-U_{seuil}}{0{,}25}=4$ Ω → $R\ge3$ Ω (ex. 3,3 Ω).

### Q38

> [!INDICATION]
> Durée = instant où $u_C=U_{fin}=U_{seuil}+0{,}1$ V ; utiliser $\ln10=2{,}3$.

#### Solution

$t=\tau'\ln\frac{U_0-U_{seuil}}{U_{fin}-U_{seuil}}=\tau'\ln10\approx10\times2{,}3\approx23$ s.

### Q39

> [!INDICATION]
> $E=\frac12CU^2$ ; rapporter $E_{fin}$ à $E_0$.

#### Solution

$\frac{E_{fin}}{E_0}=\left(\frac{U_{fin}}{U_0}\right)^2=\left(\frac{2{,}4}{3{,}3}\right)^2\approx0{,}53\approx50\,\%$.

### Q40

> [!INDICATION]
> Le U1V11A accepte $V_{in}$ dès 0,5 V et sort 2–5,25 V stable.

#### Solution

Il maintient la DEL alimentée sous tension constante même quand $u_C$ chute, donc on exploite presque toute l'énergie du condensateur : autonomie fortement augmentée.

---

# Partie III — Production d'électricité à bord

## III.1 — Panneaux photovoltaïques

### Q41

> [!INDICATION]
> $P_{reçue}=E\times S$ avec $E=500$ W/m² et $S=1{,}0\times0{,}5$ m².

#### Solution

$S=0{,}50$ m², $P_{reçue}=500\times0{,}50=250$ W.

### Q42

> [!INDICATION]
> $P_{élec}=\eta P_{reçue}$ avec $\eta=20\,\%$.

#### Solution

$P_{élec}=0{,}20\times250=50$ W (cohérent avec 100 W à 1000 W/m²).

### Q43

> [!INDICATION]
> $I_{tot}=\sum I_i$ des 3 plus gros consommateurs, $P=12I_{tot}$, $N=\lceil P/P_{panneau}\rceil$, panneaux en parallèle pour garder 12 V.

#### Solution

Méthode exposée ; le tableau 4 (image) n'étant pas extrait en texte, le calcul numérique dépend des valeurs du tableau. Branchement : **parallèle** (tension 12 V, courants qui s'ajoutent).

## III.2 — Pile à combustible au méthanol

### Q44

> [!INDICATION]
> Loi de Hess : $\Delta_rH^\circ=\sum\Delta_fH^\circ(\text{produits})-\sum\Delta_fH^\circ(\text{réactifs})$.

#### Solution

$\Delta_rH^\circ=-201-(-110)-2\times0=-91$ kJ/mol.

### Q45

> [!INDICATION]
> Signe de $\Delta_rH^\circ$.

#### Solution

Négatif : réaction **exothermique**.

### Q46

> [!INDICATION]
> Rôle cinétique vs thermodynamique du catalyseur.

#### Solution

Il abaisse l'énergie d'activation : accélère la réaction sans changer $\Delta_rH^\circ$ ni la constante d'équilibre.

### Q47

> [!INDICATION]
> Le Chatelier : signe de $\Delta n_{gaz}$ pour la pression ; réaction exothermique pour la température.

#### Solution

$\Delta n_{gaz}=-2$ : $P\uparrow$ → sens direct. Exothermique : $T\uparrow$ → sens inverse.

### Q48

> [!INDICATION]
> Combustion complète : CO$_2$ et H$_2$O liquide, O$_2$ de l'air ; équilibrer.

#### Solution

$2\,\mathrm{CH_3OH(l)}+3\,\mathrm{O_2(g)}=2\,\mathrm{CO_2(g)}+4\,\mathrm{H_2O(l)}$.

### Q49

> [!INDICATION]
> $m=d\times V$, $n=m/M$, stœchiométrie (2 mol CH$_3$OH → 4 mol H$_2$O), $V_{eau}=m_{eau}/\rho$.

#### Solution

$m=0{,}80\times5{,}0=4{,}0$ kg, $n=125$ mol, $n_{eau}=250$ mol, $m_{eau}=4500$ g, $V_{eau}=4{,}5$ L.

### Q50

> [!INDICATION]
> $\Delta_rH^\circ(2)$ par Hess, puis quantité pour 125 mol ; conversion kWh = 3,6 MJ.

#### Solution

$\Delta_rH^\circ(2)=-1454$ kJ/2 mol → $-727$ kJ/mol ; $Q=125\times727\approx9{,}1\cdot10^4$ kJ $\approx25$ kWh.

### Q51

> [!INDICATION]
> Identifier oxydant et réducteur à chaque électrode sur le schéma de la pile.

#### Solution

Anode : couple $\mathrm{CO_2/CH_3OH}$ ; cathode : couple $\mathrm{O_2/H_2O}$.

### Q52

> [!INDICATION]
> À l'anode le méthanol est oxydé en CO$_2$ ; à la cathode O$_2$ est réduit en eau. Équilibrer les électrons (12).

#### Solution

Anode : $\mathrm{CH_3OH+H_2O=CO_2+6H^++6e^-}$ (×2). Cathode : $\mathrm{O_2+4H^++4e^-=2H_2O}$ (×3).

### Q53

> [!INDICATION]
> Sommer les demi-équations après ajustement des électrons.

#### Solution

$2\,\mathrm{CH_3OH}+3\,\mathrm{O_2}=2\,\mathrm{CO_2}+4\,\mathrm{H_2O}$ : c'est l'équation (2) de combustion.

### Q54

> [!INDICATION]
> Lire les pictogrammes de la figure 8 (toxique, inflammable).

#### Solution

Gants + lunettes (toxique), éloigner des flammes (inflammable), aérer (vapeurs toxiques).

### Q55

> [!INDICATION]
> La pile consomme O$_2$ et produit CO$_2$ dans un espace confiné.

#### Solution

Aération permanente obligatoire (risque d'anoxie) ; ne pas recharger en espace clos.

### Q56

> [!INDICATION]
> Rendement = énergie électrique restituée / énergie de combustion du contenu de la cartouche M5 (5 L).

#### Solution

$E_{élec}=12\times460=5{,}52$ kWh ; combustion de 5 L ≈ 25 kWh (Q50) ; $\eta=\frac{5{,}52}{25}\approx22\,\%$.

---

# Partie IV — Instruments de bord

## IV.1 — Communication (canal 16)

### Q57

> [!INDICATION]
> Canal 16 : 156,800 MHz (annexe) ; $\lambda=\frac cf$.

#### Solution

$\lambda=\frac{3{,}0\cdot10^8}{156{,}8\cdot10^6}\approx1{,}9$ m.

### Q58

> [!INDICATION]
> Analyser la forme de l'onde : amplitude constante, phase $\omega t-kx$, direction de $\vec E$ fixe.

#### Solution

Onde plane, progressive, monochromatique, transversale, polarisée rectilignement (selon $\vec u_y$).

### Q59

> [!INDICATION]
> Signe de $kx$ dans la phase.

#### Solution

Propagation selon $+\vec u_x$.

### Q60

> [!INDICATION]
> Les quatre équations de Maxwell avec $\rho=0$, $\vec j=\vec 0$.

#### Solution

$\mathrm{div}\,\vec E=0$ ; $\mathrm{div}\,\vec B=0$ ; $\mathrm{rot}\,\vec E=-\frac{\partial\vec B}{\partial t}$ ; $\mathrm{rot}\,\vec B=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}$.

### Q61

> [!INDICATION]
> Appliquer rot deux fois et utiliser les deux équations de rotationnel.

#### Solution

Équation de d'Alembert : $\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\vec 0$.

### Q62

> [!INDICATION]
> Injecter l'onde plane dans l'équation de propagation.

#### Solution

$c^2=\frac{1}{\mu_0\varepsilon_0}$.

### Q63

> [!INDICATION]
> $k=\frac{\omega}{c}$, direction de propagation.

#### Solution

$\vec k=\frac{\omega}{c}\vec u_x=\frac{2\pi}{\lambda}\vec u_x$.

### Q64

> [!INDICATION]
> Maxwell-Faraday : $\vec k\wedge\vec E=\omega\vec B$ ; $\vec u_x\wedge\vec u_y=\vec u_z$.

#### Solution

$\vec B=\frac{E_0}{c}\cos(\omega t-kx)\vec u_z$.

### Q65

> [!INDICATION]
> $\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}$ ; signification : flux de puissance par unité de surface.

#### Solution

$\vec\Pi=\frac{E_0^2}{\mu_0c}\cos^2(\omega t-kx)\vec u_x$ (W/m²), selon la propagation.

### Q66

> [!INDICATION]
> Valeur moyenne de $\cos^2$ sur une période = 1/2 ; utiliser $c^2=1/\mu_0\varepsilon_0$.

#### Solution

$\langle\vec\Pi\rangle=\frac{E_0^2}{2\mu_0c}\vec u_x=\frac{c\varepsilon_0E_0^2}{2}\vec u_x$.

### Q67

> [!INDICATION]
> Réflexion en $x=0$ en opposition de phase : remplacer $x$ par $-x$ et changer le signe.

#### Solution

$\vec E_r=-E_0\cos(\omega t+kx)\vec u_y$.

### Q68

> [!INDICATION]
> Superposer et linéariser avec $\cos a-\cos b=2\sin\frac{a+b}{2}\sin\frac{b-a}{2}$... (formule fournie).

#### Solution

$\vec E_{tot}=2E_0\sin(kx)\sin(\omega t)\vec u_y$.

### Q69

> [!INDICATION]
> $E_{tot}$ se factorise en un terme spatial × un terme temporel : c'est une onde stationnaire. Nœuds quand $\sin(kx)=0$.

#### Solution

Onde **stationnaire** ; nœuds en $x=n\frac{\lambda}{2}$, ventres en $x=(2n+1)\frac{\lambda}{4}$. Aux nœuds ($x=n\lambda/2$), le champ est nul : réception perturbée.

## IV.2 — Perturbation du compas

### Q70

> [!INDICATION]
> Un courant crée un champ magnétique (cf. Q73).

#### Solution

Perturbations **magnétiques** : déviation de l'aiguille aimantée du compas.

### Q71

> [!INDICATION]
> Invariances par translation selon le fil et rotation autour de l'axe ; symétrie cylindrique.

#### Solution

$\vec B=B(d)\vec u_\theta$ : direction orthoradiale, ne dépend que de la distance $d$ au fil.

### Q72

> [!INDICATION]
> Les lignes de champ sont les cercles centrés sur le fil ; sens = règle de la main droite.

#### Solution

Cercles concentriques, sens donné par la règle de la main droite (pouce selon $I$).

### Q73

> [!INDICATION]
> Ampère sur un cercle de rayon $d$ : $\oint\vec B\cdot d\vec\ell=\mu_0I_{enlacé}$.

#### Solution

$B\times2\pi d=\mu_0I$ → $B=\frac{\mu_0I}{2\pi d}$.

### Q74

> [!INDICATION]
> Éloigner le compas, ou compenser le champ.

#### Solution

Éloigner le compas du câble ; torsader les câbles aller/retour (champs opposés qui s'annulent) ; compas compensé ou électronique.

---

## Compléments de calcul détaillés

### Partie I

- Q1 : $T=4000\times9{,}81=39240$ N $=39{,}24$ kN $<56$ kN.
- Q2 : $a=2\times10/60^2=5{,}56\cdot10^{-3}$ m/s² ; $v_f=2\times10/60=0{,}333$ m/s ; $T'=4000\times(9{,}81+0{,}111/20)=39262$ N : écart relatif $\frac{5{,}56\cdot10^{-3}}{9{,}81}\approx0{,}06\,\%$.
- Q3 : $a_{max}=56000/4000-9{,}81=4{,}19$ m/s² ; $v_{th,max}=\sqrt{2\times4{,}19\times10}=\sqrt{83{,}8}=9{,}15$ m/s.
- Q4 : $v_{max}=120/60=2$ m/s ; $P_u=56000\times2=112000$ W.
- Q5 : $\omega=v_{max}/(D/2)=2/0{,}25=8$ rad/s ; $C=112000/8=14000$ N·m.
- Q6 : $C_m=39240\times0{,}25=9810$ N·m.
- Q8 : $v=\sqrt{2\times9{,}81\times10}=\sqrt{196{,}2}=14{,}0$ m/s.
- Q9 : $P_f=39240\times0{,}5=19620$ W $\approx20$ kW.

### Partie II.1 (gilet)

- Q13 : $n=33/44=0{,}750$ mol.
- Q15 : $P=nRT/V=0{,}75\times8{,}3\times300/1{,}5\cdot10^{-5}=1{,}245\cdot10^8$ Pa $=1245$ bar (point critique : 73,76 bar à 31,1 °C ; à 27 °C le CO$_2$ comprimé est liquide).
- Q16 : $v=15\cdot10^{-6}/33\cdot10^{-3}=4{,}55\cdot10^{-4}$ m³/kg ; à 25 °C : $v'=1{,}41\cdot10^{-3}$, $v''=4{,}17\cdot10^{-3}$ m³/kg → $v<v'$ : liquide.
- Q17 : $L_v(25\,^{\circ}\mathrm{C})=h''-h'=198{,}2-78{,}7=119{,}5$ kJ/kg.
- Q19 : $V=150/(1000\times9{,}81)=1{,}529\cdot10^{-2}$ m³ $=15{,}3$ L $\approx15$ L.
- Q20 : $P=0{,}75\times8{,}3\times300/1{,}5\cdot10^{-2}=1{,}245\cdot10^5$ Pa $=1{,}245$ bar $>1$ bar.
- Q22 : $\Delta p=1000\times9{,}81\times0{,}10=981$ Pa.

### Partie II.2 (lampe)

- Q27 : $5\tau=1200$ s → $\tau=240$ s → $R=240/10=24$ Ω.
- Q31 : à $i=200$ mA, $u_d=2{,}5$ V typ. : $r_d=\frac{2{,}5-U_{seuil}}{0{,}2}\approx1$ Ω avec $U_{seuil}\approx2{,}3$ V.
- Q33 : $u_C(t)=2{,}3+1{,}0\,e^{-t/10}$ V (avec $\tau'=r_dC=10$ s).
- Q35 : $i(t)=\frac{1{,}0}{1}e^{-t/10}=e^{-t/10}$ A.
- Q37 : $R\ge\frac{3{,}3-2{,}3}{0{,}25}-1=3$ Ω.
- Q38 : $t=10\ln\frac{3{,}3-2{,}3}{2{,}4-2{,}3}=10\ln10=23$ s.
- Q39 : $\left(\frac{2{,}4}{3{,}3}\right)^2=0{,}529\approx53\,\%$ (≈ 50 % avec les valeurs arrondies de l'énoncé).

### Partie III

- Q41 : $S=0{,}50$ m² ; $P_{reçue}=500\times0{,}5=250$ W.
- Q42 : $P_{élec}=0{,}20\times250=50$ W (à 1000 W/m² : 100 W, conforme au constructeur).
- Q44 : $\Delta_rH^\circ=-201+110=-91$ kJ/mol.
- Q49 : $m=0{,}80\times5000$ mL $\times1$ g/mL $=4000$ g ; $n=125$ mol ; $n_{eau}=250$ mol ; $V_{eau}=4{,}5$ L.
- Q50 : $\Delta_rH^\circ(2)=2(-393)+4(-286)-2(-238)=-786-1144+476=-1454$ kJ/2 mol ; $Q=125\times727=90875$ kJ $=90{,}9$ MJ $=25{,}2$ kWh.
- Q56 : $E_{élec}=12\times460=5520$ Wh $=5{,}52$ kWh ; $\eta=5{,}52/25{,}2=0{,}219\approx22\,\%$.

### Partie IV

- Q57 : canal 16 = 156,800 MHz ; $\lambda=3{,}0\cdot10^8/156{,}8\cdot10^6=1{,}913$ m $\approx1{,}9$ m.
- Q62 : $c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=\frac{1}{\sqrt{4\pi\cdot10^{-7}\times\frac{10^{-7}}{36\pi}}}=3{,}0\cdot10^8$ m/s.
- Q64 : amplitude de $\vec B$ : $B_0=E_0/c=E_0\sqrt{\mu_0\varepsilon_0}$.
- Q66 : $\langle\Pi\rangle=\frac{E_0^2}{2\mu_0c}=\frac{c\varepsilon_0E_0^2}{2}$.
- Q68 : $E_{tot}=E_0[\cos(\omega t-kx)-\cos(\omega t+kx)]=2E_0\sin(kx)\sin(\omega t)$.
- Q69 : nœuds $x=n\lambda/2$ ($k x=n\pi$), dont $x=0$ ; ventres $x=(2n+1)\lambda/4$. $\lambda/2\approx0{,}96$ m.
- Q73 : $B=\frac{4\pi\cdot10^{-7}I}{2\pi d}=\frac{2\cdot10^{-7}I}{d}$ (T).

---

## Bilan

- Partie I : $T=(m+m_c)g\approx39$ kN ; $v=at$, $h=\frac12at^2$, $v=\frac{2h}{t}$, $v_f=\frac{2H}{t_1}=0{,}33$ m/s ; TEC : $T'=m(g+\frac{v_f^2}{2H})$ ; $a_{max}=\frac{T_{max}}{m_{tot}}-g\approx4{,}2$ m/s², $v_{th,max}=\sqrt{2a_{max}H}\approx9{,}2$ m/s ; treuil : $P_u=Tv_{max}=112$ kW, $C=T\frac D2=14$ kN·m, $C_m=mg\frac D2\approx9{,}8$ kN·m ; chute libre $v=\sqrt{2gH}\approx14$ m/s ; freinage $P=mgv\approx20$ kW.
- Partie II : CO$_2$ linéaire, $n=0{,}75$ mol, liquide dans la cartouche ($P\approx1245$ bar si gaz ; $v<v'$), $L_v\approx120$ kJ/kg à 25 °C, gilet 15 L ($V=F_a/\rho g$), $\Delta p=\rho gh\approx10^3$ Pa ; lampe : Faraday $e=-d\Phi/dt$, $\tau=RC$ ($R=24$ Ω pour 20 min), $C=\varepsilon S/e$, DEL : $u_d=U_{seuil}+r_di$, $\tau'=r_dC$, $u_C(t)=U_{seuil}+(U_0-U_{seuil})e^{-t/\tau'}$, $i(t)=I_0e^{-t/\tau'}$, $I_0\approx1$ A $>i_M=250$ mA → $R\ge3$ Ω, durée ≈ 23 s, énergie restante $\approx(U_{fin}/U_0)^2\approx50\,\%$, régulateur U1V11A pour exploiter toute la charge.
- Partie III : PV $P_{reçue}=ES=250$ W, $P_{élec}=\eta P=50$ W, panneaux en parallèle ; méthanol : synthèse $\Delta_rH^\circ=-91$ kJ/mol (exothermique, $\Delta n_{gaz}=-2$), combustion $2\mathrm{CH_3OH}+3\mathrm{O_2}=2\mathrm{CO_2}+4\mathrm{H_2O}$, $-727$ kJ/mol, 5 L → 4,5 L d'eau et 25 kWh, pile DMFC équivalente à la combustion, rendement ≈ 22 %.
- Partie IV : canal 16, $\lambda=c/f\approx1{,}9$ m, onde plane polarisée rectiligne selon $\vec u_y$, propagation $+x$, Maxwell vide, d'Alembert, $c^2=1/\mu_0\varepsilon_0$, $\vec k=\frac{\omega}{c}\vec u_x$, $\vec B=\frac{\vec k\wedge\vec E}{\omega}$, $\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}$, $\langle\Pi\rangle=\frac{c\varepsilon_0E_0^2}{2}$, réflexion en opposition de phase, onde stationnaire $E_{tot}=2E_0\sin(kx)\sin(\omega t)$, nœuds en $x=n\lambda/2$ ; compas : $\vec B=B(d)\vec u_\theta$, $B=\mu_0I/2\pi d$, torsader les câbles ou éloigner le compas.
- Pièges : le crochet fait partie de la charge (Q1) ; $v=2h/t$ (Q2c) ; convertir les mL en m³ (Q15 : $15\cdot10^{-6}$ m³, Q20 : $15\cdot10^{-3}$ m³) ; le tableau 4 des consommations est une image non extraite (Q43 en méthode) ; nœuds de l'onde stationnaire en $x=n\lambda/2$ (Q69).
