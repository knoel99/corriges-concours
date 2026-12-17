# CCINP TSI — Physique-Chimie 2024 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Cinq parties indépendantes « Physique-chimie dans la cuisine » : plaque à induction (Q1–Q18), machine à eau pétillante (Q19–Q34), réfrigérateur (Q35–Q46), bouteille de vin (Q47–Q57), expérience au four micro-ondes (Q58). Les 58 questions sont traitées dans l'ordre du sujet.

---

# Partie I — Plaque à induction

### Q1

Équation de Maxwell-Ampère : $\overrightarrow{\operatorname{rot}}\,\vec B=\mu_0\vec j+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}$.

### Q2

En ARQS (régimes lentement variables), le terme de déplacement est négligeable : $\overrightarrow{\operatorname{rot}}\,\vec B=\mu_0\vec j$.

### Q3

Par Stokes, $\oint_{\mathcal C}\vec B\cdot d\vec\ell=\iint_{\Sigma}\overrightarrow{\operatorname{rot}}\,\vec B\cdot d\vec S=\mu_0\iint_{\Sigma}\vec j\cdot d\vec S=\mu_0 I_{\text{enlacé}}$ : **théorème d'Ampère** $\oint\vec B\cdot d\vec\ell=\mu_0 I_{\text{enlacé}}$, le contour $\mathcal C$ étant orienté par la règle de la main droite par rapport au courant.

### Q4

Invariance par rotation autour du fil et par translation selon $z$ ; symétrie par rapport au plan contenant le fil : $\vec B=B(R)\,\vec u_\theta$ (champ orthoradial, ne dépend que de $R$).

### Q5

Contour d'Ampère : cercle de rayon $R$ centré sur le fil. Alors $\oint\vec B\cdot d\vec\ell=2\pi R\,B(R)=\mu_0 I$, donc $\vec B=\frac{\mu_0 I}{2\pi R}\vec u_\theta$.

### Q6

Par symétrie de révolution, $\vec B$ est porté par l'axe $(Oz)$ ; le sens est donné par la règle de la main droite (spire parcourue dans le sens direct autour de $Oz$ ⇒ $\vec B$ selon $+\vec u_z$ au centre).

### Q7

$\sin\alpha=\frac{r}{\sqrt{r^2+x^2}}$, donc $B=B_0\sin^3\alpha=B_0\frac{r^3}{(r^2+x^2)^{3/2}}$ avec $B_0=\frac{\mu_0 I}{2r}$.

### Q8

$B\approx B_0\left(1-\frac{3x^2}{2r^2}\right)$. À 10 % près, $B\ge0{,}9B_0$ ssi $\frac{3x^2}{2r^2}\le0{,}1$, soit $x\le r\sqrt{\frac{2}{30}}\approx0{,}26\,r$.

### Q9

Le champ est uniforme selon $\vec u_z$, la spire (S) a pour surface $S=\pi r_2^2$ : $\Phi=B_0\cos(\omega t)\,\pi r_2^2$.

### Q10

Loi de Faraday : $e=-\frac{d\Phi}{dt}=\pi r_2^2B_0\omega\sin(\omega t)$.

### Q11

Circuit résistif (inductance négligée) : $i(t)=\frac{e(t)}{R}=\frac{\pi r_2^2B_0\omega}{R}\sin(\omega t)$.

### Q12

$P(t)=Ri(t)^2=\frac{(\pi r_2^2B_0\omega)^2}{R}\sin^2(\omega t)$.

### Q13

$\langle\sin^2(\omega t)\rangle=\frac12$, donc $P_{\text{moy}}=\frac{(\omega B_0\pi r_2^2)^2}{2R}$.

### Q14

Par **conduction thermique** dans l'acier du fond de la casserole.

### Q15

La plaque à induction chauffe directement le récipient (pas de résistance intermédiaire) : meilleur rendement énergétique et chauffe plus rapide.

### Q16

ARQS valide si les dimensions du dispositif sont très inférieures à la longueur d'onde $\lambda=\frac c f=\frac{3{,}0\cdot10^8}{60\cdot10^3}=5\cdot10^3$ m $=5$ km. Ici $r_1,r_2,z_0$ de l'ordre du cm, donc très inférieurs à 5 km : l'ARQS est justifiée.

### Q17

L'équation de diffusion $\frac{\partial T}{\partial t}=D\frac{\partial^2T}{\partial x^2}$ comporte une dérivée première en temps : elle n'est pas invariante par $t\to-t$ (contrairement à l'équation des ondes) : la diffusion est **irréversible** (l'entropie augmente).

