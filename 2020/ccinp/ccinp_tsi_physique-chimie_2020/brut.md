# CCINP TSI — Physique-Chimie 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux problèmes indépendants sur le hockey sur glace, 61 questions. **Problème 1 — Outils du joueur** : propulsion du palet sur plan incliné ($F=m(a+g\sin\alpha)\approx16{,}5$ N pour atteindre 50 m/s en 0,5 s), freinage par frottement sur glace ($d=\frac{v_0^2}{2f_dg}=2500$ m, ≈ 42 patinoires), pendule pesant modélisant la crosse ($J\ddot\theta+MGG\sin\theta=0$, période $T=2\pi\sqrt{J/MGG}$), matériaux des cages (maille CFC du fer γ : 4 atomes, $a\approx3{,}9\cdot10^{-10}$ m, $R\approx1{,}3\cdot10^{-10}$ m, sites octaédriques, carbone trop gros → durcissement), diagramme E-pH du fer ($E^\circ(Fe^{2+}/Fe)=-0{,}44$ V, frontière Fe$^{2+}$/Fe(OH)$_2$ à pH ≈ 7). **Problème 2 — La patinoire** : diagramme de phases de l'eau, formation de la glace sur un lac (équation de la diffusion, profil linéaire en quasi-stationnaire, $L(t)=\lambda(T_E-T_s)/h(T_s-T_A)$), écoulement du fluide réfrigérant dans le serpentin (laminaire, $Re\approx1750$, perte de charge 0,30 m → pression de sortie 98,9 % > 90 %), synthèse de l'éthylène glycol ($\Delta_rH^\circ=-56$ kJ/mol, exothermique), haut-parleur électrodynamique (force de Laplace $2\pi NaBi$, couplage électro-mécanique, impédance $Z=R+jL\omega+\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}$). Durée : 4 h.

---

# Problème 1 — Outils utiles à la pratique du hockey

## Partie I — Mouvement du palet sur la glace

### Q1

Référentiel **terrestre** (lié à la patinoire). Oui, il peut être considéré comme galiléen : la durée de l'étude (quelques secondes) est très courte devant la période de rotation terrestre, et la patinoire est immobile.

### Q2

Forces sur le palet pendant la propulsion : le poids $m\vec g$, la réaction normale $\vec R_N$ de la glace (perpendiculaire au plan), la force de propulsion $\vec F$ (selon $Ox$, exercée par la crosse). Schéma avec $Ox$ selon la ligne de plus grande pente.

### Q3

PFD selon $Ox$ : $F-mg\sin\alpha=ma$, donc $F=m(a+g\sin\alpha)$.

### Q4

Mouvement uniformément accéléré : $v=a\,t$, soit $a=\frac{50}{0{,}5}=100$ m/s². $F=0{,}160\times(100+10\sin20^\circ)=0{,}160\times(100+3{,}4)\approx16{,}5$ N.

### Q5

Sans la crosse : poids $m\vec g$ (composante $-mg\sin\alpha$ selon $Ox$ : **résistante**) et réaction normale $\vec R_N$ (perpendiculaire au mouvement : **sans effet** selon $Ox$).

### Q6

$\ddot x=-g\sin\alpha$ avec $x(0)=0$, $\dot x(0)=v_0$ : $x(t)=v_0t-\frac12g\sin\alpha\,t^2$.

### Q7

Arrêt quand $\dot x=0$ : $v_0=g\sin\alpha\,t_{arrêt}$ ; $d=x(t_{arrêt})=\frac{v_0^2}{2g\sin\alpha}$.

### Q8

Non : les forces de frottement dépendent du chemin (travail résistant non nul sur tout parcours).

### Q9

Sur le plan horizontal, $R_N=mg$ et $R_T=-f_dR_N=-f_dmg$ : $W(R_T)=R_T\times d=-f_dmgd$.

### Q10

TEC entre le départ ($v_0=50$ m/s) et l'arrêt : $-f_dmgd=0-\frac12mv_0^2$, donc $d=\frac{v_0^2}{2f_dg}=\frac{2500}{2\times0{,}050\times10}=2500$ m. Longueur d'une patinoire : 60 m → $\frac{2500}{60}\approx42$ longueurs de patinoire.

