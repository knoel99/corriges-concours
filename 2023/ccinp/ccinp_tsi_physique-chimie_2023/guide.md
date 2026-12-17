# CCINP TSI — Physique-Chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois parties indépendantes sur l'exploration martienne, 80 questions. **Partie I — Perseverance** : atterrissage (énergie cinétique, frottement fluide, vitesse limite $mg/h$), radar Doppler (bande Ka 30 GHz, $\lambda_0=1$ cm, $H=c\Delta t/2$), circuit RLC (régime pseudo-périodique, $f_0\approx10$ kHz, $Q=1$, résonance), ondes radio (équations de Maxwell, d'Alembert, $c=1/\sqrt{\mu_0\varepsilon_0}$, polarisation rectiligne, vecteur de Poynting, affaiblissement en $1/d^2$, $P_r\approx4\cdot10^{-19}$ W). **Partie II — Expérimentation** : SuperCam (célérité du son sur Mars ≈ 240 m/s, irradiance laser > seuil, lunette de Galilée renversée, grandissement 5), MOXIE (pile Zn/Cu, pile à combustible H$_2$/O$_2$, Nernst, électrolyse CO$_2$ à haute température), Ingenuity (Rankine-Froude $P=\sqrt{F^3/2\rho S}\approx100$ W, vitesse bout de pale ≈ 180 m/s, moment cinétique). **Partie III — Retour** : Sabatier (exothermique, $\Delta_rH^\circ=-165$ kJ/mol), maille CFC du nickel (4 atomes, $R=a/2\sqrt2$, $\rho\approx8{,}9$ g/cm³). Questions les plus accessibles : Q1–Q7, Q13–Q14, Q25–Q26, Q41–Q42, Q52–Q55, Q63, Q67, Q78–Q80. Durée : 4 h sur l'ensemble.

---

# Partie I — Perseverance

## I.1 — L'atterrissage

### Q1

> [!INDICATION]
> $E_c=\frac12mv^2$ en translation.

#### Solution

$E_c(A)=\frac12mv_A^2$.

### Q2

> [!INDICATION]
> $\Delta E_c=\frac12m(v_B^2-v_A^2)$.

#### Solution

$\Delta E_c=\frac12m(v_B^2-v_A^2)$.

### Q3

> [!INDICATION]
> Application numérique avec $m=3000$ kg, $v_A=420$, $v_B=160$ m/s.

#### Solution

$\Delta E_c\approx-2{,}3\cdot10^8$ J.

### Q4

> [!INDICATION]
> À réciter : $\Delta E_c=\sum W(\vec F)$.

#### Solution

Théorème de l'énergie cinétique.

### Q5

> [!INDICATION]
> $W(\vec P)=mg(z_A-z_B)$ (axe vers le haut) avec $z_A-z_B=3100$ m.

#### Solution

$W(\vec P)\approx3{,}4\cdot10^7$ J.

### Q6

> [!INDICATION]
> Signe du travail moteur/résistant.

#### Solution

Travail moteur (positif, la sonde descend).

### Q7

> [!INDICATION]
> TEC : $W(\vec f)=\Delta E_c-W(\vec P)$.

#### Solution

$W(\vec f)\approx-2{,}5\cdot10^8$ J.

### Q8

> [!INDICATION]
> $|W(\vec f)|\approx f\,\Delta z$ avec $\Delta z=3100$ m.

#### Solution

$f\gtrsim8\cdot10^4$ N (ordre $10^5$ N).

### Q9

> [!INDICATION]
> Schéma : axe $(Oz)$ vers le bas, poids vers le bas, frottement vers le haut.

#### Solution

Schéma avec $\vec P=m\vec g$ et $\vec f=-h\vec v$.

### Q10

> [!INDICATION]
> Chute libre = seule force : le poids.

#### Solution

Non (frottement fluide présent).

### Q11

> [!INDICATION]
> PFD selon $(Oz)$ : $m\frac{dv}{dt}=mg-hv$.

> [!METHODE]
> Forme $\frac{dv}{dt}+Av=B$ avec $A=\frac hm$, $B=g$.

#### Solution

$\frac{dv}{dt}+\frac hm v=g$.

### Q12

> [!INDICATION]
> Régime permanent : $\frac{dv}{dt}=0$.

#### Solution

$v_\ell=\frac{g}{A}=\frac{mg}{h}$.

### Q13

> [!INDICATION]
> $\lambda_0=\frac c f$.

