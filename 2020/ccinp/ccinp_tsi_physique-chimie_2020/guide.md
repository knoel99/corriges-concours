# CCINP TSI — Physique-Chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux problèmes indépendants sur le hockey sur glace, 61 questions. **Problème 1 — Outils du joueur** : dynamique du palet propulsé sur plan incliné (force de propulsion ≈ 16,5 N pour égaler le record de 183,67 km/h), distance de freinage sur glace (2500 m), pendule pesant modélisant la crosse (période, intégrale première, portrait de phase), structure CFC du fer γ et insertion du carbone (durcissement des aciers), diagramme E-pH du fer et protection des cages. **Problème 2 — La patinoire** : diagramme de phases de l'eau et formation de la glace sur un lac (équation de diffusion, profil quasi-stationnaire), écoulement laminaire du fluide réfrigérant dans le serpentin (Re, perte de charge, tube de Pitot), synthèse industrielle de l'éthylène glycol (thermochimie, choix de T et P), haut-parleur électrodynamique (forces de Laplace, couplage mécanique/électrique, impédance). Questions les plus accessibles : Q1–Q4, Q7, Q10, Q11–Q13, Q19–Q24, Q29–Q30, Q32–Q34, Q43–Q44, Q47, Q50–Q51, Q54–Q56. Durée : 4 h sur l'ensemble.

---

# Problème 1 — Outils utiles à la pratique du hockey

## Partie I — Mouvement du palet

### Q1

> [!INDICATION]
> Référentiel lié au sol de la patinoire ; justifier le caractère galiléen.

#### Solution

Référentiel terrestre, galiléen à notre échelle (durée courte, accélération du référentiel négligeable).

### Q2

> [!INDICATION]
> Poids, réaction normale du plan, force de propulsion de la crosse.

#### Solution

Schéma : $\vec P=m\vec g$ vertical, $\vec R_N$ perpendiculaire au plan, $\vec F$ selon $+Ox$.

### Q3

> [!INDICATION]
> PFD projeté sur $Ox$.

#### Solution

$F-mg\sin\alpha=ma$ → $F=m(a+g\sin\alpha)$.

### Q4

> [!INDICATION]
> $v=a\,t$ ; $v_{record}=183{,}67$ km/h ≈ 51 m/s ≈ 50 m/s.

#### Solution

$a=100$ m/s² ; $F=0{,}160\times(100+10\times0{,}342)=16{,}5$ N.

### Q5

> [!INDICATION]
> Composante du poids selon $Ox$ ; rôle de $\vec R_N$.

#### Solution

Poids : résistant ($-mg\sin\alpha$) ; $\vec R_N$ : sans effet selon $Ox$.

### Q6

> [!INDICATION]
> $\ddot x=-g\sin\alpha$ ; conditions initiales $x(0)=0$, $\dot x(0)=v_0$.

#### Solution

$x(t)=v_0t-\frac12g\sin\alpha\,t^2$.

### Q7

> [!INDICATION]
> Annuler $\dot x$ ; éliminer le temps.

#### Solution

$d=\frac{v_0^2}{2g\sin\alpha}$.

### Q8

> [!INDICATION]
> Le travail dépend-il du chemin parcouru ?

#### Solution

Non conservatives (travail résistant sur tout parcours).

### Q9

> [!INDICATION]
> Plan horizontal : $R_N=mg$, $R_T=-f_dR_N$.

#### Solution

$W(R_T)=-f_dmgd$.

### Q10

> [!INDICATION]
> TEC : $W(R_T)=\Delta E_c$.

#### Solution

$d=\frac{v_0^2}{2f_dg}=\frac{2500}{1}=2500$ m ≈ 42 patinoires de 60 m.

## Partie II — La crosse (pendule pesant)

### Q11

> [!INDICATION]
> $J\ddot\theta=\sum\mathcal M_z$ ; moment du poids.

#### Solution

$J\ddot\theta+MGG\sin\theta=0$.

### Q12

> [!INDICATION]
> $\sin\theta\approx\theta$ pour les faibles amplitudes.

