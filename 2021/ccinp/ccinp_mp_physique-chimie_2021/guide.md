# CCINP MP — Physique-chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2021 : **4 heures, calculatrices autorisées**, sujet de 16 pages composé de **cinq parties indépendantes et 47 questions**, librement inspiré d'un article de la N.S.T.A. (National Science Teaching Association) sur la vraisemblance scientifique de certaines scènes de la saga « Fast and Furious ».

**Découpage et notions mobilisées** :

- **Partie I — Course-poursuite à Rio (Q1–Q8)** : mécanique du solide indéformable — bilan des actions mécaniques, postulat fondamental de la dynamique, lois de Coulomb du frottement solide (glissement et adhérence), théorème de la puissance cinétique, loi du moment cinétique scalaire sur un solide en rotation autour d'un axe fixe, liaison pivot parfaite. Notions-clés : roulement sans glissement (les actions de contact ne travaillent pas), couple moteur interne, transfert de charge au freinage/tractage.
- **Partie II — Radar à effet Doppler (Q9–Q13)** : électromagnétisme — équations de Maxwell (Maxwell-Faraday), onde plane progressive harmonique, changement de référentiel galiléen à V << c (transformation (σ) des champs), condition de continuité du champ électrique tangentiel sur un conducteur parfait mobile, effet Doppler, radar à impulsions ULB (portée, fréquence de répétition), théorème de Shannon, résolution fréquentielle d'une FFT.
- **Partie III — Moteurs « dopés » (Q14–Q33)** : thermodynamique des gaz parfaits et combustion — cycle de Beau de Rochas (diagramme P,V, loi de Laplace, rendement), premier principe en écoulement permanent à travers une surface de contrôle, powers thermiques et utiles, pouvoir comburivore et pci, moteur atmosphérique, turbocompresseur (compresseur + turbine), kit « nitro » (N2O comme comburant).
- **Partie IV — Le protoxyde d'azote (Q34–Q44)** : chimie — structures de Lewis et formes mésomères, règle de l'octet, thermochimie (loi de Hess avec changements d'état, entropie de réaction, constante d'équilibre), déplacements d'équilibre (quotient réactionnel), cinétique formelle (ordre 1, temps de demi-réaction, loi d'Arrhenius).
- **Partie V — Pierres précieuses modifiées (Q45–Q47)** : mécanique quantique — équation de Schrödinger, état stationnaire, puits de potentiel infini unidimensionnel, quantification des énergies, absorption de la lumière et couleur perçue (roue des couleurs).

**Difficulté et gestion du temps** : 4 h pour 47 questions, soit environ 5 minutes par question en moyenne. Les parties I, II et V sont très progressives et rapportent beaucoup de points sûrs (Q2–Q5, Q9–Q12, Q15–Q16, Q37–Q42, Q45–Q46). La partie III est la plus calculatoire (bien enchaîner Q18–Q26 en gardant les formules littérales). La partie IV demande de la rigueur sur les phases et les signes (Q35). **Questions abordables à ne pas manquer** : Q2, Q3b, Q5, Q7c, Q8d (résultats numériques clés de la partie I) ; Q11, Q12, Q13 (Doppler) ; Q16, Q19a, Q20, Q24–Q26 (thermo) ; Q35, Q39–Q43 (chimie) ; Q45–Q47 (quantique).

**Limite de la source** : l'extraction texte restitue les légendes des figures mais pas les images (figures 1, 2, 3, 5, 7, 8 et les photos). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; les limites sont signalées dans la revue.

## Partie I — Course-poursuite dans les rues de Rio : une opération savamment préparée ?

Cette partie enchaîne un bilan des actions (Q1), la dynamique du container glissant (Q2), un bilan de puissance (Q3), la loi du moment cinétique sur chaque roue (Q4), puis le PFD sur la voiture (Q5), le moment cinétique sur la voiture entière (Q6) et les conditions d'adhérence (Q7–Q8). **Rappels de cours** : loi de Coulomb en glissement ($T = f N$, tangentiel opposé au mouvement) et en adhérence ($T \le f N$) ; théorème de la puissance cinétique $dE_c/dt = \sum P$ ; en roulement sans glissement, les actions de contact chaussée/roue ne travaillent pas ; loi du moment cinétique scalaire $J_\Delta\, d\omega/dt = \sum \mathcal{M}_\Delta(\vec{F}_{ext})\cdot\vec{u_z}$ ; un couple moteur appliqué à une roue est une action interne au système {voiture}.

### Q1
> [!INDICATION]
> Lister les actions extérieures sur la voiture seule : penser au poids, au filin (action opposée à celle sur le container), aux deux réactions de la chaussée, et au couple moteur.

> [!INDICATION]
> Préciser le point d'application de chaque action (G pour le poids, hauteur h pour le filin, I1 et I2 pour les réactions) et la roue sur laquelle s'applique le couple moteur (traction-avant → roue avant).

#### Solution
Actions extérieures sur la voiture {carrosserie, roues, moteur, conducteur} :

- poids $-m g\,\vec{u_z}$ appliqué en G (hauteur h, médiatrice de [I1, I2]) ;
- action du filin $-\vec{F} = -F\,\vec{u_x}$ au point d'accrochage, hauteur h ;
- réaction de la chaussée sur la roue arrière en I1 : $\vec{R_1} = T_1\vec{u_x} + N_1\vec{u_z}$ ;
- réaction sur la roue avant en I2 : $\vec{R_2} = T_2\vec{u_x} + N_2\vec{u_z}$ ;
- couple moteur $\vec{\Gamma_m} = \Gamma_m\vec{u_y}$ sur la roue avant.

### Q2
> [!INDICATION]
> Le container est en translation uniforme : écrire le PFD, projeter sur $\vec{u_x}$ et $\vec{u_z}$.

> [!INDICATION]
> Le container est traîné : il glisse sur le bitume. Quelle loi de Coulomb s'applique en glissement ?

#### Solution
PFD sur le container : $m_0\vec{a} = \vec{0}$, d'où $F = T_0$ et $N_0 = m_0 g$. En régime de glissement, la loi de Coulomb donne $T_0 = f_0 N_0$, donc :

$$\boxed{\vec{F} = f_0 m_0 g\,\vec{u_x}}$$

> [!PIEGE]
> Ne pas écrire $T_0 \le f_0 N_0$ ici : le container glisse, on est à la limite de glissement avec égalité (frottement de glissement).

### Q3
#### Solution
> [!INDICATION]
> Appliquer le théorème de la puissance cinétique à la voiture en régime permanent : quelles puissances travaillent ? (le poids et les normales ne travaillent pas ; pas de glissement au contact roues/chaussée).

