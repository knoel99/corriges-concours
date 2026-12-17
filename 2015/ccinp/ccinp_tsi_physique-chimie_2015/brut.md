# CCINP TSI — Physique-Chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un problème sur la vie dans l'Univers, 60 questions. **Partie I** : l'eau sur Mars (diagramme (P,T), point triple A et point critique B, glace dans le sol, sel = trace d'évaporation, structure CFC de NaCl), l'atmosphère (gaz parfait, loi de la statique des fluides $P(z)=P(0)e^{-\beta z}$ avec $\beta=Mg/RT$, effet de serre de Vénus), le champ magnétique terrestre (convection du noyau, mesure par expérience d'Œrsted : $B=\mu_0I/2\pi d$, compensation à 90°). **Partie II** : CO$_2$ et océans (dissolution exothermique, p$K_{A1}=6{,}3$, p$K_{A2}=10{,}3$, HCO$_3^-$ prédominant à pH 8,2, acidification → solubilité du CaCO$_3$ augmente), compression du CO$_2$ (cycle du piston, lois de Laplace $TV^{\gamma-1}=\text{cste}$, travail indiqué $w_i=C_pT_B(\tau^{(\gamma-1)/\gamma}-1)$, compresseur à 2 étages). **Partie III** : détection d'exoplanètes (trous d'Young : $I=2I_0(1+\cos(2\pi\delta/\lambda))$, interfrange $i=\lambda f'/a$, interféromètre de Bracewell à frange noire), prisme et goniomètre (lois de Descartes, déviation). Durée : 4 h.

---

# Partie I — L'eau liquide, condition de la vie

## I.A — Présence d'eau liquide sur Mars

### Q1

Domaine 1 : **solide** ; domaine 2 : **liquide** ; domaine 3 : **gaz** ; domaine 4 : **fluide supercritique** (au-delà du point critique).

### Q2

A = **point triple** (0,006 bar ; 273,15 K) ; B = **point critique** (220 bar ; 673,16 K).

### Q3

Essentiellement sous forme de **glace** (solide) dans le sol martien.

### Q4

Mars : $P\approx600$ Pa $=6\cdot10^{-3}$ bar et $T\in[173;273]$ K, donc sous la courbe de sublimation et sous le point triple : l'eau ne peut y exister à l'état liquide, seulement solide ou vapeur ; l'hypothèse glace est validée.

### Q5

L'évaporation d'eaux salées (marais salants, lagunes) laisse des **dépôts de sel** au fond.

### Q6

Chlore $^{35}_{17}$Cl : 17 protons, $35-17=18$ neutrons, 17 électrons.

### Q7

$1s^2\,2s^2\,2p^6\,3s^2\,3p^5$.

### Q8

Cl$^-$ (il manque 1 électron pour l'octet : $3s^23p^6$).

### Q9

Maille CFC de Cl$^-$ : $8\times\frac18+6\times\frac12=4$ ions Cl$^-$ ; Na$^+$ au centre et au milieu des 12 arêtes : $1+12\times\frac14=4$ ions Na$^+$.

### Q10

Formule : **NaCl** (autant de Na$^+$ que de Cl$^-$).

### Q11

Électroneutralité : Na$^+$ (charge +e). Famille des **alcalins** (colonne 1).

### Q12

Non : une seule donnée $a$ ne suffit pas ; il faudrait aussi la condition de contact anion-cation (ex. $a=2(r_{Cl^-}+r_{Na^+})$ le long d'une arête) pour séparer les deux rayons.

## I.B — L'atmosphère

### Q13

Deux raisons : (1) effet de serre maintenant une température compatible avec l'eau liquide ; (2) protection contre les rayonnements UV (couche d'ozone) et les météorites.

### Q14

$PV=nRT$ (P en Pa, V en m³, n en mol, T en K, R = 8,31 J/mol/K) ; $\rho=\frac{PM}{RT}$.

### Q15

Statique des fluides : $\frac{dP}{dz}=-\rho g=-\frac{PMg}{RT}$ → $P(z)=P(0)e^{-\beta z}$ avec $\beta=\frac{Mg}{RT}$, en m⁻¹.

### Q16

Non justifié : la température varie fortement (de −60 °C à +15 °C sur 10 km). On aurait pu adopter un modèle à **gradient thermique constant** ($T(z)=T_0-\Gamma z$).

### Q17

Vénus est plus proche du Soleil que Mercure... non : Mercure 0,30-0,47 UA à −170/430 °C sans atmosphère ; Vénus 0,72 UA à 470 °C avec 96 % de CO$_2$ : la concentration en CO$_2$ provoque un **effet de serre** intense.

## I.C — Le champ magnétique

### Q18

**Convection** (mouvement du fer liquide) + conduction.

### Q19

Changement d'état (solidification) : libération de **chaleur latente** (enthalpie de changement d'état).