#### Solution

$J\ddot\theta+MGG\theta=0$ (2).

### Q13

> [!INDICATION]
> Oscillateur harmonique de pulsation $\omega_0$.

#### Solution

$T=2\pi\sqrt{\frac{J}{MGG}}$.

### Q14

> [!INDICATION]
> Multiplier (1) par $\dot\theta$ et intégrer.

#### Solution

$\frac12J\dot\theta^2+MGG(1-\cos\theta)=\text{cste}$ (3).

### Q15

> [!INDICATION]
> Reconnaître $E_c$ et $E_p$ ; vérifier les unités.

#### Solution

Énergie cinétique de rotation + énergie potentielle de pesanteur ; kg·m²·s⁻² = J et N·m = J.

### Q16

> [!INDICATION]
> Courbes fermées autour de l'origine.

#### Solution

Mouvement **pendulaire** (oscillations).

### Q17

> [!INDICATION]
> Les trajectoires s'éloignent du cercle : amplitude pas toujours faible.

#### Solution

Hypothèse « petites oscillations » discutable loin de l'origine ; frottements bien négligeables (trajectoires fermées).

### Q18

> [!INDICATION]
> Ajouter un frottement visqueux $-h\dot\theta$.

#### Solution

$J\ddot\theta+h\dot\theta+MGG\sin\theta=0$ → portrait en spirale convergeant vers l'origine.

## Partie III — Matériaux des cages

### Q19

> [!INDICATION]
> $Z=26$, $A=56$.

#### Solution

26 protons, 30 neutrons, 26 électrons.

### Q20

> [!INDICATION]
> Klechkowski, Pauli, Hund.

#### Solution

$1s^22s^22p^63s^23p^63d^64s^2$.

### Q21

> [!INDICATION]
> Changement de structure cristalline à l'état solide.

#### Solution

Transformation **allotropique** (fer α CC → fer γ CFC).

### Q22

> [!INDICATION]
> Sommets et faces.

#### Solution

$N=8\times\frac18+6\times\frac12=4$.

### Q23

> [!INDICATION]
> $\rho=\frac{NM}{N_Aa^3}$.

#### Solution

$a=\left(\frac{4\times56}{6{,}0\cdot10^{23}\times7{,}6}\right)^{1/3}\approx3{,}7\cdot10^{-8}$ cm $=3{,}7\cdot10^{-10}$ m (≈ 3,9·10⁻¹⁰ m avec ρ = 7,9).

### Q24

> [!INDICATION]
> Contact suivant la diagonale de face : $4R=a\sqrt2$.

#### Solution

$R=\frac{a\sqrt2}{4}\approx1{,}3\cdot10^{-10}$ m.

### Q25

> [!INDICATION]
> Sites octaédriques d'une CFC.

#### Solution

Centre de la maille + milieux des 12 arêtes (croix rouges).

### Q26

> [!INDICATION]
> $r_{max}=\frac a2-R=R(\sqrt2-1)$.

#### Solution

$r_{max}\approx0{,}41\times1{,}3\cdot10^{-10}\approx5{,}4\cdot10^{-11}$ m $=0{,}054$ nm.

### Q27

> [!INDICATION]
> Comparer $r_C=0{,}077$ nm à $r_{max}$.

#### Solution

C plus gros que le site : déformation locale de la maille, blocage des dislocations → **durcissement** de l'acier.

### Q28

> [!INDICATION]
> $E^\circ$ décroît de Fe$^{3+}$/Fe$^{2+}$ (+0,77 V) à Fe$^{2+}$/Fe (−0,44 V) ; hydroxydes à pH élevé.

#### Solution

A=Fe$^{3+}$, B=Fe$^{2+}$, C=Fe, D=Fe(OH)$_3$, E=Fe(OH)$_2$.

### Q29

> [!INDICATION]
> Lecture de l'ordonnée de la frontière B/C.

#### Solution

$E^\circ(B/C)=-0{,}44$ V.

### Q30