> [!INDICATION]
> La puissance du filin sur la voiture vaut $-FV$ (force opposée au mouvement). En déduire $P_m$.

#### Solution
$dE_c/dt = 0 = P_m - FV$ (seules travaillent la puissance du couple moteur et celle du filin sur la voiture) :

$$\boxed{P_m = FV = f_0 m_0 g V}$$

**b)** V = 90 km/h = 25 m/s :

$$P_m = 0{,}4 \times 4500 \times 10 \times 25 = 4{,}5\times10^5\ \mathrm{W}$$

$$\boxed{P_m = 450\ \mathrm{kW} \approx 611\ \mathrm{ch}}$$

Le modèle regroupe les deux voitures (m = 2m1) : ≈ 225 kW ≈ **306 ch par voiture**, ordre de grandeur des voitures de sport de la saga → le choix de deux voitures est réaliste.

### Q4
#### Solution
> [!INDICATION]
> Rappeler la loi du moment cinétique scalaire : $\sigma_\Delta = J_\Delta\omega$ et $d\sigma_\Delta/dt = \sum \mathcal{M}_\Delta(\vec{F}_{ext})\cdot\vec{u_z}$.

> [!INDICATION]
> Sur chaque roue, seules ont un moment par rapport à l'axe de la roue la réaction de la chaussée (bras de levier d/2) et, pour la roue avant, le couple moteur. La liaison pivot parfaite transmet une résultante sans moment selon l'axe.

#### Solution
**a)** Pour un solide en rotation autour d'un axe fixe $(\Delta)$ dans un référentiel galiléen :

$$J_\Delta\frac{d\omega}{dt} = \sum \mathcal{M}_\Delta(\vec{F}_{ext})\cdot\vec{u_z}$$

**b)** Roue arrière : poids, $\vec{R_1}$ en I1, action de l'essieu (pivot parfait). Roue avant : $\vec{R_2}$ en I2, couple $\Gamma_m\vec{u_y}$, action de l'essieu.

**c)** Régime permanent ($d\omega/dt = 0$), axe de la roue dirigé par $\vec{u_y}$, moment de $\vec{R_k}$ égal à $-\frac{d}{2}T_k$ :

Roue arrière :

$$0 = -\frac{d}{2}T_1 \quad\Rightarrow\quad \boxed{T_1 = 0}$$

Roue avant :

$$0 = \Gamma_m - \frac{d}{2}T_2 \quad\Rightarrow\quad \boxed{\Gamma_m = \frac{d}{2}T_2}$$

> [!METHODE]
> Sur une roue motrice en régime permanent, le couple moteur équilibre exactement le moment de la réaction tangentielle : $\Gamma_m = \frac{d}{2}T_{\text{motrice}}$ ; sur une roue folle, $T = 0$.

### Q5
#### Solution
> [!INDICATION]
> PFD sur la voiture entière, projection sur $\vec{u_x}$ ; utiliser $T_1 = 0$.

#### Solution
**a)** $0 = T_1 + T_2 - F$ avec $T_1 = 0$ :

$$\boxed{\vec{F} = T_2\,\vec{u_x}}$$

**b)** $\Gamma_m = \frac{d}{2}T_2 = \frac{d}{2}f_0 m_0 g$. Avec d = 20 pouces = 0,50 m :

$$\Gamma_m = 0{,}25 \times 0{,}4 \times 4500 \times 10 = \boxed{4500\ \mathrm{N\cdot m}}$$

### Q6
#### Solution
> [!INDICATION]
> Pourquoi le couple moteur n'apparaît-il pas dans le moment extérieur sur la voiture entière ? Penser action-réaction entre moteur (carrosserie) et roue.

> [!INDICATION]
> Combiner l'équilibre vertical $N_1 + N_2 = mg$ et la relation donnée $(N_1 - N_2)b = T_2 h$.

#### Solution
**a)** Le couple $\Gamma_m$ est une action **interne** au système {voiture} (moteur lié à la carrosserie, roue partie du système) : il est compensé par la réaction de la roue sur le moteur dans la somme des moments extérieurs. Il n'intervient donc pas.

**b)** Avec $T_2 = f_0 m_0 g$ :

$$\boxed{N_1 = \frac{mg}{2} + \frac{f_0 m_0 g h}{2b}, \qquad N_2 = \frac{mg}{2} - \frac{f_0 m_0 g h}{2b}}$$

AN : N1 ≈ 18,3 kN, N2 ≈ 11,7 kN (la traction à hauteur h décharge l'avant).

> [!PIEGE]
> Le signe de $T_2 h$ : la traction appliquée au-dessus du sol crée un moment qui **soulève l'avant** et charge l'arrière → N1 > N2.

### Q7
#### Solution
> [!INDICATION]
> Quelles roues ont $T_k \ne 0$ ? Appliquer la condition d'adhérence $|T_k| \le f N_k$ à la roue motrice.

> [!INDICATION]
> Isoler m0 dans l'inégalité obtenue ; faire attention au signe du terme en h quand on passe N2 au membre de gauche.

#### Solution
**a)** $T_1 = 0 < fN_1$ : les roues arrière ne glissent pas. Les **roues avant** risquent de glisser : il faut $T_2 \le f N_2$.

**b)** $f_0 m_0 g \le f\left(\frac{mg}{2} - \frac{f_0 m_0 g h}{2b}\right)$ :

$$\boxed{m_{0\max} = \frac{f m}{2f_0\left(1 + \dfrac{f h}{2b}\right)}}$$

**c)** Avec h/(2b) = 0,5/2,7 = 0,185 :

$$m_{0\max} = \frac{3000}{0{,}8 \times 1{,}185} \approx \boxed{3{,}2\ \mathrm{t}}$$

Commentaire : m0 = 4,5 t > 3,2 t → en traction-avant, les roues avant patinent : l'opération échoue dans ce modèle.

### Q8
#### Solution
> [!INDICATION]
> En propulsion, le couple moteur s'applique à la roue arrière : reprendre Q4c avec les rôles échangés.

> [!INDICATION]
> Avec N1, N2 inchangés, la condition d'adhérence s'applique maintenant à la roue arrière (la plus chargée). Comparer m0 = 4,5 t à m'0max.

#### Solution
**a)** $T_2 = 0$ et $T_1 = F = f_0 m_0 g$ (avec $\Gamma_m = \frac{d}{2}T_1$).

**b)** Ce sont les **roues arrière** qui risquent de glisser : $T_1 \le f N_1$.

**c)** $f_0 m_0 g \le f\left(\frac{mg}{2} + \frac{f_0 m_0 g h}{2b}\right)$ :