### Q18

Analyse dimensionnelle : $D=\frac{\lambda}{\rho c}$ (m²/s), donc $\tau\sim\frac{L^2}{D}=\frac{\rho c L^2}{\lambda}$. Numériquement : $\tau\sim\frac{8000\times1000\times(0{,}20)^2}{16}=2\cdot10^4$ s, soit environ **5 à 6 heures** : le manche met des heures à refroidir.

---

# Partie II — Machine à eau pétillante

### Q19

Lewis : H$^{\bullet}$-Ö-H$^{\bullet}$ (deux liaisons O–H, deux doublets non liants sur O) ; O=C=O (deux doubles liaisons, deux doublets non liants sur chaque O).

### Q20

VSEPR : H$_2$O est de type AX$_2$E$_2$ (4 doublets autour de O) : géométrie **coudée** (angle ≈ 104,5°) ; CO$_2$ est AX$_2$ (2 doubles liaisons) : **linéaire** (180°).

### Q21

Le moment dipolaire résultant est dirigé selon la bissectrice, vers l'oxygène (plus électronégatif que H) : la molécule d'eau est **polaire**.

### Q22

L'eau possède des **liaisons hydrogène** intermoléculaires (fortes), contrairement à CO$_2$ (molécules apolaires, interactions de Van der Waals faibles) : **$T_{\text{éb}}$(H$_2$O) = 100 °C > $T_{\text{sub}}$(CO$_2$) ≈ −78 °C**.

### Q23

$\Delta_rH^\circ=\Delta_fH^\circ(\mathrm{CO_2(aq)})-\Delta_fH^\circ(\mathrm{CO_2(g)})=-413{,}8-(-393{,}5)=-20{,}3$ kJ·mol$^{-1}<0$ : la dissolution est **exothermique**.

### Q24

Van't Hoff : $\frac{d\ln K^\circ}{dT}=\frac{\Delta_rH^\circ}{RT^2}<0$ : $K^\circ$ **diminue** quand $T$ augmente ; par la loi de Van't Hoff sur le déplacement d'équilibre, le système évolue dans le sens **inverse** (dégazage, CO$_2$ gazeux).

### Q25

Oui : le tableau montre que la solubilité du CO$_2$ diminue quand la température augmente, en accord avec le caractère exothermique.

### Q26

$Q_r=\dfrac{[\mathrm{CO_2(aq)}]/c^\circ}{p_{\mathrm{CO_2}}/p^\circ}$ (avec $c^\circ=1$ mol·L$^{-1}$, $p^\circ=1$ bar).

### Q27

Si $p_{\mathrm{CO_2}}$ augmente à $T$ fixé, $Q_r$ diminue ($<K^\circ$) : le milieu évolue dans le **sens direct** (dissolution de CO$_2$) pour rétablir l'équilibre.

### Q28

$\mu_{\mathrm{CO_2},g}(T,p)=\mu^\circ(T)+RT\ln\frac{p_{\mathrm{CO_2}}}{p^\circ}$.

### Q29

$\mu_{\mathrm{CO_2},aq}(T)=\mu^{*\circ}(T)+RT\ln\frac{[\mathrm{CO_2}]}{c^\circ}$ (soluté infiniment dilué).

### Q30

À l'équilibre, $\mu_g=\mu_{aq}$ : $\mu^\circ+RT\ln\frac p{p^\circ}=\mu^{*\circ}+RT\ln\frac{[\mathrm{CO_2}]}{c^\circ}$, d'où $[\mathrm{CO_2}]=k\,p$ avec $k=\frac{c^\circ}{p^\circ}\exp\frac{\mu^\circ-\mu^{*\circ}}{RT}$ (constante à $T$ fixée, indépendante de $P$ totale).

### Q31

$[\mathrm{CO_2}]=k\,p=0{,}025\times4{,}0=0{,}10$ mol·L$^{-1}$.

### Q32

$m=nM=0{,}10\times44\times1{,}0=4{,}4$ g de CO$_2$ dans 1,0 L.

### Q33

Équilibre (2) : $K_2^\circ=10^{-6{,}4}=\dfrac{[\mathrm{HCO_3^-}][\mathrm{H_3O^+}]}{[\mathrm{CO_2}]}$ (eau en excès). Acide faible : $[\mathrm{H_3O^+}]\approx\sqrt{K_2^\circ[\mathrm{CO_2}]}=\sqrt{10^{-6{,}4}\times0{,}10}=10^{-3{,}7}$, donc **$\mathrm{pH}=3{,}7$**.