> [!INDICATION]
> $K_{s1}=[Fe^{2+}][HO^-]^2$ à la frontière, $[Fe^{2+}]=0{,}1$ mol/L.

#### Solution

$[HO^-]=10^{-7}$ → pOH 7 → **pH 7**.

### Q31

> [!INDICATION]
> Document 2 (alliage Fe-C plus résistant, recyclable) + figure 5 (corrosion du fer).

#### Solution

Acier : meilleure résistance mécanique (chocs), moins de corrosion. Peinture : barrière contre O$_2$/H$_2$O → pas de rouille.

---

# Problème 2 — Étude de la patinoire

## Partie I — Glace naturelle

### Q32

> [!INDICATION]
> Lire le diagramme (P,T) ; frontière solide-liquide à pente négative.

#### Solution

Domaines solide (haut gauche), liquide (centre), vapeur (bas droite) ; A = point triple, B = point critique.

### Q33

> [!INDICATION]
> Pente négative de la frontière solide-liquide + forte pression sous la lame.

#### Solution

La pression du patin abaisse le point de fusion → couche d'eau liquide (lubrification) ; le frottement aide.

### Q34

> [!INDICATION]
> Les trois modes du cours.

#### Solution

Conduction, convection, rayonnement.

### Q35

> [!INDICATION]
> Loi de Fourier en 1D.

#### Solution

$\vec j_{th}=-\lambda\frac{\partial T}{\partial x}\vec u_x$.

### Q36

> [!INDICATION]
> Bilan d'énergie sur $S\times dx$, régime sans source.

#### Solution

$\rho c\frac{\partial T}{\partial t}=-\frac{\partial j_x}{\partial x}$.

### Q37

> [!INDICATION]
> Combiner Q36 et Fourier.

#### Solution

$\rho c\frac{\partial T}{\partial t}=\lambda\frac{\partial^2T}{\partial x^2}$.

### Q38

> [!INDICATION]
> Quasi-stationnaire : profil affine en $x$ ; conditions aux limites en $x=0$ et $x=L$.

#### Solution

$T(x,t)=T_s(t)+(T_E-T_s(t))\frac{x}{L(t)}$.

### Q39

> [!INDICATION]
> Continuité du flux en $x=0$ entre conduction (Fourier) et convection (Newton).

#### Solution

$L(t)=\frac{\lambda(T_E-T_s(t))}{h(T_s(t)-T_A)}$.

### Q40

> [!INDICATION]
> Lire L à 20 h sur la figure 8 ; comparer à 15 cm (document 4).

#### Solution

À $-10$ °C : L ≈ 15-20 cm ≥ 15 cm → **oui**, on peut jouer.

### Q41

> [!INDICATION]
> $L$ au dénominateur dans l'équation d'évolution ; comparer les courbes.

#### Solution

$dL/dt\propto1/L$ : formation de plus en plus lente (croissance en $\sqrt t$) ; $T_A$ plus basse → formation plus rapide.

### Q42

> [!INDICATION]
> Bilan d'interface à la solidification.

#### Solution

La **chaleur latente massique de solidification** $L_s$ (J/kg).

## Partie II — Patinoire artificielle

### Q43

> [!INDICATION]
> $D_v=vS$ avec $S=\pi d^2/4$.

#### Solution

$v=\frac{1{,}5\cdot10^{-3}}{\pi\times0{,}03^2}=0{,}53$ m/s.

### Q44

> [!INDICATION]
> $Re=\frac{vd\rho_f}{\eta}$ ; seuil 2000.

#### Solution

$Re=\frac{0{,}53\times0{,}060\times1100}{0{,}020}=1749<2000$ : **laminaire**.

### Q45

> [!INDICATION]
> Écoulement laminaire en conduite cylindrique.

#### Solution

Profil **parabolique** (Poiseuille) : nul aux parois, max au centre.

### Q46

> [!INDICATION]
> Conditions de Bernoulli ; entrée et sortie de même diamètre et altitude.

#### Solution

Stationnaire, incompressible, non visqueux, le long d'une ligne de courant ; $P_1-P_2=\rho_fg\Delta h$.

### Q47