$$\boxed{m'_{0\max} = \frac{f m}{2f_0\left(1 - \dfrac{f h}{2b}\right)}}$$

**d)** $m'_{0\max} = \frac{3000}{0{,}8 \times 0{,}815} \approx 4{,}6\ \mathrm{t} > 4{,}5\ \mathrm{t}$ : **le tractage est possible en propulsion arrière** (marge ≈ 2 %). Les héros auraient dû choisir des propulsions.

#### Compléments de cours — Partie I (mécanique du solide avec frottement)

**Lois de Coulomb du frottement solide.** Sans glissement (adhérence) : $\|\vec{T}\| \le f N$ ; en glissement : $\vec{T}$ opposé à la vitesse relative de glissement et $\|\vec{T}\| = f N$. En roulement sans glissement, le point de contact a une vitesse nulle : les actions de contact ne travaillent pas (puissance nulle), ce qui rend le théorème de la puissance cinétique très efficace (Q3).

**Théorèmes de la mécanique du solide.** PFD : $m\vec{a}(G) = \sum\vec{F}_{ext}$ ; loi du moment cinétique scalaire sur axe fixe $(\Delta)$ : $J_\Delta\,d\omega/dt = \sum \mathcal{M}_\Delta(\vec{F}_{ext})\cdot\vec{u_z}$. En régime permanent, la somme des moments selon l'axe est nulle (Q4c). Les actions internes (couple moteur carrosserie ↔ roue) ne comptent pas dans les bilans sur le système entier (Q6a).

**Transfert de charge.** Une traction horizontale appliquée à une hauteur h au-dessus du sol crée un moment $T h$ qui décharge l'essieu avant et charge l'essieu arrière (Q6) : c'est pourquoi une traction-avant perd de l'adhérence précisément quand elle tire fort, et pourquoi la propulsion est meilleure pour le tractage lourd (Q7–Q8).

## Partie II — « Flashés » au radar à effet Doppler

Cette partie fait réfléchir une onde électromagnétique sur un miroir (conducteur parfait) en mouvement : on écrit les champs dans le référentiel du véhicule avec les relations (σ), puis on écrit la continuité du champ électrique tangentiel sur le plan conducteur (Q11). **Rappels de cours** : Maxwell-Faraday $\vec{\nabla}\wedge\vec{E} = -\partial\vec{B}/\partial t$ ; pour une onde plane progressive selon $\vec{u}$, $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ ; conducteur parfait : champ électrique tangentiel nul à la surface ; effet Doppler $f_2/f_1 = (c-V)/(c+V)$ pour la réflexion sur un miroir mobile ; radar à impulsions : portée $d_{max} = c/(2f_r)$ ; Shannon $f_s \ge 2f_{max}$ ; résolution FFT $\delta f = f_s/N$.

### Q9
> [!INDICATION]
> Quelle équation de Maxwell relie $\vec{B}$ à $\vec{E}$ pour une onde plane ? Exprimer $\vec{B_i}$ à partir de $\vec{E_i}$ (onde selon $+\vec{u_x}$).

> [!INDICATION]
> Dans (R'), appliquer (σ) : $\vec{E'_i} = \vec{E_i} + \vec{V}\wedge\vec{B_i}$ avec $\vec{V} = V\vec{u_x}$.

#### Solution
**a)** Maxwell-Faraday : $\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$. Pour l'onde incidente selon $+\vec{u_x}$ :

$$\vec{B_i} = \frac{1}{c}\vec{u_x}\wedge\vec{E_i} = -\frac{E_0}{c}\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_y}$$

**b)** $\vec{V}\wedge\vec{B_i} = -\frac{VE_0}{c}\exp(\ldots)\vec{u_z}$ :

$$\boxed{\vec{E'_i}(x,t) = \left(1-\frac{V}{c}\right)E_0\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_z}}$$

### Q10
> [!INDICATION]
> Même démarche pour l'onde réfléchie : signe de la propagation (selon $-\vec{u_x}$) pour $\vec{B_r}$, puis transformation (σ) pour $\vec{E'_r}$ (B est invariant dans (σ)).

#### Solution
$$\vec{B_r} = -\frac{1}{c}\vec{u_x}\wedge\vec{E_r} = \frac{rE_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_y}$$

$$\boxed{\vec{B'_r}(x,t) = \frac{rE_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_y}}$$

$$\boxed{\vec{E'_r}(x,t) = \left(1+\frac{V}{c}\right)rE_0\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_z}}$$

> [!PIEGE]
> Le signe change entre incidente et réfléchie : $\vec{E'_i}$ fait intervenir $(1 - V/c)$ et $\vec{E'_r}$ fait intervenir $(1 + V/c)$.

### Q11
#### Solution
> [!INDICATION]
> Sur le conducteur parfait mobile, en x = Vt : écrire $E'_i + E'_r = 0$ et identifier les dépendances temporelles (les deux exponentielles doivent avoir la même pulsation apparente).

> [!INDICATION]
> Pour le b) et le c), poser $\varepsilon = V/c$ et développer $\frac{1-\varepsilon}{1+\varepsilon}$ à l'ordre 1.

#### Solution
**a)** $(1-\frac{V}{c})E_0 e^{j\omega_1 t(1-V/c)} + (1+\frac{V}{c})rE_0 e^{j\omega_2 t(1+V/c)} = 0$ pour tout t, donc $\omega_1(1-V/c) = \omega_2(1+V/c)$ :

$$\boxed{\frac{f_2}{f_1} = \frac{1-V/c}{1+V/c} = \frac{c-V}{c+V}}$$

**b)** 

$$\Delta f = f_1\left(\frac{1-V/c}{1+V/c} - 1\right) = -\frac{2f_1 V/c}{1+V/c}$$

**c)** À l'ordre 1 en V/c :

$$\boxed{\Delta f \approx -2f_1\frac{V}{c}}$$

> [!METHODE]
> Doppler sur miroir mobile : le facteur $(c-V)/(c+V)$ est le Doppler « aller » $(c-V)/c$ composé du Doppler « retour » $c/(c+V)$ ; d'où le facteur 2 à l'ordre 1.

### Q12
> [!INDICATION]
> Calculer Δf = f2 − f1 en Hz, puis appliquer |Δf| = 2f1V/c.

#### Solution
$$\Delta f = 24{,}1249950 - 24{,}1250000\ \mathrm{GHz} = \boxed{-5{,}0\ \mathrm{kHz}}$$

$$V = \frac{c|\Delta f|}{2f_1} = \frac{3{,}00\times10^8 \times 5{,}0\times10^3}{2 \times 24{,}125\times10^9} = 31{,}1\ \mathrm{m/s}$$

$$\boxed{V \approx 112\ \mathrm{km/h}}$$

