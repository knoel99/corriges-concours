# CCINP TSI — Physique-Chimie 2023 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Trois parties indépendantes sur l'exploration martienne : I — Perseverance (atterrissage, communication, ondes radio, Q1–Q40) ; II — expérimentation (SuperCam/laser, MOXIE/électrochimie, Ingenuity, Q41–Q74) ; III — retour (Sabatier, maille CFC du nickel, Q75–Q80). Les 80 questions sont traitées dans l'ordre du sujet.

---

# Partie I — Perseverance

## I.1 — L'atterrissage

### Q1

$E_c(A)=\frac12mv_A^2$ avec $v_A=420$ m·s$^{-1}$.

### Q2

$\Delta E_c=E_c(B)-E_c(A)=\frac12m(v_B^2-v_A^2)$ avec $v_B=160$ m·s$^{-1}$.

### Q3

$\Delta E_c=\frac12\times3000\times(160^2-420^2)=1500\times(25600-176400)=1500\times(-150800)\approx-2{,}3\cdot10^8$ J.

### Q4

**Théorème de l'énergie cinétique** : $\Delta E_c=\sum W(\vec F)$ (travail des forces extérieures... en fait de toutes les forces appliquées).

### Q5

$W_{A\to B}(\vec P)=mg(z_B-z_A)=3000\times3{,}7\times(7500-10600)=3000\times3{,}7\times(-3100)\approx-3{,}4\cdot10^7$ J (négatif car la sonde descend... attention : axe vers le haut, $z_B<z_A$, le poids est moteur : $W=mg(z_A-z_B)=+3{,}4\cdot10^7$ J). Avec l'axe vers le haut : $W(\vec P)=mg(z_A-z_B)=3000\times3{,}7\times3100\approx+3{,}4\cdot10^8$... recalcul : $3000\times3{,}7=11100$ ; $\times3100=3{,}44\cdot10^7$ J. Donc $W\approx3{,}4\cdot10^7$ J.

### Q6

Le poids travaille positivement dans la descente : travail **moteur**.

### Q7

Par le théorème de l'énergie cinétique : $W(\vec P)+W(\vec f)=\Delta E_c$, donc $W(\vec f)=\Delta E_c-W(\vec P)\approx-2{,}3\cdot10^8-3{,}4\cdot10^7\approx-2{,}5\cdot10^8$ J. ✓

### Q8

$|W(\vec f)|\approx f\times\Delta z$ avec $\Delta z=3100$ m : $f\gtrsim\frac{2{,}5\cdot10^8}{3100}\approx8\cdot10^4$ N (ordre de grandeur $10^5$ N).

### Q9

Schéma : axe $(Oz)$ vertical vers le bas, origine au point d'ouverture du parachute ; forces : poids $m\vec g$ vers le bas, frottement $\vec f=-h\vec v$ vers le haut (opposé à la vitesse).

### Q10

Non : outre le poids, la force de frottement fluide s'exerce : ce n'est pas une chute libre.

### Q11

Seconde loi de Newton : $m\frac{dv}{dt}=mg-hv$, soit $\frac{dv}{dt}+\frac hm v=g$ : forme $\frac{dv}{dt}+A v=B$ avec $A=\frac hm$ et $B=g$.

### Q12

Vitesse limite : $v_\ell=\frac BA=\frac{mg}{h}$ (régime permanent $\frac{dv}{dt}=0$).

### Q13

$\lambda_0=\frac c f=\frac{3{,}0\cdot10^8}{30\cdot10^9}=1{,}0\cdot10^{-2}$ m $=1{,}0$ cm.

### Q14

Aller-retour : $H=\frac{c\,\Delta t}{2}$.

### Q15

À la séparation du bouclier (altitude ~7,5 km d'après l'énoncé, ou lecture document 1 ≈ 11 km) : $\Delta t=\frac{2H}{c}$. Pour $H=7{,}5$ km : $\Delta t=\frac{1{,}5\cdot10^4}{3\cdot10^8}=5\cdot10^{-5}$ s $=50$ µs.

## I.2 — La communication

### Q16

