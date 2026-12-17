# CCINP TSI — Physique-Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cinq parties indépendantes « Physique-chimie dans la cuisine », 58 questions. **Partie I** : plaque à induction — Maxwell-Ampère, ARQS, théorème d'Ampère, champ du fil infini et de la spire, loi de Faraday, puissance Joule moyenne $\frac{(\omega B_0\pi r_2^2)^2}{2R}$, diffusion thermique. **Partie II** : eau pétillante — Lewis/VSEPR de H$_2$O et CO$_2$, dissolution de CO$_2$ (exothermique, loi de Henry $[\mathrm{CO_2}]=k\,p$), pH, bilan thermique du thé glacé. **Partie III** : réfrigérateur — signes, cycle de Carnot $e_C=\frac{T_f}{T_c-T_f}\approx13{,}8$, efficacité réelle ≈ 3,0, givre (+100 % de conso). **Partie IV** : bouteille de vin — loi de Fourier, analogie électrique, $R_{tot}\approx1{,}7$ K/W, équation différentielle $\frac{dT}{dt}+\frac T\tau=K$, durée ≈ 76 min. **Partie V** : micro-ondes — onde stationnaire, ventres espacés de $\lambda/2$, $f\approx2$ GHz. Questions les plus accessibles : Q1–Q3, Q14–Q15, Q19–Q22, Q35–Q37, Q47–Q50. Durée : 4 h sur l'ensemble.

---

# Partie I — Plaque à induction

### Q1

> [!INDICATION]
> Équation de Maxwell-Ampère complète (terme de déplacement inclus).

#### Solution

$\overrightarrow{\operatorname{rot}}\,\vec B=\mu_0\vec j+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}$.

### Q2

> [!INDICATION]
> En ARQS, on néglige le courant de déplacement.

#### Solution

$\overrightarrow{\operatorname{rot}}\,\vec B=\mu_0\vec j$ (magnétostatique).

### Q3

> [!INDICATION]
> Stokes sur Q2 ; préciser l'orientation contour/surface (règle de la main droite) et $I_{\text{enlacé}}$.

> [!METHODE]
> $\oint_{\mathcal C}\vec B\cdot d\vec\ell=\mu_0 I_{\text{enlacé}}$.

#### Solution

Théorème d'Ampère démontré.

### Q4

> [!INDICATION]
> Invariances (rotation autour du fil, translation selon $z$) et symétries (plans passant par le fil) : champ orthoradial.

#### Solution

$\vec B=B(R)\,\vec u_\theta$.

### Q5

> [!INDICATION]
> Cercle d'Ampère de rayon $R$ ; $B$ constant sur le contour et colinéaire à $d\vec\ell$.

#### Solution

$\vec B=\frac{\mu_0 I}{2\pi R}\vec u_\theta$.

> [!METHODE]
> Sur le cercle d'Ampère, $B$ est constant et $\vec B\parallel d\vec\ell$ : $\oint\vec B\cdot d\vec\ell=2\pi R B$.

### Q6

> [!INDICATION]
> Révolution autour de l'axe : $\vec B$ selon l'axe ; sens par la règle de la main droite.

#### Solution

$\vec B$ porté par $(Oz)$, sens donné par le courant.

### Q7

> [!INDICATION]
> $\sin\alpha=\frac r{\sqrt{r^2+x^2}}$ ; $B=B_0\sin^3\alpha$.

#### Solution

$B=B_0\frac{r^3}{(r^2+x^2)^{3/2}}$.

### Q8

> [!INDICATION]
> DL à l'ordre 2 : $B\approx B_0(1-\frac{3x^2}{2r^2})$ ; résoudre $\frac{3x^2}{2r^2}\le0{,}1$.

#### Solution

$x\le r\sqrt{2/30}\approx0{,}26\,r$.

### Q9

> [!INDICATION]
> Flux = champ uniforme × surface de la spire.

#### Solution

$\Phi=B_0\cos(\omega t)\,\pi r_2^2$.

### Q10

> [!INDICATION]
> Loi de Faraday : $e=-\frac{d\Phi}{dt}$.

#### Solution

$e=\pi r_2^2B_0\omega\sin(\omega t)$.

> [!METHODE]
> $e=-\frac{d\Phi}{dt}$ et $\frac{d}{dt}\cos(\omega t)=-\omega\sin(\omega t)$ : le signe moins de Faraday change le cosinus en sinus.