### Q13
#### Solution
> [!INDICATION]
> a) L'écho doit revenir avant le pulse suivant : $2d/c \le 1/f_r$. b) fDmax correspond à Vmax = 180 km/h = 50 m/s, puis Shannon. c) δf = fs/N, puis δV = c δf/(2f1).

#### Solution
**a)** 

$$d_{max} = \frac{c}{2f_r} = \frac{3{,}00\times10^8}{2 \times 500\times10^3} = \boxed{300\ \mathrm{m}}$$

**b)** $f_{D\max} = 2f_1 V_{max}/c = \frac{2 \times 24{,}125\times10^9 \times 50}{3{,}00\times10^8} \approx 8{,}04\ \mathrm{kHz}$ ; Shannon :

$$f_{s\min} = 2f_{D\max} \approx \boxed{1{,}6\times10^4\ \mathrm{Hz} \approx 16\ \mathrm{kHz}}$$

**c)** $\delta f = f_s/N = 40000/256 = 156{,}25$ Hz ;

$$\delta V = \frac{c\,\delta f}{2f_1} = \frac{3{,}00\times10^8 \times 156{,}25}{4{,}825\times10^{10}} \approx 0{,}97\ \mathrm{m/s} \approx \boxed{3{,}5\ \mathrm{km/h}}$$

## Partie III — Des moteurs « dopés »

Cette partie est la plus longue : cycle de Beau de Rochas (Q14–Q17), puis écoulement permanent à travers le moteur (Q18–Q25), enfin les trois configurations (atmosphérique Q26, turbo Q27, nitro Q28–Q33). **Rappels de cours** : loi de Laplace $T V^{\gamma-1} = cste$ (adiabatique réversible d'un gaz parfait) ; rendement d'un cycle récepteur/moteur $\eta = 1 + Q_f/Q_c$ ; moteur 4 temps = 2 tours de vilebrequin par cycle ; premier principe en écoulement permanent $\dot m\Delta(h + e_c + e_p) = P_{th} + P_u$ ; loi des gaz parfaits $\rho = PM/(RT)$ ; stœchiométrie de C8H18 + (25/2)O2 ; pci = −ΔrH°/M.

### Q14
> [!INDICATION]
> Placer A(Vmin, PA) et B(Vmax, PA) sur l'isobare d'admission/échappement ; C et D à Vmin (compression puis combustion isochore), E à Vmax (détente). Sens horaire (cycle moteur).

#### Solution
- A(Vmin, PA) → B(Vmax, PA) : admission isobare ;
- B → C(Vmin, PC) : compression adiabatique réversible ;
- C → D(Vmin, PD) : combustion isochore ;
- D → E(Vmax, PE) : détente adiabatique réversible ;
- E → B : chute isochore de pression ; B → A : échappement isobare (confondu avec AB).

```text
P ↑
  |   C────D
  |  /│     \
  | / │      \
  |/  │       E
  |   │       │
  |   A───────B
  +----------------→ V
     Vmin    Vmax
```

Sens A → B → C → D → E → B → A : **horaire**.

### Q15
> [!INDICATION]
> Appliquer la loi de Laplace aux deux transformations adiabatiques réversibles B→C et D→E.

#### Solution
$$\boxed{\frac{T_C}{T_B} = a^{\gamma-1}}$$

$$\boxed{\frac{T_D}{T_E} = a^{\gamma-1}}$$

### Q16
> [!INDICATION]
> Quelles sont les deux seules transformations avec échange de chaleur ? Écrire η = 1 + Qf/Qc avec les isochores, puis utiliser Q15.

#### Solution
$Q_{CD} = \nu c_v(T_D - T_C) > 0$ reçu, $Q_{EB} = \nu c_v(T_B - T_E) < 0$ cédé :

$$\eta = 1 - \frac{T_E - T_B}{T_D - T_C} = 1 - \frac{1}{a^{\gamma-1}}$$

$$\boxed{\eta = 1 - a^{1-\gamma} \approx 46\ \%} \quad (a=8,\ \gamma=1{,}3)$$

> [!METHODE]
> Rendement du cycle de Beau de Rochas : $\eta = 1 - a^{1-\gamma}$, à retenir (dépend seulement du taux de compression).

### Q17
> [!INDICATION]
> En 4 temps, un cycle complet (remplissage + combustion) occupe 2 tours de vilebrequin.

#### Solution
$$\tau = \frac{2}{f_{vilb}} = \frac{2}{40} = \boxed{50\ \mathrm{ms}}$$

### Q18
> [!INDICATION]
> Conservation de la masse en régime permanent dans le collecteur.

#### Solution
$$\boxed{\dot m = \dot m_{air} + \dot m_{carb}}$$

### Q19
> [!INDICATION]
> a) Compter les moles d'air nécessaires pour 25/2 mol de O2 sachant que l'air ne contient que 20 % de O2. b) Écrire la condition de stœchiométrie mair/mcarb = (pco)air.

#### Solution
**a)** $\beta = \frac{25}{2} \times \frac{1}{0{,}20} = 62{,}5$ ; $(pco)_{air} = 62{,}5 \times 29/114 \approx \boxed{15{,}9}$.

**b)** $\dot m_{carb} = \dot m_{air}/(pco)_{air}$ :

$$\boxed{\dot m = \dot m_{air}\left(1 + \frac{1}{(pco)_{air}}\right)}$$

### Q20
> [!INDICATION]
> Le pci est une chaleur dégagée par kg de carburant : relier pci à ΔrH° (négatif) et à la masse molaire.

#### Solution
$$\boxed{pci = -\frac{\Delta_r H°}{M_{carb}} = \frac{5{,}0\times10^6}{0{,}114} \approx 44\ \mathrm{MJ/kg}}$$

### Q21
> [!INDICATION]
> C'est le premier principe en écoulement permanent : le débit massique multiplie la variation de (h + ec + ep) entre sortie et entrée.

#### Solution
$$\boxed{\dot m\left[(h_s+e_{c,s}+e_{p,s}) - (h_e+e_{c,e}+e_{p,e})\right] = P_{th} + P_u}$$

### Q22
> [!INDICATION]
> Négliger ec et ep, poser h = cpT. Deux relations : l'une exprime que la chaleur de combustion est entièrement transférée au gaz (Pth = ṁcarb pci), l'autre est le premier principe.

#### Solution
$$\boxed{P_{th} = \dot m_{carb}\,pci}$$

$$\boxed{P_u = \dot m\,c_p(T_{ec}-T_{ad}) - \dot m_{carb}\,pci}$$

### Q23
> [!INDICATION]
> Le gaz pousse les pistons : il fournit du travail mécanique, donc la puissance utile reçue par le fluide est négative.

