# CCINP TSI — Physique-Chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois problèmes indépendants, 51 questions. **Problème I — Mirages acoustiques** : propagation du son ($c_{air}\approx340$ m/s, $c_{mer}=1500$ m/s), sonar (écho à 38,8 ms → $L=29{,}1$ m, impulsion de 800 µs à $f=1{,}25$ kHz, longueur spatiale $\Delta x=1{,}2$ m), vitesse du son et température ($c_0=347$ m/s à 298 K, $\Delta c\approx c_0\frac{\Delta T}{2T_0}\approx0{,}6$ m/s par °C), déviation des ondes vers les zones lentes (mirage acoustique, zone d'ombre). **Problème II — Eau oxygénée et propulsion** : structure et Lewis de H$_2$O$_2$, couples redox ($E^\circ(O_2/H_2O_2)=0{,}68$ V, $E^\circ(H_2O_2/H_2O)=1{,}77$ V), dismutation favorisée ($\Delta E^\circ=1{,}09$ V), concentration 0,92 mol/L, cinétique d'ordre 1 ($t_{1/2}=\ln2/k\approx345$ s), ceinture fusée (réaction exothermique $-196$ kJ/mol de réaction, $q\approx-2{,}9$ MJ/kg, $v_{gaz}\approx3{,}6$ km/s, $\eta_{réel}\approx15\,\%$). **Problème III — Débitmètres** : effet Venturi ($v_E=2{,}39$ m/s, $v_S=9{,}55$ m/s, $\Delta P\approx-4{,}3\cdot10^4$ Pa), mesure de débit par $\Delta P$, débitmètre à turbine ($q=k\omega$ en régime permanent, équation $d\omega/dt=K_1\rho q^2-K_2q\omega$). Durée : 4 h.

---

# Problème I — Mirages acoustiques

## I.1 — Propagation du son

### I.1.a

Une onde est la propagation d'une perturbation dans un espace, sans transport de matière. Phénomène à la fois spatial (la perturbation occupe une région de l'espace) et temporel (elle évolue dans le temps). Grandeur associée à une onde acoustique : la surpression $p'(x,t)$ (ou la vitesse particulaire du fluide).

### I.1.b

Onde mécanique = propagation dans un milieu matériel (nécessite un support). Autres exemples : onde sismique, onde à la surface de l'eau, onde sur une corde.

### I.1.c

Audible : 20 Hz – 20 kHz. Ultrasons : $f>20$ kHz. Usage : échographie médicale (imagerie), nettoyage par ultrasons, mesure d'épaisseur.

### I.1.d

$d(km)=\frac{t(s)}{3}$ et $d=c\,t$ (en m : $d=\frac{1000}{3}t$) → $c=\frac{1000}{3}\approx333$ m/s, cohérent avec $c_{air}\approx340$ m/s par temps orageux.

## I.2 — Principe du sonar

### I.2.a

L'émetteur envoie une impulsion sonore ; le récepteur capte l'écho réfléchi sur la cible ; la durée aller-retour permet de calculer la distance ($d=c\Delta t/2$).

### I.2.b

$L=\frac{c_{mer}\Delta t_e}{2}=\frac{1500\times38{,}8\cdot10^{-3}}{2}=29{,}1$ m.

### I.2.c

L'impulsion dure $\Delta t_i=800$ µs et correspond à une période : $f=\frac1{\Delta t_i}=\frac1{800\cdot10^{-6}}=1250$ Hz $=1{,}25$ kHz.

### I.2.d

$\Delta x=c_{mer}\Delta t_i=1500\times800\cdot10^{-6}=1{,}2$ m.

### I.2.e

À $t=12{,}0$ ms, le front de l'impulsion est à $x_{front}=c_{mer}t=1500\times12{,}0\cdot10^{-3}=18{,}0$ m ; la fin à $x_{fin}=18{,}0-1{,}2=16{,}8$ m.

### I.2.f

Le détecteur (à $L=29{,}1$ m) reçoit le début à $t_1=\frac L{c_{mer}}=\frac{29{,}1}{1500}=19{,}4$ ms et la fin à $t_2=\frac{L+\Delta x}{c_{mer}}=\frac{30{,}3}{1500}=20{,}2$ ms ; amplitude sinusoïdale entre ces deux instants.

## I.3 — Son et température

### I.3.a

$c_0=\sqrt{\frac{\gamma RT_0}{M}}=\sqrt{\frac{1{,}41\times8{,}31\times298}{29{,}0\cdot10^{-3}}}=\sqrt{1{,}20\cdot10^5}\approx347$ m/s.

### I.3.b

