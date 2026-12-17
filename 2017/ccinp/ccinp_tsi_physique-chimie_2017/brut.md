# CCINP TSI — Physique-Chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux parties sur la maison, 62 questions. **Partie I — Optimisation thermique** : double vitrage (conduction 1D, $R_{th}=e/\lambda S$, profil affine de $T$, double vitrage air puis argon : $R_{tot}\approx0{,}052$ puis $0{,}085$ K/W contre $6{,}7\cdot10^{-4}$ K/W en simple vitrage), pompe à chaleur réversible ($\varepsilon_{max}=T_0/(T_0-T_1)\approx19{,}5$), refroidissement de la pièce ($T(t)=T_1+(T_0-T_1)e^{-at}$, $a\approx3{,}8\cdot10^{-5}$ s⁻¹), poêle à éthanol (combustion $\Delta_rH^\circ=-1100$ kJ/mol, PC ≈ 24 MJ/kg > bois 16 MJ/kg mais 12× plus cher au litre). **Partie II — Équipements** : four à micro-ondes (λ = 12 cm, ondes centimétriques, interférences Wi-Fi à 2,4 GHz, ondes stationnaires dans la cavité $E_0(x)=A\sin(n\pi x/d)$, épaisseur de peau de l'aluminium δ ≈ 2,3 µm, $e_{min}\approx20$ µm), électrolyse au sel de la piscine ($2Cl^-=Cl_2+2e^-$, $2H_2O+2e^-=H_2+2HO^-$, 19 g/h de Cl$_2$ à 15 A, dismutation de Cl$_2$, pH-moins = NaHSO$_4$), filtre ADSL (passe-bas, $f_c\approx$ quelques dizaines de kHz, filtre RC $R=1/2\pi f_cC$). Durée : 4 h.

---

# Partie I — Optimisation thermique d'une pièce

## I.1 — Intérêt d'un double vitrage

### Q1

Loi de Fourier : $\vec j_{th}=-\lambda\overrightarrow{\mathrm{grad}}T$.

### Q2

$\Phi(x)=j_{th}(x)\,S$ (flux thermique = densité surfacique × surface).

### Q3

En régime stationnaire, la conservation de l'énergie sur une tranche impose $\Phi(x)=\Phi(x+dx)$ : le flux est **constant**.

### Q4

$\Phi=-\lambda S\frac{dT}{dx}=\text{cste}$ → $\frac{dT}{dx}$ constant → $T(x)$ **affine**.

### Q5

$T(x)=T_0-(T_0-T_1)\frac{x}{e}$.

### Q6

Droite décroissante de $T_0$ en $x=0$ à $T_1$ en $x=e$.

### Q7

$R_{th}=\frac{T_0-T_1}{\Phi}=\frac{e}{\lambda_v S}$.

### Q8

$R_{th}=\frac{4{,}0\cdot10^{-3}}{1{,}0\times6{,}0}=6{,}7\cdot10^{-4}$ K/W.

### Q9