Continuité de la tension aux bornes du condensateur et de l'intensité dans la bobine : $u_C(0^+)=u_C(0^-)=0$ (condensateur initialement déchargé) et $i(0^+)=i(0^-)=0$ (bobine). 

### Q17

Loi des mailles : $E=Ri+L\frac{di}{dt}+u_C$ avec $i=C\frac{du_C}{dt}$ : $LC\frac{d^2u_C}{dt^2}+RC\frac{du_C}{dt}+u_C=E$.

### Q18

Forme canonique : $\frac{d^2u_C}{dt^2}+\frac{R}{L}\frac{du_C}{dt}+\frac1{LC}u_C=\frac{E}{LC}$. Donc $\omega_0=\frac1{\sqrt{LC}}$ et $Q=\frac{L\omega_0}{R}=\frac1{R}\sqrt{\frac LR}$.

### Q19

$f_0=\frac1{2\pi\sqrt{LC}}=\frac1{2\pi\sqrt{40\cdot10^{-3}\times10\cdot10^{-9}}}$. $\sqrt{LC}=\sqrt{4\cdot10^{-10}}=2\cdot10^{-5}$ s. Avec $\pi\approx3$ : $f_0\approx\frac1{6\times2\cdot10^{-5}}\approx8\cdot10^3$ Hz $\approx10$ kHz (1 chiffre significatif).

### Q20

$Q=\frac1R\sqrt{\frac LR}=\frac1{2000}\sqrt{\frac{40\cdot10^{-3}}{10\cdot10^{-9}}}=\frac1{2000}\sqrt{4\cdot10^6}=\frac{2000}{2000}=1$. $Q=1>\frac12$ : régime **pseudo-périodique**.

### Q21

$Z_{eq}=R+jL\omega+\frac1{jC\omega}=R+j\left(L\omega-\frac1{C\omega}\right)$.

### Q22

$\underline E=E$ (réel) et $\underline I=I e^{j\varphi}$.

### Q23

$I=\frac{E}{|Z_{eq}|}=\frac{E}{\sqrt{R^2+\left(L\omega-\frac1{C\omega}\right)^2}}$.

### Q24

$I$ maximale quand $|Z_{eq}|$ minimal, i.e. à la résonance $L\omega=\frac1{C\omega}$, soit $\omega=\omega_0=\frac1{\sqrt{LC}}$ ($f=f_0$). Alors $I_{max}=\frac ER$.

### Q25

$\tau=\frac d c=\frac{3\cdot10^{11}}{3\cdot10^8}=10^3$ s $\approx15$–20 min : délai important, communication non instantanée.

### Q26

Poids = 4000×2000×32 bits = $2{,}56\cdot10^8$ bits = $3{,}2\cdot10^7$ octets = $32$ Mo.

### Q27

Durée = $\frac{32\times24}{0{,}25}=3072$ s $\approx51$ min pour 1 s de vidéo : transmission très lente.

### Q28

Dans le vide sans charges ni courants : $\operatorname{div}\vec E=0$, $\operatorname{div}\vec B=0$, $\overrightarrow{\operatorname{rot}}\vec E=-\frac{\partial\vec B}{\partial t}$, $\overrightarrow{\operatorname{rot}}\vec B=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}$.

### Q29

En prenant le rotationnel de la 3e équation et en utilisant les autres : $\Delta\vec E-\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}=\vec 0$.

### Q30

C'est l'**équation de d'Alembert**. Exemple : les ondes sonores (équation identique pour la surpression), les ondes sur une corde.

### Q31

En injectant $\vec E=E_0\cos(\omega t-kx)\vec u_y$ dans l'équation de propagation : $-k^2+\mu_0\varepsilon_0\omega^2=0$, donc $k=\frac{\omega}{c}$ avec $c=\frac1{\sqrt{\mu_0\varepsilon_0}}$.

### Q32

Oui : onde progressive selon $+\vec u_x$ (phase $\omega t-kx$).

### Q33

$\vec k=\frac{2\pi}{\lambda}\vec u_x$.

### Q34

Oui : l'amplitude ne dépend que de $x$ (et du temps) ; les plans d'onde sont les plans $x=$ cte.