#### Solution
$$\boxed{P_m = -P_u > 0}$$

### Q24
> [!INDICATION]
> Pm = −Pu ; remplacer ṁcarb par ṁ/(pco)air (approximation m ≈ mair admise).

#### Solution
$$\boxed{P_m = \dot m\left[\frac{pci}{(pco)_{air}} - c_p(T_{ec}-T_{ad})\right]}$$

### Q25
> [!INDICATION]
> Le bloc aspire le volume C (4 cylindres de C/4) à chaque cycle de 2 tours : débit volumique = C·fvilb/2, puis ṁ = ρad × débit volumique.

#### Solution
$$\boxed{\dot m = \rho_{ad}\,C\,\frac{f_{vilb}}{2}}$$

### Q26
> [!INDICATION]
> a) Loi des gaz parfaits ρ = PM/(RT) avec M = 29 g/mol, P = 1 bar. b) Utiliser fvilb = 40 Hz (Q17). c) Réutiliser la formule de Q24 avec les données.

#### Solution
**a)** $\rho_{ad} = \frac{10^5 \times 0{,}029}{8{,}31 \times 290} \approx \boxed{1{,}20\ \mathrm{kg/m^3}}$

**b)** $\dot m = 1{,}20 \times 2\times10^{-3} \times 20 = 4{,}81\times10^{-2}$ kg/s ; $\dot n_{air} = \dot m/M \approx \boxed{1{,}66\ \mathrm{mol/s}}$

**c)** $P_{m,atmo} = 4{,}81\times10^{-2}\left[\frac{44\times10^6}{16} - 1200 \times 910\right] = 4{,}81\times10^{-2} \times 1{,}658\times10^6$ :

$$\boxed{P_{m,atmo} \approx 80\ \mathrm{kW} \approx 108\ \mathrm{ch}}$$

### Q27
> [!INDICATION]
> a) Le compresseur élève Pad, donc ρad, donc ṁ à C et fvilb fixés. b) Pm est proportionnelle à ṁ. c) La turbine est entraînée par les gaz d'échappement et fournit la puissance au compresseur.

#### Solution
**a)** Air comprimé → Pad > P0 → ρad = Pad M/(RTad) plus grande → nair passe de 1,66 à 3,7 mol/s. **b)** Plus d'air admis → plus de carburant brûlé → Pm passe de ≈ 108 ch à 340 ch. **c)** La turbine, traversée par les gaz brûlés, entraîne mécaniquement le compresseur : l'énergie de compression est récupérée sur l'échappement, sans prélèvement sur le vilebrequin.

### Q28
> [!INDICATION]
> Équilibrer la décomposition de N2O en N2 et O2.

#### Solution
$$\boxed{\mathrm{2\,N_2O\,(g) \rightarrow 2\,N_2\,(g) + O_2\,(g)}}$$

### Q29
> [!INDICATION]
> Pour 2 mol de N2O, compter les moles de gaz obtenus et la part de O2 ; comparer aux 20 % de l'air.

#### Solution
2 mol N2O → 2 mol N2 + 1 mol O2, soit 3 mol : $\frac{1}{3} \approx \boxed{33{,}3\ \%}$ de O2, contre 20 % dans l'air. Le gaz de décomposition est plus riche en comburant : il permet de brûler plus de carburant.

### Q30
> [!INDICATION]
> 1 mol d'octane exige 25/2 mol de O2 ; 2 mol de N2O ne libèrent que 1 mol de O2. Compter les moles de N2O nécessaires, puis le rapport des masses.

#### Solution
$$(pco)_{N_2O} = \frac{25 \times 44}{114} \approx \boxed{9{,}65}$$

### Q31
> [!INDICATION]
> Appliquer la formule de Q24 avec ṁ = ṅ M(N2O), (pco)N2O, c'p, Tad = 330 K, Tec = 630 K. Convertir en ch (1 ch = 736 W) et comparer à 340 ch.

#### Solution
$\dot m_{N_2O} = 3{,}7 \times 0{,}044 = 0{,}1628$ kg/s ; crochet $= \frac{44\times10^6}{9{,}649} - 1100 \times 300 = 4{,}23\times10^6$ J/kg :

$$P_{m,full\ nitro} = 0{,}1628 \times 4{,}23\times10^6 \approx 6{,}89\times10^5\ \mathrm{W}$$

$$\boxed{P_{m,full\ nitro} \approx 689\ \mathrm{kW} \approx 936\ \mathrm{ch} \approx 2{,}75 \times 340\ \mathrm{ch}}$$

### Q32
> [!INDICATION]
> L'énoncé limite l'accroissement à 40 % de Pmturbo : Pmboost = 1,40 × Pmturbo.

#### Solution
$$\boxed{P_{m,boost} = 1{,}40 \times 340 = 476\ \mathrm{ch} \approx 350\ \mathrm{kW}}$$

### Q33
> [!INDICATION]
> Masse totale de N2O = 2 × 7300 g ; convertir en moles (M = 44 g/mol), diviser par le débit 0,5 mol/s.

#### Solution
$n = \frac{14600}{44} = 331{,}8$ mol ; $t = \frac{331{,}8}{0{,}5} \approx \boxed{664\ \mathrm{s} \approx 11\ \mathrm{min}}$$

#### Compléments de cours — Partie III (thermodynamique du moteur thermique)

**Cycle de Beau de Rochas.** 2 isobares (admission/échappement, confondues), 2 adiabatiques réversibles, 2 isochores. Rendement $\eta = 1 - a^{1-\gamma}$ avec a = Vmax/Vmin (Q15–Q16). Un cycle = 2 tours de vilebrequin, donc durée τ = 2/fvilb (Q17).

**Premier principe en écoulement permanent.** Pour un système ouvert en régime permanent traversé par un débit ṁ : $\dot m\,[(h_s + e_{c,s} + e_{p,s}) - (h_e + e_{c,e} + e_{p,e})] = P_{th} + P_u$ (Q21). En négligeant ec et ep et avec h = cpT : $\dot m c_p(T_s - T_e) = P_{th} + P_u$ (Q22). Le moteur thermique reçoit la chaleur de combustion ($P_{th} = \dot m_{carb} pci$) et fournit la puissance mécanique ($P_m = -P_u$) : $P_m = \dot m[\frac{pci}{(pco)} - c_p\Delta T]$ (Q24).

**Alimentation en air.** $\dot m = \rho_{ad} C f_{vilb}/2$ (Q25) : le moteur se comporte comme une pompe volumique ; tout ce qui augmente ρad (compression par turbo) augmente le débit d'air, donc la puissance. Le turbo récupère l'énergie des gaz d'échappement via la turbine pour entraîner le compresseur (Q27).

