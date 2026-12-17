# CCINP TSI — Physique-chimie 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Contribution (copie source) | Claude Opus 4.8 | high · standard | non renseignée | — |
| Révision | mistral-large-4 | effort non renseigné · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Quatre parties indépendantes autour d'un parc aquatique.

---

# Partie I — Sécurisation de la zone d'arrivée d'un toboggan aquatique

### Q1

**Rédaction.** Avec l'axe vertical ascendant, $W_{\vec P} = mg\,(z_A - z_B) = mg\,(H-h)$.
$$\begin{aligned}
W_{\vec P} &= 50 \times 10 \times (21{,}0-1{,}0) \\
50 \times 10 \times (21{,}0-1{,}0) &= 1{,}0\times10^{4}\ \text{J} \\
1{,}0\times10^{4}\ \text{J} &= 10\ \text{kJ}.
\end{aligned}$$
Le travail est **positif** (le poids accompagne la descente). $\boxed{W_{\vec P} = +10\ \text{kJ}}$

### Q2

**Rédaction.** *Théorème de l'énergie cinétique :* dans un référentiel galiléen, la variation d'énergie cinétique d'un point matériel entre deux instants est égale à la somme des travaux de **toutes** les forces appliquées.

Forces : le poids $\vec P$ et la réaction normale $\vec N$ du toboggan (pas de frottement ici). La réaction $\vec N$ étant perpendiculaire au déplacement, $W(\vec N)=0$.
$$E_c(B)-E_c(A) = W_{\vec P}+W(\vec N) = mg(H-h)+0.$$
Avec $E_c(A)=0$ (départ sans vitesse) : $\tfrac12 m v_B^2 = mg(H-h)$, d'où
$$\boxed{v_{B\_\text{sans\_frottement}} = \sqrt{2g(H-h)}}.$$

### Q3

**Rédaction.** $v_{B\_\text{sans\_frottement}} = \sqrt{2\times10\times20} = \sqrt{400} = \boxed{20\ \text{m·s}^{-1}}$.

### Q4

**Rédaction.** Trois forces s'exercent sur M : le poids $\vec P$ (vertical, vers le bas), la réaction normale $\vec N$ (perpendiculaire à la piste) et la force de frottement $\vec F$ (tangente à la piste, opposée au déplacement).