#### Solution

$\lambda_0=1{,}0$ cm.

### Q14

> [!INDICATION]
> Aller-retour : la distance parcourue est $2H$.

#### Solution

$H=\frac{c\Delta t}{2}$.

### Q15

> [!INDICATION]
> $\Delta t=\frac{2H}{c}$ avec $H\approx7{,}5$ km.

#### Solution

$\Delta t\approx5\cdot10^{-5}$ s $=50$ µs.

## I.2 — La communication

### Q16

> [!INDICATION]
> Continuité de $u_C$ (condensateur) et de $i$ (bobine) à la fermeture.

#### Solution

$u_C(0^+)=0$, $i(0^+)=0$.

### Q17

> [!INDICATION]
> Maille : $E=Ri+L\frac{di}{dt}+u_C$, $i=C\frac{du_C}{dt}$.

#### Solution

$LC u_C''+RC u_C'+u_C=E$.

### Q18

> [!INDICATION]
> Identifier avec $u''+\frac{\omega_0}{Q}u'+\omega_0^2u=\omega_0^2E$.

#### Solution

$\omega_0=\frac1{\sqrt{LC}}$, $Q=\frac1R\sqrt{\frac LR}$.

### Q19

> [!INDICATION]
> $f_0=\frac{\omega_0}{2\pi}$ avec $\pi\approx3$, 1 chiffre significatif.

#### Solution

$f_0\approx10$ kHz.

### Q20

> [!INDICATION]
> $Q=\frac1R\sqrt{\frac LR}=1$ ; régime si $Q>\frac12$.

#### Solution

$Q=1$ : pseudo-périodique.

### Q21

> [!INDICATION]
> Somme des impédances en série.

#### Solution

$Z_{eq}=R+j(L\omega-\frac1{C\omega})$.

### Q22

> [!INDICATION]
> Notation complexe : $\underline E=E$, $\underline I=Ie^{j\varphi}$.

#### Solution

$\underline E=E$, $\underline I=Ie^{j\varphi}$.

### Q23

> [!INDICATION]
> $I=\frac{|\underline E|}{|Z_{eq}|}$.

#### Solution

$I=\frac{E}{\sqrt{R^2+(L\omega-\frac1{C\omega})^2}}$.

### Q24

> [!INDICATION]
> Maximum de $I$ = minimum de $|Z_{eq}|$ : résonance $\omega_0$.

#### Solution

$f=f_0$, $I_{max}=\frac ER$.

### Q25

> [!INDICATION]
> $\tau=\frac d c$ avec $d=3\cdot10^{11}$ m.

#### Solution

$\tau\approx10^3$ s ≈ 15–20 min.

### Q26

> [!INDICATION]
> 4000×2000 pixels × 32 bits.

#### Solution

32 Mo.

### Q27

> [!INDICATION]
> 24 images × 32 Mo, divisé par le débit 0,25 Mo/s.

#### Solution

$\approx3072$ s ≈ 51 min pour 1 s de vidéo.

### Q28

> [!INDICATION]
> Maxwell dans le vide, sans charges ni courants.

#### Solution

Les 4 équations avec $\rho=0$, $\vec j=\vec 0$.

### Q29

> [!INDICATION]
> Rotationnel de Maxwell-Faraday + les autres équations.

#### Solution

Équation de d'Alembert pour $\vec E$.

### Q30

> [!INDICATION]
> Nom de l'équation ; exemple non électromagnétique.

#### Solution

Équation de d'Alembert ; ex. : ondes sonores, corde vibrante.

### Q31

> [!INDICATION]
> Injecter l'onde dans l'équation de propagation.

#### Solution

$k=\frac\omega c$, $c=\frac1{\sqrt{\mu_0\varepsilon_0}}$.

### Q32

> [!INDICATION]
> Phase $\omega t-kx$ : progressive selon $+x$.

#### Solution

Progressive selon $+\vec u_x$.

### Q33

> [!INDICATION]
> $k=\frac{2\pi}{\lambda}$.

#### Solution

$\vec k=\frac{2\pi}{\lambda}\vec u_x$.

### Q34

> [!INDICATION]
> Amplitude ne dépendant que de $x$ : onde plane.

#### Solution

Oui, onde plane.

### Q35

> [!INDICATION]
> $\vec E$ selon une direction fixe.

#### Solution

Polarisation rectiligne selon $\vec u_y$.