**Kit nitro.** N2O se décompose en N2 + O2 avec un gaz de décomposition à 33 % de O2 (contre 20 % dans l'air) : pour un même volume admis, plus de comburant, donc plus de carburant brûlé et plus de puissance (Q28–Q31). La puissance théorique « full nitro » (≈ 936 ch) est énorme ; en pratique on limite le boost à +40 % (Q32) et la durée est limitée par la contenance des bouteilles (Q33).

## Partie IV — Le protoxyde d'azote : un gaz prétendument « fun » ?

Cette partie mêle structure de la molécule (Q34), thermochimie de la décomposition de NH4NO3 (Q35–Q36) et cinétique de la décomposition de N2O (Q37–Q44). **Rappels de cours** : règles de Lewis et formes mésomères (règle de l'octet, charges formelles) ; loi de Hess avec changements d'état (ΔfusH°/Tfus, ΔvapH°/Tvap) ; ΔrG° = ΔrH° − TΔrS°, K° = exp(−ΔrG°/RT) ; quotient réactionnel et loi de Le Chatelier ; cinétique d'ordre 1 : v = k[A], t1/2 = ln2/k ; loi d'Arrhenius k = A exp(−Ea/RT).

### Q34
> [!INDICATION]
> a) Avec N central (squelette N–N–O, 16 électrons de valence), répartir les liaisons (triple/simple, double/double, triple/double) et calculer les charges formelles. b) Comparer l'électronégativité de N et O pour dire quelle forme prédomine ; la molécule est linéaire mais les deux bouts diffèrent.

#### Solution
**a)** Formes : $\mathrm{N{\equiv}N^{+}{-}O^{-}}$, $\mathrm{N^{-}{=}N^{+}{=}O}$, $\mathrm{N{\equiv}N{=}O}$. C'est la troisième qui **viole la règle de l'octet** (10 électrons sur le N central) ; elle est écartée (forme valable : $\mathrm{N^{2-}{-}N^{+}{\equiv}O^{+}}$).

**b)** Les deux formes retenues ne sont pas équiprobables : la charge négative sur O (plus électronégatif) stabilise la forme 1, qui prédomine. La molécule étant linéaire à atomes terminaux différents, les moments ne se compensent pas : **N2O possède un moment dipolaire** (faible), c'est une molécule polaire.

### Q35
#### Solution
> [!INDICATION]
> a) À 520 K, NH4NO3 est liquide et H2O gazeux : écrire le cycle de Hess avec ΔfusH°(443 K) et ΔvapH°(373 K). Favorisée à haute ou basse température ?

> [!INDICATION]
> b) S°(liquide) = S°(solide) + ΔfusH°/Tfus ; idem pour la vaporisation. c) ΔrS° = ΣνS°(produits) − ΣνS°(réactifs), signe ? d) ΔrG°(T) = ΔrH° − TΔrS°. e) K° = exp(−ΔrG°/RT) à 520 K.

#### Solution
**a)** 

$$\Delta_r H° = 2(-285{,}1+40{,}8) + 82{,}05 - (-365{,}6+5{,}86) = \boxed{-46{,}8\ \mathrm{kJ/mol}}$$

Exothermique et ΔrS° > 0 → ΔrG° d'autant plus négatif que T est grand : **favorisée à haute température** (et NH4NO3 doit être fondu, T > 443 K).

**b)** $S°(NH_4NO_3,l) = 151{,}1 + \frac{5860}{443} = 164{,}3\ \mathrm{J\,K^{-1}mol^{-1}}$ ; $S°(H_2O,g) = 69{,}91 + \frac{40800}{373} = 179{,}3\ \mathrm{J\,K^{-1}mol^{-1}}$.

**c)** $\Delta_r S° = 2 \times 179{,}3 + 219{,}9 - 164{,}3 = \boxed{+414\ \mathrm{J\,K^{-1}mol^{-1}}}$ (1 mol liquide → 3 mol gaz : le désordre augmente).

**d)** $\boxed{\Delta_r G°(T) = -46{,}8\times10^3 - 414\,T\ \mathrm{J/mol}}$$

**e)** À 520 K : $\Delta_r G° = -2{,}62\times10^5$ J/mol ; $\ln K° = \frac{2{,}62\times10^5}{8{,}31 \times 520} = 60{,}7$ :

$$\boxed{K° \approx e^{60{,}7} \approx 2\times10^{26}}$$

K° >> 1 : décomposition quasi totale à 520 K.

### Q36
> [!INDICATION]
> Écrire Qr = [p(N2O)/p°][p(H2O)/p°]² (NH4NO3 liquide : activité 1). a) Ajout de H2O à T,V constants : que devient Qr ? b) Ajout d'inerte à T,P constants : que deviennent les pressions partielles ?

#### Solution
**a)** p(H2O) augmente → Qr > K° → évolution dans le **sens indirect** (inhibition par la vapeur d'eau).

**b)** À P constante, l'inerte dilue : p(N2O) et p(H2O) diminuent → Qr < K° → évolution dans le **sens direct** (la décomposition est favorisée, comme une détente qui favorise le côté à 3 mol de gaz).

### Q37
> [!INDICATION]
> Bilan de matière à t : n(t), n1−n(t), (n1−n(t))/2. Nombre total de moles, puis loi des gaz parfaits.

#### Solution
$n_{tot} = \frac{3n_1 - n(t)}{2}$ ; $P(t) = n_{tot}RT/V$, d'où :

$$\boxed{P(t) - P_1 = \frac{(n_1 - n(t))\,RT}{2V}}$$

### Q38
> [!INDICATION]
> Dériver la relation de Q37 par rapport au temps et faire apparaître v = −(1/V)dn/dt.

#### Solution
$$\boxed{v = \frac{2}{RT}\frac{dP}{dt}}$$

### Q39
> [!INDICATION]
> Ordre 1 : v = k n(t)/V. Exprimer n(t) en fonction de P(t) (Q37) et réarranger sous la forme demandée.

#### Solution
$$\boxed{\frac{dP}{dt} + kP = \frac{3}{2}kP_1}$$

### Q40
> [!INDICATION]
> Équation linéaire du 1er ordre : solution particulière constante, transitoire en e^{−kt}, condition initiale P(0) = P1. Allure : de P1 vers 3P1/2.

#### Solution
$$\boxed{P(t) = \frac{P_1}{2}\left(3 - e^{-kt}\right)}$$

Courbe croissante concave, asymptote horizontale $P = \frac{3}{2}P_1$.

### Q41
> [!INDICATION]
> À partir de P(t), montrer que ln(3 − 2P/P1) = −kt : droite de pente −k. La pente se calcule sur le tableau de mesures (t, P/P1), sans la figure 7.