> [!INDICATION]
> $P_2=P_1-\rho_fg\Delta h$ ; comparer à 90 % de $P_1$.

#### Solution

$P_2=2{,}97$ bar $=98{,}9\,\%$ de $P_1>90\,\%$ : refroidissement assuré.

### Q48

> [!INDICATION]
> Tube de Pitot : pression d'arrêt vs pression statique.

#### Solution

Tube coudé face au courant + tube droit latéral, reliés à un manomètre liquide : $v=\sqrt{2\Delta p/\rho_f}$. Problème : la perforation provoque une fuite du fluide.

## Partie III — Synthèse de l'éthylène glycol

### Q49

> [!INDICATION]
> Document 7 : dispersion dans les eaux de surface et souterraines.

#### Solution

Le **milieu aquatique** (eaux de surface et souterraines).

### Q50

> [!INDICATION]
> Loi de Hess.

#### Solution

$\Delta_rH^\circ=-392-(-51)-(-285)=-56$ kJ/mol.

### Q51

> [!INDICATION]
> Signe de $\Delta_rH^\circ$.

#### Solution

**Exothermique**.

### Q52

> [!INDICATION]
> Van't Hoff intégrée entre $T_1$ et $T_2$.

#### Solution

$K_2=K_1\exp\left[-\frac{\Delta_rH^\circ}{R}\left(\frac1{T_2}-\frac1{T_1}\right)\right]$.

### Q53

> [!INDICATION]
> $\Delta n_{gaz}=-1$ ; Le Chatelier ; rôles du catalyseur et de l'excès d'eau.

#### Solution

400 K = compromis cinétique ; 15 bar favorise le sens direct ($\Delta n_{gaz}=-1$) ; catalyseur = cinétique seule ; excès d'eau déplace l'équilibre dans le sens direct.

## Partie IV — Haut-parleur

### Q54

> [!INDICATION]
> Courant dans B radial → force de Laplace → membrane.

#### Solution

$i(t)$ dans la bobine + champ $B$ radial → $\vec F_L$ selon $z$ → membrane en mouvement → onde sonore de fréquence celle de $i(t)$.

### Q55

> [!INDICATION]
> $\vec F=\oint i\,d\vec\ell\wedge\vec B$ ; longueur totale $l=N\times2\pi a$.

#### Solution

$\vec F_L=2\pi NaB\,i\,\vec u_z$.

### Q56

> [!INDICATION]
> PFD selon $(Oz)$ : rappel, frottement, Laplace.

#### Solution

$m\ddot z+f\dot z+kz=2\pi NaBi$ (7).

### Q57

> [!INDICATION]
> Compensation des puissances Laplace et induite : $P_L+P_e=0$.

#### Solution

$e(t)=-2\pi NaB\,v(t)$ (convention de l'énoncé).

### Q58

> [!INDICATION]
> Circuit série : $u$, $R$, $L$, et la f.e.m. $e$.

#### Solution

Schéma : générateur $u$ — $R$ — $L$ — source $e(t)$.

### Q59

> [!INDICATION]
> Loi des mailles avec $e=-2\pi NaB\dot z$.

#### Solution

$u=Ri+L\frac{di}{dt}-2\pi NaB\dot z$ (8).

### Q60

> [!INDICATION]
> Notation complexe ; éliminer $Z$ entre (7) et (8).

#### Solution

$Z_{tot}=\frac UI=R+jL\omega+\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}=R+jL\omega+\frac{j\omega(2\pi NaB)^2}{k-m\omega^2+jf\omega}$.

### Q61

> [!INDICATION]
> Bande passante limitée de chaque HP (résonance, directivité).

#### Solution

Plusieurs HP (woofer/medium/tweeter) couvrent chacun une plage de fréquences ; ensemble = tout le spectre audible 20 Hz–20 kHz.

---

## Compléments de calcul détaillés

### Problème 1