### Q20

Vénus n'a pas de noyau externe liquide en convection (rotation très lente, refroidissement différent) → pas d'effet dynamo → champ magnétique quasi nul.

### Q21

Coordonnées cylindriques $(r,\theta,z)$ autour du fil ; invariances par translation selon $z$ et rotation autour de l'axe → $\vec B=B(r)\vec u_\theta$.

### Q22

Ampère sur un cercle de rayon $r$ : $B\,2\pi r=\mu_0I$ → $B=\frac{\mu_0I}{2\pi r}$.

### Q23

$B=\frac{4\pi\cdot10^{-7}\times1}{2\pi\times0{,}02}=10^{-5}$ T $=10$ µT.

### Q24

Le teslamètre a une sensibilité minimale de 0,1 mT = 100 µT, supérieure au champ terrestre (~20-50 µT) : il ne peut pas le mesurer directement.

### Q25

Expérience d'Œrsted : placer le fil horizontal, perpendiculaire à l'aiguille aimantée (qui s'aligne sur le champ terrestre horizontal) ; faire passer un courant $I$ tel que le champ du fil, perpendiculaire, compense le champ terrestre : l'aiguille tourne de 90°. Alors $B_T=\frac{\mu_0I}{2\pi d}$.

### Q26

Schéma : fil selon une direction, aiguille initialement alignée sur $B_T$, déviation de 90° quand $B_{fil}=B_T$.

### Q27

Mesurer l'intensité $I$ (ampèremètre) et la distance $d$ fil-aiguille ; en déduire $B_T=\mu_0I/2\pi d$.

### Q28

$I$ de quelques ampères (2-5 A, limite 5 A) et $d$ de quelques cm : $B_{fil}\approx\frac{2\cdot10^{-7}\times3}{0{,}03}=20$ µT, ordre de grandeur du champ terrestre horizontal à Paris (~20 µT).

---

# Partie II — Maintien d'une atmosphère terrestre propice à la vie

## II.A — CO$_2$ et organismes calcaires

### Q29

La concentration en CO$_2$ est limitée par sa **dissolution dans les océans** (et la photosynthèse).

### Q30

Van't Hoff : $\frac{d\ln K}{dT}=\frac{\Delta_rH^\circ}{RT^2}$.

### Q31

Dissolution exothermique ($\Delta_rH^\circ<0$) : $K$ diminue quand $T$ augmente → favorisée dans les bassins à **température faible** (froids).

### Q32

Réchauffement → océans moins froids → moins de CO$_2$ dissous → plus de CO$_2$ atmosphérique → effet de serre renforcé : **rétroaction positive**. Accord avec la figure 8 : le rapport océan/atmosphère diminue avec le temps.

### Q33

**Vénus** (effet de serre catastrophique, 470 °C en surface).

### Q34

Diagramme de prédominance : H$_2$CO$_3$ pour pH < 6,3 ; HCO$_3^-$ pour 6,3 < pH < 10,3 ; CO$_3^{2-}$ pour pH > 10,3 (deux paliers horizontaux aux p$K_A$).

### Q35

À pH 8,1-8,3, c'est **HCO$_3^-$** qui prédomine. Demi-équation : $\mathrm{CO_2,H_2O + H_2O = HCO_3^- + H_3O^+}$ (libère H$_3$O$^+$ → pH diminue).

### Q36

Augmentation de CO$_2$ dissous → pH diminue → d'après le graphe, $p_S$ **augmente** donc la solubilité $s$ du CaCO$_3$ **augmente** : le calcaire des organismes se dissout → danger pour eux.

## II.B — Compression du CO$_2$

### Q37

A→B : **admission** (système ouvert, clapet d'admission ouvert, échappement fermé, piston recule). B→C : **compression** (système fermé, deux clapets fermés, piston avance). C→D : **échappement** (ouvert, clapet d'échappement ouvert, admission fermé, piston avance).

### Q38

B→C : système fermé, calorifugé (adiabatique), réversible → lois de Laplace applicables : $PV^\gamma=\text{cste}$.

### Q39

Loi de Laplace : $TV^{\gamma-1}=\text{cste}$ → $T_C=T_B\left(\frac{V_B}{V_C}\right)^{\gamma-1}=T_B\,\tau^{\gamma-1}$ avec $\tau=\frac{V_B}{V_C}$ taux de compression.

### Q40

Travail indiqué : $W_i=\oint P\,dV$ (aire du cycle). Sur A→B et C→D (isobares d'écoulement à travers les clapets idéaux), le travail indiqué est nul.

### Q41

Premier principe en écoulement stationnaire : $\Delta h+\Delta e_c+\Delta e_p=w_i+q$. En négligeant $e_c$, $e_p$ et avec $q=0$ (adiabatique) sur le cycle : $w_i=\frac{\gamma R T_B}{\gamma-1}\left(\tau^{(\gamma-1)/\gamma}-1\right)=C_pT_B\left(\tau^{(\gamma-1)/\gamma}-1\right)$ par unité de masse.

### Q42

Après refroidissement intermédiaire isobare, $T_{C'}=T_B$ (retour à la température initiale).

### Q43

$w_{B'E}=C_pT_B\left[\left(\frac{P_{Jf}}{P_I}\right)^{(\gamma-1)/\gamma}-1\right]$ ; $w_{FG}=C_pT_B\left[\left(\frac{P_J}{P_{Jf}}\right)^{(\gamma-1)/\gamma}-1\right]$.

### Q44

$w_{tot}=C_pT_B\left[\left(\frac{P_{Jf}}{P_I}\right)^{(\gamma-1)/\gamma}+\left(\frac{P_J}{P_{Jf}}\right)^{(\gamma-1)/\gamma}-2\right]$.

### Q45

Le cycle à 2 étages (avec refroidissement intermédiaire) se rapproche de la compression **isotherme** (pointillés) : l'aire du cycle, donc le travail fourni pour le même taux de compression global, est plus faible.

### Q46

$T_{sortie}=T_B\,\tau^{(\gamma-1)/\gamma}$ ; à 2 étages, chaque $\tau$ est plus petit → $T_e$ plus faible. Avantage : moins d'échauffement, matériaux moins sollicités, meilleur rendement.

---

# Partie III — D'autres planètes habitables ?

## III.A — Recherche d'exoplanètes (interférométrie)

### Q47

$I=\langle s^2\rangle$; avec $s=s_1+s_2$ et $\delta$ différence de marche : $I=2I_0\left(1+\cos\frac{2\pi\delta}{\lambda}\right)=4I_0\cos^2\frac{\pi\delta}{\lambda}$.

### Q48

Sources cohérentes : même fréquence et déphasage constant (ici même source) → oui, réunies.

### Q49

Contraste $\mathcal C=\frac{I_{max}-I_{min}}{I_{max}+I_{min}}=\frac{4I_0-0}{4I_0+0}=1$.

### Q50

Conditions de Gauss : rayons paraxiaux, peu inclinés sur l'axe optique, au voisinage de l'axe.

### Q51

$\delta\approx\frac{ay}{f'}$ ; interfrange $i=\frac{\lambda f'}{a}$.

### Q52

Franges **rectilignes**, parallèles à l'axe des deux trous, **non localisées** (visibles dans le plan focal de la lentille, à l'infini).

### Q53

Étoile et exoplanète sont **incohérentes** entre elles : pas d'interférences croisées ; de plus la séparation angulaire est trop faible pour être résolue par deux trous.

### Q54

Frange noire (déphaseur π) : dans la direction de l'étoile, interférences **destructives** : $I=0$ ; ordre d'interférences $p=\frac12$ (demi-entier).

### Q55

Réglage optimal ($D\sin\theta=\lambda/2$... compensation du π) : interférences **constructives** dans la direction de la planète : $I=4I_0$ ; ordre entier.

### Q56

L'étoile est éteinte ($I=0$) tandis que la planète brille ($I=4I_0$) : contraste quasi infini → détection facile de l'exoplanète.

## III.B — Isis habitable ? (prisme)

### Q57

Descartes à la face EB : $n_{air}\sin i=n\sin r$, soit $\sin i=n\sin r$ ($n>1$ : le rayon se rapproche de la normale).

### Q58

Tracé : sur la face EB, incidence $i$, réfraction $r$ ; sur EC, incidence $r'$, réfraction $i'$ ; déviation $D=(i-r)+(i'-r')$. *Schéma du document réponse non extrait en texte.*

### Q59

Au sommet : $A=r+r'$. Sortie par EC si pas de réflexion totale : $\sin r'<1/n$, soit $r'<\arcsin(1/n)$, d'où la condition $n\sin(A-\arcsin(1/n))\le \sin i$... (condition de non-réflexion totale en EC : $r'<r_{lim}=\arcsin(1/n)$).

### Q60

$n=1{,}722$ dans le bleu (loi de Cauchy : $n$ diminue vers le rouge). La bande sombre bleue = absorption dans le bleu, donc **diffusion/émission bleue** de l'atmosphère. Cela rappelle la Terre (diffusion Rayleigh du bleu par l'atmosphère, ou océans). Mais la couleur bleue seule ne prouve pas l'habitabilité : il faudrait détecter H$_2$O ou O$_2$ (raies à 627,7-759,4 nm) dans le spectre. Réponse argumentée : candidate intéressante, habitabilité non démontrée par la seule couleur.

---

## Bilan

- Partie I : diagramme (P,T) de l'eau (A = point triple, B = point critique) ; Mars sous le point triple → glace ; NaCl CFC (4+4) ; atmosphère : $\rho=PM/RT$, $P(z)=P(0)e^{-Mgz/RT}$ ; effet de serre (Vénus) ; champ magnétique : $B=\mu_0I/2\pi r$, expérience d'Œrsted $B_T=\mu_0I/2\pi d$ (I ≈ 3 A, d ≈ 3 cm → ≈ 20 µT).
- Partie II : CO$_2$ dissous exothermique (Van't Hoff), p$K_{A1}=6{,}3$, p$K_{A2}=10{,}3$, HCO$_3^-$ à pH 8,2, acidification → solubilité CaCO$_3$ ↑ ; compresseur : cycle A→B→C→D, Laplace $T_C=T_B\tau^{\gamma-1}$, $w_i=C_pT_B(\tau^{(\gamma-1)/\gamma}-1)$, 2 étages = plus proche de l'isotherme, $T_e$ plus faible.
- Partie III : Young $I=4I_0\cos^2(\pi\delta/\lambda)$, contraste 1, $i=\lambda f'/a$ ; Bracewell : frange noire sur l'étoile ($I=0$), $I=4I_0$ sur la planète ; prisme : $\sin i=n\sin r$, $A=r+r'$, condition de sortie $\sin r'<1/n$.
- Pièges : Mars sous le point triple → jamais liquide (Q4) ; le teslamètre trop peu sensible (Q24) ; signe de $\Delta_rH^\circ$ pour Van't Hoff (Q31) ; pH de l'océan dans la zone HCO$_3^-$ (Q35) ; pS augmente quand pH diminue (Q36) ; ordre d'interférences demi-entier pour la frange noire (Q54).