#### Solution
Entre t = 0 et t = 90 s (P/P1 = 1,314) : $\ln(3 - 2{,}628) = \ln(0{,}372) = -0{,}989$, donc :

$$\boxed{k = \frac{0{,}989}{90} \approx 1{,}1\times10^{-2}\ \mathrm{s^{-1}}}$$

### Q42
> [!INDICATION]
> t1/2 = ln2/k pour un ordre 1.

#### Solution
$$t_{1/2} = \frac{0{,}693}{1{,}1\times10^{-2}} \approx \boxed{63\ \mathrm{s}}$$

### Q43
> [!INDICATION]
> Loi d'Arrhenius k = A exp(−Ea/RT) : calculer k(1200)/k(873), sachant que t1/2 ∝ 1/k.

#### Solution
$$\frac{k(1200)}{k(873)} = \exp\!\left[\frac{280\times10^3}{8{,}31}\left(\frac{1}{873}-\frac{1}{1200}\right)\right] = e^{10{,}5} \approx 3{,}7\times10^4$$

$$t_{1/2}(1200\ \mathrm{K}) = \frac{63}{3{,}7\times10^4} \approx \boxed{1{,}7\ \mathrm{ms}}$$

### Q44
> [!INDICATION]
> Comparer t1/2(1200 K) à la durée de la compression (quelques dizaines de ms).

#### Solution
$t_{1/2} \approx 1{,}7$ ms << quelques dizaines de ms : le N2O est totalement décomposé dès la fin de la compression, en libérant O2 dans le cylindre → surplus de comburant, plus de carburant brûlé, gain de puissance : **le kit « nitro » est efficace précisément parce que la décomposition est quasi instantanée à 1200 K**.

#### Compléments de cours — Partie IV (thermochimie et cinétique)

**Formes mésomères de N2O.** 16 électrons de valence, squelette linéaire N–N–O. La forme $\mathrm{N{\equiv}N^{+}{-}O^{-}}$ prédomine (charge − sur l'atome le plus électronégatif) ; la forme « sans charges » $\mathrm{N{\equiv}N{=}O}$ viole l'octet sur le N central (10 électrons) et est exclue. Molécule linéaire mais polaire (moment dipolaire faible).

**Thermochimie avec changements d'état.** À T > Tfus (resp. Tvap), utiliser $\Delta H = \Delta H_{réaction}(298) + \sum \Delta_{chgt}H°$ via un cycle de Hess ; de même $S°(l) = S°(s) + \Delta_{fus}H°/T_{fus}$ (Q35). K° = exp(−ΔrG°/RT) ; ici K°(520 K) ≈ 2×10²⁶ : réaction quasi totale.

**Cinétique d'ordre 1 suivie par pression.** Pour N2O → N2 + ½O2 en réacteur fermé isotherme, P(t) = P1(3 − e^{−kt})/2 (Q37–Q40) : la pression finale vaut 3P1/2 (3 mol de gaz produits pour 1 mol de réactif). ln(3 − 2P/P1) = −kt (Q41) : droite de pente −k. Loi d'Arrhenius (Q43) : k varie de plusieurs ordres de grandeur entre 873 K et 1200 K, d'où t1/2 ≈ 63 s puis ≈ 1,7 ms.

## Partie V — Du « cash » en pierres précieuses modifiées

Dernière partie, courte et progressive : puits de potentiel infini (Q45), niveaux d'énergie (Q46), couleur absorbée/transmise (Q47). **Rappels de cours** : état stationnaire $\psi = \phi(x)e^{-jEt/\hbar}$ ; équation de Schrödinger indépendante du temps $-\frac{\hbar^2}{2m}\phi'' + V\phi = E\phi$ ; puits infini [0, a] : $\phi(0) = \phi(a) = 0$, $E_n = n^2h^2/(8ma^2)$ ; énergie d'un photon $hc/\lambda$ ; la couleur transmise est la complémentaire de la couleur absorbée (roue des couleurs).

### Q45
> [!INDICATION]
> a) Séparer les variables : ψ(x,t) = φ(x)e^{−jEt/ħ}. b) Équation indépendante du temps ; dans le puits V = 0. c) Conditions aux limites φ(0) = φ(a) = 0 → quantification.

#### Solution
**a)** $\psi(x,t) = \phi(x)\exp(-jEt/\hbar)$.

**b)** $-\frac{\hbar^2}{2m}\phi'' + V\phi = E\phi$ ; dans le puits : $\phi'' + \frac{2mE}{\hbar^2}\phi = 0$.

**c)** $\phi = A\sin(kx) + B\cos(kx)$, $k = \sqrt{2mE/\hbar^2}$ ; $\phi(0) = 0 \Rightarrow B = 0$ ; $\phi(a) = 0 \Rightarrow ka = n\pi$ :

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2ma^2} = \frac{n^2h^2}{8ma^2}}$$

### Q46
> [!INDICATION]
> a) n = 1 et n = 2 dans la formule de Q45 (E2 = 4E1). b) a' = 2^{1/3}a et E ∝ 1/a² : diviser par 2^{2/3}.

#### Solution
**a)** $E_1 = \frac{\pi^2\hbar^2}{2ma^2} = 0{,}931$ eV, $E_2 = 4E_1 = 3{,}74$ eV.

**b)** $E'_n = E_n/2^{2/3}$ :

$$\boxed{E'_1 \approx 0{,}587\ \mathrm{eV}, \qquad E'_2 \approx 2{,}36\ \mathrm{eV}}$$

### Q47
> [!INDICATION]
> La longueur d'onde absorbée correspond à ΔE = E'2 − E'1 (photon d'énergie hc/λ). Sur la roue des couleurs, la complémentaire du rouge (~700 nm) est le vert.

#### Solution
$$\Delta E = 2{,}36 - 0{,}587 = 1{,}77\ \mathrm{eV}$$

$$\lambda = \frac{hc}{\Delta E} = \frac{6{,}63\times10^{-34} \times 3{,}00\times10^8}{1{,}77 \times 1{,}60\times10^{-19}} \approx 7{,}0\times10^{-7}\ \mathrm{m}$$

$$\boxed{\lambda \approx 700\ \mathrm{nm}\ \text{(rouge absorbé)} \Rightarrow \text{transmission verte}}$$

Le cristal traité a l'aspect **vert**, comme une émeraude.

#### Compléments de cours — Partie V (puits infini et couleur)