### Q34

Bilan thermique à $T_f=10$ °C. Le thé (0,10 kg d'eau, $c=4{,}0$ kJ·kg$^{-1}$·K$^{-1}$) cède $Q_1=mc(T_f-T_i)=0{,}1\times4000\times(-10)=-4000$ J. Les glaçons (masse $m_g$, de $-15$ °C à 10 °C) reçoivent : réchauffement glace $m_g\times2000\times15$, fusion $m_g\times3{,}3\cdot10^5$, réchauffement eau $m_g\times4000\times10$ ; total $m_g\times(3\cdot10^4+3{,}3\cdot10^5+4\cdot10^4)=m_g\times4{,}0\cdot10^5$. Équilibre adiabatique : $m_g\times4{,}0\cdot10^5=4000$ ⇒ $m_g=0{,}010$ kg $=\boxed{10\text{ g}}$ (soit environ **un glaçon**).

---

# Partie III — Réfrigérateur à compresseur

### Q35

Le fluide reçoit de la chaleur de la source froide : $Q_f>0$ ; il cède de la chaleur à la source chaude : $Q_c<0$ ; il reçoit du travail du compresseur : $W>0$.

### Q36

Source froide = intérieur du réfrigérateur (évaporateur) ; source chaude = air de la cuisine (condenseur à l'arrière).

### Q37

Dans le condenseur, le fluide cède de la chaleur à l'air ambiant : sa température est **supérieure** à celle de l'air ambiant.

### Q38

Lecture du diagramme enthalpique du R134a : a) $P_e\approx2{,}0$ bar, $P_c\approx10$ bar ; b) titre en vapeur au point 4 : $x_v\approx0{,}35$ (lecture) ; c) $T_2\approx350$ K (≈ 70–80 °C, lecture).

### Q39

