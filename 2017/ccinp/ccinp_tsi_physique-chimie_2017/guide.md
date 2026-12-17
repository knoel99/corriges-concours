# CCINP TSI — Physique-Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux parties sur le confort de la maison, 62 questions. **Partie I — Optimisation thermique** : conduction à travers un vitrage (loi de Fourier, profil affine de température, résistance thermique), comparaison simple/double vitrage air/argon, pompe à chaleur réversible (efficacité maximale ≈ 19,5) et bilan thermique transitoire de la pièce, comparaison poêle à bois / poêle à éthanol (thermochimie de la combustion). **Partie II — Équipements** : four à micro-ondes (ondes centimétriques, interférences Wi-Fi, cavité résonante et ondes stationnaires, épaisseur de peau), électrolyse au sel de la piscine (oxydoréduction, bilan de matière, dismutation, régulation du pH), filtre ADSL (passe-bas, fréquence de coupure, équivalent RC). Questions les plus accessibles : Q1–Q9, Q12–Q15, Q18–Q20, Q28–Q33, Q35–Q38, Q45–Q52, Q56, Q61. Durée : 4 h sur l'ensemble.

---

# Partie I — Optimisation thermique d'une pièce

## I.1 — Double vitrage

### Q1

> [!INDICATION]
> Loi de Fourier tridimensionnelle.

#### Solution

$\vec j_{th}=-\lambda\overrightarrow{\mathrm{grad}}T$.

### Q2

> [!INDICATION]
> Flux = densité surfacique × surface.

#### Solution

$\Phi(x)=j_{th}(x)S$.

### Q3

> [!INDICATION]
> Régime stationnaire : bilan sur une tranche, pas d'accumulation.

#### Solution

$\Phi(x)=\Phi(x+dx)$ : flux constant.

### Q4

> [!INDICATION]
> $\Phi=-\lambda S\frac{dT}{dx}=\text{cste}$.

#### Solution

$\frac{dT}{dx}$ constant : $T(x)$ affine.

### Q5

> [!INDICATION]
> Conditions aux limites $T(0)=T_0$, $T(e)=T_1$.

#### Solution

$T(x)=T_0-(T_0-T_1)\frac xe$.

### Q6

> [!INDICATION]
> Allure de la droite.

#### Solution

Segment de droite décroissant de $T_0$ à $T_1$.

### Q7

> [!INDICATION]
> $R_{th}=\frac{\Delta T}{\Phi}$.

#### Solution

$R_{th}=\frac{e}{\lambda_v S}$.

### Q8

> [!INDICATION]
> $S=6{,}0$ m², $e=4{,}0$ mm, $\lambda_v=1{,}0$.

#### Solution

$R_{th}=\frac{4{,}0\cdot10^{-3}}{6{,}0}=6{,}7\cdot10^{-4}$ K/W.

### Q9

> [!INDICATION]
> Comparer à $R=\rho L/S$.

#### Solution

$R_{th}=\frac{e}{\lambda S}$ analogue à $R=\frac{\rho L}{S}$ (mêmes dépendances géométriques).

### Q10

> [!INDICATION]
> Deux vitres + lame d'air en série.

#### Solution

$R_{tot}=\frac1S\left(\frac{2e}{\lambda_v}+\frac{e_{air}}{\lambda_{air}}\right)$.

### Q11

> [!INDICATION]
> $e_{air}=1{,}0$ cm, $\lambda_{air}=0{,}033$.

#### Solution

$R_{tot}=\frac{8{,}0\cdot10^{-3}+0{,}303}{6{,}0}\approx5{,}2\cdot10^{-2}$ K/W (≈ 78× le simple vitrage).

### Q12

> [!INDICATION]
> $^{40}_{18}$Ar.

#### Solution

18 protons, 22 neutrons, 18 électrons.

### Q13

> [!INDICATION]
> Klechkowski jusqu'à $Z=18$.

#### Solution

$1s^2\,2s^2\,2p^6\,3s^2\,3p^6$.

### Q14

> [!INDICATION]
> Dernière sous-couche remplie : 3p.

#### Solution