### Q11

> [!INDICATION]
> Loi d'Ohm sur la spire de résistance $R$ (inductance négligée).

#### Solution

$i(t)=\frac{\pi r_2^2B_0\omega}{R}\sin(\omega t)$.

### Q12

> [!INDICATION]
> $P(t)=Ri^2$.

#### Solution

$P(t)=\frac{(\pi r_2^2B_0\omega)^2}{R}\sin^2(\omega t)$.

### Q13

> [!INDICATION]
> Valeur moyenne de $\sin^2$ sur une période = $\frac12$.

#### Solution

$P_{\text{moy}}=\frac{(\omega B_0\pi r_2^2)^2}{2R}$.

> [!METHODE]
> Valeur moyenne de $\sin^2$ sur une période : $\langle\sin^2\rangle=\frac12$ (par linéarisation $\sin^2u=\frac{1-\cos2u}2$.

### Q14

> [!INDICATION]
> Transport de chaleur dans l'acier.

#### Solution

Conduction thermique.

### Q15

> [!INDICATION]
> Comparer les étages de conversion d'énergie.

#### Solution

Chauffage direct du récipient par courants de Foucault : meilleur rendement, plus rapide.

### Q16

> [!INDICATION]
> ARQS valide si $d\ll\frac c f$. Calculer $\frac c f$ avec $f=60$ kHz.

> [!METHODE]
> $\frac c f=\frac{3\cdot10^8}{6\cdot10^4}=5\cdot10^3$ m : quelques cm conviennent très bien.

#### Solution

$r_1,r_2,z_0\ll5$ km (quelques cm) : ARQS justifiée.

### Q17

> [!INDICATION]
> L'équation de diffusion n'est pas invariante par $t\to-t$.

#### Solution

Dérivée première en temps ⇒ irréversibilité (entropie créée positive).

### Q18

> [!INDICATION]
> Analyse dimensionnelle avec $D=\lambda/(\rho c)$ : $\tau\sim L^2/D$.

#### Solution

$\tau\sim\frac{\rho c L^2}{\lambda}\approx2\cdot10^4$ s ≈ 5–6 h.

---

# Partie II — Machine à eau pétillante

### Q19

> [!INDICATION]
> Lewis : compter les électrons de valence.

#### Solution

H$_2$O : 2 liaisons simples + 2 doublets non liants sur O ; CO$_2$ : 2 doubles liaisons.

### Q20

> [!INDICATION]
> VSEPR : nombre de doublets autour de l'atome central.

> [!METHODE]
> H$_2$O : AX$_2$E$_2$ ⇒ coudée ; CO$_2$ : AX$_2$ ⇒ linéaire.

#### Solution

Géométries VSEPR.

### Q21

> [!INDICATION]
> Somme vectorielle des moments de liaison ; électronégativités (O 3,4 > H 2,2).

#### Solution

Moment dipolaire selon la bissectrice vers O ; molécule **polaire**.

### Q22

> [!INDICATION]
> Liaisons hydrogène dans l'eau liquide.

#### Solution

$T_{\text{éb}}$(H$_2$O) = 100 °C >> CO$_2$ (sublimation à −78 °C) : l'eau bout le plus haut.

### Q23

> [!INDICATION]
> Loi de Hess sur CO$_2$(g) $\rightleftharpoons$ CO$_2$(aq).

#### Solution

$\Delta_rH^\circ=-20{,}3$ kJ·mol$^{-1}$ : exothermique.

> [!METHODE]
> Loi de Hess : $\Delta_rH^\circ=\sum\nu_i\Delta_fH_i^\circ$ avec $\nu=+1$ pour CO$_2$(aq) et $-1$ pour CO$_2$(g).

### Q24

> [!INDICATION]
> Van't Hoff avec $\Delta_rH^\circ<0$ ; loi de modération de Le Chatelier.

#### Solution

$K^\circ$ diminue ; déplacement dans le sens inverse (dégazage).

### Q25

> [!INDICATION]
> Lire le tableau 1 : solubilité décroissante avec $T$.

#### Solution

Oui, accord avec l'exothermicité.

### Q26

> [!INDICATION]
> Quotient de réaction avec activités (pression en bar / 1 bar, concentration en mol/L / 1 mol/L).

#### Solution

$Q_r=\dfrac{[\mathrm{CO_2(aq)}]}{p_{\mathrm{CO_2}}}$ (en unités standard).

### Q27

> [!INDICATION]
> $Q_r$ au dénominateur ; comparer à $K^\circ$.

#### Solution

$Q_r$ diminue < $K^\circ$ ⇒ évolution en sens direct (dissolution).

### Q28

> [!INDICATION]
> Gaz parfait : potentiel chimique standard + $RT\ln(p/p^\circ)$.

#### Solution

$\mu_g=\mu^\circ(T)+RT\ln(p_{\mathrm{CO_2}}/p^\circ)$.

> [!METHODE]
> Gaz parfait : $\mu(T,p)=\mu^\circ(T)+RT\ln(p/p^\circ)$ ; c'est le point de départ de la loi de Henry.

### Q29

> [!INDICATION]
> Soluté infiniment dilué.

#### Solution

$\mu_{aq}=\mu^{*\circ}(T)+RT\ln([\mathrm{CO_2}]/c^\circ)$.

### Q30

> [!INDICATION]
> Égalité des potentiels chimiques à l'équilibre ; isoler $[\mathrm{CO_2}]/p$.

#### Solution

$[\mathrm{CO_2}]=k\,p$ avec $k=\frac{c^\circ}{p^\circ}\exp\frac{\mu^\circ-\mu^{*\circ}}{RT}$ (loi de Henry).

### Q31

> [!INDICATION]
> $k=0{,}025$ mol·L$^{-1}$·bar$^{-1}$, $p=4{,}0$ bar.

#### Solution

$[\mathrm{CO_2}]=0{,}10$ mol·L$^{-1}$.

### Q32

> [!INDICATION]
> $m=nM$ avec $M(\mathrm{CO_2})=44$ g/mol.

#### Solution

$m=4{,}4$ g.

### Q33

> [!INDICATION]
> Acide faible : $[\mathrm{H_3O^+}]=\sqrt{K_2^\circ[\mathrm{CO_2}]}$.

> [!PIEGE]
> Ne pas oublier que l'eau est le solvant (activité 1).

#### Solution

$\mathrm{pH}=-\log\sqrt{10^{-6{,}4}\times0{,}10}=3{,}7$.

> [!METHODE]
> Pour un acide faible AH de concentration $C$ : $[\mathrm{H_3O^+}]\approx\sqrt{K_aC}$ (si $K_a\ll C$) ; ici $K_2^\circ=10^{-6{,}4}\ll0{,}10$.

### Q34

> [!INDICATION]
> Bilan thermique adiabatique : ce que perd le thé est gagné par les glaçons (réchauffement + fusion + réchauffement liquide).

> [!METHODE]
> $m_g(c_g\Delta T_1+L_{fus}+c_{liq}\Delta T_2)=m_{th\acute e}c(T_i-T_f)$.

#### Solution

$m_g=10$ g ≈ un glaçon.

> [!METHODE]
> Ne pas oublier les trois étapes pour les glaçons : réchauffement de la glace (−15 °C → 0 °C), fusion à 0 °C, réchauffement de l'eau liquide (0 °C → 10 °C).

---

# Partie III — Réfrigérateur

### Q35

> [!INDICATION]
> Le fluide prélève de la chaleur au froid, en cède au chaud, et reçoit du travail.

#### Solution

$Q_f>0$, $Q_c<0$, $W>0$.

### Q36

> [!INDICATION]
> Où refroidit-on, où réchauffe-t-on ?

#### Solution

Source froide = intérieur du frigo ; source chaude = cuisine (condenseur arrière).

### Q37

> [!INDICATION]
> Le condenseur cède de la chaleur à l'air ambiant.

#### Solution

$T_{fluide}>T_{air}$ dans le condenseur.

### Q38

> [!INDICATION]
> Lecture du diagramme enthalpique (P, h) du R134a.

> [!PIEGE]
> Ce sont des lectures graphiques : donner des ordres de grandeur.

#### Solution

$P_e\approx2$ bar, $P_c\approx10$ bar, $x_v(4)\approx0{,}35$, $T_2\approx350$ K.

### Q39

> [!INDICATION]
> Premier principe en écoulement stationnaire : enthalpie + énergies cinétique et potentielle = travail + chaleur.

#### Solution

$\Delta h+\Delta e_c+\Delta e_p=w+q$.

### Q40

> [!INDICATION]
> Appliquer Q39 à chaque organe (compresseur adiabatique, condenseur/évaporateur isobares, détente isenthalpique).

#### Solution

$q_f=h_1-h_4$, $q_c=h_3-h_2$, $w=h_2-h_1$.

### Q41

> [!INDICATION]
> $e_1=q_f/|w|$ par lecture enthalpique.

#### Solution

$e_1\approx3{,}0$.

### Q42

> [!INDICATION]
> Cycle réversible : 1er principe + 2nd principe (entropie nulle échangée avec des sources à $T_f,T_c$).

#### Solution

$e_C=\frac{T_f}{T_c-T_f}$.

> [!METHODE]
> Cycle réversible ditherme : $W+Q_f+Q_c=0$ et $\frac{Q_f}{T_f}+\frac{Q_c}{T_c}=0$ ; éliminer $Q_c$ et $W$.

### Q43

> [!INDICATION]
> $T_f=276$ K, $T_c=296$ K ; comparer à $e_1$.

#### Solution

$e_C\approx13{,}8>3{,}0$ : prévisible (irréversibilités ⇒ rendement < Carnot).

### Q44

> [!INDICATION]
> Vapeur d'eau → glace directement.

#### Solution

Condensation solide (déposition).

### Q45

> [!INDICATION]
> 2nd principe sur le cycle avec entropie créée $S_c$ : $0=Q_f/T_f+Q_c/T_c+S_c$.

#### Solution

$\frac{|Q_c|}{Q_f}=\frac{T_c}{T_f}+\frac{T_cS_c}{Q_f}=\alpha$.

### Q46

> [!INDICATION]
> $|W|=Q_f(1/e-1)$ ; comparer $e_1=3{,}0$ et $e_2=1{,}50$.

#### Solution

Surconsommation = $\frac{e_1}{e_2}-1=100\,\%$.

---

# Partie IV — Bouteille de vin

### Q47

> [!INDICATION]
> $\vec j=-\lambda\,\mathrm{grad}\,T$ ; sens réel : des hautes vers les basses températures.

#### Solution

$j=-\lambda\frac{\partial T}{\partial x}$ ; $\vec j$ dirigé de l'air chaud vers le vin froid.

### Q48

> [!INDICATION]
> Analogie formelle loi d'Ohm thermique $\Delta T=R_{th}\phi$.

#### Solution

$T\leftrightarrow V$, $\phi\leftrightarrow I$, $R_{th}\leftrightarrow R$.

### Q49

> [!INDICATION]
> Loi d'Ohm thermique entre $T_i$ et $T_S$.

#### Solution

$R_{th}=\frac{T_i-T_S}{\phi}$.

### Q50

> [!INDICATION]
> $\phi=jS$ et $j=\lambda\frac{T_i-T_S}{e}$ (régime stationnaire, profil linéaire).

#### Solution

$R_{th}=\frac e{\lambda S}$.

### Q51

> [!INDICATION]
> 4 faces latérales de surface $Ll$ chacune ; résistances en série.

> [!PIEGE]
> $S_{tot}=4Ll$, pas $Ll$.

#### Solution

$R_1=\frac e{\lambda\cdot4Ll}=0{,}050$ K/W.

> [!METHODE]
> Les quatre faces latérales sont en parallèle thermique ? Non : ici on somme les résistances de conduction des 4 faces en série (même flux total) : $R_1=\frac{e}{\lambda S_{tot}}$ avec $S_{tot}=4Ll$.

### Q52

> [!INDICATION]
> $\phi=hS\Delta T$ en W.

#### Solution

W·m$^{-2}$·K$^{-1}$.

### Q53

> [!INDICATION]
> Loi de Newton : $\phi=hS_{tot}(T_S-T_A)$ ⇒ $R_2=\frac1{hS_{tot}}$.

#### Solution

$R_2=\frac1{4hLl}\approx1{,}67$ K/W.

### Q54

> [!INDICATION]
> Conduction et convection en série.

#### Solution

$R_{tot}=R_1+R_2\approx1{,}7$ K/W : échanges lents (convection limitante).

### Q55

> [!INDICATION]
> Premier principe sur {vin+bouteille} : $C\frac{dT}{dt}=\frac{T_A-T}{R_{tot}}$.

#### Solution

$\frac{dT}{dt}+\frac T\tau=K$, $\tau=R_{tot}C$, $K=T_A/\tau$.

### Q56

> [!INDICATION]
> Solution $T(t)=T_A+(T_i-T_A)e^{-t/\tau}$ ; résoudre $T(t)=T_D$.

#### Solution

$t=\tau\ln\frac{T_A-T_i}{T_A-T_D}=\tau\ln\frac{14}{6}\approx4{,}6\cdot10^3$ s ≈ 76 min.

> [!METHODE]
> ED du type $\frac{dT}{dt}+\frac T\tau=K$ : solution particulière $T=K\tau=T_A$, d'où $T(t)=T_A+(T_i-T_A)e^{-t/\tau}$ (condition initiale).

### Q57

> [!INDICATION]
> $h\uparrow$ ⇒ $R_2\downarrow$ ⇒ $\tau\downarrow$.

#### Solution

La durée diminue.

---

# Partie V — Four à micro-ondes

### Q58

> [!INDICATION]
> Onde stationnaire : nœuds en $x=n\frac{\lambda}{2}$, ventres (chauffage) espacés de $\frac{\lambda}{2}$. La tablette de 70 mm fond à ses deux bouts ⇒ $\frac{\lambda}{2}=70$ mm. Puis $f=c/\lambda$.

> [!METHODE]
> Les zones fondues sont aux ventres de $\vec E$ (max de $|\sin(kx)|$), espacés de $\lambda/2$.

#### Solution

$\lambda\approx140$ mm, $f=\frac c\lambda\approx2{,}1$ GHz ≈ 2 GHz (proche du 2,45 GHz usuel).

> [!METHODE]
> $|\vec E|=2E_0|\sin(\omega t)\sin(kx)|$ : les ventres ($|\sin(kx)|=1$) sont en $x=\frac{(2n+1)\pi}{2k}=\frac{(2n+1)\lambda}{4}$, espacés de $\frac\lambda2$.

---

## Bilan

- Partie I : ARQS ($d\ll c/f$), Ampère (fil : $\frac{\mu_0I}{2\pi R}$ ; spire : $B_0\sin^3\alpha$), induction ($e=-d\Phi/dt$, $P_{\text{moy}}=\frac{(\omega B_0\pi r_2^2)^2}{2R}$), diffusion ($\tau\sim\rho cL^2/\lambda$).
- Partie II : H$_2$O polaire coudée (liaisons H), CO$_2$ apolaire linéaire ; dissolution exothermique, loi de Henry $[\mathrm{CO_2}]=kp=0{,}10$ mol/L (4,4 g/L), pH = 3,7 ; thé glacé : 10 g de glaçons.
- Partie III : $Q_f>0$, $Q_c<0$, $W>0$ ; $e_1\approx3{,}0$, $e_C=\frac{T_f}{T_c-T_f}\approx13{,}8$ ; givre : $\alpha=\frac{|Q_c|}{Q_f}$, surconsommation +100 %.
- Partie IV : loi de Fourier, $R_{th}=e/(\lambda S)$, $R_1=0{,}050$ K/W, $R_2=1{,}67$ K/W, $R_{tot}\approx1{,}7$ K/W ; $T(t)=T_A+(T_i-T_A)e^{-t/\tau}$, $t\approx76$ min pour atteindre 16 °C.
- Partie V : ventres de l'onde stationnaire espacés de $\lambda/2=70$ mm ⇒ $\lambda=140$ mm ⇒ $f\approx2$ GHz.
- Formules à retenir : $\oint\vec B\cdot d\vec\ell=\mu_0I_{enlacé}$ ; $B_{spire}=B_0\sin^3\alpha$ ; $e_C=\frac{T_f}{T_c-T_f}$ ; $R_{th}=\frac e{\lambda S}$ ; $\frac{dT}{dt}+\frac T\tau=K$ ; $f=\frac c\lambda$.
- Pièges : lectures graphiques (Q38) à donner en ordres de grandeur ; $S_{tot}=4Ll$ (Q51) ; l'ARQS se justifie par $c/f=5$ km (Q16) ; le givre augmente la consommation de 100 % (Q46) ; en Q30, $k$ ne dépend pas de la pression totale $P$ (seulement de $T$) ; en Q34, penser aux trois étapes du glaçon.
- Conseils de rédaction : citer les lois utilisées (Ampère, Faraday, Fourier, Van't Hoff, Van't Hoff, loi de Henry), poser les conventions (signe de $e$, orientation des contours), et donner les unités (Q52).