- Q4 : $v_{record}=183{,}67/3{,}6=51{,}02$ m/s ; avec 50 m/s : $a=50/0{,}5=100$ m/s² ; $\sin20^\circ=0{,}342$ ; $F=0{,}160\times103{,}4=16{,}55$ N.
- Q7 : $d=\frac{v_0^2}{2g\sin\alpha}$ ; avec $v_0=50$ m/s : $d=\frac{2500}{2\times10\times0{,}342}=366$ m sur le plan incliné (sans frottement).
- Q10 : $d=\frac{50^2}{2\times0{,}050\times10}=\frac{2500}{1}=2500$ m ; $2500/60=41{,}7$ patinoires.
- Q13 : avec des valeurs usuelles ($J$, $M$, $G$), $T$ de l'ordre de la seconde.
- Q23 : $a^3=\frac{4\times56\cdot10^{-3}}{6{,}0\cdot10^{23}\times7600}=4{,}91\cdot10^{-29}$ m³ → $a=3{,}66\cdot10^{-10}$ m.
- Q24 : $R=\frac{3{,}66\cdot10^{-10}\times1{,}414}{4}=1{,}29\cdot10^{-10}$ m.
- Q26 : $r_{max}=R(\sqrt2-1)=1{,}29\cdot10^{-10}\times0{,}414=5{,}3\cdot10^{-11}$ m.
- Q30 : $K_{s1}=[Fe^{2+}][HO^-]^2=10^{-15}$ ; $[Fe^{2+}]=10^{-1}$ → $[HO^-]^2=10^{-14}$ → $[HO^-]=10^{-7}$ → pH $=14-7=7$.

### Problème 2

- Q39 : $\lambda\frac{T_E-T_s}{L}=h(T_s-T_A)$ → $L=\frac{\lambda(T_E-T_s)}{h(T_s-T_A)}$ ; numériquement $L$ croît comme $\sqrt t$.
- Q40 : figure 8 à 20 h : $T_A=-5$ °C → L≈10 cm (insuffisant) ; $-10$ °C → ≈17 cm ; $-15$ °C → ≈22 cm ; $-20$ °C → ≈25 cm (suffisant pour le jeu).
- Q43 : $S=\pi(0{,}060)^2/4=2{,}827\cdot10^{-3}$ m² ; $v=1{,}5\cdot10^{-3}/2{,}827\cdot10^{-3}=0{,}531$ m/s.
- Q44 : $Re=0{,}531\times0{,}060\times1100/0{,}020=1749$.
- Q47 : $\Delta p=\rho_fg\Delta h=1100\times10\times0{,}30=3300$ Pa ; $P_2=3{,}0\cdot10^5-3300=2{,}967\cdot10^5$ Pa ; rapport $98{,}9\,\%$.
- Q50 : $\Delta_rH^\circ=-392+51+285=-56$ kJ/mol.
- Q52 : exothermique ($\Delta_rH^\circ<0$) → $K$ **diminue** quand $T$ augmente : $K_2<K_1$ si $T_2>T_1$.
- Q55 : norme $F_L=N\times i\times2\pi a\times B=2\pi NaBi$.
- Q60 : le terme $\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}$ est la **résistance (impédance) motionnelle** : traduction électrique de la partie mécanique.

---

## Bilan