## Partie II — Étude de la crosse (pendule pesant)

### Q11

Loi du moment cinétique selon $(Oz)$ : $J\ddot\theta=\mathcal M_z(\vec P)=-MGG\sin\theta$, d'où $J\ddot\theta+MGG\sin\theta=0$.

### Q12

Petites oscillations : $\sin\theta\approx\theta$, soit $J\ddot\theta+MGG\theta=0$ (équation 2).

### Q13

$\omega_0=\sqrt{\frac{MGG}{J}}$ et $T=\frac{2\pi}{\omega_0}=2\pi\sqrt{\frac{J}{MGG}}$.

### Q14

En multipliant (1) par $\dot\theta$ et en intégrant : $\frac12J\dot\theta^2+MGG(1-\cos\theta)=\text{constante}$ (équation 3).

### Q15

Le premier terme est l'énergie cinétique de rotation, le second l'énergie potentielle de pesanteur (à une constante près). Homogénéité : $J\dot\theta^2$ en kg·m²·s⁻² = J ; $MGG$ en N·m = J.

### Q16

Les trajectoires du portrait de phase sont des courbes fermées autour de l'origine : mouvement **pendulaire** (oscillations autour de la position d'équilibre stable).

### Q17

Le portrait fermé suppose des frottements négligeables ; en revanche l'amplitude n'est pas nécessairement très faible (trajectoires non circulaires), donc l'hypothèse des petites oscillations est discutable hors du voisinage de l'origine.

### Q18

Avec un frottement visqueux (terme $-h\dot\theta$ ajouté), l'équation devient $J\ddot\theta+h\dot\theta+MGG\sin\theta=0$ : le portrait de phase est une **spirale** convergeant vers l'origine, parcourue dans le sens des temps croissants.

## Partie III — Matériaux des cages de hockey

### Q19

$^{56}_{26}$Fe : 26 protons, $56-26=30$ neutrons, 26 électrons.

### Q20

$1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^6\,4s^2$ (règle de Klechkowski, principe de Pauli, règle de Hund).

### Q21