### Q35

Polarisation **rectiligne** selon $\vec u_y$.

### Q36

De $\overrightarrow{\operatorname{rot}}\vec E=-\frac{\partial\vec B}{\partial t}$ : $-k\vec u_x\wedge E_y\vec u_y=-kE_y\vec u_z=\frac{\partial B_z}{\partial t}\vec u_z$... on obtient $\vec B$ selon $\vec u_z$ et $\vec k\wedge\vec E=\omega\vec B$ : $(\vec k,\vec E,\vec B)$ trièdre direct.

### Q37

$\vec B=\frac{\vec k\wedge\vec E}{\omega}=-\frac{E_0}{c}\cos(\omega t-kx)\vec u_z$.

### Q38

$\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}$, dirigé selon $+\vec u_x$ ; sa norme est une puissance surfacique en W·m$^{-2}$.

### Q39

$S=\frac{\lambda^2}{4\pi d^2}$ : la surface de la sphère de rayon $d$ croît en $d^2$, donc la puissance surfacique reçue décroît en $1/d^2$.

### Q40

$\lambda=\frac{3\cdot10^8}{8\cdot10^9}=3{,}75\cdot10^{-2}$ m. $\frac{P_r}{P_e}=\frac{\lambda^2}{4\pi d^2}G_eG_r=\frac{(3{,}75\cdot10^{-2})^2}{4\pi(5{,}6\cdot10^{10})^2}\times10^6\approx\frac{1{,}4\cdot10^{-3}}{4\pi\times3{,}1\cdot10^{21}}\times10^6\approx3{,}6\cdot10^{-20}$. Donc $P_r\approx10\times3{,}6\cdot10^{-20}\approx4\cdot10^{-19}$ W : puissance reçue extrêmement faible.

---

# Partie II — L'expérimentation

## II.1 — SuperCam

### Q41

$M(\mathrm{CO_2})=12+2\times16=44$ g·mol$^{-1}=44\cdot10^{-3}$ kg·mol$^{-1}$.

### Q42

$c=\sqrt{\frac{\gamma RT}{M}}=\sqrt{\frac{1{,}4\times8{,}31\times210}{44\cdot10^{-3}}}=\sqrt{\frac{2443}{0{,}044}}=\sqrt{5{,}55\cdot10^4}\approx235$ m·s$^{-1}\approx240$ m·s$^{-1}$ ✓ ($T=-63+273=210$ K).

### Q43

$\lambda=1067$ nm : domaine **infrarouge** (proche IR, au-delà de 780 nm).

### Q44

Quasi-monochromatique : le rayonnement est concentré autour d'une seule longueur d'onde (raie fine), avec une largeur spectrale très faible.

### Q45

Irradiance $I=\frac{E}{\tau\times S}$, $S=\pi(D/2)^2=\pi(2\cdot10^{-4})^2=1{,}26\cdot10^{-7}$ m². $I=\frac{15\cdot10^{-3}}{5\cdot10^{-9}\times1{,}26\cdot10^{-7}}=\frac{15\cdot10^{-3}}{6{,}3\cdot10^{-16}}\approx2{,}4\cdot10^{13}$ W·m$^{-2}=2{,}4\cdot10^9$ W·cm$^{-2}>1{,}0$ GW·cm$^{-2}$ : seuil dépassé, plasma créé. ✓

### Q46