[Figure : la piste courbe ; au point M, trois vecteurs — $\vec P$ vertical descendant, $\vec N$ normal sortant de la surface, $\vec F$ tangent dirigé vers l'amont.]

### Q5

**Rédaction.** $\tfrac12 m v_B^2 - 0 = W_{\vec P} + W_{\vec F}$, donc
$$\begin{aligned}
W_{\vec F} &= \tfrac12 m v_B^2 - mg(H-h) \\
\tfrac12 m v_B^2 - mg(H-h) &= \tfrac12\times50\times10^2 - 10^4 \\
\tfrac12\times50\times10^2 - 10^4 &= 2500-10000 \\
2500-10000 &= \boxed{-7{,}5\times10^{3}\ \text{J}}.
\end{aligned}$$
Le travail est négatif : le frottement est **résistant**.

### Q6

**Rédaction.** $\delta W_{\vec F} = \vec F \cdot \mathrm{d}\vec\ell$. La force étant opposée au déplacement, $\vec F\cdot\mathrm d\vec\ell = -F\,\mathrm d\ell$. En intégrant sur la piste ($F$ constante) :
$$W_{\vec F} = \int_A^B (-F)\,\mathrm d\ell = -F\,L.$$

### Q7

**Rédaction.** $F = -\dfrac{W_{\vec F}}{L} = \dfrac{7{,}5\times10^{3}}{37{,}5} = \boxed{2{,}0\times10^{2}\ \text{N}}$.

### Q8

**Rédaction.** Origine en B, vitesse initiale horizontale $v_B$. Projection verticale (descendante) : $z(t) = \tfrac12 g t^2$. L'eau est atteinte quand $z=h$ :
$$\begin{aligned}
t &= \sqrt{\dfrac{2h}{g}} \\
\sqrt{\dfrac{2h}{g}} &= \sqrt{\dfrac{2\times1{,}0}{10}} \\
\sqrt{\dfrac{2\times1{,}0}{10}} &= \sqrt{0{,}2}=0{,}45\ \text{s}.
\end{aligned}$$
Projection horizontale : $d = v_B\,t = 10\times0{,}45 = \boxed{4{,}5\ \text{m}}$.

### Q9

**Rédaction.** Système : {enfant} de masse $m$, dans le référentiel terrestre galiléen. Forces : poids $\vec P$ (vertical), poussée d'Archimède $\vec\Pi$ (verticale) et frottement fluide $\vec F' = -k\vec v$.
$$m\dfrac{\mathrm d\vec v}{\mathrm dt} = \vec P + \vec\Pi - k\vec v.$$
Projection sur $(Ox)$ horizontal ($\vec P$ et $\vec\Pi$ verticales, projection nulle) :
$$\begin{aligned}
m\dfrac{\mathrm dv_x}{\mathrm dt} &= -k v_x \\
-k v_x &\;\Longrightarrow\; \boxed{\dfrac{\mathrm dv_x}{\mathrm dt} + \dfrac{k}{m}v_x = 0},\quad v_x(0)=v_B.
\end{aligned}$$

### Q10

**Rédaction.** L'équation est du premier ordre, de la forme $\dot v_x + v_x/\tau = 0$ avec $\boxed{\tau = \dfrac{m}{k}}$.

### Q11

**Rédaction.** La solution est une décroissance exponentielle :
$$\boxed{v_x(t) = v_B\,e^{-t/\tau}}.$$
La courbe de la figure 2 (décroissance monotone depuis 10 m·s${-1}$) est bien compatible avec ce modèle.

### Q12

**Rédaction.** À $t=\tau$ : $v_x(\tau)=v_B e^{-1}=0{,}37\times10 = 3{,}7\ \text{m·s}^{-1}$. La lecture graphique donne $v_x=3{,}7\ \text{m·s}^{-1}$ pour $t\approx 0{,}2\ \text{s}$, soit $\tau\approx 0{,}2\ \text{s}$.
D'où $k = \dfrac{m}{\tau} = \dfrac{50}{0{,}2} = \boxed{2{,}5\times10^{2}\ \text{kg·s}^{-1}}$.

### Q13

**Rédaction.** $d' = \displaystyle\int_0^{+\infty} v_B\,e^{-t/\tau}\,\mathrm dt = v_B\,\tau = 10\times0{,}2 = \boxed{2{,}0\ \text{m}}$.

**Conclusion sécurité.** L'enfant touche l'eau à $d=4{,}5$ m du pied du toboggan (B) puis glisse encore $d'=2{,}0$ m. Il faut donc **interdire aux baigneurs la zone comprise entre environ 4,5 m et 6,5 m** de la verticale de B (ordre de grandeur $\sim 6{,}5$ m à partir de B).

---


# Partie II — Choix de la pompe du toboggan

### Q14

**Rédaction.** Pour un **fluide parfait** (viscosité nulle), **incompressible**, en **écoulement stationnaire**, **le long d'une ligne de courant** et en l'absence de machine entre les deux points :
$$P + \tfrac12\rho v^2 + \rho g z = \text{constante}.$$

### Q15

**Rédaction.** Le fluide est incompressible : le débit volumique $D_V = v\,S$ se conserve. Les sections en D et F étant identiques ($S$), les vitesses y sont égales. $\boxed{v_D = v_F}$.

### Q16

**Rédaction.** Bernoulli est inutile ici : $v_G = \dfrac{D_V}{S}$.
$D_V = 3{,}6\times10^{4}\ \text{L·h}^{-1} = 36\ \text{m}^3\text{·h}^{-1} = \dfrac{36}{3600} = 1{,}0\times10^{-2}\ \text{m}^3\text{·s}^{-1}$.
$$v_G = \dfrac{1{,}0\times10^{-2}}{5{,}0\times10^{-3}} = \boxed{2{,}0\ \text{m·s}^{-1}}.$$

### Q17

**Rédaction.** Entre D (bas) et F (haut, $z_F-z_D = L_2 = 25$ m), $v_D = v_F$ donc les termes cinétiques se compensent :
$$\begin{aligned}
P_F &= P_D - \rho g (z_F - z_D) \\
P_D - \rho g (z_F - z_D) &= 5{,}5\times10^{5} - 10^{3}\times10\times25 \\
5{,}5\times10^{5} - 10^{3}\times10\times25 &= 5{,}5\times10^{5}-2{,}5\times10^{5}.
\end{aligned}$$
$$\boxed{P_F = 3{,}0\times10^{5}\ \text{Pa} = 3{,}0\ \text{bar}}.$$

### Q18

**Rédaction.** Sur DE (horizontal, $L_1=30$ m, même altitude, même vitesse), la chute mesurée est $P_D - P_E = 5{,}5-5{,}2 = 0{,}3$ bar, soit un taux de perte $\dfrac{0{,}3}{30} = 1{,}0\times10^{-2}\ \text{bar·m}^{-1}$.
Sur EF (vertical, $L_2 = 25$ m) : perte régulière $= 1{,}0\times10^{-2}\times25 = 0{,}25$ bar.
$$P'_F = P_E - \rho g L_2 - 0{,}25\times10^5 = 5{,}2\times10^{5} - 2{,}5\times10^{5} - 0{,}25\times10^{5}.$$
$$\boxed{P'_F \approx 2{,}45\times10^{5}\ \text{Pa} \approx 2{,}45\ \text{bar}}.$$

### Q19

**Rédaction.** $[D_V] = \text{m}^3\text{·s}^{-1}$ et $[\Delta P] = \text{Pa} = \text{N·m}^{-2} = \dfrac{\text{N·m}}{\text{m}^3} = \text{J·m}^{-3}$.
$$\begin{aligned}
[D_V\,\Delta P_\text{pertes}] &= \text{m}^3\text{·s}^{-1}\times\text{J·m}^{-3} \\
\text{m}^3\text{·s}^{-1}\times\text{J·m}^{-3} &= \text{J·s}^{-1} \\
\text{J·s}^{-1} &= \text{W}.\quad\blacksquare
\end{aligned}$$

### Q20

**Rédaction.** Entre la surface libre (0) et G, avec apport de la pompe et pertes de charge :
$$\frac{P_u}{D_V} = (P_G - P_0) + \tfrac12\rho(v_G^2 - v_0^2) + \rho g (z_G - z_0) + \Delta P_\text{pertes}.$$
Or $P_0 = P_G = P_\text{atm}$ et $v_0\approx 0$ (grande surface).

La dénivellation de la surface libre au point G vaut $z_G - z_0 = L_2 - p$.

Avec $L_2 = 25$ m et $p = 1{,}0$ m : $z_G - z_0 = 24$ m. D'où
$$\boxed{P_u = D_V\!\left[\tfrac12\rho v_G^2 + \rho g (L_2 - p) + \Delta P_\text{pertes}\right]}.$$

### Q21

**Rédaction.**
$$P_u = 10^{-2}\!\left[\tfrac12\times10^3\times2^2 + 10^3\times10\times24 + 2\times10^5\right] = 10^{-2}\,[2000+240000+200000].$$
$$\begin{aligned}
P_u &= 10^{-2}\times4{,}42\times10^{5} \\
10^{-2}\times4{,}42\times10^{5} &= \boxed{4{,}4\times10^{3}\ \text{W} = 4{,}4\ \text{kW}}.
\end{aligned}$$

### Q22

**Rédaction.** Le rendement est $\eta = \dfrac{P_u}{P_\text{elec}}$ (puissance utile sur puissance absorbée), donc
$$\begin{aligned}
P_\text{elec} &= \dfrac{P_u}{\eta} \\
\dfrac{P_u}{\eta} &= \dfrac{4{,}4\times10^{3}}{0{,}60} \\
\dfrac{4{,}4\times10^{3}}{0{,}60} &= \boxed{7{,}4\times10^{3}\ \text{W} = 7{,}4\ \text{kW}}.
\end{aligned}$$

### Q23

**Rédaction.** $P_u = \rho D_V g\,(HMT)$ donc
$$\begin{aligned}
HMT &= \dfrac{P_u}{\rho D_V g} \\
\dfrac{P_u}{\rho D_V g} &= \dfrac{4{,}42\times10^{3}}{10^{3}\times10^{-2}\times10} \\
\dfrac{4{,}42\times10^{3}}{10^{3}\times10^{-2}\times10} &= \boxed{44\ \text{mCE}}.
\end{aligned}$$

### Q24

**Rédaction.** Le point de fonctionnement est $D_V = 36\ \text{m}^3\text{·h}^{-1}$, soit $10\ \text{L·s}^{-1}$, pour $HMT \approx 44$ mCE.

La courbe caractéristique qui passe juste au-dessus de ce point est celle de la roue $\boxed{\varnothing\,195}$.

Le second abaque donne alors $P \approx 8$–$9$ kW, inférieur à $P_\text{max} = 22$ kW : compatible avec la puissance absorbée estimée (7,4 kW).

### Q25

**Rédaction.** Sur l'abaque, les courbes de rendement $\eta$ (en %) atteignent leur maximum, $\approx 78\%$, pour des débits bien plus élevés, de l'ordre de $80$–$120\ \text{m}^3\text{·h}^{-1}$.

À $D_V = 36\ \text{m}^3\text{·h}^{-1}$, proche du débit minimal, le rendement lu n'est que de $50$–$60\%$.

La pompe **ne fonctionne donc pas à son régime optimal**.

---


# Partie III — Chauffage de l'eau de la piscine

### Q26

**Rédaction.** Système : l'eau du bassin (masse $m = \rho V$). Énergie à fournir :
$$\begin{aligned}
Q &= m\,c_\text{eau}\,\Delta\theta \\
m\,c_\text{eau}\,\Delta\theta &= \rho V c_\text{eau}(\theta_f-\theta_i) \\
\rho V c_\text{eau}(\theta_f-\theta_i) &= 10^{3}\times200\times4{,}2\times10^{3}\times6 \\
10^{3}\times200\times4{,}2\times10^{3}\times6 &= 5{,}0\times10^{9}\ \text{J}.
\end{aligned}$$
La puissance étant une énergie par unité de temps, $\Delta t = \dfrac{Q}{P}$ :
$$\begin{aligned}
\Delta t &= \dfrac{5{,}04\times10^{9}}{10^{5}} \\
\dfrac{5{,}04\times10^{9}}{10^{5}} &= 5{,}04\times10^{4}\ \text{s} \\
5{,}04\times10^{4}\ \text{s} &= \dfrac{50400}{3600} \approx \boxed{14\ \text{h}}.
\end{aligned}$$

### Q27

**Rédaction.** Combustion complète du butane dans le dioxygène :
$$\boxed{\mathrm{C_4H_{10(g)}} + \tfrac{13}{2}\,\mathrm{O_{2(g)}} \longrightarrow 4\,\mathrm{CO_{2(g)}} + 5\,\mathrm{H_2O_{(l)}}}.$$

### Q28

**Rédaction.** $P = PC\times D_m$ donc $D_m = \dfrac{P}{PC} = \dfrac{10^{5}}{50\times10^{3}} = 2{,}0\ \text{g·s}^{-1}$.
En g·min${-1}$ : $D_m = 2{,}0\times60 = \boxed{1{,}2\times10^{2}\ \text{g·min}^{-1}}$.

### Q29

**Rédaction.** $M(\mathrm{C_4H_{10}}) = 4\times12 + 10\times1 = 58\ \text{g·mol}^{-1}$.
Par minute : $n_\text{but} = \dfrac{120}{58} = 2{,}07\ \text{mol}$.
Stœchiométrie : $1\ \text{mol}$ de butane $\to 4\ \text{mol}$ de CO$_{2}$, donc $n_{\mathrm{CO_2}} = 4\times2{,}07 = 8{,}3\ \text{mol}$.
Avec $M(\mathrm{CO_2}) = 44\ \text{g·mol}^{-1}$ :
$$m_{\mathrm{CO_2}} = 8{,}3\times44 \approx \boxed{3{,}6\times10^{2}\ \text{g·min}^{-1}}\;(\approx 0{,}36\ \text{kg·min}^{-1}).$$

### Q30

**Rédaction.** $\Delta h_\text{vap}(0\,^\circ\text{C}) = h''(0\,^\circ\text{C}) - h'(0\,^\circ\text{C})$, différence des abscisses des deux bornes du palier à $0\,^\circ$C. La lecture du diagramme du DR donne $\boxed{\Delta h_\text{vap}\approx 3{,}7\times10^{2}\ \text{kJ·kg}^{-1}}$ (ordre de grandeur lu).

### Q31

**Rédaction.** $\Delta h_\text{vap}$ **décroît** quand $T$ augmente et s'annule à la température critique $T_c$ (sommet du dôme).

[Figure : courbe décroissante $\Delta h_\text{vap}(T)$, partant d'une valeur élevée à basse température et atteignant 0 à $T_c$.]

### Q32

**Rédaction.** Placement sur le diagramme des frigoristes :
- **A** : vapeur saturée à $0\,^\circ$C, 5 bar (sur la courbe de rosée) ;
- **B** : vapeur surchauffée, 15 bar, $80\,^\circ$C ;
- **C** : liquide saturé à 15 bar (sur la courbe d'ébullition) ;
- **D** : détente isenthalpique depuis C jusqu'à 5 bar (verticale, $h_D = h_C$), point dans le domaine diphasé.

Le cycle A→B→C→D→A se parcourt dans le **sens horaire** sur le diagramme $(\ln P,\,h)$.

[Figure : dôme de saturation ; A sur la rosée (bas), B à droite dans la zone surchauffée, C sur l'ébullition (haut), D sous le dôme à gauche à la verticale de C ; flèches A→B→C→D→A.]

### Q33

**Rédaction.** $h_D = h_C$. Le point D est un **mélange liquide–vapeur** à 5 bar. La lecture de l'iso-titre passant par D donne $\boxed{x_g \approx 0{,}3}$.

### Q34

**Rédaction.** *Premier principe industriel* (par unité de masse, variations d'énergie cinétique et potentielle négligées) : $\Delta h = w + q$, où $w$ est le travail indiqué massique et $q$ le transfert thermique massique.
La compression A→B est adiabatique ($q=0$) :
$$w_{AB} = h_B - h_A.$$
Lecture du diagramme : $h_A \approx 565\ \text{kJ·kg}^{-1}$ et $h_B \approx 620\ \text{kJ·kg}^{-1}$, d'où
$$\boxed{w_{AB} = h_B - h_A \approx 55\ \text{kJ·kg}^{-1}} \;(>0,\ \text{reçu par le fluide}).$$

### Q35

**Rédaction.** Au condenseur B→C, transformation isobare, le travail indiqué est nul : $q_\text{cond} = h_C - h_B$.
Lecture : $h_C \approx 455\ \text{kJ·kg}^{-1}$, d'où
$$\boxed{q_\text{cond} = h_C - h_B \approx 455 - 620 = -1{,}65\times10^{2}\ \text{kJ·kg}^{-1}}\;(<0,\ \text{chaleur cédée à la source chaude}).$$

### Q36

**Rédaction.**
$$\varepsilon = \dfrac{|q_\text{cond}|}{w_{AB}} = \dfrac{165}{55} \approx \boxed{3{,}0}.$$

### Q37

**Rédaction.** $D_m = \dfrac{P}{|q_\text{cond}|} = \dfrac{100\times10^{3}}{165\times10^{3}} \approx \boxed{0{,}6\ \text{kg·s}^{-1}}$.

### Q38

**Rédaction.** $\varepsilon = \dfrac{P}{P_\text{comp}}$, d'où
$$P_\text{comp} = \dfrac{P}{\varepsilon} = \dfrac{100}{3{,}0} \approx \boxed{33\ \text{kW}}.$$

### Q39

**Rédaction.** *Hypothèses :* ALI idéal (courants d'entrée nuls, $v_+ = v_-$), rétroaction sur la borne (–) assurant le fonctionnement linéaire. La borne (+) est à la masse, donc $v_- = 0$ (masse virtuelle). Loi des nœuds en (–) (courant d'entrée nul) :
$$\begin{aligned}
\dfrac{E - 0}{R_1} + \dfrac{u_1 - 0}{R_\text{Pt}} &= 0 \\
0 &\;\Longrightarrow\; u_1 \\
u_1 &= -\dfrac{R_\text{Pt}}{R_1}E.
\end{aligned}$$
Avec $R_\text{Pt} = R_0(1+a\theta)$ :
$$\boxed{u_1 = -\dfrac{R_0(1+a\theta)}{R_1}\,E}.$$

### Q40

**Rédaction.** Une limitation possible : la **saturation en tension** de la sortie (bornée à $\pm V_\text{sat}$) — si $\frac{R_\text{Pt}}{R_1}E$ dépasse $V_\text{sat}$, le montage ne fonctionne plus en linéaire. (On pourrait aussi citer la saturation en courant de sortie.)

### Q41

**Rédaction.** La sensibilité est $s = \left|\dfrac{\mathrm d u_1}{\mathrm d\theta}\right|$. Or $\dfrac{\mathrm d u_1}{\mathrm d\theta} = -\dfrac{R_0\,a}{R_1}E$, donc
$$\boxed{s = \dfrac{R_0\,a\,E}{R_1}}\quad(\text{en V·}^\circ\text{C}^{-1}).$$

### Q42

**Rédaction.** $s = \dfrac{R_0\,a\,E}{R_1} = a\,E = 3{,}85\times10^{-3}\times1{,}0 = \boxed{3{,}85\times10^{-3}\ \text{V·}^\circ\text{C}^{-1}}$ ($\approx 3{,}85\ \text{mV·}^\circ\text{C}^{-1}$).

### Q43

**Rédaction.** Un convertisseur analogique-numérique possède un **quantum** (plus petite variation de tension détectable). La sensibilité $s\approx 3{,}85\ \text{mV·}^\circ\text{C}^{-1}$ étant faible, une variation de quelques dixièmes de degré engendre une variation de tension inférieure au quantum du CAN : les petites variations de température ne seraient pas numérisées. Il faut **amplifier** le signal avant conversion.

### Q44

**Rédaction.** Le spectre d'amplitude comporte **une raie à $f=0$ d'amplitude 2 V** (composante continue) et **une raie à 50 Hz d'amplitude 3 V**. C'est le **graphe n°2**.
- Graphe n°1 : raie à 50 Hz seule, la composante continue est oubliée.
- Graphe n°3 : raies harmoniques multiples, qui n'existent pas ici (signal à deux composantes seulement).
- Graphe n°4 : représentation temporelle, non un spectre.

$\boxed{\text{Graphe n°2}}$

### Q45

**Rédaction.**
- En **basses fréquences** : le condensateur se comporte comme un interrupteur ouvert ; aucun courant ne traverse $R$, donc $u_s = u_e$ (gain 1).
- En **hautes fréquences** : le condensateur se comporte comme un fil ; $u_s = 0$.

[Figure : schéma BF (C remplacé par un interrupteur ouvert, $u_s=u_e$) ; schéma HF (C remplacé par un fil, $u_s=0$).]

C'est un **filtre passe-bas**. Il laisse passer la composante continue (0 Hz) et atténue la composante à 50 Hz : il permet bien d'**isoler la composante continue**, à condition que la fréquence de coupure soit $\ll 50$ Hz.

### Q46

**Rédaction.** $H_0$ est le **gain statique** (gain en continu, $\omega\to 0$). D'après l'étude BF (Q45), $u_s = u_e$ en continu, donc $\boxed{H_0 = 1}$.

### Q47

**Rédaction.** Pour $\omega \ll \omega_c$, $|H|\to H_0 = 1$, donc $G_\text{dB} = 20\log|H| = 20\log 1 = \boxed{0\ \text{dB}}$.

### Q48

**Rédaction.** *Définition :* la fréquence de coupure à $-3$ dB est la fréquence pour laquelle le gain chute de 3 dB par rapport à sa valeur maximale, c'est-à-dire $|H| = \dfrac{H_0}{\sqrt 2}$.
Elle correspond à $\omega_c = 1/(RC)$, soit
$$\boxed{f_c = \dfrac{1}{2\pi RC}}.$$

### Q49

**Rédaction.**
- Composante continue (2 V, $f=0$) : $\underline H(0)=1$, transmise intacte $\to 2$ V.
- Composante à 50 Hz : $\dfrac{f}{f_c} = \dfrac{50}{0{,}5} = 100$. $|\underline H| = \dfrac{1}{\sqrt{1+100^2}} \approx \dfrac{1}{100} = 10^{-2}$ ; déphasage $\varphi = -\arctan(100) \approx -1{,}56\ \text{rad}\;(\approx -90^\circ)$.
  Amplitude de sortie : $3\times10^{-2} = 0{,}03$ V.

$$\boxed{u_s(t) \approx 2 + 0{,}03\cos(2\pi\,50\,t - 1{,}56)\ \text{(V)}}.$$

**Conclusion.** La composante à 50 Hz est atténuée d'un facteur $\sim 100$ (de 3 V à 0,03 V) tandis que la composante continue (porteuse de l'information de température) est conservée : le filtre remplit bien sa fonction.

---


# Partie IV — Traitement de l'eau

### Q50

**Rédaction.** O ($Z=8$) : $1s^2\,2s^2\,2p^4$ → **6 électrons de valence** ($2s^2\,2p^4$).
H ($Z=1$) : $1s^1$ → **1 électron de valence**.

### Q51

**Rédaction.** $\mathrm{H_2O_2}$ : chaque atome d'oxygène forme une liaison O–H et une liaison O–O et porte **deux doublets non liants**. Schéma de Lewis :
$$\text{H}-\overset{\displaystyle ..}{\underset{\displaystyle ..}{\text{O}}}-\overset{\displaystyle ..}{\underset{\displaystyle ..}{\text{O}}}-\text{H}$$
(deux doublets non liants sur chaque O ; règle de l'octet vérifiée sur chaque O : 2 liaisons + 2 doublets non liants).

### Q52

**Rédaction.** La liaison O–O unit deux atomes **identiques** (même électronégativité), elle n'est donc **pas polarisée**.

### Q53

**Rédaction.** Nombre d'oxydation de l'oxygène :
- $\mathrm{O_2}$ : corps simple → $\boxed{0}$ ;
- $\mathrm{H_2O}$ : $n.o.(\text{H})=+\text{I}$, molécule neutre → $n.o.(\text{O}) = \boxed{-\text{II}}$ ;
- $\mathrm{H_2O_2}$ : $2(+\text{I}) + 2\,n.o.(\text{O}) = 0$ → $n.o.(\text{O}) = \boxed{-\text{I}}$.

### Q54

**Rédaction.**
$$\mathrm{H_2O_2}/\mathrm{H_2O}:\quad \mathrm{H_2O_2} + 2\,\mathrm{H^+} + 2\,e^- = 2\,\mathrm{H_2O}$$
$$\mathrm{O_2}/\mathrm{H_2O_2}:\quad \mathrm{O_2} + 2\,\mathrm{H^+} + 2\,e^- = \mathrm{H_2O_2}$$

### Q55

**Rédaction.** Sur le diagramme, $\mathrm{H_2O_2}$ apparaît comme **oxydant** (couple $\mathrm{O_2}/\mathrm{H_2O_2}$, domaine bas) **et** comme **réducteur** (couple $\mathrm{H_2O_2}/\mathrm{H_2O}$, domaine haut). Ses deux domaines de stabilité sont **disjoints** : $\mathrm{H_2O_2}$ n'est donc pas thermodynamiquement stable, il se **dismute** :
$$\boxed{2\,\mathrm{H_2O_{2(aq)}} \longrightarrow 2\,\mathrm{H_2O_{(l)}} + \mathrm{O_{2(g)}}}.$$

### Q56

**Rédaction.** Il s'agit d'une **dismutation** (une même espèce joue simultanément le rôle d'oxydant et de réducteur).

### Q57

**Rédaction.** $\mathrm{MnO_4^-} + 8\mathrm{H^+} + 5e^- = \mathrm{Mn^{2+}} + 4\mathrm{H_2O}$ (×2 → 10 $e^-$) et $\mathrm{H_2O_2} = \mathrm{O_2} + 2\mathrm{H^+} + 2e^-$ (×5 → 10 $e^-$) : $n = 10$ électrons échangés.
$$\boxed{\Delta_r G^\circ = -n\,\mathcal F\,(E^\circ_1 - E^\circ_2) = -10\,\mathcal F\,(1{,}51 - 0{,}69)}.$$

### Q58

**Rédaction.** $\Delta_r G^\circ = -RT\ln K^\circ$, donc $\ln K^\circ = \dfrac{n\mathcal F(E^\circ_1 - E^\circ_2)}{RT}$. Avec $\dfrac{RT}{\mathcal F}\ln(a) = 0{,}06\log(a)$ :
$$\begin{aligned}
\log K^\circ &= \dfrac{n(E^\circ_1 - E^\circ_2)}{0{,}06} \\
\dfrac{n(E^\circ_1 - E^\circ_2)}{0{,}06} &= \dfrac{10\times(1{,}51-0{,}69)}{0{,}06} \\
\dfrac{10\times(1{,}51-0{,}69)}{0{,}06} &= \dfrac{8{,}2}{0{,}06} \approx 137.
\end{aligned}$$
$$\boxed{K^\circ \approx 10^{137}}.$$
$K^\circ$ étant gigantesque, la réaction est **quasi totale** : elle convient comme réaction support de titrage.

### Q59

**Rédaction.** Prélever **10,0 mL** de la solution commerciale à l'aide d'une **pipette jaugée** de 10,0 mL, les verser dans une **fiole jaugée** de 100,0 mL, compléter avec de l'eau distillée jusqu'au trait de jauge et homogénéiser. On obtient 100,0 mL de solution (S) dix fois moins concentrée.

### Q60

**Rédaction.** Dispositif de titrage colorimétrique :

[Figure : burette graduée (support à burette) contenant la solution de $\mathrm{MnO_4^-}$ violette ; sous la burette, un erlenmeyer posé sur un agitateur magnétique contenant 10,0 mL de (S) acidifiée + barreau aimanté. Repérage de l'équivalence au changement de couleur (persistance de la teinte violette).]

### Q61

**Rédaction.** $n(\mathrm{MnO_4^-})_\text{éq} = c_2\,v_\text{éq} = 0{,}020\times16{,}0\times10^{-3} = 3{,}2\times10^{-4}\ \text{mol}$.
$$\begin{aligned}
n(\mathrm{H_2O_2}) &= \dfrac{5}{2}\,n(\mathrm{MnO_4^-}) \\
\dfrac{5}{2}\,n(\mathrm{MnO_4^-}) &= 2{,}5\times3{,}2\times10^{-4} \\
2{,}5\times3{,}2\times10^{-4} &= 8{,}0\times10^{-4}\ \text{mol}.
\end{aligned}$$
$$\begin{aligned}
c_1 &= \dfrac{n(\mathrm{H_2O_2})}{V} \\
\dfrac{n(\mathrm{H_2O_2})}{V} &= \dfrac{8{,}0\times10^{-4}}{10{,}0\times10^{-3}} \\
\dfrac{8{,}0\times10^{-4}}{10{,}0\times10^{-3}} &= \boxed{8{,}0\times10^{-2}\ \text{mol·L}^{-1}}.
\end{aligned}$$
La solution (S) étant diluée 10 fois, la solution commerciale a pour concentration :
$$c = 10\,c_1 = \boxed{0{,}80\ \text{mol·L}^{-1}}.$$

### Q62

**Rédaction.** Décomposition : $2\,\mathrm{H_2O_2}\to 2\,\mathrm{H_2O} + \mathrm{O_2}$, donc $n(\mathrm{O_2}) = \tfrac12\,n(\mathrm{H_2O_2})$.
Dans 1,0 L de solution commerciale : $n(\mathrm{H_2O_2}) = 0{,}80\ \text{mol}$, donc $n(\mathrm{O_2}) = 0{,}40\ \text{mol}$.
$$\begin{aligned}
V(\mathrm{O_2}) &= n(\mathrm{O_2})\,V_m \\
n(\mathrm{O_2})\,V_m &= 0{,}40\times22{,}4 \\
0{,}40\times22{,}4 &= 9{,}0\ \text{L}.
\end{aligned}$$
$$\boxed{\text{Titre} \approx 9\ \text{volumes}}.$$

### Q63

**Rédaction.** Vitesse volumique de disparition de l'ion hypochlorite :
$$\boxed{v = -\dfrac{\mathrm d[\mathrm{ClO^-}]}{\mathrm dt}}\;(>0).$$

### Q64

**Rédaction.** On trace la tangente à la courbe en $t=0$ (partant de $[\mathrm{ClO^-}]_0 = 2{,}0\ \text{mol·L}^{-1}$). Sa pente, lue graphiquement, vaut environ $-0{,}3\ \text{mol·L}^{-1}\text{·semaine}^{-1}$ (la tangente couperait l'axe des temps vers $t\approx 7$ semaines). D'où
$$\boxed{v(0) \approx 0{,}3\ \text{mol·L}^{-1}\text{·semaine}^{-1}}.$$

### Q65

**Rédaction.** La vitesse **diminue** au cours du temps (la courbe s'aplatit). Origine : la vitesse dépend de la concentration du réactif $\mathrm{ClO^-}$ ; comme celle-ci diminue, la vitesse de disparition décroît.

### Q66

**Rédaction.** Pour un ordre 2 par rapport à $\mathrm{ClO^-}$ :
$$\boxed{v = k\,[\mathrm{ClO^-}]^2}.$$

### Q67

**Rédaction.**
$$\begin{aligned}
t &= 6{,}5 : \dfrac{v}{[\mathrm{ClO^-}]^2} \\
6{,}5 : \dfrac{v}{[\mathrm{ClO^-}]^2} &= \dfrac{0{,}076}{1^2} \\
\dfrac{0{,}076}{1^2} &= 0{,}076\ ; \qquad t \\
0{,}076\ ; \qquad t &= 19{,}5 : \dfrac{v}{[\mathrm{ClO^-}]^2} \\
19{,}5 : \dfrac{v}{[\mathrm{ClO^-}]^2} &= \dfrac{0{,}019}{0{,}5^2} \\
\dfrac{0{,}019}{0{,}5^2} &= \dfrac{0{,}019}{0{,}25} \\
\dfrac{0{,}019}{0{,}25} &= 0{,}076.
\end{aligned}$$
Le rapport $k = v/[\mathrm{ClO^-}]^2 = 0{,}076\ \text{L·mol}^{-1}\text{·semaine}^{-1}$ est **constant** : l'hypothèse d'une réaction d'ordre 2 est bien vérifiée. $\blacksquare$

### Q68

**Rédaction.** La décomposition étant d'autant plus rapide que la température est élevée (loi d'Arrhenius : $k$ croît avec $T$), il convient de **stocker les solutions de traitement au frais** (et à l'abri de la lumière, en récipient fermé) pour ralentir la décomposition et allonger leur durée de conservation.

**FIN**


**FIN**
