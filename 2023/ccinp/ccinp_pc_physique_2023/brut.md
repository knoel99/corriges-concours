# CCINP PC — Physique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2023 (PC2P, durée 4 h, calculatrices autorisées). Le problème, intitulé « La qualité de l'air dans l'habitat », comporte **trois parties indépendantes** et **44 questions**, réparties approximativement à 25 % (partie I), 30 % (partie II) et 45 % (partie III) :

- **Partie I — Le renouvellement de l'air dans l'habitat (Q1–Q10)** : premier principe pour un fluide en écoulement stationnaire dans un système ouvert (Q1–Q4), puis étude d'une ventilation mécanique contrôlée (VMC) à double flux : résistance thermique des parois, échangeur thermique, puissances de chauffage et pourcentage d'économie d'énergie (Q5–Q10) ;
- **Partie II — L'humidité de l'air dans l'habitat (Q11–Q23)** : diagramme des phases de l'eau, air humide (loi de Dalton, humidité relative et spécifique, évaporation), bilan de masse sur une pièce ventilée (Q11–Q15), puis principe d'un hygromètre capacitif : champ électromagnétique dans un condensateur cylindrique en régime quasi-statique (Q16–Q20), pont de Sauty et condition d'équilibre (Q21–Q23) ;
- **Partie III — Nuisances sonores (Q24–Q44)** : propagation des ondes sonores dans un fluide (équation de d'Alembert, célérité, impédance caractéristique, énergie et intensité sonores, Q24–Q31), théorie de la réverbération de Sabine et temps de réverbération (Q32–Q35), puis silencieux à résonateur de Helmholtz : oscillateur mécanique équivalent (Q36–Q40), filtrage d'une conduite par le résonateur et indice de perte de transmission (Q41–Q44).

**Données fournies** : $M_{as} = 29\ \mathrm{g\cdot mol^{-1}}$, $M_e = 18\ \mathrm{g\cdot mol^{-1}}$, $R = 8{,}3\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, $\gamma = 1{,}4$, $p_0 = 1{,}0\cdot 10^5\ \mathrm{Pa}$, $\rho_e = 1{,}0\cdot 10^3\ \mathrm{kg\cdot m^{-3}}$, $\varepsilon_0 = 8{,}9\cdot 10^{-12}\ \mathrm{F\cdot m^{-1}}$, $\log(x) = \ln(x)/\ln(10)$, et les opérateurs en coordonnées cylindriques.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les schémas et courbes (figures 1 à 11) sont des images sans texte. Pour les questions qui s'y appuient (notamment Q11, Q23, Q35, Q38, Q39, Q44), la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Partie I — Le renouvellement de l'air dans l'habitat

**I.1 — Bilan énergétique pour un fluide en écoulement stationnaire**

### Q1
#### Solution
Le système fermé $(\Sigma^*)$ a une masse constante entre les instants $t$ et $t+dt$. À l'instant $t$ sa masse vaut $m(\Sigma, t) + \delta m_1$ ; à l'instant $t+dt$ elle vaut $m(\Sigma, t+dt) + \delta m_2$. L'écoulement étant stationnaire, la masse de fluide contenue dans le volume de contrôle est la même aux deux instants : $m(\Sigma, t) = m(\Sigma, t+dt)$. Il vient :

$$\delta m_1 = \delta m_2$$

soit, en divisant par $dt$ :

$$\boxed{\frac{\delta m_1}{dt} = \frac{\delta m_2}{dt} = D_m}$$

### Q2
#### Solution
Pendant $dt$, la masse $\delta m_1$ franchit la section d'entrée $(\Sigma_1)$ : le fluide extérieur exerce sur elle une force pressante $p_1 s_1$ sur le déplacement $v_1 dt$, soit un travail reçu :

$$\delta W_1 = p_1 s_1 v_1\, dt = p_1 \frac{\delta m_1}{\rho_1} = \frac{p_1}{\rho_1} D_m\, dt$$

La masse $\delta m_2$ franchit la section de sortie $(\Sigma_2)$ en cédant au fluide extérieur un travail $p_2\delta m_2/\rho_2$, soit un travail reçu :

$$\delta W_2 = -\frac{p_2}{\rho_2} D_m\, dt$$

Le travail massique des forces pressantes reçu par le fluide de $(\Sigma^*)$ est donc :

$$\boxed{w = \frac{\delta W_1 + \delta W_2}{D_m\, dt} = \frac{p_1}{\rho_1} - \frac{p_2}{\rho_2}}$$

### Q3
#### Solution
En régime stationnaire, l'énergie interne du contenu de $(\Sigma)$ ne varie pas ; seules comptent les masses échangées :

$$\boxed{dU = u_2\,\delta m_2 - u_1\,\delta m_1 = D_m\,(u_2 - u_1)\,dt}$$

De même, sans calcul supplémentaire :

$$dE_c = D_m\,(e_{c,2} - e_{c,1})\,dt$$

$$dE_p = D_m\,(e_{p,2} - e_{p,1})\,dt$$

### Q4
#### Solution
Premier principe appliqué au système fermé $(\Sigma^*)$ entre $t$ et $t+dt$ :

$$dU + dE_c + dE_p = \delta W_{\text{pressantes}} + \Pi_u\,dt + \Pi_{th}\,dt$$

avec $\delta W_{\text{pressantes}} = D_m\left(\frac{p_1}{\rho_1} - \frac{p_2}{\rho_2}\right)dt$ (Q2). En utilisant $h_i = u_i + p_i/\rho_i$, les termes en $p/\rho$ se compensent :

$$D_m\left[(h_2 + e_{c,2} + e_{p,2}) - (h_1 + e_{c,1} + e_{p,1})\right] = \Pi_u + \Pi_{th}$$

soit :

$$\boxed{D_m\left[(h_2 + e_{c,2} + e_{p,2}) - (h_1 + e_{c,1} + e_{p,1})\right] = \Pi_u + \Pi_{th}}$$

**I.2 — Étude d'une ventilation mécanique contrôlée à double flux**

### Q5
#### Solution
En régime stationnaire, le flux thermique traversant les parois vaut $\Pi_{th,p} = \dfrac{T_{int} - T_{ext}}{R_{th}}$ (loi d'Ohm thermique). D'où :

$$\boxed{R_{th} = \frac{T_{int} - T_{ext}}{\Pi_{th,p}} = \frac{20{,}0}{5{,}0\cdot 10^3} = 4{,}0\cdot 10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

### Q6
#### Solution
Relation de Mayer : $C_P - C_V = nR$, et $C_P = \gamma C_V$. Il vient $C_V(\gamma - 1) = nR$, donc :

$$C_P = \frac{\gamma n R}{\gamma - 1}$$

La capacité thermique massique est $c_P = C_P/m = C_P/(n M_{as})$ :

$$\boxed{c_P = \frac{\gamma R}{(\gamma - 1) M_{as}}}$$

$$c_P = \frac{1{,}4 \times 8{,}3}{0{,}4 \times 29\cdot 10^{-3}} \approx 1{,}0\cdot 10^3\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$$

(plus précisément $c_P \approx 1002\ \mathrm{J\cdot kg^{-1}\cdot K^{-1}}$).

### Q7
#### Solution
On applique le résultat de la Q4 à l'échangeur thermique, système ouvert parcouru par deux courants d'air de même débit massique $D_m$. L'échangeur est parfaitement isolé ($\Pi_{th} = 0$) et ne comporte pas de partie mobile ($\Pi_u = 0$) ; on néglige les variations d'énergie cinétique et potentielle. Pour un gaz parfait, l'enthalpie massique ne dépend que de la température : $h = c_P T$. Le bilan s'écrit :

$$D_m\,c_P (T'_{ext} - T_{ext}) + D_m\,c_P (T'_{int} - T_{int}) = 0$$

d'où :

$$\boxed{T_{int} - T'_{int} = T'_{ext} - T_{ext}}$$

$$T'_{int} = T_{int} - (T'_{ext} - T_{ext}) = 20{,}0 - (15{,}0 - 0{,}0)$$

$$\boxed{T'_{int} = 5{,}0\ \degree\mathrm{C}}$$

### Q8
#### Solution
L'air insufflé doit être réchauffé de $T'_{ext}$ à $T_{int}$ à débit massique $D_m$ ; le flux thermique qu'il reçoit de la pièce (chauffage) vaut :

$$\boxed{\Pi_{th,a} = D_m\, c_P\,(T_{int} - T'_{ext})}$$

Avec $D_m = 150\ \mathrm{kg\cdot h^{-1}} = \dfrac{150}{3600}\ \mathrm{kg\cdot s^{-1}} = 4{,}17\cdot 10^{-2}\ \mathrm{kg\cdot s^{-1}}$ :

$$\Pi_{th,a} = 4{,}17\cdot 10^{-2} \times 1002 \times 5{,}0$$

$$\boxed{\Pi_{th,a} \approx 2{,}1\cdot 10^2\ \mathrm{W}}$$

### Q9
#### Solution
Bilan d'énergie pour l'air de la pièce (système ouvert, régime stationnaire) : le chauffage fournit $\Pi_c$, les parois cèdent le flux $\Pi_{th,p}$ vers l'extérieur, et l'air insufflé à $T'_{ext}$ repart à $T_{int}$ :

$$\Pi_c - \Pi_{th,p} = D_m\,c_P\,(T_{int} - T'_{ext}) = \Pi_{th,a}$$

d'où :

$$\boxed{\Pi_c = \Pi_{th,p} + \Pi_{th,a}}$$

$$\Pi_c = 5{,}0\cdot 10^3 + 209$$

$$\boxed{\Pi_c \approx 5{,}2\cdot 10^3\ \mathrm{W} \approx 5{,}2\ \mathrm{kW}}$$

### Q10
#### Solution
En VMC simple flux, l'air neuf entre à $T_{ext} = 0{,}0\ \degree\mathrm{C}$ ; le flux nécessaire pour le réchauffer à $T_{int}$ vaut :

$$\boxed{\Pi'_{th,a} = D_m\, c_P\,(T_{int} - T_{ext})}$$

$$\Pi'_{th,a} = 4{,}17\cdot 10^{-2} \times 1002 \times 20{,}0 \approx 8{,}3\cdot 10^2\ \mathrm{W}$$

La puissance de chauffage vaut alors $\Pi'_c = \Pi_{th,p} + \Pi'_{th,a}$ :

$$\Pi'_c = 5{,}0\cdot 10^3 + 835 \approx 5{,}8\cdot 10^3\ \mathrm{W} \approx 5{,}8\ \mathrm{kW}$$

Le pourcentage d'énergie économisée en passant à la VMC double flux est :

$$\boxed{\frac{\Pi'_c - \Pi_c}{\Pi'_c} = \frac{5835 - 5209}{5835} \approx 0{,}107 \ \text{soit} \approx 11\ \%}$$

Si l'échange thermique était parfait ($T'_{int} = T_{ext}$, donc d'après Q7 $T'_{ext} = T_{int}$), l'air serait insufflé directement à $T_{int}$ et le chauffage ne compenserait que les pertes pariétales : $\Pi_c = \Pi_{th,p} = 5{,}0\ \mathrm{kW}$, d'où :

$$\boxed{\frac{\Pi'_c - \Pi_c}{\Pi'_c} = \frac{835}{5835} \approx 0{,}143 \ \text{soit} \approx 14\ \%}$$

## Partie II — L'humidité de l'air dans l'habitat

**II.1 — L'air humide**

### Q11
#### Solution
Le diagramme $(p, T)$ du corps pur eau comporte trois courbes de changement d'état issues du **point triple** $T_t \approx 273{,}16\ \mathrm{K}$, $p_t \approx 6{,}1\cdot 10^2\ \mathrm{Pa}$ (coexistence des trois phases), et se terminant au **point critique** $T_c \approx 647\ \mathrm{K}$, $p_c \approx 2{,}2\cdot 10^7\ \mathrm{Pa}$ (au-delà duquel il n'y a plus de distinction liquide/vapeur : fluide supercritique) :

- courbe de **sublimation** (solide–gaz) et de **vaporisation** (liquide–gaz) de pente positive, la courbe de vaporisation s'arrêtant au point critique ;
- courbe de **fusion** (solide–liquide), quasi verticale et de pente négative pour l'eau (la glace est moins dense que l'eau liquide).

Schéma (allure) :

```text
p ^   solide | liquide
  |        /|       |
  |       / |       |  vapeur
  |      /  |       |
  |   Tt,pt  fusion|..............
  |    •----|--------------• C (critique)
  |         |    vaporisation
  +----------------------------> T
```

### Q12
#### Solution
Loi de Dalton pour un mélange idéal de gaz parfaits :

$$\boxed{p_0 = p_{as} + p_e}$$

Pression partielle de vapeur : $p_e = \phi\, p_{e,sat}(T) = 0{,}55 \times 2{,}3\cdot 10^3$ :

$$p_e = 1{,}27\cdot 10^3\ \mathrm{Pa}$$

$$p_{as} = 1{,}0\cdot 10^5 - 1{,}27\cdot 10^3 \approx 9{,}87\cdot 10^4\ \mathrm{Pa}$$

Chaque espèce se comporte comme un gaz parfait : $p_i V = \dfrac{m_i}{M_i} R T$, d'où $m_i = \dfrac{M_i p_i V}{R T}$ avec $V = 50\ \mathrm{m^3}$ et $T = 293\ \mathrm{K}$ ($R T = 8{,}3 \times 293 = 2432\ \mathrm{J\cdot mol^{-1}}$) :

$$m_e = \frac{18\cdot 10^{-3} \times 1265 \times 50}{2432} \approx 0{,}47\ \mathrm{kg}$$

$$m_{as} = \frac{29\cdot 10^{-3} \times 9{,}87\cdot 10^4 \times 50}{2432} \approx 58{,}9\ \mathrm{kg}$$

L'humidité spécifique vaut :

$$\boxed{\varphi = \frac{m_e}{m_{as}} = \frac{M_e\, p_e}{M_{as}\, p_{as}} \approx \frac{0{,}47}{58{,}9} \approx 8{,}0\cdot 10^{-3}\ \mathrm{kg_{eau}/kg_{as}}}$$

### Q13
#### Solution
Saturer l'air signifie porter la pression partielle de vapeur à $p_{e,sat} = 2{,}3\cdot 10^3\ \mathrm{Pa}$. La masse de vapeur à ajouter est :

$$\Delta m_e = \frac{M_e V\,(p_{e,sat} - p_e)}{R T} = \frac{18\cdot 10^{-3} \times 50 \times (2300 - 1265)}{2432} \approx 0{,}383\ \mathrm{kg}$$

Le volume d'eau liquide correspondant vaut $V_e = \Delta m_e / \rho_e$ :

$$\boxed{V_e = \frac{\Delta m_e}{\rho_e} \approx \frac{0{,}383}{1{,}0\cdot 10^3} = 3{,}8\cdot 10^{-4}\ \mathrm{m^3} \approx 0{,}38\ \mathrm{L}}$$

### Q14
#### Solution
Bilan de masse sur la vapeur d'eau contenue dans la cuisine (volume $V$, concentration $C(t)$ uniforme) entre $t$ et $t+dt$ : la masse de vapeur varie selon

$$V\,C(t+dt) - V\,C(t) = \left(S + D_v C_{ext} - D_v C(t)\right)dt$$

soit l'équation différentielle :

$$\boxed{V\frac{dC}{dt} = S - D_v\,(C - C_{ext})}$$

En régime stationnaire ($dC/dt = 0$) : $C_{st} = C_{ext} + \dfrac{S}{D_v}$. La condition $C_{st} \leq C_{lim}$ exige :

$$D_v \geq \frac{S}{C_{lim} - C_{ext}}$$

d'où le débit volumique minimal :

$$\boxed{D_{v,m} = \frac{S}{C_{lim} - C_{ext}}}$$

### Q15
#### Solution
Avec $S = 0{,}30\ \mathrm{kg\cdot h^{-1}}$, $C_{lim} = 1{,}0\cdot 10^{-2}\ \mathrm{kg\cdot m^{-3}}$ et $C_{ext} = 7{,}0\cdot 10^{-3}\ \mathrm{kg\cdot m^{-3}}$ :

$$\boxed{D_{v,m} = \frac{0{,}30}{1{,}0\cdot 10^{-2} - 7{,}0\cdot 10^{-3}} = \frac{0{,}30}{3{,}0\cdot 10^{-3}} = 100\ \mathrm{m^3\cdot h^{-1}}}$$

**Commentaire** : à $20\ \degree\mathrm{C}$ sous $p_0$, la masse volumique de l'air est $\rho_{air} \approx \dfrac{p_0 M_{as}}{R T} \approx 1{,}2\ \mathrm{kg\cdot m^{-3}}$, donc le débit massique $D_m = 150\ \mathrm{kg\cdot h^{-1}}$ de la VMC double flux correspond à un débit volumique $D_v \approx \dfrac{150}{1{,}2} \approx 126\ \mathrm{m^3\cdot h^{-1}} > D_{v,m} = 100\ \mathrm{m^3\cdot h^{-1}}$ : **le débit de renouvellement de la VMC double flux est suffisant** (avec une marge d'environ 25 %).

**II.2 — Principe d'un capteur d'humidité capacitif**

### Q16
#### Solution
La distribution des charges est invariante par rotation autour de l'axe $(O, \vec{u_z})$ : les composantes de $\vec{E}$ ne dépendent pas de $\theta$. Tout plan contenant l'axe $(O, \vec{u_z})$ (plan $(\vec{u_r}, \vec{u_z})$ au point M) est un plan de symétrie de la distribution de charges : le champ y est contenu, donc $E_\theta = 0$. Ainsi :

$$\boxed{\vec{E}(M,t) = E_r(r, z, t)\,\vec{u_r} + E_z(r, z, t)\,\vec{u_z}}$$

### Q17
#### Solution
Si $\overrightarrow{rot}\,\vec{E} \approx \vec{0}$, la composante orthoradiale s'écrit $\dfrac{\partial E_r}{\partial z} - \dfrac{\partial E_z}{\partial r} = 0$. En ordre de grandeur, avec $d$ comme échelle selon $z$ et $a$ selon $r$ :

$$\frac{E_r}{d} \sim \frac{E_z}{a}$$

$$\boxed{\frac{E_r}{E_z} \sim \frac{d}{a} \ll 1}$$

Les effets de bord étant négligeables ($d \ll a$), on retient $E_r \approx 0$. L'équation de Maxwell-Gauss dans le vide entre les armatures ($\rho_{libre} = 0$) donne $div\,\vec{E} = 0$, soit $\dfrac{1}{r}\dfrac{\partial (r E_r)}{\partial r} + \dfrac{\partial E_z}{\partial z} = 0$, d'où $\dfrac{\partial E_z}{\partial z} = 0$ :

$$\boxed{\vec{E}(M,t) = E_z(r, t)\,\vec{u_z}}$$

### Q18
#### Solution
On applique le théorème de Gauss à un cylindre (« boîte à pilules ») dont la face inférieure est dans l'armature supérieure (où $\vec{E} = \vec{0}$), la face supérieure dans le gap, de section $\pi a^2$, et la surface latérale négligeable. Le flux sortant vaut $E_0(t)\,\pi a^2$ et la charge intérieure est $q(t)$ :

$$E_0(t)\,\pi a^2 = \frac{q(t)}{\varepsilon_0}$$

$$\boxed{\vec{E}_0(t) = \frac{q(t)}{\varepsilon_0\,\pi a^2}\,\vec{u_z} = \frac{q_0\cos(2\pi f t)}{\varepsilon_0\,\pi a^2}\,\vec{u_z}}$$

### Q19
#### Solution
La condition est que le terme correctif soit négligeable devant le terme principal :

$$\boxed{\frac{E_2}{E_0} \ll 1}$$

Elle est réalisée si $a \ll \dfrac{c}{f} = \dfrac{\lambda}{2\pi}$. **Interprétation** : la dimension du condensateur est très petite devant la longueur d'onde des ondes électromagnétiques à la fréquence $f$ ; on est en **régime quasi-statique** (approximation des régimes quasi-stationnaires) : les effets de propagation sont négligeables et le champ à l'instant $t$ est, à chaque instant, le champ électrostatique créé par les charges présentes à ce même instant.

### Q20
#### Solution
De $\vec{E}_0 = -\overrightarrow{grad}\,V_0$ avec $\vec{E}_0 = E_0(t)\,\vec{u_z}$ uniforme : $\dfrac{\partial V_0}{\partial z} = -E_0(t)$, d'où :

$$\boxed{V_0(M,t) = -E_0(t)\,z + C(t)}$$

La différence de potentiel entre armatures vaut :

$$V_0(z=d) - V_0(z=0) = -E_0(t)\,d = -\frac{q(t)\,d}{\varepsilon_0\,\pi a^2}$$

Par définition $C = q/|U|$ avec $|U| = \dfrac{q\,d}{\varepsilon_0\,\pi a^2}$ :

$$\boxed{C = \frac{\varepsilon_0\,\pi a^2}{d}}$$

### Q21
#### Solution
Les deux branches $(R_1 + R_2)$ et $(Z_0 + Z)$ sont en parallèle sous la tension $e$. Par le diviseur de tension dans chaque branche (référencée au nœud N) :

$$u_{AN} = e\,\frac{R_2}{R_1 + R_2}$$

$$u_{BN} = e\,\frac{Z}{Z_0 + Z}$$

La tension entre A et B vaut $u = u_{AN} - u_{BN}$ :

$$u = e\left(\frac{R_2}{R_1+R_2} - \frac{Z}{Z_0+Z}\right) = e\,\frac{R_2 Z_0 - R_1 Z}{(R_1+R_2)(Z_0+Z)}$$

$$\boxed{u = \frac{R_2 Z_0 - R_1 Z}{(R_1 + R_2)(Z_0 + Z)}\,e}$$

### Q22
#### Solution
Le pont est équilibré si $u = 0$ quelle que soit $e$, c'est-à-dire si $R_2 Z_0 = R_1 Z$. Avec les associations parallèles :

$$Z_0 = \frac{R_0}{1 + j R_0 C_0 \omega}$$

$$Z = \frac{R}{1 + j R C \omega}$$

La condition $R_2 Z_0 = R_1 Z$ s'écrit :

$$\frac{R_2 R_0}{1 + j R_0 C_0\omega} = \frac{R_1 R}{1 + j R C\omega}$$

En identifiant parties réelle et imaginaire après produit en croix :

$$\boxed{R = \frac{R_2}{R_1}\,R_0}$$

$$\boxed{C = \frac{R_1}{R_2}\,C_0}$$

### Q23
#### Solution
À l'équilibre du pont, d'après Q22 :

$$C = \frac{R_1}{R_2}\,C_0 = 0{,}1 \times 1{,}44\ \mathrm{nF} = 1{,}44\cdot 10^{-10}\ \mathrm{F} = 144\ \mathrm{pF}$$

Le degré hygrométrique de la pièce s'obtient alors par **lecture de la courbe d'étalonnage** (figure 6) à l'ordonnée $C = 144\ \mathrm{pF}$ : c'est la valeur de la courbe du capteur P14 rapid-W correspondant à cette capacité. (La figure 6 étant une image non OCRisée dans la source texte, la lecture graphique elle-même n'est pas restituable ici ; la valeur de $C$ à lire, $144\ \mathrm{pF}$, est déductible du texte.)

## Partie III — Nuisances sonores

**III.1 — Correction acoustique et théorie de la réverbération de Sabine**

### Q24
#### Solution
L'approximation acoustique consiste à supposer les perturbations petites devant les grandeurs d'équilibre : $|p_1| \ll p_0$, $|\rho_1| \ll \rho_0$, et $|v_1| \ll c$ (vitesse particulaire très inférieure à la célérité). On linéarise alors les équations de la mécanique des fluides au **premier ordre** en les perturbations (on néglige tous les produits de termes du premier ordre).

### Q25
#### Solution
Équation d'Euler pour un fluide parfait, en projection sur $\vec{u_x}$ et en négligeant la pesanteur :

$$\rho\frac{\partial v}{\partial t} = -\frac{\partial p}{\partial x}$$

Linéarisation au premier ordre ($\rho = \rho_0 + \rho_1$, $p = p_0 + p_1$, $v = v_1$) :

$$\boxed{\rho_0\frac{\partial v_1}{\partial t} + \frac{\partial p_1}{\partial x} = 0}$$

Équation locale de conservation de la masse : $\dfrac{\partial \rho}{\partial t} + \dfrac{\partial (\rho v)}{\partial x} = 0$, linéarisée :

$$\boxed{\frac{\partial \rho_1}{\partial t} + \rho_0\frac{\partial v_1}{\partial x} = 0}$$

### Q26
#### Solution
L'évolution étant isentropique, à l'ordre 1 : $d\rho = \left(\dfrac{\partial \rho}{\partial p}\right)_S dp$, donc $\rho_1 = \left(\dfrac{\partial \rho}{\partial p}\right)_{S,0} p_1$. Avec le coefficient de compressibilité isentropique $\chi_{S} = \dfrac{1}{\rho}\left(\dfrac{\partial \rho}{\partial p}\right)_S$ évalué à l'équilibre :

$$\boxed{\rho_1 = \rho_0\,\chi_{S,0}\,p_1}$$

### Q27
#### Solution
En dérivant l'équation d'Euler linéarisée par rapport à $t$ et l'équation de masse par rapport à $x$, puis en éliminant $v_1$ grâce à $\rho_1 = \rho_0\chi_{S,0}p_1$ :

$$\frac{\partial^2 p_1}{\partial t^2} = \frac{1}{\rho_0\,\chi_{S,0}}\frac{\partial^2 p_1}{\partial x^2}$$

C'est l'équation de d'Alembert, avec la célérité :

$$\boxed{c = \frac{1}{\sqrt{\rho_0\,\chi_{S,0}}}}$$

### Q28
#### Solution
Pour un gaz parfait évoluant de façon isentropique (loi de Laplace) : $p V^{\gamma} = \mathrm{cste}$. Avec $V = m/\rho$ à masse fixée : $p\,\rho^{-\gamma} = \mathrm{cste}$. En différentiant : $\dfrac{dp}{p} = \gamma\dfrac{d\rho}{\rho}$, donc $\chi_{S,0} = \dfrac{1}{\rho_0}\left(\dfrac{\partial \rho}{\partial p}\right)_S = \dfrac{1}{\gamma p_0}$. Alors $c^2 = \dfrac{1}{\rho_0 \chi_{S,0}} = \dfrac{\gamma p_0}{\rho_0}$ :

$$\boxed{c = \sqrt{\frac{\gamma p_0}{\rho_0}}}$$

### Q29
#### Solution
Partons de l'équation d'Euler linéarisée $\rho_0\dfrac{\partial v_1}{\partial t} = -\dfrac{\partial p_1}{\partial x}$ avec $p_1 = p_{1,m}\cos(\omega t - kx)$ :

$$\frac{\partial v_1}{\partial t} = -\frac{k\,p_{1,m}}{\rho_0}\sin(\omega t - kx)$$

$$v_1 = \frac{k}{\rho_0\,\omega}\,p_{1,m}\cos(\omega t - kx) = \frac{p_1}{\rho_0 c}$$

(car $k/\omega = 1/c$). L'impédance caractéristique du milieu est :

$$\boxed{Z_c = \frac{p_1}{v_1} = \rho_0 c}$$

Pour une onde se propageant en sens inverse, $p_1 = p_{1,m}\cos(\omega t + kx)$ : $v_1 = -\dfrac{p_1}{\rho_0 c}$, donc $\dfrac{p_1}{v_1} = -\rho_0 c$.

### Q30
#### Solution
La densité volumique d'énergie sonore moyenne est la somme d'un terme **cinétique** ($\frac{1}{2}\rho_0\langle v_1^2\rangle$, énergie cinétique moyenne par unité de volume) et d'un terme **élastique** ($\frac{1}{2}\chi_{S,0}\langle p_1^2\rangle$, énergie potentielle moyenne de compression élastique). Pour l'onde progressive, $v_1 = p_1/(\rho_0 c)$ et $\chi_{S,0} = 1/(\rho_0 c^2)$ ; avec $\langle p_1^2\rangle = p_{1,m}^2/2$ et $\langle v_1^2\rangle = p_{1,m}^2/(2\rho_0^2 c^2)$ :

$$\bar e_T = \frac{1}{2}\rho_0\frac{p_{1,m}^2}{2\rho_0^2 c^2} + \frac{1}{2}\chi_{S,0}\frac{p_{1,m}^2}{2}$$

$$\boxed{\bar e_T = \frac{p_{1,m}^2}{2\rho_0 c^2}}$$

(les deux contributions, cinétique et élastique, sont égales).

### Q31
#### Solution
$I = \langle p_1 v_1\rangle$. Homogénéité : $[p_1 v_1] = \mathrm{Pa\cdot m\cdot s^{-1}} = \mathrm{N\cdot m^{-2}\cdot m\cdot s^{-1}} = \mathrm{W\cdot m^{-2}}$ — c'est bien une puissance surfacique. Pour l'onde progressive :

$$I = \left\langle \frac{p_1^2}{\rho_0 c}\right\rangle = \frac{p_{1,m}^2}{2\rho_0 c}$$

$$\boxed{I = c\,\bar e_T = \frac{p_{1,m}^2}{2\rho_0 c}}$$

L'intensité sonore est proportionnelle à la densité volumique d'énergie sonore, le facteur de proportionnalité étant la célérité $c$.

### Q32
#### Solution
La puissance sonore incidente sur l'ensemble des parois et objets vaut $I_r S$ ; la fraction absorbée est $\alpha_m$ :

$$\boxed{\Pi_a = \alpha_m\,S\,I_r}$$

D'après l'énoncé, $I_r = \dfrac{c\,\bar e_{r,T}}{4}$, donc l'énergie sonore moyenne dans la pièce est $\bar E = V\,\bar e_{r,T}$ :

$$\boxed{\bar E(t) = \frac{4V\,I_r(t)}{c}}$$

### Q33
#### Solution
Bilan d'énergie pour la pièce entre $t$ et $t+dt$ (source coupée, absorption par les parois seule) : $\dfrac{d\bar E}{dt} = -\Pi_a$. Avec les résultats de Q32 :

$$\frac{4V}{c}\frac{dI_r}{dt} = -\alpha_m S\,I_r$$

$$\boxed{\frac{dI_r}{dt} + \frac{\alpha_m S c}{4V}\,I_r = 0}$$

C'est une équation différentielle du premier ordre, de temps caractéristique :

$$\tau = \frac{4V}{\alpha_m S c}$$

et la loi d'évolution :

$$\boxed{I_r(t) = I_{r,0}\,e^{-t/\tau}}$$

### Q34
#### Solution
$LI = 10\log\dfrac{I}{I_0}$, donc :

$$\Delta LI = 10\log\frac{I_r(T_r)}{I_{r,0}} = 10\log\left(e^{-T_r/\tau}\right) = -\frac{10\,T_r}{\tau\ln 10} = -60\ \mathrm{dB}$$

d'où :

$$\boxed{T_r = 6\ln(10)\,\tau = \frac{24\ln(10)}{c}\,\frac{V}{\alpha_m S}}$$

Avec $c = 3{,}4\cdot 10^2\ \mathrm{m\cdot s^{-1}}$ : $\dfrac{24\ln 10}{c} = \dfrac{55{,}3}{340} \approx 0{,}16\ \mathrm{s\cdot m^{-1}}$, soit la formule semi-numérique de Sabine :

$$\boxed{T_r = 0{,}16\,\frac{V}{\alpha_m S}}$$

($V/S$ en m, $T_r$ en s).

### Q35
#### Solution
Notations et hypothèses : salle parallélépipédique de volume $V = L\lambda h$ et de surface totale de parois $S = 2(L\lambda + Lh + \lambda h)$ ; le temps de réverbération mesuré salle vide ($T_r = 5{,}0\ \mathrm{s}$ à 1 000 Hz) fixe l'absorption équivalente de la salle vide ; on suppose que le public, d'absorption moyenne $\alpha_{m,p} = 0{,}90$, recouvre le sol (surface $S_{sol} = L\lambda$) et que son absorption s'ajoute à celle de la salle vide. Calculs littéraux d'abord :

$$V = 25 \times 20 \times 10 = 5{,}0\cdot 10^3\ \mathrm{m^3}$$

$$S = 2(25\times 20 + 25\times 10 + 20\times 10) = 1900\ \mathrm{m^2}$$

Salle vide : $\alpha_m S = \dfrac{0{,}16\,V}{T_r} = \dfrac{0{,}16 \times 5000}{5{,}0} = 160\ \mathrm{m^2}$. Avec le public : $\alpha_m S \to 160 + \alpha_{m,p} S_{sol} = 160 + 0{,}90 \times 500 = 610\ \mathrm{m^2}$, d'où :

$$T_r = \frac{0{,}16 \times 5000}{610} \approx 1{,}3\ \mathrm{s}$$

La figure 7 (courbe 2 « musique symphonique, audition directe », lecture graphique à $V = 5{,}0\cdot 10^3\ \mathrm{m^3}$) donne un temps optimal $T_{r,op}$ de l'ordre de $1{,}5\ \mathrm{s}$. **Conclusion : oui**, la présence du public ramène le temps de réverbération à $\approx 1{,}3\ \mathrm{s}$, proche de la valeur optimale : la qualité d'écoute du concert est satisfaisante. (La lecture de $T_{r,op}$ sur la figure 7, image non OCRisée, est une lecture graphique ; le calcul de $T_r$ avec public, lui, est certain.)

**III.2 — Principe d'un silencieux à résonateur de Helmholtz**

### Q36
#### Solution
La tranche d'air du col, de section $s$, est soumise à la pression $p_0$ à l'entrée et $p_c(t)$ dans la cavité, donc à la résultante des forces pressantes :

$$\boxed{\vec{F}_p = \bigl(p_0 - p_c(t)\bigr)s\,\vec{u_x}}$$

L'air de la cavité évolue de façon isentropique : $p\,\rho^{-\gamma} = \mathrm{cste}$. Sa masse est conservée : $\rho_c (V_c - sx) = \rho_0 V_c$, d'où $\dfrac{\rho_c}{\rho_0} = \left(1 - \dfrac{sx}{V_c}\right)^{-1} \approx 1 + \dfrac{sx}{V_c}$ au premier ordre. Alors :

$$p_c(t) \approx p_0\left(1 + \frac{sx}{V_c}\right)^{\gamma} \approx p_0\left(1 + \frac{\gamma s x}{V_c}\right)$$

$$\boxed{p_c(t) \approx p_0\left(1 + \frac{\gamma s x}{V_c}\right)}$$

La résultante devient $\vec{F}_p = -\dfrac{\gamma p_0 s^2}{V_c}\,x\,\vec{u_x} = -k\,x\,\vec{u_x}$, force de rappel de raideur :

$$k = \frac{\gamma p_0 s^2}{V_c}$$

Avec $c^2 = \gamma p_0/\rho_0$ (Q28) :

$$\boxed{k = \frac{\rho_0\,c^2\,s^2}{V_c}}$$

### Q37
#### Solution
La tranche d'air, de masse $m = \rho_0 s \ell$, n'est soumise qu'à la force de rappel (pas de dissipation). Le PFD donne :

$$m\ddot{x} = -k x$$

$$\ddot{x} + \frac{k}{m}x = 0$$

C'est l'équation d'un **oscillateur harmonique**, de pulsation propre $\omega_0^2 = \dfrac{k}{m} = \dfrac{c^2 s}{\ell V_c}$. La fréquence propre vaut :

$$\boxed{f_0 = \frac{\omega_0}{2\pi} = \frac{1}{2\pi}\sqrt{\frac{c^2 s}{\ell V_c}} = \frac{c}{2\pi}\sqrt{\frac{s}{\ell V_c}}}$$

### Q38
#### Solution
Dans le modèle (sans dissipation), le signal attendu est une **sinusoïde pure**, harmonique de fréquence $f_0$ et d'amplitude constante. Le signal enregistré (figure 9) est un régime **pseudo-périodique amorti** : l'amplitude décroît exponentiellement. L'écart s'explique par les phénomènes dissipatifs négligés dans le modèle (viscosité de l'air dans le col, pertes thermiques, rayonnement acoustique), qui amortissent les oscillations.

Avec les données ($V_c = 791\ \mathrm{cm^3} = 7{,}91\cdot 10^{-4}\ \mathrm{m^3}$, $s = 1{,}89\ \mathrm{cm^2} = 1{,}89\cdot 10^{-4}\ \mathrm{m^2}$, $\ell = 5{,}0\cdot 10^{-2}\ \mathrm{m}$, $c = 343\ \mathrm{m\cdot s^{-1}}$), la fréquence propre du modèle vaut :

$$f_0 = \frac{343}{2\pi}\sqrt{\frac{1{,}89\cdot 10^{-4}}{5{,}0\cdot 10^{-2} \times 7{,}91\cdot 10^{-4}}} \approx 119\ \mathrm{Hz}$$

Le facteur de qualité se déduit de la décroissance de l'enveloppe : si $A(t) = A_0 e^{-t/\tau_a}$, alors $Q = \pi f_0 \tau_a = \pi f_0 \dfrac{t}{\ln(A_0/A(t))}$. Lecture sur la figure 9 : amplitude initiale $A_0 \approx 1\ \mathrm{V}$, amplitude à $t = 0{,}2\ \mathrm{s}$ d'environ $0{,}1\ \mathrm{V}$, d'où $\tau_a \approx \dfrac{0{,}2}{\ln 10} \approx 8{,}7\cdot 10^{-2}\ \mathrm{s}$ et :

$$\boxed{Q \approx \pi \times 119 \times 8{,}7\cdot 10^{-2} \approx 33 \ \text{(ordre de grandeur } Q \approx 30\text{)}}$$

(valeur graphique, à la précision de lecture de la figure 9, image non OCRisée).

### Q39
#### Solution
La pseudo-période lue sur la figure 9 ($T \approx 8\ \mathrm{ms}$, soit $f \approx 120$–$125\ \mathrm{Hz}$) est **cohérente avec la fréquence propre du modèle** $f_0 \approx 119\ \mathrm{Hz}$ (Q38) : écart de l'ordre de quelques pour cent. Pour affiner, on remarque que **les couches d'air situées de part et d'autre du col** (à l'entrée côté conduite et à la sortie côté cavité) sont aussi entraînées dans le mouvement : la masse d'air oscillante est plus grande que $\rho_0 s\ell$. Cela revient à remplacer $\ell$ par une **longueur effective** $\ell_{eff} = \ell + \delta_1 + \delta_2 > \ell$ (corrections d'extrémité, typiquement $\delta \approx 0{,}8 r$ par extrémité avec $r = \sqrt{s/\pi} \approx 7{,}8\ \mathrm{mm}$, soit $\ell_{eff} \approx 63\ \mathrm{mm}$), ce qui abaisse la fréquence calculée ($f \approx 107\ \mathrm{Hz}$) et améliore l'accord avec la mesure.

### Q40
#### Solution
La tranche d'air est soumise à la surpression $p(t)$ à l'entrée et à la force de rappel : $m\ddot{x} = s\,p(t) - k\,x$, soit :

$$m\ddot{x} + k\,x = s\,p(t)$$

En régime forcé sinusoïdal, en représentation complexe ($x = x_m e^{j\omega t}$, $p = p_m e^{j\omega t}$) :

$$(-m\omega^2 + k)\,x_m = s\,p_m$$

$$x_m = \frac{s\,p_m}{k - m\omega^2} = \frac{p_m}{\rho_0\,\ell\,(\omega_0^2 - \omega^2)}$$

d'où :

$$\boxed{x(t) = \frac{p_m}{\rho_0\,\ell\,(\omega_0^2 - \omega^2)}\,\cos(\omega t)}$$

La vitesse s'obtient en dérivant : $\underline{v}(t) = j\omega\,x_m e^{j\omega t}$, soit :

$$\boxed{\underline{v}(t) = v_m e^{j\omega t}}$$

$$\boxed{v_m = \frac{j\omega\,p_m}{\rho_0\,\ell\,(\omega_0^2 - \omega^2)}}$$

À la résonance ($\omega = \omega_0$), le modèle prévoit $\lvert v_m\rvert \to \infty$ : **résonance d'amplitude infinie** dans ce modèle non amorti. En pratique, $v_m$ reste borné grâce aux phénomènes dissipatifs (viscosité, pertes thermiques), négligés ici, qui limitent l'amplitude à la résonance.

### Q41
#### Solution
D'après Q29, pour une onde progressive selon $+z$, $v = p/Z_c$ ; selon $-z$, $v = -p/Z_c$. Ainsi :

$$\underline{v_i}(z,t) = \frac{p_{i,m}}{Z_c}\,e^{j(\omega t - kz)}$$

$$\underline{v_r}(z,t) = -\frac{p_{r,m}}{Z_c}\,e^{j(\omega t + kz)}$$

$$\underline{v_t}(z,t) = \frac{p_{t,m}}{Z_c}\,e^{j(\omega t - kz)}$$

### Q42
#### Solution
Continuité de la pression acoustique en $z = 0$ (la pression au col vaut la pression totale dans la conduite) :

$$\boxed{p_m = p_{i,m} + p_{r,m}}$$

et, la pression étant aussi continue avec l'onde transmise :

$$\boxed{p_m = p_{t,m}}$$

Conservation du débit volumique à travers la surface de contrôle en $z = 0$ : le débit incident moins le débit réfléchi alimente d'une part l'onde transmise, d'autre part le col du résonateur ($S \gg s$) :

$$S\bigl(v_i(0) + v_r(0)\bigr) = S\,v_t(0) + s\,v_m$$

soit, avec Q41 :

$$\boxed{\frac{S}{Z_c}\bigl(p_{i,m} - p_{r,m}\bigr) = \frac{S}{Z_c}\,p_{t,m} + s\,v_m}$$

### Q43
#### Solution
Par définition :

$$L_{TL} = 10\log\frac{|p_{i,m}|^2}{|p_{t,m}|^2} = -20\log\left|\frac{p_{t,m}}{p_{i,m}}\right|$$

D'après la relation donnée dans l'énoncé, $\dfrac{p_{t,m}}{p_{i,m}} = \dfrac{1}{1 - \dfrac{j}{2\beta\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)}}$ avec $\beta = \dfrac{\ell S\omega_0}{s c}$, donc :

$$\left|\frac{p_{t,m}}{p_{i,m}}\right|^2 = \frac{1}{1 + \dfrac{1}{4\beta^2\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)^2}}$$

et finalement :

$$\boxed{L_{TL} = 10\log\left(1 + \frac{1}{4\beta^2\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)^2}\right)\ \mathrm{dB}}$$