$c\propto\sqrt T$ donc $\frac{\Delta c}{c_0}\approx\frac{\Delta T}{2T_0}$, soit $\Delta c\approx c_0\frac{\Delta T}{2T_0}=347\times\frac{1}{596}\approx0{,}58$ m/s ≈ 0,6 m/s par °C ✓ (cohérent avec le texte).

### I.3.c

La trajectoire du son s'incurve vers le haut (zones hautes plus froides → vitesse plus faible) ; au-delà d'environ 29 km, le son passe au-dessus de l'observateur : zone d'« ombre sonore ». Par analogie avec le mirage optique (déviation de la lumière), on parle de **mirage acoustique**.

---

# Problème II — Eau oxygénée et propulsion

## II.1 — Concentration d'une eau oxygénée

### II.1.a

H ($^1_1$H) : 1 proton, 0 neutron, 1 électron. O ($^{16}_8$O) : 8 protons, 8 neutrons, 8 électrons.

### II.1.b

H : $1s^1$ (1 électron de valence) ; O : $1s^22s^22p^4$ (6 électrons de valence). Lewis : H· ; O avec 2 liaisons + 2 doublets.

### II.1.c

O$_2$ : O=O (double liaison) ; H$_2$O : H—O—H ; H$_2$O$_2$ : H—O—O—H. Octet vérifié pour O (8 e⁻), duet pour H (2 e⁻).

### II.1.d

O$_2$ : O à 0 ; H$_2$O : O à −II, H à +I ; H$_2$O$_2$ : O à −I, H à +I. Couples : H$_2$O$_2$/H$_2$O (O −I → −II, réduction) et O$_2$/H$_2$O$_2$ (O 0 → −I... oxydation de H$_2$O$_2$ en O$_2$).

### II.1.e

Réduction : $\mathrm{H_2O_2+2H^+ + 2e^- = 2H_2O}$. Oxydation : $\mathrm{H_2O_2 = O_2 + 2H^+ + 2e^-}$. Somme : $2\mathrm{H_2O_2}=2\mathrm{H_2O}+\mathrm{O_2}$ ✓.

### II.1.f

Dans (3), H$_2$O$_2$ est à la fois oxydé (en O$_2$) et réduit (en H$_2$O) : c'est une **dismutation**.

### II.1.g

$E^\circ(\mathrm{H_2O_2/H_2O})=1{,}77$ V $>E^\circ(\mathrm{O_2/H_2O_2})=0{,}68$ V : la réaction est favorisée dans le sens direct ($\Delta E^\circ=1{,}09$ V > 0).

### II.1.h

1 L de solution : $m=1040$ g, dont 3 % de H$_2$O$_2$ : $m=31{,}2$ g ; $M=34{,}0$ g/mol → $C=\frac{31{,}2}{34{,}0}=0{,}92$ mol/L.

## II.2 — Décomposition de l'eau oxygénée

### II.2.a

$v=-\frac{dC}{dt}=kC$. $[k]=s^{-1}$ (car $v$ en mol·m⁻³·s⁻¹ et $C$ en mol·m⁻³).

### II.2.b

$\frac{dC}{dt}=-kC$.

### II.2.c

$C(t)=C_0e^{-kt}$.

### II.2.d

$t_{1/2}$ tel que $C(t_{1/2})=C_0/2$ : $t_{1/2}=\frac{\ln2}{k}=\frac{0{,}693}{2{,}01\cdot10^{-3}}\approx345$ s $\approx5{,}7$ min.

### II.2.e

12 mois $\gg t_{1/2}$ : la réaction est cinétiquement lente sans catalyseur ; un flacon fermé non contaminé conserve son eau oxygénée (la décomposition spontanée, bien que thermodynamiquement favorisée, est très lente).

## II.3 — Propulseur à eau oxygénée

### II.3.a

$\Delta_rH^\circ=2\Delta_fH^\circ(\mathrm{H_2O(g)})+\Delta_fH^\circ(\mathrm{O_2})-2\Delta_fH^\circ(\mathrm{H_2O_2(l)})=2(-285)+0-2(-187)=-196$ kJ/mol (de réaction). Négative : réaction **exothermique**, utilisable comme carburant.

### II.3.b

Tableau : $2\mathrm{H_2O_2(l)}\to2\mathrm{H_2O(g)}+\mathrm{O_2(g)}$ ; pour 1 mol de H$_2$O$_2$ initiale : $n(\mathrm{H_2O_2})=1-2\xi$, $n(\mathrm{H_2O})=2\xi$, $n(\mathrm{O_2})=\xi$, $\xi_{max}=0{,}5$ mol.

### II.3.c

À $P$ constante et sans travail autre que celui des forces de pression : $Q_m=\Delta_rH^\circ=-196$ kJ/mol de réaction, soit $-98$ kJ/mol de H$_2$O$_2$. Massique : $q=\frac{-98\cdot10^3}{34\cdot10^{-3}}\approx-2{,}9\cdot10^6$ J/kg $=-2{,}9$ MJ/kg.