**Particule dans un puits infini.** États stationnaires $\psi_n(x,t) = \sqrt{2/a}\sin(n\pi x/a)\,e^{-jE_n t/\hbar}$ ; énergies quantifiées $E_n = n^2h^2/(8ma^2)$ (Q45–Q46). **Abaisser la confinement** (élargir le puits de a à a' = 2^{1/3}a) divise chaque énergie par 2^{2/3} : la transition fondamentale passe de 2,81 eV (442 nm, violet) à 1,77 eV (700 nm, rouge).

**Couleur d'un cristal.** La lumière blanche transmise est le blanc moins la lumière absorbée : la couleur perçue est la **complémentaire** de la couleur absorbée (roue des couleurs, figure 8). Absorption dans le rouge (700 nm) → cristal vert (Q47) : c'est l'effet du traitement thermique sur la pierre.

## Bilan

**Méthodes à retenir**

- **Mécanique du solide avec frottement** (Partie I) : bilan des actions ; PFD ; théorème de la puissance cinétique (en roulement sans glissement, les contacts ne travaillent pas) ; loi du moment cinétique scalaire sur chaque roue (pivot parfait, régime permanent) ; les actions internes (couple moteur) n'apparaissent pas dans le bilan sur le système entier ; condition d'adhérence $|T| \le fN$ appliquée à la roue motrice, avec le transfert de charge $N_1 - N_2 = T_2 h/b$. Résultats-clés : $P_m = 450$ kW ≈ 611 ch, $\Gamma_m = 4500$ N·m, $m_{0\max} \approx 3{,}2$ t (traction, échec) contre $m'_{0\max} \approx 4{,}6$ t (propulsion, succès).
- **Ondes et Doppler** (Partie II) : Maxwell-Faraday + transformation (σ) des champs dans le référentiel du miroir mobile ; continuité de E tangentiel sur le conducteur parfait → $f_2/f_1 = (c-V)/(c+V)$, $\Delta f \approx -2f_1V/c$ ; radar ULB : portée $c/(2f_r)$, Shannon, $\delta f = f_s/N$. Résultats-clés : V ≈ 112 km/h, portée 300 m, $f_{s\min} \approx 16$ kHz, $\delta V \approx 3{,}5$ km/h.
- **Thermochimie du moteur** (Partie III) : cycle de Beau de Rochas $\eta = 1 - a^{1-\gamma}$ ; premier principe en écoulement permanent ; $P_m = \dot m[\frac{pci}{(pco)} - c_p\Delta T]$ ; $\dot m = \rho_{ad}Cf_{vilb}/2$ ; le turbo augmente ρad (débit × 2,2, puissance × 3) en récupérant l'énergie de l'échappement ; le N2O apporte un comburant à 33 % de O2. Résultats-clés : η ≈ 46 %, nair ≈ 1,66 mol/s et P ≈ 108 ch (atmo), 340 ch (turbo), 936 ch (full nitro théorique), 476 ch (boost limité), autonomie ≈ 11 min.
- **Chimie de N2O** (Partie IV) : formes mésomères (octet) et polarité ; Hess avec changements d'état ; K° = exp(−ΔrG°/RT) ; déplacements d'équilibre via Qr ; ordre 1 suivi par P(t), Arrhenius. Résultats-clés : ΔrH° = −46,8 kJ/mol, ΔrS° = +414 J/K/mol, K°(520 K) ≈ 2×10²⁶, k(873 K) ≈ 1,1×10⁻² s⁻¹, t1/2 : 63 s à 873 K, 1,7 ms à 1200 K.
- **Mécanique quantique** (Partie V) : puits infini, $E_n = n^2h^2/(8ma^2)$ ; élargissement du puits → énergies divisées par 2^{2/3} ; absorption à 700 nm (rouge) → transmission verte.

**Pré-requis à revoir** : lois de Coulomb et théorèmes de la mécanique du solide ; équations de Maxwell et ondes planes ; changement de référentiel à V << c ; cycle de Beau de Rochas et premier principe en écoulement permanent ; thermochimie (Hess, entropie, constante d'équilibre) ; cinétique formelle et loi d'Arrhenius ; équation de Schrödinger et puits infini.

**Questions classiques transposables à d'autres sujets** : Q3 (bilan de puissance en roulement sans glissement), Q4–Q5 (roue motrice/folle), Q7–Q8 (masse maximale tractable, traction vs propulsion), Q11 (Doppler sur miroir mobile), Q13 (radar à impulsions, Shannon, FFT), Q16 (rendement de Beau de Rochas), Q24–Q26 (puissance d'un moteur atmosphérique), Q35 (Hess avec changements d'état), Q39–Q41 (ordre 1 suivi par pression), Q43 (Arrhenius), Q45–Q47 (puits infini et couleur).

**Grandeurs numériques de référence du sujet** (à contrôler dans vos calculs) :

- Partie I : $P_m = 450$ kW ≈ 611 ch (≈ 306 ch par voiture) ; $\Gamma_m = 4500$ N·m ; $N_1 \approx 18{,}3$ kN, $N_2 \approx 11{,}7$ kN ; $m_{0\max} \approx 3{,}2$ t (traction) ; $m'_{0\max} \approx 4{,}6$ t (propulsion) ;
- Partie II : $f_2/f_1 = (c-V)/(c+V)$ ; Δf = −5,0 kHz → V ≈ 112 km/h ; portée 300 m ; $f_{s\min} \approx 16$ kHz ; $\delta V \approx 0{,}97$ m/s ≈ 3,5 km/h ;
- Partie III : η ≈ 46 % ; τ = 50 ms ; (pco)air ≈ 15,9 ; pci ≈ 44 MJ/kg ; ρad ≈ 1,20 kg/m³ ; nair ≈ 1,66 mol/s ; Pmatmo ≈ 80 kW ≈ 108 ch ; Pmturbo = 340 ch ; (pco)N2O ≈ 9,65 ; full nitro ≈ 936 ch ; boost 476 ch ; durée du boost ≈ 11 min ;
- Partie IV : ΔrH° = −46,8 kJ/mol ; ΔrS° = +414 J·K⁻¹·mol⁻¹ ; K°(520 K) ≈ 2×10²⁶ ; k(873 K) ≈ 1,1×10⁻² s⁻¹ ; t1/2 = 63 s (873 K) et ≈ 1,7 ms (1200 K) ;
- Partie V : E1 = 0,931 eV, E2 = 3,74 eV ; E'1 ≈ 0,587 eV, E'2 ≈ 2,36 eV ; λ absorbée ≈ 700 nm (rouge) → vert transmis.

**Limites** : les figures 1, 2, 3, 5, 7, 8 et les photos sont des images non lisibles dans la source texte ; pour les questions concernées (Q1, Q14, Q41, Q47), la méthode est donnée et la réponse déductible du texte (Q41 : pente calculée sur le tableau de mesures ; Q47 : roue des couleurs usuelle, 700 nm = rouge). Voir la revue pour le détail.