- Problème 1 : $F=m(a+g\sin\alpha)\approx16{,}5$ N ; $x(t)=v_0t-\frac12g\sin\alpha t^2$ ; $d=\frac{v_0^2}{2g\sin\alpha}$ ; avec frottement $d=\frac{v_0^2}{2f_dg}=2500$ m ; pendule : $J\ddot\theta+MGG\sin\theta=0$, $T=2\pi\sqrt{J/MGG}$, $E=\frac12J\dot\theta^2+MGG(1-\cos\theta)$ ; CFC : $N=4$, $a\approx3{,}7\cdot10^{-10}$ m, $R\approx1{,}3\cdot10^{-10}$ m, $r_{octa}=R(\sqrt2-1)\approx0{,}054$ nm $<r_C$ ; E-pH : $E^\circ(Fe^{2+}/Fe)=-0{,}44$ V, pH frontière Fe$^{2+}$/Fe(OH)$_2$ = 7.
- Problème 2 : eau : point triple A, point critique B, pente solide-liquide négative (lubrification du patin) ; diffusion $\rho c\partial_tT=\lambda\partial_x^2T$, quasi-stationnaire $T$ affine, $L=\lambda(T_E-T_s)/h(T_s-T_A)$, 15-25 cm en 20 h selon $T_A$ ; serpentin : $v=0{,}53$ m/s, $Re=1749$ laminaire, profil parabolique, $P_2=98{,}9\,\%P_1$, Pitot $v=\sqrt{2\Delta p/\rho}$; éthylène glycol : $\Delta_rH^\circ=-56$ kJ/mol, $K_2=K_1e^{-\frac{\Delta_rH^\circ}{R}(\frac1{T_2}-\frac1{T_1})}$, $P\uparrow$ et excès d'eau favorables ; haut-parleur : $\vec F_L=2\pi NaBi\vec u_z$, $m\ddot z+f\dot z+kz=2\pi NaBi$, $e=-2\pi NaBv$, $u=Ri+L\frac{di}{dt}-2\pi NaB\dot z$, $Z=R+jL\omega+\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}$.
- Pièges : poids résistant selon $Ox$ montant (Q5) ; $R_N=mg$ sur le plan horizontal (Q9) ; intégrale première = énergie (Q15) ; pente négative solide-liquide de l'eau (Q33) ; $\Delta n_{gaz}=-1$ (Q53) ; compensation des puissances Laplace/induite (Q57).

---

## Développements supplémentaires

### Problème 1 — palet et crosse

- Q4 : la vitesse record de 183,67 km/h vaut 51,0 m/s ; en prenant 50 m/s comme l'énoncé, $a=100$ m/s², ce qui est énorme (10 g) mais cohérent avec un impact de crosse très bref (0,5 s). La force de 16,5 N paraît faible, mais elle s'exerce sur une masse de seulement 160 g.
- Q7 : sur le plan incliné à 20°, sans frottement, le palet lancé à 50 m/s monterait de $d=\frac{2500}{2\times10\times0{,}342}\approx366$ m avant de s'arrêter, soit une dénivelée de $366\sin20^\circ\approx125$ m : l'inclinaison freine fortement le palet.
- Q10 : le coefficient caoutchouc/glace $f_d=0{,}050$ est très faible (glace = lubrifiée), d'où une distance de freinage de 2,5 km, soit environ 42 longueurs de patinoire : c'est ce qui rend les frappes à 50 m/s spectaculaires.
- Q14–Q15 : l'intégrale première s'obtient aussi par conservation de l'énergie mécanique (les seules forces sont le poids, conservative, et la liaison pivot parfaite) ; $\frac12J\dot\theta^2$ est l'énergie cinétique, $MGG(1-\cos\theta)$ l'énergie potentielle de pesanteur (nulle en $\theta=0$).
- Q16–Q18 : un portrait de phase révolutif (trajectoires non fermées, $\dot\theta$ de signe constant) correspondrait à une crosse qui tourne sur elle-même ; ici les trajectoires fermées confirment le régime pendulaire. Avec frottement, l'énergie mécanique diminue : les spirales convergent vers l'origine (équilibre stable).

### Problème 1 — matériaux

- Q22–Q24 : la compacité d'une CFC vaut $\frac{4\times\frac43\pi R^3}{a^3}=\frac{\pi}{3\sqrt2}\approx0{,}74$ (empilement compact). Le fer γ (austénite, CFC) est stable à haute température ; le fer α (CC, moins compact : 0,68) est stable à température ambiante.
- Q26–Q27 : le site octaédrique au centre de la maille CFC a pour « rayon de gorge » $r_{max}=R(\sqrt2-1)\approx0{,}054$ nm. Le carbone (0,077 nm) dépasse cette valeur : il s'insère en **dilatant** localement la maille, ce qui crée des contraintes internes qui bloquent le mouvement des dislocations → c'est le durcissement structural des aciers.
- Q28–Q30 : le diagramme E-pH du fer montre que Fe(s) est instable dans l'eau (domaine commun avec H$_2$) : il se corrode. La frontière Fe$^{2+}$/Fe(OH)$_2$ à pH 7 (calculée avec $K_{s1}=10^{-15}$ et $C_t=0{,}1$ mol/L) explique pourquoi la corrosion aqueuse produit d'abord Fe(OH)$_2$ en milieu neutre.