### Q36

> [!INDICATION]
> Maxwell-Faraday en notation complexe : $\vec k\wedge\vec E=\omega\vec B$.

#### Solution

$(\vec k,\vec E,\vec B)$ direct.

### Q37

> [!INDICATION]
> $\vec B=\frac{\vec k\wedge\vec E}{\omega}$.

#### Solution

$\vec B=-\frac{E_0}{c}\cos(\omega t-kx)\vec u_z$.

### Q38

> [!INDICATION]
> $\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}$ ; unité W/m².

#### Solution

$\vec\Pi$ selon $+\vec u_x$.

### Q39

> [!INDICATION]
> $S=\frac{\lambda^2}{4\pi d^2}$ : surface de la sphère ~ $d^2$.

#### Solution

Affaiblissement géométrique en $1/d^2$.

### Q40

> [!INDICATION]
> $\lambda=\frac c{8\text{ GHz}}$, $d=5{,}6\cdot10^{10}$ m, $G_eG_r=10^6$.

#### Solution

$P_r\approx4\cdot10^{-19}$ W : très faible.

---

# Partie II — L'expérimentation

## II.1 — SuperCam

### Q41

> [!INDICATION]
> $M=12+2\times16$.

#### Solution

$M=44\cdot10^{-3}$ kg/mol.

### Q42

> [!INDICATION]
> $c=\sqrt{\gamma RT/M}$ avec $T=210$ K, $\gamma=1{,}4$.

#### Solution

$c\approx240$ m/s.

### Q43

> [!INDICATION]
> 1067 nm > 780 nm.

#### Solution

Infrarouge.

### Q44

> [!INDICATION]
> Raie très fine autour d'une longueur d'onde.

#### Solution

Définition de quasi-monochromatique.

### Q45

> [!INDICATION]
> $I=\frac{E}{\tau S}$ avec $S=\pi(D/2)^2$, $D=400$ µm ; comparer à 1 GW/cm².

#### Solution

$I\approx2{,}4\cdot10^9$ W/cm² > seuil : plasma créé.

### Q46

> [!INDICATION]
> Niveaux quantifiés propres à chaque espèce.

#### Solution

Spectres caractéristiques.

### Q47

> [!INDICATION]
> $\Delta E=\frac{hc}{\lambda}\approx2{,}9$ eV ; lecture du diagramme de Ca$^+$.

#### Solution

Transition entre deux niveaux excités d'écart ≈ 2,9 eV.

### Q48

> [!INDICATION]
> Comparer le spectre de la roche aux raies du tableau 1.

#### Solution

Oui si les raies de Ca$^+$ y figurent.

### Q49

> [!INDICATION]
> Rayons paraxiaux + lentilles minces ; stigmatisme = image ponctuelle d'un point objet.

#### Solution

Conditions de Gauss.

### Q50

> [!INDICATION]
> Schéma des deux lentilles, foyers confondus (afocal).

#### Solution

Marche du faisceau élargi.

### Q51

> [!INDICATION]
> Grandissement afocal $=\frac{|f_2'|}{|f_1'|}=5$.

#### Solution

$D_{sortie}=15$ mm.

## II.2 — MOXIE

### Q52

> [!INDICATION]
> Schéma de la pile Zn/Cu avec pont salin.

#### Solution

Schéma.

### Q53

> [!INDICATION]
> Anode = oxydation (Zn), cathode = réduction (Cu$^{2+}$).

#### Solution

$\mathrm{Zn=Zn^{2+}+2e^-}$ ; $\mathrm{Cu^{2+}+2e^-=Cu}$.

### Q54

> [!INDICATION]
> Les électrons vont de l'anode (−) vers la cathode (+).

#### Solution

Électrons, Zn → Cu.

### Q55

> [!INDICATION]
> Ions dans le pont salin ; rôle : fermeture du circuit + électroneutralité.

#### Solution

Ions ; pont salin.

### Q56

> [!INDICATION]
> Combustible = réactif oxydé = H$_2$.

#### Solution

H$_2$(g).

### Q57

> [!INDICATION]
> Couples H$^+$/H$_2$ et O$_2$/H$_2$O.

#### Solution

$\mathrm{H_2=2H^++2e^-}$ ; $\mathrm{O_2+4H^++4e^-=2H_2O}$.

### Q58

> [!INDICATION]
> Formule de Nernst avec activités.

#### Solution

$E=E^\circ+\frac{RT}{nF}\ln Q_r$.