3ᵉ période, colonne 18.

### Q15

> [!INDICATION]
> Colonne 18.

#### Solution

**Gaz noble**.

### Q16

> [!INDICATION]
> Remplacer $\lambda_{air}$ par $\lambda_{ar}=0{,}020$.

#### Solution

$R_{tot}=\frac{8{,}0\cdot10^{-3}+0{,}50}{6{,}0}\approx8{,}5\cdot10^{-2}$ K/W.

### Q17

> [!INDICATION]
> Comparer les trois valeurs.

#### Solution

Simple $\ll$ double air < double argon : l'argon, moins conducteur, améliore l'isolation.

## I.2 — Pompe à chaleur

### Q18

> [!INDICATION]
> Schéma avec les signes algébriques reçus par le fluide.

#### Solution

$W>0$, $Q_F>0$ (reçu de l'extérieur), $Q_C<0$ (cédé à la maison).

### Q19

> [!INDICATION]
> Chaleur utile / travail dépensé.

#### Solution

$\varepsilon=\frac{-Q_C}{W}$.

### Q20

> [!INDICATION]
> Deux principes sur le cycle réversible ; $T_0=293$ K, $T_1=278$ K.

#### Solution

$\varepsilon_{max}=\frac{T_0}{T_0-T_1}=\frac{293}{15}\approx19{,}5$.

### Q21

> [!INDICATION]
> La pièce est plus chaude que l'extérieur.

#### Solution

$\delta Q'<0$ : perte de la maison, reçue par l'extérieur.

### Q22

> [!INDICATION]
> Analyse dimensionnelle.

#### Solution

$[a]=s^{-1}$.

### Q23

> [!INDICATION]
> $C\,dT=\delta Q'$.

#### Solution

$\frac{dT}{dt}+aT=aT_1$ ; $B=aT_1$.

### Q24

> [!INDICATION]
> Équation du 1ᵉʳ ordre, $T(0)=T_0$.

#### Solution

$T(t)=T_1+(T_0-T_1)e^{-at}$.

### Q25

> [!INDICATION]
> $T_f$ à $\Delta t=10800$ s ; utiliser $\ln(3/2)\approx0{,}41$.

#### Solution

$a=\frac{\ln(3/2)}{10800}\approx3{,}8\cdot10^{-5}$ s⁻¹.

### Q26

> [!INDICATION]
> Définition de la puissance.

#### Solution

$\delta W=P\,dt$.

### Q27

> [!INDICATION]
> Bilan : $C\frac{dT}{dt}=-Q_C/... + \delta Q'/dt = \varepsilon P - aC(T-T_1)$.

#### Solution

$\frac{dT}{dt}+aT=aT_1+\frac{\varepsilon P}{C}$.

## I.3 — Poêle à bois vs éthanol

### Q28

> [!INDICATION]
> Octets de C et O.

#### Solution

CO$_2$ : $\mathrm{O=C=O}$ ; H$_2$O : $\mathrm{H-O-H}$.

### Q29

> [!INDICATION]
> Combustion complète : CO$_2$ + H$_2$O vapeur ; équilibrer.

#### Solution

$\mathrm{C_2H_6O(l)}+3\mathrm{O_2(g)}=2\mathrm{CO_2(g)}+3\mathrm{H_2O(g)}$.

### Q30

> [!INDICATION]
> Loi de Hess avec le document 2.

#### Solution

$\Delta_rH^\circ=2(-400)+3(-200)-(-300)=-1100$ kJ/mol.

### Q31

> [!INDICATION]
> Document 1 : « production de chaleur ».

#### Solution

Réaction **exothermique**.

### Q32

> [!INDICATION]
> $PC=|\Delta_rH^\circ|/M$ avec $M=46$ g/mol.

#### Solution

$PC=\frac{1{,}1\cdot10^6}{46}=2{,}4\cdot10^4$ J/g $=24$ MJ/kg ≈ 25 MJ/kg.

### Q33

> [!INDICATION]
> Document 3 : PC en MJ/kg.

#### Solution

Éthanol (25 MJ/kg) > bois (16 MJ/kg).

### Q34

> [!INDICATION]
> 5 t de bois = 80 GJ pour 500 € ; éthanol : masse équivalente, volume (d=0,80), coût.

#### Solution

Éthanol : 3200 kg = 4000 L → 6000 € ≫ 500 € : pas d'économie.

---

# Partie II — Autres équipements de la maison

## II.1 — Four à micro-ondes

### Q35

> [!INDICATION]
> $\lambda=c/f$.

#### Solution

$\lambda=\frac{3{,}00\cdot10^8}{2{,}50\cdot10^9}=0{,}12$ m = 12 cm : ondes centimétriques.

### Q36

> [!INDICATION]
> Même gamme de fréquences → interférences.

#### Solution

**Interférences** ; Wi-Fi à ≈ 2,4 GHz.

### Q37

> [!INDICATION]
> Maxwell dans le vide, $\rho=0$, $\vec j=\vec 0$.

#### Solution

Les quatre équations.

### Q38

> [!INDICATION]
> Combiner les deux rotationnels.

#### Solution

$\Delta\vec E-\varepsilon_0\mu_0\partial_t^2\vec E=\vec 0$.

### Q39

> [!INDICATION]
> Injecter la forme proposée.

#### Solution

$E_0''+\left(\frac{\omega^2}{c^2}-k^2\right)E_0=0$.

### Q40

> [!INDICATION]
> Oscillations en $x$ si le coefficient est positif.

#### Solution

$\omega>kc$.

### Q41

> [!INDICATION]
> Conducteur parfait : $\vec E=\vec 0$ à l'intérieur ; continuité de la composante tangentielle.

#### Solution

$\vec E=\vec 0$ en $x=0$ et $x=d$.

### Q42

> [!INDICATION]
> Traduire pour $E_0(x)$.

#### Solution

$E_0(0)=E_0(d)=0$.

### Q43

> [!INDICATION]
> Sinus nul aux deux extrémités.

#### Solution

$E_0(x)=A\sin\frac{n\pi x}{d}$ ; $k^2=\frac{\omega^2}{c^2}-\left(\frac{n\pi}{d}\right)^2$.

### Q44

> [!INDICATION]
> $\omega=2\pi f$ ; puis $e=\delta\ln(10^4)$.

#### Solution

$\delta=\sqrt{2/(\omega\mu_0\sigma)}\approx2{,}3$ µm ; $e_{min}=9{,}2\,\delta\approx2{,}1\cdot10^{-5}$ m ≈ 20 µm.

## II.2 — Électrolyse au sel

### Q45

> [!INDICATION]
> Ce qui définit un élément chimique.

#### Solution

$Z=17$ (17 protons).

### Q46

> [!INDICATION]
> Définition usuelle.

#### Solution

Oxydant = espèce qui capte des électrons.

### Q47

> [!INDICATION]
> Oxydation des Cl$^-$ à l'anode (+).

#### Solution

$2\mathrm{Cl^-}=\mathrm{Cl_2}+2e^-$.

### Q48

> [!INDICATION]
> Réduction de l'eau en milieu basique à la cathode.

#### Solution

$2\mathrm{H_2O}+2e^-=\mathrm{H_2}+2\mathrm{HO^-}$.

### Q49

> [!INDICATION]
> Sommer les deux demi-équations.

#### Solution

$2\mathrm{H_2O}+2\mathrm{Cl^-}=\mathrm{H_2}+\mathrm{Cl_2}+2\mathrm{HO^-}$ ✓.

### Q50

> [!INDICATION]
> $n_e=It/F$ ; $n(\mathrm{Cl_2})=n_e/2$ ; $M(\mathrm{Cl_2})=71$ g/mol.

#### Solution

$n_e=0{,}56$ mol/h → $m=0{,}28\times71\approx19{,}9$ g/h ≈ 19 g/h ✓.

### Q51

> [!INDICATION]
> Somme des n.o. = charge de l'espèce.

#### Solution

Cl$_2$ : 0 ; ClO$^-$ : +I ; Cl$^-$ : −I.

### Q52

> [!INDICATION]
> Même élément oxydé et réduit.

#### Solution

**Dismutation**.

### Q53

> [!INDICATION]
> Pictogramme de danger.

#### Solution

Corrosif : gants + lunettes.

### Q54

> [!INDICATION]
> pH 8,2 > 7,6 → produit acide ; équations de dissolution données.

#### Solution

pH-moins = NaHSO$_4$ (HSO$_4^-$ acide) ; pH-plus = Na$_2$CO$_3$ (CO$_3^{2-}$ basique).

## II.3 — Filtre ADSL

### Q55

> [!INDICATION]
> Lire le document 7.

#### Solution

RA=RB=21 Ω, LA=LB (L1,L2, 500 spires), RC=RD≈2 Ω (L5,L6), C1 = condensateur. *Schéma figure 5 non extrait en texte.*

### Q56

> [!INDICATION]
> BF : bobine = fil ; HF : bobine = interrupteur ouvert, C = fil.

#### Solution

Passe-bas ; inchangé en charge 600 Ω.

### Q57

> [!INDICATION]
> Allure de l'affaiblissement d'insertion.

#### Solution

Oui : affaiblissement nul en BF, croissant en HF.

### Q58

> [!INDICATION]
> Lecture du diagramme de Bode à −3 dB.

#### Solution

$f_c\approx2\cdot10^4$-$3\cdot10^4$ Hz. *Figure 8 non extraite en texte.*

### Q59

> [!INDICATION]
> Comparer $f_c$ au spectre audio (< 4 kHz) et à l'ADSL (> 25 kHz).

#### Solution

$f_c$ bien placée entre les deux bandes.

### Q60

> [!INDICATION]
> Sortie = entrée filtrée.

#### Solution

Spectre identique en BF, hautes fréquences supprimées au-delà de $f_c$.

### Q61

> [!INDICATION]
> RC passe-bas : R série, C // sortie ; $f_c=1/2\pi RC$.

#### Solution

$R=\frac{1}{2\pi f_cC}\approx5{,}3$ kΩ pour $f_c=3\cdot10^4$ Hz, $C=1$ nF.

### Q62

> [!INDICATION]
> Ordre du filtre, pente de la coupure.

#### Solution

Filtre d'ordre supérieur : coupure plus raide, meilleure réjection que le RC (ordre 1, −20 dB/déc).

---

## Compléments de calcul détaillés

### Partie I

- Q8 : $R_{th}=4{,}0\cdot10^{-3}/(1{,}0\times6{,}0)=6{,}67\cdot10^{-4}$ K/W.
- Q11 : $2e/\lambda_v=8{,}0\cdot10^{-3}$ m²·K/W ; $e_{air}/\lambda_{air}=1{,}0\cdot10^{-2}/0{,}033=0{,}303$ ; somme 0,311 ; /6 = 5,18·10⁻² K/W. Rapport à Q8 : 0,0518/6,67e-4 ≈ 78.
- Q16 : $e_{air}/\lambda_{ar}=0{,}50$ ; somme 0,508 ; /6 = 8,47·10⁻² K/W.
- Q20 : $T_0=293{,}15$ K, $T_1=278{,}15$ K ; $\varepsilon_{max}=293/15=19{,}5$. Une PAC réelle (irréversibilités) aura $\varepsilon\approx3$-5.
- Q25 : $a=\ln(1{,}5)/10800=0{,}405/10800=3{,}75\cdot10^{-5}$ s⁻¹ (ordre de grandeur 10⁻⁵ s⁻¹ ; l'énoncé retient ensuite $a=10^{-3}$ USI).
- Q27 : avec $\varepsilon\approx19{,}5$ et $P=300$ W : terme source $\varepsilon P/C=19{,}5\times300/3{,}0\cdot10^5=1{,}95\cdot10^{-2}$ K/s.
- Q30 : $\Delta_rH^\circ=2\times(-4{,}0\cdot10^5)+3\times(-2{,}0\cdot10^5)-(-3{,}0\cdot10^5)=-8{,}0\cdot10^5-6{,}0\cdot10^5+3{,}0\cdot10^5=-1{,}1\cdot10^6$ J/mol.
- Q32 : $PC=1{,}1\cdot10^6/46=2{,}39\cdot10^4$ J/g = 23,9 MJ/kg (document 3 : 25 MJ/kg, écart d'arrondi).
- Q34 : bois : 5000 kg × 16 MJ/kg = 8,0·10⁴ MJ = 80 GJ pour 5×100 = 500 € (6,25 €/GJ). Éthanol : 80 GJ / 25 MJ/kg = 3200 kg ; V = 3200/0,80 = 4000 L ; coût = 4000×1,50 = 6000 € (75 €/GJ). L'éthanol est ≈ 12 fois plus cher à l'énergie utile.

### Partie II.1 — micro-ondes

- Q35 : λ = 3,00·10⁸/2,50·10⁹ = 0,120 m = 12 cm.
- Q44 : ω = 2π×2,50·10⁹ = 1,571·10¹⁰ rad/s ; ωμ₀σ = 1,571·10¹⁰ × 4π·10⁻⁷ × 2,0·10⁷ = 3,95·10¹¹ s⁻¹ ; δ = √(2/3,95·10¹¹) = √(5,07·10⁻¹²) = 2,25·10⁻⁶ m. $e_{min}=\delta\ln(10^4)=2{,}25\cdot10^{-6}\times9{,}21=2{,}07\cdot10^{-5}$ m ≈ 21 µm.

### Partie II.2 — électrolyse

- Q50 : n_e = 15×3600/96500 = 0,5596 mol ; n(Cl₂) = 0,2798 mol ; m = 0,2798×71 = 19,9 g/h. Les aides données (71/96500 ≈ 7,4·10⁻⁴ ; 71×96500 ≈ 6,9·10⁶) mènent au même ordre de grandeur.
- Q51 : dans ClO⁻, O est à −II et la somme vaut −I → Cl à +I.

### Partie II.3 — filtre ADSL

- Q61 : R = 1/(2π×3·10⁴×10⁻⁹) = 1/(1,885·10⁻⁴) = 5305 Ω ≈ 5,3 kΩ. Avec fc = 2·10⁴ Hz : R ≈ 8 kΩ. Toute valeur de quelques kΩ à quelques dizaines de kΩ est vraisemblable.

---

## Bilan

- Partie I : Fourier $\vec j=-\lambda\overrightarrow{\mathrm{grad}}T$, $\Phi=\text{cste}$ en stationnaire, $T$ affine, $R_{th}=e/\lambda S$ ; simple vitrage 6,7·10⁻⁴ K/W, double air 5,2·10⁻² K/W, double argon 8,5·10⁻² K/W ; PAC : $\varepsilon_{max}=T_0/(T_0-T_1)\approx19{,}5$ ; refroidissement $T(t)=T_1+(T_0-T_1)e^{-at}$, $a\approx3{,}8\cdot10^{-5}$ s⁻¹, $[a]=s^{-1}$ ; avec PAC : $\frac{dT}{dt}+aT=aT_1+\varepsilon P/C$ ; éthanol : combustion $\mathrm{C_2H_6O}+3\mathrm{O_2}=2\mathrm{CO_2}+3\mathrm{H_2O}$, $\Delta_rH^\circ=-1100$ kJ/mol, PC ≈ 24 MJ/kg, coût ×12 vs bois.
- Partie II : micro-ondes λ=12 cm, Wi-Fi 2,4 GHz (interférences), Maxwell vide → d'Alembert, cavité : $E_0=A\sin(n\pi x/d)$, $k^2=\omega^2/c^2-(n\pi/d)^2$, $E=0$ aux parois (conducteur parfait), épaisseur de peau Al δ≈2,3 µm, $e_{min}\approx20$ µm ; électrolyse : anode $2Cl^-=Cl_2+2e^-$, cathode $2H_2O+2e^-=H_2+2HO^-$, bilan $2H_2O+2Cl^-=H_2+Cl_2+2HO^-$, 19 g/h à 15 A, n.o. Cl : 0/+I/−I, dismutation, pH 8,2 → NaHSO₄ ; filtre ADSL passe-bas, $f_c\approx$ 20-30 kHz, RC : $R=1/2\pi f_cC\approx5{,}3$ kΩ, filtre document 7 d'ordre supérieur (coupure plus raide).
- Pièges : $Q_C<0$ (Q18) ; $\delta Q'<0$ reçu par l'extérieur (Q21) ; $a$ en s⁻¹ (Q22) ; $e^{-e/\delta}$ (Q44) ; $n(Cl_2)=n_e/2$ (Q50) ; pH 8,2 → produit acide (Q54) ; Q55, Q58 dépendent de figures non extraites en texte.

---

## Développements supplémentaires

- Q3–Q5 : en régime permanent, l'énergie interne de la tranche de verre ne varie pas : le flux entrant égale le flux sortant. Avec Fourier, $-\lambda S\,dT/dx=\Phi_0$ donne $T(x)=T_0-\frac{\Phi_0}{\lambda S}x$, et $\Phi_0=\frac{\lambda S(T_0-T_1)}{e}$, d'où le profil affine et la résistance thermique $R_{th}=\frac{e}{\lambda S}$.
- Q10–Q11 : le double vitrage ajoute une lame d'air immobile (convection négligeable) dont la résistance thermique domine largement celle des deux vitres ($\lambda_{air}\approx0{,}033\ll\lambda_v=1{,}0$) : c'est la lame d'air, pas le verre, qui isole. L'argon ($\lambda_{ar}=0{,}020<\lambda_{air}$) améliore encore.
- Q18–Q20 : sur un cycle, $W+Q_F+Q_C=0$ et, réversible, $Q_F/T_1+Q_C/T_0=0$ ; en éliminant $Q_F$ : $\varepsilon=\frac{-Q_C}{W}=\frac{T_0}{T_0-T_1}$. Numériquement 19,5 : chaque joule de travail « pompe » 19,5 J de chaleur dans la maison (le reste vient de l'air extérieur).
- Q23–Q27 : le modèle $T(t)=T_1+(T_0-T_1)e^{-at}$ est une relaxation exponentielle de constante de temps $1/a\approx7{,}4$ h (avec $a=3{,}8\cdot10^{-5}$ s⁻¹) ; avec la PAC en marche, le terme $\varepsilon P/C$ joue le rôle de chauffage et la température se stabilise quand pertes = apport : $T_{eq}=T_1+\frac{\varepsilon P}{aC}$.
- Q39–Q43 : l'équation $E_0''+(\omega^2/c^2-k^2)E_0=0$ admet des solutions sinusoïdales en $x$ seulement si $\omega>kc$ ; les conditions aux limites $E_0(0)=E_0(d)=0$ quantifient le vecteur d'onde transverse : $k_x=n\pi/d$, d'où les modes de la cavité (onde stationnaire selon $x$, progressive selon $z$).
- Q47–Q52 : le dichlore formé à l'anode réagit avec les ions HO⁻ produits à la cathode (réaction 7) : Cl₂ + 2HO⁻ = ClO⁻ + Cl⁻ + H₂O. Le chlore passe de n.o. 0 à +I (ClO⁻, oxydé) et −I (Cl⁻, réduit) : dismutation. L'ion hypochlorite ClO⁻ est le « chlore actif » désinfectant.
- Q54 : à pH 8,2, l'eau est trop basique (picotements des yeux) : NaHSO₄ apporte HSO₄⁻, acide du couple HSO₄⁻/SO₄²⁻, qui neutralise HO⁻ et fait baisser le pH. Na₂CO₃ (CO₃²⁻, base) sert à monter le pH.
- Q56–Q62 : en BF ($\omega\to0$), une bobine a une impédance $jL\omega\to0$ (fil) et un condensateur $1/jC\omega\to\infty$ (interrupteur ouvert) → $u_s=u_e$. En HF, c'est l'inverse → $u_s\to0$ : passe-bas. Le filtre Z-200FR, avec ses deux branches bobines + condensateurs, est d'ordre 2 ou plus : pente de coupure ≥ −40 dB/décade contre −20 dB/décade pour un RC simple.