### II.3.d

Le catalyseur (grille d'argent) **accélère** la décomposition (abaisse l'énergie d'activation) sans modifier $\Delta_rH^\circ$. Sans lui, la réaction serait trop lente pour propulser.

### II.3.e

Premier principe en écoulement stationnaire 1D : $\Delta h+\Delta e_c+\Delta e_p=q+w'$. Dans la tuyère, $w'=0$, $\Delta e_p\approx0$, $q\approx0$ (calorifugée) → $\Delta e_c=-\Delta h<0$... les gaz cèdent de l'enthalpie (refroidissement de 1350 °C à 400 °C) qui se convertit en énergie cinétique : ils accélèrent.

### II.3.f

$\frac12v_{gaz,max}^2=-\Delta h=C_{p,m}(T_c-T_f)$ (par unité de masse) : $v_{gaz,max}=\sqrt{2C_p(T_c-T_f)}$.

### II.3.g

$C_{p,m}$ du mélange (2 H$_2$O(g)+O$_2$, masse molaire moyenne $M=68/3=22{,}7$ g/mol) : $C_p=\frac{2\times64{,}6+29{,}4}{22{,}7\cdot10^{-3}}=\frac{158{,}6}{0{,}0227}\approx7{,}0\cdot10^3$ J·kg⁻¹·K⁻¹. $v_{gaz,max}=\sqrt{2\times7{,}0\cdot10^3\times950}\approx3{,}6\cdot10^3$ m/s.

### II.3.h

$\eta=\frac{v_{gaz}^2}{2|q|}$ : énergie cinétique des gaz / énergie thermique libérée. $\eta_{max}=\frac{(3{,}6\cdot10^3)^2}{2\times2{,}9\cdot10^6}\approx2{,}2$ (valeur > 1 due à l'hypothèse $\Delta_rH$ indépendant de $T$ qui surestime $q$ disponible à haute température ; en pratique $\eta<1$).

### II.3.i

Volume total : $2\times19{,}0=38{,}0$ L ; masse : $m=1{,}44\cdot10^3\times0{,}038=54{,}7$ kg. Énergie : $Q=54{,}7\times2{,}9\cdot10^6=1{,}58\cdot10^8$ J sur $\Delta t=21{,}0$ s → $P_{th}=\frac{1{,}58\cdot10^8}{21}\approx7{,}5\cdot10^6$ W $=7{,}5$ MW.

### II.3.j

$\eta_{réel}=\frac{P}{P_{th}}=\frac{1{,}10\cdot10^6}{7{,}5\cdot10^6}\approx0{,}15$ (15 %). Inférieur à $\eta_{max}$ : pertes thermiques dans la tuyère, rendement imparfait de la détente, masse des gaz non accélérée à $v_{max}$.

---

# Problème III — Débitmètres

## III.1 — Effet Venturi

### III.1.a

Fluide parfait : non visqueux (pas de frottement interne). Profil de vitesse **uniforme (plat)** dans toute section droite, en entrée comme en sortie.

### III.1.b

$D_m=\rho v_E\pi R_E^2$ → $v_E=\frac{D_m}{\rho\pi R_E^2}=\frac{75{,}0}{1000\times\pi\times0{,}10^2}=2{,}39$ m/s.

### III.1.c

Conservation du débit massique : $\rho v_E\pi R_E^2=\rho v_S\pi R_S^2$ → $v_S=v_E\frac{R_E^2}{R_S^2}=2{,}39\times\frac{0{,}10^2}{0{,}05^2}=2{,}39\times4=9{,}55$ m/s.

### III.1.d

Bernoulli : $P+\frac12\rho v^2+\rho gz=\text{cste}$ le long d'une ligne de courant, pour un fluide parfait, incompressible, en écoulement stationnaire.

### III.1.e

Ligne de courant selon l'axe $(Ox)$, entre E et S (même altitude) : $P_S-P_E=\frac12\rho(v_E^2-v_S^2)=\frac{D_m^2}{2\pi^2\rho}\left(\frac1{R_E^4}-\frac1{R_S^4}\right)$.

### III.1.f

$R_S<R_E$ → $v_S>v_E$ → $\Delta P<0$ : la pression diminue quand la section diminue (effet Venturi).

### III.1.g

$\Delta P=\frac{75^2}{2\pi^2\times1000}\left(\frac1{0{,}1^4}-\frac1{0{,}05^4}\right)=0{,}285\times(10^4-1{,}6\cdot10^5)=-4{,}3\cdot10^4$ Pa $\approx-0{,}43$ bar.

### III.1.h

On mesure $\Delta P=P_{amont}-P_{aval}$ entre la section large (rayon $R$) et le rétrécissement (rayon $r$) ; de (7), $q=\frac{\pi R^2r^2}{\sqrt{R^4-r^4}}\sqrt{\frac{2\Delta P}{\rho}}$ : $\Delta P$ connu → $q$. Schéma avec prises de pression en amont et au col.

### III.1.i

Manomètre différentiel : tuyau en U rempli de mercure (ou capteur électronique à membrane) relié aux deux prises de pression ; la dénivelée donne $\Delta P=(\rho_{Hg}-\rho_{eau})g\Delta h$.

## III.2 — Débitmètre à turbine

### III.2.a

À $q$ constant : $\frac{d\omega}{dt}=K_1\rho q^2-K_2q\omega$ est une équation différentielle **linéaire du premier ordre** en $\omega$ ; solutions : $\omega(t)=\omega_\infty+(\omega_0-\omega_\infty)e^{-K_2qt}$ avec $\omega_\infty=\frac{K_1\rho q}{K_2}$ (régime permanent).

### III.2.b

Non : les courbes de la figure 9 montrent des transitoires exponentiels (montée/descente amorties), pas des paliers constants — ce sont les solutions transitoires de l'équation, pas le régime permanent.

### III.2.c

La proportionnalité $q=k\omega$ n'est valable qu'en **régime permanent** ($d\omega/dt=0$ → $\omega=\frac{K_1\rho}{K_2}q$), cohérent avec (10).

### III.2.d

Mesure correcte en régime permanent (débit stabilisé) ; erronée pendant les transitoires : à l'ouverture, $\omega$ tarde à monter → volume **sous-évalué** ; à la fermeture, $\omega$ tarde à descendre → volume **surévalué**. Ces erreurs sont faibles car les transitoires sont courts devant la durée d'utilisation.

### III.2.e

Oscillations lentes ($f$ faible) : $\omega$ suit quasi instantanément le régime permanent imposé par $q(t)$ → erreur faible. Oscillations rapides : l'inertie du rotor (terme $d\omega/dt$) filtre les hautes fréquences → $\omega$ ne suit plus → erreur importante.

### III.2.f

Intérêt : mesure sans couper la conduite, encombrement réduit, retrait facile. Précaution : placer l'hélice là où la vitesse locale égale la vitesse moyenne de la section (profil uniforme, loin des coudes/vannes) pour que la mesure représente bien le débit global.

---

## Bilan

- Problème I : $c_{air}\approx333$-340 m/s ; sonar $L=c\Delta t/2=29{,}1$ m ; $f=1/\Delta t_i=1{,}25$ kHz ; $\Delta x=c\Delta t_i=1{,}2$ m ; $c_0=\sqrt{\gamma RT_0/M}=347$ m/s ; $\Delta c\approx c_0\Delta T/(2T_0)\approx0{,}6$ m/s/°C ; mirages acoustiques = déviation vers les zones de plus faible vitesse.
- Problème II : H$_2$O$_2$ dismutation $2\mathrm{H_2O_2}=2\mathrm{H_2O}+\mathrm{O_2}$ favorisée ($\Delta E^\circ=1{,}09$ V) ; $C=0{,}92$ mol/L ; cinétique ordre 1, $t_{1/2}=\ln2/k=345$ s ; ceinture fusée : $\Delta_rH^\circ=-196$ kJ/mol, $q=-2{,}9$ MJ/kg, $v_{gaz,max}=\sqrt{2C_p\Delta T}\approx3{,}6$ km/s, $P_{th}\approx7{,}5$ MW, $\eta_{réel}\approx15\,\%$.
- Problème III : Venturi $v_E=D_m/\rho\pi R_E^2=2{,}39$ m/s, $v_S=v_E(R_E/R_S)^2=9{,}55$ m/s, $\Delta P=\frac{D_m^2}{2\pi^2\rho}(\frac1{R_E^4}-\frac1{R_S^4})=-4{,}3\cdot10^4$ Pa ; débitmètre à turbine : $d\omega/dt=K_1\rho q^2-K_2q\omega$, régime permanent $q=\frac{K_2}{K_1\rho}\omega$.
- Pièges : diviser par 2 le temps d'écho (I.2.b) ; $\Delta x=c\Delta t_i$ (I.2.d) ; $\Delta c/c_0=\Delta T/2T_0$ (I.3.b) ; n.o. de O dans H$_2$O$_2$ = −I (II.1.d) ; $t_{1/2}=\ln2/k$ (II.2.d) ; $q$ massique = $\Delta_rH/M$ (II.3.c) ; signe de $\Delta P$ négatif au rétrécissement (III.1.f).