### Q59

> [!INDICATION]
> $e=E_{cathode}-E_{anode}$.

#### Solution

$f.e.m.=E(\mathrm{O_2/H_2O})-E(\mathrm{H^+/H_2})$.

### Q60

> [!INDICATION]
> Lecture du schéma SOFC.

#### Solution

Correspondance des 8 éléments.

### Q61

> [!INDICATION]
> Cathode = réduction de O$_2$ = potentiel le plus haut.

#### Solution

Pôle positif.

### Q62

> [!INDICATION]
> $n=\frac m{2}$, $V=\frac{nRT}{P}$.

#### Solution

$n=750$ mol, $V\approx18$ m³.

### Q63

> [!INDICATION]
> Électrolyse de l'eau.

#### Solution

$\mathrm{2H_2O=2H_2+O_2}$.

### Q64

> [!INDICATION]
> Électrolyse de CO$_2$ (SOEC).

#### Solution

$\mathrm{2CO_2=2CO+O_2}$.

### Q65

> [!INDICATION]
> Produire O$_2$ sur place.

#### Solution

Respiration / carburant in situ.

### Q66

> [!INDICATION]
> Document 7 : à 800 °C, $T\Delta S$ couvre largement $\Delta H$, donc $\Delta G=\Delta H-T\Delta S$ (énergie électrique) est faible.

#### Solution

Haute température = moins d'électricité nécessaire.

## II.3 — Ingenuity

### Q67

> [!INDICATION]
> $F=mg$, $P=\sqrt{F^3/2\rho S}$, $\rho=1{,}29/100$, $S=\pi R^2$.

#### Solution

$P\approx100$ W.

### Q68

> [!INDICATION]
> 2900 tr/min en rad/s.

#### Solution

$\omega\approx300$ rad/s.

### Q69

> [!INDICATION]
> $v=\omega R$.

#### Solution

$v\approx180$ m/s.

### Q70

> [!INDICATION]
> Avec $R=1$ m : $v=\omega R=300$ m/s > $c_{son,Mars}\approx240$ m/s.

#### Solution

Bout de pale supersonique : ondes de choc, traînée élevée.

### Q71

> [!INDICATION]
> $J=2\times\frac{mR^2}{12}$ avec $m=0{,}1$ kg, $R=0{,}6$ m.

#### Solution

$J=6\cdot10^{-3}$ kg·m².

### Q72

> [!INDICATION]
> $L=J\omega$.

#### Solution

$L\approx1{,}8$ kg·m²/s.

### Q73

> [!INDICATION]
> Sens opposé : vecteur opposé.

#### Solution

$-1{,}8$ kg·m²/s.

### Q74

> [!INDICATION]
> Compensation du couple de réaction.

#### Solution

Stabilité en rotation (moment cinétique total nul).

---

# Partie III — Le retour

### Q75

> [!INDICATION]
> Loi de Hess avec le tableau de données.

#### Solution

$\Delta_rH^\circ=-165$ kJ/mol.

### Q76

> [!INDICATION]
> Van't Hoff, réaction exothermique.

#### Solution

$T\uparrow$ ⇒ équilibre en sens inverse.

### Q77

> [!INDICATION]
> $\Delta n_{gaz}=-4<0$ ; Le Chatelier sur la pression.

#### Solution

$P\uparrow$ ⇒ sens direct.

### Q78

> [!INDICATION]
> 8×1/8 + 6×1/2.

#### Solution

4 atomes/maille.

### Q79

> [!INDICATION]
> Contact suivant la diagonale de face : $4R=a\sqrt2$.

#### Solution

$R=\frac{a}{2\sqrt2}$.

### Q80

> [!INDICATION]
> $\rho=\frac{4M}{N_Aa^3}$.

#### Solution

$\rho\approx8{,}9$ g/cm³.

---

## Bilan