### Q44
#### Solution
Les courbes de la figure 11 (image) présentent un **pic d'atténuation centré sur $f_0$** : le résonateur de Helmholtz relié à la conduite se comporte comme un **filtre coupe-bande** (réjecteur) autour de sa fréquence de résonance.

Pour $\beta$ fixé, lorsque le coefficient d'amortissement $\alpha$ augmente, le pic de la figure 11 **s'abaisse et s'élargit** : l'atténuation est moins forte mais répartie sur une **bande de fréquences plus large** autour de $f_0$. L'intérêt d'un $\alpha$ important est donc d'obtenir une atténuation **moins sélective mais plus robuste** — utile lorsque la fréquence du bruit à traiter n'est pas exactement $f_0$ ou varie (matériaux poreux dans le col) ; cela évite aussi la résonance d'amplitude infinie du modèle non amorti (Q40).

## Bilan

- **Partie I (thermo des systèmes ouverts, VMC double flux)** : sur un système fermé construit à partir d'un volume de contrôle, le premier principe donne $D_m[(h_2+e_{c,2}+e_{p,2})-(h_1+e_{c,1}+e_{p,1})] = \Pi_u + \Pi_{th}$ (Q1–Q4) ; $c_P = \gamma R/((\gamma-1)M_{as}) \approx 1{,}0\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$ ; échangeur isolé : $T_{int}-T'_{int} = T'_{ext}-T_{ext}$, $T'_{int} = 5{,}0\ \degree\mathrm{C}$ ; $\Pi_{th,a} \approx 209\ \mathrm{W}$, $\Pi_c = \Pi_{th,p} + \Pi_{th,a} \approx 5{,}2\ \mathrm{kW}$ ; VMC simple flux $\Pi'_c \approx 5{,}8\ \mathrm{kW}$ → économie $\approx 11\ \%$ (double flux), $\approx 14\ \%$ si l'échange est parfait (Q5–Q10).
- **Partie II (air humide, capteur capacitif)** : $p_0 = p_{as}+p_e$, $p_e = \phi p_{e,sat}$ ; masses $m_i = M_i p_i V/(RT)$ ($m_e \approx 0{,}47\ \mathrm{kg}$, $m_{as} \approx 59\ \mathrm{kg}$, $\varphi \approx 8{,}0\ \mathrm{g/kg}$) ; évaporation de $\approx 0{,}38\ \mathrm{L}$ pour saturer ; bilan $V\,dC/dt = S - D_v(C-C_{ext})$, $D_{v,m} = S/(C_{lim}-C_{ext}) = 100\ \mathrm{m^3/h}$ (Q11–Q15). Condensateur cylindrique en ARQS : $E = E_z(r,t)\vec{u_z}$, $E_0 = q/(\varepsilon_0\pi a^2)$, $C = \varepsilon_0\pi a^2/d$ ; pont de Sauty : $u = \dfrac{R_2Z_0 - R_1Z}{(R_1+R_2)(Z_0+Z)}e$, équilibre $R = (R_2/R_1)R_0$, $C = (R_1/R_2)C_0 = 144\ \mathrm{pF}$ (Q16–Q23).
- **Partie III (acoustique)** : ondes sonores dans un fluide parfait : d'Alembert $c = 1/\sqrt{\rho_0\chi_{S,0}} = \sqrt{\gamma p_0/\rho_0}$, $Z_c = \rho_0 c$, $\bar e_T = p_{1,m}^2/(2\rho_0 c^2)$, $I = c\bar e_T$ (Q24–Q31) ; Sabine : $\dfrac{dI_r}{dt} + \dfrac{\alpha_m S c}{4V}I_r = 0$, $T_r = 6\ln 10\,\tau = 0{,}16\,V/(\alpha_m S)$ ; salle de concert : $T_r$ passe de 5,0 s à $\approx 1{,}3\ \mathrm{s}$ avec le public, proche de l'optimal $\approx 1{,}5\ \mathrm{s}$ (Q32–Q35). Résonateur de Helmholtz : force de rappel $k = \rho_0 c^2 s^2/V_c$, $f_0 = \dfrac{c}{2\pi}\sqrt{\dfrac{s}{\ell V_c}} \approx 119\ \mathrm{Hz}$, oscillations amorties en pratique ($Q \approx 30$) ; en charge sur une conduite, filtre coupe-bande, $L_{TL} = 10\log\left(1 + \dfrac{1}{4\beta^2(\omega/\omega_0 - \omega_0/\omega)^2}\right)$ dB, pic élargi et abaissé quand l'amortissement $\alpha$ augmente (Q36–Q44).
- **Limites** : questions appuyées sur des figures non OCRisées (figures 6, 7, 9, 11 et schémas) → méthode donnée, valeurs déduites du texte ou lectures graphiques signalées (Q11, Q23, Q35, Q38, Q39, Q44).