Premier principe en écoulement stationnaire unidimensionnel : $\Delta h+\Delta e_c+\Delta e_p=w+q$ (variation d'enthalpie massique + énergie cinétique + énergie potentielle = travail indiqué + chaleur reçus, par unité de masse).

### Q40

Sans variation d'altitude ni de vitesse : condenseur (isobare) : $q_c=h_3-h_2$ ; évaporateur : $q_f=h_1-h_4$ ; compresseur (adiabatique) : $w=h_2-h_1$ ; détente isenthalpique : $h_4=h_3$.

### Q41

$e_1=\frac{q_f}{|w|}=\frac{h_1-h_4}{h_2-h_1}\approx3{,}0$ (lecture enthalpique : $h_1-h_4\approx120$ kJ/kg, $h_2-h_1\approx40$ kJ/kg).

### Q42

Cycle réversible : fluide : $\Delta U=0=W+Q_f+Q_c$ ; entropie : $\Delta S=0=\frac{Q_f}{T_f}+\frac{Q_c}{T_c}$ (échanges réversibles). Donc $Q_c=-\frac{T_c}{T_f}Q_f$, $W=-Q_f-Q_c=Q_f\frac{T_c-T_f}{T_f}$, et $e_C=\frac{Q_f}{|W|}=\frac{T_f}{T_c-T_f}$.

### Q43

$T_f=276{,}15$ K, $T_c=296{,}15$ K : $e_C=\frac{276{,}15}{20}=13{,}8$. On a bien $e_1=3{,}0<13{,}8$ : prévisible car le cycle réel est irréversible (efficacité inférieure à celle de Carnot).

### Q44

Passage direct vapeur d'eau → glace : **condensation solide** (déposition).

### Q45

Deuxième principe sur le cycle : $0=\frac{Q_f}{T_f}+\frac{Q_c}{T_c}+S_c$ (entropie échangée + entropie créée), d'où $Q_c=-T_c\left(\frac{Q_f}{T_f}+S_c\right)$. Avec $Q_f>0$, $Q_c<0$ : $\frac{|Q_c|}{Q_f}=\frac{T_c}{T_f}+\frac{T_cS_c}{Q_f}=\alpha$, constante à $T_f,Q_f,S_c$ fixés.

### Q46

$e=\frac{Q_f}{|W|}=\frac{Q_f}{|Q_c|-Q_f}$ (1er principe). Donc $|W|=Q_f\left(\frac1e-1\right)$. Surconsommation relative : $\frac{|W_2|-|W_1|}{|W_1|}=\frac{1/e_2-1/e_1}{1/e_1-1}=\frac{1/1{,}50-1/3{,}0}{1/3{,}0-1}$... calcul direct : $\frac{1/e_2}{1/e_1}-1=\frac{e_1}{e_2}-1=\frac{3{,}0}{1{,}50}-1=1$, soit **+100 %** de consommation électrique.

---

# Partie IV — Bouteille de vin

### Q47

Loi de Fourier 1D : $\vec j=-\lambda\frac{\partial T}{\partial x}\vec u_x$ ; le flux réel va des hautes températures vers les basses (ici de l'air ambiant vers le vin, selon $-\vec u_x$ si $x$ pointe vers l'intérieur... selon le schéma : de l'extérieur chaud vers l'intérieur froid).

### Q48

Analogie : $T\leftrightarrow V$ (potentiel), $\phi$ (flux thermique) $\leftrightarrow I$ (intensité), $R_{th}$ $\leftrightarrow R$ (résistance). Loi d'Ohm thermique : $\Delta T=R_{th}\,\phi$.

### Q49

$R_{th}=\dfrac{T_i-T_S}{\phi}$.

### Q50

$\phi=\vec j\cdot\vec S=jS=\lambda S\frac{T_i-T_S}{e}$, donc $R_{th}=\frac{T_i-T_S}{\phi}=\frac e{\lambda S}$.

### Q51

Surfaces latérales totales : $S_{tot}=4\times L\times l=4\times0{,}20\times0{,}075=0{,}060$ m². $R_1=\frac e{\lambda S_{tot}}=\frac{3{,}0\cdot10^{-3}}{1{,}0\times0{,}060}=0{,}050$ K·W$^{-1}$.

### Q52

$[h]=\frac{[\phi]}{[S][T]}=\mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

### Q53

$R_2=\frac1{hS_{tot}}=\frac1{10\times0{,}060}=1{,}67$ K·W$^{-1}$, soit $R_2=\frac1{4hLl}$.

### Q54

$R_{tot}=R_1+R_2=0{,}050+1{,}67\approx1{,}7$ K·W$^{-1}$. La résistance est dominée par la convection : le vin se réchauffe lentement.

### Q55

Premier principe sur {vin + bouteille} : $C\frac{dT}{dt}=\frac{T_A-T}{R_{tot}}$, soit $\frac{dT}{dt}+\frac{T}{\tau}=K$ avec $\tau=R_{tot}C$ et $K=\frac{T_A}{R_{tot}C}=\frac{T_A}{\tau}$.

### Q56

Solution : $T(t)=T_A+(T_i-T_A)e^{-t/\tau}$. Avec $T_D=16$ °C, $T_A=22$ °C, $T_i=8$ °C, $\tau=5{,}4\cdot10^3$ s : $e^{-t/\tau}=\frac{T_D-T_A}{T_i-T_A}=\frac{-6}{-14}=\frac37$, donc $t=\tau\ln\frac73\approx5400\times0{,}847\approx4{,}6\cdot10^3$ s $\approx$ **76 min (≈ 1 h 15)**.

### Q57

Si $h$ augmente, $R_2=\frac1{hS}$ diminue, donc $R_{tot}$ et $\tau=R_{tot}C$ diminuent : la durée **diminue** (le vin chambrera plus vite).

---

# Partie V — Four à micro-ondes (question ouverte)

### Q58

L'onde dans la cavité est stationnaire : $\vec E(x,t)=2E_0\sin(\omega t)\sin(kx)\vec u_y$ avec $k=\frac{\omega}{c}=\frac{2\pi}{\lambda}$. Les **ventres** de champ électrique (où $|\sin(kx)|=1$) sont espacés de $\frac{\lambda}{2}$ : ce sont eux qui chauffent (et font fondre le chocolat). La tablette de largeur 70 mm fond à ses deux extrémités, distantes de $\frac{\lambda}{2}=70$ mm, donc $\lambda\approx140$ mm $=0{,}14$ m. Fréquence : $f=\frac c\lambda=\frac{3{,}0\cdot10^8}{0{,}14}\approx2{,}1\cdot10^9$ Hz $\approx$ **2 GHz**, en accord avec la fréquence usuelle des fours micro-ondes (2,45 GHz) à la précision de la mesure près.