- Partie I : TEC + frottement fluide ($v_\ell=mg/h$) ; radar ($\lambda_0=c/f$, $H=c\Delta t/2$) ; RLC série ($\omega_0=1/\sqrt{LC}$, $Q=1$, $f_0\approx10$ kHz, résonance $I_{max}=E/R$) ; ondes EM (d'Alembert, $c=1/\sqrt{\mu_0\varepsilon_0}$, Poynting, perte en $1/d^2$).
- Partie II : son sur Mars ≈ 240 m/s ; laser (irradiance $I=E/(\tau S)>1$ GW/cm²) ; lunette afocale (grandissement 5) ; pile Zn/Cu et H$_2$/O$_2$ (Nernst, f.e.m.) ; électrolyse CO$_2$ à 800 °C (énergie électrique $\Delta G=\Delta H-T\Delta S$ réduite) ; Ingenuity ($P=\sqrt{F^3/2\rho S}\approx100$ W, bout de pale 180 m/s, $L=J\omega$).
- Partie III : Sabatier exothermique ($-165$ kJ/mol), $\Delta n_{gaz}=-4$ ; CFC : 4 atomes, $R=a/2\sqrt2$, $\rho\approx8{,}9$ g/cm³.
- Formules à retenir : $E_c=\frac12mv^2$ ; $v_\ell=\frac{mg}{h}$ ; $\omega_0=\frac1{\sqrt{LC}}$ ; $Q=\frac1R\sqrt{\frac LR}$ ; $c=\frac1{\sqrt{\mu_0\varepsilon_0}}$ ; $\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}$ ; $P=\sqrt{\frac{F^3}{2\rho S}}$ ; $J=\frac{mR^2}{12}$ ; $\rho=\frac{4M}{N_Aa^3}$.
- Pièges : signe du travail du poids selon l'axe choisi (Q5) ; continuité de $u_C$ et $i$ à la fermeture (Q16) ; $\Delta n_{gaz}=-4$ pour la pression (Q77) ; contact des atomes selon la diagonale de face en CFC (Q79).

---

## Compléments de calcul détaillés

### Partie I — Atterrissage : ordres de grandeur