Les niveaux d'énergie sont quantifiés et **propres à chaque espèce** : les écarts d'énergie (donc les longueurs d'onde émises) sont caractéristiques de l'atome/ion.

### Q47

$\Delta E=\frac{hc}{\lambda}=\frac{6{,}63\cdot10^{-34}\times3\cdot10^8}{423\cdot10^{-9}}=4{,}7\cdot10^{-19}$ J $=\frac{4{,}7\cdot10^{-19}}{1{,}602\cdot10^{-19}}\approx2{,}9$ eV. Sur le diagramme de Ca$^+$ (niveaux à −3,12 eV et 0) : transition depuis le niveau à −2,9 eV environ (niveau métastable 3d) vers le fondamental : la raie 423 nm correspond à la transition $4p\to3d$... (lecture du diagramme : écart ≈ 2,9 eV entre deux niveaux excités). Réponse : transition entre deux niveaux excités de Ca$^+$ d'écart ≈ 2,9 eV (lecture document 3).

### Q48

Oui si le spectre de la roche témoin présente les raies caractéristiques de Ca$^+$ (394, 397, 423, 443, 444, 446 nm) : comparaison avec le tableau 1.

### Q49

Conditions de Gauss : rayons paraxiaux (peu inclinés sur l'axe, proches de l'axe) et lentilles minces ; stigmatisme approché : tout rayon incident passant par un point objet a son image en un point image unique (approximatif ici).

### Q50

Schéma : L$_1$ divergente ($f_1'=-20$ mm), L$_2$ convergente ($f_2'=100$ mm), foyers confondus (afocal) ; faisceau parallèle de 3,0 mm élargi.

### Q51

Grandissement du doublet afocal : $G=\frac{f_2'}{f_1'}\cdot(-1)$... en taille : $\frac{D_{sortie}}{D_{entree}}=\frac{|f_2'|}{|f_1'|}=\frac{100}{20}=5$ : $D_{sortie}=15$ mm.

## II.2 — MOXIE

### Q52

Schéma : deux béchers reliés par un pont salin ; électrode Zn dans Zn$^{2+}$(aq), électrode Cu dans Cu$^{2+}$(aq), fils reliant les électrodes à un récepteur.

### Q53

Anode (oxydation) : $\mathrm{Zn(s)=Zn^{2+}(aq)+2e^-}$ ; cathode (réduction) : $\mathrm{Cu^{2+}(aq)+2e^-=Cu(s)}$.

### Q54

Dans les fils : électrons, du Zn (anode, −) vers le Cu (cathode, +).

### Q55

Dans le pont salin : ions (cations vers la cathode, anions vers l'anode) ; rôle : fermer le circuit et assurer l'électroneutralité des solutions.

### Q56

Le combustible est le réactif oxydé : **H$_2$(g)**.

### Q57

Anode : $\mathrm{H_2(g)+2OH^-... }$ — en milieu acide : $\mathrm{H_2(g)=2H^+(aq)+2e^-}$ ; cathode : $\mathrm{O_2(g)+4H^+(aq)+4e^-=2H_2O(l)}$.

### Q58

$E(\mathrm{H^+/H_2})=E^\circ+\frac{RT}{2F}\ln\frac{[H^+]^2}{p_{H_2}}$ ; $E(\mathrm{O_2/H_2O})=E^\circ+\frac{RT}{4F}\ln\left(p_{O_2}[H^+]^4\right)$.

### Q59

$f.e.m.=E_{cathode}-E_{anode}=E(\mathrm{O_2/H_2O})-E(\mathrm{H^+/H_2})$.

### Q60

Correspondance schéma SOFC : 1 = H$_2$(g), 2 = anode, 3 = électrons (circuit externe), 4 = YSZ (électrolyte), 5 = air (O$_2$), 6 = cathode, 7 = O$^{2-}$ (dans l'électrolyte), 8 = H$_2$O + H$_2$ restant / air appauvri (selon positions) — lecture du schéma.

### Q61

Cathode = pôle **positif** (réduction de O$_2$, potentiel le plus élevé).

### Q62

$n=\frac{1500}{2}=750$ mol. $V=\frac{nRT}{P}=\frac{750\times8{,}31\times293}{10^5}\approx\frac{1{,}8\cdot10^6}{10^5}\approx18$ m³ : volume énorme (18 000 L), d'où l'intérêt du stockage liquide/comprimé.

### Q63

$\mathrm{2H_2O(l)=2H_2(g)+O_2(g)}$.

### Q64

Bilan MOXIE : $\mathrm{CO_2(g)=CO(g)+\frac12O_2(g)}$ (électrolyse SOEC : CO$_2$ → CO + O$_2$ à la cathode... en fait $2\mathrm{CO_2}\to2\mathrm{CO}+\mathrm{O_2}$).

### Q65

Produire du dioxygène respirable (ou carburant) **in situ** à partir de l'atmosphère martienne, sans le transporter depuis la Terre.

### Q66

D'après le document 7, à haute température (800 °C) la part thermique $T\Delta S$ couvre une grande partie de $\Delta H$ : l'énergie **électrique** $\Delta G=\Delta H-T\Delta S$ nécessaire diminue : l'électrolyse à haute température demande moins d'électricité.

## II.3 — Ingenuity

### Q67

Vol stationnaire : $F=P=m g_{Mars}=1{,}8\times3{,}7\approx6{,}7$ N. $S=\pi R^2=\pi\times0{,}60^2\approx1{,}13$ m². $\rho_{Mars}\approx\frac{1{,}29}{100}\approx0{,}013$ kg·m$^{-3}$. $P=\sqrt{\frac{F^3}{2\rho S}}=\sqrt{\frac{6{,}7^3}{2\times0{,}013\times1{,}13}}=\sqrt{\frac{300}{0{,}029}}\approx\sqrt{10^4}\approx100$ W : ordre de grandeur **100 W** ✓.

### Q68

$2900$ tr/min $=\frac{2900\times2\pi}{60}\approx300$ rad·s$^{-1}$.

### Q69

$v=\omega R\approx300\times0{,}60=180$ m·s$^{-1}$.

### Q70

Avec $R=1$ m : $v=300$ m·s$^{-1}$, proche de la vitesse du son sur Mars (~240 m·s$^{-1}$) : risque d'ondes de choc, de traînée compressible, de vibrations : bout de pale supersonique.

### Q71

$J=2\times\frac{m R^2}{12}=\frac{0{,}1\times0{,}6^2}{6}=\frac{0{,}036}{6}=6\cdot10^{-3}$ kg·m².

### Q72

$L=J\omega\approx6\cdot10^{-3}\times300\approx1{,}8$ kg·m²·s$^{-1}$.

### Q73

Moment cinétique opposé : $-1{,}8$ kg·m²·s$^{-1}$ (vecteur opposé).

### Q74

Annuler le moment cinétique total (compensation du couple de réaction) : stabilité en rotation du drone.

---

# Partie III — Le retour (Sabatier, nickel)

### Q75

$\Delta_rH^\circ=\Delta_fH^\circ(\mathrm{CH_4})+2\Delta_fH^\circ(\mathrm{H_2O})-\Delta_fH^\circ(\mathrm{CO_2})-4\Delta_fH^\circ(\mathrm{H_2})=-75+2(-286)-(-394)-0=-165$ kJ·mol$^{-1}$.

### Q76

$\Delta_rH^\circ<0$ (exothermique) : par Van't Hoff, $K^\circ$ diminue quand $T$ augmente : déplacement dans le **sens inverse** (réactifs).

### Q77

Variation du nombre de moles gazeuses : $\Delta n_{gaz}=1+0-1-4=-4<0$. Augmenter $P$ déplace l'équilibre dans le sens de diminution de $n_{gaz}$ : **sens direct** (formation de CH$_4$ et H$_2$O).

### Q78

Maille CFC : 8 sommets × 1/8 + 6 faces × 1/2 = 1 + 3 = **4 atomes par maille**.

### Q79

En CFC, les atomes se touchent suivant la diagonale de face : $4R=a\sqrt2$, donc $R_{Ni}=\frac{a\sqrt2}{4}=\frac{a}{2\sqrt2}$.

### Q80

$\rho_{Ni}=\frac{4M_{Ni}}{N_A a^3}$ avec $M_{Ni}=58{,}7$ g/mol, $a=352$ pm $=3{,}52\cdot10^{-10}$ m : $\rho=\frac{4\times58{,}7\cdot10^{-3}}{6{,}02\cdot10^{23}\times(3{,}52\cdot10^{-10})^3}\approx\frac{0{,}235}{6{,}02\cdot10^{23}\times4{,}36\cdot10^{-29}}\approx\frac{0{,}235}{2{,}63\cdot10^{-5}}\approx8{,}9\cdot10^3$ kg·m$^{-3}\approx8{,}9$ g·cm$^{-3}$ ✓.