Transformation **allotropique** (changement de variété cristalline à l'état solide).

### Q22

Maille CFC : $N=8\times\frac18+6\times\frac12=4$ atomes de fer.

### Q23

$\rho=\frac{4M}{N_Aa^3}$ donc $a^3=\frac{4M}{N_A\rho}=\frac{4\times56}{6{,}0\cdot10^{23}\times7{,}6}\approx4{,}9\cdot10^{-23}$ cm³, d'où $a\approx3{,}7\cdot10^{-8}$ cm $=3{,}7\cdot10^{-10}$ m (≈ $3{,}9\cdot10^{-10}$ m avec $\rho=7{,}9$ g/cm³, fer α).

### Q24

Contact selon la diagonale d'une face : $4R=a\sqrt2$, donc $R=\frac{a\sqrt2}{4}\approx\frac{3{,}9\cdot10^{-10}\times1{,}414}{4}\approx1{,}4\cdot10^{-10}$ m ≈ $1{,}3\cdot10^{-10}$ m.

### Q25

Sites octaédriques d'une maille CFC : le **centre de la maille** et les **milieux des 12 arêtes** (4 sites au total par maille).

### Q26

Rayon maximal dans un site octaédrique : $r_{max}=\frac a2-R=R(\sqrt2-1)\approx0{,}41R\approx0{,}41\times1{,}3\cdot10^{-10}\approx5{,}4\cdot10^{-11}$ m $=0{,}054$ nm.

### Q27

$r_C=0{,}077$ nm $>r_{max}=0{,}054$ nm : l'atome de carbone est trop gros pour le site théorique ; son insertion **déforme localement la maille**, bloque les dislocations → durcissement de l'acier (alliage d'insertion fer-carbone).

### Q28

A (haut, oxydé, acide) = Fe$^{3+}$ ; B = Fe$^{2+}$ ; C (bas, réduit) = Fe(s) ; D (haut droite, pH élevé) = Fe(OH)$_3$(s) ; E = Fe(OH)$_2$(s). Justification : $E^\circ(Fe^{3+}/Fe^{2+})>E^\circ(Fe^{2+}/Fe)$ ; les hydroxydes précipitent à pH croissant.

### Q29

Lecture sur le diagramme : $E^\circ(B/C)=E^\circ(Fe^{2+}/Fe)\approx-0{,}44$ V.

### Q30

Frontière B/E : $Fe(OH)_2(s)=Fe^{2+}+2HO^-$, $K_{s1}=[Fe^{2+}][HO^-]^2=10^{-15}$. À $[Fe^{2+}]=0{,}1$ mol/L (concentration de tracé) : $[HO^-]=\sqrt{10^{-15}/0{,}1}=10^{-7}$ mol/L → pOH = 7 → **pH = 7**.

### Q31

L'acier (alliage Fe-C) est plus résistant aux chocs et à la déformation que le fer pur (les atomes de C bloquent les dislocations) et se corrode moins (passivation). La peinture forme une barrière contre O$_2$ et H$_2$O, empêchant la formation de rouille Fe$_2$O$_3$.

---

# Problème 2 — Étude de la patinoire

## Partie I — Glace naturelle

### Q32

Diagramme $(P,T)$ de l'eau : à gauche la frontière solide-liquide (pente négative), domaine **solide** en haut à gauche, **liquide** au centre, **vapeur** en bas à droite. A = **point triple** (0,01 °C ; 611 Pa), B = **point critique** (374 °C ; 22,1 MPa).

### Q33

La lame du patin exerce une **pression locale élevée** qui abaisse le point de fusion de la glace (frontière solide-liquide à pente négative) : une fine couche d'eau liquide apparaît (lubrification). Le frottement contribue aussi à la fusion superficielle.

### Q34

Trois modes de transfert thermique : **conduction**, **convection**, **rayonnement**.

### Q35

Loi de Fourier : $\vec j_{th}=-\lambda\overrightarrow{\mathrm{grad}}T$ ; ici $\vec j_{th}=-\lambda\frac{\partial T}{\partial x}\vec u_x$.

### Q36

Bilan sur le parallélépipède d'épaisseur $dx$ : $\rho c\frac{\partial T}{\partial t}=-\frac{\partial j_x}{\partial x}$ (conservation de l'énergie, sans source).

### Q37

Avec Fourier : $\rho c\frac{\partial T}{\partial t}=\lambda\frac{\partial^2T}{\partial x^2}$.

### Q38

Quasi-stationnaire : $\frac{\partial T}{\partial t}\approx0$ → $T$ affine en $x$ ; avec $T(0,t)=T_s(t)$ et $T(L,t)=T_E$ : $T(x,t)=T_s(t)+(T_E-T_s(t))\frac x{L(t)}$.

### Q39

Continuité du flux en $x=0$ : $-\lambda\frac{\partial T}{\partial x}\big|_0=h(T_s-T_A)$ avec $\frac{\partial T}{\partial x}=\frac{T_E-T_s}{L}$ : $\lambda\frac{T_E-T_s}{L}=h(T_s-T_A)$, d'où $L(t)=\frac{\lambda(T_E-T_s(t))}{h(T_s(t)-T_A)}$.

### Q40

Figure 8 : à $t=20$ h, pour $T_A=-10$ °C, $L\approx0{,}15$-0,20 m = 15-20 cm ≥ 15 cm (seuil de sécurité pour le patinage individuel) : **oui**, la glace est suffisamment solide.

### Q41

Pour une même $T_A$, $L(t)$ croît de moins en moins vite ($dL/dt\propto1/L$ : croissance en $\sqrt t$) ; plus $T_A$ est basse, plus la glace se forme vite (courbes plus hautes).

### Q42

La **chaleur latente massique de solidification** $L_s$ (ou enthalpie de changement d'état, en J/kg) : elle intervient dans le bilan d'énergie à l'interface eau-glace (chaleur libérée lors de la solidification).

## Partie II — Patinoire artificielle (écoulement du fluide réfrigérant)

### Q43

$S=\pi\frac{d^2}{4}=\pi\times0{,}03^2=2{,}83\cdot10^{-3}$ m² ; $v=\frac{D_v}{S}=\frac{1{,}5\cdot10^{-3}}{2{,}83\cdot10^{-3}}\approx0{,}53$ m/s.

### Q44

$Re=\frac{vd\rho_f}{\eta}=\frac{0{,}53\times0{,}060\times1100}{0{,}020}\approx1750<2000$ : écoulement **laminaire**.

### Q45

Profil de vitesse parabolique (profil de Poiseuille) : nul aux parois, maximal au centre.

### Q46

Conditions de Bernoulli : écoulement **stationnaire**, fluide **incompressible**, **non visqueux** (hors couche limite), le long d'une **ligne de courant**. Entre entrée (1) et sortie (2), même diamètre et même altitude : $P_1+\frac12\rho_fv^2=P_2+\frac12\rho_fv^2+\rho_fg\Delta h$, soit $P_1-P_2=\rho_fg\Delta h$.

### Q47

$P_2=P_1-\rho_fg\Delta h=3{,}0\cdot10^5-1100\times10\times0{,}30=3{,}0\cdot10^5-3300=2{,}967\cdot10^5$ Pa $=2{,}97$ bar, soit $\frac{2{,}97}{3{,}0}\approx99\,\%>90\,\%$ de $P_1$ : le **refroidissement est bien assuré**.

### Q48

Tube de Pitot : percer la paroi, insérer un tube coudé face à l'écoulement (pression d'arrêt $P_{arrêt}=P+\frac12\rho v^2$) et un tube droit perpendiculaire (pression statique $P$) ; la différence de pression se mesure par un dénivelé liquide : $v=\sqrt{\frac{2(P_{arrêt}-P)}{\rho_f}}$. Problème : percer la paroi provoque une **fuite** du fluide réfrigérant et perturbe l'écoulement.

## Partie III — Fluide réfrigérant : synthèse de l'éthylène glycol

### Q49

Les **eaux de surface (et souterraines)** : milieu aquatique (l'éthylène glycol s'y disperse et s'y biodégrade, appauvrissant l'oxygène dissous).

### Q50

$\Delta_rH^\circ=\Delta_fH^\circ(\mathrm{C_2H_6O_2(g)})-\Delta_fH^\circ(\mathrm{C_2H_4O(g)})-\Delta_fH^\circ(\mathrm{H_2O(g)})=-392-(-51)-(-285)=-56$ kJ/mol.

### Q51

Signe négatif : réaction **exothermique**.

### Q52

Van't Hoff intégrée : $\ln\frac{K_2}{K_1}=-\frac{\Delta_rH^\circ}{R}\left(\frac1{T_2}-\frac1{T_1}\right)$, donc $K_2=K_1\exp\left[-\frac{\Delta_rH^\circ}{R}\left(\frac1{T_2}-\frac1{T_1}\right)\right]$.

### Q53

- $T_1=400$ K : compromis cinétique (réaction assez rapide) malgré $K$ défavorable à haute T (exothermique) ;
- $P=15$ bar : $\Delta n_{gaz}=1-2=-1<0$, la haute pression déplace l'équilibre dans le sens direct (Le Chatelier) ;
- catalyseur : accélère la réaction sans modifier $K$ ;
- excès d'eau : déplace l'équilibre dans le sens direct et favorise l'hydrolyse.

## Partie IV — Haut-parleur électrodynamique

### Q54

Le courant $i(t)$ dans la bobine placée dans le champ radial $B$ de l'aimant crée une **force de Laplace** qui déplace l'ensemble bobine+membrane selon $z$ ; le mouvement de la membrane émet une **onde sonore** de même fréquence que le courant.

### Q55

Force de Laplace sur une spire : $i\,d\vec\ell\wedge\vec B$ ; résultante sur $N$ spires de rayon $a$ : $\vec F_L=2\pi NaB\,i\,\vec u_z$ (la composante radiale s'annule par symétrie).

### Q56

PFD selon $(Oz)$ : $m\ddot z=-kz-f\dot z+2\pi NaBi$, soit $m\ddot z+f\dot z+kz=2\pi NaBi$ (équation 7).

### Q57

La puissance des forces de Laplace $P_L=2\pi NaBi\times v$ et celle de la f.e.m. induite $P_e=-e\times i$ se compensent ($P_L+P_e=0$) : $e=-2\pi NaBv(t)$ (avec la convention de l'énoncé, $e(t)=-2\pi NaB\,v(t)$ ; le signe dépend des conventions d'orientation).

### Q58

Schéma équivalent : source de tension $u(t)$, résistance $R$ et inductance $L$ en série, plus la f.e.m. induite $e(t)$ (source liée au mouvement).

### Q59

Loi des mailles : $u(t)=Ri+L\frac{di}{dt}+e(t)=Ri+L\frac{di}{dt}-2\pi NaB\dot z$ (équation 8).

### Q60

En notation complexe ($u=U e^{j\omega t}$, etc.) : (7) donne $(-m\omega^2+jf\omega+k)Z=2\pi NaBI$, soit $Z=\frac{2\pi NaBI}{k-m\omega^2+jf\omega}$ ; (8) : $U=(R+jL\omega)I-2\pi NaB\,j\omega Z$. En éliminant $Z$ : $\frac UI=Z_{tot}=R+jL\omega+\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}$, soit $Z_{tot}=R+jL\omega+\frac{j\omega(2\pi NaB)^2}{k-m\omega^2+jf\omega}$.

### Q61

Chaque haut-parleur a une bande passante limitée (résonance propre, directivité dépendant de la fréquence) ; en associant plusieurs haut-parleurs (woofer, medium, tweeter), on couvre **toute la plage audible** (20 Hz – 20 kHz) de manière optimale.

---

## Bilan

- Problème 1 : $F=m(a+g\sin\alpha)\approx16{,}5$ N ; $d=\frac{v_0^2}{2g\sin\alpha}$ (sans frottement) ; avec frottement $d=\frac{v_0^2}{2f_dg}=2500$ m ≈ 42 patinoires ; pendule : $J\ddot\theta+MGG\sin\theta=0$, $T=2\pi\sqrt{J/MGG}$, intégrale première $\frac12J\dot\theta^2+MGG(1-\cos\theta)=\text{cste}$ ; CFC : 4 atomes, $a\approx3{,}9\cdot10^{-10}$ m, $R\approx1{,}3\cdot10^{-10}$ m, $r_{octa,max}=R(\sqrt2-1)\approx0{,}054$ nm $<r_C=0{,}077$ nm ; E-pH du fer : $E^\circ(Fe^{2+}/Fe)=-0{,}44$ V, frontière Fe$^{2+}$/Fe(OH)$_2$ à pH 7.
- Problème 2 : diagramme de phases de l'eau (point triple A, point critique B) ; glace de lac : diffusion $\rho c\partial_tT=\lambda\partial_x^2T$, quasi-stationnaire $T$ linéaire, $L=\lambda(T_E-T_s)/h(T_s-T_A)$, 15-20 cm en 20 h à $-10$ °C ; écoulement : $v=0{,}53$ m/s, $Re\approx1750$ laminaire, profil parabolique, $P_2\approx99\,\%$ de $P_1$ OK, tube de Pitot $v=\sqrt{2\Delta p/\rho}$ ; éthylène glycol : $\Delta_rH^\circ=-56$ kJ/mol, Van't Hoff, $P\uparrow$ et excès d'eau favorables ($\Delta n_{gaz}=-1$) ; haut-parleur : $\vec F_L=2\pi NaBi\vec u_z$, $m\ddot z+f\dot z+kz=2\pi NaBi$, $e=-2\pi NaBv$, $u=Ri+L\frac{di}{dt}-2\pi NaB\dot z$, $Z=R+jL\omega+\frac{(2\pi NaB)^2}{f+j(k-m\omega^2)/\omega}$.
- Pièges : le poids est résistant selon $Ox$ montant (Q5) ; $R_T=-f_dR_N$ et $R_N=mg$ sur le plan horizontal (Q9) ; intégrale première = énergie mécanique (Q14-15) ; la frontière solide-liquide de l'eau a une pente négative, d'où la lubrification sous le patin (Q33) ; signe de $\Delta n_{gaz}=-1$ pour la pression (Q53).