- Q1 : $E_c(A)=\frac12\times3000\times420^2=2{,}646\cdot10^8$ J.
- Q2 : $E_c(B)=\frac12\times3000\times160^2=3{,}84\cdot10^7$ J, donc $\Delta E_c=3{,}84\cdot10^7-2{,}646\cdot10^8=-2{,}26\cdot10^8$ J.
- Q5 : $W(\vec P)=3000\times3{,}7\times3100\approx3{,}44\cdot10^7$ J (avec $g_{Mars}\approx3{,}7$ m/s²).
- Q7 : $W(\vec f)=\Delta E_c-W(\vec P)\approx-2{,}26\cdot10^8-3{,}44\cdot10^7\approx-2{,}6\cdot10^8$ J.
- Q8 : $f\approx\frac{2{,}6\cdot10^8}{3100}\approx8{,}4\cdot10^4$ N, soit environ $10^5$ N : la force de frottement domine largement le poids ($3{,}44\cdot10^7$ J contre $2{,}6\cdot10^8$ J d'énergie dissipée).
- Q12 : $v_\ell=\frac{mg}{h}$ ; numériquement $v_\ell\approx160$ m/s, cohérent avec la vitesse mesurée au début du freinage.
- Q15 : $H=\frac{3\cdot10^8\times5\cdot10^{-5}}{2}=7{,}5\cdot10^3$ m $=7{,}5$ km.
- Q19 : $f_0=\frac1{2\pi\sqrt{LC}}$ ; avec $\sqrt{LC}\approx1{,}6\cdot10^{-5}$ s et $\pi\approx3$, $f_0\approx10^4$ Hz $=10$ kHz.
- Q25 : $\tau=\frac{3\cdot10^{11}}{3\cdot10^8}=10^3$ s, soit environ 17 min (aller simple).
- Q26–Q27 : 4000×2000×32 bits $=2{,}56\cdot10^8$ bits $=32$ Mo ; 24 images $=768$ Mo ; à 0,25 Mo/s cela fait $768/0{,}25\approx3072$ s ≈ 51 min pour une seconde de vidéo : d'où la compression nécessaire.
- Q31 : en injectant $E=E_0\cos(\omega t-kx)$ dans $\frac{\partial^2E}{\partial x^2}=\frac1{c^2}\frac{\partial^2E}{\partial t^2}$, on obtient $k^2=\omega^2/c^2$, donc $c=\frac\omega k=\frac1{\sqrt{\mu_0\varepsilon_0}}$.
- Q40 : $\lambda=\frac{3\cdot10^8}{8\cdot10^9}=3{,}75\cdot10^{-2}$ m ; $P_r=P_eG_eG_r\frac{\lambda^2}{4\pi d^2}$ avec $d=5{,}6\cdot10^{10}$ m donne $P_r\approx4\cdot10^{-19}$ W, soit une puissance extrêmement faible à détecter.

### Partie II — SuperCam, MOXIE, Ingenuity

- Q42 : $c=\sqrt{\frac{1{,}4\times8{,}31\times210}{44\cdot10^{-3}}}\approx240$ m/s, nettement inférieure à 343 m/s sur Terre (air plus froid et plus léger).
- Q45 : $S=\pi(2\cdot10^{-4})^2\approx1{,}26\cdot10^{-7}$ m² ; $I=\frac{10^{-2}}{10^{-9}\times1{,}26\cdot10^{-7}}\approx7{,}9\cdot10^{13}$ W/m² $=7{,}9\cdot10^9$ W/cm², très supérieur au seuil de $10^9$ W/cm² : plasma créé.
- Q51 : $|\Gamma|=\frac{|f_2'|}{|f_1'|}=5$, donc $D_{sortie}=3\times5=15$ mm.
- Q58–Q59 : $E(\mathrm{H^+/H_2})=E^\circ+\frac{0{,}06}{2}\log\frac{[H^+]^2}{P_{H_2}}$ et $E(\mathrm{O_2/H_2O})=E^\circ+\frac{0{,}06}{4}\log\frac{P_{O_2}[H^+]^4}{1}$ ; f.e.m. $=E_{cathode}-E_{anode}\approx1{,}23$ V en conditions standard.
- Q62 : $n=\frac{1{,}5}{2}=0{,}75$... (masse 1,5 kg de H$_2$) — avec 1,5 kg : $n=750$ mol ; $V=\frac{750\times8{,}31\times300}{10^5}\approx18$ m³ à 300 K et 1 bar.
- Q66 : à 800 °C (1073 K), $T\Delta S$ pour la réduction du CO$_2$ dépasse $\Delta H$ en valeur absolue, donc l'apport électrique $\Delta G=\Delta H-T\Delta S$ devient faible, voire nul au-delà de la température d'inversion.
- Q67 : $F=1{,}8\times3{,}7\approx6{,}7$ N ; $S=\pi(0{,}6)^2\approx1{,}13$ m² ; $\rho=0{,}0129$ kg/m³ ; $P=\sqrt{\frac{6{,}7^3}{2\times0{,}0129\times1{,}13}}\approx100$ W.
- Q68–Q70 : $\omega=2900\times\frac{2\pi}{60}\approx304$ rad/s ; $v=\omega R\approx304\times0{,}6\approx182$ m/s, proche de $c_{son,Mars}\approx240$ m/s : le bout de pale frôle le régime transsonique.
- Q71–Q73 : $J=2\times\frac{0{,}1\times0{,}6^2}{12}=6\cdot10^{-3}$ kg·m² ; $L=J\omega\approx1{,}8$ kg·m²/s ; le second rotor tournant en sens inverse a un moment $-L$, la somme est nulle.

### Partie III — Sabatier et maille du nickel

- Q75 : $\Delta_rH^\circ=\Delta_fH^\circ(\mathrm{CH_4})+\Delta_fH^\circ(\mathrm{H_2O})-\Delta_fH^\circ(\mathrm{CO_2})-2\Delta_fH^\circ(\mathrm{H_2})=-75-242+394+0\approx-165$ kJ/mol (signe négatif : exothermique).
- Q76 : pour une réaction exothermique, augmenter $T$ déplace l'équilibre dans le sens endothermique, donc le sens inverse : rendement en CH$_4$ qui diminue.
- Q77 : $\Delta n_{gaz}=1-3=-2<0$ (ou $-4$ selon l'équation écrite avec 2 H$_2$O) ; augmenter la pression déplace l'équilibre dans le sens d'une diminution du nombre de moles de gaz, donc le sens direct.
- Q78 : 8 atomes de coin × 1/8 + 6 atomes de face × 1/2 = 1 + 3 = 4 atomes par maille.
- Q79 : dans une maille CFC, les atomes se touchent suivant la diagonale d'une face : $4R=a\sqrt2$, d'où $R=\frac{a\sqrt2}{4}=\frac{a}{2\sqrt2}$.
- Q80 : $\rho=\frac{4\times58{,}7\cdot10^{-3}}{6{,}02\cdot10^{23}\times(3{,}52\cdot10^{-10})^3}\approx8{,}9\cdot10^3$ kg/m³ $=8{,}9$ g/cm³, proche de la valeur tabulée du nickel.