### Problème 2 — glace et écoulement

- Q32–Q33 : la pente négative de la courbe de fusion de l'eau (conséquence de la glace moins dense que l'eau liquide, $\rho_{glace}<\rho_{liquide}$) implique, d'après Clapeyron $\frac{dP}{dT}=\frac{L_f}{T(V_l-V_s)}<0$, qu'une pression élevée abaisse la température de fusion : sous la lame du patin (pression de plusieurs bars), la glace fond localement → film d'eau lubrifiant.
- Q36–Q39 : le bilan local s'écrit $\rho c S dx\frac{\partial T}{\partial t}=S j_x(x)-S j_x(x+dx)$, d'où $\rho c\partial_tT=-\partial_x j_x$. En quasi-stationnaire ($\partial_tT\approx0$), $j_x$ est uniforme et le profil de température est affine. La continuité du flux à l'interface (conduction dans la glace = convection dans l'air, loi de Newton) fixe $L(t)$ ; en intégrant le bilan à l'interface avec la chaleur latente de solidification, on trouve $L\propto\sqrt t$ : c'est la loi de Stefan, cohérente avec la figure 8 (croissance ralentie).
- Q40–Q41 : à 20 h, $T_A=-5$ °C donne ≈ 10 cm (trop juste), $-10$ °C ≈ 17 cm, $-20$ °C ≈ 25 cm : le seuil de 15 cm (document 4) est atteint pour $T_A\lesssim-10$ °C.
- Q46–Q48 : le théorème de Bernoulli s'applique hors couche limite, le long d'une ligne de courant, en régime stationnaire pour un fluide incompressible et parfait. La perte de charge $\Delta h=-0{,}30$ m correspond à $\Delta p=\rho_fg\times0{,}30=3300$ Pa, très faible devant 3 bar : la pompe n'a presque pas à lutter contre les pertes de charge linéaires du serpentin.
- Q48 : le tube de Pitot mesure $v=\sqrt{2g\Delta h_{liquide}\,(\rho_{liq}/\rho_f-1)}$ environ ; le problème pratique est la fuite au niveau du perçage et la perturbation de l'écoulement laminaire.

### Problème 2 — éthylène glycol et haut-parleur

- Q50–Q53 : $\Delta_rH^\circ=-56$ kJ/mol ; par Van't Hoff, $\ln K$ diminue quand $T$ augmente (exothermique) : chauffer défavorise la synthèse, d'où le choix de 400 K comme compromis avec la cinétique. La pression de 15 bar et l'excès d'eau déplacent l'équilibre vers la droite ($\Delta n_{gaz}=-1$). Le catalyseur ne change pas $K$ mais atteint l'équilibre plus vite.
- Q54–Q57 : le haut-parleur est un **transducteur électromécanique réversible** : la force de Laplace $F_L=2\pi NaBi$ met la membrane en mouvement, et réciproquement le mouvement dans le champ $B$ induit une f.e.m. $e=-2\pi NaBv$ qui s'oppose au courant (loi de Lenz) — c'est le couplage qui apparaît dans l'impédance motionnelle.
- Q60 : $Z=R+jL\omega+\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}$ ; à la résonance mécanique ($\omega_0=\sqrt{k/m}$), le terme motionnel est purement résistif et maximal : le haut-parleur absorbe alors le plus de puissance électrique et rayonne efficacement à sa fréquence de résonance.
- Q61 : un seul haut-parleur ne peut couvrir 20 Hz–20 kHz (membrane lourde = basses fréquences, membrane légère = hautes fréquences, directivité variable) : l'enceinte multi-haut-parleurs (2 ou 3 voies avec filtre répartiteur) restitue tout le spectre de manière homogène.