Analogie avec la résistance électrique : $R_{th}=\frac e{\lambda S}$ comme $R=\frac{\rho L}{S}$ (même loi de proportionnalité à l'épaisseur, inverse à la surface).

### Q10

Double vitrage (2 vitres + lame d'air d'épaisseur $e_{air}$) : résistances en série : $R_{tot}=\frac1S\left(\frac{2e}{\lambda_v}+\frac{e_{air}}{\lambda_{air}}\right)$.

### Q11

Avec $e_{air}=1{,}0$ cm : $R_{tot}=\frac1{6{,}0}\left(2\times4{,}0\cdot10^{-3}+\frac{1{,}0\cdot10^{-2}}{0{,}033}\right)=\frac{8{,}0\cdot10^{-3}+0{,}303}{6{,}0}\approx5{,}2\cdot10^{-2}$ K/W, soit ≈ 78 fois plus que le simple vitrage.

### Q12

$^{40}_{18}$Ar : 18 protons, $40-18=22$ neutrons, 18 électrons.

### Q13

$1s^2\,2s^2\,2p^6\,3s^2\,3p^6$.

### Q14

3ᵉ période, 18ᵉ colonne (colonne 18 = groupe des gaz rares).

### Q15

Famille des **gaz nobles** (ou gaz rares/inertes).

### Q16

Avec lame d'argon ($\lambda_{ar}=0{,}020$) : $R_{tot}=\frac1{6{,}0}\left(8{,}0\cdot10^{-3}+\frac{1{,}0\cdot10^{-2}}{0{,}020}\right)=\frac{0{,}508}{6{,}0}\approx8{,}5\cdot10^{-2}$ K/W.

### Q17

$R_{simple}=6{,}7\cdot10^{-4} \ll R_{double\ air}=5{,}2\cdot10^{-2} < R_{double\ argon}=8{,}5\cdot10^{-2}$ K/W : le double vitrage, surtout à l'argon (λ plus faible), isole beaucoup mieux.

## I.2 — Pompe à chaleur

### Q18

Schéma : fluide caloporteur en cycle ; source froide (extérieur $T_1$) → le fluide reçoit $Q_F>0$ ; source chaude (maison $T_0$) → le fluide cède $Q_C<0$ ; le moteur fournit $W>0$.

### Q19

$\varepsilon=\frac{-Q_C}{W}=\frac{|Q_C|}{W}$ : chaleur utile récupérée dans la maison par unité de travail dépensé.

### Q20

Cycle réversible : $W+Q_F+Q_C=0$ et $\frac{Q_F}{T_1}+\frac{Q_C}{T_0}=0$ → $\varepsilon_{max}=\frac{T_0}{T_0-T_1}=\frac{293}{293-278}=\frac{293}{15}\approx19{,}5$.

### Q21

$\delta Q'<0$ : la maison **cède** de la chaleur ; c'est l'extérieur (plus froid) qui la reçoit effectivement.

### Q22

$[aC(T-T_1)dt]=J$ avec $C$ en J/K et $dt$ en s → $[a]=s^{-1}$.

### Q23

Bilan sur l'air intérieur (PAC éteinte) : $C\,dT=\delta Q'=-aC(T-T_1)dt$, soit $\frac{dT}{dt}+aT=aT_1$ : $B=aT_1$.

### Q24

$T(t)=T_1+(T_0-T_1)e^{-at}$.

### Q25

$T_f=T_1+(T_0-T_1)e^{-a\Delta t}$ avec $\Delta t=3$ h $=10800$ s : $e^{-10800a}=\frac{288-278}{293-278}=\frac{10}{15}=\frac23$, donc $a=\frac{\ln(3/2)}{10800}=\frac{0{,}41}{10800}\approx3{,}8\cdot10^{-5}$ s⁻¹.

### Q26

$P\,dt=\delta W$ (puissance = travail/durée).

### Q27

Bilan avec PAC : $C\frac{dT}{dt}=\varepsilon P-aC(T-T_1)$ (la maison reçoit $-Q_C=\varepsilon W$ de la PAC), soit $\frac{dT}{dt}+aT=aT_1+\frac{\varepsilon P}{C}$.

## I.3 — Poêle à bois vs poêle à éthanol

### Q28

CO$_2$ : $\mathrm{O=C=O}$ (linéaire) ; H$_2$O : $\mathrm{H-O-H}$ coudée, 2 doublets non liants sur O.

### Q29

$\mathrm{C_2H_6O(l)}+3\,\mathrm{O_2(g)}=2\,\mathrm{CO_2(g)}+3\,\mathrm{H_2O(g)}$.

### Q30

$\Delta_rH^\circ=2(-400)+3(-200)-(-300)=-1100$ kJ/mol $=-1{,}1\cdot10^3$ kJ/mol.

### Q31

« Elles s'accompagnent de la production de chaleur » : la combustion est une réaction **exothermique**.

### Q32

$PC=\frac{|\Delta_rH^\circ|}{M}=\frac{1{,}1\cdot10^6}{46}\approx2{,}4\cdot10^4$ J/g $=24$ MJ/kg $\approx25$ MJ/kg (document 3, à l'arrondi près).

### Q33

Par kilogramme : éthanol (25 MJ/kg) > bois (16 MJ/kg) : **l'éthanol** libère plus d'énergie par kilogramme.

### Q34

5 tonnes de bois = 5000 kg × 16 MJ/kg = 80 000 MJ pour 500 €. Éthanol : masse nécessaire = $\frac{80000}{25}=3200$ kg, soit $V=\frac{3200}{0{,}80}=4000$ L, coût $=4000\times1{,}50=6000$ €. **Non**, pas d'économie : l'éthanol reviendrait ≈ 12 fois plus cher.

---

# Partie II — Autres équipements de la maison

## II.1 — Four à micro-ondes

### Q35

$\lambda=\frac cf=\frac{3{,}00\cdot10^8}{2{,}50\cdot10^9}=0{,}12$ m $=12$ cm : longueur d'onde de l'ordre de la dizaine de centimètres → **ondes centimétriques**.

### Q36

Phénomène d'**interférences** (les deux appareils émettent dans la même bande de fréquences) ; le Wi-Fi fonctionne à $f\approx2{,}4$ GHz, très proche des 2,45-2,50 GHz du four.

### Q37

$\mathrm{div}\vec E=0$, $\mathrm{div}\vec B=0$, $\mathrm{rot}\vec E=-\partial_t\vec B$, $\mathrm{rot}\vec B=\mu_0\varepsilon_0\partial_t\vec E$.

### Q38

En combinant les rotationnels : $\Delta\vec E-\varepsilon_0\mu_0\frac{\partial^2\vec E}{\partial t^2}=\vec 0$.

### Q39

En injectant $\vec E=E_0(x)\cos(\omega t-kz)\vec u_y$ : $E_0''(x)+\left(\frac{\omega^2}{c^2}-k^2\right)E_0(x)=0$.

### Q40

Solution oscillante en $x$ si $\frac{\omega^2}{c^2}-k^2>0$, soit $\omega>kc$.

### Q41

Dans un conducteur parfait, $\vec E=\vec 0$ ; la composante tangentielle de $\vec E$ est continue à l'interface → $\vec E$ total nul en $x=0$ et $x=d$ (parois).

### Q42

$E_0(0)=0$ et $E_0(d)=0$.

### Q43

$E_0(x)=A\sin\frac{n\pi x}{d}$ ($n$ entier) ; relation de dispersion : $k^2=\frac{\omega^2}{c^2}-\left(\frac{n\pi}{d}\right)^2$.

### Q44

$\delta=\sqrt{\frac{2}{\omega\mu_0\sigma}}$ avec $\omega=2\pi f=1{,}57\cdot10^{10}$ rad/s, $\mu_0=4\pi\cdot10^{-7}$, $\sigma=2{,}0\cdot10^7$ : $\delta=\sqrt{\frac{2}{1{,}57\cdot10^{10}\times4\pi\cdot10^{-7}\times2{,}0\cdot10^7}}\approx2{,}3\cdot10^{-6}$ m $=2{,}3$ µm. Atténuation $e^{-e/\delta}=10^{-4}$ → $e=\delta\ln(10^4)=2{,}3\cdot10^{-6}\times9{,}2\approx2{,}1\cdot10^{-5}$ m $\approx20$ µm. Commentaire : une vingtaine de micromètres d'aluminium suffisent ; les parois réelles (bien plus épaisses) protègent totalement.

## II.2 — Électrolyse au sel de la piscine

### Q45

L'élément chlore est caractérisé par son numéro atomique $Z=17$ (17 protons dans le noyau).

### Q46

Un **oxydant** est une espèce chimique susceptible de gagner un ou plusieurs électrons (subir une réduction).

### Q47

Électrode positive (anode, oxydation) : $2\,\mathrm{Cl^-(aq)}=\mathrm{Cl_2(g)}+2e^-$.

### Q48

Électrode négative (cathode, réduction, milieu basique) : $2\,\mathrm{H_2O(l)}+2e^-=\mathrm{H_2(g)}+2\mathrm{HO^-(aq)}$.

### Q49

Somme des deux demi-équations : $2\mathrm{H_2O(l)}+2\mathrm{Cl^-(aq)}=\mathrm{H_2(g)}+\mathrm{Cl_2(g)}+2\mathrm{HO^-(aq)}$ ✓.

### Q50

Quantité d'électrons par heure : $n_e=\frac{It}{F}=\frac{15\times3600}{96500}=0{,}56$ mol. $n(\mathrm{Cl_2})=\frac{n_e}{2}=0{,}28$ mol → $m=0{,}28\times71=19{,}9$ g/h $\approx19$ g/h : conforme à la notice.

### Q51

Cl$_2$ : 0 ; ClO$^-$ : +I ; Cl$^-$ : −I.

### Q52

Le chlore est à la fois oxydé (0 → +I) et réduit (0 → −I) : c'est une **dismutation** (ou dismutation du dichlore).

### Q53

Pictogramme « corrosif » : produit corrosif → porter des **gants et des lunettes** de protection.

### Q54

pH mesuré 8,2 > 7,6 (7,4 + 0,2) : il faut **diminuer** le pH → produit « pH-moins » = NaHSO$_4$ (acide, donne HSO$_4^-$/SO$_4^{2-}$). « pH-plus » = Na$_2$CO$_3$ (basique, CO$_3^{2-}$).

## II.3 — Filtre ADSL

### Q55

D'après la fiche technique (document 7) : RA = RB = 21 Ω (bobines L1, L2, 500 spires), LA = LB = inductances de L1/L2, RC = RD ≈ 2 Ω (L5, L6), C1 = condensateur du filtre. *Valeurs exactes du schéma figure 5 non extraites en texte.*

### Q56

En basse fréquence, les bobines se comportent comme des fils (passantes) → $u_s\approx u_e$ ; en haute fréquence, les bobines bloquent et le condensateur dérive → $u_s\to0$ : c'est un filtre **passe-bas**. En charge sur 600 Ω, le comportement passe-bas est conservé (la charge ne change pas le type de filtre).

### Q57

Oui : le diagramme de Bode (affaiblissement d'insertion) montre un affaiblissement nul en basses fréquences et croissant en hautes fréquences, conforme à un passe-bas.

### Q58

Lecture du diagramme de Bode : fréquence de coupure à −3 dB de l'ordre de $f_c\approx2\cdot10^4$-$3\cdot10^4$ Hz (quelques dizaines de kHz). *Figure 8 non extraite en texte.*

### Q59

$f_c$ est choisie entre la bande audio (jusqu'à ≈ 4 kHz, à transmettre au téléphone) et la bande ADSL (à partir de ≈ 25 kHz, à rejeter) : le choix est judicieux.

### Q60

Spectre de sortie : mêmes composantes basses fréquences qu'en entrée (amplitudes quasi inchangées), composantes au-delà de $f_c$ fortement atténuées (voire supprimées).

### Q61

Filtre RC passe-bas : résistance $R$ en série, condensateur $C$ en parallèle sur la sortie ($u_s$ aux bornes de $C$). BF : $C$ ouvert → $u_s=u_e$ ; HF : $C$ se comporte comme un court-circuit → $u_s\to0$. Valeur : $R=\frac{1}{2\pi f_c C}$; avec $f_c\approx3\cdot10^4$ Hz et $C=1$ nF : $R\approx\frac{1}{2\pi\times3\cdot10^4\times10^{-9}}\approx5{,}3\cdot10^3$ Ω (quelques kΩ).

### Q62

Le filtre du document 7 (plusieurs bobines et condensateurs en échelle) est d'**ordre supérieur** : sa coupure est plus raide (pente > 20 dB/décade) et la réjection des hautes fréquences bien meilleure qu'avec un simple RC du premier ordre.

---

## Bilan

- Partie I : conduction 1D ($\Phi=\text{cste}$, $T$ affine, $R_{th}=e/\lambda S$) : simple vitrage $6{,}7\cdot10^{-4}$ K/W, double air ≈ $5{,}2\cdot10^{-2}$ K/W, double argon ≈ $8{,}5\cdot10^{-2}$ K/W ; PAC réversible $\varepsilon_{max}=T_0/(T_0-T_1)\approx19{,}5$ ; refroidissement $T(t)=T_1+(T_0-T_1)e^{-at}$, $a\approx3{,}8\cdot10^{-5}$ s⁻¹ ; éthanol : $\Delta_rH^\circ=-1100$ kJ/mol, PC ≈ 24 MJ/kg, mais coût ×12 vs bois.
- Partie II : micro-ondes λ=12 cm, interférences Wi-Fi 2,4 GHz, cavité résonante $E_0=A\sin(n\pi x/d)$, $k^2=\omega^2/c^2-(n\pi/d)^2$, épaisseur de peau Al δ≈2,3 µm, $e_{min}\approx20$ µm ; électrolyse : $2Cl^-=Cl_2+2e^-$, $2H_2O+2e^-=H_2+2HO^-$, 19 g/h de Cl$_2$ à 15 A, dismutation, pH-moins = NaHSO$_4$ ; filtre ADSL passe-bas, $f_c\approx$ 20-30 kHz, RC : $R=1/2\pi f_cC\approx5{,}3$ kΩ.
- Pièges : signe de $Q_C<0$ pour la PAC (Q18-19) ; $\delta Q'<0$ reçu par l'extérieur (Q21) ; unité de $a$ en s⁻¹ (Q22) ; atténuation exponentielle $e^{-e/\delta}$ (Q44) ; $n(Cl_2)=n_e/2$ (Q50) ; le pH mesuré 8,2 impose un produit acide (Q54).
